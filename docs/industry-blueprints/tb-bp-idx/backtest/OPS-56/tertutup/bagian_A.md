# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-56 (pusat belanja dengan menara kantor: sewa ruang per m²-bulan, service charge, pemulihan listrik, bagi hasil omzet, parkir, dan area promosi)

Paket: lapis 1 umum, engine E5 (penjualan kapasitas per satuan waktu: unit tersedia, okupansi, tarif, layanan tambahan), lapis khusus OPS-56 (sewa garis lurus setelah bulan bebas sewa, selisih terhadap tagihan, kontribusi fit-out, uang jaminan, sewa di muka, komisi agen atas nilai sewa seluruh masa, bagi hasil omzet, dan properti investasi). Satu engine, tanpa eliminasi antar-engine.
Pembaca: penyusun KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ada dan tidak boleh diubah; dokumen ini menjelaskan cara menghitung dari masukan itu.

Dokumen ini menjelaskan cara templat menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N adalah kebijakan lapis umum; yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, jadi jangan menyalin hitungan paket lain untuk nomor itu tanpa membaca ulang. Bagian B sampai E khusus engine E5 dan lapis khusus OPS-56. Urutan hitung yang aman: C (luas dan volume; tarif K-10a lebih dulu untuk bagi hasil omzet), B (pendapatan, insentif, sewa di muka, uang jaminan, komisi agen), D (bahan dan energi), H (SDM; butuh jam orang dan jumlah kendaraan dari C), I dan J (aset, sewa), E (pool dan beban pokok), lalu F, G, dan K sampai N.

Istilah tetap di dokumen ini:
- **zona** = tipe ruang yang disewakan: `zona ritel`, `zona kantor`;
- **m²-bulan** = satu m² disewa selama satu bulan (satuan jual engine);
- **kategori penyewa** (atau "kategori") = `penyewa anchor`, `penyewa lini`, `penyewa kantor` ("kanal" di lapis umum). Anchor dan lini hanya di zona ritel; kantor hanya di zona kantor;
- **lini pendukung** = `service charge`, `pemulihan utilitas`, `sewa bagi hasil omzet`, `parkir`, `area promosi`;
- **luas perjanjian baru** = luas perjanjian baru **dan perpanjangan** bulan itu (satu isian, `L3.OPS56.M2_BARU`), dibaca apa adanya. Luas diperpanjang (`L3.OPS56.M2_DIPERPANJANG`) adalah isian lain yang hanya dipakai untuk luas kosong dan jaminan keluar; jangan ditambahkan ke sini;
- **aset sewa garis lurus** = kumulatif pendapatan sewa diakui dikurangi tarif tagih (K-10b); **aset kontrak** = pendapatan yang belum bernota (K-19a). Keduanya pos yang berbeda.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan jual kapasitas adalah m²-bulan; satuan lini pendukung mengikuti K-23; bahan dalam satuan; energi dalam kWh dan m³. Tidak ada pembulatan di langkah antara: luas, kendaraan, hari atrium, dan stok boleh pecahan. Hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Tarif sewa, tarif pendukung, harga bahan, dan harga energi adalah harga **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, aset kontrak, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03† Nilai bulan berikut di bulan terakhir.** Target stok bahan (K-26) memakai pemakaian bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Pengecualian: batas upah BPJS yang kosong berarti tanpa batas (K-55), dan sisa masa saldo pembuka biaya dibayar di muka yang kosong berarti sama dengan masa manfaat (K-65). Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral). Isian berperiode menimpa isian `*` untuk bulan itu saja.

**K-05† Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur (di masukan: 6, 5, 5). Di engine ini hari kerja hanya dipakai pembanding kebutuhan staf (K-23a); kapasitas tidak bergantung pada hari (K-20); luas tertunda, luas kosong (K-21a), dan semua saldo berbasis hari memakai hari kalender.
Input: L1.1.HARI_LIBUR, L1.1.PERIODE.

**K-06 Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians beban pokok dan semua pembanding aktual tidak menambah angka apa pun pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya (inflasi 0,4%, 0,3%, 0,5%; kenaikan upah 4% di Februari). Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi indeks upah 1 di Januari, dan 1,04 di Februari dan Maret. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: beban umum dasar (K-45), promosi dasar (K-42), semua pool overhead operasi tunai (pool 4 sampai 10) dan ketiga tarif pool (K-29, K-29a), dan energi langsung listrik dan air penyewa (K-28).
- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam harian, dan upah juru parkir per kendaraan (K-52).
- Tidak diindeks (nilai nominal bulan itu): semua tarif sewa, tarif kelima lini pendukung, omzet penyewa, harga bahan perawatan, kontribusi fit-out, komisi agen, perolehan properti, listing, biaya bersama, sewa, angsuran, dan pos lain yang diisi per bulan.

Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong (di masukan ini kosong). Bila diisi, faktor (1 + persen skenario) dikalikan ke: permintaan m²-bulan (SKEN_VOL); sewa efektif, selisih sewa, dan tarif pendukung (SKEN_HARGA); harga bahan perawatan (SKEN_BAHAN); energi langsung dan pool listrik fasilitas, bagian dasar dan bagian bertarif (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, dan upah juru parkir (SKEN_UPAH).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09 Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD (kosong) dikonversi dengan kurs bulan itu. Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada masukan ini seluruhnya kosong.
Input: L1.1.KURS, L2.E5.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

