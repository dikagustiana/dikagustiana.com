# Revisi registry 11, tahap a

Status: USULAN. Data rekaan. Angka juta rupiah, urut Januari / Februari / Maret, selisih = sesudah revisi 11 tahap a dikurangi sesudah revisi 10. Berkas ini memuat rumus, jadi tertutup bagi penyusun kunci.

## 1. Hasil
- Selesai: R-b06, R-b04, R-a15, R-a18, R-a19, R-a11, R-a12, R-a13, R-a14, R-a08, R-a05, R-a02, R-a07, R-a10, R-a22, R-b15, dan R-a23 untuk OPS-30, 34, 36. R-a23 untuk OPS-62 sudah terpasang di revisi 10 sebagai R-b14.
- Tidak dikerjakan: `L3.OPS39.GP_PER_KG` (bagian R-a23 di rencana, tidak ada di daftar tugas) dan seluruh butir akun TB tahap b. Tidak ada butir yang butuh mengubah L1.
- Skrip: `alat/tambal_revisi11.py`, dipasang di `alat/bangun_semua.sh` sesudah `tambal_revisi10b.py`. Pembanding: `alat/banding_revisi11.py`. Skema: BP-SKEMA §20.
- Md5 `kerja/bp/*.csv`: lama `fd9ec928279b97d954eb04f7c77b97ff`, baru `37569c05f626fe38c71ba570c707c69f` (sama di dua kali bangun). `registry-L1.csv` tetap `bfce46be...`. 80 paket, 0 gagal.

| Jenis | Paket |
|---|---|
| Angka laporan berubah (16) | OPS-32, 37, 38, 39, 42, 44, 62, 68, 70, 75, 79; PRD-13, 59, 66, 77, 80 |
| Hanya TB | tidak ada |
| Hanya memo (4) | OPS-30, 34, 36, 51 |
| Hanya kalimat rumus atau daftar baris, angka tetap (43) | OPS-27, 28, 29, 31, 33, 35, 40, 41, 43, 46, 48, 49, 55, 56, 58, 63, 67, 69, 73, 76, 78; PRD-01, 02, 04, 05, 08, 09, 10, 11, 12, 14, 15, 16, 19, 20, 45, 47, 57, 60, 61, 65, 71, 72 |
| Registry tidak berubah (17) | OPS-50, 52, 53, 54, 64, 74; PRD-03, 06, 07, 17, 18, 21, 22, 23, 24, 25, 26 |

## 2. Per butir

**R-b06. Utang kontraktor konsesi (E5).**
- `L2.E5.UTANG_KONTRAKTOR`
  - Sebelum: `L2.E5.BIAYA_KONSTRUKSI[o] * (L1.0.SATU + L1.13.TARIF_PPN * L1.13.PORSI_PPN_MASUKAN) * L2.E5.HARI_BAYAR_KONTRAKTOR / L1.1.HARI_KAL`
  - Sesudah: `MIN(AWAL(L2.E5.UTANG_KONTRAKTOR[o]) + L2.E5.BIAYA_KONSTRUKSI[o] * (L1.0.SATU + L1.13.TARIF_PPN * L1.13.PORSI_PPN_MASUKAN), L2.E5.BIAYA_KONSTRUKSI[o] * (L1.0.SATU + L1.13.TARIF_PPN * L1.13.PORSI_PPN_MASUKAN) * L2.E5.HARI_BAYAR_KONTRAKTOR / L1.1.HARI_KAL)`
- OPS-75, konsesi jalan tol, Maret: 8.056,452 menjadi 5.550,000. PRD-77 dan paket E5 lain tetap.

**R-b04. Uang muka prinsipal (E12).**
- Baru `L2.E12.GTV_P_TUNAI` (RUMUS MEMO, Rp): `L2.E12.GTV_P[c] * (L1.0.SATU - L2.E12.PORSI_KREDIT[c])`
- `L2.E12.UM_PELANGGAN`
  - Sebelum: `BERIKUT(L2.E12.GTV_P[c]) * L2.E12.HARI_MUKA[c] / L1.1.HARI_KAL`
  - Sesudah: `BERIKUT(L2.E12.GTV_P_TUNAI[c]) * L2.E12.HARI_MUKA[c] / L1.1.HARI_KAL`
- OPS-68 -943,548 / -1.339,286 / -1.209,677; OPS-70 -123,387 / -208,286 / -188,129. OPS-67 dan OPS-73 tetap.

**R-a15. Piutang klaim (E6).**
- `L2.E6.PIUTANG_KLAIM`
  - Sebelum: `JUMLAH_v(L2.E6.KLAIM_PULIH[v]) * L2.E6.HARI_KLAIM / L1.1.HARI_KAL`
  - Sesudah: `JUMLAH_v(L2.E6.KLAIM_PULIH[v]) * MIN(L1.0.SATU, L2.E6.HARI_KLAIM / L1.1.HARI_KAL) + JIKA(BULAN_PERTAMA(L1.1.PERIODE), L1.0.NOL, AWAL(JUMLAH_v(L2.E6.KLAIM_PULIH[v])) * MIN(L1.0.SATU, MAKS(L1.0.NOL, L2.E6.HARI_KLAIM - L1.1.HARI_KAL) / AWAL(L1.1.HARI_KAL)))`
- Baru `L2.E6.CEK_HARI_KLAIM` (CEK MEMO, hari): `MIN(L1.0.NOL, L1.1.HARI_KAL + JIKA(BULAN_PERTAMA(L1.1.PERIODE), L2.E6.HARI_KLAIM, AWAL(L1.1.HARI_KAL)) - L2.E6.HARI_KLAIM)`
- Piutang: OPS-37 -9,484 / 10,059 / -8,058; OPS-38 0 / -1.200,000 / 769,355; OPS-39 0 / -1,821 / 1,500; OPS-42 0 / -0,343 / 0; OPS-44 0 / -109,714 / -6,903; OPS-62 0 / -1,929 / 0; OPS-79 0 / -51,000 / 42,000. OPS-41 tetap (20 hari).

**R-a18. Indeks solar berlaku surut (OPS-44).**
- `L3.OPS44.NILAI_TARIF`
  - Sebelum: `JUMLAH_i(L2.E7.VOL_RAP[r,i] * L3.OPS44.TARIF_EFEKTIF[r,i])`
  - Sesudah: `JIKA(BULAN_PERTAMA(L1.1.PERIODE), JUMLAH_i(L2.E7.VOL_RAP[r,i] * L3.OPS44.TARIF_EFEKTIF[r,i]), AWAL(L3.OPS44.NILAI_TARIF[r]) + JUMLAH_i(AWAL(L2.E7.VOL_RAP[r,i]) * (L1.0.SATU - AWAL(L2.E7.KURVA_S_KUM[r,i])) * (L3.OPS44.TARIF_EFEKTIF[r,i] - AWAL(L3.OPS44.TARIF_EFEKTIF[r,i])) + (L2.E7.VOL_RAP[r,i] - AWAL(L2.E7.VOL_RAP[r,i])) * L3.OPS44.TARIF_EFEKTIF[r,i]))`
- Nilai kontrak Maret: penambangan 306.100,000 menjadi 304.570,840; hauling 62.638,000 menjadi 62.584,765; sewa alat 26.726,400 menjadi 26.431,992. Pendapatan Maret -1.023,386.

**R-a19. Harga pekerjaan tambah (OPS-44).**
- `L3.OPS44.TARIF_EFEKTIF`: `masuk_ke` dari `(kosong)` menjadi `L2.E7.HARGA_VO`; rumus tetap
- Nilai pekerjaan tambah Februari 849,405 menjadi 850,080. Pendapatan 0 / 0,202 / 0,021.

**R-a11. Hak ambil-atau-bayar bahan (E3 dan PRD-80).**
- Baru `L2.E3.BAYAR_HAK_BAHAN` (ASUMSI ARUS, Rp, akun Uang muka – hak ambil-atau-bayar bahan): isian; kosong berarti nol
- Baru `L2.E3.PAKAI_HAK_BAHAN` (ASUMSI ARUS, Rp, akun Beban pokok – ambil-atau-bayar bahan): isian; kosong berarti nol
- Baru `L2.E3.HANGUS_HAK_BAHAN` (ASUMSI ARUS, Rp, akun Beban pokok – ambil-atau-bayar bahan): isian; kosong berarti nol
- Baru `L2.E3.SALDO_HAK_BAHAN` (RUMUS SALDO, Rp, akun Uang muka – hak ambil-atau-bayar bahan): `AWAL(L2.E3.SALDO_HAK_BAHAN) + L2.E3.BAYAR_HAK_BAHAN - L2.E3.PAKAI_HAK_BAHAN - L2.E3.HANGUS_HAK_BAHAN`
- `L2.E3.IF_ASET_OPS_LAIN`
  - Sebelum: `JUMLAH_c(L2.E3.SALDO_ASET_KONTRAK[c])`
  - Sesudah: `JUMLAH_c(L2.E3.SALDO_ASET_KONTRAK[c]) + L2.E3.SALDO_HAK_BAHAN`
- `L2.E3.IF_HPP`: rumus lama ditambah ` + L2.E3.PAKAI_HAK_BAHAN + L2.E3.HANGUS_HAK_BAHAN`
- `L2.E3.IF_DASAR_PPN_MASUKAN`
  - Sebelum: `L2.E3.IF_CAPEX_LAIN`
  - Sesudah: `L2.E3.IF_CAPEX_LAIN + L2.E3.BAYAR_HAK_BAHAN`
- `L3.PRD80.BAYAR_TOP`: `masuk_ke` dari `(kosong)` menjadi `L2.E3.BAYAR_HAK_BAHAN`; rumus tetap
- `L3.PRD80.AMORT_TOP`: `masuk_ke` dari `(kosong)` menjadi `L2.E3.PAKAI_HAK_BAHAN`; rumus tetap
- `L3.PRD80.HANGUS_TOP`: `masuk_ke` dari `(kosong)` menjadi `L2.E3.HANGUS_HAK_BAHAN`; rumus tetap
- `L3.PRD80.CAPEX_TOTAL`
  - Sebelum: `L3.PRD80.KATALIS_PASANG + L3.PRD80.TA_BIAYA_KAP + L3.PRD80.BAYAR_TOP`
  - Sesudah: `L3.PRD80.KATALIS_PASANG + L3.PRD80.TA_BIAYA_KAP`
- `L3.PRD80.DEPLESI_TOTAL`
  - Sebelum: `L3.PRD80.AMORT_KAT + L3.PRD80.AMORT_TA + L3.PRD80.TA_HAPUS_SISA + L3.PRD80.AMORT_TOP + L3.PRD80.HANGUS_TOP`
  - Sesudah: `L3.PRD80.AMORT_KAT + L3.PRD80.AMORT_TA + L3.PRD80.TA_HAPUS_SISA`
- `L3.PRD80.TOTAL_KOMP`
  - Sebelum: `L3.PRD80.SALDO_KAT + L3.PRD80.SALDO_TA + L3.PRD80.SALDO_TOP`
  - Sesudah: `L3.PRD80.SALDO_KAT + L3.PRD80.SALDO_TA`
- `L3.PRD80.FSLI_6`
  - Sebelum: `L2.E3.SALDO_ASET_LAIN * L3.PRD80.SALDO_TOP / L3.PRD80.TOTAL_KOMP`
  - Sesudah: `L2.E3.SALDO_HAK_BAHAN`
- Baru `L3.PRD80.CEK_HAK_BAHAN` (CEK MEMO, Rp): `L2.E3.SALDO_HAK_BAHAN - L3.PRD80.SALDO_TOP`
- Diuji sendiri, tanpa R-a12 dan R-a13: arus operasi Februari -18.065,109 dan arus investasi +18.065,109; EBITDA -500,000 / -3.613,022 / -2.586,825; pendapatan, beban pokok, laba bersih, PPN masukan, dan kas tepat nol.

**R-a12. Bobot biaya gabungan (PRD-80).**
- Baru `L3.PRD80.INPUT_GABUNG` (RUMUS KUANTITAS, unit): `JUMLAH_p(L3.PRD80.GABUNGAN[p] * L2.E3.INPUT_UNIT[p])`
- `L3.PRD80.S_RSV`
  - Sebelum: `JUMLAH_p(L3.PRD80.GABUNGAN[p] * L3.PRD80.HASIL_PCT[p] * L3.PRD80.NRV_P[p])`
  - Sesudah: `JUMLAH_p(L3.PRD80.GABUNGAN[p] * L2.E3.INPUT_UNIT[p] * L3.PRD80.NRV_P[p])`
- `L3.PRD80.BOBOT_RSV`
  - Sebelum: `JIKA(L3.PRD80.S_RSV, L3.PRD80.GABUNGAN[p] * L3.PRD80.NRV_P[p] * L3.PRD80.Y_GABUNG / L3.PRD80.S_RSV, L1.0.NOL) + (L1.0.SATU - L3.PRD80.GABUNGAN[p])`
  - Sesudah: `JIKA(L3.PRD80.S_RSV, L3.PRD80.GABUNGAN[p] * L3.PRD80.NRV_P[p] * L3.PRD80.INPUT_GABUNG / L3.PRD80.S_RSV, L1.0.NOL) + (L1.0.SATU - L3.PRD80.GABUNGAN[p])`
- `S_RSV` kini Rp (dulu Rp per unit) dan berlabel "Nilai jual relatif atas umpan masuk unit".
- Umpan olah: 89.399,4 / 45.554,1 / 92.289,3 ton menjadi 88.565,0 / 45.575,9 / 92.311,5.
- Tambahan dampak di atas R-a11: pendapatan -1.166,104 / -218,621 / -81,090; beban pokok -5.804,596 / -1.006,767 / -301,036; laba bersih 3.619,978 / 613,205 / 171,288; kas 1.455,253 / 6.636,420 / 5.939,471.

**R-a13. Indeks gas bakar (PRD-80).**
- `L3.PRD80.HARGA_GAS_BAKAR`
  - Sebelum: `L3.PRD80.HARGA_GAS_USD * L1.1.KURS`
  - Sesudah: `JIKA(L1.1.IDX_INFL, L3.PRD80.HARGA_GAS_USD * L1.1.KURS / L1.1.IDX_INFL, L1.0.NOL)`
- Beban energi -109,635 / -114,253 / -374,208. Tambahan laba bersih 38,457 / 41,751 / 136,506; kas 30,330 / 95,109 / 263,425.

**R-a14. Sisa umur menurun (PRD-59, PRD-77).** Rumus tetap; catatan `L3.PRD59.SISA_UMUR_JALAN` dan `L3.PRD77.SISA_UMUR_KOMPONEN` ditambah "Sisa umur termasuk bulan ini; berkurang tiap bulan supaya beban garis lurus tetap". Masukan di bagian 4.
- Penyusutan PRD-59 0 / 1,167 / 2,422; PRD-77 0 / 18,519 / 47,144.

**R-a08. Upah borongan per produk (PRD-66).**
- `L3.PRD66.TARIF_PAK_BORONG`: `masuk_ke` dari `(kosong)` menjadi `L2.E2.TARIF_BORONG_PRODUK[p,s=linting]`; rumus tetap
- `L3.PRD66.TARIF_BORONG_LINTING`: `masuk_ke` dari `L2.E2.TARIF_BORONG[s=linting]` menjadi `(kosong)`; rumus tetap
- `L3.PRD66.CEK_UPAH_BORONG`
  - Sebelum: `JUMLAH_p(L2.E2.OUTPUT_STASIUN[p,s=linting]) * L2.E2.TARIF_BORONG[s=linting] * L1.1.IDX_UPAH * (L1.0.SATU + L1.17.SKEN_UPAH) - L3.PRD66.UPAH_BORONG_GL`
  - Sesudah: `JUMLAH_p(L2.E2.OUTPUT_STASIUN[p,s=linting]) * L3.PRD66.TARIF_BORONG_LINTING * L1.1.IDX_UPAH * (L1.0.SATU + L1.17.SKEN_UPAH) - L3.PRD66.UPAH_BORONG_GL`
- Upah variabel per produk: kretek mesin 83,145 / 107,740 / 92,818 menjadi nol; rokok putih mesin 17,114 / 18,807 / 15,860 menjadi nol; kretek lintingan tangan 50,085 / 59,545 / 50,644 menjadi 150,344 / 186,093 / 159,321. Jumlah tetap.

**R-a05. Kompensasi harga (OPS-32).**
- Baru `L3.OPS32.PP_KUM_UNIT` (RUMUS TARIF, Rp/unit): `AWAL(L3.OPS32.PP_KUM_UNIT[p]) + L3.OPS32.PP_DITERIMA_UNIT[p]`
- `L3.OPS32.NRV_MODEL_LAMA`
  - Sebelum: `JIKA(L2.E1.HARGA_BELI[p], MAKS(L1.0.NOL, L3.OPS32.PENURUNAN_HARGA_UNIT[p] - L3.OPS32.PP_DITERIMA_UNIT[p]) / L2.E1.HARGA_BELI[p], L1.0.NOL)`
  - Sesudah: `JIKA(L2.E1.HPP_UNIT[p], MAKS(L1.0.NOL, L3.OPS32.PENURUNAN_HARGA_UNIT[p] - L3.OPS32.PP_KUM_UNIT[p]) / L2.E1.HPP_UNIT[p], L1.0.NOL)`
- `L3.OPS32.EKSPOSUR_MODEL_LAMA`
  - Sebelum: `JUMLAH_p(L2.E1.STOK_UNIT[p] * MAKS(L1.0.NOL, L3.OPS32.PENURUNAN_HARGA_UNIT[p] - L3.OPS32.PP_DITERIMA_UNIT[p]))`
  - Sesudah: `JUMLAH_p(L2.E1.STOK_UNIT[p] * MAKS(L1.0.NOL, L3.OPS32.PENURUNAN_HARGA_UNIT[p] - L3.OPS32.PP_KUM_UNIT[p]))`
- Catatan `L3.OPS32.PENURUNAN_HARGA_UNIT`: "Penurunan kumulatif yang masih berlaku, bukan penurunan bulan ini saja".
- Penyisihan ponsel 0 / 3,382 / 10,371 menjadi 0 / 3,437 / 2,639; komputer dan aksesoris 12,849 / 12,691 / 11,458 menjadi 12,940 / 12,793 / 11,555.

**R-a02. Klaim terima (E1).**
- `L2.E1.KLAIM_TERIMA_RP`
  - Sebelum: `L2.E1.UNIT_KLAIM_TERIMA[p] * L2.E1.HARGA_BELI[p]`
  - Sesudah: `L2.E1.UNIT_KLAIM_TERIMA[p] * (L2.E1.HARGA_BELI[p] - L2.E1.BIAYA_PROSES_UNIT[p])`
- PRD-13: klaim turun 1,038 / 0,924 / 0,647. Tiga belas paket E1 lain tetap, karena biaya prosesnya nol.

**R-a07. Harga penawaran (OPS-35), laten.**
- `L3.OPS35.LANDED_ASUMSI`
  - Sebelum: `L3.OPS35.HARGA_USD_PEMASOK[p] * L3.OPS35.KURS_PENAWARAN * (L1.0.SATU + L2.E1.BEA_PCT[p]) + L3.OPS35.FREIGHT_UNIT[p] + L3.OPS35.PPJK_UNIT[p]`
  - Sesudah: `L2.E1.HARGA_LOKAL[p] + L3.OPS35.HARGA_USD_PEMASOK[p] * L3.OPS35.KURS_PENAWARAN * (L1.0.SATU + L2.E1.BEA_PCT[p]) + L3.OPS35.FREIGHT_UNIT[p] + L3.OPS35.PPJK_UNIT[p]`

**R-a10. Porsi internal (PRD-60, 61, 71), laten.** Dihapus: `L3.PRD60.PORSI_INTERNAL_C`, `L3.PRD61.PORSI_INTERNAL_PC`, `L3.PRD71.PORSI_INTERNAL_C`. Tidak ada isian untuk ketiganya di masukan, jadi masukan tidak berubah.

**R-a22. Tenaga langsung tanpa jam orang (E7), laten.**
- Baru `L2.E7.SDM_TANPA_JAM` (RUMUS SUBTOTAL, Rp): `JIKA(SAMA(L2.E7.JAM_ORANG_TOTAL, L1.0.NOL), L1.9.BIAYA_SDM[k=LANGSUNG] * L2.E7.PORSI_BERSAMA, L1.0.NOL)`
- `L2.E7.IDLE`: rumus lama ditambah ` + L2.E7.SDM_TANPA_JAM`
- `L2.E7.CEK_ALOKASI`: suku akhir `- L2.E7.IDLE` menjadi `- (L2.E7.IDLE - L2.E7.SDM_TANPA_JAM)`

**R-b15. Upah variabel dihitung dua kali (memo).**
- `L3.OPS51.F_GURU`
  - Sebelum: `L2.E5.UPAH_T[t=kursi kelas] + JUMLAH_c(L2.E5.TERJUAL[t=kursi kelas,c]) * L3.OPS51.HONOR_PER_KURSI`
  - Sesudah: `L2.E5.UPAH_T[t=kursi kelas]`
- `L3.OPS51.BIAYA_GURU_KURSI`
  - Sebelum: `JIKA(L2.E5.UNIT_TERSEDIA[t=kursi kelas], (L2.E5.UPAH_T[t=kursi kelas] + JUMLAH_c(L2.E5.TERJUAL[t=kursi kelas,c]) * L3.OPS51.HONOR_PER_KURSI) / L2.E5.UNIT_TERSEDIA[t=kursi kelas], L1.0.NOL)`
  - Sesudah: `JIKA(L2.E5.UNIT_TERSEDIA[t=kursi kelas], L2.E5.UPAH_T[t=kursi kelas] / L2.E5.UNIT_TERSEDIA[t=kursi kelas], L1.0.NOL)`
- `L3.OPS58.F_CREW`
  - Sebelum: `JUMLAH_t(L2.E5.UPAH_T[t]) + L2.E5.UPAH_VARIABEL`
  - Sesudah: `JUMLAH_t(L2.E5.UPAH_T[t])`
- `F_GURU` -14,4 / -17,4 / -20,3. OPS-58 nol.

**R-a23. Memo lain.**
- `L3.OPS30.PENJUALAN_HILANG`
  - Sebelum: `JUMLAH_c(JUMLAH_p(L2.E1.PDPT_HILANG[p]))`
  - Sesudah: `JUMLAH_p(L2.E1.PDPT_HILANG[p])`
- `L3.OPS34.MARGIN_UNIT_BARU`
  - Sebelum: `L2.E1.MARGIN_UNIT[p=baru] + JIKA(L2.E1.VOL_JUAL_P[p=baru], (L2.E1.RABAT_BELI_RP[p=baru] + L2.E1.INSENTIF_RP[p=baru]) / L2.E1.VOL_JUAL_P[p=baru], L1.0.NOL) + L3.OPS34.REFUND_PER_UNIT - L3.OPS34.BUNGA_STOK_UNIT[p=baru] - L3.OPS34.SELISIH_BBN_UNIT[p=baru]`
  - Sesudah: `L2.E1.MARGIN_UNIT[p=baru] + JIKA(L2.E1.VOL_JUAL_P[p=baru], (L2.E1.RABAT_BELI_RP[p=baru] + L2.E1.INSENTIF_RP[p=baru]) / L2.E1.VOL_JUAL_P[p=baru], L1.0.NOL) + L3.OPS34.REFUND_PER_UNIT - L3.OPS34.BUNGA_STOK_UNIT[p=baru]`
- `L3.OPS36.KEBOCORAN_UNIT`: suku `L2.E1.PENYISIHAN_SALDO[p]` menjadi `(L2.E1.PENYISIHAN_SALDO[p] - AWAL(L2.E1.PENYISIHAN_SALDO[p]))`; sisanya tetap.
- Nilai: OPS-30 1.571,412 / 1.525,862 / 1.394,217 menjadi 523,804 / 508,621 / 464,739; OPS-34 naik 0,300 per unit di tiap bulan; OPS-36 turun di keempat produk.

## 3. Dampak gabungan pada pos laporan
Semua butir bersama. Laba kotor, EBIT, LSP, saldo laba, dan utang PPh mengikuti pos di bawah.

**OPS-32**

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| HPP | 0,091 | 0,066 | -7,792 |
| EBITDA | -0,091 | -0,066 | 7,792 |
| PPH | -0,020 | -0,015 | 1,714 |
| LABA_BERSIH | -0,071 | -0,052 | 6,078 |
| MK_ASET | -0,091 | -0,157 | 7,635 |
| MK_LIAB | -0,020 | -0,035 | 1,680 |
| TOTAL_ASET | -0,091 | -0,157 | 7,635 |
| TOTAL_LIAB | -0,020 | -0,035 | 1,680 |
| EKUITAS | -0,071 | -0,123 | 5,955 |

**OPS-37**

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| KEUANGAN | 0 | -0,095 | 0 |
| PPH | 0 | 0,021 | 0 |
| LABA_BERSIH | 0 | 0,074 | 0 |
| MK_ASET | -9,484 | 10,059 | -8,058 |
| MK_LIAB | 0 | 0,021 | 0,021 |
| PINJAMAN (revolver) | -9,484 | 0 | -8,153 |
| KAS | 0 | -9,964 | 0 |
| AK_OPERASI | 9,484 | -19,448 | 18,117 |
| AK_PENDANAAN | -9,484 | 9,484 | -8,153 |
| TOTAL_ASET | -9,484 | 0,095 | -8,058 |
| TOTAL_LIAB | -9,484 | 0,021 | -8,132 |
| EKUITAS | 0 | 0,074 | 0,074 |

**OPS-38**

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| MK_ASET | 0 | -1.200,000 | 769,355 |
| KAS | 0 | 1.200,000 | -769,355 |
| AK_OPERASI | 0 | 1.200,000 | -1.969,355 |

**OPS-39**

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| MK_ASET | 0 | -1,821 | 1,500 |
| KAS | 0 | 1,821 | -1,500 |
| AK_OPERASI | 0 | 1,821 | -3,321 |

**OPS-42**

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| KEUANGAN | 0 | 0 | -0,003 |
| PPH | 0 | 0 | 0,001 |
| LABA_BERSIH | 0 | 0 | 0,003 |
| MK_ASET | 0 | -0,343 | 0 |
| MK_LIAB | 0 | 0 | 0,001 |
| PINJAMAN (revolver) | 0 | -0,343 | -0,003 |
| AK_OPERASI | 0 | 0,343 | -0,339 |
| AK_PENDANAAN | 0 | -0,343 | 0,339 |
| TOTAL_ASET | 0 | -0,343 | 0 |
| TOTAL_LIAB | 0 | -0,343 | -0,003 |
| EKUITAS | 0 | 0 | 0,003 |

**OPS-44**

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| PENDAPATAN | 0 | 0,202 | -1.023,365 |
| HPP | 0 | 0 | -1,472 |
| BEBAN_JUAL | 0 | 0 | -0,423 |
| EBITDA | 0 | 0,202 | -1.021,470 |
| PPH | 0 | 0,045 | -224,723 |
| LABA_BERSIH | 0 | 0,158 | -796,747 |
| PIUTANG | 0 | 0,027 | -111,701 |
| CKPN_SALDO | 0 | 0 | -0,423 |
| PPN_KELUARAN | 0 | 0,002 | -7,119 |
| SALDO_PPN | 0 | 0,002 | -7,117 |
| MK_ASET | 0 | -109,501 | -1.072,992 |
| MK_LIAB | 0 | 0,045 | -227,212 |
| KAS | 0 | 109,704 | 49,191 |
| AK_OPERASI | 0 | 109,704 | -60,513 |
| TOTAL_ASET | 0 | 0,203 | -1.023,801 |
| TOTAL_LIAB | 0 | 0,045 | -227,212 |
| EKUITAS | 0 | 0,158 | -796,589 |

**OPS-62**

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| MK_ASET | 0 | -1,929 | 0 |
| KAS | 0 | 1,929 | 0 |
| AK_OPERASI | 0 | 1,929 | -1,929 |

**OPS-68**

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| MK_LIAB | -943,548 | -1.339,286 | -1.209,677 |
| PINJAMAN (revolver) | 0 | 0 | 1.027,732 |
| KAS | -943,548 | -1.339,286 | -181,945 |
| AK_OPERASI | -943,548 | -395,737 | 129,608 |
| AK_PENDANAAN | 0 | 0 | 1.027,732 |
| TOTAL_ASET | -943,548 | -1.339,286 | -181,945 |
| TOTAL_LIAB | -943,548 | -1.339,286 | -181,945 |

**OPS-70**

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| MK_LIAB | -123,387 | -208,286 | -188,129 |
| KAS | -123,387 | -208,286 | -188,129 |
| AK_OPERASI | -123,387 | -84,899 | 20,157 |
| TOTAL_ASET | -123,387 | -208,286 | -188,129 |
| TOTAL_LIAB | -123,387 | -208,286 | -188,129 |

**OPS-75**

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| MK_LIAB | 0 | 0 | -2.506,452 |
| PINJAMAN (revolver) | 0 | 0 | 2.506,452 |
| AK_OPERASI | 0 | 0 | -2.506,452 |
| AK_PENDANAAN | 0 | 0 | 2.506,452 |

**OPS-79**

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| MK_ASET | 0 | -51,000 | 42,000 |
| PINJAMAN (revolver) | 0 | 0 | 42,000 |
| KAS | 0 | 51,000 | 0 |
| AK_OPERASI | 0 | 51,000 | -93,000 |
| AK_PENDANAAN | 0 | 0 | 42,000 |
| TOTAL_ASET | 0 | 0 | 42,000 |
| TOTAL_LIAB | 0 | 0 | 42,000 |

**PRD-13**

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| HPP | 0,621 | 0,870 | 0,691 |
| EBITDA | -0,621 | -0,870 | -0,691 |
| PPH | -0,137 | -0,191 | -0,152 |
| LABA_BERSIH | -0,484 | -0,679 | -0,539 |
| MK_ASET | 0,417 | 0,472 | 0,427 |
| MK_LIAB | -0,137 | -0,328 | -0,480 |
| KAS | -1,038 | -1,963 | -2,609 |
| AK_OPERASI | -1,038 | -0,925 | -0,646 |
| TOTAL_ASET | -0,621 | -1,491 | -2,182 |
| TOTAL_LIAB | -0,137 | -0,328 | -0,480 |
| EKUITAS | -0,484 | -1,163 | -1,702 |

**PRD-59**

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| HPP | 0 | 1,167 | 2,422 |
| PENY_TOTAL | 0 | 1,167 | 2,422 |
| PPH | 0 | -0,257 | -0,533 |
| LABA_BERSIH | 0 | -0,910 | -1,889 |
| MK_LIAB | 0 | -0,257 | -0,790 |
| TOTAL_ASET | 0 | -1,167 | -3,589 |
| TOTAL_LIAB | 0 | -0,257 | -0,790 |
| EKUITAS | 0 | -0,910 | -2,799 |

**PRD-66**

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| HPP | -7,479 | -3,976 | -0,673 |
| EBITDA | 7,479 | 3,976 | 0,673 |
| PPH | 1,645 | 0,875 | 0,148 |
| LABA_BERSIH | 5,834 | 3,101 | 0,525 |
| MK_ASET | 7,479 | 11,455 | 12,128 |
| MK_LIAB | 1,645 | 2,520 | 2,668 |
| TOTAL_ASET | 7,479 | 11,455 | 12,128 |
| TOTAL_LIAB | 1,645 | 2,520 | 2,668 |
| EKUITAS | 5,834 | 8,935 | 9,460 |

**PRD-77**

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| HPP | 0 | 18,519 | 47,144 |
| PENY_TOTAL | 0 | 18,519 | 47,144 |
| PPH | 0 | -4,074 | -10,372 |
| LABA_BERSIH | 0 | -14,444 | -36,772 |
| MK_LIAB | 0 | -4,074 | -14,446 |
| TOTAL_ASET | 0 | -18,519 | -65,662 |
| TOTAL_LIAB | 0 | -4,074 | -14,446 |
| EKUITAS | 0 | -14,444 | -51,216 |

**PRD-80**

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| PENDAPATAN | -1.208,599 | -263,821 | -242,864 |
| HPP | -5.896,304 | -1.105,478 | -637,577 |
| BEBAN_JUAL | -2,597 | 1,969 | 0,106 |
| EBITDA | 4.190,301 | -2.773,334 | -2.192,217 |
| PENY_TOTAL | -500,000 | -3.613,022 | -2.586,825 |
| PPH | 1.031,866 | 184,731 | 86,814 |
| LABA_BERSIH | 3.658,435 | 654,956 | 307,794 |
| PIUTANG | -2.596,539 | -627,518 | -521,765 |
| CKPN_SALDO | -2,597 | -0,628 | -0,522 |
| UTANG_BAHAN | -7.841,139 | 250,012 | 202,777 |
| UTANG_LAIN | -260,164 | -130,337 | -394,123 |
| AKRUAL | -39,455 | -19,766 | -59,770 |
| PPN_KELUARAN | -132,946 | -29,020 | -26,715 |
| PPN_MASUKAN | -754,107 | 10,062 | -17,811 |
| SETOR_PPN | 0 | 621,161 | 0 |
| SALDO_PPN | 621,161 | -39,082 | -47,986 |
| MK_ASET | -2.814,878 | 14.811,374 | 12.787,859 |
| MK_LIAB | -6.487,730 | 1.277,424 | 1.004,309 |
| KAS | 1.485,583 | 6.731,528 | 6.202,897 |
| AK_OPERASI | 1.485,583 | -12.819,163 | -528,632 |
| AK_INVESTASI | 0 | 18.065,109 | 0 |
| TOTAL_ASET | -2.829,295 | 5.590,815 | 5.625,494 |
| TOTAL_LIAB | -6.487,730 | 1.277,424 | 1.004,309 |
| EKUITAS | 3.658,435 | 4.313,391 | 4.621,185 |

## 4. Perubahan masukan

| Berkas | Sebelum | Sesudah |
|---|---|---|
| `backtest/PRD-80/masukan/saldo_awal.csv` | `L2.E3.SALDO_ASET_LAIN,,48000000000` | `L2.E3.SALDO_ASET_LAIN,,46000000000` dan baris baru `L2.E3.SALDO_HAK_BAHAN,,2000000000` |
| `backtest/PRD-80/masukan/tb_awal.csv` | `K3_ASET_ENGINE,48000000000` | `K3_ASET_ENGINE,46000000000` dan baris baru `K3_HAK_BAHAN,2000000000` |
| `backtest/PRD-59/masukan/isian.csv` | `L3.PRD59.SISA_UMUR_JALAN,,*,90` | tiga baris per bulan: 90, 89, 88 |
| `backtest/PRD-77/masukan/isian.csv` | `L3.PRD77.SISA_UMUR_KOMPONEN,,*,36` | tiga baris per bulan: 36, 35, 34 |

- `L3.PRD80.SALDO_TOP` 2.000 tetap.
- Skrip pembuat yang diubah: `skenario_prd80`, `skenario_prd59`, `skenario_prd77` (`tulis_masukan.py`). Di `skenario_prd71` hanya komentar.
- Bukti selaras: skrip dijalankan di salinan `/tmp` terhadap paket baru. Hasilnya sama byte demi byte dengan berkas terpasang untuk PRD-59, 77, 80, juga PRD-60, 61, 71.

## 5. Baris dihapus, baru, dan berganti nama; akun
- **Dihapus (3):** ketiga baris `PORSI_INTERNAL` di R-a10.
- **Baru (10):** `L2.E12.GTV_P_TUNAI`, `L2.E6.CEK_HARI_KLAIM`, `L2.E3.BAYAR_HAK_BAHAN`, `L2.E3.PAKAI_HAK_BAHAN`, `L2.E3.HANGUS_HAK_BAHAN`, `L2.E3.SALDO_HAK_BAHAN`, `L2.E7.SDM_TANPA_JAM`, `L3.PRD80.CEK_HAK_BAHAN`, `L3.PRD80.INPUT_GABUNG`, `L3.OPS32.PP_KUM_UNIT`.
- **Id berganti nama:** tidak ada. **Label berubah:** `L3.PRD80.S_RSV`, `L3.PRD80.DEPLESI_TOTAL`, `L3.PRD80.CEK_ASET_KOMPONEN`.
- **Akun baru (2)**, di `akun-tambahan-K3.csv`, masuk daftar akun ke-21 paket E3: `K3_HAK_BAHAN` "Uang muka – hak ambil-atau-bayar bahan" (aset) dan `K3_BEBAN_HAK_BAHAN` "Beban pokok – ambil-atau-bayar bahan" (beban). Hanya PRD-80 yang terisi: aset 1.500,000 / 15.952,087 / 13.365,262; beban kumulatif 500,000 / 4.113,022 / 6.699,847. **Akun keluar:** tidak ada.
- **Peta:** PRD-80 langkah PR-E2.5 dan PR-E3.3; OPS-32 langkah OP-E1.3; PRD-60 PR-E7.1; PRD-61 dan PRD-71 PR-E6.1.

## 6. Kebijakan yang kira-kira perlu ditulis ulang
Dicari dengan kata kunci dan dibaca sebagian. "§O" = definisi pos rincian, isi akun TB, dan pos memo.

| Paket | K-nn |
|---|---|
| OPS-32 | a05: K-28a, periksa K-07, §O.1, §O.3; a02 (laten): K-27 |
| OPS-37, OPS-38 | a15: K-27, K-95, §O.1, §O.2 |
| OPS-39 | a15: K-27, K-155, K-95, §O.2 |
| OPS-42 | a15: K-127, K-95, periksa K-28c, §O; a02 (laten): K-27 |
| OPS-44 | a15: K-27, K-144, K-95; a18: K-111, periksa K-07; a19: K-112, periksa K-08; a22 (laten): K-114, K-31, K-37; §O |
| OPS-62 | a15: K-122, K-155, K-95, §O.2; b06 (laten): K-17 |
| OPS-79 | a15: K-127, K-153, K-95, §O.2; b06 (laten): K-17c |
| OPS-68 | b04: K-26, K-140, K-96, §O |
| OPS-70 | b04: K-26, K-96, §O; a02 (laten): K-217 |
| OPS-75 | b06: K-35b, K-35m, K-96, periksa K-92, §O |
| PRD-13 | a02: K-27 (kalimat "termasuk biaya proses per kg"), §O.1 (`KLAIM_TERIMA_RP`) |
| PRD-59 | a14: K-17b, §O.1, §P; a11 (laten): K-17b, K-95 |
| PRD-66 | a08: K-33 bagian 1, K-52, periksa K-38, §O.1 (`UPAH_VAR_PRODUK`, `TARIF_BORONG_LINTING`), §P |
| PRD-77 | a14: K-17b, §O.1; b06 (laten): K-138, K-141; a11 (laten): K-17b, K-95 |
| PRD-80 | a11: K-39 (langkah 1, 4, 5, 7, 8 dan saldo awal), K-37, K-81, K-82, K-95, K-101, K-103; a12: K-22, K-24; a13: K-07, K-28; §O, §P |
| OPS-30, 34, 36 (memo) | §O.3; a02 (laten): K-27 |
| OPS-51 (memo) | §O.1 (`F_GURU`); b06 (laten): K-17 |
| OPS-58 (laten) | §O.3 (upah crew); b06: K-17 |
| OPS-27, 28, 29, 31 (laten) | a02: K-27; §O.1 kecuali OPS-31 |
| OPS-33 (laten) | a02: K-27; b06: K-217 |
| OPS-35 (laten) | a02: K-27; a07: K-10, §O.1 |
| OPS-41 (laten) | a15: K-27, K-95, §O.1 |
| OPS-67, OPS-73 (laten) | b04: K-26, K-96; §O.1 di OPS-67 |
| OPS-40, 43, 48, 49, 55, 56 (laten) | b06: K-17 |
| OPS-69, OPS-76 (laten) | b06: K-25c |
| PRD-72 (laten) | b06: K-17, K-127, K-144 |
| OPS-46 (laten) | a22: K-31, K-37 |
| OPS-63, PRD-47 (laten) | a22: K-114, K-31, K-37, §O |
| PRD-60 (laten) | a10: K-17, §O.3; a22: K-14, K-31, K-37, §O |
| PRD-61, PRD-71 (laten) | a10: K-16 |
| OPS-78 (laten) | a11: K-17a, K-95, §O |
| PRD-45, PRD-57 (laten) | a11: K-39, K-95 |
| PRD-01, 02, 04, 05, 08, 09, 10, 11, 12, 14, 15, 16, 19, 20, 65 (laten) | a11: K-17 (daftar isian yang kosong), K-95 (tidak ditemukan di PRD-01), daftar akun TB |

**Yang harus dinyatakan eksplisit di kebijakan**
1. Hak ambil-atau-bayar (PRD-80) adalah aset operasi. Pemakaian dan bagian hangusnya beban pokok, tetapi bukan penyusutan, jadi tidak ditambahkan kembali di EBITDA. Pembayarannya arus kas operasi dan masuk dasar PPN masukan bulan itu, tanpa menimbulkan utang.
2. Bobot nilai jual relatif PRD-80 dihitung atas umpan masuk unit, termasuk bagian olah ulang, bukan atas hasil persen.
3. Harga gas bakar PRD-80 = harga dolar x kurs, tanpa indeks inflasi. Harga listrik tetap diindeks.
4. Piutang klaim E6 paling banyak memuat klaim bulan ini dan bulan lalu. Saldo pembuka dianggap cair di Januari. Cek hari klaim bernilai -1 hari di OPS-38 dan OPS-44, Februari dan Maret, karena 60 hari lebih panjang daripada 59 hari kalender dua bulan itu. Ini bukan salah hitung.
5. Kenaikan tarif OPS-44 hanya mengenai volume yang belum dikerjakan di awal bulan (memakai kurva S kumulatif bulan lalu). Pendapatan tetap diakui menurut persentase penyelesaian. Tambahan volume kontrak memakai tarif bulan itu.
6. Pekerjaan tambah OPS-44 memakai tarif efektif kontrak, bukan harga sebaran anggaran.
7. Uang muka prinsipal E12 hanya atas bagian yang tidak dijual kredit. Saldo pembuka masih menurut cara lama, jadi kas Januari memuat penyesuaiannya.
8. Utang kontraktor konsesi dibatasi saldo awal ditambah tagihan bulan itu termasuk PPN.
9. Upah borongan PRD-66 hanya dipikul produk bertarif. Tarif rata-rata stasiun tinggal tampilan dan pembanding.
10. OPS-32: penurunan harga dan kompensasi dibaca kumulatif, dan penyebut persennya biaya rata-rata persediaan, bukan harga perolehan. Kumulatif kompensasi mulai dari nol di Januari.
11. Klaim terima PRD-13 tidak memuat biaya proses sendiri.
12. Sisa umur PRD-59 dan PRD-77 termasuk bulan berjalan dan menurun tiap bulan.

**Mutasi (nomor baris di `tertutup/MUTASI.csv`; salinan `MUTASI.csv` di luar `tertutup/` bernomor sama)**

| Paket | Baris | Mutasi | Keadaan |
|---|---|---|---|
| OPS-32 | 20 | potongan NRV tanpa dikurangi price protection | tidak cocok lagi |
| OPS-33 | 4 | klaim bahan ditolak bernilai nol | tidak cocok lagi |
| OPS-37 | 15 | piutang klaim dari biaya darurat bruto | potongan kini muncul dua kali |
| OPS-67 | 13 | uang muka pelanggan dari bulan itu | tidak cocok lagi |
| OPS-68 | 7 | uang muka pengiklan dari bulan itu | tidak cocok lagi |
| OPS-70 | 16 | saldo iklan dari penjualan bulan itu | tidak cocok lagi |
| OPS-75 | 12 | utang kontraktor tanpa PPN | potongan kini muncul dua kali |
| PRD-77 | 11 | utang kontraktor tanpa PPN | potongan kini muncul dua kali |
| PRD-80 | 14 | pembayaran ambil-atau-bayar bukan belanja engine | tidak cocok lagi; kini perilaku yang benar |
| PRD-13 | 11 | klaim saat terima dinilai tanpa biaya proses | teks cocok, tetapi maknanya basi: kini biaya proses dikurangkan dua kali |

Mutasi lain atas baris yang berubah masih cocok satu kali. OPS-44 baris 15 (tarif tanpa eskalasi) kini juga mengubah harga pekerjaan tambah.

**Id di `POS-RINCI.csv`.** Tidak ada id yang mati. Id yang rumus atau tujuannya berubah:

| Id | Paket |
|---|---|
| `L2.E1.KLAIM_TERIMA_RP` | OPS-27, 28, 29, 30, 34, 35, 36, PRD-13 |
| `L2.E3.IF_HPP` | OPS-78, PRD-04, 08, 09, 15, 20 |
| `L2.E5.UTANG_KONTRAKTOR` | OPS-75, PRD-77 |
| `L2.E6.PIUTANG_KLAIM` | OPS-37, 38, 41, 44 |
| `L2.E7.IDLE` | OPS-44, 46, 63, PRD-47, 60 |
| `L2.E12.UM_PELANGGAN` | OPS-67, 68, 70 |
| `L3.OPS32.NRV_MODEL_LAMA`, `L3.OPS35.LANDED_ASUMSI`, `L3.OPS44.TARIF_EFEKTIF`, `L3.OPS51.F_GURU`, `L3.PRD66.TARIF_BORONG_LINTING` | paketnya masing-masing |
| `L3.PRD80.BAYAR_TOP`, `BOBOT_RSV`, `DEPLESI_TOTAL` | PRD-80; `DEPLESI_TOTAL` tidak lagi memuat ambil-atau-bayar |

## 7. Beda dari rencana
1. **R-a08: tarif stasiun linting dikosongkan.** Rencana mempertahankannya. Dengan mesin kedua cara memberi laporan yang sama. Tetapi workbook uji di `/tmp` menurut cara rencana salah: pembangkit membaca tarif produk nol sebagai kosong, sehingga upah borongan Januari menjadi 250,603, bukan 150,344 (2.442 dari 2.640 sel cocok). Dengan tarif stasiun kosong, 2.634 dari 2.634 sel cocok, tanpa mengubah pembangkit. Akibatnya `CEK_UPAH_BORONG` membaca `L3.PRD66.TARIF_BORONG_LINTING`.
2. **R-a18: suku tambahan untuk perubahan volume kontrak.** Rumus rencana mengabaikan volume kontrak yang bertambah atau baru diisi di tengah horizon. Di masukan sekarang volumenya tetap, jadi angkanya sama dengan rencana.
3. **R-a22: satu baris bantu** `SDM_TANPA_JAM`. Validator menolak konstanta nol di dalam baris cek, jadi suku itu tidak bisa ditulis langsung di `CEK_ALOKASI`.
4. **R-a11: satu cek tambahan** `CEK_HAK_BAHAN`, karena hak bahan keluar dari `CEK_ASET_KOMPONEN`.
5. **R-a15: `CEK_HARI_KLAIM`** diminta rencana tanpa rumus; rumusnya disusun di sini.
6. **R-a23 OPS-39** tidak dikerjakan (bagian 1).

## 8. Bukti
- Bangun dua kali: md5 registry dan peta sama; 80 paket, 0 gagal.
- Mesin untuk ke-80 paket ke `/tmp/rev11a/<KODE>`: `python3 -I alat/banding_revisi11.py /tmp/dasar11 /tmp/rev11a kerja/paket [--rinci]` memberi 0 paket gagal. Di semua paket `CEK_NERACA` dan `CEK_TB` nol, jumlah akun neraca TB nol, aset = liabilitas + ekuitas, kas akhir = kas bulan lalu + arus kas bersih, dan tidak ada galat baru. Cek yang berubah dari nol hanya `CEK_HARI_KLAIM` di OPS-38 dan OPS-44.
- R-b06: utang jalan tol Maret = tagihan bulan pertamanya, jadi setoran nol dan tidak lagi negatif.
- R-b04: uang muka OPS-68 = separuh nilai lama, sesuai porsi kredit 50 persen; OPS-67 tetap karena porsi kredit kanal prinsipalnya nol.
- R-a15: di tujuh paket saldo tidak melebihi klaim dua bulan terakhir. OPS-38 di salinan dengan 25 dan 28 hari: seluruh hasil sama dengan rumus lama.
- R-a18: volume hauling ditambah 100.000 di Maret (salinan): nilai kontrak naik 4.009,200 = 100.000 x 40.092.
- R-a19: 30.000 x 28.336 = 850,080.
- R-a11: diuji sendiri (bagian 2); `CEK_HAK_BAHAN` nol; 20 paket E3 lain tanpa perubahan akibat butir ini.
- R-a07: satu produk OPS-35 diberi harga rupiah 1.000.000: harga penawaran 1.490.190, di atas harga perolehan 1.146.300. Rumus lama memberi 190.190.
- R-a22: jam orang PRD-47 dinolkan di salinan: laba turun 127,303 / 147,731 / 136,106, sama dengan porsi SDM langsung; `CEK_ALOKASI` dan neraca nol.
- Skrip tambal: aman dijalankan ulang, juga di atas hasil bangun lengkap. Berhenti dengan galat di 18 dari 18 perusakan sengaja, tanpa menulis satu berkas pun.

**Akun laba rugi TB + laba bersih kumulatif.** Tidak berubah oleh tahap ini di semua paket yang diperiksa (OPS-32, 44, 75, PRD-13, 59, 66, 77) kecuali PRD-80: 55.855,663 / 107.118,133 / 168.312,506 menjadi 55.611,045 / 106.762,824 / 167.586,624. Perubahannya sama dengan turunnya dasar beban tunai kumulatif, jadi sisa itu cara E3 yang lama, bukan akibat akun baru.

## 9. Yang harus dilanjutkan pihak lain
1. `backtest/<KODE>`: `paket/`, `AKUN-TB.csv`, `DAFTAR-INPUT.csv`, `POS-SALDO.csv`, keluaran, kebijakan, dan kunci. Khusus PRD-80, masukan baru memakai id dan akun yang belum ada di `backtest/PRD-80/paket`, jadi segarkan paketnya sebelum menjalankan mesin atau skrip pembuat di tempat.
2. Mutasi pada tabel di bagian 6.
3. Pembangkit workbook. Uji di `/tmp`: OPS-35, 37, 38, 51, 62, 75, 79, PRD-13, 66 terbangun dan cocok penuh dengan mesin. PRD-80, OPS-32, OPS-68, OPS-70, dan kelima paket E7 (OPS-44, 46, 63, PRD-47, 60) berhenti karena baris baru belum punya tempat di susunan (`INPUT_GABUNG`, `PP_KUM_UNIT`, `GTV_P_TUNAI`, `SDM_TANPA_JAM`). PRD-59 dan PRD-77 berhenti karena sisa umur kini berbeda per bulan. Paket lain belum diuji.
4. Skrip kunci lama `skenario_prd61/kunci/hitung.py` masih membaca `PORSI_INTERNAL_PC`.

## 10. Keraguan
1. Beberapa butir juga ada di daftar keputusan pemilik yang masih terbuka: R-a11 (no. 4), R-a12 (no. 8), R-a18 (no. 11). Pemasangan ini bukan persetujuan pemilik.
2. PPN masukan atas pembayaran ambil-atau-bayar tetap diakui saat dibayar (1.788 di Februari), supaya angkanya tidak berubah. Perlakuan pajaknya belum diputuskan.
3. OPS-44: sisa kenaikan nilai kontrak tetap diakui menurut persentase penyelesaian, sehingga sebagian masih mengenai pekerjaan lama. Pengakuan langsung per volume adalah KELAS B.
4. PRD-80: umpan yang dipakai masih sekitar 0,05 persen di atas umpan fisik, dari porsi olah ulang per produk.
5. PRD-80: laba Januari naik 3.658 karena biaya umpan Januari turun, sedangkan saldo pembuka persediaan tidak diubah.
6. Penyebut R-a18 memakai kurva S kumulatif. Bila porsi volume dikoreksi mundur, nilai kontrak yang sudah terkunci tidak ikut dikoreksi.
