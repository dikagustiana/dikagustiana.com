# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-68 (agensi periklanan terpadu: fee kreatif dan media pihak ketiga)

Paket: lapis 1 umum, dua engine dalam satu entitas, dan lapis khusus OPS-68:
- engine **E12, media pihak ketiga** ("engine media"): perantara belanja media. Tiga kanal berperan agen (pendapatan hanya komisi, rebate, dan fee kinerja) dan satu kanal berperan prinsipal (blok titik reklame dibeli lalu dijual);
- engine **E8, fee kreatif** ("engine kreatif"): jasa berbasis jam orang, yaitu retainer bulanan dan proyek kampanye;
- lapis khusus OPS-68: isian per engine (id berakhiran `_E12` atau `_E8`) dan tenaga pitch yang menambah orang kelompok penjualan.

Pembaca: penyusun KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `masukan/`, dan BP-SKEMA §1–§3. Masukan sudah ada dan tidak boleh diubah; dokumen ini menjelaskan cara menghitung dari masukan itu.

Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Tanda † di nomor berarti isi kebijakan lapis umum **disesuaikan** untuk paket ini; jangan menyalin hitungan paket lain untuk nomor itu. Angka contoh hanya penanda untuk memeriksa hitungan; sumber angka tetap `masukan/`. Tiga angka berurutan selalu berarti Januari; Februari; Maret.

Penomoran bagian B sampai E: K-10 sampai K-37 untuk engine media (subbagian .1), K-110 sampai K-137 untuk engine kreatif (subbagian .2), K-140 sampai K-143 untuk aliran antar-engine (E.3).

**Cara membaca baris Input di bagian B sampai E.** Id lapis khusus `L3.OPS68.<NAMA>_E12` mengisi `L2.E12.<NAMA>`, dan `L3.OPS68.<NAMA>_E8` mengisi `L2.E8.<NAMA>`. Bila keduanya disebut, isian ada di id lapis khusus dan id engine **tidak** diisi. Id engine yang disebut sendirian diisi langsung.

Istilah tetap di dokumen ini:
- **kanal** = dimensi `c`, enam di lapis umum: `media televisi` ("televisi"), `media digital dan performa` ("digital"), `media luar ruang` ("luar ruang"), `media cetak dan radio` ("cetak"), `retainer kreatif`, `fee proyek kampanye`;
- **lini** = lini jasa engine kreatif: `retainer kreatif bulanan` ("retainer") dan `proyek kampanye dan produksi konten` ("proyek"). Retainer hanya dijual di kanal `retainer kreatif`, proyek hanya di kanal `fee proyek kampanye`; pasangan lini × kanal lain nol;
- **NTB** = nilai transaksi bruto, yaitu nilai media yang dibayar pengiklan (K-11); **pemilik media** = pemasok engine media;
- **unit** = slot, seribu tayang, atau titik reklame di engine media; akun retainer atau kampanye di engine kreatif;
- **bahan** = bahan cetak contoh dan properti produksi, satu macam, hanya di engine kreatif.

Urutan hitung yang aman: B.1, C.1, D.1 (media), B.2, C.2, D.2 (kreatif), H (SDM; butuh upah harian kedua engine), I dan J (aset, sewa), E (pool, beban pokok, aliran antar-engine), lalu F, G, dan K sampai N.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Jumlah orang, unit, jam, stok blok, dan satuan bahan boleh pecahan. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Nilai media per unit, tarif jasa, tarif beli blok, harga bahan, biaya dinas, dan biaya subkontraktor adalah harga **tanpa PPN**.

**K-02† Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, utang lain-lain, akrual, utang gaji, utang BPJS, aset kontrak, uang muka dinas, piutang refund, utang biaya langsung, uang muka pengiklan). Bila suatu saldo tidak diisi di `saldo_awal.csv`, saldo pembukanya nol. Tiga saldo pembuka perlu dibaca khusus:
- **uang muka kontrak** pembuka (400 juta, K-119) dianggap sudah dipungut PPN-nya **sebelum** horizon, jadi tidak menambah dasar PPN keluaran saat diakui;
- **piutang kanal media AGEN** pembuka masih disusun menurut cara lama (PPN atas nilai media penuh), sedangkan piutang tiap akhir bulan memakai cara K-90. Selisih cara itu tidak dikoreksi: ia ikut penurunan piutang Januari, sehingga arus kas operasi dan kas Januari memuat penyesuaian **sekali**. Hitung apa adanya dari saldo pembuka;
- **uang muka pengiklan** pembuka (1.900 juta, K-26) juga masih menurut cara lama, yaitu atas seluruh NTB prinsipal, sedangkan saldo tiap akhir bulan hanya atas bagian yang tidak dijual kredit. Selisih cara itu ikut penurunan uang muka Januari, sehingga arus kas operasi dan kas Januari berkurang **sekali**. Arahnya berlawanan dengan penyesuaian piutang di atas. Hitung apa adanya dari saldo pembuka.

**K-03 Nilai bulan berikut di bulan terakhir.** Beberapa target stok memakai arus bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral).

**K-05† Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur (10, 9, 10), jadi 21, 19, dan 21 hari. Hari libur mencakup libur nasional **dan** akhir pekan. Hari kerja dipakai untuk jam tersedia orang dan alat (K-30, K-110, K-111) dan upah harian (K-52); semua saldo berbasis hari memakai hari **kalender** bulan itu.
Input: L1.1.HARI_LIBUR.

**K-06† Status bulan.** Semua bulan berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians beban pokok (K-136) dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah yang diisi di Januari sudah berlaku penuh di Januari. Di masukan ini indeks inflasi 1,004; 1,010024; 1,01507412 dan indeks upah 1,06 di ketiga bulan. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), dasar dan tarif pool kedua engine (K-32, K-32a, K-129, K-129a), biaya pemasangan media luar ruang (K-29), biaya dinas (K-126), dan biaya subkontraktor (K-127).
- Diindeks upah: gaji pokok + tunjangan (K-51) dan tarif jam harian (K-52).
- Tidak diindeks (nilai nominal bulan itu): nilai media per unit, fee kinerja per unit, tarif beli blok, semua persen engine media, tarif jasa kreatif, harga bahan, biaya langsung lain, beban penjualan khusus kedua engine, uang muka kontrak, deposit, biaya bersama antarentitas, imbalan kerja, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Semua input skenario kosong di masukan ini (faktor 1). Bila diisi, faktor (1 + persen skenario) dikalikan ke:
- SKEN_VOL: unit terjual media (K-11) dan unit ditagih kreatif (K-112), tidak termasuk unit tanpa tagihan;
- SKEN_HARGA: nilai media per unit (K-11) dan tarif jasa (K-113);
- SKEN_BAHAN: tarif beli blok (K-28a), biaya pemasangan (K-29), dan harga bahan (K-124);
- SKEN_ENERGI: pool utilitas operasi engine kreatif, bagian dasar dan bagian bertarif (K-129, K-129a);
- SKEN_UPAH: dasar upah bulanan dan upah harian (K-51, K-52).

Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Satu-satunya harga valas engine adalah harga bahan dalam USD di engine kreatif, yang dikonversi dengan kurs bulan itu; di masukan ini kosong. Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; seluruhnya kosong, jadi selisih kurs nol.
Input: L1.1.KURS, L2.E8.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

## B. Volume dan pendapatan

### B.1 Engine media (E12)

Semua hitungan per kanal `c`, hanya empat kanal media. "Hanya kanal AGEN" berarti nilainya nol di kanal berperan PRINSIPAL walaupun isiannya ada, dan sebaliknya.

**K-10 Peran dan pelanggan menurut kontrak.** Televisi, digital, dan cetak berperan AGEN; luar ruang berperan PRINSIPAL. Peran tetap sepanjang horizon.
- AGEN: pendapatan hanya komisi, rebate, dan fee kinerja (K-12). Nilai media bukan pendapatan; uang pengiklan yang dibayar tunai menjadi dana titipan (K-22) dan bagian kreditnya menimbulkan utang kepada pemilik media (K-23).
- PRINSIPAL: nilai media menjadi pendapatan bruto (K-13); blok titik reklame dibeli dan dibebankan (K-28, K-28a) dan biaya pemasangan ditanggung (K-29).

Pelanggan menurut kontrak di keempat kanal adalah `PENGGUNA`, yaitu pengiklan. Akibatnya promo kepada pengiklan mengurangi pendapatan (K-15).
Input: L3.OPS68.PERAN_E12 (L2.E12.PERAN), L3.OPS68.PELANGGAN_KONTRAK_E12 (L2.E12.PELANGGAN_KONTRAK).

**K-11 Unit terjual dan nilai transaksi bruto.** Per kanal:
- Unit terjual = unit terpesan × (1 + skenario volume). Unit digital dalam satuan yang diisi (50.000; 40.000; 60.000). Unit terjual tidak dibatasi kuota atau kapasitas dan tidak dikurangi pembatalan.
- NTB = unit terjual × nilai media per unit × (1 + skenario harga). NTB agen adalah NTB di kanal AGEN, NTB prinsipal adalah NTB di kanal PRINSIPAL.

NTB Januari: televisi 6.600 juta, digital 2.000 juta, luar ruang 4.500 juta, cetak 2.400 juta.
Input: L3.OPS68.VOL_JUAL_E12 (L2.E12.VOL_JUAL), L3.OPS68.HARGA_E12 (L2.E12.HARGA).

**K-12 Pendapatan peran agen.** Hanya kanal AGEN, per kanal:
- Komisi = NTB agen × tingkat komisi (televisi 8%, digital 7%, cetak 10%).
- Rebate pemilik media = NTB agen × persen insentif volume (2%; 1%; 1,5%).
- Fee kinerja = unit terjual agen × biaya layanan per unit (hanya digital, 1.200 per unit). Tidak terkena skenario harga.

Dasar komisi dan rebate adalah NTB **sebelum** refund. **Komisi neto** = komisi + rebate − komisi batal (K-14); fee kinerja tidak termasuk. Angka ini dipakai di K-22, K-23, dan K-80. Komisi neto Januari: televisi 649.440.000, digital 157.900.000, cetak 273.600.000.
Input: L3.OPS68.TAKE_RATE_E12 (L2.E12.TAKE_RATE), L3.OPS68.INSENTIF_PCT_E12 (L2.E12.INSENTIF_PCT), L3.OPS68.LAYANAN_UNIT_E12 (L2.E12.LAYANAN_UNIT).

**K-13 Pendapatan peran prinsipal.** Hanya luar ruang: penjualan media bruto = NTB prinsipal, sebelum refund. Diakui pada bulan unit terjual. Uang muka pengiklan (K-26) tidak menunda pengakuan.

**K-14 Kurang tayang dan refund.** Per kanal:
- Nilai refund = NTB × tingkat pembatalan (semua kanal).
- Kanal AGEN: refund **tidak** mengurangi pendapatan. Yang mengurangi pendapatan hanya **komisi batal** = nilai refund × tingkat komisi × porsi komisi yang dibalik (1). Rebate dan fee kinerja tidak dibalik. Refund agen mengurangi nilai ditagih (K-20) dan kewajiban kepada pemilik media (K-23), dan mengalir lewat piutang refund (K-21).
- Kanal PRINSIPAL: seluruh nilai refund mengurangi pendapatan (45; 39; 50 juta), dan unitnya kembali ke blok (K-28).

Input: L3.OPS68.REFUND_PCT_E12 (L2.E12.REFUND_PCT), L3.OPS68.PORSI_KOMISI_BALIK_E12 (L2.E12.PORSI_KOMISI_BALIK).

**K-15 Promo kepada pengiklan.** Per kanal, berurutan:
1. Promo = NTB × persen promo (hanya digital: 0,5%; 1%; 0,5%, jadi 10; 16; 12,6 juta).
2. Pendapatan sebelum promo = komisi + rebate + fee kinerja (K-12) + penjualan media bruto (K-13) − komisi batal − refund prinsipal (K-14).
3. Pengurang pendapatan = yang **lebih kecil** antara promo dan pendapatan sebelum promo (bila negatif, dipakai nol).
4. Beban promo = promo − pengurang pendapatan. Isinya hanya kelebihan promo di atas pendapatan kanal; di masukan ini nol.

Beban promo masuk beban penjualan (K-44), tetapi tidak masuk dasar PPN masukan, utang lain-lain, atau akrual.
Input: L3.OPS68.PROMO_PCT_E12 (L2.E12.PROMO_PCT).

**K-16 Pendapatan neto.** Pendapatan neto per kanal = pendapatan sebelum promo − pengurang pendapatan (K-15). Januari: televisi 649.440.000; digital 207.900.000; luar ruang 4.455.000.000; cetak 273.600.000. Angka ini masuk pendapatan bersih (K-142), tetapi **bukan** dasar piutang (K-90, memakai tagihan kredit K-20) dan **bukan** dasar PPN keluaran (K-80).

**K-17 Blok engine media yang tidak hidup.** Isian berikut kosong dan semua saldo pembukanya nol, jadi angkanya nol: poin loyalitas, insentif kepada mitra, dompet pelanggan, pungutan pihak ketiga, dana jamaah, kas dibatasi di rekening penampung, biaya pihak ketiga per unit, biaya kartu, kompensasi keluhan, kerugian penipuan, kasbon pemandu, dan porsi penjualan ke engine lain dari engine media. Dana titipan (K-22) karena itu tetap di kas biasa. Kuota blok maksimum (110 unit) hanya cek; pembelian blok tidak dibatasi kuota.
Input (kosong): L2.E12.POIN_PCT, L2.E12.TEBUS_POIN_PCT, L2.E12.HANGUS_POIN_PCT, L2.E12.INSENTIF_MITRA_PCT, L2.E12.DOMPET_PCT, L2.E12.HARI_DOMPET, L2.E12.PUNGUTAN_PCT, L2.E12.HARI_SETOR_PUNGUTAN, L2.E12.SETORAN_JAMAAH, L2.E12.PORSI_JAMAAH, L2.E12.PORSI_PENAMPUNG, L2.E12.PIHAK3_UNIT, L2.E12.KARTU_PCT, L2.E12.KOMP_PCT, L2.E12.FRAUD_PCT, L2.E12.HARI_KASBON, L2.E12.PORSI_INTERNAL.
Input (hanya cek): L3.OPS68.KUOTA_MAKS_E12 (L2.E12.KUOTA_MAKS).

**K-18 Beban penjualan khusus engine media.** Nominal rupiah per kanal per bulan (di masukan: televisi 25 juta di Maret). Tidak diindeks. Disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tetapi tidak masuk akrual (K-66).
Input: L2.E12.BEBAN_JUAL_LAIN.

### B.2 Engine kreatif (E8)

**K-110 Tenaga per peran dan jam tersedia.** Per peran:
- Orang bulanan peran = jumlah orang kelompok LANGSUNG (K-50; 80 orang) × porsi peran (0,13; 0,5; 0,12). Hasilnya 10,4; 40; 9,6 orang. Porsi peran berjumlah 0,75, bukan 1; 20 orang sisanya adalah tim media (K-30). Porsi biaya bersama **tidak** dikalikan lagi di sini.
- Pekerja lepas harian diisi langsung: 4 orang di kreator dan desainer.
- Hari hadir per orang = hari kerja (K-05) − hari tidak hadir (1; 1,5; 1).
- **Jam tersedia reguler** = (orang bulanan peran + pekerja harian peran) × jam kerja per hari (8) × hari hadir. Januari: 1.664; 6.864; 1.536 jam.
- **Jam kapasitas** = jam tersedia reguler + jam lembur peran (200 jam kreator dan desainer, 40 jam manajer akun). Jam lembur hanya menambah kapasitas; biaya lembur dihitung lewat persen lembur di K-51.
- Jam pekerja harian = pekerja harian peran × jam kerja per hari × hari hadir (624; 560; 624 jam). Angka ini dasar upah harian (K-52).

Input: L3.OPS68.PORSI_PERAN_E8 (L2.E8.PORSI_PERAN), L3.OPS68.HC_HARIAN_R_E8 (L2.E8.HC_HARIAN_R), L3.OPS68.JAM_SHIFT_E8 (L2.E8.JAM_SHIFT), L3.OPS68.HARI_ABSEN_E8 (L2.E8.HARI_ABSEN), L3.OPS68.JAM_LEMBUR_E8 (L2.E8.JAM_LEMBUR).

**K-111 Peralatan.** Jam alat tersedia = jumlah unit × jam operasi per hari × hari kerja × (1 − porsi waktu henti). Angka ini **tidak membatasi volume dan tidak menimbulkan biaya**; ia hanya dipakai utilisasi alat dan cek kapasitas (memo). Jam alat yang dibutuhkan lini dihitung di K-122.
Input: L2.E8.UNIT_ALAT, L2.E8.JAM_OPERASI_ALAT, L2.E8.HENTI_ALAT_PCT.

**K-112 Volume.** Per lini × kanal, lalu dijumlah per lini:
- Unit ditagih = (permintaan − ditolak karena kapasitas) × (1 + skenario volume). Retainer 14; 14; 15. Proyek 12; 6; 13 (Maret 15 diminta, 2 ditolak).
- Unit tanpa tagihan (pekerjaan di luar lingkup) diisi langsung: proyek Maret 1. Unit ini **di luar** unit ditagih.
- **Unit dikerjakan** = unit ditagih + unit tanpa tagihan. Proyek Maret 14.

Pendapatan memakai unit ditagih; jam orang, jam alat, bahan, dinas, dan subkontraktor memakai unit dikerjakan. Volume tidak dibatasi kapasitas.
Input: L3.OPS68.PERMINTAAN_E8 (L2.E8.PERMINTAAN), L3.OPS68.TOLAK_UNIT_E8 (L2.E8.TOLAK_UNIT), L3.OPS68.VOL_TAK_TAGIH_E8 (L2.E8.VOL_TAK_TAGIH).

**K-113 Pendapatan kotor.** Unit ditagih × tarif per unit × (1 + skenario harga). Diakui pada bulan layanan diberikan. Tarif tidak diindeks.
Input: L3.OPS68.HARGA_E8 (L2.E8.HARGA).

**K-114 Diskon kontrak dan potongan KPI.** Per lini × kanal: diskon = pendapatan kotor × persen diskon (retainer 5%); potongan KPI = (pendapatan kotor − diskon) × persen potongan (proyek 2%). Keduanya mengurangi pendapatan.
Input: L3.OPS68.DISKON_PCT_E8 (L2.E8.DISKON_PCT), L3.OPS68.POTONGAN_SLA_PCT_E8 (L2.E8.POTONGAN_SLA_PCT).

**K-115 Penagihan ulang biaya dinas.** Per lini = biaya dinas lini itu (K-126, sudah diindeks) × porsi ditagihkan ulang (hanya proyek, 60%) × (unit ditagih ÷ unit dikerjakan, K-112). Jadi hanya perjalanan atas unit yang **ditagih** yang ditagihkan ulang; bagian unit tanpa tagihan (Maret 1 dari 14 kampanye) tetap menjadi beban. Bila unit dikerjakan nol, hasilnya nol. Nilainya 50.601.600; 25.452.604,80; 55.423.046,95. Dianggap **diterima tunai** bulan itu: tidak menimbulkan piutang, tidak ikut aset kontrak, dan tidak terkena porsi penjualan internal. Seluruhnya kena PPN keluaran (K-80). Bukan dasar komisi lapis umum dan tidak mengurangi biaya dinas di beban pokok.
Input: L2.E8.TAGIH_DINAS_PCT.

**K-116 Pendapatan neto.** Pendapatan neto per lini × kanal = pendapatan kotor − diskon − potongan KPI: retainer 1.064.000.000; 1.064.000.000; 1.140.000.000 dan proyek 2.352.000.000; 1.176.000.000; 2.675.400.000. Angka ini **sebelum** eliminasi penjualan internal (K-142) dan tidak memuat penagihan ulang biaya dinas.

**K-118 Beban penjualan khusus engine kreatif.** Nominal rupiah per kanal per bulan (di kanal fee proyek kampanye: 15; 10; 20 juta). Perlakuannya sama dengan K-18.
Input: L2.E8.BEBAN_JUAL_LAIN.

---

## C. Dana pelanggan, tagihan, dan jam kerja

### C.1 Engine media (E12): dana pengiklan, tagihan, dan kewajiban kepada pemilik media

"Porsi kredit" adalah bagian nilai yang ditagihkan dengan tempo (televisi 85%, digital 60%, luar ruang 50%, cetak 70%); sisanya dibayar pengiklan pada saat pemesanan.

**K-20 Nilai ditagih dan tagihan kredit.** Per kanal:
- Nilai ditagih = NTB − nilai refund (K-14) + fee kinerja (K-12). Promo (K-15) **tidak** mengurangi nilai ditagih.
- Tagihan kredit = nilai ditagih × porsi kredit, **tanpa PPN**. Di kanal AGEN angka ini memuat nilai media penuh, bukan komisi saja: Januari televisi 5.497,8 juta, sedangkan pendapatannya 649,44 juta.
- **PPN atas tagihan kredit** = dasar PPN keluaran kanal itu (K-80) × porsi kredit × porsi kena PPN × tarif PPN. Di kanal AGEN dasarnya hanya komisi neto + fee kinerja, **bukan** nilai media; di luar ruang nilai ditagih penuh. Januari: televisi 60.722.640; digital 14.381.400; luar ruang 245.025.000; cetak 21.067.200.

Tagihan kredit + PPN atas tagihan kredit adalah dasar piutang usaha (K-90).

Input: L3.OPS68.PORSI_KREDIT_E12 (L2.E12.PORSI_KREDIT).

**K-21 Refund dibayar dan piutang refund.** Hanya kanal AGEN, per kanal:
- Refund dibayar kepada pengiklan = nilai refund agen × (1 − porsi kredit). Refund atas bagian kredit sudah mengurangi nilai ditagih.
- Saldo piutang refund dari pemilik media = refund dibayar bulan itu × hari menunggu kredit refund (21; 14; 14) ÷ hari kalender. Dihitung ulang tiap bulan.
- Refund dikonfirmasi = piutang refund akhir bulan lalu + refund dibayar − piutang refund akhir bulan itu.

Aset operasi lain (K-95).
Input: L3.OPS68.HARI_REFUND_E12 (L2.E12.HARI_REFUND).
Saldo awal: L2.E12.PIUT_REFUND per kanal.

**K-22 Dana titipan pengiklan.** Hanya kanal AGEN, per kanal, berurutan:
1. Dana diterima = NTB agen × (1 − porsi kredit). Fee kinerja tidak termasuk.
2. Komisi dipotong = komisi neto (K-12) × (1 − porsi kredit).
3. Target saldo akhir = (dana diterima − komisi dipotong) × hari dana tertahan (5; 3; 7) ÷ hari kalender.
4. Setoran ke pemilik media = saldo akhir bulan lalu + dana diterima − refund dikonfirmasi (K-21) − komisi dipotong − target saldo akhir, **minimal nol**.
5. Saldo akhir = saldo akhir bulan lalu + dana diterima − setoran − refund dikonfirmasi − komisi dipotong. Bila setoran tidak terpotong batas nol, saldo akhir sama dengan target.

Contoh televisi Januari: target (990.000.000 − 97.416.000) × 5 ÷ 31 = 143.965.161,29. Liabilitas operasi lain (K-96).
Input: L3.OPS68.HARI_TITIP_E12 (L2.E12.HARI_TITIP).
Saldo awal: L2.E12.DANA_TITIPAN per kanal.

**K-23 Utang pemilik media atas penjualan kredit.** Hanya kanal AGEN, per kanal:
- Kewajiban baru = (NTB agen − refund agen − komisi neto) × porsi kredit.
- Setoran = utang akhir bulan lalu + kewajiban baru − kewajiban baru × hari utang (30; 20; 25) ÷ hari kalender, **minimal nol**.
- Saldo akhir = saldo akhir bulan lalu + kewajiban baru − setoran. Bila setoran tidak terpotong batas nol, saldo akhir = kewajiban baru × hari utang ÷ hari kalender; faktor hari boleh di atas 1 (30 ÷ 28).

Tanpa PPN. Liabilitas operasi lain (K-96).
Input: L3.OPS68.HARI_UTANG_PEMASOK_E12 (L2.E12.HARI_UTANG_PEMASOK).
Saldo awal: L2.E12.UTANG_PEMASOK per kanal.

**K-26 Uang muka pengiklan.** Hanya bagian yang **tidak dijual kredit** yang dibayar di muka; bagian kredit ditagih dengan tempo dan menjadi piutang (K-20, K-90). Per kanal, dua langkah:
1. NTB prinsipal yang tidak dijual kredit, bulan itu = NTB prinsipal (K-11, sebelum refund) × (1 − porsi kredit kanal bulan itu). Kanal AGEN nol.
2. Saldo uang muka akhir bulan = angka langkah 1 untuk **bulan berikut** (K-03; untuk Maret angka Maret sendiri) × hari membayar sebelum tayang (15) ÷ hari kalender **bulan itu**.

Hanya luar ruang, porsi kredit 50%. Januari: 3.900 juta × (1 − 50%) = 1.950 juta; 1.950 juta × 15 ÷ 31 = 943.548.387,10. Dihitung ulang tiap bulan dan **tanpa PPN**.

**Saldo pembuka** (1.900 juta) masih disusun menurut cara lama, yaitu atas seluruh NTB prinsipal tanpa dikurangi porsi kredit. Pakai apa adanya; jangan dikoreksi. Penurunan saldo di Januari, dari saldo pembuka ke saldo langkah 2, seluruhnya mengurangi arus kas operasi dan kas Januari. Jadi kas Januari memuat penyesuaian **sekali** akibat perbedaan cara itu, bukan hanya gerak usaha bulan itu. Februari dan Maret tidak memuat penyesuaian. Laba tidak terpengaruh.

Liabilitas operasi lain (K-96); terpisah dari uang muka kontrak engine kreatif (K-119) dan uang muka pelanggan lapis umum (K-93).
Input: L3.OPS68.HARI_MUKA_E12 (L2.E12.HARI_MUKA), L3.OPS68.PORSI_KREDIT_E12 (L2.E12.PORSI_KREDIT).
Saldo awal: L2.E12.UM_PELANGGAN per kanal.

### C.2 Engine kreatif (E8): dasar tagihan dan jam kerja

**K-119 Aset kontrak, uang muka kontrak, dan dasar tagihan.** Per kanal, berurutan:
1. **Aset kontrak (pekerjaan selesai belum ditagih)**, saldo akhir = pendapatan neto kanal bulan itu (K-116) × hari belum ditagih (retainer 5, fee proyek 20) ÷ hari kalender. Dihitung ulang tiap bulan, tanpa PPN.
2. **Uang muka kontrak diterima** diisi per bulan (fee proyek 600 juta di Januari, 900 juta di Maret). Diterima tunai. Isian ini **belum** termasuk PPN; PPN keluarannya terutang pada bulan diterima (lihat bawah), sedangkan liabilitas kontrak dicatat tanpa PPN.
3. **Pendapatan diakui dari uang muka** = yang **lebih kecil** antara (liabilitas kontrak akhir bulan lalu + uang muka diterima bulan itu) dan pendapatan neto kanal bulan itu. Fee proyek: 1.000 juta (saldo pembuka 400 + 600); 0; 900 juta.
4. **Liabilitas kontrak**, saldo akhir = saldo akhir bulan lalu + uang muka diterima − pendapatan diakui dari uang muka. Nol di akhir setiap bulan pada masukan ini.
5. **Dasar tagihan** = pendapatan neto kanal − (aset kontrak akhir bulan itu − aset kontrak akhir bulan lalu) − pendapatan diakui dari uang muka. Tidak dibatasi nol.

Pengakuan dari uang muka **bukan tambahan pendapatan**; ia hanya mengeluarkan bagian yang sudah dibayar dari dasar tagihan. Sesudah dikurangi porsi penjualan internal (K-142), dua angka diturunkan darinya:
- **dasar piutang** (K-90) = dasar tagihan × (1 − porsi internal); uang muka tidak menimbulkan piutang;
- **dasar PPN keluaran** (K-80) = (dasar tagihan + uang muka kontrak diterima bulan itu) × (1 − porsi internal). Jadi PPN atas uang muka dipungut saat uang diterima, dan tidak dipungut lagi saat pendapatannya diakui.

Saldo pembuka uang muka (400 juta) dianggap sudah dipungut PPN-nya sebelum horizon: pengakuannya di Januari mengurangi dasar tagihan tanpa menambah dasar PPN.
Contoh fee proyek Januari: 2.352.000.000 − (1.517.419.354,84 − 1.500.000.000) − 1.000.000.000 = 1.334.580.645,16; dasar PPN keluarannya (1.334.580.645,16 + 600.000.000) × 0,97 = 1.876.543.225,81.
Aset kontrak masuk aset operasi lain (K-95), liabilitas kontrak masuk liabilitas operasi lain (K-96); keduanya **tidak** dikurangi porsi internal.
Input: L3.OPS68.HARI_BELUM_TAGIH_E8 (L2.E8.HARI_BELUM_TAGIH), L3.OPS68.UM_KONTRAK_TERIMA_E8 (L2.E8.UM_KONTRAK_TERIMA).
Saldo awal: L2.E8.ASET_BELUM_TAGIH dan L2.E8.PDPT_MUKA per kanal.

**K-120 Jam per unit dan porsi jam tidak tertagih.** Jam tertagih per unit diisi per lini × peran (perencana strategi; kreator; manajer akun): retainer 40; 150; 45 (jumlah 235) dan proyek 50; 230; 50 (jumlah 330). Porsi jam tambahan per lini: pekerjaan ulang (retainer 3%, proyek 6%), mutu dan penyeliaan (3%; 4%), tunggu dan perjalanan (0; 2%). Ketiganya dijumlah lurus dan dikenakan pada jam semua peran.
Input: L3.OPS68.JAM_UNIT_E8 (L2.E8.JAM_UNIT), L3.OPS68.ULANG_PCT_E8 (L2.E8.ULANG_PCT), L3.OPS68.QC_PCT_E8 (L2.E8.QC_PCT), L3.OPS68.TUNGGU_PCT_E8 (L2.E8.TUNGGU_PCT).

**K-121 Jam dibutuhkan, utilisasi, dan porsi kapasitas terserap.** Per peran, dijumlahkan atas lini:
- Jam tertagih = unit ditagih × jam per unit.
- Jam tanpa tagihan = unit tanpa tagihan × jam per unit.
- Jam pekerjaan ulang, mutu, dan tunggu = unit **dikerjakan** × jam per unit × porsi masing-masing.
- **Jam dibutuhkan** = jumlah kelima angka itu. Januari perencana strategi: 14 × 40 × 1,06 + 12 × 50 × 1,12 = 1.265,6 jam.

Lalu:
- Utilisasi total peran = jam dibutuhkan ÷ jam tersedia **reguler** peran (K-110, tanpa lembur).
- **Utilisasi peran penentu** = utilisasi total yang **terbesar** di antara ketiga peran: 0,872266; 0,726128; 0,976237 (manajer akun di ketiga bulan). Dipakai faktor serap overhead (K-131).
- **Porsi kapasitas terserap** = min(1; jumlah jam dibutuhkan semua peran ÷ jumlah jam **kapasitas** semua peran, termasuk lembur): 0,768886; 0,614763; 0,864800. Dipakai pembebanan upah langsung (K-133).

Engine ini tidak punya blok shift: jam yang melebihi kapasitas tidak dibatasi dan tidak menimbulkan biaya tambahan.

**K-122 Jam orang dan jam alat per lini (dasar alokasi).** Per lini:
- Jam orang = unit dikerjakan × jumlah jam per unit ketiga peran × (1 + porsi ulang + porsi mutu + porsi tunggu). Januari retainer 14 × 235 × 1,06 = 3.487,4; proyek 12 × 330 × 1,12 = 4.435,2.
- Jam alat = unit dikerjakan × jumlah jam alat per unit kedua peralatan × (1 + porsi ulang). Porsi mutu dan tunggu **tidak** menambah jam alat. Januari retainer 14 × 146 × 1,03 = 2.105,32; proyek 12 × 244 × 1,06 = 3.103,68.

Input: L2.E8.JAM_ALAT_UNIT.

---

## D. Persediaan dan biaya langsung

### D.1 Engine media (E12)

**K-28 Unit blok titik reklame.** Per kanal, berurutan:
1. Unit dipakai = unit terjual prinsipal × (1 − tingkat pembatalan). Luar ruang 89,1; 77,22; 99. Nol di kanal AGEN.
2. Unit hangus = stok akhir bulan lalu × porsi hangus (3%).
3. Target stok akhir = unit dipakai **bulan berikut** (K-03) × hari stok (10) ÷ hari kalender **bulan itu**.
4. Pembelian = unit dipakai + unit hangus + target stok akhir − stok akhir bulan lalu, **minimal nol**. Januari 89,1 + 0,84 + 24,909677 − 28 = 86,849677.
5. Stok akhir = stok akhir bulan lalu + pembelian − unit dipakai − unit hangus.

Ketiga kanal AGEN punya stok pembuka 1 unit bernilai nol; stok itu tidak dipakai, tidak hangus, dan nilainya tetap nol.
Input: L3.OPS68.HARI_STOK_BLOK_E12 (L2.E12.HARI_STOK_BLOK), L3.OPS68.HANGUS_PCT_E12 (L2.E12.HANGUS_PCT).
Saldo awal: L2.E12.STOK_UNIT per kanal.

**K-28a Nilai blok: rata-rata tertimbang bulanan.** Per kanal:
- Nilai pembelian = pembelian (unit) × tarif beli blok (38 juta) × (1 + skenario bahan).
- Harga rata-rata = (saldo Rp akhir bulan lalu + nilai pembelian) ÷ (stok akhir bulan lalu + pembelian). Bila pembaginya nol, harga nol. Di masukan ini 38 juta di ketiga bulan.
- Beban pokok blok terjual = unit dipakai × harga rata-rata; kerugian blok hangus = unit hangus × harga rata-rata. Keduanya beban pokok (K-37).
- Saldo Rp akhir = saldo akhir bulan lalu + nilai pembelian − beban pokok blok terjual − kerugian blok hangus.

Nilai pembelian blok adalah dasar PPN masukan engine dan dasar utang biaya langsung (K-29c); ia **bukan** "pembelian bahan" lapis umum (K-91).
Input: L3.OPS68.HARGA_BELI_E12 (L2.E12.HARGA_BELI).
Saldo awal: L2.E12.SALDO_BLOK per kanal.

**K-28b Deposit kepada pemilik media.** Per kanal:
- Deposit dibayar: nominal per bulan (luar ruang 300 juta di Februari), tunai, tanpa PPN.
- Deposit dipakai = yang **lebih kecil** antara (saldo akhir bulan lalu + deposit dibayar) dan (nilai pembelian blok × porsi dilunasi deposit, 25%): 200; 300; 0 juta.
- Saldo akhir = saldo akhir bulan lalu + dibayar − dipakai; nol di akhir setiap bulan pada masukan ini.

Aset operasi lain (K-95). Deposit dipakai mengurangi dasar utang biaya langsung (K-29c), tetapi tidak mengurangi dasar PPN masukan.
Input: L2.E12.DEPOSIT_BAYAR, L3.OPS68.PORSI_DEPOSIT_E12 (L2.E12.PORSI_DEPOSIT).
Saldo awal: L2.E12.DEPOSIT per kanal.

**K-29 Biaya pemasangan media luar ruang.** (Label engine: biaya tur dan akomodasi.) Per kanal = jumlah biaya per unit kedua komponen (cetak dan pasang materi 2,5 juta; izin dan pajak reklame 1,5 juta) × unit blok **dipakai** (K-28 butir 1) × indeks inflasi × (1 + skenario bahan). Hanya luar ruang: 357.825.600 di Januari. Beban pokok (K-37), dasar PPN masukan engine, dan dasar utang biaya langsung.
Input: L2.E12.BIAYA_UNIT.

**K-29a Selisih tagihan pemilik media.** Per kanal = NTB agen × persen selisih (televisi 0,1%, cetak 0,2%). Hanya kanal AGEN. Beban pokok, dibayar tunai bulan itu: tanpa PPN masukan, utang, atau akrual.
Input: L3.OPS68.SELISIH_PCT_E12 (L2.E12.SELISIH_PCT).

**K-29c Utang biaya langsung dan dasar PPN masukan engine media.**
- Saldo utang per kanal = (nilai pembelian blok − deposit dipakai + biaya pemasangan) × (1 + tarif PPN × porsi PPN masukan) × hari utang (30) ÷ hari kalender. Dihitung ulang tiap bulan; termasuk PPN. Liabilitas operasi lain (K-96).
- Dasar PPN masukan engine media = nilai pembelian blok + biaya pemasangan (3.658.113.341,94 di Januari). Deposit dipakai tidak mengurangi dasar ini (K-81).

Kedua biaya ini tidak masuk utang usaha bahan (K-91), utang lain-lain (K-92), atau akrual (K-66).
Input: L3.OPS68.HARI_UTANG_BIAYA_E12 (L2.E12.HARI_UTANG_BIAYA).
Saldo awal: L2.E12.UTANG_BIAYA per kanal.

### D.2 Engine kreatif (E8)

Semua biaya di subbagian ini memakai **unit dikerjakan** (K-112) dan seluruhnya menjadi beban pokok bulan itu.

**K-123 Pemakaian bahan.** Per lini = unit dikerjakan × bahan per unit (retainer 4, proyek 40) × (1 + porsi pekerjaan ulang lini) × (1 + selisih pemakaian, 3%). Januari proyek: 12 × 40 × 1,06 × 1,03 = 524,064. Pemakaian total = jumlah kedua lini.
Input: L2.E8.RESEP, L2.E8.SELISIH_PAKAI.

**K-124 Pembelian dan stok bahan.**
- Harga beli = harga beli rupiah × (1 + skenario bahan); tidak diindeks inflasi.
- Target stok akhir = pemakaian total **bulan berikut** (K-03) × hari stok (20) ÷ hari kalender **bulan itu**.
- Jumlah dibeli = pemakaian + target stok akhir − stok akhir bulan lalu, **minimal nol**. Januari 583,4744 + 207,382194 − 250 = 540,856594.
- Stok akhir = stok akhir bulan lalu + dibeli − pemakaian. Nilai pembelian = jumlah dibeli × harga beli.

Nilai pembelian ini adalah satu-satunya "pembelian bahan" lapis umum (K-81, K-91).
Input: L2.E8.HARGA_LOKAL, L2.E8.DIO_BAHAN.
Saldo awal: L2.E8.STOK_UNIT.

**K-125 Nilai bahan: rata-rata tertimbang bulanan.** Harga rata-rata = (saldo Rp akhir bulan lalu + nilai pembelian) ÷ (stok akhir bulan lalu + jumlah dibeli); Maret 355.658,26. Biaya bahan per lini = pemakaian lini × harga rata-rata. Saldo Rp akhir = saldo akhir bulan lalu + nilai pembelian − pemakaian total × harga rata-rata.
Saldo awal: L2.E8.SALDO_BAHAN.

**K-126 Biaya dinas dan uang muka dinas.**
- Biaya dinas per lini = unit dikerjakan × perjalanan per unit (0,5; 2) × biaya per perjalanan (1,5 juta; 3,5 juta) × indeks inflasi. Seluruhnya masuk beban pokok (bruto).
- Saldo uang muka dinas = jumlah biaya dinas kedua lini × hari belum dipertanggungjawabkan (5) ÷ hari kalender. Dihitung ulang tiap bulan, tanpa PPN. Aset operasi lain (K-95).

Input: L2.E8.DINAS_UNIT, L2.E8.TARIF_DINAS, L2.E8.HARI_UM_DINAS.
Saldo awal: L2.E8.UM_DINAS.

**K-127 Produksi pihak ketiga dan biaya langsung lain.** Biaya subkontraktor per lini = unit dikerjakan × biaya per unit (4 juta; 65 juta) × indeks inflasi. Biaya langsung lain diisi nominal per bulan dan tidak diindeks (proyek 12 juta di Februari).
Input: L3.OPS68.SUBKON_UNIT_E8 (L2.E8.SUBKON_UNIT), L2.E8.BIAYA_LAIN.

**K-128 Aset pengembangan.** Tidak hidup: porsi kapitalisasi, masa amortisasi, dan sisa masa saldo pembuka kosong dan saldo pembukanya nol, jadi kapitalisasi, amortisasi, dan saldonya nol. Bila diisi, sebagian biaya SDM pool 1 dan 2 (K-129) dikapitalisasi dan diamortisasi garis lurus. Saldo pembuka diamortisasi garis lurus selama sisa masanya sampai habis; bila sisa masa kosong, saldo pembuka tidak diamortisasi.
Input (kosong): L2.E8.PORSI_KAPITAL, L2.E8.MASA_AMORT_PENGEMBANGAN, L2.E8.SISA_MASA_PENGEMBANGAN.
Saldo awal (nol): L2.E8.SALDO_PENGEMBANGAN.

---

## E. Upah langsung, pool biaya, beban pokok, dan aliran antar-engine

"Tujuan PABRIK" dan kelompok SDM "pabrik" pada lapis umum di paket ini berarti operasi layanan (studio, perangkat, dan staf penyelia). "Porsi bersama" berarti porsi biaya bersama K-141: engine media 0,25 dan engine kreatif 0,75.

### E.1 Engine media (E12)

**K-30 Jam layanan dan utilisasi.**
- Jam layanan per kanal = unit terjual × jam layanan per unit (4; 0,02; 6; 2). Januari 1.200; 1.000; 540; 320, jumlah 3.060.
- Jam tersedia = (jumlah orang LANGSUNG (80) × porsi bersama 0,25 + tenaga lepas harian 2) × jam kerja per hari (8) × hari kerja = 3.696; 3.344; 3.696 jam. Tidak dikurangi hari tidak hadir.
- Utilisasi layanan = jumlah jam layanan ÷ jam tersedia: 0,827922; 0,729067; 0,952381. Boleh di atas 1. Engine ini tidak punya blok shift.

Input: L3.OPS68.JAM_LAYANAN_UNIT_E12 (L2.E12.JAM_LAYANAN_UNIT), L2.E12.JAM_KERJA_ORANG, L2.E12.HC_HARIAN.

**K-31 Upah layanan per kanal.** Biaya SDM kelompok LANGSUNG (K-58, termasuk upah harian **kedua** engine) × porsi bersama 0,25, dibagi ke kanal menurut porsi jam layanan kanal itu. Seluruhnya terserap: tidak terkena faktor serap dan tidak ada beban tenaga menganggur di engine ini.

**K-32 Pool biaya layanan engine media.** Sembilan pool:

| No | Pool | Isi | Porsi variabel | Basis alokasi |
|---|---|---|---|---|
| 1 | Upah tidak langsung | Biaya SDM TIDAK_LANGSUNG × porsi bersama | 30% | jam layanan |
| 2 | Gaji staf layanan | Biaya SDM STAF_PABRIK × porsi bersama | – | jam layanan |
| 3 | Penyusutan ruang dan peralatan layanan | (Penyusutan aset tetap + penyusutan aset hak guna bertujuan PABRIK, K-62, K-64) × porsi bersama | – | luas ruang |
| 4 | Sistem reservasi dan distribusi | Bagian dasar: dasar × indeks inflasi | 50% | unit terjual |
| 5 | Pusat layanan pelanggan | Bagian dasar: dasar × indeks inflasi | 40% | jam layanan |
| 6 | Biaya tetap gerbang pembayaran dan bank | Dasar × indeks inflasi | – | unit terjual |
| 7 | Pemeliharaan platform dan konten | Dasar × indeks inflasi | – | jam sistem |
| 8 | Asuransi dan jaminan usaha perjalanan | Dasar × indeks inflasi | – | unit terjual |
| 9 | Utilitas dan perawatan ruang layanan | Dasar × indeks inflasi | – | luas ruang |

Nama pool mengikuti label engine. Jam sistem = unit terjual × jam sistem per unit; luas ruang diisi per kanal (40; 60; 30; 50). Unit terjual keempat kanal dijumlah apa adanya, jadi digital menerima hampir seluruh pool 4, 6, dan 8. Pool 4 sampai 9, termasuk bagian bertarif (K-32a), adalah pool tunai: masuk akrual (K-66), dasar PPN masukan (K-81), dan utang lain-lain (K-92).
Input: L2.E12.POOL_SISTEM_DASAR, L2.E12.POOL_PUSAT_LAYANAN_DASAR, L2.E12.POOL_GATEWAY_DASAR, L2.E12.POOL_PLATFORM_DASAR, L2.E12.POOL_JAMINAN_DASAR, L2.E12.POOL_RUANG_DASAR, L2.E12.JAM_SISTEM_UNIT, L2.E12.LUAS_KANAL, L2.E12.POOL_VAR_PCT.

**K-32a Bagian pool yang mengikuti kegiatan.** Di atas bagian dasarnya:
- pool 4: tarif 60 per unit × jumlah unit terjual semua kanal × indeks inflasi, dibagi ke kanal menurut unit terjual;
- pool 5: tarif 8.000; 8.000; 8.500 per jam × jumlah jam layanan semua kanal × indeks inflasi, dibagi menurut jam layanan.

Bagian ini dibebankan **langsung** ke kanal: tidak dipecah variabel dan tetap, dan tidak terkena faktor serap.
Input: L2.E12.POOL_SISTEM_TARIF, L2.E12.POOL_PUSAT_LAYANAN_TARIF.

**K-34 Faktor serap dan beban kapasitas menganggur.** Bagian variabel pool = nilai pool (pool 4 dan 5: bagian dasar) × porsi variabel; sisanya bagian tetap. Faktor serap = min(1; utilisasi layanan ÷ utilisasi normal 0,85) = 0,974026; 0,857726; 1. Bagian tetap × faktor serap diserap; sisanya **beban kapasitas menganggur** (5.305.244,41; 30.955.428,16; 0), langsung ke beban pokok tanpa dibagi ke kanal. Bagian variabel selalu terserap penuh.
Input: L2.E12.KAP_NORMAL.

**K-35 Alokasi pool.** (Variabel + tetap terserap) tiap pool dibagi **langsung** ke kanal menurut porsi basis kanal terhadap jumlah basis semua kanal, tanpa tahap antarpool. **Overhead per kanal** = jumlah alokasi sembilan pool + bagian mengikuti kegiatan (K-32a). Bila jumlah basis suatu pool nol, pool itu masuk beban menganggur (tidak terjadi di sini).

**K-37 Beban pokok engine media.** Biaya langsung per kanal = beban pokok blok terjual + kerugian blok hangus (K-28a) + biaya pemasangan (K-29) + selisih tagihan (K-29a) + upah layanan (K-31) + overhead (K-35). Beban pokok engine = jumlah biaya langsung keempat kanal + beban kapasitas menganggur (K-34): 4.484.697.604,00; 3.987.316.255,06; 4.935.775.157,60. Engine ini tidak punya varians.

### E.2 Engine kreatif (E8)

**K-129 Pool biaya layanan engine kreatif.** Sepuluh pool:

| No | Pool | Isi | Porsi variabel | Basis alokasi |
|---|---|---|---|---|
| 1 | Upah tidak langsung | Biaya SDM TIDAK_LANGSUNG × porsi bersama | 20% | jam orang |
| 2 | Gaji staf penyelia | Biaya SDM STAF_PABRIK × porsi bersama | – | jam orang |
| 3 | Penyusutan peralatan layanan | (Penyusutan aset tetap + penyusutan aset hak guna bertujuan PABRIK) × porsi bersama | – | jam alat |
| 4 | Pemeliharaan dan kalibrasi peralatan | Bagian dasar: dasar × indeks inflasi | 40% | jam alat |
| 5 | Kendaraan operasional | Bagian dasar: dasar × indeks inflasi | 50% | jam orang |
| 6 | Akreditasi dan lisensi layanan | Dasar × indeks inflasi | – | unit dikerjakan |
| 7 | Utilitas operasi | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | 50% | jam alat |
| 8 | Asuransi operasi dan tanggung gugat | Dasar × indeks inflasi | – | jam orang |
| 9 | Pelatihan dan sertifikasi personel | Dasar × indeks inflasi | – | jam orang |
| 10 | Pemeliharaan fasilitas operasi | Dasar × indeks inflasi | – | luas area |

Jam orang dan jam alat per lini ada di K-122; unit dikerjakan di K-112; luas area diisi (retainer 300, proyek 500). Pool 4 sampai 10, termasuk bagian bertarif (K-129a), adalah pool tunai.
Input: L3.OPS68.POOL_PEML_ALAT_DASAR_E8 (L2.E8.POOL_PEML_ALAT_DASAR), L3.OPS68.POOL_KENDARAAN_DASAR_E8 (L2.E8.POOL_KENDARAAN_DASAR), L3.OPS68.POOL_LISENSI_DASAR_E8 (L2.E8.POOL_LISENSI_DASAR), L3.OPS68.POOL_UTIL_OPS_DASAR_E8 (L2.E8.POOL_UTIL_OPS_DASAR), L3.OPS68.POOL_ASURANSI_OPS_DASAR_E8 (L2.E8.POOL_ASURANSI_OPS_DASAR), L3.OPS68.POOL_PELATIHAN_DASAR_E8 (L2.E8.POOL_PELATIHAN_DASAR), L3.OPS68.POOL_PEML_FASILITAS_DASAR_E8 (L2.E8.POOL_PEML_FASILITAS_DASAR), L3.OPS68.POOL_VAR_PCT_E8 (L2.E8.POOL_VAR_PCT), L2.E8.LUAS_JASA.

**K-129a Bagian pool yang mengikuti kegiatan.** Di atas bagian dasarnya, semuanya × indeks inflasi:
- pool 4: tarif 3.000 per **jam alat** × jumlah jam alat kedua lini;
- pool 5: tarif 1.000 per **jam orang** × jumlah jam orang kedua lini;
- pool 7: tarif 2.500; 2.500; 2.700 per **jam alat** × jumlah jam alat kedua lini × (1 + skenario energi).

Bagian ini dibebankan **langsung** ke lini menurut basis tarifnya (jam alat untuk pool 4 dan 7, jam orang untuk pool 5), tanpa dipecah variabel dan tetap dan tanpa faktor serap.
Input: L2.E8.POOL_PEML_ALAT_TARIF, L2.E8.POOL_KENDARAAN_TARIF, L2.E8.POOL_UTIL_OPS_TARIF.

**K-131 Faktor serap dan beban kapasitas menganggur.** Pemisahan variabel dan tetap sama dengan K-34. Faktor serap = min(1; utilisasi peran penentu (K-121) ÷ utilisasi normal 0,85) = 1; 0,854269; 1. Bagian tetap yang tidak terserap menjadi **beban kapasitas menganggur** engine kreatif (hanya Februari, 68.901.018,20), langsung ke beban pokok.
Input: L3.OPS68.KAP_NORMAL_E8 (L2.E8.KAP_NORMAL).

**K-132 Alokasi pool.** Cara sama dengan K-35, ke kedua lini. **Overhead per lini** = jumlah alokasi sepuluh pool + bagian mengikuti kegiatan (K-129a).

**K-133 Upah langsung per lini dan beban tenaga menganggur.** Biaya SDM kelompok LANGSUNG (K-58, termasuk upah harian **kedua** engine) × porsi bersama 0,75 dipecah dua:
- Upah langsung terserap = biaya itu × porsi kapasitas terserap (K-121), dibagi ke lini menurut porsi jam orang (K-122).
- **Beban tenaga menganggur** = biaya itu × (1 − porsi kapasitas terserap): 300.114.086,09; 498.486.905,17; 175.564.345,90. Langsung ke beban pokok, tidak dibagi ke lini.

Satu tarif rata-rata per jam berlaku untuk ketiga peran. Upah langsung tidak terkena faktor serap overhead.

**K-136 Varians.** Nol pada bulan BP.
Input (kosong pada bulan BP): L2.E8.BIAYA_GL, L2.E8.BIAYA_KARTU.

**K-137 Beban pokok engine kreatif.** Beban pokok per lini = biaya bahan (K-125) + upah langsung (K-133) + biaya dinas bruto (K-126) + subkontraktor dan biaya langsung lain (K-127) + overhead (K-132). Beban pokok engine = jumlah kedua lini + beban kapasitas menganggur (K-131) + beban tenaga menganggur (K-133) + amortisasi pengembangan (nol) + varians (nol): 2.943.579.284,40; 2.456.913.824,16; 3.186.671.236,73.

### E.3 Aliran antar-engine dan lingkup

**K-140 Lingkup kanal dan dimensi.** Lapis umum memakai gabungan keenam kanal untuk piutang, cadangan kerugian, DSO, porsi kena PPN, komisi, pengiriman, listing, dan uang muka pelanggan lapis umum. Engine media hanya memiliki empat kanal media; engine kreatif hanya memiliki `retainer kreatif` dan `fee proyek kampanye`. Angka per kanal di lapis umum = angka engine media + angka engine kreatif, dan engine yang tidak memiliki kanal itu menyumbang nol. Huruf `m` dan `g` dipakai kedua engine dengan anggota berbeda (bagian P).

**K-141 Biaya bersama lapis umum.** Biaya SDM kelompok LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK (K-58) serta penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64) dihitung **sekali** di lapis umum, lalu dibagi dengan porsi tetap: engine kreatif 75%, engine media 25%.

| Biaya | Engine media (25%) | Engine kreatif (75%) |
|---|---|---|
| LANGSUNG | upah layanan per kanal (K-31) | upah langsung per lini dan beban tenaga menganggur (K-133) |
| TIDAK_LANGSUNG | pool 1 (K-32) | pool 1 (K-129) |
| STAF_PABRIK | pool 2 | pool 2 |
| Penyusutan PABRIK | pool 3 | pool 3 |

Upah harian kedua engine dijumlah dahulu di lapis umum (K-52), lalu ikut dibagi 25 : 75; jadi tiap engine memikul sebagian upah harian engine lain. Kedua porsi diisi terpisah dan tidak dipaksa berjumlah 1; di masukan ini jumlahnya tepat 1. Bagian engine media 549.648.952; 560.880.323,57; 562.406.723,57.
Input: L3.OPS68.PORSI_BERSAMA_E12 (L2.E12.PORSI_BERSAMA), L3.OPS68.PORSI_BERSAMA_E8 (L2.E8.PORSI_BERSAMA).

**K-142 Penjualan internal dan eliminasi.** Sebagian fee proyek kampanye adalah materi kreatif untuk lini luar ruang sendiri.
- **Penjualan internal** = pendapatan neto kanal `fee proyek kampanye` (K-116) × porsi internal (3%) = 70.560.000; 35.280.000; 80.262.000. Porsi kanal lain kosong.
- Engine media **tidak** mencatat pembelian atau beban lawan atas materi itu.

Eliminasi di lapis umum:

| Pos | Perlakuan |
|---|---|
| Pendapatan bersih (K-100) | pendapatan neto keenam kanal + penagihan ulang biaya dinas − penjualan internal |
| Beban pokok (K-100) | beban pokok engine media + beban pokok engine kreatif − penjualan internal |
| Dasar piutang kanal fee proyek (K-90) | dasar tagihan (K-119) × (1 − 3%) |
| Dasar PPN keluaran kanal fee proyek (K-80) | (dasar tagihan + uang muka kontrak diterima, K-119) × (1 − 3%) |
| Pembelian bahan untuk PPN masukan dan utang usaha (K-81, K-91) | nilai pembelian bahan engine kreatif (K-124) − penjualan internal |

Jadi penjualan internal dikurangkan dari pembelian bahan walaupun tidak pernah ada di dalamnya. **Tidak** dieliminasi: komisi lapis umum (K-41), aset kontrak, liabilitas kontrak, dan beban pokok per lini atau per kanal.
Input: L2.E8.PORSI_INTERNAL.

**K-143 Penjumlahan kedua engine di lapis umum.** Lapis umum memakai jumlah:

| Pos lapis umum | Engine media | Engine kreatif |
|---|---|---|
| Pendapatan neto per kanal | K-16 | K-116, kedua lini |
| Penagihan ulang biaya dinas | nol | K-115 |
| Dasar piutang per kanal, sebelum PPN | tagihan kredit (K-20) | dasar tagihan × (1 − porsi internal) (K-119, K-142) |
| PPN di dalam piutang per kanal | PPN atas tagihan kredit (K-20) | dasar piutang × porsi kena PPN × tarif PPN |
| Dasar PPN keluaran per kanal | K-80 | (dasar tagihan + uang muka kontrak diterima) × (1 − porsi internal) (K-119) |
| Unit terjual per kanal (hanya untuk K-40) | K-11 | unit ditagih (K-112) |
| Beban pokok | K-37 | K-137 |
| Pembelian bahan | nol | K-124 |
| Tambahan dasar PPN masukan | pembelian blok + biaya pemasangan (K-29c) | nol |
| Persediaan | blok (K-28a) | bahan (K-125) |
| Aset operasi lain | piutang refund (K-21) + deposit (K-28b) | aset kontrak (K-119) + uang muka dinas (K-126) |
| Liabilitas operasi lain | dana titipan (K-22) + utang pemilik media (K-23) + uang muka pengiklan (K-26) + utang biaya langsung (K-29c) | liabilitas kontrak (K-119) |
| Overhead tunai | pool 4–9 termasuk bagian bertarif | pool 4–10 termasuk bagian bertarif + biaya dinas + subkontraktor + biaya langsung lain |
| Beban penjualan engine | beban promo (nol) + K-18 | K-118 |
| Upah harian | K-52 | K-52 |

Pos ekspor lain (pendapatan dan beban lain-lain, beban keuangan, aset tetap kelolaan, penyusutan kelolaan, kas dibatasi, investasi, PPh final, koreksi fiskal) nol di kedua engine.

---

## F. Beban penjualan

**K-40† Pengiriman.** Unit terjual per kanal (K-143) × ongkos kirim per unit. Ongkosnya kosong di masukan ini, jadi pos ini **nol**.
Input: L1.8.KIRIM_UNIT (kosong).

**K-41† Komisi.** Pendapatan neto kanal × persen komisi kanal itu. Hanya kanal `fee proyek kampanye` yang berisi (2%): 47.040.000; 23.520.000; 53.508.000. Dasarnya pendapatan neto **sebelum** eliminasi penjualan internal (K-142) dan tanpa penagihan ulang biaya dinas. Ini komisi yang **dibayar**, berbeda dari komisi media yang diterima (K-12). Dibayar tunai di bulan yang sama, tanpa PPN masukan dan tanpa utang.
Input: L1.8.KOMISI_PCT.

**K-42† Promosi.** Dasar promosi (40 juta) × indeks inflasi. Masuk dasar PPN masukan (K-81) dan utang lain-lain, tidak masuk akrual.
Input: L1.8.PROMOSI_DASAR.

**K-43† Listing dan program dagang tidak dipotong di faktur.** Kosong di masukan ini (nol).
Input: L1.8.LISTING (kosong).

**K-44† Isi beban penjualan.** Pengiriman (nol) + komisi (K-41) + promosi (K-42) + listing (nol) + biaya SDM kelompok JUAL (K-58, termasuk tenaga pitch, K-50) + penyusutan aset tetap dan aset hak guna bertujuan JUAL (kendaraan pemasaran, Januari dan Februari) + beban kerugian piutang (K-90; boleh negatif) + beban penjualan engine: beban promo engine media (K-15, nol) + beban penjualan khusus engine media (K-18) + beban penjualan khusus engine kreatif (K-118). Dari beban penjualan engine, hanya kedua beban khusus yang masuk dasar PPN masukan dan utang lain-lain.

---

## G. Beban umum dan administrasi

**K-45† Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi: sewa kantor jangka pendek, listrik dan air kantor, telepon dan internet, ATK, perjalanan, jasa profesional, perizinan, asuransi non-operasi, TI, pemeliharaan kantor dan kendaraan, representasi, sumbangan, administrasi bank, dan lain-lain. Di masukan ini ada dua departemen dan tujuh pos yang berisi (sewa kantor, listrik dan air, telepon dan internet, ATK, jasa profesional, TI di kedua departemen, administrasi bank); jumlah dasarnya 132 juta per bulan. Semuanya masuk dasar PPN masukan, masuk akrual, dan masuk utang lain-lain (K-92).
- Biaya SDM kelompok UMUM.
- Penyusutan aset tetap dan aset hak guna bertujuan UMUM (peralatan kantor).
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-65).
- Alokasi biaya bersama dari entitas lain = biaya bersama × porsi entitas (20 juta × 25% = 5 juta per bulan). Tidak diindeks, dibayar tunai di bulan yang sama, tidak kena PPN, dan tidak masuk akrual maupun utang.

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PERJALANAN_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.TI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.BANK_DASAR, L1.10.LAIN_UMUM_DASAR (semuanya per departemen), L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

---

## H. Sumber daya manusia

**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (tim kreatif dan tim media), TIDAK_LANGSUNG, STAF_PABRIK (staf penyelia dan staf layanan), JUAL, UMUM. Jumlah orang bulanan = jumlah dasar (80, 8, 8, 8, 20) + jumlah khusus.
- Jumlah khusus hanya berisi di kelompok JUAL: **tenaga pitch** = jam pitch bulan itu (480; 320; 640) ÷ jam produktif per orang pitch (160) = 3; 2; 4 orang. Bila jam produktif kosong, nol. Jadi kelompok JUAL 11; 10; 12 orang. Tenaga pitch digaji, mendapat THR, bonus, dan BPJS seperti orang JUAL lain, dan seluruh biayanya di beban penjualan.
- Orang LANGSUNG dibagi ke peran engine kreatif dengan porsi peran (60 orang, K-110) dan ke engine media dengan porsi bersama (20 orang, K-30).
- Pekerja harian (K-30, K-110) tidak menambah jumlah orang; biayanya mengikuti K-52.

Jumlah orang **tidak** mengikuti volume atau jam dibutuhkan.
Input: L1.9.HC_DASAR, L3.OPS68.JAM_PITCH, L3.OPS68.JAM_PER_ORANG_PITCH (hasilnya mengisi L1.9.HC_KHUSUS kelompok JUAL; jangan mengisi L1.9.HC_KHUSUS), L1.9.KELOMPOK.

**K-51† Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah (LANGSUNG 10%, TIDAK_LANGSUNG 5%, kelompok lain kosong) dan tidak terkait dengan jam lembur di K-110. Contoh LANGSUNG: 80 × 15.000.000 × 1,06 × 1,10 = 1.399.200.000 per bulan.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian.** Hanya untuk kelompok LANGSUNG, **di atas** gaji bulanannya. Jumlah dua engine:
- engine media = tenaga lepas harian (2) × jam kerja per hari (8) × hari kerja (K-05, **tanpa** dikurangi hari tidak hadir) × tarif jam harian × indeks upah × (1 + skenario upah) = 21.369.600; 19.334.400; 21.369.600;
- engine kreatif = jumlah jam pekerja harian semua peran (K-110, **sesudah** hari tidak hadir) × tarif jam harian × indeks upah × (1 + skenario upah) = 39.686.400; 35.616.000; 39.686.400.

Tarif jam harian satu angka (60.000). Upah ini tidak bergantung pada volume. Tidak ada upah borongan atau biaya shift. Jumlah kedua engine masuk biaya SDM LANGSUNG, baru dibagi 25 : 75 (K-141).
Input: L1.9.TARIF_JAM_HARIAN; isian lain disebut di K-30 dan K-110.

**K-53† THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok (dasar upah tanpa lembur). Pada bulan pembayaran THR (nomor bulan kalender 1–12; di masukan: 3), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54† Bonus.** Sama dengan THR, memakai faktor bonus (0,5 untuk LANGSUNG dan TIDAK_LANGSUNG, 1 untuk kelompok lain) dan bulan bonus (di masukan: 2). Jadi seluruh utang bonus (akrual Januari + akrual Februari; saldo pembukanya nol) dibayar di Februari, dan di akhir Maret saldonya hanya akrual Maret.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55† BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas (JHT, JKK, JKM). Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur dan upah harian. Di masukan ini batas Kesehatan (12 juta) dan batas JP (10 juta) mengikat untuk semua kelompok kecuali TIDAK_LANGSUNG. Iuran bagian karyawan, potongan PPh 21, dan iuran atas pekerja harian tidak dimodelkan.
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian kedua engine bulan itu, hanya LANGSUNG) × hari gaji belum dibayar (5) ÷ hari kalender, untuk **kelima** kelompok termasuk LANGSUNG. Ini satu-satunya utang gaji; engine tidak mencatat utang gaji tersendiri. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor (10) ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57† Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan (18 juta) diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum dan bersifat nonkas. Pembayaran pesangon (40 juta di Februari) mengurangi liabilitas dan kas, tanpa beban. Pengukuran kembali (positif = liabilitas naik; 15 juta di Maret) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian (K-52, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
- LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK dibagi ke kedua engine menurut K-141, seluruhnya menjadi beban pokok bulan itu;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60† Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil apa adanya dari register aset (saldo per 31 Des 2026), sama dengan saldo pembuka neraca untuk aset itu; akumulasi tidak dihitung ulang dari tanggal perolehan.
Input: L1.11.ASET, L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61† Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo aset dalam penyelesaian (AdP) aset itu, termasuk belanja bulan itu, dipindah ke harga perolehan. Di masukan ini sistem manajemen aset digital dibelanjakan Januari (360 juta) dan Februari (240 juta) dan siap pakai Februari: AdP 360 juta di akhir Januari dan nol sesudahnya.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis, dihitung dari bulan perolehan. Aset dalam penyelesaian tidak disusutkan. Nilai sisa yang kosong berarti nol. Penyusutan per tujuan:
- PABRIK (komputer dan peralatan studio kreatif, kendaraan produksi, sistem manajemen aset digital mulai Februari) dibagi ke pool 3 kedua engine menurut porsi bersama (K-141), lalu ke beban pokok; tidak ada bagian yang masuk persediaan;
- JUAL (kendaraan pemasaran) ke beban penjualan;
- UMUM (peralatan kantor) ke beban umum.

Jumlah unit peralatan di K-111 diisi tersendiri dan tidak dihitung dari register ini.
Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63† Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran. Di masukan ini kendaraan pemasaran dilepas Maret dengan hasil 200 juta; nilai bukunya akhir Februari 197,5 juta, jadi **laba** 2,5 juta.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Di masukan ini studio produksi (tujuan **PABRIK**) mulai Februari, 45 juta per bulan untuk 36 bulan, diskonto 11% setahun; pembayaran diisi untuk Februari dan Maret saja, dan nilai kini memakai pembayaran bulan mulai untuk seluruh 36 bulan.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka (pembayaran pertama tidak didiskonto). Aset hak guna awal sama besar (di masukan ini 1.387.119.105,42).
- Bunga bulan itu = saldo liabilitas akhir bulan lalu × tarif ÷ 12 (di bulan mulai saldo bulan lalu nol, jadi bunga nol). Liabilitas akhir = awal + tambahan bulan mulai + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa. Karena bertujuan PABRIK, penyusutannya dibagi ke pool 3 kedua engine (K-141).
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.SEWA, L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ sisa masa saldo awal bila diisi, atau ÷ masa manfaat bila tidak, dan berhenti saat saldo pembuka habis. Di masukan ini saldo pembuka 18 juta ÷ sisa masa 3 bulan = 6 juta per bulan (habis di Maret), dan pembayaran Januari 72 juta bermasa 12 bulan menambah 6 juta per bulan.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai, 14 pos K-45 + overhead tunai engine) bulan itu × hari akrual (5) ÷ hari kalender. **Overhead tunai engine** (1.238.519.440,40; 805.120.699,58; 1.415.231.627,15) terdiri atas:
- engine media: pool 4 sampai 9, bagian dasar dan bagian bertarif (K-32, K-32a);
- engine kreatif: pool 4 sampai 10, bagian dasar dan bagian bertarif (K-129, K-129a) + biaya dinas bruto (K-126) + subkontraktor dan biaya langsung lain (K-127), kedua lini.

Akrual tanpa PPN. Tidak masuk dasar akrual: pembelian blok, biaya pemasangan, selisih tagihan pemilik media, pembelian bahan, komisi, promosi, beban penjualan khusus engine, biaya bersama antarentitas, dan semua biaya SDM. Hari akrual dan hari utang lain-lain (K-92) adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
Input: L1.12.HARI_AKRUAL.

**K-67† Provisi umum.** Beban provisi (8; 8; 12 juta) disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian provisi (15 juta di Maret) mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian.
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68† Derivatif dan kas dibatasi.** Tidak dipakai di masukan ini.
Input: L1.12.DERIVATIF_NW, L1.12.DERIVATIF_KAS, L1.12.PORSI_LINDUNG, L1.12.KAS_DIBATASI_LAIN.

---

## K. Pendanaan

**K-70 Pinjaman berjangka.** Pencairan menambah dan angsuran pokok (sesuai jadwal) mengurangi saldo pinjaman. Bunga bulan itu = saldo pinjaman **akhir bulan lalu** × suku bunga tahunan ÷ 12. Pencairan atau penarikan bulan itu belum berbunga. Bunga dibayar tunai bulan itu (tanpa utang bunga) dan disajikan di arus kas operasi; pencairan dan angsuran di pendanaan.
Input: L1.12.FASILITAS, L1.12.JENIS (= BERJANGKA), L1.12.CAIR, L1.12.ANGSURAN, L1.12.BUNGA_PCT.

**K-71† Rekening koran (revolver) dan kas minimum.** Ada satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver (+ efek kurs atas kas, nol). Bila kas itu di bawah kas minimum (2 miliar), revolver ditarik sebesar kekurangannya, paling banyak sampai sisa plafon (plafon 10 miliar − saldo revolver akhir bulan lalu). Bila kas itu di atas kas minimum, kelebihannya dipakai melunasi revolver, paling banyak sebesar saldo revolver akhir bulan lalu. Kas akhir = kas sebelum revolver + penarikan − pelunasan. Bunga revolver mengikuti K-70 (dari saldo akhir bulan lalu; saldo pembuka 3 miliar). Penarikan dan pelunasan revolver masuk arus kas pendanaan. Pada masukan ini revolver lunas seluruhnya di Januari (pelunasan 3 miliar), tidak dipakai di Februari, lalu **ditarik lagi di Maret**: kas sebelum revolver Maret berada di bawah kas minimum, jadi penarikannya sebesar kekurangan itu dan kas akhir Maret tepat 2 miliar. Penarikan Maret belum berbunga di Maret (K-70).
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

**K-72† Ekuitas.** Setoran modal menambah modal disetor dan kas (pendanaan). Dividen (1,5 miliar di Maret) mengurangi saldo laba dan dibayar tunai di bulan yang sama (pendanaan), tanpa utang dividen. Saldo laba akhir = awal + laba bersih − dividen. Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu.
Input: L1.13.SETOR_MODAL, L1.13.DIVIDEN.

---

## L. Pajak

**K-80† PPN keluaran.** Terutang pada bulan penjualan atau penagihan. Dasar per kanal:
- kanal media AGEN = komisi neto (K-12) + fee kinerja, **bukan** nilai media;
- kanal media PRINSIPAL = nilai ditagih (K-20), yaitu NTB sesudah refund;
- kanal kreatif = (dasar tagihan (K-119 butir 5) + uang muka kontrak diterima bulan itu) × (1 − porsi internal) (K-142).

PPN keluaran = (jumlah dari dasar kanal × porsi kena PPN kanal itu + penagihan ulang biaya dinas (K-115, tanpa porsi)) × tarif PPN (11%). Porsi kena PPN 1 di keenam kanal. Dasar engine media dihitung dari seluruh penjualan bulan itu, tunai maupun kredit, dan **tidak** dikurangi promo (K-15): dasar digital Januari 217,9 juta, sedangkan pendapatan netonya 207,9 juta. Uang muka **kontrak** engine kreatif kena PPN keluaran pada bulan diterima, dan pendapatan yang diakui darinya tidak kena lagi; saldo pembuka uang muka kontrak dianggap sudah dipungut PPN-nya sebelum horizon (K-119). Uang muka **pengiklan** engine media (K-26) dan dana titipan tidak dikenai PPN keluaran.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan dan dasar pembelian non-bahan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. PPN masukan = (a + b + c + d) × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan (90%), dengan:
- a. pembelian bahan bersih = nilai pembelian bahan engine kreatif (K-124) − penjualan internal (K-142) = 118.739.807,74; 173.406.572,26; 145.961.542,12;
- b. **dasar pembelian non-bahan** = 14 pos beban umum tunai (K-45) + overhead tunai engine (K-66) + pengiriman (nol) + promosi (K-42) + listing (nol) + beban penjualan khusus kedua engine (K-18, K-118);
- c. belanja modal register aset (K-61);
- d. dasar PPN masukan engine media = pembelian blok + biaya pemasangan (K-29c).

Butir b adalah pos laporan "Pembelian non-bahan kena PPN"; butir a, c, dan d tidak termasuk di dalamnya. Tidak masuk dasar mana pun: kewajiban kepada pemilik media atas peran agen (K-22, K-23), selisih tagihan pemilik media, beban promo, deposit, gaji, upah, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi biaya bersama antarentitas, penyusutan, dan pajak. PPN yang tidak dapat dikreditkan (10%) tidak ditambahkan ke beban mana pun.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif; saldo pembuka 300 juta disetor Januari); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo **bertanda** (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Di masukan ini saldonya positif di ketiga bulan.

**K-83† PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif (6; 5; 7 juta) − rugi fiskal awal tahun (50 juta, angka tetap untuk setahun, dikurangkan sekali dari angka kumulatif). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh (22%). Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Koreksi fiskal positif menambah penghasilan kena pajak. Beban pajak kini boleh **negatif**: rugi Februari menurunkan PPh tahun berjalan dari 148.991.762,21 menjadi 78.182.264,34, jadi beban pajak kini Februari −70.809.497,87.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 (80 juta per bulan) dan pelunasan PPh 29 (60 juta di Maret) dibayar tunai sesuai input bulanan. Utang PPh akhir = awal (60 juta) + beban pajak kini − PPh 25 − PPh 29. Saldo **bertanda** (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Di masukan ini saldonya positif di Januari dan Maret dan **negatif** di Februari (−21.817.735,66); saldo negatif itu mengurangi liabilitas modal kerja. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer (pembuka 10 juta; lalu 12, 14, dan 15 juta). Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu (−2, −2, dan −1 juta, yaitu manfaat); nonkas. Saldo **bertanda** masuk jumlah aset (K-102): positif menambah, negatif mengurangi.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86 PPh final.** Tidak ada penghasilan final di OPS-68 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal dihitung dari tagihan bulan itu, **bukan** dari pendapatan neto:
- kanal media = (tagihan kredit + PPN atas tagihan kredit, K-20) × hari piutang (DSO) ÷ hari kalender. Di kanal AGEN tagihan memuat nilai media penuh, tetapi PPN-nya hanya atas komisi neto dan fee kinerja; jangan mengalikan seluruh tagihan dengan (1 + 11%). Di luar ruang hasilnya sama dengan tagihan kredit × 1,11;
- kanal kreatif = dasar tagihan (K-119 butir 5) × (1 − porsi internal) × (1 + porsi kena PPN × tarif PPN) × DSO ÷ hari kalender. PPN atas uang muka kontrak diterima tidak menimbulkan piutang; ia diterima bersama uang mukanya.

Contoh televisi Januari: (5.497.800.000 + 60.722.640) × 45 ÷ 31 = 8.068.823.187,10. DSO televisi, cetak, dan fee proyek 45, digital 40, luar ruang dan retainer 30 hari; faktor hari boleh di atas 1, dan saldo tetap dihitung dari tagihan bulan itu saja. Penagihan ulang biaya dinas tidak menimbulkan piutang; uang muka pengiklan (K-26) dan aset kontrak (K-119) tidak dikurangkan lagi.

Cadangan kerugian per kanal = saldo piutang × persen cadangan. Beban kerugian piutang bulan itu = jumlah cadangan akhir − jumlah cadangan bulan lalu (negatif = pemulihan: −11.342.929,84; −3.212.328,48; 13.158.248,26); disajikan di beban penjualan (K-44) dan nonkas. Penghapusan piutang tidak dimodelkan.

**Saldo pembuka** piutang kanal media AGEN dan cadangannya masih menurut cara lama (PPN atas nilai media penuh). Tidak ada koreksi saldo pembuka: selisihnya masuk penurunan piutang Januari, jadi kas Januari memuat penyesuaian sekali, dan pemulihan cadangan Januari ikut memuatnya (K-02).
Input: L1.14.DSO, L1.14.CKPN_PCT.
Saldo awal: L1.14.PIUTANG dan L1.14.CKPN_SALDO per kanal.

**K-91† Utang usaha bahan.** Saldo = pembelian bahan **bersih** bulan itu (K-81 butir a, sesudah dikurangi penjualan internal) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan (30) ÷ hari kalender. Pembelian blok dan biaya pemasangan tidak di sini (K-29c). Tidak dibatasi nol.
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81 butir b) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain (30) ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.

**K-93† Uang muka lapis umum.** Uang muka pemasok diisi sebagai saldo akhir bulan (20, 20, 25 juta; pembuka 20 juta); perubahannya adalah arus kas operasi. Uang muka pelanggan lapis umum kosong (nol); uang muka kontrak dan uang muka pengiklan dicatat di engine (K-119, K-26).
Input: L1.14.UM_PELANGGAN (kosong), L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Persediaan = saldo Rp blok titik reklame (K-28a) + saldo Rp bahan (K-125). Tidak ada barang dalam proses, barang jadi, atau penyisihan penurunan nilai.

**K-95† Aset modal kerja.** Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (engine media: piutang refund, K-21, dan deposit, K-28b; engine kreatif: aset kontrak, K-119, dan uang muka dinas, K-126) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol). **PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap bertanda di liabilitas modal kerja (K-96).
Input: L1.14.TALANGAN, L1.14.HARI_TAGIH_TALANGAN (keduanya kosong).

**K-96† Liabilitas modal kerja.** Utang usaha bahan (K-91) + utang lain-lain (K-92) + uang muka pelanggan lapis umum (nol) + akrual + utang THR + utang gaji (K-56) + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain engine (engine media: dana titipan, K-22, utang pemilik media, K-23, uang muka pengiklan atas bagian yang tidak dijual kredit, K-26, dan utang biaya langsung, K-29c; engine kreatif: liabilitas kontrak, K-119). Engine tidak menambah utang gaji; utang gaji kelompok LANGSUNG hanya ada di K-56.

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-142: pendapatan neto keenam kanal + penagihan ulang biaya dinas − penjualan internal)
- − Beban pokok penjualan (K-142: beban pokok kedua engine, K-37 dan K-137, − penjualan internal)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset register (K-63) + input lain-lain (3 juta di Februari) − beban provisi (K-67); kedua engine tidak menyumbang pos ini
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman (berjangka dan revolver) + bunga sewa − pendapatan bunga − laba selisih kurs (nol)
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain (= − pengukuran kembali imbalan kerja, K-57)
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap register + penyusutan aset hak guna, yaitu **seluruh** penyusutan yang terjadi bulan itu, sebelum dibagi ke engine. EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap register + aset dalam penyelesaian + aset hak guna + saldo pajak tangguhan neto (**bertanda**, K-85; di masukan ini positif) + kas dibatasi dan nilai wajar derivatif (nol, K-68).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset register (K-63; rugi ditambahkan)
  - − kenaikan aset modal kerja (K-95, termasuk persediaan, piutang neto, piutang refund, deposit, aset kontrak, uang muka dinas, dan biaya dibayar di muka)
  - \+ kenaikan liabilitas modal kerja (K-96, termasuk seluruh liabilitas operasi lain kedua engine)
  - − pengukuran kembali imbalan kerja (15 juta di Maret: pos nonkas yang menaikkan liabilitas imbalan kerja tanpa lewat laba, jadi dikurangkan)
  - − laba selisih kurs nonkas
  - − perubahan nilai wajar derivatif di laba rugi + kas derivatif

  Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal), dana titipan dan setoran ke pemilik media, uang muka pengiklan dan uang muka kontrak, deposit, dan pembayaran biaya dibayar di muka berada di operasi.
- **Investasi** = hasil pelepasan aset tetap register − belanja modal register (tanpa PPN).
- **Pendanaan sebelum revolver** = pencairan pinjaman − angsuran − porsi pokok sewa + setoran modal − dividen.
- **Pendanaan** = pendanaan sebelum revolver + penarikan (pelunasan) revolver.
- **Arus kas bersih** = operasi + investasi + pendanaan.
- **Kas akhir** = kas awal + arus kas bersih (+ efek kurs atas kas, langsung ke kas).

**K-104† Pos memo.**
- PPh badan tahun berjalan = angka kumulatif di K-83.
- Dasar pembelian non-bahan kena PPN = angka di K-81 (butir b; tanpa pembelian bahan, belanja modal, dan pembelian blok).
- Saldo PPN = saldo bertanda di K-82 (positif kurang bayar, negatif lebih bayar).
- Utang PPh = saldo bertanda di K-84.
- OCI pengukuran kembali = − pengukuran kembali imbalan kerja; OCI lindung nilai nol.

---

## O. Pos rincian, akun TB, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos dihitung per bulan (bukan kumulatif) menurut kebijakan yang dirujuk, dan ditulis untuk semua anggota dimensinya; yang tidak berisi bernilai nol, bukan kosong. Pos bernama sama di `L2.E12` dan `L2.E8` adalah pos berbeda.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L2.E12.KOMISI_BATAL | Komisi yang dibalik (K-14) = refund agen × tingkat komisi × porsi dibalik; angka positif; **tidak** termasuk rebate dan fee kinerja; nol di luar ruang. |
| L2.E12.PDPT_NETO | Pendapatan neto per kanal media (K-16), sesudah komisi batal, refund prinsipal, dan promo; di kanal AGEN **tidak** memuat nilai media. |
| L2.E12.TAGIH_KREDIT | Tagihan kredit per kanal (K-20) = (NTB − refund + fee kinerja) × porsi kredit; **tanpa** PPN; di kanal AGEN memuat nilai media penuh; tidak dikurangi promo. |
| L2.E12.SETOR_T | Setoran ke pemilik media dari dana titipan (K-22 butir 4), bagian **tunai** saja; **tidak** termasuk setoran atas penjualan kredit (K-23). |
| L2.E12.DANA_TITIPAN | **Saldo** dana titipan akhir bulan (K-22 butir 5); nol di luar ruang. |
| L2.E12.PIUT_REFUND | **Saldo** piutang refund (K-21), hanya dari refund bagian tunai; bukan refund dibayar bulan itu. |
| L2.E12.UTANG_PEMASOK | **Saldo** utang pemilik media atas penjualan kredit peran agen (K-23), tanpa PPN; **tidak** termasuk utang blok dan biaya pemasangan. |
| L2.E12.UM_PELANGGAN | **Saldo** uang muka pengiklan (K-26), dari NTB prinsipal bulan **berikut** yang **tidak dijual kredit**; tanpa PPN; **tidak** termasuk uang muka kontrak engine kreatif. |
| L2.E12.SALDO_BLOK | **Saldo** Rp blok titik reklame (K-28a), tanpa PPN dan tanpa biaya pemasangan. |
| L2.E12.HANGUS_RP | Kerugian blok hangus (K-28a) = 3% stok akhir bulan lalu × harga rata-rata; **tidak** termasuk unit batal, yang kembali ke blok. |
| L2.E12.DEPOSIT | **Saldo** deposit akhir bulan (K-28b); nol di ketiga bulan. |
| L2.E12.BIAYA_TUR | Biaya pemasangan media luar ruang (K-29), sudah × indeks inflasi; atas unit **dipakai**, bukan unit terjual; tanpa PPN. |
| L2.E12.UTANG_BIAYA | **Saldo** utang blok dan biaya pemasangan (K-29c), termasuk PPN dan sesudah dikurangi deposit dipakai. |
| L2.E12.UPAH_KANAL | Upah layanan per kanal (K-31) = 25% **seluruh** biaya SDM LANGSUNG (gaji, lembur, upah harian kedua engine, THR, bonus, BPJS), menurut jam layanan; **tidak** termasuk TIDAK_LANGSUNG dan STAF_PABRIK. |
| L2.E12.POOL_PUSAT_LAYANAN_GERAK | Bagian bertarif pusat layanan (K-32a) = tarif per jam × jumlah jam layanan × indeks inflasi; **tidak** termasuk bagian dasar pool. |
| L2.E12.FAKTOR_SERAP | Faktor serap engine media (K-34) = utilisasi layanan ÷ 0,85, paling besar 1. |
| L2.E12.IDLE | Beban kapasitas menganggur engine media (K-34); **tidak** termasuk bagian bertarif, upah layanan, dan beban menganggur engine kreatif. |
| L2.E12.OVH_KANAL | Overhead per kanal (K-35) = alokasi (variabel + tetap terserap) sembilan pool **+** bagian bertarif; **tidak** termasuk upah layanan dan beban menganggur. |
| L2.E12.BIAYA_LANGSUNG | Beban pokok per kanal (K-37) = blok terjual + hangus + pemasangan + selisih tagihan + upah + overhead; **tidak** termasuk beban menganggur; belum dieliminasi. |
| L2.E12.PPN_PIUTANG | PPN atas tagihan kredit per kanal (K-20) = dasar PPN keluaran × porsi kredit × porsi kena PPN × tarif; sudah berupa **rupiah PPN**, bukan dasarnya; belum dikalikan hari piutang; hanya kanal media. |
| L2.E8.VOL_KERJA_P | Unit dikerjakan per lini (K-112) = ditagih + tanpa tagihan; **tidak** termasuk permintaan yang ditolak. |
| L2.E8.PDPT_NETO | Pendapatan neto per lini × kanal (K-116), sesudah diskon dan potongan KPI; **tidak** termasuk penagihan ulang biaya dinas; **sebelum** eliminasi internal. |
| L2.E8.PDPT_TAGIH_DINAS | Penagihan ulang biaya dinas per lini (K-115), tanpa PPN; hanya bagian unit **ditagih**; **tidak** termasuk perjalanan untuk unit tanpa tagihan. |
| L2.E8.ASET_BELUM_TAGIH | **Saldo** aset kontrak per kanal (K-119 butir 1), tanpa PPN dan tanpa pengurangan porsi internal; bukan kenaikannya. |
| L2.E8.DIAKUI_DARI_MUKA | Pendapatan yang dilunasi dari uang muka (K-119 butir 3); **termasuk** pengakuan saldo pembuka; bukan tambahan pendapatan. |
| L2.E8.TAGIHAN | Dasar tagihan per kanal (K-119 butir 5), tanpa PPN, **sebelum** dikalikan (1 − porsi internal). |
| L2.E8.JAM_DIBUTUHKAN | Jam dibutuhkan per peran (K-121): tertagih + tanpa tagihan + ulang + mutu + tunggu; tidak dibatasi kapasitas. |
| L2.E8.UTIL_PENENTU | Utilisasi total terbesar di antara ketiga peran (K-121), penyebut jam reguler **tanpa** lembur; bukan utilisasi tertagih. |
| L2.E8.TERSERAP_PCT | Porsi kapasitas terserap (K-121), ketiga peran digabung, penyebut **dengan** lembur, paling besar 1; dipakai upah, bukan overhead. |
| L2.E8.JAM_ORANG_P | Jam orang per lini (K-122), termasuk ulang, mutu, tunggu, dan unit tanpa tagihan. |
| L2.E8.JAM_ALAT_P | Jam alat per lini (K-122), kedua peralatan dijumlah, termasuk pekerjaan ulang; **tidak** termasuk porsi mutu, tunggu, dan waktu henti. |
| L2.E8.HARGA_RATA | Harga rata-rata tertimbang bahan (K-125); **bukan** harga beli bulan itu. |
| L2.E8.UPAH_PRODUK | Upah langsung per lini (K-133) = 75% biaya SDM LANGSUNG × porsi terserap × porsi jam orang lini; **tidak** termasuk beban tenaga menganggur. |
| L2.E8.BENCH | Beban tenaga menganggur (K-133) = 75% biaya SDM LANGSUNG × (1 − porsi terserap). |
| L2.E8.IDLE | Beban kapasitas menganggur engine kreatif (K-131); **tidak** termasuk beban tenaga menganggur dan beban menganggur engine media. |
| L2.E8.OVH_PRODUK | Overhead per lini (K-132) = alokasi sepuluh pool **+** bagian bertarif; **tidak** termasuk upah langsung dan beban menganggur. |
| L2.E8.HPP | Beban pokok per lini (K-137); **tidak** termasuk beban kapasitas menganggur dan beban tenaga menganggur; **belum** dieliminasi. |
| L2.IF.PDPT_INTERNAL | Penjualan internal (K-142) = 3% pendapatan neto kanal fee proyek kampanye; angka positif yang dikurangkan dari pendapatan dan beban pokok. |
| L3.OPS68.HC_PITCH | Orang pitch (K-50) = jam pitch ÷ jam produktif per orang; sudah termasuk di jumlah orang JUAL, bukan tambahan lagi. |
| L3.OPS68.SELISIH_MODAL_KERJA_MEDIA | Saldo piutang usaha bruto **keenam** kanal (K-90, termasuk kanal kreatif, sebelum cadangan) − (dana titipan + utang pemilik media + utang biaya langsung, semua kanal media); uang muka pengiklan dan piutang refund **tidak** ikut. |

### O.2 Isi akun TB

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. Akun neraca = saldo akhir bulan (aset debit positif, liabilitas dan ekuitas kredit negatif).

TB dicatat **menurut sifat, sebelum dibagi ke engine, dan sebelum eliminasi**: penjualan internal (K-142) tidak dikurangkan di akun mana pun, biaya SDM dan penyusutan ada di akun SDM dan penyusutan, dan IDLE serta K8_BENCH dicatat lagi walau isinya sudah ada di akun sifat. Karena itu akun per pos tidak selalu sama dengan baris laba rugi laporan (K-100).

Kontrol TB: jumlah semua akun neraca = 0, dan jumlah semua akun laba rugi **tanpa IDLE dan K8_BENCH** = − laba bersih kumulatif. Penjualan internal tidak mengganggu kontrol ini karena mengurangi pendapatan dan beban pokok sama besar.

| Akun | Engine | Isi (arus bulanan yang dijumlah) |
|---|---|---|
| K16_PDPT_KOMISI, K16_PDPT_INSENTIF, K16_PDPT_LAYANAN | media | komisi; rebate; fee kinerja (K-12); kredit |
| K16_PDPT_PAKET | media | penjualan media bruto prinsipal (K-13), sebelum refund; kredit |
| K16_POT_KOMISI_BATAL, K16_POT_REFUND_PRINS, K16_POT_PROMO | media | komisi batal; refund prinsipal (K-14); pengurang pendapatan karena promo (K-15); debit |
| K16_HPP_BLOK, K16_HPP_HANGUS, K16_HPP_TUR, K16_HPP_SELISIH | media | K-28a; K-28a; K-29; K-29a |
| K16_OVH_SISTEM, K16_OVH_PUSAT_LAYANAN | media | pool 4 dan 5: bagian dasar **+** bagian bertarif (K-32, K-32a), penuh sebelum faktor serap |
| K16_OVH_GATEWAY, K16_OVH_PLATFORM, K16_OVH_JAMINAN, K16_OVH_RUANG | media | pool 6 sampai 9 (K-32) |
| K8_PDPT_JASA | kreatif | pendapatan **kotor** (K-113); kredit |
| POTONGAN, K8_POT_SLA | kreatif | diskon kontrak; potongan KPI (K-114); debit |
| K8_PDPT_ULANG | kreatif | penagihan ulang biaya dinas (K-115); kredit |
| K8_HPP | kreatif | **hanya** biaya bahan kedua lini (K-125: pemakaian × harga rata-rata); bukan seluruh beban pokok engine |
| K8_DINAS, K8_SUBKON, K8_LAIN | kreatif | biaya dinas bruto (K-126); subkontraktor; biaya langsung lain (K-127) |
| K8_OVH_PEML_ALAT, K8_OVH_KENDARAAN, K8_OVH_UTIL_OPS | kreatif | pool 4, 5, 7: bagian dasar **+** bagian bertarif (K-129, K-129a) |
| K8_OVH_LISENSI, K8_OVH_ASURANSI_OPS, K8_OVH_PELATIHAN, K8_OVH_PEML_FASILITAS | kreatif | pool 6, 8, 9, 10 (K-129) |
| K8_BENCH | kreatif | beban tenaga menganggur (K-133) |
| IDLE | media + kreatif | beban kapasitas menganggur **kedua** engine (K-34, K-131) |
| JUAL_KHUSUS | media + kreatif | beban penjualan khusus engine (K-18, K-118), tanpa komisi dan promo |
| UPAH_HARIAN | media + kreatif | upah harian kedua engine (K-52) |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | umum | beban **kelima** kelompok termasuk tenaga pitch (K-51, K-53 sampai K-55), bukan pembayarannya; GAJI_POKOK memuat tunjangan dan lembur |
| IMBALAN | umum | beban imbalan kerja (K-57), tanpa pengukuran kembali |
| KOMISI, PROMOSI | umum | K-41, K-42 |
| CKPN_BEBAN | umum | beban (pemulihan) kerugian piutang (K-90) |
| GA_SEWA_KANTOR, GA_UTIL_KANTOR, GA_KOMUNIKASI, GA_ATK, GA_PROFESIONAL, GA_TI, GA_BANK | umum | beban umum tunai yang diisi (K-45), kedua departemen dijumlah |
| JASA_MANAJEMEN | umum | alokasi biaya bersama antarentitas (K-45) |
| AMORT_PREPAID | umum | K-65 |
| PENY, PENY_ROU | umum | penyusutan aset tetap dan aset hak guna, semua tujuan (K-62, K-64) |
| BUNGA_BANK, BUNGA_SEWA | umum | bunga kedua fasilitas (K-70, K-71); bunga sewa (K-64) |
| PDPT_BUNGA, LAIN_LAIN | umum | input bulanan (K-100); kredit |
| LABA_JUAL_ASET | umum | laba pelepasan aset (K-63); Maret kredit |
| PROVISI_BEBAN | umum | K-67 |
| PAJAK_KINI, PAJAK_TANGGUHAN | umum | K-83; K-85 (manfaat, jadi kredit) |
| PPN_MASUK, PPH25 | umum | akun aset tanpa saldo sendiri: jumlah PPN masukan (K-81) dan jumlah PPh 25 dibayar sejak Januari, tanpa PPh 29; debit |
| UTANG_PPN | umum | − (saldo PPN bertanda K-82 + saldo akun PPN_MASUK) |
| UTANG_PPH | umum | − (utang PPh bertanda K-84 + saldo akun PPH25) |
| SALDO_LABA | umum | − saldo laba akhir bulan (K-72); **sudah memuat** laba tahun berjalan dan dividen |
| K16_PERS_BLOK, K16_DEPOSIT_PEMASOK, K16_PIUT_REFUND | media | saldo K-28a; K-28b; K-21 |
| K16_DANA_TITIPAN, K16_UTANG_PEMASOK, K16_UM_PELANGGAN, K16_UTANG_BIAYA | media | − saldo K-22; K-23; K-26 (hanya bagian yang tidak dijual kredit); K-29c |
| K8_ASET_KONTRAK, K8_UM_DINAS, K8_PERS_HABIS | kreatif | saldo K-119; K-126; K-125 |
| K8_LIAB_MUKA | kreatif | − liabilitas kontrak (nol di akhir tiap bulan) |
| UTANG_GAJI | umum | − utang gaji kelima kelompok, **termasuk** LANGSUNG (K-56); satu-satunya akun utang gaji |
| akun neraca lain yang berisi | umum | saldo pos itu: KAS, PIUTANG (bruto, keenam kanal), CKPN (kredit), UM_BELI, PREPAID, ASET_TETAP, AKUM (kredit), ADP, ROU, ASET_PAJAK_TANGGUHAN, UTANG_USAHA, UTANG_LAIN, AKRUAL, UTANG_BPJS, UTANG_THR, UTANG_BONUS, LIAB_IMBALAN, PROVISI, UTANG_BANK (kedua fasilitas), LIAB_SEWA, MODAL, AKUM_OCI (debit di Maret) |
| akun yang nol di ketiga bulan | media | K16_PDPT_POIN, K16_HPP_PIHAK3, K16_HPP_PAYMENT, K16_HPP_KOMP, K16_HPP_FRAUD, K16_BEBAN_PROMO, K16_KAS_TITIPAN, K16_UM_PEMANDU, K16_DANA_JAMAAH, K16_UTANG_PUNGUTAN, K16_LIAB_POIN, K16_LIAB_DOMPET (K-15, K-17) |
| akun yang nol di ketiga bulan | kreatif | VARIANS, K18_ASET_PENGEMBANGAN, K18_BEBAN_AMORT_PENGEMBANGAN, KAPITALISASI_BIAYA (pengurang beban untuk biaya yang dikapitalisasi, K-128) |
| akun yang nol di ketiga bulan | umum | KIRIM, LISTING, GA_PERJALANAN, GA_IZIN, GA_ASURANSI, GA_PEML_KANTOR, GA_REPRESENTASI, GA_SUMBANGAN, GA_LAIN_UMUM, UM_JUAL, PIUTANG_TALANGAN, KAS_DIBATASI_LAIN, DERIVATIF, DERIVATIF_LR, SELISIH_KURS, PPH_FINAL, UTANG_PPH_FINAL |

Akun ELIMINASI dan MAP tidak dihitung di TB paket ini.

### O.3 Pos memo yang tidak memengaruhi laporan

Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo engine:** NTB dan pendapatan menurut peran dan rasionya; laba kotor dan margin per kanal; kebutuhan staf; penerimaan tunai; cek kuota blok; utilisasi alat dan cek kapasitas; jam menganggur, utilisasi tertagih, dan kebutuhan orang per peran; margin dan biaya per unit ditagih; bagian variabel beban pokok; dan semua cek mutasi dan alokasi. Cek pembagian orang per peran wajar bernilai −20 orang, yaitu tim media (K-110).

**Memo lapis khusus.** Hati-hati, beberapa baris hanya memuat satu engine dan **bukan** angka laporan:
- pendapatan neto seluruh kanal, pendapatan agensi, dan pendapatan fee dan komisi hanya menjumlah engine media; laba kotor kampanye karena itu negatif;
- uang muka pengiklan belum terpakai bernilai nol, walaupun saldo K-26 berisi;
- beban pokok kampanye kedua engine adalah angka **sebelum** eliminasi internal.

Memo lain yang benar isinya: fee retainer dan proyek, komisi media, media bruto, rebate, fee kinerja, biaya staf kreatif (tanpa beban tenaga menganggur), jam tertagih dan utilisasinya, produksi pihak ketiga, biaya media prinsipal, piutang pengiklan, utang media, klaim kurang tayang, dan aset kontrak. Cek porsi bersama dan cek kepemilikan kanal bernilai nol.

**Pembanding aktual** kosong pada bulan BP, dan cek yang merujuknya tidak dinilai.
Input (kosong pada bulan BP): L2.E12.GTV_SISTEM_AKTUAL, L2.E12.SETOR_BANK_TITIPAN_AKTUAL, L2.E12.SETOR_BANK_OPERASI_AKTUAL, L2.E12.SALDO_PENAMPUNG_AKTUAL, L2.E12.KONFIRMASI_PEMASOK_AKTUAL, L2.E12.KOMISI_NOTA_AKTUAL, L2.E12.UM_GL_AKTUAL, L2.E12.PIUT_REFUND_GL_AKTUAL, L2.E12.STOK_BLOK_GL_AKTUAL, L2.E12.DEPOSIT_KONFIRMASI_AKTUAL, L3.OPS68.TIKET_TERBIT_AKTUAL_E12 (L2.E12.TIKET_TERBIT_AKTUAL), L3.OPS68.TIKET_SETEL_AKTUAL_E12 (L2.E12.TIKET_SETEL_AKTUAL), L3.OPS68.JAM_TERTAGIH_AKTUAL_E8 (L2.E8.JAM_TERTAGIH_AKTUAL), L2.E8.JAM_DIBAYAR_AKTUAL, L2.E8.PDPT_GL, L2.E8.PAKAI_GL, L2.E8.BIAYA_SDM_GL, L2.E8.UPAH_KARTU, L3.OPS68.FAKTUR_MEDIA_BLOK, L3.OPS68.ASET_KONTRAK_GL.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL, L1.16.MAP_GL) hanya dipakai di bulan aktual.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota).

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kanal `c` | L1 | `media televisi`, `media digital dan performa`, `media luar ruang`, `media cetak dan radio`, `retainer kreatif`, `fee proyek kampanye` | gabungan kedua engine (K-140) |
| kanal `c` | E12 | keempat kanal media di atas | K-10 sampai K-37 |
| kanal `c` | E8 | `retainer kreatif`, `fee proyek kampanye` | K-112 sampai K-119 |
| peran `w` | E12 | `AGEN`, `PRINSIPAL` | jenis peran; nama wajib persis |
| komponen `m` | E12 | `cetak dan pasang materi luar ruang`, `izin dan pajak reklame` | biaya pemasangan (K-29) |
| pool `g` | E12 | `upah tidak langsung`, `gaji staf layanan`, `penyusutan ruang dan peralatan layanan`, `sistem reservasi dan distribusi`, `pusat layanan pelanggan`, `biaya tetap gerbang pembayaran dan bank`, `pemeliharaan platform dan konten`, `asuransi dan jaminan usaha perjalanan`, `utilitas dan perawatan ruang layanan` | **sembilan, berurutan** seperti tabel K-32 |
| lini `p` | E8 | `retainer kreatif bulanan`, `proyek kampanye dan produksi konten` | K-112 sampai K-137 |
| peran `r` | E8 | `perencana strategi dan media`, `kreator dan desainer`, `manajer akun` | K-110, K-120, K-121; tidak ada hubungannya dengan peran `w` |
| peralatan `s` | E8 | `stasiun kerja desain dan sunting`, `peralatan studio foto dan video` | K-111, K-122 |
| bahan `m` | E8 | `bahan cetak contoh dan properti produksi` | K-123 sampai K-125 |
| pool `g` | E8 | `upah tidak langsung`, `gaji staf penyelia`, `penyusutan peralatan layanan`, `pemeliharaan dan kalibrasi peralatan`, `kendaraan operasional`, `akreditasi dan lisensi layanan`, `utilitas operasi`, `asuransi operasi dan tanggung gugat`, `pelatihan dan sertifikasi personel`, `pemeliharaan fasilitas operasi` | **sepuluh, berurutan** seperti tabel K-129 |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | nama wajib persis |
| departemen `d` | L1 | `keuangan`, `SDM dan umum` | K-45 |
| aset `a` | L1 | `komputer dan peralatan studio kreatif`, `kendaraan produksi`, `sistem manajemen aset digital` (ketiganya `PABRIK`), `kendaraan pemasaran` (`JUAL`; dilepas Maret), `peralatan kantor` (`UMUM`); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `studio produksi`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka; lewat `anggota.csv`): L2.E12.KANAL, L2.E12.JENIS_PERAN, L2.E12.KOMPONEN, L2.E12.POOL, L2.E8.JASA, L2.E8.KANAL, L2.E8.PERAN, L2.E8.SUMBER_DAYA, L2.E8.BAHAN, L2.E8.POOL, L3.OPS68.KANAL_E12, L3.OPS68.KANAL_E8, L3.OPS68.PERAN_PENDAPATAN, L3.OPS68.POOL_E12, L3.OPS68.PERAN_E8, L3.OPS68.JASA_E8, L3.OPS68.POOL_E8.
Input (daftar anggota lapis umum): L1.10.DEPT, L1.10.TUJUAN, L1.18.ENTITAS.

Hal yang berlaku untuk tabel di atas:
- Di `isian.csv`, periode `*` berarti semua bulan; indeks dua dimensi ditulis `p=...|r=...`.
- Pool `upah tidak langsung` ada di kedua engine dengan porsi variabel berbeda; pakai isian engine masing-masing.
- Peran AGEN atau PRINSIPAL dan pelanggan menurut kontrak ditulis di `isian.csv`. Tujuan aset, tujuan sewa, dan jenis fasilitas tertulis di `anggota.csv` **dan** `isian.csv` dengan nilai yang sama.
- Isian teks lain: status `BP`; tanggal perolehan, bulan siap, bulan lepas, dan bulan mulai sewa (`YYYY-MM`).

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol): stok lalu + pembelian blok (K-28a) dan stok lalu + jumlah dibeli bahan (K-125), jam tersedia engine media (K-30), jam tersedia per peran dan jumlah jam kapasitas (K-121), jumlah basis tiap pool dan bagian bertarif kedua engine (bila nol, isi pool masuk beban menganggur), jam produktif per orang pitch (K-50), unit dikerjakan per lini (K-115), dan pembagi semua memo. Pada masukan ini semuanya tidak nol.

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan): utilisasi normal kedua engine (K-34, K-131), jumlah jam layanan semua kanal (K-31), jumlah jam orang kedua lini (K-133), hari kalender, umur aset, masa sewa, dan masa manfaat biaya dibayar di muka. Pada masukan ini semuanya tidak nol.
