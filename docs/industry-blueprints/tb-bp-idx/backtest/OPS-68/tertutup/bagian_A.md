## A. Konvensi umum

**K-01 Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Jumlah orang, unit, jam, stok blok, dan satuan bahan boleh pecahan. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Nilai media per unit, tarif jasa, tarif beli blok, harga bahan, biaya dinas, dan biaya subkontraktor adalah harga **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, utang lain-lain, akrual, utang gaji, utang BPJS, aset kontrak, uang muka dinas, piutang refund, utang biaya langsung, uang muka pengiklan). Bila suatu saldo tidak diisi di `saldo_awal.csv`, saldo pembukanya nol. Tiga saldo pembuka perlu dibaca khusus:
- **uang muka kontrak** pembuka (400 juta, K-119) dianggap sudah dipungut PPN-nya **sebelum** horizon, jadi tidak menambah dasar PPN keluaran saat diakui;
- **piutang kanal media AGEN** pembuka masih disusun menurut cara lama (PPN atas nilai media penuh), sedangkan piutang tiap akhir bulan memakai cara K-90. Selisih cara itu tidak dikoreksi: ia ikut penurunan piutang Januari, sehingga arus kas operasi dan kas Januari memuat penyesuaian **sekali**. Hitung apa adanya dari saldo pembuka;
- **uang muka pengiklan** pembuka (1.900 juta, K-26) juga masih menurut cara lama, yaitu atas seluruh NTB prinsipal, sedangkan saldo tiap akhir bulan hanya atas bagian yang tidak dijual kredit. Selisih cara itu ikut penurunan uang muka Januari, sehingga arus kas operasi dan kas Januari berkurang **sekali**. Arahnya berlawanan dengan penyesuaian piutang di atas. Hitung apa adanya dari saldo pembuka.

**K-03 Nilai bulan berikut di bulan terakhir.** Beberapa target stok memakai arus bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral).

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur (10, 9, 10), jadi 21, 19, dan 21 hari. Hari libur mencakup libur nasional **dan** akhir pekan. Hari kerja dipakai untuk jam tersedia orang dan alat (K-30, K-110, K-111) dan upah harian (K-52); semua saldo berbasis hari memakai hari **kalender** bulan itu.
Input: L1.1.HARI_LIBUR.

**K-06 Status bulan.** Semua bulan berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians beban pokok (K-136) dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07 Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah yang diisi di Januari sudah berlaku penuh di Januari. Di masukan ini indeks inflasi 1,004; 1,010024; 1,01507412 dan indeks upah 1,06 di ketiga bulan. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), dasar dan tarif pool kedua engine (K-32, K-32a, K-129, K-129a), biaya pemasangan media luar ruang (K-29), biaya dinas (K-126), dan biaya subkontraktor (K-127).
- Diindeks upah: gaji pokok + tunjangan (K-51) dan tarif jam harian (K-52).
- Tidak diindeks (nilai nominal bulan itu): nilai media per unit, fee kinerja per unit, tarif beli blok, semua persen engine media, tarif jasa kreatif, harga bahan, biaya langsung lain, beban penjualan khusus kedua engine, uang muka kontrak, deposit, biaya bersama antarentitas, imbalan kerja, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08 Skenario.** Semua input skenario kosong di masukan ini (faktor 1). Bila diisi, faktor (1 + persen skenario) dikalikan ke:
- SKEN_VOL: unit terjual media (K-11) dan unit ditagih kreatif (K-112), tidak termasuk unit tanpa tagihan;
- SKEN_HARGA: nilai media per unit (K-11) dan tarif jasa (K-113);
- SKEN_BAHAN: tarif beli blok (K-28a), biaya pemasangan (K-29), dan harga bahan (K-124);
- SKEN_ENERGI: pool utilitas operasi engine kreatif, bagian dasar dan bagian bertarif (K-129, K-129a);
- SKEN_UPAH: dasar upah bulanan dan upah harian (K-51, K-52).

Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09 Valuta asing.** Model berbasis rupiah. Satu-satunya harga valas engine adalah harga bahan dalam USD di engine kreatif, yang dikonversi dengan kurs bulan itu; di masukan ini kosong. Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; seluruhnya kosong, jadi selisih kurs nol.
Input: L1.1.KURS, L2.E8.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---
