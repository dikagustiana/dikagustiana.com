# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-37 (angkutan barang truk dengan armada sendiri dan truk vendor: kontrak dedicated per trip, order spot dan muatan balik per ton)

Paket: lapis 1 umum, engine E6 (armada dan pengangkutan), lapis khusus OPS-37 (tarif per trip dari tarif kontrak atau tarif per ton × muatan, surcharge BBM, porsi km kosong dari perjalanan balik, klaim susut muatan, servis per km dari biaya dan interval servis, pemakaian ban dari jumlah dan umur ban, jam awak dari jam jalan dan jam henti). Satu engine, tanpa eliminasi antar-engine.
Pembaca: penyusun KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ada dan tidak boleh diubah; dokumen ini menjelaskan cara menghitung dari masukan itu.

Dokumen ini menjelaskan cara templat menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N adalah kebijakan lapis umum; yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, jadi jangan menyalin hitungan paket lain untuk nomor itu tanpa membaca ulang. Bagian B sampai E khusus engine E6 dan lapis khusus OPS-37. Urutan hitung yang aman: B (armada, trip, pendapatan), C (biaya operasi dan persediaan input), D (aset kelolaan engine), H (SDM, butuh trip armada sendiri dari B), I dan J (aset, sewa), E (pool dan beban pokok), lalu F, G, dan K sampai N.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan layanan adalah **trip**; jarak dalam km, muatan dalam ton, input operasi dalam liter (solar, pelumas) dan buah (ban). Tidak ada pembulatan di langkah antara (unit, trip, ban, orang, dan hari boleh pecahan); hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Tarif angkut, harga input, tarif vendor, uang jalan, dan harga beli unit adalah harga **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, kasbon, piutang klaim, dan seterusnya).

**K-03† Nilai bulan berikut di bulan terakhir.** Target stok input operasi (K-22) memakai pemakaian bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Dua pengecualian: batas upah BPJS yang kosong berarti tanpa batas (K-55), dan tarif per trip kontrak yang kosong berarti tarif dihitung per ton (K-13). Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral). Isian berperiode menimpa isian `*` untuk bulan itu saja.

**K-05† Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur (di masukan: 5, 4, 5, jadi 26, 24, 26). Hari kerja hanya dipakai untuk hari siap armada (K-11). Hari kalender dipakai target stok dan semua saldo berbasis hari.
Input: L1.1.HARI_LIBUR, L1.1.PERIODE.

**K-06 Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians beban pokok dan semua pembanding aktual tidak menambah angka apa pun pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya (inflasi 0,4%, 0,6%, 0,5%; kenaikan upah 5% di Januari). Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah 5% yang diisi di Januari sudah berlaku penuh di Januari. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: beban umum dasar (K-45), promosi dasar (K-42), pool tunai armada (pool 4 sampai 9, termasuk premi asuransi) dan kedua tarif pool (K-29, K-29a), uang jalan dan tol, biaya rute, penanganan muatan (K-24), serta servis dan suku cadang (K-26).
- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam harian, dan premi sopir per trip (K-52).
- Tidak diindeks (nilai nominal bulan itu): tarif trip dan tarif per ton, surcharge, tarif jam lewat, harga input operasi, tarif vendor, biaya darurat di jalan, beban penjualan khusus engine, listing, harga beli dan harga jual unit, biaya bersama, sewa, angsuran, dan pos lain yang diisi per bulan.

Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong (di masukan ini kosong). Bila diisi, faktor (1 + persen skenario) dikalikan ke: trip terjual (SKEN_VOL); tarif per trip hasil K-13, baik kontrak maupun per ton, **tidak** termasuk surcharge dan waktu tunggu (SKEN_HARGA); harga input operasi untuk porsi yang tidak mengikuti energi (SKEN_BAHAN) dan untuk porsi yang mengikuti energi (SKEN_ENERGI), lihat K-22; pool utilitas, bagian dasar dan bagian bertarif (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, dan premi sopir (SKEN_UPAH).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Harga input dalam USD kosong di paket ini (K-17). Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada masukan ini seluruhnya kosong.
Input: L1.1.KURS, L2.E6.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

