# CATATAN PAKET PRD-19 (engine E3, data REKAAN)

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya hanya dua: workbook Excel lawan mesin hitung, dan uji ubah asumsi. Semua angka di sini usulan rekaan, bukan angka yang disetujui.

## Cerita bisnis rekaan
Pabrik kertas kemasan dari kertas bekas, dengan unit converting karton gelombang (satuan produk ton).
- **Kertas kemasan:** OCC basah → pulping dan pembersihan stock (rendemen = (1 − kadar air 10%) × (1 − sampah 8%)) → mesin kertas (2,43 t/jam dari kecepatan × lebar × gramatur × faktor) → rewinding dan potong. Rendemen kumulatif 77%. Broke 3% kembali ke pulper. Uap dari boiler: 2,2 t uap/t kertas, rasio 5,5, susut 8%, jadi 0,435 t bahan bakar/t.
- **Karton gelombang:** kertas roll (harga transfer) → converting. Resep kertas 1,0 t/t dari luas pcs, gramatur lapis, take-up, dan pcs per ton.
- Dua kanal: pabrik karton dan konverter, serta pabrik pengguna kemasan. Afal kertas dan trim dari rewinding dan corrugator dijual sebagai satu produk ikutan.
- **Januari:** stok kertas pembuka besar (700 t), jadi produksi rendah. Utilisasi tahap penentu (converting) 74% < kapasitas normal 85%. Akibatnya ada **kapasitas menganggur Rp 55,9 jt**. Mesin kertas hanya 54%.
- **Februari:** bulan pendek dan sepi. Produksi menumpuk stok, sehingga mesin kertas 95%. PPN Februari lebih bayar (−129 jt).
- **Maret:** ramai. Converting 107% dari jam shift dasar, sehingga **1 shift tambahan (Rp 39,9 jt)** terbuka. Harga OCC turun dan stok OCC dinaikkan ke 28 hari. Dividen Rp 800 jt dibayar.
- **Angka per bulan:**
  - pendapatan Rp 11,46 / 9,81 / 14,89 M;
  - laba kotor 17,3 / 20,7 / 21,9%;
  - laba bersih Rp 1,01 / 1,09 / 1,80 M;
  - kas akhir Rp 6,15 / 9,60 / 3,18 M, dan rekening koran lunas sejak Januari.

Lapis umum disalin dari PRD-01: anggota aset dan sewa dinamai ulang, besarannya disesuaikan, dan baris berkanal ditulis ulang. Saldo laba pembuka (Rp 17,49 M) menjadi penyeimbang neraca pembuka. Pembangkitnya `skenario_prd19/tulis_masukan.py`. Skrip itu juga memeriksa:
- tb_awal berjumlah nol dan selaras dengan saldo_awal;
- dimensi dan anggota benar;
- tidak ada sel engine yang terisi padahal punya pengisi di lapis 3;
- 53 dari 53 ASUMSI lapis 3 terisi.

## Input lapis khusus
- **Dihidupkan: 53 dari 53 ASUMSI.** Yang berubah per bulan: HARGA_OCC, HARI_STOK_BAHAN (OCC), dan HARGA_IKUTAN_L3.
- ~~Rendemen 1 untuk tahap yang tidak dilalui~~ (dicabut Des 2026, lihat bagian "Pengganjal dicabut"): kini tahap yang tidak dilalui ditandai `L2.E3.TIDAK_LEWAT = YA` dan rendemennya kosong. KADAR_AIR dan SAMPAH_PCT karton tetap kosong (REND_STOCK karton = 1, tidak dipakai karena tidak lewat pulping).
- **Tidak dihidupkan:**
  - 24 AKTUAL, karena semua bulan berstatus BP;
  - PCS_PER_UNIT, M2_PCS, GSM_LAPIS, dan TAKE_UP untuk kertas, karena hanya bermakna untuk karton.
- **Diisi di sel engine karena tidak punya baris lapis 3:**
  - volume, diskon, klaim, dan retur;
  - lini, shift, jam shift, basis upah, KAP_JAM, orang per lini, dan HC harian;
  - shift cadangan converting dan biayanya;
  - hari WIP, luas, dan DIO afal;
  - pool dasar, porsi variabel, dan **tiga tarif pool per jam mesin**.
- TARIF_BORONG tidak diisi, karena rewinding dan converting memakai basis JAM (celah PRD-16 no. 2).

## Hasil mesin dan galat memo
- CEK_NERACA bernilai 0 atau ±1e-17 (residu presisi). Di workbook nilainya tepat 0.
- **Galat hanya di pos memo:** `L3.PRD19.CEK_PCS[kertas kemasan]` di 3 bulan, karena membagi dengan PCS_PER_UNIT yang kosong (celah dikenal: pembagi tanpa penjaga di pos memo). Peringatan hanya 4, semuanya BERIKUT di bulan terakhir.
- Semua CEK yang seharusnya nol memang nol, termasuk CEK_KAP, CEK_REND, CEK_JAM_ORANG, CEK_HC, dan CEK_KREDIT_IKUTAN. Ada dua pengecualian:
  - **L2.E3.CEK_KAP_UNIT** (5 dari 12 sel), karena arus semu tahap yang tidak dilalui dan basis jam shift dasar (celah dikenal PRD-16 no. 2–3);
  - CEK yang merujuk AKTUAL tidak nol di bulan BP: CEK_TERIMA, CEK_STOK, CEK_JAM, CEK_JUMBO, CEK_PCS, CEK_OPNAME, CEK_PINDAH, CEK_PDPT, CEK_OVH, CEK_PERS_JADI, CEK_MASSA, CEK_SUSUT_UKUR, CEK_MASSA_RANTAI, CEK_PAKAI_GL, dan L1.11.CEK_PENY.

## Bukti workbook (`model/susunan_prd19.py`, `uji_prd19.sh`, `uji_ubah_prd19.py`)
- LibreOffice menghitung ulang 2.342 rumus dengan 0 galat.
- Excel lawan mesin: **2.124 dari 2.124 sel cocok**.
- Cek neraca 0 (pembuka dan tiap bulan), dan jumlah cek 0 di setiap bulan.
- Uji ubah asumsi: **8 dari 8 kasus cocok penuh**. Tujuh kasus menyentuh input lapis khusus: mutu OCC, kecepatan mesin, uap dan boiler, desain karton dan converting, stok dan afal, serta jam dan resep.
- Regresi `uji_prd01.sh`: 2.091 dari 2.091 sel lawan mesin dan 87 dari 87 lawan kunci. `uji_ubah_prd01.py`: 6 dari 6 kasus.
- Berkas bersama: **tidak ada yang diubah.** `susunan_e3.py` dipakai apa adanya.

## Celah registry baru (registry dan mesin tidak diubah)
1. **`L3.PRD19.JAM_MESIN_KERTAS = 1 / TON_JAM[p]` tanpa penjaga.** Karton gelombang tidak melalui mesin kertas, tetapi masuk_ke JAM_MESIN_UNIT[p, s=mesin kertas] berlaku untuk semua p.
   - Bukti (registry lama, sebelum penjaga; opsi `--tanpa-tambal` kini dihapus): tanpa tambalan, mesin menghasilkan galat "pembagian dengan nol" di JAM_MESIN_KERTAS[karton] tiap bulan. Galat itu bukan di pos memo: ia merambat, dan CEK_NERACA menjadi GALAT di ketiga bulan.
   - **Tambalan masukan (DICABUT Des 2026; registry kini memakai penjaga):** karton diberi KECEPATAN, LEBAR, dan GSM sama dengan kertas, tetapi FAKTOR_KAP = 1. Akibatnya TON_JAM karton 40.500, dan jam mesin kertas semu karton hanya 0,007 / 0,007 / 0,010 jam per bulan. Dampaknya ke alokasi overhead dapat diabaikan, tetapi tidak nol.
   - Perlu `JIKA(TON_JAM[p], 1/TON_JAM[p], NOL)` atau selektor produk di masuk_ke.
2. **FSLI tumpang tindih dan klasifikasi bahan bakar.**
   - FSLI_6 (semua persediaan bahan) sudah termasuk bahan bakar boiler, padahal FSLI_8 memisahkan persediaan bahan bakar. Saldo bahan bakar tersaji dua kali bila keduanya dipakai.
   - Bahan bakar boiler masuk lewat RESEP_KELUAR, sehingga ikut FSLI_2 "bahan baku", bukan FSLI_4 "energi".
3. **Kertas roll untuk converting tidak terhubung ke produksi kertas sendiri.** Karton membeli roll pada HARGA_ROLL seperti bahan luar. Karena itu tidak ada pemakaian kertas kemasan internal, tidak ada eliminasi, dan stok kertas tidak berkurang. Catatan registry menyebut harga transfer dan "kandidat naik lapis".
4. **RESEP_KERTAS "per ton masuk converting" masuk ke RESEP_MASUK, yang per ton masuk *tahap pertama*.** Hasilnya benar hanya karena tahap sebelum converting diisi rendemen 1 (bergantung pada celah PRD-16 no. 1). Kalau celah itu diperbaiki dengan arus nol, pemakaian kertas roll ikut berubah.

## Belum selesai
- Tidak ada kunci hitung tangan dan tidak ada KEBIJAKAN.md lengkap. Kerangka KEBIJAKAN memang tidak dikerjakan.
- Skenario 12 bulan dan lembar Ringkasan, Sensitivitas, dan Register Node belum ada.
- Celah 2–4 menunggu keputusan pemilik. Celah 1 sudah tertutup oleh penjaga registry, dan tambalan FAKTOR_KAP karton sudah dicabut (Des 2026).

## Pengganjal dicabut (Des 2026)

Dasar: `kerja/PENJAGA-PEMBAGI.md` bagian 4 no. 14 dan `kerja/RUTE-PRODUK.md` bagian 5 no. 8 (BP-SKEMA §13 dan §14). Pembangkit: `skenario_prd19/tulis_masukan.py` (opsi `--tanpa-tambal` dihapus karena kini sama dengan baku). Masukan lama dan keluarannya untuk pembanding: `/tmp/p19_lama/` (sementara).

**Dicabut (3 butir, 7 isian):**
1. Parameter mesin kertas karton (`KECEPATAN` 180, `LEBAR` 1,8, `GSM` 125, `FAKTOR_KAP` 1): kini kosong. `JAM_MESIN_KERTAS[karton]` = 0 lewat penjaga `JIKA(TON_JAM, ..)`; tidak ada galat.
2. Rendemen 1 karton di mesin kertas dan rewinding (`REND_MESIN`, `REND_REWIND`): kini kosong, dan karton ditandai `TIDAK_LEWAT = YA` di pulping, mesin kertas, dan rewinding.
3. Rendemen 1 kertas kemasan di converting (`REND_CONV`): kini kosong, dan kertas kemasan ditandai `TIDAK_LEWAT = YA` di converting. Butir ini masuk hitungan "sel 4" di RUTE-PRODUK no. 8, walau teks daftar hanya menyebut karton.

Penanda rute yang diisi: 4 sel (`p,s`), semua `*` (sama tiap bulan).

**Dibiarkan (dengan alasan):**
- `BASIS_UPAH` JAM di rewinding dan converting (tanpa TARIF_BORONG). Daftar tidak menyebutnya untuk PRD-19; mengembalikan borongan butuh tarif baru dan keputusan basis upah oleh pemilik (lihat pola RUTE-PRODUK no. 2 dan 4).
- `KAP_JAM` (dari produk yang benar-benar lewat): bukan pengganjal, tidak ada di daftar.
- `KADAR_AIR`, `SAMPAH_PCT` karton: memang kosong sejak awal (bukan isian).
- `CEK_PCS[kertas kemasan]` tetap GALAT di 3 bulan (pos CEK, pembagi `PCS_PER_UNIT`). Validator melarang konstanta nol di CEK (PENJAGA-PEMBAGI bagian 5); bukan pengganjal masukan.
- Celah 2–4 di atas (FSLI, roll tidak terhubung, `RESEP_KERTAS`) bukan pengganjal. Celah 4 kini tidak lagi bergantung pada rendemen 1: `INPUT_UNIT` = unit masuk rantai di titik pertama, sama dengan masuk converting untuk karton (pemakaian roll tidak berubah, terbukti di banding).

**Dikembalikan: tidak ada.** Sesudah pencabutan, mesin: CEK_NERACA 0 / −1e-17 / 0 (residu presisi), galat hanya 3 sel `CEK_PCS` memo yang sama seperti sebelumnya, peringatan 4 yang sama. Tidak ada galat di baris laporan.

**Pengaruh ke angka (mesin, Rp):**

| Bulan | Laba bersih lama | Laba bersih baru | Beda | Jumlah aset lama | Jumlah aset baru | Beda |
|---|---|---|---|---|---|---|
| Jan | 1.010.395.550 | 1.010.396.073 | +523 | 60.966.789.480 | 60.966.789.627 | +147 |
| Feb | 1.087.463.544 | 1.087.464.115 | +571 | 68.338.040.105 | 68.338.040.862 | +757 |
| Mar | 1.799.768.236 | 1.799.769.135 | +899 | 68.360.376.000 | 68.360.377.835 | +1.835 |

- Penyebab satu-satunya di laporan: jam mesin kertas semu karton (0,0068 / 0,0074 / 0,0102 jam) hilang. Pool overhead yang bergerak per jam mesin (listrik 25 rb + air 15 rb + pemeliharaan 60 rb per jam) turun Rp 680 / 747 / 1.038. HPP turun Rp 670 / 732 / 1.153, dan sisanya ada di persediaan. Utilisasi mesin kertas turun di digit kelima (Jan 53,712% → 53,711%). Pendapatan, kapasitas menganggur (Rp 55,9 jt Jan), shift tambahan converting Maret, dan pemakaian bahan tidak berubah.
- Total sel yang berubah > 1e-6: 395, semua turunan dari jam semu itu, dari blok rute baru (`TIDAK_LEWAT`, `LEWAT`, `INPUT_STASIUN`, `OUTPUT_STASIUN` sel tidak dilalui menjadi 0), atau dari cek.
- **`L2.E3.CEK_KAP_UNIT`: dari 5 sel negatif menjadi 0 di semua 12 sel.** Arus semu (karton di pulping, mesin kertas, rewinding; kertas di converting) tidak lagi dihitung di kapasitas. Gejala celah PRD-16 no. 2–3 tertutup untuk paket ini.
- Memo AKTUAL (`CEK_JUMBO[karton]`, `CEK_JAM[mesin kertas]`, `CEK_PINDAH`, `CEK_OVH`, `CEK_PERS_JADI`) ikut bergeser, karena merujuk AKTUAL kosong di bulan BP.

**Bukti workbook sesudah pencabutan:**
- `bash model/uji_prd19.sh`: LibreOffice 2.340 rumus dengan 0 galat; Excel lawan mesin **2.109 dari 2.109 sel cocok**. Cek neraca 0 (pembuka dan tiap bulan), dan semua butir cek 0 tiap bulan (jumlah cek 0).
- Selisih jumlah sel dari 2.124: 9 baris lama hilang (4 parameter mesin karton, 3 rendemen 1, `TON_JAM` dan `JAM_MESIN_KERTAS` karton) dan 4 baris penanda baru (× 3 bulan = −15). Workbook lama dibangun ulang dari masukan lama: tetap 2.124/2.124.
- Penanda `Tidak melalui tahap (YA)` tampil di sheet Asumsi (4 baris) dan dirujuk 21 sel rumus.
- `python3 model/uji_ubah_prd19.py`: **8 dari 8 kasus cocok penuh** (sama dengan sebelumnya).
- `model/susunan_prd19.py`: hanya dua baris catatan workbook yang diganti (teks lama menyebut rendemen 1 dan parameter mesin karton). `uji_ubah_prd19.py` tidak diubah. Berkas bersama tidak diubah.

**Belum selesai / perlu berkas bersama atau registry:**
- `backtest/PRD-19/DAFTAR-INPUT.csv` belum memuat `L2.E3.TIDAK_LEWAT`. Pembangkit membaca tambahan baris dari `paket/registry-L2-E3.csv` (pola sama dengan PRD-14); pembaruan DAFTAR-INPUT lewat `alat/siapkan_backtest.py` di luar tugas ini.
- `CEK_PCS` memo perlu aturan validator untuk penjaga di CEK (registry).
- Basis upah borongan di rewinding dan converting: keputusan pemilik.
