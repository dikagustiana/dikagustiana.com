# CATATAN PENYUSUN KUNCI OPS-79

Skrip: `/home/claude/skenario_ops79/kunci/hitung.py`, `tulis.py`, `kunci_md.py` (jalankan dengan `python3 -I`). Masukan dibaca dari `masukan/*.csv` apa adanya; tidak ada yang dibuat atau diubah.

## A. Independensi

1. Tidak ada berkas terlarang yang dibuka, dicari, atau dijalankan. Dari `TAMBAHAN-KUNCI-G.md` yang dibaca hanya bagian "Untuk PENYUSUN KUNCI" dan daftar judul bagiannya. BP-SKEMA §1–§3 disebut KEBIJAKAN sebagai bacaan pendamping, tetapi terlarang di kartu, jadi tidak dibaca.
2. **KEBIJAKAN memuat banyak angka hasil "di masukan ini"** (antara lain pendapatan, beban pokok kedua engine, beban menganggur, overhead tunai, PPN keluaran, saldo PPN, utang PPh, penyusutan total, kas sebelum rekening koran Maret, penarikan rekening koran). Asal angka itu tidak disebut. Angka tersebut terbaca sebelum hitungan ditulis. Tidak ada yang dimasukkan ke skrip hitung; semuanya hanya dibandingkan sesudah hitungan jalan, dan hitungan pertama langsung cocok pada pos yang dibandingkan. Akibatnya kecocokan di pos itu adalah bukti independen yang lebih lemah daripada di pos yang tidak disebut angkanya (misalnya sebagian besar pos rincian, laba bersih, jumlah aset, arus kas operasi).
3. Struktur lapis umum mengikuti pola `skenario_ops40/hitung.py` (diizinkan kartu), ditulis ulang menurut butir bertanda † di OPS-79. Bila OPS-40 punya salah tafsir lapis umum yang juga dipakai mesin, kunci ini tidak akan menemukannya.

## B. Tafsiran yang dipakai

1. **K-18, masa tiket di muka** diambil pada bulan penerimaan. Masukan memakai satu masa untuk semua bulan, jadi pilihan ini tidak diuji. Terpengaruh: `SALDO_MUKA`, piutang, PPN keluaran.
2. **K-19a, aset kontrak** tidak mengurangi piutang, sesuai teks: bagian pendapatan itu ada di piutang dan di aset kontrak sekaligus. Diikuti apa adanya. Terpengaruh: `ASET_KONTRAK`, `MK_ASET`, `AK_OPERASI`.
3. **PPN masukan 90% yang dapat dikreditkan.** Sisa 10% tidak dibebankan di mana pun dan tidak dibayar: utang dan kas memakai faktor 1 + 11% × 90%. Dibaca sebagai "10% pembelian tidak membawa PPN". Terpengaruh: utang usaha, utang lain-lain, PPN, kas.
4. **K-29 dan K-129, pool 3** memuat penyusutan hak guna karena sewa bertujuan PABRIK; dibagi 30 : 70 seperti K-150.
5. **K-64, nilai kini sewa** dihitung ulang tiap bulan dari pembayaran bulan itu; pembayaran sama di ketiga bulan, jadi penyusutannya tetap.
6. **K-65, saldo pembuka dibayar di muka** diamortisasi 200 juta ÷ 12 karena sisa masa kosong.
7. **K-71**: kas minimum dibandingkan dengan kas sebelum rekening koran; bunga rekening koran tetap nol di Maret karena penarikannya di bulan itu.
8. **K-83**: beban pajak kini Februari negatif, karena PPh tahun berjalan turun ke nol.
9. **K-104 dan O.2, akun PPN dan PPh**: `UTANG_PPN` = −(saldo PPN bertanda + PPN masukan kumulatif); `UTANG_PPH` = −(utang PPh bertanda + PPh 25 kumulatif).
10. **O.2, `SALDO_LABA`** memuat laba berjalan, sedangkan akun laba rugi tetap ditulis kumulatif. Jadi jumlah semua akun TB tidak nol; yang nol hanya jumlah akun neraca. `IDLE` tumpang tindih dengan akun sifat (sesuai O.2).
11. **Tanda baris `AKUN:`** debit positif, kredit negatif, seperti `tb_awal.csv`.
12. **Pos rincian berdimensi** ditulis untuk semua anggota, yang tidak berisi bernilai 0. Indeks mengikuti urutan kolom `dimensi` di `POS-RINCI.csv`.
13. **Pembulatan** hanya saat menulis: `kunci.csv` ke rupiah, `kunci_rinci.csv` ke 6 desimal, setengah dibulatkan menjauhi nol.

## C. Pos yang dilewati

Semua 41 pos `POS-LAPORAN.csv` dan 40 pos `POS-RINCI.csv` terisi. Dari 151 akun `AKUN-TB.csv`, 148 ditulis (termasuk yang nol menurut O.2; `HPP` ditulis sejak revisi 11). Tiga tidak ditulis karena O.2 tidak menyebut isinya:
- `K16_LIAB_POIN`: O.3 hanya menyatakan liabilitas poin tidak ada di TB.
- `ELIMINASI` dan `MAP`: akun memo, tidak disebut O.2.

## D. Cabang kebijakan yang tidak diuji masukan ini

Permintaan melebihi kapasitas (K-21), minimum tagihan (K-22), pembelian terpotong ke nol (K-26, K-122), semua faktor skenario (K-08), valas selain harga bahan bakar, pelepasan aset atau kapal, pelunasan rekening koran dan batas plafon (K-71), rugi fiskal awal, pembayaran bonus, batas amortisasi saldo pembuka docking dan kapal, serta blok K-17c.

## E. Pemeriksaan sendiri

89 identitas dengan pecahan penuh (86 sebelum revisi 11), semua nol (daftar di `KUNCI.md` bagian 8). Setiap id di `isian.csv` dipakai di hitungan atau tercatat sebagai memo; skrip berhenti bila ada id yang terlewat. Pemeriksaan ini menguji konsistensi hitungan sendiri, bukan kebenaran tafsiran.

## F. Revisi 10

Kunci dan skrip sebelum revisi disimpan di `/home/claude/skenario_ops79/kunci/lama9/`. Masukan tidak disentuh.

**K-nn yang diubah di hitungan:** K-138 (overhead tunai E6 tanpa tunjangan awak; mengalir ke K-66, K-81, K-92) dan K-128a (aturan pelepasan kapal, termasuk laba pelepasan di lain-lain dan hasil kas di investasi; laten, semua nol di masukan ini). Isian kapal dilepas di K-118 ikut dibaca dan kosong.

**Pos kunci yang berubah (baru − lama; Januari / Februari / Maret, rupiah):**

| Pos | Januari | Februari | Maret |
|---|---:|---:|---:|
| Pembelian non-bahan | −288.148.000 | −242.891.294 | −299.565.930 |
| PPN masukan | −28.526.652 | −24.046.238 | −29.657.028 |
| Setoran PPN | 0 | 28.526.652 | 0 |
| Saldo PPN | 28.526.652 | 24.046.238 | 53.703.265 |
| Utang lain-lain (saldo turun) | −306.459.341 | −286.004.499 | −318.602.861 |
| Akrual (saldo turun) | −55.770.580 | −52.048.134 | −57.980.502 |
| Liabilitas modal kerja | −333.703.269 | −314.006.396 | −322.880.099 |
| Arus kas operasi | −333.703.270 | 19.696.874 | −8.873.703 |
| Kas akhir dan jumlah aset | −333.703.269 | −314.006.396 | 0 |
| Rekening koran | 0 | 0 | 322.880.099 |

Pendapatan, beban pokok, laba, PPh, ekuitas, dan seluruh `kunci_rinci.csv` tidak berubah (md5 rinci sama).

**Tidak teruji masukan ini:** seluruh aturan pelepasan kapal di K-128a. Cabang itu dicoba di memori dengan pelepasan rekaan (masukan tidak diubah): penyusutannya sama dengan hitungan langsung dan semua pemeriksaan tetap nol.

**Tafsiran baru:** potongan cicilan pembelian baru memakai umur manfaat di bulan lepas (laten).

**Pemeriksaan:** kas metode langsung kini membayar tunjangan awak terpisah, tanpa PPN dan utang. 86 identitas tetap nol.

**Independensi:** KEBIJAKAN dan daftar revisi yang dibaca memuat angka penanda baru; tidak dipakai di hitungan. Isi berkas terlarang tidak dibaca. Satu perintah `wc` atas `*.md` di folder paket menampilkan jumlah baris `CATATAN-PAKET.md` dan `SELISIH.md`, dan `ls` menampilkan nama berkas; isinya tidak ditampilkan.

## G. Revisi 11

Kunci dan skrip sebelum revisi disimpan di `/home/claude/skenario_ops79/kunci/lama10/`. Masukan tidak disentuh (md5 kelima berkas sama).

**Yang diubah di hitungan:** K-127 (piutang klaim dua bagian, masing-masing dibatasi); akun HPP = biaya makanan penumpang kumulatif; akun baru KAPITALISASI_BUNGA nol; K-17c (batas utang kontraktor, laten).

**Pos laporan yang berubah (baru − lama; Januari tidak berubah):**

| Pos | Februari | Maret |
|---|---:|---:|
| Kas akhir | 51.000.000 | 0 |
| Aset modal kerja | −51.000.000 | 42.000.000 |
| Arus kas operasi | 51.000.000 | −93.000.000 |
| Arus kas pendanaan (penarikan rekening koran) | 0 | 42.000.000 |
| Arus kas bersih | 51.000.000 | −51.000.000 |
| Jumlah aset | 0 | 42.000.000 |
| Jumlah liabilitas | 0 | 42.000.000 |

Laba dan ekuitas tidak berubah. `kunci_rinci.csv` tidak berubah satu baris pun.

**Akun TB (Januari / Februari / Maret):** HPP 191.552.026 / 328.209.778 / 540.686.406 (dulu tidak ditulis). KAPITALISASI_BUNGA 0 / 0 / 0 (baru). ARM_PIUTANG_KLAIM 0 / 84.000.000 / 42.000.000 (dulu 0 / 135.000.000 / 0). KAS Februari +51.000.000 dan UTANG_BANK Maret −42.000.000 (kredit bertambah). Akun lain sama dengan kunci lama.

**Kontrol TB:** jumlah akun neraca nol, dan jumlah akun laba rugi tanpa IDLE + laba bersih kumulatif nol, di ketiga bulan, tanpa penyesuaian. Tiga butir baru memeriksa isi akun HPP terhadap pemakaian makanan; 89 butir semuanya tepat nol.

**Tidak teruji masukan ini:** batas utang kontraktor K-17c, dan klaim yang umurnya lebih dari satu bulan sesudah bulan terjadinya. Aturan kontraktor ditulis di skrip, tetapi skrip berhenti bila biaya konstruksi diisi karena hitungan konsesi lainnya tidak ada.

**Tafsiran:** di bagian (b), hari klaim yang dipakai adalah isian bulan berjalan, bukan isian bulan terjadinya klaim. Isian sama di semua bulan, jadi tidak teruji.

**Independensi:** KEBIJAKAN dan daftar revisi memuat angka penanda baru (piutang klaim, kas sebelum revolver, dan penarikan Maret). Angka itu hanya dibandingkan sesudah hitungan jalan, dan cocok. Isi berkas terlarang tidak dibaca; `ls` atas folder paket menampilkan nama berkasnya.
