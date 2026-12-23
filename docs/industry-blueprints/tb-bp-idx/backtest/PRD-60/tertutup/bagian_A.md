# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-60 (industri dirgantara dan pertahanan: kontrak produksi serial, kontrak sistem pertahanan, kontrak purna jual dan perawatan)

Paket: lapis 1 umum, engine E7 (proyek dan kontrak: anggaran per item pekerjaan, progres, pendapatan menurut persentase penyelesaian, termin, dan biaya per kontrak), lapis khusus PRD-60 (denda keterlambatan sebagai pengurang harga kontrak, harga bahan impor dalam dolar, kapitalisasi biaya pengembangan sendiri).
Pembaca: penyusun KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, BP-SKEMA §1–§3, dan `masukan/` yang sudah ada.

Dokumen ini menjelaskan cara templat menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03 dan OPS-46; kebijakan yang isinya **disesuaikan** terhadap kerangka umum diberi tanda † di nomornya, dan yang bertanda itu jangan disalin dari paket lain tanpa membaca ulang. Bagian B sampai E khusus engine E7 dan PRD-60; di sana tanda † menandai kebijakan yang berbeda dari pola engine E7 yang sudah teruji (OPS-46), karena lapis khusus PRD-60 (denda, harga dolar, jam orang langsung dalam jam, kapitalisasi pengembangan) atau karena blok yang hidup berbeda. Kata "proyek" di engine berarti kontrak; "kanal" di lapis umum berarti kelompok pelanggan (kelas pemilik kontrak); "tujuan PABRIK" dan kelompok SDM "pabrik" berarti operasi produksi dan uji kontrak. Tidak ada "unit terjual" di paket ini (K-40).

Banyak input engine diisi lewat baris lapis khusus PRD-60 yang **mengisi** baris engine. Di setiap kebijakan, input ditulis dengan id yang ada di `masukan/isian.csv`; bila baris lapis khusus mengisi baris engine, keduanya disebut dengan kata "mengisi" (id lapis khusus lebih dulu). Baris engine yang sudah diisi lapis khusus tidak diisi lagi di `isian.csv`.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Tidak ada satuan jual tunggal: pekerjaan diukur per item pekerjaan dalam satuan item itu sendiri; volume, jam, satuan bahan, dan jumlah unit sumber daya boleh pecahan. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di kunci. Harga kontrak, termin, harga bahan (rupiah dan dolar), harga subkontrak, tarif sewa mesin, dan tarif jasa adalah nilai **tanpa PPN**. Harga bahan dalam dolar dikonversi ke rupiah dengan kurs bulan itu (K-09, K-21).

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03 Nilai bulan berikut di bulan terakhir.** Target stok bahan memakai pemakaian bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral).

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur. Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan.
Input: L1.1.HARI_LIBUR.

**K-06† Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Biaya langsung yang belum dibebankan ke kontrak (varians, K-36) dan semua pembanding aktual bernilai nol atau tidak dinilai pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah yang diisi di Januari sudah berlaku penuh di Januari. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), serta ketujuh pool tunai dasar dan ketiga tarif pool (K-29, K-29a).
- Diindeks upah: gaji pokok + tunjangan (K-51) dan tarif jam pekerja harian (K-52).
- Tidak diindeks (nilai nominal bulan itu): harga kontrak nominal dan denda; harga anggaran bahan, biaya jam orang dan biaya alat anggaran per satuan item, dan overhead anggaran kontrak; harga beli bahan (rupiah dan dolar) dan kurs; harga subkontrak; tarif sewa mesin; overhead keterlambatan; mobilisasi dan demobilisasi; biaya perbaikan garansi; nilai tender; listing, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Semua input skenario kosong di masukan ini. Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume terpasang dari kurva penyelesaian, tidak termasuk volume VO (SKEN_VOL, K-13); nilai RAB, sehingga tidak mengenai kontrak bernilai kontrak langsung, yaitu **ketiga** kontrak paket ini (SKEN_HARGA, K-11); harga beli bahan setelah kurs, bukan harga anggaran bahan (SKEN_BAHAN, K-21); pool listrik dan utilitas lini rakit, bagian dasar dan bagian bertarif (SKEN_ENERGI, K-29, K-29a); dasar upah bulanan dan tarif jam harian (SKEN_UPAH).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Harga beli bahan dalam dolar dikali kurs **bulan itu** (K-21); selisih terhadap kurs pencatatan hanya memo lapis khusus (K-21a) dan tidak masuk laba rugi. Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas diisi; ketiganya kosong, jadi laba (rugi) selisih kurs lapis umum nol walaupun kurs berubah antarbulan.
Input: L1.1.KURS, L3.PRD60.HARGA_USD_M (mengisi L2.E7.HARGA_USD), L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.
