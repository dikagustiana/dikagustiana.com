# CATATAN PAKET PRD-77 (dua engine: E3 + E5), data REKAAN tiga bulan

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya hanya: workbook `model/p77x.xlsx` sama dengan mesin sel demi sel (2196 dari 2196),
hitung ulang LibreOffice 0 galat (2781 rumus), cek neraca 0 dan jumlah cek 0 tiap bulan, dan 6 kasus ubah asumsi cocok penuh
(`model/uji_prd77.sh`, `model/uji_ubah_prd77.py`). Data: `skenario_prd77/tulis_masukan.py` → `masukan/`. Status: usulan. KEBIJAKAN.md masih
kerangka dari `siapkan_backtest.py`. Lapis umum disalin dari OPS-40 (baris tanpa kanal) lalu ditulis ulang sesuai skala; saldo laba pembuka =
penyeimbang; `tb_awal` berjumlah nol dan selaras `saldo_awal` (diperiksa skrip).

## Cerita bisnis rekaan
Produsen listrik swasta, satu entitas, satu pembeli tunggal, Januari–Maret 2027 (BP). Tanpa nama perusahaan, orang, merek, atau kota.
- **Pembangkitan (E3):** dua unit termal 50 MW bruto, pemakaian sendiri 8%, heat rate 0,0100 MMBtu/kWh bruto, bahan bakar utama dan
  bahan kimia penolong, abu sisa pembakaran dijual sebagai produk ikutan. Tanpa pendapatan (penjaga `CEK_E3_TANPA_PENDAPATAN` = 0).
- **Perjanjian jual beli tenaga listrik (E5 + blok konsesi):** kapasitas kontrak 90 MW (Rp400 rb/MW-jam, 60% dijamin → aset keuangan
  berbunga efektif 10,5%), energi Rp780/kWh berindeks (indeks tarif +1,5% Jan, indeks bahan bakar +3% Mar, porsi bahan bakar 75%),
  minimum ambil-atau-bayar 40 juta kWh, model CAMPURAN (hak 950 M diamortisasi 75% menurut energi, 25% garis lurus), konstruksi sistem
  tambahan 9 / 6 / 12 M margin 5%.
- Dispatch 55 / 38 / 57 juta kWh. Februari: overhaul 3 hari, permintaan di bawah minimum (kompensasi 1,57 M), utilisasi pembangkit 0,704 <
  normal 0,80 (beban menganggur 614 jt) dan okupansi perjanjian 0,615 < 0,75 (53 jt). Maret: derating 5 MW dan denda ketersediaan 1%.
- Pendapatan 63,4 / 46,4 / 68,4 M; laba bersih 6,38 / 3,80 / 7,15 M; kas 50,5 / 36,7 / 30,0 M (rekening koran 20,6 M Maret, dividen 10 M).

## Aliran antar-engine (semua hidup)
1. **Volume:** `L3.PRD77.KWH_DIMINTA` mengisi `L2.E3.VOL_JUAL` dan (lewat `PERMINTAAN_ENERGI`) `L2.E5.PERMINTAAN[energi]`: produksi E3 =
   energi terjual E5 = 55 / 38 / 57 juta kWh; `CEK_ENERGI_KAPASITAS` = 0.
2. **Hari henti:** `HARI_HENTI_OVERHAUL` (E5 `HARI_TUTUP`) masuk `HENTI_TOTAL_PCT` E3: 0,02 / 0,127 / 0,02.
3. **Biaya bersama lapis umum** dibagi 85% / 15%: diserap 1,48 / 1,58 / 1,63 M dan 0,26 / 0,28 / 0,29 M; `L1.9.CEK_SDM_BERSAMA` = 0.
4. **Kanal bersama** lapis umum (piutang, CKPN, PPN). Tidak ada penjualan internal (`PDPT_INTERNAL` = 0).
Uji ubah kasus 1–2 mengubah aliran ini (dispatch Feb/Mar, overhaul Mar, porsi bersama 80/20 dan 85/10 yang tidak utuh).

## Input lapis khusus
- Hidup: 62 dari 62 ASUMSI L3, semua diisi di lapis khusus (skrip memeriksa tidak ada sel engine yang diisi langsung padahal diisi L3).
- Tidak diisi: 8 AKTUAL (bulan BP); 8 CEK pembanding tidak dinilai dan tidak ditampilkan. `CEK_E3_TANPA_PENDAPATAN` nol statis, tidak tampil.
- Engine diisi langsung (tanpa pengisi L3): E3 jam orang, luas, produk ikutan abu, air baku, tarif pool mengikuti jam mesin, porsi variabel;
  E5 basis upah, jam orang/alat, luas, bahan dan energi kantor penagihan, pool dasar, tarif pool mengikuti kegiatan, porsi variabel.

## Galat memo
`L2.E3.MARGIN_PCT` bagi nol 3 sel (E3 tanpa pendapatan; kelas "pembagi tanpa penjaga di pos memo"). Tidak ada galat di baris laporan.
Cek neraca mesin ±1e−15 (sisa Decimal), workbook 0. Peringatan batas operasi (bukan cek hitungan): kapasitas "ditolak" 6.480 / 3.720 MW-jam
Feb / Mar karena overhaul dan derating (permintaan kapasitas = kapasitas terbukti penuh).

## Celah BARU (dengan bukti)
1. **Registry, `L3.PRD77.PERMINTAAN_KAPASITAS[c]` tanpa selektor kanal.** Permintaan kapasitas penuh disiarkan ke setiap kanal E5, termasuk
   kanal `konstruksi pembangkit` dari catatan registry; `TERJUAL` dibagi pro rata, jadi kapasitas terjual pembeli separuh. Bukti
   (`python3 -I tulis_masukan.py konstruksi`, dua kanal): `PERMINTAAN[kapasitas]` 66.960 MW-jam di kedua kanal, `TERJUAL` 33.480 masing-masing,
   `F_KAPASITAS` Januari 5.437.152.000 lawan 10.874.304.000 (satu kanal). **Jalan sementara (dicatat):** anggota kanal hanya pembeli;
   `PORSI_KANAL_KONSTRUKSI` diisi di kanal pembeli. Usul: `[t=kapasitas kontrak tersedia, c=pembeli...]` atau selektor kanal di masuk_ke.
2. **Registry, `LABA_KOTOR_KWH` dan `BIAYA_PER_KWH` (memo) memakai `L2.E5.IF_HPP` yang memuat beban konstruksi 9 / 6 / 12 M**, sedangkan
   `PDPT_USAHA` tanpa pendapatan konstruksi (dan tanpa bunga efektif bagian kapasitas dijamin). Laba kotor per kWh −61 / −90 / −95.
3. **Registry, denda ketersediaan hanya memotong bagian pendapatan.** `PENERIMAAN_KAPASITAS_DIJAMIN` = porsi dijamin × tarif dasar × indeks ×
   Σ TAGIH, tanpa `DENDA_KETERSEDIAAN_PCT`. Maret: denda 102.701.760 (1% × 10,27 M bagian pendapatan), penerimaan dijamin tetap
   15.405.264.000 (= 0,6 × 400.000 × 1,015 × 63.240). Perlu dikonfirmasi pemilik apakah denda perjanjian juga memotong bagian dijamin.
- **Pembangkit (bukan registry):** `susunan_multi` blok KONSESI menaruh aset keuangan konsesi (1,65 T) di aset lancar lain, berbeda dengan
  `E5.konsesi_luas` paket satu engine; dipindah ke aset tidak lancar secara lokal di `susunan_prd77.py` (jumlah aset tetap).
  Diperiksa (tugas pembangkit terpusat): registry menjumlah `SALDO_PIUT_KONS` lewat `L2.IF.ASET_OPS_LAIN` ke `L1.15.MK_ASET` (aset modal kerja,
  arus kas operasi), jadi letak aset lancar di `susunan_multi` mengikuti registry dan tidak diubah terpusat. Celah registry; tambalan lokal paket ini
  dibiarkan (membuangnya mengubah letak baris neraca). Keputusan pemilik: ikuti registry (buang tambalan) atau ubah registry.
- **Catatan uji:** kasus ubah 6 dengan DSO 45 memberi `L1.15.ARUS_KAS_BERSIH` Februari −3,8e−6 (Excel, float) lawan 0 (mesin, Decimal) saat kas
  di batas minimum dua bulan; di atas toleransi 1e−6. Pembanding tidak dilonggarkan; kasus memakai DSO 35.
Sudah dikenal, hanya dirujuk: dimensi ikutan E3 tanpa anggota memberi galat di jalur beban pokok (PRD-57; di sini abu diisi sebagai produk
ikutan); hari kerja untuk pos 24 jam (OPS-53; di sini `HARI_LIBUR` kosong); `OKUPANSI_TOTAL` menjumlah satuan berbeda (MW-jam + kWh,
OPS-43/48); `BUNGA_KAPITAL` atas seluruh hak (OPS-75); `INDEKS_KUMULATIF` belum dikenal `bangun_excel.py` (ditulis berantai di susunan);
pembagi tanpa penjaga di pos memo; cek pembanding aktual tidak dijaga status bulan. `LINGKUP-L3-SISA.md` tidak memuat PRD-77; huruf `t`
E5 di `HENTI_TOTAL_PCT` (baris E3) terbaca benar.

## Berkas
`skenario_prd77/tulis_masukan.py`; `model/susunan_prd77.py` (blok pilihan `E3.ASET_LAIN` dan `E5.KONSESI`, rekening cadangan utang sebagai baris
neraca, indeks berantai); `model/uji_prd77.sh`; `model/uji_ubah_prd77.py`. Berkas bersama tidak diubah.

## Belum selesai
- Kunci hitung tangan; KEBIJAKAN.md bagian B–E.
- Perbaikan celah 1–3 (keputusan pemilik: registry) dan penempatan aset keuangan konsesi di `susunan_multi`.
- Lembar Ringkasan, Sensitivitas, Register Node; skenario 12 bulan.
