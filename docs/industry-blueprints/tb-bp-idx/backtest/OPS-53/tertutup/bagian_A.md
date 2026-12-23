## A. Konvensi umum

**K-01 Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan jual adalah **satuan lingkup**: m² dilayani selama sebulan untuk lingkup kontrak, order untuk pekerjaan tambahan; jumlah orang, m², order, satuan material, dan jam boleh pecahan. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Tarif per satuan lingkup, harga material, biaya dinas, dan biaya subkontraktor adalah harga **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, utang lain-lain, akrual, utang gaji, utang BPJS, aset kontrak, uang muka dinas). Pos yang dihitung ulang dari hari tidak punya saldo bulan lalu selain yang diisi di `saldo_awal.csv`; bila tidak diisi, saldo pembukanya nol.

**K-03 Nilai bulan berikut di bulan terakhir.** Beberapa target stok memakai arus bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral).

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur (5, 4, 5), jadi 26, 24, dan 26 hari. Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan (mis. Minggu). Hari kerja dipakai untuk jam tersedia orang dan alat (K-10, K-11) dan untuk jam orang per m² (K-20); semua saldo berbasis hari (piutang, utang, akrual, stok, aset kontrak) memakai hari **kalender**.
Input: L1.1.HARI_LIBUR.

**K-06 Status bulan.** Semua bulan berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians biaya layanan dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07 Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah yang diisi di Januari sudah berlaku penuh di Januari. Di masukan ini indeks inflasi 1,004; 1,010024; 1,01507412 dan indeks upah 1,06 di ketiga bulan. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), pool layanan tunai dasar dan tarif pool (K-29, K-29a), biaya dinas (K-26), dan biaya subkontraktor (K-27).
- Diindeks upah: gaji pokok + tunjangan (K-51) dan tarif jam pekerja harian (K-52).
- Tidak diindeks (nilai nominal bulan itu): tarif per satuan lingkup, potongan per jam pos kosong, harga material, biaya langsung lain, beban penjualan khusus engine, uang muka kontrak diterima, biaya bersama, imbalan kerja, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08 Skenario.** Semua input skenario kosong di masukan ini (faktor 1). Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume dilayani dan ditagih, tidak termasuk order tanpa tagihan (SKEN_VOL, K-12); tarif per satuan lingkup (SKEN_HARGA, K-13); harga beli material (SKEN_BAHAN, K-24); utilitas operasi, bagian dasar dan bagian bertarif (SKEN_ENERGI, K-29, K-29a); dasar upah bulanan dan upah harian (SKEN_UPAH).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09 Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD dikonversi dengan kurs bulan itu; di OPS-53 tidak ada pembelian valas (K-17). Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; di masukan ini seluruhnya kosong, jadi selisih kurs nol.
Input: L1.1.KURS, L2.E8.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

