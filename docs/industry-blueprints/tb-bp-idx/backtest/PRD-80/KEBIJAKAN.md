# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-80 (kompleks kilang dan pabrik pupuk: produk ringan, tengah, dan berat dari umpan gabungan, pupuk urea dari gas, jasa olah umpan pelanggan)

Paket: lapis 1 umum, engine E3 (konversi rendemen: bahan masuk, rendemen per tahap, produk ikutan), lapis khusus PRD-80 (tiga unit dengan rute per produk: unit proses utama, blending dan tangki penerima, unit amonia dan urea; volume dari umpan gabungan dan faktor operasi; biaya gabungan menurut nilai jual relatif di titik pisah; harga acuan dolar; kanal pemerintah pada HET ditambah klaim subsidi; jasa olah; dua produk ikutan; turnaround Februari; katalis dan turnaround sebagai aset kelolaan engine; hak ambil-atau-bayar gas sebagai aset operasi; provisi pembongkaran; beban distribusi per kanal).
Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, dan BP-SKEMA §1–§3.

Dokumen ini menjelaskan cara templat **dimaksudkan** menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03, PRD-01, PRD-14, dan PRD-57 (registry lapis umum, engine E3, dan antarmuka paket ini identik dengan keempatnya); kebijakan yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, dan untuk yang bertanda itu jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus engine E3 dan PRD-80. Masukan (`masukan/`) sudah ditetapkan; kebijakan ini menerangkan cara menghitung dari masukan itu.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan produk: **ton** untuk kelima produk (jasa olah: ton umpan pelanggan) dan kedua produk ikutan. Bahan: umpan olah dalam ton, gas umpan dalam mmbtu, katalis dan bahan kimia dalam satuan bahan. Energi: gas bakar dalam mmbtu, listrik dan uap dalam kWh. Harga acuan, premi, dan harga gas dalam USD per satuan; harga lain dalam rupiah per satuan. Unit dan jam boleh pecahan. Bila pos menjumlah ton beberapa produk (volume kanal, pool mutu), ton dijumlah apa adanya. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga jual, harga bahan, dan tarif jasa adalah harga **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03 Nilai bulan berikut di bulan terakhir.** Beberapa target stok memakai arus bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral).

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur. Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan (mis. Minggu).
Input: L1.1.HARI_LIBUR.

**K-06 Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians produksi dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah yang diisi di Januari sudah berlaku penuh di Januari. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), semua pool overhead pabrik tunai dasar (termasuk perawatan turnaround yang dibebankan) dan tarif pool (K-29, K-29a), dan harga listrik dan uap beli untuk proses (K-28).
- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian, tarif borongan, dan biaya per shift tambahan (K-52, K-22a; ketiganya tidak terpakai di paket ini).
- Tidak diindeks (nilai nominal bulan itu): harga acuan dan premi USD, kurs, HET dan margin subsidi, tarif olah, harga jual produk ikutan, biaya olah lanjut, harga bahan (umpan, biaya darat, gas umpan, bahan kimia), **harga gas bakar proses** (harga dolar × kurs, K-28), ongkos distribusi, katalis dipasang, biaya turnaround, estimasi dan realisasi pembongkaran, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume jual sesudah porsi kanal (SKEN_VOL); semua harga jual (komersial, kanal pemerintah, tarif olah), harga produk ikutan, NRV di titik pisah untuk bobot nilai jual relatif, dan harga uji nilai realisasi neto memo (SKEN_HARGA); harga bahan, sehingga juga pembayaran ambil-atau-bayar (SKEN_BAHAN); harga energi proses dan pool listrik pabrik, bagian dasar maupun bagian bertarif (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, tarif borongan, dan biaya shift (SKEN_UPAH).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Harga acuan produk, harga umpan, dan harga gas dalam USD dikonversi dengan kurs bulan itu (16.200 / 16.300 / 16.250; kurs pembuka 16.100 hanya dipakai memo selisih kurs utang, O.1). Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas diisi; di masukan ini semua porsi valas lapis umum kosong, jadi tidak ada selisih kurs di laba rugi walaupun kurs berubah.
Input: L1.1.KURS, L2.E3.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

## B. Penjualan dan pendapatan (engine E3)

**K-10 Umpan gabungan dan volume jual.** Volume jual tidak diisi langsung, tetapi diturunkan dari umpan yang diolah unit proses utama:
- Kapasitas unit proses utama bulan itu = jam tersedia unit itu (K-20, sudah dikurangi waktu henti termasuk turnaround) × kapasitas per jam (180 ton per jam).
- **Umpan gabungan diolah** = kapasitas unit proses utama × faktor operasi bulan itu (Januari 0,92, Februari 0,80, Maret 0,90) − umpan pelanggan jasa olah bulan itu (volume jasa olah yang diisi untuk produk `jasa olah umpan pelanggan`: 25.000 / 15.000 / 25.000 ton). Pos rinci L3.PRD80.UMPAN_OLAH. Angka ini tidak dibatasi oleh stok atau pembelian umpan (K-24).
- Produk **gabungan** adalah produk yang ditandai 1 sebagai produk gabungan dari umpan bersama: produk ringan, produk tengah, produk berat. Hasil total produk gabungan = jumlah hasil persen ketiganya (30% + 40% + 22% = 0,92). Sisa 8% umpan menjadi produk ikutan (K-23a) dan susut serta suar bakar (memo).
- Volume dasar produk gabungan = umpan gabungan diolah × hasil persen produk itu. Volume dasar produk **bukan** gabungan (pupuk urea dan jasa olah) = volume yang diisi per bulan untuk produk itu (urea 25.000 / 11.500 / 24.000 ton; jasa olah sama dengan umpan pelanggan di atas).
- Volume jual per produk × kanal = volume dasar × porsi kanal produk itu × (1 + skenario volume). Porsi kanal: produk ringan dan produk berat 100% pembeli komersial; produk tengah 60% pembeli komersial dan 40% pemerintah penugasan; pupuk urea 30% pembeli komersial dan 70% pemerintah penugasan; jasa olah 100% pelanggan jasa olah. Pasangan tanpa porsi bervolume nol.
- Jadi volume **jual** bulan itu mengikuti umpan bulan itu, sedangkan volume **produksi** mengikuti rencana barang jadi (K-23): keduanya tidak sama.

Kuota penugasan dan stok wajib hanya dipakai cek (O.1), tidak membatasi volume.
Input: L3.PRD80.FAKTOR_OPERASI, L3.PRD80.TARGET_LAIN, L3.PRD80.GABUNGAN, L3.PRD80.HASIL_PCT, L3.PRD80.SHARE_KANAL (lewat volume dasar mengisi L2.E3.VOL_JUAL; jangan mengisi L2.E3.VOL_JUAL), L3.PRD80.KAP_JAM_PROSES (lewat K-20), L3.PRD80.KUOTA_PENUGASAN, L3.PRD80.STOK_WAJIB (cek).

**K-11 Harga kanal pembeli komersial, potongan volume, dan klaim mutu.** Harga realisasi komersial per ton (semua produk) = (harga acuan USD bulan itu + premi USD produk) × kurs bulan itu (16.200 / 16.300 / 16.250) × (1 + penyesuaian harga sementara ke harga akhir; −1% untuk ketiga produk kilang, kosong untuk urea). Harga ini tidak diindeks; skenario harga dikalikan sesudahnya seperti harga jual lain. Jasa olah tidak punya harga acuan (harga komersialnya nol, tanpa volume).
- Potongan volume (persen pendapatan kotor kanal komersial): produk tengah 1%, produk berat 1,5%.
- Klaim mutu (persen pendapatan kotor kanal komersial, bukan dari pendapatan sesudah potongan): produk ringan 0,1%, produk berat 0,3%.

Input: L3.PRD80.HARGA_ACUAN_USD, L3.PRD80.PREMI_USD, L3.PRD80.PENYESUAIAN_HARGA (mengisi L2.E3.HARGA kanal pembeli komersial), L3.PRD80.DISKON_VOLUME (mengisi L2.E3.DISKON_PCT kanal pembeli komersial), L3.PRD80.KLAIM_MUTU (mengisi L2.E3.KLAIM_PCT kanal pembeli komersial), L1.1.KURS. Jangan mengisi sel L2.E3.HARGA, L2.E3.DISKON_PCT, dan L2.E3.KLAIM_PCT yang diisi lapis khusus.

**K-12 Harga kanal pemerintah penugasan dan klaim subsidi.** Hanya produk yang punya harga eceran tertinggi (HET) diisi: produk tengah (9.000.000 per ton) dan pupuk urea (2.250.000 per ton).
- Klaim subsidi per ton = max(0; biaya rata-rata per unit barang jadi produk itu **bulan itu** (K-35) × (1 + margin subsidi; tengah 5%, urea 10%) − HET). Karena itu harga kanal pemerintah baru dapat dihitung sesudah biaya produksi bulan itu selesai; biaya produksi sendiri tidak bergantung pada harga kanal pemerintah. Pos rinci L3.PRD80.SUBSIDI_TON.
- Harga kanal pemerintah per ton = HET + klaim subsidi per ton. Produk tanpa HET berharga nol di kanal itu (dan memang tanpa volume).
- Koreksi verifikasi (porsi klaim yang tidak disahkan, 2%) dicatat sebagai **klaim pelanggan** kanal pemerintah: persen klaim = koreksi verifikasi × (klaim subsidi per ton ÷ harga kanal pemerintah), nol bila harga itu nol. Jadi klaim Rp = 2% × klaim subsidi per ton × volume jual kanal pemerintah. Tidak ada potongan di kanal ini.
- Pendapatan subsidi (memo FSLI) = klaim subsidi per ton × volume kanal pemerintah − klaim kanal pemerintah. Angka ini sudah **termasuk** di pendapatan neto kanal pemerintah dan tidak ditambahkan lagi.

Input: L3.PRD80.HET, L3.PRD80.MARGIN_SUBSIDI (mengisi L2.E3.HARGA kanal pemerintah penugasan), L3.PRD80.KOREKSI_VERIF (mengisi L2.E3.KLAIM_PCT kanal pemerintah penugasan).

**K-13 Jasa olah.** Harga jasa olah di kanal pelanggan jasa olah = tarif olah per ton umpan pelanggan (950.000), tidak diindeks; volume = umpan pelanggan (K-10). Umpan milik pelanggan **tidak** dibeli dan tidak dicatat sebagai bahan (K-24); jasa olah tetap menanggung bahan kimia, energi, jam unit, dan overhead (K-22, K-28, K-32), dan diperlakukan sebagai "produk" dengan persediaan nol.
Input: L3.PRD80.TARIF_OLAH (mengisi L2.E3.HARGA produk jasa olah di kanal pelanggan jasa olah).

**K-14 Retur dan pendapatan neto.** Tidak ada retur (persen retur kosong). Pendapatan kotor = volume jual × harga × (1 + skenario harga). Pendapatan neto per produk × kanal = kotor − potongan − klaim − retur (pos rinci L2.E3.PDPT_NETO). Pendapatan neto per kanal (jumlah atas produk) adalah dasar piutang dan PPN keluaran.
Input: L2.E3.RETUR_PCT (kosong), L2.E3.HARGA, L2.E3.DISKON_PCT, L2.E3.KLAIM_PCT (sel yang tidak diisi lapis khusus kosong).

**K-15 Penjualan produk ikutan.** Dua produk ikutan: belerang dan gas sisa terjual (ton), terbentuk di unit proses utama (K-23a) dan dijual dari persediaannya (K-23b). Pendapatan = ton terjual × harga jual produk ikutan bulan itu × (1 + skenario harga) (belerang 2,40 / 2,45 / 2,50 juta; gas sisa 3,8 juta per ton), disajikan sebagai bagian pendapatan bersih ("penjualan produk sampingan"), dianggap tunai (tanpa piutang), dan dikenai PPN keluaran penuh pada tarif umum (tanpa porsi kena PPN kanal).
Beban penjualan produk ikutan = pendapatan produk ikutan × persen biaya penyelesaian dan penjualan (belerang 8%, gas sisa 4%). Beban ini disajikan di beban penjualan sebagai beban penjualan khusus engine (K-44), kena PPN masukan, dan masuk utang lain-lain.
Input: L3.PRD80.HARGA_IKUT (mengisi L2.E3.HARGA_IKUTAN), L3.PRD80.BIAYA_JUAL_IKUT (mengisi L2.E3.BIAYA_IKUTAN_PCT). Jangan mengisi L2.E3.HARGA_IKUTAN dan L2.E3.BIAYA_IKUTAN_PCT.

**K-16 Pendapatan total.** Pendapatan bersih di laporan = jumlah pendapatan neto semua produk dan kanal + penjualan produk ikutan. Tidak ada kanal internal (porsi penjualan internal kosong), jadi tidak ada eliminasi.
Input: L2.E3.PORSI_INTERNAL (kosong).

**K-17 Blok engine yang tidak dipakai bisnis ini.** Kontrak menurut progres, royalti dan iuran, cukai dan pita, pajak rokok, PPN berbasis harga eceran, cadangan penurunan nilai barang jadi (uji nilai realisasi neto lapis khusus hanya memo, O.1), kemasan beredar dan jaminannya, refraksi bahan, selisih pemakaian bahan, tarif borongan, upah harian, dan shift tambahan: semuanya netral karena inputnya kosong. **Dipakai** di paket ini: tanda "produk tidak melalui tahap" (K-21), produk ikutan (K-23a), olah ulang (K-24), harga bahan dalam USD (K-25), beban penjualan khusus engine (K-19), aset tetap yang dikelola engine (K-39), provisi yang dikelola engine (K-39a), dan hak ambil-atau-bayar bahan (K-39b).
Input: L2.E3.NILAI_KONTRAK, L2.E3.PCT_SELESAI, L2.E3.BEBAN_ROYALTI, L2.E3.HARI_BAYAR_ROYALTI, L2.E3.PUNGUT_TARIF, L2.E3.PUNGUT_PAJAK_PCT, L2.E3.PUNGUT_PORSI_KELUAR, L2.E3.PUNGUT_RUSAK_PCT, L2.E3.PUNGUT_DIO_PITA, L2.E3.PUNGUT_TUNDA_PCT, L2.E3.PUNGUT_HARI_TUNDA, L2.E3.PUNGUT_JAMINAN_PCT, L2.E3.PUNGUT_REFUND_PCT, L2.E3.PPN_HT_HJE, L2.E3.PPN_HT_TARIF, L2.E3.CAD_NRV_UNIT, L2.E3.KEMASAN, L2.E3.KEM_HARGA, L2.E3.KEM_BELI, L2.E3.KEM_KELUAR, L2.E3.KEM_KEMBALI_PCT, L2.E3.KEM_HILANG_PCT, L2.E3.KEM_PUTARAN, L2.E3.KEM_JAMINAN_UNIT, L2.E3.REFAKSI_PCT, L2.E3.SELISIH_PAKAI, L2.E3.TARIF_BORONG, L2.E3.TARIF_BORONG_PRODUK, L2.E3.SHIFT_CADANGAN, L2.E3.BIAYA_SHIFT_DASAR, L2.E3.HC_HARIAN.
Saldo awal (nol): L2.E3.SALDO_UTANG_ROYALTI, L2.E3.SALDO_ASET_KONTRAK, L2.E3.SALDO_LIAB_KONTRAK, L2.E3.PITA_STOK_UNIT, L2.E3.PITA_SALDO, L2.E3.CUKAI_JADI_SALDO, L2.E3.UTANG_CUKAI, L2.E3.UTANG_PAJAK_ROKOK, L2.E3.CAD_NRV, L2.E3.KEM_PASAR, L2.E3.KEM_MILIK, L2.E3.SALDO_KEMASAN, L2.E3.SALDO_JAMINAN.

**K-19 Beban distribusi (beban penjualan khusus engine).** Beban distribusi per kanal = ongkos pengantongan dan angkut per ton kanal itu × volume jual kanal itu (semua produk, ton, sesudah skenario volume): pembeli komersial 150.000, pemerintah penugasan 400.000 per ton; pelanggan jasa olah tanpa ongkos. Tidak diindeks. Pos rinci L3.PRD80.BEBAN_DIST. Beban ini masuk beban penjualan khusus engine (K-44) bersama beban penjualan produk ikutan (K-15), kena PPN masukan dan masuk utang lain-lain (K-81, K-92), tetapi tidak masuk akrual (K-66). Ongkos kirim lapis umum (K-40) kosong, jadi distribusi hanya lewat pos ini.
Input: L3.PRD80.ONGKOS_DIST (mengisi L2.E3.BEBAN_JUAL_LAIN; jangan mengisi L2.E3.BEBAN_JUAL_LAIN).

---

## C. Kapasitas, rute, rendemen, dan rencana produksi

**K-20 Jam tersedia dan kapasitas unit.** Tiga unit (tahap): unit proses utama, blending dan tangki penerima, unit amonia dan urea. Jam tersedia per unit = hari kerja (K-05; hari libur 0, jadi sama dengan hari kalender) × giliran per hari (3) × jam per giliran (8) × jumlah lini (1) × (1 − waktu henti total unit itu).
- Waktu henti total unit = waktu henti di luar turnaround unit itu (unit utama 3%, blending 2%, unit pupuk 4%) + hari henti turnaround bulan itu ÷ hari kalender bulan itu. Hari henti turnaround (Februari 10 hari) berlaku untuk **ketiga** unit, tidak hanya unit utama: henti total Februari = 3% + 10/28, 2% + 10/28, 4% + 10/28.
- Kapasitas unit per bulan = jam tersedia × kapasitas per jam unit itu (180 / 300 / 40 ton per jam); dipakai umpan gabungan (K-10) untuk unit utama, selebihnya hanya cek kapasitas.
- Kebutuhan operator unit (memo) = operator per lini per giliran × lini × giliran (12 / 5 / 8 × 3).

Input: L3.PRD80.LINI_PROSES, L3.PRD80.SHIFT_PROSES, L3.PRD80.JAM_SHIFT_PROSES, L3.PRD80.HENTI_LAIN, L3.PRD80.HARI_HENTI_TA, L3.PRD80.KAP_JAM_PROSES, L3.PRD80.ORANG_LINI (masing-masing mengisi L2.E3.LINI, L2.E3.SHIFT, L2.E3.JAM_SHIFT, L2.E3.HENTI_PCT, L2.E3.KAP_JAM, L2.E3.ORANG_PER_LINI; jangan mengisi sel engine itu).

**K-21 Rute produk, alur massa, dan rendemen.** Urutan unit dari hulu ke hilir: unit proses utama → blending dan tangki penerima → unit amonia dan urea. Tahap yang tidak dilalui ditandai YA:
- produk ringan, tengah, berat, dan jasa olah melalui unit utama lalu blending; **tidak** melalui unit amonia dan urea;
- pupuk urea melalui blending lalu unit amonia dan urea; **tidak** melalui unit proses utama (gas umpan masuk lewat blending dan tangki penerima, lalu diolah di unit pupuk).

Di tahap yang tidak dilalui: rendemen efektif 1 dan unit masuk tahap itu nol (jadi jam, energi, dan produk ikutan tahap itu nol untuk produk tersebut). Rendemen efektif tahap yang dilalui:
- unit proses utama: produk gabungan = hasil total produk gabungan (0,92), sama untuk ketiganya; produk bukan gabungan (jasa olah) = 1;
- blending dan tangki penerima: diisi langsung di engine (0,997 untuk ketiga produk kilang; 1 untuk urea dan jasa olah);
- unit amonia dan urea: porsi pemakaian unit utama + (1 − porsi itu) × rendemen unit pupuk (0,98). Porsi pemakaian unit utama kosong untuk urea, jadi rendemen urea 0,98; produk lain berporsi 1 (rendemen 1, dan memang tidak melalui unit ini).

Unit masuk tahap s = volume produksi (K-23) ÷ hasil kali rendemen efektif semua tahap dari s sampai tahap terakhir (termasuk s; tahap yang tidak dilalui ikut bernilai 1), lalu nol bila tahap itu tidak dilalui. Unit keluar tahap = unit masuk × rendemen efektif. **Input produksi** produk = volume produksi ÷ hasil kali rendemen efektif ketiga tahap (untuk produk kilang dan jasa olah = unit masuk unit utama; untuk urea = unit masuk blending, karena rendemen unit utama urea dianggap 1). Pos rinci L2.E3.INPUT_STASIUN.
Selisih 1 − rendemen − porsi produk ikutan di unit utama (8% − porsi ikutan) adalah susut dan suar bakar (memo).
Input: L2.E3.TIDAK_LEWAT, L3.PRD80.GABUNGAN, L3.PRD80.HASIL_PCT (lewat rendemen unit utama), L3.PRD80.PORSI_UTAMA, L3.PRD80.REND_PUPUK (lewat rendemen unit pupuk) (keduanya mengisi L2.E3.REND_PCT unitnya; jangan mengisi sel itu), L2.E3.REND_PCT (diisi langsung hanya untuk blending dan tangki penerima).

**K-22 Jam mesin, jam orang, utilisasi.** Jam mesin per tahap = jumlah atas produk dari unit **masuk** tahap × jam mesin per unit masuk. Jam mesin per unit masuk:
- unit proses utama = jam dasar per ton umpan (0,005555555556) × bobot unit utama produk (K-24): produk kilang menurut bobot nilai jual relatifnya, jasa olah 1, urea 0;
- blending dan tangki penerima = 0,003333333333 jam per ton, diisi langsung untuk kelima produk;
- unit amonia dan urea = jam dasar per ton masuk (0,025) × (1 − porsi pemakaian unit utama): urea 0,025, produk lain 0.

Jam orang dihitung dengan cara yang sama: jam orang dasar unit utama 0,06 dan unit pupuk 0,2 per ton (dengan pengali yang sama), blending 0,015 per ton diisi langsung. Utilisasi tahap = jam mesin ÷ jam tersedia (K-20); nol bila jam tersedia nol. Utilisasi penentu = utilisasi tertinggi; di masukan ini unit proses utama menjadi penentu di ketiga bulan (Januari 0,877, Februari 0,820, Maret 0,906). Jam mesin dan jam orang **per produk** = jumlah atas ketiga tahap.
Input: L3.PRD80.JAM_DASAR_UTAMA, L3.PRD80.JAM_DASAR_PUPUK (mengisi L2.E3.JAM_MESIN_UNIT unitnya), L3.PRD80.ORANG_DASAR_UTAMA, L3.PRD80.ORANG_DASAR_PUPUK (mengisi L2.E3.JAM_ORANG_UNIT unitnya), L2.E3.JAM_MESIN_UNIT, L2.E3.JAM_ORANG_UNIT (diisi langsung hanya untuk blending dan tangki penerima).

**K-22a Shift tambahan.** Tidak ada shift cadangan (operasi sudah tiga giliran 24 jam), jadi shift tambahan dan biayanya nol, dan jam tersedia tidak bertambah walaupun jam mesin melebihinya.

**K-23 Rencana barang jadi.** Target stok akhir barang jadi (ton) = volume jual produk bulan berikut (semua kanal, K-03) × hari stok produk ÷ hari kalender **bulan itu** (hari stok turun di Februari, lihat masukan). Unit dihapus (susut penyimpanan tangki dan gudang) = stok barang jadi awal bulan × persen susut. Volume produksi = volume jual + target stok akhir + unit dihapus − stok awal, minimal nol. Stok akhir = stok awal + produksi − jual − dihapus. Jasa olah tidak punya stok (hari stok dan saldo awal kosong), jadi volume produksinya sama dengan volume jualnya.
Input: L3.PRD80.DIO_PRODUK (mengisi L2.E3.DIO_JADI), L3.PRD80.SUSUT_TANGKI (mengisi L2.E3.PENGHAPUSAN_PCT). Jangan mengisi L2.E3.DIO_JADI dan L2.E3.PENGHAPUSAN_PCT.
Saldo awal: L2.E3.STOK_JADI_UNIT.

**K-23a Produk ikutan terbentuk dan kreditnya.** Produk ikutan terbentuk (ton) per produk = ton masuk unit proses utama × porsi produk ikutan itu terhadap umpan unit utama: belerang 0,3% (ringan), 0,6% (tengah), 1,5% (berat); gas sisa terjual 3% untuk ketiganya. Urea dan jasa olah tidak menghasilkan produk ikutan.
Nilai realisasi neto (NRV) per ton produk ikutan = harga jual produk ikutan bulan itu × (1 + skenario harga) × (1 − persen biaya penyelesaian dan penjualan).
Produk ikutan dinilai pada NRV saat terbentuk: nilai masuk persediaan produk ikutan = ton terbentuk × NRV. Jumlah yang sama **mengurangi** biaya produksi produk asalnya (kredit produk ikutan, per produk menurut ton ikutan asal produk itu).
Input: L3.PRD80.KOEF_IKUT (mengisi L2.E3.KOEF_IKUTAN unit utama; jangan mengisi L2.E3.KOEF_IKUTAN), L3.PRD80.HARGA_IKUT, L3.PRD80.BIAYA_JUAL_IKUT.

**K-23b Persediaan dan penjualan produk ikutan.** Per produk ikutan: target stok akhir (ton) = ton terbentuk bulan berikut (K-03) × hari stok produk ikutan ÷ hari kalender bulan itu (belerang 20 hari; gas sisa kosong, jadi target nol dan seluruh gas sisa terbentuk terjual bulan itu). Ton terjual = max(0; stok awal + terbentuk − target). Stok akhir = stok awal + terbentuk − terjual.
Rata-rata tertimbang bulanan: nilai rata-rata per ton = (saldo Rp awal + nilai masuk bulan itu) ÷ (stok awal + ton terbentuk); nol bila pembaginya nol. Beban pokok produk ikutan = ton terjual × nilai rata-rata (masuk beban pokok penjualan, K-37). Saldo akhir Rp = saldo awal + nilai masuk − beban pokok produk ikutan. Pendapatannya (K-15) memakai harga jual penuh, bukan NRV.
Input: L3.PRD80.DIO_IKUT (mengisi L2.E3.DIO_IKUTAN; jangan mengisi L2.E3.DIO_IKUTAN).
Saldo awal: L2.E3.STOK_IKUTAN_UNIT, L2.E3.SALDO_IKUTAN.

---

## D. Bahan dan energi

**K-24 Biaya gabungan: bobot nilai jual relatif, dan pemakaian bahan.** Biaya umpan, energi, dan jam unit utama dibagi ke produk kilang menurut nilai jual relatif di titik pisah:
- NRV di titik pisah per ton = harga realisasi komersial (K-11) × (1 + skenario harga) − biaya olah lanjut setelah titik pisah per ton (ringan 400.000, tengah 250.000, berat 100.000).
- **Umpan masuk unit** per produk gabungan = input produksi produk itu (K-21), yaitu ton masuk unit proses utama menurut rencana produksi bulan itu, **sebelum** dikurangi porsi olah ulang. Jadi bobot memakai ton masuk menurut volume produksi, bukan hasil persen dan bukan umpan gabungan diolah (K-10).
- Nilai jual relatif bulan itu = jumlah atas ketiga produk gabungan dari umpan masuk unit × NRV di titik pisah (Rp). Rata-rata NRV tertimbang = nilai jual relatif itu ÷ jumlah umpan masuk unit ketiga produk gabungan.
- **Bobot nilai jual relatif** produk gabungan = NRV di titik pisah produk itu ÷ rata-rata NRV tertimbang tersebut (nol bila nilai jual relatif nol); produk bukan gabungan (urea, jasa olah) berbobot 1. Bobot ini relatif terhadap massa: jumlah umpan masuk unit × bobot atas ketiga produk = jumlah umpan masuk unit ketiganya, sehingga pembagian menurut nilai tidak menambah atau mengurangi jumlah ton umpan sebelum faktor olah ulang di bawah. Bobot dihitung ulang tiap bulan dan ikut berubah bila bauran produksi berubah. Pos rinci L3.PRD80.BOBOT_RSV.
- Urutan hitung: volume jual (K-10), rencana produksi (K-23), dan input produksi (K-21) selesai dulu; ketiganya tidak bergantung pada bobot. Sesudah itu baru bobot, lalu jam (K-22), pemakaian umpan, dan energi (K-28).
- **Bobot unit utama** = porsi pemakaian unit utama × bobot nilai jual relatif (produk kilang = bobotnya; jasa olah 1; urea 0). Dipakai jam dan energi unit utama (K-22, K-28).

Pemakaian bahan per produk = input produksi (K-21) × pemakaian per unit masuk × (1 − porsi olah ulang produk itu) + volume produksi × pemakaian per unit jadi:
- **umpan olah** (ton), per unit masuk = bobot nilai jual relatif, hanya untuk produk gabungan (jasa olah memakai umpan pelanggan: nol; urea nol). Jadi produk bernilai jual tinggi memakai umpan lebih dari 1 ton per ton masuk;
- **gas umpan** (mmbtu), per unit masuk: urea 22 mmbtu per ton masuk unit (input produksi urea);
- olah ulang produk di luar spesifikasi (tengah 0,5%, berat 1%) **mengurangi** pemakaian per unit masuk (umpan) dengan faktor (1 − porsi olah ulang); tidak mengubah volume produksi atau unit masuk;
- **katalis dan bahan kimia penolong** (satuan bahan), per ton volume produksi: ringan 1,5; tengah 1; berat 0,5; urea 2; jasa olah 0,8.

Pemakaian per bahan = jumlah atas produk (pos rinci L2.E3.PAKAI_M). Selisih pemakaian kosong.
Input: L3.PRD80.BIAYA_LANJUT (lewat bobot mengisi L2.E3.RESEP_MASUK umpan olah), L3.PRD80.RESEP_GAS (mengisi L2.E3.RESEP_MASUK gas umpan), L3.PRD80.RESEP_KIMIA (mengisi L2.E3.RESEP_KELUAR katalis dan bahan kimia penolong), L3.PRD80.REWORK_OFFSPEC (mengisi L2.E3.REWORK_PCT). Jangan mengisi L2.E3.RESEP_MASUK, L2.E3.RESEP_KELUAR, dan L2.E3.REWORK_PCT.

**K-25 Harga bahan.** Harga per satuan (tanpa PPN, tidak diindeks) = (harga lokal + harga USD × kurs bulan itu) × (1 + skenario bahan); tanpa refraksi:
- umpan olah: harga lokal = biaya pendaratan, bea, asuransi, dan angkut 250.000 per ton; harga USD = harga acuan umpan bulan itu + premi (−8 USD);
- gas umpan: harga USD 6,5 per mmbtu, tanpa harga lokal;
- katalis dan bahan kimia: harga lokal 25.000, tanpa harga USD.

Input: L3.PRD80.ACUAN_UMPAN_USD, L3.PRD80.PREMI_UMPAN_USD, L3.PRD80.HARGA_GAS_USD (mengisi L2.E3.HARGA_USD), L3.PRD80.BIAYA_DARAT_UMPAN, L3.PRD80.HARGA_KIMIA (mengisi L2.E3.HARGA_LOKAL). Jangan mengisi L2.E3.HARGA_USD dan L2.E3.HARGA_LOKAL.

**K-26 Pembelian bahan.** Target stok akhir bahan = pemakaian bahan bulan berikut (K-03) × hari persediaan bahan ÷ hari kalender bulan itu (umpan 15 hari, bahan kimia 45 hari; gas umpan kosong: dialirkan lewat pipa tanpa stok, sehingga pembelian gas = pemakaian). Pembelian (satuan) = pemakaian + target − stok awal, minimal nol. Pembelian Rp = pembelian satuan × harga bahan bulan itu (K-25).
Input: L3.PRD80.DIO_UMPAN, L3.PRD80.DIO_KIMIA (mengisi L2.E3.DIO_BAHAN; jangan mengisi L2.E3.DIO_BAHAN).

**K-27 Metode biaya bahan: rata-rata tertimbang bulanan.** Harga rata-rata = (saldo Rp awal + pembelian Rp) ÷ (stok awal + pembelian satuan); nol bila pembaginya nol. Pemakaian Rp = pemakaian × harga rata-rata. Saldo akhir Rp = saldo awal + pembelian − pemakaian. Biaya bahan per produk × bahan = pemakaian produk itu × harga rata-rata (pos rinci L2.E3.BIAYA_BAHAN).
Saldo awal: L2.E3.STOK_UNIT, L2.E3.SALDO_BAHAN.

**K-28 Energi proses.** Dibebankan langsung ke produk, tidak lewat pool: unit **masuk** tahap × pemakaian energi per unit masuk × harga energi yang dibebankan bulan itu (lihat di bawah) × (1 + skenario energi), dijumlah atas tahap dan jenis energi:
- gas bakar proses di unit utama = 0,9 mmbtu per ton masuk × bobot unit utama (K-24);
- listrik dan uap beli di unit utama = 35 kWh per ton masuk × bobot unit utama;
- gas bakar proses di unit amonia dan urea = 5 mmbtu per ton masuk × (1 − porsi pemakaian unit utama), yaitu hanya urea;
- blending dan tangki penerima tanpa energi proses.

Harga energi yang dibebankan:
- **gas bakar proses** = harga gas USD (6,5 per mmbtu, sama dengan gas umpan) × kurs bulan itu, **tanpa** indeks inflasi, karena harganya sudah harga dolar bulan itu;
- **listrik dan uap beli** = 1.500 per kWh (tingkat harga awal) × indeks inflasi bulan itu.

Input: L3.PRD80.ENERGI_GAS_UTAMA, L3.PRD80.ENERGI_LISTRIK_UTAMA, L3.PRD80.ENERGI_GAS_PUPUK (mengisi L2.E3.ENERGI_UNIT; jangan mengisi sel itu), L2.E3.ENERGI_UNIT (sel lain kosong), L3.PRD80.HARGA_GAS_USD, L3.PRD80.HARGA_LISTRIK_BELI (mengisi L2.E3.HARGA_ENERGI; jangan mengisi L2.E3.HARGA_ENERGI).

---

## E. Upah langsung dan overhead pabrik

**K-29 Pool overhead pabrik.** Sepuluh pool, dengan sifat dan basis alokasi:

| No | Pool | Isi | Sifat | Basis alokasi |
|---|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) | SEMI | jam orang |
| 2 | Staf pabrik | Biaya SDM kelompok STAF_PABRIK | TETAP | jam orang |
| 3 | Penyusutan pabrik | Penyusutan aset tetap dan aset hak guna bertujuan PABRIK | TETAP | jam mesin |
| 4 | Listrik pabrik | Bagian dasar: listrik dan utilitas tetap pabrik (3 M) × indeks inflasi × (1 + skenario energi) | SEMI | jam mesin |
| 5 | Air dan utilitas | Bagian dasar: air proses, pendingin, dan utilitas (1,5 M) × indeks inflasi | SEMI | jam mesin |
| 6 | Pemeliharaan mesin | Bagian dasar: (pemeliharaan rutin 4 M + perawatan turnaround yang dibebankan bulan itu, Februari 9 M) × indeks inflasi | SEMI | jam mesin |
| 7 | Pemeliharaan bangunan | Pemeliharaan bangunan dan tangki (0,8 M) × indeks inflasi | TETAP | luas per produk |
| 8 | Rumah tangga pabrik | Pengolahan limbah dan pemantauan emisi (1,2 M) × indeks inflasi | TETAP | jam orang |
| 9 | Mutu, laboratorium, sanitasi | Laboratorium, mutu, dan blending (1 M) × indeks inflasi | TETAP | volume produksi (ton, kelima produk termasuk jasa olah) |
| 10 | Asuransi pabrik | Asuransi pabrik dan tangki (2,2 M) × indeks inflasi | TETAP | jam mesin |

Pool 1–3 dikalikan porsi biaya bersama engine (= 1). Penyusutan pabrik memuat peralatan kilang dan pabrik pupuk, tangki timbun baru (mulai Februari), dan aset hak guna gudang pupuk sewaan (mulai Februari). Amortisasi katalis dan turnaround **bukan** bagian pool ini (K-39). Luas per produk: ringan 3, tengah 4, berat 2, urea 5, jasa olah 1.
Input: L3.PRD80.LISTRIK_TETAP, L3.PRD80.AIR_UTILITAS, L3.PRD80.PEML_RUTIN, L3.PRD80.TA_BIAYA_BEBAN, L3.PRD80.PEML_BANGUNAN, L3.PRD80.LINGKUNGAN_LIMBAH, L3.PRD80.MUTU_LAB, L3.PRD80.ASURANSI_PABRIK (mengisi L2.E3.POOL_LISTRIK_DASAR, L2.E3.POOL_AIR_DASAR, L2.E3.POOL_PEML_MESIN_DASAR, L2.E3.POOL_PEML_BANG_DASAR, L2.E3.POOL_RT_PABRIK_DASAR, L2.E3.POOL_MUTU_DASAR, L2.E3.POOL_ASURANSI_PABRIK_DASAR; jangan mengisi sel itu), L2.E3.LUAS_PRODUK, L2.E3.PORSI_BERSAMA (= 1).

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 punya tarif per jam mesin, pada harga awal, diisi langsung di engine: listrik 1.200.000, air 250.000, pemeliharaan mesin 900.000 per jam mesin. Bagian mengikuti kegiatan = tarif × jumlah jam mesin semua produk dan semua tahap bulan itu (K-22) × indeks inflasi, dan untuk listrik juga × (1 + skenario energi).
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk overhead pabrik tunai, dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke produk menurut porsi jam mesin produk terhadap jumlah jam mesin semua produk, seluruhnya variabel, tanpa faktor serap (pos rinci L2.E3.OVH_GERAK).

Input: L2.E3.POOL_LISTRIK_TARIF, L2.E3.POOL_AIR_TARIF, L2.E3.POOL_PEML_MESIN_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (pool 4–6: bagian dasar saja) × porsi variabel pool itu: SDM tidak langsung 10%, listrik pabrik 60%, air dan utilitas 50%, pemeliharaan mesin 50%, mutu dan sanitasi 20%. Pool lain seluruhnya tetap.
Input: L2.E3.POOL_VAR_PCT.

**K-31 Kapasitas normal dan beban kapasitas menganggur (PSAK 202).** Faktor serap = min(1; utilisasi penentu ÷ utilisasi normal 0,85). Bagian tetap yang diserap ke produk = bagian tetap × faktor serap. Bagian tetap yang tidak terserap dibebankan langsung sebagai "Beban kapasitas menganggur" di beban pokok penjualan bulan itu. Selain itu, bila jumlah basis alokasi suatu pool atas semua produk nol, bagian variabel dan tetap terserap pool itu juga masuk beban kapasitas menganggur (tidak terjadi). Di masukan ini faktor serap di bawah 1 hanya di Februari (utilisasi unit utama 0,820 karena turnaround); Januari dan Maret = 1 dan beban kapasitas menganggur nol.
Input: L3.PRD80.KAP_NORMAL_PROSES (mengisi L2.E3.KAP_NORMAL; jangan mengisi L2.E3.KAP_NORMAL).

**K-32 Urutan dan cara alokasi overhead.**
1. Kumpulkan sepuluh pool (K-29; pool 4–6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke produk menurut porsi basis produk itu terhadap jumlah basis semua produk (jam orang per produk, jam mesin per produk, luas per produk, atau volume produksi per produk).
5. Tambahkan bagian mengikuti kegiatan per produk (K-29a).

Tidak ada alokasi bertahap antarpool dan tidak ada alokasi per tahap. Energi proses, upah langsung, amortisasi aset kelolaan engine, dan beban hak ambil-atau-bayar tidak masuk pool.

**K-33 Upah langsung.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan, upah harian dan borongan, THR, bonus, BPJS) × porsi biaya bersama dialokasikan ke produk menurut porsi jam orang produk (semua tahap) terhadap jumlah jam orang semua produk; tanpa faktor serap. Ketiga unit berbasis upah BULANAN, sehingga upah harian dan borongan engine (pos memo, yang **tidak** pernah memuat biaya shift tambahan) nol di semua bulan, dan biaya shift tambahan juga nol (K-22a).
Input: L2.E3.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN.

**K-34 Biaya produksi dan barang dalam proses.** Biaya produksi produk bulan itu = biaya bahan (K-27, ketiga bahan) + upah langsung (K-33) + energi proses (K-28) + overhead per produk (alokasi pool + bagian mengikuti kegiatan) − kredit produk ikutan (K-23a). Jumlah upah langsung + energi proses + overhead per produk disebut **biaya konversi diserap**; angka ini dasar akun BIAYA_DISERAP (O.2). Amortisasi aset kelolaan engine, beban hak ambil-atau-bayar, dan penambahan provisi **tidak** termasuk biaya produksi (K-37). Saldo akhir barang dalam proses (Rp) = biaya produksi bulan itu × hari barang dalam proses ÷ hari kalender bulan itu (ringan 1, tengah 1, berat 1,5, urea 0,5; jasa olah kosong, jadi nol). Biaya selesai = biaya produksi + WIP awal − WIP akhir (− varians, nol pada bulan BP).
Input: L3.PRD80.HARI_WIP_P (mengisi L2.E3.HARI_WIP; jangan mengisi L2.E3.HARI_WIP).
Saldo awal: L2.E3.SALDO_WIP.

**K-35 Barang jadi: rata-rata tertimbang bulanan.** Biaya per unit = (saldo barang jadi awal Rp + biaya selesai) ÷ (stok awal + volume produksi); nol bila pembaginya nol. Beban pokok produk = volume jual (semua kanal) × biaya per unit. Susut penyimpanan = unit dihapus × biaya per unit, dibebankan ke "Beban pokok – afkir dan kedaluwarsa". Saldo akhir = saldo awal + biaya selesai − beban pokok − susut. Biaya per unit ini juga dasar klaim subsidi (K-12).
Saldo awal: L2.E3.SALDO_JADI.

**K-36 Varians produksi.** Pada bulan BP varians nol.
Input: L2.E3.COGM_GL, L2.E3.COGM_KARTU, L2.E3.PAKAI_GL, L2.E3.SUSUT_UKUR, L3.PRD80.LOSS_UKUR_AKT (mengisi L2.E3.SUSUT_UKUR; semuanya kosong pada bulan BP).

**K-37 Beban pokok penjualan di laporan.** Jumlah beban pokok kelima produk (K-35) + beban kapasitas menganggur (K-31) + susut penyimpanan barang jadi (K-35) + beban pokok produk ikutan terjual (K-23b) + **beban aset kelolaan engine (K-39 langkah 4) + penambahan provisi pembongkaran (K-39a) + beban hak ambil-atau-bayar (K-39b langkah 5: pemakaian hak + bagian hangus)** + varians (nol) + blok yang tidak dipakai (nol). Ketiga pos tebal dibebankan langsung bulan itu, tidak lewat persediaan.

**K-38 Lingkup engine.** Paket hanya berisi engine E3: tidak ada penjualan internal, eliminasi, atau pembagian biaya bersama antar-engine (porsi biaya bersama = 1, porsi penjualan internal kosong). Kanal `c` engine dipakai bersama oleh lapis umum (piutang, DSO, cadangan kerugian, porsi kena PPN).

**K-39 Aset tetap yang dikelola engine: katalis dan turnaround.** Saldo aset ini terpisah dari register aset tetap lapis umum (K-60) dan tidak masuk pool penyusutan pabrik. Dua komponen, dihitung per bulan berurutan. Hak ambil-atau-bayar gas **bukan** bagian aset ini (K-39b).
1. **Katalis.** Amortisasi katalis = (saldo katalis awal + katalis dipasang bulan itu) × umpan gabungan diolah (K-10; tanpa umpan jasa olah) ÷ umur pakai katalis tersisa dalam umpan (diisi per bulan). Saldo akhir = awal + dipasang − amortisasi. Katalis baru dipasang Februari 45 M; katalis lama **tidak** dihapus saat penggantian.
2. **Turnaround.** Amortisasi turnaround = (saldo awal + biaya inspeksi besar dikapitalisasi bulan itu) ÷ bulan menuju turnaround berikutnya (diisi per bulan: 2 / 48 / 47). Saldo akhir = awal + dikapitalisasi − amortisasi − nilai tercatat inspeksi lama yang dihapus. Februari: dikapitalisasi 60 M dan dihapus 3 M; penghapusan dibebankan bulan itu juga. Bagian turnaround yang dibebankan (9 M) tidak masuk sini, tetapi ke pool 6 (K-29).
3. **Belanja** aset kelolaan engine bulan itu = katalis dipasang + turnaround dikapitalisasi. Dibayar tunai bulan itu (tanpa utang), disajikan di arus kas investasi (K-103), masuk dasar PPN masukan (K-81), tetapi tidak menimbulkan utang lain-lain.
4. **Beban** bulan itu = amortisasi katalis + amortisasi turnaround + inspeksi lama dihapus. Pos rinci L3.PRD80.DEPLESI_TOTAL. Seluruhnya beban pokok penjualan (K-37) dan bagian penyusutan total untuk EBITDA dan arus kas operasi (K-101, K-103).
5. Saldo aset kelolaan engine (neraca) = saldo awal + belanja (langkah 3) − beban (langkah 4) = jumlah saldo katalis dan turnaround (pos rinci L2.E3.SALDO_ASET_LAIN).

Input: L3.PRD80.KATALIS_PASANG, L3.PRD80.KAP_KATALIS, L3.PRD80.TA_BIAYA_KAP, L3.PRD80.SISA_BULAN_TA, L3.PRD80.TA_HAPUS_SISA (lewat belanja mengisi L2.E3.CAPEX_ASET_LAIN dan lewat beban mengisi L2.E3.DEPLESI_ASET_LAIN; jangan mengisi kedua sel itu).
Saldo awal: L2.E3.SALDO_ASET_LAIN (46 M), L3.PRD80.SALDO_KAT (40 M), L3.PRD80.SALDO_TA (6 M); kedua komponen berjumlah sama dengan saldo aset kelolaan engine.

**K-39a Provisi pembongkaran dan pemulihan lokasi, dan akresi.** Provisi yang dikelola engine (terpisah dari provisi umum lapis umum K-67).
- Estimasi nilai kini = estimasi biaya pembongkaran × faktor nilai kini (600 M × 0,25 = 150 M).
- Penambahan provisi bulan itu = max(0; estimasi nilai kini − saldo provisi **awal bulan**) ÷ bulan tersisa sampai pembongkaran (240). Dibebankan langsung ke beban pokok penjualan (K-37).
- Akresi bulan itu = saldo provisi **awal bulan** × tarif akresi per bulan (0,5%). Disajikan di beban keuangan (K-100), bukan beban pokok.
- Realisasi biaya pembongkaran (Maret 0,6 M) mengurangi saldo provisi; kas keluarnya masuk arus kas operasi lewat perubahan liabilitas modal kerja (K-103); tanpa PPN.
- Saldo akhir = saldo awal + penambahan + akresi − realisasi (pos rinci L2.E3.SALDO_PROVISI_LAIN). Masuk liabilitas modal kerja sebagai liabilitas operasi lain engine (K-96). Penambahan dan akresi nonkas.

Input: L3.PRD80.ESTIMASI_BONGKAR, L3.PRD80.FAKTOR_NK, L3.PRD80.SISA_BULAN_ARO (lewat penambahan mengisi L2.E3.BEBAN_PROVISI; jangan mengisi L2.E3.BEBAN_PROVISI), L3.PRD80.TARIF_AKRESI (lewat akresi mengisi L2.E3.AKRESI_LAIN; jangan mengisi L2.E3.AKRESI_LAIN), L3.PRD80.REALISASI_BONGKAR (mengisi L2.E3.REALISASI_PROVISI; jangan mengisi L2.E3.REALISASI_PROVISI).
Saldo awal: L2.E3.SALDO_PROVISI_LAIN (140 M).

**K-39b Hak ambil-atau-bayar gas (aset operasi).** Kontrak gas mewajibkan pembayaran atas volume minimum yang tidak diambil. Bagian yang masih dapat diambil kemudian dicatat sebagai uang muka (hak), yaitu aset operasi, bukan aset tetap dan bukan persediaan.
1. **Kekurangan volume.** Gas diambil = pemakaian gas umpan bulan itu (K-24; **hanya gas umpan**, gas bakar K-28 tidak ikut). Kekurangan = max(0; volume minimum harian 16.000 mmbtu × hari kalender × 90% − gas diambil). Di masukan ini kekurangan hanya terjadi di Februari.
2. **Pembayaran** ambil-atau-bayar = kekurangan × harga bahan gas umpan bulan itu (K-25). Pos rinci L3.PRD80.BAYAR_TOP. Dibayar tunai bulan itu tanpa menimbulkan utang; seluruhnya, termasuk bagian yang langsung hangus, masuk dasar PPN masukan bulan itu (K-81).
3. **Bagian hangus** = pembayaran × (1 − porsi yang masih dapat diambil kemudian, 80%).
4. **Pemakaian hak** = (saldo hak awal + pembayaran − bagian hangus) × gas susulan diambil bulan itu ÷ volume gas susulan yang masih dapat diambil (diisi per bulan; pembagi tanpa penjaga). Gas susulan diambil Januari 5.000 dan Maret 30.000 mmbtu; Februari kosong, jadi pemakaian nol.
5. **Beban** bulan itu = pemakaian hak + bagian hangus. Seluruhnya beban pokok penjualan (K-37) bulan itu, tidak lewat persediaan dan tidak masuk biaya produksi (K-34). Beban ini **bukan** penyusutan: tidak masuk penyusutan total dan tidak ditambahkan kembali di EBITDA (K-101).
6. **Saldo hak akhir** = saldo awal + pembayaran − pemakaian hak − bagian hangus. Masuk aset modal kerja sebagai aset operasi lain engine (K-95). Karena itu pembayaran dan pemakaiannya berada di arus kas **operasi** lewat perubahan aset modal kerja, bukan di investasi (K-103).

Input: L3.PRD80.MIN_GAS_HARIAN, L3.PRD80.MIN_GAS_PCT, L3.PRD80.PORSI_BISA_DIAMBIL, L3.PRD80.SISA_SUSULAN, L3.PRD80.PAKAI_SUSULAN (lewat langkah 2, 3, dan 4 mengisi L2.E3.BAYAR_HAK_BAHAN, L2.E3.HANGUS_HAK_BAHAN, dan L2.E3.PAKAI_HAK_BAHAN; jangan mengisi ketiga sel itu).
Saldo awal: L2.E3.SALDO_HAK_BAHAN (2 M), L3.PRD80.SALDO_TOP (2 M); keduanya hak yang sama dan harus sama besar, jangan dijumlah.

---

## F. Beban penjualan

**K-40† Pengiriman.** Volume jual (ton per kanal, sesudah skenario volume) × ongkos kirim per unit kanal itu. Ongkos kirim lapis umum kosong di masukan ini, jadi pengiriman nol; ongkos distribusi dihitung di engine (K-19). Tidak diindeks. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.KIRIM_UNIT.

**K-41 Komisi.** Pendapatan neto kanal × persen komisi kanal itu. Dibayar tunai di bulan yang sama, tanpa PPN masukan dan tanpa utang.
Input: L1.8.KOMISI_PCT.

**K-42 Promosi.** Dasar promosi × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.PROMOSI_DASAR.

**K-43 Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Pengiriman (nol) + komisi (nol) + promosi + listing (nol) + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL (truk tangki distribusi sampai dilepas Maret) + beban kerugian piutang (K-90) + **beban penjualan khusus engine** = beban distribusi (K-19) + beban penjualan produk ikutan (K-15). Beban penjualan khusus engine kena PPN masukan dan masuk utang lain-lain, tetapi tidak masuk akrual. Tidak ada biaya retur.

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

**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG, TIDAK_LANGSUNG, STAF_PABRIK, JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di PRD-80). Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52. Kebutuhan operator per unit (K-20) hanya dipakai cek jumlah orang (memo, O.1).
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = (jam orang di tahap berbasis JAM (K-22) × tarif jam harian + unit **keluar** tahap berbasis BORONG × tarif borongan yang berlaku) × indeks upah × (1 + skenario upah), yaitu upah harian dan borongan engine (K-33), **ditambah** biaya shift tambahan (K-22a); biaya shift tidak pernah termasuk upah harian dan borongan engine dan baru ditambahkan di sini. Di paket ini ketiga unit berbasis BULANAN dan tidak ada shift tambahan, jadi upah harian dan borongan **nol** di semua bulan; pekerja unit dibayar lewat gaji bulanan kelompok LANGSUNG.
Input: L2.E3.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN, L2.E3.TARIF_BORONG, L2.E3.TARIF_BORONG_PRODUK (kosong).

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok. Pada bulan pembayaran THR (nomor bulan kalender 1–12), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54 Bonus.** Sama dengan THR, memakai faktor bonus dan bulan bonus.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55 BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas. Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur. Iuran bagian karyawan dan potongan PPh 21 tidak dimodelkan terpisah. Iuran atas pekerja harian dan borongan tidak dihitung (lingkup model).
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan borongan bulan itu termasuk biaya shift, hanya LANGSUNG, nol di paket ini) × hari gaji belum dibayar ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum (tidak dialokasi ke pabrik) dan bersifat nonkas. Pembayaran pesangon mengurangi liabilitas dan kas. Pengukuran kembali (positif = liabilitas naik) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58 Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian/borongan + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
- LANGSUNG ke biaya produk (K-33);
- TIDAK_LANGSUNG ke pool 1;
- STAF_PABRIK ke pool 2;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60 Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil dari register aset (saldo per 31 Des 2026). Nilai ini sama dengan saldo pembuka neraca untuk aset itu.
Input: L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61 Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62 Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis. Aset dalam penyelesaian tidak disusutkan. Penyusutan per tujuan:
- PABRIK ke pool penyusutan pabrik (lalu ke persediaan, beban pokok, atau kapasitas menganggur);
- JUAL ke beban penjualan;
- UMUM ke beban umum.

Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63 Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka. Aset hak guna awal sama besar.
- Pada bulan mulai: aset hak guna dan liabilitas bertambah sebesar nilai itu, pembayaran pertama langsung mengurangi liabilitas, dan bunga bulan itu nol.
- Bulan berikutnya: bunga = saldo liabilitas akhir bulan lalu × tarif ÷ 12; liabilitas akhir = awal + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa, dengan tujuan yang sama seperti K-62.
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Nilai kini dihitung ulang setiap bulan dari pembayaran sewa yang diisi bulan itu; karena itu pembayaran sewa diisi sama setiap bulan sejak bulan mulai, dan penyusutan hak guna bulan itu = nilai kini tersebut ÷ masa sewa (mulai bulan mulai sewa). Satu sewa, gudang pupuk sewaan, bertujuan PABRIK dan mulai Februari, sehingga penyusutan hak gunanya masuk pool penyusutan pabrik (K-29). Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka biaya dibayar di muka diamortisasi garis lurus mulai Januari: cicilan bulanan = saldo pembuka ÷ masa manfaat yang diisi, atau ÷ sisa masa saldo awal bila sisa masa itu diisi (di sini kosong); cicilan tidak melebihi sisa saldo pembuka yang belum diamortisasi, sehingga berhenti saat saldo pembuka habis.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead pabrik tunai pool 4–10, termasuk bagian mengikuti kegiatan pool 4–6 (K-29a) dan perawatan turnaround yang dibebankan, + energi proses) bulan itu × hari akrual ÷ hari kalender. Pembelian bahan, beban penjualan khusus engine (K-19, K-15), belanja aset kelolaan engine, pembayaran ambil-atau-bayar, dan realisasi pembongkaran tidak masuk dasar akrual. Akrual tanpa PPN. Lihat juga K-92: hari akrual dan hari utang lain-lain adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
Input: L1.12.HARI_AKRUAL.

**K-67† Provisi umum.** Beban provisi disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian provisi mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian. Provisi umum kosong di PRD-80; provisi pembongkaran adalah provisi yang dikelola engine (K-39a) dan tidak lewat pos ini.
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68 Derivatif dan kas dibatasi.** Tidak dipakai di skenario dasar.
Input: L1.12.DERIVATIF_NW, L1.12.DERIVATIF_KAS, L1.12.PORSI_LINDUNG, L1.12.KAS_DIBATASI_LAIN.

---

## K. Pendanaan

**K-70 Pinjaman berjangka.** Pencairan menambah dan angsuran pokok (sesuai jadwal) mengurangi saldo pinjaman. Bunga bulan itu = saldo pinjaman **akhir bulan lalu** × suku bunga tahunan ÷ 12. Pencairan atau penarikan bulan itu belum berbunga. Bunga dibayar tunai bulan itu (tanpa utang bunga) dan disajikan di arus kas operasi; pencairan dan angsuran di pendanaan.
Input: L1.12.FASILITAS, L1.12.JENIS (= BERJANGKA), L1.12.CAIR, L1.12.ANGSURAN, L1.12.BUNGA_PCT.

**K-71† Rekening koran (revolver) dan kas minimum.** Ada satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver (+ efek kurs atas kas). Bila kas itu di bawah kas minimum, revolver ditarik sebesar kekurangannya, paling banyak sampai sisa plafon (plafon − saldo revolver akhir bulan lalu). Bila kas itu di atas kas minimum, kelebihannya dipakai melunasi revolver, paling banyak sebesar saldo revolver akhir bulan lalu. Bunga revolver mengikuti K-70 (dari saldo akhir bulan lalu). Penarikan dan pelunasan revolver masuk arus kas pendanaan. Di masukan ini kas sebelum revolver tidak pernah di bawah kas minimum (200 M) dan saldo rekening koran pembuka nol, jadi rekening koran tetap nol di ketiga bulan.
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

**K-72 Ekuitas.** Setoran modal menambah modal disetor dan kas (pendanaan). Dividen mengurangi saldo laba dan dibayar tunai di bulan yang sama (pendanaan), tanpa utang dividen. Saldo laba akhir = awal + laba bersih − dividen. Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu.
Input: L1.13.SETOR_MODAL, L1.13.DIVIDEN.

---

## L. Pajak

**K-80† PPN keluaran.** Terutang pada bulan penjualan. Dasar = pendapatan neto per kanal (setelah potongan dan klaim; kanal pemerintah termasuk klaim subsidi) × porsi kena PPN kanal itu, ditambah penjualan produk ikutan (K-15, seluruhnya kena PPN). Porsi kena PPN 1 di ketiga kanal. PPN keluaran = dasar × tarif PPN.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bahan (K-26) + dasar pembelian non-bahan + belanja modal aset tetap lapis umum + **belanja aset kelolaan engine** (K-39 langkah 3: katalis dipasang dan turnaround dikapitalisasi) + **pembayaran ambil-atau-bayar** bulan itu (K-39b langkah 2, termasuk bagian yang hangus). Dasar pembelian non-bahan (pos laporan "pembelian non-bahan kena PPN", juga dasar utang lain-lain K-92) = 14 pos beban umum tunai + overhead pabrik tunai pool 4–10 (bagian dasar **dan** bagian bertarif pool 4–6, termasuk perawatan turnaround yang dibebankan) + energi proses + pengiriman + promosi + listing + beban penjualan khusus engine (beban distribusi K-19 + beban penjualan produk ikutan K-15). Belanja aset kelolaan engine dan pembayaran ambil-atau-bayar menambah dasar PPN masukan tetapi tidak menimbulkan utang lain-lain dan tidak masuk dasar pembelian non-bahan. Amortisasi aset engine, pemakaian hak ambil-atau-bayar, provisi, akresi, dan realisasi pembongkaran tidak masuk dasar. PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan. Satu porsi berlaku untuk semua jenis pembelian.

Tidak masuk dasar PPN masukan: gaji, upah, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96); saldo lebih bayar tidak dipindah ke aset. Di masukan ini saldo Januari kurang bayar (disetor Februari), sedangkan saldo Februari dan Maret **lebih bayar** (negatif; tidak disetor dan dikompensasikan), karena PPN masukan atas belanja turnaround, katalis, dan ambil-atau-bayar.

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Jadi beban bulanan bisa negatif bila laba kumulatif turun. Koreksi fiskal positif menambah penghasilan kena pajak. Rugi fiskal awal adalah angka tetap untuk setahun.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96); tidak dipindah ke aset. Di masukan ini angsuran PPh 25 (25 M per bulan) melebihi beban pajak kini, sehingga saldo utang PPh **negatif** di ketiga bulan. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi; tidak ada liabilitas pajak tangguhan tersendiri. Di masukan ini kosong (nol).
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86 PPh final.** Tidak ada penghasilan final di PRD-80 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = pendapatan neto kanal bulan itu (K-14; kanal pemerintah termasuk klaim subsidi) × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. DSO: pembeli komersial 30, pemerintah penugasan 60, pelanggan jasa olah 30; satu DSO berlaku untuk bagian HET maupun bagian subsidi. Piutang termasuk PPN; penjualan produk ikutan tidak menimbulkan piutang. Cadangan kerugian kanal = saldo piutang kanal × persen cadangan. Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (disajikan di beban penjualan). Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91 Utang usaha bahan.** Saldo = pembelian bahan bulan itu × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92 Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.

**K-93 Uang muka.** Uang muka pelanggan (per kanal) dan uang muka pemasok diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Uang muka pelanggan tidak dikenai PPN dalam model.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Persediaan = saldo bahan (K-27) + barang dalam proses (K-34) + barang jadi (K-35) + persediaan produk ikutan (K-23b), dikurangi cadangan penurunan nilai (nol; uji nilai realisasi neto lapis khusus hanya memo, O.1). Katalis terpasang di unit bukan persediaan (K-39).

**K-95† Aset modal kerja.** (Piutang dana talangan tidak dipakai di PRD-80; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + **aset operasi lain engine (= saldo hak ambil-atau-bayar, K-39b langkah 6)** + piutang talangan (nol) + uang muka pemasok lapis umum (nol) + biaya dibayar di muka + PPh final dibayar di muka (nol). **PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96).

**K-96† Liabilitas modal kerja.** Utang usaha bahan + utang lain-lain + uang muka pelanggan (nol) + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi umum (nol) + liabilitas operasi lain engine (= saldo provisi pembongkaran, K-39a). Saldo PPN atau PPh yang lebih bayar masuk sebagai angka negatif dan mengurangi pos ini.

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-16)
- − Beban pokok penjualan (K-37)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset, input lain-lain, dikurangi beban provisi
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman + bunga sewa + akresi provisi pembongkaran (K-39a) − pendapatan bunga − laba selisih kurs
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap + penyusutan aset hak guna + beban aset kelolaan engine (K-39 langkah 4: amortisasi katalis dan turnaround, inspeksi lama dihapus; **tanpa** pemakaian dan bagian hangus ambil-atau-bayar, yang mengurangi EBITDA seperti beban pokok lain), yaitu **seluruh** penyusutan yang terjadi bulan itu, termasuk bagian yang masih melekat di persediaan. EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap + aset dalam penyelesaian + aset hak guna + saldo pajak tangguhan neto (**bertanda**, K-85; nol) + **saldo aset kelolaan engine** (K-39) + investasi dan kas dibatasi engine (nol) + kas dibatasi lain dan nilai wajar derivatif (nol, K-68).
- Jumlah liabilitas = liabilitas modal kerja (K-96, termasuk provisi pembongkaran) + pinjaman (berjangka dan revolver) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset
  - − kenaikan aset modal kerja (K-95, termasuk persediaan bahan, WIP, barang jadi, dan produk ikutan, piutang neto, biaya dibayar di muka, dan saldo hak ambil-atau-bayar; karena itu pembayaran ambil-atau-bayar berada di operasi)
  - \+ kenaikan liabilitas modal kerja (K-96, termasuk saldo PPN dan utang PPh bertanda serta provisi pembongkaran; karena itu realisasi pembongkaran berada di operasi)
  - \+ penyesuaian pengukuran kembali imbalan kerja (pos nonkas yang ikut mengubah liabilitas imbalan kerja)
  - − laba selisih kurs nonkas
  - − perubahan nilai wajar derivatif di laba rugi + kas derivatif

  Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal), dan pembayaran biaya dibayar di muka berada di operasi.
- **Investasi** = hasil pelepasan aset tetap − belanja modal aset tetap lapis umum (tanpa PPN) − belanja aset kelolaan engine (K-39 langkah 3, tanpa PPN; **tidak** termasuk pembayaran ambil-atau-bayar).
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

## O. Pos memo, isi akun TB laba rugi, dan definisi pos rinci

### O.1 Engine dan lapis khusus PRD-80 yang tidak memengaruhi laporan
Pos berikut adalah memo, analisis, atau cek, dan tidak masuk KUNCI kecuali yang tercantum di `POS-RINCI.csv`:
- di engine: tanda melalui tahap dan rendemen efektif, unit keluar tahap, susut per tahap, kapasitas unit per bulan (juga yang efektif), kebutuhan operator per unit, jam orang tersedia, tahap penentu (nama), harga bersih per unit, margin per unit dan margin kotor, bagian variabel beban pokok, upah variabel dan overhead variabel per produk, jam per shift dan kekurangan jam, nilai produk ikutan terbentuk, dan semua cek (rendemen, kapasitas, kapasitas unit, jam orang, kredit produk ikutan, mutasi bahan, barang jadi, dan produk ikutan, alokasi habis, neraca massa per tahap dan per rantai);
- di lapis 1: analisis biaya variabel dan tetap (kontribusi, titik impas, leverage operasi, batas aman) dan cek jumlah orang;
- di lapis khusus (semua memo):
  - cek kuota penugasan (volume kanal pemerintah tidak melebihi kuota) dan cek stok wajib (stok barang jadi akhir tidak di bawah stok wajib); keduanya hanya melapor, tidak mengubah volume;
  - susut dan suar bakar terhadap umpan = jumlah susut unit utama produk gabungan ÷ umpan gabungan diolah;
  - **penurunan nilai persediaan** menurut uji nilai realisasi neto = max(0; biaya per unit − harga komersial × (1 + skenario harga) × (1 − biaya jual 3%)) × stok barang jadi akhir, per produk, dan jumlahnya (FSLI penurunan nilai). Angka ini **tidak dibukukan**: cadangan penurunan nilai engine kosong (K-17), jadi tidak ada beban dan tidak ada cadangan di neraca;
  - **selisih kurs utang bahan** (FSLI) = utang usaha bahan akhir bulan lalu × porsi utang valas (60%) × perubahan kurs bulan itu terhadap bulan lalu (kurs pembuka 16.100). Angka ini **tidak dibukukan**: selisih kurs di laba rugi hanya timbul dari porsi valas lapis umum (K-09), yang kosong;
  - piutang subsidi (FSLI) = piutang kanal pemerintah × (klaim subsidi × volume kanal pemerintah) ÷ pendapatan kotor kanal pemerintah;
  - rasio per satuan umpan (umpan gabungan + umpan jasa olah): pendapatan, beban pokok, biaya umpan, energi dan utilitas, katalis dan bahan kimia (amortisasi katalis + biaya bahan kimia), konversi, kapasitas menganggur, kredit produk ikutan, turnaround, margin kotor; harga komersial rata-rata, selisih harga terhadap umpan, subsidi rata-rata, dan gas per ton produk. Semua nol bila pembaginya nol;
  - energi menurut model per jenis (memo untuk cek meter);
  - peta FSLI lain (persediaan bahan, WIP, produk, katalis; aset katalis, aset hak ambil-atau-bayar, aset turnaround; beban bahan, energi, katalis, konversi, turnaround; kapasitas menganggur; susut; kredit ikutan; pendapatan komersial, subsidi, jasa olah, produk ikutan; distribusi; lingkungan; provisi; akresi; piutang; utang). Peta FSLI hanya menjumlah ulang pos engine. Aset hak ambil-atau-bayar = saldo hak (K-39b langkah 6) apa adanya. Pembagian aset dan beban kelolaan engine per komponen (katalis, turnaround) membagi dengan jumlah komponen atau jumlah beban tanpa penjaga;
  - cek saldo aset kelolaan engine sama dengan katalis + turnaround, dan cek saldo hak bahan engine sama dengan saldo hak menurut lapis khusus (keduanya nol).

Cek lapis khusus yang merujuk data aktual (umpan menurut meter, susut terukur, amortisasi dan nilai buku menurut buku besar, penyisihan, selisih kurs, provisi, opname, persediaan buku tangki, volume tagihan umpan, energi menurut meter, pendapatan buku besar, subsidi menurut berita acara) kosong pada bulan BP dan tidak dinilai. Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP, atau hanya untuk memo dan cek): L3.PRD80.UMPAN_METER_AKT, L3.PRD80.AMORT_BUKU_AKT, L3.PRD80.ASET_BUKU_AKT, L3.PRD80.PENYISIHAN_AKT, L3.PRD80.SELISIH_KURS_AKT, L3.PRD80.PROVISI_AKT, L3.PRD80.OPNAME_AKT, L3.PRD80.PERS_TANGKI_AKT, L3.PRD80.UMPAN_TAGIHAN_AKT, L3.PRD80.ENERGI_METER_AKT, L3.PRD80.PDPT_GL_AKT, L3.PRD80.SUBSIDI_VERIF_AKT, L3.PRD80.BIAYA_JUAL_NRV, L3.PRD80.PORSI_VALAS_UTANG.

### O.2 Isi akun TB laba rugi
Saldo akun laba rugi di `tb_akhir.csv` (kunci `AKUN:<akun>`) = jumlah **kumulatif sejak Januari 2027** sampai bulan itu dari arus bulanan di bawah (tidak ada saldo pembuka akun laba rugi). Tanda: debit positif, kredit negatif. Akun beban dan akun pengurang pendapatan (potongan, klaim, retur) bersaldo debit; akun pendapatan bersaldo kredit (angka negatif). Akun laba rugi dicatat **menurut sifat biaya sebelum dikapitalisasi**: biaya yang sebagian masuk persediaan (gaji, BPJS, penyusutan, overhead, energi) dicatat penuh di akunnya. Bagian yang diserap ke produk bulan itu dikeluarkan lagi lewat akun pengurang BIAYA_DISERAP (kredit), lalu menjadi beban lewat akun HPP saat produk terjual; jadi biaya konversi tidak terhitung dua kali. Pembelian bahan tidak punya akun laba rugi (masuk persediaan bahan); biaya bahan hanya muncul lewat akun HPP. Paket hanya berisi satu engine, jadi tidak ada eliminasi.

Hubungan kontrol TB yang berlaku di ketiga bulan:
- jumlah semua akun neraca = nol (aset debit; liabilitas dan ekuitas kredit; saldo laba sudah memuat laba kumulatif);
- jumlah semua akun laba rugi = − laba bersih kumulatif sejak Januari **+ saldo akun IDLE**. IDLE satu-satunya akun reklasifikasi tanpa lawan di paket ini: overhead tetap yang tidak terserap sudah tercatat di akun menurut sifat (gaji, penyusutan, overhead) dan dicatat ulang di IDLE. Di Januari, saat IDLE nol, jumlah akun laba rugi persis minus laba bersih.

| Akun | Arus bulanan yang dijumlah |
|---|---|
| PENJUALAN | − pendapatan kotor semua produk dan kanal, termasuk kanal pemerintah pada HET + klaim subsidi dan jasa olah (K-10 s.d. K-14) |
| POTONGAN | potongan volume kanal komersial (K-11) |
| KLAIM | klaim mutu kanal komersial + koreksi verifikasi kanal pemerintah (K-11, K-12) |
| RETUR | nol |
| PDPT_SAMPINGAN | − penjualan belerang dan gas sisa, harga penuh (K-15) |
| HPP | beban pokok kelima produk (K-35; bahan dan biaya konversi yang melekat pada produk terjual, sesudah kredit produk ikutan), tanpa kapasitas menganggur, susut, produk ikutan, beban aset kelolaan engine, beban hak ambil-atau-bayar, dan provisi |
| BIAYA_DISERAP | **−** (upah langsung K-33 + energi proses K-28 + overhead per produk K-32, yaitu alokasi pool + bagian mengikuti kegiatan), dijumlah atas kelima produk termasuk jasa olah (K-34). Akun pengurang beban, bersaldo **kredit** (negatif). Menurut **produksi** bulan itu, bukan penjualan. Tidak termasuk bahan, kredit produk ikutan, kapasitas menganggur, beban aset kelolaan engine, beban hak, dan provisi |
| AFKIR | susut penyimpanan barang jadi (K-35) |
| IDLE | beban kapasitas menganggur (K-31; arusnya hanya di Februari); akun reklasifikasi, lihat hubungan kontrol di atas |
| VARIANS | nol |
| HPP_IKUTAN | beban pokok produk ikutan terjual (K-23b) |
| K3_DEPLESI | beban aset kelolaan engine (K-39 langkah 4: amortisasi katalis, amortisasi turnaround, inspeksi lama dihapus); **tidak** termasuk ambil-atau-bayar |
| K3_BEBAN_HAK_BAHAN | beban hak ambil-atau-bayar (K-39b langkah 5: pemakaian hak + bagian hangus) |
| K3_BEBAN_PROVISI | penambahan provisi pembongkaran (K-39a) |
| K3_AKRESI | akresi provisi pembongkaran (K-39a) |
| ENERGI | energi proses semua produk, tahap, dan jenis (K-28), penuh sebelum kapitalisasi |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | pool 4, 5, 6: bagian dasar **+** bagian mengikuti kegiatan (K-29, K-29a), penuh; pemeliharaan mesin termasuk perawatan turnaround yang dibebankan |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | pool 7–10 (K-29), penuh |
| GAJI_POKOK | gaji bulanan termasuk lembur, semua kelompok (K-51) |
| UPAH_HARIAN | upah harian dan borongan LANGSUNG termasuk biaya shift tambahan (K-52); nol di paket ini |
| THR, BONUS | akrual THR dan bonus semua kelompok (K-53, K-54), bukan pembayarannya |
| BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | iuran perusahaan per program, semua kelompok (K-55) |
| IMBALAN | beban imbalan kerja (K-57) |
| PENY | penyusutan aset tetap lapis umum semua tujuan (K-62); tidak termasuk amortisasi aset engine |
| PENY_ROU | penyusutan aset hak guna (K-64) |
| KIRIM, KOMISI, LISTING | nol (K-40, K-41, K-43) |
| PROMOSI | K-42 |
| CKPN_BEBAN | beban kerugian piutang (K-90) |
| JUAL_KHUSUS | beban distribusi (K-19) + beban penjualan produk ikutan (K-15) |
| GA_SEWA_KANTOR, GA_ATK, GA_PROFESIONAL (dan GA_ lain, nol) | beban umum tunai per pos (K-45) |
| AMORT_PREPAID | amortisasi biaya dibayar di muka (K-65) |
| JASA_MANAJEMEN | nol |
| LABA_JUAL_ASET | − laba pelepasan aset tetap (K-63); rugi pelepasan truk tangki Maret tampil positif |
| LAIN_LAIN | − pendapatan (beban) lain-lain input (K-100) |
| PROVISI_BEBAN | beban provisi umum (nol) |
| PDPT_BUNGA | − pendapatan bunga |
| BUNGA_BANK | bunga pinjaman berjangka dan rekening koran (K-70) |
| BUNGA_SEWA | bunga sewa (K-64) |
| PAJAK_KINI | beban pajak kini bulanan (K-83) |
| SELISIH_KURS, DERIVATIF_LR, PPH_FINAL, PAJAK_TANGGUHAN, BEBAN_NRV, K3_ROYALTI, K3_PDPT_PROGRES, akun K18_ | nol di masukan ini |

Akun neraca engine: K3_ASET_ENGINE = saldo aset kelolaan engine, katalis + turnaround saja (K-39), K3_HAK_BAHAN = saldo hak ambil-atau-bayar (K-39b; debit, terpisah dari K3_ASET_ENGINE), K3_PROVISI_ENGINE = − saldo provisi pembongkaran (K-39a), PERS_IKUTAN = saldo produk ikutan (K-23b), PERS_JADI = saldo barang jadi tanpa produk ikutan.

### O.3 Definisi pos rinci (`POS-RINCI.csv`)
Satuan "unit" di registry berarti ton (kelima produk, produk ikutan, dan umpan olah), mmbtu (gas umpan), atau satuan bahan kimia. Pos berindeks tahap ditulis untuk ketiga unit; produk yang tidak melalui suatu unit bernilai nol di sana. Setiap kalimat menyebut apa yang termasuk dan tidak.
- L2.E3.INPUT_STASIUN [p,s]: ton masuk unit per produk (K-21); termasuk massa yang nanti menjadi produk ikutan dan susut; nol di unit yang tidak dilalui; tidak termasuk umpan pelanggan sebagai bahan (jasa olah tetap punya ton masuk).
- L2.E3.VOL_PROD [p]: ton barang jadi keluar unit terakhir yang dilalui (K-23); termasuk jasa olah; tidak termasuk produk ikutan.
- L2.E3.JAM_MESIN [s]: jam mesin dibutuhkan per unit, semua produk (K-22); tidak dibatasi jam tersedia.
- L2.E3.JAM_TERSEDIA [s]: jam tersedia sesudah henti, termasuk hari henti turnaround (K-20); tanpa shift tambahan.
- L2.E3.UTIL_PENENTU: utilisasi tertinggi antarunit (K-22); tidak dibatasi 1 dan bukan faktor serap.
- L2.E3.JAM_MESIN_P [p]: jam mesin produk, jumlah atas unit yang dilalui (K-22).
- L2.E3.JAM_ORANG_P [p]: jam orang produk, jumlah atas unit yang dilalui (K-22).
- L2.E3.VOL_IKUTAN [b]: ton produk ikutan terbentuk di unit utama bulan itu (K-23a); tidak termasuk stok awal.
- L2.E3.KREDIT_IKUTAN [p]: nilai NRV produk ikutan asal produk itu (kedua produk ikutan, K-23a); nol untuk urea dan jasa olah; bukan pendapatan produk ikutan.
- L2.E3.VOL_JUAL_IKUTAN [b]: ton produk ikutan terjual (K-23b).
- L2.E3.PDPT_IKUTAN [b]: penjualan produk ikutan pada harga penuh (K-15); tidak dikurangi biaya penjualan, tanpa PPN.
- L2.E3.HPP_IKUTAN [b]: beban pokok produk ikutan terjual pada nilai rata-rata (K-23b); tidak termasuk biaya penjualan produk ikutan.
- L2.E3.SALDO_IKUTAN [b]: saldo Rp persediaan produk ikutan akhir bulan (K-23b).
- L2.E3.PAKAI_M [m]: pemakaian per bahan semua produk (K-24): ton umpan olah, mmbtu gas umpan, satuan bahan kimia; sudah dikurangi porsi olah ulang; tidak termasuk umpan pelanggan jasa olah, gas bakar, dan katalis terpasang di unit (K-39).
- L2.E3.HARGA_BAHAN [m]: harga beli per satuan sesudah kurs dan skenario (K-25); bukan harga rata-rata.
- L2.E3.BELI_RP [m]: nilai pembelian bahan tanpa PPN (K-26); tidak termasuk pembayaran ambil-atau-bayar (K-39b).
- L2.E3.HARGA_RATA [m]: harga rata-rata tertimbang bulan itu (K-27).
- L2.E3.SALDO_BAHAN [m]: saldo Rp persediaan bahan akhir bulan (K-27).
- L2.E3.BIAYA_BAHAN [p,m]: pemakaian produk × bahan × harga rata-rata (K-24, K-27); nol untuk pasangan yang tidak memakai bahan itu; tidak termasuk energi dan amortisasi katalis.
- L2.E3.ENERGI [p]: energi proses produk (gas bakar pada harga dolar × kurs tanpa indeks; listrik dan uap sesudah indeks inflasi; K-28); tidak termasuk pool listrik pabrik dan gas umpan.
- L2.E3.UPAH_PRODUK [p]: seluruh biaya SDM LANGSUNG yang dialokasi ke produk menurut jam orang (K-33); termasuk gaji, THR, bonus, dan BPJS kelompok LANGSUNG; upah harian, borongan, dan biaya shift tambahan nol.
- L2.E3.OVH_GERAK [p]: jumlah ketiga bagian mengikuti kegiatan (listrik, air, pemeliharaan mesin) yang dibebankan ke produk menurut jam mesin (K-29a); tidak termasuk bagian dasar pool.
- L2.E3.FAKTOR_SERAP: min(1; utilisasi penentu ÷ kapasitas normal) (K-31).
- L2.E3.IDLE: beban kapasitas menganggur (K-31); tidak termasuk amortisasi turnaround.
- L2.E3.OVH_PRODUK [p]: alokasi sepuluh pool (variabel + tetap terserap) + bagian mengikuti kegiatan (K-32); tidak termasuk energi proses, upah langsung, kapasitas menganggur, beban aset kelolaan engine, dan beban hak ambil-atau-bayar.
- L2.E3.BIAYA_PROD [p]: biaya produksi bulan itu sesudah dikurangi kredit produk ikutan (K-34); tidak termasuk WIP awal, beban aset kelolaan engine, beban hak ambil-atau-bayar, dan provisi.
- L2.E3.SALDO_WIP [p]: saldo Rp barang dalam proses akhir bulan (K-34).
- L2.E3.HPP_UNIT [p]: biaya rata-rata per ton barang jadi (K-35); juga dasar klaim subsidi.
- L2.E3.HPP [p]: beban pokok produk terjual (K-35); tidak termasuk susut, kapasitas menganggur, produk ikutan, beban aset kelolaan engine, beban hak ambil-atau-bayar, dan provisi.
- L2.E3.AFKIR [p]: susut penyimpanan barang jadi dalam Rp (K-35).
- L2.E3.SALDO_JADI [p]: saldo Rp barang jadi akhir bulan (K-35); tanpa produk ikutan.
- L2.E3.PDPT_NETO [p,c]: pendapatan neto sesudah potongan dan klaim (K-14); termasuk klaim subsidi di kanal pemerintah; tanpa PPN; tidak termasuk produk ikutan; nol untuk pasangan tanpa volume.
- L2.E3.SALDO_ASET_LAIN: saldo aset kelolaan engine akhir bulan = katalis + turnaround (K-39 langkah 5); tidak termasuk hak ambil-atau-bayar (K-39b) dan aset tetap lapis umum.
- L2.E3.SALDO_PROVISI_LAIN: saldo provisi pembongkaran akhir bulan (K-39a); tidak termasuk provisi umum lapis umum.
- L3.PRD80.UMPAN_OLAH: umpan gabungan diolah bulan itu (K-10); tidak termasuk umpan pelanggan jasa olah; bukan pemakaian bahan umpan.
- L3.PRD80.BOBOT_RSV [p]: bobot nilai jual relatif terhadap massa = NRV di titik pisah produk ÷ rata-rata NRV tertimbang ton masuk unit (K-24); tonnya sebelum dikurangi porsi olah ulang; urea dan jasa olah 1; bukan bobot unit utama.
- L3.PRD80.SUBSIDI_TON [p]: klaim subsidi per ton sebelum koreksi verifikasi (K-12); nol untuk produk tanpa HET.
- L3.PRD80.BAYAR_TOP: pembayaran ambil-atau-bayar bulan itu (K-39b langkah 2); termasuk bagian yang hangus; tanpa PPN; bukan belanja aset kelolaan engine; hanya bagian hangusnya yang langsung menjadi beban bulan itu.
- L3.PRD80.DEPLESI_TOTAL: beban aset kelolaan engine bulan itu = amortisasi katalis + amortisasi turnaround + inspeksi lama dihapus (K-39 langkah 4); tidak termasuk pemakaian dan bagian hangus ambil-atau-bayar (K-39b) dan perawatan turnaround yang dibebankan lewat pool.
- L3.PRD80.BEBAN_DIST [c]: beban distribusi per kanal (K-19); tidak termasuk beban penjualan produk ikutan dan ongkos kirim lapis umum.

---

## P. Anggota dimensi, atribut, dan pembagi

**(a) Dimensi, anggota, dan atribut yang dipakai masukan.** Lingkup `E3` di `anggota.csv` (nama dicocokkan tanpa beda huruf besar; tulis persis):
- produk `p`, **berurutan**: `produk ringan`, `produk tengah`, `produk berat`, `pupuk urea`, `jasa olah umpan pelanggan` (semuanya ton). Nama `jasa olah umpan pelanggan` dirujuk lapis khusus (umpan gabungan, tarif olah).
- kanal `c`: `pembeli komersial`, `pemerintah penugasan`, `pelanggan jasa olah`. Dua yang pertama dirujuk langsung lapis khusus (harga, potongan, klaim, kuota). Kanal ini juga kanal lapis umum (piutang, DSO, cadangan kerugian, porsi kena PPN).
- tahap `s`, **berurutan dari hulu**: `unit proses utama`, `blending dan tangki penerima`, `unit amonia dan urea`. Urutan menentukan alur massa (K-21). Atribut `L2.E3.BASIS_UPAH` = `BULANAN` untuk ketiganya (kolom atribut `anggota.csv` dan juga `isian.csv`, nilai sama). Nama unit utama dan unit pupuk dirujuk langsung lapis khusus.
- tanda rute `L2.E3.TIDAK_LEWAT` (teks `YA`) lima pasangan: produk ringan, tengah, berat, dan jasa olah × unit amonia dan urea; pupuk urea × unit proses utama. Pasangan tanpa isian berarti dilalui.
- bahan `m`: `umpan olah` (ton), `gas umpan` (mmbtu), `katalis dan bahan kimia penolong` (satuan bahan); ketiganya dirujuk langsung lapis khusus.
- produk ikutan `b`: `belerang`, `gas sisa terjual` (ton).
- energi `j`: `gas bakar proses` (mmbtu), `listrik dan uap beli` (kWh); dirujuk langsung lapis khusus.
- pool `g`, **sepuluh dan berurutan** seperti tabel K-29: `SDM tidak langsung`, `staf pabrik`, `penyusutan pabrik`, `listrik pabrik`, `air dan utilitas`, `pemeliharaan mesin`, `pemeliharaan bangunan`, `rumah tangga pabrik`, `mutu dan sanitasi`, `asuransi pabrik`. Porsi variabel pool (K-30) dibaca menurut nama ini.

Lingkup `L1`:
- kelompok SDM `k`: `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM`;
- tujuan `u`: `PABRIK`, `JUAL`, `UMUM`;
- departemen `d`: `keuangan dan umum` (satu departemen);
- aset `a` dengan atribut `L1.11.TUJUAN`: `peralatan kilang dan pabrik pupuk` (PABRIK), `tangki timbun baru` (PABRIK; belanja Januari dan Februari, siap pakai Februari), `truk tangki distribusi` (JUAL; dilepas Maret), `peralatan kantor` (UMUM). Tujuan juga diisi di `isian.csv`;
- sewa `l` dengan atribut `L1.12.TUJUAN_SEWA`: `gudang pupuk sewaan` (PABRIK; mulai Februari);
- fasilitas `f` dengan atribut `L1.12.JENIS`: `kredit investasi` (BERJANGKA), `rekening koran` (REVOLVER).

Dimensi lain (kemasan beredar `q`, peta GL `n`) tidak punya anggota; blok yang memakainya netral.
Daftar dimensi (tidak diisi nilai, anggotanya dari `anggota.csv`): L2.E3.PRODUK, L2.E3.KANAL, L2.E3.STASIUN, L2.E3.BAHAN, L2.E3.IKUTAN, L2.E3.JENIS_ENERGI, L2.E3.POOL, dan dimensi lapis khusus yang mengisinya L3.PRD80.PRODUK, L3.PRD80.KANAL, L3.PRD80.STASIUN, L3.PRD80.BAHAN, L3.PRD80.IKUTAN, L3.PRD80.JENIS_ENERGI.

Isian teks di `isian.csv` (bukan angka): status bulan `BP`, basis upah, tanda rute `YA`, tujuan aset dan sewa, jenis fasilitas, dan bulan (`2022-01` dan seterusnya) untuk tanggal register, bulan siap pakai, bulan lepas, dan bulan mulai sewa. HET yang **kosong** (bukan nol) untuk produk ringan, berat, dan jasa olah menandai produk tanpa harga kanal pemerintah (K-12).

**(b) Pembagi yang bisa nol pada masukan ini dan perlakuannya.**
- Harga rata-rata bahan, nilai rata-rata produk ikutan, dan biaya rata-rata barang jadi: nol bila (stok awal + masuk bulan itu) nol (K-27, K-23b, K-35). Pada masukan ini tidak terjadi (gas umpan dan gas sisa berstok awal nol tetapi selalu ada pembelian atau produk terbentuk; jasa olah berstok nol tetapi selalu berproduksi).
- Bobot nilai jual relatif: nol bila nilai jual relatif ketiga produk gabungan nol (K-24); harga kanal pemerintah dan porsi subsidi: nol bila HET kosong atau harga kanal pemerintah nol (K-12). Utilisasi: nol bila jam tersedia nol. Tidak terjadi.
- Alokasi pool dan bagian mengikuti kegiatan: bila jumlah basis atas semua produk nol, alokasi nol dan pool masuk beban kapasitas menganggur (K-31, K-32). Tidak terjadi.
- **Tanpa penjaga** (nol akan membuat mesin galat, bukan nol): utilisasi kapasitas normal (K-31), jumlah jam orang semua produk (K-33), hasil kali rendemen efektif hilir (K-21), hari kalender, umur pakai katalis tersisa dan bulan menuju turnaround berikutnya (K-39; keduanya harus diisi setiap bulan), volume gas susulan yang masih dapat diambil (K-39b langkah 4; diisi setiap bulan **walaupun** gas susulan diambil kosong, seperti Februari), dan bulan tersisa sampai pembongkaran (K-39a). Pada masukan ini semuanya positif.
- Pos memo FSLI pembagian per komponen aset engine dan rasio per satuan umpan: lihat O.1; nol bila pembagi dijaga, galat bila tidak (tidak terjadi).
- Bulan terakhir (Maret 2027) memakai nilai bulan itu sendiri untuk "bulan berikut" (K-03): target stok barang jadi, bahan, dan produk ikutan.
