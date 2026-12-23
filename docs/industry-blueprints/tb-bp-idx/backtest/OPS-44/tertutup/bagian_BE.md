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

