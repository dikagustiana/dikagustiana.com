# CATATAN PENYUSUN: kunci OPS-55 (REKAAN)

Skrip: `/home/claude/skenario_ops55/kunci/hitung.py`, `tulis.py`, `kunci_md.py` (jalankan dengan `python3 -I`). Masukan dibaca langsung dari `masukan/*.csv` dan tidak diubah.

## A. Independensi

1. Bahan yang dibaca: `KONTRAK.md`; `KEBIJAKAN.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, dan `masukan/` OPS-55; serta skrip hitung tangan, sebagian kunci, dan catatan penyusun OPS-40 sebagai pola.
2. Tidak ada berkas terlarang yang dibuka. Dari `TAMBAHAN-KUNCI-G.md` hanya bagian "Untuk PENYUSUN KUNCI" yang dibaca, ditambah judul bagian lain yang tampil saat mencari letaknya.
3. BP-SKEMA §1–§3 disebut kebijakan sebagai pendamping, tetapi letaknya di folder terlarang, jadi tidak dibaca.
4. KEBIJAKAN memuat beberapa angka contoh. Hitungan tidak memakainya; angka itu hanya dibandingkan sesudah jadi, dan semuanya cocok: pengunjung terjual Januari, tiket hangus Januari, upah harian Januari, liabilitas sewa awal 321.837.317, faktor serap Februari 0,795, menganggur sekitar 192 juta, laba pelepasan sekitar 1,46 juta.

## B. Tafsiran yang dipakai

1. **K-18, uang muka.** Masa dibaca pada bulan penerimaan. Saldo pembuka 450 juta dan 250 juta tidak pernah diperhitungkan. Terpengaruh: `DIAKUI_MUKA`, `SALDO_MUKA`, piutang, `MK_LIAB`, kas.
2. **K-90, piutang.** Dasarnya pendapatan neto kanal, termasuk belanja pengunjung, dikurangi uang muka yang diperhitungkan. Uang muka diterima, pungutan, komisi, dan aset kontrak tidak masuk hitungan. Terpengaruh: piutang, cadangan, kas.
3. **K-19a, aset kontrak.** Tidak dikurangkan dari piutang, jadi 2 hari pendapatan kapasitas agen tercatat di dua pos. Diikuti apa adanya. Terpengaruh: `ASET_KONTRAK`, `MK_ASET`, kas.
4. **K-19, tiket hangus.** Kas masuk bulan itu, tanpa mengurangi uang muka maupun piutang. Terpengaruh: `L1.15.LAIN`, `AKUN:LAIN_LAIN`, kas.
5. **K-31, menganggur.** Kena bagian tetap kesepuluh pool, termasuk SDM tidak langsung, staf operasi, dan penyusutan. Faktor serap memakai okupansi total (pengunjung dan slot dijumlah lurus). Terpengaruh: `IDLE`, `OVH_T`, `HPP_T`. Jumlah beban pokok tidak berubah.
6. **K-26 dan K-03.** Target stok = pemakaian bulan berikut × hari stok ÷ hari kalender bulan berjalan; Maret memakai pemakaian Maret. Terpengaruh: `BELI_RP`, utang usaha, persediaan.
7. **K-12.** Jam henti dibagi hari jual (Februari 25 hari), bukan hari kalender.
8. **K-84, akun pajak.** `AKUN:PPH25` = angsuran kumulatif; `AKUN:UTANG_PPH` = −(utang bertanda + saldo PPH25), menurut O.2.
9. **K-103, pengukuran kembali.** Rugi 5 juta di Maret dikurangkan di arus operasi, karena kenaikan liabilitasnya nonkas.
10. **Tanda baris `AKUN:`.** Debit positif, kredit negatif. Akun laba rugi kumulatif sejak Januari.
11. **Sel tanpa isian** (misalnya slot venue × kanal loket) ditulis nol di `kunci_rinci.csv`. Akun yang oleh O.2 dinyatakan nol juga ditulis nol di `kunci.csv`.

## C. Pos yang dilewati

`AKUN:HPP` (O.2: tidak muncul di TB paket ini), `AKUN:ELIMINASI`, dan `AKUN:MAP` (keduanya memo). Semua pos POS-LAPORAN dan POS-RINCI terisi.

## D. Yang tidak teruji oleh masukan ini

PPN (semua nol), penarikan revolver, pencairan pinjaman, skenario L1.17, valas, minimum tagihan, kapasitas venue penuh, pengembalian deposit, pembayaran bonus, serta blok konsesi dan konten.

## E. Pemeriksaan sendiri

72 identitas tepat nol pada pecahan penuh: neraca, kas tidak langsung lawan kas metode langsung, mutasi bahan, uang muka, pungutan, deposit, pool (alokasi + menganggur), upah langsung, dan beban pokok. Akun neraca TB berjumlah nol tiap bulan, `tb_awal.csv` berjumlah nol, dan neraca pembuka seimbang.
