# CATATAN PENULIS KEBIJAKAN OPS-68 (engine E8 + E12; tertutup, boleh memuat potongan rumus)

Ditulis paling akhir. Kebijakan menggambarkan rumus registry apa adanya; keraguan di bawah TIDAK dibetulkan di KEBIJAKAN.md. Status: usulan. **Bagian sampai "Cabang tak teruji" menggambarkan keadaan SEBELUM revisi 10**; keadaan terkini ada di bagian "Revisi 10" di akhir berkas.

## Dasar dan pemeriksaan sendiri
- Dengan `cmp`/`md5sum`: registry L1 identik dengan OPS-50, 52, 53, 54, 62, 33, 67, 73; L2-E8 identik dengan OPS-50, 52, 53, 54; L2-E12 identik dengan OPS-67 dan OPS-73. L2-IF, akun TB, dan lapis khusus berbeda dan dibaca sendiri.
- Bagian A dan F–N berasal dari teks OPS-53, disesuaikan ke masukan paket ini. Bagian B–E, O, dan P ditulis untuk paket ini.
- `hitung_tangan.py` lawan keluaran mandor `/tmp/s7/f/OPS-68` (mesin tidak saya jalankan): POS-LAPORAN 123 dari 123 sel; POS-RINCI 40 pos, 309 dari 309 sel (sama dengan jumlah sel mesin untuk id itu); TB 138 akun × 3 = 414 sel, 0 beda (19 akun bernilai nol tidak punya baris di hitung tangan); seluruhnya 2.469 sel baris, 0 beda.
- Batas bukti: skrip itu ditulis pihak yang membaca rumus, **sebelum** kalimat kebijakan ditulis, dan lapis umum serta E8-nya disalin dari skrip OPS-53. Kecocokannya membuktikan pemahaman atas rumus, bukan bahwa kalimatnya cukup jelas. Itu baru teruji oleh penyusun kunci.
- `periksa_penulis.py`: 206 input engine dan lapis khusus disebut semua di baris Input; tidak ada id asing, sisa penanda, fungsi rumus, atau rujukan K-nn yatim. `periksa_angka.py`: angka contoh di kebijakan dicari di hitung tangan dan masukan; 11 yang tidak ditemukan langsung (faktor, selisih dua pos, nilai awal hak guna) dicek terpisah.
- `bukti_mutasi.py`: 25 dari 25 mutasi mengubah pos kunci di hitung tangan. Uji dengan mesin tetap tugas mandor.

## Dampak butir RUMUS-DICURIGAI yang belum diputuskan
Dihitung `dampak_curiga.py` pada hitung tangan (andaian; registry tidak diubah). Beda = sesudah perbaikan − sekarang, juta rupiah, Jan / Feb / Mar. Butir 1, 2, 3, 6 **hidup**; butir 5 **tidak hidup**. Di Maret kas dijaga di kas minimum 2 miliar oleh revolver, jadi beda kas Maret pindah ke `L1.12.PINJAMAN[rekening koran]` (AKUN:UTANG_BANK), kecuali di butir 3 sebagian.

### Butir 1 (E8): utang gaji kelompok langsung tercatat dua kali
Sekarang `L2.E8.UTANG_GAJI` 139,247 / 153,730 / 139,247 (saldo pembuka 130), di atas `L1.9.UTANG_GAJI[LANGSUNG]` 235,525 / 259,670 / 235,525.

| Pos | Jan | Feb | Mar |
|---|---|---|---|
| L1.15.MK_LIAB | −139,247 | −153,730 | −139,247 |
| L1.15.KAS, L1.15.TOTAL_ASET | −9,247 | −23,730 | 0 |
| Pinjaman revolver | 0 | 0 | +9,247 |
| L1.15.TOTAL_LIAB | −139,247 | −153,730 | −130,000 |
| L1.15.AK_OPERASI | −9,247 | −14,483 | +14,483 |
| L1.13.SALDO_LABA, L1.15.EKUITAS | +130 | +130 | +130 |

Laba rugi tidak berubah. Tabel menganggap saldo pembuka engine 130 juta dipindah ke saldo laba pembuka; bila data tidak disesuaikan, neraca berselisih 130 juta tiap bulan. 29 sel berubah, belum termasuk 6 sel AKUN:K8_UTANG_GAJI dan pos rinci `L2.E8.UTANG_GAJI` bila barisnya ikut dibuang.

### Butir 2 (E8): PPN atas uang muka kontrak
Uang muka diterima 600 juta (Januari) dan 900 juta (Maret), kanal fee proyek; dihitung × (1 − porsi internal 3%) seperti usulan.

| Pos | Jan | Feb | Mar |
|---|---|---|---|
| L1.13.PPN_KELUARAN, L1.13.SALDO_PPN, L1.15.MK_LIAB | +64,020 | 0 | +96,030 |
| L1.13.SETOR_PPN | 0 | +64,020 | 0 |
| L1.15.KAS, L1.15.TOTAL_ASET | +64,020 | 0 | 0 |
| Pinjaman revolver | 0 | 0 | −96,030 |
| L1.15.AK_OPERASI | +64,020 | −64,020 | +96,030 |

PPN yang tidak pernah dipungut 160,05 juta dalam tiga bulan. Laba rugi tidak berubah; 20 sel. Saldo pembuka uang muka 400 juta juga diakui di Januari tanpa PPN; apakah PPN-nya sudah dipungut di 2026 tidak terlihat dari masukan.

### Butir 3 (E12): PPN di piutang kanal agen dihitung dari nilai transaksi penuh
Andaian pilihan (a): PPN dalam piutang = dasar PPN × porsi kredit × tarif. **Dampak terbesar di paket ini.**

| Pos | Jan | Feb | Mar |
|---|---|---|---|
| L1.14.PIUTANG televisi | −789,729 | −609,390 | −935,709 |
| L1.14.PIUTANG digital | −154,321 | −136,684 | −194,444 |
| L1.14.PIUTANG cetak | −234,994 | −203,259 | −264,368 |
| **Jumlah piutang** (AKUN:PIUTANG; `L3.OPS68.SELISIH_MODAL_KERJA_MEDIA`) | −1.179,044 | −949,334 | −1.394,521 |
| L1.15.MK_ASET (piutang neto cadangan) | −1.171,510 | −943,161 | −1.385,644 |
| L1.15.KAS | +1.179,044 | +949,334 | +99,894 |
| Pinjaman revolver | 0 | 0 | −1.294,627 |
| L1.15.AK_OPERASI | +1.179,044 | −229,710 | +445,188 |
| L1.15.BEBAN_JUAL (beban cadangan) | −7,533 | +1,360 | −2,705 |
| L1.15.LABA_BERSIH | +5,876 | −1,061 | +2,110 |

Bila diperbaiki, penarikan revolver Maret 1,29 miliar tidak pernah terjadi. Saldo pembuka piutang (19,25 miliar) dibuat dengan cara sekarang, jadi sebagian beda Januari adalah penyesuaian saldo pembuka. 80 sel berubah.

### Butir 5 (E8): saldo pembuka aset pengembangan
Nol. `PORSI_KAPITAL`, `MASA_AMORT_PENGEMBANGAN`, dan saldo pembuka kosong (K-128).

### Butir 6 (E12): dasar PPN tidak dikurangi promo
Hanya kanal digital; pengurang promo 10 / 16 / 12,6.

| Pos | Jan | Feb | Mar |
|---|---|---|---|
| L1.13.PPN_KELUARAN, L1.13.SALDO_PPN, L1.15.MK_LIAB | −1,100 | −1,760 | −1,386 |
| L1.13.SETOR_PPN | 0 | −1,100 | −1,760 |
| L1.15.KAS, L1.15.TOTAL_ASET | −1,100 | −1,760 | 0 |
| Pinjaman revolver | 0 | 0 | +1,386 |

30 sel berubah; laba rugi tidak berubah.

## Keraguan atas rumus (urut penting, di luar butir di atas)
1. **Penjualan internal menambah laba kotor.** `L1.15.PENDAPATAN` dan `L1.15.HPP` sama-sama dikurangi `L2.IF.PDPT_INTERNAL`, dengan anggapan engine pembeli sudah mencatat beban sebesar itu. E12 tidak mencatatnya, jadi laba kotor memuat 70,560 / 35,280 / 80,262 juta fee yang ditagih kepada diri sendiri, dan nilai itu dianggap diterima tunai (piutangnya sudah dikurangi 3%). Terhadap laba sebelum pajak 713,7 / −325,5 / 1.072,7 juta ini material. Perluasan celah 1 CATATAN-PAKET dan bagian G RUMUS-DICURIGAI.
2. **Eliminasi internal mengurangi pembelian bahan yang tidak memuatnya.** `L1.14.UTANG_BAHAN` menjadi 126,3 / 204,2 / 155,2 juta, tanpa pengurang 201,3 / 245,7 / 240,6 juta; `L1.13.PPN_MASUKAN` kurang 7,0 / 3,5 / 7,9 juta. Pada porsi internal 10% utang bahan negatif (celah 1 CATATAN-PAKET).
3. **Utang gaji engine memakai gaji 80 orang penuh.** `L2.E8.UTANG_GAJI` memakai `L1.9.GAJI_BULANAN[k=LANGSUNG]` tanpa `PORSI_BERSAMA`, padahal 20 orang adalah tim media dan biaya lain E8 memakai 75%. Dengan porsi, saldonya 105,4 / 116,3 / 105,4 juta, bukan 139,2 / 153,7 / 139,2. Khusus paket multi-engine; berdiri di atas butir 1.
4. **Uang muka pengiklan media (E12) tidak dikenai PPN dan mengabaikan porsi kredit.** `UM_PELANGGAN` = NTB prinsipal bulan berikut × 15 hari, penuh, sementara separuh nilai itu juga ditagih kredit dan menjadi piutang. Saldo 1.887 / 2.679 / 2.419 juta. Masalah PPN-nya sejenis butir 2, tetapi di E12 dan tidak ada di memo.
5. **Jam lembur menjadi beban tenaga menganggur.** `JAM_LEMBUR` menambah penyebut `TERSERAP_PCT` saja. `BENCH` 300,1 / 498,5 / 175,6 juta; tanpa jam lembur di penyebut 276,3 / 477,4 / 148,8. Jumlah beban pokok tidak berubah. Tidak satu peran pun melewati kapasitas reguler, jadi lembur tidak dibutuhkan oleh hitungan jam.

Lebih kecil:
- Porsi bersama tetap 25% dikenakan pada semua aset PABRIK: engine media memikul 20,4 / 33,2 / 33,2 juta penyusutan studio, kendaraan produksi, dan sewa studio, dibagi menurut luas ruang.
- Upah harian kedua engine dicampur lalu dibagi 25 : 75 (celah OPS-49 no. 2). E12 memikul 15,3 juta sedangkan upah hariannya sendiri 21,4 juta (Januari).
- Unit terjual engine media menjumlah slot televisi, seribu tayang, dan titik reklame; digital menerima sekitar 99% pool berbasis unit.
- Jam tersedia E12 tidak dikurangi hari tidak hadir, E8 dikurangi.
- Penagihan ulang biaya dinas ikut menagih dinas unit tanpa tagihan (Maret 1 dari 14 kampanye, 4,3 juta).

## Celah registry baru
- Butir 1 (laba) dan butir 3 di atas: CATATAN-PAKET hanya mencatat akibat neraca (utang bahan negatif), belum akibat laba.
- Butir 4: uang muka E12 di luar dasar PPN; bandingkan E5, E7, E10 yang memasukkannya.
- Baris memo lapis khusus yang hanya memuat satu engine (`PDPT_NETO_TOTAL`, `PDPT_AGENSI_TOTAL`, `PDPT_FEE_KOMISI_TOTAL`, `UANG_MUKA_PENGIKLAN`, `LABA_KOTOR_KAMPANYE`) sudah dikenal; bagian O.3 memberi peringatan dan tidak satu pun dipakai di POS-RINCI.

## K-nn lapis umum yang diubah
Tanda † otomatis bila teks berbeda dari kerangka: 51 dari 56 nomor. Yang tetap: K-03, 04, 70, 86, 87. Banyak † hanya berarti angka masukan ditambahkan. Yang **perlakuannya** berbeda dari kerangka: K-41, K-44, K-50 (tenaga pitch), K-52, K-56, K-58, K-62, K-64, K-65, K-66, K-80, K-81, K-82/84/85/95/96/102 (saldo bertanda), K-90, K-91, K-94, K-100, K-101.

## Blok shift dan tarif pool
Kedua engine tidak punya blok shift. Tarif pool diisi dan teruji di kelima tempat: E8 pemeliharaan alat, kendaraan, utilitas; E12 sistem reservasi, pusat layanan.

## Mutasi yang hanya tertangkap sebagian kunci
- Hanya pos rinci: "upah layanan dibagi menurut unit terjual bukan jam layanan".
- Pos rinci dan akun TB, bukan pos laporan: "jam tersedia engine media tanpa porsi biaya bersama", "faktor serap memakai utilisasi tertagih bukan utilisasi total" (AKUN:IDLE), "porsi kapasitas terserap memakai jam tersedia tanpa lembur" (AKUN:K8_BENCH).

## Cabang tak teruji
- E12: peran AGEN dengan pelanggan `MERCHANT`; promo melebihi pendapatan kanal (beban promo); setoran titipan, setoran kredit, dan pembelian blok yang terpotong batas nol; utilisasi di atas 1; harga beli blok yang berubah (harga rata-rata selalu 38 juta, jadi salah pakai harga beli tidak tertangkap); deposit tersisa di akhir bulan; semua blok di K-17; porsi internal E12; kuota terlampaui.
- E8: uang muka melebihi pendapatan (batas "lebih kecil" selalu jatuh ke sisi uang muka, dan liabilitas kontrak selalu habis); jam di atas kapasitas; porsi terserap mencapai 1; skenario; bahan valas; kapitalisasi pengembangan; diskon dan potongan KPI pada lini yang sama; dasar tagihan negatif; peran penentu yang berganti (selalu manajer akun).
- Antar-engine: porsi bersama tidak berjumlah 1; pembelian bahan bersih negatif; basis pool nol.
- Lapis umum: skenario, valas, derivatif, PPN lebih bayar, pajak tangguhan negatif, rugi pelepasan, plafon revolver habis, pengiriman, listing.

## Revisi 10 (22 Des 2026)

**Butir RUMUS-DICURIGAI.** Butir 1, 2, 3 sudah diperbaiki di registry; tabel dampaknya di atas menjadi riwayat, dan `dampak_curiga.py` kini hanya memuat butir 5 dan 6. Butir 5 tetap tidak hidup (blok sisa masa kosong). Butir 6 masih terbuka, dan dampaknya kini lebih luas karena PPN di piutang ikut dasar PPN: PPN keluaran −1,100 / −1,760 / −1,386; piutang digital −0,852 / −1,509 / −1,073; kas −0,248 / −0,251 / −0,313; laba bersih +0,005 / +0,004 / −0,003 juta; 92 sel.

**K-nn yang berubah:** K-02, 20, 56, 80, 90, 96, 115, 119, 128, 142, 143; K-134 dihapus; K-71, 83, 84 hanya angka contoh atau keterangan. K-116 (petunjuk perevisi) tidak perlu berubah: ia hanya menyatakan pendapatan neto tidak memuat tagih ulang.

**Pos rinci:** `L2.E8.UTANG_GAJI` diganti `L2.E12.PPN_PIUTANG`.

**Mutasi:** 31 baris.
- Dibuang: "utang gaji tenaga jasa hanya sebesar porsi engine" (barisnya dihapus).
- Diganti nama: mutasi `L2.E8.IF_DASAR_PIUTANG`, kini hanya mengubah piutang.
- Ditambah tujuh: `L2.E8.IF_LIAB_OPS_LAIN`, `L2.E8.IF_DASAR_PPN` (dua), `L2.E8.PDPT_TAGIH_DINAS`, `L2.E8.BIAYA_BAHAN` (mengisi K8_HPP), `L2.E12.PPN_PIUTANG`, `L2.E12.IF_DASAR_PIUTANG`.
- Rumus baru yang **tidak** bisa dimutasi di masukan ini karena nilainya nol: `L2.E8.KAPITAL_SDM_TL`, `KAPITAL_STAF`, `PENGEMBANGAN_AWAL_LEPAS`, `PENGEMBANGAN_AWAL_SISA`, dan suku saldo pembuka di `AMORT_PENGEMBANGAN`. Tambahkan ke "Cabang tak teruji", bersama porsi kena PPN selain 1 di `IF_DASAR_PIUTANG` E12.
- `MUTASI.csv` di akar paket adalah salinan mandor dan masih versi lama; salin ulang dari `tertutup/`.

**Pemeriksaan sesudah revisi** (keluaran mandor `/tmp/s7/f/OPS-68`, mesin tidak saya jalankan): POS-LAPORAN 123 dari 123; POS-RINCI 40 pos, 318 dari 318 sel; TB 139 akun × 3 = 417 sel, 0 beda; seluruhnya 2.478 sel, 0 beda. 31 dari 31 mutasi mengubah pos kunci di hitung tangan. Kontrol TB laba rugi (tanpa IDLE dan K8_BENCH) terhadap laba bersih kumulatif: nol di ketiga bulan. Batas buktinya sama dengan sebelumnya: skrip disesuaikan oleh pembaca rumus.

**Keraguan sesudah revisi**
1. **Uang muka kini diperlakukan berbeda di dua engine paket yang sama.** Uang muka kontrak E8 kena PPN saat diterima, uang muka pengiklan E12 (`L2.E12.UM_PELANGGAN`, saldo 1.887 / 2.679 / 2.419 juta) tidak. Alasan perbaikan butir 2 berlaku juga di sini.
2. **Penyesuaian piutang pembuka besar.** Piutang pembuka ketiga kanal agen 13.200 juta disusun dengan PPN atas nilai media penuh. Dengan rasio Januari, kelebihannya sekitar 1.170 juta (perkiraan; susunan saldo pembuka tidak ada di masukan). Hampir seluruh kenaikan kas Januari dari perbaikan butir 3 adalah penyesuaian sekali ini, bukan kinerja Januari. Menyusun ulang piutang pembuka di data rekaan akan menghilangkannya.
3. Keraguan nomor 1, 2, 4, 5 di atas tetap berlaku. Nomor 3 (utang gaji engine memakai 80 orang penuh) selesai karena barisnya dihapus. Tagih ulang dinas atas unit tanpa tagihan juga selesai.
4. Akibat ikutan: penarikan rekening koran Maret tidak terjadi lagi, jadi cabang "revolver ditarik" kini tidak teruji di paket ini; dahulu teruji.

## Revisi 11 (22 Des 2026)

**Yang mengenai paket ini:** R-b04 saja. `L2.E12.UM_PELANGGAN` kini memakai `BERIKUT(L2.E12.GTV_P_TUNAI[c])`, dan `GTV_P_TUNAI` = `GTV_P` x (1 - `PORSI_KREDIT`). Tahap b (akun TB) tidak mengubah paket ini. Masukan tidak berubah.

**K-nn yang berubah:** K-26 (cara hitung dan saldo pembuka), K-02 (catatan saldo pembuka); K-71 dan K-96 hanya keterangan. K-140 disebut di tabel perevisi, tetapi hanya memuat uang muka lapis umum, jadi tidak disentuh. Bagian O: definisi `L2.E12.UM_PELANGGAN` dan akun `K16_UM_PELANGGAN`. Di K-71 angka kas sebelum revolver yang dulu ditulis sebagai contoh diganti kalimat, supaya hasil Maret tidak diberikan kepada penyusun kunci.

**Pos rinci:** tidak berubah. **Mutasi:** 32 baris. Baris 7 dipasang ulang pada rumus baru; ditambah "uang muka pengiklan memuat bagian yang dijual kredit" (`L2.E12.GTV_P_TUNAI`, yaitu rumus lama). `MUTASI.csv` di akar paket adalah salinan mandor versi lama; salin ulang dari `tertutup/`.

**Rakitan:** `bangun_kebijakan.py` hanya membaca `tertutup/` paket ini, dan sebelum disunting hasilnya sama byte demi byte dengan KEBIJAKAN. Tidak ada bahan paket lain yang perlu dibekukan. Salinan lama: `KEBIJAKAN-sebelum-revisi11.md`.

**Pemeriksaan** (keluaran mandor `/tmp/s7/f/OPS-68`; mesin tidak saya jalankan): POS-LAPORAN 123 dari 123; POS-RINCI 318 dari 318 sel; TB 417 sel, 0 beda; seluruhnya 2.490 sel, 0 beda. 32 dari 32 mutasi mengubah pos kunci di hitung tangan; uji dengan mesin tetap tugas mandor. Kontrol TB: akun neraca nol, dan akun laba rugi tanpa IDLE dan K8_BENCH ditambah laba bersih kumulatif nol, ketiga bulan. Batas bukti sama dengan sebelumnya: skrip disesuaikan oleh pembaca rumus.

**Keraguan sesudah revisi**
1. **Saldo pembuka uang muka 1.900 juta belum disetarakan.** Dengan porsi kredit 50 persen, saldo setaranya kira-kira 950 juta (perkiraan). Jadi hampir seluruh penurunan 956,5 juta di Januari adalah penyesuaian sekali, bukan gerak usaha. Arahnya berlawanan dengan penyesuaian piutang pembuka revisi 10 (sekitar 1.170 juta menambah kas), sehingga keduanya sebagian saling menutup dan mudah terlewat. Perbaikan bersih: susun ulang kedua saldo pembuka di data rekaan.
2. Keraguan lama nomor 4 selesai untuk porsi kredit. Bagian PPN-nya masih terbuka: uang muka pengiklan E12 tidak kena PPN, sedangkan uang muka kontrak E8 kena.
3. Uang muka dihitung dari NTB sebelum refund (refund luar ruang tidak dikurangkan), sedangkan piutang dihitung dari nilai sesudah refund. Dampak kecil.
4. Butir 6 RUMUS-DICURIGAI: angka di bagian "Revisi 10" tetap, kecuali Maret. Beda kas Maret kini nol dan pindah ke rekening koran (`UTANG_BANK` -0,313 juta), karena revolver aktif lagi.

**Cabang:** "revolver ditarik" kini teruji lagi (Maret), jadi butir 4 keraguan revisi 10 gugur. Tidak teruji: porsi kredit yang berubah antarbulan (rumus memakai porsi bulan berikut), dan uang muka di kanal selain luar ruang.
