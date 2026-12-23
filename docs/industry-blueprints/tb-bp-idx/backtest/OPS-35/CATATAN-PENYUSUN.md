# CATATAN PENYUSUN KUNCI: OPS-35 (REKAAN)

Skrip: `/home/claude/skenario_ops35/kunci/hitung.py`, `tulis.py`, `kunci_md.py` (jalankan dengan `python3 -I`). `masukan/` hanya dibaca, tidak diubah.

## A. Independensi

1. Tidak ada berkas terlarang yang dibuka: registry, `paket/`, `tertutup/`, `alat/`, `mesin/`, `model/`, `kerja/`, `mandor/`, `keluaran*`, `hasil.csv`, `SELISIH.md`, `MUTASI.csv`, `CATATAN-PAKET.md`, `tulis_masukan.py`. Dari `TAMBAHAN-KUNCI-G.md` hanya bagian penyusun kunci yang dibaca (judul bagian lain ikut terlihat).
2. `hitung.py` dimulai oleh penyusun kunci sebelumnya yang sesinya terputus. Isinya diperiksa ulang terhadap tiap butir KEBIJAKAN; tidak ditemukan salah hitung, hanya satu baris mati (biaya bersama) dihapus. `tulis.py` dan `kunci_md.py` ditulis baru. Jadi ini bukan dua hitungan yang saling lepas.
3. KEBIJAKAN memuat beberapa angka hasil (kas akhir, utilisasi, faktor serap, beban menganggur, PPh lebih bayar, memo selisih kurs). Angka itu dipakai sebagai uji tafsiran di `tulis.py` **sesudah** hitungan jadi, dan semuanya tercapai tanpa penyesuaian. Kecocokan pada pos tersebut karena itu bukan bukti independen penuh.
4. BP-SKEMA yang disebut KEBIJAKAN tidak dibaca (berada di folder terlarang).

## B. Tafsiran yang dipakai

1. **`AKUN:SALDO_LABA` ditulis** sebagai saldo laba neraca, sudah memuat laba berjalan dan dikurangi dividen (O.2: "akun neraca lain = saldo neraca pos itu"). Kunci OPS-31 tidak menulis akun ini. Bila TB pembanding menahan saldo laba di angka pembuka, akun ini berselisih sebesar laba kumulatif − dividen.
2. **`AKUN:IDLE`** ditulis penuh menurut O.2, padahal biayanya sudah ada di akun menurut sifat. Uji TB karena itu mengecualikan `IDLE`.
3. **Akun bernilai nol ditulis nol** (KIRIM, KOMISI, BEBAN_GARANSI, sembilan GA kosong, SELISIH_KURS, DERIVATIF, dan sejenisnya). Pembanding yang menganggap akun nol sebagai "tidak ada" perlu memperlakukannya sama.
4. **K-28c, bagian rabat klaim terhitung** memakai persen rabat pemasok sendiri; jumlah kedua pemasok sama dengan jumlah rabat per produk (diuji nol).
5. **K-28c, piutang pemasok impor** 60 hari dibagi hari kalender satu bulan, jadi saldonya sekitar dua kali klaim bersih sebulan. Tidak dibatasi; dihitung persis menurut kalimat kebijakan.
6. **K-28c, porsi klaim rusak dan insentif** dibagi menurut porsi pembelian bulan itu, bukan asal barang yang benar-benar diretur.
7. **K-15b, jam awak** dipakai sebagai jam orang per unit `muat dan kirim` untuk semua produk, sehingga ikut utilisasi, basis alokasi jam orang, dan upah harian. Bobot keluar aktivitas itu 1, jadi jam orangnya sama dengan jumlah jam trip (diuji nol).
8. **K-23, ruang** memakai stok akhir bulan itu, bukan rata-rata.
9. **K-22, jam orang tersedia** tanpa faktor henti; jam alat tersedia dengan faktor henti.
10. **K-81, porsi PPN masukan 95%** dipakai juga pada nilai PPN di utang usaha dan utang lain-lain (faktor 1,1045). Sisa 5% PPN tidak dibebankan ke mana pun oleh kebijakan.
11. **K-84, PPh lebih bayar Maret** tetap di liabilitas modal kerja sebagai angka negatif.
12. **K-57 dan K-103, pengukuran kembali Maret 6 juta** dikurangkan dari arus kas operasi; terbukti lewat kas metode langsung.
13. **K-64** nilai kini memakai pembayaran bulan mulai selama 24 bulan walau isian hanya Februari dan Maret.
14. `L1.1.STATUS`, `L1.12.JENIS`, dan `L2.E1.HC_HARIAN` tidak dipakai dalam aritmetika (status, jenis fasilitas menurut nama, dan memo).

## C. Pos yang dilewati

`AKUN:ELIMINASI` dan `AKUN:MAP` (akun memo; KEBIJAKAN tidak menyebut isinya). Semua pos laporan dan semua pos rincian terisi.

## D. Tidak teruji oleh masukan ini

Skenario L1.17; penarikan revolver dan plafon mengikat; hitungan trip menurut muatan sebagai penentu; utilisasi ruang sebagai acuan; kebutuhan beli menyentuh nol; saldo PPN lebih bayar; pajak tangguhan negatif; rugi fiskal; PPh 29; bonus dibayar; valas atas pinjaman, sewa, dan kas; blok K-17; varians aktual.
`KUNCI.md` dibangkitkan dari pecahan yang sama dengan `kunci.csv`, jadi bukan hitungan kedua. Uji yang jalurnya terpisah: kas metode langsung, neraca seimbang, akun TB neraca berjumlah nol, dan akun laba rugi menurut sifat = laba bersih kumulatif.
