# CATATAN PENULIS KEBIJAKAN: OPS-46 (engine E7)

Status: usulan. Penulis membaca rumus registry (dan, untuk butir 1.9 sampai 1.11, potongan kode mesin tanpa menjalankannya); penyusun kunci tidak. Mesin hitung tidak dijalankan. Registry, paket, mesin, dan `alat/` tidak diubah.

## 1. Keraguan dalam menafsirkan rumus dan kemungkinan celah registry

1. **PPN atas retensi tampak ganda di piutang.** `L2.E7.IF_DASAR_PPN` = uang muka diterima + termin bruto − pelunasan uang muka (retensi ikut faktur termin, jadi PPN retensi sudah terutang saat termin). `L1.14.PIUTANG` = `IF_DASAR_PIUTANG` × (1 + porsi × tarif PPN), dan `TAGIH_PIUTANG` = termin neto **+ retensi cair**. Jadi saat termin, piutang tidak memuat PPN atas bagian retensi (dianggap tertagih tunai), dan saat retensi cair piutang digross-up PPN lagi walau tidak ada PPN keluaran baru. Neraca tetap seimbang (kas menyerap), tetapi piutang bulan serah terima akhir lebih besar sebesar PPN retensi × hari piutang ÷ hari kalender. Kemungkinan celah registry. Kebijakan ditulis apa adanya (K-19, K-80, K-90: "seluruh dasar piutang, termasuk retensi yang ditagih, dikalikan ...").
2. **Tidak ada yang dibekukan.** `NILAI_KONTRAK_AWAL`, `RAP_TOTAL`, `BIAYA_SATUAN_RAP`, `HARGA_KONTRAK`, `BAC_KUM`, `UM_PCT`, dan `RETENSI_PCT` dibaca bulan berjalan. Mengubah isian anggaran di tengah horizon mengubah nilai kontrak, EAC, dan pendapatan kumulatif. `SKEN_HARGA` mengubah nilai RAB (dan nilai kontrak) proyek yang sudah berjalan. Kebijakan menyuruh isian itu sama di semua bulan (pengantar bagian B, syarat 3).
3. **Pendapatan tidak digerbang bulan kontrak.** `PDPT_POC` hanya bergantung pada biaya kumulatif dan EAC. Proyek yang belum ditandatangani tetapi punya luas area kerja menerima alokasi pool berbasis LUAS (pool 4 dan 9), sehingga punya biaya kontrak dan langsung mengakui pendapatan. Proyek selesai yang masih punya luas juga terus menerima biaya. Ditulis di K-15 dan K-32.
4. **Upah langsung bisa hilang dari laba rugi.** `UPAH_PROYEK` dijaga `JIKA(SAMA(JAM_ORANG_TOTAL, NOL), NOL, ...)`. Bila jam orang total nol, biaya SDM LANGSUNG tidak masuk beban pokok maupun pos lain; laba dan kas (metode tidak langsung) sama-sama terlalu besar dan neraca tetap seimbang. Kebijakan mewajibkan jam orang total tidak nol (K-33, bagian P).
5. **Basis "jam sumber daya" proyek** (`JAM_MESIN_R`) menjumlah jam **semua** sumber daya termasuk perancah dan regu tukang, dan termasuk jam yang disewa. Pool penyusutan alat milik sendiri dan pemeliharaan alat milik sendiri dialokasikan dengan basis itu, dan tarif pool 5 dan 6 dikalikan seluruh jam itu (bukan jam milik sendiri). Ditulis apa adanya (K-25, K-29a).
6. **Porsi subkon hanya mengurangi jam orang.** Pemakaian material dan jam sumber daya tetap atas seluruh volume terpasang (K-20, K-24, K-25). Jadi pekerjaan yang disubkonkan tetap memakai material dan alat sendiri, di samping harga opname subkon.
7. **Subkon dan sewa alat diperlakukan sebagai "pembelian bahan" lapis umum** (`IF_BELI`): masuk utang usaha dengan hari utang bahan dan PPN masukan. Sebaliknya **overhead keterlambatan, mobilisasi dan demobilisasi, dan biaya perbaikan cacat** tidak masuk `IF_BELI` maupun `IF_OVH_TUNAI`: tunai bulan itu, tanpa PPN masukan, utang, atau akrual, padahal lazimnya tagihan pihak ketiga. Ditulis apa adanya (K-26, K-66, K-81, K-92).
8. **EAC**: sisa pekerjaan dinilai pada anggaran × (1 + overrun), bukan pada biaya sesungguhnya per satuan; sisa mobilisasi, beban pemeliharaan, dan kerugian tidak masuk (catatan registry menyebutnya keputusan). `POC_KUM` dibatasi 1, tetapi batas itu hanya bisa mengikat bila sisa biaya negatif (kurva S kumulatif di atas 100% atau overrun di bawah −1); syarat skenario tidak memaksanya. `PROGRES_KUM` tidak dibatasi dan menjadi pembagi nol bila proyek tanpa anggaran (galat merambat ke EAC, pendapatan, dan neraca): bagian P mewajibkan setiap proyek beranggaran.
9. **Atribut teks lewat lapis khusus.** `L2.E7.PEMILIK` dan `L2.E7.BASIS_UPAH` diisi `L3.OPS46.PEMILIK_PROYEK` dan `L3.OPS46.BASIS_UPAH_ITEM`. Dari kode mesin, pencarian atribut anggota memakai id baris pengisi, jadi kunci atribut di `anggota.csv` harus id lapis khusus (pola yang sama jalan di PRD-03: `L3.PRD03.KELOMPOK_BAHAN`). Nilai `PEMILIK_PROYEK` harus nama anggota `c` persis (dibandingkan tanpa beda huruf besar). Bila tidak ketemu, pendapatan, piutang, dan PPN proyek itu nol tanpa galat. Cadangan: tulis di `isian.csv` (id lapis khusus, indeks `r=` atau `i=`, periode `*`).
10. **Bulan kontrak dan bulan serah terima** (`TEKS`, format `YYYY-MM`) ditulis di `isian.csv` lewat id lapis khusus, seperti `L1.11.BULAN_SIAP`. Kosong atau bulan di luar horizon sama-sama berarti "tidak pernah sama dengan bulan berjalan" (dari kode `sama`: periode lawan kosong = salah). Belum diuji jalan.
11. **Saldo awal baris memo kumulatif menentukan Januari.** `VO_SAH_KUM`, `VOL_VO_KUM`, `EV_KUM`, `BIAYA_KUM`, `PDPT_KUM`, `NETO_KONTRAK`, `UM_SALDO`, `RETENSI_SALDO`, `PROVISI_PEML`, `RUGI_KONTRAK_SALDO`, `CAD_USANG_BAHAN` dibaca dari `saldo_awal.csv` (mesin §5 butir 1; tidak ada yang "tersusun" kecuali ekspor IF). `ASET_KONTRAK` dan `LIAB_KONTRAK` pembuka hanya dipakai lewat `AWAL(MK_ASET)` dan `AWAL(MK_LIAB)`; bila tidak selaras dengan `NETO_KONTRAK` pembuka, arus kas Januari salah tanpa membuat neraca timpang. Kebijakan mewajibkan selaras (K-19a, syarat 23). Pendapatan Januari = pendapatan kumulatif Januari − saldo pembuka, jadi saldo pembuka yang tidak konsisten dengan biaya ÷ EAC memunculkan koreksi di Januari (K-15 menyatakannya).
12. **Pos memo lapis khusus yang pasti galat pada data wajar** (pembagi nol, tidak merambat ke laporan): `MARGIN_VO` (proyek tanpa VO bulan itu), `INDEKS_BIAYA_ITEM` (sel tanpa volume), `MARGIN_KOTOR_PROYEK` dan `BOOK_TO_BILL` (pendapatan nol), `BURN_RATE` (butuh saldo awal `L3.OPS46.BUKU_PESANAN_TOTAL`; baris itu MEMO sehingga tidak tersusun dari komponennya), `PRODUKTIVITAS_TENAGA` (hari orang nol). Mandor jangan menganggapnya galat model; `galat.csv` akan memuatnya. Bagian O memberi tahu penyusun.
13. **Huruf lapis khusus tanpa `masuk_ke` dan tanpa rumus** (`HARI_ORANG_UNIT[i]`, `MINGGU_TUNDA[r]`, `BIAYA_PER_MINGGU[r]`, `CACAT_PHO[r]`, `BIAYA_PER_CACAT[r]`): lingkup hurufnya ditentukan aturan mesin §3.1 butir 2 sampai 4. Diperkirakan jatuh ke `E7` (lewat baris yang merujuknya atau DIMENSI L3), tetapi belum diuji jalan. Bila jatuh ke lapis 1, isian tidak terbaca dan jam orang, overhead keterlambatan, dan biaya perbaikan menjadi nol.
14. **Uang muka**: diterima atas nilai kontrak **awal** pada bulan kontrak; dilunasi sebesar termin bruto (atas nilai **efektif**) × porsi uang muka, dibatasi saldo. PPN keluaran atas uang muka terutang saat diterima; karena tidak ada piutangnya, PPN itu dianggap tertagih tunai.
15. **Cadangan material usang** dihitung dari saldo akhir × porsi dan seluruh perubahannya menjadi beban pokok di luar biaya kontrak. `HARGA_RATA` tanpa penjaga: material tanpa stok dan tanpa penerimaan membuat neraca galat (bagian P).
16. **Utilisasi tanpa penjaga**: sumber daya tanpa unit milik sendiri (seluruhnya disewa) membuat `UTILISASI`, `UTIL_PENENTU`, `FAKTOR_SERAP`, dan seluruh alokasi galat. Bagian P mewajibkan keempat sumber daya punya unit sendiri. Kemungkinan celah registry untuk kontraktor yang sepenuhnya menyewa alat.
17. **Beban pemeliharaan** = pendapatan bulan itu × porsi (label lapis khusus menyebut "dibagi nilai kontrak"); ikut negatif saat pendapatan negatif. Provisi tidak berbatas bawah nol.
18. **Lapis umum yang mati di paket ini**: `L1.8.KIRIM` selalu nol karena `IF_VOL_JUAL` nol (K-40). `L1.14.UM_PELANGGAN` disuruh kosong supaya tidak ganda dengan uang muka kontrak (K-93). Komisi lapis umum berdasar pendapatan progres (bisa negatif).
19. Id saldo awal engine disebut di baris "Saldo awal:" (ada di POS-SALDO, bukan di DAFTAR-INPUT/POS-RINCI), mengikuti pola OPS-31 dan OPS-41.

## 2. Kalimat lapis umum yang diubah

Registry-L1 OPS-46 **identik byte demi byte** dengan OPS-41, jadi bagian A dan F–N berangkat dari teks OPS-41 (sudah dicocokkan ke rumus L1: saldo PPN, utang PPh, dan pajak tangguhan bertanda), lalu kalimat khas engine diganti untuk E7 dan antarmuka L2-IF paket ini. Tanda † dipasang otomatis oleh `bangun_kebijakan.py`: setiap K-nn yang isinya berbeda dari kerangka penyiap OPS-46 (penanda dibuang). 32 nomor:
K-01, K-06, K-07, K-08, K-09, K-40, K-41, K-44, K-45, K-50, K-52, K-58, K-62, K-63, K-65, K-66, K-80, K-81, K-82, K-84, K-85, K-90, K-91, K-92, K-93, K-94, K-95, K-96, K-100, K-101, K-102, K-103.

- Bertanda `[SESUAIKAN]` dan diganti: K-01, K-07, K-08, K-40, K-44, K-50, K-52, K-58, K-80, K-81, K-90. K-55 dan K-56 hanya dibuang penandanya (isi berlaku: basis upah per item ada di E7, sehingga istilah "harian dan borongan" tepat).
- Tidak bertanda tetapi diubah:
  - K-06 (varians menjadi biaya langsung belum dibebankan), K-09 (material, tanpa valas);
  - K-41 (dasar komisi = pendapatan progres per kelas pemilik); K-45 (rujukan amortisasi biaya dibayar di muka K-63 dikoreksi ke K-65, seperti di OPS-41);
  - K-62 (tujuan PABRIK = alat dan fasilitas lapangan; unit sumber daya diisi terpisah), K-63 (satu kalimat);
  - K-65 (sisa masa saldo awal, sama dengan OPS-41), K-66 (dasar akrual hanya pool 4–10);
  - K-82, K-84, K-85, K-95, K-96, K-102 (saldo bertanda, sama dengan OPS-41; ditambah isi aset dan liabilitas operasi lain engine);
  - K-91 (pembelian = material + subkon + sewa alat), K-92 (pos tunai tanpa utang), K-93 (uang muka kontrak bukan di sini), K-94 (dikurangi cadangan usang);
  - K-100, K-101, K-103 (engine tidak menambah lain-lain, penyusutan, atau investasi; isi perubahan modal kerja).
- **Beda dari OPS-41**: K-40 (di sini pengiriman mati), K-80 dan K-90 (dasar PPN dan piutang dari termin, bukan pendapatan), K-94 (ada cadangan), K-96 (liabilitas operasi lain engine tidak nol).
- Tidak diubah (24): K-02 sampai K-05, K-42, K-43, K-51, K-53 sampai K-57, K-60, K-61, K-64, K-67, K-68, K-70 sampai K-72, K-83, K-86, K-87, K-104.

## 3. Blok engine: hidup, netral, memo

- **Shift tambahan: tidak ada di E7.** Tidak ada `BULAT_ATAS`, shift cadangan, atau biaya shift. `SHIFT` hanya faktor jam tersedia. K-11a menyatakannya; tidak ada syarat atau mutasi shift (syarat 14 hanya meminta shift lebih dari 1 di satu sumber daya).
- **Tarif pool mengikuti kegiatan: ada**, di tiga pool: listrik, air, dan bahan bakar kerja lapangan dan pemeliharaan alat (per jam sumber daya), pengujian mutu (per rupiah nilai terpasang). K-29a, syarat 17, tiga mutasi.
- Hidup: tender dan jaminan, anggaran per item, RAB dan kontrak (dua mode), VO, kurva S, EAC dan persentase penyelesaian, termin, uang muka, retensi, aset dan liabilitas kontrak, provisi pemeliharaan, kerugian kontrak, delapan material dengan persediaan dan cadangan usang, subkon, empat sumber daya dan sewa alat, upah per basis item, sepuluh pool, overhead keterlambatan, mobilisasi.
- Netral (K-17): penjualan internal, harga USD, biaya engine lain, **kapitalisasi pengembangan dan amortisasinya** (`PORSI_KAPITAL`, `MASA_AMORT_PENGEMBANGAN`), pekerja harian. Ekspor engine yang nol: pendapatan sampingan, unit terjual, laba rugi lain, aset tetap dan pengeluaran aset engine, penyusutan engine, pelepasan, investasi, PPh final, koreksi fiskal, kas dibatasi, bunga dikapitalisasi, beban jual nonkas, dasar PPN masukan tambahan.
- Blok pengembangan dinetralkan karena bukan bagian bisnis konstruksi dan lapis khusus tidak punya pengisinya. Akibatnya jalur `IF_PL_LAIN`, `IF_CAPEX_LAIN`, `IF_PENY_LAIN`, dan `IF_ASET_TETAP_LAIN` engine ini **tidak teruji** di back test ini. Bila mandor mau mengujinya: tambah satu K (kapitalisasi = (SDM tidak langsung + staf) × porsi; pool 1 dan 2 berkurang sebesar itu; amortisasi kohort mulai bulan kapitalisasi; saldo pembuka tidak diamortisasi rumus), dan ubah K-17, K-29, K-100 sampai K-103.
- Cadangan material usang dihidupkan walau lapis khusus tidak punya pengisinya (isian engine langsung). Bila dianggap di luar lingkup, coret K-23 dan syarat 12; mutasi "cadangan material usang tidak mengurangi persediaan" ikut gugur.

## 4. Mutasi

26 mutasi di `tertutup/MUTASI.csv` (format OPS-41: `nama,id,lama,baru`). Semua `lama` ada di rumus dan rumus hasil mutasi terbaca parser `mesin/rumus.py` (`buat_mutasi.py`, `periksa_penulis.py`). Skrip mandor membaca `<KODE>/MUTASI.csv`, jadi berkas ini perlu disalin ke luar `tertutup/` saat uji.

Berbeda dari E6, di E7 pembagian biaya antarproyek ikut menentukan pendapatan (lewat biaya kumulatif ÷ EAC), sehingga mutasi alokasi (basis tertukar, bagian bertarif uji mutu dibagi menurut jam) seharusnya tertangkap di pos laporan juga, bukan hanya di kunci rinci.

**Diperkirakan hanya tertangkap kunci rinci** bila syarat di kurung dilanggar:
- "harga kontrak per item dibagi RAP total termasuk overhead" (pos laporan baru berubah bila ada VO berharga kontrak: syarat 4; `HARGA_KONTRAK` rinci selalu berubah);
- "jam tersedia memakai hari kalender" dan "utilisasi memakai seluruh jam termasuk yang disewa" (pos laporan berubah hanya pada bulan faktor serap di bawah 1: syarat 15; `UTILISASI` rinci selalu berubah bila syarat 14 dipenuhi).

**Bergantung pada syarat skenario** (lolos bila syaratnya dilanggar):
- nilai kontrak langsung (2c); markup (2c: proyek ber-RAB dengan markup tidak nol);
- VO sah dan anggaran termasuk VO (4); kenaikan biaya sisa (5); kerugian penuh (6);
- pelunasan uang muka tidak dibatasi (8); uang muka tidak kena PPN (2b); retensi dari termin setelah uang muka (ada pelunasan uang muka dan retensi di sel yang sama: 2b, 9); retensi bulan serah terima (2d);
- beban pemeliharaan dari termin (10; termin berbeda dari pendapatan);
- target stok bulan berikut (11: pemakaian berbeda antarbulan); penerimaan negatif (11, klausa terakhir); harga rata-rata lawan harga beli (11); cadangan usang (12);
- subkon dan sewa di pembelian (13 atau 14); jam per hari (16: ada item berbasis JAM dengan tarif jam tidak nol; porsi alokasi sendiri tidak berubah karena semua jam orang berskala sama);
- tarif utilitas dikali jam sendiri (14 dan 17: ada porsi sewa); bagian bertarif ikut nilai pool (17: bulan tarif pemeliharaan alat diisi); bagian bertarif uji mutu menurut jam, dan basis tertukar (18: porsi basis antarproyek berbeda).

Mutasi "persentase penyelesaian memakai progres fisik" dan "EAC lupa sisa overhead" tertangkap tanpa syarat khusus.

## 5. Yang belum selesai atau belum diuji

- Tidak ada uji jalan: butir 1.9, 1.10, 1.13 (cara mesin membaca atribut, bulan, dan lingkup huruf lapis khusus) baru dari pembacaan kode.
- Blok pengembangan tidak diuji (butir 3).
- Cabang `POC_KUM` dibatasi 1 dan cabang EAC nol tidak dipaksa syarat skenario.
- Kalimat lama lapis umum (PPN dan PPh lebih bayar sebagai aset) masih ada di kerangka penyiap; di sini diganti seperti OPS-41, tetapi kerangka `alat/siapkan_backtest.py` belum dibetulkan (bukan wewenang penulis).

## 6. Catatan alat (semua di `tertutup/`)

- `KEBIJAKAN-kerangka-asli.md`: salinan kerangka penyiap sebelum diubah.
- `bagian_BE.md`, `bagian_OP.md`: naskah bagian B–E dan O–P.
- `bangun_kebijakan.py`: menyusun `KEBIJAKAN.md` dari teks lapis umum OPS-41 + penggantian khas E7 (tiap penggantian kena tepat sekali) + dua naskah di atas; memasang † otomatis terhadap kerangka; menolak kata sisa paket lain.
- `buat_pos_rinci.py`: menulis `POS-RINCI.csv` dari registry (40 baris RUMUS engine).
- `buat_mutasi.py`: menulis dan memeriksa `MUTASI.csv`.
- `periksa_penulis.py`: id di baris Input ada di DAFTAR-INPUT (227); id saldo awal ada di POS-SALDO (22 saldo engine semuanya disebut); semua 128 input engine dan lapis khusus disebut; tidak ada rujukan K tanpa definisi; POS-RINCI cocok registry; mutasi sah; tidak ada penanda, nama fungsi rumus, atau id antarmuka di dokumen. Pemeriksaan tambahan sekali jalan: setiap pasangan "L3 mengisi L2" cocok dengan kolom `masuk_ke`, dan setiap sel engine berpengisi dilarang diisi langsung (kecuali kartu biaya aktual). Hasil terakhir: semua lulus.

## Revisi 10 (22 Des 2026, kalimat saja)

**Yang berubah.** Pembuka B, K-08, K-11, K-12, K-19a (R-a20); K-17 (R-a09 bagian E7); O (penanda kontrak berlaku, akun `KAPITALISASI_BIAYA`, saldo buku pesanan). Bagian O paket ini tidak punya tabel isi akun TB, jadi akun baru ditulis sebagai satu kalimat. Butir 1.2 di atas ("Tidak ada yang dibekukan") tidak berlaku lagi untuk `NILAI_KONTRAK_AWAL` yang berasal dari anggaran; untuk baris lain yang disebut di sana tetap berlaku.

**Rakitan.** `bangun_kebijakan.py` dulu membaca `OPS-41/KEBIJAKAN.md`. Naskah itu dibekukan ke `tertutup/sumber-umum-OPS-41-beku.md` (keadaan sebelum revisi 10) dan perakit kini hanya membaca `tertutup/` paket ini. Sebelum menyunting, rakitan sama byte demi byte dengan KEBIJAKAN yang ada; naskah lama disimpan sebagai `KEBIJAKAN-sebelum-revisi10.md`. Perakit menerima nama berkas keluaran lain sebagai argumen untuk uji.

**Pemeriksaan.** `periksa_rev10.py`: 9.177 sel lama, 0 hilang, 0 beda; 21 sel baru, sembilan bersatuan rupiah dan semuanya nol; `KONTRAK_BERLAKU` 1 di sebelas sel sesuai K-11. `periksa_penulis.py` lulus. Tidak ada hitung tangan penuh, sesuai arahan mandor.

**Mutasi.** 28 mutasi, semuanya terpasang:
- diganti: "nilai kontrak langsung diabaikan" (rumus lama tidak ada lagi). Artinya tetap sama; aturan kunci dibiarkan;
- baru: "nilai kontrak dari anggaran terkunci satu bulan terlalu cepat" (R-a20) dan "seluruh upah tidak langsung lapangan dikapitalisasi sebagai pengembangan" (R-a09);
- 25 lainnya mengenai baris yang rumusnya tidak berubah dan dulu tertangkap semua di uji mandor. Tidak dihitung ulang.

`bukti_mutasi_rev10.py` menunjukkan, tanpa mesin, bahwa mutasi pengganti dan mutasi kunci mengubah `NILAI_KONTRAK_AWAL` (pos rinci), dan bahwa mutasi kapitalisasi menghapus pool 1. Mutasi yang mematikan kunci sengaja tidak dibuat, karena tidak mengubah angka di masukan ini. Uji dengan mesin belum dijalankan. `MUTASI.csv` di luar `tertutup/` adalah salinan mandor dan belum disegarkan.

**Keraguan baru.**
1. Kontrak berlaku di awal horizon disimpulkan dari saldo pembuka buku pesanan. Kontrak lama yang saldo itu lupa diisi terus dihitung ulang tanpa cek yang mengingatkan. Laten di sini.
2. Kontrak bersaldo pembuka terkunci pada RAB Januari, bukan pada nilai saat ditandatangani. Bila anggaran sudah direvisi sebelum horizon, nilai kontraknya bisa berbeda dari yang tertulis di kontrak; jalan amannya mengisi nilai kontrak langsung.

## Revisi 11 (kalimat saja)

**K-nn yang berubah:** K-31, K-33, K-37 (R-a22); K-14 dan K-32 hanya kalimat. Bagian O: definisi `L2.E7.IDLE` dan hubungan kontrol TB. Bagian P: jumlah basis alokasi keluar dari daftar pembagi yang memberi galat, karena rumusnya memang dijaga (juga sebelum revisi). Butir 1.4 di atas (upah langsung bisa hilang dari laba rugi) sudah diperbaiki registry dan tidak berlaku lagi.

**Rakitan.** Sebelum disunting, hasil `bangun_kebijakan.py` sama byte demi byte dengan KEBIJAKAN.md yang ada. Perakit hanya membaca `tertutup/` paket ini, jadi tidak ada bahan yang perlu dibekukan. Naskah lama: `KEBIJAKAN-sebelum-revisi11.md`.

**Pemeriksaan.** `periksa_rev11.py`: 9.198 sel lama, 0 hilang, 0 beda; 3 sel baru (`SDM_TANPA_JAM`), nol. Beban menganggur per bulan dan akun `IDLE` kumulatif menurut K-31: 6 dari 6. Upah langsung semua proyek = biaya SDM LANGSUNG di ketiga bulan. Jumlah akun neraca nol dan sisa akun laba rugi = `IDLE` di ketiga bulan. Kalimat lawan rumus registry pada angka coba-coba, termasuk jam orang nol: 9 dari 9; mesin tidak dijalankan untuk cabang itu. `periksa_penulis.py` lulus. Tidak ada hitung tangan penuh, sesuai arahan.

**Mutasi:** 28 lama masih terpasang tepat sekali. Ditambah satu: "tenaga langsung masuk beban menganggur walau ada jam orang". Ia menambah `IDLE` dan beban pokok sebesar seluruh biaya SDM LANGSUNG tiap bulan, jadi pasti mengubah angka; belum diuji dengan mesin. Menghapus suku baru dari `IDLE` tidak dijadikan mutasi, karena hasilnya sama di masukan ini.

**Keraguan baru.**
1. Ambangnya tajam. Satu jam orang saja sudah memindahkan seluruh biaya tenaga langsung ke kontrak, sedangkan nol jam memindahkannya seluruhnya ke beban menganggur. Bulan dengan sedikit jam tetap membebani kontrak dengan waktu yang tidak terpakai dan ikut menaikkan persentase penyelesaian.
2. Bila cabang ini hidup, biaya tenaga itu tercatat dua kali di TB (akun gaji dan `IDLE`), seperti isi `IDLE` yang lain, sehingga sisa TB laba rugi membesar. Menunggu keputusan pemilik soal akun lawan.
