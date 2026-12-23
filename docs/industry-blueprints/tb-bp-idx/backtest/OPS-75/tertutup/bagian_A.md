# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-75 (pemegang tiga konsesi jasa: jalan tol, jalur rel, dan bandara)

Paket: lapis 1 umum, engine E5 (penjualan kapasitas per satuan waktu, ditambah blok perjanjian konsesi), lapis khusus OPS-75 (tarif lama dan tarif usulan, potongan langganan, transaksi tak terbayar, sewa komersial dengan minimum kontrak dan bagi hasil omzet, serta seluruh isian konsesi). Satu engine, tanpa eliminasi antar-engine.
Pembaca: penyusun KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ada dan tidak boleh diubah; dokumen ini menjelaskan cara menghitung dari masukan itu.

Dokumen ini menjelaskan cara templat menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N adalah kebijakan lapis umum; yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, jadi jangan menyalin hitungan paket lain untuk nomor itu tanpa membaca ulang. Bagian B sampai E khusus engine E5 dan lapis khusus OPS-75; perjanjian konsesi ada di E.2 (K-35a sampai K-35m). Urutan hitung yang aman: C (kapasitas dan volume), B (pendapatan dan penerimaan di muka), D (bahan dan energi), H (SDM; butuh jam orang dari C), I dan J (aset, sewa), E.1 (pool dan beban pokok operasi), E.2 (konsesi; bunga dikapitalisasi butuh saldo pinjaman akhir bulan lalu dari K), lalu F, G, dan K sampai N. Putaran K dan E.2 dihitung bulan demi bulan.

Istilah tetap di dokumen ini:
- **tipe** = sumber daya yang dijual: `kapasitas lajur jalan atau rel`, `kapasitas terminal dan landasan`, `ruang komersial`;
- **satuan waktu** = satu transaksi atau satu kereta-km untuk lajur, satu unit layanan aeronautika untuk terminal dan landasan, satu m²-hari untuk ruang komersial;
- **kanal** = `pengguna tunai`, `pengguna uang elektronik`, `maskapai dan operator kereta`, `penyewa komersial`, `pemberi konsesi`, `konstruksi`;
- **perjanjian** = `konsesi jalan tol`, `konsesi jalur rel`, `konsesi bandara`. Tipe dan perjanjian adalah dua pembagian yang **berbeda**: pendapatan dan beban operasi dihitung per tipe dan kanal, sedangkan hak, piutang, dan liabilitas konsesi dihitung per perjanjian. Penghubungnya hanya porsi lalu lintas (K-35e, K-35g);
- **pendapatan neto kanal** = tarif, sewa, dan bagi hasil omzet; **pendapatan bersih kanal** = pendapatan neto kanal + pendapatan konstruksi + kompensasi (K-16). Kedua istilah ini dipakai berbeda di seluruh dokumen;
- **transaksi tak terbayar** = transaksi tanpa bayar dan kartu gagal; di engine disebut klaim (K-12);
- **hak konsesi** = aset takberwujud; **piutang konsesi** = aset keuangan; **piutang kompensasi** = tagihan selisih tarif atau subsidi. Ketiganya saldo yang berbeda.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan layanan adalah omzet penyewa dalam rupiah; material pemeliharaan dan energi dalam satuannya masing-masing. Tidak ada pembulatan di langkah antara: lalu lintas, stok, dan jam boleh pecahan. Hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Semua tarif jual, biaya konstruksi, dan pekerjaan pemeliharaan besar adalah nilai **tanpa** PPN; harga bahan dan energi dibaca apa adanya.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, aset kontrak, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03† Nilai bulan berikut di bulan terakhir.** Target stok bahan (K-26) memakai pemakaian bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Pengecualian: batas upah BPJS yang kosong berarti tanpa batas (K-55), dan sisa masa saldo pembuka biaya dibayar di muka yang kosong berarti sama dengan masa manfaat (K-65). Dua kekosongan lain punya arti: tarif usulan yang kosong berarti tarif lama tetap berlaku (K-10), dan sisa lalu lintas proyeksi yang kosong berarti hak perjanjian itu belum diamortisasi (K-35e). Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral). Isian berperiode menimpa isian `*` untuk bulan itu saja.

**K-05† Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur (di masukan: 6, 5, 5). Di engine ini hari kerja hanya dipakai pembanding kebutuhan staf (K-23a); kapasitas memakai hari jual (K-20) dan semua saldo berbasis hari memakai hari kalender.
Input: L1.1.HARI_LIBUR, L1.1.PERIODE.

**K-06 Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians beban pokok dan semua pembanding aktual tidak menambah angka apa pun pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya (inflasi 0,4%, 0,3%, 0,5%; kenaikan upah 4% di Februari). Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi indeks upah 1 di Januari, dan 1,04 di Februari dan Maret. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: beban umum dasar (K-45), promosi dasar (K-42), semua pool overhead operasi tunai (pool 4 sampai 10) dan ketiga tarif pool (K-29, K-29a), dan energi langsung (K-28).
- Diindeks upah: gaji pokok + tunjangan (K-51) dan tarif jam harian (K-52).
- Tidak diindeks (nilai nominal bulan itu): tarif tol, rel, aeronautika, dan sewa (kenaikan masuk lewat tarif usulan, K-10), omzet penyewa dan persen bagi hasilnya, harga material pemeliharaan, seluruh isian konsesi (E.2), biaya bersama, sewa, angsuran, dan pos lain yang diisi per bulan.

Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong (di masukan ini kosong). Bila diisi, faktor (1 + persen skenario) dikalikan ke: lalu lintas dan ruang diminta (SKEN_VOL; minimum kontrak tidak ikut); tarif yang berlaku dan persen bagi hasil omzet (SKEN_HARGA); harga material pemeliharaan (SKEN_BAHAN); energi langsung dan pool listrik fasilitas, bagian dasar dan bagian bertarif (SKEN_ENERGI); dasar upah bulanan dan tarif jam harian (SKEN_UPAH).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09 Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD (kosong) dikonversi dengan kurs bulan itu. Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada masukan ini seluruhnya kosong.
Input: L1.1.KURS, L2.E5.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

