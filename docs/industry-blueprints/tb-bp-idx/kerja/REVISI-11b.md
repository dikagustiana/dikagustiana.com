# Revisi registry 11, tahap b: akun TB

Status: USULAN. Data rekaan. Angka juta rupiah, kumulatif Januari / Februari / Maret. Berkas ini memuat rumus, jadi tertutup bagi penyusun kunci. Tahap a: `kerja/REVISI-11.md`.

## 1. Hasil
- Selesai: R-b07, R-b11, R-b12, sisa R-a09 (E2), akun lawan biaya konversi E2, dan sapuan 80 paket. Tidak ada butir yang dilewati.
- Sapuan menemukan cacat yang sama di E3 dan E4; keduanya ikut diperbaiki. Engine lain (E1, E6, E7, E8, E9, E10, E12) tidak punya sisa di luar akun reklasifikasi.
- TB berubah di 50 paket. Di 30 paket lain TB tetap.
- Sesudah perbaikan, sisa TB laba rugi di 80 paket sama dengan jumlah akun reklasifikasi. Tidak ada sebab lain yang tersisa.
- Skrip: `alat/tambal_revisi11b.py`, dipasang sesudah `tambal_revisi11.py`. Pembanding dan uji tetap: `alat/banding_revisi11b.py`. Skema: BP-SKEMA §21.
- Md5 `kerja/bp/*.csv`: lama `37569c05f626fe38c71ba570c707c69f`, baru `b90b544c673781782db908fe1b6e286a` (sama di dua kali bangun). `registry-L1.csv` tetap `bfce46be...`. 80 paket, 0 gagal.
- Masukan tidak berubah.

## 2. Per butir

**R-b07. Pemakaian bahan E5.** `L2.E5.BIAYA_BAHAN_T` dan `L2.E5.BIAYA_BAHAN_Q`: SUBTOTAL menjadi ARUS, akun `HPP` "Beban pokok penjualan – per produk". Rumus tetap. Catatan `HPP_T` dan `HPP_Q` kini menyebut "bahan lewat akun HPP".

**R-b11. Bunga dikapitalisasi E5.** `L2.E5.BUNGA_KAPITAL`: MEMO menjadi ARUS, akun baru `KAPITALISASI_BUNGA`, fsli "Beban keuangan – bunga dikapitalisasi". Rumus tetap.

**R-b12. Bunga dan overhead proyek E11.**
- Baru `L2.E11.BUNGA_KAP_PENGURANG` = `L2.E11.BUNGA_KAP_TOTAL`, akun `KAPITALISASI_BUNGA`; dibaca `IF_BUNGA_DIKAPITALISASI`.
- Baru `L2.E11.OVH_KAP_PENGURANG` = `JUMLAH_r(L2.E11.OVH_KAPITAL[r])`, akun `KAPITALISASI_BIAYA`.
- `L2.E11.IDLE` menjadi `JUMLAH_g(L2.E11.POOL_NILAI[g]) - L2.E11.OVH_KAP_PENGURANG`. Rumus lamanya pindah ke baris memo baru `L2.E11.OVH_TAK_SERAP`, yang kini menjadi pembanding di `CEK_ALOKASI`.

**R-a09, bagian E2.** Pola E7 dan E8. Baru `L2.E2.KAPITAL_SDM_TL` dan `L2.E2.KAPITAL_STAF` (biaya SDM x porsi bersama x porsi kapital), akun `KAPITALISASI_BIAYA`. `POOL_SDM_TL` dan `POOL_STAF` menjadi biaya SDM dikurangi baris itu; `KAPITAL_PENGEMBANGAN` menjadi jumlah keduanya. Hanya PRD-71 yang bernilai.

**Biaya konversi diserap (E2, E3, E4).** Akun baru `BIAYA_DISERAP`.

| Baris baru | Rumus | Dibaca oleh |
|---|---|---|
| `L2.E2.BIAYA_KONVERSI[p]` | `L2.E2.UPAH_PRODUK[p] + L2.E2.ENERGI[p] + L2.E2.OVH_PRODUK[p]` | `L2.E2.BIAYA_PROD[p]` = jumlah bahan + baris ini |
| `L2.E3.BIAYA_KONVERSI[p]` | bentuk yang sama di E3 | `L2.E3.BIAYA_PROD[p]` = jumlah bahan + baris ini - `KREDIT_IKUTAN[p]` |
| `L2.E4.BIAYA_KONVERSI[h]` | `L2.E4.UPAH_H[h] + L2.E4.OVH_H[h]` | `L2.E4.BIAYA_KOTOR[h]` = `PAKAI_RP_H[h]` + baris ini |

**Rumus yang ditulis ulang.** Validator menolak baris berakun yang tidak dibaca sampai ke laba. Karena itu `BIAYA_PROD` (E2, E3), `BIAYA_KOTOR` (E4), dua pool E2, `KAPITAL_PENGEMBANGAN` (E2), serta `IDLE` dan `IF_BUNGA_DIKAPITALISASI` (E11) dikelompokkan ulang. Nilainya sama secara aljabar. Pola ini sama dengan revisi 10.

## 3. Akun
- **Baru (2)**, di `akun-tambahan-K8.csv`: `BIAYA_DISERAP` "Pengurang beban – biaya konversi diserap ke persediaan dan aset biologis" (37 paket) dan `KAPITALISASI_BUNGA` "Pengurang beban bunga – bunga dikapitalisasi ke aset" (3 paket bernilai). Keduanya bersaldo normal kredit.
- **Berganti isi:** `HPP` bertambah pemakaian bahan E5 (15 paket). Di paket E5 tanpa E2 atau E3, akun itu baru muncul.
- **Kini bernilai:** `KAPITALISASI_BIAYA` di PRD-71 dan PRD-72.
- **Masuk daftar akun dengan nilai nol:** `KAPITALISASI_BIAYA` di paket E2 lain; `KAPITALISASI_BUNGA` di paket E5 tanpa konsesi; `HPP` di OPS-69.

Perubahan saldo akun per paket (kredit negatif). Untuk akun baru, angka ini adalah saldonya.

| Paket | Akun |
|---|---|
| OPS-33 | `BIAYA_DISERAP` -315,466 / -625,855 / -964,784; `HPP` 6,720 / 12,645 / 20,055 |
| OPS-40 | `HPP` 64,752 / 134,144 / 192,952 |
| OPS-43 | `HPP` 186,667 / 388,333 / 533,581 |
| OPS-48 | `HPP` 379,500 / 640,813 / 1.150,240 |
| OPS-49 | `HPP` 590,284 / 995,382 / 1.696,879 |
| OPS-51 | `HPP` 181,080 / 331,923 / 483,717 |
| OPS-55 | `HPP` 751,440 / 1.064,540 / 1.610,915 |
| OPS-56 | `HPP` 179,308 / 321,647 / 494,851 |
| OPS-58 | `HPP` 5.419,977 / 8.789,632 / 14.493,830 |
| OPS-62 | `HPP` 434,804 / 777,522 / 1.258,803 |
| OPS-75 | `HPP` 336,900 / 585,750 / 920,751; `KAPITALISASI_BUNGA` -2.533,333 / -5.146,002 / -7.907,921 |
| OPS-76 | `HPP` 224,706 / 441,946 / 673,392 |
| OPS-78 | `BIAYA_DISERAP` -8.340,054 / -16.370,949 / -25.101,050 |
| OPS-79 | `HPP` 191,552 / 328,210 / 540,686 |
| PRD-01 | `BIAYA_DISERAP` -238,538 / -510,908 / -728,032 |
| PRD-02 | `BIAYA_DISERAP` -418,664 / -885,635 / -1.401,595 |
| PRD-03 | `BIAYA_DISERAP` -163,008 / -340,679 / -521,616 |
| PRD-04 | `BIAYA_DISERAP` -624,857 / -1.297,021 / -2.028,571 |
| PRD-05 | `BIAYA_DISERAP` -448,216 / -935,796 / -1.445,366 |
| PRD-06 | `BIAYA_DISERAP` -290,389 / -557,675 / -859,127 |
| PRD-07 | `BIAYA_DISERAP` -155,855 / -332,933 / -498,059 |
| PRD-08 | `BIAYA_DISERAP` -1.343,651 / -2.856,393 / -4.336,889 |
| PRD-09 | `BIAYA_DISERAP` -5.279,702 / -10.624,526 / -16.155,387 |
| PRD-10 | `BIAYA_DISERAP` -6.479,075 / -12.811,896 / -19.448,221 |
| PRD-11 | `BIAYA_DISERAP` -376,329 / -856,238 / -1.401,736 |
| PRD-12 | `BIAYA_DISERAP` -413,614 / -900,690 / -1.449,693 |
| PRD-14 | `BIAYA_DISERAP` -6.776,422 / -12.628,280 / -20.955,190 |
| PRD-15 | `BIAYA_DISERAP` -1.900,961 / -4.345,893 / -6.703,931 |
| PRD-16 | `BIAYA_DISERAP` -636,419 / -1.432,370 / -2.291,227 |
| PRD-17 | `BIAYA_DISERAP` -679,678 / -1.453,225 / -2.254,111 |
| PRD-18 | `BIAYA_DISERAP` -572,012 / -1.254,917 / -1.937,593 |
| PRD-19 | `BIAYA_DISERAP` -1.401,155 / -3.236,041 / -5.217,244 |
| PRD-20 | `BIAYA_DISERAP` -1.835,115 / -3.838,287 / -5.889,514 |
| PRD-21 | `BIAYA_DISERAP` -2.114,325 / -4.301,771 / -6.720,644 |
| PRD-22 | `BIAYA_DISERAP` -1.903,103 / -3.892,939 / -6.085,582 |
| PRD-23 | `BIAYA_DISERAP` -1.479,727 / -2.923,192 / -4.575,906 |
| PRD-24 | `BIAYA_DISERAP` -1.547,969 / -3.463,888 / -5.237,902 |
| PRD-25 | `BIAYA_DISERAP` -826,001 / -1.766,181 / -2.637,060 |
| PRD-26 | `BIAYA_DISERAP` -506,678 / -1.052,028 / -1.661,102 |
| PRD-45 | `BIAYA_DISERAP` -1.452,903 / -3.190,710 / -5.057,626 |
| PRD-47 | `BIAYA_DISERAP` -826,757 / -1.796,064 / -2.760,240 |
| PRD-57 | `BIAYA_DISERAP` -5.341,047 / -14.296,732 / -22.294,587 |
| PRD-59 | `BIAYA_DISERAP` -3.610,342 / -7.103,010 / -10.845,355 |
| PRD-61 | `BIAYA_DISERAP` -3.789,494 / -8.323,574 / -13.002,258 |
| PRD-65 | `BIAYA_DISERAP` -680,214 / -1.480,508 / -2.283,061 |
| PRD-66 | `BIAYA_DISERAP` -885,842 / -1.920,399 / -2.861,001 |
| PRD-71 | `BIAYA_DISERAP` -3.638,431 / -7.809,827 / -11.931,679; `KAPITALISASI_BIAYA` -138,503 / -277,006 / -415,510 |
| PRD-72 | `HPP` 144,925 / 271,485 / 427,616; `KAPITALISASI_BIAYA` -1.845,370 / -3.441,805 / -5.380,773; `KAPITALISASI_BUNGA` -571,166 / -1.122,678 / -1.740,004 |
| PRD-77 | `BIAYA_DISERAP` -9.076,395 / -16.868,822 / -26.250,590; `HPP` 27,500 / 46,500 / 75,000; `KAPITALISASI_BUNGA` -1.583,333 / -3.170,061 / -4.759,357 |
| PRD-80 | `BIAYA_DISERAP` -55.611,045 / -105.904,946 / -166.728,745 |

## 4. Sisa TB laba rugi, 80 paket
Sisa = jumlah akun laba rugi TB + laba bersih kumulatif. "Diperbaiki" menyebut sebab yang dihilangkan: konversi = biaya konversi diserap; bahan E5 = pemakaian bahan tanpa akun; bunga dan kapitalisasi = dikapitalisasi tanpa akun lawan. Kolom terakhir adalah seluruh sebab sisa sesudahnya.

| Paket | Engine | Sebelum | Diperbaiki | Sesudah | Akun reklasifikasi |
|---|---|---|---|---|---|
| OPS-27 | E1 | 0 / 0 / 11,608 | tidak ada | 0 / 0 / 11,608 | `IDLE` |
| OPS-28 | E1 | 0 / 0 / 25,903 | tidak ada | 0 / 0 / 25,903 | `IDLE` |
| OPS-29 | E1 | 0 / 0 / 24,650 | tidak ada | 0 / 0 / 24,650 | `IDLE` |
| OPS-30 | E1 | 0 / 0 / 12,553 | tidak ada | 0 / 0 / 12,553 | `IDLE` |
| OPS-31 | E1 | 0 / 0 / 11,751 | tidak ada | 0 / 0 / 11,751 | `IDLE` |
| OPS-32 | E1 | 0 / 0 / 6,862 | tidak ada | 0 / 0 / 6,862 | `IDLE` |
| OPS-33 | E1, E2, E5 | 326,528 / 649,168 / 988,790 | konversi, bahan E5 | 17,781 / 35,958 / 44,061 | `IDLE` |
| OPS-34 | E1 | 0 / 0 / 20,597 | tidak ada | 0 / 0 / 20,597 | `IDLE` |
| OPS-35 | E1 | 0 / 0 / 25,606 | tidak ada | 0 / 0 / 25,606 | `IDLE` |
| OPS-36 | E1 | 0 / 0 / 46,660 | tidak ada | 0 / 0 / 46,660 | `IDLE` |
| OPS-37 | E6 | 0 / 118,878 / 118,878 | tidak ada | 0 / 118,878 / 118,878 | `IDLE` |
| OPS-38 | E6 | 0 / 340,302 / 340,302 | tidak ada | 0 / 340,302 / 340,302 | `IDLE` |
| OPS-39 | E1, E6 | 0 / 47,509 / 47,509 | tidak ada | 0 / 47,509 / 47,509 | `IDLE` |
| OPS-40 | E5 | -58,192 / -127,583 / -167,506 | bahan E5 | 6,560 / 6,560 / 25,446 | `IDLE` |
| OPS-41 | E6 | 0 / 34,682 / 34,682 | tidak ada | 0 / 34,682 / 34,682 | `IDLE` |
| OPS-42 | E1, E6 | 0 / 25,977 / 25,977 | tidak ada | 0 / 25,977 / 25,977 | `IDLE` |
| OPS-43 | E5 | -186,667 / -388,333 / -485,981 | bahan E5 | 0 / 0 / 47,600 | `IDLE` |
| OPS-44 | E6, E7 | 0 / 141,327 / 141,327 | tidak ada | 0 / 141,327 / 141,327 | `IDLE` |
| OPS-46 | E7 | 64,288 / 64,288 / 64,288 | tidak ada | 64,288 / 64,288 / 64,288 | `IDLE` |
| OPS-48 | E5 | -379,500 / -569,536 / -1.078,963 | bahan E5 | 0 / 71,277 / 71,277 | `IDLE` |
| OPS-49 | E5, E8 | -180,342 / 104,870 / -245,476 | bahan E5 | 409,942 / 1.100,252 / 1.451,403 | `K8_BENCH` 373,762 / 820,652 / 1.171,803; `IDLE` 36,180 / 279,600 / 279,600 |
| OPS-50 | E8 | 78,874 / 224,028 / 243,815 | tidak ada | 78,874 / 224,028 / 243,815 | `K8_BENCH` 78,874 / 207,376 / 227,163; `IDLE` 0 / 16,652 / 16,652 |
| OPS-51 | E5 | -181,080 / -331,923 / -475,280 | bahan E5 | 0 / 0 / 8,436 | `IDLE` |
| OPS-52 | E8 | 58,093 / 206,562 / 273,364 | tidak ada | 58,093 / 206,562 / 273,364 | `K8_BENCH` |
| OPS-53 | E8 | 96,263 / 388,665 / 490,648 | tidak ada | 96,263 / 388,665 / 490,648 | `K8_BENCH` 96,263 / 363,220 / 465,203; `IDLE` 0 / 25,444 / 25,444 |
| OPS-54 | E8 | 154,842 / 354,608 / 483,357 | tidak ada | 154,842 / 354,608 / 483,357 | `K8_BENCH` 154,842 / 346,349 / 475,098; `IDLE` 0 / 8,259 / 8,259 |
| OPS-55 | E5 | -751,440 / -872,478 / -1.418,853 | bahan E5 | 0 / 192,062 / 192,062 | `IDLE` |
| OPS-56 | E5 | -179,308 / 101,202 / -72,002 | bahan E5 | 0 / 422,849 / 422,849 | `IDLE` |
| OPS-58 | E5 | -4.687,057 / -6.906,555 / -11.821,357 | bahan E5 | 732,920 / 1.883,076 / 2.672,473 | `IDLE` |
| OPS-62 | E5, E6 | -434,804 / -709,768 / -1.191,049 | bahan E5 | 0 / 67,754 / 67,754 | `IDLE` |
| OPS-63 | E7, E8 | 288,964 / 1.097,485 / 1.438,621 | tidak ada | 288,964 / 1.097,485 / 1.438,621 | `K8_BENCH` 288,964 / 962,590 / 1.303,725; `IDLE` 0 / 134,896 / 134,896 |
| OPS-64 | E9 | 303,694 / 621,046 / 938,397 | tidak ada | 303,694 / 621,046 / 938,397 | biaya bersama E9 |
| OPS-67 | E12 | 15,781 / 30,340 / 30,340 | tidak ada | 15,781 / 30,340 / 30,340 | `IDLE` |
| OPS-68 | E8, E12 | 305,419 / 903,763 / 1.079,327 | tidak ada | 305,419 / 903,763 / 1.079,327 | `K8_BENCH` 300,114 / 798,601 / 974,165; `IDLE` 5,305 / 105,162 / 105,162 |
| OPS-69 | E5, E10 | 0 / 200,190 / 391,474 | tidak ada | 0 / 200,190 / 391,474 | `IDLE` |
| OPS-70 | E1, E12 | 0 / 136,154 / 136,154 | tidak ada | 0 / 136,154 / 136,154 | `IDLE` |
| OPS-73 | E10, E12 | 611,909 / 1.539,124 / 3.136,880 | tidak ada | 611,909 / 1.539,124 / 3.136,880 | `K14_BEBAN_RD` 611,909 / 1.243,715 / 1.879,552; `IDLE` 0 / 295,409 / 1.257,328 |
| OPS-74 | E8, E10 | 720,039 / 1.725,124 / 2.616,632 | tidak ada | 720,039 / 1.725,124 / 2.616,632 | `K14_BEBAN_RD` 456,046 / 903,788 / 1.400,740; `K8_BENCH` 263,993 / 734,965 / 932,243; `IDLE` 0 / 86,370 / 283,649 |
| OPS-75 | E5 | 2.196,433 / 4.789,228 / 7.216,146 | bahan E5, bunga | 0 / 228,976 / 228,976 | `IDLE` |
| OPS-76 | E5, E10 | -224,706 / -383,661 / -426,192 | bahan E5 | 0 / 58,285 / 247,200 | `IDLE` |
| OPS-78 | E3, E10 | 8.340,054 / 16.683,087 / 25.821,923 | konversi | 0 / 312,137 / 720,873 | `IDLE` |
| OPS-79 | E5, E6 | -191,552 / -241,121 / -453,597 | bahan E5 | 0 / 87,089 / 87,089 | `IDLE` |
| PRD-01 | E3 | 238,538 / 510,908 / 741,087 | konversi | 0 / 0 / 13,055 | `IDLE` |
| PRD-02 | E3 | 426,890 / 893,861 / 1.409,821 | konversi | 8,226 / 8,226 / 8,226 | `IDLE` |
| PRD-03 | E2 | 166,823 / 344,494 / 525,431 | konversi | 3,815 / 3,815 / 3,815 | `IDLE` |
| PRD-04 | E2, E3 | 624,857 / 1.300,218 / 2.031,767 | konversi | 0 / 3,197 / 3,197 | `IDLE` |
| PRD-05 | E3 | 451,367 / 938,947 / 1.448,518 | konversi | 3,151 / 3,151 / 3,151 | `IDLE` |
| PRD-06 | E4 | 290,389 / 562,748 / 864,200 | konversi | 0 / 5,074 / 5,074 | `IDLE` |
| PRD-07 | E4 | 166,504 / 343,582 / 528,731 | konversi | 10,649 / 10,649 / 30,671 | `IDLE` |
| PRD-08 | E3, E4 | 1.382,110 / 2.894,851 / 4.375,348 | konversi | 38,459 / 38,459 / 38,459 | `IDLE` |
| PRD-09 | E3, E4 | 5.279,702 / 10.709,307 / 16.240,168 | konversi | 0 / 84,781 / 84,781 | `IDLE` |
| PRD-10 | E3, E4 | 6.479,075 / 12.878,955 / 19.515,280 | konversi | 0 / 67,059 / 67,059 | `IDLE` |
| PRD-11 | E3 | 409,217 / 889,125 / 1.434,624 | konversi | 32,887 / 32,887 / 32,887 | `IDLE` |
| PRD-12 | E3 | 438,676 / 925,752 / 1.474,754 | konversi | 25,061 / 25,061 / 25,061 | `IDLE` |
| PRD-13 | E1 | 0 / 0 / 14,378 | tidak ada | 0 / 0 / 14,378 | `IDLE` |
| PRD-14 | E3 | 6.776,422 / 12.722,563 / 21.049,473 | konversi | 0 / 94,283 / 94,283 | `IDLE` |
| PRD-15 | E2, E3 | 1.927,087 / 4.372,019 / 6.730,057 | konversi | 26,126 / 26,126 / 26,126 | `IDLE` |
| PRD-16 | E3 | 681,413 / 1.477,365 / 2.336,222 | konversi | 44,994 / 44,994 / 44,994 | `IDLE` |
| PRD-17 | E2 | 689,825 / 1.463,372 / 2.264,257 | konversi | 10,146 / 10,146 / 10,146 | `IDLE` |
| PRD-18 | E2 | 610,777 / 1.293,682 / 1.976,357 | konversi | 38,764 / 38,764 / 38,764 | `IDLE` |
| PRD-19 | E3 | 1.457,008 / 3.291,895 / 5.273,097 | konversi | 55,853 / 55,853 / 55,853 | `IDLE` |
| PRD-20 | E2, E3 | 1.854,696 / 3.857,868 / 5.909,094 | konversi | 19,581 / 19,581 / 19,581 | `IDLE` |
| PRD-21 | E2 | 2.128,111 / 4.315,557 / 6.734,430 | konversi | 13,785 / 13,785 / 13,785 | `IDLE` |
| PRD-22 | E2 | 1.942,790 / 3.932,626 / 6.125,269 | konversi | 39,687 / 39,687 / 39,687 | `IDLE` |
| PRD-23 | E2 | 1.479,727 / 2.961,999 / 4.614,712 | konversi | 0 / 38,807 / 38,807 | `IDLE` |
| PRD-24 | E2 | 1.613,742 / 3.529,661 / 5.303,675 | konversi | 65,773 / 65,773 / 65,773 | `IDLE` |
| PRD-25 | E2 | 842,994 / 1.783,173 / 2.654,052 | konversi | 16,993 / 16,993 / 16,993 | `IDLE` |
| PRD-26 | E2 | 516,054 / 1.061,404 / 1.670,477 | konversi | 9,376 / 9,376 / 9,376 | `IDLE` |
| PRD-45 | E3 | 1.485,904 / 3.223,711 / 5.090,627 | konversi | 33,001 / 33,001 / 33,001 | `IDLE` |
| PRD-47 | E2, E7 | 903,211 / 1.872,519 / 2.836,695 | konversi | 76,455 / 76,455 / 76,455 | `IDLE` |
| PRD-57 | E3 | 6.313,675 / 15.269,360 / 23.267,215 | konversi | 972,628 / 972,628 / 972,628 | `IDLE` |
| PRD-59 | E3, E4 | 3.610,342 / 7.117,143 / 10.859,488 | konversi | 0 / 14,133 / 14,133 | `IDLE` |
| PRD-60 | E7 | 339,517 / 339,517 / 339,517 | tidak ada | 339,517 / 339,517 / 339,517 | `IDLE` |
| PRD-61 | E2 | 4.132,224 / 8.666,304 / 13.344,988 | konversi | 342,730 / 342,730 / 342,730 | `IDLE` |
| PRD-65 | E3 | 709,144 / 1.509,438 / 2.311,990 | konversi | 28,929 / 28,929 / 28,929 | `IDLE` |
| PRD-66 | E2 | 918,988 / 1.953,545 / 2.894,147 | konversi | 33,146 / 33,146 / 33,146 | `IDLE` |
| PRD-71 | E2 | 4.132,418 / 8.442,316 / 12.702,671 | konversi, kapitalisasi | 355,483 / 355,483 / 355,483 | `IDLE` |
| PRD-72 | E5, E11 | 2.271,611 / 4.647,116 / 7.047,279 | bahan E5, bunga, kapitalisasi | 0 / 354,118 / 354,118 | `IDLE` 0 / 41,788 / 41,788; overhead tak terserap E11 0 / 312,330 / 312,330 |
| PRD-77 | E3, E5 | 10.632,228 / 20.659,465 / 31.602,029 | konversi, bahan E5, bunga | 0 / 667,082 / 667,082 | `IDLE` |
| PRD-80 | E3 | 55.611,045 / 106.762,824 / 167.586,624 | konversi | 0 / 857,878 / 857,878 | `IDLE` |

## 5. Yang tidak diperbaiki dan mengapa
Semua sisa berasal dari akun yang mencatat ulang biaya yang sudah ada menurut sifat. Ini menunggu keputusan pemilik.

| Akun atau baris | Isi yang tercatat ulang |
|---|---|
| `IDLE` | overhead tetap yang tidak terserap, dari akun gaji, penyusutan, dan overhead |
| `K8_BENCH` (E8) | gaji tenaga jasa yang tidak ditagihkan |
| `K14_BEBAN_RD` (E10) | gaji pengembang fase penelitian |
| Overhead proyek tidak terserap (E11, baris `L2.E11.IDLE`) | sama dengan `IDLE`, dengan akun sendiri; PRD-72 312,330 sejak Februari |
| Biaya bersama (E9, baris `L2.E9.BEBAN_BERSAMA`) | biaya SDM dan penyusutan bersama; berbagi akun dengan jasa pendukung investasi; OPS-64 |

Dua yang terakhir tidak ada di daftar akun reklasifikasi pembanding lama. Bila pemilik kelak memilih akun lawan, pola `BIAYA_DISERAP` bisa dipakai untuk kelimanya.

## 6. Kebijakan yang kira-kira perlu disesuaikan
Dicari dengan kata kunci, belum dibaca menyeluruh. Kalimat umum "TB dicatat menurut sifat dan juga lewat beban pokok, jadi tidak sama dengan laba" di isi akun TB kini salah untuk biaya konversi.

| Paket | Bagian |
|---|---|
| E2 dan E3: PRD-04, 08, 09, 10, 11, 14, 15, 16, 17, 19, 20, 21, 23, 24, 25, 26, 45, 47, 57, 59, 61, 65, 66, 71, 77, 80; OPS-78 | isi akun TB (§O.2; PRD-17 §O.3; di sebagian paket gabungan dalam §O) dan K-34 (biaya produksi) |
| E2 dan E3 tanpa bagian isi akun TB yang ditemukan: PRD-01, 02, 03, 05, 12, 18, 22 | K-34; periksa §O |
| E4 tambahan: PRD-08, 10, 59 | K-134, §O.2; PRD-09 §O.2; PRD-06 dan PRD-07 periksa §O |
| OPS-33 | K-125, K-135, §O.2 (`HPP` kini juga memuat bahan ruang makan) |
| OPS-40, 43, 48, 49, 51, 55, 56, 58, 62 | K-24, §O.2 (di OPS-40 kalimatnya tidak ditemukan) |
| OPS-76; OPS-69 (nol) | K-24, §O.3 |
| OPS-79 | K-121, K-123, §O.2 |
| OPS-75 | K-35c, K-35d, §O.2: baris `HPP` "tidak muncul di TB" dan `BUNGA_BANK` "sebelum dikurangi bunga dikapitalisasi" |
| PRD-77 | juga K-143, K-144, K-70, §O.2 |
| PRD-71 | juga K-29b (kapitalisasi pengembangan) |
| PRD-47 | juga §O.2 baris `KAPITALISASI_BIAYA`: "kapitalisasi plant tidak memakai akun ini" kini salah |
| PRD-72 | K-24, K-128, K-130, K-132, K-70, §O |

**Yang harus dinyatakan eksplisit**
1. `BIAYA_DISERAP` = upah, energi, dan overhead yang dibebankan ke produk atau kohort bulan itu, tidak termasuk bahan dan kapasitas menganggur. Nilainya menurut produksi, bukan penjualan. Tandanya kredit dan kumulatif sejak Januari.
2. Selisih antara `BIAYA_DISERAP` dan bagian konversi di beban pokok adalah perubahan persediaan atau aset biologis.
3. `HPP` di paket E5 berisi pemakaian bahan saja; upah, energi, dan overhead layanan tetap di akun menurut sifat.
4. `BUNGA_BANK` tetap bruto; bagian yang dikapitalisasi ada di `KAPITALISASI_BUNGA`.
5. Jumlah akun laba rugi TB kini sama dengan laba laporan, kecuali sebesar akun reklasifikasi.
6. Penjualan dan beban pokok internal tetap dicatat bruto di TB; keduanya saling menutup.

**Mutasi (nomor baris di `tertutup/MUTASI.csv`)**

| Paket | Baris | Mutasi | Keadaan |
|---|---|---|---|
| PRD-20 | 19 | penjualan KW mengurangi biaya produksi mebel | tidak cocok lagi; potongannya kini di `L2.E2.BIAYA_KONVERSI`, atau tulis ulang di `BIAYA_PROD` |
| PRD-71 | 9 | kapitalisasi tidak mengurangi pool SDM tidak langsung | tidak cocok lagi |

Mutasi "tanpa kredit ikutan" atas `L2.E3.BIAYA_PROD` di paket lain masih cocok satu kali.

**Id di `POS-RINCI.csv`.** Tidak ada id yang mati. `BIAYA_PROD`, `BUNGA_KAPITAL`, `KAPITAL_PENGEMBANGAN`, dan `L2.E11.IDLE` tetap bernilai sama; hanya susunan rumus atau akunnya yang berubah.

## 7. Beda dari rencana
1. **R-b12:** rencana memasukkan rumus `IDLE` lama langsung ke `CEK_ALOKASI`. Validator menolaknya karena rumus itu memuat konstanta nol, jadi dibuat baris memo `OVH_TAK_SERAP`.
2. **R-a09, E2:** rencana menyebut satu baris `KAPITAL_LAWAN`. Dipakai dua baris, seperti E7 dan E8 di revisi 10.
3. **E3 dan E4** tidak ada di rencana; ditemukan lewat sapuan.

## 8. Bukti
- (a) Bangun dua kali: md5 sama, 80 paket 0 gagal, L1 tetap.
- (b) Mesin ke-80 paket ke `/tmp/rev11b/<KODE>`, dibanding `/tmp/rev11`: `python3 -I alat/banding_revisi11b.py /tmp/rev11 /tmp/rev11b kerja/paket [--rinci]` memberi 0 paket gagal. Tidak ada sel lama yang hilang. 530 sel L1 dan 1.439 sel engine berbeda di digit terakhir saja, paling besar 0,00000000000000024 rupiah. Sebabnya urutan penjumlahan berubah. Jadi nilainya sama, tetapi perbandingan teks akan menandai sel itu.
- (c) Jumlah akun neraca TB nol di 80 paket; `CEK_NERACA` dan `CEK_TB` nol; saldo akun neraca tidak berubah.
- (d) Sisa = jumlah akun reklasifikasi di 80 paket (bagian 4).
- Skenario volume +7 persen, upah +5 persen, dan energi +10 persen di salinan untuk PRD-06, 24, 59, 71, 72, 80 dan OPS-33, 75: sisa tetap sama dengan akun reklasifikasi, laporan tetap sama dengan tahap a.
- PRD-47: `BIAYA_DISERAP` 826,757 / 1.796,064 / 2.760,240 dan PRD-24 1.547,969 / 3.463,888 / 5.237,902, sama dengan penelusuran penulis kebijakan.
- (e) Skrip tambal aman dijalankan ulang. Berhenti dengan galat di 16 dari 16 perusakan sengaja, tanpa menulis berkas.

## 9. Keraguan dan lanjutan
1. Belum diuji untuk bulan berstatus AKTUAL dengan varians produksi; semua masukan rekaan berstatus BP.
2. `backtest/<KODE>`: `paket/`, `AKUN-TB.csv`, dan kunci akun TB perlu disegarkan untuk 50 paket. Workbook perlu tempat untuk baris `BIAYA_KONVERSI` dan baris E2 serta E11 yang baru; belum diuji di sini.
