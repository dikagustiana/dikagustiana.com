# CATATAN PENULIS KEBIJAKAN: OPS-76 (E5 grosir dan menara + E10 pelanggan)

Status: usulan. Penulis membaca rumus registry, `mesin/MESIN.md`, `CATATAN-PAKET.md`, kebijakan OPS-69 (E10 + E5, registry L1/L2 identik), OPS-40 (E5), PRD-72 (blok sewa E5), dan keluaran mesin lama `/tmp/o76/` (19 Des 2026, sebelum registry dibangun ulang 20 Des). Mesin hitung tidak dijalankan. Tidak membuka `spec56.json`, `spec-induk.json`, `scan.json`, atau `larangan.txt`. `masukan/` tidak diubah. Penyusun kunci tidak membaca berkas ini.

## 0. Bukti kebijakan cukup

`hitung.py` menghitung dengan tangan **dari kalimat kebijakan** (bagian B sampai E dan simpul lapis umum yang dipengaruhi engine), memakai `masukan/` apa adanya, lalu membandingkannya dengan `/tmp/o76/hasil.csv`. Hasil: **321 baris pemeriksaan, semua cocok** (toleransi 0,01 Rp) di tiga bulan.
- E5: kapasitas, terjual, ditagih, kotor, neto per tipe × kanal; insentif (kohort) dan saldonya; selisih sewa garis lurus dan saldonya; pungutan pihak ketiga dan saldonya; pendapatan neto kanal; uang muka (kohort), uang jaminan, aset kontrak; dasar piutang dan PPN per kanal; penjualan internal; properti investasi; jam orang; upah borongan; suku cadang (harga rata-rata, pembelian, saldo); energi dua jenis; sepuluh pool, faktor serap, beban menganggur, overhead, upah langsung, beban pokok per tipe; amortisasi dan saldo hak, akresi dan liabilitas konsesi, pungutan regulator grosir dan utangnya; beban pokok dan overhead tunai E5.
- E10: per paket × kanal semua pos K-211 sampai K-224 (empat paket termasuk mitra interkoneksi, dua jenjang), dua jenis perangkat (beli, harga rata-rata, beban pokok, saldo, pengadaan, penyusutan, nilai buku), amortisasi perangkat lunak, 16 sel biaya per pemakaian (4 paket × 4 jenis), dukungan, pasokan, delapan pool, dua segmen dan utilisasi penentu, faktor serap, beban menganggur, overhead dan beban pokok per paket, garansi, provisi kontrak merugi, beban pokok E10.
- Lapis umum: biaya SDM lima kelompok (LANGSUNG termasuk upah borongan E5), upah harian, pendapatan bersih dan beban pokok sesudah eliminasi, pembelian engine, overhead tunai, beban penjualan engine, dasar pembelian non-bahan, PPN masukan, PPN keluaran, piutang enam kanal, utang bahan, utang lain-lain, akrual, persediaan, aset dan liabilitas operasi lain, aset tetap engine, arus kas investasi, penyusutan total, beban keuangan bersih, lain-lain, biaya bersama diserap.

Lapis umum lain (pajak, kas, revolver, neraca) memakai kalimat OPS-69 yang kuncinya cocok; L1, L2-E5, L2-E10, dan L2-IF kedua paket identik (diff rumus kosong, juga sesudah pembangunan ulang 20 Des).

**Pembangunan ulang registry 20 Des 2026:** semua rumus yang pembaginya disebut "tidak dijaga" di P(b) dibaca ulang di registry baru dan masih tanpa penjaga (UPAH_T, FAKTOR_SERAP kedua engine, ALOK_PERANGKAT, REALISASI_BUNDEL, PDPT_AKTIVASI, AMORT_KOMISI, PENY_PERANGKAT, AMORT_PL, BIAYA_JAM, GARIS_LURUS uang muka dan insentif, AMORT_HAK bila sisa bulan diisi). Rumus yang dipakai `hitung.py` tidak berubah, jadi perbandingan dengan keluaran 19 Des tetap sah; tetapi keluaran mesin sesudah pembangunan ulang tidak tersedia bagi penulis, jadi kesamaan sel demi sel sesudah 20 Des tidak diperiksa langsung.

`bukti_mutasi.py`: 24 mutasi, masing-masing `lama` muncul tepat sekali di rumus dan mengubah angka sel yang dimutasi di paling sedikit satu bulan pada masukan ini (selisih dihitung dari `hitung.py`; mesin tidak dijalankan dengan rumus termutasi).

## 1. Keraguan dan kemungkinan celah registry

1. **Upah borongan E5 dibagi ke E10.** Upah borongan slot menara masuk biaya SDM LANGSUNG lapis umum, lalu dibagi 35/65: 65% menjadi pool 1 E10 (jaringan ritel) dan bagian E5 dialokasikan menurut jam orang, jadi sebagian jatuh ke jalur sewa. Secara bisnis upah borongan menara seharusnya langsung ke slot menara. Kebijakan menulisnya apa adanya (K-33, K-52, K-241).
2. **Pungutan atas nama pihak ketiga tidak masuk piutang atau tagihan.** Liabilitas naik tanpa pasangan piutang, jadi arus kas operasi mencatat kas masuk sebesar pungutan pada bulan timbul (pelanggan dianggap membayar pungutan tunai) sedangkan sewa yang menjadi dasarnya ditagih dengan DSO 45 hari. Dasarnya juga sebelum klaim. K-17d.
3. **Saldo pembuka insentif (600 jt) dan pendapatan diterima di muka E5 (5,4 M) tidak pernah diperhitungkan** (GARIS_LURUS mode kohort mengabaikan saldo sebelum horizon), sama dengan OPS-69 keraguan 5. K-17b, K-18.
4. **Pungutan regulator grosir (bagi hasil 1,75%) dihitung dari pendapatan E5 sebelum eliminasi**, termasuk 30% jalur sewa yang dipakai sendiri (pungutan atas penjualan internal). Dasarnya juga sudah dikurangi amortisasi insentif. K-25b, K-242.
5. **Penambahan hak frekuensi (2,4 M Januari) tampil sebagai belanja aset di arus kas investasi walaupun belum dibayar**; pembayaran Maret mengurangi arus kas operasi (OPS-69 keraguan 2). K-25, K-103.
6. **Biaya per pemakaian E10 (frekuensi, sewa situs, listrik) pada dasarnya tetap per bulan**, diisi lapis khusus sebagai total ÷ pelanggan ditagih lalu dikali lagi dengan pelanggan ditagih. Bagian variabel beban pokok memperlakukannya variabel (memo); bila pelanggan ditagih suatu paket nol, biayanya hilang, bukan menjadi beban menganggur. K-229.
7. **Satuan menit keluar interkoneksi dicampur:** paket ritel per pelanggan (20 dan 45 menit), mitra per mitra (350.000 menit). Benar menurut rumus, tetapi pos memo tarif rata-rata dan pemakaian per pelanggan lapis khusus tidak bermakna lintas paket.
8. **Akun TB:** pemakaian suku cadang E5 mengkredit persediaan bahan tanpa akun beban lawan (akun `HPP` kosong), jadi beban bahan tidak tampak di TB laba rugi; tidak ada akun eliminasi; beban menganggur dicatat di `IDLE` di samping akun sifat biaya; `POTONGAN` memuat potongan penyewa jangkar **dan** amortisasi insentif (pelajaran PRD-72 `AKUN:POTONGAN`). Ditulis di O.3.
9. **Okupansi total E5 menjumlah lurus unit-bulan jalur sewa dan slot menara.** Di paket ini satuannya sama (unit-bulan), tetapi nilainya tidak setara (9 jt lawan 11 jt per unit).
10. **Celah CATATAN-PAKET yang tetap:** 2 (`PDPT_NETO_TOTAL`, `HPP_TOTAL`, `F_PDPT_KAPASITAS` sebelum eliminasi), 3 (`F_PIUTANG_PASCA` menjumlah semua kanal), `F_UTANG_IC` = seluruh utang lain-lain, `F_PIUTANG_DISTRIBUTOR` hanya memo, susut jaringan tidak bermakna. Semuanya hanya memo di bagian O.
11. **Nama `hak penggunaan frekuensi` dipakai dua kali** (perjanjian E5 dan jenis biaya E10). Pembaca bisa mengira biaya frekuensi E10 adalah amortisasi hak E5; keduanya pos berbeda dan sama-sama masuk beban pokok. Ditegaskan di P(a).
12. **Isian yang diuji KOSONG** (sisa bulan dan sisa lalu lintas konsesi, batas atas jenjang tambahan, sisa penayangan dan nilai terpulihkan konten): mengisi 0 tidak sama dengan kosong. Ditulis di P(a). Tidak berpengaruh pada kunci karena masukan dipakai apa adanya.

## 2. Kalimat lapis umum yang diubah

32 nomor bertanda †: K-01, K-06, K-07, K-08, K-09, K-40, K-41, K-44, K-45, K-50, K-52, K-56, K-58, K-62, K-65, K-66, K-80, K-81, K-82, K-84, K-85, K-90, K-91, K-92, K-93, K-94, K-95, K-96, K-100, K-101, K-102, K-103 (himpunan sama dengan OPS-69; isinya disesuaikan ke OPS-76).
- **Beda dari OPS-69:** K-52 (upah borongan hidup dan dibagi ke kedua engine), K-80 dan K-90 (selisih sewa garis lurus mengurangi dasar PPN dan piutang E5; pungutan pihak ketiga tidak dikenai PPN), K-81, K-91, K-94 (suku cadang E5 hidup; properti investasi sebagai dasar PPN masukan engine), K-95, K-96 (insentif, aset sewa garis lurus, pungutan pihak ketiga; tanpa pustaka konten), K-101, K-102, K-103 (properti investasi tidak disusutkan, aset tetap engine, investasi).
- **K-82, K-84, K-85, K-95, K-96, K-102:** saldo PPN dan PPh bertanda di liabilitas; pajak tangguhan bertanda di aset.
- **Tidak diubah:** K-02 sampai K-05, K-42, K-43, K-51, K-53 sampai K-55, K-57, K-60, K-61, K-63, K-64, K-67, K-68, K-70 sampai K-72, K-83, K-86, K-87, K-104.

## 3. Blok engine

- **Shift tambahan:** tidak ada di E5 maupun E10 (K-22a).
- **Tarif pool mengikuti kegiatan:** ada di kedua engine dan semuanya diisi: E5 pool 4 (listrik situs, per jam alat), pool 5 (air situs, per unit terjual), pool 6 (pemeliharaan alat situs, per jam alat); E10 pool 5 (pusat data dan kolokasi, per jam server) dan pool 7 (pemeliharaan jaringan dan platform, per pelanggan ditagih).

## 4. Cabang tak teruji oleh masukan ini

- **E5:** permintaan melebihi kapasitas (pro rata dan ditolak); pool tanpa basis ke beban menganggur; layanan tambahan; upah berbasis JAM; tarif borongan layanan; energi dan bahan per satuan layanan; pembelian bahan terpotong nol; harga rata-rata bahan dengan penyebut nol; uang muka di kanal penyewa menara; sewa garis lurus di jalur sewa; konstruksi, piutang konsesi, provisi pemeliharaan, kompensasi, denda, biaya pembayaran, bunga dikapitalisasi; amortisasi menurut lalu lintas; pustaka konten; `SISA_BULAN_E5` (tertimpa sisa masa hak); hari jual nol (putaran dijaga nol).
- **E10:** kompensasi tarif, lisensi dan pemeliharaan; fase teknologi (kapitalisasi, beban riset, rilis); porsi penjualan internal E10; kas prabayar terpotong nol; pembelian perangkat terpotong nol; aset bundel negatif; kapasitas segmen kosong; paket tanpa pelanggan (pemakaian frekuensi, situs, listrik dijaga nol); jenjang dengan batas atas terisi di jenjang tambahan.
- **Lapis umum:** penarikan dan pelunasan rekening koran (kas selalu di atas kas minimum); pembayaran bonus (bulan 12); valas pinjaman, sewa, dan kas; derivatif; PPh final; komisi, pengiriman, listing, uang muka lapis umum (kosong); PPN dan PPh lebih bayar.

Catatan: segmen penentu **teruji** berganti (akses tetap Januari dan Februari, akses seluler Maret sesudah kapasitas tetap dinaikkan); faktor serap E10 di bawah 1 hanya Maret.

## 5. Mutasi yang hanya tertangkap kunci rinci (perkiraan)

- `faktor serap E5 tanpa batas atas 1`: Januari dan Maret faktor > 1, beban menganggur E5 negatif dan overhead tipe naik dengan jumlah sama; beban pokok E5 total **tidak berubah**. Hanya tertangkap lewat `L2.E5.FAKTOR_SERAP`, `L2.E5.IDLE`, `L2.E5.OVH_T`, `L2.E5.HPP_T` (POS-RINCI).
- `target stok suku cadang dari pemakaian bulan itu`: selisih kecil (beberapa satuan) di pembelian dan persediaan; tertangkap di `L2.E5.BELI_RP` dan persediaan bila toleransi kunci 0,5 Rp (nilainya jutaan rupiah, jadi aman).
- `minimum kontrak jalur sewa diabaikan`: hanya Februari (250 lawan 280), tertangkap di pendapatan, `L2.E5.TAGIH`, dan penjualan internal (biaya pasokan input tetap 756 jt, jadi pembelian bersih ikut berubah).
- `amortisasi hak tanpa penambahan bulan itu`: hanya Januari (20 jt) langsung; saldo hak Februari dan Maret ikut berubah.
- `amortisasi insentif tidak mengurangi pendapatan kanal`: hanya Februari dan Maret (10 jt).

## Revisi 10 (22 Des 2026)

**Yang mengenai paket ini:** hanya R-b10 (E10). Baris baru `L2.E10.KAPITAL_PENGURANG` = `L2.E10.KAPITAL_TOTAL`, dicatat ke akun `KAPITALISASI_BIAYA`; `L2.E10.POOL_SDM_OPS` kini dikurangi baris itu, bukan `KAPITAL_TOTAL` langsung. Nilainya sama. Registry paket dibandingkan dengan versi sebelum revisi: hanya dua baris itu dan satu akun yang berbeda. Masukan tidak berubah.

**Yang berubah di dokumen:** K-229b (butir 5 baru, butir 5 lama menjadi butir 6, kalimat TB), rujukan pool 1 di K-231, dan bagian O.3 (akun baru dan pengecualian tanda).

**Pemeriksaan:**
- `periksa_rev10.py`: 12.177 dari 12.177 sel lama sama persis (termasuk pos laporan 123, akun TB 477, pos rinci 1.104); sel baru hanya satu baris dan satu akun untuk tiga bulan, semuanya nol.
- `hitung.py` dan `bukti_mutasi.py` dijalankan ulang atas keluaran sesudah revisi: 321 baris hitung tangan cocok, dan 24 dari 24 mutasi masih mengubah angka.
- Hitung tangan penuh tidak diulang, sesuai arahan mandor, karena tidak ada angka yang berubah.

**Rakitan:** sebelum disunting, hasil `bangun_kebijakan.py` sama byte demi byte dengan `KEBIJAKAN.md`. Skrip hanya membaca `tertutup/` paket ini; OPS-73 disebut di keterangannya sebagai pola, tidak dibaca. Jadi tidak ada bahan yang perlu dibekukan.

**Mutasi:** 24 mutasi lama tetap terpasang tepat sekali dan tidak ada yang diganti, sebab tidak satu pun menyentuh `POOL_SDM_OPS`. Mutasi atas baris baru tidak ditambahkan: di masukan ini kapitalisasi nol, jadi menghapus pengurang atau akunnya tidak mengubah angka. Cabang itu diuji di OPS-73.

**Keraguan baru (keduanya diam di masukan ini):**
1. **Cabang tidak teruji.** Bila jam fase dan porsi kapitalisasi diisi, akun baru dan penambahan aset perlu diperiksa di paket ini sendiri.
2. **`K14_BEBAN_RD` belum punya akun lawan.** Kapitalisasi kini punya pengurang beban di TB, beban riset belum. Bila fase riset hidup, biaya yang sama tercatat di akun gaji dan di `K14_BEBAN_RD`. Laporan tidak kena; hanya jumlah akun laba rugi TB.

## Revisi 11 (22 Des 2026)

**Yang mengenai paket ini** (registry dibandingkan dengan arsip KERJA-10): akun `HPP` untuk `L2.E5.BIAYA_BAHAN_T` dan `BIAYA_BAHAN_Q` (R-b07), akun `KAPITALISASI_BUNGA` untuk `L2.E5.BUNGA_KAPITAL` (R-b11, nol), batas `L2.E5.UTANG_KONTRAKTOR` (R-b06, laten). Masukan sama dengan arsip.

**Yang berubah di dokumen:** K-25c dan isi akun TB di O.3. `POS-RINCI.csv` tetap.

**Pemeriksaan:**
- `periksa_rev11.py`: 12.183 dari 12.183 sel lama sama; sel baru hanya dua akun itu. Akun `HPP` dihitung ulang dari kalimat K-24, K-26, dan K-27 dengan masukan (dari mesin hanya volume terjual dan volume layanan) dan cocok di tiga bulan, juga lewat pembelian dikurangi kenaikan saldo. Jumlah akun neraca nol; jumlah akun laba rugi + laba kumulatif = saldo `IDLE` di tiga bulan.
- `bukti_mutasi.py` (dilengkapi satu baris): 25 dari 25 mutasi terpasang dan mengubah angka. Hitung tangan penuh tidak diulang, sesuai arahan jenis `tb`.

**Mutasi:** semua mutasi lama masih terpasang tepat sekali. Ditambah satu: "biaya suku cadang per tipe dinilai harga beli bulan itu" (`L2.E5.BIAYA_BAHAN_T`), sehingga menjadi 25. Cabang konstruksi dan bunga dikapitalisasi tidak diberi mutasi karena nol di masukan ini. Uji dengan mesin tetap tugas mandor.

**Rakitan:** `bangun_kebijakan.py` hanya membaca `tertutup/` paket ini. Rakitannya sama byte demi byte dengan KEBIJAKAN sebelum disunting; tidak ada yang perlu dibekukan. Berkas dan bagian revisi 10 tidak diubah. Butir 8 di keraguan bagian 1 (pemakaian suku cadang tanpa akun beban) sudah selesai dengan revisi ini.

**Keraguan baru:** Tidak ada keraguan baru. `IDLE` tetap tanpa akun lawan (menunggu keputusan pemilik); selisih TB dengan laba sama persis dengan saldonya.
