# CATATAN PAKET PRD-13 (engine E1) — workbook tiga bulan, data REKAAN

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya hanya dua: workbook Excel lawan mesin hitung (sel demi sel) dan uji ubah asumsi. Status: usulan.

## Cerita bisnis rekaan
Usaha produksi dan pengolahan benih. Calon benih dibeli dari penangkar kontrak (luas tanam x hasil rencana x porsi lolos sertifikasi) dan sisanya dari petani dan pengepul dengan harga harian yang disetarakan kering. Barang dikeringkan, disortasi, diberi perlakuan, dikemas, lalu dijual ke kios tani, distributor cabang, dan pabrik pakan. Empat produk: benih padi dan jagung, benih kedelai dan hortikultura, komoditas kering asalan (ke pabrik pakan), produk kemasan eceran. Satuan barang kg. Februari puncak musim tanam (mesin pengering baru siap, sewa gudang cabang mulai); Maret permintaan benih turun.
Pendapatan sekitar Rp2,97 M / 3,13 M / 2,32 M; laba kotor 528 / 589 / 323 juta; laba bersih 208 / 247 / 59 juta. Kas akhir 1,57 / 1,42 / 2,23 M; rekening koran tidak terpakai setelah Januari. Biaya proses dikapitalisasi 119 / 106 / 72 juta. Tanpa nama perusahaan, orang, merek, atau kota.

Masukan: `masukan/` dibuat `skenario_prd13/tulis_masukan.py`. Lapis umum disalin dari OPS-31 lalu disesuaikan: kanal, HC, DSO, DPO, porsi kena PPN (benih sebagian besar tidak dipungut PPN), PPN masukan, plafon rekening koran, kas minimum, aset `perlengkapan toko baru` menjadi `mesin pengering baru` (capex Jan-Feb), sewa `ruang pamer` menjadi `gudang cabang`, PPh 25, dividen. Saldo laba pembuka adalah penyeimbang; `tb_awal` berjumlah nol dan selaras `saldo_awal` (diperiksa skrip).

## Input lapis khusus
- Dihidupkan: semua 35 baris ASUMSI L3.PRD13 (permintaan, harga daftar, diskon, retur dan uji retur, kontrak penangkar: luas, hasil, luas lolos, harga kontrak; harga harian; kadar air terima, standar, awal, akhir; rendemen sortasi; energi, perlakuan, kemasan, angkut pindah; selisih terima; waktu tunggu, siklus, pengaman, stok tambahan; opname, kedaluwarsa; lewat umur, daya kecambah, minimum, NRV; uang muka kontrak, benih sumber dan nilainya; kg kirim ke cabang).
- `KG_KIRIM_CABANG` hanya dipakai `CEK_MUTASI_GUDANG` (merujuk AKTUAL), jadi tidak memengaruhi angka bulan BP.
- Tidak dihidupkan: empat baris AKTUAL (`STOK_OPNAME`, `TERIMA_CABANG`, `DALAM_PERJALANAN`, `KG_RETUR_AKTUAL`); kosong di bulan BP. Akibatnya `CEK_ARUS_STOK`, `CEK_MUTASI_GUDANG`, `CEK_RETUR_PEMUSNAHAN` bukan nol tetapi berstatus "TIDAK dinilai" di `keluaran/cek.csv`; tidak ditampilkan di workbook.
- Nilai nol yang disengaja: lewat umur komoditas, energi dan perlakuan produk kemasan, perlakuan komoditas. Rabat, klaim, insentif, dan PP engine tidak diisi (tidak lazim untuk penangkar), sehingga `RABAT_PER_UNIT` nol.
- Engine yang diisi langsung (tanpa pengisi L3): pemenuhan, komisi distributor, pengiriman (ukuran drop, armada sendiri, drop per trip, muatan, km, BBM, perawatan, tol, tarif angkut), kapasitas gudang dan pengolahan, jam alat dan jam orang, ruang simpan, porsi prinsipal, pool gudang dan tarif pool.
- Kapasitas menganggur: utilisasi penentu 0,876 / 0,953 / 0,750 dengan kapasitas normal 0,85, sehingga faktor serap 1 / 1 / 0,883 dan kapasitas menganggur Maret Rp14,4 juta. Tarif pool mengikuti jam alat diisi untuk listrik, air, dan pemeliharaan alat.

## Hasil mesin (`keluaran/`)
- Cek neraca 0 tiap bulan (Februari sisa pembulatan Decimal 1e-18).
- Galat: tidak ada, termasuk di pos memo (setelah dua pembagi engine diisi, lihat celah 3). `galat.csv` hanya peringatan `STOK_TARGET` memakai BERIKUT di bulan terakhir (K-03).
- Semua CEK yang dinilai (engine, lapis umum, lapis khusus) bernilai nol. Yang tidak dinilai: tiga CEK AKTUAL di atas, `CEK_PERS_GL`, `CEK_PENY`.

## Workbook (`model/`)
- `susunan_prd13.py`, `uji_prd13.sh` (keluaran `p13x.xlsx`, `p13x.json`, mesin ke `/tmp/p13`), `uji_ubah_prd13.py`.
- Hitung ulang LibreOffice 0 galat (3029 rumus); Excel lawan mesin cocok 3087 dari 3087; cek neraca 0 dan jumlah cek 0 tiap bulan di workbook.
- Uji ubah asumsi: 7 kasus, semua cocok penuh (6 menyentuh input lapis khusus, 1 engine dan skenario).
- Regresi `uji_ops31.sh` tetap cocok penuh (2307 dari 2307 lawan mesin, 111 dari 111 lawan kunci); OPS-30 dan OPS-27 juga diuji ulang, cocok penuh.
- Berkas bersama yang diubah: `susunan_e1.py` (tambah `BIAYA_PROSES_UNIT`, `SUSUT_PROSES_PCT` di Asumsi dan `PROSES_KAP` di Operasi; baris kosong tidak tampil di paket lain). `UM_PRINSIPAL` diubah jadi rumus di `susunan_prd13.py` (pola OPS-31) supaya saldo pembuka uang muka ikut arus kas.

## Celah registry yang ditemui
Celah yang sudah dikenal (pembagi memo tanpa penjaga, `JAM_AWAK_UNIT`, dll.) tidak diulang. Yang baru:
1. **Pembagi L3 tanpa penjaga di jalur bukan memo.** `LOLOS_SERT` membagi dengan `LUAS_KONTRAK` dan mengalir ke `HARGA_LOKAL`; `PORSI_GAGAL_UJI` membagi dengan `DAYA_MINIMUM_PCT` dan mengalir ke `USANG_PCT`. Produk tanpa kontrak penangkar atau tanpa uji kecambah (komoditas asalan, kemasan eceran) membuat galat di harga beli. Diakali dengan mengisi luas kontrak kecil untuk semua produk dan daya kecambah komoditas = minimumnya; dicatat di sini.
2. **Kadar air kemungkinan dihitung dua kali.** `HARGA_BELI_KERING` membagi harga harian dengan `FAKTOR_KERING` (harga per kg kering), tetapi dikalikan `BELI_UNIT` dalam kg basah; `SUSUT_PROSES_PCT` (susut pengeringan) juga mengurangi kg layak. Untuk porsi harian, susut air membebani biaya dua kali. Perlu keputusan pemilik: harga per kg basah atau per kg kering.
3. **Pembagi engine E1 tanpa penjaga di baris laporan.** `TRIP` membagi dengan `DROP_TRIP` dan `KAP_MUAT` walau `PORSI_SENDIRI` nol; `UTIL_RUANG` membagi dengan `KAP_RUANG` dan mengalir ke `FAKTOR_SERAP`. Kanal tanpa armada sendiri dan paket tanpa data ruang simpan menghasilkan galat. Diakali dengan mengisi drop per trip dan muatan untuk pabrik pakan serta ruang simpan.
4. Catatan: `BIAYA_LANDED_CABANG` berlabel "di cabang" tetapi rumusnya `HARGA_BELI` tanpa dimensi kanal; `KG_KIRIM_CABANG` tidak tersambung ke engine (hanya cek AKTUAL).

## Belum selesai
- Tidak ada kunci hitung tangan untuk PRD-13.
- Celah 2 (kadar air dua kali) belum diputuskan pemilik. Isian pengakal celah 1 dan 3 sudah dicabut (lihat bagian "Pengganjal dicabut (Des 2026)"); angka cerita di atas adalah angka sebelum pencabutan.
- Lembar Ringkasan, Sensitivitas, Register Node, dan skenario 12 bulan belum ada untuk paket ini.

## Pengganjal dicabut (Des 2026)
Dasar: `kerja/PENJAGA-PEMBAGI.md` bagian 4 no. 1-4 (pembaginya kini dijaga). `kerja/RUTE-PRODUK.md` bagian 5 tidak memuat PRD-13 (E1 tidak diberi penanda rute), jadi tidak ada penanda `TIDAK_LEWAT` yang diisi. Pembanding: mesin atas masukan lama di `/tmp/p13_lama/keluaran` (sama dengan `keluaran/` lama).

Dicabut (4 butir, 17 baris isian; `skenario_prd13/tulis_masukan.py`, komentar di tempat):
1. Kontrak penangkar komoditas asalan (5 ha, hasil 6.000 kg/ha, lolos 100%, harga kontrak 4.900) dan kemasan eceran (1 ha, 1.500 kg/ha, lolos 0,9 ha, harga kontrak 22.000): luas, hasil, luas lolos, dan harga kontrak tidak diisi. `LOLOS_SERT` dan `PORSI_KONTRAK` kedua produk menjadi 0; dibeli penuh dengan harga harian setara kering.
2. Daya kecambah dan daya minimum komoditas (0,80 = 0,80): tidak diisi; `PORSI_GAGAL_UJI` tetap 0.
3. Drop per trip (1) dan muatan (10.000 kg) pabrik pakan: tidak diisi; `TRIP` tetap 0 (porsi armada sendiri nol).
4. Ruang simpan per kg (4 produk) dan kapasitas ruang (220 palet): tidak diisi; `UTIL_RUANG` 0,615 / 0,527 / 0,434 menjadi 0. Faktor serap tetap 1 / 1 / 0,883 karena utilisasi aktivitas (0,876 / 0,953 / 0,750) selalu lebih tinggi; `CEK_KAP_RUANG` tetap 0.

Dibiarkan: tidak ada butir PRD-13 berstatus BELUM. Celah 2 (kadar air dua kali) dan 4 bukan pengganjal. Ragu, tidak diubah: `PORSI_PRINSIPAL` masih memberi komoditas 30% dan kemasan eceran 100% dari penangkar kontrak; baris itu hanya dipakai rabat dan klaim prinsipal (keduanya nol di paket ini), jadi tidak mengubah angka, tetapi ceritanya kini tidak sejalan. Keputusan pemilik: apakah kemasan eceran memang dari kontrak penangkar (bila ya, butir 1 untuk kemasan perlu dikembalikan sebagai data nyata, bukan pengganjal).

Dikembalikan: tidak ada. Sesudah pencabutan: cek neraca 0 / 1e-18 / 0 (sama dengan sebelumnya), 0 sel GALAT, `galat.csv` hanya peringatan K-03 yang sama, semua CEK yang dinilai tetap nol.

Pengaruh ke angka (juta Rp, sebelum → sesudah):

| | Jan | Feb | Mar |
|---|---|---|---|
| Laba bersih | 207,78 → 202,70 (−5,07) | 246,61 → 237,14 (−9,47) | 58,55 → 53,12 (−5,43) |
| Jumlah aset | 6.086,14 → 6.083,12 (−3,01) | 6.717,88 → 6.706,41 (−11,47) | 6.025,35 → 6.001,27 (−24,08) |
| Beban pokok | +6,50 | +12,15 | +6,96 |

- Butir 2-4 tidak mengubah satu pun angka hitungan selain baris isian itu sendiri dan turunan langsungnya (`RUANG_PAKAI`, `UTIL_RUANG`, `MUATAN_TRIP` pabrik pakan); diuji dengan menjalankan mesin atas masukan yang hanya mencabut butir 2-4 (45 sel berbeda, semuanya baris itu).
- Seluruh perubahan berarti berasal dari butir 1: isian itu bukan pengganjal netral karena membawa harga. Harga beli komoditas naik dari campuran kontrak 4.900 dan harian ke harga harian setara kering (4.600 / 0,882 = 5.213; Feb 5.440; Mar 5.100), pembelian komoditas +9,4 / +16,2 / +6,0 juta. Kemasan eceran turun dari campuran kontrak 22.000 ke harian 21.000 (faktor kering 1), pembelian −1,35 juta tiap bulan. Pendapatan tidak berubah. Beban pokok naik, laba bersih turun sebesar kenaikan itu setelah pajak; aset turun karena kas keluar lebih banyak (kas −4,5 / −15,5 / −25,7 juta) dan sebagian diimbangi persediaan komoditas yang lebih mahal.

Workbook: `model/susunan_prd13.py` tidak diubah. `model/uji_ubah_prd13.py` kasus kedua: harga kontrak komoditas 5.200 diganti harga kontrak kedelai 13.500 (sel komoditas tidak lagi ada di workbook). `bash model/uji_prd13.sh`: 0 galat dari 2.969 rumus, Excel lawan mesin cocok 2.988 dari 2.988, cek neraca dan jumlah cek 0 tiap bulan. Jumlah sel turun dari 3.087 karena baris yang kini kosong tidak tampil (34 baris: ruang simpan, cek ruang, drop dan muatan pabrik pakan, isian dan turunan kontrak komoditas dan kemasan, daya kecambah komoditas). `python3 model/uji_ubah_prd13.py`: 7 dari 7 kasus cocok penuh.

