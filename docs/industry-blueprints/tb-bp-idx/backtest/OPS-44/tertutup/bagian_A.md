# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-44 (jasa pertambangan: kontrak kerja tambang dengan armada alat sendiri)

Paket: lapis 1 umum, dua engine dalam satu entitas, dan lapis khusus OPS-44.
- **E6 (armada alat):** excavator, dump truck, dan alat bantu milik sendiri; satuan layanan = jam operasi; solar, ban, pelumas, servis per jam, perbaikan kerusakan dan klaimnya, premi operator, pool biaya armada dengan tarif mengikuti kegiatan, dan pembelian unit baru. Armada **tidak punya pendapatan**: ia hanya melayani kontrak.
- **E7 (kontrak, persentase penyelesaian):** kontrak pengupasan dan penambangan, kontrak hauling, dan kontrak sewa alat; nilai kontrak = volume × tarif efektif (tarif dasar + eskalasi solar), dan perubahan tarif sesudah Januari hanya mengenai volume yang belum dikerjakan (K-111); uang muka, termin, retensi; sebagian pekerjaan memakai alat sewa pihak ketiga; pool lapangan kecil.
- **Aliran antar-engine:** beban pokok armada dibagi ke kontrak **hanya untuk mengukur progres** (biaya kumulatif dan estimasi biaya sampai selesai); bebannya tetap sekali, di armada. Biaya bersama lapis umum dibagi 85% armada dan 15% kontrak. Tidak ada penjualan internal dan tidak ada eliminasi.

Pembaca: penyusun KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, BP-SKEMA §1–§3, dan `masukan/`. Masukan sudah ada dan tidak boleh diubah; dokumen ini menjelaskan cara menghitung dari masukan itu.

Dokumen ini menjelaskan cara templat menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji; kebijakan yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, dan yang bertanda itu jangan disalin dari paket lain tanpa membaca ulang. Bagian B sampai E khusus kedua engine, dengan subjudul per engine: armada (E6) memakai nomor K-10 sampai K-37, kontrak (E7) memakai nomor K-110 sampai K-137, dan aliran antar-engine ada di E.3 (K-140 sampai K-145, termasuk urutan hitung). Kata "kanal" di lapis umum berarti kelas pemilik tambang (K-140). "Tujuan PABRIK" dan kelompok SDM "pabrik" berarti operasi tambang: armada, bengkel, dan lapangan.

Banyak input engine diisi lewat baris lapis khusus OPS-44 yang **mengisi** baris engine. Di setiap kebijakan, id lapis khusus (yang ada di `masukan/isian.csv`) ditulis lebih dulu, lalu baris engine yang diisinya. Baris engine yang sudah diisi lapis khusus tidak diisi lagi.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan layanan armada adalah **jam operasi**. Item kontrak diukur dalam satuannya sendiri (volume lapisan penutup, ton batubara, ton diangkut, dan satu paket mobilisasi); volume item yang berbeda tidak pernah dijumlahkan di perhitungan laporan. Solar dan pelumas dalam liter, ban dalam buah. Jam, unit-hari, liter, dan buah ban boleh pecahan. Tidak ada pembulatan di langkah antara dan tidak ada pembulatan ke atas; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di kunci. Tarif kontrak, termin, harga input, tarif sewa alat, dan tarif jasa adalah nilai **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03 Nilai bulan berikut di bulan terakhir.** Target stok input armada memakai pemakaian bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral). Isian berperiode `*` berlaku untuk semua bulan; isian berperiode menimpa `*` untuk bulan itu saja.

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur (Jan 25, Feb 23, Mar 25). Hari libur yang tetap dikerjakan armada ditambahkan kembali per kelas alat (K-11), tidak di sini.
Input: L1.1.HARI_LIBUR.

**K-06† Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians beban pokok armada (K-36), varians biaya kontrak (K-136), dan semua pembanding aktual tidak memengaruhi laporan pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Di masukan ini indeks inflasi 1,004; 1,007012; 1,01204706 dan indeks upah 1,06 di ketiga bulan. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: servis dan suku cadang armada (K-26), premi asuransi armada, dasar pool tunai dan tarif pool mengikuti kegiatan kedua engine (K-29, K-29a, K-129, K-129a), semua beban umum dasar (K-45), promosi dasar (K-42).
- Diindeks upah: gaji pokok + tunjangan (K-51), serta tarif jam pekerja harian dan premi operator (K-33a, K-52).
- Tidak diindeks (nilai nominal bulan itu): tarif dasar kontrak dan eskalasinya (K-111), biaya rencana kontrak (K-110), harga solar, ban, dan pelumas (K-22), biaya perbaikan kerusakan (K-27), harga unit baru (K-28), tarif sewa alat (K-124), mobilisasi dan demobilisasi (K-126), nilai tender (K-118), sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong, jadi semua faktor di bawah bernilai 1. Bila diisi, faktor (1 + persen skenario) dikalikan ke:
- SKEN_VOL: jam operasi armada (K-12) dan bagian volume terpasang kontrak yang berasal dari porsi volume bulanan, tidak termasuk pekerjaan tambah (K-113);
- SKEN_HARGA: tidak mengubah laporan di paket ini, karena nilai kontrak dan harga pekerjaan tambah diisi langsung dari tarif (K-111, K-112) dan armada tidak punya tarif;
- SKEN_BAHAN dan SKEN_ENERGI: harga input armada menurut porsi harga yang mengikuti energi (K-22); SKEN_ENERGI juga ke pool utilitas armada (K-29, K-29a);
- SKEN_UPAH: dasar upah bulanan serta upah harian dan premi (K-51, K-33a).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Kurs, harga input dalam dolar (kedua engine), dan porsi valas pinjaman, sewa, dan kas kosong di masukan ini, jadi tidak ada konversi dan tidak ada selisih kurs. Kenaikan harga solar memengaruhi laporan lewat dua jalan terpisah yang tidak saling dihitung: harga beli solar armada (K-22) dan indeks harga solar kontrak (K-111).
Input: L1.1.KURS, L2.E6.HARGA_USD, L2.E7.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS (semuanya kosong).

---

