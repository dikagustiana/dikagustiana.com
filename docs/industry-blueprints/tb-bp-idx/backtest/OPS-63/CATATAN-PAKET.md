# CATATAN PAKET OPS-63 (dua engine: E8 jam tertagih + E7 proyek), data REKAAN tiga bulan

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya: workbook `model/o63x.xlsx` sama dengan mesin sel demi sel (3120 dari 3120),
hitung ulang LibreOffice 0 galat (3653 rumus), cek neraca 0 dan jumlah cek 0 tiap bulan, 6 kasus ubah asumsi cocok penuh
(`model/uji_ops63.sh`, `model/uji_ubah_ops63.py`). Data: `skenario_ops63/tulis_masukan.py` → `masukan/` (jalankan dua kali, lihat aliran 1).
Status: usulan. KEBIJAKAN.md masih kerangka dari `siapkan_backtest.py`.

## Cerita bisnis rekaan
Perusahaan jasa TI, satu entitas, Januari–Maret 2027 (BP). Tanpa nama perusahaan, orang, merek, atau kota.
- **Konsultan (E8):** 130 orang langsung, 65% di jam tertagih (senior, menengah, junior) plus 3 konsultan lepas. Jam konsultasi T&M
  9.800 / 7.000 / 10.600 jam (Maret 200 jam ditolak), tarif 420 rb. Penjualan kembali perangkat keras (prinsipal 80%) dan lisensi
  (prinsipal 25%, sisanya agen: hanya selisih harga diakui). Aset pengembangan alat kerja internal (kapitalisasi 15% pool SDM tidak langsung dan staf).
- **Implementasi (E7):** proyek implementasi harga tetap 14 M (tanda tangan Oktober 2026, POC 23% → 47%), layanan terkelola berlangganan
  20 bulan × 350 jt (tanda tangan Januari 2027, uang muka langganan 15%). Item dalam hari orang; lisensi dan paket cloud proyek; lingkungan
  pengembangan (6 unit, 15–25% kapasitas cloud sewaan). VO pembangunan Maret, overhead tunda Maret, biaya transisi layanan Januari.
- Pendapatan 7,81 / 5,68 / 8,41 M; laba bersih 0,98 / −0,22 / 1,00 M (Februari pendek dan sepi, bonus dibayar); kas 8,09 / 2,95 / 2,00 M
  (Maret rekening koran 1,93 M: THR, dividen 1 M).
- **Kapasitas menganggur Februari di dua engine:** utilisasi konsultan 0,68 < normal 0,75 (beban 53,0 jt); lingkungan proyek 0,65 < 0,85 (81,9 jt).

## Aliran antar-engine (semua hidup)
1. **Penjualan internal jam konsultan ke proyek, dieliminasi:** `PORSI_INTERNAL_E8[jam orang (T&M)]` 10% → `L2.IF.PDPT_INTERNAL`
   387,1 / 276,5 / 410,8 jt, dikurangkan dari pendapatan, beban pokok, piutang, PPN, dan utang. Di proyek dicatat sebagai subkon item pembangunan
   dan integrasi (`PORSI_SUBKON_E7` 30/35/25%); `HARGA_SUBKON_E7` per bulan diisi = penjualan internal / (volume terpasang × porsi subkon),
   dibaca dari keluaran mesin putaran sebelumnya (celah 1). Peringatan `O63_SUBKON_INTERNAL` di sheet Cek = 0 tiap bulan.
2. **Biaya bersama lapis umum** dibagi 65% konsultan, 35% implementasi: diserap 2,29 / 2,32 / 2,33 M dan 1,23 / 1,25 / 1,25 M;
   `L1.9.CEK_SDM_BERSAMA` dan `CEK_PORSI_BERSAMA` = 0.
3. **Kanal bersama:** empat kanal sama di E8, E7, dan lapis umum (piutang, CKPN, DSO, PPN, komisi, kirim per kanal).
Uji ubah kasus 1 dan 2 mengubah aliran ini (porsi internal 15%, porsi subkon Feb 50%, porsi bersama 60/40 dan 65/30 tidak utuh,
proyek menjual 5% ke konsultan).

## Input lapis khusus
- Hidup: 87 dari 88 ASUMSI L3; `cek_masuk.py` (`/home/claude/kerja_ops63/`) memastikan 88 baris `masuk_ke` sampai ke sel engine.
- Tidak diisi: `PORSI_INTERNAL_E7` (proyek tidak menjual ke konsultan; tampil sebagai isian, diuji di kasus ubah 2); 9 baris AKTUAL (semua bulan BP),
  sehingga 9 CEK pembandingnya tidak ditampilkan (celah dikenal: tidak dijaga status bulan). `PEMILIK_PROYEK/LAYANAN` (teks) diisi di masukan, tidak tampil.
- Engine tanpa pengisi L3 yang diisi: E8 beban jual khusus, biaya lain, luas, tarif pool mengikuti kegiatan, porsi variabel pool;
  E7 basis upah, VO, overhead tunda, mobilisasi, tender, sewa lingkungan, tarif pool mengikuti kegiatan, porsi variabel pool, luas.
- Galat memo: tidak ada (`galat.csv` hanya 2 peringatan BERIKUT bulan terakhir).

## Celah BARU (dengan bukti)
1. **Registry: penjualan internal E8 tidak punya pasangan biaya di E7 (dan sebaliknya).** `PORSI_INTERNAL_E8/_E7` ada, tetapi tidak ada baris yang
   mengisi biaya pembeli (`HARGA_SUBKON`, `BIAYA_ENGINE_LAIN`, atau `HARGA_LOKAL` E7). Eliminasi registry (`L1.15.HPP = IF_HPP − PDPT_INTERNAL`,
   `UTANG_BAHAN = (IF_BELI − PDPT_INTERNAL) …`) menganggap biaya itu ada. Bukti (mesin, masukan tanpa baris `HARGA_SUBKON_E7`): beban pokok
   5.233 / 4.750 / 5.785 jt lawan 5.623 / 5.028 / 6.197 jt, laba kotor naik 34 / 111 / 250 jt, POC proyek 0,20/0,30/0,42 lawan 0,23/0,33/0,47,
   utang usaha turun 412 / 326 / 437 jt. Arah sebaliknya lebih buruk: E8 tidak punya baris pembelian jasa sama sekali, jadi penjualan proyek ke
   konsultan (kasus ubah 2) dieliminasi dari beban pokok dan utang tanpa biaya lawan. Di paket ini harga subkon diisi tangan dari hasil mesin;
   di uji ubah yang menggeser penjualan internal, peringatan `O63_SUBKON_INTERNAL` tidak nol (angka tetap cocok dengan mesin).
2. **Registry: pos lapis khusus tidak mengeliminasi penjualan antar-engine.** `FSLI_1` (jam), `PDPT_TOTAL_MEMO`, `HPP_TOTAL_MEMO`, dan `FSLI_5`
   (subkon) memuat penjualan/subkon internal. Bukti Januari: `FSLI_1+2+3+15` = 8.090.892.708 = Σ pendapatan engine sebelum eliminasi, sedangkan
   pendapatan laporan tanpa penagihan ulang dinas = 7.703.782.908; selisih 387.109.800 = `PDPT_INTERNAL`. `CEK_PDPT` (lawan GL konsolidasi) dan
   `CEK_SUBKON` (lawan faktur vendor, `FSLI_5` 443,0 jt, 387,1 jt di antaranya internal) akan selalu berselisih sebesar penjualan internal.
   Memo; ditampilkan di Unit Economics dengan judul "sebelum eliminasi antar-engine".
3. **Catatan desain:** penjualan kembali porsi agen hanya mengakui selisih harga sebagai pendapatan, dan piutang (`TAGIHAN`) dihitung dari
   pendapatan neto itu; tagihan bruto ke pelanggan dan utang ke prinsipal untuk porsi agen tidak tercatat (Januari perangkat 4 unit agen × 68 jt
   = 272 jt di luar neraca). Laba benar, neraca dan PPN keluaran bisa kurang saji bila faktur dibuat bruto.
Sudah dikenal, hanya dirujuk: orang langsung tidak dibagi per engine (`E8_HC_PERAN` 46 orang = tim proyek, peringatan; `CEK_JAM_ORANG` E7
memakai seluruh orang langsung; OPS-49 no. 3); upah konsultan lepas E8 (58,6 / 55,5 / 64,7 jt) ikut dibagi porsi bersama ke proyek (OPS-49 no. 2);
cek pembanding aktual tidak dijaga status bulan; akun pendapatan E7 bernama "jasa konstruksi". `LINGKUP-L3-SISA.md` tidak memuat OPS-63.

## Berkas
Skenario `skenario_ops63/tulis_masukan.py`; susunan `model/susunan_ops63.py`; uji `model/uji_ops63.sh`, `model/uji_ubah_ops63.py`;
pemeriksa `kerja_ops63/cek_masuk.py`. Berkas bersama tidak diubah. Regresi: PRD-04, OPS-46 (E7), OPS-54 (E8), PRD-47, OPS-49 cocok penuh.

## Belum selesai
- Kunci hitung tangan; KEBIJAKAN.md bagian B–E untuk E7, E8, OPS-63.
- Perbaikan celah 1–2 (keputusan pemilik; butuh baris registry yang mengisi biaya pembeli internal dan eliminasi di pos lapis khusus).
- Lembar Ringkasan, Sensitivitas, Register Node; skenario 12 bulan.
