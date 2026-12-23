# CATATAN PENYUSUN KUNCI: PRD-11 (REKAAN)

Bahan: `KONTRAK.md`, `KEBIJAKAN.md` PRD-11, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, `masukan/*.csv` (dibaca apa adanya, tidak diubah), serta pola PRD-01 (`KEBIJAKAN.md`, `kunci.csv`, `kunci_rinci.csv`, `CATATAN-PENYUSUN.md`, `skenario_prd01/hitung.py`, `tulis.py`, `kunci_md.py`). Skrip: `/home/claude/skenario_prd11/kunci/hitung.py`, `tulis.py`, `kunci_md.py` (Fraction penuh; `hitung.py` membaca `masukan/` langsung, jadi tidak ada angka masukan yang diketik ulang).

## A. Pengakuan soal independensi

1. Tidak ada isi registry, `paket/`, `tertutup/`, `CATATAN-PAKET.md`, `tulis_masukan.py`, `alat/`, `mesin/`, `model/`, `kerja/`, `kartu/`, `specs56/`, keluaran mesin, atau berkas `/tmp` yang dibaca, dicari, atau dijalankan. Tidak ada berkas `.xlsx` yang dibuka.
2. Hal kecil yang perlu dicatat: (a) `ls backtest/PRD-11/` menampilkan **nama** `paket`, `tertutup`, `CATATAN-PAKET.md` (isi tidak dibuka); (b) `ls skenario_prd11/` menampilkan nama `tulis_masukan.py` (tidak dibuka); (c) perintah `wc -l backtest/PRD-01/*.md` ikut menghitung baris `backtest/PRD-01/SELISIH.md` (hanya jumlah baris yang tampil, isinya tidak).

## B. Kalimat kebijakan yang ambigu atau kurang, tafsiran, pos terpengaruh

1. **K-21, rendemen per bulan.** Susut pengeringan beras naik di Maret; alur massa Maret memakai rendemen Maret. Target stok barang jadi (K-23) dihitung dalam kg barang jadi, jadi tidak terpengaruh, tetapi target stok bahan dan produk ikutan Maret (K-03, nilai bulan itu sendiri) ikut rendemen Maret. Terpengaruh: `INPUT_STASIUN`, `PAKAI_M`, `VOL_IKUTAN` Maret.
2. **K-22a, pembulatan shift.** Kekurangan jam ÷ jam satu shift (hari kerja × jam per shift × lini × (1 − henti)), dibulatkan ke atas, dibatasi shift cadangan. Maret: 71,78 ÷ 191,36 = 0,375 → 1 shift. Terpengaruh: `SHIFT_AKTIF`, `BIAYA_SHIFT`, `UPAH_PRODUK`, utang gaji Maret.
3. **K-22a/K-52/K-56, letak biaya shift.** Masuk upah harian dan borongan LANGSUNG (lapis umum), dasar utang gaji, alokasi ke produk menurut jam orang; tidak masuk dasar BPJS/THR/bonus; tidak masuk `UPAH_VARIABEL`. Akun TB `UPAH_HARIAN` memuatnya (O.2).
4. **K-31, cakupan beban menganggur.** "Bagian tetap" = bagian tetap kesepuluh pool, termasuk pool 1 (80% tetap), pool 2 (seluruhnya), pool 3 (penyusutan aset PABRIK + hak guna). Hanya Januari (faktor serap 0,754472). Terpengaruh: `IDLE`, `OVH_PRODUK`, `L1.15.HPP` Januari.
5. **K-23a/K-23b, harga untuk NRV.** NRV memakai harga jual bulan terbentuk; saldo awal produk ikutan bercampur lewat rata-rata tertimbang. Harga menir, dedak, beras patah turun di Maret sehingga rata-rata Maret di atas NRV Maret. Terpengaruh: `KREDIT_IKUTAN`, `HPP_IKUTAN`, `SALDO_IKUTAN` Maret.
6. **K-23b, target stok produk ikutan.** Hari stok dan hari kalender bulan itu, kg terbentuk bulan berikut (Maret: Maret sendiri). Sama untuk bahan (K-26, hari stok gabah Maret 35) dan barang jadi (K-23).
7. **K-29a, listrik pabrik.** Bagian mengikuti kegiatan listrik juga dikali (1 + skenario energi) (kosong, jadi tanpa efek). Jumlah jam mesin = semua produk dan kelima tahap.
8. **K-33/K-52, basis borongan.** Kg keluar tahap pengemasan = volume produksi; upah harian = jam orang tahap pembersihan/pengeringan + sortasi (kedua produk) × tarif × indeks upah.
9. **K-62, lini penggilingan.** Nilai sisa kosong (0). Akumulasi pembuka (1,5 M) lebih kecil daripada 67 bulan × 37,5 jt; penyusutan tetap penuh 37,5 jt per bulan karena masih dalam umur menurut tanggal register, tanpa batas sisa nilai buku. Terpengaruh: penyusutan pabrik, `PENY_TOTAL`.
10. **K-63, truk distribusi.** Harga dan akumulasi per akhir Februari (termasuk penyusutan Jan–Feb 5.416.667 per bulan) dihapus; Maret tanpa penyusutan; rugi = 300 jt − (600 jt − 260,83 jt) = −39,17 jt di `L1.15.LAIN`.
11. **K-64, sewa.** Nilai kini anuitas di muka 24 × 30 jt pada 1% per bulan; Februari bunga nol dan pembayaran pertama langsung mengurangi liabilitas; penyusutan hak guna masuk pool 3.
12. **K-65, saldo pembuka dibayar di muka.** `SISA_MASA_AWAL` dan `PREPAID_AMORT_AWAL`/`PREPAID_SISA_AWAL` (POS-SALDO) kosong; cicilan = 12 jt ÷ masa manfaat 12 = 1 jt per bulan. Ditambah 24 jt ÷ 12 = 2 jt mulai Januari.
13. **K-66, dasar akrual.** Beban umum tunai + pool 4–10 (dasar + mengikuti kegiatan) + energi proses. Pengiriman, promosi, listing, dan olah ikutan tidak masuk akrual (hanya utang lain-lain).
14. **K-82/K-84/K-96, saldo bertanda.** Saldo PPN dan utang PPh seluruhnya di liabilitas modal kerja dengan tanda (Februari PPN −27,31 jt mengurangi `MK_LIAB`); tidak masuk `MK_ASET`. Ini berbeda dari skrip PRD-01 yang memecah saldo negatif ke aset.
15. **K-83, Januari.** Revolver Januari dilunasi penuh (kas sebelum revolver di atas minimum); bunga revolver Januari tetap dari saldo pembuka 500 jt.
16. **Akun TB (`AKUN:`).** Neraca = saldo akhir; laba rugi = kumulatif sejak Januari menurut O.2 (menurut sifat sebelum kapitalisasi, jadi gaji/energi/overhead tercatat penuh dan HPP tercatat lagi). `UTANG_PPN` = −(saldo awal + PPN keluaran kum. − setoran kum.) dan `PPN_MASUK` = PPN masukan kum.; `UTANG_PPH` = −(awal + beban pajak kini kum.) dan `PPH25` = angsuran kum. (KONTRAK butir 9, bruto per akun). `GA_` lain ditulis nol. **`SALDO_LABA` tidak ditulis**: perlakuan dividen di akun TB saldo laba selama tahun berjalan tidak diatur kebijakan.
17. **K-08 skenario.** Semua L1.17 kosong; faktor 1 di semua tempat.
18. **K-45 jasa manajemen, K-67 provisi, K-57 pengukuran kembali, K-85 pajak tangguhan.** Input kosong; dihitung nol. Pajak tangguhan: tanpa input bulanan, saldo dianggap tetap saldo awal (nol).

## C. Pos yang dilewati

Tidak ada. Semua pos `POS-LAPORAN.csv` (41 × 3) dan `POS-RINCI.csv` (40 id, 351 baris) terisi. Akun TB yang tidak ditulis: `SALDO_LABA` (B-16) dan akun blok netral (K18_, K3_, NRV, dll.).

## D. Syarat P

Tambahan mandor: tidak ada syarat skenario. Pernyataan bagian P(b) dan narasi kebijakan cocok dengan hasil hitung: semua pembagi positif; faktor serap < 1 hanya Januari; tahap penentu pengeringan di ketiga bulan, Maret > 1 (1,1875); satu shift tambahan hanya Maret; saldo PPN akhir Februari negatif, setoran Maret nol.

## E. Tidak teruji oleh masukan ini

Batas shift cadangan yang mengikat; pergantian tahap penentu; penarikan revolver dan plafon; saldo PPh lebih bayar; produk tidak melalui tahap; rework, selisih pakai, harga USD, valas; skenario L1.17; provisi, OCI, pajak tangguhan, uang muka, rugi fiskal, PPh 29; bulan AKTUAL dan pos memo lapis khusus (O.1, tidak masuk kunci). `KUNCI.md` dibangkitkan dari pecahan yang sama dengan `kunci.csv`; pemeriksaan silang terpisah hanya identitas di bagian 7 `KUNCI.md` (167 butir, semua nol, termasuk kas metode langsung).

## Revisi 11

Jenis paket `tb`: angka laporan dan pos rinci tidak berubah. Dikerjakan penyusun lanjutan dari skrip pendahulu (`skenario_prd11/kunci/`); salinan lama ada di `lama10/` di folder itu.

1. **Akun yang ditambah: `AKUN:BIAYA_DISERAP`** (bagian O, K-34). Dihitung dari komponen yang sudah ada di `hitung.py`: upah langsung (K-33) + energi proses (K-28) + overhead per produk, yaitu alokasi pool dan bagian mengikuti kegiatan (K-32, K-29a), semua produk, kumulatif sejak Januari, tanda negatif.

| Bulan | Saldo kumulatif di `kunci.csv` |
|---|---|
| 2027-01 | -376.329.376 |
| 2027-02 | -856.237.953 |
| 2027-03 | -1.401.736.402 |

2. **`K3_HAK_BAHAN` dan `K3_BEBAN_HAK_BAHAN`** nol di ketiga bulan (blok kosong, K-17) dan tidak ditulis di `kunci.csv`.
3. **Kontrol, semua tepat nol dalam pecahan penuh, tiap bulan:** biaya konversi per produk = SDM LANGSUNG + sepuluh pool (dasar dan mengikuti kegiatan) + energi proses − kapasitas menganggur; jumlah akun neraca termasuk SALDO_LABA = 0; jumlah akun laba rugi = − laba bersih kumulatif + saldo IDLE. Saldo IDLE: 32.887.370 / 32.887.370 / 32.887.370. Semua akun laba rugi sudah ditulis di `kunci.csv`; kontrol (2) juga dihitung langsung atas baris-baris itu dan hasilnya sama. Kalimat di butir B-16 bahwa HPP "tercatat lagi" tidak berlaku sejak akun BIAYA_DISERAP ada.
4. **Bukti baris lama tidak berubah:** 399 baris lama `kunci.csv` sama persis dengan salinan lama; yang bertambah hanya 3 baris BIAYA_DISERAP. `kunci_rinci.csv` hasil jalan ulang sama byte demi byte dengan yang lama. `KUNCI.md` hanya bertambah (bagian akun BIAYA_DISERAP), tidak ada baris yang berganti.
5. **Tafsiran.** `SALDO_LABA` tidak ditulis sebagai baris kunci, seperti kunci lama; saldonya (sesudah laba berjalan dan dividen) dihitung di skrip untuk kontrol neraca. Tidak ada tafsiran baru yang berisiko.
