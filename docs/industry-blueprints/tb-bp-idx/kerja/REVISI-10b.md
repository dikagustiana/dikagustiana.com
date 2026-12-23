# Revisi registry 10, tahap 2

Data rekaan. Angka juta rupiah, urut Januari / Februari / Maret, selisih = sesudah tahap 2 dikurangi sesudah tahap 1. Berkas ini memuat rumus, jadi tertutup bagi penyusun kunci. Tahap 1: `kerja/REVISI-10.md`.

## 1. Hasil
- Selesai: R-a01, R-a03, R-a04, R-a06, R-a09 (bagian E7), R-a16, R-a17, R-a20, R-b14. Tidak ada butir yang dilewati.
- Skrip: `alat/tambal_revisi10b.py`, dipasang di `alat/bangun_semua.sh` sesudah `tambal_revisi10.py`. Pembanding: `alat/banding_revisi10b.py`. Skema: BP-SKEMA §19.
- Md5 `kerja/bp/*.csv`: lama `7f657a52baf97fa4333962929b3faf34`, baru `fd9ec928279b97d954eb04f7c77b97ff` (sama di dua kali bangun). 80 paket, 0 gagal.
- Laporan berubah di 13 paket: PRD-13, PRD-47, OPS-27, 28, 29, 36, 37, 38, 39, 41, 42, 62, 79. PRD-60 hanya TB. Sama dengan daftar yang diharapkan.
- OPS-30, 35, 44, 46, 63, dan semua paket lain: nol sel lama berubah.
- `registry-L1.csv` dan masukan tidak disentuh. Satu baris cek di PRD-13 di luar rencana (bagian 7 nomor 1).

## 2. Per butir

**R-a01. PRD-13, hitung ganda kadar air.** `registry-L3-PRD-13.csv`.
- `L3.PRD13.HARGA_BELI_KERING`: rumus tetap; `masuk_ke` `L2.E1.HARGA_LOKAL[p]` menjadi kosong. Kini hanya tampilan.
- Baris baru `L3.PRD13.HARGA_BELI_BASAH[p]`, mengisi `L2.E1.HARGA_LOKAL[p]` = `L3.PRD13.PORSI_KONTRAK[p] * L3.PRD13.HARGA_KONTRAK_KG[p] + (L1.0.SATU - L3.PRD13.PORSI_KONTRAK[p]) * L3.PRD13.HARGA_HARIAN_KG[p]`
- Baris baru `L3.PRD13.CEK_KADAR_AIR_JUAL[p]` = `MIN(L1.0.NOL, L3.PRD13.SUSUT_KERING[p] - (L1.0.SATU - L3.PRD13.FAKTOR_KERING[p]))`
- Pembelian turun 147,508 / 120,111 / 108,904.

**R-a03. Jam awak.** `L3.<KODE>.JAM_AWAK_UNIT` di OPS-27, 28, 29, 30, 35, 36 (label dan catatan ikut berubah). Contoh OPS-27:
- Sebelum: `JIKA(JUMLAH_c(L2.E1.UNIT_KANAL[c]), JUMLAH_c(L2.E1.TRIP[c] * L3.OPS27.JAM_TRIP[c]) / JUMLAH_c(L2.E1.UNIT_KANAL[c]), L1.0.NOL)`
- Sesudah: kedua `JUMLAH_c(L2.E1.UNIT_KANAL[c])` menjadi `JUMLAH_p(L2.E1.UNIT_AKTIVITAS[p,s=muat dan kirim])`
- Upah harian sesudah indeks: OPS-27 2,923 / 2,783 / 2,393; OPS-28 2,795 / 2,660 / 2,047; OPS-29 1,141 / 1,098 / 0,890. OPS-30, 35, 36 nol.

**R-a04. Insentif special bid.** `registry-L3-OPS-36.csv`.
- `L3.OPS36.INSENTIF_TOTAL`. Sebelum: `L3.OPS36.MDF_UNIT[p] + L3.OPS36.BACKEND_BID_UNIT[p]`
- Sesudah: `L3.OPS36.MDF_UNIT[p] + JIKA(L2.E1.VOL_JUAL_P[p], L3.OPS36.BACKEND_BID_UNIT[p] * L2.E1.VOL_JUAL_BP[p,c=proyek special bid] / L2.E1.VOL_JUAL_P[p], L1.0.NOL)`
- Label `BACKEND_BID_UNIT` menjadi "Backend special bid per unit terjual di kanal special bid".
- Insentif turun 138,405 / 144,008 / 112,487.

**R-a06. Skenario volume dikali dua kali.** Laten; angka tetap selama skenario volume kosong.
- `L3.OPS39.M3_KONSOL`: `L2.E6.VOL_BP[...]` menjadi `L2.E6.VOL_LAYANAN[...]`; sisanya tetap.
- `L3.OPS42.TRIP_BBM` dan `TRIP_GAS`: rumus lama dibungkus `JIKA(L1.0.SATU + L1.17.SKEN_VOL, (<rumus lama>) / (L1.0.SATU + L1.17.SKEN_VOL), L1.0.NOL)`.

**R-a09, bagian E7. Akun lawan kapitalisasi.** `registry-L2-E7.csv`. `TL` = `(L1.9.BIAYA_SDM[k=TIDAK_LANGSUNG] * L2.E7.PORSI_BERSAMA)`, `ST` = bentuk yang sama untuk `STAF_PABRIK`.

| Id | Sebelum | Sesudah |
|---|---|---|
| `L2.E7.POOL_SDM_TL` | `(TL) * (L1.0.SATU - L2.E7.PORSI_KAPITAL)` | `TL - L2.E7.KAPITAL_SDM_TL` |
| `L2.E7.POOL_STAF` | `(ST) * (L1.0.SATU - L2.E7.PORSI_KAPITAL)` | `ST - L2.E7.KAPITAL_STAF` |
| `L2.E7.KAPITAL_PENGEMBANGAN` | `(TL + ST) * L2.E7.PORSI_KAPITAL` | `L2.E7.KAPITAL_SDM_TL + L2.E7.KAPITAL_STAF` |
| `L2.E7.KAPITAL_SDM_TL` (baru) | | `L1.9.BIAYA_SDM[k=TIDAK_LANGSUNG] * L2.E7.PORSI_BERSAMA * L2.E7.PORSI_KAPITAL` |
| `L2.E7.KAPITAL_STAF` (baru) | | `L1.9.BIAYA_SDM[k=STAF_PABRIK] * L2.E7.PORSI_BERSAMA * L2.E7.PORSI_KAPITAL` |

- Akun `KAPITALISASI_BIAYA` PRD-60 kumulatif (kredit): 91,551 / 183,102 / 274,653. OPS-44, OPS-46, PRD-47: akun baru bernilai nol. OPS-63 sudah punya akun itu dari E8.

**R-a16. Unit yang dilepas masih disusutkan.** `registry-L2-E6.csv`.

| Id | Isi |
|---|---|
| `PORSI_LEPAS[v]` (baru) | `JIKA(AWAL(L2.E6.UNIT_KELOLA[v]), L2.E6.LEPAS_KELOLA[v] / AWAL(L2.E6.UNIT_KELOLA[v]), L1.0.NOL)` |
| `BRUTO_LEPAS[v]` (baru) | `L2.E6.PORSI_LEPAS[v] * AWAL(L2.E6.BRUTO_BARU[v])` |
| `BRUTO_BARU[v]` (baru) | `AWAL(L2.E6.BRUTO_BARU[v]) + L2.E6.CAPEX_UNIT[v] - L2.E6.BRUTO_LEPAS[v]` |
| `CAPEX_SUSUT[v]` (baru) | `L2.E6.CAPEX_UNIT[v] - L2.E6.BRUTO_LEPAS[v]` |
| `UNIT_BUKA_ASAL[v]`, `UNIT_BUKA_AWAL[v]` | rumus lama `* (L1.0.SATU - L2.E6.PORSI_LEPAS[v])` |
| `PENY_UNIT_BARU[v]` | `MIN(GARIS_LURUS(L2.E6.CAPEX_UNIT[v], ...), <batas nilai buku>)` menjadi `MAKS(L1.0.NOL, MIN(GARIS_LURUS(L2.E6.CAPEX_SUSUT[v], ...), <batas nilai buku>))`; batas tetap |

- Penyusutan turun: OPS-37 0 / 12,500 / 12,500; OPS-38 0 / 0 / 196,296; OPS-41 0 / 9,636 / 9,636; OPS-62 0 / 0 / 5,000. OPS-39, 42, 44, 79 nol.

**R-a17. Uang jalan dihitung dua kali.** `L2.E6.IF_OVH_TUNAI`: suku `L2.E6.BEBAN_UJ[v]` dibuang dari `JUMLAH_v(...)`; suku lain tetap. Beban pokok tidak berubah.

| Paket | Utang lain | Akrual | PPN masukan |
|---|---|---|---|
| OPS-37 | -708,833 / -603,488 / -775,521 | -153,567 / -130,744 / -168,014 | -94,259 / -72,484 / -103,127 |
| OPS-38 | -272,824 / -206,463 / -277,722 | -59,106 / -44,730 / -60,168 | -36,280 / -24,798 / -36,931 |
| OPS-39 | -15,633 / -13,612 / -17,254 | -2,371 / -2,064 / -2,617 | -1,455 / -1,144 / -1,606 |
| OPS-41 | -125,292 / -124,071 / -126,712 | -28,501 / -28,224 / -28,824 | -17,494 / -15,647 / -17,692 |
| OPS-42 | -92,631 / -85,438 / -98,890 | -14,048 / -12,957 / -14,997 | -8,622 / -7,183 / -9,205 |
| OPS-62 | -88,239 / -79,113 / -98,359 | -19,270 / -17,277 / -21,480 | -9,856 / -7,982 / -10,987 |
| OPS-79 | -306,459 / -286,004 / -318,603 | -55,771 / -52,048 / -57,981 | -28,527 / -24,046 / -29,657 |

OPS-44 nol (uang jalan kosong).

**R-a20. Nilai kontrak awal terkunci.** `registry-L2-E7.csv`.
- Baris baru `L2.E7.KONTRAK_BERLAKU[r]` = `JIKA(SAMA(L1.1.PERIODE, L2.E7.BULAN_KONTRAK[r]), L1.0.SATU, JIKA(BULAN_PERTAMA(L1.1.PERIODE), JIKA(AWAL(L2.E7.BUKU_PESANAN[r]), L1.0.SATU, L1.0.NOL), AWAL(L2.E7.KONTRAK_BERLAKU[r])))`
- `L2.E7.NILAI_KONTRAK_AWAL`. Sebelum: `JIKA(KOSONG(L2.E7.NILAI_KONTRAK_LANGSUNG[r]), L2.E7.NILAI_RAB[r] * (L1.0.SATU - L2.E7.DISKON_NEGO[r]), L2.E7.NILAI_KONTRAK_LANGSUNG[r])`
- Sesudah: suku tengah menjadi `JIKA(AWAL(L2.E7.KONTRAK_BERLAKU[r]), AWAL(L2.E7.NILAI_KONTRAK_AWAL[r]), L2.E7.NILAI_RAB[r] * (L1.0.SATU - L2.E7.DISKON_NEGO[r]))`
- PRD-47 Maret: nilai kontrak infrastruktur 14.670,004 menjadi 14.421,343; pendapatan -28,495; termin -12,433. Tidak muncul beban kerugian kontrak.

**R-b14. Hari piutang OPS-62 (memo).** `L3.OPS62.HARI_PIUTANG`.
- Sebelum: `JIKA(SAMA(L3.OPS62.F_JASA + L3.OPS62.F_MATERIAL, L1.0.NOL), L1.0.NOL, JIKA(L3.OPS62.F_JASA, (L3.OPS62.F_PIUTANG * L1.1.HARI_KAL) / L3.OPS62.F_JASA, L1.0.NOL) + L3.OPS62.F_MATERIAL)`
- Sesudah: `JIKA(L3.OPS62.F_JASA + L3.OPS62.F_MATERIAL, (L3.OPS62.F_PIUTANG * L1.1.HARI_KAL) / (L3.OPS62.F_JASA + L3.OPS62.F_MATERIAL), L1.0.NOL)`
- Nilai menjadi 35,6 / 34,7 / 33,9 hari.

## 3. Dampak gabungan pada pos laporan
Semua butir bersama. Pos yang tidak disebut (laba kotor, EBIT, LSP, saldo laba, ekuitas, utang PPh) hanya mengikuti pos di bawah.

**PRD-13**

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| HPP | -103,457 | -114,953 | -113,797 |
| EBITDA | 103,457 | 114,953 | 113,797 |
| PPH | 22,760 | 25,290 | 25,035 |
| LABA_BERSIH | 80,696 | 89,663 | 88,762 |
| UTANG_BAHAN | -68,815 | -62,037 | -50,805 |
| PPN_MASUKAN | -4,868 | -3,964 | -3,594 |
| SETOR_PPN | 0 | 4,868 | 1,826 |
| SALDO_PPN | 4,868 | 3,964 | 5,731 |
| MK_ASET | -42,643 | -46,612 | -40,637 |
| MK_LIAB | -41,186 | -10,024 | 28,011 |
| KAS | 82,153 | 206,947 | 327,769 |
| AK_OPERASI | 82,153 | 124,794 | 120,822 |
| TOTAL_ASET | 39,510 | 160,335 | 287,132 |
| TOTAL_LIAB | -41,186 | -10,024 | 28,011 |
| EKUITAS | 80,696 | 170,359 | 259,121 |

**PRD-47**

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| PENDAPATAN | 0 | 0 | -28,495 |
| HPP | 0 | 0 | -0,285 |
| EBITDA | 0 | 0 | -28,211 |
| PPH | 0 | 0 | -6,206 |
| LABA_BERSIH | 0 | 0 | -22,004 |
| PIUTANG | 0 | 0 | -21,369 |
| PPN_KELUARAN | 0 | 0 | -1,162 |
| SALDO_PPN | 0 | 0 | -1,162 |
| MK_ASET | 0 | 0 | -38,053 |
| MK_LIAB | 0 | 0 | -5,789 |
| PINJAMAN (revolver) | 0 | 0 | -10,260 |
| AK_OPERASI | 0 | 0 | 10,260 |
| AK_PENDANAAN | 0 | 0 | -10,260 |
| TOTAL_ASET | 0 | 0 | -38,053 |
| TOTAL_LIAB | 0 | 0 | -16,049 |
| EKUITAS | 0 | 0 | -22,004 |

**OPS-27**

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| HPP | 2,923 | 2,783 | 2,393 |
| EBITDA | -2,923 | -2,783 | -2,393 |
| KEUANGAN | 0 | 0,031 | 0,065 |
| PPH | -0,643 | -0,619 | -0,541 |
| LABA_BERSIH | -2,280 | -2,194 | -1,917 |
| MK_LIAB | -0,172 | -0,765 | -1,417 |
| PINJAMAN (revolver) | 2,452 | 5,240 | 7,809 |
| AK_OPERASI | -2,452 | -2,788 | -2,569 |
| AK_PENDANAAN | 2,452 | 2,788 | 2,569 |
| TOTAL_LIAB | 2,280 | 4,475 | 6,392 |
| EKUITAS | -2,280 | -4,475 | -6,392 |

**OPS-28**

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| HPP | 2,795 | 2,660 | 2,047 |
| EBITDA | -2,795 | -2,660 | -2,047 |
| KEUANGAN | 0 | 0,029 | 0,063 |
| PPH | -0,615 | -0,592 | -0,464 |
| LABA_BERSIH | -2,180 | -2,097 | -1,645 |
| MK_LIAB | -0,164 | -0,732 | -1,340 |
| PINJAMAN (revolver) | 2,344 | 5,009 | 7,263 |
| AK_OPERASI | -2,344 | -2,665 | -2,254 |
| AK_PENDANAAN | 2,344 | 2,665 | 2,254 |
| TOTAL_LIAB | 2,180 | 4,278 | 5,923 |
| EKUITAS | -2,180 | -4,278 | -5,923 |

**OPS-29**

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| HPP | 1,141 | 1,098 | 0,890 |
| EBITDA | -1,141 | -1,098 | -0,890 |
| KEUANGAN | 0 | 0,012 | 0,026 |
| PPH | -0,251 | -0,244 | -0,201 |
| LABA_BERSIH | -0,890 | -0,866 | -0,714 |
| MK_LIAB | -0,067 | -0,299 | -0,553 |
| PINJAMAN (revolver) | 0,957 | 2,055 | 3,023 |
| AK_OPERASI | -0,957 | -1,098 | -0,968 |
| AK_PENDANAAN | 0,957 | 1,098 | 0,968 |
| TOTAL_LIAB | 0,890 | 1,756 | 2,470 |
| EKUITAS | -0,890 | -1,756 | -2,470 |

**OPS-36**

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| HPP | 135,256 | 140,736 | 109,931 |
| EBITDA | -135,256 | -140,736 | -109,931 |
| KEUANGAN | 0 | 0 | 0,496 |
| PPH | -29,756 | -30,962 | -24,294 |
| LABA_BERSIH | -105,499 | -109,774 | -86,133 |
| MK_ASET | -205,192 | -236,272 | -166,694 |
| MK_LIAB | -29,756 | -60,718 | -85,012 |
| PINJAMAN (revolver) | 0 | 39,719 | 0 |
| KAS | 69,936 | 0 | -219,725 |
| AK_OPERASI | 69,936 | -109,655 | -180,005 |
| AK_PENDANAAN | 0 | 39,719 | -39,719 |
| TOTAL_ASET | -135,256 | -236,272 | -386,419 |
| TOTAL_LIAB | -29,756 | -20,999 | -85,012 |
| EKUITAS | -105,499 | -215,273 | -301,407 |

**OPS-37**

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| HPP | 0 | -12,500 | -12,500 |
| PENY_TOTAL | 0 | -12,500 | -12,500 |
| KEUANGAN | 0 | 7,681 | 0 |
| PPH | 0 | 1,060 | 2,750 |
| LABA_BERSIH | 0 | 3,759 | 9,750 |
| UTANG_LAIN | -708,833 | -603,488 | -775,521 |
| AKRUAL | -153,567 | -130,744 | -168,014 |
| PPN_MASUKAN | -94,259 | -72,484 | -103,127 |
| SETOR_PPN | 0 | 94,259 | 72,484 |
| SALDO_PPN | 94,259 | 72,484 | 103,127 |
| MK_LIAB | -768,140 | -660,688 | -836,598 |
| PINJAMAN (revolver) | 768,140 | 0 | 848,090 |
| KAS | 0 | -669,429 | 0 |
| AK_OPERASI | -768,140 | 98,711 | -178,660 |
| AK_PENDANAAN | 768,140 | -768,140 | 848,090 |
| TOTAL_ASET | 0 | -656,929 | 25,000 |
| TOTAL_LIAB | 0 | -660,688 | 11,491 |
| EKUITAS | 0 | 3,759 | 13,509 |

**OPS-38**

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| HPP | 0 | 0 | -196,296 |
| PENY_TOTAL | 0 | 0 | -196,296 |
| PPH | 0 | 0 | 43,185 |
| LABA_BERSIH | 0 | 0 | 153,111 |
| UTANG_LAIN | -272,824 | -206,463 | -277,722 |
| AKRUAL | -59,106 | -44,730 | -60,168 |
| PPN_MASUKAN | -36,280 | -24,798 | -36,931 |
| SETOR_PPN | 0 | 36,280 | 0 |
| SALDO_PPN | 36,280 | 24,798 | 61,729 |
| MK_LIAB | -295,650 | -226,395 | -232,976 |
| KAS | -295,650 | -226,395 | -276,161 |
| AK_OPERASI | -295,650 | 69,256 | -49,766 |
| TOTAL_ASET | -295,650 | -226,395 | -79,864 |
| TOTAL_LIAB | -295,650 | -226,395 | -232,976 |
| EKUITAS | 0 | 0 | 153,111 |

**OPS-39**

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| UTANG_LAIN | -15,633 | -13,612 | -17,254 |
| AKRUAL | -2,371 | -2,064 | -2,617 |
| PPN_MASUKAN | -1,455 | -1,144 | -1,606 |
| SALDO_PPN | 1,455 | 2,600 | 4,206 |
| MK_LIAB | -16,548 | -13,076 | -15,665 |
| KAS | -16,548 | -13,076 | -15,665 |
| AK_OPERASI | -16,548 | 3,472 | -2,589 |
| TOTAL_ASET | -16,548 | -13,076 | -15,665 |
| TOTAL_LIAB | -16,548 | -13,076 | -15,665 |

**OPS-41**

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| HPP | 0 | -9,636 | -9,636 |
| PENY_TOTAL | 0 | -9,636 | -9,636 |
| KEUANGAN | 0 | 0 | 1,192 |
| PPH | 0 | 2,120 | 1,858 |
| LABA_BERSIH | 0 | 7,516 | 6,587 |
| UTANG_LAIN | -125,292 | -124,071 | -126,712 |
| AKRUAL | -28,501 | -28,224 | -28,824 |
| PPN_MASUKAN | -17,494 | -15,647 | -17,692 |
| SETOR_PPN | 0 | 0 | 33,141 |
| SALDO_PPN | 17,494 | 33,141 | 17,692 |
| MK_LIAB | -136,299 | -117,034 | -133,866 |
| PINJAMAN (revolver) | 0 | 119,154 | 139,036 |
| KAS | -136,299 | 0 | 0 |
| AK_OPERASI | -136,299 | 17,145 | -19,882 |
| AK_PENDANAAN | 0 | 119,154 | 19,882 |
| TOTAL_ASET | -136,299 | 9,636 | 19,273 |
| TOTAL_LIAB | -136,299 | 2,120 | 5,169 |
| EKUITAS | 0 | 7,516 | 14,103 |

**OPS-42**

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| KEUANGAN | 0 | 0,981 | 0,922 |
| PPH | 0 | -0,216 | -0,203 |
| LABA_BERSIH | 0 | -0,765 | -0,719 |
| UTANG_LAIN | -92,631 | -85,438 | -98,890 |
| AKRUAL | -14,048 | -12,957 | -14,997 |
| PPN_MASUKAN | -8,622 | -7,183 | -9,205 |
| SETOR_PPN | 0 | 8,622 | 7,183 |
| SALDO_PPN | 8,622 | 7,183 | 9,205 |
| MK_LIAB | -98,056 | -91,428 | -105,101 |
| PINJAMAN (revolver) | 98,056 | 92,193 | 106,585 |
| AK_OPERASI | -98,056 | 5,863 | -14,392 |
| AK_PENDANAAN | 98,056 | -5,863 | 14,392 |
| TOTAL_LIAB | 0 | 0,765 | 1,484 |
| EKUITAS | 0 | -0,765 | -1,484 |

**OPS-62**

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| HPP | 0 | 0 | -5,000 |
| PENY_TOTAL | 0 | 0 | -5,000 |
| PPH | 0 | 0 | 1,100 |
| LABA_BERSIH | 0 | 0 | 3,900 |
| UTANG_LAIN | -88,239 | -79,113 | -98,359 |
| AKRUAL | -19,270 | -17,277 | -21,480 |
| PPN_MASUKAN | -9,856 | -7,982 | -10,987 |
| SETOR_PPN | 0 | 9,856 | 0 |
| SALDO_PPN | 9,856 | 7,982 | 18,969 |
| MK_LIAB | -97,653 | -88,408 | -99,770 |
| PINJAMAN (revolver) | 0 | 0 | 100,870 |
| KAS | -97,653 | -88,408 | 0 |
| AK_OPERASI | -97,653 | 9,244 | -12,462 |
| AK_PENDANAAN | 0 | 0 | 100,870 |
| TOTAL_ASET | -97,653 | -88,408 | 5,000 |
| TOTAL_LIAB | -97,653 | -88,408 | 1,100 |
| EKUITAS | 0 | 0 | 3,900 |

**OPS-79**

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| UTANG_LAIN | -306,459 | -286,004 | -318,603 |
| AKRUAL | -55,771 | -52,048 | -57,981 |
| PPN_MASUKAN | -28,527 | -24,046 | -29,657 |
| SETOR_PPN | 0 | 28,527 | 0 |
| SALDO_PPN | 28,527 | 24,046 | 53,703 |
| MK_LIAB | -333,703 | -314,006 | -322,880 |
| PINJAMAN (revolver) | 0 | 0 | 322,880 |
| KAS | -333,703 | -314,006 | 0 |
| AK_OPERASI | -333,703 | 19,697 | -8,874 |
| AK_PENDANAAN | 0 | 0 | 322,880 |
| TOTAL_ASET | -333,703 | -314,006 | 0 |
| TOTAL_LIAB | -333,703 | -314,006 | 0 |

**PRD-60**: tidak ada pos laporan yang berubah.

## 4. Perubahan masukan
Tidak ada.

## 5. Baris dihapus, baru, dan berganti nama
- **Dihapus:** tidak ada. **Id berganti nama:** tidak ada. **Akun baru:** tidak ada; `KAPITALISASI_BIAYA` masuk daftar akun OPS-44, OPS-46, PRD-47, PRD-60.
- **Baru (9 baris):** `L2.E6.PORSI_LEPAS`, `L2.E6.BRUTO_LEPAS`, `L2.E6.BRUTO_BARU`, `L2.E6.CAPEX_SUSUT`, `L2.E7.KONTRAK_BERLAKU`, `L2.E7.KAPITAL_SDM_TL`, `L2.E7.KAPITAL_STAF`, `L3.PRD13.HARGA_BELI_BASAH`, `L3.PRD13.CEK_KADAR_AIR_JUAL`.
- **Label berubah:** keenam `JAM_AWAK_UNIT` ("Jam awak per unit ditangani muat dan kirim") dan `L3.OPS36.BACKEND_BID_UNIT`.
- **Peta:** `PETA-PRD-13` langkah PR-E2.3 ditambah `L3.PRD13.HARGA_BELI_BASAH`.
- Baris baru yang tidak nol di paket yang laporannya tetap hanya penanda dan memo: `KONTRAK_BERLAKU`, `BRUTO_BARU`, `CAPEX_SUSUT`.

## 6. Kebijakan yang kira-kira perlu ditulis ulang
Dicari dengan kata kunci, belum dibaca menyeluruh. "§O" = daftar pos rincian dan isi akun TB. Paket bertanda (laten) hanya berubah kalimatnya.

| Paket | K-nn |
|---|---|
| PRD-13 | K-26b (butir 5, 6, contoh, dan kalimat "dibeli dengan harga setara kering"), §O, §P |
| OPS-27, OPS-28, OPS-29 | a03: K-15b, K-22; periksa K-15a, K-32, K-33 (tidak di OPS-28), K-52, §O |
| OPS-30, OPS-35 (laten) | a03: K-15b, K-22; periksa K-15a, K-32, K-33 (hanya OPS-35), K-52, §O |
| OPS-36 | a03 (laten): K-15b, K-22; a04: K-28b; periksa K-90, K-93, §O |
| OPS-37 | a16: K-28a (kalimat "tidak mengurangi cicilan"), K-28b; a17: K-24, K-66, K-81, K-92; §O |
| OPS-38 | a16: K-28a, K-28b; a17: K-24, K-66, K-81, K-92; §O |
| OPS-39 | a06: K-110, K-111; a16 (laten): K-28; a17: K-24, K-155, K-66, K-81, K-92; §O |
| OPS-41 | a16: K-28a, K-28b; a17: K-24, K-66, K-81, K-92; §O |
| OPS-42 | a06: K-112; a16 (laten): K-128, K-128a; a17: K-124, K-152, K-66, K-81, K-92; §O |
| OPS-44 (laten) | a16 dan a17: K-14; a20: K-111; a09: K-14, K-144, §O |
| OPS-46 (laten) | a20: K-11, K-12; a09: daftar akun TB |
| OPS-62 | a16: K-124, K-125, K-111; a17: K-120, K-138, K-155, K-66, K-81, K-92; b14: §O.3 |
| OPS-63 (laten) | a20: K-111; a09: K-28, §O.2 |
| OPS-79 | a16 (laten): K-118, K-128a; a17: K-124, K-153, K-66, K-81, K-92; §O |
| PRD-47 | a20: K-111, K-112; a09 (laten): daftar akun TB |
| PRD-60 (laten) | a20: K-11, K-12; a09: K-29b, §O.2 |

**Yang harus dinyatakan eksplisit di kebijakan**
1. Harga beli PRD-13 adalah harga per kg basah; kadar air terima dan standar tidak lagi memengaruhi rupiah, hanya cek dan tampilan.
2. Unit yang dilepas tidak disusutkan di bulan lepas. Porsi yang dilepas dihitung rata-rata per kelas, bukan per unit tertentu.
3. Uang jalan dibayar tunai lewat kasbon: tidak berakrual, tidak berutang, dan tidak berPPN masukan. Saldo pembuka utang lain dan akrual masih menurut cara lama, jadi kas Januari memuat penyesuaiannya.
4. Nilai kontrak dari anggaran terkunci pada nilai bulan kontrak berlaku; kontrak bersaldo pembuka terkunci pada nilai bulan pertama horizon. Nilai kontrak langsung tetap mengikuti isian tiap bulan.
5. Backend special bid OPS-36 dihitung atas unit kanal `proyek special bid` saja.
6. Jam awak dibagi unit berbobot aktivitas muat dan kirim, bukan unit terkirim.

**Mutasi di `tertutup/MUTASI.csv` (nomor baris berkas)**

| Paket | Baris | Mutasi | Keadaan |
|---|---|---|---|
| OPS-36 | 23 | insentif lupa backend special bid | tidak cocok lagi |
| OPS-46 | 3 | nilai kontrak langsung diabaikan | tidak cocok lagi |
| PRD-60 | 11 | pool SDM tidak dikurangi kapitalisasi | tidak cocok lagi |
| PRD-60 | 12 | kapitalisasi tanpa SDM staf | tidak cocok lagi |
| PRD-13 | 18 | harga harian dikali faktor kering | teks masih cocok, tetapi baris itu kini hanya tampilan, jadi tidak mengubah laporan |

Mutasi lain atas baris yang berubah masih cocok satu kali: `JAM_AWAK_UNIT` di enam paket, `IF_OVH_TUNAI` di OPS-39 dan 79, `M3_KONSOL`, `TRIP_BBM`, `TRIP_GAS`.

**Id di `POS-RINCI.csv`.** Tidak ada id yang mati karena tahap 2. Sisa tahap 1: `L2.E8.UTANG_GAJI` masih tercantum di OPS-53, 54, 63, 68, 74 saat diperiksa. Id yang tetap ada tetapi rumusnya berubah: `JAM_AWAK_UNIT` (enam paket), `M3_KONSOL` (OPS-39), `TRIP_BBM` dan `TRIP_GAS` (OPS-42), `IF_OVH_TUNAI` dan `NILAI_KONTRAK_AWAL` (OPS-44), `NILAI_KONTRAK_AWAL` (OPS-46, PRD-47, PRD-60), `KAPITAL_PENGEMBANGAN` E7 (PRD-60).

## 7. Beda dari rencana
1. **R-a01 menambah satu baris cek.** Begitu `HARGA_BELI_KERING` hanya tampilan, isian kadar air terima dan kadar air standar tidak sampai ke akun atau cek mana pun, dan validator menolaknya. Menghapus isian berarti mengubah masukan. Jadi dibuat `CEK_KADAR_AIR_JUAL`: susut pengeringan harus cukup untuk mencapai kadar air standar. Nilainya nol di keempat produk.
2. **R-a16 menambah batas bawah nol** di `PENY_UNIT_BARU`. Tanpa itu, sesudah umur kohort asal habis, bagian negatif membuat penyusutan negatif.
3. **R-a09 memakai dua baris** (`KAPITAL_SDM_TL`, `KAPITAL_STAF`), pola E8 di tahap 1, bukan satu baris `KAPITAL_LAWAN`. Baris tunggal yang tidak dibaca rumus lain ditolak validator karena tidak sampai ke laba.
4. **R-a03:** angka rencana sebelum indeks upah; angka di sini sesudah indeks.
5. **R-a20:** rencana menyebut nilai rugi bisa muncul; di PRD-47 tidak muncul.

## 8. Bukti
- Bangun dua kali: md5 registry dan peta sama; 80 paket, 0 gagal.
- Mesin untuk ke-80 paket ke `/tmp/rev10b/<KODE>`: `python3 -I alat/banding_revisi10b.py /tmp/rev10 /tmp/rev10b kerja/paket [--rinci]` memberi 0 paket gagal. `CEK_NERACA` dan jumlah akun neraca TB nol di semua paket; tidak ada cek yang berubah dari nol menjadi tidak nol.
- R-a01: harga perolehan per unit turun persis sebesar beda harga kering dan basah; ongkos masuk per unit tetap. Cek mutasi persediaan nol.
- R-a03: jam orang muat dan kirim = jumlah trip x jam per trip di enam paket. Sebelumnya 0,9 kali di OPS-27, 28, 29. `CEK_JAM_ORANG` nol.
- R-a04: insentif = MDF x unit + backend bid x unit kanal special bid, beda nol.
- R-a06, skenario volume 10 persen di salinan `/tmp`: layanan armada OPS-42 dan volume gudang OPS-39 menjadi 1,10 kali (sebelumnya 1,21). `CEK_VOLUME_E1_E6_BBM` dan `_GAS` nol (sebelumnya sampai -183.976 dan -84.757).
- R-a16, OPS-41 di salinan: semua mobil penumpang dilepas Februari memberi saldo dan penyusutan nol di Februari dan Maret. Dengan umur 2 bulan dan separuh dilepas, penyusutan pembelian 1.680 / 840 / 0, tidak negatif.
- R-a17: penurunan dasar pembelian lain = beban uang jalan, beda nol di delapan paket E6.
- R-a20: buku pesanan = nilai kontrak efektif - pendapatan kumulatif di PRD-47 dan OPS-46. Sebelumnya beda -248,661 di PRD-47 Maret.
- Skrip tambal berhenti dengan galat di 11 dari 11 perusakan sengaja.

**Sisa TB** (akun laba rugi + laba bersih kumulatif):

| Paket | Akun reklasifikasi yang menunggu keputusan | Sisa lain |
|---|---|---|
| PRD-60 | 339,517 / 339,517 / 339,517 (`IDLE`) | nol |
| OPS-62 | 0 / 67,754 / 67,754 | -434,804 / -777,522 / -1.258,803: bahan E5, menunggu R-b07 |
| OPS-79 | 0 / 87,089 / 87,089 | -191,552 / -328,210 / -540,686: bahan E5, menunggu R-b07 |
| PRD-47 | 76,455 / 76,455 / 76,455 | 826,757 / 1.796,064 / 2.760,240: sudah ada sebelum tahap ini; penyebabnya belum ditelusuri |

Sepuluh paket lain yang laporannya berubah: sisa nol di luar akun reklasifikasi.

## 9. Yang harus dilanjutkan pihak lain
1. `backtest/<KODE>`: `paket/`, `keluaran/`, daftar input, kebijakan, dan kunci untuk 13 paket yang laporannya berubah; kunci akun TB untuk PRD-60; kalimat kebijakan untuk paket laten.
2. Mutasi pada tabel di bagian 6.
3. Workbook di `model/`: 9 baris baru, terutama paket E6 dan E7.
4. R-b07 (bahan E5) dan akun lawan kapitalisasi E2 belum dikerjakan.
5. Nama kanal `proyek special bid` tertulis di rumus OPS-36. Bila anggota kanal diganti nama, insentif backend menjadi nol tanpa galat.
