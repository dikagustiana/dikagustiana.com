# CATATAN PENULIS KEBIJAKAN OPS-78 (E3 + E10), ditulis paling akhir

## Yang dibuat dan cara memeriksanya
- `KEBIJAKAN.md` disusun `tertutup/bangun_kebijakan.py` dari kerangka asli (`KEBIJAKAN-kerangka-asli.md`), `bagian_BE.md`, dan `bagian_OP.md`. Jangan menyunting `KEBIJAKAN.md` langsung; sunting bagian lalu jalankan ulang skrip.
- `periksa_penulis.py`: semua id L2/L3 di DAFTAR-INPUT (298) disebut di baris Input; tidak ada id di luar DAFTAR-INPUT/POS-SALDO/POS-RINCI; tidak ada nama fungsi rumus; semua K-nn yang dirujuk terdefinisi; POS-RINCI 39 baris RUMUS cocok registry; 23 mutasi terbaca parser.
- `hitung_engine.py`: hitung tangan E3 dan E10 **dari masukan menurut kalimat kebijakan** (bukan rumus), dibandingkan dengan keluaran mesin lama `/tmp/o78` (dibuat penyusun paket, sebelum saya mulai; mesin tidak saya jalankan): **147 dari 147 cocok** (selisih < 0,01), termasuk pendapatan dan beban pokok sesudah eliminasi, piutang per kanal, utang bahan, PPN masukan dan keluaran, akrual, investasi, penyusutan total, beban keuangan, aset dan liabilitas operasi lain E10. Angka lapis umum yang masuk engine (biaya SDM per kelompok, penyusutan PABRIK, indeks) diambil dari keluaran mesin, jadi bagian lapis umum murni (K-50 sampai K-104) **tidak** saya hitung ulang dari nol; lapis umum sama persis dengan L1 OPS-73.
- `bukti_mutasi.py`: tiap mutasi muncul tepat sekali di rumusnya dan mengubah sel yang dimutasi pada masukan ini.
- Registry paket berstempel 17:06, keluaran `/tmp/o78` 16:03. CATATAN-PAKET menyebut pembangunan ulang registry netral; saya tidak memeriksa ulang dengan mesin.

## Lima keraguan terpenting
1. **Iuran badan pengatur dihitung dari pendapatan kotor** (termasuk kompensasi, pendapatan pipa sambung, biaya sambung, dan kedaluwarsa, sebelum diskon dan kredit SLA). Kebijakan menuliskannya apa adanya (K-224). Untuk iuran berbasis penjualan gas, dasar yang lebih wajar adalah penjualan gas neto.
2. **Kompensasi tarif seluruhnya pascabayar** walaupun golongan rumah tangga air 25% prabayar (K-214a, K-221). Kompensasi juga tidak dikurangi diskon. Saya tulis apa adanya.
3. **Biaya pasokan per m3 satu tarif campuran gas dan air** (celah 3 CATATAN-PAKET). Laporan tidak terdampak karena total pasokan = penjualan internal, tetapi pos memo biaya per m3 per golongan menyesatkan. Disebut di bagian O.
4. **Upah harian tahap terminal E3 (dan biaya shift E3 bila ada) ikut dibagi 45% ke E10** lewat biaya SDM LANGSUNG bersama (K-241). Upah itu khas instalasi; secara ekonomi E10 tidak memikulnya (17,7 / 14,8 / 20,0 jt per bulan).
5. **Pool mutu dan laboratorium E3 dialokasikan menurut volume produksi bercampur satuan**: m3 gas dan air, m3 diangkut, dan 10 jt m3 kapasitas dipesan per bulan. Jasa kapasitas dipesan (tanpa arus fisik) menerima 85 / 94 / 84 jt per bulan dari pool ini. Kebijakan menuliskannya apa adanya (K-29).

## Kemungkinan celah registry (tidak diubah)
- `L2.E3.INPUT_UNIT` = unit masuk rantai di tahap **pertama**, juga untuk produk yang ditandai tidak melalui tahap itu. Bila produk jasa diberi resep bahan per unit input, bahan dihitung dari tahap yang tidak dilalui. Di masukan ini produk jasa tanpa resep, jadi tidak berdampak.
- `L3.OPS78.CEK_VOL_ENGINE`: volume pasok E3 ikut skenario volume, volume masuk jaringan E10 tidak (celah 4 CATATAN-PAKET). Pada skenario volume ≠ 0 cek menyala walau data konsisten; biaya pasokan tetap = penjualan internal.
- `L3.OPS78.SAMBUNG_TAK_TERTAGIH` (memo) menjumlah biaya pasang semua jenis perangkat per pelanggan baru tanpa porsi dijual; pipa yang dibeli pelanggan ikut dihitung sebagai biaya pasang.
- `L2.E3.HPP_VAR` membagi dengan volume produksi tanpa penjaga (memo; aman di masukan ini).
- `L2.E3.VARIANS_P` membagi dengan jumlah biaya produksi tanpa penjaga; nol hanya karena varians nol di bulan BP, tetapi pembaginya tetap dihitung.
- Catatan baris L3 `REND_PCT_E3` sudah berbunyi "kosong berarti rendemen penuh" di registry paket ini (CATATAN-PAKET masih menyebut teks lama).
- TB tidak memuat eliminasi: akun PENJUALAN dan K14_HPP_PASOKAN sama-sama memuat 19,5 / 18,9 / 20,1 M penjualan internal per bulan. Bila kunci memuat akun TB, penyusun kunci harus tahu ini (ditulis di O.2).

## Mutasi yang hanya tertangkap kunci rinci (atau akun TB)
- `harga transfer gas dari biaya produksi sebelum barang dalam proses`: pendapatan internal E3 dan biaya pasokan E10 berubah sama besar; pendapatan bersih, beban pokok, PPN masukan, dan utang usaha di laporan tetap. Tertangkap oleh `L2.E3.PDPT_NETO`, `L2.E3.IF_PDPT_INTERNAL`, `L2.E10.IF_HPP` di POS-RINCI (dan akun PENJUALAN, K14_HPP_PASOKAN).
- `faktor serap E10 tanpa batas atas 1`: E10 tidak punya persediaan, jadi overhead per golongan + beban kapasitas menganggur tetap sama jumlahnya; beban pokok laporan tetap. Tertangkap oleh `L2.E10.IDLE` dan `L2.E10.OVH_PLAN` (dan akun IDLE).
- `faktor serap E3 tanpa batas atas 1`: di laporan hanya lewat selisih kecil barang dalam proses gas dan air (sebagian kecil overhead melekat di persediaan); terutama tertangkap oleh `L2.E3.IDLE`, `L2.E3.FAKTOR_SERAP`, `L2.E3.OVH_PRODUK`.
- Lainnya mengubah pos laporan (jalur di `bukti_mutasi.py`).
- Catatan format: kartu menempatkan `MUTASI.csv` di `tertutup/`; `backtest/uji_mutasi_kunci.py` membaca `backtest/<KODE>/MUTASI.csv`. Pemilik uji perlu menyalin atau mengarahkan.

## Cabang tak teruji oleh masukan ini
E3:
- **Shift tambahan**: terminal punya satu shift cadangan dan biaya per shift, tetapi jam mesin tidak pernah melebihi jam tersedia (utilisasi terminal 0,55 / 0,51 / 0,56), sehingga shift tidak pernah dibuka; pembulatan ke atas, batas shift cadangan, dan biaya shift di upah harian, utang gaji, dan biaya SDM tidak teruji.
- Basis upah BORONG dan tarif borongan per produk (tidak ada tahap BORONG).
- Produk ikutan (koefisien kosong; nilai rata-rata 0/0 dijaga), penghapusan barang jadi, stok barang jadi (hari stok 0; target bulan berikut barang jadi tidak teruji, target bahan teruji lewat bahan kimia).
- Kontrak progres, cukai dan pita, PPN harga jual eceran, cadangan penurunan nilai, kemasan beredar, beban penjualan khusus.
- Pool tanpa basis (masuk beban kapasitas menganggur); bagian mengikuti kegiatan dengan jumlah jam mesin nol.
- Harga bahan dengan rupiah dan USD sekaligus; refaksi 100% (penjaga).
- Varians produksi (hanya bulan AKTUAL).
- Volume produksi negatif dibatasi nol.

E10:
- Lisensi dan pemeliharaan; fase teknologi, kapitalisasi, beban penelitian, rilis perangkat lunak dalam pengembangan; provisi kontrak merugi; komisi perpanjangan; porsi penjualan internal E10.
- Kas prabayar terpotong batas nol (kas diterima selalu positif).
- Kapasitas segmen kosong (penjaga utilisasi); pool tanpa basis.
- Meter: tidak ada meter dijual, jadi persediaan meter tidak bergerak; jalur harga rata-rata meter dengan pembelian tidak teruji.
- Varians beban pokok (bulan AKTUAL).

Lapis umum dan aliran:
- Volume masuk jaringan nol (penjaga biaya pasokan per m3); porsi biaya bersama tidak berjumlah 1; skenario apa pun (harga transfer membagi skenario harga).
- Revolver (kas selalu di atas kas minimum), PPN lebih bayar (saldo PPN selalu kurang bayar), pajak tangguhan negatif, PPh tahun berjalan terpotong nol, pengiriman, komisi, listing, uang muka, talangan, valas, derivatif. PPh lebih bayar teruji (Maret).

## Revisi 10 (22 Des 2026)

**Yang mengenai paket ini:** hanya R-b10 (E10). Baris baru `L2.E10.KAPITAL_PENGURANG` = `L2.E10.KAPITAL_TOTAL`, dicatat ke akun `KAPITALISASI_BIAYA`; `L2.E10.POOL_SDM_OPS` kini dikurangi baris itu, bukan `KAPITAL_TOTAL` langsung. Nilainya sama. Registry paket dibandingkan dengan versi sebelum revisi: hanya dua baris itu dan satu akun yang berbeda. Masukan tidak berubah.

**Yang berubah di dokumen:** K-229b (butir 4 baru, butir 4 lama menjadi butir 5, kalimat TB), rujukan pool 1 di K-231, dan bagian O.2 (akun baru dan pengecualian tanda).

**Pemeriksaan:**
- `periksa_rev10.py`: 15.384 dari 15.384 sel lama sama persis (termasuk pos laporan 123, akun TB 483, pos rinci 1.050); sel baru hanya satu baris dan satu akun untuk tiga bulan, semuanya nol.
- `hitung_engine.py` dan `bukti_mutasi.py` dijalankan ulang atas keluaran sesudah revisi: 147 baris hitung tangan cocok, dan 23 dari 23 mutasi masih mengubah angka.
- Hitung tangan penuh tidak diulang, sesuai arahan mandor, karena tidak ada angka yang berubah.

**Rakitan:** sebelum disunting, hasil `bangun_kebijakan.py` sama byte demi byte dengan `KEBIJAKAN.md`. Skrip hanya membaca `tertutup/` paket ini; OPS-73 disebut di keterangannya sebagai pola, tidak dibaca. Jadi tidak ada bahan yang perlu dibekukan.
- `KEBIJAKAN-sebelum-revisi10.md` adalah salinan dokumen sebelum revisi. `bangun_kebijakan.py` tidak diubah; perubahan hanya ada di `bagian_BE.md` dan `bagian_OP.md`.

**Mutasi:** 23 mutasi lama tetap terpasang tepat sekali dan tidak ada yang diganti, sebab tidak satu pun menyentuh `POOL_SDM_OPS`. Mutasi atas baris baru tidak ditambahkan: di masukan ini kapitalisasi nol, jadi menghapus pengurang atau akunnya tidak mengubah angka. Cabang itu diuji di OPS-73.

**Keraguan baru (keduanya diam di masukan ini):**
1. **Cabang tidak teruji.** Bila jam fase dan porsi kapitalisasi diisi, akun baru dan penambahan aset perlu diperiksa di paket ini sendiri.
2. **`K14_BEBAN_RD` belum punya akun lawan.** Kapitalisasi kini punya pengurang beban di TB, beban riset belum. Bila fase riset hidup, biaya yang sama tercatat di akun gaji dan di `K14_BEBAN_RD`. Laporan tidak kena; hanya jumlah akun laba rugi TB.

## Revisi 11 (22 Des 2026)

**Yang mengenai paket ini:** jenis `tb`. Registry dibandingkan dengan versi sebelum revisi (arsip kerja 10): hanya engine E3 dan daftar akun yang berbeda; lapis umum, antarmuka, engine E10, dan lapis khusus sama.
- Akun `BIAYA_DISERAP` lewat baris baru `L2.E3.BIAYA_KONVERSI`; `L2.E3.BIAYA_PROD` kini membaca baris itu, nilainya sama.
- Blok hak ambil-atau-bayar bahan (empat baris baru, dua akun baru), kosong. `IF_HPP`, `IF_ASET_OPS_LAIN`, dan `IF_DASAR_PPN_MASUKAN` ditambah suku yang nol di sini.

**Dokumen yang berubah:** K-17, K-34, K-37, K-95, dan O.2 (pembuka, baris `BIAYA_DISERAP`, kalimat dua akun nol, Kontrol TB). K-17a dan K-101 (deplesi aset kelolaan) diperiksa: kalimatnya tidak pernah memuat pembayaran ambil-atau-bayar, jadi tidak diubah. Potongan di `tertutup/` disunting lalu dirakit ulang; rakitan sebelum disunting sama byte demi byte dengan KEBIJAKAN lama, yang disimpan di `KEBIJAKAN-sebelum-revisi11.md`. Perakit tidak membaca paket lain.

**Pemeriksaan (`periksa_rev11.py`, tanpa menjalankan mesin):**
- Sel lama sama: 14904 dari 14904 di `hasil.csv`, 486 dari 486 di `tb_akhir.csv`.
- `BIAYA_DISERAP` cocok 3 dari 3 bulan dengan dua cara: dari komponen per produk, dan dari biaya menurut sifat dikurangi kapasitas menganggur.
- Jumlah akun neraca nol, dan akun laba rugi + laba bersih kumulatif = `IDLE`, masing-masing 3 dari 3.

**Mutasi:** 24 baris, semua terpasang tepat satu kali. Ditambah satu: "biaya konversi diserap tanpa energi proses". Mutasi ini juga mengubah biaya produksi, karena `BIAYA_PROD` membaca baris yang sama; belum diuji dengan mesin. `POS-RINCI.csv` tetap (tidak ada id yang mati).

**Keraguan:**
- `IDLE` masih tercatat dua kali di TB; menunggu keputusan pemilik tentang akun lawannya.
- Pembayaran hak ambil-atau-bayar masuk dasar PPN masukan saat dibayar. Perlakuan pajaknya belum diputuskan dan tidak teruji di paket ini.
- Hitungan ambil-atau-bayar pasokan di lapis khusus tetap memo dan tidak dihubungkan ke blok baru di engine. Bila pemilik ingin membukukannya, blok itu tempatnya.
