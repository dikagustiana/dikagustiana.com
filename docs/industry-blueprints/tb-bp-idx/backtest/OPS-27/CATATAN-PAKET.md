# CATATAN PAKET OPS-27 (engine E1) — workbook tiga bulan, data REKAAN

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya hanya dua: workbook Excel lawan mesin hitung (sel demi sel) dan uji ubah asumsi. Status: usulan.

## Cerita bisnis rekaan
Distributor barang dagang (satuan pak) yang membeli dari dua prinsipal (utama, pendukung) dan menjual empat kelompok barang (cepat laku, menengah, lambat, proyek) ke tiga kanal (toko dan pengecer, proyek dan kontraktor, grosir). Gudang dengan lima aktivitas (terima, simpan, ambil dan kemas, muat dan kirim, retur), armada sendiri ditambah jasa angkut per kg. Pendapatan sekitar Rp1,9 M (Jan), 1,8 M (Feb), 1,6 M (Mar); laba kotor positif tiap bulan, laba bersih positif tiap bulan (Maret tipis karena volume turun, THR, dan kapasitas menganggur). Kas dijaga di saldo minimum dengan rekening koran di bawah plafon. Tanpa nama perusahaan, orang, merek, atau kota.

Masukan: `masukan/` dibuat `skenario_ops27/tulis_masukan.py`. Lapis umum disalin dari masukan OPS-31 (kanal, aset baru, dan sewa disesuaikan; sewa menjadi gudang transit bertujuan PABRIK sehingga penyusutan aset hak guna masuk pool gudang). Saldo laba pembuka adalah penyeimbang; `tb_awal` berjumlah nol dan selaras `saldo_awal` (diperiksa skrip).

## Input lapis khusus
- Dihidupkan: semua 33 baris ASUMSI L3.OPS27 (harga daftar, diskon, pesanan per bulan, porsi tertahan kredit, pemenuhan stok, berat unit, kapasitas kg armada, drop per rute, porsi armada sendiri, km, BBM, jam trip, tol, tarif angkut per kg, tiga alasan retur, layak jual, klaim rusak, pencapaian target dan tarif rabat, insentif, klaim ditolak, hari tagih, waktu tunggu, siklus pesan, hari pengaman dasar dan tambahan, rusak dan kurang terima, porsi umur lama, selisih opname, potongan NRV).
- Tidak dihidupkan: tiga baris AKTUAL (`STOK_OPNAME`, `UNIT_FAKTUR`, `RABAT_DITERIMA`). Semua bulan BP, dan mesin mengosongkan AKTUAL di bulan BP. Akibatnya `CEK_ARUS_STOK`, `CEK_KIRIM_FAKTUR`, `CEK_RABAT` bernilai bukan nol tetapi berstatus "TIDAK dinilai" di `keluaran/cek.csv`; ketiganya tidak ditampilkan di workbook.
- Engine yang diisi langsung (tidak punya pengisi L3 di paket ini): `VOL_PESAN`, `PROMO_PCT`, `KOMISI_SALURAN_PCT`, `PERAWATAN_KM`, `HARGA_BBM`, kapasitas gudang, `HARGA_LOKAL`, `ONGKOS_MASUK`, `HAPUS_PCT`, `PORSI_PRINSIPAL`, `PP_UNIT`, `UM_PRINSIPAL`, `PORSI_DIBIAYAI`, `BUNGA_STOK_PCT`, pool gudang. `JAM_ORANG_UNIT` hanya diisi langsung untuk aktivitas selain muat dan kirim.
- Kapasitas menganggur: faktor serap 0,98 (Jan), 1,00 (Feb), 0,81 (Mar). Tarif pool mengikuti jam alat diisi untuk listrik, air, dan pemeliharaan alat.

## Hasil mesin (`keluaran/`)
- Cek neraca 0 tiap bulan (sisa pembulatan Decimal di bawah 1e-17).
- Galat: tidak ada. `galat.csv` hanya satu peringatan: `STOK_TARGET` memakai BERIKUT di bulan terakhir (K-03).
- Semua CEK yang dinilai (engine dan lapis umum) bernilai nol. CEK yang tidak dinilai: lihat butir AKTUAL di atas, plus `CEK_PERS_GL`, `CEK_PENY` (merujuk AKTUAL).

## Bukti workbook (`model/`)
- `uji_ops27.sh`: LibreOffice 0 galat (3409 rumus); Excel lawan mesin 3336 dari 3336 sel cocok; cek neraca 0 dan jumlah cek 0 tiap bulan.
- `uji_ubah_ops27.py`: 7 kasus, semua cocok penuh; 6 kasus menyentuh input lapis khusus.
- `susunan_e1.py` dipakai apa adanya; paket ini tidak menghidupkan blok engine yang belum disusun (jasa, garansi, valas, biaya proses, varians gudang, penjualan antar-engine).

## Celah registry yang ditemui (tidak diubah)
1. `L3.OPS27.JAM_AWAK_UNIT` berdimensi `-` dan mengisi `JAM_ORANG_UNIT[p, s=muat dan kirim]` untuk semua produk dengan angka yang sama, padahal berat per produk berbeda (`BERAT_UNIT`). Catatan registry menyebut upah awak dibayar lewat tarif jam harian, tetapi itu hanya benar bila atribut `BASIS_UPAH` aktivitas muat dan kirim = JAM; registry tidak menetapkannya. Di skenario ini diisi JAM.
2. `UNIT_PER_PESANAN` membagi dengan `PESANAN_BULAN`; bulan dengan pesanan kosong akan menjadi pembagi nol (sejenis temuan terbuka "pembagi nol tanpa penjaga").
3. Tiga baris CEK lapis khusus hanya bermakna di bulan AKTUAL; di skenario BP tidak bisa diuji.
4. Engine mengizinkan isian langsung untuk input penting distributor (volume dipesan, harga beli, porsi prinsipal) yang tidak punya baris lapis khusus OPS-27. Bukan galat, tetapi pemilik paket mungkin mengharapkan baris L3 untuk itu.

## Yang belum selesai
- Kunci hitung tangan OPS-27 (pola `backtest/OPS-31`): belum ada.
- `KEBIJAKAN.md` paket ini masih kerangka (bagian B–E belum ditulis; sengaja tidak dikerjakan di tugas ini).
- Lembar Ringkasan, Sensitivitas, dan Register Node untuk OPS-27 belum ada.
- Workbook menampilkan hanya input yang terisi; input yang kosong di skenario (mis. retur alasan 3 di kanal toko) tidak punya baris di Excel, sehingga tidak bisa diubah dari workbook.
