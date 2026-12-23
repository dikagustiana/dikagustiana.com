# CATATAN PENYUSUN KUNCI: OPS-37 (REKAAN)

Kunci dihitung dari `KEBIJAKAN.md` OPS-37 dan `masukan/*.csv` apa adanya. Skrip: `/home/claude/skenario_ops37/kunci/hitung.py`, `tulis.py`, `kunci_md.py`. Semua angka masukan dibaca langsung dari CSV, tidak diketik ulang.

## A. Independensi

1. Tidak ada berkas terlarang yang dibuka isinya: tidak registry, `paket/`, `tertutup/`, `alat/`, `mesin/`, `model/`, `kerja/`, `mandor/`, `keluaran*`, `hasil.csv`, `SELISIH.md`, `MUTASI.csv`, `CATATAN-PAKET.md`, atau `skenario_ops37/tulis_masukan.py`. Satu `ls` pada `skenario_ops37/` memperlihatkan nama berkas `tulis_masukan.py`; isinya tidak dibaca. Dari `TAMBAHAN-KUNCI-G.md` dibaca judul-judul bagian dan bagian "Untuk PENYUSUN KUNCI" saja.
2. Lapis umum (SDM, aset, sewa, pendanaan, pajak, modal kerja, laporan) dan rangka aset kelolaan engine, pool, serta alokasi disalin dari contoh yang diizinkan `skenario_ops41/hitung.py`, lalu disesuaikan dengan membaca ulang tiap K-nn OPS-37. Kesalahan tafsir yang sudah ada di contoh itu akan ikut terbawa. Bagian armada, trip, tarif, km kosong, pemakaian input, servis, jam awak, dan MT_KM ditulis baru.
3. BP-SKEMA tidak dibaca (berada di folder terlarang).

## B. Tafsiran yang dipakai

1. **`AKUN:SALDO_LABA`** ditulis sebagai saldo laba akhir sesudah laba bersih bulan itu, bertanda kredit, karena O.2 menyebut akun neraca lain = saldo neraca pos itu. Akibatnya baris `AKUN:` tidak berjumlah nol bila saldo laba akhir dan akun laba rugi dijumlah bersama; uji neraca saldo memakai saldo laba pembuka dikurangi dividen dan mengeluarkan `IDLE`. Contoh OPS-41 tidak menulis baris ini.
2. **Akun yang menurut kebijakan nol ditulis 0**: ARM_INPUT_LAIN, ARM_AMORT_DOCKING, ARM_DOCKING, VARIANS, KIRIM, PPH_FINAL, SELISIH_KURS, DERIVATIF_LR, dan tujuh akun GA yang tidak diisi (O.2). PIUTANG_TALANGAN, UTANG_PPH_FINAL, DERIVATIF, dan KAS_DIBATASI_LAIN juga ditulis 0, dari K-95, K-96, dan K-68.
3. **K-24, kasbon** dihitung dari beban uang jalan dan tol sesudah indeks inflasi. Biaya rute tidak ikut.
4. **K-22, target stok** memakai pemakaian rencana bulan berikut (sesudah selisih pemakaian), dibagi hari kalender bulan berjalan; Maret memakai pemakaian Maret sendiri.
5. **K-52, jam awak** tidak dikalikan sopir per truk, dan jam henti ikut dihitung penuh. Upah harian dan premi dikalikan indeks upah dan masuk dasar utang gaji LANGSUNG.
6. **K-31, faktor serap** dikenakan pada bagian tetap kesembilan pool, termasuk SDM tidak langsung, staf armada, dan penyusutan armada. Hari jalan dihitung per kelas dulu (trip armada sendiri ÷ trip per hari jalan), baru dijumlah.
7. **K-28b, nilai buku per unit engkel Februari** = nilai buku akhir Januari 1.462,5 juta ÷ 6 = 243,75 juta, sebelum penyusutan Februari. Laba pelepasan 32,5 juta. Cicilan saldo pembuka tetap 37,5 juta sesudahnya.
8. **K-10 lawan K-26 dan K-29**: truk yang dilepas Februari masih dihitung tersedia di Februari; servis tetap dan asuransi turun mulai Maret.
9. **K-63**: kendaraan pemasaran memakai akumulasi akhir Februari (100 juta); tidak ada penyusutan Maret; laba 10 juta.
10. **K-60**: akumulasi pembuka armada lama dipakai apa adanya. Penyusutan berjalan menurut tanggal perolehan dan umur.
11. **K-65**: saldo pembuka 6 juta diamortisasi 3 juta di Januari dan Februari, nol di Maret.
12. **K-71**: Januari dan Februari melunasi rekening koran, Maret menarik lagi 1.505 juta karena dividen, THR, dan pembelian truk. Kas sebelum rekening koran di Maret sedikit negatif (−5 juta).
13. **K-83**: rugi fiskal awal dikurangkan sekali dari angka kumulatif.
14. **`L3.OPS37.MT_KM`** = ban per km × harga rata-rata ban + servis per km tanpa indeks + alokasi pool 3 ÷ km total. Ban per km memakai angka standar tanpa selisih pemakaian (selisih ban kosong, jadi tidak berpengaruh). Alokasi pool 3 memuat penyusutan peralatan bengkel dan hak guna lahan pool, karena keduanya bagian pool 3.
15. **`L3.OPS37.LF`** memakai tonase sebelum dibatasi kapasitas, dikurangi susut muatan saja (tanpa rasio klaim). Di sel tanpa isian (truk tangki × muatan balik) hasilnya nol.
16. **Pembulatan**: rupiah penuh dan enam desimal, setengah dibulatkan menjauhi nol.

## C. Pos yang dilewati

- `AKUN:HPP`: O.2 menyatakan tidak muncul di TB.
- `AKUN:ELIMINASI` dan `AKUN:MAP`: akun memo, isinya tidak dijelaskan kebijakan.

Semua 41 pos `POS-LAPORAN.csv` dan 40 pos `POS-RINCI.csv` terisi.

## D. Tidak teruji oleh masukan ini

1. Batas kapasitas muat (K-13) tidak pernah mengikat: semua tonase di bawah kapasitas. Rumus muatan efektif karena itu tidak dapat dibedakan dari tonase mentah.
2. Batas nol pada jumlah dibeli (K-22), dua batas "paling banyak" penyusutan unit (K-28a), dan batas unit kelolaan dilepas (K-28b) tidak pernah mengikat.
3. Saldo PPN dan utang PPh selalu positif, dan pajak tangguhan selalu positif; perlakuan saldo bertanda tidak teruji. Plafon rekening koran tidak pernah habis.
4. Harga rata-rata ban sama dengan harga beli di semua bulan, jadi rata-rata tertimbang hanya teruji pada solar dan pelumas di Maret.
5. Tidak ada input berkelompok LAIN, perawatan besar, skenario, valas, atau penjualan internal.
6. Isian yang tidak dipakai hitungan: `L1.1.STATUS` dan `L2.E6.HC_HARIAN` (memo). `L2.E6.PORSI_ENERGI` tidak berpengaruh karena skenario kosong.

## E. Pemeriksaan

120 identitas bernilai nol dalam pecahan penuh (neraca, kas metode langsung lawan tidak langsung, mutasi unit, stok, nilai buku, pool lawan alokasi ditambah menganggur, upah awak). `tb_awal.csv` berjumlah nol dan selaras dengan `saldo_awal.csv` per akun. `KUNCI.md` dibangkitkan dari hitungan yang sama, jadi bukan hitungan kedua.
