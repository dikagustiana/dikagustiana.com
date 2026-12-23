# CATATAN PAKET OPS-30 (engine E1) — workbook tiga bulan, data REKAAN

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya hanya dua: workbook Excel lawan mesin hitung (sel demi sel) dan uji ubah asumsi. Status: usulan.

## Cerita bisnis rekaan
Jaringan toko ritel dengan tiga format (minimarket, swalayan, gerai segar) yang dipasok satu pusat distribusi sendiri. Empat kelompok barang (kering, segar, berpendingin, dagang lain) dibeli per kg dari dua pemasok; barang segar dan berpendingin dipotong dan dikemas ulang (trimming). Permintaan dihitung dari jumlah toko x struk per hari x hari buka x unit per struk. Minimarket bertambah dari 6 menjadi 7 toko pada Februari (perlengkapan toko baru dan sewa toko baru); Maret struk per hari turun. Pendapatan sekitar Rp5,70 M (Jan), 5,56 M (Feb), 5,07 M (Mar); gross margin sekitar 29%, laba bersih positif tiap bulan (368, 280, 183 juta). Kas akhir 3,2 / 3,7 / 2,9 M (ritel bermodal kerja negatif: hari utang pemasok 21, piutang 1-2 hari), rekening koran tidak terpakai. THR dibayar Maret. Tanpa nama perusahaan, orang, merek, atau kota.

Masukan: `masukan/` dibuat `skenario_ops30/tulis_masukan.py`. Lapis umum disalin dari masukan OPS-31 lalu disesuaikan: kanal, HC, DSO, DPO, porsi kena PPN (barang segar dan bahan pokok sebagian tidak kena PPN), kas minimum, sewa `ruang pamer` menjadi `toko baru`, aset `perlengkapan toko baru` bertujuan JUAL, utang SDM kelompok JUAL, utang lain, dan akrual. Saldo laba pembuka adalah penyeimbang; `tb_awal` berjumlah nol dan selaras `saldo_awal` (diperiksa skrip).

## Input lapis khusus
- Dihidupkan: semua 36 baris ASUMSI L3.OPS30 (toko dan struk, unit per struk, fill rate DC, rak kosong, planogram, harga daftar, diskon anggota, promo rak, harga per kg, berat, trimming, selisih terima, waktu tunggu, siklus, hari pengaman dan tambahan, opname, kedaluwarsa, rute dan trip, rabat target, insentif, luas jual, ruang rak, karyawan toko, listrik toko dan DC, selisih kas, porsi tunai).
- `PORSI_TUNAI` hanya dipakai `CEK_SETORAN` (merujuk AKTUAL), jadi di bulan BP tidak memengaruhi angka mana pun.
- Tidak dihidupkan: tiga baris AKTUAL (`STOK_OPNAME`, `TUTUP_KASIR`, `SETORAN_BANK`); mesin mengosongkan AKTUAL di bulan BP. Akibatnya `CEK_ARUS_STOK`, `CEK_POS_BUKU`, `CEK_SETORAN` bukan nol tetapi berstatus "TIDAK dinilai" di `keluaran/cek.csv`; ketiganya tidak ditampilkan di workbook.
- Engine yang diisi langsung (tidak punya pengisi L3 di paket ini): retur dan layak jual, komisi saluran (dipakai sebagai biaya kartu dan dompet digital), ukuran drop, porsi armada sendiri, kapasitas muat, tarif angkut, perawatan per km, harga BBM, kapasitas pusat distribusi, ongkos masuk, usang dan potongan NRV, porsi pemasok, klaim rusak, klaim ditolak, hari tagih klaim, PP, uang muka pemasok, pembiayaan persediaan, pool gudang selain listrik dasar.
- Kapasitas menganggur: utilisasi penentu 0,91 / 0,99 / 0,81 dengan kapasitas normal 0,85, sehingga faktor serap 1 / 1 / 0,948 dan kapasitas menganggur Maret Rp12,6 juta. Tarif pool mengikuti jam alat diisi untuk listrik, air, dan pemeliharaan alat.

## Hasil mesin (`keluaran/`)
- Cek neraca 0 tiap bulan (sisa pembulatan Decimal di bawah 1e-17).
- Galat: tidak ada, termasuk di pos memo. `galat.csv` hanya satu peringatan: `STOK_TARGET` memakai BERIKUT di bulan terakhir (K-03).
- Semua CEK yang dinilai (engine dan lapis umum) bernilai nol. CEK yang tidak dinilai: tiga CEK AKTUAL di atas, plus `CEK_PERS_GL` dan `CEK_PENY` (merujuk AKTUAL).

## Bukti workbook (`model/`)
- `uji_ops30.sh`: LibreOffice 0 galat (3346 rumus); Excel lawan mesin 3312 dari 3312 sel cocok; cek neraca 0 dan jumlah cek 0 tiap bulan.
- `uji_ubah_ops30.py`: 7 kasus, semua cocok penuh 3312/3312; 5 kasus menyentuh input lapis khusus.
- `susunan_e1.py` dipakai apa adanya. Susut trimming (`SUSUT_PROSES_PCT`) cukup tampil lewat baris L3 `TRIMMING_PCT`; biaya proses dikapitalisasi tidak dihidupkan.
- Regresi `uji_ops31.sh` tetap cocok penuh (2307/2307 lawan mesin, 111/111 lawan kunci).

## Celah registry yang ditemui (tidak diubah)
1. `L3.OPS30.PENJUALAN_HILANG = JUMLAH_c(JUMLAH_p(L2.E1.PDPT_HILANG[p]))`: `PDPT_HILANG` sudah dijumlah per kanal di engine, jadi `JUMLAH_c` menggandakannya sebanyak jumlah kanal. Bukti: Jan 1.571.412.312 = 3 x 523.804.104 (jumlah empat `PDPT_HILANG`). Pos memo; workbook mengikuti mesin.
2. `BIAYA_TOKO` membagi seluruh `L1.9.BIAYA_SDM[k=JUAL]` ke toko, padahal kelompok JUAL juga memuat `HC_DASAR` (5 tenaga penjualan kantor pusat). Biaya toko dan kontribusi per toko jadi terlalu berat sekitar 5/81.
3. `RUANG_JUAL_TOTAL` (luas area jual toko) mengisi `KAP_RUANG`, sedangkan `RUANG_PAKAI` = stok pusat distribusi x ruang rak per unit. Satuan dan tempatnya berbeda (rak toko lawan stok DC); utilisasi ruang di sini 0,17-0,21 dan tidak pernah jadi penentu.
4. `LISTRIK_TOKO_TOTAL` mengisi `POOL_LISTRIK_DASAR`: listrik toko masuk biaya gudang dan toko (beban pokok), diindeks inflasi, dan ikut kapasitas menganggur pusat distribusi. Sesuai catatan registry, tetapi pemilik paket perlu tahu listrik toko tidak tampil di beban penjualan.
5. `CEK_SETORAN` memakai `PDPT_NETO` (tanpa PPN) x porsi tunai, padahal setoran tunai memuat PPN keluaran. Di bulan AKTUAL cek ini akan bukan nol sebesar PPN tunai.
6. `L3.OPS30.JAM_AWAK_UNIT` berdimensi `-` dan mengisi `JAM_ORANG_UNIT[p, s=muat dan kirim]` dengan angka sama untuk semua produk (temuan sama dengan OPS-27). Di skenario ini `BASIS_UPAH` muat dan kirim diisi JAM, sesuai catatan registry.
7. Tiga baris CEK lapis khusus hanya bermakna di bulan AKTUAL; di skenario BP tidak bisa diuji.

## Yang belum selesai
- Kunci hitung tangan OPS-30 (pola `backtest/OPS-31`): belum ada.
- `KEBIJAKAN.md` paket ini masih kerangka (bagian B–E belum ditulis; sengaja tidak dikerjakan di tugas ini).
- Lembar Ringkasan, Sensitivitas, dan Register Node untuk OPS-30 belum ada.
- Workbook menampilkan hanya input yang terisi; input kosong di skenario (mis. retur barang kering di swalayan, trimming barang kering) tidak punya baris di Excel, sehingga tidak bisa diubah dari workbook.
