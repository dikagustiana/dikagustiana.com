# Sisa registry Fase 7 (paket kerja ketujuh perbaikan registry)

Status: USULAN. Dikerjakan 19–20 Des 2026 menurut `tugas/registry-sisa7.md`. Aturan: BP-SKEMA §17. Tambal baru `alat/tambal_sisa7.py`
(di `alat/bangun_semua.sh` sesudah `tambal_ops33.py`). Pembanding garis dasar khusus paket ini: `alat/banding_sisa7.py` (tanpa toleransi;
selisih yang diizinkan dihitung ulang persis dari sel lain). Uji baru: `backtest/uji_sisa7.py` (`--mutasi`; `SISA7_BUTIR=AB` dsb. untuk
menguji sebagian butir). Daftar sel berubah: `kerja/SISA7-SEL-BERUBAH.csv`.

Garis dasar 80 paket diambil SEBELUM perubahan apa pun: `/tmp/s7/gd` (hasil mesin dengan salinan paket back test dan salinan masukan
`/tmp/s7/masukan`); salinan bp, paket, alat, mesin, model, salinan paket back test dan DAFTAR-INPUT di `/tmp/s7/simpan`.
Garis dasar: md5 `kerja/bp`+`kerja/paket` 56c02774…; sel GALAT 21 (OPS-37 12, OPS-39 6, PRD-19 3).

## Kunci tangan (sebelum dan sesudah tiap butir; banding di /tmp, `backtest/<KODE>/keluaran` tidak ditulis)
Sebelum (garis dasar) dan sesudah butir A dan B identik baris demi baris (`/tmp/s7/alat/kunci2.sh`):
PRD-03 201/201 (md5 kunci 8066396b); PRD-01 231 (rinci 225/225); OPS-31 387; OPS-40 291/294; PRD-07 368/372; OPS-41 396; OPS-46 396;
OPS-54 378; OPS-64 366/369; OPS-67 423; kunci baru: PRD-02 231/231 (rinci 422/423); PRD-05 288; PRD-06 372; PRD-11 399; PRD-12 279
(rinci 431/432); PRD-16 345; PRD-17 366; PRD-18 273 (rinci 664/666); PRD-22 264 (rinci 659/660); PRD-24 408; PRD-25 474; PRD-26 423;
PRD-72 382/384; OPS-69 531/537; OPS-73 564/567. Selisih yang ada sudah ada di garis dasar (bukan akibat paket ini).

## A. Kebutuhan operator dengan shift tambahan — SELESAI
- Rancangan: `HC_STASIUN[s]` (E2, E3) = orang per lini × lini × (shift dasar + `SHIFT_AKTIF`). `JAM_ORANG_TERSEDIA` tetap shift dasar:
  rumusnya kini langsung orang per lini × lini × shift × jam per shift × hari kerja (urutan kali sama, hasil identik), supaya operator
  shift tambahan tidak terhitung dua kali di `JAM_ORANG_EFEKTIF`. Tidak ada baris baru.
- Baris diubah: `L2.E2/E3.HC_STASIUN`, `L2.E2/E3.JAM_ORANG_TERSEDIA` (rumus dan catatan).
- Sel berubah: 117 di 23 paket, semuanya di bulan dengan shift tambahan terbuka: `HC_STASIUN` 33, `IF_HC_BUTUH` 33, `L2.IF.HC_BUTUH` 31,
  `L1.9.CEK_HC` 20 (cek operator kini negatif di bulan itu). Paket: PRD-02, 04, 08, 11, 12, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25,
  26, 45, 47, 59, 61, 66. PRD-01 membuka shift Februari tetapi orang per lini kosong, jadi tidak berubah. Pembanding memeriksa tiap nilai
  baru: HC baru = lama + SHIFT_AKTIF × orang per lini × lini; ekspor = jumlah HC; lapis umum = lama + selisih; cek = MIN(0, HC langsung +
  harian − kebutuhan). Uji negatif pembanding (nilai HC dan cek dirusak di salinan): tertangkap.
- Bukti: `uji_sisa7.py` butir A 24 pemeriksaan 0 gagal (PRD-03: HC oven 4 → 8, cek operator 6 − 8 = −2, dengan 3 pekerja harian 0;
  PRD-01: kebutuhan 8 / 9 / 8, cek 0 / −1 / 0), mutasi 5/5. Bangun dua kali md5 sama (4abe2fc9…). 80 paket 0 gagal.
  `uji_periksa` 0 gagal; `uji_semua.sh` 80 ok, lebar 80 LULUS; `uji_mesin` 128/128; `uji_gerak` 0 gagal, mutasi 10/10; `uji_ambang` 0,
  8/8; `uji_penjaga` 0, 7/7; `uji_rute` 559/0, 16/16; `uji_sisa` 0, 10/10; `uji_ops33` 0, 8/8; `uji_gerak_engine --benih 1` 101 lulus
  0 gagal 0 galat; `uji_neraca_dim --benih 1` dan `--benih 2` 80 SEIMBANG. Salinan paket disegarkan; DAFTAR-INPUT tidak berubah.

## B. Baris kemasan lain PRD-14, PRD-21, PRD-23 — SELESAI (data rekaan tidak diubah)
- Rancangan (usulan SISA-CELAH §4, basis per unit keluar), per paket di lapis khusus:
  `KELOMPOK_KEMASAN[m]` (ASUMSI teks; `KEMASAN_LAIN` menandai anggota bahan kemasan lain); `KEMASAN_LAIN_UNIT[p,m]` (ASUMSI, pemakaian
  per unit keluar bagus, termasuk pecah/rusak); `KEMASAN_LAIN_RESEP[p,m]` (RUMUS perantara = isian itu hanya untuk bahan bertanda,
  masuk_ke `L2.E2.RESEP` / `L2.E3.RESEP_KELUAR` bersaringan penanda); E2 juga `BASIS_KEMASAN_LAIN[m]` (RUMUS teks BAGUS ke
  `BASIS_PAKAI` bahan bertanda, pola `L3.PRD03.BASIS_PAKAI_KEMASAN`). Baris perantara perlu karena validator prinsip 1 tidak menghitung
  saringan di masuk_ke sebagai pemakaian penanda (validator tidak dilonggarkan).
- Netral: tanpa bahan bertanda saringan tidak mencakup sel mana pun. Anggota kemasan campuran yang sudah punya pengisi anggota tetap
  (karton, drum, kantong) tetap memakai pengisinya walau ditandai.
- Baris ditambah: 11 (PRD-21 4, PRD-23 4, PRD-14 3). Sel berubah: 0. Sel baru 549, semua netral (penanda dan isian kosong, resep
  perantara 0, basis BAGUS). DAFTAR-INPUT tiga paket bertambah dua input.
- Uji (salinan masukan /tmp; harapan dari volume barang bagus garis dasar dan isian uji, ditulis sebelum mesin): 33 pemeriksaan 0 gagal.
  K21 kain jadi dengan pembungkus gulungan 1/80 per meter harga 6.000 (pcs per karton kain jadi dikosongkan): resep, basis BAGUS,
  pemakaian 702,02 / 777,45 / 782,23, biaya bahan, karton turun sebesar karton kain jadi. K23 peti panel dan karton lampu (panjang drum
  dikosongkan), plus bahan lain tanpa penanda yang tetap dari isian engine. K14 segel curah dan bungkus palet bata (isi sak dikosongkan).
  N21/N21b netral. Mutasi 11/11 (termasuk A). Catatan: satu mutasi (pengisi tanpa saringan) semula lolos karena semua anggota lama punya
  pengisi anggota tetap; ditambah kasus bahan tanpa penanda lalu tertangkap.
- Bukti lain sama dengan A (bangun dua kali md5 sama aec12787…; pembanding 0 gagal; kunci identik; rangkaian uji sama angkanya;
  neraca berdimensi benih 1 80 SEIMBANG; benih 2 terputus karena lingkungan mati, diulang di akhir).

## C. Penjaga pembagi yang tersisa — SELESAI (usulan kelas b ditulis, tidak diterapkan)
- (1) 19 kelas a ragu: `L2.E8.TERSERAP_PCT` dijaga (tanpa jam kapasitas seluruh upah langsung ke bench, pos menganggur yang ada);
  18 tetap dengan alasan per baris di `kerja/PENJAGA-PEMBAGI.md` §5.
- (2) 7 pembagi di CEK dijaga dengan bentuk baku. Aturan validator baru (`alat/periksa_bp.py`, `buang_penjaga_baku`): di CEK, hanya
  `JIKA(d, a / d, L1.0.NOL)` dengan syarat persis sama dengan pembagi dan pembagian di tingkat atas argumen kedua yang boleh memuat
  konstanta nol. `uji_periksa.py` 72 → 79 pemeriksaan, 0 gagal: kontrol positif (bentuk baku lulus; validator lama menolaknya) dan
  enam mutasi negatif (syarat beda dari pembagi, tanpa pembagian, bagi tidak di tingkat atas, konstanta nol tambahan, pembilang nol,
  cabang ya nol), masing-masing gagal karena aturan konstanta nol di CEK saja.
- (3) 63 pembagian uang tanpa pos sisa: tidak diubah; usulan per kelompok (8 kelompok, pilihan dan akibat) di `PENJAGA-PEMBAGI.md` §6.
- Baris diubah: 8 (`L2.E8.TERSERAP_PCT`, `L3.OPS37.CEK_BBM_KM`, `L3.OPS42.CEK_VOLUME_E1_E6_BBM`, `L3.OPS42.CEK_VOLUME_E1_E6_GAS`,
  `L3.OPS44.CEK_LABA_KONTRAK`, `L3.PRD05.CEK_KARUNG`, `L3.PRD19.CEK_PCS`). `kerja/PENJAGA-PEMBAGI.csv`: aksi delapan baris itu kini `JAGA_A`.
- Sel berubah: 0 nilai; 15 sel GALAT kini bernilai (OPS-37 `CEK_BBM_KM` 12 sel = minus standar solar karena km GPS hanya diisi bulan
  aktual; PRD-19 `CEK_PCS` kertas kemasan 3 sel = volume produksi). Pembanding memeriksa nilai itu persis; GALAT lain yang menjadi
  bernilai akan gagal. GALAT 21 → 6 (sisa OPS-39 indeks tak terikat).
- Bukti: bangun dua kali md5 sama (c4acf70b…), 80 paket 0 gagal; pembanding 0 gagal; 25 kunci identik dengan garis dasar;
  `uji_sisa7.py` butir C 5 pemeriksaan 0 gagal, mutasi 2/2 (harapan C54 dikoreksi sekali: versi pertama lupa upah harian ikut jam
  shift; KUNCI: 695.224.320 − 18.316.800 = 676.907.520); `uji_penjaga.py` 0 gagal. Rangkaian uji penuh diulang sesudah butir D.

## D. Celah OPS-33 — SEBAGIAN (dua diperbaiki, satu tidak)
- Diperbaiki, skenario volume ganda: `L3.OPS33.VOL_DINE_IN` dibagi faktor skenario volume (pola `KIRIM_KE_DAPUR`), karena cover engine
  kapasitas sudah memuat skenario volume dan `L2.E2.VOL_JUAL_BP` mengalikannya lagi. Netral tanpa skenario (0 sel berubah).
- Diperbaiki (celah 2 di catatan paket, ikut karena sejenis): memo `L3.OPS33.BIAYA_RESEP_PORSI` = jumlah resep × `L2.E2.HARGA_BAHAN`
  (harga bahan engine BOM sesudah skenario) untuk semua bahan, sehingga bahan beli langsung tidak lagi nol di food cost teoretis. Untuk
  bahan dari gudang nilainya sama dengan dulu.
- TIDAK diperbaiki: bahan INTERNAL tanpa produk asal tetap berharga transfer nol. Memberi harga lain berarti memilih sumber harga
  (harga beli luar atau biaya gudang) = keputusan pemilik; mekanisme alternatif (atribut turunan di saringan masuk_ke) tidak dibaca
  statis oleh pembangkit workbook. Tetap terlihat di `CEK_BAHAN_KELUAR_MASUK`. Masuk memo `kerja/RUMUS-DICURIGAI.md`.
- Sel OPS-33 berubah: 27, semuanya memo yang tidak sampai laporan: `BIAYA_RESEP_PORSI` 9 (naik tepat 750 makanan; 3.240 / 3.240 /
  3.360 minuman; 1.410 / 1.410 / 1.440 camilan), `FOOD_COST_PCT_TEORETIS` 9, `FOOD_COST_TEORETIS` 3, `SELISIH_FOOD_COST` 3,
  `CEK_FOOD_COST` 3 (cek bulan aktual). Pembanding menghitung ulang tiap kenaikan persis dari resep × harga bahan beli dan volume jual.
- Bukti: bangun dua kali md5 sama (d0af8fe6…), 80 paket 0 gagal; pembanding 0 gagal (79 paket lain tidak berubah oleh D); 25 kunci
  identik; `uji_sisa7.py` butir D 13 pemeriksaan 0 gagal (D0 tanpa skenario 10.080 / 12.320 / 4.480; D5 skenario +10% Januari
  11.088 / 13.552 / 4.928 dan relasi cover × porsi tiap bulan; memo resep dan food cost), mutasi 2/2; `uji_ops33.py` dan `--mutasi`
  di rangkaian uji; workbook OPS-33 `model/uji_ops33.sh` 3.537/3.537 cocok, 0 galat rumus, Jumlah cek 0; `uji_ubah_ops33.py` 7/7.

## E. Sisa pembangkit workbook — SELESAI
- `model/susunan_prd08.py`: `U.ringkas_cek` → `MM.ringkas_cek`. `model/susunan_ops46.py`, `model/susunan_prd60.py`: impor `susunan_multi as MM`
  dan `MM.ringkas_cek`, sehingga baris cek "tetap" (nilai hanya di kolom D, mis. cek harga kontrak E7) ikut Jumlah cek.
- Jumlah cek sekarang: PRD-08 `=D60+SUM(H25:H59)+D55`; OPS-46 `=D52+SUM(H24:H51)+D33+D34+D35+D36`; PRD-60 `=D43+SUM(H19:H42)+D23+D25`.
  Uji suntik di salinan /tmp (satu sel cek tetap diisi 7, hitung ulang): Jumlah cek 7 di ketiganya (sebelumnya baris itu tidak terjumlah).
- `uji_prd08.sh` 4.338/4.338, `uji_ops46.sh` 4.002/4.002 (kunci 111/111), `uji_prd60.sh` 2.676/2.676; 0 galat rumus; cek neraca dan cek
  hitungan 0 tiap bulan.
- Catatan (tidak diubah): isian teks (penanda rute `TIDAK_LEWAT`, peta `PRODUK_ASAL`, penanda `KELOMPOK_KEMASAN`, tarif borongan produk yang
  semula kosong) dibaca statis saat workbook dibangun; mengisi atau mengosongkannya di Excel butuh bangun ulang workbook.

## F dan G. Memo rumus dicurigai dan sisi pembeli antar-engine — SELESAI (hanya memo)
`kerja/RUMUS-DICURIGAI.md`: 8 butir (utang gaji ganda E8; PPN uang muka E8; piutang kanal agen E12; uang muka E5 saldo pembuka dan tiket
OPS-55/OPS-56; saldo pembuka aset pengembangan E8; dasar PPN E12 tanpa promo; harga rata-rata blok E12 sudah tertutup; bahan internal OPS-33
tanpa peta), masing-masing dengan rumus dalam bahasa akuntansi, alasan, angka rekaan, usulan, dan paket/kunci yang berubah (dampak dihitung
di salinan /tmp; butir 1, 2, 3, 6 disimulasikan di semua paket terkait, butir 4 dan 5 dihitung dari saldo karena butuh isian baru). G: tiga
pilihan rancangan (tautan lapis khusus per paket, antarmuka umum, isian tangan + cek) dengan akibatnya; saran C lalu A.

## Bukti akhir (keadaan sesudah semua butir, termasuk BP-SKEMA §17)
- `bash alat/bangun_semua.sh` dua kali: 80 paket 0 gagal, md5 `kerja/bp`+`kerja/paket` sama (82dfb44b…). Hasil mesin 80 paket identik
  dengan keadaan sesudah butir D. 80 salinan `backtest/*/paket` sama dengan `kerja/paket`; DAFTAR-INPUT disegarkan (PRD-14, PRD-21, PRD-23
  berubah: dua input baru masing-masing).
- `alat/banding_sisa7.py /tmp/s7/gd <sesudah>`: 80 paket ok; 144 sel berubah (A 117 di 23 paket, D 27 di OPS-33), 15 sel GALAT kini
  bernilai (C), 549 sel baru netral (B); tidak ada sel lain berubah, hilang, atau menjadi GALAT.
- 25 kunci tangan identik dengan garis dasar (daftar di atas); mutasi kunci semua tertangkap kecuali OPS-31 19/20 dan OPS-40 19/20, masing-
  masing satu mutasi "TIDAK TERPASANG" yang teksnya sudah tidak cocok dengan registry SEBELUM paket ini (diperiksa pada salinan awal).
- Rangkaian uji: `uji_periksa` 0 gagal dari 79; `uji_semua.sh` 80 ok, lebar 80 LULUS; `uji_mesin` 128/128; `uji_gerak` 0, 10/10;
  `uji_ambang` 0, 8/8; `uji_penjaga` 0, 7/7; `uji_rute` 559/0, 16/16; `uji_sisa` 0, 10/10; `uji_ops33` 0, 8/8; `uji_sisa7` 75 pemeriksaan
  0 gagal, mutasi 15/15; `uji_gerak_engine --benih 1` 101 lulus, 0 gagal, 0 galat; `uji_neraca_dim --benih 1` dan `--benih 2` 80 SEIMBANG.

## Belum selesai
- D: bahan INTERNAL OPS-33 tanpa produk asal tetap berharga nol (keputusan pemilik; memo butir 8).
- C(3): 63 pembagian uang tanpa pos sisa hanya usulan (`PENJAGA-PEMBAGI.md` §6); 18 kelas a ragu tetap.
- B: data rekaan PRD-14, PRD-21, PRD-23 belum memakai baris kemasan lain (isian pengganjal lama masih ada); kunci tangan PRD-14, PRD-21,
  PRD-23 belum ada.
- F dan G hanya memo; tidak ada rumus yang diubah.
- Kunci tangan untuk blok A–D hanya lewat uji `uji_sisa7.py` (PRD-03, PRD-01, OPS-54, PRD-21, PRD-23, PRD-14, OPS-33).
- `bash model/uji_semua_workbook.sh` (20 Des, sesudah semua butir): 82 baris, 0 galat rumus, Excel lawan mesin cocok penuh di semua baris.
  Lawan kunci di workbook: semua penuh kecuali PRD-07 107/111 (sama dengan sebelumnya).
