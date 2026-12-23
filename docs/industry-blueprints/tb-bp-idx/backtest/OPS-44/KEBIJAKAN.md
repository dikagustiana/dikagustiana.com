# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-44 (jasa pertambangan: kontrak kerja tambang dengan armada alat sendiri)

Paket: lapis 1 umum, dua engine dalam satu entitas, dan lapis khusus OPS-44.
- **E6 (armada alat):** excavator, dump truck, dan alat bantu milik sendiri; satuan layanan = jam operasi; solar, ban, pelumas, servis per jam, perbaikan kerusakan dan klaimnya, premi operator, pool biaya armada dengan tarif mengikuti kegiatan, dan pembelian unit baru. Armada **tidak punya pendapatan**: ia hanya melayani kontrak.
- **E7 (kontrak, persentase penyelesaian):** kontrak pengupasan dan penambangan, kontrak hauling, dan kontrak sewa alat; nilai kontrak = volume × tarif efektif (tarif dasar + eskalasi solar), dan perubahan tarif sesudah Januari hanya mengenai volume yang belum dikerjakan (K-111); uang muka, termin, retensi; sebagian pekerjaan memakai alat sewa pihak ketiga; pool lapangan kecil.
- **Aliran antar-engine:** beban pokok armada dibagi ke kontrak **hanya untuk mengukur progres** (biaya kumulatif dan estimasi biaya sampai selesai); bebannya tetap sekali, di armada. Biaya bersama lapis umum dibagi 85% armada dan 15% kontrak. Tidak ada penjualan internal dan tidak ada eliminasi.

Pembaca: penyusun KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, BP-SKEMA §1–§3, dan `masukan/`. Masukan sudah ada dan tidak boleh diubah; dokumen ini menjelaskan cara menghitung dari masukan itu.

Dokumen ini menjelaskan cara templat menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji; kebijakan yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, dan yang bertanda itu jangan disalin dari paket lain tanpa membaca ulang. Bagian B sampai E khusus kedua engine, dengan subjudul per engine: armada (E6) memakai nomor K-10 sampai K-37, kontrak (E7) memakai nomor K-110 sampai K-137, dan aliran antar-engine ada di E.3 (K-140 sampai K-145, termasuk urutan hitung). Kata "kanal" di lapis umum berarti kelas pemilik tambang (K-140). "Tujuan PABRIK" dan kelompok SDM "pabrik" berarti operasi tambang: armada, bengkel, dan lapangan.

Banyak input engine diisi lewat baris lapis khusus OPS-44 yang **mengisi** baris engine. Di setiap kebijakan, id lapis khusus (yang ada di `masukan/isian.csv`) ditulis lebih dulu, lalu baris engine yang diisinya. Baris engine yang sudah diisi lapis khusus tidak diisi lagi.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan layanan armada adalah **jam operasi**. Item kontrak diukur dalam satuannya sendiri (volume lapisan penutup, ton batubara, ton diangkut, dan satu paket mobilisasi); volume item yang berbeda tidak pernah dijumlahkan di perhitungan laporan. Solar dan pelumas dalam liter, ban dalam buah. Jam, unit-hari, liter, dan buah ban boleh pecahan. Tidak ada pembulatan di langkah antara dan tidak ada pembulatan ke atas; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di kunci. Tarif kontrak, termin, harga input, tarif sewa alat, dan tarif jasa adalah nilai **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03 Nilai bulan berikut di bulan terakhir.** Target stok input armada memakai pemakaian bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral). Isian berperiode `*` berlaku untuk semua bulan; isian berperiode menimpa `*` untuk bulan itu saja.

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur (Jan 25, Feb 23, Mar 25). Hari libur yang tetap dikerjakan armada ditambahkan kembali per kelas alat (K-11), tidak di sini.
Input: L1.1.HARI_LIBUR.

**K-06† Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians beban pokok armada (K-36), varians biaya kontrak (K-136), dan semua pembanding aktual tidak memengaruhi laporan pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Di masukan ini indeks inflasi 1,004; 1,007012; 1,01204706 dan indeks upah 1,06 di ketiga bulan. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: servis dan suku cadang armada (K-26), premi asuransi armada, dasar pool tunai dan tarif pool mengikuti kegiatan kedua engine (K-29, K-29a, K-129, K-129a), semua beban umum dasar (K-45), promosi dasar (K-42).
- Diindeks upah: gaji pokok + tunjangan (K-51), serta tarif jam pekerja harian dan premi operator (K-33a, K-52).
- Tidak diindeks (nilai nominal bulan itu): tarif dasar kontrak dan eskalasinya (K-111), biaya rencana kontrak (K-110), harga solar, ban, dan pelumas (K-22), biaya perbaikan kerusakan (K-27), harga unit baru (K-28), tarif sewa alat (K-124), mobilisasi dan demobilisasi (K-126), nilai tender (K-118), sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong, jadi semua faktor di bawah bernilai 1. Bila diisi, faktor (1 + persen skenario) dikalikan ke:
- SKEN_VOL: jam operasi armada (K-12) dan bagian volume terpasang kontrak yang berasal dari porsi volume bulanan, tidak termasuk pekerjaan tambah (K-113);
- SKEN_HARGA: tidak mengubah laporan di paket ini, karena nilai kontrak dan harga pekerjaan tambah diisi langsung dari tarif (K-111, K-112) dan armada tidak punya tarif;
- SKEN_BAHAN dan SKEN_ENERGI: harga input armada menurut porsi harga yang mengikuti energi (K-22); SKEN_ENERGI juga ke pool utilitas armada (K-29, K-29a);
- SKEN_UPAH: dasar upah bulanan serta upah harian dan premi (K-51, K-33a).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Kurs, harga input dalam dolar (kedua engine), dan porsi valas pinjaman, sewa, dan kas kosong di masukan ini, jadi tidak ada konversi dan tidak ada selisih kurs. Kenaikan harga solar memengaruhi laporan lewat dua jalan terpisah yang tidak saling dihitung: harga beli solar armada (K-22) dan indeks harga solar kontrak (K-111).
Input: L1.1.KURS, L2.E6.HARGA_USD, L2.E7.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS (semuanya kosong).

---

## B. Armada, volume kerja, kontrak, dan pendapatan

Paket ini memakai dua engine dalam satu entitas.
- **Engine armada (E6):** kelas alat `excavator`, `dump truck`, `alat bantu`; jenis pekerjaan `pengupasan`, `coal getting`, `hauling`; input `solar`, `ban`, `pelumas`.
- **Engine kontrak (E7):** `kontrak pengupasan dan penambangan` (disingkat **kontrak utama**), `kontrak hauling`, `kontrak sewa alat`; item `pengupasan overburden`, `coal getting`, `hauling batubara`, `mobilisasi`; kelas pemilik `pemilik tambang swasta` dan `pemilik tambang badan usaha`.

**Setiap input dibaca pada bulan yang sedang dihitung.** Satu-satunya angka yang bisa terkunci sejak kontrak berlaku adalah nilai kontrak yang berasal dari **anggaran** (K-111). Di masukan ini nilai ketiga kontrak diisi langsung dari volume × tarif, jadi aturan kunci itu tidak dipakai: nilai kontrak diperbarui tiap bulan menurut K-111 (perubahan tarif hanya atas volume yang belum dikerjakan), dan progres dihitung ulang tiap bulan.

### B.1 Engine armada (E6)

**K-10 Mutasi unit armada.** Per kelas alat:
- Unit akhir bulan = unit akhir bulan lalu + unit masuk − unit keluar.
- **Unit tersedia** bulan itu = unit akhir **bulan lalu**. Unit yang masuk bulan itu baru beroperasi bulan berikutnya, dan unit yang keluar bulan itu masih dihitung tersedia sampai akhir bulan.

Di masukan ini unit tersedia: excavator 6 / 6 / 6; dump truck 36 / 36 / 40 (4 unit masuk Februari); alat bantu 6 / 6 / 6 (1 unit keluar Maret, jadi unit akhir Maret 5 tanpa pengaruh lain). Unit keluar **tidak** menimbulkan jurnal apa pun di engine; pelepasan yang punya nilai rupiah dicatat di register aset (K-63), dan di masukan ini tidak ada untuk alat bantu.
Input: L3.OPS44.UNIT_MASUK (mengisi L2.E6.UNIT_BELI), L3.OPS44.UNIT_KELUAR (mengisi L2.E6.UNIT_LEPAS). Jangan mengisi kedua baris engine itu.
Saldo awal: L2.E6.UNIT_AKHIR per kelas.

**K-11 Hari siap, unit-hari siap, dan operator.** Per kelas alat:
- Hari siap per unit = hari kerja (K-05) + hari libur yang tetap bekerja − hari alat tidak siap (rusak atau servis). Januari: excavator 25 + 4 − 2 = 27; dump truck 25 + 4 − 2 = 27; alat bantu 25 + 3 − 3 = 25.
- Unit-hari siap = unit tersedia (K-10) × hari siap per unit.
- Jam operasi per hari siap = jam kalender per hari (20) × fleet utilisation (excavator 0,75; dump truck 0,70; alat bantu 0,55) = 15; 14; 11 jam.
- Kebutuhan operator = unit tersedia × operator per alat (2,5; 2,2; 2). Orang-hari siap = kebutuhan operator × hari siap per unit.

Kebutuhan operator hanya dasar alokasi (K-32, K-33) dan cek kecukupan (memo); gaji operator dihitung dari jumlah orang kelompok LANGSUNG (K-50).
Input: L3.OPS44.HARI_BREAKDOWN (mengisi L2.E6.HARI_OFF), L3.OPS44.HARI_LIBUR_KERJA (mengisi L2.E6.HARI_LIBUR_JALAN), L3.OPS44.JAM_HARI, L3.OPS44.UT_FLEET (hasil kalinya mengisi L2.E6.LAYANAN_HARI), L3.OPS44.OPERATOR_UNIT (mengisi L2.E6.AWAK_UNIT), L1.1.HARI_LIBUR. Jangan mengisi keempat baris engine itu.

**K-11a Shift tambahan.** Kedua engine **tidak punya** blok shift tambahan: tidak ada shift cadangan, biaya per shift, atau pembulatan ke atas. Jam operasi atau jam sumber daya di atas kapasitas tidak dibatasi dan tidak menimbulkan biaya; ia hanya memunculkan cek kapasitas (memo) dan menaikkan utilisasi (K-31, K-125).

**K-12 Jam operasi untuk volume rencana.** Per kelas alat × jenis pekerjaan: jam operasi rencana = volume pekerjaan rencana ÷ produktivitas per jam operasi. Kombinasi yang produktivitasnya kosong berjam operasi nol. Jam operasi yang dipakai semua biaya = jam operasi rencana × (1 + skenario volume). Jam operasi per kelas = jumlah atas jenis pekerjaan. Kombinasi yang hidup di masukan ini:

| Kelas | Jenis pekerjaan | Produktivitas per jam | Volume Jan / Feb / Mar |
|---|---|---|---|
| excavator | pengupasan | 280 | 431.500 / 352.500 / 467.000 |
| excavator | coal getting | 200 | 75.600 / 57.600 / 82.800 |
| dump truck | pengupasan | 45 | 431.500 / 352.500 / 467.000 |
| dump truck | hauling | 26 | 52.500 / 45.000 / 67.500 |
| alat bantu | pengupasan | 600 | 431.500 / 352.500 / 467.000 |

Volume yang sama dikerjakan beberapa kelas alat sekaligus, jadi ia muncul sekali per kelas. Volume pekerjaan rencana adalah **isian**, tidak dihitung dari kontrak; hubungannya dengan volume kontrak ada di K-141. Seluruh pekerjaan armada dikerjakan alat sendiri (alat sewa pihak ketiga dicatat di kontrak, K-124).
Input: L3.OPS44.VOL_BCM, L3.OPS44.PRODUKTIVITAS (hasil baginya mengisi L2.E6.VOL_LAYANAN; jangan mengisi L2.E6.VOL_LAYANAN).

**K-13 Armada tanpa pendapatan.** Tarif, tambahan tarif, jam lewat, dan volume pendapatan armada kosong. Pendapatan armada, potongan, klaim pelanggan, dasar piutang, dan dasar PPN armada semuanya nol; semua pendapatan paket berasal dari kontrak (K-115). Yang tersisa dari armada di luar beban pokok hanya klaim kerusakan yang pulih (K-27).
Input (semuanya kosong): L2.E6.HARGA, L2.E6.TAMBAHAN_UNIT, L2.E6.JAM_LEWAT, L2.E6.TARIF_JAM_LEWAT, L2.E6.DISKON_PCT, L2.E6.KLAIM_PCT, L2.E6.PORSI_INTERNAL.

**K-14 Blok armada yang tidak hidup.** Semua input berikut kosong, jadi bloknya nol: pekerjaan armada oleh pihak ketiga dan tarifnya; muatan per layanan, kapasitas muat, dan penanganan muatan; biaya rute; uang jalan dan kasbonnya; porsi aktivitas tanpa muatan; servis tetap per unit per bulan; docking dan perawatan besar yang dikapitalisasi; pelepasan unit kelolaan engine dan sisa umur unit kelolaan pembuka; beban penjualan khusus armada.

Dua blok kosong itu punya aturan sendiri bila kelak diisi. Di masukan ini keduanya tidak mengubah angka apa pun:
- **Unit kelolaan yang dilepas tidak disusutkan lagi, mulai bulan lepas itu sendiri.** Porsi unit dilepas = unit kelolaan yang dilepas bulan itu ÷ unit kelolaan akhir bulan lalu (nol bila unit kelolaan bulan lalu nol), dihitung rata-rata per kelas alat dan bukan per unit tertentu. Dasar penyusutan saldo pembuka dan sisa saldo pembukanya dikalikan (1 − porsi itu). Untuk unit pembelian (K-28), cicilan bulanan berkurang sebesar harga perolehan yang ikut dilepas ÷ umur unit, dengan harga perolehan yang ikut dilepas = porsi itu × harga perolehan unit pembelian yang masih dimiliki akhir bulan lalu; penyusutannya paling sedikit nol. Karena tidak ada unit kelolaan yang dilepas, porsinya nol dan penyusutan K-28 berlaku penuh. Unit keluar di K-10 (alat bantu, Maret) adalah unit lama, bukan unit kelolaan, jadi tidak terkena aturan ini.
- **Uang jalan dibayar tunai lewat kasbon.** Bebannya masuk beban pokok kelas alat, tetapi **tidak** termasuk overhead tunai armada (K-38), jadi tidak berakrual (K-66), tidak berutang (K-92), dan tidak berPPN masukan (K-81). Biaya rute, penanganan muatan, dan sewa armada pihak ketiga tetap termasuk overhead tunai bila diisi.

Jumlah pekerja harian armada (12) hanya dipakai cek kecukupan orang, dan luas area per kelas (1.500 / 7.000 / 1.500) tidak dipakai karena tidak ada pool berbasis luas; keduanya tidak mengubah angka apa pun.
Input: L2.E6.SUBKON_PCT, L2.E6.TARIF_VENDOR, L2.E6.MUATAN_LAYANAN, L2.E6.KAP_MUATAN, L2.E6.TARIF_TANGANI, L2.E6.RUTE_LAYANAN, L2.E6.UJ_LAYANAN, L2.E6.HARI_KASBON, L2.E6.KOSONG_PCT, L2.E6.SERVIS_BULAN_UNIT, L2.E6.DOCKING_BAYAR, L2.E6.INTERVAL_DOCKING, L2.E6.DOCKING_SISA_UMUR, L2.E6.UNIT_LEPAS_KELOLA, L2.E6.HASIL_LEPAS_UNIT, L2.E6.UNIT_SISA_UMUR, L2.E6.BEBAN_JUAL_LAIN (semuanya kosong); diisi tanpa pengaruh: L2.E6.HC_HARIAN, L2.E6.LUAS_ARMADA.
Saldo awal (nol): L2.E6.DOCKING_SALDO, L2.E6.KASBON_SALDO. Harga perolehan unit pembelian yang masih dimiliki (L2.E6.BRUTO_BARU) tidak diisi dan mulai dari nol.

### B.2 Engine kontrak (E7)

Semua hitungan di bagian ini per kontrak (`r`) dan, bila disebut, per item (`i`), per sumber daya (`s`), atau per kelas pemilik (`c`).

**K-110 Anggaran biaya kontrak (RAP).**
- Biaya langsung anggaran per satuan item, per kontrak × item = biaya langsung rencana per satuan item + biaya sewa alat rencana per satuan item. Tidak ada biaya bahan di anggaran (koefisien material kosong).
- Anggaran biaya langsung per kontrak × item = volume kontrak × biaya langsung anggaran per satuan item.
- RAP per kontrak = jumlah anggaran biaya langsung semua item + anggaran overhead lapangan.

| Kontrak | Item | Volume kontrak | Biaya langsung rencana | Sewa alat rencana | Anggaran overhead |
|---|---|---|---|---|---|
| utama | pengupasan overburden | 10.000.000 | 21.000 | kosong | 7,2 M (per kontrak) |
| utama | coal getting | 2.000.000 | 6.300 | 900 | |
| hauling | hauling batubara | 1.500.000 | 31.000 | kosong | 2,7 M |
| hauling | mobilisasi | 1 | kosong | kosong | |
| sewa alat | pengupasan overburden | 900.000 | 10.500 | 12.000 | 0,45 M |

Item mobilisasi tidak punya biaya anggaran, jadi bobot dan nilai terpasangnya nol. Biaya rencana sudah memuat biaya armada sendiri; ia **hanya** membentuk anggaran, memo harga kontrak per item (K-112), dan ukuran progres (K-113, K-114). Biaya sesungguhnya dihitung di bagian C sampai E.
Input: L3.OPS44.VOL_KONTRAK (mengisi L2.E7.VOL_RAP), L3.OPS44.RAP_BIAYA_E7 (mengisi L2.E7.RAP_UPAH_UNIT), L3.OPS44.RAP_SEWA_ALAT (mengisi L2.E7.RAP_ALAT_UNIT), L3.OPS44.RAP_OVH_LAP (mengisi L2.E7.RAP_OVH), L2.E7.KOEF, L2.E7.HARGA_RAP_BAHAN (dua terakhir kosong). Jangan mengisi keempat baris engine yang diisi lapis khusus.

**K-111 Tarif efektif dan nilai kontrak awal.** Per kontrak × item:
- Eskalasi solar per satuan = tarif dasar × porsi bahan bakar dalam tarif item itu × (indeks harga solar bulan itu − 1). Porsi bahan bakar: pengupasan 30%, coal getting 25%, hauling 35%, mobilisasi kosong (tanpa eskalasi). Indeks: 1,04 / 1,04 / 1,08.
- Tarif efektif = tarif dasar + eskalasi solar. Tarif dasar: kontrak utama 28.000 dan 9.500; hauling 39.000 dan mobilisasi 2,5 M per paket; sewa alat 29.000.
- **Nilai kontrak awal** per kontrak, **Januari** (bulan pertama horizon) = jumlah atas item dari (volume kontrak **seluruhnya** × tarif efektif Januari). Volume yang sudah dikerjakan sebelum horizon ikut dinilai pada tarif Januari.
- **Nilai kontrak awal** per kontrak, **Februari dan seterusnya** = nilai kontrak awal bulan lalu, ditambah jumlah atas item dari dua bagian:
  - perubahan tarif atas volume yang belum dikerjakan = volume kontrak bulan lalu × (1 − porsi volume kumulatif sampai **akhir bulan lalu**) × (tarif efektif bulan itu − tarif efektif bulan lalu);
  - perubahan volume kontrak = (volume kontrak bulan itu − volume kontrak bulan lalu) × tarif efektif bulan itu. Di masukan ini volume kontrak tetap, jadi nol.
- Porsi volume kumulatif per kontrak × item = saldo pembukanya + porsi volume dikerjakan tiap bulan sejak Januari (K-113), tanpa skenario volume dan tanpa pekerjaan tambah. Pekerjaan bulan itu sendiri **belum** dikurangkan, jadi seluruh volume bulan itu memakai tarif baru.

Hasilnya adalah nilai kontrak **langsung**. Ia selalu terisi, jadi anggaran, markup, dan potongan negosiasi tidak dipakai untuk nilai kontrak (dua terakhir kosong).

Nilai kontrak langsung diperbarui **tiap bulan** dengan cara di atas, juga sesudah kontrak berlaku; aturan kunci di bawah **tidak** berlaku untuknya. Aturan kunci hanya untuk kontrak yang nilai langsungnya kosong, sehingga nilainya berasal dari anggaran (RAP ÷ (1 − markup) × (1 + skenario harga) × (1 − potongan negosiasi)):
- nilai kontrak dari anggaran terkunci pada nilai **bulan kontrak berlaku** (bulan tanda tangan) dan dipakai tanpa dihitung ulang mulai bulan berikutnya; sebelum berlaku, dihitung ulang tiap bulan;
- kontrak bersaldo pembuka (saldo pembuka buku pesanannya tidak nol) terkunci pada nilai **bulan pertama horizon**;
- kontrak yang ditandatangani sebelum horizon tetapi tanpa saldo pembuka buku pesanan tidak pernah dianggap berlaku, jadi nilainya terus dihitung ulang.

Di masukan ini ketiga kontrak berlaku sejak Januari (utama dan sewa alat bersaldo pembuka buku pesanan, hauling ditandatangani Januari), tetapi ketiganya bernilai langsung, jadi aturan kunci tidak mengubah angka apa pun.

Perubahan indeks solar **tidak berlaku surut**: volume yang sudah dikerjakan sampai akhir bulan lalu tetap pada nilai lamanya. Indeks Februari sama dengan Januari, jadi nilai kontrak Februari tetap. Di Maret (indeks 1,04 menjadi 1,08):

| Kontrak | Item | Porsi kumulatif akhir Februari | Volume belum dikerjakan | Kenaikan tarif per satuan | Kenaikan nilai kontrak |
|---|---|---|---|---|---|
| utama | pengupasan overburden | 0,36 + 0,04 + 0,03 = 0,43 | 5.700.000 | 28.672 − 28.336 = 336 | 1.915.200.000 |
| utama | coal getting | 0,37 + 0,042 + 0,032 = 0,444 | 1.112.000 | 9.690 − 9.595 = 95 | 105.640.000 |
| hauling | hauling batubara | 0 + 0,035 + 0,03 = 0,065 | 1.402.500 | 40.092 − 39.546 = 546 | 765.765.000 |
| hauling | mobilisasi | 1 | 0 | 0 | 0 |
| sewa alat | pengupasan overburden | 0,82 + 0,07 + 0,05 = 0,94 | 54.000 | 29.696 − 29.348 = 348 | 18.792.000 |

Nilai kontrak awal di masukan ini: utama 302.550.000.000 (Januari, Februari) dan 304.570.840.000 (Maret); hauling 61.819.000.000 dan 62.584.765.000; sewa alat 26.413.200.000 dan 26.431.992.000.

Pendapatan tetap diakui menurut persentase penyelesaian (K-115), **bukan** langsung per volume: kenaikan nilai kontrak masuk nilai kontrak efektif bulan itu, lalu dikalikan persentase penyelesaian kumulatif. Jadi untuk kontrak utama dan hauling hanya sebagian kenaikan diakui di Maret, dan sisanya mengikuti progres bulan-bulan berikutnya. Untuk kontrak sewa alat yang selesai Maret (persentase penyelesaian 1, K-114), seluruh kenaikannya diakui di Maret.
Input: L3.OPS44.TARIF_DASAR, L3.OPS44.PORSI_BBM_TARIF, L3.OPS44.INDEKS_SOLAR, L3.OPS44.VOL_KONTRAK, L3.OPS44.PORSI_VOL_BULAN (hasilnya mengisi L2.E7.NILAI_KONTRAK_LANGSUNG; jangan mengisi L2.E7.NILAI_KONTRAK_LANGSUNG), L2.E7.MARKUP, L2.E7.DISKON_NEGO (kosong).
Saldo awal: L2.E7.BUKU_PESANAN (utama 194.913.472.529; sewa alat 4.801.451.097; hauling nol), hanya untuk menentukan apakah kontrak sudah berlaku di awal horizon. L2.E7.KURVA_S_KUM = porsi volume kumulatif pembuka (utama pengupasan 0,36 dan coal getting 0,37; sewa alat pengupasan 0,82; lainnya nol). L2.E7.KONTRAK_BERLAKU dan L2.E7.NILAI_KONTRAK_AWAL tidak diisi (dianggap nol). L3.OPS44.NILAI_TARIF, L3.OPS44.TARIF_EFEKTIF, dan L2.E7.VOL_RAP juga tidak diisi dan **tidak dibutuhkan**: Januari dihitung penuh dari volume × tarif, tanpa nilai bulan lalu.

**K-112 Pekerjaan tambah kurang (VO).** Per kontrak:
- Harga pekerjaan tambah per satuan item = **tarif efektif** kontrak × item itu di bulan VO dikerjakan (K-111: tarif dasar + eskalasi solar bulan itu).
- Nilai VO bulan itu = jumlah atas item dari (volume VO × tarif efektif item itu bulan itu). Nilai VO sah = nilai VO × porsi VO sah tertulis.
- Nilai VO sah kumulatif = kumulatif bulan lalu + nilai VO sah bulan itu; angka lama tidak dinilai ulang. Nilai kontrak efektif = nilai kontrak awal bulan itu + nilai VO sah kumulatif.

Satu-satunya VO: 30.000 satuan pengupasan di kontrak utama, Februari, porsi sah 70%: 30.000 × 28.336 = 850.080.000, dan bagian sahnya × 0,7 = 595.056.000. Kenaikan indeks solar di Maret tidak menilai ulang angka ini. Harga kontrak per satuan item hasil sebaran nilai kontrak menurut bobot anggaran (nilai kontrak awal × biaya langsung anggaran per satuan item ÷ jumlah anggaran biaya langsung kontrak itu) hanya **memo** dan tidak dipakai menilai VO.

VO yang tidak sah tetap menambah volume, biaya, dan anggaran (K-113), tetapi tidak menambah nilai kontrak.
Input: L3.OPS44.VOL_KLAIM (mengisi L2.E7.VOL_VO), L3.OPS44.VO_SAH (mengisi L2.E7.VO_SAH_PCT), tarif efektif K-111 (mengisi L2.E7.HARGA_VO). Jangan mengisi L2.E7.VOL_VO, L2.E7.VO_SAH_PCT, dan L2.E7.HARGA_VO.
Saldo awal: L2.E7.VO_SAH_KUM dan L2.E7.VOL_VO_KUM (nol).

**K-113 Volume terpasang dan progres fisik.**
- Volume terpasang bulan itu, per kontrak × item = volume kontrak × porsi volume dikerjakan bulan itu × (1 + skenario volume) + volume VO bulan itu.
- Nilai terpasang bulan itu menurut anggaran, per kontrak = jumlah atas item dari (volume terpasang × biaya langsung anggaran per satuan item). Nilai terpasang kumulatif = kumulatif bulan lalu + bulan itu.
- Anggaran biaya langsung termasuk VO = jumlah atas item dari ((volume kontrak + volume VO kumulatif termasuk bulan itu) × biaya langsung anggaran per satuan item).
- Progres fisik kumulatif = nilai terpasang kumulatif ÷ anggaran biaya langsung termasuk VO. Tidak dibatasi 1.

Volume terpasang memuat bagian yang dikerjakan alat sewa pihak ketiga. Ia menggerakkan biaya sewa alat (K-124), jam sumber daya (K-125), jam orang (K-127), mobilisasi (K-126), dan pembagian biaya armada (K-142).
Input: L3.OPS44.PORSI_VOL_BULAN (mengisi L2.E7.KURVA_S_BULAN; jangan mengisi L2.E7.KURVA_S_BULAN).
Saldo awal: L2.E7.EV_KUM (utama 80,928 M; sewa alat 16,605 M; hauling nol). L2.E7.KURVA_S_KUM tidak memengaruhi progres; ia dipakai K-111 dan cek memo.

**K-114 Estimasi biaya sampai selesai (EAC) dan persentase penyelesaian.** Per kontrak:
- Biaya kontrak kumulatif = kumulatif bulan lalu + biaya kontrak bulan itu (K-134) + **biaya armada yang dibagikan ke kontrak itu** (K-142).
- Sisa biaya langsung = (anggaran biaya langsung termasuk VO − nilai terpasang kumulatif) × (1 + persen kenaikan biaya sisa pekerjaan; kontrak utama 2%, lainnya kosong).
- Sisa overhead lapangan = anggaran overhead lapangan × (1 − progres fisik kumulatif).
- EAC = biaya kontrak kumulatif + sisa biaya langsung + sisa overhead lapangan. Sisa mobilisasi dan demobilisasi yang belum terjadi **tidak** ditambahkan.
- Persentase penyelesaian kumulatif: nol bila EAC nol; selain itu yang lebih kecil antara 1 dan (biaya kontrak kumulatif ÷ EAC).

Beban pemeliharaan (K-119b), beban kerugian kontrak (K-119c), dan beban kapasitas menganggur **kedua** engine (K-31, K-131) bukan biaya kontrak dan tidak masuk biaya kumulatif maupun EAC. Kontrak sewa alat selesai Maret: progres fisiknya 1, sisa biayanya nol, dan persentase penyelesaiannya 1.
Input: L2.E7.OVERRUN_SISA; biaya armada mengisi L2.E7.BIAYA_ENGINE_LAIN (K-142; jangan mengisi L2.E7.BIAYA_ENGINE_LAIN).
Saldo awal: L2.E7.BIAYA_KUM (utama 83,35584 M; sewa alat 16,77105 M; hauling nol).

**K-115 Pendapatan menurut progres.** Per kontrak: pendapatan kumulatif = nilai kontrak efektif **bulan itu** (K-112) × persentase penyelesaian kumulatif (K-114); pendapatan bulan itu = pendapatan kumulatif bulan itu − pendapatan kumulatif bulan lalu (Januari: saldo pembuka). Hasilnya boleh negatif. Pendapatan **tidak** dihitung dari volume terpasang × tarif, tidak bergantung pada termin, dan tagihan item mobilisasi 2,5 M tidak diakui sekaligus: ia ikut nilai kontrak hauling dan diakui menurut progres.
Saldo awal: L2.E7.PDPT_KUM (utama 107.636.527.471; sewa alat 21.611.748.903; hauling nol).

**K-116 Pendapatan per kelas pemilik.** Kontrak utama milik `pemilik tambang swasta`; kontrak hauling dan sewa alat milik `pemilik tambang badan usaha`. Pendapatan neto per kelas = jumlah pendapatan bulan itu (K-115) kontrak milik kelas itu. Pendapatan **bukan** dasar piutang dan **bukan** dasar PPN keluaran: keduanya dari termin dan uang muka (K-119).
Input: L2.E7.PEMILIK.

**K-117 Blok kontrak yang tidak hidup.** Semuanya netral karena kosong:
- material proyek: pemakaian, harga beli, stok, dan cadangan usang nol; satu anggota material terdaftar tetapi stok dan saldonya nol, dan harga rata-ratanya nol;
- sewa per jam sumber daya dan waktu henti sumber daya; overhead keterlambatan; biaya perbaikan masa pemeliharaan;
- tarif borongan (tidak ada item BORONG);
- kapitalisasi biaya pengembangan dan amortisasinya. Porsi kapitalisasinya kosong, jadi upah tidak langsung lapangan dan gaji staf proyek yang dikapitalisasi nol. Bila diisi, kedua pool SDM kontrak (K-129) berkurang sebesar bagian yang dikapitalisasi, dan bagian itu dicatat sebagai pengurang beban di akun sendiri, `KAPITALISASI_BIAYA` (O.2);
- porsi penjualan internal per kelas pemilik; jumlah pekerja harian kontrak.

Jam efektif per orang per hari (8) hanya dipakai kebutuhan tenaga dan cek jam orang (memo).
Input: L2.E7.SELISIH_PAKAI, L2.E7.HARGA_LOKAL, L2.E7.DIO_BAHAN, L2.E7.USANG_BAHAN_PCT, L2.E7.PORSI_SEWA, L2.E7.TARIF_SEWA, L2.E7.HENTI_PCT, L2.E7.OVH_TUNDA, L2.E7.BIAYA_PERBAIKAN, L2.E7.TARIF_BORONG, L2.E7.PORSI_KAPITAL, L2.E7.MASA_AMORT_PENGEMBANGAN, L2.E7.PORSI_INTERNAL, L2.E7.HC_HARIAN (semuanya kosong); memo: L2.E7.JAM_HARI_ORANG.
Saldo awal (nol): L2.E7.STOK_UNIT, L2.E7.SALDO_MATERIAL, L2.E7.CAD_USANG_BAHAN, L2.E7.SALDO_PENGEMBANGAN.

**K-118 Beban tender dan jaminan (beban penjualan engine).** Per kelas pemilik per bulan:
- Nilai tender menang = nilai penawaran dikirim × tingkat menang (swasta 30%, badan usaha 25%).
- Beban tender dan jaminan = (nilai penawaran dikirim + nilai tender dilewati) × tarif telaah dokumen (0,0002) + nilai tender menang × tarif jaminan dan mobilisasi awal (0,001).

Tidak diindeks. Disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tetapi tidak masuk akrual (K-66). Nilai tender menang tidak menjadi kontrak baru.
Input: L2.E7.NILAI_DITAWAR, L2.E7.NILAI_DILEWATI, L2.E7.WIN_RATE, L2.E7.TARIF_TELAAH, L2.E7.TARIF_AWAL.

**K-119 Termin, uang muka, dan retensi.** Per kontrak:
- Termin bruto = nilai kontrak **efektif** bulan itu (K-112) × porsi termin bulan itu (utama 3,6% / 3,6% / 3%; hauling 4% / 2,8% / 4,2%; sewa alat 7% / 5% / 6,5%).
- Uang muka diterima: **hanya** pada bulan kontrak ditandatangani, sebesar nilai kontrak **awal** bulan itu × porsi uang muka. Hanya kontrak hauling (Januari 2027, 10%) = 6.181.900.000. Kontrak utama (April 2026, 5%) sudah menerima uang muka sebelum horizon; kontrak sewa alat (Oktober 2026) tanpa uang muka. Diterima tunai.
- Pelunasan uang muka dari termin = yang lebih kecil antara (saldo uang muka bulan lalu + uang muka diterima bulan itu) dan (termin bruto × porsi uang muka). Berlaku juga di bulan uang muka diterima.
- Saldo uang muka kontrak = saldo bulan lalu + diterima − pelunasan.
- Retensi ditahan = termin **bruto** × porsi retensi (5% di ketiga kontrak).
- Retensi ditagih: **hanya** pada bulan serah terima akhir, sebesar saldo piutang retensi bulan lalu + retensi ditahan bulan itu. Di horizon hanya kontrak sewa alat, Maret 2027 (1.314.164.745); kontrak utama April 2028 dan hauling Juli 2028.
- Saldo piutang retensi = saldo bulan lalu + ditahan − ditagih. Dicatat tanpa PPN.
- **Dasar piutang** per kontrak = termin bruto − pelunasan uang muka − retensi ditahan + retensi ditagih; per kelas pemilik = jumlah kontrak miliknya (K-90).
- **Dasar PPN keluaran** per kontrak = uang muka diterima + termin bruto − pelunasan uang muka; per kelas pemilik = jumlah kontrak miliknya (K-80). Retensi ditahan tidak mengurangi dasar ini dan retensi ditagih tidak menambahnya.

Input: L3.OPS44.PORSI_TERMIN (mengisi L2.E7.TERMIN_PCT), L3.OPS44.PORSI_RETENSI (mengisi L2.E7.RETENSI_PCT), L3.OPS44.BULAN_TTD (mengisi L2.E7.BULAN_KONTRAK), L3.OPS44.BULAN_SERAH_AKHIR (mengisi L2.E7.BULAN_FHO), L2.E7.UM_PCT. Jangan mengisi keempat baris engine yang diisi lapis khusus.
Saldo awal: L2.E7.UM_SALDO (utama 9.907.128.418), L2.E7.RETENSI_SALDO (utama 5.220.371.582; sewa alat 1.069.781.571). L2.E7.TERMIN_KUM hanya cek memo.

**K-119a Aset kontrak dan liabilitas kontrak.** Per kontrak: posisi neto kontrak = posisi neto bulan lalu + pendapatan bulan itu (K-115) − termin bruto bulan itu (K-119). Bila positif: aset kontrak = posisi neto dan liabilitas kontrak nol; bila negatif: liabilitas kontrak = nilai mutlaknya dan aset kontrak nol. Pemisahan per kontrak, tidak saling hapus antarkontrak; uang muka dan retensi tidak ikut posisi neto. Di masukan ini kontrak utama dan sewa alat punya aset kontrak, kontrak hauling punya liabilitas kontrak di ketiga bulan. Aset kontrak sewa alat tetap tersisa sesudah serah terima akhir, karena termin kumulatifnya lebih kecil dari nilai kontrak.
Saldo awal: L2.E7.NETO_KONTRAK, L2.E7.ASET_KONTRAK (utama 3.229.095.824; sewa alat 216.117.489), L2.E7.LIAB_KONTRAK (nol).

**K-119b Provisi pemeliharaan.** Per kontrak: beban pemeliharaan = **pendapatan** bulan itu (K-115) × porsi biaya pemeliharaan (hanya kontrak sewa alat, 0,5%). Saldo provisi = saldo bulan lalu + beban − biaya perbaikan (kosong). Beban ini masuk beban pokok (K-137), nonkas, dan bukan biaya kontrak. Provisi tidak dibalik saat serah terima akhir.
Input: L2.E7.GARANSI_PCT.
Saldo awal: L2.E7.PROVISI_PEML (sewa alat 108.058.745).

**K-119c Kerugian kontrak.** Per kontrak: kerugian belum terealisasi = (EAC − nilai kontrak efektif, minimal nol) × (1 − persentase penyelesaian kumulatif); beban kerugian bulan itu = kerugian belum terealisasi bulan itu − saldo provisi kerugian bulan lalu; saldo provisi = kerugian belum terealisasi bulan itu. Masuk beban pokok, nonkas, bukan biaya kontrak. Di masukan ini EAC ketiga kontrak di bawah nilai kontrak efektif, jadi nol.
Saldo awal: L2.E7.RUGI_KONTRAK_SALDO (nol).

---

## C. Biaya operasi armada, sewa alat, dan sumber daya kontrak

### C.1 Engine armada (E6)

Semua biaya di bagian ini digerakkan **jam operasi** (K-12), kecuali perbaikan kerusakan, dan seluruhnya menjadi beban pokok bulan itu (K-37).

**K-20 Aktivitas.** Aktivitas per kelas = jam operasi kelas itu (satu jam aktivitas per jam operasi, tanpa porsi kosong). Tidak ada pemakaian solar saat alat siap tetapi tidak bekerja.
Input: L2.E6.JARAK_LAYANAN diisi lapis khusus dengan angka tetap 1; jangan mengisinya.

**K-21 Pemakaian solar, ban, dan pelumas.** Per kelas × input: pemakaian = jam operasi kelas × pemakaian standar per jam operasi × (1 + persen selisih pemakaian input itu). Selisih pemakaian hanya solar, 2%. Pemakaian per input = jumlah atas kelas.

| Kelas | Solar (liter/jam) | Ban (buah/jam) | Pelumas (liter/jam) |
|---|---|---|---|
| excavator | 62 | kosong | 0,25 |
| dump truck | 30 | 0,0015 | 0,12 |
| alat bantu | 26 | 0,0004 | 0,15 |

Kelompok input: solar `BBM`; ban dan pelumas `PERAWATAN`.
Input: L3.OPS44.LITER_JAM, L3.OPS44.BAN_JAM, L3.OPS44.OLI_JAM (ketiganya mengisi L2.E6.STANDAR input masing-masing; jangan mengisi L2.E6.STANDAR), L2.E6.SELISIH_PAKAI, L3.OPS44.KELOMPOK_INPUT (mengisi L2.E6.JENIS_INPUT; jangan mengisi L2.E6.JENIS_INPUT).

**K-22 Harga, rencana pembelian, dan stok input.** Per input:
- Harga beli setelah skenario = harga beli × (1 + skenario bahan × (1 − porsi harga mengikuti energi) + skenario energi × porsi harga mengikuti energi). Porsi energi solar 1, lainnya kosong. Harga: solar 13.500 / 13.500 / 14.200; ban 18.000.000; pelumas 45.000.
- Target stok akhir = pemakaian input itu **bulan berikut** (K-03) × hari stok (solar 5, ban 30, pelumas 20) ÷ hari kalender **bulan itu**.
- Jumlah dibeli = pemakaian + target stok akhir − stok akhir bulan lalu, minimal nol (batas ini tidak pernah mengikat).
- Stok akhir = stok bulan lalu + jumlah dibeli − pemakaian. Nilai pembelian = jumlah dibeli × harga beli setelah skenario.

Jumlah nilai pembelian ketiga input adalah pembelian armada untuk lapis umum (K-81, K-91).
Input: L3.OPS44.HARGA_SOLAR, L3.OPS44.HARGA_BAN, L3.OPS44.HARGA_OLI (ketiganya mengisi L2.E6.HARGA_LOKAL input masing-masing; jangan mengisi L2.E6.HARGA_LOKAL), L2.E6.PORSI_ENERGI, L2.E6.DIO_INPUT.
Saldo awal: L2.E6.STOK_UNIT (solar 90.000; ban 30; pelumas 2.500).

**K-23 Persediaan input: rata-rata tertimbang bulanan, dan beban input per kelas.** Per input:
- Harga rata-rata = (saldo Rp bulan lalu + nilai pembelian) ÷ (stok bulan lalu + jumlah dibeli); nol bila pembaginya nol.
- Saldo akhir Rp = saldo bulan lalu + nilai pembelian − pemakaian per input × harga rata-rata.

Biaya input per kelas = pemakaian kelas itu (K-21) × harga rata-rata input itu, **bukan** harga beli bulan itu. Beban BBM per kelas = biaya solar; beban ban dan pelumas per kelas = biaya ban + biaya pelumas.
Saldo awal: L2.E6.SALDO_BAHAN (solar 1.197 juta; ban 525 juta; pelumas 110 juta), L2.E6.STOK_UNIT.

**K-26 Servis dan suku cadang.** Per kelas:
- Servis per jam operasi = biaya per work order ÷ jam operasi antar servis (250): excavator 45 juta ÷ 250 = 180.000; dump truck 12 juta ÷ 250 = 48.000; alat bantu 20 juta ÷ 250 = 80.000.
- Beban servis = jam operasi kelas × servis per jam operasi × indeks inflasi.

Jumlah work order boleh pecahan; tidak ada pembulatan ke servis utuh.
Input: L3.OPS44.BIAYA_WO, L3.OPS44.JAM_ANTAR_SERVIS (hasil baginya mengisi L2.E6.SERVIS_KM; jangan mengisi L2.E6.SERVIS_KM).

**K-27 Perbaikan kerusakan, klaim, dan piutang klaim.**
- Biaya perbaikan kerusakan diisi nominal per kelas per bulan (dump truck Februari 160 juta; excavator Maret 220 juta), tidak diindeks, dan seluruhnya (bruto) masuk beban pokok kelas itu.
- Klaim yang pulih per kelas = biaya perbaikan × porsi yang diklaim (excavator 50%, dump truck 60%, alat bantu kosong) = 96 juta di Februari dan 110 juta di Maret. Diakui sebagai **pendapatan lain-lain** (K-100) pada bulan yang sama, tanpa PPN; tidak mengurangi beban pokok dan tidak mengurangi biaya armada yang dibagikan ke kontrak (K-142).
- Saldo piutang klaim akhir bulan = dua bagian, keduanya dari jumlah klaim yang pulih semua kelas:
  - klaim **bulan itu** × (hari klaim 60 ÷ hari kalender bulan itu, paling banyak 1);
  - mulai Februari, klaim **bulan lalu** × ((hari klaim − hari kalender bulan itu, minimal nol) ÷ hari kalender bulan lalu, paling banyak 1).

  Di Januari bagian kedua nol: klaim sebelum horizon, termasuk saldo pembuka, dianggap cair di Januari. Klaim yang lebih tua dari bulan lalu tidak pernah ikut, jadi saldo paling banyak sebesar klaim dua bulan terakhir. Ia bagian aset operasi lain engine (K-95).
- Di masukan ini: Januari nol. Februari = 96 juta penuh (60 ÷ 28 dibatasi 1) + klaim Januari yang nol = 96 juta. Maret = 110 juta penuh (60 ÷ 31 dibatasi 1) + 96 juta penuh ((60 − 31) ÷ 28 = 29 ÷ 28, dibatasi 1) = 206 juta.
- **Cek hari klaim** (memo, satuan hari) = hari kalender bulan itu + hari kalender bulan lalu − hari klaim, paling tinggi nol; di Januari selalu nol. Nilainya 0 / **−1** / **−1**: di Februari 28 + 31 = 59 dan di Maret 31 + 28 = 59, sedangkan hari klaim 60. **Minus 1 hari di Februari dan Maret bukan salah hitung.** Itu peringatan bahwa hari klaim sehari lebih panjang daripada dua bulan yang dihitung, sehingga klaim dari dua bulan sebelumnya yang mungkin belum cair satu hari tidak ikut dihitung. Cek ini tidak masuk laporan, tidak mengubah saldo piutang, dan tidak perlu dikoreksi.

Input: L3.OPS44.BIAYA_BREAKDOWN (mengisi L2.E6.DARURAT), L3.OPS44.PORSI_KLAIM_RUSAK (mengisi L2.E6.KLAIM_PULIH_PCT), L2.E6.HARI_KLAIM. Jangan mengisi L2.E6.DARURAT dan L2.E6.KLAIM_PULIH_PCT.
Saldo awal: L2.E6.PIUTANG_KLAIM (nol).

**K-28 Unit armada baru (kelolaan engine).** Armada **lama** dicatat di register aset lapis umum dengan tujuan PABRIK (K-60) dan penyusutannya masuk pool 3 (K-29, K-129). Unit yang masuk lewat K-10 dicatat di sini, per kelas:
- Pengeluaran pembelian = unit masuk × harga per unit = 4 × 2,4 M = 9,6 M (dump truck, Februari). Dibayar tunai bulan itu tanpa utang.
- Penyusutan = pengeluaran pembelian ÷ umur (60 bulan), garis lurus tanpa nilai sisa, **mulai bulan pembelian itu sendiri** walaupun unitnya baru beroperasi bulan berikutnya: 160 juta di Februari dan 160 juta di Maret.
- Nilai buku akhir = nilai buku bulan lalu + pengeluaran pembelian − penyusutan.

Penyajian: nilai buku masuk jumlah aset di luar modal kerja (K-102); pengeluaran masuk arus kas investasi (K-103) dan dasar PPN masukan (K-81), tanpa utang; penyusutan masuk beban pokok kelasnya **langsung** (K-37), tidak lewat pool, tidak terkena faktor serap dan tidak terkena porsi biaya bersama, dan ikut penyusutan total (K-101).
Input: L2.E6.HARGA_UNIT, L2.E6.UMUR_UNIT.
Saldo awal (nol): L2.E6.ASET_UNIT_SALDO, L2.E6.UNIT_KELOLA.

### C.2 Engine kontrak (E7)

**K-124 Pekerjaan dengan alat sewa pihak ketiga.** Biaya per kontrak × item = volume terpasang (K-113) × porsi dikerjakan alat sewa × tarif sewa per satuan item. Di masukan ini: kontrak utama coal getting 10% × 9.000; kontrak sewa alat pengupasan 50% × 24.000. Tidak diindeks. Porsi alat sewa mengurangi jam orang (K-127), tetapi **tidak** mengurangi jam sumber daya (K-125), nilai terpasang (K-113), atau bagian biaya armada kontrak itu (K-142). Biaya ini dicatat di akun subkontraktor. Jumlahnya semua kontrak adalah "pembelian" kontrak untuk lapis umum (K-81, K-91); tidak ada pembelian material.
Input: L3.OPS44.PORSI_SUBKON_ALAT (mengisi L2.E7.PORSI_SUBKON), L3.OPS44.TARIF_SEWA_PER_SATUAN (mengisi L2.E7.HARGA_SUBKON). Jangan mengisi kedua baris engine itu.

**K-125 Sumber daya lapangan dan utilisasi.** Sumber daya: `regu survei` (3 regu, 1 shift, 8 jam) dan `regu pengawas lapangan` (4 regu, 2 shift, 8 jam). Ini bukan alat; kapasitas alat ada di armada (K-31).
- Jam tersedia per sumber daya = hari kerja (K-05, tanpa hari libur yang tetap bekerja) × shift × jam per shift × jumlah regu. Januari: 600 dan 1.600 jam.
- Jam dibutuhkan per kontrak × sumber daya = jumlah atas item dari (volume terpasang × jam per satuan item). Regu survei 0,0008 (pengupasan), 0,0008 (coal getting), 0,0004 (hauling); regu pengawas 0,0016; 0,0014; 0,001; mobilisasi kosong.
- **Jam sumber daya kontrak** = jumlah jam dibutuhkan kontrak itu atas kedua sumber daya; inilah basis "jam sumber daya" di E.2.
- Utilisasi per sumber daya = jam dibutuhkan semua kontrak ÷ jam tersedia (nol bila jam tersedia nol). Utilisasi penentu = utilisasi terbesar; di masukan ini regu survei di ketiga bulan (0,7643; 0,6688; 0,8263).

Input: L2.E7.UNIT_SD, L2.E7.SHIFT, L2.E7.JAM_SHIFT, L2.E7.JAM_SD_UNIT.

**K-126 Mobilisasi dan demobilisasi.** Per kontrak, beban bulan itu = biaya mobilisasi kontrak × nilai terpasang bulan itu ÷ anggaran biaya langsung termasuk VO (K-113) + biaya demobilisasi bila bulan itu bulan serah terima akhir.
- Biaya mobilisasi adalah **jumlah seluruh kontrak** (utama 3 M, hauling 1,8 M, sewa alat 0,6 M), diamortisasi menurut nilai terpasang **bulan itu**, bukan kumulatif. Demobilisasi hanya kontrak sewa alat, 350 juta di Maret.
- Beban masuk biaya kontrak (K-134) langsung, tidak lewat pool, tidak diindeks, dan dianggap dibayar tunai sebesar beban bulan itu: tanpa aset mobilisasi di neraca, PPN masukan, utang, dan akrual.

Biaya mobilisasi ini terpisah dari item tagihan mobilisasi kontrak hauling (K-111, K-115).
Input: L3.OPS44.BIAYA_MOBILISASI, L3.OPS44.BIAYA_DEMOB (hasilnya mengisi L2.E7.MOBIL_DEMOB; jangan mengisi L2.E7.MOBIL_DEMOB).

---

## D. Tenaga kerja

### D.1 Engine armada (E6)

**K-33a Upah harian dan premi operator armada.** Jumlahnya = (jam pekerja harian × tarif jam harian + premi) × indeks upah × (1 + skenario upah), dengan:
- jam pekerja harian = jumlah atas kelas × jenis pekerjaan dari (jam operasi × jam pekerja harian per jam operasi); hanya dump truck, hauling, 0,1 jam. Tarif jam harian 25.000;
- premi = jumlah atas kelas × jenis pekerjaan dari (jam operasi × premi per jam operasi): excavator 15.000 (pengupasan dan coal getting), dump truck 8.000 (pengupasan dan hauling), alat bantu 9.000 (pengupasan).

Hasilnya (141.161.902; 115.891.042; 157.425.576) dikirim ke lapis umum sebagai upah harian kelompok LANGSUNG (K-52) dan ikut dibagi 85/15 ke kedua engine (K-143). Ia tidak ditelusuri ke kelas alat yang menimbulkannya (K-33).
Input: L2.E6.JAM_ORANG_LAYANAN, L2.E6.PREMI_LAYANAN, L1.9.TARIF_JAM_HARIAN.

**K-33 Upah operator per kelas.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan, upah harian dan premi, THR, bonus, BPJS) × porsi biaya bersama armada (0,85) dialokasikan ke kelas menurut porsi kebutuhan operator kelas (K-11) terhadap jumlahnya (15 : 79,2 : 12 di Januari dan Februari; 15 : 88 : 12 di Maret). Basisnya jumlah operator, **bukan** orang-hari siap. Tidak terkena faktor serap.

### D.2 Engine kontrak (E7)

**K-127 Jam orang kontrak.** Jam orang per kontrak = jumlah atas item dari (volume terpasang × jam orang per satuan item × (1 − porsi alat sewa pihak ketiga, K-124)). Jam orang per satuan item: pengupasan 0,004; coal getting 0,004; hauling 0,002; mobilisasi kosong. Jam orang total = jumlah ketiga kontrak. Kebutuhan tenaga lapangan hanya memo.
Input: L2.E7.JAM_ORANG_UNIT.

**K-128 Basis upah per item.** Keempat item berbasis `BULANAN`, jadi kontrak **tidak** menimbulkan upah harian atau borongan (nol di ketiga bulan). Bila berbasis JAM, dibayar per jam orang; bila BORONG, per volume dikerjakan sendiri.
Input: L2.E7.BASIS_UPAH.

**K-133 Upah langsung per kontrak.** Seluruh biaya SDM kelompok LANGSUNG (K-58, termasuk premi operator armada) × porsi biaya bersama kontrak (0,15) dialokasikan ke kontrak menurut porsi jam orang kontrak terhadap jam orang total (K-127). Tidak terkena faktor serap. Nol bila jam orang total nol; dalam keadaan itu bagian kontrak atas biaya SDM LANGSUNG masuk beban kapasitas menganggur kontrak (K-131). Tidak terjadi di masukan ini.

---

## E. Pool biaya, beban pokok, dan aliran antar-engine

### E.1 Engine armada (E6)

**K-29 Pool biaya armada.** Sembilan pool, berurutan:

| No | Pool | Isi | Porsi variabel | Basis alokasi |
|---|---|---|---|---|
| 1 | sdm tidak langsung | Biaya SDM TIDAK_LANGSUNG (K-58) × 0,85 | 20% | orang-hari siap |
| 2 | staf armada | Biaya SDM STAF_PABRIK × 0,85 | tetap | orang-hari siap |
| 3 | penyusutan armada | (Penyusutan register + penyusutan aset hak guna) bertujuan PABRIK (K-62, K-64) × 0,85 | tetap | unit-hari siap |
| 4 | asuransi armada | Jumlah atas kelas dari (unit tersedia × premi per unit per tahun) ÷ 12 × indeks inflasi | tetap | unit-hari siap |
| 5 | izin dan uji berkala | 30 juta × indeks inflasi | tetap | unit-hari siap |
| 6 | pemeliharaan pool | Bagian dasar: 60 juta × indeks inflasi | 40% | unit-hari siap |
| 7 | telematika | 25 juta × indeks inflasi | tetap | unit-hari siap |
| 8 | utilitas pool | Bagian dasar: 20 juta × indeks inflasi × (1 + skenario energi) | 50% | unit-hari siap |
| 9 | rumah tangga pool | 15 juta × indeks inflasi | tetap | orang-hari siap |

Premi per unit per tahun: excavator 60 juta, dump truck 18 juta, alat bantu 30 juta. Penyusutan unit baru (K-28) **tidak** masuk pool 3. Pool 4 sampai 9 adalah pool tunai armada dan tidak dikalikan porsi biaya bersama.
Input: L2.E6.PREMI_UNIT_TAHUN, L2.E6.POOL_IZIN_DASAR, L2.E6.POOL_BENGKEL_DASAR, L2.E6.POOL_TELEMATIKA_DASAR, L2.E6.POOL_UTILITAS_DASAR, L2.E6.POOL_RT_DASAR, L3.OPS44.PORSI_BERSAMA_E6 (mengisi L2.E6.PORSI_BERSAMA; jangan mengisi L2.E6.PORSI_BERSAMA).

**K-29a Bagian pool armada yang mengikuti kegiatan (tarif pool).** Pool 6 (25.000) dan pool 8 (8.000 / 8.000 / 8.500) punya tarif per **unit-hari siap**, pada harga Desember 2026. Bagian mengikuti kegiatan = tarif × jumlah unit-hari siap ketiga kelas (K-11; bukan unit-hari terpakai) × indeks inflasi, dan untuk pool 8 juga × (1 + skenario energi).
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk overhead tunai armada (K-38), dasar PPN masukan, utang lain-lain, dan akrual.
- **Hanya bagian dasar** yang masuk K-30 sampai K-32.
- Bagian mengikuti kegiatan dibebankan **langsung** ke kelas menurut porsi unit-hari siap, tanpa faktor serap.

Input: L2.E6.POOL_BENGKEL_TARIF, L2.E6.POOL_UTILITAS_TARIF.

**K-30 Pemisahan variabel dan tetap armada.** Bagian variabel pool = nilai pool (pool 6 dan 8: bagian dasar saja) × porsi variabel (tabel K-29). Sisanya bagian tetap.
Input: L2.E6.POOL_VAR_PCT.

**K-31 Utilisasi armada dan beban kapasitas menganggur armada.**
- Unit-hari terpakai per kelas = jam operasi kelas (K-12) ÷ jam operasi per hari siap (K-11).
- Utilisasi armada = jumlah unit-hari terpakai ketiga kelas ÷ jumlah unit-hari siap ketiga kelas (0,7963; 0,7308; 0,8128). Bukan rata-rata utilisasi kelas.
- Faktor serap armada = yang lebih kecil antara 1 dan (utilisasi armada ÷ kapasitas normal 0,78). Satu faktor untuk semua pool dan kelas.
- Beban kapasitas menganggur armada = jumlah bagian tetap kesembilan pool × (1 − faktor serap). Langsung ke beban pokok bulan itu, tidak ke kelas alat, dan **tidak** dibagikan ke kontrak (K-142).

Di masukan ini faktor serap di bawah 1 hanya Februari (0,9369; beban 118.917.396).
Input: L2.E6.KAP_NORMAL.

**K-32 Urutan alokasi pool armada.** (1) Kumpulkan sembilan pool, bagian dasar saja untuk pool 6 dan 8. (2) Pecah variabel dan tetap. (3) Hitung faktor serap. (4) Alokasikan (variabel + tetap × faktor serap) tiap pool langsung ke kelas menurut porsi basisnya (tabel K-29). (5) Tambahkan bagian mengikuti kegiatan per kelas (K-29a). Hasilnya **overhead per kelas**. Tidak ada alokasi bertahap antarpool. Pool yang jumlah basisnya nol masuk beban kapasitas menganggur (tidak terjadi).

**K-36 Varians beban pokok armada.** Nol pada bulan BP.
Input: L2.E6.HPP_GL (kosong).

**K-37 Beban pokok armada.** Beban pokok per kelas = upah operator (K-33) + beban BBM + beban ban dan pelumas (K-23) + servis (K-26) + perbaikan kerusakan bruto (K-27) + penyusutan unit baru (K-28) + overhead per kelas (K-32). Beban pokok armada = jumlah ketiga kelas + beban kapasitas menganggur armada (K-31) + varians (nol).

**K-38 Angka armada yang dipakai lapis umum.** Overhead tunai armada = pool 4 sampai 9 (bagian dasar + bagian mengikuti kegiatan) + servis dan suku cadang (K-26) + perbaikan kerusakan (K-27). Solar, ban, dan pelumas tidak termasuk (masuk pembelian, K-22); upah, premi, dan penyusutan juga tidak. Uang jalan (nol di masukan ini) juga **tidak** termasuk, karena dibayar tunai lewat kasbon (K-14). Angka lain ada di tabel K-144.

### E.2 Engine kontrak (E7)

**K-129 Pool biaya lapangan kontrak.** Sepuluh pool, berurutan:

| No | Pool | Isi | Porsi variabel | Basis alokasi |
|---|---|---|---|---|
| 1 | sdm tidak langsung lapangan | Biaya SDM TIDAK_LANGSUNG × 0,15 | 20% | jam orang |
| 2 | staf proyek | Biaya SDM STAF_PABRIK × 0,15 | tetap | jam orang |
| 3 | penyusutan lapangan | (Penyusutan register + penyusutan aset hak guna) bertujuan PABRIK × 0,15 | tetap | jam sumber daya |
| 4 | kantor lapangan | 90 juta × indeks inflasi | tetap | luas area kerja |
| 5 | utilitas lapangan | kosong | – | jam sumber daya |
| 6 | pemeliharaan alat | kosong | – | jam sumber daya |
| 7 | keselamatan kerja | 60 juta × indeks inflasi | tetap | jam orang |
| 8 | asuransi konstruksi | kosong | – | nilai terpasang |
| 9 | pengamanan lokasi | 45 juta × indeks inflasi | tetap | luas area kerja |
| 10 | survei dan uji mutu | Bagian dasar: 25 juta × indeks inflasi | 50% | nilai terpasang |

Basis per kontrak: jam orang (K-127), jam sumber daya (K-125), nilai terpasang bulan itu (K-113), dan luas area kerja (utama 1.200, hauling 300, sewa alat 200). Pool 1 dan 2 tidak dikurangi kapitalisasi (K-117).
Input: L2.E7.POOL_KANTOR_LAP_DASAR, L2.E7.POOL_KESELAMATAN_DASAR, L2.E7.POOL_PENGAMANAN_DASAR, L2.E7.POOL_UJI_MUTU_DASAR, L2.E7.LUAS_LOKASI, L3.OPS44.PORSI_BERSAMA_E7 (mengisi L2.E7.PORSI_BERSAMA; jangan mengisi L2.E7.PORSI_BERSAMA); kosong: L2.E7.POOL_UTIL_LAP_DASAR, L2.E7.POOL_PEML_ALAT_DASAR, L2.E7.POOL_ASURANSI_CAR_DASAR.

**K-129a Bagian pool kontrak yang mengikuti kegiatan.** Hanya pool 10: 0,0004 per rupiah nilai terpasang × jumlah nilai terpasang bulan itu ketiga kontrak × indeks inflasi. Ia dibayar bersama bagian dasar (overhead tunai kontrak), tidak masuk K-130 sampai K-132, dan dibebankan langsung ke kontrak menurut porsi nilai terpasang, tanpa faktor serap. Tarif pool 5 dan 6 kosong.
Input: L2.E7.POOL_UJI_MUTU_TARIF; kosong: L2.E7.POOL_UTIL_LAP_TARIF, L2.E7.POOL_PEML_ALAT_TARIF.

**K-130 Pemisahan variabel dan tetap kontrak.** Sama dengan K-30, memakai porsi variabel tabel K-129.
Input: L2.E7.POOL_VAR_PCT.

**K-131 Faktor serap dan beban kapasitas menganggur kontrak.** Faktor serap kontrak = yang lebih kecil antara 1 dan (utilisasi sumber daya penentu, K-125 ÷ kapasitas normal 0,7). Beban kapasitas menganggur kontrak = jumlah bagian tetap kesepuluh pool × (1 − faktor serap); langsung ke beban pokok, tidak ke kontrak dan tidak ke biaya kumulatif. Di masukan ini hanya Februari (0,9555; beban 22.409.656). Faktor ini terpisah dari faktor serap armada.

**Bulan tanpa jam orang kontrak.** Bila jam orang total ketiga kontrak nol, seluruh biaya SDM LANGSUNG × 0,15 (tidak hanya bagian tetapnya) ditambahkan ke beban kapasitas menganggur kontrak, supaya biaya itu tidak hilang dari beban pokok. Tambahan ini tidak lewat pool dan tidak terkena faktor serap. Di masukan ini jam orang tidak nol di ketiga bulan, jadi tambahannya nol dan aturan ini tidak mengubah angka apa pun.
Input: L2.E7.KAP_NORMAL.

**K-132 Urutan alokasi pool kontrak.** Sama dengan K-32, memakai basis tabel K-129, lalu ditambah bagian mengikuti kegiatan (K-129a). Hasilnya **overhead lapangan kontrak**.

**K-134 Biaya kontrak per kontrak.** Biaya kontrak bulan itu = upah langsung (K-133) + biaya alat sewa pihak ketiga (K-124) + overhead lapangan kontrak (K-132) + mobilisasi dan demobilisasi (K-126). Bahan dan overhead keterlambatan nol. Biaya armada sendiri **tidak** termasuk: ia hanya ditambahkan di biaya kumulatif (K-114).

**K-136 Varians biaya kontrak.** Nol pada bulan BP.
Input (kosong): L2.E7.BIAYA_GL_BAHAN, L2.E7.BIAYA_GL_UPAH, L2.E7.BIAYA_GL_SUBKON, L2.E7.BIAYA_GL_SEWA, L2.E7.BIAYA_GL_MOBIL, L2.E7.BIAYA_GL_TUNDA, L2.E7.BIAYA_KARTU.

**K-137 Beban pokok kontrak.** Beban pokok kontrak = jumlah atas kontrak dari (biaya kontrak, K-134 + beban pemeliharaan, K-119b + beban kerugian kontrak, K-119c) + beban kapasitas menganggur kontrak (K-131). Biaya armada yang dibagikan (K-142) **tidak** masuk beban pokok kontrak.

### E.3 Aliran antar-engine dan lingkup

**K-140 Lingkup kanal.** Lapis umum memakai dua kanal: `pemilik tambang swasta` dan `pemilik tambang badan usaha`, sama dengan kelas pemilik engine kontrak. Jenis pekerjaan armada (`pengupasan`, `coal getting`, `hauling`) juga berhuruf `c`, tetapi hanya hidup di dalam engine armada dan **bukan** kanal lapis umum; jam operasi armada tidak menjadi unit terjual lapis umum. Semua angka per kanal (pendapatan, dasar piutang, dasar PPN) berasal dari kontrak.

**K-141 Volume kerja armada lawan volume kontrak.** Volume pekerjaan rencana armada (K-12) diisi sebagai angka dan **tidak** dihitung ulang dari kontrak. Penyusun kunci memakai isian apa adanya. Sebagai pemeriksaan, isian itu sama dengan volume terpasang kontrak (K-113, termasuk VO) dikurangi bagian alat sewa pihak ketiga: pengupasan Januari 400.000 + 63.000 × 50% = 431.500; coal getting 84.000 × 90% = 75.600; hauling 52.500.

**K-142 Biaya armada yang dibagikan ke kontrak.** Per kontrak = jumlah beban pokok ketiga kelas alat bulan itu (K-37, **tanpa** beban kapasitas menganggur armada) × nilai terpasang bulan itu kontrak itu ÷ jumlah nilai terpasang bulan itu ketiga kontrak (K-113). Nol bila jumlah nilai terpasang nol.
- Angka ini **hanya** masuk biaya kontrak kumulatif, lalu EAC dan persentase penyelesaian (K-114). Bebannya tetap di beban pokok armada, jadi tidak dihitung dua kali dan tidak perlu dieliminasi.
- Nilai terpasang kontrak sewa alat dan coal getting memuat bagian yang dikerjakan alat sewa pihak ketiga; porsi itu ikut menarik biaya armada apa adanya.
- Klaim kerusakan yang pulih tidak dikurangkan.

Contoh Januari: 11.159.582.415 × 9.004.800.000 ÷ 12.049.800.000 = 8.339.541.547 untuk kontrak utama.
Input: tidak ada; hasilnya mengisi L2.E7.BIAYA_ENGINE_LAIN.

**K-143 Biaya bersama lapis umum.** Biaya SDM LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK (K-58) serta penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64) dibagi 0,85 ke armada dan 0,15 ke kontrak (jumlahnya 1). LANGSUNG lewat K-33 dan K-133; sisanya lewat pool 1, 2, dan 3 kedua engine. Satu porsi berlaku untuk semua jenis biaya itu. Akibatnya premi operator armada 15% dipikul kontrak, dan penyusutan armada lama 15% masuk pool lapangan kontrak. Penyusutan unit baru (K-28) seluruhnya di armada.

**K-144 Penjumlahan ekspor kedua engine ke lapis umum.**

| Angka di lapis umum | Armada (E6) | Kontrak (E7) |
|---|---|---|
| Pendapatan neto, dasar piutang, dasar PPN per kanal | nol (K-13) | K-116, K-119 |
| Volume jual, pendapatan sampingan, penjualan internal | nol | nol |
| Beban pokok | K-37 | K-137 |
| Beban penjualan engine (K-44) | nol | beban tender dan jaminan (K-118) |
| Overhead tunai (K-66, K-81, K-92) | K-38 | pool 4–10 + bagian mengikuti kegiatan (K-129, K-129a) |
| Pembelian (K-81, K-91) | solar, ban, pelumas (K-22) | biaya alat sewa pihak ketiga (K-124) |
| Persediaan (K-94) | saldo solar, ban, pelumas (K-23) | nol |
| Aset operasi lain (K-95) | piutang klaim (K-27) | aset kontrak + piutang retensi (K-119, K-119a) |
| Liabilitas operasi lain (K-96) | nol | liabilitas kontrak + uang muka kontrak + provisi pemeliharaan + provisi kerugian kontrak |
| Laba rugi lain (K-100) | klaim yang pulih (K-27) | nol |
| Upah harian LANGSUNG (K-52) | K-33a | nol (K-128) |
| Aset tetap engine (K-102), pengeluarannya (K-103, K-81), penyusutannya (K-101) | unit baru (K-28) | nol, termasuk kapitalisasi biaya pengembangan dan akun pengurang bebannya (K-117) |

Pos ekspor lain (beban keuangan engine, investasi, PPh final, koreksi fiskal, kas dibatasi, bunga dikapitalisasi, pelepasan aset engine) nol di kedua engine. Karena penjualan internal nol, pendapatan bersih dan beban pokok laporan adalah jumlah kedua engine **tanpa eliminasi**.

**K-145 Urutan hitung tiap bulan.**
1. Armada tanpa rupiah: unit, hari siap, jam operasi, pemakaian input (K-10 sampai K-12, K-21); kontrak tanpa rupiah: volume terpasang, nilai terpasang, jam orang, jam sumber daya (K-113, K-125, K-127).
2. Upah harian dan premi (K-33a), biaya SDM lapis umum (K-58), penyusutan PABRIK (K-62, K-64).
3. Beban pokok per kelas alat (C.1, E.1).
4. Bagian biaya armada per kontrak (K-142), lalu nilai kontrak, biaya kontrak, EAC, pendapatan, termin (B.2, C.2, D.2, E.2).
5. Lapis umum (F sampai N).

---

## F. Beban penjualan

**K-40† Pengiriman lapis umum.** Nol. Tidak ada unit terjual lapis umum (jam operasi armada bukan unit terjual, K-140) dan ongkos kirim per unit kosong.
Input: L1.8.KIRIM_UNIT (kosong).

**K-41† Komisi.** Nol: persen komisi kosong di kedua kelas pemilik. Bila diisi: pendapatan neto kelas pemilik (K-116) × persen komisi, dibayar tunai bulan itu, tanpa PPN masukan dan tanpa utang.
Input: L1.8.KOMISI_PCT (kosong).

**K-42 Promosi.** Dasar promosi × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.PROMOSI_DASAR.

**K-43† Listing dan program dagang.** Nol (kosong). Bila diisi: nominal per kanal per bulan, kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.LISTING (kosong).

**K-44† Isi beban penjualan.** Beban penjualan = promosi (K-42) + biaya SDM kelompok JUAL (K-58) + penyusutan aset register bertujuan JUAL (kendaraan pemasaran) + beban kerugian piutang (K-90, negatif bila cadangan turun) + beban penjualan engine, yaitu beban tender dan jaminan kontrak kedua kelas pemilik (K-118). Pengiriman, komisi, dan listing nol. Beban penjualan engine kena PPN masukan dan masuk utang lain-lain, tetapi tidak masuk akrual.

---

## G. Beban umum dan administrasi

**K-45† Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi: sewa kantor jangka pendek, listrik dan air kantor, telepon dan internet, ATK, perjalanan, jasa profesional, perizinan, asuransi non-pabrik, TI, pemeliharaan kantor dan kendaraan, representasi, sumbangan, administrasi bank, dan lain-lain. Di masukan ini sembilan pos diisi (sewa kantor 45 juta; listrik dan air 7; telepon dan internet 5; ATK 3; perjalanan 8; jasa profesional 60; perizinan 4; TI 9 + 3; administrasi bank 2 juta), jumlah dasarnya 146 juta per bulan. Semuanya kena PPN masukan, masuk akrual, dan masuk utang lain-lain (K-92).
- Biaya SDM kelompok UMUM.
- Penyusutan aset tetap dan aset hak guna bertujuan UMUM.
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-65).
- Alokasi biaya bersama dari entitas lain = biaya bersama × porsi entitas (80 juta × 25% = 20 juta per bulan), tidak diindeks. Dibayar tunai di bulan yang sama dan tidak kena PPN.

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PERJALANAN_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.TI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.BANK_DASAR, L1.10.LAIN_UMUM_DASAR (semuanya per departemen), L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

---

## H. Sumber daya manusia

**K-50† Kelompok dan jumlah orang.** Lima kelompok:
- LANGSUNG: operator dan mekanik armada serta tenaga lapangan kontrak bergaji bulanan (115 orang), dipikul kedua engine (K-143);
- TIDAK_LANGSUNG: pengawas dan mandor (30), dipikul kedua engine;
- STAF_PABRIK: staf teknik, bengkel, dan proyek (22), dipikul kedua engine;
- JUAL (4);
- UMUM (14).

Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong). Kebutuhan operator armada (K-11) dan kebutuhan tenaga lapangan kontrak tidak mengubah jumlah orang. Pekerja harian tidak dihitung per orang; biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = upah harian dan premi operator armada (K-33a) + upah harian dan borongan kontrak (nol, K-128). Tidak ada biaya shift. Upah ini masuk biaya SDM LANGSUNG dan utang gaji (K-56), lalu dibagi ke kedua engine (K-143).
Input: L2.E6.JAM_ORANG_LAYANAN, L2.E6.PREMI_LAYANAN, L2.E7.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN.

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok. Pada bulan pembayaran THR (nomor bulan kalender 1–12), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54 Bonus.** Sama dengan THR, memakai faktor bonus dan bulan bonus.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55† BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah sesudah indeks upah; batas upah program) × tarif program. Batas hanya ada untuk Kesehatan (12 juta) dan JP (10 juta); batas kosong berarti tanpa batas. Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur. Iuran bagian karyawan dan potongan PPh 21 tidak dimodelkan terpisah. Iuran atas upah harian dan premi tidak dihitung (lingkup model).
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan premi (K-52, hanya LANGSUNG) bulan itu) × hari gaji belum dibayar ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum (tidak dialokasi ke pabrik) dan bersifat nonkas. Pembayaran pesangon mengurangi liabilitas dan kas. Pengukuran kembali (positif = liabilitas naik) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian dan premi (K-52, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
- LANGSUNG: 85% ke upah operator armada (K-33), 15% ke upah langsung kontrak (K-133);
- TIDAK_LANGSUNG: 85% ke pool 1 armada, 15% ke pool 1 kontrak (K-29, K-129);
- STAF_PABRIK: 85% ke pool 2 armada, 15% ke pool 2 kontrak;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60 Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil dari register aset (saldo per 31 Des 2026). Nilai ini sama dengan saldo pembuka neraca untuk aset itu.
Input: L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61 Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis. Aset dalam penyelesaian tidak disusutkan. Penyusutan per tujuan:
- PABRIK (armada alat berat, bengkel dan workshop, peralatan bengkel baru mulai Februari, kendaraan sarana lapangan sampai Februari): 85% ke pool 3 armada dan 15% ke pool 3 kontrak (K-143), lalu ke beban pokok atau beban kapasitas menganggur masing-masing engine;
- JUAL (kendaraan pemasaran) ke beban penjualan;
- UMUM (peralatan kantor) ke beban umum.

Unit armada yang dibeli lewat engine (K-28) tidak ada di register ini.
Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63 Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Di masukan ini sewa mess dan base camp mulai Februari, 60 juta per bulan untuk 24 bulan dengan diskonto 12% setahun; sebelum bulan mulai tidak ada pembayaran.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka. Aset hak guna awal sama besar.
- Pada bulan mulai: aset hak guna dan liabilitas bertambah sebesar nilai itu, pembayaran pertama langsung mengurangi liabilitas, dan bunga bulan itu nol.
- Bulan berikutnya: bunga = saldo liabilitas akhir bulan lalu × tarif ÷ 12; liabilitas akhir = awal + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa. Tujuannya PABRIK, jadi penyusutannya dibagi ke pool 3 kedua engine (K-143).
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ sisa masa saldo awal bila sisa masa itu diisi, atau ÷ masa manfaat bila tidak; berhenti saat saldo pembuka habis. Kedua cicilan dijumlahkan. Di masukan ini saldo pembuka 9 juta dengan sisa masa 3 bulan (3 juta per bulan) dan pembayaran Januari 36 juta bermasa 12 bulan (3 juta per bulan).
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead tunai kedua engine) bulan itu × hari akrual ÷ hari kalender.

**Overhead tunai engine:** armada = pool 4 sampai 9 (bagian dasar + bagian mengikuti kegiatan) + servis dan suku cadang + perbaikan kerusakan (K-38); kontrak = pool 4 sampai 10 (bagian dasar + bagian mengikuti kegiatan) (K-129, K-129a).

Yang **tidak** masuk dasar akrual: pembelian solar, ban, dan pelumas, alat sewa pihak ketiga, mobilisasi dan demobilisasi, beban tender, promosi, upah dan premi, dan pembelian unit armada. Akrual tanpa PPN. Lihat juga K-92: hari akrual dan hari utang lain-lain adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
Input: L1.12.HARI_AKRUAL.

**K-67 Provisi umum.** Beban provisi disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian provisi mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian.
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68† Derivatif dan kas dibatasi.** Tidak dipakai (kosong). Kedua engine tidak punya kas dibatasi.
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

**K-80† PPN keluaran.** Dasar per kelas pemilik = jumlah atas kontrak miliknya dari (uang muka diterima + termin bruto − pelunasan uang muka) (K-119), terutang saat uang muka diterima dan termin ditagih, **bukan** saat pendapatan diakui. Retensi ditahan tidak mengurangi dasar dan retensi ditagih tidak menambahnya. PPN keluaran = jumlah atas kelas pemilik dari (dasar × porsi kena PPN kelas itu, keduanya 1) × tarif PPN. Klaim kerusakan yang pulih dan hasil pelepasan aset tidak dikenai PPN keluaran.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar terdiri atas:
- pembelian: solar, ban, dan pelumas armada (K-22) + biaya alat sewa pihak ketiga kontrak (K-124); tidak ada pengurangan penjualan internal;
- dasar pembelian non-bahan;
- belanja modal register aset (K-61);
- pengeluaran pembelian unit armada (K-28).

Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead tunai kedua engine (K-66) + promosi + beban tender dan jaminan (K-118) (pengiriman dan listing nol). PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan (0,9). Satu porsi berlaku untuk semua jenis pembelian.

Tidak masuk dasar PPN masukan: gaji, upah harian dan premi, BPJS, komisi, mobilisasi dan demobilisasi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, penyusutan, biaya armada yang dibagikan ke kontrak (K-142), dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96).

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Jadi beban bulanan bisa negatif bila laba kumulatif turun. Koreksi fiskal positif menambah penghasilan kena pajak. Rugi fiskal awal adalah angka tetap untuk setahun.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi. Di masukan ini saldonya positif dan menurun (40 juta pembuka; 38; 35; 30 juta).
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86† PPh final.** Tidak ada penghasilan final di OPS-44 (nol). Pendapatan jasa pertambangan dikenai PPh badan biasa (K-83).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kelas pemilik = dasar piutang kelas itu bulan itu (K-119: termin bruto − pelunasan uang muka − retensi ditahan + retensi ditagih; **bukan** pendapatan) × (1 + porsi kena PPN × tarif PPN) × hari piutang (swasta 45, badan usaha 60) ÷ hari kalender. Seluruh dasar, termasuk retensi ditagih, dikalikan faktor PPN itu. Saldo dihitung ulang tiap bulan dan tidak dibatasi satu bulan tagihan. Cadangan kerugian per kelas = saldo piutang × persen cadangan (0,5% dan 0,2%). Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu, boleh negatif (disajikan di beban penjualan). Penghapusan piutang tidak dimodelkan. Piutang retensi, aset kontrak, dan piutang klaim tidak dicadangkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91† Utang usaha.** Saldo = pembelian bulan itu (solar, ban, dan pelumas armada, K-22, + alat sewa pihak ketiga kontrak, K-124) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal dan pembelian unit armada tidak menimbulkan utang. Mobilisasi dan demobilisasi dibayar tunai bulan itu, tanpa utang.
Input: L1.14.DPO_LAIN.

**K-93† Uang muka.** Uang muka pemasok diisi sebagai saldo akhir bulan (300; 250; 350 juta); perubahannya adalah arus kas operasi. Uang muka kontrak dihitung di K-119; uang muka pelanggan lapis umum kosong supaya tidak ganda.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.
Saldo awal (nol): L1.14.UM_PEMASOK, L1.14.UM_PELANGGAN.

**K-94† Persediaan di neraca.** Persediaan = saldo solar, ban, dan pelumas armada (K-23). Material kontrak dan cadangannya nol. Pekerjaan kontrak yang sudah diakui pendapatannya tetapi belum ditagih adalah aset kontrak (K-119a), bukan persediaan.

**K-95† Aset modal kerja.** Aset modal kerja = piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (piutang klaim armada, K-27, + aset kontrak, K-119a, + piutang retensi, K-119) + uang muka pemasok + biaya dibayar di muka. Piutang dana talangan dan PPh final dibayar di muka nol.

**PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96). Nilai buku unit armada baru (K-28) juga di luar pos ini.
Input: L1.14.TALANGAN, L1.14.HARI_TAGIH_TALANGAN (kosong).

**K-96† Liabilitas modal kerja.** Liabilitas modal kerja = utang usaha (K-91) + utang lain-lain (K-92) + uang muka pelanggan (nol) + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi umum + liabilitas operasi lain engine (liabilitas kontrak, K-119a, + saldo uang muka kontrak, K-119, + provisi pemeliharaan, K-119b, + provisi kerugian kontrak, K-119c, semua kontrak; armada nol). Di masukan ini saldo PPN Februari dan Maret negatif (lebih bayar) dan masuk sebagai angka negatif.

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih = pendapatan ketiga kontrak menurut progres (K-115; armada nol)
- − Beban pokok penjualan = beban pokok armada (K-37) + beban pokok kontrak (K-137), tanpa eliminasi
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset register (K-63) + input lain-lain − beban provisi (K-67) + klaim kerusakan yang pulih (K-27)
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman + bunga sewa − pendapatan bunga − laba selisih kurs (nol)
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset register (semua tujuan) + penyusutan aset hak guna + penyusutan unit armada baru (K-28). EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka dan amortisasi mobilisasi bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap register + aset dalam penyelesaian + aset hak guna + nilai buku unit armada baru (K-28) + saldo pajak tangguhan neto (**bertanda**, K-85) + kas dibatasi dan nilai wajar derivatif (nol, K-68).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset register
  - − kenaikan aset modal kerja (K-95)
  - \+ kenaikan liabilitas modal kerja (K-96, termasuk uang muka kontrak, provisi, dan perubahan saldo PPN dan utang PPh bertanda)
  - − pengukuran kembali imbalan kerja (K-57: nonkas, tetapi menaikkan liabilitas imbalan kerja)

  Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal dan pembelian unit armada), uang muka kontrak yang diterima, mobilisasi, klaim kerusakan, dan pembayaran biaya dibayar di muka berada di operasi. Penyesuaian selisih kurs dan derivatif nol.
- **Investasi** = hasil pelepasan aset tetap register − belanja modal register − pengeluaran pembelian unit armada (K-28); semuanya tanpa PPN.
- **Pendanaan sebelum revolver** = pencairan pinjaman − angsuran − porsi pokok sewa + setoran modal − dividen.
- **Pendanaan** = pendanaan sebelum revolver + penarikan (pelunasan) revolver.
- **Arus kas bersih** = operasi + investasi + pendanaan.
- **Kas akhir** = kas awal + arus kas bersih.

Di masukan ini kas sebelum revolver selalu di atas kas minimum 5 M, jadi revolver tidak pernah ditarik.

**K-104 Pos memo.**
- PPh badan tahun berjalan = angka kumulatif di K-83.
- Dasar pembelian non-bahan kena PPN = angka di K-81.
- Saldo PPN = saldo bertanda di K-82 (positif kurang bayar, negatif lebih bayar).
- Utang PPh = saldo bertanda di K-84.

---

## O. Pos rincian, akun TB, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan (bukan kumulatif, kecuali yang namanya kumulatif atau saldo) menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan. Sel yang kombinasinya tidak punya isian bernilai nol.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.OPS44.JAM_OP_PLAN | Jam operasi rencana per kelas alat × jenis pekerjaan (K-12) = volume pekerjaan rencana ÷ produktivitas; **sebelum** skenario volume; nol bila produktivitas kosong; **tidak** termasuk jam alat sewa pihak ketiga. |
| L2.E6.UNIT_HARI_SIAP | Unit-hari siap per kelas (K-11) = unit tersedia (unit akhir **bulan lalu**) × hari siap per unit; **tidak** memuat unit yang masuk bulan itu. |
| L2.E6.HARI_JALAN | Unit-hari terpakai per kelas (K-31) = jam operasi kelas ÷ jam operasi per hari siap; **tidak** sama dengan unit-hari siap dan tidak dibatasi olehnya. |
| L2.E6.UTIL_ARMADA | Utilisasi armada (K-31) = jumlah unit-hari terpakai ÷ jumlah unit-hari siap ketiga kelas; **bukan** rata-rata utilisasi per kelas dan bukan fleet utilisation isian. |
| L2.E6.FAKTOR_SERAP | Faktor serap armada (K-31) = min(1; utilisasi armada ÷ 0,78); **tidak** sama dengan faktor serap kontrak. |
| L2.E6.BELI_RP | Nilai pembelian per input armada (K-22) = jumlah dibeli × harga beli bulan itu, tanpa PPN; **tidak** termasuk servis, perbaikan, atau pembelian unit. |
| L2.E6.HARGA_RATA | Harga rata-rata tertimbang per input (K-23) = (saldo Rp lalu + pembelian) ÷ (stok lalu + jumlah dibeli); **tidak** sama dengan harga beli bulan itu. |
| L2.E6.BEBAN_BBM | Beban solar per kelas (K-23) = pemakaian solar **termasuk** selisih pemakaian 2% × harga rata-rata; **tidak** termasuk pelumas. |
| L2.E6.BEBAN_BAHAN_AWAT | Beban ban dan pelumas per kelas (K-23), pada harga rata-rata; **tidak** termasuk servis dan suku cadang. |
| L2.E6.BEBAN_SERVIS | Beban servis dan suku cadang per kelas (K-26) = jam operasi × biaya per jam × indeks inflasi; **tidak** termasuk ban, pelumas, dan perbaikan kerusakan. |
| L2.E6.PIUTANG_KLAIM | Saldo piutang klaim kerusakan (K-27) = klaim yang pulih bulan itu semua kelas (dikalikan 60 ÷ hari kalender, paling banyak 1) + bagian klaim **bulan lalu** yang belum cair; **tidak** memuat klaim yang lebih tua dari bulan lalu, dan tidak pernah lebih besar dari klaim dua bulan itu. |
| L2.E6.PENY_UNIT | Penyusutan unit armada baru per kelas (K-28), mulai bulan pembelian; **tidak** termasuk penyusutan armada lama di register; unit kelolaan yang dilepas tidak disusutkan sejak bulan lepas (tidak ada di masukan ini, K-14). |
| L2.E6.UPAH_VARIABEL | Upah harian dan premi operator armada (K-33a), sudah × indeks upah; **tidak** termasuk gaji bulanan, THR, bonus, BPJS; tidak ada biaya shift; sebelum dibagi 85/15. |
| L2.E6.UPAH_ARMADA | Upah operator per kelas (K-33) = biaya SDM LANGSUNG (**termasuk** upah harian dan premi) × 0,85 × porsi kebutuhan operator kelas; **tidak** termasuk 15% yang dipikul kontrak. |
| L2.E6.POOL_GERAK_TOTAL | Bagian mengikuti kegiatan pool pemeliharaan pool + utilitas pool (K-29a); **tidak** termasuk bagian dasar kedua pool itu. |
| L2.E6.OVH_ARMADA | Overhead per kelas (K-32) = alokasi sembilan pool (variabel + tetap terserap) + bagian mengikuti kegiatan; **tidak** termasuk upah operator, servis, penyusutan unit baru, dan beban kapasitas menganggur. |
| L2.E6.IDLE | Beban kapasitas menganggur armada (K-31) = jumlah bagian tetap pool × (1 − faktor serap armada); **tidak** termasuk beban kapasitas menganggur kontrak. |
| L2.E6.HPP | Beban pokok per kelas alat (K-37), perbaikan kerusakan bruto; **tidak** termasuk beban kapasitas menganggur dan tidak dikurangi klaim yang pulih. |
| L2.E6.IF_OVH_TUNAI | Overhead tunai armada (K-38) = pool 4–9 (dasar + mengikuti kegiatan) + servis + perbaikan kerusakan; **tidak** termasuk solar, ban, pelumas, upah, penyusutan, dan uang jalan (nol, dibayar lewat kasbon, K-14). |
| L3.OPS44.TARIF_EFEKTIF | Tarif efektif per kontrak × item (K-111) = tarif dasar + eskalasi solar bulan itu; tanpa PPN; juga dipakai sebagai harga pekerjaan tambah (K-112); **tidak** sama dengan memo harga kontrak per satuan item. |
| L3.OPS44.BIAYA_ARMADA_E7 | Biaya armada yang dibagikan per kontrak (K-142) = jumlah beban pokok ketiga kelas × porsi nilai terpasang bulan itu; **tidak** termasuk beban kapasitas menganggur armada, dan bukan bagian biaya kontrak bulan itu. |
| L3.OPS44.BEBAN_MOBIL | Beban mobilisasi dan demobilisasi per kontrak (K-126) = biaya mobilisasi × nilai terpasang bulan itu ÷ anggaran biaya langsung termasuk VO + demobilisasi di bulan serah terima akhir; **tidak** termasuk tagihan mobilisasi ke pemilik. |
| L2.E7.NILAI_KONTRAK_AWAL | Nilai kontrak awal per kontrak (K-111) = Januari: seluruh volume kontrak × tarif efektif; sesudahnya: nilai bulan lalu + perubahan tarif × volume yang belum dikerjakan di awal bulan (+ tambahan volume kontrak × tarif bulan itu, nol di sini); semua item termasuk mobilisasi; **bukan** seluruh volume × tarif bulan itu; **tidak** termasuk VO sah. |
| L2.E7.NILAI_VO_SAH | Nilai VO sah bulan itu per kontrak (K-112) = volume VO × tarif efektif item bulan itu × porsi sah; **bukan** kumulatif dan tidak memakai harga sebaran anggaran. |
| L2.E7.EV_BULAN | Nilai terpasang bulan itu per kontrak menurut anggaran (K-113), **termasuk** VO (sah maupun tidak) dan bagian alat sewa pihak ketiga; **bukan** pendapatan dan bukan biaya sesungguhnya. |
| L2.E7.PROGRES_KUM | Progres fisik kumulatif per kontrak (K-113) = nilai terpasang kumulatif ÷ anggaran biaya langsung termasuk VO; **tidak** sama dengan persentase penyelesaian. |
| L2.E7.EAC | Estimasi biaya sampai selesai per kontrak (K-114) = biaya kumulatif (**termasuk** biaya armada yang dibagikan) + sisa biaya langsung + sisa overhead; **tidak** termasuk beban pemeliharaan, kapasitas menganggur kedua engine, dan sisa mobilisasi. |
| L2.E7.POC_KUM | Persentase penyelesaian kumulatif per kontrak (K-114) = min(1; biaya kumulatif ÷ EAC). |
| L2.E7.PDPT_POC | Pendapatan bulan itu per kontrak (K-115) = nilai kontrak efektif × persentase penyelesaian − pendapatan kumulatif bulan lalu; **bukan** termin dan bukan volume × tarif. |
| L2.E7.POTONG_UM | Pelunasan uang muka dari termin per kontrak (K-119) = min(saldo lalu + uang muka diterima; termin bruto × porsi uang muka); **tidak** sama dengan uang muka diterima. |
| L2.E7.RETENSI_CAIR | Retensi ditagih per kontrak (K-119), hanya di bulan serah terima akhir = saldo retensi lalu + retensi ditahan bulan itu; tanpa PPN. |
| L2.E7.TAGIH_PIUTANG | Dasar piutang per kontrak (K-119) = termin bruto − pelunasan uang muka − retensi ditahan + retensi ditagih; **tanpa** PPN; **tidak** termasuk uang muka diterima. |
| L2.E7.ASET_KONTRAK | Aset kontrak per kontrak (K-119a) = posisi neto bila positif; **tidak** termasuk piutang retensi dan tidak dikurangi saldo uang muka. |
| L2.E7.LIAB_KONTRAK | Liabilitas kontrak per kontrak (K-119a) = nilai mutlak posisi neto bila negatif; **tidak** termasuk saldo uang muka kontrak. |
| L2.E7.UTIL_PENENTU | Utilisasi tertinggi di antara kedua regu lapangan (K-125); **tidak** memakai utilisasi alat. |
| L2.E7.BIAYA_SUBKON_SEWA | Biaya alat sewa pihak ketiga per kontrak (K-124); **tidak** termasuk biaya armada sendiri. |
| L2.E7.UPAH_PROYEK | Upah langsung per kontrak (K-133) = biaya SDM LANGSUNG (**termasuk** premi operator armada) × 0,15 × porsi jam orang kontrak. |
| L2.E7.OVH_PROYEK | Overhead lapangan per kontrak (K-132) = alokasi pool kontrak (variabel + tetap terserap) + bagian mengikuti kegiatan uji mutu; **tidak** termasuk upah langsung, mobilisasi, dan beban kapasitas menganggur. |
| L2.E7.IDLE | Beban kapasitas menganggur kontrak (K-131), termasuk biaya SDM LANGSUNG bagian kontrak bila jam orang total nol (nol di masukan ini); **tidak** termasuk milik armada dan bukan biaya kontrak. |
| L2.E7.BIAYA_KONTRAK | Biaya kontrak bulan itu per kontrak (K-134) = upah langsung + alat sewa pihak ketiga + overhead lapangan + mobilisasi dan demobilisasi; **tidak** termasuk biaya armada yang dibagikan, beban pemeliharaan, dan beban kapasitas menganggur. |

### O.2 Isi akun TB

Debit positif, kredit negatif. Akun laba rugi mulai dari nol (neraca saldo pembuka hanya berisi akun neraca); saldonya akhir bulan = jumlah arus Januari sampai bulan itu. TB dicatat **menurut sifat**. Tidak ada penjualan internal, jadi tidak ada beda sebelum dan sesudah eliminasi. Biaya armada yang dibagikan ke kontrak (K-142) **tidak** punya akun: ia hanya angka progres. Biaya operasi dicatat di akun sifatnya (SDM, penyusutan, solar, servis, overhead); karena beban kapasitas menganggur adalah bagian dari biaya yang sudah tercatat menurut sifat, akun IDLE mencatatnya sekali lagi, dan IDLE adalah satu-satunya akun reklasifikasi tanpa lawan di paket ini. Hubungan kontrolnya setiap bulan: jumlah akun neraca nol; jumlah akun laba rugi = saldo IDLE − laba bersih kumulatif sejak Januari (K-100).

| Akun | Engine atau lapis | Isi (arus bulanan yang dijumlah) |
|---|---|---|
| PDPT_KONSTRUKSI | kontrak | pendapatan menurut progres ketiga kontrak (K-115); kredit |
| ARM_PDPT_DASAR, ARM_PDPT_TAMBAHAN, ARM_PDPT_LEWAT, POTONGAN, KLAIM | armada | nol (K-13) |
| ARM_PDPT_KLAIM | armada | klaim kerusakan yang pulih (K-27); kredit |
| ARM_BBM, ARM_BAHAN_AWAT | armada | beban solar; beban ban dan pelumas, semua kelas (K-23) |
| ARM_SERVIS, ARM_DARURAT | armada | K-26; perbaikan kerusakan bruto (K-27) |
| ARM_PENY_UNIT | armada | penyusutan unit baru (K-28) |
| OVH_ARM_ASURANSI, OVH_ARM_IZIN, OVH_ARM_BENGKEL, OVH_ARM_TELEMATIKA, OVH_ARM_UTILITAS, OVH_ARM_RT | armada | pool 4 sampai 9 (K-29); pool 6 dan 8 **termasuk** bagian mengikuti kegiatan (K-29a) |
| ARM_UJ, ARM_RUTE, ARM_TANGANI, ARM_SEWA_VENDOR, ARM_INPUT_LAIN, ARM_AMORT_DOCKING | armada | nol (K-14) |
| IDLE | armada + kontrak | beban kapasitas menganggur armada (K-31) + kontrak (K-131, termasuk tenaga langsung tanpa jam orang, nol di sini) |
| HPP_SUBKON_KONTRAK | kontrak | biaya alat sewa pihak ketiga (K-124) |
| K7_HPP_MOBIL_DEMOB | kontrak | mobilisasi dan demobilisasi (K-126) |
| HPP_PEMELIHARAAN | kontrak | beban pemeliharaan (K-119b) |
| OVH_LAP_KANTOR_LAP, OVH_LAP_KESELAMATAN, OVH_LAP_PENGAMANAN, OVH_LAP_UJI_MUTU | kontrak | pool 4, 7, 9, 10 (K-129); pool 10 **termasuk** bagian mengikuti kegiatan |
| OVH_LAP_UTIL_LAP, OVH_LAP_PEML_ALAT, OVH_LAP_ASURANSI_CAR, HPP_BAHAN_KONTRAK, HPP_SEWA_ALAT_KONTRAK, HPP_OVH_TUNDA, HPP_RUGI_KONTRAK, BEBAN_NRV, K20_BEBAN_AMORT_LUAR_HPP | kontrak | nol |
| KAPITALISASI_BIAYA | kontrak | pengurang beban (kredit): upah tidak langsung lapangan dan gaji staf proyek yang dikapitalisasi sebagai pengembangan; nol di ketiga bulan karena porsi kapitalisasinya kosong (K-117) |
| VARIANS, VARIANS_KONTRAK | armada, kontrak | nol pada bulan BP |
| JUAL_KHUSUS | kontrak | beban tender dan jaminan (K-118); armada nol |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | lapis umum | kelima kelompok, sebelum dibagi ke engine (K-51, K-53 sampai K-55) |
| UPAH_HARIAN | lapis umum, dari armada | upah harian dan premi operator (K-33a, K-52); kontrak nol |
| IMBALAN | lapis umum | K-57 |
| PROMOSI, CKPN_BEBAN | lapis umum | K-42; beban kerugian piutang K-90 (kumulatifnya negatif di Januari dan Maret, positif di Februari) |
| KIRIM, KOMISI, LISTING | lapis umum | nol |
| GA_SEWA_KANTOR, GA_UTIL_KANTOR, GA_KOMUNIKASI, GA_ATK, GA_PERJALANAN, GA_PROFESIONAL, GA_IZIN, GA_TI, GA_BANK | lapis umum | beban umum tunai yang diisi (K-45), kedua departemen; lima akun GA lain nol |
| JASA_MANAJEMEN | lapis umum | alokasi biaya bersama entitas lain (K-45) |
| AMORT_PREPAID | lapis umum | K-65 |
| PENY, PENY_ROU | lapis umum | penyusutan register semua tujuan (K-62) **tanpa** unit baru; penyusutan aset hak guna (K-64); sebelum dibagi ke engine |
| BUNGA_BANK, BUNGA_SEWA, PDPT_BUNGA | lapis umum | K-70 dan K-71; K-64; K-100 (kredit) |
| LAIN_LAIN, LABA_JUAL_ASET, PROVISI_BEBAN | lapis umum | K-100 (Februari, kredit); K-63 (Maret, kredit); K-67 (Januari) |
| PAJAK_KINI, PAJAK_TANGGUHAN | lapis umum | K-83, K-85 |
| PPH_FINAL, SELISIH_KURS, DERIVATIF_LR | lapis umum | nol |

Akun neraca = saldo akhir bulan menurut kebijakannya: KAS; PIUTANG dan CKPN (K-90; CKPN kredit); PREPAID (K-65); UM_BELI (uang muka pemasok, K-93); ARM_PERS_OPS (K-23); ARM_PIUTANG_KLAIM (K-27); ARM_ASET_UNIT (nilai buku unit baru, K-28); ASET_KONTRAK, LIAB_KONTRAK (K-119a); PIUTANG_RETENSI, UM_KONTRAK (K-119); PROVISI_PEMELIHARAAN (K-119b); ASET_TETAP, AKUM, ADP (register, K-60 sampai K-63); ROU, LIAB_SEWA (K-64); ASET_PAJAK_TANGGUHAN (K-85); UTANG_USAHA, UTANG_LAIN, AKRUAL, UTANG_GAJI, UTANG_BPJS, UTANG_THR, UTANG_BONUS, LIAB_IMBALAN, PROVISI, UTANG_BANK (kedua fasilitas), MODAL, AKUM_OCI, SALDO_LABA (sudah memuat laba berjalan). Dua pasang akun pajak dicatat **bruto**:
- PPN_MASUK (debit) = jumlah PPN masukan (K-81) Januari sampai bulan itu. UTANG_PPN (kredit) = saldo PPN bertanda (K-82) + PPN_MASUK.
- PPH25 (debit) = jumlah angsuran PPh 25 Januari sampai bulan itu. UTANG_PPH (kredit) = saldo utang PPh bertanda (K-84) + PPH25.

Akun lain di `AKUN-TB.csv` bernilai nol.

### O.3 Pos memo yang tidak memengaruhi laporan

Pos berikut adalah memo, rasio, cek, atau penjumlah ulang. Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo armada:** kapasitas jam operasi per bulan, kebutuhan operator, utilisasi per kelas, unit-hari menganggur, tidak siap, dan libur; beban pokok per jam operasi dan per unit-hari siap (marginnya negatif sebesar beban pokok karena armada tanpa pendapatan); unit lama dilepas; porsi unit kelolaan dilepas dan harga perolehan yang ikut dilepas (nol, K-14); harga perolehan unit pembelian yang masih dimiliki (9,6 M sejak Februari); dasar penyusutan unit pembelian (9,6 M di Februari); bagian variabel beban pokok; semua cek. **Cek hari klaim** bernilai 0 / −1 / −1 hari: di Februari dan Maret 60 hari klaim melebihi 59 hari kalender dua bulan; ini peringatan, bukan salah hitung (K-27).

**Memo kontrak:** nilai RAB, penanda kontrak sudah berlaku (1 untuk ketiga kontrak sejak Januari; tanpa pengaruh karena nilai kontraknya langsung, K-111), margin rencana, harga kontrak per item, buku pesanan dan kontrak baru, porsi kurva kumulatif, termin kumulatif, jam dan utilisasi per regu, kebutuhan tenaga lapangan, tenaga langsung tanpa jam orang kontrak (nol, K-131), biaya per item, laba kotor per kontrak (**tanpa** biaya armada, jadi bukan margin sesungguhnya), bagian variabel beban pokok; semua cek. Buku pesanan awal ditambah kontrak baru dan VO sah dikurangi pendapatan; kenaikan nilai kontrak karena indeks solar tidak menambahnya, sehingga buku pesanan kontrak sewa alat Maret negatif.

**Memo lapis khusus:**
- Ketersediaan alat (PA) = hari siap ÷ hari kalender.
- Sisa mobilisasi belum diamortisasi = saldo lalu + biaya mobilisasi − amortisasi bulan itu. Biaya mobilisasi yang berlaku setiap bulan ditambahkan **tiap bulan**, jadi angkanya membesar dan tidak bermakna sebagai sisa; ia tidak masuk neraca.
- Pendapatan mobilisasi ditagih = volume mobilisasi terpasang × tarif efektif (2,5 M di Januari); bukan pendapatan yang diakui (K-115).
- Volume pekerjaan total = jumlah volume pekerjaan rencana atas **semua** kelas dan jenis, jadi pekerjaan yang sama terhitung lebih dari sekali; semua "per satuan volume" (solar, perawatan, operator, kepemilikan, biaya, margin) memakai pembagi itu.
- Aset kontrak dan piutang retensi, beban sewa alat, beban bahan bakar, beban suku cadang, ban, dan perawatan: penjumlah ulang.
- Cek armada tanpa pendapatan: nol.

**Memo lapis umum:** analisis kontribusi; cek jumlah orang; cek biaya bersama (nol karena 0,85 + 0,15 = 1).

**Pembanding aktual** berikut kosong pada bulan BP; cek yang merujuknya tidak dinilai (cek pembanding lapis khusus tidak dijaga status bulan, jadi nilainya bisa tidak nol di bulan BP; abaikan). Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L2.E6.UNIT_REGISTER, L2.E6.PAKAI_GL, L2.E6.ASET_UNIT_GL, L2.E6.HARI_JALAN_AKTUAL, L2.E7.ASET_KONTRAK_GL, L2.E7.LIAB_KONTRAK_GL, L2.E7.PDPT_GL, L2.E7.PAKAI_GL, L3.OPS44.BCM_SURVEI, L3.OPS44.LITER_FUELMAN, L3.OPS44.MARGIN_TUTUP.
Saldo awal memo: L2.E7.BUKU_PESANAN, L2.E7.TERMIN_KUM, L3.OPS44.MOBIL_SISA. L2.E7.KURVA_S_KUM bukan memo saja: ia dipakai K-111.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota). Lingkup `E6` dan `E7` mengisi dimensi engine itu dan menggantikan daftar di catatan baris DIMENSI lapis khusus.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kanal `c` | L1 | `pemilik tambang swasta`, `pemilik tambang badan usaha` | K-140; nama sama dengan lingkup E7 |
| kelas alat `v` | E6 | `excavator`, `dump truck`, `alat bantu` | K-10 sampai K-37 |
| jenis pekerjaan `c` | E6 | `pengupasan`, `coal getting`, `hauling` | K-12; bukan kanal lapis umum |
| input `m` | E6 | `solar` (kelompok `BBM`), `ban`, `pelumas` (kelompok `PERAWATAN`) | K-21 sampai K-23; nama wajib persis |
| pool `g` | E6 | `sdm tidak langsung`, `staf armada`, `penyusutan armada`, `asuransi armada`, `izin dan uji berkala`, `pemeliharaan pool`, `telematika`, `utilitas pool`, `rumah tangga pool` (**berurutan** seperti tabel K-29) | K-29, K-30 |
| kontrak `r` | E7 | `kontrak pengupasan dan penambangan`, `kontrak hauling`, `kontrak sewa alat` | B.2 |
| item `i` | E7 | `pengupasan overburden`, `coal getting`, `hauling batubara`, `mobilisasi` | K-110, K-128 |
| kelas pemilik `c` | E7 | `pemilik tambang swasta`, `pemilik tambang badan usaha` | K-116 |
| material `m` | E7 | `patok dan perlengkapan survei` (terdaftar, tanpa angka) | K-117 |
| sumber daya `s` | E7 | `regu survei`, `regu pengawas lapangan` | K-125 |
| pool `g` | E7 | `sdm tidak langsung lapangan`, `staf proyek`, `penyusutan lapangan`, `kantor lapangan`, `utilitas lapangan`, `pemeliharaan alat`, `keselamatan kerja`, `asuransi konstruksi`, `pengamanan lokasi`, `survei dan uji mutu` (**berurutan** seperti tabel K-129) | K-129, K-130 |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan`, `SDM dan umum` | K-45 |
| aset `a` | L1 | `armada alat berat`, `bengkel dan workshop`, `peralatan bengkel baru` (belanja Januari, siap Februari), `kendaraan sarana lapangan` (dilepas Maret), keempatnya `PABRIK`; `kendaraan pemasaran` (`JUAL`); `peralatan kantor` (`UMUM`); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `mess dan base camp`, atribut `L1.12.TUJUAN_SEWA=PABRIK`, mulai Februari | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E6.ARMADA, L2.E6.KANAL, L2.E6.BAHAN_OPS, L2.E6.POOL, L2.E7.PROYEK, L2.E7.ITEM, L2.E7.KANAL, L2.E7.BAHAN, L2.E7.SUMBER, L2.E7.POOL (lewat `anggota.csv` lingkup engine); L3.OPS44.KONTRAK, L3.OPS44.ITEM, L3.OPS44.PEMILIK, L3.OPS44.ARMADA, L3.OPS44.JENIS_KERJA, L3.OPS44.BAHAN (catatannya diganti `anggota.csv`); L3.OPS44.ALIRAN hanya uraian teks, tanpa anggota.
Input (daftar anggota lapis umum): L1.1.PERIODE (dari `periode.csv`), L1.9.KELOMPOK, L1.10.TUJUAN, L1.10.DEPT, L1.11.ASET, L1.12.SEWA, L1.12.FASILITAS. L1.16.MAP_GL dan L1.18.ENTITAS tidak punya anggota.

Hal yang berlaku untuk tabel di atas:
- Dimensi `c`, `m`, dan `g` dipakai kedua engine dengan daftar terpisah; huruf yang sama di dua engine berarti hal yang berbeda.
- `coal getting` adalah jenis pekerjaan armada **dan** item kontrak; keduanya berdiri sendiri (K-141).
- Nama yang dirujuk langsung oleh lapis khusus dan wajib persis: `solar`, `ban`, `pelumas`, `mobilisasi`, `penyusutan armada`.
- Kelompok input armada diisi di `isian.csv` (L3.OPS44.KELOMPOK_INPUT) dengan teks persis `BBM` atau `PERAWATAN`; basis upah item (L2.E7.BASIS_UPAH) dengan teks `BULANAN`; kelas pemilik kontrak (L2.E7.PEMILIK) dengan nama kelas persis.
- Bulan ditulis `YYYY-MM`: tanda tangan dan serah terima akhir kontrak (utama `2026-04` dan `2028-04`; hauling `2027-01` dan `2028-07`; sewa alat `2026-10` dan `2027-03`), tanggal perolehan, siap, dan lepas aset, dan mulai sewa.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol atau sesuai aturan kebijakan). Yang benar-benar nol pada masukan ini:
- produktivitas di empat kombinasi yang tidak dikerjakan (excavator hauling; dump truck coal getting; alat bantu coal getting dan hauling), jadi jam operasinya nol (K-12);
- stok lalu + jumlah diterima material kontrak, jadi harga rata-ratanya nol (K-117);
- unit kelolaan bulan lalu (memo nilai buku per unit, dan porsi unit dilepas, K-14) dan pembagi margin armada (memo).

Dijaga dan tidak nol: jam antar servis (K-26); jam operasi per hari siap, jumlah unit-hari siap, jumlah basis tiap pool kedua engine (K-29a, K-31, K-32, K-129a, K-132); stok + pembelian input armada (K-23); jam tersedia regu (K-125); jam orang total kontrak (K-133, K-131); jumlah nilai terpasang ketiga kontrak (K-142); EAC (K-114). Pool kontrak 5, 6, dan 8 bernilai nol tetapi basisnya tidak nol.

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan). Pada masukan ini semuanya tidak nol:
- armada: kapasitas normal (K-31), jumlah kebutuhan operator (K-33), umur unit di bulan ada pembelian (K-28);
- kontrak: jumlah anggaran biaya langsung tiap kontrak (memo harga kontrak per item, K-112), anggaran biaya langsung termasuk VO tiap kontrak (K-113, K-126), kapasitas normal (K-131), dan 1 − markup (memo RAB);
- piutang klaim: hari kalender bulan itu dan bulan lalu (K-27);
- lapis umum: hari kalender, umur aset, dan masa sewa (K-62, K-64).
