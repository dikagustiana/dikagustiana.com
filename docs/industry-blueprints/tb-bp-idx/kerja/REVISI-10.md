# Revisi registry 10, tahap 1

Data rekaan. Angka juta rupiah, urut Januari / Februari / Maret, selisih = sesudah dikurangi sebelum. Berkas ini memuat rumus, jadi tertutup bagi penyusun kunci.

## 1. Hasil
- Selesai: R-b01, R-b02, R-b03, R-b05, R-b08, R-b09, R-b10, R-b13, R-b17, dan bagian PRD-60 dari R-a21. Tidak ada butir yang dilewati.
- Skrip: `alat/tambal_revisi10.py`, dipasang di `alat/bangun_semua.sh` sesudah `tambal_sisa7.py`. Pembanding: `alat/banding_revisi10.py`. Skema: `kerja/bp/BP-SKEMA.md` §18.
- Md5 `kerja/bp/*.csv`: lama `640a8aa81bcd403f37a35e2ce6e208a2`, baru `7f657a52baf97fa4333962929b3faf34` (sama di dua kali bangun). 80 paket, 0 gagal.
- Laporan berubah di 11 paket: OPS-49, 50, 52, 53, 54, 63, 67, 68, 70, 73, 74. PRD-60 hanya berubah di TB.
- 68 paket lain: nol sel lama berubah. OPS-69, 76, 78 mendapat satu baris dan satu akun baru bernilai nol (engine E10). `registry-L1.csv` tidak berubah.

## 2. Per butir

**R-b01. Utang gaji tenaga langsung tercatat dua kali.** `registry-L2-E8.csv`, OPS-52, 63, 68, 74, `akun-tambahan-K8.csv`.

| Id | Sebelum | Sesudah |
|---|---|---|
| `L2.E8.IF_LIAB_OPS_LAIN` | `JUMLAH_c(L2.E8.PDPT_MUKA[c]) + L2.E8.UTANG_GAJI` | `JUMLAH_c(L2.E8.PDPT_MUKA[c])` |
| `L3.OPS52.SELISIH_HARI_KAS` | `L1.14.DSO[c] - L2.E8.HARI_UTANG_GAJI` | `L1.14.DSO[c] - L1.9.HARI_BAYAR_GAJI` |
| `L3.OPS52.UTANG_GAJI_BPJS` | `L2.E8.UTANG_GAJI` | `L1.9.UTANG_GAJI[k=LANGSUNG] + L1.9.UTANG_BPJS[k=LANGSUNG]` |

- Label `UTANG_GAJI_BPJS` menjadi "Utang gaji dan utang BPJS tenaga langsung". Baris dan akun yang dihapus ada di bagian 5.
- Utang yang hilang (liabilitas modal kerja turun): OPS-49 116,449 / 133,783 / 121,242; OPS-50 41,558 / 45,757 / 41,558; OPS-52 271,292 / 297,305 / 275,739; OPS-53 99,288 / 109,519 / 99,288; OPS-54 55,935 / 61,765 / 55,935; OPS-63 231,816 / 256,323 / 232,412; OPS-68 139,247 / 153,730 / 139,247; OPS-74 241,835 / 277,707 / 251,846. Sama dengan rencana.
- Memo OPS-52: selisih hari kas turun 2 hari (hari terutang 3 menjadi 5); utang gaji dan BPJS naik 262,845 / 288,971 / 267,165.

**R-b02. Uang muka kontrak masuk dasar PPN saat diterima.** `registry-L2-E8.csv`, `L2.E8.IF_DASAR_PPN` (label dan catatan ikut berubah).
- Sebelum: `L2.E8.IF_DASAR_PIUTANG[c]`
- Sesudah: `(L2.E8.TAGIHAN[c] + L2.E8.UM_KONTRAK_TERIMA[c]) * (L1.0.SATU - L2.E8.PORSI_INTERNAL[c])`
- PPN keluaran bertambah dari butir ini saja: OPS-50 27,5 / 16,5 / 0; OPS-52 0 / 0 / 13,2; OPS-53 33,0 / 0 / 16,5; OPS-54 132,0 / 0 / 33,0; OPS-63 59,4 / 0 / 39,6; OPS-68 64,02 / 0 / 96,03; OPS-74 52,8 / 0 / 39,6; OPS-49 nol. Tabel bagian 3 sedikit lebih kecil karena R-b05 menurunkan PPN atas tagih ulang.

**R-b03. PPN di piutang kanal kredit.** `registry-L2-E12.csv`.
- `L2.E12.IF_DASAR_PIUTANG` (label dan catatan ikut berubah). Sebelum: `L2.E12.TAGIH_KREDIT[c] * (L1.0.SATU - L2.E12.PORSI_INTERNAL[c])`
- Sesudah: `(L2.E12.TAGIH_KREDIT[c] * (L1.0.SATU - L2.E12.PORSI_INTERNAL[c]) + L2.E12.PPN_PIUTANG[c]) / (L1.0.SATU + L1.13.PORSI_KENA_PPN[c] * L1.13.TARIF_PPN)`
- Baris baru `L2.E12.PPN_PIUTANG[c]` = `L2.E12.IF_DASAR_PPN[c] * L2.E12.PORSI_KREDIT[c] * L1.13.PORSI_KENA_PPN[c] * L1.13.TARIF_PPN`
- Piutang: OPS-67 -167,490 / -169,982 / -181,447; OPS-68 -1.179,044 / -949,334 / -1.394,521; OPS-70 -544,392 / -480,678 / -633,015; OPS-73 -713,885 / -576,094 / -841,279. Kanal prinsipal dan kanal tanpa kredit: beda nol.
- `IF_DASAR_PIUTANG` E12 kini setara sebelum PPN, bukan nilai tagihan apa adanya.

**R-b05. Perjalanan untuk pekerjaan tanpa tagihan.** `registry-L2-E8.csv`, `L2.E8.PDPT_TAGIH_DINAS` (catatan ikut berubah).
- Sebelum: `L2.E8.BIAYA_DINAS[p] * L2.E8.TAGIH_DINAS_PCT[p]`
- Sesudah: rumus itu `* JIKA(L2.E8.VOL_KERJA_P[p], L2.E8.VOL_JUAL_P[p] / L2.E8.VOL_KERJA_P[p], L1.0.NOL)`
- Pendapatan: OPS-50 -0,188 / -0,142 / -0,190; OPS-53 -0,090 / -0,030 / -0,152; OPS-54 -1,205 / -0,808 / -1,218; OPS-63 -1,580 / -1,269 / -1,909; OPS-68 0 / 0 / -4,263; OPS-74 -9,036 / -4,532 / -9,108. OPS-49 dan OPS-52 nol.

**R-b08. Akun beban bahan E8.** `L2.E8.BIAYA_BAHAN`: rumus tetap; `arus_saldo` SUBTOTAL menjadi ARUS; `akun_penampung` kosong menjadi "TB:Beban pokok jasa – per lini jasa" (K8_HPP). Hanya TB. Kumulatif: OPS-49 1.968,248 / 3.526,634 / 5.755,472; OPS-50 272,336 / 495,532 / 808,316; OPS-52 16,572 / 32,917 / 64,950; OPS-53 109,257 / 195,682 / 312,025; OPS-54 62,801 / 116,897 / 184,466; OPS-63 1.375,858 / 2.235,372 / 4.036,025; OPS-68 204,216 / 316,721 / 556,812; OPS-74 122,319 / 216,010 / 354,224.

**R-b09. Akun lawan kapitalisasi E8.** `registry-L2-E8.csv`. Dengan `TL` = `(L1.9.BIAYA_SDM[k=TIDAK_LANGSUNG] * L2.E8.PORSI_BERSAMA)` dan `ST` = bentuk yang sama untuk `STAF_PABRIK`:

| Id | Sebelum | Sesudah |
|---|---|---|
| `L2.E8.POOL_SDM_TL` | `(TL) * (L1.0.SATU - L2.E8.PORSI_KAPITAL)` | `TL - L2.E8.KAPITAL_SDM_TL` |
| `L2.E8.POOL_STAF` | `(ST) * (L1.0.SATU - L2.E8.PORSI_KAPITAL)` | `ST - L2.E8.KAPITAL_STAF` |
| `L2.E8.KAPITAL_PENGEMBANGAN` | `(TL + ST) * L2.E8.PORSI_KAPITAL` | `L2.E8.KAPITAL_SDM_TL + L2.E8.KAPITAL_STAF` |
| `L2.E8.KAPITAL_SDM_TL` (baru) | | `L1.9.BIAYA_SDM[k=TIDAK_LANGSUNG] * L2.E8.PORSI_BERSAMA * L2.E8.PORSI_KAPITAL` |
| `L2.E8.KAPITAL_STAF` (baru) | | `L1.9.BIAYA_SDM[k=STAF_PABRIK] * L2.E8.PORSI_BERSAMA * L2.E8.PORSI_KAPITAL` |

- Akun baru `KAPITALISASI_BIAYA` "Pengurang beban – biaya dikapitalisasi ke aset" (lapis 2, beban, saldo normal kredit), di `akun-tambahan-K8.csv`. Hanya TB; nilai pool, kapitalisasi, dan HPP sama persis.
- Kumulatif kredit: OPS-50 21,897 / 51,092 / 65,690; OPS-52 14,598 / 29,196 / 29,196; OPS-53 7,299 / 14,598 / 26,276; OPS-54 29,196 / 65,690 / 94,886; OPS-63 52,258 / 104,516 / 156,774; OPS-74 0 / 35,7 / 71,3 (bagian E8). OPS-49 dan OPS-68 nol.

**R-b10. Akun lawan kapitalisasi E10.** `registry-L2-E10.csv`.
- Baris baru `L2.E10.KAPITAL_PENGURANG` = `L2.E10.KAPITAL_TOTAL`, ARUS, akun `KAPITALISASI_BIAYA`.
- `L2.E10.POOL_SDM_OPS`: `L2.E10.DASAR_SDM - L2.E10.KAPITAL_TOTAL - L2.E10.RD_TOTAL` menjadi `L2.E10.DASAR_SDM - L2.E10.KAPITAL_PENGURANG - L2.E10.RD_TOTAL` (nilai sama).
- Kumulatif kredit: OPS-73 518,792 / 1.051,213 / 1.605,006; OPS-74 521,195 / 1.118,2 / 1.615,1 (bagian E10; saldo akun gabungan 521,195 / 1.153,849 / 1.686,465). OPS-69, 76, 78 nol.

**R-b13 dan R-a21 (PRD-60). Akun perbaikan garansi.** `L3.OPS63.BIAYA_PERBAIKAN_E7` dan `L3.PRD60.BIAYA_PERBAIKAN_GARANSI`: `akun_penampung` "TB:Provisi garansi produk" menjadi "TB:Provisi biaya pemeliharaan". Hanya TB. `K18_PROVISI_GARANSI` OPS-63 (0 / 0 / -15) dan PRD-60 (0 / -40 / -95) hilang dari kedua paket.

**R-b17. Saldo pembuka aset pengembangan E8.** `registry-L2-E8.csv`, netral.
- `L2.E8.SISA_MASA_PENGEMBANGAN` (ASUMSI baru, bulan). Kosong = saldo pembuka tidak diamortisasi.
- `L2.E8.PENGEMBANGAN_AWAL_LEPAS` (MEMO baru) = `MIN(JIKA(BULAN_PERTAMA(L1.1.PERIODE), AWAL(L2.E8.SALDO_PENGEMBANGAN), AWAL(L2.E8.PENGEMBANGAN_AWAL_SISA)), JIKA(BULAN_PERTAMA(L1.1.PERIODE), JIKA(L2.E8.SISA_MASA_PENGEMBANGAN, AWAL(L2.E8.SALDO_PENGEMBANGAN) / L2.E8.SISA_MASA_PENGEMBANGAN, L1.0.NOL), AWAL(L2.E8.PENGEMBANGAN_AWAL_LEPAS)))`
- `L2.E8.PENGEMBANGAN_AWAL_SISA` (MEMO baru) = `JIKA(BULAN_PERTAMA(L1.1.PERIODE), AWAL(L2.E8.SALDO_PENGEMBANGAN), AWAL(L2.E8.PENGEMBANGAN_AWAL_SISA)) - L2.E8.PENGEMBANGAN_AWAL_LEPAS`
- `L2.E8.AMORT_PENGEMBANGAN` = rumus lama `+ L2.E8.PENGEMBANGAN_AWAL_LEPAS`
- Diuji di salinan dengan 36 bulan: beban OPS-50 4,167; OPS-52 dan 53 1,667; OPS-54 5,0; OPS-63 11,111 per bulan. Dengan 2 bulan (OPS-54) amortisasi 90 / 90 / 0. `CEK_NERACA` nol di semua uji.

## 3. Dampak gabungan pada pos laporan
Semua butir bersama. Pos yang tidak disebut di tabel (laba kotor, EBIT, LSP, saldo laba, utang PPh) hanya mengikuti pos di bawah.

**OPS-49**

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| MK_LIAB | -116,449 | -133,783 | -121,242 |
| PINJAMAN (revolver) | 0 | 0 | 96,242 |
| KAS | -91,449 | -108,783 | 0 |
| AK_OPERASI | -91,449 | -17,334 | 12,541 |
| AK_PENDANAAN | 0 | 0 | 96,242 |
| TOTAL_ASET | -91,449 | -108,783 | 0 |
| TOTAL_LIAB | -116,449 | -133,783 | -25,000 |
| EKUITAS | 25,000 | 25,000 | 25,000 |

**OPS-50**

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| PENDAPATAN | -0,188 | -0,142 | -0,190 |
| PPH | -0,041 | -0,031 | -0,042 |
| LABA_BERSIH | -0,147 | -0,111 | -0,148 |
| PPN_KELUARAN | 27,479 | 16,484 | -0,021 |
| SETOR_PPN | 0 | 27,479 | 16,484 |
| SALDO_PPN | 27,479 | 16,484 | -0,021 |
| MK_LIAB | -14,121 | -29,345 | -41,694 |
| PINJAMAN (revolver) | 0 | 0 | 2,100 |
| KAS | 25,733 | 10,397 | 0 |
| AK_OPERASI | 25,733 | -15,335 | -12,497 |
| AK_PENDANAAN | 0 | 0 | 2,100 |
| TOTAL_ASET | 25,733 | 10,397 | 0 |
| TOTAL_LIAB | -14,121 | -29,345 | -39,594 |
| EKUITAS | 39,853 | 39,742 | 39,594 |

**OPS-52**

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| KEUANGAN | 0 | 0,313 | 0,576 |
| PPH | 0 | -0,069 | -0,127 |
| LABA_BERSIH | 0 | -0,244 | -0,449 |
| PPN_KELUARAN | 0 | 0 | 13,200 |
| SALDO_PPN | 0 | 0 | 13,200 |
| MK_LIAB | -271,292 | -297,374 | -262,735 |
| PINJAMAN (revolver) | 31,292 | 57,618 | 23,428 |
| AK_OPERASI | -31,292 | -26,326 | 34,190 |
| AK_PENDANAAN | 31,292 | 26,326 | -34,190 |
| TOTAL_LIAB | -240,000 | -239,756 | -239,306 |
| EKUITAS | 240,000 | 239,756 | 239,306 |

**OPS-53**

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| PENDAPATAN | -0,090 | -0,030 | -0,152 |
| PPH | -0,020 | -0,007 | -0,033 |
| LABA_BERSIH | -0,070 | -0,024 | -0,119 |
| PPN_KELUARAN | 32,990 | -0,003 | 16,483 |
| SETOR_PPN | 0 | 32,990 | -0,003 |
| SALDO_PPN | 32,990 | -0,003 | 16,483 |
| MK_LIAB | -66,318 | -109,549 | -82,865 |
| KAS | 18,611 | -24,643 | 1,922 |
| AK_OPERASI | 18,611 | -43,255 | 26,565 |
| TOTAL_ASET | 18,611 | -24,643 | 1,922 |
| TOTAL_LIAB | -66,318 | -109,549 | -82,865 |
| EKUITAS | 84,930 | 84,906 | 84,787 |

**OPS-54**

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| PENDAPATAN | -1,205 | -0,808 | -1,218 |
| PPH | -0,265 | -0,178 | -0,268 |
| LABA_BERSIH | -0,940 | -0,630 | -0,950 |
| PPN_KELUARAN | 131,867 | -0,089 | 32,866 |
| SETOR_PPN | 0 | 131,867 | -0,089 |
| SALDO_PPN | 131,867 | -0,089 | 32,866 |
| MK_LIAB | 75,667 | -62,296 | -23,780 |
| KAS | 124,727 | -13,866 | 23,700 |
| AK_OPERASI | 124,727 | -138,594 | 37,566 |
| TOTAL_ASET | 124,727 | -13,866 | 23,700 |
| TOTAL_LIAB | 75,667 | -62,296 | -23,780 |
| EKUITAS | 49,060 | 48,430 | 47,480 |

**OPS-63**

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| PENDAPATAN | -1,580 | -1,269 | -1,909 |
| PPH | -0,348 | -0,279 | -0,420 |
| LABA_BERSIH | -1,232 | -0,990 | -1,489 |
| PPN_KELUARAN | 59,226 | -0,140 | 39,390 |
| SETOR_PPN | 0 | 59,226 | -0,140 |
| SALDO_PPN | 59,226 | -0,140 | 39,390 |
| MK_LIAB | -172,937 | -257,089 | -194,069 |
| PINJAMAN (revolver) | 0 | 0 | 167,780 |
| KAS | -144,169 | -229,311 | 0 |
| AK_OPERASI | -144,169 | -85,142 | 61,531 |
| AK_PENDANAAN | 0 | 0 | 167,780 |
| TOTAL_ASET | -144,169 | -229,311 | 0 |
| TOTAL_LIAB | -172,937 | -257,089 | -26,289 |
| EKUITAS | 28,768 | 27,778 | 26,289 |

**OPS-67**

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| BEBAN_JUAL | -1,675 | -0,025 | -0,115 |
| PPH | 0,368 | 0,005 | 0,025 |
| LABA_BERSIH | 1,306 | 0,019 | 0,089 |
| PIUTANG | -167,490 | -169,982 | -181,447 |
| CKPN_SALDO | -1,675 | -1,700 | -1,814 |
| MK_ASET | -165,815 | -168,282 | -179,633 |
| MK_LIAB | 0,368 | 0,374 | 0,399 |
| KAS | 167,490 | 169,982 | 181,447 |
| AK_OPERASI | 167,490 | 2,492 | 11,465 |
| TOTAL_ASET | 1,675 | 1,700 | 1,814 |
| TOTAL_LIAB | 0,368 | 0,374 | 0,399 |
| EKUITAS | 1,306 | 1,326 | 1,415 |

**OPS-68**

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| PENDAPATAN | 0 | 0 | -4,263 |
| BEBAN_JUAL | -7,533 | 1,360 | -2,705 |
| PPH | 1,657 | -0,299 | -0,343 |
| LABA_BERSIH | 5,876 | -1,061 | -1,216 |
| PIUTANG | -1.179,044 | -949,334 | -1.394,521 |
| CKPN_SALDO | -7,533 | -6,173 | -8,878 |
| PPN_KELUARAN | 64,020 | 0 | 95,561 |
| SETOR_PPN | 0 | 64,020 | 0 |
| SALDO_PPN | 64,020 | 0 | 95,561 |
| MK_ASET | -1.171,510 | -943,161 | -1.385,644 |
| MK_LIAB | -73,570 | -152,372 | -42,671 |
| PINJAMAN (revolver) | 0 | 0 | -1.294,627 |
| KAS | 1.233,817 | 925,603 | 181,945 |
| AK_OPERASI | 1.233,817 | -308,213 | 550,969 |
| AK_PENDANAAN | 0 | 0 | -1.294,627 |
| TOTAL_ASET | 62,306 | -17,557 | -1.203,698 |
| TOTAL_LIAB | -73,570 | -152,372 | -1.337,298 |
| EKUITAS | 135,876 | 134,815 | 133,599 |

**OPS-70**

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| BEBAN_JUAL | -1,013 | 0,117 | -0,279 |
| PPH | 0,223 | -0,223 | 0 |
| LABA_BERSIH | 0,790 | 0,106 | 0,279 |
| PIUTANG | -544,392 | -480,678 | -633,015 |
| CKPN_SALDO | -1,013 | -0,896 | -1,174 |
| MK_ASET | -543,379 | -479,782 | -631,841 |
| MK_LIAB | 0,223 | 0 | 0 |
| KAS | 544,392 | 480,678 | 633,015 |
| AK_OPERASI | 544,392 | -63,715 | 152,338 |
| TOTAL_ASET | 1,013 | 0,896 | 1,174 |
| TOTAL_LIAB | 0,223 | 0 | 0 |
| EKUITAS | 0,790 | 0,896 | 1,174 |

**OPS-73**

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| BEBAN_JUAL | -7,139 | 1,378 | -2,652 |
| PPH | 1,571 | -0,303 | 0,583 |
| LABA_BERSIH | 5,568 | -1,075 | 2,068 |
| PIUTANG | -713,885 | -576,094 | -841,279 |
| CKPN_SALDO | -7,139 | -5,761 | -8,413 |
| MK_ASET | -706,746 | -570,333 | -832,866 |
| MK_LIAB | 1,571 | 1,267 | 1,851 |
| KAS | 713,885 | 576,094 | 841,279 |
| AK_OPERASI | 713,885 | -137,791 | 265,185 |
| TOTAL_ASET | 7,139 | 5,761 | 8,413 |
| TOTAL_LIAB | 1,571 | 1,267 | 1,851 |
| EKUITAS | 5,568 | 4,494 | 6,562 |

**OPS-74**

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| PENDAPATAN | -9,036 | -4,532 | -9,108 |
| PPH | -1,988 | -0,997 | -2,004 |
| LABA_BERSIH | -7,048 | -3,535 | -7,105 |
| PPN_KELUARAN | 51,806 | -0,498 | 38,598 |
| SETOR_PPN | 0 | 51,806 | -0,498 |
| SALDO_PPN | 51,806 | -0,498 | 38,598 |
| MK_LIAB | -192,017 | -281,190 | -218,237 |
| KAS | 20,935 | -71,773 | -15,924 |
| AK_OPERASI | 20,935 | -92,708 | 55,848 |
| TOTAL_ASET | 20,935 | -71,773 | -15,924 |
| TOTAL_LIAB | -192,017 | -281,190 | -218,237 |
| EKUITAS | 212,952 | 209,417 | 202,313 |

**PRD-60**: tidak ada pos laporan yang berubah.

## 4. Perubahan masukan (hanya R-b01, delapan paket)
Berkas `backtest/<KODE>/masukan/` dan `skenario_<kode>/tulis_masukan.py` (OPS-54: `tulis.py`). Tiap paket: satu baris isian dibuang, satu baris `saldo_awal.csv` dan satu baris `tb_awal.csv` dibuang, dan nilai saldo laba di kedua berkas itu naik.

| Paket | Isian dibuang (nilai 3) | Saldo pembuka dibuang | Saldo laba lama | Saldo laba baru |
|---|---|---|---|---|
| OPS-49 | `L2.E8.HARI_UTANG_GAJI` | 25 | 7.864,243440 | 7.889,243440 |
| OPS-50 | `L2.E8.HARI_UTANG_GAJI` | 40 | 736,940 | 776,940 |
| OPS-52 | `L2.E8.HARI_UTANG_GAJI` | 240 | 977,150 | 1.217,150 |
| OPS-53 | `L2.E8.HARI_UTANG_GAJI` | 85 | 2.581,500 | 2.666,500 |
| OPS-54 | `L2.E8.HARI_UTANG_GAJI` | 50 | 429,000 | 479,000 |
| OPS-63 | `L3.OPS63.HARI_GAJI_E8` | 30 | 1.863,641646 | 1.893,641646 |
| OPS-68 | `L3.OPS68.HARI_UTANG_GAJI_E8` | 130 | 1.404,533870 | 1.534,533870 |
| OPS-74 | `L3.OPS74.HARI_UTANG_GAJI_E8` | 220 | 6.352,645163 | 6.572,645163 |

Skrip yang diubah dijalankan di salinan `/tmp`: kelima berkas masukan tiap paket sama byte demi byte dengan yang terpasang. Sebelum diubah, skrip lama juga mereproduksi masukan lama. Masukan 72 paket lain tidak berubah.

## 5. Baris dihapus, baru, dan berganti nama
**Dihapus (5 baris, 1 akun):** `L2.E8.UTANG_GAJI`, `L2.E8.HARI_UTANG_GAJI`, `L3.OPS63.HARI_GAJI_E8`, `L3.OPS68.HARI_UTANG_GAJI_E8`, `L3.OPS74.HARI_UTANG_GAJI_E8`; akun `K8_UTANG_GAJI`. Akun `K18_PROVISI_GARANSI` tetap ada di registry, tetapi keluar dari daftar akun OPS-63 dan PRD-60.

**Baru (7 baris, 1 akun):** `L2.E8.KAPITAL_SDM_TL`, `L2.E8.KAPITAL_STAF`, `L2.E8.SISA_MASA_PENGEMBANGAN`, `L2.E8.PENGEMBANGAN_AWAL_LEPAS`, `L2.E8.PENGEMBANGAN_AWAL_SISA`, `L2.E10.KAPITAL_PENGURANG`, `L2.E12.PPN_PIUTANG`; akun `KAPITALISASI_BIAYA`. Akun `K8_HPP` kini berpengisi.

**Id berganti nama:** tidak ada. Label berubah: `L2.E8.IF_DASAR_PPN`, `L2.E12.IF_DASAR_PIUTANG`, `L3.OPS52.UTANG_GAJI_BPJS`.

**Peta:** `PETA-OPS-63`, `-68`, `-74`: rujukan ke baris yang dihapus dialihkan ke `L1.9.HARI_BAYAR_GAJI`.

## 6. Kebijakan yang kira-kira perlu ditulis ulang
Dicari dengan kata kunci, belum dibaca menyeluruh. "§O" = daftar pos rincian dan isi akun TB.

| Paket | Utang gaji engine (b01) | PPN uang muka (b02) | Tagih ulang (b05) | Akun TB (b08, b09, b10, b13) | Saldo pembuka pengembangan (b17) |
|---|---|---|---|---|---|
| OPS-49 | K-134 (hapus), K-155, K-96, §O | K-116, K-155, K-80 | tidak hidup | §O.2 | K-115 |
| OPS-50 | K-34 (hapus), K-02, K-96, K-103, §O | K-19, K-80 | K-15 | §O.2 | K-28 |
| OPS-52 | K-34 (hapus), K-02, K-96, K-103, §O | K-19, K-80 | tidak hidup | §O.2 | K-28 |
| OPS-53 | K-34 (hapus), K-02, K-96, K-103, §O | K-19, K-80 | K-15 | §O.2 | K-28 |
| OPS-54 | K-34 (hapus), K-02, K-96, K-103, §P | K-19, K-80 | K-15 | daftar akun TB | K-28 |
| OPS-63 | K-34 (hapus), K-02, K-144, K-96, §O | K-19, K-144, K-80 | periksa K-142 | §O.2 (juga garansi) | K-28 |
| OPS-68 | K-134 (hapus), K-143, K-56, K-96, §O | K-119, K-143, K-80 | K-115, K-116 | §O.2 | K-128 |
| OPS-74 | K-34 (hapus), K-02, K-243, K-96, §O | K-19, K-240, K-80 | K-15 | §O.2 | K-28 |

R-b03: OPS-67 K-20, K-90; OPS-68 K-20, K-143, K-90; OPS-70 K-20, K-90; OPS-73 K-20, K-240, K-90. OPS-73 juga §O.2 untuk akun kapitalisasi (b10). PRD-60: §O.2 (akun garansi). OPS-69, 76, 78: hanya daftar akun TB, saldo nol.

Yang perlu ditulis eksplisit di kebijakan: saldo pembuka uang muka kontrak dianggap sudah dipungut PPN-nya sebelum horizon; saldo pembuka piutang E12 masih menurut rumus lama, jadi kas Januari memuat penyesuaiannya.

## 7. Beda dari rencana
1. R-b01: `PETA-OPS-52` tidak diubah. Ia merujuk baris L3 OPS-52 yang tetap ada, bukan baris yang dihapus.
2. R-a21 mengusulkan akun dikosongkan. Itu ditolak validator (ASUMSI Rp tanpa akun penampung), jadi dipakai pola R-b13: akun disamakan dengan sel tujuan.
3. R-b17: nama dan perilaku kosong mengikuti rencana. E2 punya blok serupa dengan nama lain, dan di sana sisa masa kosong berarti memakai masa amortisasi. Pola E2 tidak dipakai karena tidak netral di lima paket bersaldo pembuka.
4. Uji R-b08 di rencana menyebut sisa akun laba rugi + laba = `BENCH` saja. Yang benar `BENCH` + `IDLE` + beban penelitian E10. Dengan itu sisanya nol di OPS-50, 52, 53, 54, 63, 67, 68, 70, 73, 74.
5. OPS-49 masih bersisa -590,284 / -995,382 / -1.696,879: persis bahan E5 yang menunggu R-b07.
6. PRD-60 masih bersisa 91,551 / 183,102 / 274,653 sesudah `IDLE`: persis `L2.E7.KAPITAL_PENGEMBANGAN` kumulatif, yang belum punya akun lawan (disebut di R-b09, belum dikerjakan).

## 8. Bukti
- Bangun dua kali: md5 registry dan peta sama. 80 paket, 0 gagal.
- Mesin dijalankan untuk ke-80 paket ke `/tmp/rev10a/<KODE>`: `python3 -I alat/banding_revisi10.py /tmp/dasar10 /tmp/rev10a kerja/paket [--rinci]` memberi 0 paket gagal. `CEK_NERACA` nol dan jumlah akun neraca di TB nol di semua paket (sisa pembulatan jauh di bawah satu rupiah).
- R-b02: per kanal, dasar PPN tiga bulan = (pendapatan neto - kenaikan aset belum ditagih + kenaikan uang muka) x (1 - porsi internal), beda nol di 8 paket. Dasar piutang E8 tidak berubah.
- R-b03: piutang tiap kanal sama dengan rumus tangan di 4 paket.
- Skrip tambal berhenti dengan galat di 7 dari 7 perusakan sengaja (dua rumus E8, rumus E12, rumus E10, akun PRD-60, id baris yang dihapus, daftar akun K8).

## 9. Yang harus dilanjutkan pihak lain
1. **`backtest/<KODE>`**: `DAFTAR-INPUT`, `POS-SALDO`, `POS-RINCI`, `AKUN-TB`, `paket/`, `keluaran/`, kebijakan, dan kunci masih versi lama. `L2.E8.UTANG_GAJI` masih tercantum di `POS-RINCI.csv` dan `POS-SALDO.csv` kedelapan paket E8.
2. **`MUTASI.csv`** (tidak disentuh). Baris yang tidak lagi cocok: mutasi `L2.E8.UTANG_GAJI` di OPS-49, 50, 52, 53, 54, 63; mutasi `L2.E8.POOL_SDM_TL` di OPS-50, 52, 53, 54, 74. Mutasi `L2.E8.IF_DASAR_PIUTANG` di OPS-68 dan OPS-74 masih cocok, tetapi kini hanya mengubah piutang, bukan PPN.
3. **OPS-54**: `skenario_ops54/tulis.py` juga menulis `kunci.csv` dan `kunci_rinci.csv`, dan `hitung.py` masih memakai aturan lama. Jangan jalankan `tulis.py` di tempat sebelum bagian kunci diperbarui; ia akan menulis ulang kunci lama.
4. **`model/`** masih menyebut baris yang dihapus: `susunan_e8.py`, `susunan_ops63.py`, `susunan_ops74.py`, `uji_ubah_ops54.py`, dan `o49x`, `o50x`, `o52x`, `o53x`, `o54x`, `o63x`, `o68x`, `o74x.json`.
