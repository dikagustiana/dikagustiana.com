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

## B. Penjualan dan pendapatan

**K-10 Pengakuan pendapatan dan pendapatan kotor kapasitas.** Usaha ini menjual dua jenis kapasitas per bulan: `kursi kelas` dan `tempat tidur asrama`. Pendapatan diakui pada bulan kursi atau tempat tidur terisi, bukan saat kas diterima.
Pendapatan kotor per jenis × golongan = unit ditagih (K-22; di paket ini sama dengan unit terisi) × tarif per unit per bulan × (1 + skenario harga).
- Tarif kursi per golongan = SPP per bulan + **uang pangkal per bulan**. Uang pangkal per bulan = uang pangkal per siswa ÷ (tahun studi × 12). Contoh masukan: reguler 1.500.000 + 12.000.000 ÷ 36; beasiswa 1.500.000 + 6.000.000 ÷ 36.
- Tarif kursi ini dikenakan pada **semua** siswa terisi, lama dan baru. Uang pangkal per bulan karena itu diakui sebagai pendapatan untuk seluruh siswa, terlepas dari berapa uang pangkal yang diterima tunai (K-18).
- Tarif tempat tidur per golongan diisi langsung.

Tarif tidak diindeks inflasi dan tidak diprorata menurut hari.
Input: L3.OPS51.TARIF_SPP, L3.OPS51.UANG_PANGKAL, L3.OPS51.TAHUN_STUDI, L3.OPS51.TARIF_ASRAMA (hasilnya mengisi L2.E5.TARIF; jangan mengisi L2.E5.TARIF).

**K-11 Potongan saudara dan beasiswa.** Potongan kursi = pendapatan kotor kursi × persen potongan golongan itu (reguler 2%, beasiswa 50%). Dasarnya tarif kursi penuh, **termasuk** bagian uang pangkal per bulan. Tempat tidur asrama tidak punya potongan (persennya kosong; keringanan beasiswa asrama sudah ada di tarifnya). Kegiatan juga tanpa potongan.
Input: L3.OPS51.POTONGAN_PCT (mengisi L2.E5.DISKON_PCT untuk kursi kelas), L2.E5.DISKON_PCT (sel tempat tidur asrama, kosong).

**K-12 Klaim pelanggan.** Tidak ada (persennya kosong). Bila diisi, klaim = (pendapatan kotor − potongan) × persen klaim.
Input: L2.E5.KLAIM_PCT (kosong).

**K-13 Beban penjualan khusus.** Biaya tes calon siswa, nominal per golongan per bulan (hanya `siswa reguler`: 6, 6, 12 juta), tidak diindeks. Disajikan di beban penjualan (K-44) dan masuk utang lain-lain (K-92), tidak masuk akrual. Tidak ada retur.
Input: L2.E5.BEBAN_JUAL_LAIN.

**K-14 Pendapatan neto kapasitas.** Per jenis × golongan = pendapatan kotor − potongan − klaim (nol).

**K-15 Kegiatan berbayar.** Tiga lini: `ekstrakurikuler` (peserta), `katering` (peserta), `buku dan seragam` (paket). Pendapatan per lini × golongan = volume kegiatan (K-23) × tarif lini itu untuk golongan itu × (1 + skenario harga). Tarif per peserta atau per paket berlaku untuk satu bulan, tidak diindeks, tanpa potongan dan klaim.
Input: L3.OPS51.TARIF_EKSTRA, L3.OPS51.TARIF_KATERING, L3.OPS51.TARIF_BUKU (ketiganya mengisi L2.E5.TARIF_LAYANAN; jangan mengisi L2.E5.TARIF_LAYANAN).

**K-16 Pendapatan neto per golongan dan pendapatan total.** Pendapatan neto golongan = pendapatan neto kursi + pendapatan neto tempat tidur (K-14) + pendapatan ketiga lini kegiatan (K-15). Pendapatan bersih di laporan = jumlah kedua golongan. Uang pangkal yang **diterima** (K-18) tidak ditambahkan ke pendapatan. Tidak ada produk sampingan dan tidak ada pelanggan internal.
Input: L2.E5.PORSI_INTERNAL (kosong).

**K-17 Blok yang tidak dipakai.** Semuanya netral (input kosong, tidak menghasilkan angka): pungutan pihak ketiga, pendapatan sewa garis lurus, insentif kontrak, properti investasi, seluruh blok konsesi, dan seluruh blok konten tayang. Dimensi perjanjian konsesi dan judul konten tidak punya anggota. Dua aturan konsesi, bernilai nol di sini karena tidak ada perjanjian konsesi: (1) utang kontraktor akhir bulan = tagihan pembangunan bulan itu, termasuk PPN yang dapat dikreditkan, × hari bayar kontraktor ÷ hari kalender, **paling banyak** sebesar saldo bulan lalu + tagihan bulan itu; (2) bunga pinjaman yang dikapitalisasi ke hak konsesi mengurangi beban keuangan dan di TB dicatat di akun tersendiri, KAPITALISASI_BUNGA (O.2).
Input (semuanya kosong): L2.E5.PUNGUT_PCT, L2.E5.TARIF_SELISIH, L2.E5.INSENTIF_BAYAR, L2.E5.MASA_INSENTIF, L2.E5.CAPEX_PROPERTI, L2.E5.KONSESI, L2.E5.MODE_KONSESI, L2.E5.PORSI_DIJAMIN, L2.E5.BIAYA_KONSTRUKSI, L2.E5.MARGIN_KONSTRUKSI, L2.E5.PORSI_KANAL_KONSTR, L2.E5.HARI_BAYAR_KONTRAKTOR, L2.E5.TARIF_KAPITAL, L2.E5.KEWAJIBAN_KONSESI, L2.E5.PORSI_LALIN, L2.E5.SISA_LALIN, L2.E5.SISA_BULAN, L2.E5.PORSI_GARIS_LURUS, L2.E5.TARIF_EFEKTIF, L2.E5.TERIMA_KETERSEDIAAN, L2.E5.PCT_BAGI, L2.E5.TARIF_AKRESI_LIAB, L2.E5.BAYAR_KONSESI, L2.E5.ESTIMASI_PEML, L2.E5.SIKLUS_BULAN, L2.E5.DISKONTO_PROVISI, L2.E5.PAKAI_PROVISI, L2.E5.KLAIM_KOMPENSASI, L2.E5.PORSI_KANAL_KOMP, L2.E5.TERIMA_KOMPENSASI, L2.E5.HARI_PELANGGARAN, L2.E5.DENDA_HARI, L2.E5.PCT_BIAYA_BAYAR, L2.E5.JUDUL, L2.E5.KAP_KONTEN, L2.E5.TAYANG, L2.E5.SISA_TAYANG, L2.E5.NILAI_PULIH.

**K-18 Uang pangkal diterima di muka.** Per golongan:
- Uang pangkal diterima bulan itu = uang pangkal per siswa × **siswa baru** (K-21a). Siswa baru di sini adalah angka **sebelum** pembatasan kursi, jadi calon yang akhirnya ditolak tetap dihitung. Tidak dikurangi potongan. Kasnya masuk bulan itu dan dicatat sebagai liabilitas "pendapatan diterima di muka".
- Penerimaan ini **tidak menambah pendapatan** (pendapatan sudah dihitung penuh di K-10).
- Tiap penerimaan dibagi rata selama tahun studi × 12 bulan (36), **mulai bulan penerimaan itu sendiri**. Bagian bulan itu = jumlah (penerimaan ÷ 36) atas semua penerimaan sejak Januari 2027 yang masanya masih berjalan. Hasilnya disebut **uang pangkal yang diperhitungkan**. Februari berarti cicilan penerimaan Januari + cicilan penerimaan Februari, dan seterusnya.
- Saldo diterima di muka = saldo bulan lalu + diterima − diperhitungkan. **Saldo pembuka tidak ikut diperhitungkan**; ia tetap terbawa utuh di saldo.
- Yang diperhitungkan bulan itu mengurangi dasar tagihan golongan itu (K-90). Ia **tidak** dikurangkan dari pendapatan.
- Saldonya masuk liabilitas modal kerja (K-96).

Input: L3.OPS51.UANG_PANGKAL, L3.OPS51.TAHUN_STUDI (hasilnya mengisi L2.E5.TERIMA_MUKA dan L2.E5.MASA_MUKA; jangan mengisi L2.E5.TERIMA_MUKA dan L2.E5.MASA_MUKA).
Saldo awal: L2.E5.SALDO_MUKA per golongan.

**K-19 Uang jaminan dan aset kontrak.** Tidak dipakai: penerimaan, pengembalian, dan pemotongan uang jaminan kosong, hari layanan belum bernota kosong, dan saldo pembukanya nol. Semua nol.
Input (kosong): L2.E5.DEPOSIT_TERIMA, L2.E5.DEPOSIT_KEMBALI, L2.E5.DEPOSIT_POTONG, L2.E5.HARI_BELUM_TAGIH.
Saldo awal (nol): L2.E5.SALDO_DEPOSIT, L2.E5.ASET_KONTRAK, L2.E5.SALDO_PUNGUT.

---

## C. Kapasitas, siswa, dan volume

**K-20 Kapasitas.**
- Kursi terpasang = (rombongan belajar berjalan + rombongan belajar tambahan) × kursi per rombongan. Di masukan: 24 × 30 = 720 di Januari, 25 × 30 = 750 di Februari dan Maret.
- Tempat tidur terpasang = kamar × tempat tidur per kamar (60 × 4 = 240).
- Unit tersedia = unit terpasang − unit tidak dapat dijual (kosong).
- Kapasitas bulan itu = unit tersedia × hari jual × putaran per hari, dengan hari jual = hari kalender − hari tutup jenis itu, dan putaran per hari = 1 ÷ hari jual. Hari jual saling meniadakan, sehingga **kapasitas = unit tersedia**, dalam kursi-bulan atau tempat tidur-bulan. Akibatnya hari tutup asrama 3 hari di Maret **tidak** mengurangi kapasitas, pendapatan, atau okupansi.
- Luas tersedia per jenis = unit tersedia × luas per unit (kursi 2 m², tempat tidur 7 m²).

Input: L3.OPS51.ROMBEL_AKTIF, L3.OPS51.ROMBEL_TAMBAHAN, L3.OPS51.KURSI_PER_ROMBEL, L3.OPS51.KAMAR_ASRAMA, L3.OPS51.BED_PER_KAMAR (hasilnya mengisi L2.E5.UNIT_FISIK; jangan mengisi L2.E5.UNIT_FISIK), L2.E5.UNIT_TUTUP (kosong), L2.E5.HARI_TUTUP, L2.E5.LUAS_UNIT. L2.E5.PUTARAN dihitung, jangan diisi.

**K-21 Permintaan, terisi, ditolak, okupansi.**
- Permintaan kursi per golongan = siswa diminta (K-21a) × (1 + skenario volume). Permintaan tempat tidur per golongan = penghuni asrama (diisi langsung per bulan) × (1 + skenario volume).
- Bila jumlah permintaan kedua golongan untuk suatu jenis tidak melebihi kapasitasnya, terisi = permintaan.
- Bila melebihi, dipenuhi **pro rata**: terisi per golongan = permintaan golongan × kapasitas jenis ÷ jumlah permintaan jenis. Siswa lama dan siswa baru diperlakukan sama. Tidak dibulatkan. Di masukan ini terjadi pada kursi di Januari (726,52 diminta, 720 tersedia).
- Ditolak = permintaan − terisi.
- Okupansi total = jumlah terisi kursi dan tempat tidur, semua golongan ÷ (kapasitas kursi + kapasitas tempat tidur). Kursi dan tempat tidur dijumlah lurus; siswa yang tinggal di asrama terhitung di keduanya.

Input: L3.OPS51.PENGHUNI_ASRAMA (bersama K-21a mengisi L2.E5.PERMINTAAN; jangan mengisi L2.E5.PERMINTAAN).

**K-21a Siswa diminta.** Per golongan, tiap bulan:
1. Siswa yang dapat melanjutkan = siswa awal × (1 − porsi lulus). Porsi lulus nol di masukan.
2. Siswa lanjut = siswa yang dapat melanjutkan × (1 − porsi mutasi keluar).
3. Siswa baru = pendaftar × porsi layak × konversi daftar ulang.
4. Siswa diminta = siswa lanjut + siswa baru.

Siswa awal **dibaca dari isian bulan itu** (640, 657, 660 dan 60, 63, 64), bukan dihitung dari siswa terisi bulan lalu. Persen keluar dan pendaftar berlaku per bulan apa adanya.
Input: L3.OPS51.SISWA_AWAL, L3.OPS51.LULUS_PCT, L3.OPS51.KELUAR_PCT, L3.OPS51.PENDAFTAR, L3.OPS51.PORSI_LAYAK, L3.OPS51.KONVERSI.

**K-22 Unit ditagih.** Yang lebih besar antara terisi dan minimum ditagih per kontrak. Minimum kosong di paket ini, jadi unit ditagih = terisi.
Input: L2.E5.MIN_TAGIH (kosong).

**K-22a Shift tambahan.** Engine ini tidak punya blok shift cadangan. Tidak ada biaya berjenjang.

**K-23 Volume kegiatan.** Volume per lini × golongan = **kursi terisi** golongan itu (K-21, sesudah pembatasan kapasitas) × angka per siswa lini itu: peserta ekstrakurikuler per siswa (0,45), peserta katering per siswa (0,65), paket buku dan seragam per siswa (0,08 di Januari, 0,02 sesudahnya). Angka per siswa sama untuk kedua golongan. Penghuni asrama **tidak** menimbulkan volume kegiatan. Volume lini = jumlah kedua golongan.
Input: L3.OPS51.PARTISIPASI_EKSTRA, L3.OPS51.PARTISIPASI_KATERING, L3.OPS51.PEMBELIAN_BUKU (ketiganya mengisi L2.E5.INTENSITAS untuk kursi kelas), L2.E5.INTENSITAS (sel tempat tidur asrama, kosong).

**K-23a Jam orang dan jam alat.**
- Jam orang per kursi per bulan = jam pelajaran per rombongan ÷ kursi per rombongan (168 ÷ 30 = 5,6). Jam orang per tempat tidur diisi langsung (3).
- Jam orang jenis = jumlah terisi jenis itu × jam orang per unit. Dihitung dari siswa **terisi**, bukan dari jumlah rombongan.
- Jam alat jenis = jumlah terisi jenis itu × jam alat per unit (kursi 6, tempat tidur 30).

Jam orang dan jam alat hanya dipakai sebagai dasar alokasi (K-32, K-33) dan dasar tarif pool (K-29a). Kebutuhan pekerja (jumlah jam orang ÷ (jam kerja per orang per hari × hari kerja)), jam orang tersedia, dan jumlah pekerja harian hanya memo; pekerja harian yang diisi 2 orang **tidak** menimbulkan biaya.
Input: L3.OPS51.JAM_PELAJARAN_ROMBEL, L3.OPS51.KURSI_PER_ROMBEL (mengisi L2.E5.JAM_ORANG_UNIT untuk kursi kelas), L2.E5.JAM_ORANG_UNIT (tempat tidur asrama), L2.E5.JAM_ALAT_UNIT, L2.E5.JAM_ORANG_HARI, L2.E5.HC_HARIAN.

---

## D. Bahan dan energi

**K-24 Pemakaian bahan.** Hanya dari kegiatan:
- `bahan katering` = volume katering kedua golongan × bahan per peserta (22);
- `buku dan seragam` = volume paket kedua golongan × isi per paket (1).

Pemakaian bahan per kursi atau per tempat tidur kosong.
Input: L3.OPS51.BAHAN_PER_PORSI, L3.OPS51.BUKU_PER_PAKET (keduanya mengisi L2.E5.RESEP_LAYANAN), L2.E5.RESEP_LAYANAN (sel lain, kosong), L2.E5.RESEP_UNIT (kosong).

**K-26 Pembelian bahan.** Per bahan: target stok akhir = pemakaian bulan **berikut** (K-03) × hari stok bahan ÷ hari kalender **bulan itu**. Pembelian (satuan) = pemakaian + target stok akhir − stok akhir bulan lalu, minimal nol. Stok akhir = stok lalu + pembelian − pemakaian. Pembelian (Rp) = pembelian satuan × harga beli bulan itu × (1 + skenario bahan). Hari stok: bahan katering 6, buku dan seragam 60. Harga beli tidak diindeks inflasi.
Input: L2.E5.DIO_BAHAN, L3.OPS51.HARGA_BAHAN_KATERING, L3.OPS51.HARGA_BUKU (keduanya mengisi L2.E5.HARGA_LOKAL; jangan mengisi L2.E5.HARGA_LOKAL), L2.E5.HARGA_USD (kosong), L1.1.KURS (kosong).
Saldo awal: L2.E5.STOK_UNIT dan L2.E5.SALDO_BAHAN per bahan.

**K-27 Metode biaya bahan: rata-rata tertimbang bulanan.** Harga rata-rata bulan itu = (saldo Rp bulan lalu + pembelian Rp) ÷ (stok satuan bulan lalu + pembelian satuan). Pemakaian Rp = pemakaian satuan × harga rata-rata. Saldo Rp akhir = saldo lalu + pembelian − pemakaian. Biaya bahan katering dan biaya bahan buku dan seragam memakai harga rata-rata ini, bukan harga beli. Di TB, pemakaian Rp kedua bahan didebit ke akun HPP dan mengurangi PERS_BAHAN (O.2).

**K-28 Energi langsung.** Hanya gas untuk katering = volume katering × gas per peserta (0,9) × harga gas (20.000) × indeks inflasi × (1 + skenario energi). Lini lain dan kedua jenis kapasitas tidak punya energi langsung. Biaya ini dibayar dengan faktur: masuk akrual (K-66) dan utang lain-lain (K-92), dan tidak lewat pool.
Input: L2.E5.ENERGI_UNIT_Q, L2.E5.HARGA_ENERGI, L2.E5.ENERGI_UNIT (kosong).

---

## E. Upah langsung, overhead operasi, dan beban pokok

**K-29 Pool overhead operasi.** Sepuluh pool, dengan sifat, basis alokasi, dan porsi variabel di masukan:

| No | Pool | Isi | Sifat | Porsi variabel | Basis alokasi |
|---|---|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) | SEMI | 10% | jam orang |
| 2 | Staf operasi | Biaya SDM kelompok STAF_PABRIK (K-58) | TETAP | 0 | jam orang |
| 3 | Penyusutan aset operasi | Penyusutan aset tetap (K-62) dan aset hak guna (K-64) bertujuan PABRIK | TETAP | 0 | jam alat |
| 4 | Listrik fasilitas | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | 40% | jam alat |
| 5 | Air dan utilitas | Bagian dasar: dasar × indeks inflasi | SEMI | 40% | unit terisi |
| 6 | Pemeliharaan peralatan | Bagian dasar: dasar × indeks inflasi | SEMI | 30% | jam alat |
| 7 | Pemeliharaan bangunan | Dasar × indeks inflasi | TETAP | 0 | luas tersedia |
| 8 | Kebersihan dan keamanan | Dasar × indeks inflasi | TETAP | 0 | luas tersedia |
| 9 | Keselamatan dan mutu | Dasar × indeks inflasi | TETAP | 0 | unit terisi |
| 10 | Asuransi operasi | Dasar × indeks inflasi (dasar kosong, jadi nol) | TETAP | 0 | jam alat |

Porsi biaya bersama engine = 1 karena paket hanya berisi satu engine; porsi ini dikalikan ke pool 1, 2, 3, dan upah langsung (K-33).
Input: L2.E5.POOL_LISTRIK_DASAR, L2.E5.POOL_AIR_DASAR, L2.E5.POOL_PEML_ALAT_DASAR, L2.E5.POOL_PEML_BANG_DASAR, L2.E5.POOL_KEBERSIHAN_DASAR, L2.E5.POOL_MUTU_DASAR, L2.E5.POOL_ASURANSI_DASAR (kosong), L2.E5.PORSI_BERSAMA.

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 punya tarif per satuan basisnya, pada harga awal:
- pool 4 (listrik): 1.400 per jam alat × jumlah jam alat kedua jenis × indeks inflasi × (1 + skenario energi);
- pool 5 (air): 7.000 per unit terisi × (kursi terisi + tempat tidur terisi, semua golongan) × indeks inflasi;
- pool 6 (pemeliharaan peralatan): 300 per jam alat × jumlah jam alat kedua jenis × indeks inflasi.

Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang masuk overhead operasi tunai (K-38), akrual, dan utang lain-lain. **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi (K-32). Bagian mengikuti kegiatan dibebankan langsung ke jenis kapasitas: pool 4 dan 6 menurut porsi jam alat, pool 5 menurut porsi unit terisi; tanpa faktor serap.
Input: L2.E5.POOL_LISTRIK_TARIF, L2.E5.POOL_AIR_TARIF, L2.E5.POOL_PEML_ALAT_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (pool 4–6: bagian dasar saja) × porsi variabelnya. Sisanya bagian tetap.
Input: L2.E5.POOL_VAR_PCT.

**K-31 Okupansi normal dan beban kapasitas menganggur.** Faktor serap = min(1; okupansi total (K-21) ÷ okupansi normal (0,9)). Bagian tetap yang diserap = bagian tetap tiap pool × faktor serap. Beban kapasitas menganggur = jumlah bagian tetap sepuluh pool × (1 − faktor serap); langsung ke beban pokok penjualan, tidak dibebankan ke jenis kapasitas. Di masukan ini faktor serap 1 di Januari dan Februari, di bawah 1 di Maret. Upah langsung tidak terkena faktor serap.
Input: L2.E5.OKUPANSI_NORMAL.

**K-32 Alokasi overhead.** Tiap pool: (bagian variabel + bagian tetap terserap) × basis jenis itu ÷ jumlah basis kedua jenis, dengan basis menurut tabel K-29 (jam orang dan jam alat dari K-23a, unit terisi dari K-21, luas tersedia dari K-20). Overhead per jenis = jumlah alokasi sepuluh pool + bagian mengikuti kegiatan jenis itu (K-29a). Tidak ada alokasi bertahap antarpool. Kegiatan (ekstrakurikuler, katering, buku) tidak menerima overhead.

**K-33 Upah langsung per jenis.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan guru dan pengasuh, honor jam lebih dan honor pelatih, THR, bonus, BPJS) × porsi jam orang jenis itu terhadap jumlah jam orang kedua jenis. Honor jam lebih guru dan honor pelatih karena itu ikut terbagi ke asrama. Kegiatan tidak menerima upah langsung; honor pelatih tidak ada di beban pokok ekstrakurikuler.
Input: L2.E5.BASIS_UPAH (kursi kelas `BORONG`, tempat tidur asrama `BULANAN`; akibatnya di K-52).

**K-34 Beban pokok per jenis dan per kegiatan.**
- Per jenis kapasitas = upah langsung (K-33) + overhead (K-32). Bahan dan energi per jenis nol.
- Per kegiatan = biaya bahan (K-27) + energi langsung (K-28). Ekstrakurikuler = nol; katering = bahan katering + gas; buku dan seragam = biaya paketnya.

Seluruh biaya operasi bulan itu menjadi beban pokok bulan itu; tidak ada barang dalam proses.

**K-36 Varians biaya operasi.** Nol pada bulan BP.
Input: L2.E5.BIAYA_OPS_GL, L2.E5.PAKAI_GL, L2.E5.PDPT_GL (kosong).

**K-37 Beban pokok penjualan di laporan.** Beban pokok kedua jenis kapasitas + beban pokok ketiga kegiatan + beban kapasitas menganggur (K-31).

**K-38 Padanan istilah lapis umum.** Di bagian F sampai N: "overhead operasi tunai" = pool 4 sampai 10 termasuk bagian mengikuti kegiatan pool 4–6; "energi langsung" = K-28; "pembelian bahan" = K-26; kelompok STAF_PABRIK dan tujuan PABRIK berarti staf dan aset operasi sekolah dan asrama.

---


## F. Beban penjualan

**K-40† Pengiriman.** Kosong (nol) di paket ini. Bila diisi, dasarnya unit terisi golongan itu (kursi + tempat tidur).
Input: L1.8.KIRIM_UNIT (kosong).

**K-41† Komisi.** Kosong (nol) di paket ini.
Input: L1.8.KOMISI_PCT (kosong).

**K-42† Promosi.** Dasar promosi × indeks inflasi (dasar 20 juta per bulan). Masuk utang lain-lain, tidak masuk akrual.
Input: L1.8.PROMOSI_DASAR.

**K-43† Listing dan program dagang.** Kosong (nol) di paket ini.
Input: L1.8.LISTING (kosong).

**K-44† Isi beban penjualan.** Promosi + biaya SDM kelompok JUAL (K-58) + penyusutan aset tetap bertujuan JUAL (kendaraan operasional, Januari dan Februari; dilepas Maret) + beban kerugian piutang (K-90; boleh negatif) + beban penjualan khusus engine (K-13). Pengiriman, komisi, dan listing nol.

---

## G. Beban umum dan administrasi

**K-45† Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi: sewa kantor jangka pendek, listrik dan air kantor, telepon dan internet, ATK, perjalanan, jasa profesional, perizinan, asuransi non-pabrik, TI, pemeliharaan kantor dan kendaraan, representasi, sumbangan, administrasi bank, dan lain-lain. Di masukan ini tujuh pos diisi untuk satu departemen `keuangan dan umum`: listrik dan air 5 juta, jasa profesional 20 juta, ATK 6 juta, TI 12 juta, telepon dan internet 4 juta, perjalanan 3 juta, perizinan 4 juta. Semuanya masuk akrual (K-66) dan utang lain-lain (K-92).
- Biaya SDM kelompok UMUM.
- Penyusutan aset tetap bertujuan UMUM (peralatan kantor).
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-65).
- Alokasi biaya bersama dari entitas lain = biaya bersama × porsi entitas (25 juta × 25% per bulan). Tidak diindeks, dibayar tunai di bulan yang sama, dan tidak masuk akrual maupun utang.

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PERJALANAN_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.TI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.BANK_DASAR, L1.10.LAIN_UMUM_DASAR (semuanya per departemen), L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

---

## H. Sumber daya manusia

**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (guru dan pengasuh asrama), TIDAK_LANGSUNG, STAF_PABRIK (staf operasi sekolah), JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus; jumlah khusus kosong, jadi 44, 14, 5, 3, dan 7 orang tetap sepanjang horizon. Jumlah guru **tidak** mengikuti jumlah rombongan, siswa, atau jam orang.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS (kosong), L1.9.KELOMPOK.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah (LANGSUNG 10%, TIDAK_LANGSUNG 5%, kelompok lain kosong).
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Honor borongan.** Hanya untuk kelompok LANGSUNG, di atas gaji bulanan. Tidak ada pekerja berbasis jam.
- Honor jam lebih per kursi per bulan = jam lebih per rombongan × honor per jam ÷ kursi per rombongan. Contoh Januari: 10 × 60.000 ÷ 30 = 20.000.
- Honor jam lebih = jumlah **kursi terisi** semua golongan (K-21) × honor per kursi. Dasarnya siswa terisi, bukan jumlah rombongan × honor per rombongan.
- Honor pelatih = volume ekstrakurikuler kedua golongan (K-23) × honor pelatih per peserta (110.000). Lini lain tanpa honor.
- Honor borongan = (honor jam lebih + honor pelatih) × indeks upah × (1 + skenario upah).

Tempat tidur asrama berbasis BULANAN, jadi tidak menimbulkan honor. Tarif jam harian diisi tetapi tidak terpakai karena tidak ada jenis berbasis JAM. Engine tidak punya biaya shift, jadi angka ini sudah angka akhir yang masuk ke biaya SDM.
Input: L3.OPS51.JAM_LEBIH, L3.OPS51.HONOR_JAM, L3.OPS51.KURSI_PER_ROMBEL (hasilnya mengisi L2.E5.TARIF_BORONG untuk kursi kelas; jangan mengisi L2.E5.TARIF_BORONG), L3.OPS51.PELATIH_PER_PESERTA (mengisi L2.E5.TARIF_BORONG_Q untuk ekstrakurikuler; jangan mengisi L2.E5.TARIF_BORONG_Q), L2.E5.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN.

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok (dasar upah tanpa lembur). Pada bulan pembayaran THR (nomor bulan kalender 1–12; di masukan: 3), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54† Bonus.** Diakru dengan cara yang sama seperti THR, memakai faktor bonus (2 untuk UMUM, 1 untuk kelompok lain). Bulan bonus di masukan 12, jadi tidak ada pembayaran Januari sampai Maret dan utang bonus menumpuk dari nol.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55† BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas (JHT, JKK, JKM). Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur dan honor borongan. Di masukan ini batas Kesehatan (12 juta) mengikat untuk STAF_PABRIK, dan batas JP (10 juta) mengikat untuk STAF_PABRIK dan UMUM.
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + honor borongan bulan itu, hanya LANGSUNG) × hari gaji belum dibayar (4) ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor (12) ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum dan bersifat nonkas. Pembayaran pesangon mengurangi liabilitas dan kas, tanpa beban. Pengukuran kembali (positif = liabilitas naik) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + honor borongan (hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
- LANGSUNG ke upah langsung per jenis kapasitas (K-33);
- TIDAK_LANGSUNG ke pool 1 (K-29);
- STAF_PABRIK ke pool 2 (K-29);
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60† Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil **apa adanya** dari register aset (saldo per 31 Des 2026). Untuk perlengkapan kelas dan kendaraan operasional, akumulasi pembuka sedikit lebih kecil daripada penyusutan bulanan × jumlah bulan sejak perolehan; jangan dihitung ulang.
Input: L1.11.ASET, L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61† Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex) dan dicatat ke aset dalam penyelesaian. Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan. Di masukan ini `ruang kelas tambahan` (PABRIK, umur 240 bulan, tanpa nilai sisa) dibelanjakan Januari 450 juta dan siap pakai Februari.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis, dihitung dari bulan perolehan. Aset dalam penyelesaian tidak disusutkan. Penyusutan per tujuan:
- PABRIK (gedung sekolah dan asrama, perlengkapan kelas dan laboratorium, ruang kelas tambahan) ke pool 3 (K-29);
- JUAL (kendaraan operasional) ke beban penjualan;
- UMUM (peralatan kantor) ke beban umum.

Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63† Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Di masukan ini kendaraan operasional dilepas Maret dengan hasil 200 juta.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Di masukan ini `bus antar jemput sewa` (tujuan **PABRIK**) mulai Februari, 14 juta per bulan untuk 24 bulan, diskonto 12% setahun; pembayaran diisi untuk Februari dan Maret saja, dan nilai kini memakai pembayaran bulan mulai untuk seluruh 24 bulan.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka (pembayaran pertama tidak didiskonto). Aset hak guna awal sama besar.
- Bunga bulan itu = saldo liabilitas akhir bulan lalu × tarif ÷ 12 (di bulan mulai saldo bulan lalu nol, jadi bunga nol). Liabilitas akhir = awal + tambahan bulan mulai + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa. Penyusutannya masuk pool 3 (K-29).
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Input: L1.12.SEWA, L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ sisa masa saldo awal bila diisi, atau ÷ masa manfaat bila tidak, dan berhenti saat saldo pembuka habis. Di masukan ini sisa masa kosong, jadi saldo pembuka 16 juta ÷ 12 per bulan, ditambah 96 juta ÷ 12 per bulan dari pembayaran Januari.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL (kosong).

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai, 14 pos K-45 + overhead operasi tunai, pool 4–10 termasuk bagian mengikuti kegiatan K-29a + energi langsung K-28) bulan itu × hari akrual (6) ÷ hari kalender.
Tidak masuk dasar akrual: pembelian bahan, promosi, beban penjualan khusus engine, biaya bersama, dan semua biaya SDM. Hari akrual dan hari utang lain-lain (K-92) adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
Input: L1.12.HARI_AKRUAL.

**K-67 Provisi umum.** Beban provisi disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian provisi mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian.
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68 Derivatif dan kas dibatasi.** Tidak dipakai di masukan ini.
Input: L1.12.DERIVATIF_NW, L1.12.DERIVATIF_KAS, L1.12.PORSI_LINDUNG, L1.12.KAS_DIBATASI_LAIN.

---

## K. Pendanaan

**K-70 Pinjaman berjangka.** Pencairan menambah dan angsuran pokok (sesuai jadwal) mengurangi saldo pinjaman. Bunga bulan itu = saldo pinjaman **akhir bulan lalu** × suku bunga tahunan ÷ 12. Pencairan atau penarikan bulan itu belum berbunga. Bunga dibayar tunai bulan itu (tanpa utang bunga) dan disajikan di arus kas operasi; pencairan dan angsuran di pendanaan.
Input: L1.12.FASILITAS, L1.12.JENIS (= BERJANGKA), L1.12.CAIR, L1.12.ANGSURAN, L1.12.BUNGA_PCT.

**K-71† Rekening koran (revolver) dan kas minimum.** Ada satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver (+ efek kurs atas kas, nol). Bila kas itu di bawah kas minimum (800 juta), revolver ditarik sebesar kekurangannya, paling banyak sampai sisa plafon (plafon 1,5 miliar − saldo revolver akhir bulan lalu). Bila di atas kas minimum, kelebihannya dipakai melunasi revolver, paling banyak sebesar saldo revolver akhir bulan lalu. Bunga revolver mengikuti K-70. Di masukan ini saldo revolver pembuka nol dan kas selalu di atas kas minimum, jadi tidak ada penarikan maupun pelunasan.
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

**K-72 Ekuitas.** Setoran modal menambah modal disetor dan kas (pendanaan). Dividen mengurangi saldo laba dan dibayar tunai di bulan yang sama (pendanaan), tanpa utang dividen. Saldo laba akhir = awal + laba bersih − dividen. Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu.
Input: L1.13.SETOR_MODAL (kosong), L1.13.DIVIDEN.

---

## L. Pajak

**K-80† PPN keluaran.** Dasar per golongan = (pendapatan neto golongan (K-16) − uang pangkal yang diperhitungkan + uang pangkal yang diterima (K-18)) × porsi kena PPN golongan itu; PPN keluaran = dasar × tarif PPN. Porsi kena PPN di masukan **nol** untuk kedua golongan, jadi PPN keluaran nol walaupun tarif PPN diisi 11%.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan dan dasar pembelian non-bahan.** Dasar pembelian non-bahan = 14 pos beban umum tunai (K-45) + overhead operasi tunai, pool 4–10 termasuk bagian mengikuti kegiatan (K-29a) + energi langsung (K-28) + promosi (K-42) + beban penjualan khusus engine (K-13); pengiriman dan listing nol. Angka ini dipakai utang lain-lain (K-92) dan dilaporkan sebagai pos memo, terlepas dari PPN.
PPN masukan = (pembelian bahan + dasar pembelian non-bahan + belanja modal) × tarif PPN × porsi pembelian yang PPN-nya dapat dikreditkan. Porsi itu di masukan **nol**, jadi PPN masukan nol.
Tidak masuk dasar pembelian non-bahan: gaji, honor, BPJS, pembelian bahan, belanja modal, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi biaya bersama, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran; setoran bulan itu = saldo kurang bayar akhir bulan lalu (bila positif). Semuanya nol di masukan ini. Saldo **bertanda** (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset.

**K-83† PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif (5 juta per bulan) − rugi fiskal awal tahun (kosong). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh (22%). Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari).
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL (kosong).

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 (60 juta per bulan) dan pelunasan PPh 29 (70 juta di Maret) dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo **bertanda** (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi langsung (9; 9,5; 9,2 juta; saldo pembuka 8,5 juta). Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; negatif berarti manfaat (Januari dan Februari); nonkas. Saldo **bertanda** masuk jumlah aset (K-102): positif menambah, negatif mengurangi.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86† PPh final.** Tidak ada penghasilan final di OPS-51 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per golongan = (pendapatan neto golongan bulan itu (K-16) − uang pangkal yang diperhitungkan bulan itu (K-18)) × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Porsi kena PPN nol, jadi faktor PPN = 1. Uang pangkal **diterima** tidak mengurangi dasar ini. DSO 20 (reguler) dan 45 (beasiswa); faktor hari boleh di atas 1. Saldo cadangan per golongan = saldo piutang × persen cadangan (1% dan 0,5%). Beban kerugian piutang = jumlah saldo cadangan akhir − jumlah saldo cadangan akhir bulan lalu (negatif = pemulihan, terjadi di Maret); disajikan di beban penjualan (K-44) dan nonkas. Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.
Saldo awal: L1.14.PIUTANG dan L1.14.CKPN_SALDO per golongan.

**K-91† Utang usaha bahan.** Saldo = pembelian bahan bulan itu (Rp, K-26) × (1 + tarif PPN × porsi PPN masukan; = 1 di sini) × hari utang bahan (30) ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain.** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan; = 1 di sini) × hari utang lain (25) ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.

**K-93† Uang muka.** Uang muka pelanggan dan uang muka pemasok di lapis umum kosong (nol). Uang pangkal diterima di muka ada di K-18.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK (keduanya kosong).

**K-94† Persediaan di neraca.** Persediaan = jumlah saldo Rp bahan katering dan buku dan seragam (K-27).

**K-95† Aset modal kerja.** Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + biaya dibayar di muka (K-65). Aset operasi lain engine, piutang talangan, uang muka pemasok, dan PPh final dibayar di muka nol. Saldo PPN lebih bayar dan PPh badan lebih bayar **tidak** masuk sini (tetap bertanda di K-96).
Input: L1.14.TALANGAN, L1.14.HARI_TAGIH_TALANGAN (keduanya kosong).

**K-96† Liabilitas modal kerja.** Utang usaha bahan + utang lain-lain + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo bertanda, K-84) + saldo PPN (saldo bertanda, nol) + provisi + **uang pangkal diterima di muka** (K-18, termasuk saldo pembukanya). Uang muka pelanggan lapis umum, utang PPh final, dan uang jaminan nol.

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-16)
- − Beban pokok penjualan (K-37)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset tetap (K-63) + input lain-lain (2 juta di Februari), dikurangi beban provisi (K-67)
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman (berjangka dan revolver) + bunga sewa − pendapatan bunga − laba selisih kurs (nol)
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain (= − pengukuran kembali imbalan kerja)
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap di register (semua tujuan) + penyusutan aset hak guna; engine tidak punya penyusutan sendiri. Yang dipakai adalah **seluruh** penyusutan yang terjadi bulan itu, termasuk bagian yang menjadi beban kapasitas menganggur. EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap + aset dalam penyelesaian + aset hak guna + saldo pajak tangguhan neto (bertanda, K-85).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan (manfaat mengurangi)
  - − laba pelepasan aset tetap (K-63)
  - − kenaikan aset modal kerja (K-95)
  - \+ kenaikan liabilitas modal kerja (K-96, termasuk kenaikan uang pangkal diterima di muka)
  - − pengukuran kembali imbalan kerja (pos nonkas yang menaikkan liabilitas imbalan kerja tanpa lewat laba)
  - − laba selisih kurs nonkas, − perubahan nilai wajar derivatif di laba rugi + kas derivatif (semuanya nol)

  Karena itu bunga, pajak, uang pangkal diterima, dan pembayaran biaya dibayar di muka berada di operasi.
- **Investasi** = hasil pelepasan aset tetap − belanja modal.
- **Pendanaan sebelum revolver** = pencairan pinjaman (kosong) − angsuran − porsi pokok sewa + setoran modal − dividen (1 miliar di Maret). Di bulan mulai sewa bunga nol, jadi seluruh pembayaran adalah pokok.
- **Pendanaan** = pendanaan sebelum revolver + penarikan (pelunasan) revolver.
- **Arus kas bersih** = operasi + investasi + pendanaan.
- **Kas akhir** = kas awal + arus kas bersih (+ efek kurs atas kas, langsung ke kas).

**K-104† Pos memo.**
- PPh badan tahun berjalan = angka kumulatif di K-83.
- Dasar pembelian non-bahan kena PPN = angka di K-81 (tanpa pembelian bahan dan belanja modal; tidak nol walaupun PPN nol).
- Saldo PPN = saldo bertanda di K-82 (nol).
- Utang PPh = saldo bertanda di K-84.
- OCI pengukuran kembali = − pengukuran kembali imbalan kerja; OCI lindung nilai nol.

---

## O. Pos rincian, akun TB, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan (bukan kumulatif) menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan. Sel tanpa isian (misalnya gas untuk ekstrakurikuler) bernilai nol.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.OPS51.SISWA_LANJUT | Siswa lanjut per golongan (K-21a) = siswa awal isian × (1 − porsi lulus) × (1 − porsi keluar); **tidak** termasuk siswa baru; **sebelum** pembatasan kursi. |
| L3.OPS51.SISWA_BARU | Siswa baru per golongan (K-21a) = pendaftar × porsi layak × konversi; **sebelum** pembatasan kursi, jadi termasuk yang akhirnya ditolak. |
| L3.OPS51.SISWA_DIMINTA | Siswa diminta per golongan (K-21a) = siswa lanjut + siswa baru; **bukan** siswa terisi; **tidak** termasuk skenario volume. |
| L3.OPS51.UP_BULAN | Uang pangkal per siswa per bulan per golongan (K-10) = uang pangkal ÷ (tahun studi × 12); **sebelum** potongan; tarif per siswa, **bukan** jumlah rupiah yang diperhitungkan. |
| L3.OPS51.TARIF_EFEKTIF | Tarif kursi per bulan per golongan (K-10) = SPP + uang pangkal per bulan; **sebelum** potongan dan skenario harga. |
| L3.OPS51.UANG_PANGKAL_TERIMA | Uang pangkal diterima tunai per golongan (K-18) = uang pangkal × siswa baru; **tidak** dikurangi potongan dan **tidak** dikurangi calon yang ditolak; bukan pendapatan. |
| L3.OPS51.HONOR_PER_KURSI | Honor jam lebih per kursi per bulan (K-52) = jam lebih per rombongan × honor per jam ÷ kursi per rombongan; **sebelum** indeks upah; **tidak** termasuk honor pelatih dan gaji. |
| L2.E5.KAP_BULAN | Kapasitas per jenis (K-20) = unit tersedia; **tidak** berkurang oleh hari tutup; **tidak** dibatasi permintaan. |
| L2.E5.TERJUAL | Unit terisi per jenis × golongan (K-21), **sesudah** pembatasan kapasitas pro rata; tidak dibulatkan. |
| L2.E5.DITOLAK | Permintaan − terisi per jenis × golongan (K-21); nol bila kapasitas cukup. |
| L2.E5.OKUPANSI_TOTAL | Okupansi gabungan (K-21) = jumlah terisi ÷ jumlah kapasitas, kursi dan tempat tidur dijumlah lurus; **bukan** rata-rata dua okupansi. |
| L2.E5.PDPT_KOTOR | Pendapatan kotor per jenis × golongan (K-10) = terisi × tarif; kursi **termasuk** uang pangkal per bulan; **sebelum** potongan; **tidak** termasuk kegiatan. |
| L2.E5.DISKON | Potongan per jenis × golongan (K-11) = pendapatan kotor kursi × persen potongan, **termasuk** atas bagian uang pangkal; nol untuk tempat tidur. |
| L2.E5.PDPT_NETO | Pendapatan neto per jenis × golongan (K-14) = kotor − potongan; **tidak** termasuk kegiatan; **tidak** dikurangi uang pangkal yang diperhitungkan. |
| L2.E5.VOL_LAYANAN | Volume kegiatan per lini × golongan (K-23) = kursi **terisi** × angka per siswa; **tidak** memuat penghuni asrama dan calon yang ditolak. |
| L2.E5.PDPT_LAYANAN | Pendapatan kegiatan per lini × golongan (K-15) = volume × tarif; tanpa potongan. |
| L2.E5.PDPT_NETO_KANAL | Pendapatan neto per golongan (K-16) = kursi + tempat tidur + kegiatan; **tidak** ditambah uang pangkal diterima dan **tidak** dikurangi yang diperhitungkan. |
| L2.E5.DIAKUI_MUKA | Uang pangkal yang diperhitungkan per golongan (K-18) = jumlah cicilan ÷ 36 atas penerimaan sejak Januari 2027, termasuk penerimaan bulan itu; **tidak** termasuk cicilan atas saldo pembuka. |
| L2.E5.SALDO_MUKA | **Saldo** uang pangkal diterima di muka per golongan (K-18) = lalu + diterima − diperhitungkan; saldo pembuka tetap terbawa utuh. |
| L2.E5.JAM_ORANG_T | Jam orang per jenis (K-23a) = unit terisi × jam orang per unit; **bukan** jam menurut jumlah rombongan; **tidak** termasuk jam lebih. |
| L2.E5.JAM_MESIN_T | Jam alat per jenis (K-23a) = unit terisi × jam alat per unit. |
| L2.E5.UPAH_VARIABEL | Honor borongan (K-52) = (kursi terisi × honor jam lebih per kursi + peserta ekstrakurikuler × honor pelatih) × indeks upah; **tidak** termasuk gaji, lembur, THR, bonus, BPJS; engine tanpa biaya shift. |
| L2.E5.UPAH_T | Upah langsung per jenis (K-33) = **seluruh** biaya SDM kelompok LANGSUNG × porsi jam orang; **termasuk** honor jam lebih, honor pelatih, THR, bonus, BPJS; **tidak** termasuk TIDAK_LANGSUNG dan STAF_PABRIK. |
| L2.E5.PAKAI_M | Pemakaian per bahan dalam satuan (K-24); **bukan** rupiah; **tidak** termasuk pengisian stok. |
| L2.E5.BELI_RP | Nilai pembelian per bahan (K-26) = pembelian satuan × harga beli bulan itu; tanpa PPN; **bukan** nilai pemakaian. |
| L2.E5.HARGA_RATA | Harga rata-rata tertimbang per bahan (K-27) = (saldo Rp lalu + pembelian Rp) ÷ (stok lalu + satuan dibeli); **bukan** harga beli bulan itu. |
| L2.E5.SALDO_BAHAN | **Saldo** Rp persediaan per bahan akhir bulan (K-27) = lalu + pembelian − pemakaian pada harga rata-rata. |
| L2.E5.ENERGI_Q | Energi langsung per kegiatan (K-28) = volume × gas per peserta × harga gas × indeks inflasi; hanya katering yang tidak nol; **tidak** termasuk pool listrik. |
| L2.E5.POOL_LISTRIK_GERAK | Pool listrik, **hanya** bagian mengikuti kegiatan (K-29a) = tarif × jumlah jam alat × indeks inflasi; **tidak** termasuk bagian dasar. |
| L2.E5.POOL_AIR_GERAK | Pool air, **hanya** bagian mengikuti kegiatan (K-29a) = tarif × jumlah unit terisi (kursi + tempat tidur) × indeks inflasi; **tidak** termasuk bagian dasar. |
| L2.E5.POOL_PEML_ALAT_GERAK | Pool pemeliharaan peralatan, **hanya** bagian mengikuti kegiatan (K-29a) = tarif × jumlah jam alat × indeks inflasi; **tidak** termasuk bagian dasar. |
| L2.E5.OVH_GERAK | Bagian mengikuti kegiatan ketiga pool per jenis (K-29a); **tidak** termasuk alokasi bagian dasar. |
| L2.E5.FAKTOR_SERAP | Faktor serap (K-31) = min(1; okupansi total ÷ okupansi normal). |
| L2.E5.IDLE | Beban kapasitas menganggur (K-31) = bagian tetap sepuluh pool (bagian dasar) yang tidak terserap; **tidak** termasuk bagian variabel, bagian mengikuti kegiatan, dan upah langsung. |
| L2.E5.OVH_T | Overhead per jenis (K-32) = alokasi (variabel + tetap terserap) sepuluh pool + bagian mengikuti kegiatan; **tidak** termasuk upah langsung dan beban kapasitas menganggur. |
| L2.E5.HPP_T | Beban pokok per jenis (K-34) = upah langsung + overhead; **tidak** termasuk beban pokok kegiatan dan beban kapasitas menganggur. |
| L2.E5.HPP_Q | Beban pokok per kegiatan (K-34) = bahan + energi langsung; **tidak** termasuk honor pelatih dan overhead, jadi ekstrakurikuler nol. |
| L3.OPS51.F_SPP | Bagian SPP dari pendapatan neto kursi, jumlah kedua golongan = pendapatan neto kursi golongan × SPP ÷ tarif kursi (SPP + uang pangkal per bulan) golongan itu; **sesudah** potongan; **tidak** termasuk bagian uang pangkal, asrama, dan kegiatan. Pos memo. |
| L3.OPS51.F_GURU | Upah langsung jenis kursi kelas (K-33) saja = biaya SDM kelompok LANGSUNG (K-58) × porsi jam orang kursi kelas; angkanya sama dengan baris `kursi kelas` pada pos L2.E5.UPAH_T. Honor jam lebih dan honor pelatih (K-52, sesudah indeks upah) sudah ada di dalamnya menurut porsi itu dan **tidak** ditambahkan lagi. **Tidak** termasuk upah langsung asrama. Pos memo, tidak masuk laba rugi. |
| L3.OPS51.BIAYA_PER_KURSI | (Beban pokok kedua jenis + beban pokok ketiga kegiatan + beban kapasitas menganggur) ÷ (kursi tersedia + **tempat tidur** tersedia); pembaginya unit tersedia, **bukan** unit terisi. Pos memo. |

### O.2 Isi akun TB

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. TB dicatat **menurut sifat**: biaya SDM dan penyusutan dicatat di akun SDM dan penyusutan, bukan di akun beban pokok. Pemakaian bahan dicatat di akun HPP dan mengurangi akun persediaan. Beban kapasitas menganggur dicatat lagi di akunnya sendiri walau isinya sudah ada di akun sifat. Paket ini satu engine; tidak ada eliminasi.

Kontrol TB: (1) jumlah semua akun neraca = 0, dengan SALDO_LABA yang sudah memuat laba tahun berjalan; PPH25 dan PPN_MASUK termasuk akun neraca. (2) Jumlah semua akun laba rugi = − laba bersih kumulatif sejak Januari + saldo IDLE. IDLE satu-satunya akun reklasifikasi tanpa akun lawan: ia mencatat ulang bagian overhead tetap yang tidak terserap, yang biayanya sudah ada di akun SDM, penyusutan, dan K5_OPS_*.

| Akun | Isi (arus bulanan yang dijumlah) |
|---|---|
| PENJUALAN | pendapatan kotor kursi dan tempat tidur, kedua golongan (K-10); kredit; **tidak** termasuk kegiatan |
| K5_PDPT_LAYANAN | pendapatan ketiga kegiatan (K-15); kredit |
| POTONGAN | potongan saudara dan beasiswa (K-11); debit |
| KLAIM, VARIANS | nol |
| ENERGI | gas katering (K-28) |
| K5_OPS_LISTRIK, K5_OPS_AIR, K5_OPS_PEML_ALAT | pool 4, 5, 6: bagian dasar + bagian mengikuti kegiatan (K-29a) |
| K5_OPS_PEML_BANG, K5_OPS_KEBERSIHAN, K5_OPS_MUTU, K5_OPS_ASURANSI | pool 7, 8, 9, 10 (K-29); asuransi nol |
| IDLE | beban kapasitas menganggur (K-31) |
| JUAL_KHUSUS | beban penjualan khusus engine (K-13) |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | kelima kelompok (K-51, K-53 sampai K-55); GAJI_POKOK memuat gaji bulanan termasuk tunjangan dan lembur |
| UPAH_HARIAN | honor borongan: honor jam lebih dan honor pelatih (K-52) |
| IMBALAN | K-57 |
| CKPN_BEBAN | beban (pemulihan) kerugian piutang (K-90) |
| PROMOSI | K-42 |
| KIRIM, KOMISI, LISTING | nol |
| GA_UTIL_KANTOR, GA_KOMUNIKASI, GA_ATK, GA_PERJALANAN, GA_PROFESIONAL, GA_IZIN, GA_TI | beban umum tunai yang diisi (K-45); tujuh akun GA lain nol |
| JASA_MANAJEMEN | alokasi biaya bersama (K-45) |
| AMORT_PREPAID | K-65 |
| PENY, PENY_ROU | penyusutan register dan aset hak guna, semua tujuan (K-62, K-64) |
| BUNGA_BANK, BUNGA_SEWA | K-70, K-71, K-64 |
| PDPT_BUNGA, LAIN_LAIN | input bulanan; kredit |
| LABA_JUAL_ASET | laba pelepasan aset (K-63); kredit bila laba |
| PROVISI_BEBAN | K-67 |
| PAJAK_KINI, PAJAK_TANGGUHAN | K-83, K-85 (manfaat = kredit) |
| PPH_FINAL, SELISIH_KURS, DERIVATIF_LR | nol |
| HPP | **hanya** pemakaian bahan dalam Rp (K-24, K-27): bahan katering + buku dan seragam = pemakaian × harga rata-rata; debit; **tanpa** gas katering, upah, honor, overhead, dan beban menganggur, walaupun nama akunnya beban pokok. Pemeriksaan silang: isinya = saldo pembuka PERS_BAHAN + jumlah pembelian bahan (K-26) sejak Januari − saldo PERS_BAHAN akhir bulan itu. |
| KAPITALISASI_BUNGA | nol (K-17); pengurang beban bunga untuk bunga yang dikapitalisasi, kredit bila berisi; BUNGA_BANK tetap mencatat bunga penuh |
| PPH25, PPN_MASUK | akun aset tanpa saldo sendiri: jumlah PPh 25 dibayar sejak Januari (tanpa PPh 29) dan jumlah PPN masukan (nol); debit |
| UTANG_PPH | − (utang PPh bertanda K-84 + saldo akun PPH25) |
| UTANG_PPN | − (saldo PPN bertanda + saldo akun PPN_MASUK) = nol |
| UM_JUAL | − saldo uang pangkal diterima di muka, kedua golongan (K-18) |
| PERS_BAHAN | saldo persediaan kedua bahan (K-27) |
| akun neraca lain | saldo neraca pos itu (aset debit; CKPN, AKUM, liabilitas, dan ekuitas kredit) |
| semua akun K17_* serta K5_JAMINAN, K5_UTANG_PUNGUT, K5_ASET_KONTRAK, K5_INSENTIF_TANGGUH, K5_ASET_SEWA_GL, K5_PROP_INV | nol (K-17, K-19) |

### O.3 Pos memo yang tidak memengaruhi laporan

Pos berikut adalah memo, rasio, cek, atau penjumlah ulang. Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo engine:** okupansi per jenis, porsi ditolak, tarif neto dan pendapatan per unit, margin per jenis, biaya per unit tersedia dan terisi, bagian variabel beban pokok, kebutuhan pekerja dan jam orang tersedia, serta semua cek engine.

**Memo lapis khusus:** retensi; porsi ditolak; SPP bruto dan SPP efektif per siswa; jam guru dibutuhkan (jumlah rombongan × jam pelajaran); guru setara penuh waktu (seluruh kelompok LANGSUNG, termasuk pengasuh) dan siswa per guru; biaya guru per kursi (= upah langsung jenis kursi kelas, K-33, ÷ kursi tersedia; honor jam lebih tidak ditambahkan lagi); margin kegiatan per siswa; pendapatan per kursi dan per siswa per tahun; margin per kursi tersedia per tahun; penyusutan per kursi; pendapatan uang pangkal diakui (= jumlah uang pangkal yang diperhitungkan, bukan bagian uang pangkal di pendapatan kursi); pendapatan kegiatan dan asrama; beban kegiatan (bahan + honor pelatih tanpa indeks upah); uang pangkal diterima di muka; piutang SPP (= seluruh piutang usaha); dan pos berlabel penyusutan gedung (isinya nilai buku seluruh aset tetap).

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai: kuota penerimaan resmi, siswa menurut sistem akademik, siswa lunas, siswa menunggak, dan jam mengajar tercatat.
Peta GL dan saldo GL aktual (L1.16.MAP_GL, L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L3.OPS51.KUOTA_PPDB, L3.OPS51.SISWA_SISTEM, L3.OPS51.SISWA_LUNAS, L3.OPS51.SISWA_MENUNGGAK, L3.OPS51.JAM_MENGAJAR_CATAT, dan pembanding beban pokok di K-36.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota).

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| jenis kapasitas `t` | E5 | `kursi kelas` (atribut `L2.E5.BASIS_UPAH=BORONG`), `tempat tidur asrama` (`BULANAN`) | K-10, K-20 sampai K-23a, K-29a sampai K-34 |
| golongan `c` | E5 | `siswa reguler`, `siswa beasiswa` | kanal lapis umum; K-10 sampai K-18, K-21, K-80, K-90 |
| kegiatan `q` | E5 | `ekstrakurikuler`, `katering`, `buku dan seragam` | K-15, K-23, K-24, K-28, K-52 |
| bahan `m` | E5 | `bahan katering`, `buku dan seragam` | K-24 sampai K-27; bahan `buku dan seragam` bernama sama dengan lininya |
| energi `j` | E5 | `gas` | K-28 |
| pool `g` | E5 | `SDM tidak langsung`, `staf operasi`, `penyusutan aset operasi`, `listrik fasilitas`, `air dan utilitas`, `pemeliharaan peralatan`, `pemeliharaan bangunan`, `kebersihan dan keamanan`, `keselamatan dan mutu`, `asuransi operasi` (**sepuluh, berurutan** seperti tabel K-29) | K-29 sampai K-32 |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | K-50 |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | K-62, K-64 |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | `gedung sekolah dan asrama`, `perlengkapan kelas dan laboratorium`, `ruang kelas tambahan` (ketiganya `PABRIK`), `kendaraan operasional` (`JUAL`; dilepas Maret), `peralatan kantor` (`UMUM`); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `bus antar jemput sewa`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E5.UNIT_TIPE, L2.E5.KANAL, L2.E5.LAYANAN, L2.E5.BAHAN, L2.E5.JENIS_ENERGI, L2.E5.POOL, L3.OPS51.UNIT_TIPE, L3.OPS51.KANAL, L3.OPS51.LAYANAN, L3.OPS51.BAHAN, L1.10.DEPT, L1.10.TUJUAN, L1.18.ENTITAS.

Hal yang berlaku untuk tabel di atas:
- Nama jenis kapasitas, kegiatan, dan bahan dirujuk langsung oleh lapis khusus, jadi wajib persis. Nama golongan tidak dirujuk.
- Urutan pool menentukan isi dan basis alokasinya; nama pool boleh lain.
- Isian teks lain: status `BP`; tujuan aset, tanggal perolehan, bulan siap, bulan lepas, dan mulai sewa (`YYYY-MM`).

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol); semuanya tidak nol pada masukan ini: jumlah permintaan per jenis, kapasitas per jenis, kursi per rombongan, tahun studi, hari jual per jenis, stok lalu + pembelian per bahan (K-27), serta jumlah jam alat dan jumlah unit terisi (K-29a, K-32). Bila jumlah basis suatu pool nol, nilai pool itu (variabel + tetap terserap) menjadi beban kapasitas menganggur; tidak terjadi di sini.

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan); semuanya tidak nol pada masukan ini: okupansi normal (0,9), jumlah jam orang kedua jenis (K-33), hari kalender, umur aset, masa sewa, dan masa uang pangkal pada bulan ada penerimaan. Tarif kursi per golongan juga pembagi tanpa penjaga untuk pos memo bagian SPP (O.1).

Golongan `siswa beasiswa` tidak punya siswa baru di Maret (pendaftar 0): uang pangkal diterima nol, tetapi cicilan penerimaan Januari dan Februari tetap diperhitungkan (K-18).
