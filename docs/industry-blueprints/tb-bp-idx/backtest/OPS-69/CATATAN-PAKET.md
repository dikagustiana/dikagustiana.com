# CATATAN PAKET OPS-69 (dua engine: E5 + E10), data REKAAN tiga bulan

**Paket ini TIDAK punya kunci hitung tangan. Engine E10 belum pernah diuji dengan kunci hitung tangan** (belum ada paket percontohan E10;
`model/susunan_e10.py` disusun pertama kali di paket ini). Buktinya hanya: workbook `model/o69x.xlsx` sama dengan mesin sel demi sel (2523 dari 2523; sebelum pencabutan pengganjal Des 2026: 2535),
hitung ulang LibreOffice 0 galat (3153 rumus; sebelumnya 3179), cek neraca 0 dan jumlah cek 0 tiap bulan, 7 kasus ubah asumsi cocok penuh (`model/uji_ops69.sh`,
`model/uji_ubah_ops69.py`). Data: `skenario_ops69/tulis_masukan.py` → `masukan/`. Status: usulan. KEBIJAKAN.md masih kerangka dari `siapkan_backtest.py`.

## Cerita bisnis rekaan
Penyiaran dan TV berbayar terpadu, satu entitas, Januari–Maret 2027 (BP). Tanpa nama perusahaan, orang, merek, atau kota.
- **Stasiun (E5):** detik slot iklan (9.000 detik/hari, tarif neto 46–48 rb/detik, potongan agensi 15%) dan paket lisensi dan hak siar
  (24 paket, 90 jt/paket-bulan, minimum kontrak 17 paket). Hak frekuensi (aset takberwujud, garis lurus atas sisa masa izin 96 bulan, biaya hak
  1,2 M terutang Januari dibayar Maret, akresi 8%), royalti musik 1,75% dan bagi hasil pemilik hak 4% pendapatan stasiun. Pustaka konten: produksi
  sendiri dan judul lisensi, amortisasi menurut pola tayang; penurunan nilai judul lisensi Maret 320,6 jt.
- **Platform (E10):** paket TV berbayar (62 rb pelanggan, ARPU 145 rb naik 149 rb di Maret, pay-per-view, dekoder bundel 40% dan dipasang 60%,
  aktivasi, prabayar 35%) dan paket streaming (118 rb pelanggan, ARPU 49 rb, churn 4,2–5%, prabayar 90%, kredit SLA Februari 80,6 jt).
  Sewa 10 transponder (85% TV, 15% streaming), pool platform dengan tarif per jam server dan per pelanggan, perangkat lunak siap pakai diamortisasi.
- Pendapatan 24,25 / 22,22 / 26,47 M; laba bersih 2,13 / 1,26 / 3,89 M; kas 16,9 / 24,6 / 13,8 M (Februari piutang agensi turun, Maret dividen 4 M
  dan PPh 29); tanpa rekening koran.
- **Kapasitas menganggur:** stasiun Februari (okupansi 0,617 < normal 0,70; 200,2 jt), platform Maret (kapasitas jaringan ditambah, utilisasi
  0,717 < 0,80; 191,3 jt).

## Aliran antar-engine (semua hidup)
1. **Penjualan internal:** 25% paket lisensi ditagih stasiun (kanal mitra lisensi, `L2.E5.PORSI_INTERNAL`) dipasok ke platform streaming; E10 mencatat
   biaya pasokan `VOL_DISTRIBUSI × BIAYA_PASOKAN_UNIT` = 405 / 382,5 / 450 jt = `L2.IF.PDPT_INTERNAL`; dieliminasi sekali (ELIM susunan_multi).
2. **Biaya bersama lapis umum** dibagi 60% stasiun, 40% platform: diserap 1.749 / 1.855 / 1.872 jt dan 1.166 / 1.236 / 1.248 jt; `CEK_SDM_BERSAMA`,
   `CEK_PORSI_BERSAMA` = 0.
3. **Kanal bersama:** keempat kanal terdaftar di lapis umum dan kedua engine; piutang, CKPN, dan PPN per kanal membaca L2.IF; `CEK_KEPEMILIKAN_KANAL` = 0.
4. **Transponder:** `L3.OPS69.PAKAI_TRANSPONDER` → `L2.E10.PAKAI_BIAYA`; `F_TRANSMISI` menjumlah biaya E10 dan pool E5.
Uji ubah kasus 1–2 mengubah aliran ini (porsi internal 40% dengan biaya pasokan yang tidak sama, porsi bersama 70/25 tidak utuh, transponder 12).

## Input lapis khusus
- Hidup: 76 dari 77 ASUMSI L3; `kerja_ops69/cek_masuk.py`: 79 baris `masuk_ke` sampai ke sel engine.
- Tidak diisi: `SISA_BULAN_E5` (untuk hak frekuensi tertimpa `SISA_MASA_HAK` yang lebih khusus; royalti dan bagi hasil tidak punya hak yang
  diamortisasi). 7 baris AKTUAL tidak diisi (bulan BP); 7 CEK pembanding L3 tidak ditampilkan.
- Engine diisi langsung (tanpa pengisi L3): E5 porsi internal, jam orang/alat, energi, tarif pool, beban jual khusus; E10 pay-per-view, SLA,
  pungutan regulator, garansi, kontrak merugi, komisi perpanjangan, tiket, kapasitas jaringan, jam operasi, umur perangkat lunak, tarif pool, pasokan.
- Tidak hidup di data dasar: pengembangan perangkat lunak (fase "tidak dipakai"), lisensi perpetual, pemeliharaan, kompensasi, porsi internal E10.
  Diuji di varian `/tmp/o69p_m` (isian ditambah): workbook lawan mesin 2601 dari 2601, cek 0.

## Galat memo
Tidak ada galat mesin di data dasar. `SUSUT_JARINGAN`/`SUSUT_PCT` E10 tampil tetapi tidak bermakna (celah 3).

## Celah BARU (dengan bukti)
1. **Registry E5, `HARGA_RATA[m]` tanpa penjaga 0/0** padahal DIMENSI L3 `BAHAN_E5` hanya memberi anggota "perlengkapan siaran tidak dipakai". Run
   pertama dengan stok pembuka 0: galat `L2.E5.HARGA_RATA` Januari, merambat ke `L1.15.CEK_NERACA` = GALAT tiga bulan. Diakali dengan stok diam
   50 unit (10 jt) di saldo awal. **Tertutup Des 2026** (penjaga pembagi, BP-SKEMA §13); pengganjal dicabut, lihat bagian di bawah.
2. **Registry L3, `F_UTANG_PAJAK` = `L1.14.UTANG_LAIN`**, sama dengan `F_UTANG_HAK_SIAR`: dua pos FSLI bernilai sama (9.003 / 9.638 / 9.327 jt).
   Utang pajak lain seharusnya bukan utang usaha lain. Memo.
3. **Registry E10, `VOL_DISTRIBUSI` dipakai dua arti:** biaya pasokan dari engine lain (`BIAYA_PASOKAN`) dan susut jaringan lawan `VOL_TERTAGIH_TOTAL`.
   Di paket ini satuannya beda (paket lisensi lawan film pay-per-view): `SUSUT_JARINGAN` ≈ −15.513 satuan. Memo.
4. **Registry L3, `TAYANG_SESUAI_ORDER`** berlabel "porsi permintaan iklan yang ditolak" dan berumus `TOLAK_PCT`, berlawanan dengan namanya;
   `CEK_DETIK_TAYANG` bersatuan Rp padahal detik. Catatan.
5. **Catatan desain (tanpa bukti angka, dihindari di data):** `L1.8.KOMISI = L2.IF.PDPT_NETO[c] × KOMISI_PCT` memakai pendapatan sebelum eliminasi
   internal; `F_PDPT_LISENSI` juga memuat bagian internal.
Sudah dikenal, hanya dirujuk: pembagi tanpa penjaga di pos memo; cek pembanding aktual tidak dijaga status bulan; Excel menulis 0 saat mesin galat bagi nol.
Pembangkit: isian L3 per bulan yang diuji `KOSONG()` (`NILAI_PULIH_E5`, `SISA_TAYANG_E5`) harus masuk `KOSONG_SEL` (mekanisme yang sudah ada); tanpa itu
build pertama salah 17,6 M di `PENURUNAN_KONTEN` Januari. `LINGKUP-L3-SISA.md` tidak memuat OPS-69.

## Pengganjal dicabut (Des 2026)
Sumber daftar: `kerja/PENJAGA-PEMBAGI.md` bagian 4 (satu butir OPS-69: no. 19) dan `kerja/RUTE-PRODUK.md` bagian 5 (tidak ada butir OPS-69; OPS-69 tidak
memakai E2/E3, jadi tidak ada penanda `TIDAK_LEWAT`).
- **Dicabut (1):** stok diam 50 unit × 200 rb = 10 jt untuk anggota bahan E5 "perlengkapan siaran tidak dipakai" (pembagi `L2.E5.HARGA_RATA`, kini
  `JIKA(..., L1.0.NOL)`). Di `tulis_masukan.py` `STOK_UNIT` dan `SALDO_BAHAN` pembuka anggota itu kini 0; anggota DIMENSI tetap (registry memberinya).
  Saldo laba pembuka (penyeimbang) turun 10 jt: 33.326.318.872 → 33.316.318.872; akun `PERS_BAHAN` hilang dari `tb_awal.csv` (saldo nol).
- **Dibiarkan (0) / dikembalikan (0).** Tidak ada butir berstatus BELUM untuk OPS-69.
- **Bukti:** mesin atas masukan baru: `CEK_NERACA` 0 tiga bulan, `galat.csv` hanya 2 peringatan lama `STOK_TARGET` (sama seperti sebelum), 0 sel GALAT;
  `HARGA_RATA` anggota itu 200.000 → 0 (dijaga, bukan galat).
- **Pengaruh (masukan lama dihitung ulang ke `/tmp` dengan paket yang sama sebagai pembanding):**

  | Bulan | Laba bersih sebelum | sesudah | Jumlah aset sebelum | sesudah |
  |---|---|---|---|---|
  | Jan 2027 | 2.131.423.684 | 2.131.423.684 | 145.708.901.331 | 145.698.901.331 |
  | Feb 2027 | 1.259.191.390 | 1.259.191.390 | 151.626.409.394 | 151.616.409.394 |
  | Mar 2027 | 3.886.557.303 | 3.886.557.303 | 145.935.960.792 | 145.925.960.792 |

  Laba bersih tidak berubah (stok itu tidak pernah dipakai). Jumlah aset, persediaan (`L2.IF.SALDO_PERSEDIAAN`), aset lancar, saldo laba, dan ekuitas
  turun tepat 10 jt tiap bulan, yaitu nilai stok diam itu sendiri. Dari 6.939 sel mesin hanya 27 berubah, semuanya rantai ini.
- **Workbook:** `uji_ops69.sh` 0 galat rumus (3153), mesin 2523 dari 2523, cek neraca dan jumlah cek hitungan 0 tiap bulan. Turun 12 sel / 26 rumus
  karena pembangun bersama tidak menampilkan baris yang nol semua: blok bahan E5 (beli unit, harga rata, saldo, stok), baris neraca `N_E5_BAHAN` dan
  cek persediaan bahan stasiun. `susunan_ops69.py` dan `uji_ubah_ops69.py` tidak diubah. `uji_ubah_ops69.py`: 7 dari 7 cocok penuh (kasus 2 tetap
  menyalakan cek porsi bersama, 456.358.623, sesuai rancangan kasus).
- Tidak ada perubahan registry atau berkas bersama yang dibutuhkan.
- Masukan dan keluaran lama disimpan sementara di `/tmp/o69cabut/` (tidak permanen).

## Berkas
Skenario `skenario_ops69/tulis_masukan.py`; susunan `model/susunan_ops69.py`; uji `model/uji_ops69.sh`, `model/uji_ubah_ops69.py`.
Berkas bersama: **baru** `model/susunan_e10.py`; **ditambah di akhir** `susunan_e5.py` (blok PILIHAN `KONTEN`) dan `susunan_multi.py` (satu baris PILIHAN
`('E5','KONTEN')`); `MULTI-ENGINE.md` (satu butir E10/KONTEN). Baris lama tidak diubah. Regresi sesudahnya: `uji_prd04.sh` 3912/3912,
`uji_ops40.sh` 2187/2187 + kunci 114/114, `uji_ops62.sh` 2757/2757, `uji_ops49.sh` 4350/4350, `uji_struktur_multi.py` 24/24.

## Belum selesai
- Kunci hitung tangan untuk E10 dan OPS-69; KEBIJAKAN.md bagian B–E.
- Paket percontohan satu engine E10 (susunan_e10 di jalur satu engine `U.gabung` belum pernah dibangun).
- Blok pembanding aktual E10 dan varians GL belum disusun; perbaikan celah 1–4 (keputusan pemilik).
- Lembar Ringkasan, Sensitivitas, Register Node; skenario 12 bulan.
