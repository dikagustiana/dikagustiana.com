# CATATAN PAKET PRD-11 (engine E3, data REKAAN)

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya hanya dua: workbook Excel lawan mesin hitung, dan uji ubah asumsi. Semua angka di sini usulan rekaan, bukan angka yang disetujui.

## Cerita bisnis rekaan
Penggilingan padi dan gandum. Dua produk berbagi lini: beras sosoh kemasan (sak 5 kg) dari gabah, dan tepung terigu kemasan (sak 25 kg) dari gandum. Tiga kanal: distributor dan grosir, industri pengguna, ritel modern. Lima tahap: pembersihan dan pengeringan, pecah kulit atau tempering, penyosohan atau roller, sortasi dan grading, pengemasan. Produk ikutan: sekam, dedak, menir, beras patah, bran dan pollard. Rendemen kumulatif beras 56–57%, tepung 74%.
- **Januari:** stok jadi pembuka besar, jadi produksi rendah. Utilisasi tahap penentu (pengeringan) 60% < kapasitas normal 80%, sehingga **kapasitas menganggur Rp 32,9 jt**.
- **Februari:** bulan pendek dan penjualan sepi. Produksi menumpuk stok untuk Maret.
- **Maret:** panen raya. Harga gabah turun (7.300 → 6.600), refraksi naik ke 6%, susut kering naik, dan jam pengering per kg naik. Pengeringan mencapai 119% jam shift dasar, sehingga **1 shift tambahan (Rp 18,9 jt)** terbuka. Stok gabah ditambah (DIO 35 hari, 410 t). THR dibayar dan ada dividen Rp 300 jt.
- **Angka per bulan:**
  - pendapatan Rp 5,38 / 4,04 / 6,11 M;
  - laba kotor 12,6 / 10,8 / 11,6% (beras tipis, tepung sekitar 20%);
  - laba bersih Rp 269 / 117 / 235 jt;
  - kas akhir Rp 1,52 / 2,55 / 0,77 M; rekening koran tidak terpakai.

Lapis umum disalin dari masukan PRD-01: anggota aset dan sewa dinamai ulang, besarannya disesuaikan, dan baris berkanal ditulis ulang. Saldo laba pembuka menjadi penyeimbang neraca pembuka. Pembangkitnya `skenario_prd11/tulis_masukan.py`. Skrip itu juga memeriksa:
- tb_awal berjumlah nol dan selaras dengan saldo_awal;
- dimensi dan anggota benar, dan anggota lapis 3 sama dengan registry;
- tidak ada sel engine yang diisi padahal punya pengisi di lapis 3;
- semua 34 ASUMSI lapis 3 terisi.

## Input lapis khusus
- **Dihidupkan: 34 dari 34 ASUMSI.** Lima di antaranya berubah per bulan: HARGA_GABAH, REFRAKSI_GABAH, SUSUT_KERING, JAM_KERING (beras), dan HARGA_IKUTAN_L3. Ada baris yang hanya bermakna untuk satu produk, dan untuk produk lain dibiarkan kosong:
  - KOEF_SEKAM, KOEF_MENIR, KOEF_DEDAK, KOEF_PATAH, dan BBM_KERING hanya beras;
  - KOEF_BRAN hanya tepung.
- **Tidak dihidupkan: 25 AKTUAL**, karena semua bulan berstatus BP. Contohnya TERIMA_AKTUAL, GKG_AKTUAL, BERAS_AKTUAL, SAK_AKTUAL, dan OPNAME_AKTUAL.
- **Diisi di sel engine karena tidak punya baris lapis 3:**
  - harga jual, diskon, klaim, dan retur;
  - lini, shift, jam shift, basis upah, KAP_JAM, shift cadangan dan biayanya;
  - jam mesin pengemasan dan listrik tahap selain roller;
  - hari stok bahan, WIP, dan ikutan;
  - pool dasar dan tiga tarif pool per jam mesin;
  - ORANG_PER_LINI, HC_HARIAN, dan tarif borong.

## Hasil mesin dan galat memo
- CEK_NERACA mendekati nol di ketiga bulan. Sisanya hanya residu presisi mesin, paling besar 4e-18 rupiah. Di workbook nilainya tepat 0.
- Galat hanya ada di **L3.PRD11.LOSS_TAK_JELAS, 6 sel** (2 produk × 3 bulan). Penyebabnya pembagian dengan GKG_AKTUAL yang kosong di bulan BP. Ini pos memo dan tidak masuk laporan.
- Semua CEK yang dinilai YA bernilai 0. Itu termasuk CEK_HC, CEK_JAM_ORANG, CEK_KAP, dan CEK_KAP_UNIT.
- CEK yang merujuk AKTUAL tidak nol di bulan BP, dan memang tidak dinilai:
  - lapis 3: CEK_SILO, CEK_TERIMA, CEK_BIAYA_TRANSFER, CEK_SAK, CEK_OPNAME;
  - engine: CEK_MASSA, CEK_SUSUT_UKUR, CEK_MASSA_RANTAI, CEK_PAKAI_GL;
  - lapis 1: L1.11.CEK_PENY.

## Bukti workbook (`model/susunan_prd11.py`, `uji_prd11.sh`, `uji_ubah_prd11.py`)
- LibreOffice menghitung ulang 2.519 rumus dengan 0 galat.
- Excel lawan mesin: **2.355 dari 2.355 sel cocok**.
- Di workbook, cek neraca 0 (pembuka dan tiap bulan) dan jumlah cek 0 di setiap bulan.
- Uji ubah asumsi: **8 dari 8 kasus cocok penuh**. Tujuh kasus menyentuh input lapis khusus.
- Regresi `uji_prd01.sh` tetap cocok: 2.091 dari 2.091 sel lawan mesin, dan 87 dari 87 lawan kunci.
- `susunan_e3.py` dan berkas bersama lain dipakai apa adanya. Tidak ada yang diubah.

## Celah registry yang ditemui (registry tidak diubah)
1. **Tempering.** Gandum menyerap air, jadi rendemennya sebenarnya di atas 1. Tetapi CEK_REND = MIN(0, 1 − REND − KOEF) menandai rendemen > 1 sebagai salah, dan air hanya ada sebagai AKTUAL (AIR_AKTUAL). Di skenario ini REND_PECAH tepung diisi 1.
2. **LOSS_TAK_JELAS** membagi dengan GKG_AKTUAL tanpa penjaga nol, sehingga galat di setiap bulan BP. Pola ini sama dengan PRD-02.
3. **Satu anggota bahan "kemasan" untuk dua ukuran sak** (5 kg dan 25 kg). HARGA_KARUNG berlaku satu harga per sak untuk kedua produk, padahal ISI_SAK berbeda per produk.
4. **PPN.** Beras dibebaskan PPN, tetapi PORSI_KENA_PPN hanya ada per kanal. Di skenario ini porsinya didekati dengan bagian tepung di tiap kanal. PORSI_PPN_MASUKAN juga hanya satu angka (0,45), padahal gabah dari petani tidak ber-PPN.
5. **BIAYA_GKG** memakai ENERGI[p] semua tahap, bukan hanya tahap pengeringan. Untuk tepung, barisnya juga memakai bahan gabah (nol), jadi tidak bermakna.
6. **FSLI_3 dan FSLI_OVH** sama-sama memuat JUMLAH ENERGI, sehingga energi terpeta dua kali.
7. **SPREAD_GILING** membagi dengan rendemen tahap roller saja, bukan rendemen kumulatif. Labelnya kabur.
8. **KAP_JAM** tidak punya baris lapis 3. Di skenario ini KAP_JAM diisi kebalikan jam mesin per kg produk tercepat. Akibatnya CEK_KAP_UNIT tetap 0 di Maret, walaupun jam pengering melewati shift dasar. CEK_KAP_UNIT memakai jam shift dasar, bukan JAM_EFEKTIF. Basis kedua cek kapasitas itu perlu diputuskan pemilik.

## Belum selesai
- Tidak ada kunci hitung tangan dan tidak ada KEBIJAKAN.md lengkap. Kerangka KEBIJAKAN memang tidak dikerjakan.
- Skenario 12 bulan dan lembar Ringkasan, Sensitivitas, dan Register Node belum ada.
- Celah 1, 3, 4, dan 8 menunggu keputusan pemilik.

## Pengganjal dicabut (Des 2026)
Dasar: `kerja/PENJAGA-PEMBAGI.md` bagian 4 (tidak ada butir PRD-11) dan `kerja/RUTE-PRODUK.md` bagian 5 (butir 20 dan 22). Registry, paket, mesin, dan berkas bersama tidak diubah; hanya `skenario_prd11/tulis_masukan.py` (satu baris isian) lalu masukan dan keluaran dibangkitkan ulang.
- **Dicabut (1): KAP_JAM "diberi ruang"** (rute butir 20; celah 8 di atas). Dulu KAP_JAM = kebalikan jam mesin per kg produk *tercepat* di tiap tahap (3.333 / 2.500 / 1.250 / 5.000 / 3.333 kg per jam) supaya CEK_KAP_UNIT tidak negatif di bulan shift tambahan. Kini CEK_KAP_UNIT membandingkan dengan KAP_BULAN_EFEKTIF (BP-SKEMA §14), jadi KAP_JAM diisi kapasitas spesifikasi pada campuran desain 1:1 menurut berat masuk dan jam mesin kondisi normal: kebalikan rata-rata jam mesin per kg kedua produk (2.000 / 2.353 / 1.176 / 3.333 / 2.500). CEK_KAP_UNIT tetap 0 di semua tahap dan bulan. Pengering Maret: masuk 727,9 t; kapasitas shift dasar 765,4 t; termasuk shift tambahan 1.148,2 t.
- **Penanda rute TIDAK_LEWAT: tidak diisi.** Kedua produk melewati kelima tahap (tepung lewat pembersihan dan tempering), dan RUTE-PRODUK tidak mencatat sel calon arus semu untuk PRD-11. Susunan workbook tidak perlu diubah.
- **Dibiarkan (1): REND_PECAH tepung = 1** (rute butir 22, celah 1 di atas): BELUM bisa dicabut, karena ini bukan soal rute. CEK_REND masih menolak rendemen di atas satu dan air tempering hanya ada sebagai AKTUAL.
- **Dikembalikan: tidak ada.**
- **Pengaruh ke angka:** yang berubah hanya KAP_JAM, KAP_BULAN, dan KAP_BULAN_EFEKTIF (45 sel memo). Laba bersih Rp 268.786.420 / 117.259.221 / 235.189.598 dan jumlah aset Rp 13.467.780.622 / 16.168.525.440 / 15.993.632.935 (Jan / Feb / Mar), sama persis sebelum dan sesudah. CEK_NERACA tetap mendekati nol (residu presisi mesin, paling besar 4e-18), tanpa galat.
- **Catatan galat memo:** sejak penjaga pembagi nol (BP-SKEMA §13), L3.PRD11.LOSS_TAK_JELAS bernilai 0 di bulan BP, sehingga galat di keluaran mesin 0 (dulu 6 sel). Keluaran di `keluaran/` dibangkitkan ulang dengan paket baru.
- **Bukti workbook sesudah pencabutan:** LibreOffice menghitung ulang 2.519 rumus dengan 0 galat; Excel lawan mesin cocok 2.355 dari 2.355; cek neraca 0 (pembuka dan tiap bulan), dan semua baris cek 0 tiap bulan dengan jumlah cek 0. Uji ubah asumsi 8 dari 8 cocok penuh.
- **Belum selesai / perlu keputusan pemilik:**
  - Kapasitas unit di lini campuran bergantung pada campuran produk. KAP_JAM satu angka per tahap hanya pendekatan. Jam pengering Maret (gabah basah, 0,00095 jam per kg) melewati shift dasar 119%, tetapi kapasitas unit shift dasar tidak terlampaui karena spesifikasi memakai jam kondisi normal. Cek yang mengikat tetap CEK_KAP (jam).
  - Celah 1 (tempering), 3, dan 4 tetap terbuka.
