# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-51 (sekolah berasrama: kursi kelas per bulan, tempat tidur asrama per bulan, ekstrakurikuler, katering, buku dan seragam)

Paket: lapis 1 umum, engine E5 (penjualan kapasitas per satuan waktu: unit tersedia, okupansi, tarif, layanan tambahan), lapis khusus OPS-51 (kursi dari rombongan belajar, siswa dari retensi dan pendaftaran, tarif dari SPP dan uang pangkal, honor jam lebih, peserta kegiatan). Satu engine, tanpa eliminasi antar-engine.
Pembaca: penyusun KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ada dan tidak boleh diubah; dokumen ini menjelaskan cara menghitung dari masukan itu.

Dokumen ini menjelaskan cara templat menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N adalah kebijakan lapis umum; yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, jadi jangan menyalin hitungan paket lain untuk nomor itu tanpa membaca ulang. Bagian B sampai E khusus engine E5 dan lapis khusus OPS-51. Angka masukan yang dikutip di sini hanya penolong; bila berbeda, yang berlaku adalah berkas `masukan/`.

Urutan hitung yang aman: C (kursi, siswa, terjual, volume kegiatan, jam), B (tarif, pendapatan, uang pangkal), D (bahan, energi), H (SDM, butuh siswa terisi dan peserta), I dan J (aset, sewa), E (pool dan beban pokok), lalu F, G, dan K sampai N.

Istilah: "kursi terisi" = jumlah siswa aktif bulan itu (kursi kelas terjual); "tempat tidur terisi" = penghuni asrama; "golongan" = kanal lapis umum (`siswa reguler`, `siswa beasiswa`); "kegiatan" = layanan tambahan engine.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan jual utama adalah **kursi-bulan** dan **tempat tidur-bulan** (satu unit selama satu bulan penuh); satuan kegiatan adalah peserta (ekstrakurikuler, katering) dan paket (buku dan seragam). Tidak ada pembulatan di langkah antara: siswa, peserta, dan paket boleh pecahan. Bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Tarif dan harga bahan adalah harga **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03† Nilai bulan berikut di bulan terakhir.** Target stok bahan (K-26) memakai pemakaian bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral). Isian berperiode menimpa isian `*` untuk bulan itu saja.

**K-05† Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur (di masukan: 6, 5, 5, jadi 25, 23, 26). Di paket ini hari kerja hanya dipakai pos memo kebutuhan pekerja (K-23a). Semua saldo berbasis hari dan target stok memakai hari **kalender**.
Input: L1.1.HARI_LIBUR, L1.1.PERIODE.

**K-06 Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians biaya operasi dan semua pembanding aktual tidak menambah angka apa pun pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya (inflasi 0,4%, 0,3%, 0,5%; kenaikan upah 4% di Februari). Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi indeks upah Januari = 1, Februari dan Maret = 1,04. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: beban umum dasar (K-45), promosi dasar (K-42), pool overhead operasi tunai dasar dan tarif pool (K-29, K-29a), dan energi langsung (K-28).
- Diindeks upah: gaji pokok + tunjangan (K-51), honor jam lebih per kursi, dan honor pelatih per peserta (K-52).
- Tidak diindeks (nilai nominal bulan itu): SPP, uang pangkal, tarif asrama, tarif kegiatan, harga bahan, beban penjualan khusus, biaya bersama, sewa, angsuran, dan pos lain yang diisi per bulan.

Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong (di masukan ini kosong). Bila diisi, faktor (1 + persen skenario) dikalikan ke: siswa diminta dan penghuni asrama (SKEN_VOL; tidak mengubah uang pangkal diterima); tarif efektif per kursi, tarif asrama, dan tarif kegiatan (SKEN_HARGA; tidak mengubah uang pangkal diterima); harga bahan (SKEN_BAHAN); energi langsung dan pool listrik, bagian dasar dan bagian bertarif (SKEN_ENERGI); dasar upah bulanan, honor jam lebih, dan honor pelatih (SKEN_UPAH).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD kosong. Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada masukan ini seluruhnya kosong.
Input: L1.1.KURS, L2.E5.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

