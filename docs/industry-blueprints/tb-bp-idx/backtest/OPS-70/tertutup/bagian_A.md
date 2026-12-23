# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-70 (platform belanja daring: ritel sendiri, marketplace, dan iklan penjual)

Paket: lapis 1 umum, dua engine dalam satu entitas, dan lapis khusus OPS-70.
- **E1 (ritel):** beli, simpan, layani, dan jual barang dagang sendiri lewat dua kanal penjualan langsung, ditambah jasa pemenuhan untuk penjual.
- **E12 (marketplace):** platform perantara dengan dua kanal berperan agen dan satu kanal iklan penjual berperan prinsipal.

Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, dan BP-SKEMA §1–§3.

Dokumen ini menjelaskan cara templat **dimaksudkan** menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test lain; nomor bertanda † **disesuaikan** untuk paket ini, jadi jangan menyalin hitungan paket lain. Bagian B sampai E khusus kedua engine: K-10 sampai K-37 untuk E12, K-201 sampai K-237 untuk E1, dan K-240 sampai K-243 (bagian E.3) untuk aliran antar-engine.

Cara membaca baris Input: tulisan "A (mengisi B)" berarti nilai diisi di baris lapis khusus A dan menjadi nilai baris engine B; jangan mengisi B. Baris engine yang ditulis sendirian diisi langsung. Tulisan "kosong" berarti tidak diisi di masukan ini.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan volume:
- E1: unit barang; unit jasa untuk jasa pemenuhan;
- E12: pesanan di kanal marketplace; satuan tayang di kanal iklan penjual;
- jam untuk jam alat, jam orang, dan jam layanan.

Unit, titik antar, trip, dan stok boleh pecahan. Tidak ada pembulatan di langkah antara: hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Semua harga jual, harga beli, nilai pesanan, dan tarif adalah harga **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03† Nilai bulan berikut di bulan terakhir.** Dua hitungan memakai arus bulan berikutnya: target stok ritel (K-215) dan saldo iklan prabayar (K-26); target stok blok (K-28) juga, tetapi bernilai nol di sini. Untuk Maret 2027, "bulan berikut" diganti nilai Maret sendiri.

**K-04† Kosong berarti nol.** Input yang tidak diisi bernilai nol. Pengecualian: batas upah BPJS yang kosong berarti tanpa batas (K-55), dan sisa masa saldo pembuka biaya dibayar di muka yang kosong berarti sama dengan masa manfaat (K-65). Blok yang seluruh inputnya kosong tidak menghasilkan angka (netral). Periode `*` berarti semua bulan.

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur. Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan (mis. Minggu).
Input: L1.1.HARI_LIBUR, L1.1.PERIODE.

**K-06† Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians biaya gudang E1 (K-236) dan semua pembanding aktual bernilai nol pada bulan BP. E12 tidak punya varians.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah yang diisi di Januari sudah berlaku penuh di Januari. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi:
  - lapis umum: beban umum dasar (K-45) dan promosi dasar (K-42);
  - E1: pool gudang tunai dan tarif pool (K-231, K-232), harga BBM dan perawatan armada per km (K-207), dan biaya langsung jasa pemenuhan (K-205);
  - E12: pool tunai dan tarif pool (K-32, K-32a), biaya penayangan iklan per komponen, dan biaya pihak ketiga per pesanan (K-29).
- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam harian, dan tarif borongan (K-52).
- Tidak diindeks (nilai nominal bulan itu):
  - E1: harga jual, harga beli rupiah dan USD, ongkos masuk, biaya penanganan masuk, biaya trip lain, tarif jasa angkut, tarif jasa pemenuhan, insentif dan kompensasi pemasok per unit, beban penjualan khusus;
  - E12: nilai pesanan, harga iklan, biaya layanan per pesanan, semua persen, beban penjualan khusus;
  - lapis umum: listing, sewa, angsuran, dan pos lain yang diisi per bulan.

Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Di masukan ini semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke:
- SKEN_VOL: volume jual E1 (K-201) dan unit terjual E12 (K-11); **tidak** mengenai volume jasa pemenuhan;
- SKEN_HARGA: harga jual E1, tarif jasa pemenuhan (K-205), dan nilai transaksi per unit E12;
- SKEN_BAHAN: harga beli barang E1 dari pemasok (rupiah dan USD termasuk bea, tidak termasuk ongkos masuk dan penanganan) dan biaya penayangan iklan E12 (K-29);
- SKEN_ENERGI: BBM armada dan pool listrik gudang E1 (bagian dasar dan bagian bertarif);
- SKEN_UPAH: dasar upah bulanan, tarif jam harian, dan tarif borongan.

Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Harga beli barang `elektronik dan rumah tangga` di E1 diisi dalam USD dan dikonversi dengan kurs **bulan itu** (K-216). Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas diisi; di masukan ini semuanya kosong, jadi selisih kurs nol walaupun kurs berubah.
Input: L1.1.KURS, {1:HARGA_USD}, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---
