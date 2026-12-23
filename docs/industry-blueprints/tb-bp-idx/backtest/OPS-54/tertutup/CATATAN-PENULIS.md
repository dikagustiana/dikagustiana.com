# CATATAN PENULIS KEBIJAKAN: OPS-54 (engine E8)

**Bagian 1 sampai 5 di bawah ditulis SEBELUM revisi registry 10. Yang berlaku sekarang ada di bagian "Revisi 10" di akhir berkas.**

Status: usulan. Penulis membaca rumus registry dan MESIN.md; penyusun kunci tidak. Mesin hitung tidak dijalankan. Registry, paket, mesin, dan `alat/` tidak diubah. Kerangka penyiap OPS-54 sama persis dengan kerangka OPS-41 (selain kode), dan `registry-L1.csv` identik byte per byte dengan milik OPS-41, jadi perlakuan lapis umum yang sudah dicocokkan di OPS-41 (K-82, K-84, K-85, K-95, K-96, K-102, K-65, rujukan K-45) dipakai ulang.

## 1. Keraguan dan kemungkinan celah registry

1. **Dasar PPN keluaran dan piutang = dasar tagihan, bukan pendapatan neto** (`L2.E8.IF_DASAR_PPN[c]` = `IF_DASAR_PIUTANG[c]` = `TAGIHAN[c]`). `TAGIHAN` dikurangi `DIAKUI_DARI_MUKA`, dan `UM_KONTRAK_TERIMA` tidak masuk dasar PPN mana pun. Akibatnya pendapatan yang dilunasi dari uang muka **tidak pernah** kena PPN keluaran. Kemungkinan celah (PPN atas uang muka seharusnya terutang saat diterima). Ditulis apa adanya di K-19, K-80, K-90.
2. **Dasar tagihan boleh negatif** (kenaikan aset kontrak + pengakuan dari uang muka melebihi pendapatan neto): piutang, cadangan kerugian, dan PPN keluaran jenis penugasan itu ikut negatif, tanpa lantai nol. Ditulis di K-19, K-80, K-90.
3. **Utang gaji kelompok LANGSUNG dihitung dua kali.** `L1.9.UTANG_GAJI[k]` (semua kelompok, hari `L1.9.HARI_BAYAR_GAJI`) dan `L2.E8.UTANG_GAJI` (gaji bulanan LANGSUNG + upah harian, hari `L2.E8.HARI_UTANG_GAJI`) dua-duanya masuk `L1.15.MK_LIAB` (yang kedua lewat `IF_LIAB_OPS_LAIN`). Neraca tetap seimbang (kas naik sama besar), jadi uji neraca tidak menangkapnya. Kebijakan K-34 dan K-56 menulis keduanya dijumlahkan; syarat 15 memaksa dua-duanya tidak nol supaya kunci menguji perilaku rumus. Catatan registry `UTANG_GAJI` sendiri bertanda BELUM untuk BPJS.
4. **Saldo pembuka aset pengembangan tidak diamortisasi.** `AMORT_PENGEMBANGAN` memakai kohort garis lurus dari `KAPITAL_PENGEMBANGAN` dalam horizon saja; tidak ada blok "saldo pembuka ÷ sisa umur" seperti perawatan besar di E6. Ditulis apa adanya (K-28, syarat 14). Uji kosong masa amortisasi dibaca di bulan berjalan, jadi kebijakan meminta masa diisi sama di semua bulan.
5. **Pembagi alokasi tanpa penjaga dan basis LUAS/JAM_MESIN.** `ALOKASI[g,p]` membagi dengan jumlah driver walau nilai pool nol. Empat basis terpakai (jam orang, jam alat, unit dikerjakan, luas), jadi `LUAS_JASA` dan jam alat **wajib** berjumlah tidak nol. Ini bertentangan dengan catatan `L2.E8.SUMBER_DAYA` ("kosong bila layanan tidak memakai peralatan berkapasitas"): tanpa alat, pool 3, 4, dan 7 galat. `OVH_GERAK` dijaga, `ALOKASI` tidak.
6. **Dua ukuran serapan yang berbeda penyebut.** `FAKTOR_SERAP` dari `UTIL_PENENTU` = utilisasi total terbesar per peran dengan penyebut `JAM_TERSEDIA` (tanpa lembur); `TERSERAP_PCT` = jumlah jam dibutuhkan ÷ jumlah `JAM_KAPASITAS` (dengan lembur), gabungan semua peran. Jam lembur terencana menambah penyebut sehingga **menaikkan** beban tenaga menganggur, sementara biaya lembur dihitung dari `L1.9.LEMBUR_PCT` yang tidak terkait `JAM_LEMBUR`. Ditulis apa adanya (K-10, K-21, K-33).
7. **Upah harian dari jam hadir, bukan jam dibutuhkan.** `UPAH_VARIABEL` = jumlah `JAM_HARIAN` (pekerja harian × jam × hari hadir) × tarif; tidak bergantung beban kerja. Pekerja harian juga ikut `JAM_TERSEDIA`.
8. **"Penugasan diterima" dipakai sebagai permintaan bruto.** `VOL_JUAL` = `PERMINTAAN` − `TOLAK_UNIT`, jadi `L3.OPS54.PENUGASAN` harus memuat penugasan yang kemudian ditolak. Label bisa dibaca sebaliknya; K-12 menegaskannya.
9. **Porsi revisi lapis khusus dikenakan ke seluruh jam dan ke bahan serta jam alat.** `REVISI_PCT` = jam revisi ÷ (jam penyusunan + review), tetapi di engine `ULANG_PCT` dikalikan ke `JAM_UNIT` penuh (termasuk jam lapangan), ke `PAKAI` bahan, dan ke jam alat. Jam revisi yang dihasilkan lebih besar dari isian jam revisi, dan revisi laporan ikut memakai bahan dan alat. Begitu juga porsi perjalanan dan tunggu dikenakan ke seluruh jam per hari-inspektur. Kemungkinan celah lapis khusus. Ditulis apa adanya (K-20 sampai K-23).
10. **Penagihan ulang biaya perjalanan** lewat ekspor "pendapatan sampingan tunai": masuk pendapatan bersih, PPN keluaran penuh tanpa porsi kena PPN, tanpa piutang, bukan dasar komisi. Biaya dinasnya sendiri masuk overhead tunai engine, sehingga ikut dasar PPN masukan, utang lain-lain, dan akrual, sekaligus menimbulkan aset uang muka dinas (pola yang sama dengan uang jalan di OPS-41).
11. **`IF_DASAR_PPN_MASUKAN` selalu nol menurut identitas** (`IF_CAPEX_LAIN` − `KAPITAL_PENGEMBANGAN`, dan `IF_CAPEX_LAIN` = `KAPITAL_PENGEMBANGAN`). Maksudnya benar (kapitalisasi biaya dalam tanpa PPN), tetapi barisnya tidak bisa pernah tidak nol.
12. **Kapitalisasi pengembangan di arus kas.** Bagian SDM yang dikapitalisasi keluar dari pool 1 dan 2 dan muncul sebagai pengeluaran investasi (`IF_CAPEX_LAIN`); amortisasinya masuk beban pokok langsung lewat `IF_HPP`, tidak ke lini. `IF_SDM_DISERAP` tidak dikurangi kapitalisasi (cek `L1.9.CEK_SDM_BERSAMA` tetap nol).
13. **Volume dikerjakan tanpa tagihan** (`L2.E8.VOL_TAK_TAGIH`) tidak punya pengisi lapis khusus: diisi langsung dalam hari-inspektur, tidak kena skenario volume, tidak terkait penugasan.
14. **Pos memo yang bisa galat:** `HARGA_NETO`, `BIAYA_UNIT`, `UPAH_UNIT`, `MARGIN_PCT`, `MARKUP_TENAGA` (lini tanpa unit ditagih), `UTIL_ALAT` (alat tanpa jam tersedia), `HC_BUTUH_R` (mengalir ke `L1.9.CEK_HC`), `RASIO_BIAYA_SDM`, dan tiga memo lapis khusus per hari-inspektur. Tidak merambat ke laporan; bagian P meminta pembaginya tidak nol.
15. **Anggota dimensi.** Ditulis lingkup `E8` (pola OPS-31 yang sudah jalan). Selektor tetap hanya `g=penyusutan peralatan layanan` (dua memo lapis khusus). Hanya satu bahan `m` di daftar registry; rumus per bahan jadi teruji tanpa penjumlahan antarbahan. Bila mandor ingin menguji itu, tambah satu bahan di `anggota.csv`.
16. **K-02 ditambah satu kalimat** tentang saldo pembuka pos yang dihitung ulang dari hari (aset kontrak, uang muka dinas, utang gaji tenaga jasa): rumusnya tidak merujuk dirinya, jadi saldo pembuka hanya dari `saldo_awal.csv` (MESIN §5 butir 3).
17. Id saldo awal engine disebut di baris "Saldo awal:" (ada di POS-SALDO), mengikuti pola OPS-41.
18. `uji_mutasi_kunci.py` membaca `<KODE>/MUTASI.csv`; berkas ini ditulis di `tertutup/MUTASI.csv` sesuai penugasan, jadi mandor perlu menyalinnya saat uji mutasi.

## 2. Kalimat lapis umum yang diubah

Bertanda † di KEBIJAKAN.md (31 nomor): K-01, K-02, K-07, K-08, K-09, K-40, K-41, K-44, K-50, K-52, K-56, K-58, K-62, K-65, K-66, K-80, K-81, K-82, K-84, K-85, K-90, K-91, K-92, K-93, K-94, K-95, K-96, K-100, K-101, K-102, K-103.

- Bertanda `[SESUAIKAN]` (diganti): K-01, K-07 (dua butir), K-08, K-40, K-44, K-50, K-52 (baris Input lama menyebut id yang tidak ada di E8: `BASIS_UPAH`, `TARIF_BORONG`), K-56, K-58, K-80, K-81, K-90. K-55 hanya dihapus penandanya.
- Tidak bertanda tetapi diubah:
  - kepala dokumen; K-06 "varians produksi" menjadi "varians biaya layanan" (tanpa †);
  - K-02 (butir 1.16); K-07 butir "Diindeks inflasi"; K-09 (tidak ada valas);
  - K-41 (dasar komisi = pendapatan neto, bukan dasar tagihan, tanpa penagihan ulang dinas);
  - K-45 rujukan amortisasi biaya dibayar di muka K-63 dikoreksi menjadi K-65 (tanpa †, sama dengan OPS-41);
  - K-62 (tujuan PABRIK, tanpa persediaan; unit alat K-11 tidak dari register);
  - K-65 (sisa masa saldo awal, id `L1.12.SISA_MASA_AWAL` ditambahkan);
  - K-66 (overhead tunai engine dirinci);
  - K-82, K-84, K-85, K-95, K-96, K-102 (saldo PPN dan utang PPh bertanda di liabilitas modal kerja; pajak tangguhan bertanda di jumlah aset; sama dengan OPS-41);
  - K-91, K-92 (kapitalisasi tanpa utang), K-93 (uang muka pelanggan lapis umum dikosongkan), K-94;
  - K-100 (engine tidak menyumbang lain-lain), K-101 (amortisasi pengembangan), K-103 (kapitalisasi di investasi).
- **Yang berbeda dari OPS-41 karena engine:** K-80 dan K-90 memakai dasar tagihan; K-80 menambah pendapatan sampingan kena PPN penuh; K-81 tanpa pengeluaran aset engine; K-95 dan K-96 memuat aset dan liabilitas operasi lain engine yang tidak nol; K-56 berdampingan dengan K-34.
- Tidak diubah: K-03 sampai K-05, K-42, K-43, K-45 (selain rujukan), K-51, K-53 sampai K-55, K-57, K-60, K-61, K-63, K-64, K-67 sampai K-72, K-83, K-86, K-87, K-104.

## 3. Blok engine: hidup, netral, memo

- **Shift tambahan: tidak ada di E8** (tidak ada pembulatan ke atas, shift cadangan, atau biaya shift). K-11a menyatakannya; syarat 8 kosong; tidak ada mutasi shift.
- **Tarif pool mengikuti kegiatan: ada**, pada tiga pool: pemeliharaan dan kalibrasi peralatan (per jam alat), kendaraan operasional (per jam orang), utilitas operasi (per jam alat, kena skenario energi). K-29a; syarat 9; empat mutasi.
- Hidup: tenaga per peran dan jam tersedia, pekerja harian, lembur terencana, volume dari penugasan, penolakan, volume tanpa tagihan, tarif dan tunggu tertagih, diskon dan potongan keterlambatan, penagihan ulang dinas, aset kontrak, uang muka kontrak, satu bahan dengan persediaan, dinas dan uang muka dinas, subkontraktor, biaya langsung lain, sepuluh pool, faktor serap, tenaga menganggur, utang gaji engine, kapitalisasi pengembangan.
- Netral (K-17): penjualan internal, harga USD. Ekspor engine yang nol: laba rugi lain, beban keuangan, pelepasan aset engine, investasi, PPh final, koreksi fiskal, kas dibatasi, bunga dikapitalisasi, beban jual nonkas, dasar PPN masukan engine.
- **Dihidupkan walau lapis khusus tidak punya pengisinya** (isian engine langsung): kapitalisasi pengembangan (K-28), subkontraktor dan biaya langsung lain (K-27), uang muka kontrak dan aset kontrak (K-19), beban penjualan khusus (K-18). Bila mandor menganggap kapitalisasi pengembangan bukan bagian jasa inspeksi, syarat 14 dicoret dan tiga mutasi pengembangan ikut gugur (pool upah tidak langsung, dasar PPN masukan, amortisasi di beban pokok).
- Peralatan uji (K-11): jam alat tersedia hanya memo; yang memengaruhi laporan hanya jam alat dibutuhkan sebagai basis alokasi dan basis tarif pool.

## 4. Mutasi

25 mutasi di `tertutup/MUTASI.csv` (format OPS-41). Semua `lama` ada di rumus dan rumus hasil mutasi terbaca parser `mesin/rumus.py` (`periksa_penulis.py`).

**Hanya tertangkap kunci rinci** (jumlah beban pokok tidak berubah: overhead per lini + menganggur selalu = nilai pool, dan upah per lini + tenaga menganggur selalu = biaya SDM langsung):
- "jam tersedia memakai hari kalender bukan hari kerja" (JAM_TERSEDIA, UTIL_PENENTU, TERSERAP_PCT, FAKTOR_SERAP, IDLE, BENCH, per lini);
- "utilisasi peran memakai jam kapasitas termasuk lembur" (UTIL_PENENTU, FAKTOR_SERAP, IDLE, OVH_PRODUK);
- "faktor serap memakai utilisasi tertagih bukan utilisasi total" (sama);
- "porsi kapasitas terserap memakai jam tersedia tanpa lembur" (TERSERAP_PCT, BENCH, UPAH_PRODUK);
- "bagian bertarif pemeliharaan alat dibagi ke lini menurut jam orang" (OVH_GERAK, OVH_PRODUK, HPP per lini).

**Bergantung pada syarat skenario** (lolos bila syaratnya dilanggar):
- tiga mutasi utilisasi dan serapan: syarat 2 (lembur di peran penentu, hari libur dan hari tidak hadir tidak nol) dan syarat 11 (faktor serap dan porsi terserap di bawah 1);
- pengakuan uang muka tidak dibatasi, dan dasar tagihan tanpa pengurang uang muka: syarat 6; dasar tagihan memakai saldo aset kontrak: syarat 5;
- potongan sebelum diskon: syarat 4; tunggu tertagih: syarat 4; penolakan: syarat 3;
- jam penyusunan tidak dibagi hari per penugasan: syarat 3 (hari per penugasan bukan 1); porsi revisi: syarat 7 (jam review tidak nol);
- unit tanpa tagihan, dan dinas dari unit ditagih: syarat 3 dan 13;
- jam alat lupa revisi: syarat 7 (revisi di lini beralat) dan syarat 9 (tarif per jam alat);
- harga rata-rata lawan harga beli: syarat 12;
- tiga mutasi pengembangan: syarat 14; utang gaji tanpa upah harian: syarat 2 dan 15;
- tarif kendaraan dikali jam alat, bagian bertarif ke lini, dan bagian bertarif ikut nilai pool: syarat 9 dan 10.

Mutasi "kapitalisasi pengembangan masuk dasar PPN masukan" tertangkap di PPN masukan, saldo PPN, liabilitas modal kerja, dan kas.

## 5. Catatan alat

- `tertutup/KEBIJAKAN-kerangka-asli.md`: salinan kerangka penyiap sebelum diubah.
- `tertutup/bangun_kebijakan.py`: menyusun KEBIJAKAN.md dari kerangka + `bagian_BE.md` + `bagian_OP.md`; tiap penggantian diperiksa kena tepat sekali.
- `tertutup/periksa_penulis.py`: id di baris Input ada di DAFTAR-INPUT; id saldo awal ada di POS-SALDO; semua 94 input engine dan lapis khusus disebut; tidak ada rujukan K tanpa definisi (85 K); POS-RINCI 40 baris cocok registry (tipe RUMUS, dimensi, satuan, label); mutasi terpasang dan terbaca parser; tidak ada penanda atau nama fungsi rumus di dokumen. Hasil terakhir: semua lulus.
- Belum diuji jalan (mesin tidak boleh dijalankan penulis): apakah semua 25 mutasi tertangkap, dan apakah anggota lingkup `E8` terbaca seperti di OPS-31.

## Revisi 10

**K-nn yang berubah:** K-02, K-15, K-19 (butir 6 baru), K-28, K-34 (dihapus), K-56, K-80, K-96, K-103; bagian O (definisi enam pos rinci dan isi akun TB, keduanya baru) dan bagian P (pembagi yang dijaga; syarat 3, 6, 14, 15). Diubah di `bagian_BE.md`, `bagian_OP.md`, dan `bangun_kebijakan.py`, lalu KEBIJAKAN.md dirakit ulang. Sebelum diubah, skrip itu mereproduksi KEBIJAKAN.md lama sama persis.

**Keraguan bagian 1 yang sudah diputuskan revisi ini:** nomor 1 (PPN atas uang muka kontrak) dan 3 (utang gaji dua kali) selesai. Nomor 4 (saldo pembuka aset pengembangan) kini punya isian, tetapi kosong. Nomor 10 (penagihan ulang) selesai hanya untuk pekerjaan tanpa tagihan.

**Pemeriksaan** (`hitung_tangan.py`, baru, lawan `/tmp/s7/f/OPS-54`; mesin tidak saya jalankan):
- POS-LAPORAN 123 dari 123 sel; POS-RINCI 40 pos, 342 dari 342 sel; TB 103 akun, 309 dari 309 sel (7 akun bernilai nol tidak punya baris di hitung tangan); semua baris yang dihitung 1.635 sel, 0 beda.
- Dibanding keluaran sebelum revisi, 62 sel laporan dan sembilan akun TB berubah; semuanya termasuk dalam pemeriksaan itu.
- Di keluaran mesin, jumlah akun laba rugi TB + laba kumulatif − `IDLE` − `K8_BENCH` = 0 di ketiga bulan.
- Batas bukti: skrip ditulis pihak yang membaca rumus. Lapis umum dan bagian engine yang sama disalin dari skrip OPS-50; K-12 sampai K-27 ditulis baru. Kecocokannya membuktikan pemahaman atas rumus, bukan bahwa kalimatnya cukup jelas bagi pembaca lain.

**Pos rinci:** `L2.E8.UTANG_GAJI` diganti `L2.E8.IF_DASAR_PPN` (per jenis penugasan).

**Mutasi:** 29 baris; `bukti_mutasi.py` (baru): 29 mengubah pos kunci di hitung tangan. Uji mesin oleh mandor. `../MUTASI.csv` adalah salinan mandor dan masih versi lama; perlu disalin ulang dari sini.
- Dihapus: "utang gaji tenaga jasa tanpa upah harian".
- Potongan diganti: "kapitalisasi pengembangan tidak mengurangi pool upah tidak langsung" (` - L2.E8.KAPITAL_SDM_TL`).
- Baru: dasar PPN tanpa uang muka (`IF_DASAR_PPN`), penagihan ulang memuat pekerjaan tanpa tagihan (`PDPT_TAGIH_DINAS`), liabilitas operasi engine tanpa liabilitas kontrak (`IF_LIAB_OPS_LAIN`), gaji staf dikapitalisasi seluruhnya (`KAPITAL_STAF`), saldo pembuka diamortisasi memakai masa amortisasi (`PENGEMBANGAN_AWAL_LEPAS`).
- Akun `K8_HPP` diuji lewat mutasi lama "biaya bahan dinilai harga beli".
- Koreksi bagian 4: empat mutasi yang di sana disebut "hanya tertangkap kunci rinci" (jam tersedia, utilisasi peran, faktor serap, porsi kapasitas terserap) juga mengubah akun TB `IDLE` atau `K8_BENCH`. Yang benar-benar hanya tertangkap kunci rinci tinggal "bagian bertarif pemeliharaan alat dibagi ke lini menurut jam orang".

**Cabang tak teruji tambahan:** sisa masa saldo pembuka pengembangan terisi (cicilan dan berhentinya); unit dikerjakan nol di penagihan ulang.

**Keraguan sesudah revisi:**
1. Saldo pembuka aset pengembangan 180 juta tetap tidak diamortisasi selama `SISA_MASA_PENGEMBANGAN` kosong, tanpa cek yang memperingatkan. Isian serupa di biaya dibayar di muka (`L1.12.SISA_MASA_AWAL`) bila kosong jatuh ke masa manfaat; dua arti "kosong" untuk isian yang mirip mudah keliru. Bila sisa masanya 36 bulan, beban kurang 5 juta per bulan.
2. Akun `IDLE` dan `K8_BENCH` masih tercatat ganda di TB menurut sifat (tidak punya akun lawan seperti `KAPITALISASI_BIAYA`), jadi jumlah akun laba rugi TB belum sama dengan laba laporan.
3. Uang muka diakui sebesar yang lebih kecil antara saldo tersedia dan pendapatan bulan itu, tanpa jadwal kontrak. PPN tidak lagi bergantung pada waktu pengakuan, tetapi piutang masih.
4. Bukan akibat revisi 10: sebagian pembagi yang di bagian P ditulis "bila nol, mesin memberi galat" kini dijaga di registry (utilisasi, jam per hari-inspektur, porsi revisi, harga rata-rata, alokasi pool). Bila basis suatu pool nol, isi pool masuk beban kapasitas menganggur. K-32 dan bagian P tidak saya ubah karena di luar lingkup dan tidak memengaruhi masukan ini. Yang masih tanpa penjaga: utilisasi kapasitas normal dan jumlah jam orang di pembagian upah. Keraguan 5 dan 14 di bagian 1 ikut usang sebagian.
