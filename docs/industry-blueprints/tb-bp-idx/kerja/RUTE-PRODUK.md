# Rute produk per stasiun dan tahap (paket kerja kedua perbaikan registry)

Status: USULAN. Selesai dikerjakan 19 Des 2026; semua bukti lulus. Aturan: BP-SKEMA §14. Tambal: `alat/tambal_rute.py` (di `alat/bangun_semua.sh` sesudah `tambal_penjaga.py`).
Daftar sel yang berubah terhadap garis dasar: `kerja/RUTE-SEL-BERUBAH.csv`.

## 1. Rancangan

- Penanda rute `TIDAK_LEWAT[p,s]` (ASUMSI teks, `YA` = produk tidak melewati stasiun/tahap; kosong = lewat, sama seperti sebelumnya). Bentuknya sama dengan `STASIUN_PROSES` (enum `YA` yang sudah ada), jadi validator dan tata bahasa tidak diubah.
- `LEWAT` (penanda angka) dan `INPUT_RANTAI` (unit masuk rantai; reject/rendemen hanya di stasiun yang dilewati). `INPUT_STASIUN` = `INPUT_RANTAI` bila lewat, selain itu tanpa unit; semua turunannya (keluaran, jam, borongan, energi, shift per produk, kapasitas terpakai, bahan proses, basis pool) ikut tanpa rumus baru. `INPUT_UNIT` = unit masuk rantai di titik pertama.
- E3 `REND_EF`: rendemen kosong = penuh, tahap yang tidak dilalui = penuh; rendemen yang terisi dipakai apa adanya. `CEK_REND` tidak memeriksa tahap yang tidak dilalui.
- `KAP_BULAN_EFEKTIF` = `JAM_EFEKTIF` × `KAP_JAM`; `CEK_KAP_UNIT` memakainya. `KAP_BULAN` tetap kapasitas shift dasar.

## 2. Baris registry

| Engine | Baris baru | Rumus diubah | Catatan diubah |
|---|---|---|---|
| E2 | `KAP_BULAN_EFEKTIF`, `TIDAK_LEWAT`, `LEWAT`, `INPUT_RANTAI` (4) | `INPUT_STASIUN`, `INPUT_UNIT`, `CEK_KAP_UNIT` (3) | `KAP_BULAN`, `CEK_KAP_UNIT`, `INPUT_STASIUN`, `INPUT_UNIT` |
| E3 | `KAP_BULAN_EFEKTIF`, `TIDAK_LEWAT`, `LEWAT`, `REND_EF`, `INPUT_RANTAI` (5) | `INPUT_STASIUN`, `INPUT_UNIT`, `OUTPUT_STASIUN`, `SUSUT_PCT`, `CEK_REND`, `CEK_KAP_UNIT` (6) | `REND_PCT`, `KAP_BULAN`, `CEK_KAP_UNIT`, `CEK_REND`, `INPUT_STASIUN`, `INPUT_UNIT` |

Penjaga pembagi paket pertama: tidak ada baris yang diubah di sini yang juga diubah `tambal_penjaga.py` (skrip menegaskan rumus lama persis). `INPUT_STASIUN` tetap tanpa penjaga seperti keputusan paket pertama (kelas a ragu); kini pembilang/pembaginya ada di `INPUT_RANTAI`, dan pembagi E3 tidak lagi nol karena rendemen kosong.

## 3. Engine lain yang diperiksa (daftar celah dan registry)

- E1 aktivitas gudang: `UNIT_AKTIVITAS[p,s]` dibobot per aktivitas (`BOBOT_MASUK/KELUAR/RETUR[s]`), bukan rantai per produk; jam per produk × aktivitas sudah per sel; tidak ada blok shift tambahan; daftar celah tidak memuat kasus. TIDAK diubah (mirip, tetapi tidak sama dan tidak jelas).
- E4 kandang: kohort sudah dipetakan ke kandang (`KANDANG_H`); tidak ada rantai. Tidak sama.
- E5 lini/tipe: kapasitas per tipe, permintaan dipenuhi pro rata; tidak ada rantai stasiun. Tidak sama.
- E8 lini jasa: jam alat per lini × alat per sel; kapasitas tenaga tanpa shift per lini (celah OPS-52 no. 4, beda pola). Tidak diubah.
- E6, E7, E9–E12: tidak ada rantai stasiun/tahap per produk.

## 4. Bukti

1. Garis dasar 79 paket berisian sebelum perubahan: `/tmp/gd_rute/<KODE>` (hasil.csv, galat.csv); salinan bp, paket, salinan paket back test, `bangun_semua.sh`, berkas model yang diubah di `/tmp/gd_rute/_simpan`. Sel GALAT 21.
2. `python3 -I alat/banding_rute.py /tmp/gd_rute /tmp/rute_sesudah kerja/RUTE-SEL-BERUBAH.csv`: 79 paket ok, 0 gagal. Sel yang berubah hanya `CEK_KAP_UNIT`: 22 sel di 16 paket, semuanya di bulan dengan `SHIFT_AKTIF` > 0 dan `KAP_BULAN_EFEKTIF` > `KAP_BULAN` (9 menjadi nol, 13 kurang negatif). Sel baru 5.475 di 34 paket, hanya baris blok (TIDAK_LEWAT 1.434 kosong, LEWAT 1.434 bernilai satu, INPUT_RANTAI 1.434 = INPUT_STASIUN lama, REND_EF 711 = REND_PCT, KAP_BULAN_EFEKTIF 462 = KAP_BULAN bila tanpa shift tambahan). GALAT 21 sebelum dan sesudah. (`alat/banding_garis_dasar.py` lama melaporkan 34 paket "gagal" karena sel baru dan 22 sel itu; skrip itu sengaja tidak dilonggarkan.)
3. Back test ber-kunci sama: PRD-03 201/201 (md5 kunci 8066396b), PRD-01 231/231 (rinci 225/225; mutasi kunci 18/18 sesudah satu baris `PRD-01/MUTASI.csv` diarahkan dari `INPUT_STASIUN` ke `INPUT_RANTAI`, isi mutasi sama), OPS-31 387, OPS-40 291/294, PRD-07 368/372, OPS-41 396, OPS-46 396, OPS-54 378, OPS-64 366/369, OPS-67 423. Tidak ada kunci yang diubah.
4. `bash alat/bangun_semua.sh` dua kali: 80 paket 0 gagal; md5 seluruh `kerja/bp` + `kerja/paket` sama (898c2430887524e90d4673095f83fbf7).
5. `uji_periksa.py` 0 gagal dari 72; `uji_semua.sh` 80 ok; `uji_mesin.py` 122 lulus; `uji_gerak.py` 0 gagal (176 lulus), `--mutasi` 10/10; `uji_ambang.py` 0 gagal, `--mutasi` 8/8; `uji_penjaga.py` 0 gagal, `--mutasi` 7/7; `uji_gerak_engine.py --benih 1` 99 lulus, 0 gagal, 2 tidak aktif, 1 galat (OPS-33), sama dengan garis dasar paket lama; `uji_neraca_dim.py --benih 1` dan `--benih 2`: 79 seimbang, OPS-33 galat (sama).
   - Catatan alat uji: pembangkit isian acak `mesin/uji_neraca_dim.py` mengisi baris teks dengan anggota domainnya; untuk `TIDAK_LEWAT` domain hanya `YA`, sehingga semua produk melompati semua stasiun dan E2/E3 "tidak aktif" (63 lulus, 38 tidak aktif). Pembangkit diubah: penanda rute diisi acak kosong atau `YA` (satu banding dua). Pemeriksaan tidak diubah.
6. `bash model/uji_semua_workbook.sh`: 79 paket 0 galat rumus dan cocok penuh dengan mesin (lawan kunci: penuh kecuali PRD-07 107 dari 111, sama dengan sebelumnya). PRD-05 perlu `KAP_BULAN_EFEKTIF` di susunannya karena cek kapasitas unit tampil di sheet Cek. Tambahan `bash model/uji_rute_workbook.sh`: workbook PRD-03 dan PRD-01 dengan rute terisi cocok penuh dengan mesin (1.974/1.974 dan 2.091/2.091, 0 galat rumus); penanda tampil di Asumsi dan dirujuk 25 dan 39 sel rumus; penanda dikosongkan di Excel lalu dihitung ulang: cocok penuh dengan mesin tanpa rute.
7. `backtest/uji_rute.py`: 559 pemeriksaan, 0 gagal (PRD-03: makanan ringan tidak lewat kemas, roti tidak lewat campur; PRD-01: tepung tidak lewat kemas, pati tidak lewat persiapan, rendemen kemas pati dan persiapan tepung kosong, kapasitas per jam proses utama diisi). Harapan dari hitungan tangan penyusun KUNCI (`skenario_prd0*/hitung.py`, tanpa registry/mesin) yang ditambal di memori oleh `backtest/harapan_rute.py` hanya untuk rute; hitungan itu tanpa tambalan cocok dengan kunci.csv. `--mutasi`: 16 dari 16 tertangkap.

## 5. Isian pengganjal rute yang kini bisa dicabut (data rekaan TIDAK diubah di paket ini)

Sumber: `kerja/CELAH-REGISTRY.md`. "Bisa" = cukup tandai `TIDAK_LEWAT` (dan/atau kosongkan rendemen) lalu isian pengganjal dicabut. Angka hasil akan berubah; kunci paket ber-kunci harus ditinjau dulu. Kolom "sel" = hitungan otomatis di garis dasar Januari: pasangan produk × stasiun/tahap dengan unit masuk tetapi tanpa jam mesin dan jam orang (calon arus semu), dan untuk E3 sel rendemen bernilai satu.

| No | Paket | Isian pengganjal / gejala | Letak | Status |
|---|---|---|---|---|
| 1 | PRD-14 | rendemen tahap yang tidak dilalui diisi satu; `REND_KILN` rumus L3 bernilai nol untuk produk tanpa klinker (harus ditandai, tidak cukup dikosongkan) | L3 `REND_*`/`LOSS_*` ke `REND_PCT`; sel 17 | bisa |
| 2 | PRD-14 | pengantongan memakai basis JAM karena borongan akan membayar arus semu | `BASIS_UPAH[pengantongan]` | bisa (keputusan basis upah oleh pemilik) |
| 3 | PRD-16 | `REND_MILL`, `REND_SLIT`, `REND_FAB` diisi satu untuk produk yang tidak melaluinya | sel 8 | bisa |
| 4 | PRD-16 | fabrikasi basis JAM karena borongan membayar batang dan lembaran | `BASIS_UPAH[fabrikasi]` | bisa |
| 5 | PRD-10 | tahap yang tidak dilalui diisi satu; borongan dihindari | sel 14 | bisa |
| 6 | PRD-59 | tahap yang tidak dilalui diisi satu di sel engine | sel 2 | bisa |
| 7 | OPS-78 | `REND_PCT_E3` diisi 100% untuk tahap yang hanya dilewati; `TARIF_BORONG_E3` tidak diisi (terminal basis JAM) | sel 18 (15 tanpa jam) | bisa |
| 8 | PRD-19 | karton: tahap sebelum converting rendemen satu; `JAM_MESIN_KERTAS` karton (lihat juga paket pertama no. 14) | sel 4 | bisa; `RESEP_KERTAS` per ton masuk converting tetap benar karena unit masuk rantai = masuk converting |
| 9 | PRD-80 | `REND_UTAMA`/`REND_PUPUK_P` (rumus L3) memberi rendemen penuh pada produk yang tidak memakai unit; cek kapasitas negatif | sel 5 | bisa (tandai rute; rumus L3 boleh tetap) |
| 10 | PRD-12 | minyak kasar: pengeringan diisi susut kecil karena `REND_KERING` rumus L3 | `L3.PRD12.SUSUT_KERING` minyak kasar | bisa (tandai tidak lewat pengeringan) |
| 11 | PRD-17 | borongan ditaruh di "uji dan kemas"; kantong cavity satu dan siklus kosong (paket pertama no. 5) | `BASIS_UPAH`, `TARIF_BORONG`, `CAVITY_AKTIF` | bisa |
| 12 | PRD-18 | cek kapasitas blending negatif (cat masuk blending, kimia masuk dispersi/let-down); KAP_JAM blending sengaja tidak dinaikkan | sel 5 | bisa (tandai rute; bukan pengganjal isian) |
| 13 | PRD-21 | borongan di uji dan kemas; zat warna kain jadi di keluaran washing (bukan celup); `EFISIENSI_LINI` kain jadi satu (paket pertama no. 7) | sel 10 | bisa |
| 14 | PRD-22 | borongan hanya di inspeksi; cat PROSES hanya resep komponen logam | sel 7 | bisa |
| 15 | PRD-23 | perakitan lampu BULANAN; borongan di uji dan rilis kabel (panel dan lampu ikut ±0,1 juta) | sel 15 | bisa |
| 16 | PRD-24 | borongan hanya di inspeksi dan kemas; memo `OUTPUT_JAM_LINI/MASKER` salah makna | sel 14 | bisa |
| 17 | PRD-25 | memo `OUTPUT_JAM_LINI` memuat sabun batangan; takaran nol dan rendemen satu (paket pertama no. 12) | sel 5 | bisa |
| 18 | PRD-47 | borongan hanya di batching; cek kapasitas pencetakan memuat ready mix | sel 4 | bisa |
| 19 | PRD-61 | arus semu di stasiun (tidak ada pengganjal tertulis) | sel 3 | tandai rute bila perlu |
| 20 | PRD-11, PRD-12, PRD-16, PRD-14 | `KAP_JAM` diisi kebalikan jam mesin atau "diberi ruang" supaya cek kapasitas unit tidak negatif di bulan shift tambahan | isian `KAP_JAM` | bisa: shift tambahan kini dihitung (satuan campur PRD-14 tetap) |
| 21 | PRD-21, PRD-23 | Maret dijaga di bawah batas jam orang shift dasar | `CEK_JAM_ORANG` | BELUM: cek jam orang tidak menghitung operator shift cadangan (di luar paket ini) |
| 22 | PRD-11 | `REND_PECAH` tepung diisi satu (tempering, rendemen di atas satu) | | BELUM: bukan rute |
| 23 | PRD-66 | linting mencampur mesin dan tangan; tarif borongan per produk | | BELUM: bukan rute (butuh tarif p,s atau stasiun terpisah) |
| 24 | PRD-57 | `KAP_JAM_FAS` satuan gabungan | | BELUM: satuan campur, bukan rute |

Ringkas: 20 butir bisa dicabut atau dibenahi dengan penanda rute (17 berisi isian pengganjal nyata, 3 hanya penanda), 4 butir belum (bukan rute). Hitungan sel calon arus semu per paket dari garis dasar (E2/E3): PRD-04 1, PRD-10 14, PRD-14 17, PRD-16 8, PRD-17 7, PRD-18 5, PRD-19 3, PRD-21 10, PRD-22 7, PRD-23 15, PRD-24 14, PRD-25 5, PRD-47 4, PRD-59 2, PRD-61 3, PRD-80 5, OPS-78 15.

## 6. Belum selesai
- Sejak paket kelima (`kerja/SISA-CELAH.md`): `CEK_JAM_ORANG` menghitung operator shift tambahan (`JAM_ORANG_EFEKTIF`); tarif borongan per produk × stasiun/tahap tersedia (`TARIF_BORONG_PRODUK`); butir 21 dan 23 bagian 5 kini bisa dicabut. `HC_STASIUN` tetap shift dasar.

- Pengganjal bagian 5 belum dicabut dan kunci paket terdampak belum ditinjau (paket kerja berikutnya).
- `CEK_KAP_UNIT` E2 dengan shift tambahan baru teruji lewat banding garis dasar (16 paket), belum lewat kunci hitung tangan; kunci tangan rute hanya PRD-03 (E2) dan PRD-01 (E3).
- `CEK_JAM_ORANG` dan `HC_STASIUN` belum menghitung shift cadangan.
- E1: rute aktivitas tidak dibuat (lihat bagian 3).
- Workbook: penanda rute yang berbeda antarbulan belum didukung pembangkit (isian per bulan dengan nilai berbeda berhenti dengan pesan); mesin mendukungnya.
- Rendemen isian nol (bukan kosong) tetap bagi nol di E3 seperti sebelumnya.

## Kemajuan (berkas kerja)
- [x] garis dasar `/tmp/gd_rute`
- [x] `alat/tambal_rute.py`, `alat/bangun_semua.sh`, `alat/banding_rute.py`, BP-SKEMA §14
- [x] `backtest/harapan_rute.py`, `backtest/uji_rute.py`, `backtest/PRD-01/MUTASI.csv` (satu baris diarahkan ulang)
- [x] `model/bangun_excel.py` (TEKS_HIDUP), `susunan_umum.py`, `susunan_multi.py`, `susunan_e2.py`, `susunan_e3.py`, `susunan_prd05.py`, `uji_rute_workbook.sh`
- [x] `mesin/uji_neraca_dim.py` (isian acak penanda rute)
- [x] bukti 1–5, 7
- [x] bukti 6
