# SELISIH PRD-03: diagnosis back test (mesin vs KUNCI)

Bahan: `paket/` (registry L1, L2-E2, L2-IF, L3-PRD-03), `masukan/`, `KUNCI.md`, `kunci.csv`, `KEBIJAKAN.md`, `TEMUAN-KEBIJAKAN.md`, `keluaran/` (galat.csv, tb_rekon.csv), `/home/claude/mesin/hitung.py`.
Registry, skrip `alat/`, mesin, KUNCI, dan masukan asli **tidak diubah**. Semua perbaikan diterapkan di salinan `/home/claude/diag03/` (paket dan mesin), dengan masukan dan kunci asli.

Konvensi: selisih = model − kunci (Rp). "Dijelaskan per akar" = perubahan nilai model ketika perbaikan akar itu dicabut kembali (tanda sama dengan selisih), dihitung berurutan C-01 → A-03 → A-01 → A-02. Urutan A-01/A-02 dibalik pun memberi angka yang sama (interaksi maksimum 0,00 Rp), jadi atribusi tidak bergantung urutan. Sisa per pos ≤ 0,48 Rp (pembulatan kunci.csv ke rupiah).

## 1. Hasil

| Tahap (salinan) | Perbaikan aktif | Cocok dari 201 |
|---|---|---:|
| s0 | tanpa perbaikan (= hasil asli) | 88 |
| s1 | C-01 (tb_akhir dari SALDO) | 107 |
| s2 | C-01 + A-03 (amortisasi saldo pembuka prepaid) | 113 |
| s3 | C-01 + A-03 + A-01 (titik pakai bahan) | 144 |
| s4 | C-01 + A-03 + A-01 + A-02 (upah langsung terlusur) | **201** |
| s5 / `diag03/PRD-03` | s4 + D-01 (selektor `label` diganti saringan kelompok, memo) | **201**, galat.csv tanpa peringatan `label` |
| s6 | registry A-01..A-03 + D-01 dengan mesin asli (tanpa C-01) | 171 (30 sisa = semua pos AKUN akar C-01) |

Jalankan ulang bukti: `cd /home/claude/diag03/PRD-03 && python3 -I ../mesin/hitung.py paket masukan keluaran && python3 -I ../bandingkan.py .` → `HASIL: 201 cocok, 0 tidak cocok dari 201 pos`. CEK_NERACA tetap ≈ 0 (≤ 1e-18) tiap bulan. Uji unit mesin salinan (`diag03/mesin/uji/uji_mesin.py`): 112/112 lulus.

Jumlah akar per kelas: **A = 3** (A-01, A-02, A-03), **B = 0**, **C = 1** (C-01), **D = 2** (D-01, D-02; keduanya 0 Rp pada pos kunci), **E = 0**. Tidak ada angka KUNCI yang salah: setelah A dan C diterapkan semua 201 pos cocok ≤ 1 Rp, sehingga `patch/kunci-pengganti.csv` kosong.

## 2. Keabsahan perbandingan pos AKUN:*

Mesin menyusun `tb_akhir` untuk akun yang punya baris ARUS sebagai `tb_awal + Σ ARUS berakun` (KONTRAK butir 9). Registry bukan pembukuan berpasangan: untuk banyak akun neraca hanya **satu kaki** jurnal yang berakun, kaki lawannya diakunkan ke akun beban/pendapatan atau tidak berakun sama sekali. Akibatnya `tb_akhir` tidak bermakna untuk akun berikut (bukti: `keluaran/tb_rekon.csv`, kolom `beda`):

| Akun | Kaki yang berakun ke akun ini | Kaki yang hilang | Beda ARUS vs SALDO Feb |
|---|---|---|---:|
| KAS | HASIL_JUAL, EFEK_KURS_KAS | semua arus kas lain (tidak berakun) | 21.754.946,81 |
| PERS_JADI | BIAYA_SELESAI (masuk) | HPP dan afkir keluar (ke akun beban HPP/AFKIR) | 649.331.162,08 |
| AKUM | AKUM_LEPAS | penyusutan (ke akun beban PENY) | −18.000.000 |
| UTANG_THR, UTANG_BONUS | BAYAR_THR/BONUS | akrual (ke akun beban THR/BONUS) | −24.045.000 masing-masing |
| LIAB_IMBALAN | BAYAR_PESANGON, UKUR_ULANG | beban imbalan (ke akun beban) | −6.000.000 |
| PREPAID | PREPAID_BAYAR | amortisasi (ke akun beban) | 2.000.000 |
| ADP | CAPEX | pemindahan ke harga perolehan (RIL berakun ASET_TETAP) | 150.000.000 |
| ROU, LIAB_SEWA | ROU_TAMBAH; BAYAR_SEWA | penyusutan hak guna; pengakuan awal dan bunga liabilitas | 8.939.925; −214.558.211 |
| UTANG_PPH | BAYAR_PPH29 | beban pajak kini (ke akun beban PAJAK_KINI) | −26.283.015 |

Kesimpulan: perbandingan AKUN:* sah hanya bila tb_akhir akun neraca dibaca dari baris SALDO berakunnya. Untuk akun yang sudah lengkap kedua kakinya (UTANG_PPN: keluaran dan setoran; PPN_MASUK, PPH25: akun ARUS murni) cara lama memberi angka yang sama dengan konvensi KUNCI T-02 (PPN/PPh bruto per akun). Perbaikan C-01 menggabungkan keduanya (lihat tabel akar). Pos AKUN yang tersisa sesudah C-01 hanya mewarisi akar ekonomi A-01/A-02/A-03, persis sama dengan pos L1 padanannya.

Catatan di luar kunci (tidak menimbulkan selisih, tidak diperbaiki): TB keseluruhan tidak seimbang. Jumlah tb_akhir Jan: asli 595.210.145,66; sesudah C-01 80.977.734,75, dan seluruh sisa itu ada di blok akun laba rugi (beban 684.564.046,50, pendapatan −603.586.311,75), karena unsur biaya produksi diakunkan menurut sifat (gaji, overhead, energi, penyusutan) **dan** lagi lewat HPP/AFKIR/IDLE, serta SALDO_LABA (SALDO) sudah memuat laba berjalan. Akun neraca sesudah C-01 saling seimbang (0,00). Bila AKUN laba rugi atau SALDO_LABA kelak dimasukkan ke kunci, perlu pemetaan akun biaya produksi ke persediaan (atau TB per fungsi) dan SALDO_LABA = SALDO − laba YTD.

## 3. Tabel akar

| Kode | Kelas | Id / lokasi | Penjelasan | Perbaikan (diuji di salinan) | Pos dan rupiah yang dijelaskan |
|---|---|---|---|---|---|
| A-01 | A (T-01, TINGGI) | `L2.E2.PAKAI_STD` = `INPUT_UNIT[p] * RESEP[p,m] * (1 − REWORK_PCT[p])`; pengisi `L3.PRD03.MINYAK_PAK`, `KEMASAN_PAK` (→ `RESEP[m=minyak goreng / kemasan primer]`), karton di `RESEP`; `L3.PRD03.REWORK` | Semua bahan dihitung dari unit masuk stasiun pertama dan dikurangi rework. Menurut K-25 hanya ADONAN memakai basis itu; MINYAK memakai unit keluar oven tanpa rework, KEMASAN memakai pak bagus tanpa rework. Kemasan membengkak 1/((1−reject oven)(1−reject kemas))×(1−rework) dan minyak 1/(1−reject oven)×(1−rework). Jan: minyak +12,80 kg, kemasan primer +2.225,10 lembar, karton +76,85 → pembelian +2.650.727,71 | E2 generik: baris baru `L2.E2.BASIS_PAKAI[m]` (MASUK/PROSES/BAGUS, kosong = MASUK sehingga paket lain tidak berubah) dan `L2.E2.STASIUN_PROSES[s]`; `PAKAI_STD = RESEP[p,m] * JIKA(SAMA(BASIS_PAKAI[m], BAGUS), VOL_PROD[p], JIKA(SAMA(BASIS_PAKAI[m], PROSES), JUMLAH_s(OUTPUT_STASIUN[p,s: STASIUN_PROSES=YA]), INPUT_UNIT[p] * (1 − REWORK_PCT[p])))`. L3 baru: `L3.PRD03.BASIS_PAKAI` (dari KELOMPOK_BAHAN) dan `L3.PRD03.STASIUN_GORENG` (= YA → `STASIUN_PROSES[s=oven]`). Rinci: `patch/registry-baris-diubah.csv` | 88 pos (28 Jan, 30 Feb, 30 Mar). Jan: HPP 1.325.970,50; PPN masukan 262.422,04; persediaan bahan 974.680,42; WIP 86.796,08; barang jadi 263.280,71; utang usaha +2.819.177,18 (AKUN:UTANG_USAHA −2.819.177,18, bertanda kredit); PPh −291.713,51; laba −1.034.256,99; kas −93.972,57. Feb: kas −2.501.248,33. Mar: revolver +4.616.635,32 (kas dipatok di kas minimum) |
| A-02 | A (T-02, SEDANG) | `L2.E2.UPAH_PRODUK` = `(BIAYA_SDM[k=LANGSUNG] * PORSI_BERSAMA) * JAM_ORANG_P[p] / JUMLAH_p(JAM_ORANG_P)`; `L2.E2.UPAH_VAR_PRODUK` sama | Upah borongan (per pak keluar kemas) dan upah jam (jam orang oven) digabung dengan gaji bulanan lalu dibagi jam orang semua stasiun. K-33: borongan dan upah jam ditelusuri langsung; hanya bagian bulanan (gaji+lembur, THR, bonus, BPJS LANGSUNG) dialokasi menurut jam orang. Total sama; Jan roti −126.409,55, makanan ringan +126.409,55. Karena hari WIP/stok berbeda per produk, saldo persediaan dan HPP bergeser | `UPAH_VAR_PRODUK = (JUMLAH_s(INPUT_STASIUN[p,s: BASIS_UPAH=JAM] * JAM_ORANG_UNIT[p,s]) * TARIF_JAM_HARIAN + JUMLAH_s(OUTPUT_STASIUN[p,s: BASIS_UPAH=BORONG] * TARIF_BORONG[s])) * IDX_UPAH * (1 + SKEN_UPAH)`; `UPAH_PRODUK = UPAH_VAR_PRODUK[p] + ((BIAYA_SDM[k=LANGSUNG] − UPAH_HARIAN[k=LANGSUNG]) * PORSI_BERSAMA) * JAM_ORANG_P[p] / JUMLAH_p(JAM_ORANG_P[p])`. Di sumber: `bangun_registry.py:489-490` dan pengecualian di `tambal_engine.py:34-41` | 57 pos (19 per bulan), tidak ada di kas. Jan: HPP −20.836,41; WIP 4.077,73; barang jadi 16.758,68; PPh 4.584,01; laba 16.252,40 |
| A-03 | A (T-03, TINGGI) | `L1.12.PREPAID_AMORT` = `GARIS_LURUS(PREPAID_BAYAR, MASA_MANFAAT, PERIODE)` | Mesin menafsirkan GARIS_LURUS mode kohort (konvolusi) dengan benar, tetapi rumus tidak pernah mengamortisasi saldo pembuka (Rp 6 jt) dan tidak ada input sisa masanya. K-65: saldo pembuka diamortisasi selama MASA_MANFAAT mulai Januari = 500.000/bulan | Baris baru `L1.12.SISA_MASA_AWAL` (ASUMSI, kosong = MASA_MANFAAT), `MASA_AWAL_EF`, `PREPAID_AMORT_AWAL` (MIN(sisa, saldo pembuka ÷ masa), berhenti saat sisa habis), `PREPAID_SISA_AWAL`; `PREPAID_AMORT = GARIS_LURUS(...) + PREPAID_AMORT_AWAL`. Sumber: `bangun_registry.py:229-231` | 51 pos (17 per bulan). Beban umum −500.000/bulan; prepaid +500.000 kumulatif (Jan 0,5 jt, Feb 1,0 jt, Mar 1,5 jt); PPh +110.000/bulan; laba +390.000/bulan; tidak ada di kas |
| C-01 | C | `hitung.py` `tb_alami()` (dan `tulis()` lewat fungsi itu) | `tb_akhir = tb_awal + Σ ARUS` untuk akun yang punya baris ARUS, padahal kaki lawan tidak berakun (bagian 2). Hasil: KAS tetap 300 jt, PERS_JADI menumpuk biaya selesai tanpa pengurang, utang THR/bonus/imbalan tanpa akrual, AKUM tanpa penyusutan, ADP tanpa pemindahan, ROU/LIAB_SEWA tanpa pengakuan awal, UTANG_PPH tanpa beban pajak | Akun neraca (aset, liabilitas, ekuitas) yang punya baris SALDO berakun dibaca dari Σ baris SALDO. Bila rumus SALDO itu menetto ARUS milik akun neraca lain yang **tidak** punya baris SALDO (SALDO_PPN − PPN_MASUKAN; UTANG_PPH − PPH25), saldo akun lawan itu ditambahkan kembali sehingga TB menyajikan bruto per akun (konvensi KUNCI T-02). Akun laba rugi dan akun tanpa SALDO tetap `tb_awal + Σ ARUS`. Diff: `patch/C01-mesin-tb_akhir.diff`. KONTRAK butir 9 dan MESIN.md §6 perlu diubah sesuai | 30 pos AKUN (8 Jan, 11 Feb, 11 Mar), seluruhnya atau bagian non-ekonominya. Jan: KAS 46.547.976,39; PERS_JADI 327.733.290,06; UTANG_PPH 23.161.190,77; UTANG_THR 12.022.500; UTANG_BONUS 12.022.500; AKUM 8.000.000; LIAB_IMBALAN 3.000.000; PREPAID 1.000.000. Feb/Mar tambah ADP 150 jt, ROU, LIAB_SEWA |
| D-01 | D (0 Rp) | `L3.PRD03.KEMAS_PAK_RP` merujuk `BIAYA_BAHAN[p,m=label]`; anggota.csv tidak memuat `label` (peringatan galat.csv) | Skenario tidak punya bahan label, registry mengeja anggota literal. Hanya memo per pak, tidak masuk kunci. Menambah anggota `label` ke masukan **tidak** dianjurkan: tanpa stok dan pembelian, `L2.E2.HARGA_RATA[label]` = 0/0 → galat yang merambat ke HPP (T-17) | Registry (salinan): `KEMAS_PAK_RP = JUMLAH_m(BIAYA_BAHAN[p,m: L3.PRD03.KELOMPOK_BAHAN=KEMASAN]) / VOL_PROD[p]`; peringatan hilang, nilai Jan roti 702,04, makanan ringan 616,81 Rp/pak | 0 pos |
| D-02 | D (0 Rp) | `L2.E2.KAP_JAM`, `ORANG_PER_LINI`, `HC_HARIAN`, `L3.PRD03.UMUR_SIMPAN` tidak diisi | CEK_KAP_UNIT, CEK_JAM_ORANG, dan CEK_UMUR negatif di semua bulan (24 sel CEK dinilai, sama sebelum dan sesudah perbaikan). K-20 menyebut input ini hanya pembanding, jadi laporan tidak terpengaruh | Isi di skenario berikut agar CEK bisa dinilai | 0 pos |

Tidak menimbulkan selisih di skenario ini (diperiksa): T-04 (saldo_awal HARGA/AKUM sama dengan HARGA_AWAL/AKUM_AWAL; pelepasan Maret dan laba 10 jt cocok), T-05 (SALDO_PPN dan UTANG_PPH positif di semua bulan), T-06 NILAI_KINI di muka (LIAB_SEWA, bunga sewa cocok), T-07 penyusutan (PENY_TOTAL cocok), T-08 AWAL subtotal (AK_OPERASI Jan habis dijelaskan A-01), T-09 BERIKUT bulan terakhir, T-11, T-12, T-13, T-14 (atribut isian = anggota.csv, tanpa peringatan).

## 4. Rantai turunan per akar (Januari, lalu Februari dan Maret)

**A-01.** Pemakaian unit lebih (Jan: minyak 620,80 vs 608,00 kg; kemasan primer 57.020,39 vs 54.795,29; karton 2.150,69 vs 2.073,84) → target stok bahan dan pembelian naik (BELI_RP +2.650.727,71) → PPN masukan +262.422,04 → SALDO_PPN −262.422 (Jan) → SETOR_PPN Feb −262.422 → utang usaha +2.819.177,18 → harga rata-rata dan pakai Rp naik → biaya bahan per produk → WIP +86.796,08, barang jadi +263.280,71, HPP +1.325.970,50 → laba kotor, EBIT, EBITDA, LSP −1.325.970,50 → PPh −291.713,51 (22%) → laba bersih −1.034.256,99 → saldo laba, ekuitas → MK_ASET +1.324.757,21 dan MK_LIAB +2.265.041,63 terhadap kunci → arus kas operasi −93.972,57 → kas Jan −93.972,57; Feb kas −2.501.248,33; Mar kas sebelum revolver di bawah minimum → penarikan revolver +4.616.635,32 (AK_PENDANAAN, UTANG_BANK, TOTAL_LIAB) dan kas akhir tetap 150 jt.

**A-02.** Pembagian upah langsung per produk bergeser (Jan roti −126.409,55, makanan ringan +126.409,55) → makanan ringan (hari WIP 2, hari stok 10) menahan lebih banyak biaya di persediaan → WIP +4.077,73, barang jadi +16.758,68, HPP −20.836,41 → PPh +4.584,01 → laba +16.252,40. Tanpa dampak kas atau PPN.

**A-03.** Amortisasi 1.000.000 vs 1.500.000 → beban umum −500.000/bulan → EBIT/LSP +500.000 → PPh +110.000 → laba +390.000/bulan → saldo laba kumulatif (+390.000, +780.000, +1.170.000), prepaid +500.000 kumulatif di MK_ASET dan TOTAL_ASET, utang PPh kumulatif. Kas tidak berubah (penambahan aset prepaid menetralkan laba di arus kas operasi).

**C-01.** Murni penyusunan TB; tidak memengaruhi hasil.csv. Sesudah C-01, pos AKUN mewarisi akar A di atas dengan angka yang sama dengan pos L1 padanannya (mis. AKUN:PPN_MASUK = Σ PPN masukan, AKUN:UTANG_PPH = −(awal + Σ beban pajak kini)).

## 5. Perbaikan model yang wajib

1. A-01 (T-01) `L2.E2.PAKAI_STD` dan dua baris atribut E2 + dua pengisi L3: terbesar, menyentuh pembelian, PPN, utang, persediaan, HPP, pajak, dan kas.
2. A-03 (T-03) amortisasi saldo pembuka biaya dibayar di muka, plus input sisa masa.
3. A-02 (T-02) upah langsung terlusur. Total tetap, tetapi saldo persediaan dan HPP bergeser; di sumber perlu juga pengecualian di `tambal_engine.py` agar PORSI_BERSAMA membungkus selisih (BIAYA_SDM − UPAH_HARIAN), bukan BIAYA_SDM saja.
4. C-01 mesin tb_akhir (wajib agar pos AKUN:* bisa dipakai), dengan perubahan teks KONTRAK butir 9: "akun neraca yang punya baris SALDO berakun = Σ SALDO (bruto per akun bila SALDO menetto akun ARUS lain); akun lain = tb_awal + Σ ARUS".
5. Disarankan: D-01 (KEMAS_PAK_RP lewat saringan kelompok, bukan anggota literal).

## 6. Berkas patch (`/home/claude/diag03/patch/`)
- `registry-baris-diubah.csv`: akar, berkas paket, id, aksi, rumus lama, rumus baru, skrip sumber di `/home/claude/alat` (`bangun_registry.py` baris 229-231, 455-458, 489-490, 525, 552; `tambal_engine.py` 34-41).
- `terapkan_registry.py`: penerap patch registry ke salinan paket (`python3 -I terapkan_registry.py <paket> A01,A02,A03,A04`).
- `C01-mesin-tb_akhir.diff`: diff `hitung.py`.
- `kunci-pengganti.csv`: kosong (tidak ada salah kunci).
- Atribusi lengkap per pos per akar: `/home/claude/diag03/atribusi.csv`; banding per tahap: `/home/claude/diag03/tahap/s*/banding.csv`.

## 7. Daftar per pos (113 pos tidak cocok di hasil asli)

| Pos | Periode | Selisih (model − kunci) | Dijelaskan per akar (Rp) | Sisa |
|---|---|---:|---|---:|
| L1.13.PPH_YTD | 2027-01 | −177.129,23 | A-03 110.000,00; A-01 −291.713,51; A-02 4.584,01 | 0,27 |
| L1.13.PPH | 2027-01 | −177.129,23 | A-03 110.000,00; A-01 −291.713,51; A-02 4.584,01 | 0,27 |
| L1.13.UTANG_PPH | 2027-01 | −177.129,23 | A-03 110.000,00; A-01 −291.713,51; A-02 4.584,01 | 0,27 |
| L1.13.PPN_MASUKAN | 2027-01 | 262.422,15 | A-01 262.422,04 | 0,10 |
| L1.13.SALDO_PPN | 2027-01 | −262.422,35 | A-01 −262.422,04 | −0,31 |
| L1.13.SALDO_LABA | 2027-01 | −628.004,89 | A-03 390.000,00; A-01 −1.034.256,99; A-02 16.252,40 | −0,30 |
| L1.15.HPP | 2027-01 | 1.305.133,75 | A-01 1.325.970,50; A-02 −20.836,41 | −0,34 |
| L1.15.LABA_KOTOR | 2027-01 | −1.305.134,00 | A-01 −1.325.970,50; A-02 20.836,41 | 0,09 |
| L1.15.BEBAN_UMUM | 2027-01 | −500.000,00 | A-03 −500.000,00 | 0,00 |
| L1.15.EBIT | 2027-01 | −805.134,12 | A-03 500.000,00; A-01 −1.325.970,50; A-02 20.836,41 | −0,03 |
| L1.15.EBITDA | 2027-01 | −805.134,12 | A-03 500.000,00; A-01 −1.325.970,50; A-02 20.836,41 | −0,03 |
| L1.15.LSP | 2027-01 | −805.134,12 | A-03 500.000,00; A-01 −1.325.970,50; A-02 20.836,41 | −0,03 |
| L1.15.LABA_BERSIH | 2027-01 | −628.004,89 | A-03 390.000,00; A-01 −1.034.256,99; A-02 16.252,40 | −0,30 |
| L1.15.LABA_KOMPREHENSIF | 2027-01 | −628.004,89 | A-03 390.000,00; A-01 −1.034.256,99; A-02 16.252,40 | −0,30 |
| L1.15.KAS | 2027-01 | −93.972,39 | A-01 −93.972,57 | 0,19 |
| L1.15.MK_ASET | 2027-01 | 1.845.593,69 | A-03 500.000,00; A-01 1.324.757,21; A-02 20.836,41 | 0,07 |
| L1.15.MK_LIAB | 2027-01 | 2.379.625,20 | A-03 110.000,00; A-01 2.265.041,63; A-02 4.584,01 | −0,44 |
| L1.15.TOTAL_ASET | 2027-01 | 1.751.621,30 | A-03 500.000,00; A-01 1.230.784,64; A-02 20.836,41 | 0,25 |
| L1.15.TOTAL_LIAB | 2027-01 | 2.379.625,20 | A-03 110.000,00; A-01 2.265.041,63; A-02 4.584,01 | −0,44 |
| L1.15.EKUITAS | 2027-01 | −628.004,89 | A-03 390.000,00; A-01 −1.034.256,99; A-02 16.252,40 | −0,30 |
| L1.15.AK_OPERASI | 2027-01 | −93.972,39 | A-01 −93.972,57 | 0,19 |
| L1.15.ARUS_KAS_BERSIH | 2027-01 | −93.972,39 | A-01 −93.972,57 | 0,19 |
| AKUN:KAS | 2027-01 | 46.454.004,00 | C-01 46.547.976,39; A-01 −93.972,57 | 0,19 |
| AKUN:PERS_BAHAN | 2027-01 | 974.680,68 | A-01 974.680,42 | 0,26 |
| AKUN:PERS_WIP | 2027-01 | 90.873,52 | A-01 86.796,08; A-02 4.077,73 | −0,29 |
| AKUN:PERS_JADI | 2027-01 | 328.013.329,25 | C-01 327.733.290,06; A-01 263.280,71; A-02 16.758,68 | −0,20 |
| AKUN:AKUM | 2027-01 | 8.000.000,00 | C-01 8.000.000,00 | 0,00 |
| AKUN:PREPAID | 2027-01 | 1.500.000,00 | C-01 1.000.000,00; A-03 500.000,00 | 0,00 |
| AKUN:UTANG_USAHA | 2027-01 | −2.819.177,17 | A-01 −2.819.177,18 | 0,01 |
| AKUN:UTANG_THR | 2027-01 | 12.022.500,00 | C-01 12.022.500,00 | 0,00 |
| AKUN:UTANG_BONUS | 2027-01 | 12.022.500,00 | C-01 12.022.500,00 | 0,00 |
| AKUN:LIAB_IMBALAN | 2027-01 | 3.000.000,00 | C-01 3.000.000,00 | 0,00 |
| AKUN:PPN_MASUK | 2027-01 | 262.422,15 | A-01 262.422,04 | 0,10 |
| AKUN:UTANG_PPH | 2027-01 | 23.338.320,00 | C-01 23.161.190,77; A-03 −110.000,00; A-01 291.713,51; A-02 −4.584,01 | −0,27 |
| L1.13.PPH_YTD | 2027-02 | −389.007,65 | A-03 220.000,00; A-01 −616.660,58; A-02 7.652,73 | 0,20 |
| L1.13.PPH | 2027-02 | −211.878,43 | A-03 110.000,00; A-01 −324.947,07; A-02 3.068,72 | −0,08 |
| L1.13.UTANG_PPH | 2027-02 | −389.007,65 | A-03 220.000,00; A-01 −616.660,58; A-02 7.652,73 | 0,20 |
| L1.13.PPN_MASUKAN | 2027-02 | 188.515,17 | A-01 188.515,40 | −0,23 |
| L1.13.SETOR_PPN | 2027-02 | −262.422,35 | A-01 −262.422,04 | −0,31 |
| L1.13.SALDO_PPN | 2027-02 | −188.515,79 | A-01 −188.515,40 | −0,39 |
| L1.13.SALDO_LABA | 2027-02 | −1.379.209,32 | A-03 780.000,00; A-01 −2.186.342,07; A-02 27.132,41 | 0,33 |
| L1.15.HPP | 2027-02 | 1.463.083,03 | A-01 1.477.032,15; A-02 −13.948,74 | −0,39 |
| L1.15.LABA_KOTOR | 2027-02 | −1.463.083,32 | A-01 −1.477.032,15; A-02 13.948,74 | 0,10 |
| L1.15.BEBAN_UMUM | 2027-02 | −500.000,00 | A-03 −500.000,00 | 0,00 |
| L1.15.EBIT | 2027-02 | −963.083,86 | A-03 500.000,00; A-01 −1.477.032,15; A-02 13.948,74 | −0,44 |
| L1.15.EBITDA | 2027-02 | −963.083,38 | A-03 500.000,00; A-01 −1.477.032,15; A-02 13.948,74 | 0,03 |
| L1.15.LSP | 2027-02 | −963.083,86 | A-03 500.000,00; A-01 −1.477.032,15; A-02 13.948,74 | −0,44 |
| L1.15.LABA_BERSIH | 2027-02 | −751.205,43 | A-03 390.000,00; A-01 −1.152.085,08; A-02 10.880,02 | −0,36 |
| L1.15.LABA_KOMPREHENSIF | 2027-02 | −751.205,43 | A-03 390.000,00; A-01 −1.152.085,08; A-02 10.880,02 | −0,36 |
| L1.15.KAS | 2027-02 | −2.501.248,81 | A-01 −2.501.248,33 | −0,48 |
| L1.15.MK_ASET | 2027-02 | 2.786.706,45 | A-03 1.000.000,00; A-01 1.751.920,98; A-02 34.785,14 | 0,32 |
| L1.15.MK_LIAB | 2027-02 | 1.664.667,49 | A-03 220.000,00; A-01 1.437.014,72; A-02 7.652,73 | 0,04 |
| L1.15.TOTAL_ASET | 2027-02 | 285.457,47 | A-03 1.000.000,00; A-01 −749.327,35; A-02 34.785,14 | −0,33 |
| L1.15.TOTAL_LIAB | 2027-02 | 1.664.667,79 | A-03 220.000,00; A-01 1.437.014,72; A-02 7.652,73 | 0,34 |
| L1.15.EKUITAS | 2027-02 | −1.379.209,32 | A-03 780.000,00; A-01 −2.186.342,07; A-02 27.132,41 | 0,33 |
| L1.15.AK_OPERASI | 2027-02 | −2.407.275,42 | A-01 −2.407.275,76 | 0,34 |
| L1.15.ARUS_KAS_BERSIH | 2027-02 | −2.407.275,42 | A-01 −2.407.275,76 | 0,34 |
| AKUN:KAS | 2027-02 | 19.253.698,00 | C-01 21.754.946,81; A-01 −2.501.248,33 | −0,48 |
| AKUN:PERS_BAHAN | 2027-02 | 1.193.951,13 | A-01 1.193.951,39 | −0,26 |
| AKUN:PERS_WIP | 2027-02 | 102.635,61 | A-01 98.143,97; A-02 4.491,18 | 0,46 |
| AKUN:PERS_JADI | 2027-02 | 649.821.281,46 | C-01 649.331.162,08; A-01 459.825,63; A-02 30.293,96 | −0,22 |
| AKUN:AKUM | 2027-02 | 18.000.000,00 | C-01 18.000.000,00 | 0,00 |
| AKUN:ADP | 2027-02 | 150.000.000,00 | C-01 150.000.000,00 | 0,00 |
| AKUN:ROU | 2027-02 | 8.939.925,30 | C-01 8.939.925,47 | −0,17 |
| AKUN:PREPAID | 2027-02 | 3.000.000,00 | C-01 2.000.000,00; A-03 1.000.000,00 | 0,00 |
| AKUN:UTANG_USAHA | 2027-02 | −2.242.191,03 | A-01 −2.242.190,70 | −0,34 |
| AKUN:UTANG_THR | 2027-02 | 24.045.000,00 | C-01 24.045.000,00 | 0,00 |
| AKUN:UTANG_BONUS | 2027-02 | 24.045.000,00 | C-01 24.045.000,00 | 0,00 |
| AKUN:LIAB_IMBALAN | 2027-02 | 6.000.000,00 | C-01 6.000.000,00 | 0,00 |
| AKUN:LIAB_SEWA | 2027-02 | 214.558.211,00 | C-01 214.558.211,30 | −0,30 |
| AKUN:UTANG_PPN | 2027-02 | −262.422,52 | A-01 −262.422,04 | −0,48 |
| AKUN:PPN_MASUK | 2027-02 | 450.937,31 | A-01 450.937,44 | −0,13 |
| AKUN:UTANG_PPH | 2027-02 | 36.672.023,00 | C-01 36.283.015,35; A-03 −220.000,00; A-01 616.660,58; A-02 −7.652,73 | −0,20 |
| L1.13.PPH_YTD | 2027-03 | −692.428,34 | A-03 330.000,00; A-01 −1.030.344,39; A-02 7.916,00 | 0,05 |
| L1.13.PPH | 2027-03 | −303.420,69 | A-03 110.000,00; A-01 −413.683,81; A-02 263,27 | −0,14 |
| L1.13.UTANG_PPH | 2027-03 | −692.428,34 | A-03 330.000,00; A-01 −1.030.344,39; A-02 7.916,00 | 0,05 |
| L1.13.PPN_MASUKAN | 2027-03 | 172.332,10 | A-01 172.332,27 | −0,17 |
| L1.13.SETOR_PPN | 2027-03 | −188.515,79 | A-01 −188.515,40 | −0,39 |
| L1.13.SALDO_PPN | 2027-03 | −172.332,32 | A-01 −172.332,27 | −0,05 |
| L1.13.SALDO_LABA | 2027-03 | −2.454.972,94 | A-03 1.170.000,00; A-01 −3.653.039,21; A-02 28.065,81 | 0,46 |
| L1.15.HPP | 2027-03 | 1.879.184,20 | A-01 1.880.380,96; A-02 −1.196,67 | −0,09 |
| L1.15.LABA_KOTOR | 2027-03 | −1.879.183,82 | A-01 −1.880.380,96; A-02 1.196,67 | 0,47 |
| L1.15.BEBAN_UMUM | 2027-03 | −499.999,88 | A-03 −500.000,00 | 0,12 |
| L1.15.EBIT | 2027-03 | −1.379.184,19 | A-03 500.000,00; A-01 −1.880.380,96; A-02 1.196,67 | 0,10 |
| L1.15.EBITDA | 2027-03 | −1.379.184,72 | A-03 500.000,00; A-01 −1.880.380,96; A-02 1.196,67 | −0,43 |
| L1.15.LSP | 2027-03 | −1.379.184,30 | A-03 500.000,00; A-01 −1.880.380,96; A-02 1.196,67 | −0,01 |
| L1.15.LABA_BERSIH | 2027-03 | −1.075.763,62 | A-03 390.000,00; A-01 −1.466.697,15; A-02 933,40 | 0,13 |
| L1.15.LABA_KOMPREHENSIF | 2027-03 | −1.075.763,62 | A-03 390.000,00; A-01 −1.466.697,15; A-02 933,40 | 0,13 |
| L1.15.MK_ASET | 2027-03 | 3.148.251,61 | A-03 1.500.000,00; A-01 1.612.270,02; A-02 35.981,81 | −0,22 |
| L1.15.MK_LIAB | 2027-03 | 986.590,36 | A-03 330.000,00; A-01 648.673,92; A-02 7.916,00 | 0,45 |
| L1.15.TOTAL_ASET | 2027-03 | 3.148.251,97 | A-03 1.500.000,00; A-01 1.612.270,02; A-02 35.981,81 | 0,14 |
| L1.15.TOTAL_LIAB | 2027-03 | 5.603.224,91 | A-03 330.000,00; A-01 5.265.309,24; A-02 7.916,00 | −0,32 |
| L1.15.EKUITAS | 2027-03 | −2.454.972,94 | A-03 1.170.000,00; A-01 −3.653.039,21; A-02 28.065,81 | 0,46 |
| L1.15.AK_OPERASI | 2027-03 | −2.115.387,44 | A-01 −2.115.386,99 | −0,45 |
| L1.15.AK_PENDANAAN | 2027-03 | 4.616.635,25 | A-01 4.616.635,32 | −0,07 |
| L1.15.ARUS_KAS_BERSIH | 2027-03 | 2.501.248,81 | A-01 2.501.248,33 | 0,48 |
| AKUN:KAS | 2027-03 | 300.000.000,00 | C-01 300.000.000,00 | 0,00 |
| AKUN:PERS_BAHAN | 2027-03 | 1.078.410,23 | A-01 1.078.410,59 | −0,36 |
| AKUN:PERS_WIP | 2027-03 | 100.795,23 | A-01 96.280,91; A-02 4.514,38 | −0,06 |
| AKUN:PERS_JADI | 2027-03 | 1.037.343.250,31 | C-01 1.036.874.204,29; A-01 437.578,52; A-02 31.467,43 | 0,07 |
| AKUN:AKUM | 2027-03 | 26.000.000,00 | C-01 26.000.000,00 | 0,00 |
| AKUN:ADP | 2027-03 | 150.000.000,00 | C-01 150.000.000,00 | 0,00 |
| AKUN:ROU | 2027-03 | 17.879.851,30 | C-01 17.879.850,94 | 0,36 |
| AKUN:PREPAID | 2027-03 | 4.500.000,00 | C-01 3.000.000,00; A-03 1.500.000,00 | 0,00 |
| AKUN:UTANG_USAHA | 2027-03 | −1.851.350,23 | A-01 −1.851.350,58 | 0,35 |
| AKUN:UTANG_THR | 2027-03 | 36.067.500,00 | C-01 36.067.500,00 | 0,00 |
| AKUN:UTANG_BONUS | 2027-03 | 36.067.500,00 | C-01 36.067.500,00 | 0,00 |
| AKUN:LIAB_IMBALAN | 2027-03 | 9.000.000,00 | C-01 9.000.000,00 | 0,00 |
| AKUN:LIAB_SEWA | 2027-03 | 216.603.793,00 | C-01 216.603.793,42 | −0,42 |
| AKUN:UTANG_BANK | 2027-03 | −4.616.635,13 | A-01 −4.616.635,32 | 0,18 |
| AKUN:UTANG_PPN | 2027-03 | −450.937,09 | A-01 −450.937,44 | 0,35 |
| AKUN:PPN_MASUK | 2027-03 | 623.269,41 | A-01 623.269,71 | −0,30 |
| AKUN:UTANG_PPH | 2027-03 | 62.570.679,00 | C-01 61.878.250,66; A-03 −330.000,00; A-01 1.030.344,39; A-02 −7.916,00 | −0,05 |

## Riwayat penerimaan (mandor, 22 Des 2026)
Revisi registry 11 (22 Des 2026): rumus templat di paket ini berubah tanpa mengubah angka pada masukan rekaan ini (baris atau akun baru bernilai nol, atau rumus yang hasilnya sama selama cabang barunya tidak hidup; rincian di `kerja/REVISI-11.md` dan `kerja/REVISI-11b.md`). Kebijakan disesuaikan penulis kebijakan (lihat `REVISI-11-KEBIJAKAN.md`). Kunci TIDAK dihitung ulang: md5 `kunci.csv` tetap 8066396b dan tetap dibandingkan dengan mesin sesudah revisi. Batas bukti: cabang rumus yang baru tidak teruji oleh kunci ini, dan akun baru bernilai nol tidak ada di kunci. Hasil sebelum revisi: lihat berkas lama (catatan lengkapnya di `SELISIH-SEBELUM-REVISI-11.md`). Hasil sesudah revisi ada di bagian atas berkas ini. Khusus paket ini: akun baru `BIAYA_DISERAP` bernilai (bukan nol), tetapi kunci paket ini sejak awal hanya memuat akun neraca, jadi akun itu tidak diuji kunci; penjaganya hanya `tertutup/periksa_rev11.py` (dijalankan ulang mandor 22 Des 2026, semua cocok). Hasil sesudah revisi: pos laporan dan akun 201 dari 201 cocok dengan mesin. Paket lama ini tidak punya pos rinci dan berkas mutasi, jadi dua uji itu tidak ada di sini.
