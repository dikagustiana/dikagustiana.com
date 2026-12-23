# CATATAN PENYUSUN: kunci OPS-75 (REKAAN)

Skrip: `/home/claude/skenario_ops75/kunci/hitung.py`, `tulis.py`, `kunci_md.py` (jalankan dengan `python3 -I`, urut seperti itu). `masukan/` hanya dibaca, tidak diubah.

## A. Independensi
1. Tidak ada berkas terlarang yang dibuka, dicari, atau dijalankan. Satu `ls` pada `skenario_ops75/` memperlihatkan **nama** `tulis_masukan.py`; isinya tidak dibaca. `grep` judul pada `TAMBAHAN-KUNCI-G.md` memperlihatkan judul bagian lain, tanpa isinya.
2. BP-SKEMA disebut KEBIJAKAN sebagai bacaan pendamping tetapi terlarang di kartu, jadi tidak dibaca.
3. KEBIJAKAN sendiri memuat hasil hitung (mis. beban menganggur Februari, saldo PPN Januari dan Februari, penarikan rekening koran). Angka itu tidak dipakai sebagai masukan, hanya dibandingkan sesudah hitungan jadi; 16 di antaranya diuji di `periksa()` dan semuanya cocok. Untuk pos itu kunci tidak sepenuhnya buta.
4. Lapis umum ditulis ulang untuk paket ini, dengan pola `skenario_ops40/hitung.py` sebagai acuan.

## B. Tafsiran yang dipakai
1. **Tanda `AKUN:`**: debit positif, kredit negatif, sama dengan `tb_awal.csv`. Akun laba rugi kumulatif sejak Januari.
2. **Akun bernilai nol (O.2)** tetap ditulis sebagai baris 0. Sejak revisi 11 `HPP` ditulis dan bernilai (lihat bagian F).
3. **UTANG_PPN dan UTANG_PPH**: −(saldo bertanda + akun PPN_MASUK atau PPH25 kumulatif), sesuai O.2. Karena PPN_MASUK tidak pernah dipindah, UTANG_PPN tampil bruto dan terus membesar.
4. **K-35c, batas bunga dikapitalisasi**: batas diuji per perjanjian terhadap bunga kedua fasilitas. Hanya bandara yang berisi, jadi cara membagi batas antarperjanjian tidak teruji.
5. **K-35e, porsi amortisasi**: sisa lalu lintas dibaca dari isian bulan itu, dasarnya saldo lalu + penambahan bulan itu.
6. **K-35g**: dasar bagi hasil adalah pendapatan neto seluruh kanal sebelum dikurangi biaya layanan pembayaran dan sebelum penerimaan di muka yang diperhitungkan.
7. **K-18**: hanya penerimaan sejak Januari 2027 yang diperhitungkan; saldo pembuka Rp800 juta tidak bergerak.
8. **K-19a dan K-90**: aset kontrak tidak mengurangi piutang, sehingga sebagian pendapatan tercatat di keduanya. Diikuti apa adanya.
9. **K-57 dan K-103**: pengukuran kembali Rp40 juta (Maret) dikurangkan di arus kas operasi supaya kenaikan liabilitas nonkas tidak menjadi kas.
10. **K-64**: nilai kini memakai 24 kali pembayaran bulan mulai; pembayaran pertama tidak didiskonto.
11. **PEML_RUTIN_LAJUR (O.1)**: pool pemeliharaan bangunan dan peralatan masuk seluruhnya (sebelum dikurangi bagian menganggur dan tanpa dibagi per tipe); material hanya tipe lajur.
12. **F_ADP (O.1)**: saldo hak perjanjian yang sisa lalu lintasnya kosong, yaitu bandara; rel bersaldo nol.
13. **BIAYA_UNIT (O.1)**: beban pokok penjualan laporan − biaya konstruksi, termasuk beban menganggur.
14. **Pembulatan**: `kunci.csv` ke rupiah (setengah menjauhi nol), `kunci_rinci.csv` 6 desimal. Penjumlahan angka bulat bisa berbeda Rp1.
15. **K-62**: umur dihitung dari bulan perolehan. Tidak ada aset yang umurnya habis di horizon.

## C. Pemeriksaan
148 butir `periksa()` (122 sebelum revisi 11) bernilai nol tepat (pecahan penuh): neraca pembuka, neraca tiap bulan, kas awal + arus bersih, kas metode langsung lawan tidak langsung, mutasi saldo konsesi, di muka, dan bahan, pool habis, angka contoh KEBIJAKAN. `tulis.py` menambah dua: akun neraca TB berjumlah nol tiap bulan, dan laba menurut akun sifat sama dengan laba laporan sesudah disesuaikan hanya untuk beban menganggur (akun `IDLE`) yang dicatat ganda.
Kas metode langsung memakai aliran yang sama dari skrip yang sama; ia menangkap salah penyajian, bukan salah tafsir.

## D. Pos dilewati
Semua pos `POS-LAPORAN.csv` dan `POS-RINCI.csv` terisi. Akun yang dilewati: `ELIMINASI` dan `MAP` (jenis memo, tanpa isi di KEBIJAKAN).

## E. Tidak teruji oleh masukan ini
Pro rata saat permintaan melebihi kapasitas; batas bunga dikapitalisasi; porsi amortisasi dibatasi 1; plafon dan pelunasan rekening koran; input skenario; valas; garis lurus hak; pajak lebih bayar (utang PPh tetap positif); bulan aktual; semua blok K-17; bonus dibayar; penerimaan di muka yang masanya habis di dalam horizon.

## F. Revisi 11
Kunci dan skrip lama disimpan di `/home/claude/skenario_ops75/kunci/lama10/`.
1. **K-35b (hitungan)**: saldo utang kontraktor per perjanjian = yang lebih kecil antara angka menurut hari dan batas (saldo perjanjian itu bulan lalu + tagihan bulan itu, keduanya termasuk PPN). Hanya jalan tol di Maret yang terkena: 8.056.451.613 menjadi 5.550.000.000. K-35c dan K-71 tidak mengubah hitungan; K-71 bergerak sendiri lewat kas.
2. **O.2 (akun)**: `HPP` = material dipakai (K-27) kumulatif; `KAPITALISASI_BUNGA` = minus bunga dikapitalisasi kumulatif; `BUNGA_BANK` tetap penuh.
3. Baris `kunci.csv` yang berubah, semuanya hanya Maret dan sebesar 2.506.451.613: `L1.15.MK_LIAB` turun, `L1.15.AK_OPERASI` turun, `L1.15.AK_PENDANAAN` naik, `AKUN:K17_UTANG_KONTRAKTOR` berkurang (kredit), `AKUN:UTANG_BANK` bertambah (kredit). Baris baru, Jan / Feb / Mar: `AKUN:HPP` 336.900.000 / 585.750.000 / 920.751.457; `AKUN:KAPITALISASI_BUNGA` -2.533.333.333 / -5.146.002.222 / -7.907.921.406. Dari 483 menjadi 489 baris.
4. `kunci_rinci.csv`: satu baris berubah, `L2.E5.UTANG_KONTRAKTOR` jalan tol Maret. Laba, kas akhir, jumlah aset, dan jumlah liabilitas tetap.
5. Kontrol TB lulus dengan pecahan penuh di ketiga bulan: jumlah akun neraca nol; jumlah akun laba rugi = minus laba bersih kumulatif + saldo `IDLE`. Ditambah pemeriksaan mutasi PPN, utang PPh, dan utang kontraktor (saldo = salah satu dari dua angka, pembayaran tersirat tidak negatif).
6. Tafsiran baru yang berisiko: tidak ada. Yang tidak teruji: batas utang kontraktor saat saldo bulan lalu perjanjian itu tidak nol, karena di masukan ini batas hanya mengikat pada bulan pertama konstruksi jalan tol.
7. KEBIJAKAN menyebut hasil untuk sel ini (5,55 miliar) dan perkiraan penarikan revolver Maret; keduanya hanya dibandingkan sesudah hitungan jadi.
