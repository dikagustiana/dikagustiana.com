# CATATAN PENULIS KEBIJAKAN: PRD-22 (engine E2)

Status: usulan. Penulis membaca rumus registry, `masukan/`, dan `CATATAN-PAKET.md`; mesin hitung tidak dijalankan. `tertutup/cek_operasi.py` adalah hitung kasar alur unit, jam, utilisasi, dan shift dari masukan menurut KEBIJAKAN (bukan mesin), dipakai untuk memastikan cabang dan mutasi mengubah angka. Hasilnya cocok dengan angka di CATATAN-PAKET: utilisasi curing 78,9% (Jan), 91,1% (Feb), 101,9% (Mar); satu shift curing terbuka hanya di Maret.

## 1. Keraguan dan kemungkinan celah registry

1. **Harga jual terikat bahan** (`L3.PRD22.HARGA_JUAL_BAHAN`). Label input "porsi perubahan harga bahan diteruskan", tetapi rumusnya mengalikan porsi itu ke **seluruh** biaya bahan standar per unit, bukan ke perubahannya terhadap harga dasar. Dengan porsi 0,9 (ban baru), 10% biaya bahan tidak pernah masuk harga, berapa pun harga bahannya. Kebijakan K-10a menulis rumus apa adanya.
2. **Biaya bahan standar untuk harga jual** memakai angka resep mentah (tanpa selisih pemakaian, rework, atau reject) dan harga beli bulan itu (harga landed × skenario), bukan harga rata-rata persediaan. Jasa subkon dan kemasan ikut. Masuk akal sebagai klausul eskalasi, tetapi beda dengan biaya yang dibebankan ke persediaan (K-27).
3. **Jasa subkon lewat persediaan bahan** (celah 3 CATATAN-PAKET): ikut utang usaha bahan dan PPN masukan, tanpa hari stok, basis BAGUS (dibayar per unit bagus akhir, bukan per unit yang dikirim ke subkon). Reject sesudah proses subkon tidak menambah jasa yang dibayar.
4. **Basis PROSES** memakai unit **keluar** pelapisan (sesudah reject 1%), jadi cat yang menempel pada barang reject di pelapisan tidak dihitung kecuali lewat selisih pemakaian. Rumus apa adanya.
5. **Pool 1 (SDM tidak langsung) bersifat SEMI tetapi porsi variabelnya kosong** di masukan, sehingga seluruhnya tetap dan ikut faktor serap; di Januari sebagian menjadi beban kapasitas menganggur. Pilihan data, bukan salah rumus; ditulis jelas di K-30.
6. **Pembagi tanpa penjaga**: kapasitas normal (`FAKTOR_SERAP`), jumlah jam orang semua produk (`UPAH_PRODUK`), hasil kali (1 − reject) (`INPUT_RANTAI`), jumlah biaya produksi (`VARIANS_P`, hanya berarti di bulan aktual), dan volume produksi di memo `HPP_VAR`. Tidak nol di masukan ini.
7. **Biaya shift ke produk menurut jam mesin di stasiun itu**, sedangkan sisa upah langsung menurut jam orang semua stasiun. Dua basis berbeda dalam satu pos upah langsung; ditulis apa adanya (K-33).
8. **Aset hak guna dihitung ulang tiap bulan dari pembayaran sewa bulan itu** (T-06 mesin). Bila pembayaran berubah, penyusutan aset hak guna ikut berubah. Di masukan pembayaran sama (20 juta Feb dan Mar), jadi aman; K-64 menyebutnya.
9. **Saldo pembuka biaya dibayar di muka** diamortisasi dengan masa manfaat pembayaran baru (12 bulan) karena sisa masa saldo awal kosong. Asumsi data.
10. Catatan registry lain yang sudah tercatat di CATATAN-PAKET dan tetap terbuka: kapasitas per jam satu angka per stasiun untuk produk berbeda (memo), label bauran kanal, garansi ban tidak ditautkan dari lapis khusus, cek pembanding aktual lapis khusus tidak menjaga status bulan.
11. **Penjualan afal tidak terkena skenario harga** dan harganya tidak diindeks. Afal dihitung dari reject semua stasiun yang dilewati, termasuk inspeksi.

## 2. Kalimat lapis umum yang diubah

22 nomor bertanda †: K-01, K-07, K-08, K-44, K-45, K-52, K-56, K-58, K-64, K-65, K-66, K-80, K-81, K-82, K-84, K-85, K-90, K-91, K-95, K-96, K-102, K-103.
- K-82, K-84, K-85, K-95, K-96, K-102, K-103: saldo PPN dan utang PPh bertanda di liabilitas modal kerja, pajak tangguhan bertanda di jumlah aset (dicocokkan ke `L1.15.MK_ASET`, `MK_LIAB`, `TOTAL_ASET`, `TOTAL_LIAB` paket ini).
- K-44, K-80, K-81, K-90: biaya retur dan "produk KW" diganti beban penjualan khusus engine (kosong) dan penjualan afal. K-81, K-66: overhead tunai termasuk bagian mengikuti kegiatan. K-91: jasa subkon.
- K-52, K-56, K-58: biaya shift tambahan masuk upah harian LANGSUNG; tarif borongan khusus produk.
- K-45: rujukan amortisasi biaya dibayar di muka K-63 dikoreksi ke K-65. K-65: aturan sisa masa saldo awal.
- K-40: hanya ditambah "semua produk" (tanpa †). K-09, K-50, K-55: hanya penanda dihapus.
- Tidak diubah: K-02 sampai K-06, K-09, K-40 sampai K-43, K-50, K-51, K-53 sampai K-55, K-57, K-60 sampai K-63, K-67, K-68, K-70 sampai K-72, K-83, K-86, K-87, K-92 sampai K-94, K-100, K-101, K-104.

## 3. Blok engine

- **Shift tambahan: ada** (K-22a). Hanya curing yang punya shift cadangan (1); shift terbuka di Maret (kekurangan ±0,04 shift, dibulatkan ke 1).
- **Tarif pool mengikuti kegiatan: ada** untuk listrik, air dan utilitas, pemeliharaan mesin (K-29a), per jam mesin.
- Hidup: rute, reject per stasiun, tiga basis pakai bahan, rework, harga landed, harga jual terikat bahan, setup, tiga basis upah, sepuluh pool, faktor serap, WIP hari, rata-rata tertimbang bahan dan barang jadi, penjualan afal, potongan, klaim, retur.
- Netral (K-17): rabat dan retur terutang, hak pengembalian, garansi, royalti, PPnBM, cukai dan pita, PPN hasil tembakau, penurunan nilai dan usang, kapitalisasi pengembangan, penghapusan barang jadi, tarif borongan khusus produk, harga USD, penjualan internal, beban penjualan khusus engine.

## 4. Cabang tak teruji oleh masukan ini

- Batas shift cadangan mengikat (shift dibutuhkan > cadangan); stasiun lain tanpa cadangan; jam satu shift nol.
- Rute: reject dan jam di stasiun yang tidak dilewati kosong, sehingga penanda rute hanya mengubah unit masuk/keluar stasiun (pos rinci), tidak ada angka laporan.
- Tarif borongan khusus produk; basis upah kosong.
- Pool dengan jumlah basis nol (seluruh pool ke beban menganggur); jumlah jam mesin nol pada bagian mengikuti kegiatan.
- Penjaga harga rata-rata bahan (jasa subkon tanpa stok awal tetap punya pembelian) dan biaya per unit barang jadi; pembelian bahan dan volume produksi pada batas nol (tidak diperiksa satu per satu); harga landed dengan susut 100%.
- Afkir dan penghapusan barang jadi; varians produksi (bulan aktual); semua blok K-17.
- Lapis umum: skenario L1.17, kurs dan valas, derivatif, kas dibatasi, uang muka, talangan, provisi, pengukuran kembali imbalan kerja, setoran modal, rugi fiskal awal, PPh 29, PPh tahun berjalan pada batas nol, pelunasan revolver (saldo revolver awal nol sampai Maret) dan batas plafon, bonus (bulan bayar Desember di luar horizon), lembur kelompok STAF_PABRIK, JUAL, UMUM, batas BPJS JHT/JKK/JKM, beban umum selain sewa kantor, jasa profesional, dan ATK, alokasi biaya bersama antarentitas, cadangan kerugian kanal daring.
- Semua cek pembanding aktual.

## 5. Mutasi

24 mutasi di `tertutup/MUTASI.csv` (format PRD-01). Semua `lama` ada di rumus dan rumus hasil mutasi terbaca parser `mesin/rumus.py` (`periksa_penulis.py`). Uji tangkap belum dijalankan (butuh kunci). `uji_mutasi_kunci.py` membaca `PRD-22/MUTASI.csv`, jadi mandor perlu menyalinnya dari `tertutup/` saat uji.

Tiap mutasi dipilih supaya mengubah angka pada masukan yang ada (diperiksa dengan `cek_operasi.py` dan data masukan): shift dan faktor serap teruji karena Maret membuka shift dan utilisasi penentu Februari–Maret di atas normal; dengan jam termasuk shift, utilisasi penentu Maret turun ke ±0,74 (< 0,85), sehingga beban menganggur Maret muncul.

**Hanya tertangkap kunci rinci:**
- "rute diabaikan: produk masuk semua stasiun" (unit masuk dan keluar stasiun; jam, energi, reject, dan resep cat di sel itu kosong, jadi laporan tidak berubah).

**Pasti tertangkap kunci rinci, laporan bergantung pada besarnya pergeseran persediaan antarproduk:**
- "biaya shift per produk menurut jam orang" (hanya Maret; jumlah upah langsung tetap);
- "sisa upah langsung dibagi menurut jam mesin" (jumlah upah langsung tetap).

**Bergantung pada bulan:** "target stok bahan memakai bulan berjalan" tidak mengubah Maret (bulan berikut = bulan itu); "biaya shift tanpa indeks upah", "shift tidak dibulatkan", dan "biaya shift tidak dibayar lewat upah" hanya mengubah Maret dan sesudahnya.

## 6. Catatan alat

- `tertutup/bangun_kebijakan.py`: menyusun KEBIJAKAN.md dari `KEBIJAKAN-kerangka-asli.md` (salinan kerangka penyiap) + `bagian_BE.md` + `bagian_OP.md`; 45 penggantian, tiap penggantian diperiksa kena tepat sekali.
- `tertutup/periksa_penulis.py`: 246 id di baris Input ada di DAFTAR-INPUT; 5 id saldo awal ada di POS-SALDO; semua 147 input engine dan lapis khusus disebut (baris DIMENSI disebut di bagian P); 87 nomor K tanpa rujukan yatim; POS-RINCI 40 baris cocok registry; tidak ada penanda atau nama fungsi rumus di dokumen.
- Registry, paket, `masukan/`, mesin, dan `alat/` tidak diubah. Potongan rumus hanya ada di `tertutup/`.

## Revisi 11

Jenis paket `tb`; tahap a tidak menyentuh registry paket ini, tahap b menambah akun TB.
- K-nn: tidak ada yang berubah. Susunan rumus biaya produksi berubah (biaya konversi kini baris sendiri), nilainya sama, jadi K-34 dibiarkan.
- Diubah: bagian O, bagian pendek baru "Isi akun TB laba rugi (tambahan revisi 11)" di akhir bagian O (lewat `bagian_OP.md`, lalu dirakit ulang). Akun BIAYA_DISERAP dan KAPITALISASI_BIAYA didefinisikan, hubungan kontrol TB ditulis.
- Rakitan: sebelum disunting, `bangun_kebijakan.py` menghasilkan KEBIJAKAN lama byte demi byte. Perakit hanya membaca `tertutup/` paket ini, jadi tidak ada bahan paket lain yang perlu dibekukan. Dokumen lama: `KEBIJAKAN-sebelum-revisi11.md`.
- `POS-RINCI.csv` tidak diubah; 40 id masih hidup.
- `MUTASI.csv` (hanya di `tertutup/`): baris lama tetap, semua potongannya masih ada tepat satu kali; ditambah satu, "energi proses tidak ikut biaya konversi diserap". Karena biaya produksi membaca baris itu, mutasi ini mengubah akun BIAYA_DISERAP dan juga persediaan serta beban pokok. Belum diuji dengan mesin.
- `periksa_rev11.py`: semua sel lama sama sebelum dan sesudah revisi; 33 dari 33 pemeriksaan akun dan hubungan kontrol cocok (11 per bulan, tiga bulan). Sisa jumlah akun laba rugi = IDLE.
- Keraguan: (1) IDLE masih tanpa akun lawan, menunggu keputusan pemilik; (2) lawan varians produksi di bulan aktual belum teruji, semua bulan berstatus BP; (3) kapitalisasi pengembangan kosong, jadi akun KAPITALISASI_BIAYA hanya teruji pada nilai nol.
