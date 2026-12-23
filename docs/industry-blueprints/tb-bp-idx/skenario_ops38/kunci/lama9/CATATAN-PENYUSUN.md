# CATATAN PENYUSUN KUNCI OPS-38 (REKAAN)

Kunci dihitung dari `KEBIJAKAN.md` OPS-38 dan `masukan/` apa adanya (dibaca saja, tidak diubah). Skrip: `/home/claude/skenario_ops38/kunci/` (`hitung.py`, `tulis.py`, `kunci_md.py`; `rakit.py`, `rakit_md.py`, dan tiga berkas `.txt` adalah bahan perakitnya).

## A. Independensi
1. Isi berkas terlarang tidak dibuka. Satu hal perlu disebut: perintah `wc` dengan pola `OPS-38/*.md` ikut menghitung jumlah baris, kata, dan byte `CATATAN-PAKET.md`; isinya tidak tampil dan tidak dibaca. `skenario_ops38/` tidak didaftar isinya.
2. Bagian A–C dan E ditulis baru. Bagian D serta lapis umum disalin dari `skenario_ops41/hitung.py`, lalu disesuaikan sesudah bagian F–N OPS-38 dibaca ulang.
3. KEBIJAKAN memuat angka penanda ("di masukan ini ..."). Angka itu tidak dipakai menghitung, hanya dibandingkan sesudahnya, dan yang dibandingkan cocok: pendapatan 59,54 / 44,93 / 59,79 M; utilisasi 0,8820 / 0,7473 / 0,9001; menganggur Februari 340.301.926; kas 42,36 / 35,63 / 40,89 M; saldo PPN +3,63 / −2,32 / −0,31 M; hak guna 760.214.502; rugi pelepasan 2.870.370.370. Kecocokan ini bukan bukti yang sepenuhnya terpisah, karena penandanya berasal dari dokumen yang sama.

## B. Tafsiran yang dipakai
1. **Tanda `AKUN:`**: debit positif, kredit negatif; laba rugi kumulatif sejak Januari; `SALDO_LABA` = −saldo laba akhir (sudah memuat laba dan dividen, O.2).
2. **Akun bernilai nol ditulis nol** (mis. `KIRIM`, `VARIANS`, `ARM_INPUT_LAIN`, tujuh akun GA). Definisinya nol menurut O.2.
3. **K-13, `HARGA_VOYAGE` dan `HARI_VOYAGE` pasangan tanpa isian** (kapal kontainer × spot, kapal kargo umum × sewa berjangka) = 0, karena mil, jam, dan tarifnya kosong.
4. **K-22, target stok** memakai pemakaian rencana (sesudah selisih pemakaian) bulan berikut dibagi hari kalender bulan berjalan. Terpengaruh: `BELI_UNIT`, `HARGA_RATA`, `SALDO_BAHAN`, utang usaha, PPN masukan, kas.
5. **K-24, K-56**: kasbon memakai beban uang jalan sesudah indeks; utang gaji LANGSUNG memakai gaji termasuk lembur + upah harian dan premi.
6. **K-28, K-28a, K-28b, urutan**: nilai buku per unit dihitung dari saldo akhir bulan lalu sebelum penyusutan bulan itu; penyusutan bulan pelepasan tetap penuh.
7. **K-31, K-32**: faktor serap berlaku untuk bagian tetap kesembilan pool, termasuk pool SDM.
8. **K-64**: nilai kini memakai pembayaran bulan mulai (25 juta) untuk 36 bulan, anuitas di muka.
9. **K-83**: beban pajak kini memakai selisih angka kumulatif; rugi fiskal 60 juta dikurangkan sekali dari angka kumulatif.
10. **O.1, `TCE_HARI`**: pembilang memakai seluruh pendapatan kelas (termasuk carteran masuk), pembagi hanya unit-hari terpakai armada sendiri. Itu bunyi definisinya, dan membuat TCE kapal kargo umum lebih tinggi daripada TCE armada sendiri saja.
11. Saldo pembuka utang gaji dan BPJS dipakai seperti di `saldo_awal.csv` (dibulatkan ke rupiah), jadi kas Januari ikut pembulatan itu.

## C. Pos yang dilewati
`AKUN:HPP`, `AKUN:ELIMINASI`, `AKUN:MAP`: kebijakan menyatakan tidak ada akun beban pokok gabungan dan tidak ada eliminasi; `MAP` hanya untuk bulan aktual. Semua pos `POS-LAPORAN.csv` dan `POS-RINCI.csv` terisi.

## D. Tidak teruji oleh masukan ini
Input skenario L1.17, valas, derivatif, dana talangan, PPh final, setoran modal, penarikan rekening koran, tambahan tarif per voyage, input berkelompok `LAIN`, bulan aktual dan varians; batas "paling banyak" pada penyusutan kapal kelolaan dan amortisasi docking; batas unit kelolaan dilepas. `L2.E6.HC_HARIAN` terisi tetapi hanya dipakai cek memo.

## E. Pemeriksaan sendiri
93 identitas nol dalam pecahan penuh (daftar di `KUNCI.md` bagian 7), termasuk kas metode langsung. Jumlah akun neraca = 0 dan jumlah akun laba rugi tanpa `IDLE` = −laba bersih kumulatif di tiap bulan. `KUNCI.md` dibangkitkan dari hitungan yang sama, jadi bukan hitungan kedua.
