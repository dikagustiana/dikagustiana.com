# CATATAN PAKET PRD-57 (engine E3, data REKAAN)

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya hanya dua: workbook Excel lawan mesin hitung, dan uji ubah asumsi. Semua angka di sini usulan rekaan, bukan angka yang disetujui.

## Cerita bisnis rekaan
Kontraktor hulu minyak dan gas, operator satu blok dengan hak partisipasi 60%. Sisa 40% dipikul mitra.
- **Lapangan (seluruh peserta):**
  - minyak 3.000 bbl/hari, turun 1,5% per bulan;
  - gas 25.000 mmbtu/hari, turun 1% per bulan;
  - sumur sisipan menambah 150 dan 400 bbl/hari di Februari dan Maret; workover gas menambah 1.500 mmbtu/hari di Maret.
- **Bagi hasil:** 70% wilayah kerja memakai bagi hasil biaya pulih (tahap pertama 10%, biaya pulih Rp 30–34 M per bulan berbatas 90%, bagian ekuitas kontraktor 30%). 30% memakai gross split (bagian dasar 43% minyak dan 48% gas, ditambah komponen 5% dan 7%). Hak kontraktor 48–53% dari produksi bagian entitas.
- **Jalur penjualan:** minyak ke pembeli minyak mentah. Gas 70% ke pembeli pipa (DCQ 6.000 mmbtu/hari, ambil-atau-bayar 90%) dan 30% ke kargo LNG (premi 8%).
- **Pasar domestik:** kewajiban 25% dengan harga domestik USD 60 (minyak) dan USD 6 (gas), dicatat sebagai pengurang pendapatan Rp 1,7 / 2,1 / 2,2 M.
- **Royalti dan pungutan:** 4–5% hanya atas porsi gross split.
- **Kondensat tidak dimodelkan** (sejak Des 2026; dulu diisi sebagai produk ikutan pengganjal, lihat bagian "Pengganjal dicabut").
- **Januari:** stok minyak tangki pembuka 28.000 bbl, jadi produksi engine rendah. Utilisasi tahap penentu 59% < normal 85%, sehingga **kapasitas menganggur Rp 0,97 M**. Kargo LNG overlifting 25% dan minyak underlifting 8%.
- **Februari:** perawatan besar fasilitas (henti 12%, perawatan Rp 4 M, 40% dikapitalisasi). Satu sumur eksplorasi kering dihapus Rp 10 M. Gas pipa kurang serah 15%, sehingga tagihan ambil-atau-bayar Rp 2,3 M masuk uang muka pembeli.
- **Maret:** sumur sisipan selesai (pindah ke aset dideplesi Rp 40 M), aset eksplorasi Rp 12 M dipindah, dan cadangan direvisi naik. Dividen Rp 40 M dibayar. Kas turun ke minimum Rp 20 M, sehingga rekening koran terpakai Rp 11,5 M.
- **Angka per bulan:**
  - pendapatan Rp 53,9 / 53,1 / 58,4 M;
  - laba kotor 42 / 28 / 45% (deplesi Rp 13,3 / 22,1 / 14,8 M termasuk sumur kering);
  - laba bersih Rp 12,0 / 7,4 / 14,1 M (tarif pajak rekaan 40%);
  - kas akhir Rp 45,8 / 40,7 / 20,0 M; kas dibatasi dana pemulihan sekitar Rp 64 M.
  - (Sebelum pengganjal dicabut: pendapatan 56,1 / 54,1 / 60,2; laba bersih 13,0 / 8,0 / 15,1; kas 48,4 / 44,0 / 20,0.)

**Lapis umum** disalin dari masukan PRD-01. Anggota aset dan sewa dinamai ulang, besaran disesuaikan ke skala hulu, dan baris berkanal ditulis ulang. Karena minyak dan gas bukan objek PPN, porsi kena PPN 0 dan porsi PPN masukan 0: PPN masukan diganti lewat kontrak, di luar model. Lapangan bekerja setiap hari, jadi hari libur 0. Saldo laba pembuka menjadi penyeimbang neraca pembuka.

**Pembangkit:** `skenario_prd57/tulis_masukan.py`, yang juga memeriksa:
- tb_awal berjumlah nol dan selaras saldo_awal;
- dimensi benar, dan anggota lapis 3 sama dengan registry;
- tidak ada sel engine yang terisi padahal punya pengisi di lapis 3.

**Lintasan kedua:** uang muka pembeli gas pipa (`L1.14.UM_PELANGGAN`) dan kas dibatasi (`L1.12.KAS_DIBATASI_LAIN`) adalah isian buku. Pada skenario dasar keduanya diisi sama dengan hasil mesin (`SALDO_TOP` dan `KEBUTUHAN_DANA`), sehingga CEK_TOP_UM dan CEK_DANA bernilai nol (lihat celah 5).

## Input lapis khusus
- **Dihidupkan: 72 dari 73 ASUMSI.** 20 di antaranya diisi per bulan, misalnya TAMBAH_LAJU, HARGA_REF_USD (minyak), DEV_LIFT, BIAYA_PULIH_RP, HENTI_FAS, PERAWATAN_TOTAL, eksplorasi dan pengeboran, PINDAH_EE dan PINDAH_AID, serta REALISASI_BONGKAR.
- **NILAI_PULIH sengaja kosong** (tidak ada indikasi penurunan nilai). Barisnya tetap tampil di workbook sebagai sel kosong yang diuji ISBLANK, sama dengan KOSONG() di mesin. Penurunan nilai diuji di kasus ubah 5.
- **Sebagian baris hanya bermakna untuk sebagian anggota:**
  - ESK_HARGA hanya gas;
  - DIO_STOK hanya minyak;
  - PREMI_KANAL hanya minyak–pembeli minyak mentah dan gas–LNG. Gas pipa tepat harga kontrak.
- **Tidak dihidupkan: 13 AKTUAL,** karena semua bulan berstatus BP.
- **Diisi di sel engine karena tidak punya baris lapis 3:**
  - REND_PCT (gas 96% di fasilitas, karena susut gas bakar dan suar);
  - JAM_ORANG_UNIT, ORANG_PER_LINI, BASIS_UPAH (BULANAN), HARI_WIP, LUAS_PRODUK, DIO_BAHAN;
  - (kondensat KOEF_IKUTAN, HARGA_IKUTAN, BIAYA_IKUTAN_PCT, DIO_IKUTAN: dicabut Des 2026);
  - pool AIR dan PEML_BANG dasar, POOL_VAR_PCT, dan **tiga tarif pool per jam fasilitas** (listrik, air, pemeliharaan).
- SHIFT_CADANGAN tidak diisi: fasilitas sudah 3 shift (24 jam).

## Hasil mesin dan galat memo
- **Galat: 0.** CEK_NERACA bernilai 0 di setiap bulan. Peringatan hanya 4, semuanya BERIKUT di bulan terakhir.
- Semua CEK yang dinilai YA bernilai 0. Sisa presisi di CEK_MUTASI_IKUTAN sekitar 1e-18.
- CEK lapis khusus yang membandingkan model dengan isian buku (CEK_TOP_UM, CEK_DANA, CEK_ASET_KOMPONEN) juga bernilai 0.
- CEK yang merujuk AKTUAL tidak nol di bulan BP dan memang tidak dinilai:
  - lapis 3: CEK_CAD_2P, CEK_CADANGAN, CEK_PRODUKSI_RESMI, CEK_LIFTING_BL, CEK_POSISI_LIFT, CEK_GAS_BAST, CEK_PDPT_GL, CEK_PDPT_PROGRES, CEK_DEPLESI, CEK_ASET_BUKU, CEK_PROVISI, CEK_ECL_MITRA, CEK_SALDO_MITRA;
  - engine: CEK_MASSA, CEK_SUSUT_UKUR, CEK_MASSA_RANTAI, CEK_PAKAI_GL;
  - lapis 1: L1.11.CEK_PENY.
- **Galat memo dikenal:** FIND_BOE membagi dengan revisi cadangan. Run awal dengan revisi Januari dan Februari nol menghasilkan galat bagi nol (celah dikenal: pembagi tanpa penjaga di pos memo; Excel menulis 0). Skenario akhir memakai revisi kecil bulanan.

## Bukti workbook (`model/susunan_prd57.py`, `uji_prd57.sh`, `uji_ubah_prd57.py`)
- (Sebelum pengganjal dicabut.) LibreOffice menghitung ulang 2.458 rumus dengan 0 galat.
- Excel lawan mesin: **2.151 dari 2.151 sel cocok**.
- Di workbook, cek neraca bernilai 0 (pembuka dan tiap bulan), dan jumlah cek 0. Termasuk empat cek rekonsiliasi:
  - pendapatan;
  - aset operasi lain;
  - liabilitas operasi lain (gabungan kontrak, provisi, dan royalti);
  - beban pokok dan aset kelolaan engine lawan ekspor engine.
- Uji ubah asumsi: **9 dari 9 kasus cocok penuh**. Delapan kasus menyentuh input lapis khusus: harga dan DMO, bagi hasil (biaya pulih kena batas), lifting dan ambil-atau-bayar, lapangan, penurunan nilai dan sumur kering, pembongkaran, fasilitas dan biaya angkat, serta mitra dan royalti.
- Regresi `uji_prd01.sh`: 2.091 dari 2.091 sel lawan mesin, dan 87 dari 87 lawan kunci.
- **Berkas bersama: tidak ada yang diubah.** Paket memakai `E3.KONTRAK` (penyesuaian hak lifting) dan `E3.ASET_LAIN` (dari agen paket lain) bersamaan. Di `susunan_prd57.py`:
  - satu cek liabilitas operasi lain menggantikan REKON_LIAB_LAIN, karena dua blok itu masing-masing hanya nol bila blok lain kosong;
  - IDX_TURUN dan IDX_HARGA ditulis ulang tanpa `INDEKS_KUMULATIF`, karena fungsi itu belum dikenal `bangun_excel.py`. Polanya sama dengan L1.1.IDX_INFL;
  - kas dibatasi mendapat baris neraca dan arus kas investasi sendiri. `lengkapi` hanya menambahkannya ke jumlah aset tanpa baris.

## Celah registry yang ditemui (registry dan mesin tidak diubah); 5 baru
1. **Dimensi ikutan E3 tanpa anggota.** Bila paket tidak mengisi anggota `b`, mesin memakai teks catatan registry L2.E3.IKUTAN sebagai anggota ("Diisi lapis khusus", "dinilai pada nilai realisasi neto").
   - Bukti: run pertama menghasilkan galat bagi nol di HARGA_RATA_IKUTAN, dan CEK_NERACA ikut GALAT di ketiga bulan.
   - Di sini kondensat diisi sebagai produk ikutan. Paket E3 tanpa produk ikutan butuh penanda "tanpa anggota".
2. **CEK_KAP_UNIT menjumlah satuan alami berbeda.** Input tahap menjumlah bbl dan mmbtu, sedangkan KAP_JAM_FAS hanya satu angka. Akibatnya KAP_JAM_FAS diisi 450 "satuan gabungan per jam" supaya cek bermakna. Utilisasi tetap memakai jam fasilitas.
3. **KLAIM_DMO berdimensi (p,c), tetapi rumusnya hanya bergantung pada p.** Pengurang DMO ikut dikenakan ke kargo LNG ekspor. Perlu penanda jalur domestik.
4. **Volume engine adalah lifting hak, bukan produksi.** VOL_PROD engine = lifting hak + perubahan stok tangki, bukan produksi bagian entitas. Akibatnya:
   - biaya angkat, energi, jam fasilitas, dan utilisasi mengikuti hak (sekitar separuh produksi entitas);
   - BIAYA_SENDIRI, dasar tagihan mitra, juga hanya sebesar itu;
   - LIFTING_BOE membagi biaya ini dengan produksi boe penuh.
5. **Ambil-atau-bayar tidak mengalir ke buku.** TAGIHAN_TOP dan SALDO_TOP hanya memo, sedangkan liabilitasnya (L1.14.UM_PELANGGAN) dan kas dibatasi (L1.12.KAS_DIBATASI_LAIN) adalah isian lapis umum. Di skenario dasar keduanya diselaraskan dari hasil mesin. Bila asumsi gas atau provisi diubah, CEK_TOP_UM dan CEK_DANA tidak lagi nol sampai isian buku ikut diubah.
- **Dirujuk saja (dikenal):**
  - pembagi tanpa penjaga di pos memo (FIND_BOE; juga TARIF_DEPLESI dan ARO_BOE bila cadangan kosong);
  - cek pembanding aktual tidak dijaga status bulan;
  - Excel menulis 0 saat mesin galat bagi nol.
- **Bukan registry (alat):** `bangun_excel.py` belum mengenal `INDEKS_KUMULATIF`, dan `lengkapi` tidak menyusun baris kas dibatasi lapis umum. Keduanya ditangani di susunan paket.

## Belum selesai
- Tidak ada kunci hitung tangan dan tidak ada KEBIJAKAN.md lengkap. Kerangka KEBIJAKAN memang tidak dikerjakan.
- Skenario 12 bulan, serta lembar Ringkasan, Sensitivitas, dan Register Node, belum ada.
- Celah 1–5 menunggu keputusan pemilik. Celah 1 menyentuh mesin atau registry E3 untuk semua paket E3 tanpa produk ikutan.
- Pos FSLI lapis 3 untuk laporan (FSLI_1–15, 20–22) tidak ditampilkan sebagai baris sendiri. Laporan memakai baris rangka engine. Hanya FSLI_17–19 (operasi bersama) yang tampil di sheet Aset Migas.
- Asumsi rekaan yang perlu dipastikan pemilik: tarif pajak 40%, dan PPN di luar model (porsi 0).

## Pengganjal dicabut (Des 2026)
Dasar: `kerja/PENJAGA-PEMBAGI.md` bagian 4 (butir 17) dan `kerja/RUTE-PRODUK.md` bagian 5 (butir 24). Registry, paket, mesin, `alat/`, dan berkas bersama `model/` tidak diubah. Yang diubah: `skenario_prd57/tulis_masukan.py` (kondensat dicabut), `model/susunan_prd57.py` (satu kalimat catatan workbook), lalu masukan dan keluaran dibangkitkan ulang. Pembanding: mesin atas masukan lama di `/tmp/p57_lama/out` (masukan lama di `/tmp/p57_lama/masukan`).
- **Dicabut (1): kondensat sebagai produk ikutan** (penjaga butir 17; celah 1 di atas). Dulu diisi hanya karena `L2.E3.HARGA_RATA_IKUTAN` membagi nol bila dimensi `b` tanpa anggota. Kini pembagi itu dijaga (BP-SKEMA §13). Yang dicabut: anggota `b=kondensat`, isian engine KOEF_IKUTAN (0,006 bbl per mmbtu gas masuk fasilitas), HARGA_IKUTAN (Rp 1,05 / 1,09 / 1,08 jt per bbl), BIAYA_IKUTAN_PCT 5%, DIO_IKUTAN 10 hari, saldo awal stok kondensat 900 bbl (Rp 855 jt) dan akun TB pembuka PERS_IKUTAN. Saldo laba pembuka (penyeimbang) turun Rp 855 jt menjadi Rp 1.153.050.000.000.
- **Penanda rute TIDAK_LEWAT: tidak diisi.** Minyak dan gas melewati kedua tahap (angkat dan fasilitas). RUTE-PRODUK tidak mencatat sel calon arus semu untuk PRD-57.
- **Dibiarkan (1): KAP_JAM_FAS 450 "satuan gabungan per jam"** (rute butir 24; celah 2 di atas). BELUM bisa dicabut: soal satuan campur (bbl + mmbtu dijumlah di CEK_KAP_UNIT), bukan rute.
- **Dibiarkan, di luar daftar: revisi cadangan kecil Januari dan Februari** (catatan "galat memo" di atas). Dulu dipakai supaya memo FIND_BOE tidak bagi nol; FIND_BOE kini dijaga (kelas a, `kerja/PENJAGA-PEMBAGI.csv`). Tidak ada di kedua daftar dan juga mengubah cadangan, jadi tidak disentuh. Calon pencabutan bila pemilik setuju.
- **Dikembalikan: tidak ada.**
- **Pengaruh ke angka (Jan / Feb / Mar, Rp):**

| | Sebelum | Sesudah | Selisih |
|---|---|---|---|
| Laba bersih Jan | 12.966.567.345 | 12.026.581.188 | −939.986.157 |
| Laba bersih Feb | 8.046.520.067 | 7.360.042.862 | −686.477.205 |
| Laba bersih Mar | 15.069.427.160 | 14.123.424.078 | −946.003.082 |
| Jumlah aset Jan | 1.661.868.942.121 | 1.659.101.166.475 | −2.767.775.646 |
| Jumlah aset Feb | 1.681.032.010.298 | 1.677.306.211.057 | −3.725.799.241 |
| Jumlah aset Mar | 1.663.431.213.146 | 1.663.076.100.948 | −355.112.198 |

  Perubahannya berarti (laba bersih turun 6–9%), karena "pengganjal" ini bukan sel kecil melainkan satu produk ikutan utuh yang menghasilkan uang:
  - pendapatan sampingan hilang Rp 2,19 / 0,98 / 1,72 M; beban pokok kondensat (HPP_IKUTAN) hilang Rp 2,04 / 0,92 / 1,63 M;
  - kredit produk ikutan ke biaya gas (KREDIT_IKUTAN = nilai realisasi neto kondensat) hilang Rp 1,53 / 1,13 / 1,57 M, sehingga HPP gas naik sebesar itu. Ini bagian terbesar;
  - laba kotor turun Rp 1,68 / 1,19 / 1,66 M; beban jual kondensat hemat Rp 0,11 / 0,05 / 0,09 M; sesudah pajak 40% laba bersih turun Rp 0,94 / 0,69 / 0,95 M;
  - jumlah aset: stok kondensat hilang (pembuka Rp 0,86 M; akhir bulan Rp 0,35 / 0,56 / 0,51 M) dan kas lebih rendah Rp 2,57 / 3,29 M di Jan / Feb. Maret kas tertahan di minimum Rp 20 M, sehingga kekurangannya ditutup rekening koran (liabilitas naik Rp 3,07 M) dan jumlah aset hanya turun Rp 0,36 M.
  - Angka tetap masuk akal: margin laba kotor 42 / 28 / 45%, tidak ada galat. Pemilik dapat memasukkan kondensat lagi sebagai pilihan cerita bisnis; kini itu tidak lagi wajib.
- **Hasil mesin sesudah pencabutan** (`keluaran/`): galat 0, peringatan 4 (BERIKUT bulan terakhir, sama seperti sebelumnya). CEK_NERACA 1e-15 / 1e-15 / 0 (residu Decimal; sebelumnya tepat 0). CEK_TOP_UM dan CEK_DANA tetap 0 karena lintasan kedua menyelaraskan ulang isian buku.
- **Celah 1 belum tertutup penuh (mesin/registry):** tanpa anggota `b`, mesin masih memakai dua potong teks catatan registry L2.E3.IKUTAN ("Diisi lapis khusus", "dinilai pada nilai realisasi neto") sebagai anggota semu. Sel hasil bertambah 4.377 → 4.452 (150 sel berindeks `b`, semuanya 0 atau kosong). Tidak ada galat dan tidak mengubah angka, tetapi butuh penanda "tanpa anggota" di registry/mesin. Workbook tidak menampilkan anggota semu itu.
- **Bukti workbook sesudah pencabutan:** LibreOffice menghitung ulang 2.365 rumus dengan 0 galat; Excel lawan mesin cocok 2.091 dari 2.091 (dulu 2.151; baris kondensat hilang); cek neraca 0 (pembuka dan tiap bulan), semua baris cek 0 tiap bulan, jumlah cek 0. Uji ubah asumsi 9 dari 9 cocok penuh. `uji_ubah_prd57.py` tidak diubah.
