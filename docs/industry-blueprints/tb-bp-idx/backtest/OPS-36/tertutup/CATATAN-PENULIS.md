# CATATAN PENULIS KEBIJAKAN OPS-36 (tertutup; tidak dibaca penyusun kunci)

## Cara kerja
- Registry L1, L2-E1, dan L2-IF OPS-36 identik byte demi byte dengan OPS-29, OPS-31, OPS-32, OPS-34 (dan OPS-35). Lapis umum (A, F–N) dibangun dari `backtest/OPS-29/KEBIJAKAN.md` (lulus mandor) lewat `bangun_kebijakan.py`; setiap penggantian diperiksa tepat satu kali. Bagian B–E ditulis ulang seluruhnya (`bagian_BE.md`), bagian O dan P juga (`bagian_OP.md`), karena lapis khusus OPS-36 hanya berbagi 69 dari 103 baris dengan OPS-29.
- K-nn lapis umum yang isinya disesuaikan dari OPS-29: K-01, K-07, K-08, K-09 (kurs bulanan dipakai untuk harga impor), K-40, K-41, K-43, K-44 (garansi; ROU bertujuan JUAL), K-52 (`muat dan kirim` BULANAN, tarif borong 500), K-61, K-62, K-64 (sewa kantor cabang bertujuan JUAL), K-65, K-71 (revolver nol di awal, tarik Feb, lunas Mar), K-81 (garansi di dasar non-bahan), K-86, K-90, K-93. K-82/84/85/95/96/102 tetap kalimat OPS-29 (saldo PPN dan PPh bertanda, pajak tangguhan bertanda); di masukan ini PPN positif ketiga bulan; PPh positif sebelum revisi 10, negatif sesudahnya.
- `hitung_tangan.py` menghitung dari kebijakan dan `masukan/` (diadaptasi dari skrip OPS-29), lalu dibandingkan dengan `/tmp/s7/f/OPS-36/hasil.csv` dan `tb_akhir.csv`. Mesin hitung tidak dijalankan.

## Hasil hitung tangan lawan mesin
- POS-LAPORAN: 123 dari 123 sel cocok (41 pos × 3 bulan).
- TB: 336 dari 336 sel cocok (112 akun × 3 bulan).
- POS-RINCI: 40 pos, 597 dari 597 sel cocok.
- Semua baris yang dihitung tangan (2.430 sel, termasuk semua baris RUMUS lapis khusus OPS-36 kecuali CEK) cocok; tidak ada selisih yang perlu dijelaskan.
- `periksa_penulis.py`: semua id di baris Input ada di DAFTAR-INPUT, semua 137 input engine+L3 disebut di baris Input, tidak ada fungsi rumus atau id baris hitung di dokumen, tidak ada K tanpa definisi, POS-RINCI cocok registry, 24 mutasi terpasang dan terbaca parser.

## Mutasi (`MUTASI.csv`, 24 baris)
`bukti_mutasi.py` (lewat bendera di hitung_tangan, bukan mesin): 24 dari 24 mengubah pos kunci. Yang hanya tertangkap sebagian:
- `jam awak per unit lupa jam per trip`: laporan 0, TB 0, rinci 30. Karena `muat dan kirim` berbasis BULANAN, jam awak hanya menggeser porsi jam orang antarproduk (upah layan dan pool berbasis jam orang) dan utilisasi `muat dan kirim` (bukan penentu). Hanya tertangkap kunci rinci (JAM_ORANG, UPAH_PRODUK, OVH_PRODUK, JAM_AWAK_UNIT).
- `faktor serap tanpa batas atas satu`: laporan 0, TB 3 (akun IDLE kumulatif ketiga bulan; arus Jan dan Feb menjadi negatif), rinci 12. Jumlah beban pokok tidak berubah karena kelebihan serap kembali lewat IDLE negatif.
- `bunga pembiayaan persediaan dari saldo akhir bulan itu`: rinci 0 (BUNGA_PEMBIAYAAN tidak ada di POS-RINCI), tertangkap laporan dan TB.

## Keraguan atas rumus (dicatat, tidak dibetulkan; kebijakan menggambarkan rumus apa adanya)
1. [SELESAI di revisi 10, R-a04] Backend special bid (`BACKEND_BID_UNIT`, dimensi `p` saja) masuk insentif per unit dan dikali unit terjual **semua kanal** sebelum retur. Backend special bid ikut dibayar atas penjualan reseller dan system integrator (Jan laptop 1.467,6 unit × 100.000, padahal unit special bid ±336). K-28b menyebutnya terang.
2. Rebate target linier tanpa batas dan tanpa ambang, dihitung bulanan dari unit **dibeli** (termasuk unit rusak/kurang saat terima), bukan dari sell-in yang diakui prinsipal atau periode program. Pencapaian Januari 104,6% memberi 2,09% (di atas tarif 2%); menimbun stok (hari stok tambahan) menaikkan rabat.
3. Kurs: harga perolehan memakai kurs bulan itu; kurs acuan PO dan selisih kurs bayar hanya memo; utang usaha prinsipal (sebenarnya USD) dihitung dari nilai rupiah pembelian dan tidak direvaluasi (`L1.12.SELISIH_KURS` hanya kas, pinjaman, sewa). Seluruh efek kurs masuk persediaan/beban pokok, tidak ada laba rugi selisih kurs.
4. Porsi pesanan ditahan kredit mengurangi pemenuhan sehingga penjualan hilang, bukan tertunda; `PENJUALAN_TERTAHAN` berlabel "tertunda" hanya memo.
5. `KEBOCORAN_UNIT` menjumlah arus bulanan (susut, rusak, penghapusan, klaim ditolak, garansi) dengan **saldo** penyisihan (`PENYISIHAN_SALDO`), bukan beban penyisihan bulan itu. Di masukan ini beban penyisihan justru negatif tiap bulan, sedangkan saldonya positif; angka per unit menggelembung. (Celah baru, lihat di bawah.)

Lainnya: price protection (`SELISIH_HARGA_PRINSIPAL`) tidak terhubung ke `HARGA_USD_PO` maupun `HARGA_DAFTAR`; `KLAIM_TERBUKA[r]` kembar dengan `PIUTANG_PRINSIPAL[r]`; `JAM_AWAK_UNIT` satu angka untuk semua produk (0,047 jam/unit baik server maupun komponen); beban garansi diakui sebagai persen pendapatan tanpa provisi garansi di neraca.

## Celah registry baru (di luar enam celah di CATATAN-PAKET)
1. `L3.OPS36.KEBOCORAN_UNIT` mencampur saldo penyisihan dengan arus bulanan (butir 5 di atas). Seharusnya beban penyisihan bulan itu (selisih saldo) atau tanpa penyisihan.
2. Catatan baris `L3.OPS36.JAM_AWAK_UNIT` (dari pola OPS-27/29) menyatakan upah awak dibayar lewat jam orang `muat dan kirim` dengan tarif jam L1.9. Di masukan OPS-36 basis upah `muat dan kirim` = BULANAN, jadi jam awak tidak menimbulkan upah apa pun; catatan itu hanya benar bila basisnya JAM, dan registry tidak menjaganya.
3. `L3.OPS36.PENCAPAIAN_TARGET` memakai `BELI_UNIT` (termasuk unit yang diklaim saat terima karena rusak atau kurang), bukan `TERIMA_LAYAK`; prinsipal biasanya hanya mengakui unit yang diterima layak. Mutasi ke `TERIMA_LAYAK` mengubah angka (tertangkap).

## Cabang tak teruji oleh masukan ini
- Trip: hitungan muatan (unit ÷ kapasitas muat) tidak pernah lebih besar dari hitungan titik antar; cabang MAKS ke muatan tidak teruji (mutasi MAKS→MIN tetap tertangkap).
- Kebutuhan unit layak tidak pernah terpotong di nol (MAKS dengan nol tidak aktif).
- Revolver: plafon (15 M) tidak mengikat; pelunasan parsial tidak terjadi (Maret lunas penuh, Januari tanpa saldo).
- Saldo PPN lebih bayar tidak terjadi (utang PPh negatif terjadi sejak revisi 10); pajak tangguhan selalu aset (positif); rugi fiskal awal kosong.
- Beban penyisihan positif tidak terjadi (pemulihan ketiga bulan).
- Faktor serap < 1 hanya di Maret; pool dengan jumlah basis nol tidak terjadi; utilisasi ruang tidak pernah menjadi utilisasi acuan; utilisasi > 1 tidak terjadi.
- Aktivitas berbasis JAM untuk `muat dan kirim` (jam awak sebagai upah) tidak teruji di paket ini.
- Skenario (SKEN_VOL, SKEN_HARGA, SKEN_BAHAN, SKEN_ENERGI, SKEN_UPAH) kosong semua.
- Blok kosong: jasa pendukung, kanal internal, harga lokal rupiah, biaya masuk per unit, biaya proses, susut proses, beban penjualan khusus, pengiriman dan komisi lapis umum, valas pinjaman/sewa/kas, derivatif, PPh final, alokasi biaya bersama, setoran modal, pencairan pinjaman.
- Uang muka prinsipal tidak berubah (1 M sepanjang horizon sama dengan saldo awal), jadi arus kasnya nol.
- Price protection server dan penyimpanan dan perangkat jaringan kosong; backend bid komponen kosong.
- Bulan AKTUAL tidak ada: lima baris AKTUAL lapis khusus, `STOK_AKTUAL_GL`, GL pool, dan semua CEK aktual tidak dinilai.

## Berkas
`hitung_tangan.py`, `periksa_penulis.py`, `bangun_kebijakan.py` (+ `bagian_BE.md`, `bagian_OP.md`), `buat_pos_rinci.py`, `buat_mutasi.py`, `bukti_mutasi.py`, `KEBIJAKAN-kerangka-asli.md` (salinan kerangka penyiap sebelum ditimpa).

## Revisi 10 (R-a03, R-a04)

### Yang berubah
- K-28b (backend hanya atas unit kanal `proyek special bid`), K-15b dan K-22 (pembagi jam awak), urutan hitung di paragraf pembuka; kalimat keadaan masukan di K-71 dan K-84; O.1 (`INSENTIF_RP`, `JAM_ORANG`, `JAM_AWAK_UNIT`), O.3 (insentif per unit), P(a), P(b). K-90 dan K-93 diperiksa: tidak kena.
- K-84 tidak disebut di petunjuk tugas: utang PPh berubah tanda menjadi -5,4 / -6,3 / -70,1 juta (dulu 24,3 / 54,4 / 14,9), jadi kalimat "saldo positif di ketiga bulan" salah sesudah revisi.
- POS-RINCI: tidak ada pos diganti; label `JAM_AWAK_UNIT` mengikuti registry.
- MUTASI (24 menjadi 27): "insentif per unit lupa backend special bid" disesuaikan potongannya; tambah "backend special bid dibayar atas unit semua kanal" (rumus lama), "backend special bid dihitung atas unit kanal system integrator", dan "jam awak dibagi unit ditangani aktivitas terima".
- Mutasi kembali ke pembagi jam awak yang lama (unit terkirim) TIDAK dipasang: hitung tangan memberi angka yang persis sama karena bobot `muat dan kirim` 1. Jadi perbaikan R-a03 sendiri tidak teruji oleh masukan paket ini; ujiannya ada di OPS-27, 28, 29.

### Pemeriksaan
- `hitung_tangan.py` diperbarui dari kalimat baru, lawan `/tmp/s7/f/OPS-36` sesudah revisi: POS-LAPORAN 123 dari 123; POS-RINCI 597 dari 597; TB 336 sel 0 beda; semua baris yang dihitung 2.430 sel 0 beda.
- `periksa_penulis.py` tanpa temuan. `bukti_mutasi.py`: 27 dari 27 mengubah angka di hitung tangan (bukan di mesin; mandor yang menguji dengan mesin). Kedua mutasi jam awak hanya tertangkap kunci rinci.

### Keraguan baru (tidak diubah)
1. Nama kanal `proyek special bid` tertulis tetap di rumus `L3.OPS36.INSENTIF_TOTAL`. Bila anggota kanal diganti nama, backend menjadi nol tanpa galat dan tanpa cek; bila ada dua kanal special bid, hanya satu yang dihitung.
2. Bila bobot arus `muat dan kirim` nol sementara trip ada, jam awak per unit nol tanpa galat (pembaginya dijaga). Tidak terjadi di masukan ini.
3. Backend dihitung atas unit sebelum retur, sama seperti MDF; unit special bid yang diretur tetap mendapat backend.

### Rakitan
- `bangun_kebijakan.py` kini membaca `BAHAN-KEBIJAKAN-OPS-29-beku.md` di folder ini (salinan `OPS-29/tertutup/KEBIJAKAN-sebelum-revisi10.md`), bukan berkas OPS-29. Sebelum isinya diubah, rakitan dari bahan beku terbukti sama byte demi byte dengan KEBIJAKAN lama (md5 `53fc5261263d50ed23cbc314ddcbe402`). Argumen pertama (opsional) = berkas tujuan, untuk merakit ke berkas sementara.
- `KEBIJAKAN-sebelum-revisi10.md` = KEBIJAKAN OPS-36 lama.
- `CATATAN-PAKET.md` (milik penyiap) bagian celah nomor 1 masih menggambarkan backend lama; tidak disentuh.

## Revisi 11 (jenis `kalimat`)

### Yang berubah
- K-27; O.1 (`KLAIM_TERIMA_RP`); O.2 kalimat pembuka (hubungan kontrol TB); O.3 kebocoran per unit (perubahan saldo penyisihan).
- MUTASI: 27 baris, tidak ada yang diganti atau ditambah. Mutasi atas suku biaya proses hasilnya sama; mutasi atas `L3.OPS36.KEBOCORAN_UNIT` tidak mengenai pos yang dinilai.
- Rakitan: sebelum disunting, hasil perakit terbukti sama byte demi byte dengan KEBIJAKAN lama.
- `KEBIJAKAN-sebelum-revisi11.md` = KEBIJAKAN lama. Tidak ada angka laporan, akun TB, atau pos rinci yang berubah.

### Pemeriksaan
- `periksa_rev11.py`: `hasil.csv` 5.415 sel, 12 beda (semuanya `KEBOCORAN_UNIT`); `tb_akhir.csv` 336 sel, 0 beda; K-27 12 dari 12; kebocoran 12 dari 12; kontrol TB 6 dari 6; mutasi 27 dari 27; rakitan sama.
- `hitung_tangan.py` disesuaikan: 2.430 sel, 0 beda; POS-LAPORAN 123 dari 123; POS-RINCI 597 dari 597; TB 336 sel, 0 beda. `bukti_mutasi.py` 27 dari 27 (hitung tangan, bukan mesin).

### Cabang yang tidak teruji
- Biaya proses sendiri per unit kosong.

### Keraguan
- Keraguan 5 dan celah registry baru nomor 1 di atas SELESAI.
- Penyisihan turun tiap bulan di masukan ini, jadi suku itu mengurangi kebocoran per unit. Itu akibat rumus, bukan salah hitung.
