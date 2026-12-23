# CATATAN PAKET PRD-09 (dua engine: E4 + E3)

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya:
- workbook `model/p09x.xlsx` sama dengan mesin sel demi sel (3249 dari 3249);
- hitung ulang LibreOffice 0 galat (3627 rumus);
- cek neraca dan jumlah cek 0 tiap bulan;
- 6 dari 6 kasus ubah asumsi cocok penuh (`model/uji_prd09.sh`, `model/uji_ubah_prd09.py`).

Data REKAAN: `skenario_prd09/tulis_masukan.py` → `masukan/`. KEBIJAKAN.md masih kerangka dari `siapkan_backtest.py`.

## Cerita bisnis rekaan
Kebun kelapa sawit dan PKS dalam satu entitas, Januari–Maret 2027 (BP).
- **Kebun (E4, kohort = blok tanaman, ekor = pokok, hasil = janjang):**
  - blok TBM 400 ha; tanam baru 50 ha di Februari; biaya dikapitalisasi;
  - blok TM muda 700 ha, prima 1.300 ha, tua 600 ha; biaya pemeliharaan langsung menjadi biaya TBS; tanaman diamortisasi atas sisa umur ekonomis 25 tahun.
  - Februari musim trek: janjang per pokok turun, TBS 4,26 / 3,21 / 4,58 ribu ton.
- **PKS (E3):** tiga tahap (sterilisasi dan perontokan, pengepresan dan pemisahan inti, klarifikasi). OER 21%; tandan kosong, inti sawit, dan cangkang menjadi produk ikutan. TBS dari kebun sendiri, plasma, dan pihak ketiga. Kanal domestik dan ekspor.
- **Hasil keuangan:**
  - pendapatan 28,3 / 12,1 / 27,5 miliar; laba bersih 5,42 / 0,73 / 4,47 miliar;
  - Februari: pengapalan ekspor ditunda, stok CPO dibangun;
  - Maret: dividen 12 miliar, rekening koran terpakai 1,94 miliar, kas di batas minimum 8 miliar.
- **Kapasitas menganggur:** PKS Februari, utilisasi 0,676 di bawah normal 0,75; beban 84,8 juta. Kebun tidak menganggur (utilisasi 0,93–0,95; normal 0,90).

## Aliran antar-engine (semua hidup)
1. **Transfer TBS pada harga pokok, dieliminasi.**
   - Sisi kebun: `HARGA_TRANSFER_TBS = HPP_KG / (1 + SKEN_HARGA)`, yaitu 1.136 / 1.514 / 1.082 per kg.
   - Sisi PKS: `HARGA_TBS_SENDIRI` menjadi harga bahan setelah refaksi 1%.
   - `PORSI_INTERNAL` kanal PKS sendiri = 1. `L2.IF.PDPT_INTERNAL` 4,38 / 4,56 / 4,78 miliar.
   - Volume: TBS transfer 3.887 / 3.033 / 4.446 ton; ke PKS pihak ketiga 341 / 153 / 73 ton.
   - `CEK_TRANSFER_TBS` = 0 dan `CEK_TRANSFER_RP` = 0.
2. **Biaya bersama lapis umum** dibagi 65% kebun, 35% PKS. Yang diserap: kebun 2,42 / 2,58 / 2,54 miliar, PKS 1,30 / 1,39 / 1,37 miliar. `CEK_PORSI_BERSAMA` = 0.
3. **Kanal lapis umum** = gabungan empat kanal kedua engine.

Uji ubah kasus 1 dan 2 mengubah aliran ini:
- kasus 1: porsi TBS sendiri PKS, porsi kanal, dan porsi bersama;
- kasus 2: harga transfer lewat biaya kebun, refaksi, skenario, dan porsi bersama yang tidak habis.

## Input lapis khusus
- Hidup: 57 dari 57 ASUMSI lapis khusus.
- Tidak diisi: AKTUAL (`CPO_SOUNDING`, `TBS_RESTAN_FISIK`).
- Engine tidak dipakai: nilai wajar, kemitraan plasma E4 (plasma sawit dibeli PKS sebagai bahan), culling dan afkir, blok pilihan E3.
- Tarif pool mengikuti kegiatan diisi: E4 listrik dan sanitasi per pokok-hari; E3 listrik, air, dan pemeliharaan mesin per jam mesin.

## Galat memo (mesin, tidak ditampilkan)
Ada 17 galat bagi nol, semuanya pos memo (celah yang sudah dikenal, pembagi tanpa penjaga):
- `L3 BIAYA_BIBIT_POKOK` di blok/bulan tanpa tanam: 11;
- `L3 HASIL_KG_HA` blok TBM (luas TM 0): 3;
- `L2.E4.FCR` blok TBM (tanpa pakan dan tanpa hasil): 3.

Tidak ada galat di baris laporan.

## Celah registry, mesin, dan pembangkit
**BARU (1):**
1. **`L3.PRD09.BEBAN_PANEN_ANGKUT` tidak memakai `L1.1.IDX_UPAH` dan `L1.17.SKEN_UPAH`.** Engine membukukan upah borongan lewat `L2.E4.UPAH_VARIABEL`, yang dikali indeks upah. Baris L3 ber-FSLI "Beban pokok – panen dan angkut" ini tidak.
   - Bukti Januari (kenaikan upah 5%): borongan menurut L3 = 1.642.343 × 4 + 10.212.642 × 11,379 = 122,8 juta.
   - Bagian borongan di `UPAH_VARIABEL` = 231,79 − (4.884 + 559) × 18.000 × 1,05 = 128,9 juta.
   - Selisih 6,1 juta. Baris ini hanya ringkasan di Unit Economics, tidak masuk laporan.

**Sudah dikenal dan mengenai paket ini:**
- Kuantitas transfer tidak ditautkan registry (sama dengan PRD-08 celah 2).
  - Porsi kanal PKS sendiri diisi = `BELI_UNIT[TBS kebun sendiri]` / `JUAL_P` dari jalan mesin sementara (Decimal 34 digit).
  - Bila berbeda (uji ubah kasus 1), `CEK_TRANSFER_TBS` menyala.
- `UMUR` E4 dihitung ulang untuk seluruh blok pada bulan ada pokok masuk. Blok TBM Februari berumur 365 + 14 hari, bukan 571 hari. Ini tafsiran K-21 PRD-07. Tidak berdampak angka karena TBM tidak diamortisasi.
- Cek pembanding aktual tidak nol di bulan BP dan tidak ditampilkan: `CEK_CPO_SOUNDING`, `CEK_TBS_PKS`, `CEK_TBM_TM`, `CEK_PAKAI_GL`, `CEK_MASSA`.
- `kerja/LINGKUP-L3-SISA.md`: tidak ada baris PRD-09. Baris L3 lintas engine sudah dicocokkan tangan dengan hasil mesin bulan Januari: `BEBAN_PANEN_ANGKUT`, `PENDAPATAN_USAHA`, `PERS_TBS`, `DA_CPO_KG`.
- Celah PRD-08 nomor 1 (luas dipakai dua kali) tidak terjadi di sini, karena `LUAS_BLOK` terpisah dari `LUAS_TANAM`.

## Berkas
- `skenario_prd09/tulis_masukan.py`
- `model/susunan_prd09.py`
- `model/uji_prd09.sh`
- `model/uji_ubah_prd09.py`

Berkas bersama tidak diubah.

## Belum selesai
- Kunci hitung tangan dan KEBIJAKAN.md bagian B–E untuk PRD-09.
- Lembar Ringkasan, Sensitivitas, dan Register Node; skenario 12 bulan.
- Nama sheet engine E4 bawaan (`Ternak Kebun`) belum disesuaikan untuk kebun.
- Keputusan pemilik atas celah baru nomor 1.
