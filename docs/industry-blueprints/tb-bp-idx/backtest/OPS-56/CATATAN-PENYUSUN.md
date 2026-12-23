# CATATAN PENYUSUN KUNCI OPS-56 (REKAAN)

Skrip: `/home/claude/skenario_ops56/kunci/hitung.py`, `tulis.py`, `kunci_md.py` (jalankan `tulis.py` lalu `kunci_md.py` dengan `python3 -I`). `masukan/` hanya dibaca.

## A. Independensi

1. Yang dibaca: kartu tugas, arahan 9, bagian "Untuk PENYUSUN KUNCI" di TAMBAHAN-KUNCI-G, `KONTRAK.md`, `KEBIJAKAN.md` OPS-56, `DAFTAR-INPUT.csv`, `POS-*.csv`, `AKUN-TB.csv`, `masukan/*.csv`, serta contoh OPS-40 yang diizinkan (`hitung.py`, `tulis.py`, awal `KUNCI.md` dan `CATATAN-PENYUSUN.md`, beberapa baris kunci).
2. Daftar judul bagian TAMBAHAN-KUNCI-G sempat tampil saat mencari bagian peran ini. Isi bagian lain tidak dibuka.
3. `ls` folder `skenario_ops56/` memperlihatkan nama `tulis_masukan.py`. Isinya tidak dibuka.
4. Tidak ada registry, paket, mesin, model, keluaran, atau berkas terlarang lain yang dibuka.
5. BP-SKEMA disebut kebijakan sebagai bacaan pendamping, tetapi letaknya di folder terlarang, jadi tidak dibaca.

## B. Tafsiran yang dipakai

1. **K-16a, K-80, K-90: amortisasi insentif mengurangi tagihan.** Diikuti apa adanya, walau secara ekonomi amortisasi fit-out tidak mengurangi nota ke penyewa. Akibatnya piutang dan PPN keluaran sedikit lebih rendah, dan kas operasi memuat amortisasi itu sebagai penerimaan. Terpengaruh: piutang, cadangan, PPN, kas.
2. **K-19, sewa efektif untuk jaminan yang keluar.** Memakai sewa efektif bulan itu, bukan nilai saat jaminan disetor. Terpengaruh: saldo jaminan, lain-lain, kas.
3. **K-16a dan K-18, cicilan.** Tiap pembayaran atau penerimaan dibagi dengan masa kategori itu, mulai bulan terjadinya. Masa sama di semua bulan, jadi pilihan "masa saat pembayaran" atau "masa bulan berjalan" tidak teruji.
4. **K-21, pro rata.** Pembatasan dihitung per zona terhadap jumlah permintaan ketiga kategori. Hanya terjadi di ritel Januari.
5. **K-23, area promosi.** Dibagi menurut porsi luas disewa ritel sesudah pro rata.
6. **K-15, bagi hasil omzet.** Tarif dibandingkan dengan sewa efektif zona ritel tanpa faktor skenario harga (skenario kosong, jadi tidak teruji).
7. **K-52.** Upah juru parkir memakai kendaraan ketiga kategori. Jam orang kantor tidak menimbulkan upah harian.
8. **K-31.** Bagian tetap dikurangi hanya lewat faktor serap total, bukan per zona. Februari menganggur 422.848.880.
9. **K-63.** Kendaraan yang dilepas Maret tidak disusutkan di Maret, sehingga nilai bukunya 232.500.000 dan ruginya 2.500.000.
10. **K-64.** Nilai kini memakai 24 pembayaran bulan mulai (750.953.739,56). Bunga Februari nol.
11. **K-82, K-84, K-85.** PPN, utang PPh, dan pajak tangguhan bertanda, tanpa pindah sisi. Di masukan ini ketiganya tetap positif, jadi cabang negatifnya tidak teruji.
12. **K-103.** Pengukuran kembali imbalan kerja (5 juta di Maret) dikurangkan di arus kas operasi supaya kenaikan liabilitasnya tidak menjadi kas.
13. **O.2, akun nol.** Akun yang disebut bernilai nol tetap ditulis dengan nilai 0, termasuk semua akun K17 dan tujuh akun GA kosong.
14. **O.2, POTONGAN.** Berisi potongan sewa ditambah amortisasi insentif.
15. **O.2, LAIN_LAIN.** Berisi input lain-lain ditambah jaminan yang dipotong.
16. **Pasangan zona × kategori yang tidak hidup** ditulis bernilai 0 di `kunci_rinci.csv`.

## C. Pos yang dilewati

- `AKUN:KAPITALISASI_BUNGA`: nol menurut O.2, tidak diberi baris (lihat Revisi 11). `AKUN:HPP`, dulu dilewati, sekarang ditulis.
- `AKUN:MAP` dan `AKUN:ELIMINASI`: berjenis memo dan isinya tidak ada di kebijakan.
- Semua pos `POS-LAPORAN.csv` dan `POS-RINCI.csv` terisi.

## D. Yang tidak teruji oleh masukan ini

Penarikan revolver, skenario, valas, PPN dan PPh lebih bayar, pembayaran bonus, minimum tagihan, pelepasan dengan laba, serta blok konsesi dan konten. Isian yang tidak memengaruhi kunci: hari libur, jam kerja per orang per hari, dan tarif acuan (ketiganya hanya pembanding).

## E. Pemeriksaan

66 identitas dengan pecahan penuh, semuanya tepat nol: neraca, kas (tidak langsung dan langsung), mutasi saldo engine, bahan, pool, dan upah. TB akun neraca berjumlah nol tiap bulan. Jumlah semua akun laba rugi = negatif laba bersih kumulatif + saldo IDLE. Angka contoh di kebijakan cocok: permintaan ritel Januari 20.174,19; komisi lini 186.354.000; upah variabel Januari 62.442.339; amortisasi lini Februari 8.333.333,33; okupansi 94,7%, 75,7%, 91,4%.

Tidak ada yang belum selesai.

## Revisi 11

1. **Akun yang ditambah.** `AKUN:HPP` = nilai bahan perawatan gedung yang dipakai kedua zona (K-24) pada harga rata-rata (K-27), kumulatif, debit. Januari 179.308.065; Februari 321.647.350; Maret 494.850.746. Komponennya sudah ada di hitungan lama; tidak ada K-nn lain yang diubah di skrip. Pembandingnya tepat sama: saldo awal persediaan + pembelian kumulatif − saldo akhir.
2. **Akun nol yang tidak diberi baris.** `KAPITALISASI_BUNGA` nol di ketiga bulan. `REVISI-11-KEBIJAKAN.md` menyebutnya perlu ditambahkan, tetapi `arahan11-kunci-tb.md` butir 5 dan pesan tugas melarang menambah baris nol. Yang kedua diikuti.
3. **Kontrol TB, pecahan penuh.** Jumlah akun neraca tepat nol tiap bulan. Jumlah semua akun laba rugi tepat sama dengan negatif laba bersih kumulatif + saldo `IDLE` (0; 422.848.880; 422.848.880).
4. **Bukti tidak ada yang lain berubah.** Dibandingkan dengan salinan lama di `skenario_ops56/kunci/lama10/`: beda `kunci.csv` hanya tiga baris `AKUN:HPP` yang bertambah; `kunci_rinci.csv` sama byte demi byte.
5. **Tambahan K-17** (batas utang kontraktor, bunga dikapitalisasi) nol dan tidak teruji di masukan ini. Tidak ada tafsiran baru yang berisiko.
