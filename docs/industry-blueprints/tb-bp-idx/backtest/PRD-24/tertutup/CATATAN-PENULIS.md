# CATATAN PENULIS KEBIJAKAN: PRD-24 (engine E2)

Status: usulan. Penulis membaca rumus registry, `masukan/`, dan `CATATAN-PAKET.md`; mesin hitung tidak dijalankan. Registry L1, L2-E2, L2-IF, akun TB, dan BP-SKEMA paket ini identik byte per byte dengan PRD-22, dan himpunan id input L1 di `masukan/` juga sama, jadi kalimat lapis umum dan uraian engine mengikuti KEBIJAKAN PRD-22 (264/264 pos laporan dan 659/660 pos rinci cocok di back test-nya); yang ditulis ulang adalah lapis khusus PRD-24, blok yang kini hidup (penghapusan barang jadi), dan pelajaran gelombang 1 (definisi pos rinci, isi akun TB laba rugi, upah harian engine tanpa biaya shift).

`tertutup/cek_operasi.py` menghitung ulang dari masukan menurut KEBIJAKAN: volume jual, unit dihapus, volume produksi, unit masuk stasiun, input produksi, resep (termasuk siklus EO), utilisasi, shift, dan harga bahan; lalu membandingkannya dengan keluaran mesin lama di `/tmp/p24` (boleh untuk penulis): **0 beda**. Angka pokok: utilisasi lini celup 72,4% (Jan), 105,5% (Feb), 97,3% (Mar); satu shift cadangan lini celup terbuka hanya di Februari (kekurangan 0,11 shift, dibulatkan ke 1); faktor serap Januari 0,852, Februari–Maret 1. Isi akun TB laba rugi di bagian O.2 dicocokkan dengan `/tmp/p24/tb_akhir.csv` untuk HPP, ENERGI, OVH_LISTRIK, UPAH_HARIAN, PENJUALAN, AFKIR, PENY, GAJI_POKOK, LABA_JUAL_ASET, KLAIM (Januari dan Maret, kumulatif): semua cocok.

## 1. Keraguan dan kemungkinan celah registry

1. **Jasa sterilisasi EO lewat persediaan bahan dengan basis BAGUS** (celah 3 CATATAN-PAKET). Biaya EO = volume produksi bagus × 1/1.200 siklus × 15,5 juta. Jumlah siklus pecahan (tidak dibulatkan ke siklus utuh), dan box yang sudah disterilkan lalu ditolak di inspeksi (1%) tidak menambah biaya EO. EO ikut DPO bahan, PPN masukan, dan selisih pemakaian (kosong). Rumus apa adanya.
2. **Hari karantina menambah hari barang dalam proses dalam rupiah, tetapi tidak dalam unit** (`HARI_BDP_TOTAL`). Unit bagus bulan itu langsung masuk stok barang jadi (K-23), sedangkan bagian rupiahnya (7 hari untuk produk steril) tertahan di WIP. Biaya per box barang jadi bulan itu jadi lebih rendah dan naik lagi bulan berikut. Konsisten dengan engine (WIP tidak dilacak dalam unit), tetapi bisa mengejutkan pembaca.
3. **Penghapusan barang jadi** (`UNIT_HAPUS`) dihitung dari stok **awal** bulan, diganti produksi bulan itu, dan dinilai dengan biaya rata-rata bulan itu (termasuk produksi baru), bukan biaya stok awal. Afkir masuk beban pokok dan juga dihitung ulang di memo kerugian produksi abnormal dan biaya mutu per box. Label akun "afkir dan kedaluwarsa" dipakai untuk rusak/usang.
4. **Klaim dihitung dari pendapatan kotor, retur dari pendapatan kotor − potongan** (rumus engine). Asimetri ini hanya terasa di sarung tangan ke rumah sakit dan klinik (satu-satunya sel klaim). Ditulis tegas di K-12 dan K-13.
5. **SKU tertahan izin edar = penjualan hilang.** Target stok barang jadi memakai volume bulan berikut **sesudah** tertahan, jadi stok tidak dibangun untuk SKU yang ditahan. Skenario volume dikalikan sesudah porsi tertahan.
6. **Shift Februari dibayar, tetapi faktor serap tetap memakai jam shift dasar** (105,5% → faktor serap 1). Bila jam shift ikut dihitung, utilisasi lini celup turun ke 70,3% dan stasiun penentu pindah ke potong dan lipat kasa (85,4%), faktor serap tetap 1. Jadi rancangan ini tidak mengubah laporan di masukan ini.
7. **Pool 1 (SDM tidak langsung) bersifat SEMI tetapi porsi variabelnya kosong**, sehingga seluruhnya tetap dan ikut faktor serap (Januari sebagian menjadi beban kapasitas menganggur). Pilihan data.
8. **Pembagi tanpa penjaga**: kapasitas normal (`FAKTOR_SERAP`), jumlah jam orang semua produk (`UPAH_PRODUK`), hasil kali (1 − reject) (`INPUT_RANTAI`), jumlah biaya produksi (`VARIANS_P`, hanya bulan aktual), dan volume produksi di memo `HPP_VAR`. Tidak nol di masukan ini.
9. **Isian berperiode menimpa `*`** (harga sarung tangan ekspor Maret 43.500). Ini konvensi mesin (MESIN.md), bukan rumus; ditulis di K-10a dan P(a) supaya penyusun kunci tidak menjumlah dua baris.
10. **Biaya shift ke produk menurut jam mesin di stasiun itu**, sisa upah langsung menurut jam orang semua stasiun. Karena lini celup hanya dilewati sarung tangan, seluruh biaya shift Februari jatuh ke sarung tangan.
11. Celah yang tetap terbuka menurut CATATAN-PAKET: `KAP_JAM_L3` tidak menghitung shift cadangan (memo), cek pembanding aktual L3 tidak menjaga status bulan (`CEK_JAM_LINI` bahkan tanpa catatan), `KELOMPOK_GL` atribut akun GL bulan aktual, `HARGA_RATA` bagi nol bila bahan tanpa stok awal dan tanpa pembelian (aman: EO dibeli tiap bulan). Borongan hanya di inspeksi dan kemas (keputusan pemilik).
12. **TB laba rugi mencatat biaya pabrik dua kali** (menurut sifat dan lewat HPP/IDLE/AFKIR), seperti dicatat MESIN.md §6. Bagian O.2 menyebutnya supaya penyusun kunci tidak mencocokkan TB dengan laba rugi laporan.
13. `CATATAN-PAKET` menulis `DAFTAR-INPUT.csv` belum memuat `L2.E2.TIDAK_LEWAT`; berkas yang ada sekarang sudah memuatnya.

## 2. Kalimat lapis umum yang diubah

22 nomor bertanda †, sama dengan PRD-22 karena registry L1 dan antarmuka identik: K-01, K-07, K-08, K-44, K-45, K-52, K-56, K-58, K-64, K-65, K-66, K-80, K-81, K-82, K-84, K-85, K-90, K-91, K-95, K-96, K-102, K-103.
- K-82, K-84, K-85, K-95, K-96, K-102, K-103: saldo PPN dan utang PPh bertanda di liabilitas modal kerja, pajak tangguhan bertanda di jumlah aset.
- K-44, K-80, K-81, K-90: biaya retur dan "produk KW" diganti beban penjualan khusus engine (kosong) dan penjualan afal. K-81, K-66: overhead tunai termasuk bagian mengikuti kegiatan. K-81, K-91: jasa sterilisasi EO.
- K-52, K-56, K-58: biaya shift tambahan masuk upah harian LANGSUNG; **K-52 kini menyebut tegas** bahwa penjumlahan terjadi di angka antarmuka, bukan di baris engine (pelajaran selisih PRD-22).
- K-01 (box), K-07 (harga jual per box tidak diindeks; tanpa premi konversi), K-08 (SKEN_VOL sesudah SKU tertahan; SKEN_BAHAN tidak menyentuh harga jual), K-64 (sewa gudang karantina dan barang jadi), K-45 (rujukan K-65), K-65 (sisa masa saldo awal).
- K-40: hanya ditambah "semua produk" (tanpa †). K-09, K-50, K-55: hanya penanda dihapus.

## 3. Blok engine

- **Shift tambahan: ada** (K-22a). Hanya lini celup (cadangan 1, biaya dasar 75 juta); terbuka di Februari, 75 juta × 1,065 = 79,875 juta.
- **Tarif pool mengikuti kegiatan: ada** untuk listrik (15.000), air dan utilitas (3.000), pemeliharaan mesin (8.000) per jam mesin (K-29a).
- Hidup: rute (14 sel), reject per stasiun, basis pakai MASUK dan BAGUS, harga landed, harga per produk × kanal, setup, tiga basis upah, sepuluh pool, faktor serap, WIP hari (proses + karantina), rata-rata tertimbang bahan dan barang jadi, **penghapusan barang jadi dan afkir**, penjualan afal, potongan, klaim, retur.
- Netral (K-17): rabat dan retur terutang, hak pengembalian, garansi, royalti, PPnBM, cukai dan pita, PPN hasil tembakau, penurunan nilai dan usang, kapitalisasi pengembangan, rework, basis PROSES dan stasiun titik pakai, tarif borongan khusus produk, harga USD, penjualan internal, beban penjualan khusus engine.

## 4. Cabang tak teruji oleh masukan ini

- Shift: batas shift cadangan mengikat (kekurangan > cadangan); stasiun lain tanpa cadangan; jam satu shift nol; shift lebih dari satu.
- Rute: reject, jam, dan energi di stasiun yang tidak dilewati kosong, sehingga penanda rute hanya mengubah unit masuk/keluar stasiun (pos rinci) dan memo, bukan angka laporan.
- Basis pakai PROSES dan stasiun titik pakai; porsi rework; basis pakai kosong atau lain; tarif borongan khusus produk; basis upah kosong.
- Pool dengan jumlah basis nol (seluruh pool ke beban menganggur); jumlah jam mesin nol pada bagian mengikuti kegiatan; jam mesin stasiun nol pada biaya shift.
- Penjaga harga rata-rata bahan (EO tanpa stok awal tetap punya pembelian tiap bulan) dan biaya per box barang jadi; pembelian bahan dan volume produksi pada batas nol (tidak diperiksa satu per satu); harga landed dengan susut 100%.
- Teruji: penjaga siklus EO per box bernilai nol untuk tiga produk tidak steril; isian berperiode menimpa `*`; penghapusan dan afkir; utilisasi di bawah dan di atas normal.
- Varians produksi (bulan aktual); semua blok K-17; skenario L1.17.
- Lapis umum: kurs dan valas, derivatif, kas dibatasi, uang muka, talangan, provisi, pengukuran kembali imbalan kerja, setoran modal, rugi fiskal awal, PPh 29, PPh tahun berjalan pada batas nol, saldo PPN lebih bayar (saldo PPN positif tiap bulan), pelunasan revolver (revolver baru ditarik Maret) dan batas plafon, pembayaran bonus (bulan bonus Desember, di luar horizon), lembur kelompok STAF_PABRIK, JUAL, UMUM, batas JHT/JKK/JKM (kosong), beban umum selain sewa kantor, jasa profesional, dan ATK, alokasi biaya bersama antarentitas, pajak tangguhan.
- Semua cek pembanding aktual L3.

## 5. Mutasi

25 mutasi di `tertutup/MUTASI.csv` (format PRD-01). Semua `lama` ada di rumus dan rumus hasil mutasi terbaca parser `mesin/rumus.py` (`periksa_penulis.py`). Uji tangkap belum dijalankan (butuh kunci). `uji_mutasi_kunci.py` membaca `PRD-24/MUTASI.csv`, jadi mandor perlu menyalinnya dari `tertutup/` saat uji.

Dari pola PRD-22 dibuang lima mutasi yang tidak mengubah angka di masukan ini (biaya shift per produk menurut jam orang: lini celup hanya dilewati sarung tangan; basis PROSES dan rework: tidak dipakai; dua mutasi harga jual terikat bahan: baris tidak ada). Ditambah enam mutasi lapis khusus dan blok yang kini hidup: SKU tertahan diabaikan, siklus EO tanpa palet per siklus, hari karantina diabaikan, penghapusan dari target stok, unit dihapus tidak diganti produksi, klaim dari pendapatan setelah potongan.

**Hanya tertangkap kunci rinci:**
- "rute diabaikan: produk masuk semua stasiun" (unit masuk dan keluar stasiun; jam, energi, dan reject di sel itu kosong);
- "faktor serap memakai jam termasuk shift tambahan" (hanya utilisasi penentu Februari berubah, 105,5% → 85,4%; faktor serap tetap 1; lihat keraguan 6).

**Pasti tertangkap kunci rinci, laporan bergantung pada besarnya pergeseran persediaan antarproduk:**
- "sisa upah langsung dibagi menurut jam mesin" (jumlah upah langsung tetap).

**Bergantung pada bulan atau produk:** mutasi shift ("tidak dibulatkan", "tanpa indeks upah", "tidak dibayar lewat upah") hanya mengubah Februari dan sesudahnya; "target stok bahan memakai bulan berjalan" tidak mengubah Maret; "siklus EO" hanya produk steril; "hari karantina" hanya sarung tangan dan produk steril; "klaim setelah potongan" hanya sarung tangan ke rumah sakit dan klinik (selisih kecil: 2% dari klaim, ±62 ribu di Januari); "SKU tertahan" mengubah masker tiap bulan dan produk steril Januari–Februari.

## 6. Catatan alat

- `tertutup/bangun_kebijakan.py`: menyusun KEBIJAKAN.md dari `KEBIJAKAN-kerangka-asli.md` (salinan kerangka penyiap) + `bagian_BE.md` + `bagian_OP.md`; 45 penggantian, tiap penggantian diperiksa kena tepat sekali.
- `tertutup/periksa_penulis.py`: 252 id di baris Input ada di DAFTAR-INPUT; 5 id saldo awal ada di POS-SALDO; semua 153 input engine dan lapis khusus disebut (baris DIMENSI disebut di bagian P); 87 nomor K tanpa rujukan yatim; POS-RINCI 40 baris cocok registry; tidak ada penanda atau nama fungsi rumus di dokumen.
- `tertutup/cek_operasi.py`: hitung kasar alur dari masukan, dibandingkan dengan `/tmp/p24` (0 beda).
- Registry, paket, `masukan/`, mesin, dan `alat/` tidak diubah. Potongan rumus hanya ada di `tertutup/`.

## Revisi 11

Jenis paket `tb`; tahap a tidak menyentuh registry paket ini, tahap b menambah akun TB.
- K-nn: tidak ada yang berubah. Susunan rumus biaya produksi berubah (biaya konversi kini baris sendiri), nilainya sama, jadi K-34 dibiarkan.
- Diubah: bagian O.2 (lewat `bagian_OP.md`, lalu dirakit ulang). Akun BIAYA_DISERAP dan KAPITALISASI_BIAYA didefinisikan, hubungan kontrol TB ditulis.
- Bagian 1 butir 12 (biaya pabrik tercatat dua kali di TB) tidak berlaku lagi untuk biaya konversi; yang tersisa hanya IDLE.
- Rakitan: sebelum disunting, `bangun_kebijakan.py` menghasilkan KEBIJAKAN lama byte demi byte. Perakit hanya membaca `tertutup/` paket ini, jadi tidak ada bahan paket lain yang perlu dibekukan. Dokumen lama: `KEBIJAKAN-sebelum-revisi11.md`.
- `POS-RINCI.csv` tidak diubah; 40 id masih hidup.
- `MUTASI.csv` (hanya di `tertutup/`): baris lama tetap, semua potongannya masih ada tepat satu kali; ditambah satu, "energi proses tidak ikut biaya konversi diserap". Karena biaya produksi membaca baris itu, mutasi ini mengubah akun BIAYA_DISERAP dan juga persediaan serta beban pokok. Belum diuji dengan mesin.
- `periksa_rev11.py`: semua sel lama sama sebelum dan sesudah revisi; 33 dari 33 pemeriksaan akun dan hubungan kontrol cocok (11 per bulan, tiga bulan). Sisa jumlah akun laba rugi = IDLE.
- Keraguan: (1) IDLE masih tanpa akun lawan, menunggu keputusan pemilik; (2) lawan varians produksi di bulan aktual belum teruji, semua bulan berstatus BP; (3) kapitalisasi pengembangan kosong, jadi akun KAPITALISASI_BIAYA hanya teruji pada nilai nol.
