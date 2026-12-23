# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-09 (kebun kelapa sawit dan pabrik kelapa sawit dalam satu entitas)

Paket: lapis 1 umum, dua engine dalam satu entitas, dan lapis khusus PRD-09.
- **E4 (kebun):** blok tanaman belum menghasilkan dan blok tanaman menghasilkan; pokok ditanam, dirawat, dan dipanen; hasil berupa tandan buah segar (TBS). TBS dijual ke pabrik sendiri dengan harga sama dengan biaya, dan sebagian ke pabrik kelapa sawit pihak ketiga.
- **E3 (pabrik kelapa sawit, disingkat PKS):** TBS dari kebun sendiri, plasma, dan pihak ketiga diolah dalam tiga tahap menjadi minyak sawit mentah (CPO); tandan kosong, inti sawit, dan cangkang adalah produk ikutan. CPO dijual ke pembeli domestik dan ekspor.

Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ada dan tidak boleh diubah.

Dokumen ini menjelaskan cara templat **dimaksudkan** menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03. Kebijakan yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya; untuk nomor bertanda itu, jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus kedua engine dan PRD-09, dengan subjudul per engine:
- PKS (E3): K-10 sampai K-37;
- kebun (E4): K-110 sampai K-137;
- aliran antar-engine: E.3 (K-140 sampai K-143).

Kata "kanal" di lapis umum berarti salah satu dari empat kanal paket (K-140).

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, dan persen ditulis sebagai pecahan. Satuan:
- PKS (E3): kg untuk TBS, CPO, dan produk ikutan; kg untuk bahan kimia dan penolong; jasa angkut TBS dihitung per kg TBS diangkut; listrik dalam kWh dan solar dalam liter;
- kebun (E4): pokok (satu tanaman sawit), pokok-hari, janjang (tandan), kg TBS, dan hektare; pupuk dalam kg dan herbisida dan pestisida dalam liter;
- jam untuk jam mesin dan jam orang.

Pokok, janjang, kg, dan jam boleh pecahan. Tidak ada pembulatan di langkah antara: hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Porsi kanal TBS di masukan ditulis dengan 34 digit; pakai apa adanya. Harga jual, harga bahan, harga bibit, dan tarif adalah harga **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03† Nilai bulan berikut di bulan terakhir.** Target stok yang memakai arus **bulan berikutnya**:
- barang jadi CPO (penjualan bulan berikut, K-23);
- bahan PKS (pemakaian bulan berikut, K-26);
- produk ikutan (kg terbentuk bulan berikut, K-23b);
- bahan kebun (pemakaian bulan berikut, K-126).

Target stok TBS di kebun memakai produksi **bulan itu**, bukan bulan berikut (K-136b). Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral).

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur. Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan (mis. Minggu).
Input: L1.1.HARI_LIBUR.

**K-06† Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians produksi PKS (K-36), varians biaya blok kebun (K-136), dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah yang diisi di Januari sudah berlaku penuh di Januari. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), dasar pool tunai dan tarif pool PKS (K-29, K-29a), harga energi proses PKS (K-28), dan dasar pool tunai dan tarif pool kebun (K-129, K-129a).
- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian (PKS dan kebun), tarif borongan per kg PKS, dan tarif borongan per pokok-hari kebun (K-52).
- Tidak diindeks (nilai nominal bulan itu):
  - PKS: harga CPO, harga TBS plasma dan pihak ketiga dan potongannya, harga jasa angkut, harga bahan kimia, harga produk ikutan, dan harga transfer TBS kebun sendiri;
  - kebun: harga TBS ke pihak ketiga, harga bibit, harga pupuk dan herbisida;
  - ongkos kirim, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke:
- SKEN_VOL: volume jual CPO per kanal (K-10) dan janjang dipanen kebun (K-122). Jumlah pokok, penanaman, dan volume TBS terjual kebun tidak dikalikan langsung;
- SKEN_HARGA: harga CPO (K-10), harga produk ikutan untuk nilai realisasi neto dan pendapatannya (K-23a, K-15), dan harga TBS kebun ke kedua kanal (K-111). Untuk kanal pabrik sendiri, pengali ini dihapus lagi oleh harga transfer;
- SKEN_BAHAN: harga semua bahan PKS (K-25; untuk TBS kebun sendiri dihapus lagi oleh rumus harga lapis khusus) dan harga pupuk dan herbisida (K-126). Harga bibit **tidak** ikut;
- SKEN_ENERGI: harga energi proses PKS (K-28), pool listrik PKS bagian dasar dan bagian bertarif (K-29, K-29a), dan pool listrik dan air emplasemen kebun bagian dasar dan bagian bertarif (K-129, K-129a);
- SKEN_UPAH: dasar upah bulanan, tarif jam harian, tarif borongan PKS, dan tarif borongan kebun (K-51, K-52).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Tidak ada harga bahan dalam USD di paket ini (harga USD PKS dan kebun kosong, kurs kosong). Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada skenario dasar seluruhnya kosong.
Input: L1.1.KURS, L2.E3.HARGA_USD, L2.E4.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---
