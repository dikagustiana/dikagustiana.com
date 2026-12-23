# CATATAN PAKET PRD-16 (engine E3, data REKAAN)

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya hanya dua: workbook Excel lawan mesin hitung, dan uji ubah asumsi. Semua angka di sini usulan rekaan, bukan angka yang disetujui.

## Cerita bisnis rekaan
Pabrik baja kecil dengan tiga jalur produk (satuan ton):
- **baja batang dan profil**: billet → pemanasan ulang (furnace gas) → rolling mill;
- **lembaran slitting**: hot rolled coil → slitting dan shearing;
- **baja struktur fabrikasi**: plat dan profil → fabrikasi struktur (las, kawat las dan cat).

Dua kanal: distributor dan toko besi, serta proyek dan kontraktor. Kanal proyek memakai pengakuan pendapatan menurut progres kontrak (nilai kontrak Rp 30 M). Scrap mill, sisa slitting, dan sisa potong fabrikasi dijual sebagai satu produk ikutan.
- **Januari:** stok batang pembuka besar (140 t), jadi produksi rendah. Utilisasi rolling mill (tahap penentu) 69% < kapasitas normal 85%, sehingga **kapasitas menganggur Rp 45,0 jt**. Progres proyek 6,5% di bawah tagihan, jadi liabilitas kontrak naik 150 → 442 jt.
- **Februari:** bulan pendek. Produksi menumpuk stok untuk Maret, sehingga mill 101% jam shift dasar dan **1 shift tambahan (Rp 47,25 jt)** terbuka. Mill sering berhenti, jadi tambahan gas karena billet tertahan naik 5% → 8%.
- **Maret:** permintaan naik dan harga acuan serta billet naik. Shift tambahan tetap terbuka (107%). Progres 11% melampaui tagihan, sehingga posisi kontrak berbalik menjadi **aset kontrak Rp 275 jt**. THR dibayar dan dividen Rp 500 jt. Rekening koran ditarik Rp 2,12 M untuk menjaga kas minimum Rp 1 M.
- **Angka per bulan:**
  - pendapatan Rp 6,27 / 5,24 / 8,54 M (termasuk pendapatan progres −292 / +336 / +380 jt);
  - laba kotor 9,1 / 18,3 / 19,6%. Margin per ton: batang 11–14%, lembaran 11–14%, struktur 20–26%;
  - laba bersih Rp 88 / 469 / 829 jt;
  - kas akhir Rp 1,23 / 2,88 / 1,00 M.

Lapis umum disalin dari masukan PRD-01: anggota aset dan sewa dinamai ulang, besarannya disesuaikan, dan baris berkanal ditulis ulang. Saldo laba pembuka (Rp 5,03 M) menjadi penyeimbang neraca pembuka. Pembangkitnya `skenario_prd16/tulis_masukan.py`. Skrip itu juga memeriksa:
- tb_awal berjumlah nol dan selaras dengan saldo_awal, termasuk liabilitas kontrak pembuka;
- dimensi dan anggota benar, dan anggota lapis 3 sama dengan registry;
- tidak ada sel engine yang diisi padahal punya pengisi di lapis 3;
- semua 49 ASUMSI lapis 3 terisi.

## Input lapis khusus
- **Dihidupkan: 49 dari 49 ASUMSI.** Enam berubah per bulan: HARGA_ACUAN, HARGA_BILLET, PCT_SELESAI, TUNDA_PCT, HARI_STOK_BAHAN (billet), dan HARGA_IKUTAN_L3.
- Sebagian baris hanya bermakna untuk satu produk:
  - SCALE_LOSS, GAS_TON, TUNDA_PCT, JAM_FURNACE, JAM_MILL, KOEF_SCRAP_MILL, LISTRIK_MILL, dan RESEP_BILLET hanya batang;
  - KOEF_SCRAP_SLIT, LISTRIK_SLIT, JAM_SLIT, dan RESEP_COIL hanya lembaran;
  - KOEF_SCRAP_FAB, JAM_LAS, LISTRIK_FAB, ULANG_FAB, KAWAT_TON, dan RESEP_PLAT hanya struktur;
  - PORSI_PENDEK dan DISKON_PENDEK diisi untuk batang dan lembaran. SUSUT_OPNAME juga untuk batang dan lembaran.
- REND_MILL, REND_SLIT, dan REND_FAB diisi **1** untuk produk yang tidak melalui tahap itu. Lihat celah 1.
- **Tidak dihidupkan: 20 AKTUAL**, karena semua bulan berstatus BP. Contohnya TERIMA_AKTUAL, TERMIN_AKT, ASET_KONTRAK_AKT, PINDAH_GL, dan OVH_GL.
- **Diisi di sel engine karena tidak punya baris lapis 3:**
  - volume, diskon, klaim, dan retur;
  - lini, shift, jam shift, basis upah, KAP_JAM, ORANG_PER_LINI, HC_HARIAN, shift cadangan mill dan biayanya;
  - hari WIP, hari stok scrap, dan luas produk;
  - pool dasar, porsi variabel, dan tiga tarif pool per jam mesin.
- TARIF_BORONG tidak diisi, karena semua tahap memakai basis JAM atau BULANAN. Lihat celah 2.

## Hasil mesin dan galat memo
- **Galat: 0.** Tidak ada galat, termasuk di pos memo. Peringatan hanya 4, semuanya BERIKUT di bulan terakhir.
- CEK_NERACA bernilai 0 / −1e-17 / 0. Sisa itu residu presisi mesin. Di workbook nilainya tepat 0.
- Semua CEK yang dinilai YA bernilai 0, **kecuali L2.E3.CEK_KAP_UNIT (11 dari 12 sel)**. Penyebabnya celah 2 dan 3. Kalau hanya produk yang benar-benar melalui tahap itu dihitung, CEK_KAP_UNIT bernilai 0, kecuali rolling mill di Februari (−3,6 t) dan Maret (−21,8 t). Dua angka itu memang beban di atas shift dasar, dan sudah tertutup shift tambahan (CEK_KAP = 0).
- CEK yang merujuk AKTUAL tidak nol di bulan BP, dan memang tidak dinilai:
  - lapis 3: CEK_TERIMA, CEK_STOK, CEK_JAM, CEK_TERMIN, CEK_ASET_KONTRAK, CEK_LIAB_KONTRAK, CEK_OPNAME, CEK_PINDAH, CEK_PDPT, CEK_OVH, CEK_PERS_JADI;
  - engine: CEK_MASSA, CEK_SUSUT_UKUR, CEK_MASSA_RANTAI, CEK_PAKAI_GL;
  - lapis 1: L1.11.CEK_PENY.

## Bukti workbook (`model/susunan_prd16.py`, `uji_prd16.sh`, `uji_ubah_prd16.py`)
- LibreOffice menghitung ulang 2.620 rumus dengan 0 galat.
- Excel lawan mesin: **2.316 dari 2.316 sel cocok**.
- Di workbook, cek neraca 0 (pembuka dan tiap bulan) dan jumlah cek 0 di setiap bulan. Ini termasuk tiga cek rekonsiliasi baru (pendapatan, aset kontrak, dan liabilitas kontrak lawan ekspor engine).
- Uji ubah asumsi: **9 dari 9 kasus cocok penuh**. Delapan kasus menyentuh input lapis khusus, termasuk kontrak yang berbalik lagi ke liabilitas dan shift tambahan di Januari.
- Regresi tetap cocok penuh:
  - `uji_prd01.sh`: 2.091 dari 2.091 sel lawan mesin, dan 87 dari 87 lawan kunci;
  - `uji_prd11.sh`: 2.355 dari 2.355 sel.
- **Berkas bersama yang diubah: hanya `susunan_e3.py`, dan hanya ditambah di akhir.** Tambahannya adalah blok kontrak menurut progres yang belum disusun:
  - PENDAPATAN_KONTRAK, ASET_LANCAR_LAIN, LIAB_LAIN;
  - dict KONTRAK, berisi baris Penjualan "KONTRAK MENURUT PROGRES", isian nilai kontrak dan progres, saldo awal aset dan liabilitas kontrak, serta cek REKON_PDPT, REKON_ASET, dan REKON_LIAB.

  Paket E3 lain tidak memakainya, jadi tidak berubah. PRD-16 memakai `susunan_umum_tambah.lengkapi` untuk aset dan liabilitas kontrak di neraca dan arus kas.

## Celah registry yang ditemui (registry dan mesin tidak diubah)
1. **REND_PCT kosong.** Catatan registry berbunyi "kosong berarti tahap tidak dilalui produk itu dan dianggap rendemen penuh". Tetapi mesin menghitung kosong sebagai nol (MESIN.md, aritmetika), sehingga INPUT_STASIUN = VOL_PROD / PRODUK_HILIR membagi dengan nol.
   - Bukti: run pertama menghasilkan 33 galat "pembagian dengan nol" di INPUT_STASIUN, dan CEK_NERACA ikut GALAT.
   - Di skenario ini tahap yang tidak dilalui diisi 1. Akibatnya REND_MILL, REND_SLIT, dan REND_FAB terisi untuk produk yang tidak melaluinya.
2. **Arus semu di tahap yang tidak dilalui.** Dengan rendemen 1, INPUT_STASIUN dan OUTPUT_STASIUN tetap terisi untuk semua produk di semua tahap. Rumus yang menjumlah per tahap tanpa koefisien per produk ikut terkena:
   - CEK_KAP_UNIT menjumlah input semua produk.
   - UPAH_VARIABEL basis BORONG menjumlah OUTPUT_STASIUN semua produk. Bukti: dengan fabrikasi berbasis BORONG Rp 650 rb/t, upah borong menjadi Rp 261 jt, bukan sekitar Rp 30 jt, karena batang dan lembaran ikut dihitung. Karena itu fabrikasi memakai basis JAM.

   Perlu penanda "produk melalui tahap" atau koefisien per (p,s).
3. **KAP_JAM tidak punya baris lapis 3, dan CEK_KAP_UNIT memakai jam shift dasar**, bukan JAM_EFEKTIF. Pola ini sama dengan PRD-11. Di sini KAP_JAM diisi kebalikan jam mesin per ton dari produk yang melalui tahap itu.
4. **Lingkup kontrak per kanal, bukan per produk.** TERMIN_BULAN = semua PDPT_NETO kanal proyek. Akibatnya batang dan lembaran yang dijual ke kontraktor ikut dianggap tagihan kontrak fabrikasi, padahal label L3.PRD16.NILAI_KONTRAK berbunyi "kontrak proyek fabrikasi".
5. **Biaya pesanan mengikuti pengiriman, bukan progres.** Ini sudah tertulis di catatan registry. Akibatnya pendapatan progres masuk laba kotor tanpa biaya, sehingga laba kotor Januari tertekan (−292 jt) dan Februari–Maret terangkat (+336 / +380 jt).
6. **REWORK_PCT (ULANG_FAB) mengurangi pemakaian bahan** (PAKAI_STD × (1 − rework)). Tidak ada biaya kerja ulang yang menambah upah atau jam. Arti "pekerjaan ulang dan reject didaur ulang" perlu dipastikan pemilik.

## Belum selesai
- Tidak ada kunci hitung tangan dan tidak ada KEBIJAKAN.md lengkap. Kerangka KEBIJAKAN memang tidak dikerjakan.
- Skenario 12 bulan dan lembar Ringkasan, Sensitivitas, dan Register Node belum ada.
- Celah 1, 2, 4, dan 6 menunggu keputusan pemilik. Celah 1 dan 2 menyentuh mesin atau engine E3, jadi berlaku untuk semua paket E3 yang produknya tidak melalui semua tahap.
- Catatan lapis umum (bukan celah): utang PPN Februari bernilai negatif (−176 jt, lebih bayar), karena pembelian bahan untuk stok Maret. Neraca menyajikannya sebagai liabilitas negatif.

## Pengganjal dicabut (Des 2026)
Dasar: `kerja/RUTE-PRODUK.md` bagian 5 (butir 3, 4, 20) dan `kerja/PENJAGA-PEMBAGI.md` bagian 4 (butir 31). Registry, paket, dan mesin tidak diubah; yang diubah hanya `skenario_prd16/tulis_masukan.py`, lalu `masukan/` dan `keluaran/` dibangkitkan ulang. Bagian di atas yang menyebut rendemen 1, fabrikasi basis JAM, TARIF_BORONG kosong, CEK_KAP_UNIT 11 dari 12 sel, dan angka laba ditimpa bagian ini.

**Dicabut (2 butir):**
1. Rendemen 1 di tahap yang tidak dilalui (rute no. 3; juga celah 1 dan penjaga no. 31). Enam isian dicabut: REND_MILL lembaran dan struktur, REND_SLIT batang dan struktur, REND_FAB batang dan lembaran. Gantinya penanda `L2.E3.TIDAK_LEWAT = YA` di 8 pasangan: lembaran dan struktur di pemanasan ulang dan rolling mill; batang dan struktur di slitting; batang dan lembaran di fabrikasi. Rendemen furnace (rumus L3 `1 − SCALE_LOSS`) bernilai 1 untuk produk tanpa scale loss, jadi cukup ditandai, tidak ada isian yang dicabut.
2. Fabrikasi basis JAM (rute no. 4; celah 2). Fabrikasi kembali BORONG dengan `TARIF_BORONG` Rp 650 rb per ton keluar (tarif yang dulu dicoba). Borongan kini hanya membayar keluaran struktur (46,9 / 42,8 / 61,4 t), bukan batang dan lembaran.

**Dibiarkan (1 butir):** KAP_JAM (rute no. 20). Isian di paket ini adalah kebalikan jam mesin per ton produk yang benar-benar lewat (furnace 1/0,9, mill 1/1,25, slitting 1/0,8, fabrikasi 1/9 t/jam). Itu kapasitas wajar, bukan ruang tambahan. KAP_JAM juga tidak punya baris lapis 3, jadi tetap diisi di sel engine. Dengan `KAP_BULAN_EFEKTIF`, shift tambahan mill Februari–Maret kini ikut dihitung.

**Dikembalikan: tidak ada.** Neraca dan laporan tanpa galat. Peringatan tetap 4 (BERIKUT di bulan terakhir). CEK_NERACA −1e-17 / 0 / 0, yaitu residu presisi.

**Pengaruh** (pembanding: mesin dengan paket yang sama atas masukan lama, di `/tmp/p16lama`):

| | Jan | Feb | Mar |
|---|---|---|---|
| Laba bersih sebelum (jt) | 88,04 | 469,27 | 829,32 |
| Laba bersih sesudah (jt) | 78,93 | 460,19 | 813,95 |
| Jumlah aset sebelum (jt) | 24.899,69 | 28.589,44 | 30.035,61 |
| Jumlah aset sesudah (jt) | 24.890,51 | 28.568,66 | 30.042,55 |

- **Penanda rute saja: laba dan aset tidak berubah** (selisih 0). Ini sudah diuji terpisah, dengan masukan baru tetapi fabrikasi dikembalikan ke JAM. Sel yang berubah hanya baris rute (INPUT/OUTPUT_STASIUN 24, LEWAT dan TIDAK_LEWAT 24, REND_PCT 18, isian REND L3 18) dan CEK_KAP_UNIT. Semua CEK yang dinilai kini 0. Sebelumnya CEK_KAP_UNIT negatif di 11 dari 12 sel karena arus semu.
- **Seluruh selisih angka berasal dari borongan fabrikasi.** Ini perubahan asumsi upah, bukan efek pengganjal:
  - borongan Rp 650 rb/t × keluaran × indeks upah 1,05 = Rp 32,0 / 29,2 / 41,9 jt;
  - menggantikan upah jam 14 jam orang/t masuk × Rp 22 rb × 1,05 = Rp 16,5 / 15,0 / 21,6 jt;
  - UPAH_VARIABEL naik Rp 15,5 / 14,2 / 20,3 jt. HPP naik 11,7 / 11,6 / 19,7 jt (sisanya tertahan di WIP/barang jadi), dan laba bersih turun 9,1 / 9,1 / 15,4 jt sesudah pajak.
  - Aset Maret justru naik 6,9 jt karena kas dijaga di minimum Rp 1 M: rekening koran ditarik 46,7 jt lebih banyak.
- Workbook (`bash model/uji_prd16.sh`):
  - 0 galat dari 2.620 rumus;
  - Excel lawan mesin cocok **2.325 dari 2.325** (dulu 2.316; +8 penanda rute, +1 tarif borong, −6 isian rendemen dicabut di peta);
  - cek neraca dan jumlah cek 0 tiap bulan.
  - `python3 model/uji_ubah_prd16.py`: 9 dari 9 kasus cocok penuh.
  - `susunan_prd16.py` dan `uji_ubah_prd16.py` tidak perlu diubah, karena `susunan_e3.py` bersama sudah menampilkan penanda rute di Asumsi.
- **Belum selesai:**
  - `DAFTAR-INPUT.csv` paket ini disusun sebelum BP-SKEMA §14 dan belum memuat `L2.E3.TIDAK_LEWAT`. Pemeriksaan di `tulis_masukan.py` kini mengambil baris yang belum ada dari registry paket. Berkas itu perlu dibangkitkan ulang dari registry.
  - Celah 4 dan 6 tetap terbuka.
