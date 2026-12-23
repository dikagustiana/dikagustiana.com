# CATATAN PENULIS KEBIJAKAN: OPS-70 (E1 ritel + E12 marketplace)

Status: usulan. Penulis membaca rumus registry, `mesin/MESIN.md`, dan keluaran mesin buatan mandor di `/tmp/s7/f/OPS-70`. Mesin hitung **tidak** dijalankan; `masukan/`, `paket/`, dan berkas paket lain tidak diubah. Penyusun kunci tidak membaca berkas ini.

## 0. Bukti kebijakan cukup

`hitung_tangan.py` menghitung dari kalimat kebijakan + `masukan/`, lalu dibandingkan dengan keluaran mesin (toleransi 0,5 Rp):
- POS-LAPORAN: 123 dari 123 sel (41 pos × 3 bulan) cocok;
- akun TB: 444 dari 444 sel (148 akun × 3) cocok; 17 akun di antaranya nol dan memang ditulis nol di O.2;
- POS-RINCI: 40 pos, 357 dari 357 sel cocok;
- semua baris antara yang ikut dihitung: 1.935 sel, 0 beda (sebelum revisi 10; angka sesudahnya di bagian 8).

Batas bukti: penulis hitung tangan ini juga membaca rumus. Skrip itu membuktikan kalimat **sesuai** mesin, bukan bahwa orang yang tidak membaca rumus pasti menafsirkannya sama. Itu tugas kunci.

Registry identik (`cmp`): L1 dan BP-SKEMA = OPS-31, 55, 67, 73, 78; E1 = OPS-31; E12 = OPS-67 dan OPS-73. L2-IF dan lapis khusus hanya milik paket ini.

## 1. Rumus yang dicurigai: dampak di OPS-70

Keadaan 22 Des 2026: **butir 3 sudah diperbaiki di revisi registry 10** (bagian 8); butir 6 belum diputuskan pemilik. Angka di bagian ini dihitung terhadap registry **sebelum** revisi 10, kecuali disebut lain. Angka di bawah dari `dampak_dicurigai.py` (simulasi di hitung tangan, bukan mesin). Tanda: perubahan bila rumus **diperbaiki**.

### Butir 3: PPN di piutang kanal agen dihitung dari nilai transaksi penuh: SUDAH DIPERBAIKI (revisi 10, varian a)
Rumus: `L1.14.PIUTANG` = `L2.IF.DASAR_PIUTANG[c]` × (1 + porsi × tarif PPN) × DSO ÷ hari; `L2.E12.IF_DASAR_PIUTANG` = `TAGIH_KREDIT` (nilai transaksi penuh). Kena dua kanal marketplace; kanal iklan (prinsipal) tidak kena.

Simulasi (a): PPN dalam piutang = dasar PPN (komisi neto + layanan) × porsi kredit × 11%.

| Rp | Jan | Feb | Mar |
|---|---|---|---|
| Piutang marketplace barang konsumen | −76.013.605 | −65.828.070 | −91.777.790 |
| Piutang marketplace elektronik | −468.378.581 | −414.849.600 | −541.237.471 |
| **Jumlah piutang lebih saji** | **−544.392.186** | **−480.677.670** | **−633.015.261** |
| Kas akhir | +544.392.186 | +480.677.670 | +633.015.261 |
| Arus kas operasi | +544.392.186 | −63.714.516 | +152.337.591 |
| Beban kerugian piutang | −1.012.771 | +117.243 | −278.725 |
| Laba bersih | +789.961 | +105.566 | +278.725 |

Bila perbaikannya memakai seluruh dasar PPN tanpa dikalikan porsi kredit, jumlah piutang turun 500.740.031 / 442.334.829 / 581.761.790. Pilihan ini perlu diputuskan bersama butir 3; memo menulis "dasar PPN (komisi)" tanpa menyebut porsi kredit.

Pos kunci yang berubah (kedua varian): 45 sel di 18 pos laporan (KAS, MK_ASET, MK_LIAB, TOTAL_ASET, TOTAL_LIAB, EKUITAS, SALDO_LABA, BEBAN_JUAL, EBIT, EBITDA, LSP, PPH_YTD, PPH, UTANG_PPH, LABA_BERSIH, LABA_KOMPREHENSIF, AK_OPERASI, ARUS_KAS_BERSIH), 17 sel di 7 akun TB (KAS, PIUTANG, CKPN, CKPN_BEBAN, PAJAK_KINI, UTANG_PPH, SALDO_LABA). Pos rinci: tidak ada.

### Butir 6: dasar PPN keluaran E12 tidak dikurangi pengurang promo: HIDUP, belum diputuskan
Rumus: `L2.E12.IF_DASAR_PPN` tanpa `PENGURANG_PROMO`. Di paket ini pengurangnya **insentif penjual** (semua kanal MERCHANT), bukan voucher pembeli; voucher sudah beban pemasaran. Simulasi: dikurangi `PENGURANG_PROMO` × (1 − porsi internal).

| Rp | Jan | Feb | Mar |
|---|---|---|---|
| PPN keluaran bulan itu | −31.284.000 | −24.913.900 | −37.310.834 |
| Saldo PPN akhir (= utang) | −31.284.000 | −24.913.900 | −37.310.834 |
| Setoran PPN | 0 | −31.284.000 | −24.913.900 |
| Kas akhir | −31.284.000 | −24.913.900 | −37.310.834 |

Kas ikut turun karena piutang tidak berubah: PPN yang tidak lagi dipungut dianggap tidak diterima. Laba tidak berubah.
Pos kunci yang berubah: 26 sel di 9 pos laporan (PPN_KELUARAN, SETOR_PPN, SALDO_PPN, KAS, MK_LIAB, TOTAL_ASET, TOTAL_LIAB, AK_OPERASI, ARUS_KAS_BERSIH), 6 sel di 2 akun TB (KAS, UTANG_PPN), 9 sel rinci (`L2.E12.IF_DASAR_PPN`, tiga kanal). **Sesudah revisi 10 dampaknya berbeda; lihat bagian 8.**

## 2. Keraguan lain atas rumus

1. **Penjualan internal dieliminasi tanpa beban di sisi pembeli** (PRD-04 celah 3). `L1.15.HPP` dan pendapatan sama-sama dikurangi 115,2 / 97,9 / 149,3 jt, tetapi E1 tidak pernah mencatat biaya iklan sebesar itu. Akibatnya laba sebelum pajak gabungan lebih saji sebesar itu tiap bulan (beban pokok dikurangi biaya yang tidak ada).
2. **Pembelian bersih E1 ikut dikurangi penjualan internal** (`L1.13.PPN_MASUKAN`, `L1.14.UTANG_BAHAN`), padahal pembelian barang dagang tidak memuat iklan internal. PPN masukan kurang saji 11,4 / 9,7 / 14,8 jt (nilai × 9,9%); utang usaha kurang saji 122,5 / 115,3 / 158,8 jt.
3. **Upah variabel tercampur antar-engine.** Upah borongan dan jam gudang E1 (94,0 / 79,5 / 113,5 jt) dan tenaga lepas E12 (28,8 / 26,6 / 28,8 jt) dijumlah di kelompok LANGSUNG lalu dibagi 60/40, jadi 40% upah gudang menjadi beban marketplace. Jumlah beban pokok tidak berubah; beban per produk dan per kanal berubah. Sama dengan OPS-73 catatan 2.
4. **Tarif kurir per unit, bukan per paket** (`L2.E1.BIAYA_ANGKUT` = unit × tarif; catatan L3 "per paket"). Unit per titik antar 1,6 dan 1,3, jadi bila tarif diisi per paket, biaya kurir lebih saji 1,6× dan 1,3×. Sudah di CATATAN-PAKET no. 2; ditulis tegas di K-207.
5. **Garansi 0,5% pendapatan masuk dasar PPN masukan dan utang lain-lain**, tanpa provisi: ekspor E1 untuk bagian beban penjualan tanpa PPN selalu nol. Garansi lazimnya provisi (nonkas, tanpa PPN). Dampak kecil: 13,0 / 10,0 / 14,9 jt per bulan.
6. **Saldo iklan prabayar tidak konsisten dengan porsi kredit dan internal** (`L2.E12.UM_PELANGGAN`): 15 hari penuh NTB bulan berikut dianggap prabayar, padahal 30% iklan ditagih kredit dan 12% dibeli ritel sendiri (saldo dengan pihak sendiri tidak dieliminasi).
7. **Komisi lapis umum atas iklan dihitung sebelum eliminasi**: 3% × penjualan internal = 3,5 / 2,9 / 4,5 jt komisi atas penjualan ke diri sendiri.
8. **Biaya layanan tidak dibalik saat pesanan batal**, sedangkan komisi dibalik penuh. Bisa benar menurut kontrak; perlu fakta klien.
9. **Label `L3.OPS70.KAS_DIBATASI_TOTAL` menyebut dompet**, tetapi rumusnya hanya dana titipan. Saldo dompet 1,6–2,2 M berada di kas biasa.
10. **Baris lapis khusus yang menjumlah huruf `c` dua engine** hanya memuat satu engine (sudah di CATATAN-PAKET). O.3 melarang memakainya sebagai kontrol; tidak masuk POS-RINCI.
11. **Piutang jasa pemenuhan tidak ada**: pendapatan sampingan dianggap tunai, dan beban pokoknya tanpa PPN masukan.

## 3. Celah registry baru

- `L2.E1` tidak punya baris bagian nonkas beban penjualan yang berisi garansi (butir 5 di atas).
- Tidak ada cek bahwa penjualan internal punya lawan pembelian di engine lain (butir 1 dan 2; pilihan C di RUMUS-DICURIGAI bagian G akan menampakkannya di sini: selisih = seluruh penjualan internal).

## 4. Blok engine

- Shift tambahan: tidak ada di kedua engine (K-30a).
- Tarif pool mengikuti kegiatan: E1 listrik, air, pemeliharaan alat (per jam alat); E12 sistem (per unit terjual), pusat layanan (per jam layanan). Semua hidup.
- K lapis umum yang berbeda dari kerangka penyiap (†, dipasang otomatis oleh `gabung.py`): 50 dari 56. Tetap: K-02, K-51, K-67, K-70, K-86, K-87. Yang isinya paling berubah: K-80, K-81, K-90, K-91 (dua engine dan eliminasi), K-82, K-84, K-85, K-95, K-96, K-102 (saldo bertanda), K-52, K-66, K-100, K-103. Sebagian lain hanya beda redaksi atau tambahan keterangan masukan.

## 5. Mutasi

27 mutasi: 10 E1, 14 E12 (tiga ditambah di revisi 10), 3 lapis umum. `periksa_penulis.py` memastikan `lama` muncul tepat sekali di rumus dan hasilnya terbaca parser. `bukti_mutasi.py` meniru tiap mutasi di hitung tangan: 27 dari 27 mengubah pos kunci. Uji lewat mesin oleh mandor: 24 dari 24 sebelum revisi 10; daftar baru belum diuji mesin dan perlu disalin ke `OPS-70/MUTASI.csv`.

Tidak mengubah pos laporan sama sekali (tertangkap di akun IDLE dan kunci rinci saja), karena alokasi + beban menganggur selalu sama dengan nilai pool:
- jam lini memakai hari kalender;
- jam layanan tersedia tanpa porsi bersama.

## 6. Cabang tak teruji oleh masukan ini

- **E12:** pelanggan PENGGUNA; batas pengurang pendapatan yang mengikat; batas nol pencairan, pembayaran utang, dan setoran pungutan; porsi komisi dibalik di antara 0 dan 1; insentif volume; selisih tarif; stok, hangus, nilai, dan deposit blok; dana titipan jangka panjang; kasbon; kuota terlampaui; jumlah basis alokasi nol.
- **E1:** penjualan internal dari E1; biaya proses dan susut penanganan; kebutuhan beli dibatasi nol; trip ditentukan kapasitas muat (selalu ditentukan titik antar); utilisasi ruang sebagai penentu faktor serap (selalu di bawah utilisasi aktivitas); utilisasi di atas 1; penjualan di atas kapasitas; jumlah basis nol; varians.
- **Antar-engine:** jumlah porsi biaya bersama bukan 1; porsi kena PPN di antara 0 dan 1.
- **Lapis umum:** revolver ditarik atau dilunasi; saldo PPN lebih bayar; PPh 29; setoran modal; valas; derivatif; PPh final; talangan; biaya bersama entitas; pengiriman lapis umum; pembayaran bonus; semua skenario L1.17; sisa masa saldo awal prepaid.
- **Teruji:** PPh lebih bayar (Feb, Mar) dan beban pajak kini negatif (Feb); pemulihan CKPN (Feb) dan penyisihan persediaan (Jan, Mar); faktor serap di bawah 1 di kedua engine (Feb); pembelian valas dengan bea; THR dibayar (Mar).

## 7. Alat (`tertutup/`)

`KEBIJAKAN-kerangka-asli.md` (salinan kerangka); `bagian_A.md`, `bagian_B.md` (B dan C), `bagian_DE.md`, `bagian_FN.md`, `bagian_OP.md` (sumber teks); `gabung.py` (menyusun KEBIJAKAN.md dan POS-RINCI.csv); `hitung_tangan.py`; `buat_mutasi.py`, `bukti_mutasi.py`; `periksa_penulis.py`; `dampak_dicurigai.py`. Bagian lapis umum di `hitung_tangan.py` disalin dari OPS-55 (L1 identik).

## 8. Revisi 10 (22 Des 2026)

**Yang mengenai paket ini:** hanya R-b03 (E12). Dibandingkan `/tmp/dasar10/OPS-70` lawan `/tmp/s7/f/OPS-70`: semua sel yang berubah turun dari piutang dua kanal marketplace; kanal iklan dan kanal ritel tidak berubah. Masukan tidak berubah. Rumus baru: `L2.E12.PPN_PIUTANG` = `IF_DASAR_PPN` x `PORSI_KREDIT` x porsi kena PPN x tarif; `L2.E12.IF_DASAR_PIUTANG` = (`TAGIH_KREDIT` x (1 - porsi internal) + `PPN_PIUTANG`) / (1 + porsi kena PPN x tarif). Ini varian (a) bagian 1, dengan angka yang sama persis.

**K-nn yang berubah:** K-20 (PPN di dalam tagihan kredit) dan K-90 (isi piutang, saldo pembuka). K-80, K-240, K-242, K-243, bagian O, bagian P, dan POS-RINCI diperiksa dan tetap benar. Kebijakan menjelaskan piutang langsung (tagihan + PPN), bukan lewat dasar "setara sebelum PPN" yang dipakai registry; hasilnya sama.

**Pemeriksaan:** `hitung_tangan.py` diperbarui. POS-LAPORAN 123 dari 123, TB 444 dari 444, POS-RINCI 357 dari 357, seluruh baris 1.944 sel dengan 0 beda.

**Mutasi:** tidak ada yang diganti; tiga ditambah: PPN piutang tanpa porsi kredit, PPN piutang dari nilai tagihan penuh (rumus lama untuk kanal agen), piutang tanpa PPN di dalam tagihan kredit. Mutasi "dasar PPN iklan tanpa eliminasi internal" tetap terpasang, tetapi kini juga mengubah piutang iklan (57 sel laporan, dulu 26).

**Keraguan baru:**
1. **Saldo pembuka belum disetarakan.** Piutang pembuka dua kanal marketplace 4.060 jt masih menurut cara lama. Bila susunannya sama dengan Januari, kelebihannya kira-kira 380 jt (perkiraan: 4.060 x 544 / 5.780), dan sebesar itu kas operasi Januari terbantu sekali. Perbaikan bersih: turunkan saldo pembuka piutang dan cadangannya, lawan saldo laba. Itu mengubah masukan dan kunci.
2. **Butir 6 kini juga mengubah piutang.** PPN piutang memakai dasar PPN, jadi bila insentif penjual dikurangkan dari dasar PPN: PPN keluaran tetap -31.284.000 / -24.913.900 / -37.310.834, piutang ketiga kanal E12 -2.270.613 / -2.049.477 / -2.764.077, kas -29.013.387 / -22.864.423 / -34.546.757, laba bersih +8.474 / +1.607 / +3.679. Pos kunci yang berubah menjadi 57 sel di 21 pos laporan, 20 sel di 8 akun TB, dan 9 sel rinci.

Keraguan lain di bagian 2 tidak tersentuh revisi ini.

## 9. Revisi 11 (22 Des 2026)

**Yang mengenai paket ini:** R-b04 (hidup) dan R-a02 (laten). `L2.E12.UM_PELANGGAN` kini memakai `BERIKUT(L2.E12.GTV_P_TUNAI[c])`, dan `GTV_P_TUNAI` = `GTV_P` x (1 - `PORSI_KREDIT`). `L2.E1.KLAIM_TERIMA_RP` kini memakai `HARGA_BELI` dikurangi `BIAYA_PROSES_UNIT`; biaya proses kosong di sini, jadi angkanya tetap. Tahap b (akun TB) tidak mengubah paket ini. Masukan tidak berubah.

**K-nn yang berubah:** K-26 (cara hitung dan saldo pembuka), K-217 (klaim saat terima); K-96 hanya keterangan. Bagian O: definisi `L2.E12.UM_PELANGGAN`, akun `K16_UM_PELANGGAN`, dan kontrol TB yang kini ditulis eksplisit. K-242 diperiksa dan tetap benar: saldo iklan prabayar tidak dieliminasi.

**Pos rinci:** tidak berubah. **Mutasi:** 28 baris. Baris 16 dipasang ulang pada rumus baru; ditambah "saldo iklan memuat bagian yang dijual kredit" (`L2.E12.GTV_P_TUNAI`, yaitu rumus lama). Tidak ada mutasi untuk R-a02, karena merusaknya tidak mengubah angka. `MUTASI.csv` di akar paket adalah salinan mandor versi lama; salin ulang dari `tertutup/`.

**Rakitan:** `gabung.py` hanya membaca berkas paket ini, dan sebelum disunting hasilnya (KEBIJAKAN dan POS-RINCI) sama byte demi byte. Tidak ada bahan paket lain yang perlu dibekukan. Salinan lama: `KEBIJAKAN-sebelum-revisi11.md`.

**Pemeriksaan** (keluaran mandor `/tmp/s7/f/OPS-70`; mesin tidak saya jalankan): POS-LAPORAN 123 dari 123; POS-RINCI 357 dari 357 sel; TB 444 sel, 0 beda; seluruhnya 1.953 sel, 0 beda. 28 dari 28 mutasi mengubah pos kunci di hitung tangan; uji dengan mesin tetap tugas mandor. Kontrol TB: akun neraca nol, dan akun laba rugi tanpa IDLE ditambah laba bersih kumulatif nol, ketiga bulan. Batas bukti sama dengan bagian 0.

**Keraguan sesudah revisi**
1. **Saldo pembuka iklan prabayar 480 juta belum disetarakan.** Dengan porsi kredit 30 persen, saldo setaranya kira-kira 336 juta (perkiraan). Jadi sekitar 144 dari penurunan 192,1 juta di Januari adalah penyesuaian sekali. Arahnya berlawanan dengan penyesuaian piutang pembuka revisi 10 (sekitar 380 juta menambah kas).
2. Keraguan lama nomor 6 selesai untuk porsi kredit. Bagian internal masih terbuka: 12 persen iklan dibeli ritel sendiri, dan saldo dengan pihak sendiri itu tidak dieliminasi.
3. Dampak butir 6 RUMUS-DICURIGAI (angka di bagian 8) dihitung ulang dan tidak berubah.

**Cabang tak teruji tambahan:** klaim saat terima dengan biaya proses terisi; porsi kredit yang berubah antarbulan (rumus memakai porsi bulan berikut).
