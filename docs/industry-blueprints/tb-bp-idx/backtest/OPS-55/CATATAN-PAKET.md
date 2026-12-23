# CATATAN PAKET OPS-55 (engine E5) — workbook tiga bulan, data REKAAN

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya hanya dua: workbook Excel lawan mesin hitung (sel demi sel) dan uji ubah asumsi. Status: usulan.

## Cerita bisnis rekaan
Taman rekreasi air dan wahana dengan kuota aman 1.200 pengunjung per hari dan 3 slot venue acara per hari. Kanal: loket (tunai), online (tiket dibeli di muka, sebagian hangus), agen (rombongan, komisi 10%, termin 30 hari). Belanja pengunjung: makanan dan minuman, merchandise, wahana berbayar. Bahan: bahan makanan minuman, stok merchandise, bahan kimia kolam; energi listrik dan air. Pajak hiburan 10% atas tiket dan sewa venue, disetor bulan berikutnya; jasa hiburan bukan objek PPN.
Pendapatan sekitar Rp6,67 M (Jan), 2,64 M (Feb), 4,77 M (Mar); laba bersih 2,56 M, 0,04 M, 1,31 M. Kas akhir 5,26 M, 4,08 M, 1,85 M (dividen 3 M di Maret); rekening koran lunas di Januari. Tanpa nama perusahaan, orang, merek, atau kota.

Masukan: `masukan/` dibuat `skenario_ops55/tulis_masukan.py`. Lapis umum disalin dari masukan OPS-40 (baris tanpa kanal); nama aset dan sewa diganti; SDM, beban umum, register aset, pinjaman, pajak, dan dividen ditulis ulang sesuai skala. Saldo laba pembuka adalah penyeimbang; `tb_awal` berjumlah nol dan selaras `saldo_awal` (diperiksa skrip).

## Input lapis khusus
- Dihidupkan: semua 38 baris ASUMSI L3.OPS55 (kuota harian, slot, hari tutup, putaran, empat parameter wahana, pengunjung dan slot diminta, harga tiket, premi musim, diskon paket, tarif venue, porsi dan masa di muka, porsi tiket hangus, jam henti dan porsi kompensasi, tiga intensitas belanja dan tiga harga belanja, resep F&B dan merchandise, harga F&B, merchandise, kimia, kimia per pengunjung, harian lepas, jam staf per pengunjung dan per slot, listrik, air, perawatan wahana, asuransi tetap).
- Sel sengaja kosong: venue × loket (venue tidak dijual di loket); porsi di muka, masa, dan hangus untuk loket; diskon loket; premi musim Februari.
- Tidak dihidupkan: 2 baris AKTUAL (pemindaian gerbang, opname stok outlet). Semua bulan BP, sehingga `CEK_GERBANG` dan `CEK_STOK` "TIDAK dinilai" dan tidak ditampilkan.
- Engine diisi langsung (tanpa pengisi L3): basis upah, luas, jam alat per unit, jam orang per hari, energi langsung per unit dan harganya, DIO bahan, pungutan (pajak hiburan), hari belum bernota agen, beban jual agen, porsi bersama, pool pemeliharaan bangunan, kebersihan, mutu, porsi variabel pool, tarif pool mengikuti kegiatan (listrik dan perawatan per jam alat, air per pengunjung atau slot), okupansi normal 65%.
- Kapasitas: Januari kuota penuh, 2.800 pengunjung ditolak (peringatan batas operasi). Februari tutup 3 hari, okupansi 52%, faktor serap 0,795, kapasitas menganggur Rp192,1 jt. Maret okupansi 71%.

## Hasil mesin (`keluaran/`)
- Cek neraca 0 tiap bulan (sisa Decimal 1e-17). Tidak ada galat, termasuk di pos memo. Satu peringatan: `STOK_TARGET` memakai BERIKUT di bulan terakhir (K-03).
- `tb_rekon.csv`: beda hanya `UTANG_PPH` sebesar PPh 25 kumulatif (pola sama dengan OPS-40/43/48).
- Semua CEK engine, lapis umum, dan `L3.OPS55.CEK_KAP_WAHANA` yang dinilai bernilai nol. Di workbook `CEK_KAP_WAHANA` ditaruh di BATAS OPERASI (peringatan input, bukan cek hitungan).

## Bukti workbook (`model/`)
- `uji_ops55.sh`: LibreOffice 0 galat (2381 rumus); Excel lawan mesin 1956 dari 1956 sel cocok; cek neraca 0 dan jumlah cek hitungan 0 tiap bulan (peringatan batas operasi Jan = 2.800 ditolak).
- `uji_ubah_ops55.py`: 7 kasus, semua cocok penuh (1956/1956 tiap kasus); 6 kasus seluruhnya input lapis khusus, kasus ke-7 engine dan skenario.
- `susunan_e5.py` dipakai apa adanya (blok di muka, deposit, pungutan sudah ada); `perluas` diimpor dari `susunan_ops40.py`. Tidak ada berkas bersama yang diubah.
- Regresi `uji_ops40.sh` di akhir: 2187/2187 lawan mesin, 114/114 lawan kunci.

## Celah registry yang ditemui (tidak diubah)
Yang sudah dikenal (cukup dirujuk): komisi kanal atas seluruh pendapatan kanal termasuk belanja dan venue (pola OPS-48 no. 6); pungutan hanya atas pendapatan kapasitas, jadi pajak restoran atas F&B tidak terjangkau (pola OPS-48 no. 1); `OKUPANSI_TOTAL` dan basis pool air menjumlah pengunjung dan slot.
Baru:
1. Tiket hangus dihitung dua kali. `TIKET_HANGUS` (→ `DEPOSIT_POTONG`) dan `TIKET_HANGUS_TERIMA` (→ `DEPOSIT_TERIMA`) dihitung dari `PDPT_KOTOR` yang sudah memuat tiket itu (di `TERJUAL`, ditagih dan dibayar). Hasilnya pendapatan lain dan penerimaan kas tambahan (Jan Rp66,1 jt). `SALDO_DEPOSIT` tidak pernah bergerak.
2. `MASA_TIKET_MUKA` berlabel "bulan dari pembelian sampai kunjungan", tetapi engine mengakui uang muka dengan `GARIS_LURUS` mulai bulan diterima. Tiket mestinya diakui saat dikunjungi (tertunda), bukan dibagi rata.
3. `MUKA_TERIMA` berdasar `PDPT_KOTOR` sebelum diskon dan klaim, dan memakai satu porsi untuk tiket dan venue. Dengan porsi tinggi dan diskon besar, uang muka diakui bisa melebihi tagihan tiket neto; `CEK_MUKA` tidak menangkapnya karena pembandingnya memuat pendapatan belanja.
4. Satu wahana mewakili seluruh taman: `KAP_WAHANA_JAM`, `SIKLUS_JAM`, `PENUMPANG_SIKLUS`, `JAM_OPERASI_WAHANA`, `JAM_HENTI_WAHANA` tanpa dimensi. `CEK_KAP_WAHANA` membandingkan kuota harian dengan kemampuan satu wahana, dan `RASIO_HENTI` satu wahana dipakai sebagai klaim atas seluruh pendapatan tiket.
5. `JAM_ALAT_UNIT` dan `ENERGI_UNIT` tidak punya pengisi L3, padahal L3 mendeklarasikan energi listrik dan air dan jam operasi wahana. `LISTRIK_TETAP` dan `AIR_TETAP` mengisi pool dasar, sehingga listrik dan air ada di dua jalur (energi langsung dan pool) tanpa batas yang dinyatakan.
6. Pajak hiburan (PBJT jasa hiburan) tidak punya baris L3; diisi langsung di `L2.E5.PUNGUT_PCT`. PPN merchandise tidak bisa dipisah karena `PORSI_KENA_PPN` hanya per kanal.
7. Pos F tidak menjumlah ke laporan: `F_HPP_FNB + F_BIAYA_TETAP` (Jan 2.031,9 jt) lebih kecil dari beban pokok laporan (2.666,1 jt). `F_BIAYA_TETAP` tidak memuat upah harian, SDM tidak langsung, staf operasi, kebersihan, mutu, asuransi, energi langsung, dan kimia; `UTILITAS_PEML` memakai pool penuh, bukan bagian yang diserap.
8. Unit economics mencampur venue ke per pengunjung: `MARGIN_PENGUNJUNG` dan `NOI_HARI` memakai `PDPT_NETO_KANAL` (termasuk venue). `NOI_HARI` = pendapatan per hari − biaya tetap per hari, tanpa biaya variabel, jadi bukan NOI.

## Yang belum selesai
- Kunci hitung tangan OPS-55: belum ada.
- `KEBIJAKAN.md` paket ini masih kerangka (bagian B–E belum ditulis; sengaja tidak dikerjakan di tugas ini).
- Lembar Ringkasan, Sensitivitas, dan Register Node untuk OPS-55 belum ada.
- Workbook menampilkan hanya input yang terisi; sel kosong di skenario (mis. venue × loket) tidak punya baris di Excel.
