# CATATAN PAKET OPS-37 (engine E6): workbook tiga bulan, data REKAAN

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya hanya dua: workbook Excel lawan mesin hitung (sel demi sel) dan uji ubah asumsi. Status: usulan.

## Cerita bisnis rekaan
Usaha angkutan barang truk dengan empat kelas armada: 100 unit awal, terdiri dari truk engkel (30), tronton (40), trailer kontainer (20), dan truk tangki (10). Tiga jenis order: kontrak dedicated (tarif per trip), order spot (tarif per ton), dan muatan balik (tarif per ton, lebih murah). Sebagian order spot dilayani truk vendor. Empat tronton dibeli Januari (dibiayai kredit investasi), dua tangki dibeli Maret, dan dua engkel kelolaan dilepas Februari. Pendapatan sekitar Rp8,3 M (Jan), 6,4 M (Feb), 9,0 M (Mar). Laba kotor dan laba bersih positif tiap bulan. Februari sepi: utilisasi 0,71 di bawah kapasitas normal 0,82, faktor serap 0,87, beban kapasitas menganggur Rp119 jt. Kas dijaga di saldo minimum Rp1,5 M. Rekening koran terpakai Rp1,66 M di Maret karena dividen. Tanpa nama perusahaan, orang, merek, atau kota.

Masukan ada di `masukan/` dan dibuat oleh `skenario_ops37/tulis_masukan.py`. Lapis umum disalin dari masukan OPS-41. Kanal, register aset (armada lama per kelas truk), SDM, piutang, pinjaman, dan pajak ditulis ulang. Saldo laba pembuka adalah penyeimbang. `tb_awal` berjumlah nol dan selaras dengan `saldo_awal`; skrip memeriksanya. Skrip juga memeriksa bahwa tidak ada sel engine yang diisi langsung padahal punya pengisi lapis 3.

## Input lapis khusus
- **Dihidupkan:** semua 35 baris ASUMSI L3.OPS37, termasuk `KELOMPOK_INPUT` lewat atribut anggota. Rinciannya: pembelian dan pelepasan truk, sopir per truk, trip per hari, hari libur jalan, hari servis, trip, tonase, kapasitas muat, km, tarif ton dan tarif kontrak, surcharge, porsi dan tarif vendor, uang jalan, hari kasbon, premi, solar per km, harga solar, jam jalan dan jam henti, biaya darurat, porsi dan hari klaim asuransi, susut dan rasio klaim, porsi balik bermuatan, porsi jarak balik, biaya dan interval servis, ban per truk, umur ban, dan harga ban.
- **Tidak dihidupkan:** empat baris AKTUAL (`KASBON_BUKU`, `LITER_VOUCHER`, `KM_GPS`, `TRIP_FAKTUR`), karena semua bulan berstatus BP. Akibatnya `CEK_KASBON`, `CEK_BBM_KM`, dan `CEK_TRIP_FAKTUR` berstatus "TIDAK dinilai" dan tidak ditampilkan di workbook.
- **Engine yang diisi langsung** (tidak punya pengisi L3): `HARGA_UNIT`, `UMUR_UNIT`, `UNIT_SISA_UMUR`, `UNIT_LEPAS_KELOLA`, `HASIL_LEPAS_UNIT`, `SERVIS_BULAN_UNIT` (tangki), `JAM_LEWAT` dan tarifnya, `DISKON_PCT`, `RUTE_LAYANAN` (trailer), `TARIF_TANGANI`, `BEBAN_JUAL_LAIN`, `STANDAR` dan `HARGA_LOKAL` pelumas, `SELISIH_PAKAI`, `PORSI_ENERGI`, `DIO_INPUT`, `PREMI_UNIT_TAHUN`, `HC_HARIAN`, pool dasar, `POOL_VAR_PCT`, dan `KAP_NORMAL`.
- **Tarif pool mengikuti kegiatan:** bengkel Rp6.000 dan utilitas Rp2.500–3.000 per unit-hari siap.
- **Tidak dipakai:** blok docking (tidak relevan untuk truk; saldo nol), harga input valuta asing, dan porsi internal.

## Hasil mesin (`keluaran/`)
- Cek neraca 0 tiap bulan (sisa pembulatan Decimal di bawah 1e-16).
- Galat hanya di pos memo, tidak ada di baris laporan:
  - `CEK_BBM_KM` (4 kelas × 3 bulan): `KM_GPS` AKTUAL kosong di bulan BP. Ini pembagi tanpa penjaga di pos memo, celah yang sudah dikenal.
  - `KECEPATAN[truk tangki, muatan balik]` (3 bulan): sel tanpa trip, jam jalan nol. Celah yang sama.
- Peringatan: `STOK_TARGET` memakai BERIKUT di bulan terakhir.
- Semua CEK yang dinilai bernilai nol. CEK yang tidak dinilai merujuk AKTUAL (lihat di atas, ditambah `CEK_ARMADA`, `CEK_PAKAI_GL`, `CEK_ASET_UNIT`, `CEK_HARI_UNIT`, dan CEK lapis umum yang biasa).

## Bukti workbook (`model/`)
- `uji_ops37.sh`:
  - LibreOffice 0 galat (3321 rumus);
  - Excel lawan mesin 3294 dari 3294 sel cocok;
  - cek neraca 0 dan jumlah cek 0 tiap bulan.
- `uji_ubah_ops37.py`: 7 kasus, semua cocok penuh (3294 dari 3294). Keenam kasus pertama menyentuh input lapis khusus.
- Regresi `uji_ops41.sh` tetap cocok penuh: 2853 dari 2853 lawan mesin, 111 dari 111 lawan kunci.
- `susunan_e6.py` dipakai apa adanya. Tidak ada berkas bersama yang diubah. `susunan_ops37.py` memakai `KOSONG_SEL` untuk tarif trip kontrak, supaya pilihan "kontrak atau per ton" diuji per sel di Excel.

## Celah registry yang ditemui (tidak diubah)
1. **(baru) Jam awak bisa terbayar dua kali.** `L3.OPS37.JAM_AWAK_TRIP` masuk ke `JAM_ORANG_LAYANAN`, yang dihargai engine dengan `L1.9.TARIF_JAM_HARIAN` sebagai upah harian variabel. Padahal sopir sudah bergaji tetap lewat `SOPIR_PER_TRUK` → `AWAK_UNIT` → `UPAH_ARMADA`. Jam sopir bisa terbayar dua kali. Di skenario ini tarif jam diisi kecil (Rp12.000, dibaca sebagai uang makan dan lembur), dan pemilik perlu memutuskan artinya.
2. **(baru) Pembelian dan pelepasan truk tanpa harga di lapis khusus.** `PEMBELIAN_TRUK` dan `PELEPASAN_TRUK` hanya mengisi jumlah unit. Harga beli, umur, dan hasil lepas tidak punya baris L3, sehingga harus diisi langsung di engine. Pelepasan truk lama (di luar kelolaan engine) mengurangi unit tanpa nilai buku atau hasil jual.
3. **(baru) Muatan balik bisa terhitung dua kali di jarak.** Ada dua jalur untuk muatan balik: `ORDER_BALIK_PCT`, yang mengurangi porsi jarak kosong, dan trip kanal "muatan balik" di `VOL_TRIP`, yang menambah km bermuatan. Tidak ada cek yang menyelaraskan keduanya, jadi muatan balik bisa terhitung dua kali di jarak.
4. Tiga CEK lapis khusus hanya bermakna di bulan AKTUAL dan tidak bisa diuji di skenario BP.

## Yang belum selesai
- Kunci hitung tangan OPS-37 belum ada.
- `KEBIJAKAN.md` masih kerangka; sengaja tidak dikerjakan di tugas ini.
- Lembar Ringkasan, Sensitivitas, dan Register Node belum ada.
- Input yang kosong di skenario tidak punya baris di Excel, sehingga tidak bisa diubah dari workbook.
