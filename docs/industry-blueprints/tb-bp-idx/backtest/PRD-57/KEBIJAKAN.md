# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-57 (operator blok hulu minyak dan gas: minyak mentah dan gas bumi, bagi hasil biaya pulih dan gross split)

Paket: lapis 1 umum, engine E3 (konversi rendemen: satuan masuk, rendemen per tahap), lapis khusus PRD-57 (produksi lapangan dan hak partisipasi, hak kontraktor menurut bagi hasil biaya pulih dan gross split, lifting per jalur dengan over dan underlifting, harga acuan dolar dan pengurang pasar domestik, royalti porsi gross split, fasilitas angkat dan pengolahan, aset minyak dan gas dengan deplesi satuan produksi, provisi pembongkaran, tagihan mitra operasi bersama).
Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, dan BP-SKEMA §1–§3.

Dokumen ini menjelaskan cara templat **dimaksudkan** menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03, PRD-01, PRD-11, dan PRD-45 (registry lapis umum, engine E3, dan antarmuka paket ini identik dengan PRD-11 dan PRD-45); kebijakan yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, dan untuk yang bertanda itu jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus engine E3 dan PRD-57. Masukan (`masukan/`) sudah ditetapkan; kebijakan ini menerangkan cara menghitung dari masukan itu.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan alami produk: minyak mentah dalam **bbl**, gas bumi dalam **mmbtu**; cadangan, deplesi per boe, dan provisi per boe dalam **boe** (barel setara minyak); laju produksi per hari; harga acuan dalam USD per satuan alami; bahan kimia dan jasa angkat dalam satuannya sendiri; listrik dalam kWh. Harga dan tarif per satuan berarti per satuan alami (atau per satuan bahan, per kWh, per jam, per hari rig). Volume dan jam boleh pecahan. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga jual, harga bahan, dan tarif jasa adalah harga **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03 Nilai bulan berikut di bulan terakhir.** Beberapa target stok memakai arus bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral).

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur. Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan (mis. Minggu).
Input: L1.1.HARI_LIBUR.

**K-06 Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians produksi dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah yang diisi di Januari sudah berlaku penuh di Januari. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), semua pool overhead tunai dasar termasuk perawatan besar yang dibebankan dan tarif pool (K-29, K-29a), dan harga energi proses (listrik dan gas bakar, K-28).
- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian dan tarif borongan (K-52; tidak terpakai di paket ini).
- Tidak diindeks inflasi (nilai nominal bulan itu): harga acuan dolar dan harga domestik (harga acuan gas punya eskalasi sendiri, K-13), kurs, harga bahan kimia dan tarif jasa angkat, biaya pulih, belanja aset minyak dan gas (eksplorasi, rig, material sumur, fasilitas), perawatan besar yang dikapitalisasi, estimasi pembongkaran dan realisasinya, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: produksi lapangan (SKEN_VOL; lewat hak ikut menggerakkan lifting, royalti, deplesi, dan provisi, tetapi tidak dikalikan dua kali pada lifting, K-12); harga jual engine dan harga acuan rupiah untuk pemulihan biaya dan royalti (SKEN_HARGA); harga bahan kimia dan tarif jasa angkat (SKEN_BAHAN); harga energi proses dan pool listrik pabrik, bagian dasar maupun bagian bertarif (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, dan tarif borongan (SKEN_UPAH).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Harga acuan minyak dan gas diisi dalam USD dan dikonversi dengan kurs bulan itu (16.200, sama ketiga bulan; K-13). Harga bahan dalam USD kosong. Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas diisi; di masukan ini semua porsi valas kosong, jadi tidak ada selisih kurs walaupun kurs diisi.
Input: L1.1.KURS, L2.E3.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

## B. Produksi lapangan, hak kontraktor, lifting, pendapatan, dan royalti (engine E3 dan lapis khusus PRD-57)

Urutan hitung bagian ini per bulan: produksi lapangan → produksi bagian entitas (K-10) → hak kontraktor (K-11) → lifting per jalur (K-12) → harga dan pengurang pasar domestik (K-13, K-14) → pendapatan neto (K-15) → penyesuaian hak lifting (K-16). Semua volume minyak dalam bbl dan gas dalam mmbtu (K-01). Hak, lifting, dan harga **tidak** bergantung pada stok atau biaya, jadi bagian B bisa dihitung lebih dahulu untuk ketiga bulan.

**K-10 Produksi lapangan, bagian entitas, dan boe.**
- Indeks penurunan produksi per produk bulan t = hasil kali (1 + perubahan produksi alami per bulan) dari Januari 2027 sampai dan **termasuk** bulan t (cara sama dengan indeks inflasi K-07). Perubahan diisi negatif untuk penurunan: minyak −1,5%, gas −1% per bulan; jadi Januari sudah memuat satu bulan penurunan (minyak 0,985; Februari 0,985²; Maret 0,985³).
- Produksi lapangan (seluruh peserta) bulan itu = (laju awal per hari × indeks penurunan + tambahan laju dari sumur baru dan workover bulan itu) × **hari kalender** bulan itu × (1 + skenario volume). Hari kalender, bukan hari kerja (lapangan bekerja setiap hari). Tambahan laju tidak ikut diturunkan indeks; ia diisi per bulan (minyak 150 dan 400 bbl per hari di Februari dan Maret; gas 1.500 mmbtu per hari di Maret).
- Produksi bagian entitas = produksi lapangan × hak partisipasi (60%). Pos rinci L3.PRD57.PRODUKSI_ENT.
- Produksi bagian entitas dalam boe = produksi bagian entitas ÷ satuan alami per boe (minyak 1 bbl per boe; gas 5,8 mmbtu per boe); nol bila satuan per boe nol. Pos rinci L3.PRD57.PRODUKSI_BOE. Jumlah boe kedua produk dipakai deplesi dan provisi (K-39, K-39a).

Input: L3.PRD57.LAJU_AWAL, L3.PRD57.TAMBAH_LAJU, L3.PRD57.TURUN_BULANAN, L3.PRD57.HAK_PARTISIPASI, L3.PRD57.KONV_BOE.

**K-11 Hak kontraktor atas produksi (entitlement).** Dihitung per produk atas produksi bagian entitas (K-10), dalam satuan alami. Wilayah kerja memakai dua skema sekaligus, ditimbang dengan porsi produksi di bawah skema gross split (30%).
- **Skema bagi hasil biaya pulih:**
  - volume tahap pertama = porsi tahap pertama (10%) × produksi bagian entitas;
  - volume pemulihan biaya = nilai **terkecil** dari (a) biaya yang dapat dipulihkan bulan itu (Rp, satu angka untuk blok) × porsi biaya pulih produk itu ÷ harga acuan rupiah produk itu (K-13; nol bila harga acuan rupiah nol) dan (b) batas pemulihan (90%) × (produksi bagian entitas − volume tahap pertama). Porsi biaya pulih: minyak 60%, gas 40%. Pada masukan ini batas (b) tidak pernah mengikat. Pos rinci L3.PRD57.PULIH_VOL;
  - volume ekuitas (sisa untuk dibagi) = max(0; produksi bagian entitas − volume tahap pertama − volume pemulihan biaya);
  - hak skema bagi hasil = volume pemulihan biaya + bagian kontraktor atas tahap pertama (30%) × volume tahap pertama + bagian kontraktor atas ekuitas (30%) × volume ekuitas.
- **Skema gross split:** hak = (bagian dasar + komponen variabel dan progresif) × produksi bagian entitas. Bagian dasar minyak 43% dan gas 48%; komponen minyak 5% dan gas 7%.
- **Hak kontraktor** = (1 − porsi gross split) × hak skema bagi hasil + porsi gross split × hak skema gross split. Pos rinci L3.PRD57.HAK_VOL. (Memo: hak terhadap produksi = hak ÷ produksi bagian entitas, nol bila produksi nol; sekitar 48–53%.)

Input: L3.PRD57.BIAYA_PULIH_RP, L3.PRD57.ALOK_PULIH, L3.PRD57.BATAS_PULIH_PCT, L3.PRD57.FTP_PCT, L3.PRD57.BAGIAN_KONTR_FTP, L3.PRD57.BAGIAN_KONTR_EKUITAS, L3.PRD57.BAGIAN_DASAR_GS, L3.PRD57.KOMPONEN_GS, L3.PRD57.BOBOT_GS.

**K-12 Lifting per jalur (volume jual).** Volume yang benar-benar diangkat dan diserahkan ke jalur c bulan itu = hak kontraktor produk × porsi hak yang dijual ke jalur itu × (1 + penyimpangan lifting jalur itu). Penyimpangan positif = overlifting (diangkat lebih dari hak), negatif = underlifting; penyimpangan diisi per **jalur** per bulan dan berlaku untuk produk apa pun di jalur itu. Porsi jalur: minyak 100% ke pembeli minyak mentah; gas 70% ke pembeli gas pipa dan 30% ke kargo LNG. Lifting inilah volume jual engine (pos rinci L2.E3.VOL_JUAL_BP), dasar pendapatan kotor, piutang, beban pokok, dan rencana produksi engine (K-23).
Skenario volume sudah termasuk di produksi lapangan (K-10), sehingga **tidak** dikalikan lagi di lifting (volume sebelum skenario = lifting ÷ (1 + skenario volume), lalu engine mengalikan kembali; hasil bersihnya sama dengan rumus di atas).
Input: L3.PRD57.SHARE_KANAL, L3.PRD57.DEV_LIFT (lewat lifting mengisi L2.E3.VOL_JUAL; jangan mengisi L2.E3.VOL_JUAL).

**K-13 Harga realisasi dan harga acuan rupiah.**
- Indeks eskalasi harga per produk = hasil kali (1 + eskalasi harga per bulan) dari Januari sampai dan termasuk bulan itu (gas 0,3% per bulan; minyak kosong, jadi indeks 1). Harga acuan dolar minyak diisi per bulan (72 / 75 / 74), gas tetap 6,5.
- Harga realisasi per produk × jalur (Rp per satuan alami, tanpa PPN) = harga acuan dolar × indeks eskalasi × kurs bulan itu × (1 + premi atau diskon jalur). Premi: minyak di pembeli minyak mentah −1,5%; gas di kargo LNG +8%; gas pipa tepat harga acuan. Harga realisasi adalah harga jual engine; harga jual sesudah skenario = harga realisasi × (1 + skenario harga). Pos rinci L3.PRD57.HARGA_REAL.
- Harga acuan rupiah per produk = harga acuan dolar × indeks eskalasi × kurs × (1 + skenario harga), **tanpa** premi jalur. Dipakai volume pemulihan biaya (K-11) dan royalti (K-18).

Input: L3.PRD57.HARGA_REF_USD, L3.PRD57.ESK_HARGA, L3.PRD57.PREMI_KANAL (lewat harga realisasi mengisi L2.E3.HARGA; jangan mengisi L2.E3.HARGA), L1.1.KURS.

**K-14 Pengurang kewajiban pasar domestik (DMO).** Persen pengurang per produk = porsi DMO (25%) × max(0; 1 − harga domestik dolar ÷ (harga acuan dolar × indeks eskalasi)); nol bila harga acuan dolar × indeks nol. Persen ini dicatat sebagai **klaim pelanggan** engine: klaim = pendapatan kotor × persen pengurang, mengurangi pendapatan neto (dan dasar PPN, di sini nol). Persen yang sama berlaku untuk **semua jalur** produk itu, termasuk kargo LNG dan gas pipa (lihat celah di catatan penulis). Minyak Januari = 25% × (1 − 60 ÷ 72).
Input: L3.PRD57.DMO_PCT, L3.PRD57.HARGA_DOMESTIK_USD (lewat pengurang mengisi L2.E3.KLAIM_PCT; jangan mengisi L2.E3.KLAIM_PCT).

**K-15 Pendapatan kotor dan neto.** Pendapatan kotor per produk × jalur = lifting (K-12) × harga jual sesudah skenario (K-13). Potongan dagang dan retur kosong (nol). Pendapatan neto = kotor − potongan − klaim DMO (K-14) − retur = kotor × (1 − persen DMO). Pos rinci L2.E3.PDPT_NETO. Pendapatan neto per jalur (jumlah atas produk) adalah dasar piutang (K-90); penyesuaian hak (K-16) **tidak** masuk dasar piutang.
Input: L2.E3.DISKON_PCT, L2.E3.RETUR_PCT (keduanya kosong).

**K-16 Penyesuaian hak lifting (over dan underlifting).** Pendapatan diakui menurut **hak** (metode entitlement), bukan menurut volume yang diangkat. Selisihnya dicatat lewat blok "kontrak menurut progres" engine:
- Nilai hak per jalur = jumlah atas produk dari (hak kontraktor × porsi jalur × harga jual sesudah skenario × faktor neto), dengan faktor neto = (1 − potongan) × (1 − retur) − persen DMO = 1 − persen DMO. Artinya nilai hak memakai harga dan pengurang DMO yang sama dengan lifting, tetapi volume **tanpa** penyimpangan lifting. Pos rinci L3.PRD57.NILAI_HAK. Porsi hak yang diakui = 1 (100%) setiap bulan.
- Penyesuaian hak bulan itu per jalur = nilai hak − pendapatan neto jalur itu (K-15). Underlifting memberi angka positif (pendapatan tambahan), overlifting negatif (pengurang pendapatan). Pos rinci L2.E3.PDPT_PROGRES. Penyesuaian ini masuk pendapatan bersih, **tidak** menimbulkan piutang, PPN, atau kas.
- Posisi per jalur dibawa dari bulan ke bulan: posisi neto = saldo aset kontrak bulan lalu − saldo liabilitas kontrak bulan lalu + penyesuaian bulan itu. Bila positif, seluruhnya menjadi **aset kontrak** (piutang underlifting) dan liabilitas kontrak jalur itu nol; bila negatif, nilai mutlaknya menjadi **liabilitas kontrak** (liabilitas overlifting) dan aset kontrak nol. Jadi satu jalur tidak pernah punya keduanya sekaligus. Saldo pembuka semuanya nol. Pos rinci L2.E3.SALDO_ASET_KONTRAK dan L2.E3.SALDO_LIAB_KONTRAK.
- Aset kontrak masuk aset modal kerja (K-95); liabilitas kontrak masuk liabilitas operasi lain engine (K-96). Perubahannya masuk arus kas operasi.

Input: L3.PRD57.SHARE_KANAL, L3.PRD57.DEV_LIFT (lewat nilai hak dan porsi hak mengisi L2.E3.NILAI_KONTRAK dan L2.E3.PCT_SELESAI; jangan mengisi keduanya).
Saldo awal (nol): L2.E3.SALDO_ASET_KONTRAK, L2.E3.SALDO_LIAB_KONTRAK.

**K-17 Pendapatan total.** Pendapatan bersih di laporan = jumlah atas jalur dari (pendapatan neto + penyesuaian hak) = jumlah nilai hak ketiga jalur. Tidak ada produk ikutan (kondensat tidak dimodelkan; K-23a) dan tidak ada penjualan internal (porsi penjualan internal kosong), jadi tidak ada penjualan sampingan dan tidak ada eliminasi.
Input: L2.E3.PORSI_INTERNAL (kosong).

**K-18 Royalti, pungutan, dan utang royalti.** Hanya porsi produksi di bawah rezim non-bagi-hasil (30%) yang membayar royalti dan pungutan.
- Beban royalti dan pungutan bulan itu = jumlah atas produk dari (tarif royalti + tarif pungutan) × porsi rezim non-bagi-hasil × **hak kontraktor** (K-11, bukan lifting) × harga acuan rupiah (K-13, termasuk skenario harga, tanpa premi jalur dan tanpa pengurang DMO). Tarif: minyak 4% + 1%, gas 3% + 1%. Pos rinci L3.PRD57.ROYALTI_BULAN.
- Royalti adalah beban pokok penjualan bulan itu (K-37), bukan biaya produksi: tidak masuk persediaan dan tidak dikenai PPN.
- Saldo utang royalti akhir bulan = beban royalti **bulan itu** × hari bayar royalti (30) ÷ hari kalender bulan itu (tidak ditambah saldo bulan lalu; di Februari 30 ÷ 28 > 1). Selisih saldo awal + beban − saldo akhir dianggap disetor tunai bulan itu, di arus kas operasi lewat perubahan liabilitas modal kerja (K-96, K-103).

Input: L3.PRD57.TARIF_ROYALTI, L3.PRD57.TARIF_PUNGUTAN, L3.PRD57.REZIM_NON_BH (lewat royalti mengisi L2.E3.BEBAN_ROYALTI; jangan mengisi L2.E3.BEBAN_ROYALTI), L3.PRD57.HARI_BAYAR_ROY (mengisi L2.E3.HARI_BAYAR_ROYALTI; jangan mengisi L2.E3.HARI_BAYAR_ROYALTI).
Saldo awal: L2.E3.SALDO_UTANG_ROYALTI.

**K-19 Ambil-atau-bayar gas pipa (memo; tidak membukukan apa pun).** Gas terserah ke pembeli pipa = lifting gas ke pembeli gas pipa (K-12). Kekurangan serah = max(0; volume kontrak harian × hari kalender × persentase ambil-atau-bayar (90%) − gas terserah). Tagihan ambil-atau-bayar = kekurangan serah × harga jual gas pipa sesudah skenario (K-13, sebelum pengurang DMO). Saldo liabilitas ambil-atau-bayar menurut model = saldo bulan lalu + tagihan − (gas susulan diambil + gas susulan kedaluwarsa) × harga jual gas pipa. Semua ini hanya memo dan cek: liabilitas di neraca adalah **uang muka pelanggan** jalur gas pipa yang diisi di lapis umum (K-93). Pada masukan ini uang muka pelanggan diisi sama dengan saldo model, sehingga cek selisihnya nol. Nilai kalor gas hanya dipakai cek berita acara (bulan aktual).
Input: L3.PRD57.DCQ_HARIAN, L3.PRD57.TOP_PCT, L3.PRD57.PULIH_TOP_VOL, L3.PRD57.LAPSE_TOP_VOL, L3.PRD57.NILAI_KALOR (semuanya memo).
Saldo awal (memo): L3.PRD57.SALDO_TOP.

**K-19a Blok engine yang tidak dipakai bisnis ini.** Cukai dan pita, pajak rokok, PPN berbasis harga eceran, cadangan penurunan nilai barang jadi, kemasan beredar dan jaminannya, harga bahan dalam USD, refraksi bahan, susut opname barang jadi, produk ikutan, tarif borongan, bahan masuk per unit input (resep masuk), bahan kembali ke proses (rework), selisih pemakaian bahan, beban penjualan khusus engine, shift tambahan, hak ambil-atau-bayar bahan, dan tanda "produk tidak melalui tahap": semuanya netral karena inputnya kosong. Bila tanda "tidak melalui tahap" diisi YA untuk suatu produk dan tahap, produk itu tidak masuk tahap tersebut (satuan masuk, jam, dan energi tahap itu nol) dan rendemennya di tahap itu dianggap 1; di paket ini kedua produk melewati kedua tahap. Blok "kontrak menurut progres" **dipakai** untuk penyesuaian hak (K-16); aset tetap yang dikelola engine (aset minyak dan gas, K-39), provisi yang dikelola engine (pembongkaran, K-39a), dan royalti (K-18) juga dipakai. Hak ambil-atau-bayar bahan (pembayaran kepada pemasok atas bahan yang belum diambil) juga kosong. Bila diisi: saldo hak = saldo bulan lalu + pembayaran − pemakaian − bagian yang hangus, dan disajikan sebagai aset operasi lain engine (K-95), bukan aset tetap; pemakaian dan bagian yang hangus masuk beban pokok (K-37), tetapi bukan penyusutan atau deplesi (K-101); pembayarannya arus kas operasi dan masuk dasar PPN masukan bulan itu (K-81) tanpa menimbulkan utang. Blok ini sisi pembelian; ambil-atau-bayar gas pipa di K-19 adalah sisi penjualan dan tidak mengisinya.
Input: L2.E3.PUNGUT_TARIF, L2.E3.PUNGUT_PAJAK_PCT, L2.E3.PUNGUT_PORSI_KELUAR, L2.E3.PUNGUT_RUSAK_PCT, L2.E3.PUNGUT_DIO_PITA, L2.E3.PUNGUT_TUNDA_PCT, L2.E3.PUNGUT_HARI_TUNDA, L2.E3.PUNGUT_JAMINAN_PCT, L2.E3.PUNGUT_REFUND_PCT, L2.E3.PPN_HT_HJE, L2.E3.PPN_HT_TARIF, L2.E3.CAD_NRV_UNIT, L2.E3.KEM_HARGA, L2.E3.KEM_BELI, L2.E3.KEM_KELUAR, L2.E3.KEM_KEMBALI_PCT, L2.E3.KEM_HILANG_PCT, L2.E3.KEM_PUTARAN, L2.E3.KEM_JAMINAN_UNIT, L2.E3.HARGA_USD, L2.E3.REFAKSI_PCT, L2.E3.PENGHAPUSAN_PCT, L2.E3.KOEF_IKUTAN, L2.E3.HARGA_IKUTAN, L2.E3.BIAYA_IKUTAN_PCT, L2.E3.DIO_IKUTAN, L2.E3.TARIF_BORONG, L2.E3.TARIF_BORONG_PRODUK, L2.E3.RESEP_MASUK, L2.E3.REWORK_PCT, L2.E3.SELISIH_PAKAI, L2.E3.BEBAN_JUAL_LAIN, L2.E3.SHIFT_CADANGAN, L2.E3.BIAYA_SHIFT_DASAR, L2.E3.HC_HARIAN, L2.E3.TIDAK_LEWAT, L2.E3.BAYAR_HAK_BAHAN, L2.E3.PAKAI_HAK_BAHAN, L2.E3.HANGUS_HAK_BAHAN.
Saldo awal (nol): L2.E3.PITA_STOK_UNIT, L2.E3.PITA_SALDO, L2.E3.CUKAI_JADI_SALDO, L2.E3.UTANG_CUKAI, L2.E3.UTANG_PAJAK_ROKOK, L2.E3.CAD_NRV, L2.E3.KEM_PASAR, L2.E3.KEM_MILIK, L2.E3.SALDO_KEMASAN, L2.E3.SALDO_JAMINAN, L2.E3.STOK_IKUTAN_UNIT, L2.E3.SALDO_IKUTAN, L2.E3.SALDO_HAK_BAHAN.

---

## C. Fasilitas, rendemen, dan rencana produksi engine

**K-20 Jam tersedia fasilitas.** Dua tahap berurutan dari hulu: angkat sumur dan pemisahan, lalu pengolahan fasilitas dan titik serah. Jam tersedia per tahap = hari kerja (K-05; hari libur 0, jadi sama dengan hari kalender) × jumlah giliran per hari (3) × jam per giliran (8) × jumlah jalur fasilitas (1) × (1 − porsi waktu henti tahap itu). Henti tahap angkat 4% tetap; henti tahap fasilitas 5% / 12% / 5% (perawatan besar Februari).
Input: L3.PRD57.LINI_FAS, L3.PRD57.SHIFT_FAS, L3.PRD57.JAM_SHIFT_FAS, L3.PRD57.HENTI_FAS (masing-masing mengisi L2.E3.LINI, L2.E3.SHIFT, L2.E3.JAM_SHIFT, L2.E3.HENTI_PCT; jangan mengisi keempat baris engine itu).
Input yang hanya dipakai cek kapasitas dan cek jumlah orang (tidak memengaruhi laporan): kapasitas fasilitas per jam (450 "satuan gabungan" per jam di kedua tahap; cek kapasitas menjumlah bbl dan mmbtu) dan orang per jalur: L3.PRD57.KAP_JAM_FAS (mengisi L2.E3.KAP_JAM; jangan mengisi L2.E3.KAP_JAM), L2.E3.ORANG_PER_LINI.

**K-21 Alur volume antartahap dan rendemen.** Rendemen tahap = satuan keluar ÷ satuan masuk tahap itu. Satuan keluar tahap terakhir = volume produksi engine (K-23). Satuan masuk tahap s = volume produksi ÷ hasil kali rendemen semua tahap dari s sampai tahap terakhir (termasuk s). Rendemen: tahap angkat 1 untuk kedua produk; tahap fasilitas minyak 0,995 dan gas 0,96 (susut gas bakar dan suar). Rendemen kosong dianggap 1. Tidak ada produk ikutan, jadi 1 − rendemen seluruhnya susut (memo). Pos rinci L2.E3.INPUT_STASIUN.
Input: L2.E3.REND_PCT (diisi langsung di engine).

**K-22 Jam fasilitas, jam orang, utilisasi.** Jam fasilitas (jam mesin) per tahap = jumlah atas produk dari satuan **masuk** tahap × jam fasilitas per satuan (minyak 0,012 dan 0,010; gas 0,0011 dan 0,0013 jam per satuan di tahap angkat dan fasilitas). Jam orang dihitung dengan cara yang sama memakai jam orang per satuan masuk (minyak 0,004 dan 0,003; gas 0,0004 dan 0,0005). Utilisasi tahap = jam fasilitas ÷ jam tersedia (K-20), nol bila jam tersedia nol, tidak dibatasi 1. Utilisasi penentu = utilisasi tertinggi kedua tahap (di masukan ini tahap fasilitas di ketiga bulan). Jam fasilitas dan jam orang **per produk** = jumlah atas kedua tahap (pos rinci L2.E3.JAM_ORANG_P).
Input: L3.PRD57.JAM_FAS_UNIT (mengisi L2.E3.JAM_MESIN_UNIT; jangan mengisi L2.E3.JAM_MESIN_UNIT), L2.E3.JAM_ORANG_UNIT (diisi langsung).

**K-22a Shift tambahan dan kebutuhan operator.** Shift cadangan kosong (fasilitas sudah 24 jam), jadi tidak ada shift tambahan dan biaya shift nol di semua bulan. Kebutuhan operator per tahap = orang per jalur × jalur × (giliran dasar + shift tambahan) = 18 dan 15 orang; jumlahnya (33) hanya dipakai cek jumlah orang lapis umum (40 orang LANGSUNG, cek nol).

**K-23 Rencana produksi engine (stok tangki).** Volume jual engine adalah **lifting** (K-12), bukan produksi bagian entitas; volume produksi engine diturunkan dari lifting dan stok tangki:
- target stok akhir per produk = lifting produk itu bulan berikut (semua jalur, K-03) × hari stok di tangki penimbunan ÷ hari kalender **bulan itu**. Hari stok minyak 12; gas kosong (tidak disimpan), jadi target gas nol;
- volume produksi engine = lifting bulan itu + target stok akhir − stok awal, minimal nol (tidak ada penghapusan stok). Untuk gas volume produksi = lifting gas;
- stok akhir = stok awal + volume produksi − lifting.

Januari dibuka dengan stok minyak 28.000 bbl, sehingga produksi minyak engine Januari rendah. Volume produksi engine **tidak** sama dengan produksi bagian entitas (K-10) dan tidak dicocokkan dengannya. Pos rinci L2.E3.VOL_PROD.
Input: L3.PRD57.DIO_STOK (mengisi L2.E3.DIO_JADI; jangan mengisi L2.E3.DIO_JADI).
Saldo awal: L2.E3.STOK_JADI_UNIT.

**K-23a Produk ikutan.** Tidak ada (dimensi produk ikutan tanpa anggota). Kredit produk ikutan, penjualan sampingan, dan persediaan produk ikutan semuanya nol.

---

## D. Bahan, jasa angkat, dan energi

**K-24 Pemakaian bahan.** Dua bahan engine, keduanya dipakai **per satuan keluar** (volume produksi engine, K-23): bahan kimia produksi (minyak 0,8; gas 0,02 satuan per satuan produksi) dan jasa angkat dan perawatan sumur (minyak 1; gas 0,17 satuan jasa per satuan produksi). Pemakaian per produk = volume produksi × pemakaian per satuan; pemakaian per bahan = jumlah atas produk (pos rinci L2.E3.PAKAI_M). Tidak ada bahan per satuan masuk, rework, atau selisih pemakaian (K-19a).
Input: L3.PRD57.RESEP_KIMIA, L3.PRD57.RESEP_JASA (mengisi L2.E3.RESEP_KELUAR bahannya; jangan mengisi L2.E3.RESEP_KELUAR).

**K-25 Harga bahan.** Harga per satuan (tanpa PPN, tidak diindeks) = harga bahan kimia (45.000) atau tarif jasa angkat dan perawatan (90.000) × (1 + skenario bahan). Tidak ada refraksi dan harga USD.
Input: L3.PRD57.HARGA_KIMIA, L3.PRD57.TARIF_JASA (mengisi L2.E3.HARGA_LOKAL bahannya; jangan mengisi L2.E3.HARGA_LOKAL).

**K-26 Pembelian dan stok bahan.** Target stok akhir (satuan) = pemakaian bahan itu **bulan berikut** (K-03) × hari stok bahan ÷ hari kalender bulan itu. Hari stok bahan kimia 30; jasa kosong (jasa tidak disimpan; target nol, stok dan saldo awal nol). Pembelian (satuan) = max(0; pemakaian + target stok akhir − stok awal). Pembelian (Rp) = pembelian satuan × harga bahan bulan itu (pos rinci L2.E3.BELI_RP). Stok akhir = stok awal + pembelian − pemakaian. Pembelian bahan masuk dasar PPN masukan (K-81; tarif efektif nol) dan utang usaha bahan (K-91).
Input: L2.E3.DIO_BAHAN.
Saldo awal: L2.E3.STOK_UNIT, L2.E3.SALDO_BAHAN.

**K-27 Metode biaya bahan: rata-rata tertimbang bulanan.** Harga rata-rata bulan itu = (saldo Rp awal + pembelian Rp) ÷ (stok awal + pembelian); nol bila pembaginya nol. Biaya bahan per produk = pemakaian produk itu × harga rata-rata. Saldo akhir Rp = saldo awal + pembelian Rp − pemakaian × harga rata-rata (pos rinci L2.E3.SALDO_BAHAN). Untuk jasa, harga rata-rata = tarif bulan itu dan saldo akhir nol.

**K-28 Energi proses.** Dibebankan langsung ke produk sebagai biaya variabel, tidak lewat pool: satuan **masuk** tahap (K-21) × pemakaian energi per satuan masuk × harga energi × indeks inflasi × (1 + skenario energi), dijumlah atas tahap dan jenis energi. Di paket ini hanya dua sel yang terisi: listrik fasilitas di tahap angkat sumur (minyak 12, gas 0,6 kWh per satuan; harga 1.500 per kWh) dan gas bakar fasilitas di tahap pengolahan fasilitas (minyak 0,08, gas 0,015 satuan energi per satuan; harga 100.000). Harga energi diisi pada tingkat harga Desember 2026 dan diindeks inflasi (K-07). Pos rinci L2.E3.ENERGI.
Input: L3.PRD57.LISTRIK_UNIT, L3.PRD57.GAS_BAKAR_UNIT (mengisi L2.E3.ENERGI_UNIT sel tahap dan energinya; jangan mengisi L2.E3.ENERGI_UNIT), L3.PRD57.HARGA_LISTRIK, L3.PRD57.HARGA_GAS_BAKAR (mengisi L2.E3.HARGA_ENERGI; jangan mengisi L2.E3.HARGA_ENERGI).

---

## E. Upah langsung, overhead lapangan, aset minyak dan gas, provisi, dan operasi bersama

**K-29 Pool overhead (lapangan).** Sepuluh pool, dengan sifat dan basis alokasi:

| No | Pool | Isi | Sifat | Basis alokasi |
|---|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) | SEMI | jam orang |
| 2 | Staf pabrik | Biaya SDM kelompok STAF_PABRIK | TETAP | jam orang |
| 3 | Penyusutan pabrik | Penyusutan aset tetap dan aset hak guna bertujuan PABRIK | TETAP | jam fasilitas |
| 4 | Listrik pabrik | Bagian dasar: listrik dan utilitas tetap fasilitas × indeks inflasi × (1 + skenario energi) | SEMI | jam fasilitas |
| 5 | Air dan utilitas | Bagian dasar: dasar × indeks inflasi | SEMI | jam fasilitas |
| 6 | Pemeliharaan mesin | Bagian dasar: **perawatan besar dan workover yang dibebankan** × indeks inflasi | SEMI | jam fasilitas |
| 7 | Pemeliharaan bangunan | Dasar × indeks inflasi | TETAP | luas per produk |
| 8 | Rumah tangga pabrik | Keamanan, logistik, dan kamp lokasi × indeks inflasi | TETAP | jam orang |
| 9 | Mutu, laboratorium, sanitasi | Uji sumur, kalibrasi meter, dan laboratorium × indeks inflasi | TETAP | volume produksi engine |
| 10 | Asuransi pabrik | Asuransi aset produksi × indeks inflasi | TETAP | jam fasilitas |

- Perawatan besar dan workover bulan itu (1,5 / 4 / 2 M) dipecah: bagian dikapitalisasi = perawatan × porsi yang menambah umur atau kapasitas (40%), masuk belanja aset minyak dan gas (K-39); bagian dibebankan = perawatan × (1 − 40%) menjadi bagian dasar pool 6, **lalu tetap diindeks inflasi** seperti dasar pool lain.
- Pool 1–3 dikalikan porsi biaya bersama engine (= 1). Penyusutan pabrik memuat kendaraan dan alat berat lapangan, perangkat lunak reservoir (siap pakai Februari), dan aset hak guna kantor pusat sewaan (bertujuan PABRIK, mulai Februari). Deplesi aset minyak dan gas **bukan** bagian pool ini (K-39).
- Luas per produk: minyak 6, gas 4.

Input: L3.PRD57.LISTRIK_FAS (mengisi L2.E3.POOL_LISTRIK_DASAR), L3.PRD57.PERAWATAN_TOTAL, L3.PRD57.KAPITAL_PCT (lewat bagian dibebankan mengisi L2.E3.POOL_PEML_MESIN_DASAR), L3.PRD57.KEAMANAN_LOKASI (mengisi L2.E3.POOL_RT_PABRIK_DASAR), L3.PRD57.UJI_METER (mengisi L2.E3.POOL_MUTU_DASAR), L3.PRD57.ASURANSI_ASET (mengisi L2.E3.POOL_ASURANSI_PABRIK_DASAR); jangan mengisi kelima baris engine itu. Diisi langsung di engine: L2.E3.POOL_AIR_DASAR, L2.E3.POOL_PEML_BANG_DASAR, L2.E3.LUAS_PRODUK, L2.E3.PORSI_BERSAMA (= 1).

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 punya tarif per jam fasilitas pada harga awal (400.000; 30.000; 500.000). Bagian mengikuti kegiatan pool itu = tarif × jumlah jam fasilitas semua produk dan kedua tahap bulan itu (K-22) × indeks inflasi, dan untuk listrik juga × (1 + skenario energi). Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk overhead tunai, dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke produk menurut porsi jam fasilitas produk terhadap jumlah jam fasilitas semua produk, seluruhnya variabel, tanpa faktor serap (pos rinci L2.E3.OVH_GERAK).

Input: L2.E3.POOL_LISTRIK_TARIF, L2.E3.POOL_AIR_TARIF, L2.E3.POOL_PEML_MESIN_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (untuk pool 4–6: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Porsi variabel: SDM tidak langsung 10%, listrik pabrik 60%, air dan utilitas 50%, pemeliharaan mesin 50%, mutu dan sanitasi 20%; pool lain seluruhnya tetap.
Input: L2.E3.POOL_VAR_PCT.

**K-31 Kapasitas normal dan beban kapasitas menganggur (PSAK 202).** Faktor serap = min(1; utilisasi penentu ÷ utilisasi normal fasilitas (85%)). Bagian tetap yang diserap ke produk = bagian tetap × faktor serap. Bagian tetap yang tidak terserap langsung dibebankan sebagai "Beban kapasitas menganggur" di beban pokok penjualan bulan itu, tidak masuk persediaan. Selain itu, bila jumlah basis alokasi suatu pool atas semua produk bernilai nol, bagian variabel dan bagian tetap terserap pool itu juga masuk beban kapasitas menganggur (di masukan ini tidak terjadi). Di masukan ini faktor serap di bawah 1 hanya di Januari; Februari dan Maret faktor serap = 1 (utilisasi di atas 85%) dan beban kapasitas menganggur nol.
Input: L3.PRD57.KAP_NORMAL_FAS (mengisi L2.E3.KAP_NORMAL; jangan mengisi L2.E3.KAP_NORMAL).

**K-32 Urutan dan cara alokasi overhead.**
1. Kumpulkan sepuluh pool (K-29; untuk pool 4–6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke produk menurut porsi basis produk itu terhadap jumlah basis semua produk (jam orang per produk, jam fasilitas per produk, luas per produk, atau volume produksi engine per produk).
5. Tambahkan bagian mengikuti kegiatan per produk (K-29a). Hasilnya overhead per produk (pos rinci L2.E3.OVH_PRODUK).

Tidak ada alokasi bertahap antarpool. Energi proses, bahan, upah langsung, royalti, deplesi, dan provisi tidak masuk pool.

**K-33 Upah langsung.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan, THR, bonus, BPJS; upah harian dan borongan nol) × porsi biaya bersama dialokasikan ke produk menurut porsi jam orang produk (kedua tahap) terhadap jumlah jam orang semua produk (pos rinci L2.E3.UPAH_PRODUK). Tidak terkena faktor serap.
Upah harian dan borongan engine = (jam orang di tahap berbasis JAM × tarif jam harian + satuan keluar tahap berbasis BORONG × tarif borongan) × indeks upah × (1 + skenario upah). Kedua tahap berbasis BULANAN, jadi upah harian dan borongan engine **nol** dan tidak ada biaya shift tambahan; tarif jam harian lapis umum tidak terpakai.
Input: L2.E3.BASIS_UPAH (BULANAN di kedua tahap), L1.9.TARIF_JAM_HARIAN.

**K-34 Biaya produksi dan barang dalam proses.** Biaya produksi produk bulan itu = biaya bahan (K-27, kedua bahan) + upah langsung (K-33) + energi proses (K-28) + overhead per produk (K-32) − kredit produk ikutan (nol). Royalti, deplesi, dan penambahan provisi **tidak** termasuk (K-37). Pos rinci L2.E3.BIAYA_PROD. Jumlah upah langsung + energi proses + overhead per produk disebut **biaya konversi**; di TB jumlah itu juga dicatat di akun `BIAYA_DISERAP` (O.2). Pencatatan ini tidak mengubah biaya produksi. Saldo akhir barang dalam proses (Rp) = biaya produksi bulan itu × hari barang dalam proses ÷ hari kalender bulan itu (minyak 1 hari; gas kosong, jadi nol). Biaya selesai = biaya produksi + WIP awal − WIP akhir (− varians, nol pada bulan BP).
Input: L2.E3.HARI_WIP.
Saldo awal: L2.E3.SALDO_WIP.

**K-35 Barang jadi (stok tangki): rata-rata tertimbang bulanan.** Biaya per satuan = (saldo barang jadi awal Rp + biaya selesai) ÷ (stok awal + volume produksi engine); nol bila pembaginya nol (pos rinci L2.E3.HPP_UNIT). Beban pokok produk = lifting produk (semua jalur) × biaya per satuan (pos rinci L2.E3.HPP). Saldo akhir = saldo awal + biaya selesai − beban pokok (pos rinci L2.E3.SALDO_JADI). Tidak ada penghapusan stok.
Saldo awal: L2.E3.SALDO_JADI.

**K-36 Varians produksi.** Pada bulan BP varians nol.
Input: L2.E3.COGM_GL, L2.E3.COGM_KARTU, L2.E3.PAKAI_GL, L2.E3.SUSUT_UKUR (kosong pada bulan BP).

**K-37 Beban pokok penjualan di laporan.** Jumlah beban pokok kedua produk (K-35) + beban kapasitas menganggur (K-31) + **deplesi, penghapusan sumur kering, dan penurunan nilai (K-39) + penambahan provisi pembongkaran (K-39a) + royalti dan pungutan (K-18)** + varians (nol) + pos blok yang tidak dipakai (nol, K-19a). Ketiga pos tebal itu dibebankan langsung bulan itu, tidak lewat persediaan. Sumur eksplorasi kering yang dihapus (Februari) karena itu tampil di beban pokok, bukan di beban usaha lain.

**K-38 Lingkup engine.** Paket hanya berisi engine E3, jadi tidak ada penjualan internal, eliminasi, atau pembagian biaya bersama antar-engine: porsi biaya bersama = 1 dan porsi penjualan internal kosong. Jalur `c` engine dipakai bersama oleh lapis umum (piutang, DSO, cadangan kerugian, porsi kena PPN, uang muka pelanggan).

**K-39 Aset minyak dan gas, deplesi, penghapusan sumur, dan penurunan nilai.** Aset minyak dan gas adalah aset tetap yang dikelola engine (terpisah dari register aset tetap lapis umum K-60, dan tidak masuk pool penyusutan pabrik). Saldonya terdiri dari tiga komponen; urutan hitung per bulan:
1. Biaya sumur pengembangan = (hari pengeboran + hari waktu tidak produktif) × tarif harian rig + jasa, casing, lumpur, dan komplesi.
2. Belanja aset minyak dan gas bulan itu = biaya eksplorasi + biaya sumur pengembangan + belanja fasilitas produksi dan pipa + perawatan besar yang dikapitalisasi (K-29). Dibayar tunai bulan itu (tanpa utang), disajikan di arus kas investasi (K-103), masuk dasar PPN masukan (K-81) tanpa menimbulkan utang lain-lain. Pos rinci L3.PRD57.CAPEX_TOTAL.
3. Komponen **eksplorasi dan evaluasi**: saldo akhir = saldo awal + biaya eksplorasi − sumur kering dihapus − pemindahan aset eksplorasi (Maret 12 M). Pos rinci L3.PRD57.SALDO_EE.
4. Komponen **dalam penyelesaian**: saldo akhir = saldo awal + biaya sumur pengembangan − sumur sukses dipindah (Maret 40 M).
5. Tarif deplesi per boe = (saldo komponen dideplesi **awal bulan** + pemindahan aset eksplorasi + sumur sukses dipindah + belanja fasilitas + perawatan dikapitalisasi, semuanya bulan itu) ÷ jumlah cadangan terbukti dikembangkan awal bulan kedua produk (boe, diisi per bulan). Pos rinci L3.PRD57.TARIF_DEPLESI. Pembagi ini tidak dijaga (bagian P(b)).
6. Deplesi satuan produksi = tarif deplesi × jumlah produksi bagian entitas dalam boe kedua produk (K-10; **produksi**, bukan lifting).
7. Penurunan nilai: nol bila nilai terpulihkan kosong (seperti di masukan ini). Bila diisi: max(0; saldo aset minyak dan gas awal bulan + belanja bulan itu − deplesi satuan produksi − sumur kering dihapus − nilai terpulihkan).
8. Beban bulan itu = deplesi satuan produksi + sumur kering dihapus (Februari 10 M) + penurunan nilai. Pos rinci L3.PRD57.DEPLESI_BULAN. Seluruhnya beban pokok penjualan (K-37), termasuk penyusutan total untuk EBITDA dan arus kas operasi (K-101, K-103), dan tidak termasuk beban penyusutan aset tetap lapis umum.
9. Komponen **dideplesi**: saldo akhir = saldo awal + pemindahan aset eksplorasi + sumur sukses dipindah + belanja fasilitas + perawatan dikapitalisasi − deplesi satuan produksi − penurunan nilai. Pos rinci L3.PRD57.SALDO_DEPL.
10. Saldo aset minyak dan gas (neraca) = saldo awal + belanja (langkah 2) − beban (langkah 8) = jumlah ketiga komponen (cek komponen nol).

Input: L3.PRD57.BIAYA_EKSPLORASI, L3.PRD57.HARI_BOR, L3.PRD57.HARI_NPT, L3.PRD57.TARIF_RIG, L3.PRD57.JASA_MATERIAL_SUMUR, L3.PRD57.CAPEX_FASILITAS, L3.PRD57.PERAWATAN_TOTAL, L3.PRD57.KAPITAL_PCT (lewat belanja mengisi L2.E3.CAPEX_ASET_LAIN; jangan mengisi L2.E3.CAPEX_ASET_LAIN), L3.PRD57.HAPUS_SUMUR, L3.PRD57.PINDAH_EE, L3.PRD57.PINDAH_AID, L3.PRD57.CAD_DEV_AWAL, L3.PRD57.NILAI_PULIH (kosong) (lewat beban mengisi L2.E3.DEPLESI_ASET_LAIN; jangan mengisi L2.E3.DEPLESI_ASET_LAIN).
Saldo awal: L2.E3.SALDO_ASET_LAIN, L3.PRD57.SALDO_EE, L3.PRD57.SALDO_AID, L3.PRD57.SALDO_DEPL (ketiga komponen berjumlah sama dengan saldo aset minyak dan gas).

**K-39a Provisi pembongkaran dan restorasi, dan akresi.** Provisi yang dikelola engine (terpisah dari provisi umum lapis umum K-67).
- Estimasi pembongkaran nilai kini = estimasi biaya pembongkaran × faktor nilai kini (420 M × 0,333333333333).
- Penambahan provisi per boe = max(0; estimasi nilai kini − saldo provisi **awal bulan**) ÷ jumlah cadangan terbukti dikembangkan awal bulan kedua produk (boe).
- Penambahan provisi bulan itu = penambahan per boe × jumlah produksi bagian entitas dalam boe (sama dengan K-39 langkah 6). Dibebankan langsung ke beban pokok penjualan (K-37). Pos rinci L3.PRD57.PROVISI_BULAN.
- Akresi bulan itu = saldo provisi **awal bulan** × tarif pelepasan diskonto per bulan (0,6%). Disajikan di beban keuangan (K-100), bukan beban pokok.
- Realisasi biaya pembongkaran (Februari 1,5 M) mengurangi saldo provisi; kas keluarnya masuk arus kas operasi lewat perubahan liabilitas modal kerja (K-103); tanpa PPN.
- Saldo akhir = saldo awal + penambahan + akresi − realisasi (pos rinci L2.E3.SALDO_PROVISI_LAIN). Masuk liabilitas modal kerja sebagai liabilitas operasi lain engine (K-96). Penambahan dan akresi nonkas.
- Memo: kebutuhan dana pemulihan = porsi wajib didanai (50%) × saldo provisi akhir; ini **tidak** membukukan kas dibatasi. Kas dibatasi di neraca adalah isian lapis umum (K-68); di masukan ini diisi sama dengan kebutuhan dana, sehingga cek selisihnya nol.

Input: L3.PRD57.ESTIMASI_BONGKAR, L3.PRD57.FAKTOR_NK (lewat penambahan mengisi L2.E3.BEBAN_PROVISI; jangan mengisi L2.E3.BEBAN_PROVISI), L3.PRD57.TARIF_AKRESI (lewat akresi mengisi L2.E3.AKRESI_LAIN; jangan mengisi L2.E3.AKRESI_LAIN), L3.PRD57.REALISASI_BONGKAR (mengisi L2.E3.REALISASI_PROVISI; jangan mengisi L2.E3.REALISASI_PROVISI), L3.PRD57.PORSI_DANA (memo).
Saldo awal: L2.E3.SALDO_PROVISI_LAIN, L3.PRD57.ESTIMASI_NK (memo, untuk perubahan estimasi).

**K-39b Operasi bersama: tagihan mitra (dana talangan).** Entitas adalah operator yang membayar seluruh biaya blok lalu menagih bagian mitra.
- Biaya sendiri operasi bersama = jumlah biaya produksi kedua produk (K-34) + belanja aset minyak dan gas (K-39 langkah 2).
- Bagian mitra = biaya sendiri × (1 − hak partisipasi) ÷ hak partisipasi.
- Tagihan mitra bersih = bagian mitra × (1 − porsi yang sudah diterima lewat cash call (85%)). Pos rinci L3.PRD57.TALANGAN_MITRA. Tagihan ini menjadi "dana talangan" lapis umum.
- Saldo piutang operasi bersama (lapis umum) = tagihan mitra bersih bulan itu × hari tagih mitra (30) ÷ hari kalender bulan itu (tidak ditambah saldo bulan lalu). Masuk aset modal kerja (K-95); perubahannya masuk arus kas operasi. Tagihan mitra tidak memengaruhi laba rugi dan tidak dikenai PPN.
- Memo: piutang operasi bersama = max(0; saldo itu), utang operasi bersama = max(0; −saldo), cadangan kerugian kredit mitra = 2% × piutang operasi bersama. Cadangan ini **tidak** dibukukan (bukan bagian cadangan kerugian piutang K-90).

Input: L3.PRD57.CASH_CALL_PCT (lewat tagihan mitra mengisi L1.14.TALANGAN; jangan mengisi L1.14.TALANGAN), L3.PRD57.HARI_TAGIH_MITRA (mengisi L1.14.HARI_TAGIH_TALANGAN; jangan mengisi L1.14.HARI_TAGIH_TALANGAN), L3.PRD57.ECL_PCT (memo).
Saldo awal: L1.14.PIUTANG_TALANGAN.

---

## F. Beban penjualan

**K-40† Pengiriman.** Lifting per jalur (semua produk, sesudah skenario volume) × ongkos kirim per satuan jalur itu. Ongkos kirim kosong di masukan ini (penyerahan di titik serah), jadi pengiriman nol. Tidak diindeks. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.KIRIM_UNIT.

**K-41 Komisi.** Pendapatan neto kanal × persen komisi kanal itu. Dibayar tunai di bulan yang sama, tanpa PPN masukan dan tanpa utang.
Input: L1.8.KOMISI_PCT.

**K-42 Promosi.** Dasar promosi × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.PROMOSI_DASAR.

**K-43 Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Pengiriman (nol) + komisi (nol) + promosi + listing (nol) + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL (kendaraan kantor sampai dilepas) + beban kerugian piutang (K-90) + beban penjualan khusus engine (kosong). Royalti **bukan** beban penjualan (K-18). Tidak ada biaya retur dan tidak ada beban produk ikutan.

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

**K-50 Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG, TIDAK_LANGSUNG, STAF_PABRIK, JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di PRD-57). Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52. Kebutuhan operator per tahap (K-22a) hanya dipakai cek jumlah orang.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = (jam orang di tahap berbasis JAM (K-22) × tarif jam harian + satuan **keluar** tahap berbasis BORONG × tarif borongan tahap itu) × indeks upah × (1 + skenario upah), yaitu upah harian dan borongan engine (K-33), ditambah biaya shift tambahan (K-22a). Di paket ini kedua tahap berbasis BULANAN dan tidak ada shift tambahan, jadi upah harian dan borongan **nol** di semua bulan; pekerja lapangan dibayar lewat gaji bulanan kelompok LANGSUNG.
Input: L2.E3.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN, L2.E3.TARIF_BORONG, L2.E3.TARIF_BORONG_PRODUK (kosong).

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok. Pada bulan pembayaran THR (nomor bulan kalender 1–12), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54 Bonus.** Sama dengan THR, memakai faktor bonus dan bulan bonus.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55 BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas. Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur. Iuran bagian karyawan dan potongan PPh 21 tidak dimodelkan terpisah. Iuran atas pekerja harian dan borongan tidak dihitung (lingkup model).
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan borongan bulan itu, nol di paket ini) × hari gaji belum dibayar ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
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

Nilai kini dihitung ulang setiap bulan dari pembayaran sewa yang diisi bulan itu; karena itu pembayaran sewa diisi sama setiap bulan sejak bulan mulai, dan penyusutan hak guna bulan itu = nilai kini tersebut ÷ masa sewa (mulai bulan mulai sewa). Satu sewa di paket ini, kantor pusat sewaan, bertujuan PABRIK, sehingga penyusutan hak gunanya masuk pool penyusutan pabrik (K-29). Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka biaya dibayar di muka diamortisasi garis lurus mulai Januari: cicilan bulanan = saldo pembuka ÷ masa manfaat yang diisi, atau ÷ sisa masa saldo awal bila sisa masa itu diisi (di sini kosong); cicilan tidak melebihi sisa saldo pembuka yang belum diamortisasi, sehingga berhenti saat saldo pembuka habis.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead tunai pool 4–10, termasuk bagian mengikuti kegiatan pool 4–6 (K-29a) dan perawatan besar yang dibebankan, + energi proses) bulan itu × hari akrual ÷ hari kalender. Pembelian bahan, belanja aset minyak dan gas, royalti, dan realisasi pembongkaran tidak masuk dasar akrual. Akrual tanpa PPN. Lihat juga K-92: hari akrual dan hari utang lain-lain adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
Input: L1.12.HARI_AKRUAL.

**K-67† Provisi umum.** Beban provisi disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian provisi mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian. Provisi umum ini kosong di PRD-57; provisi pembongkaran dan restorasi adalah provisi yang dikelola engine (K-39a) dan tidak lewat pos ini.
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68† Derivatif dan kas dibatasi.** Derivatif tidak dipakai. **Kas dibatasi lain (dana pemulihan lokasi) dipakai:** saldonya diisi per akhir bulan (saldo pembuka 64 M; diisi sama dengan kebutuhan dana pemulihan menurut model, K-39a). Saldo itu masuk jumlah aset (K-102) terpisah dari kas dan setara kas; kenaikan saldo mengurangi arus kas **investasi** dan penurunannya menambah (K-103). Kas dibatasi tidak ikut dasar kas minimum rekening koran (K-71) dan tidak berbunga.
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

**K-80† PPN keluaran.** Terutang pada bulan penjualan. Dasar = pendapatan neto per jalur (setelah potongan, klaim DMO, retur; **tanpa** penyesuaian hak K-16) × porsi kena PPN jalur itu, ditambah penjualan produk ikutan (nol). Minyak dan gas bukan objek PPN: porsi kena PPN kosong di ketiga jalur, sehingga PPN keluaran **nol** di semua bulan. PPN keluaran = dasar × tarif PPN.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bahan (K-26) + dasar pembelian non-bahan + belanja modal. Dasar pembelian non-bahan (pos laporan "pembelian non-bahan kena PPN", tetap dihitung walaupun PPN-nya nol, karena juga menjadi dasar utang lain-lain K-92) = 14 pos beban umum tunai + overhead tunai pool 4–10 (bagian dasar **dan** bagian bertarif pool 4–6, K-29a; termasuk perawatan besar yang dibebankan) + energi proses + pengiriman + promosi + listing + beban penjualan khusus engine. Belanja modal mencakup belanja modal aset tetap lapis umum **dan** belanja aset minyak dan gas (K-39); yang terakhir menambah dasar PPN masukan tetapi tidak menimbulkan utang lain-lain. Royalti, deplesi, provisi, akresi, realisasi pembongkaran, dan tagihan mitra tidak masuk dasar. Porsi pembelian yang membawa PPN dapat dikreditkan diisi **0** (PPN masukan diganti lewat kontrak, di luar model), sehingga PPN masukan **nol** di semua bulan. PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan. Satu porsi berlaku untuk semua jenis pembelian.

Tidak masuk dasar PPN masukan: gaji, upah, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96). Di masukan ini saldo pembuka, PPN keluaran, dan PPN masukan semuanya nol, sehingga saldo PPN dan setoran **nol** di semua bulan.

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Jadi beban bulanan bisa negatif bila laba kumulatif turun. Koreksi fiskal positif menambah penghasilan kena pajak. Rugi fiskal awal adalah angka tetap untuk setahun.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96); tidak dipindah ke aset. Di masukan ini tarif PPh 40% dan angsuran PPh 25 6 M per bulan; saldo utang PPh positif di ketiga bulan. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi; tidak ada liabilitas pajak tangguhan tersendiri. Di masukan ini kosong (nol).
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86 PPh final.** Tidak ada penghasilan final di PRD-57 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per jalur = pendapatan neto jalur bulan itu (K-15, nilai yang diangkat; **tanpa** penyesuaian hak K-16) × (1 + porsi kena PPN × tarif PPN; porsi nol) × hari piutang (DSO) ÷ hari kalender. DSO: pembeli minyak mentah dan gas pipa 30, kargo LNG 15. Cadangan kerugian kanal = saldo piutang kanal × persen cadangan. Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (disajikan di beban penjualan). Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91 Utang usaha bahan.** Saldo = pembelian bahan bulan itu × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92 Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.

**K-93† Uang muka.** Uang muka pelanggan (per jalur) dan uang muka pemasok diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Di paket ini hanya uang muka pelanggan jalur `pembeli gas pipa` yang diisi (saldo pembuka 0,8 M; diisi per bulan sama dengan saldo ambil-atau-bayar menurut model, K-19): itulah liabilitas ambil-atau-bayar di neraca. Pakai angka isian apa adanya; jangan menghitungnya ulang dari K-19. Uang muka pelanggan tidak dikenai PPN dalam model.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Persediaan = saldo bahan (K-27; bahan kimia, jasa nol) + barang dalam proses (K-34; minyak) + barang jadi (K-35; stok tangki minyak) + produk ikutan (nol), dikurangi cadangan penurunan nilai (nol).

**K-95† Aset modal kerja.** Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (jumlah aset kontrak ketiga jalur = piutang underlifting, K-16; hak ambil-atau-bayar bahan nol, K-19a) + piutang dana talangan (= piutang operasi bersama dari mitra, K-39b; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN diisi lewat lapis khusus) + uang muka pemasok (nol) + biaya dibayar di muka + PPh final dibayar di muka (nol). **PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja (K-96).

**K-96† Liabilitas modal kerja.** Utang usaha bahan + utang lain-lain + uang muka pelanggan (K-93) + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82; nol) + utang PPh final (nol) + provisi umum (K-67; nol) + liabilitas operasi lain engine (saldo provisi pembongkaran K-39a + jumlah liabilitas kontrak ketiga jalur = liabilitas overlifting K-16 + utang royalti K-18).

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

**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap + penyusutan aset hak guna + beban aset minyak dan gas engine (K-39 langkah 8: deplesi satuan produksi **ditambah sumur kering dihapus dan penurunan nilai**), yaitu **seluruh** penyusutan yang terjadi bulan itu, termasuk bagian yang masih melekat di persediaan. EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap + aset dalam penyelesaian + aset hak guna + saldo pajak tangguhan neto (**bertanda**, K-85; nol) + aset tetap yang dikelola engine (saldo aset minyak dan gas, K-39) + investasi dan kas dibatasi yang dikelola engine (nol) + **kas dibatasi lain** (K-68) + nilai wajar derivatif (nol).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan rekening koran) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset
  - − kenaikan aset modal kerja (K-95, termasuk persediaan, piutang neto, aset kontrak, piutang operasi bersama, dan biaya dibayar di muka)
  - \+ kenaikan liabilitas modal kerja (K-96, termasuk utang PPh bertanda, uang muka pelanggan, provisi pembongkaran, liabilitas kontrak, dan utang royalti; karena itu setoran royalti dan realisasi pembongkaran berada di operasi)
  - \+ penyesuaian pengukuran kembali imbalan kerja (pos nonkas yang ikut mengubah liabilitas imbalan kerja)
  - − laba selisih kurs nonkas
  - − perubahan nilai wajar derivatif di laba rugi + kas derivatif

  Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal), dan pembayaran biaya dibayar di muka berada di operasi.
- **Investasi** = hasil pelepasan aset tetap − belanja modal aset tetap lapis umum (tanpa PPN) − belanja aset minyak dan gas (K-39 langkah 2, tanpa PPN) − kenaikan kas dibatasi lain (K-68).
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

### O.1 Engine dan lapis khusus PRD-57 yang tidak memengaruhi laporan
Pos berikut adalah memo, analisis, atau cek, dan tidak masuk KUNCI kecuali yang tercantum di `POS-RINCI.csv`:
- di engine: susut per tahap, kapasitas per bulan (jam tersedia × kapasitas per jam), kebutuhan operator dan jam orang tersedia, tahap penentu (nama), harga neto per satuan, margin per satuan dan margin kotor per produk, bagian variabel beban pokok (HPP variabel; royalti dihitung seluruhnya variabel), upah dan overhead variabel per produk, jam per shift, kekurangan jam, jam tersedia termasuk shift tambahan (sama dengan jam tersedia, karena tidak ada shift tambahan), termin bulan itu (= pendapatan neto jalur), dan semua cek (rendemen, kapasitas jam, kapasitas satuan, jam orang, mutasi bahan, mutasi barang jadi, alokasi habis, neraca volume);
- di lapis 1: analisis biaya variabel dan tetap (kontribusi, titik impas, leverage operasi, batas aman) dan cek jumlah orang;
- di lapis khusus:
  - cadangan terbukti akhir menurut model = cadangan dikembangkan awal + revisi dan penemuan − produksi bagian entitas dalam boe (per produk); umur lapangan = cadangan terbukti dan mungkin awal ÷ (produksi boe × 12), nol bila produksi nol. Revisi cadangan, cadangan terbukti dan mungkin, dan cadangan akhir **tidak** dipakai tarif deplesi (K-39 memakai cadangan dikembangkan awal yang diisi per bulan);
  - hak terhadap produksi (K-11), volume tahap pertama, ekuitas, hak skema bagi hasil, hak skema gross split, hak yang dialokasikan ke penjualan (= hak × jumlah porsi jalur), posisi over/underlifting bulan itu dalam satuan (= jumlah lifting − hak terjual), dan faktor neto (K-16);
  - ambil-atau-bayar (K-19): gas terserah, kekurangan serah, tagihan, saldo model;
  - perawatan besar dibebankan dan dikapitalisasi (K-29); biaya angkat per boe = jumlah biaya produksi kedua produk ÷ jumlah produksi boe; perawatan per boe = perawatan dibebankan **sebelum** indeks inflasi ÷ produksi boe; deplesi per boe = deplesi satuan produksi ÷ produksi boe; royalti per boe = royalti ÷ produksi boe; biaya pengembangan per boe = (biaya sumur pengembangan + belanja fasilitas) ÷ cadangan dikembangkan awal; biaya penemuan per boe = biaya eksplorasi ÷ jumlah revisi cadangan; semua nol bila pembaginya nol;
  - lifting dalam boe = jumlah lifting ÷ satuan per boe; harga realisasi neto per boe = (pendapatan neto + penyesuaian hak) ÷ lifting boe; harga gas neto per mmbtu = pendapatan neto gas ÷ lifting gas; biaya per boe = beban pokok engine (K-37) ÷ lifting boe; margin per boe = harga − biaya; nol bila pembagi nol;
  - operasi bersama (K-39b): biaya sendiri, bagian mitra, piutang dan utang operasi bersama, cadangan kerugian kredit mitra; kebutuhan dana pemulihan (K-39a); estimasi pembongkaran nilai kini dan perubahannya terhadap bulan lalu;
  - peta FSLI: aset eksplorasi, aset dalam penyelesaian, dan aset dideplesi (saldo aset engine × porsi komponen), beban eksplorasi (= sumur kering dihapus), beban pokok biaya produksi dan angkat (= jumlah biaya produksi − pool pemeliharaan mesin **penuh** termasuk bagian bertarif), beban pokok perawatan besar (= pool pemeliharaan mesin penuh), deplesi (= deplesi satuan produksi), penyesuaian provisi terhadap aset (= estimasi nilai kini − saldo provisi awal), penurunan nilai, pendapatan usaha (= pendapatan kotor + penyesuaian hak), penyesuaian DMO (= − klaim), royalti, piutang usaha, piutang underlifting, liabilitas overlifting, liabilitas ambil-atau-bayar (= uang muka pelanggan gas pipa), provisi, akresi, dan kas dibatasi. Peta FSLI hanya menjumlah ulang pos engine atau lapis umum. FSLI biaya produksi dan angkat adalah biaya **produksi** (sebelum persediaan), bukan beban pokok bulan itu.

Input yang hanya dipakai memo: L3.PRD57.CAD_2P_AWAL, L3.PRD57.REVISI_CAD, L3.PRD57.DCQ_HARIAN, L3.PRD57.TOP_PCT, L3.PRD57.PULIH_TOP_VOL, L3.PRD57.LAPSE_TOP_VOL, L3.PRD57.NILAI_KALOR, L3.PRD57.ECL_PCT, L3.PRD57.PORSI_DANA.
Pembanding aktual (cadangan menurut penilai, posisi lifting menurut pembeli, dokumen pengapalan, berita acara gas, cadangan kerugian mitra menurut buku, konfirmasi mitra, deplesi dan nilai buku aset menurut buku besar, provisi menurut buku besar, produksi resmi, pendapatan dan penyesuaian hak menurut buku besar) kosong pada bulan BP, dan cek yang merujuknya tidak dinilai (cek itu tidak dijaga status bulan sehingga di bulan BP bernilai bukan nol; abaikan). Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L3.PRD57.CAD_2P_AKT, L3.PRD57.POSISI_LIFT_AKT, L3.PRD57.BL_AKT, L3.PRD57.GAS_BAST_AKT, L3.PRD57.CKPN_MITRA_AKT, L3.PRD57.KONFIRMASI_MITRA_AKT, L3.PRD57.DEPLESI_BUKU_AKT, L3.PRD57.ASET_BUKU_AKT, L3.PRD57.PROVISI_AKT, L3.PRD57.PRODUKSI_RESMI_AKT, L3.PRD57.CAD_PENILAI_AKT, L3.PRD57.PDPT_GL_AKT, L3.PRD57.PDPT_PROGRES_GL_AKT.

### O.2 Isi akun TB laba rugi
Saldo akun laba rugi di `tb_akhir.csv` (kunci `AKUN:<akun>`) = jumlah **kumulatif sejak Januari 2027** sampai bulan itu dari arus bulanan di bawah (tidak ada saldo pembuka akun laba rugi). Tanda: debit positif, kredit negatif. Akun beban (kecuali pengurang beban `BIAYA_DISERAP`) dan akun pengurang pendapatan (klaim) bersaldo debit; akun pendapatan bersaldo kredit (angka negatif). Biaya pabrik (gaji, BPJS, penyusutan, overhead, energi) dicatat penuh **menurut sifat** di akunnya masing-masing. Bagian yang dibebankan ke produk dikeluarkan lagi lewat akun pengurang beban `BIAYA_DISERAP`, lalu kembali sebagai beban pokok di akun HPP saat barang keluar dari persediaan. Jadi biaya pabrik yang diserap produk tidak tercatat dua kali; selisih antara `BIAYA_DISERAP` dan bagian konversi di beban pokok adalah perubahan persediaan. Biaya bahan kimia dan jasa angkat tidak punya akun laba rugi sendiri: ia hanya muncul lewat HPP. Semua akun diisi oleh engine E3 dan lapis umum paket ini saja (tanpa eliminasi).

| Akun | Arus bulanan yang dijumlah |
|---|---|
| PENJUALAN | − pendapatan kotor semua produk dan jalur (lifting × harga, K-15) |
| KLAIM | pengurang DMO (K-14) |
| POTONGAN, RETUR | nol |
| K3_PDPT_PROGRES | − penyesuaian hak lifting semua jalur (K-16); arus bulan dengan overlifting neto bernilai positif |
| PDPT_SAMPINGAN | nol (tidak ada produk ikutan) |
| HPP | beban pokok kedua produk (K-35), tanpa kapasitas menganggur, deplesi, provisi, dan royalti |
| IDLE | beban kapasitas menganggur (K-31) |
| AFKIR, VARIANS, HPP_IKUTAN | nol |
| K3_ROYALTI | royalti dan pungutan (K-18) |
| K3_DEPLESI | deplesi satuan produksi + sumur kering dihapus + penurunan nilai (K-39) |
| K3_BEBAN_PROVISI | penambahan provisi pembongkaran (K-39a), tanpa akresi |
| K3_AKRESI | akresi provisi pembongkaran (K-39a) |
| BIAYA_DISERAP | − biaya konversi yang diserap ke persediaan = −(upah langsung (K-33) + energi proses (K-28) + overhead per produk (K-32: alokasi pool terserap + bagian mengikuti kegiatan)), jumlah semua produk. Pengurang beban: bersaldo kredit, ditulis negatif. Dihitung dari **produksi** bulan itu, bukan penjualan. **Tidak** termasuk biaya bahan kimia dan jasa angkat, kapasitas menganggur (K-31), dan kredit produk ikutan; tidak dikurangi perubahan barang dalam proses |
| ENERGI | energi proses semua produk dan tahap (K-28), penuh sebelum kapitalisasi |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | pool 4, 5, 6: bagian dasar **+** bagian mengikuti kegiatan (K-29, K-29a), penuh; OVH_PEML_MESIN memuat perawatan besar yang dibebankan (sesudah indeks) |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | pool 7–10 (K-29), penuh |
| GAJI_POKOK | gaji bulanan termasuk lembur, semua kelompok (K-51) |
| UPAH_HARIAN | nol (kedua tahap BULANAN, tanpa shift tambahan; K-52) |
| THR, BONUS | akrual THR dan bonus semua kelompok (K-53, K-54), bukan pembayarannya |
| BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | iuran perusahaan per program, semua kelompok (K-55) |
| IMBALAN | beban imbalan kerja (K-57) |
| PENY | penyusutan aset tetap lapis umum semua tujuan (K-62); **tidak** termasuk deplesi |
| PENY_ROU | penyusutan aset hak guna (K-64) |
| PROMOSI | K-42 |
| KIRIM, KOMISI, LISTING, JUAL_KHUSUS | nol |
| CKPN_BEBAN | beban kerugian piutang (K-90; negatif bila cadangan turun) |
| GA_SEWA_KANTOR, GA_ATK, GA_PROFESIONAL (dan GA_ lain, nol) | beban umum tunai per pos (K-45) |
| AMORT_PREPAID | amortisasi biaya dibayar di muka (K-65) |
| JASA_MANAJEMEN | alokasi biaya bersama (nol) |
| LABA_JUAL_ASET | − laba pelepasan aset tetap (K-63); rugi tampil positif |
| LAIN_LAIN | − pendapatan (beban) lain-lain input (K-100) |
| PROVISI_BEBAN | beban provisi umum (K-67; nol) |
| PDPT_BUNGA | − pendapatan bunga |
| BUNGA_BANK | bunga pinjaman berjangka dan rekening koran (K-70) |
| BUNGA_SEWA | bunga sewa (K-64) |
| SELISIH_KURS, DERIVATIF_LR, PPH_FINAL, PAJAK_TANGGUHAN | nol di masukan ini |
| PAJAK_KINI | beban pajak kini bulanan (K-83) |

`K3_BEBAN_HAK_BAHAN` (beban pokok ambil-atau-bayar bahan) dan akun neraca `K3_HAK_BAHAN` (uang muka hak ambil-atau-bayar bahan) bernilai nol karena blok itu kosong di paket ini (K-19a).

**Kontrol TB** (berlaku tiap bulan):
1. Jumlah semua akun neraca = nol.
2. Jumlah semua akun laba rugi, termasuk `PAJAK_KINI` = − laba bersih kumulatif sejak Januari + saldo akun `IDLE`.

`IDLE` adalah satu-satunya akun reklasifikasi yang bernilai di paket ini. Isinya overhead tetap yang tidak terserap (K-31), yang sudah tercatat di akun gaji, penyusutan, dan overhead, dan belum punya akun lawan. Karena itu hanya jumlah inilah yang tercatat dua kali di TB.

Akun neraca yang khusus paket ini: K3_ASET_ENGINE (saldo aset minyak dan gas, K-39), K3_PROVISI_ENGINE (− saldo provisi pembongkaran), K3_UTANG_ROYALTI (− utang royalti), K3_ASET_KONTRAK (jumlah aset kontrak ketiga jalur), K3_LIAB_KONTRAK (− jumlah liabilitas kontrak), PIUTANG_TALANGAN (piutang operasi bersama, K-39b), UM_JUAL (− uang muka pelanggan, K-93), KAS_DIBATASI_LAIN (kas dibatasi, K-68). Persediaan: PERS_BAHAN (K-27), PERS_WIP (K-34), PERS_JADI (K-35); PERS_IKUTAN nol.

### O.3 Definisi pos rinci (`POS-RINCI.csv`)
Satuan "unit" di registry berarti satuan alami produk: bbl untuk minyak, mmbtu untuk gas; "satuan" bahan berarti satuan bahan kimia atau satuan jasa. Tiap definisi menyebut yang termasuk dan yang tidak.
- L3.PRD57.PRODUKSI_ENT [p]: produksi lapangan × hak partisipasi (K-10); termasuk tambahan laju sumur baru; **bukan** volume produksi engine dan bukan lifting.
- L3.PRD57.PRODUKSI_BOE [p]: produksi bagian entitas ÷ satuan per boe (K-10); dasar deplesi dan provisi; bukan lifting boe.
- L3.PRD57.PULIH_VOL [p]: volume pemulihan biaya skema bagi hasil (K-11), sebelum dibobot porsi skema; tidak termasuk bagian kontraktor atas tahap pertama dan ekuitas.
- L3.PRD57.HAK_VOL [p]: hak kontraktor tertimbang kedua skema (K-11); tidak termasuk penyimpangan lifting.
- L3.PRD57.HARGA_REAL [p,c]: harga acuan dolar × indeks eskalasi × kurs × (1 + premi jalur) (K-13); sebelum skenario harga dan sebelum pengurang DMO; terisi juga untuk pasangan produk × jalur yang porsinya nol.
- L3.PRD57.KLAIM_DMO [p,c]: persen pengurang DMO (K-14); sama di ketiga jalur untuk produk yang sama; bukan rupiah.
- L2.E3.VOL_JUAL_BP [p,c]: lifting per produk × jalur sesudah skenario (K-12); termasuk penyimpangan lifting; nol untuk pasangan yang porsinya nol.
- L2.E3.PDPT_NETO [p,c]: pendapatan kotor − pengurang DMO (K-15); tanpa PPN; tidak termasuk penyesuaian hak.
- L3.PRD57.NILAI_HAK [c]: nilai hak per jalur (K-16) = volume hak × harga sesudah skenario × (1 − persen DMO); tidak termasuk penyimpangan lifting.
- L2.E3.PDPT_PROGRES [c]: penyesuaian hak bulan itu = nilai hak − pendapatan neto jalur (K-16); positif underlifting, negatif overlifting; tidak menimbulkan piutang.
- L2.E3.SALDO_ASET_KONTRAK [c]: piutang underlifting akhir bulan, posisi neto kumulatif jalur bila positif (K-16); tidak termasuk piutang usaha.
- L2.E3.SALDO_LIAB_KONTRAK [c]: liabilitas overlifting akhir bulan, nilai mutlak posisi neto bila negatif (K-16); tidak termasuk uang muka pelanggan ambil-atau-bayar.
- L2.E3.VOL_PROD [p]: volume produksi engine keluar tahap fasilitas (K-23) = lifting + target stok tangki − stok awal; bukan produksi bagian entitas.
- L2.E3.INPUT_STASIUN [p,s]: satuan masuk tahap (K-21); untuk tahap fasilitas termasuk susut gas bakar dan suar.
- L2.E3.JAM_MESIN [s]: jam fasilitas dibutuhkan per tahap, semua produk (K-22); tidak dibatasi jam tersedia.
- L2.E3.JAM_TERSEDIA [s]: jam tersedia sesudah henti (K-20); tanpa shift tambahan.
- L2.E3.UTIL_PENENTU: utilisasi tertinggi antartahap (K-22); tidak dibatasi 1.
- L2.E3.FAKTOR_SERAP: min(1; utilisasi penentu ÷ utilisasi normal) (K-31).
- L2.E3.IDLE: beban kapasitas menganggur (K-31); tidak masuk persediaan; bukan deplesi.
- L2.E3.JAM_ORANG_P [p]: jam orang produk, jumlah kedua tahap (K-22); dasar alokasi upah langsung dan pool berbasis jam orang.
- L2.E3.PAKAI_M [m]: pemakaian bahan, semua produk, per satuan keluar (K-24); tidak termasuk target stok.
- L2.E3.BELI_RP [m]: nilai pembelian bahan tanpa PPN (K-26); untuk bahan kimia termasuk pembelian untuk target stok bulan berikut; untuk jasa sama dengan biaya pemakaian.
- L2.E3.SALDO_BAHAN [m]: saldo Rp persediaan bahan akhir bulan (K-27); jasa nol.
- L2.E3.ENERGI [p]: energi proses produk (listrik tahap angkat, gas bakar tahap fasilitas) sesudah indeks inflasi (K-28); tidak termasuk pool listrik pabrik.
- L2.E3.UPAH_PRODUK [p]: seluruh biaya SDM LANGSUNG yang dialokasi ke produk (K-33); termasuk gaji, THR, bonus, BPJS; tidak termasuk biaya SDM tidak langsung dan staf (pool 1–2).
- L2.E3.OVH_GERAK [p]: jumlah ketiga bagian mengikuti kegiatan (pool 4, 5, 6) yang dibebankan menurut jam fasilitas (K-29a); tidak termasuk alokasi bagian dasar.
- L2.E3.OVH_PRODUK [p]: alokasi sepuluh pool (variabel + tetap terserap) + bagian mengikuti kegiatan (K-32); termasuk perawatan besar dibebankan; tidak termasuk energi, bahan, upah langsung, kapasitas menganggur, deplesi, dan royalti.
- L2.E3.BIAYA_PROD [p]: biaya produksi bulan itu (K-34); tidak termasuk WIP awal, royalti, deplesi, provisi, dan belanja modal.
- L2.E3.HPP_UNIT [p]: biaya rata-rata per satuan barang jadi (K-35); tidak termasuk royalti, deplesi, dan provisi.
- L2.E3.HPP [p]: beban pokok produk = lifting × biaya per satuan (K-35); tidak termasuk kapasitas menganggur, royalti, deplesi, dan provisi.
- L2.E3.SALDO_JADI [p]: saldo Rp barang jadi (stok tangki) akhir bulan (K-35); gas nol.
- L3.PRD57.ROYALTI_BULAN: royalti dan pungutan bulan itu atas hak porsi non-bagi-hasil × harga acuan rupiah (K-18); tidak memakai lifting, premi, atau DMO.
- L3.PRD57.TARIF_DEPLESI: tarif deplesi per boe (K-39 langkah 5); termasuk tambahan komponen dideplesi bulan itu; tidak termasuk komponen eksplorasi dan dalam penyelesaian yang belum dipindah.
- L3.PRD57.DEPLESI_BULAN: deplesi satuan produksi + sumur kering dihapus + penurunan nilai (K-39 langkah 8); tidak termasuk penyusutan aset tetap lapis umum.
- L3.PRD57.SALDO_EE: saldo komponen eksplorasi dan evaluasi akhir bulan (K-39 langkah 3); sesudah penghapusan dan pemindahan.
- L3.PRD57.SALDO_DEPL: saldo komponen dideplesi akhir bulan (K-39 langkah 9); tidak termasuk komponen eksplorasi dan dalam penyelesaian.
- L3.PRD57.PROVISI_BULAN: penambahan provisi pembongkaran bulan itu (K-39a); tidak termasuk akresi.
- L2.E3.SALDO_PROVISI_LAIN: saldo provisi pembongkaran akhir bulan termasuk akresi dan sesudah realisasi (K-39a); tidak termasuk provisi umum lapis umum.
- L3.PRD57.CAPEX_TOTAL: belanja aset minyak dan gas bulan itu (K-39 langkah 2); termasuk perawatan dikapitalisasi; tidak termasuk belanja modal aset tetap lapis umum.
- L3.PRD57.TALANGAN_MITRA: tagihan mitra bersih dari cash call bulan itu (K-39b); bukan saldo piutang (saldo = tagihan × hari tagih ÷ hari kalender).

---

## P. Anggota dimensi, atribut, dan pembagi

**(a) Dimensi, anggota, dan atribut yang dipakai masukan.** Lingkup `E3` di `anggota.csv` (nama dicocokkan tanpa beda huruf besar; tulis persis):
- produk `p`: `minyak mentah` (bbl; 1 bbl per boe), `gas bumi` (mmbtu; 5,8 mmbtu per boe). Nama `gas bumi` dirujuk langsung lapis khusus (ambil-atau-bayar, harga gas).
- jalur `c`: `pembeli minyak mentah`, `pembeli gas pipa`, `kargo LNG`. Jalur ini juga kanal lapis umum (piutang, DSO, cadangan kerugian, porsi kena PPN, uang muka pelanggan). `pembeli gas pipa` dirujuk langsung lapis khusus.
- tahap `s`, **berurutan dari hulu**: `angkat sumur dan pemisahan`, `pengolahan fasilitas dan titik serah`. Urutan menentukan alur volume (K-21). Atribut `L2.E3.BASIS_UPAH` = `BULANAN` untuk kedua tahap (di kolom atribut `anggota.csv` dan di `isian.csv` dengan nilai sama). Kedua nama dirujuk langsung lapis khusus (sel energi).
- bahan `m`: `bahan kimia produksi` (dengan persediaan), `jasa angkat dan perawatan sumur` (tanpa persediaan); keduanya dirujuk langsung lapis khusus.
- energi `j`: `listrik fasilitas` (kWh), `gas bakar fasilitas`; keduanya dirujuk langsung lapis khusus.
- pool `g`, **sepuluh dan berurutan** seperti tabel K-29: `SDM tidak langsung`, `staf pabrik`, `penyusutan pabrik`, `listrik pabrik`, `air dan utilitas`, `pemeliharaan mesin`, `pemeliharaan bangunan`, `rumah tangga pabrik`, `mutu dan sanitasi`, `asuransi pabrik`. Porsi variabel pool (K-30) dibaca menurut nama ini.
- produk ikutan `b` dan kemasan `q`: **tanpa anggota** (tidak tercantum di `anggota.csv`); semua jumlah atasnya nol.

Lingkup `L1`:
- kelompok SDM `k`: `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` (nama wajib persis);
- tujuan `u`: `PABRIK`, `JUAL`, `UMUM` (wajib persis);
- departemen `d`: `keuangan dan umum`;
- aset `a` dengan atribut `L1.11.TUJUAN`: `kendaraan dan alat berat lapangan` (PABRIK), `perangkat lunak reservoir` (PABRIK; aset baru dari belanja modal Januari dan Februari, siap pakai Februari), `kendaraan kantor` (JUAL; dilepas Maret), `peralatan kantor` (UMUM). Tujuan juga diisi di `isian.csv`;
- sewa `l` dengan atribut `L1.12.TUJUAN_SEWA`: `kantor pusat sewaan` (PABRIK; mulai Februari; penyusutan hak gunanya masuk pool 3);
- fasilitas `f` dengan atribut `L1.12.JENIS`: `kredit investasi` (BERJANGKA), `rekening koran` (REVOLVER; terpakai Maret).

Aset minyak dan gas, provisi pembongkaran, utang royalti, dan tagihan mitra tidak berdimensi (satu angka per bulan).
Daftar dimensi (tidak diisi nilai, anggotanya dari `anggota.csv` di atas): L2.E3.PRODUK, L2.E3.KANAL, L2.E3.STASIUN, L2.E3.BAHAN, L2.E3.JENIS_ENERGI, L2.E3.POOL, L2.E3.IKUTAN (kosong), L2.E3.KEMASAN (kosong), dan dimensi lapis khusus yang mengisinya L3.PRD57.PRODUK, L3.PRD57.KANAL, L3.PRD57.STASIUN, L3.PRD57.BAHAN, L3.PRD57.JENIS_ENERGI.

Isian teks di `isian.csv` (bukan angka): status bulan `BP` (L1.1.STATUS), basis upah per tahap, tujuan aset dan sewa, jenis fasilitas, dan bulan (`2022-01` dan seterusnya) untuk tanggal register, bulan siap pakai, bulan lepas, dan bulan mulai sewa. Dua isian lapis umum berupa angka dengan banyak desimal (uang muka pelanggan gas pipa dan kas dibatasi); pakai persis seperti tertulis.

**(b) Pembagi yang bisa nol pada masukan ini dan perlakuannya.**
- Harga rata-rata bahan dan biaya rata-rata barang jadi: nol bila (stok awal + masuk bulan itu) nol (K-27, K-35). Pada masukan ini pembagi itu tidak nol untuk kedua bahan dan kedua produk di semua bulan (gas tanpa stok, tetapi volume produksinya positif).
- Produksi boe: nol bila satuan per boe nol (K-10). Volume pemulihan biaya: nol bila harga acuan rupiah nol (K-11). Pengurang DMO: nol bila harga acuan dolar × indeks nol (K-14). Tidak terjadi.
- Utilisasi tahap: nol bila jam tersedia nol (K-22). Tidak terjadi.
- Alokasi pool dan bagian mengikuti kegiatan: bila jumlah basis atas semua produk nol, alokasi nol dan pool itu masuk beban kapasitas menganggur (K-31, K-32). Tidak terjadi.
- **Tanpa penjaga** (nol akan membuat mesin galat, bukan nol): jumlah cadangan dikembangkan awal (tarif deplesi K-39 dan penambahan provisi per boe K-39a), hak partisipasi (bagian mitra K-39b), utilisasi normal (K-31), jumlah jam orang semua produk (K-33), hasil kali rendemen hilir (K-21; rendemen yang diisi nol), dan hari kalender (utang royalti, piutang talangan, WIP, target stok). Pada masukan ini semuanya positif.
- Pos memo per boe dan per satuan (biaya angkat, perawatan, deplesi, royalti, pengembangan, penemuan, harga dan biaya per boe, umur lapangan, harga gas neto, margin) bernilai nol bila pembaginya nol; tidak terjadi (revisi cadangan diisi kecil setiap bulan). Bagian variabel beban pokok per produk dibagi volume produksi tanpa penjaga (memo saja). Porsi komponen di peta FSLI aset dibagi jumlah komponen tanpa penjaga (memo saja).
- Bulan terakhir (Maret 2027) memakai nilai bulan itu sendiri untuk "bulan berikut" (K-03): target stok tangki minyak (K-23) dan target stok bahan kimia (K-26).
