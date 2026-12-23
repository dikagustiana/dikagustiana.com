# CATATAN PAKET OPS-28 (engine E1) — workbook tiga bulan, data REKAAN

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya hanya dua: workbook Excel lawan mesin hitung (sel demi sel) dan uji ubah asumsi. Status: usulan.

## Cerita bisnis rekaan
Distributor barang konsumsi (satuan pak) dengan tenaga salesman kanvas: membeli dari dua prinsipal (utama, pendukung), menjual empat kelompok barang (cepat laku, menengah, lambat, promo) ke tiga kanal (toko tradisional, modern trade, grosir dan sub-distributor). Pesanan lahir dari kunjungan salesman (outlet dikunjungi × effective call × unit per kunjungan). Gudang lima aktivitas, armada sendiri ditambah jasa angkut. Pendapatan sekitar Rp1,89 M (Jan), 1,83 M (Feb), 1,44 M (Mar); laba kotor dan laba bersih positif tiap bulan (Maret tipis: kunjungan turun, THR, kapasitas menganggur). Kas dijaga di saldo minimum Rp300 jt; rekening koran tertinggi sekitar Rp405 jt (Feb), di bawah plafon Rp500 jt. Tanpa nama perusahaan, orang, merek, atau kota.

Masukan: `masukan/` dibuat `skenario_ops28/tulis_masukan.py`. Lapis umum disalin dari masukan OPS-31 (kanal, aset baru, dan sewa disesuaikan seperti OPS-27; HC_DASAR JUAL = 2 penyelia, salesman masuk lewat lapis khusus). Saldo laba pembuka adalah penyeimbang; `tb_awal` berjumlah nol dan selaras `saldo_awal` (diperiksa skrip).

## Input lapis khusus
- Dihidupkan: semua 37 baris ASUMSI L3.OPS28 (kunjungan dan outlet belanja per bulan, unit per kunjungan, promo outlet, jumlah salesman → `L1.9.HC_KHUSUS[k=JUAL]`, tidak terkirim → pemenuhan, harga beli prinsipal per bulan, harga daftar, diskon, tiga alasan retur, layak jual, klaim rusak, berat, armada, drop per rute, km, BBM, jam trip, tol, target dan rabat, insentif, klaim ditolak, hari tagih, waktu tunggu, siklus pesan, pengaman dasar dan tambahan, rusak dan kurang terima, hapus kedaluwarsa, umur lama, selisih opname, potongan NRV).
- Tidak dihidupkan: lima baris AKTUAL (`STOK_OPNAME`, `UNIT_FAKTUR`, `RABAT_DITERIMA`, `SETORAN_TUNAI`, `PIUTANG_KARYAWAN_BUKU`). Semua bulan BP; `CEK_ARUS_STOK`, `CEK_KIRIM_FAKTUR`, `CEK_RABAT`, `CEK_SETORAN` bukan nol tetapi berstatus "TIDAK dinilai" di `keluaran/cek.csv` dan tidak ditampilkan di workbook.
- Engine diisi langsung (tidak punya pengisi L3 di paket ini): `UKURAN_DROP`, `TARIF_ANGKUT`, `KOMISI_SALURAN_PCT`, `PERAWATAN_KM`, `HARGA_BBM`, kapasitas gudang, `JAM_MESIN_UNIT`, `JAM_ORANG_UNIT` (kecuali muat dan kirim), `ONGKOS_MASUK`, `PORSI_PRINSIPAL`, `PP_UNIT`, `UM_PRINSIPAL`, `PORSI_DIBIAYAI`, `BUNGA_STOK_PCT`, pool gudang.
- Kapasitas menganggur: faktor serap 0,958 (Jan), 1,00 (Feb), 0,725 (Mar). Tarif pool mengikuti jam alat diisi untuk listrik, air, dan pemeliharaan alat.

## Hasil mesin (`keluaran/`)
- Cek neraca 0 tiap bulan. Galat: tidak ada (juga tidak ada galat memo). `galat.csv` hanya satu peringatan: `STOK_TARGET` memakai BERIKUT di bulan terakhir (K-03).
- 117 sel CEK yang dinilai, semuanya nol. Yang tidak dinilai: empat CEK L3 di atas, `CEK_PERS_GL`, `CEK_ALOKASI`, dan cek lapis umum yang merujuk AKTUAL.
- Draf pertama sempat membuat `CEK_MUATAN` modern trade bukan nol (5 drop × 120 unit > kapasitas muat); skenario diperbaiki menjadi 4 drop per rute, bukan cek dilonggarkan.

## Bukti workbook (`model/`)
- `uji_ops28.sh`: LibreOffice 0 galat (3470 rumus); Excel lawan mesin 3453 dari 3453 sel cocok; cek neraca 0 dan jumlah cek 0 tiap bulan.
- `uji_ubah_ops28.py`: 8 kasus, semua cocok penuh; 6 kasus menyentuh input lapis khusus, 1 kasus isian engine langsung, 1 kasus skenario lapis umum.
- `susunan_e1.py` dipakai apa adanya; tidak ada berkas bersama yang diubah. Regresi `uji_ops31.sh` tetap 2307/2307 lawan mesin dan 111/111 lawan kunci.

## Celah registry yang ditemui (tidak diubah)
1. `UKURAN_DROP` tidak punya pengisi L3, padahal `DROP_SIZE` L3 hanya membacanya. Logisnya ukuran drop = pesanan dari kunjungan ÷ outlet belanja; sekarang angka tetap yang tidak ikut turun saat kunjungan turun.
2. `TARIF_ANGKUT` tidak punya pengisi L3 (OPS-27 punya `TARIF_KG_ANGKUT`); jasa angkut diisi per unit di engine walau berat per kanal dihitung di L3.
3. `BIAYA_SALESMAN` membagi seluruh `L1.9.BIAYA_SDM[k=JUAL]` menurut jumlah salesman, termasuk biaya penyelia dari `HC_DASAR[JUAL]`; biaya salesman per kanal jadi lebih besar dari biaya salesman sebenarnya bila HC_DASAR JUAL > 0.
4. `FAKTUR_TUNAI` = seluruh pendapatan neto kanal, termasuk penjualan kredit (modern trade DSO 45). `CEK_SETORAN` akan bernilai bukan nol di kanal kredit walau setoran benar. Perlu porsi tunai per kanal.
5. Pembagi nol tanpa penjaga: `EFFECTIVE_CALL` (outlet dikunjungi 0), `UNIT_PER_SALESMAN_HARI` dan `BIAYA_SALESMAN` (salesman 0), `TINGKAT_KLAIM` (klaim 0).
6. Sama dengan OPS-27: `JAM_AWAK_UNIT` berdimensi `-` mengisi `JAM_ORANG_UNIT[p, s=muat dan kirim]` sama rata untuk semua produk; berlaku sebagai upah hanya bila `BASIS_UPAH` muat dan kirim = JAM (di skenario diisi JAM; registry tidak menetapkannya).
7. Empat CEK L3 hanya bermakna di bulan AKTUAL; di skenario BP tidak bisa diuji.

## Yang belum selesai
- Kunci hitung tangan OPS-28: belum ada.
- `KEBIJAKAN.md` paket ini masih kerangka (bagian B–E belum ditulis; sengaja tidak dikerjakan di tugas ini).
- Lembar Ringkasan, Sensitivitas, dan Register Node untuk OPS-28 belum ada.
- Workbook menampilkan hanya input yang terisi; sel kosong (mis. promo outlet barang lambat) tidak punya baris di Excel.
