# CATATAN PAKET PRD-04 (dua engine: E3 + E2)

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya: workbook `model/p04x.xlsx` sama dengan mesin sel demi sel (3915 dari 3915; sejak penanda rute Des 2026, sebelumnya 3912),
hitung ulang LibreOffice 0 galat, cek neraca dan jumlah cek 0 tiap bulan, dan 6 kasus ubah asumsi cocok penuh (`model/uji_prd04.sh`,
`model/uji_ubah_prd04.py`). Data REKAAN: `skenario_prd04/tulis_masukan.py` → `masukan/`. KEBIJAKAN.md masih kerangka dari `siapkan_backtest.py`.

## Cerita bisnis rekaan
Pabrik minuman dengan dua lini dalam satu entitas, satuan produk liter, Januari–Maret 2027 (BP):
- **Lini susu (E3, konversi rendemen):** susu pasteurisasi dan yoghurt; susu UHT dan kental. Susu segar dibayar per kg padatan
  (lemak + bahan kering tanpa lemak × berat jenis, dikurangi potongan mutu). Tahap: penerimaan dan standardisasi (krim terpisah jadi produk
  ikutan), perlakuan panas, pengisian, pengemasan.
- **Lini minuman nonsusu (E2, produksi diskret):** teh siap minum, sari buah, air minum dalam kemasan. Stasiun: pencampuran sirup, pengisian, pengemasan.
- Empat kanal dipakai bersama. Februari sepi, Maret ramai menjelang bulan puasa. Pendapatan 3,27 / 2,57 / 3,84 miliar; laba bersih 561 / 345 / 634 juta.
- Kapasitas: lini susu menganggur di Februari (utilisasi perlakuan panas 0,88 di bawah normal 0,90; beban menganggur 3,2 juta), shift tambahan
  perlakuan panas di Maret; lini minuman shift tambahan pengisian di Februari dan Maret.

## Aliran antar-engine (semua hidup, bukan nol)
1. **Penjualan internal yang dieliminasi:** 25% penjualan lini susu di kanal horeka dan institusi adalah susu UHT untuk lini minuman
   (`L2.E3.PORSI_INTERNAL[c=horeka dan institusi]`). `L2.IF.PDPT_INTERNAL` 82,2 / 57,5 / 91,8 juta dikurangkan dari pendapatan dan beban pokok
   (baris eliminasi di Laba Rugi), dari dasar piutang, dasar PPN keluaran, utang bahan, dan dasar PPN masukan (rumus lapis umum).
2. **Biaya bersama lapis umum** (SDM langsung, SDM pabrik, penyusutan pabrik) dibagi 55% lini susu, 45% lini minuman
   (`L3.PRD04.PORSI_BERSAMA_E3/_E2`): diserap 246 / 275 / 293 juta dan 201 / 225 / 240 juta; `L1.9.CEK_SDM_BERSAMA` = 0.
3. **Kanal bersama:** pengiriman, komisi, listing, piutang, dan CKPN per kanal di lapis umum membaca `L2.IF.*` jumlah kedua engine.
Cek REKON gabungan (pendapatan dan beban pokok laporan lawan `L2.IF.*` semua engine) 0 tiap bulan. Uji ubah kasus 1 dan 2 mengubah aliran ini (porsi internal 40% dan 10%, porsi bersama 60/40 dan 55/35 yang tidak habis).

## Celah registry dan mesin (dengan bukti)
1. **Baris lapis khusus E2 dibaca di lingkup E3 — SUDAH DIPERBAIKI DI MESIN (langkah 3b, MESIN.md §3.1).** Sebelumnya
   `HARGA_PO_E2, ONGKOS_E2, POTONGAN_E2, PORSI_POTONG_E2, SUSUT_TERIMA_E2` (m) dan `LOSS_ISI_E2, FLUSH_CIP_E2` (p) jatuh ke lingkup E3,
   sehingga `HARGA_LANDED_E2` dan `REJECT_ISI_E2` = 0 dan harga bahan E2 diisi sementara lewat `HARGA_USD`/`KURS`. Jalan sementara itu sudah
   dibuang: isian kembali di lapis khusus; `HARGA_LANDED_E2` gula 13.668 / 13.668 / 14.372, `REJECT_ISI_E2` teh 1,2%. Sisa baris yang masih
   salah lingkup di paket multi-engine lain: `kerja/LINGKUP-L3-SISA.md` (8 baris, PRD-15 dan PRD-20; PRD-04 tidak ada).
2. **Baris FSLI lapis khusus mencampur dua engine dalam satu baris.** `L3.PRD04.FSLI_1` = `JUMLAH_c(JUMLAH_p(E3...)) + JUMLAH_c(JUMLAH_p(E2...))`;
   mesin mengikat `p` ke satu lingkup per baris (E3), jadi suku E2 = 0. Bukti: FSLI_1 Januari 1.681.013.000 = penjualan E3 saja
   (704.326.400 + 976.686.600); penjualan E2 1.590.411.600 tidak ikut. Sama untuk FSLI_2 sampai FSLI_8. Baris FSLI tidak ditampilkan di workbook.
3. **Sisi pembeli penjualan internal tidak dimodelkan.** Tidak ada kanal transfer internal di DIMENSI kanal L3 dan tidak ada bahan E2 yang
   menerima susu dari E3, padahal eliminasi `L1.15.HPP = IF_HPP − PDPT_INTERNAL` dan `UTANG_BAHAN/PPN_MASUKAN = (IF_BELI − PDPT_INTERNAL)`
   menganggap pembelian internal sudah ada di beban pokok dan pembelian engine pembeli. Akibat di rekaan ini: laba kotor gabungan lebih tinggi
   sebesar penjualan internal, utang bahan dan PPN masukan lebih rendah sebesarnya (dikali tarif). Butuh baris registry yang menautkan
   `IF_PDPT_INTERNAL` ke pembelian engine pembeli.
4. Cek pembanding aktual (`CEK_PDPT_E2/E3`, `CEK_STOK_E2`, `CEK_LITER_BAGUS_E3`) tidak nol di bulan BP karena isian aktual kosong (celah yang
   sudah dikenal: tidak dijaga status bulan); tidak ditampilkan. `CEK_PADATAN` (memo) −677 / −577 / −799 kg karena padatan produk rekaan tidak
   disetel menutup neraca padatan; tidak ditampilkan.
5. Pembagi tanpa penjaga di pos memo (`*_UNIT_E2/E3` dibagi volume produksi): sudah dikenal; tidak ada galat di skenario ini (galat.csv hanya 7 peringatan BERIKUT).

## Input lapis khusus
Dihidupkan: semua input lapis khusus E3 dan E2 yang punya pengisi atau dirujuk, kecuali isian AKTUAL.
Juga diisi meski hanya dipakai cek memo: `PADATAN_PRODUK`, `PADATAN_KRIM`, `PADATAN_SUSUT`, `ISI_UNIT_E3`, `UMUR_SIMPAN_E3`.

## Pengganjal dicabut (Des 2026)
Sumber: `kerja/PENJAGA-PEMBAGI.md` bagian 4 (tidak ada butir PRD-04), `kerja/RUTE-PRODUK.md` bagian 5 (tidak ada butir bernomor; hitungan
sel calon arus semu PRD-04 = 1), dan catatan paket ini (tidak ada pengganjal tertulis).
- **Dicabut (1): arus semu air minum dalam kemasan di pencampuran sirup.** Dulu AMDK masuk stasiun itu tanpa jam mesin dan jam orang (jalan
  sementara: jam dibiarkan kosong). Kini `L2.E2.TIDAK_LEWAT[p=air minum dalam kemasan, s=pencampuran sirup] = YA` (`TIDAK_LEWAT2` di
  `skenario_prd04/tulis_masukan.py`). Jam AMDK di stasiun itu tetap tidak diisi. Tidak ada penempatan yang dipaksa: borongan memang di
  pengemasan minuman, pencampuran sirup basis BULANAN, tidak ada reject atau uap AMDK di sana.
- **Dibiarkan (0).** Bukan pengganjal, tetap diisi: `KONSENTRAT_E2` AMDK 0,0001 (mineral, bahan nyata); `PADATAN_*`, `ISI_UNIT_E3`,
  `UMUR_SIMPAN_E3` (hanya cek memo, bukan pembagi). Lini susu: kedua produk melewati keempat tahap, tidak ada rendemen satu.
- **Dikembalikan (0).**
- Pengaruh (mesin, masukan lama ke `/tmp/cabut04/lama` lawan masukan baru): 15 sel berubah, semuanya baris blok rute AMDK di
  pencampuran sirup (`TIDAK_LEWAT` kosong → YA, `LEWAT` 1 → 0, `INPUT_STASIUN`/`OUTPUT_STASIUN` 191.770 / 196.164 / 223.349 → 0) dan
  `CEK_KAP_UNIT[pencampuran sirup]` −33.116 / −79.903 / −91.050 → 0 (cek kapasitas unit negatif semu tertutup). Laba bersih 561.246.282 /
  344.763.364 / 633.806.103 dan jumlah aset 11.376.725.112 / 12.753.518.725 / 13.001.683.273 sama persis sebelum dan sesudah.
  Cek neraca 0 tiap bulan; galat.csv tetap 7 peringatan BERIKUT.
- Bukti workbook: `bash model/uji_prd04.sh` 0 galat rumus dari 4079 rumus, Excel lawan mesin 3915 dari 3915 (tiga sel penanda rute baru,
  tampil di Asumsi Minuman), cek neraca dan jumlah cek 0; `python3 model/uji_ubah_prd04.py` 6 dari 6 cocok penuh (kasus 2 tetap jumlah cek
  tidak nol karena porsi bersama sengaja tidak habis). `model/susunan_prd04.py` dan `uji_ubah_prd04.py` tidak diubah (penanda tampil lewat
  `susunan_e2.TEKS_HIDUP`).
- Catatan alat: `DAFTAR-INPUT.csv` paket ini dibuat sebelum rute produk dan belum memuat `L2.E2.TIDAK_LEWAT`; `tulis_masukan.py` kini
  membaca baris ASUMSI yang belum ada di daftar itu dari registry `paket/` (pemeriksaan dimensi dan tipe tetap). Pembaruan DAFTAR-INPUT
  (`alat/siapkan_backtest.py`) di luar paket kerja ini.

## Belum selesai
- Kunci hitung tangan dan KEBIJAKAN.md bagian B–E, O, P untuk PRD-04.
- Lembar Ringkasan, Sensitivitas, Register Node; skenario 12 bulan.
- Perbaikan celah 2–3 (keputusan pemilik: mesin atau registry).
