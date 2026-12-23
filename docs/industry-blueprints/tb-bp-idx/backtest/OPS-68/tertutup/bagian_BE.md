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
