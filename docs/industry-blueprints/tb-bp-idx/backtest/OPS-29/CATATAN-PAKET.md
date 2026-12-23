# CATATAN PAKET OPS-29 (engine E1) — workbook tiga bulan, data REKAAN

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya hanya dua: workbook Excel lawan mesin hitung (sel demi sel) dan uji ubah asumsi. Status: usulan.

## Cerita bisnis rekaan
Distributor farmasi dan alat kesehatan yang membeli dari dua prinsipal (obat, alat kesehatan) dan menjual empat kelompok barang (obat keras, obat bebas, alat kesehatan, produk rantai dingin) ke tiga kanal (apotek, rumah sakit dan klinik, toko obat dan e-katalog). Gudang dengan lima aktivitas (terima, simpan, ambil dan kemas, muat dan kirim, retur) dan ruang pendingin; armada sendiri ditambah jasa angkut per unit. Pendapatan sekitar Rp1,82 M (Jan), 1,76 M (Feb), 1,44 M (Mar); laba kotor dan laba bersih positif tiap bulan (laba bersih ±93, 77, 11 juta; Maret tipis karena volume turun, THR, dan kapasitas menganggur). Kas dijaga di saldo minimum 300 juta; rekening koran paling tinggi ±536 juta di bawah plafon 1,5 M. Tanpa nama perusahaan, orang, merek, atau kota.

Masukan: `masukan/` dibuat `skenario_ops29/tulis_masukan.py`. Lapis umum disalin dari masukan OPS-31 dengan penyesuaian: kanal, DSO (30/60/40 hari), DPO bahan 45 hari, plafon rekening koran 1,5 M, listing di apotek, aset baru menjadi ruang pendingin tambahan, sewa menjadi gudang transit bertujuan PABRIK. Saldo laba pembuka adalah penyeimbang (310,31 juta); `tb_awal` berjumlah nol dan selaras `saldo_awal` (diperiksa skrip).

## Input lapis khusus
- Dihidupkan: semua 35 baris ASUMSI L3.OPS29 (unit dipesan, harga daftar, diskon pelanggan, porsi tertahan kredit, pemenuhan stok, harga faktur, diskon on-faktur, angkut masuk, drop per rute, porsi armada sendiri, km, BBM, jam trip, tol, tiga alasan retur, layak jual, klaim rusak, pencapaian target dan tarif rabat, insentif, hari tagih, waktu tunggu, siklus pesan, hari pengaman dasar dan tambahan, rusak dan kurang terima, porsi umur lama, selisih opname, hapus kedaluwarsa, potongan NRV, listrik ruang pendingin, pemeliharaan alat pendingin). Tidak semua sel berdimensi terisi (mis. diskon on-faktur dan kedaluwarsa alat kesehatan kosong = 0).
- Tidak dihidupkan: tiga baris AKTUAL (`STOK_OPNAME`, `UNIT_FAKTUR`, `RABAT_DITERIMA`). Semua bulan BP, sehingga `CEK_ARUS_STOK`, `CEK_KIRIM_FAKTUR`, `CEK_RABAT` bukan nol tetapi berstatus "TIDAK dinilai" di `keluaran/cek.csv`; tidak ditampilkan di workbook.
- Engine yang diisi langsung (tidak punya pengisi L3 di paket ini): `UKURAN_DROP`, `KAP_MUAT`, `TARIF_ANGKUT`, `TOLAK_PCT`, `PROMO_PCT`, `KOMISI_SALURAN_PCT`, `PERAWATAN_KM`, `HARGA_BBM`, kapasitas gudang, `PORSI_PRINSIPAL`, `PP_UNIT`, `UM_PRINSIPAL`, `PORSI_DIBIAYAI`, `BUNGA_STOK_PCT`, pool gudang selain listrik dan pemeliharaan alat. `JAM_ORANG_UNIT` diisi langsung hanya untuk aktivitas selain muat dan kirim.
- Kapasitas menganggur: faktor serap 1,00 (Jan), 1,00 (Feb), 0,79 (Mar; kapasitas menganggur ±24,6 juta). Tarif pool mengikuti jam alat diisi untuk listrik, air, dan pemeliharaan alat.

## Hasil mesin (`keluaran/`)
- Cek neraca 0 tiap bulan.
- Galat: tidak ada, termasuk di pos memo. `galat.csv` hanya satu peringatan: `STOK_TARGET` memakai BERIKUT di bulan terakhir (K-03).
- Semua CEK yang dinilai bernilai nol. Yang tidak dinilai (merujuk AKTUAL): tiga CEK lapis khusus di atas, plus `CEK_PERS_GL`, `CEK_PENY`, `CEK_ALOKASI`, dan sejenisnya dari lapis umum/engine.

## Bukti workbook (`model/`)
- `uji_ops29.sh`: LibreOffice 0 galat (3373 rumus sesudah paket registry baru; 3372 sebelumnya); Excel lawan mesin 3312 dari 3312 sel cocok; cek neraca 0 dan jumlah cek 0 tiap bulan.
- `uji_ubah_ops29.py`: 8 kasus, semua cocok penuh; 6 kasus seluruhnya input lapis khusus, 1 kasus engine, 1 kasus skenario lapis umum.
- `susunan_e1.py` dan berkas bersama lain dipakai apa adanya; paket ini tidak menghidupkan blok engine yang belum disusun.
- Regresi `uji_ops31.sh` tetap cocok penuh (mesin 2307/2307, kunci 111/111).

## Celah registry yang ditemui (tidak diubah)
1. `L3.OPS29.JAM_AWAK_UNIT` berdimensi `-` dan mengisi `JAM_ORANG_UNIT[p, s=muat dan kirim]` dengan angka sama untuk semua produk (sama dengan temuan OPS-27); catatan upah awak hanya benar bila `BASIS_UPAH` muat dan kirim = JAM, yang tidak ditetapkan registry. Di skenario diisi JAM.
2. `L2.E1.KAP_MUAT` tidak punya pengisi L3, padahal `L2.E1.TRIP` membaginya (kosong = pembagi nol) dan `L3.OPS29.UTIL_MUATAN` merujuknya. `UKURAN_DROP`, `TARIF_ANGKUT`, `TOLAK_PCT` juga tanpa pengisi L3 (OPS-27 punya). Diisi langsung di engine.
3. `L3.OPS29.LISTRIK_RANTAI_DINGIN` dan `PEMELIHARAAN_PENDINGIN` mengisi SELURUH `POOL_LISTRIK_DASAR` dan `POOL_PEML_ALAT_DASAR` (listrik gudang dan toko; alat angkut dan rak). Labelnya hanya ruang pendingin, jadi listrik dan pemeliharaan non-pendingin tidak punya tempat. Di skenario angkanya dimaksudkan sebagai seluruh pool.
4. `L3.OPS29.HPP_PER_UNIT` berlabel "landed cost dikurangi pendapatan prinsipal ditambah susut", tetapi rumusnya `HPP_BARANG / VOL_JUAL_P` (HPP bersih retur dibagi volume kotor; tanpa susut dan insentif).
5. Baris kembar: `DROP_SIZE` = `PESANAN_PER_FAKTUR` (keduanya `UKURAN_DROP[c]`); `UNIT_DIAMBIL` ("per batch") = `VOL_TEREALISASI` (keduanya `UNIT_KANAL[c]`).
6. Tiga baris CEK lapis khusus hanya bermakna di bulan AKTUAL; di skenario BP tidak bisa diuji.

## Pengganjal dicabut (Des 2026)
Sumber daftar: `kerja/PENJAGA-PEMBAGI.md` bagian 4 (OPS-29 hanya butir 25) dan `kerja/RUTE-PRODUK.md` bagian 5 (tidak ada butir OPS-29; rute E1 tidak dibuat, jadi tidak ada penanda `TIDAK_LEWAT` untuk diisi).

- Dicabut: tidak ada.
- Dibiarkan karena daftar menyatakan BELUM: tidak ada.
- Dicoba dicabut lalu DIKEMBALIKAN: butir 25, `L2.E1.KAP_MUAT[c]` (600/900/700 unit per trip) di `skenario_ops29/tulis_masukan.py`.
  - Uji di salinan (`/tmp/cabut29`, skrip disalin, masukan back test tidak disentuh): mesin jalan, cek neraca 0 tiap bulan, tanpa galat; laba bersih dan jumlah aset tidak berubah satu rupiah pun (`L2.E1.TRIP` = MAKS(trip menurut titik antar, trip menurut muatan), dan trip menurut titik antar selalu lebih besar karena muatan rata-rata 300/300/320 unit di bawah kapasitas).
  - Tetapi `L2.E1.CEK_MUATAN` (CEK yang dinilai) menjadi -300, -300, -320 di tiga kanal tiap bulan (9 sel), karena `MIN(NOL, KAP_MUAT - MUATAN_TRIP)` dengan kapasitas kosong = 0. `L3.OPS29.UTIL_MUATAN` (memo) menjadi 0%. Uji ubah "kapasitas muat apotek 400" juga kehilangan sel yang diubahnya.
  - Kesimpulan: `KAP_MUAT` di paket ini bukan pengganjal, melainkan asumsi nyata kapasitas kendaraan yang satu-satunya mengisi cek muatan. Penjaga pembagi di `TRIP` benar membuatnya tidak wajib untuk menghindari galat, tetapi mencabutnya membuat cek gagal. Celah yang belum tertutup tetap celah registry no. 2 di atas: `KAP_MUAT` (juga `UKURAN_DROP`, `TARIF_ANGKUT`, `TOLAK_PCT`) tidak punya pengisi L3, jadi diisi langsung di engine. Usul untuk registry (tidak diubah di sini): baris L3 kapasitas muat per kanal, atau `CEK_MUATAN` dijaga `JIKA(KAP_MUAT, .., NOL)` supaya kapasitas kosong berarti "tidak dibatasi". Status daftar PENJAGA-PEMBAGI butir 25 perlu diubah menjadi "bukan pengganjal" (berkas bersama, tidak diubah).
- Pengaruh ke angka (masukan akhir = masukan lama, 445 isian; `keluaran/hasil.csv` identik dengan garis dasar `/tmp/o29_lama`):

| Bulan | Laba bersih sebelum | sesudah | Jumlah aset sebelum | sesudah |
|---|---|---|---|---|
| 2027-01 | 93.205.579 | sama | 4.736.496.400 | sama |
| 2027-02 | 77.171.175 | sama | 5.451.068.860 | sama |
| 2027-03 | 10.985.940 | sama | 4.334.558.526 | sama |

  (Pada percobaan cabut, kedua angka juga sama; yang berubah hanya `CEK_MUATAN`, `UTIL_MUATAN`, dan `KAP_MUAT` sendiri.)
- Bukti ulang: `bash model/uji_ops29.sh` 0 galat rumus (3373), Excel lawan mesin 3312/3312, cek neraca dan jumlah cek 0 tiap bulan; `python3 model/uji_ubah_ops29.py` 8 dari 8 cocok penuh. `susunan_ops29.py` dan `uji_ubah_ops29.py` tidak diubah.
- Catatan workbook: lembar Cek tidak menampilkan `CEK_MUATAN` (bagian BATAS OPERASI hanya jam alat, jam orang, unit, ruang, kas). Belum ditambahkan; di luar tugas ini.

## Yang belum selesai
- Kunci hitung tangan OPS-29: belum ada.
- `KEBIJAKAN.md` paket ini masih kerangka (bagian B–E belum ditulis; sengaja tidak dikerjakan di tugas ini).
- Lembar Ringkasan, Sensitivitas, dan Register Node untuk OPS-29 belum ada.
- Workbook hanya menampilkan input yang terisi; sel kosong di skenario (mis. diskon on-faktur alat kesehatan, retur alasan 3 di sebagian besar kombinasi) tidak punya baris di Excel, jadi tidak bisa diubah dari workbook.
