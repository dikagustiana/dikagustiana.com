# CATATAN PENYUSUN KUNCI: OPS-52 (REKAAN)

Skrip: `/home/claude/skenario_ops52/kunci/hitung.py`, `tulis.py`, `kunci_md.py` (dijalankan dengan `python3 -I`). Ditulis paling akhir. **Berlaku untuk KEBIJAKAN revisi 10**; perubahannya ada di bagian F.

## A. Independensi

1. Tidak ada berkas terlarang yang dibuka, dicari isinya, atau dijalankan. Yang dibaca: arahan dan kartu tugas, bagian PENYUSUN KUNCI di `TAMBAHAN-KUNCI-G.md` (judul bagian lain ikut terlihat, isinya tidak), `KONTRAK.md`, `KEBIJAKAN.md`, lima berkas masukan, `DAFTAR-INPUT.csv` (sebagian besar), `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, serta contoh OPS-54 (tiga skrip, catatan penyusun, format kunci).
2. Lapis umum mengikuti pola hitungan tangan OPS-54, dibaca ulang terhadap KEBIJAKAN OPS-52. Bagian B sampai E ditulis baru. BP-SKEMA §1–§3 tidak dibaca (di folder terlarang).
3. `masukan/` tidak diubah. Skrip membaca angkanya langsung dari sana.
4. KEBIJAKAN memuat angka contoh hasil hitungan (mis. pendapatan Januari 4.074.797.497,07; porsi terserap 0,982172 / 0,954033 / 0,979830; nilai kini sewa 912.257.402,63; dasar tagihan ritel Maret 712.610.847,48). Angka kunci sama dengan contoh itu. Untuk pos-pos tersebut kecocokan dengan mesin bukan bukti yang sepenuhnya terpisah.

## B. Tafsiran yang dipakai

1. **Akun bernilai nol tetap ditulis.** Bagian O.2 menyebut sejumlah akun nol (mis. `POTONGAN`, `IDLE`, `VARIANS`, `K8_DINAS`, `KIRIM`, `UM_JUAL`, `DERIVATIF`, tujuh akun GA). Semuanya ditulis 0 di `kunci.csv`. Bila mesin tidak memunculkan akun itu, bedanya hanya soal ada atau tidaknya baris.
2. **`AKUN:SALDO_LABA`** = − saldo laba akhir bulan, sudah memuat laba berjalan dan dividen (O.2). Karena itu akun neraca saja sudah berjumlah nol. Akun laba rugi tanpa `IDLE` dan `K8_BENCH` berjumlah tepat − laba bersih kumulatif (O.2).
3. **`AKUN:UTANG_PPN` dan `AKUN:UTANG_PPH`** ditulis bruto menurut O.2: saldo bertanda ditambah kembali PPN masukan atau PPh 25 kumulatif sejak Januari. PPh 29 tidak ditambahkan kembali.
4. **K-65, sisa masa saldo pembuka.** Input `SISA_MASA_AWAL` = 3 di semua bulan dibaca sebagai sisa masa per 31 Des 2026, bukan sisa masa per bulan berjalan. Terpengaruh: beban umum dan saldo dibayar di muka.
5. **K-28, amortisasi.** Masa amortisasi yang dipakai adalah nilai pada bulan yang dihitung. Nilainya 36 di semua bulan, jadi tidak berpengaruh.
6. **K-64, nilai kini.** Memakai pembayaran bulan mulai (30 juta) untuk 36 bulan. Bunga Februari nol dan bunga Maret dihitung dari saldo akhir Februari sesudah pembayaran.
7. **K-71.** Bunga rekening koran dari saldo akhir bulan lalu; penarikan Maret tidak berbunga di Maret.
8. **`L2.E8.UTIL_TOTAL`, `L2.E8.TERSERAP_PCT`, `L3.OPS52.FILL_RATE`, `L2.E8.FAKTOR_SERAP`** ditulis sebagai pecahan, bukan persen dikali 100.
9. **`L3.OPS52.SERAGAM_UNIT`** sebelum selisih pemakaian; **`L2.E8.PAKAI`** sesudahnya (O.1).

## C. Perlakuan yang tampak janggal secara akuntansi (dihitung apa adanya, tidak dibetulkan)

1. **Faktor serap selalu 1 oleh konstruksi.** Orang pengganti dihitung dari kebutuhannya, jadi utilisasinya selalu tepat 1 dan selalu menjadi penentu. Beban kapasitas menganggur tidak akan pernah muncul selama ada tenaga pengganti, walau tenaga tetap menganggur (K-10, K-21, K-31).
2. **Upah tenaga pengganti ikut masuk beban tenaga menganggur**, padahal jamnya terpakai penuh (K-33).
3. (Gugur di revisi 10: utang gaji LANGSUNG kini hanya dihitung di lapis umum.)
4. (Gugur di revisi 10: uang muka kontrak kini kena PPN keluaran saat diterima.)
5. **Lembur tertagih tidak menghasilkan pendapatan**, sedangkan biaya lembur 5% tetap dibebankan (K-16, K-51).
6. **Biaya lembur tidak terkait jam lembur dibayar** (K-10, K-51).
7. **Saldo pembuka aset pengembangan 60 juta tidak diamortisasi** (K-28).
8. **PPN masukan yang tidak dapat dikreditkan (10%) hilang**: tidak masuk beban, dan utang serta pembayaran kas dihitung tanpa bagian itu (K-81, K-91, K-92).
9. **Bunga sewa terlambat satu bulan.** Pembayaran di muka pada awal Februari menyisakan liabilitas yang mestinya berbunga selama Februari, tetapi bunga Februari nol (K-64).
10. **PPh lebih bayar mengurangi liabilitas modal kerja** di Februari dan Maret, dan **pajak tangguhan negatif mengurangi aset** di Maret, tanpa reklasifikasi (K-84, K-85).
11. **Piutang dengan DSO di atas satu bulan** memakai tagihan bulan itu saja dikali 60 ÷ 31, jadi saldonya bisa melebihi tagihan sebulan (K-90).
12. **Penyusutan kantor cabang sewa dan kendaraan dialokasikan menurut jam alat**, sehingga tenaga administrasi dan promotor tidak menanggungnya (K-22, K-29).
13. **BPJS atas pekerja harian tidak dimodelkan** (K-55).

## D. Pos yang dilewati

Tidak ada. Semua akun `AKUN-TB.csv`, semua pos `POS-LAPORAN.csv`, dan semua pos `POS-RINCI.csv` ditulis.

Isian yang tidak dibaca karena hanya memo: `L2.E8.UNIT_ALAT`, `L2.E8.JAM_OPERASI_ALAT`, `L2.E8.HENTI_ALAT_PCT`, `L3.OPS52.JAM_LEMBUR_TERTAGIH`.

## E. Tidak teruji oleh masukan ini

1. Faktor serap di bawah 1, beban kapasitas menganggur, porsi terserap mengenai batas 1, jumlah dibeli nol, plafon rekening koran mengikat, dan saldo PPN lebih bayar.
2. Liabilitas kontrak yang tersisa di akhir bulan (selalu nol) dan dasar tagihan negatif.
3. Diskon kontrak, penolakan volume, input skenario, valas, perjalanan dinas, subkontraktor, porsi pekerjaan ulang, mutu, dan tunggu, serta lini tanpa tenaga baru diterima.
4. `KUNCI.md` dibangkitkan dari hitungan yang sama dengan `kunci.csv`, jadi bukan hitungan kedua. Pemeriksaan yang terpisah hanya kas metode langsung dan neraca saldo dari baris `AKUN:`.
5. Sisa masa saldo pembuka aset pengembangan (kosong), dan PPN atas uang muka yang diakui pada bulan berbeda dari bulan diterimanya.

## F. Revisi 10

Kunci sebelum revisi disimpan di `/home/claude/skenario_ops52/kunci/lama/`. Tidak ada berkas terlarang yang dibuka untuk revisi ini.

**Yang diubah di hitungan**
1. **K-34, K-56, K-96, K-103:** utang gaji engine dan saldo pembukanya dihapus dari liabilitas modal kerja dan arus kas.
2. **K-19, K-80:** uang muka kontrak diterima masuk dasar PPN keluaran; PPN-nya diterima tunai dan tidak masuk piutang.
3. **K-28:** cabang sisa masa saldo pembuka ditambahkan; netral karena isiannya kosong.
4. **O.2:** `K8_HPP` = nilai seragam dipakai; `KAPITALISASI_BIAYA` kredit; `K8_UTANG_GAJI` dihapus.
5. **O.1:** `L2.E8.UTANG_GAJI` diganti `L3.OPS52.UTANG_GAJI_BPJS`; `L3.OPS52.SELISIH_HARI_KAS` ditambahkan.
6. K-02 dan K-90 tidak mengubah rumus. K-15 tetap nol.

**Pos yang berubah (baru − lama, rupiah)**

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| Saldo PPN; PPN keluaran | 0 | 0 | +13.200.000 |
| Beban keuangan bersih | 0 | +312.922 | +576.183 |
| PPh bulan itu | 0 | −68.843 | −126.760 |
| PPh tahun berjalan; utang PPh | 0 | −68.843 | −195.603 |
| Laba bersih | 0 | −244.079 | −449.423 |
| Liabilitas modal kerja | −271.292.200 | −297.374.243 | −262.734.854 |
| Jumlah liabilitas | −240.000.000 | −239.755.921 | −239.306.498 |
| Ekuitas; saldo laba | +240.000.000 | +239.755.921 | +239.306.498 |
| Arus kas operasi | −31.292.200 | −26.326.121 | +34.189.967 |
| Arus kas pendanaan | +31.292.200 | +26.326.121 | −34.189.967 |
| Saldo rekening koran | +31.292.200 | +57.618.322 | +23.428.355 |

Laba sebelum pajak berubah sebesar beban keuangan dengan tanda berlawanan; laba komprehensif sebesar laba bersih. Jumlah aset, kas akhir, pendapatan, beban pokok, dan laba usaha tidak berubah. Pos rinci yang ada di kedua versi tidak berubah.

**Tafsiran baru**
1. **`AKUN:ELIMINASI` dan `AKUN:MAP` ditulis 0** karena arahan mandor meminta semua akun `AKUN-TB.csv`, sedangkan O.2 menyatakan keduanya tidak muncul di TB. Beda dengan mesin hanya soal ada atau tidaknya baris.
2. **`L3.OPS52.UTANG_GAJI_BPJS`** memuat kelompok LANGSUNG saja, termasuk upah harian (O.1). `AKUN:UTANG_GAJI` tetap kelima kelompok.
3. **PPN atas uang muka** dihitung dari nominal di luar PPN, jadi kas diterima 133,2 juta di Maret.
