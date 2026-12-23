# CATATAN PENYUSUN: kunci OPS-75 (REKAAN)

Skrip: `/home/claude/skenario_ops75/kunci/hitung.py`, `tulis.py`, `kunci_md.py` (jalankan dengan `python3 -I`, urut seperti itu). `masukan/` hanya dibaca, tidak diubah.

## A. Independensi
1. Tidak ada berkas terlarang yang dibuka, dicari, atau dijalankan. Satu `ls` pada `skenario_ops75/` memperlihatkan **nama** `tulis_masukan.py`; isinya tidak dibaca. `grep` judul pada `TAMBAHAN-KUNCI-G.md` memperlihatkan judul bagian lain, tanpa isinya.
2. BP-SKEMA disebut KEBIJAKAN sebagai bacaan pendamping tetapi terlarang di kartu, jadi tidak dibaca.
3. KEBIJAKAN sendiri memuat hasil hitung (mis. beban menganggur Februari, saldo PPN Januari dan Februari, penarikan rekening koran). Angka itu tidak dipakai sebagai masukan, hanya dibandingkan sesudah hitungan jadi; 16 di antaranya diuji di `periksa()` dan semuanya cocok. Untuk pos itu kunci tidak sepenuhnya buta.
4. Lapis umum ditulis ulang untuk paket ini, dengan pola `skenario_ops40/hitung.py` sebagai acuan.

## B. Tafsiran yang dipakai
1. **Tanda `AKUN:`**: debit positif, kredit negatif, sama dengan `tb_awal.csv`. Akun laba rugi kumulatif sejak Januari.
2. **Akun bernilai nol (O.2)** tetap ditulis sebagai baris 0. `HPP` tidak ditulis karena O.2 menyatakan akun itu tidak muncul di TB.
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
122 butir `periksa()` bernilai nol tepat (pecahan penuh): neraca pembuka, neraca tiap bulan, kas awal + arus bersih, kas metode langsung lawan tidak langsung, mutasi saldo konsesi, di muka, dan bahan, pool habis, angka contoh KEBIJAKAN. `tulis.py` menambah dua: akun neraca TB berjumlah nol tiap bulan, dan laba menurut akun sifat sama dengan laba laporan sesudah disesuaikan untuk material dipakai, bunga dikapitalisasi, dan beban menganggur yang dicatat ganda.
Kas metode langsung memakai aliran yang sama dari skrip yang sama; ia menangkap salah penyajian, bukan salah tafsir.

## D. Pos dilewati
Semua pos `POS-LAPORAN.csv` dan `POS-RINCI.csv` terisi. Akun yang dilewati: `HPP` (lihat B.2), `ELIMINASI` dan `MAP` (jenis memo, tanpa isi di KEBIJAKAN).

## E. Tidak teruji oleh masukan ini
Pro rata saat permintaan melebihi kapasitas; batas bunga dikapitalisasi; porsi amortisasi dibatasi 1; plafon dan pelunasan rekening koran; input skenario; valas; garis lurus hak; pajak lebih bayar (utang PPh tetap positif); bulan aktual; semua blok K-17; bonus dibayar; penerimaan di muka yang masanya habis di dalam horizon.
