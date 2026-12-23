# CATATAN PENULIS KEBIJAKAN: PRD-25 (engine E2)

Status: usulan. Penulis membaca rumus registry, `masukan/`, dan `CATATAN-PAKET.md`; mesin hitung tidak dijalankan. Registry L1, E2, dan IF paket ini sama persis dengan PRD-22 (diff kosong), sehingga bagian A, F–N dan kerangka B–E mengikuti PRD-22 (kunci 264/264, rinci 659/660) dengan penyesuaian untuk lapis khusus PRD-25 dan pelajaran gelombang 1.

`tertutup/cek_operasi.py` menghitung kasar alur unit, penghapusan, jam, shift, resep, pemakaian, harga landed, pembelian, harga rata-rata, saldo bahan, dan afal dari masukan menurut KEBIJAKAN (bukan mesin), lalu membandingkannya dengan keluaran mesin lama `/tmp/p25/hasil.csv` (dibolehkan untuk penulis): **354 angka cocok, 0 beda**. Upah jam dan borongan Januari juga dicocokkan tangan (49.218.121). Isi akun TB laba rugi (kumulatif, tanda) dicocokkan dengan `/tmp/p25/tb_akhir.csv`. Utilisasi filling 80,9% / 105,4% / 99,7%; satu shift filling terbuka hanya di Februari (kekurangan 0,108 shift, dibulatkan ke 1); beban menganggur hanya Januari.

## 1. Keraguan dan kemungkinan celah registry

1. **Dua angka "upah harian dan borongan"** (pelajaran PRD-22). Baris engine (pos rinci) tidak memuat biaya shift; baris antarmuka ke lapis umum (akun UPAH_HARIAN, biaya SDM LANGSUNG, utang gaji) memuatnya. K-22a, K-33, K-38, K-52, dan O.3 kini menyebut keduanya dengan tegas. Februari: 58,4 juta (engine) lawan 122,3 juta (lapis umum).
2. **Harga landed berlabel Rp/kg** tetapi dipakai juga untuk kemasan primer, label, dan karton (satuan unit). Celah 2 CATATAN-PAKET (`HARGA_PO` hanya dimensi m, kemasan dalam unit setara). Kebijakan menyebut "Rp per satuan bahan".
3. **Berat batangan standar tidak terhubung ke resep noodle** (celah 3): resep noodle 0,09 kg per batangan lawan berat standar 0,085 kg; selisihnya (±5,9%) bertumpuk dengan reject plodding 2%, rework 4%, dan selisih pemakaian 1,5%. Kebijakan menulis rumus apa adanya (berat hanya memo).
4. **Basis klaim dan retur berbeda**: klaim dari pendapatan kotor, retur dari kotor − potongan; klaim tidak mengurangi dasar retur. Ditulis eksplisit di K-12/K-13.
5. **Penghapusan barang jadi**: unit dihapus = stok **awal** × persen, menambah volume produksi (diproduksi ulang), lalu dinilai dengan biaya rata-rata **bulan itu** (yang sudah memuat produksi bulan itu). Masuk akal untuk rata-rata tertimbang, tetapi berarti afkir ikut menanggung kenaikan biaya bulan berjalan.
6. **Rework** hanya mengurangi bahan berbasis MASUK (bulk, noodle, pewangi), tidak mengurangi unit, jam, energi, atau kemasan. Pilihan rumus, ditulis di K-25.
7. **Shift tambahan** tidak mengubah utilisasi dan faktor serap: Februari utilisasi penentu 105,4% (faktor serap 1) meskipun shift ketiga dibuka; dengan jam termasuk shift, penentu pindah ke plodding (91,4%), faktor serap tetap 1. Biaya shift dibagi ke produk menurut jam mesin di filling (sabun batangan tidak ikut), sisa upah langsung menurut jam orang semua stasiun.
8. **Pool 1 (SDM tidak langsung) bersifat SEMI tetapi porsi variabelnya kosong**, sehingga seluruhnya tetap dan ikut faktor serap; di Januari sebagian masuk beban kapasitas menganggur.
9. **Pembagi tanpa penjaga**: kapasitas normal (`FAKTOR_SERAP`), jumlah jam orang semua produk (`UPAH_PRODUK`), hasil kali (1 − reject) (`INPUT_RANTAI`), jumlah biaya produksi (`VARIANS_P`, hanya berarti di bulan aktual), dan volume produksi di memo `HPP_VAR`. Tidak nol di masukan ini.
10. `KAP_JAM_L3` satu angka per stasiun untuk produk berbeda (filling: botol 0,4 kg dan refill 0,8 kg); hanya menggerakkan memo kapasitas unit dan output per jam lini.
11. **Neraca saldo laba rugi** memuat biaya produksi dua kali (menurut sifat dan lewat HPP/AFKIR/IDLE), sesuai MESIN.md §6. Bagian O.2 memperingatkan bahwa angka laba rugi mengikuti bagian N.
12. Aset hak guna dihitung ulang dari pembayaran sewa bulan itu (T-06 mesin); aman karena pembayaran Februari dan Maret sama (12 juta).

## 2. Kalimat lapis umum yang diubah

22 nomor bertanda †, sama dengan PRD-22: K-01, K-07, K-08, K-44, K-45, K-52, K-56, K-58, K-64, K-65, K-66, K-80, K-81, K-82, K-84, K-85, K-90, K-91, K-95, K-96, K-102, K-103.
- Dibanding PRD-22: K-01 (satuan bahan kg/unit), K-07 dan K-08 (harga daftar langsung, tidak terikat harga bahan; skenario bahan tidak menggerakkan harga jual), K-52 (dua angka upah harian dibedakan), K-64 (gudang bahan kemasan, PABRIK), K-80/K-90 (tanpa kanal ekspor; semua kanal porsi PPN 1), K-81/K-91 (tanpa jasa subkon).
- Sisanya (K-82, K-84, K-85, K-95, K-96, K-102, K-103 saldo bertanda; K-44, K-45, K-56, K-58, K-65, K-66) mengikuti PRD-22 karena registry L1/IF sama.

## 3. Blok engine

- **Shift tambahan: ada** (K-22a), hanya filling dan capping (cadangan 1, 60 juta per shift sebelum indeks upah). Terbuka Februari.
- **Tarif pool mengikuti kegiatan: ada** untuk listrik, air dan utilitas, pemeliharaan mesin (K-29a), per jam mesin.
- Hidup: rute (5 sel tidak lewat), reject per stasiun, basis pakai MASUK dan BAGUS, rework, harga landed, resep bulk dari takaran/kelebihan isi/rendemen, karton dari pcs per karton, setup, basis upah JAM/BORONG/BULANAN, sepuluh pool, faktor serap, WIP hari, rata-rata tertimbang bahan dan barang jadi, **penghapusan barang jadi dan afkir**, penjualan afal, potongan, klaim, retur.
- Netral (K-17): rabat dan retur terutang, hak pengembalian, garansi, royalti, PPnBM, cukai dan pita, PPN hasil tembakau, penurunan nilai dan usang, kapitalisasi pengembangan, tarif borongan khusus produk, basis PROSES dan stasiun titik pakai, harga USD, penjualan internal, beban penjualan khusus engine.

## 4. Cabang tak teruji oleh masukan ini

- Shift: batas shift cadangan mengikat (shift dibutuhkan > cadangan); jam satu shift nol; lebih dari satu stasiun dengan cadangan.
- Rute: jam, energi, dan reject di sel tidak lewat memang kosong, jadi penanda rute hanya mengubah unit masuk/keluar stasiun (pos rinci).
- Basis pakai PROSES dan stasiun titik pakai; tarif borongan khusus produk; basis upah kosong.
- Resep karton dengan pcs per karton nol (penjaga); susut terima 100%. (Rendemen kosong **teruji**: sabun batangan, resep bulk 0.)
- Pool dengan jumlah basis nol; jumlah jam mesin nol pada bagian mengikuti kegiatan; jam mesin stasiun nol pada pembagian biaya shift.
- Penjaga harga rata-rata bahan (semua bahan punya stok awal) dan biaya per unit barang jadi; pembelian bahan dan volume produksi pada batas nol.
- Varians produksi (bulan aktual); semua blok K-17.
- Lapis umum: skenario L1.17, kurs dan valas, derivatif, kas dibatasi, uang muka, talangan, provisi, pengukuran kembali imbalan kerja, setoran modal, rugi fiskal awal, PPh 29, PPh tahun berjalan pada batas nol, **revolver** (kas tidak pernah di bawah kas minimum: penarikan dan pelunasan tidak teruji), pembayaran bonus (Desember, di luar horizon), lembur STAF_PABRIK/JUAL/UMUM, batas BPJS JHT/JKK/JKM, beban umum selain sewa kantor, jasa profesional, dan ATK, alokasi biaya bersama antarentitas, cadangan kerugian kanal daring, komisi selain daring, listing selain ritel modern, pajak tangguhan.
- Semua cek pembanding aktual.

## 5. Mutasi

24 mutasi di `tertutup/MUTASI.csv` (format PRD-01). Semua `lama` ada di rumus dan rumus hasil mutasi terbaca parser `mesin/rumus.py` (`periksa_penulis.py`). Uji tangkap belum dijalankan (butuh kunci). `uji_mutasi_kunci.py` membaca `PRD-25/MUTASI.csv`, jadi mandor perlu menyalinnya dari `tertutup/` saat uji.

Tiap mutasi dipilih supaya mengubah angka pada masukan yang ada (diperiksa dengan `cek_operasi.py` dan data masukan). Dua mutasi PRD-22 sengaja tidak dipakai: "bahan basis PROSES dari unit masuk" (tidak ada bahan PROSES) dan "biaya shift per produk menurut jam orang" (di filling jam orang per unit tepat 5 × jam mesin per unit untuk ketiga produk, jadi porsinya sama dan angka tidak berubah).

**Hanya tertangkap kunci rinci:**
- "rute diabaikan: produk masuk semua stasiun" (unit masuk dan keluar stasiun di lima sel; jam, energi, reject, dan upah jam di sel itu kosong);
- "utilisasi memakai jam termasuk shift tambahan" (hanya utilisasi penentu Februari: 105,4% → 91,4%; faktor serap tetap 1).

**Bergantung pada bulan:** "target stok bahan memakai bulan berjalan" tidak mengubah Maret secara langsung (bulan berikut = bulan itu); "biaya shift tanpa indeks upah", "shift tidak dibulatkan", dan "biaya shift tidak dibayar lewat upah" mengubah Februari langsung dan Maret lewat persediaan dan saldo; "overhead tetap diserap lebih dari 100%" mengubah Februari dan Maret (Januari di bawah normal).

## 6. Catatan alat

- `tertutup/bangun_kebijakan.py`: menyusun KEBIJAKAN.md dari `KEBIJAKAN-kerangka-asli.md` (salinan kerangka penyiap) + `bagian_BE.md` + `bagian_OP.md`; 45 penggantian, tiap penggantian diperiksa kena.
- `tertutup/periksa_penulis.py`: 252 id di baris Input ada di DAFTAR-INPUT; 5 id saldo awal ada di POS-SALDO; semua 153 input engine dan lapis khusus disebut (baris DIMENSI disebut di bagian P); 86 nomor K tanpa rujukan yatim; POS-RINCI 40 baris cocok registry; tidak ada penanda atau nama fungsi rumus di dokumen.
- `tertutup/cek_operasi.py /tmp/p25/hasil.csv`: 354/354 cocok.
- Registry, paket, `masukan/`, mesin, dan `alat/` tidak diubah. Potongan rumus hanya ada di `tertutup/`.

## Revisi 11

Jenis paket `tb`; tahap a tidak menyentuh registry paket ini, tahap b menambah akun TB.
- K-nn: tidak ada yang berubah. Susunan rumus biaya produksi berubah (biaya konversi kini baris sendiri), nilainya sama, jadi K-34 dibiarkan.
- Diubah: bagian O.2 (lewat `bagian_OP.md`, lalu dirakit ulang). Akun BIAYA_DISERAP dan KAPITALISASI_BIAYA didefinisikan, hubungan kontrol TB ditulis.
- Bagian 1 butir 11 (biaya pabrik tercatat dua kali di TB) tidak berlaku lagi untuk biaya konversi; yang tersisa hanya IDLE.
- Rakitan: sebelum disunting, `bangun_kebijakan.py` menghasilkan KEBIJAKAN lama byte demi byte. Perakit hanya membaca `tertutup/` paket ini, jadi tidak ada bahan paket lain yang perlu dibekukan. Dokumen lama: `KEBIJAKAN-sebelum-revisi11.md`.
- `POS-RINCI.csv` tidak diubah; 40 id masih hidup.
- `MUTASI.csv` (hanya di `tertutup/`): baris lama tetap, semua potongannya masih ada tepat satu kali; ditambah satu, "energi proses tidak ikut biaya konversi diserap". Karena biaya produksi membaca baris itu, mutasi ini mengubah akun BIAYA_DISERAP dan juga persediaan serta beban pokok. Belum diuji dengan mesin.
- `periksa_rev11.py`: semua sel lama sama sebelum dan sesudah revisi; 33 dari 33 pemeriksaan akun dan hubungan kontrol cocok (11 per bulan, tiga bulan). Sisa jumlah akun laba rugi = IDLE.
- Keraguan: (1) IDLE masih tanpa akun lawan, menunggu keputusan pemilik; (2) lawan varians produksi di bulan aktual belum teruji, semua bulan berstatus BP; (3) kapitalisasi pengembangan kosong, jadi akun KAPITALISASI_BIAYA hanya teruji pada nilai nol.
