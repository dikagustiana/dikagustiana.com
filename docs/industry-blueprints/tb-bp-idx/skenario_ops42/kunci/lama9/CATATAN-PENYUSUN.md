# CATATAN PENYUSUN: kunci OPS-42 (REKAAN)

Bahan: `KONTRAK.md`, `KEBIJAKAN.md`, `DAFTAR-INPUT.csv` (hanya beberapa baris pertama), `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, dan `masukan/` OPS-42; contoh OPS-31 (`hitung.py`, `tulis.py`, sebagian `kunci_md.py`, sebagian `CATATAN-PENYUSUN.md`, tiga baris pertama kunci).
Skrip: `/home/claude/skenario_ops42/kunci/hitung.py`, `tulis.py`, `kunci_md.py` (jalankan berurutan dengan `python3 -I`).

## A. Independensi
1. Tidak ada berkas terlarang yang dibuka, dicari isinya, atau dijalankan. `masukan/` hanya dibaca, tidak diubah.
2. `KEBIJAKAN.md` sendiri memuat banyak angka hasil sebagai contoh (faktor serap, beban menganggur, beban pokok Januari, trip, saldo utang PPh, saldo revolver). Rumus ditulis dari kalimat kebijakan, lalu hasilnya dicocokkan dengan contoh itu; yang diperiksa cocok sejak hitungan pertama, tanpa penyesuaian. Bila contoh itu berasal dari mesin, kecocokannya bukan bukti independen.

## B. Tafsiran yang dipakai
1. **K-128, awal penyusutan unit baru.** Mulai bulan pembelian (Februari), sesuai kalimat kebijakan, walau unit baru beroperasi Maret. Terpengaruh: beban pokok armada, `ASET_UNIT_SALDO`, penyusutan total.
2. **K-28c, klaim ditolak.** Persen tolak dikenakan pada seluruh klaim terhitung termasuk rabat dan insentif, dan menambah beban pokok. Rabat di biaya rata-rata tidak dikoreksi.
3. **K-133, upah awak.** Dasar pembagian adalah kebutuhan awak (12 : 10, lalu 14 : 10), bukan orang-hari siap. Pool 1, 2, dan 9 armada memakai orang-hari siap.
4. **K-31 dan K-131, beban menganggur.** Mencakup bagian tetap semua pool, termasuk SDM tidak langsung, staf, dan penyusutan. Faktor serap tidak dikenakan pada bagian bertarif dan upah.
5. **K-129, asuransi tabung.** Premi 4.000 tabung ikut pool 4 dan dibebankan ke dua kelas truk; memakai unit tersedia (armada akhir bulan lalu).
6. **K-81, dasar PPN masukan.** Unit armada baru dan belanja modal register masuk dasar PPN masukan, tetapi tidak masuk dasar utang lain-lain. Uang jalan, servis, dan perbaikan darurat masuk keduanya.
7. **K-84 dan K-82.** Saldo PPh lebih bayar (Februari dan Maret) tetap negatif di liabilitas modal kerja, tidak dipindah ke aset.
8. **K-64.** Nilai kini dihitung sebagai jumlah 36 pembayaran, pembayaran pertama tanpa diskonto. Bunga Februari nol.
9. **K-122, target stok input.** Pemakaian bulan berikut dibagi hari kalender bulan berjalan; hari stok pelumas dan ban 30, solar 3.
10. **Akun TB.** Menurut bagian O.2. `IDLE` memuat kedua engine dan merupakan pencatatan kedua atas biaya yang sudah ada di akun menurut sifat. `SALDO_LABA` memuat laba berjalan. Akun yang disebut nol oleh O.2, dan pos GA_ tanpa isian, ditulis 0. Uji: akun neraca berjumlah nol; akun laba rugi tanpa `IDLE` = −laba bersih kumulatif, tiap bulan.
11. **Pembulatan.** Setengah dibulatkan menjauhi nol; `kunci.csv` ke rupiah, `kunci_rinci.csv` enam desimal.

## C. Pos yang dilewati
Tidak ada. Semua 41 pos laporan, 143 akun, dan 40 pos rinci terisi. Pos memo O.3 (tabung di pelanggan, margin, cek) tidak diminta di berkas kunci dan tidak ditulis.

## D. Tidak teruji oleh skenario ini
- Semua faktor skenario (K-08), kurs, retur, promo, penghapusan stok, docking, penjualan internal, pihak ketiga, dan setoran modal: kosong.
- Batas minimal nol pada pembelian produk dan input, plafon revolver, kapasitas isi truk, batas nilai buku pada penyusutan unit, saldo PPN lebih bayar, dan rugi fiskal: tidak pernah mengikat.
- Utilisasi depot selalu ditentukan rasio unit ditangani di `pengisian dan muat`; ruang tangki tidak pernah menjadi acuan.
- Isian yang tidak memengaruhi angka: `L2.E1.HC_HARIAN`, `L1.9.TARIF_JAM_HARIAN`, `L2.E6.PORSI_ENERGI`, `L3.OPS42.TABUNG_KELUAR`, `L3.OPS42.TABUNG_KEMBALI`, saldo awal `L3.OPS42.TABUNG_DI_PELANGGAN`.
