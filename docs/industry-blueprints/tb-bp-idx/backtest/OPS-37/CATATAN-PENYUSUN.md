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
7. **K-28b, nilai buku per unit engkel Februari** = nilai buku akhir Januari 1.462,5 juta ÷ 6 = 243,75 juta, sebelum penyusutan Februari. Laba pelepasan 32,5 juta. Cicilan saldo pembuka turun ke 25 juta sejak Februari (revisi 10).
8. **K-10 lawan K-26 dan K-29**: truk yang dilepas Februari masih dihitung tersedia di Februari; servis tetap dan asuransi turun mulai Maret.
9. **K-63**: kendaraan pemasaran memakai akumulasi akhir Februari (100 juta); tidak ada penyusutan Maret; laba 10 juta.
10. **K-60**: akumulasi pembuka armada lama dipakai apa adanya. Penyusutan berjalan menurut tanggal perolehan dan umur.
11. **K-65**: saldo pembuka 6 juta diamortisasi 3 juta di Januari dan Februari, nol di Maret.
12. **K-71**: Januari hanya melunasi Rp 9.716.507, Februari melunasi sisanya, dan Maret menarik lagi 2.344,9 juta karena dividen, THR, dan pembelian truk. Kas sebelum rekening koran di Maret negatif (−844,9 juta).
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
2. Batas nol pada jumlah dibeli (K-22), dua batas "paling banyak" dan batas nol penyusutan unit (K-28a), dan batas unit kelolaan dilepas (K-28b) tidak pernah mengikat.
3. Saldo PPN dan utang PPh selalu positif, dan pajak tangguhan selalu positif; perlakuan saldo bertanda tidak teruji. Plafon rekening koran tidak pernah habis.
4. Harga rata-rata ban sama dengan harga beli di semua bulan, jadi rata-rata tertimbang hanya teruji pada solar dan pelumas di Maret.
5. Tidak ada input berkelompok LAIN, perawatan besar, skenario, valas, atau penjualan internal.
6. Isian yang tidak dipakai hitungan: `L1.1.STATUS` dan `L2.E6.HC_HARIAN` (memo). `L2.E6.PORSI_ENERGI` tidak berpengaruh karena skenario kosong.

## E. Pemeriksaan

138 identitas bernilai nol dalam pecahan penuh (neraca, kas metode langsung lawan tidak langsung, mutasi unit, stok, nilai buku, pool lawan alokasi ditambah menganggur, upah awak). `tb_awal.csv` berjumlah nol dan selaras dengan `saldo_awal.csv` per akun. `KUNCI.md` dibangkitkan dari hitungan yang sama, jadi bukan hitungan kedua.

## F. Revisi 10

1. **K-nn yang diubah di hitungan**: K-28a dan K-28b (dasar dan sisa saldo pembuka dikalikan 1 − porsi unit dilepas sejak bulan lepas; pengurang cicilan pembelian yang ikut dilepas); K-24, K-66, K-81, K-92 (uang jalan dan tol keluar dari biaya operasi tunai engine). Di kas metode langsung, uang jalan sekarang dibayar penuh tanpa PPN dan tanpa utang. Masukan dan saldo pembuka tidak berubah.
2. **Pos kunci yang berubah** (baru dikurangi lama, Rp juta, Jan / Feb / Mar):
   - penyusutan unit, beban pokok, dan penyusutan total 0 / −12,5 / −12,5; nilai buku unit kelolaan 0 / +12,5 / +25,0
   - dasar pembelian non-bahan −952,1 / −732,2 / −1.041,7; PPN masukan −94,3 / −72,5 / −103,1; saldo PPN +94,3 / +72,5 / +103,1
   - utang lain-lain −708,8 / −603,5 / −775,5; akrual −153,6 / −130,7 / −168,0; liabilitas modal kerja −768,1 / −660,7 / −836,6
   - arus kas operasi −768,1 / +98,7 / −178,7; kas akhir 0 / −669,4 / 0; rekening koran +768,1 / 0 / +848,1
   - beban keuangan 0 / +7,7 / 0; laba bersih 0 / +3,8 / +9,8; total aset 0 / −656,9 / +25,0
   - di kunci rinci hanya `PENY_UNIT`, `ASET_UNIT_SALDO`, dan `HPP` truk engkel.
3. **Tafsiran yang berisiko**: batas nol dikenakan lebih dulu, baru batas "paling banyak" (K-28a). Keduanya tidak mengikat di sini, jadi urutannya tidak berpengaruh.
4. **Tidak teruji**: pengurang harga perolehan pembelian yang ikut dilepas. Kelas yang melepas unit (engkel) tidak punya pembelian, jadi pengurangnya nol.
5. Kunci dan skrip sebelum revisi ada di `/home/claude/skenario_ops37/kunci/lama9/`.
6. Berkas terlarang tidak dibuka isinya. Daftar folder paket sempat menampilkan nama berkas terlarang, tanpa isi.

## G. Revisi 11

1. **K-nn yang diubah di hitungan**: hanya K-27 (saldo piutang klaim = klaim bulan itu dengan porsi paling banyak 1, ditambah sisa klaim bulan lalu; Januari tanpa bagian bulan lalu). K-95, K-103, K-71, K-70, dan K-83 tidak diubah cara hitungnya; angkanya ikut bergerak. Masukan tidak berubah.
2. **Saldo piutang klaim** (Rp, Jan / Feb / Mar): 21.000.000 / 13.916.129 / 21.700.000. Lama: 30.483.871 / 3.857.143 / 29.758.065. Cek hari klaim (memo) nol di ketiga bulan.
3. **Pos kunci yang berubah** (baru dikurangi lama, Rp, Jan / Feb / Mar; 47 dari 447 baris):
   - piutang klaim dan aset modal kerja −9.483.871 / +10.058.986 / −8.058.065
   - arus kas operasi +9.483.871 / −19.448.018 / +18.117.051; arus kas pendanaan −9.483.871 / +9.483.871 / −8.152.903; arus kas bersih 0 / −9.964.147 / +9.964.147
   - rekening koran −9.483.871 / 0 / −8.152.903; kas akhir 0 / −9.964.147 / 0
   - beban keuangan 0 / −94.839 / 0; pajak kini 0 / +20.865 / 0; laba bersih 0 / +73.974 / 0; utang PPh dan liabilitas modal kerja 0 / +20.865 / +20.865
   - total aset −9.483.871 / +94.839 / −8.058.065; ekuitas 0 / +73.974 / +73.974
   - akun yang ikut: ARM_PIUTANG_KLAIM, UTANG_BANK, KAS, UTANG_PPH, BUNGA_BANK, PAJAK_KINI, SALDO_LABA
   - di kunci rinci hanya `L2.E6.PIUTANG_KLAIM` (3 dari 630 baris).
4. **Kontrol**: 138 identitas nol dalam pecahan penuh, termasuk kas metode langsung. Jumlah semua akun tanpa `IDLE`, dengan saldo laba pembuka dan dividen, nol dalam pecahan penuh. Dari angka bulat di `kunci.csv`, jumlah akun neraca dan jumlah akun laba rugi ditambah laba kumulatif berselisih paling banyak Rp 2 karena pembulatan per baris.
5. **Tafsiran baru yang berisiko**: tidak ada; K-27 menyebut pembagi dan batasnya dengan jelas. Tidak teruji: batas 1 pada porsi klaim bulan lalu, dan cek hari klaim yang negatif.
6. Kunci dan skrip sebelum revisi ada di `/home/claude/skenario_ops37/kunci/lama10/`. Berkas terlarang tidak dibuka isinya; daftar folder paket menampilkan namanya saja.
