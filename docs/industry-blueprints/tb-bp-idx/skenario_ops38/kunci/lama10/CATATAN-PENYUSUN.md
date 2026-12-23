# CATATAN PENYUSUN KUNCI OPS-38 (REKAAN)

Kunci dihitung dari `KEBIJAKAN.md` OPS-38 dan `masukan/` apa adanya (dibaca saja, tidak diubah). Skrip: `/home/claude/skenario_ops38/kunci/` (`hitung.py`, `tulis.py`, `kunci_md.py`; `rakit.py`, `rakit_md.py`, dan tiga berkas `.txt` adalah bahan perakitnya).

## A. Independensi
1. Isi berkas terlarang tidak dibuka. Satu hal perlu disebut: perintah `wc` dengan pola `OPS-38/*.md` ikut menghitung jumlah baris, kata, dan byte `CATATAN-PAKET.md`; isinya tidak tampil dan tidak dibaca. `skenario_ops38/` tidak didaftar isinya.
2. Bagian A–C dan E ditulis baru. Bagian D serta lapis umum disalin dari `skenario_ops41/hitung.py`, lalu disesuaikan sesudah bagian F–N OPS-38 dibaca ulang.
3. KEBIJAKAN memuat angka penanda ("di masukan ini ..."). Angka itu tidak dipakai menghitung, hanya dibandingkan sesudahnya, dan yang dibandingkan cocok: pendapatan 59,54 / 44,93 / 59,79 M; utilisasi 0,8820 / 0,7473 / 0,9001; menganggur Februari 340.301.926; kas 42,07 / 35,40 / 40,61 M; saldo PPN +3,67 / −2,30 / −0,25 M; hak guna 760.214.502; rugi pelepasan 2.870.370.370. Kecocokan ini bukan bukti yang sepenuhnya terpisah, karena penandanya berasal dari dokumen yang sama.

## B. Tafsiran yang dipakai
1. **Tanda `AKUN:`**: debit positif, kredit negatif; laba rugi kumulatif sejak Januari; `SALDO_LABA` = −saldo laba akhir (sudah memuat laba dan dividen, O.2).
2. **Akun bernilai nol ditulis nol** (mis. `KIRIM`, `VARIANS`, `ARM_INPUT_LAIN`, tujuh akun GA). Definisinya nol menurut O.2.
3. **K-13, `HARGA_VOYAGE` dan `HARI_VOYAGE` pasangan tanpa isian** (kapal kontainer × spot, kapal kargo umum × sewa berjangka) = 0, karena mil, jam, dan tarifnya kosong.
4. **K-22, target stok** memakai pemakaian rencana (sesudah selisih pemakaian) bulan berikut dibagi hari kalender bulan berjalan. Terpengaruh: `BELI_UNIT`, `HARGA_RATA`, `SALDO_BAHAN`, utang usaha, PPN masukan, kas.
5. **K-24, K-56**: kasbon memakai beban uang jalan sesudah indeks; utang gaji LANGSUNG memakai gaji termasuk lembur + upah harian dan premi.
6. **K-28, K-28a, K-28b, urutan**: nilai buku per unit dihitung dari saldo akhir bulan lalu sebelum penyusutan bulan itu; porsi kapal yang dilepas tidak disusutkan sejak bulan lepas (revisi 10).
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
108 identitas nol dalam pecahan penuh (daftar di `KUNCI.md` bagian 7), termasuk kas metode langsung. Jumlah akun neraca = 0 dan jumlah akun laba rugi tanpa `IDLE` = −laba bersih kumulatif di tiap bulan. `KUNCI.md` dibangkitkan dari hitungan yang sama, jadi bukan hitungan kedua.

## F. Revisi 10
1. **K-nn yang diubah di hitungan**: K-28a dan K-28b (dasar dan sisa saldo pembuka dikalikan 1 − porsi unit dilepas sejak bulan lepas; cicilan pembelian yang ikut dilepas dikurangkan); K-24, K-66, K-81, K-92 (uang jalan keluar dari overhead tunai engine). Di kas metode langsung, uang jalan sekarang dibayar penuh tanpa PPN dan tanpa utang. Masukan dan saldo pembuka tidak berubah.
2. **Pos kunci yang berubah** (baru dikurangi lama, Rp juta, Jan / Feb / Mar):
   - penyusutan kapal kelolaan, beban pokok, dan penyusutan total 0 / 0 / −196,3; nilai buku kapal kelolaan 0 / 0 / +196,3
   - dasar pembelian non-bahan −366,5 / −250,5 / −373,0; PPN masukan −36,3 / −24,8 / −36,9; setoran PPN 0 / +36,3 / 0; saldo PPN +36,3 / +24,8 / +61,7
   - utang lain-lain −272,8 / −206,5 / −277,7; akrual −59,1 / −44,7 / −60,2; liabilitas modal kerja −295,7 / −226,4 / −233,0
   - arus kas operasi −295,7 / +69,3 / −49,8; kas akhir −295,7 / −226,4 / −276,2
   - pajak kini 0 / 0 / +43,2; laba bersih 0 / 0 / +153,1; total aset −295,7 / −226,4 / −79,9
   - di kunci rinci hanya `PENY_UNIT`, `ASET_UNIT_SALDO`, dan `HPP` tug dan tongkang.
3. **Tafsiran yang berisiko**: batas nol dikenakan lebih dulu, baru batas "paling banyak" (K-28a). Keduanya tidak mengikat di sini, jadi urutannya tidak berpengaruh.
4. Penanda di KEBIJAKAN yang dibandingkan sesudah hitungan selesai: penyusutan Maret 392,59 juta (266,67 + 125,93), kas, dan saldo PPN cocok dengan hitungan ini.
5. Kunci dan skrip sebelum revisi ada di `/home/claude/skenario_ops38/kunci/lama9/`. `hitung.py` dan `kunci_md.py` sekarang diubah langsung; `rakit.py` dan `rakit_md.py` dikunci supaya tidak menimpanya dengan versi lama.
6. Berkas terlarang tidak dibuka isinya. Daftar folder paket sempat menampilkan nama berkas terlarang, tanpa isi.
