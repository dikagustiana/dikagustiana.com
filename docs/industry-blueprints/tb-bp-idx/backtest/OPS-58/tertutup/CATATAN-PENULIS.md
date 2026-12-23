# CATATAN PENULIS KEBIJAKAN OPS-58 (tertutup; boleh memuat potongan rumus)

Ditulis paling akhir. Kebijakan menggambarkan rumus registry apa adanya; keraguan di bawah TIDAK dibetulkan di KEBIJAKAN.md.

## Dasar dan pemeriksaan sendiri
- Registry L1, L2-IF, dan L2-E5 identik (`cmp`) dengan OPS-43, OPS-48, OPS-51, dan OPS-55. Bagian A dan F–N diambil dari OPS-43 (paket yang PPN-nya hidup) lewat `buat_a.py` dan `buat_fn.py`; tabel akun TB dari OPS-55 lewat `buat_op.py`. Bagian B–E, O.1, O.3, dan P ditulis untuk paket ini.
- `hitung_tangan.py` lawan keluaran mandor `/tmp/s7/f/OPS-58` (mesin tidak saya jalankan): POS-LAPORAN 123 dari 123 sel; POS-RINCI 40 pos, 402 dari 402 sel; TB 120 akun × 3 = 360 sel, 0 beda; semua baris yang dihitung 1.620 sel, 0 beda. 32 akun TB tidak punya baris di hitung tangan karena bernilai nol di mesin.
- Batas bukti: skrip ditulis oleh pihak yang membaca rumus, dan selesai sebelum kalimat kebijakan. Lapis umumnya turunan skrip OPS-55. Kecocokannya membuktikan pemahaman atas rumus, bukan bahwa kalimatnya cukup jelas. Itu baru teruji oleh penyusun kunci.
- `periksa_penulis.py`: semua 135 input engine dan lapis khusus disebut; tidak ada id asing, sisa penanda, atau rujukan K-nn yatim. Satu temuan "fungsi rumus" adalah potongan id input porsi garis lurus.
- `bukti_mutasi.py`: 23 dari 23 mutasi mengubah pos kunci di hitung tangan. Uji dengan mesin tetap tugas mandor.

## K-nn lapis umum yang disesuaikan
Dibanding OPS-43: K-01, 05, 07, 08, 09, 40–45, 50, 52, 55, 56, 58, 61–65, 71, 80–85, 90–94, 96, 100, 103. Yang khas paket ini: kurs hidup untuk mata bor (K-09, baru bertanda †); komisi nol (K-41); upah harian nol (K-52); revolver ditarik, lunas, ditarik lagi (K-71); beban pajak kini negatif di Februari (K-83).

## Blok shift dan tarif pool
Engine E5 tidak punya blok shift. Tarif pool listrik, air, dan pemeliharaan alat ketiganya diisi dan teruji.

## Keraguan atas rumus dan isian (urut penting)
1. **Sub-kontrak di hari siaga dan pindah jadi biaya tanpa pendapatan.** `VOL_LAYANAN` memakai `INTENSITAS[q,t]` untuk semua kode tagih, sedangkan tarif sub-kontrak hanya diisi untuk kode operasi. Volume siaga dan pindah (8,5; 8,1; 8,4 satuan) tetap memakai bahan `RESEP_LAYANAN`. Biaya tak tertagih 170,0; 162,0; 168,4 juta, sekitar 500 juta dalam tiga bulan. Intensitas perlu dimensi kode tagih, atau tarifnya diisi.
2. **Biaya mobilisasi dan akomodasi crew tampil sebagai kapasitas menganggur.** Pool 7 dan 8 berbasis luas, luas kosong, sehingga suku ketiga `IDLE` membawa keduanya penuh: 732,9 juta di Januari dan 789,4 juta di Maret, saat utilisasi 95% dan 99%. Laba kotor benar; beban per kelas rig terlalu rendah dan akun `IDLE` menyesatkan. Sudah dicatat sebagai keputusan pemilik di CATATAN-PAKET.
3. **Pekerja harian tidak dibayar.** 20 roustabout harian dan tarif 30.000 per jam terisi, tetapi `BASIS_UPAH` kedua kelas `BULANAN`, jadi `UPAH_VARIABEL` nol. Pada 8 jam × hari kerja × indeks upah, biaya yang hilang sekitar 120, 115, dan 130 juta. `HC_HARIAN` tidak terkait dengan biaya apa pun.
4. **Mobilisasi: tiga jalur yang tidak bersambung.** Hari pindah diakui penuh di bulannya; 60%-nya dicatat lagi sebagai liabilitas "ditangguhkan" yang tidak menunda pendapatan; dan lini `mobilisasi diamortisasi` menagih 516, 304, dan 562 juta di atasnya. Saldo pembuka 400 juta tidak pernah dilepas (`GARIS_LURUS` hanya membaca penerimaan dalam horizon), jadi menjadi liabilitas abadi dan piutang tidak pernah dikurangi olehnya.
5. **Aset kontrak menumpuk di atas piutang.** `IF_DASAR_PIUTANG` tidak dikurangi pendapatan yang belum bernota; Januari piutang 46,8 miliar **dan** aset kontrak 7,4 miliar atas pendapatan yang sebagian sama. DSO 45–75 hari dikalikan pendapatan satu bulan, sehingga piutang bergoyang tajam mengikuti bulan itu (kode operasi 40,1 lalu 23,2 miliar) dan kas Februari melonjak. Ini pendorong utama tarikan revolver.

Keraguan lain (lebih kecil):
- `F_CREW` dan `CREW_PER_HARI_RIG` = jumlah `UPAH_T` + `UPAH_VARIABEL`, padahal `UPAH_T` sudah memuat upah harian lewat `BIAYA_SDM[LANGSUNG]`. Bila basis upah diisi JAM, upah harian terhitung dua kali di memo. Di sini nol, jadi tidak terlihat.
- `POTONGAN_HENTI_PCT` tampil untuk semua kode tagih, tetapi hanya sel operasi yang mengalir. O.1 menyebutnya terang.
- `KETERSEDIAAN_TEKNIS` mengabaikan rig dalam perawatan besar; `RASIO_SIAGA_PINDAH` menjumlah dua tarif; `F_KLAIM_DITOLAK` tanpa faktor skenario harga; `CEK_KONTRAK_CUKUP` menjumlah lintas kelas dan mencampur saldo dengan arus (semuanya memo; sebagian ada di CATATAN-PAKET).
- `F_ASET_RIG` berlabel rig tetapi menjumlah semua aset di register, termasuk kendaraan dan peralatan kantor.
- Hari henti inspeksi berlaku untuk setiap rig di kelas (`UNIT_TERSEDIA` × `HARI_JUAL`): 2 hari Januari menghilangkan 8 hari rig.
- Tagihan disengketakan hilang selamanya: tidak ada jalur untuk mengakuinya bila sengketa selesai. PPN-nya juga ikut hilang dari dasar.
- Asuransi rig diperlakukan sebagai biaya tunai (akrual, PPN masukan, utang lain-lain), padahal labelnya "premi diamortisasi" dan catatannya merujuk biaya dibayar di muka lapis umum. Bila preminya juga ada di `PREPAID_BAYAR`, bebannya ganda.
- BBM, siaga, dan pindah: pemakaian bahan dan jam alat per hari rig sama untuk ketiga kode tagih, padahal rig siaga atau pindah tidak mengebor.
- Faktor serap memberi bobot sama pada satu hari rig darat dan satu hari rig lepas pantai, padahal penyusutan lepas pantai lebih besar.
- Perlakuan PPN dan satu porsi PPN masukan 0,9 adalah asumsi masukan; tidak saya periksa ke peraturan.

## Mutasi yang hanya tertangkap sebagian kunci (menurut hitung tangan)
- Hanya kunci rinci: "kapasitas tanpa mengurangi hari henti inspeksi" dan "upah langsung dibagi menurut jam alat".
- Akun TB `IDLE` dan kunci rinci, laporan tetap: "rig dalam perawatan besar tetap dijual" dan "faktor serap tanpa utilisasi normal".
- Laporan dan TB, tidak menyentuh pos rinci: "dasar tagihan tidak dikurangi mobilisasi yang diperhitungkan", "mobilisasi diterima di muka tidak kena PPN", "biaya mobilisasi tidak masuk biaya operasi tunai".

## Cabang tak teruji (masukan ini)
- Minimum tagihan; hari rig per hari selain 1; permintaan melebihi kapasitas pada rig lepas pantai (pada rig darat **teruji**, Maret); pembelian bahan terpotong nol.
- Basis upah JAM dan BORONG; tarif borongan; energi langsung per hari rig dan per layanan; bahan untuk dua lini layanan selain sub-kontrak.
- Pool berbasis luas dengan luas terisi (jalur tanpa basis **teruji**).
- Potongan henti pada kode siaga dan pindah; sengketa pada empat sel kosong; mobilisasi di muka pada kode lain; penerimaan di muka yang masanya habis dalam horizon; masa yang berbeda antarbulan.
- Satu bahan yang mengisi harga rupiah dan dolar sekaligus.
- Uang jaminan, pungutan, porsi penjualan internal, sewa garis lurus, insentif, properti investasi, blok konsesi, blok konten.
- Revolver: penarikan dan pelunasan penuh **teruji**; pelunasan sebagian dan batas plafon tidak.
- Beban pajak kini negatif **teruji** (Februari); lantai nol PPh tahun berjalan, rugi fiskal awal, saldo PPN, utang PPh, dan pajak tangguhan negatif tidak.
- Komisi; pengiriman dan uang muka lapis umum; setoran modal; PPh final; talangan; derivatif; kas dibatasi; selisih kurs (kurs terisi, porsi valas kosong).
- Pembayaran bonus (bulan 12); sisa masa saldo pembuka biaya dibayar di muka; jumlah orang khusus; aset yang umurnya habis dalam horizon; rugi pelepasan (yang teruji laba).
- Semua input skenario L1.17 kosong. Enam baris AKTUAL lapis khusus dan CEK yang merujuknya hanya bermakna di bulan aktual. `CEK_KONTRAK_CUKUP` hanya teruji pada nilai nol.

## Celah registry baru
Belum tercantum di CATATAN-PAKET: keraguan 1 (volume layanan tanpa dimensi kode tagih), keraguan 3 (pekerja harian tanpa biaya), saldo pembuka mobilisasi yang tidak pernah dilepas (keraguan 4), penghitungan ganda laten di `F_CREW`, isi `F_ASET_RIG`, sengketa tanpa jalur pemulihan, dan asuransi rig yang bisa ganda dengan biaya dibayar di muka.

## Berkas
`bagian_A.md` (dari `buat_a.py`), `bagian_BE.md` (ditulis langsung), `bagian_FN.md` (dari `buat_fn.py`), `bagian_O1.md` dan `bagian_O3P.md` (digabung `buat_op.py` menjadi `bagian_OP.md`) digabung oleh `gabung.py` menjadi `../KEBIJAKAN.md`; `hitung_tangan.py`, `periksa_penulis.py`, `buat_pos_rinci.py`, `buat_mutasi.py`, `bukti_mutasi.py`, `KEBIJAKAN-kerangka-asli.md`. `buat_a.py` dan `buat_fn.py` membaca berkas bagian OPS-43, `buat_op.py` membaca OPS-55; bila berkas itu berubah, periksa hasilnya sebelum dijalankan ulang.

## Revisi 11 (22 Des 2026)

**Yang mengenai paket ini** (registry dibandingkan dengan arsip KERJA-10): akun `HPP` untuk `L2.E5.BIAYA_BAHAN_T` dan `BIAYA_BAHAN_Q` (R-b07), akun `KAPITALISASI_BUNGA` untuk `L2.E5.BUNGA_KAPITAL` (R-b11, nol), batas `L2.E5.UTANG_KONTRAKTOR` (R-b06, laten), dan `L3.OPS58.F_CREW` (tidak lagi menambahkan upah variabel; nilainya tetap). Masukan sama dengan arsip.

**Yang berubah di dokumen:** K-17 dan isi akun TB di O.2 dan O.3. `POS-RINCI.csv` tetap.

**Pemeriksaan:**
- `periksa_rev11.py`: 4.476 dari 4.476 sel lama sama; sel baru hanya dua akun itu. Akun `HPP` dihitung ulang dari kalimat K-24, K-26, dan K-27 dengan masukan (dari mesin hanya volume terjual dan volume layanan) dan cocok di tiga bulan, juga lewat pembelian dikurangi kenaikan saldo. Jumlah akun neraca nol; jumlah akun laba rugi + laba kumulatif = saldo `IDLE` di tiga bulan.
- `hitung_tangan.py` (diberi akun HPP; upah crew tanpa upah harian) lawan mesin sesudah revisi: pos laporan 123 dari 123; pos rinci 402 dari 402 sel; TB 366 dari 366 sel (122 akun). `bukti_mutasi.py`: 24 dari 24 mengubah pos kunci.

**Mutasi:** semua mutasi lama masih terpasang tepat sekali. Ditambah satu: "biaya bahan sub-kontrak tidak dibebankan" (`L2.E5.BIAYA_BAHAN_Q`), sehingga menjadi 24. Cabang konstruksi dan bunga dikapitalisasi tidak diberi mutasi karena nol di masukan ini. Uji dengan mesin tetap tugas mandor.

**Rakitan:** `buat_a.py` dan `buat_fn.py` membaca OPS-43, `buat_op.py` membaca OPS-55. Sebelum disunting, rakitannya sama byte demi byte. Bahan dibekukan sebagai `beku_OPS-43_bagian_A.md`, `beku_OPS-43_bagian_FN.md`, dan `beku_OPS-55_bagian_OP.md` (isinya sama dengan arsip KERJA-10). Dengan bahan beku, rakitan versi lama tetap sama byte demi byte dengan `KEBIJAKAN-sebelum-revisi11.md`. Skrip kini hanya membaca `tertutup/` paket ini; catatan lama bahwa ia membaca OPS-43 dan OPS-55 tidak berlaku lagi.

**Keraguan baru:** 
1. **`L3.OPS58.CREW_PER_HARI_RIG` belum ikut diperbaiki.** Rumusnya masih `UPAH_T` + `UPAH_VARIABEL`, padahal `F_CREW` sudah dibetulkan. Pos ini ada di POS-RINCI. Di masukan ini upah harian nol, jadi angkanya benar; bila basis upah diisi JAM, upah harian terhitung dua kali dan tidak lagi cocok dengan `F_CREW` ÷ hari rig. Kebijakan O.1 tetap menggambarkan rumus apa adanya.
2. **`F_CREW` tidak bisa diuji dengan mutasi di sini:** upah variabel nol dan pos itu tidak masuk kunci. Karena itu mutasinya tidak ditambahkan.
3. Pool 7 dan 8 (mobilisasi, akomodasi crew) masuk `IDLE` penuh setiap bulan, jadi selisih TB dengan laba di paket ini berisi di ketiga bulan dan terbesar di antara tiga paket yang saya pegang.
