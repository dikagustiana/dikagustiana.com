# CATATAN PAKET OPS-36 (engine E1): workbook tiga bulan, data REKAAN

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya hanya dua: workbook Excel lawan mesin hitung (sel demi sel) dan uji ubah asumsi. Status: usulan.

## Cerita bisnis rekaan
Distributor perangkat TI dua tingkat dengan satu gudang pusat. Ada empat kelompok barang: laptop dan desktop, server dan penyimpanan, komponen, dan perangkat jaringan. Semua diimpor dari dua prinsipal (perangkat dan jaringan) dengan harga USD, lalu dijual ke tiga kanal: reseller, proyek special bid, dan system integrator. Pembiayaan impor (trust receipt) menutup 60% saldo laptop dan server.

Alur tiga bulan:
- Februari: prinsipal perangkat menurunkan harga laptop (USD 520 → 502, price protection 290 rb x 80% atas stok awal), dan harga daftar laptop ikut turun. Rupiah melemah (16.000 → 16.250). Stok perangkat jaringan ditambah 7 hari untuk mengejar target sell-in. Rekening koran terpakai 2,72 M karena kas menyentuh minimum.
- Maret: permintaan turun, price protection komponen, kas Rp1 M dibayarkan sebagai dividen, dan THR dibayar.

| Pos | Jan | Feb | Mar |
|---|---|---|---|
| Pendapatan | 28,22 M | 28,32 M | 22,51 M |
| Laba kotor | 1,93 M | 1,99 M | 1,58 M |
| Laba bersih | 640 jt | 635 jt | 381 jt |
| Kas akhir (minimum 3 M) | 4,14 M | 3,00 M | 6,62 M |

Margin kotor sekitar 7%. Tanpa nama perusahaan, orang, merek, atau kota.

Masukan: `masukan/` dibuat `skenario_ops36/tulis_masukan.py`. Lapis umum disalin dari OPS-31 lalu disesuaikan: jumlah karyawan, kurs bulanan `L1.1.KURS`, DSO/CKPN/PPN per kanal, DPO 30, uang muka proyek, capex `rak gudang tambahan` (nama baru dari `perlengkapan toko baru`), sewa `kantor cabang penjualan` (nama baru dari `ruang pamer`), plafon rekening koran, beban umum, PPh 25, dan dividen. Saldo laba pembuka adalah penyeimbang. `tb_awal` berjumlah nol dan selaras dengan `saldo_awal`; skrip memeriksanya.

## Input lapis khusus
- Dihidupkan: semua 35 baris ASUMSI L3.OPS36. Isinya: harga daftar, diskon, pemenuhan dari stok, porsi pesanan ditahan kredit, RMA dan layak jual, garansi, rute armada (drop, porsi armada sendiri, km, BBM, tol, jam trip), harga USD, kurs acuan PO, bea, angkut impor, waktu tunggu, siklus, hari pengaman dan tambahan, rusak dan kurang terima, selisih opname, umur lama, NRV, target sell-in dan tarif rebate, MDF, backend special bid, selisih harga dan porsi berhak price protection, klaim rusak, klaim ditolak, dan hari tagih.
- Sel yang sengaja kosong: backend bid komponen, kombinasi komponen x special bid (tidak dijual), serta selisih harga prinsipal untuk server dan jaringan.
- Tidak dihidupkan: lima baris AKTUAL (`STOK_OPNAME`, `RABAT_DITERIMA`, `NILAI_FAKTUR_PRINSIPAL`, `SELL_OUT_SERI`, `HPP_KOTOR_SERI`). Di bulan BP mesin mengosongkannya. Karena itu `CEK_ARUS_STOK`, `CEK_RABAT`, `CEK_PO_FAKTUR`, `CEK_SELL_OUT`, dan `CEK_BPP_KOTOR` berstatus "TIDAK dinilai" dan tidak tampil di workbook.
- Engine yang diisi langsung tanpa pengisi L3: volume pesan, promo, komisi saluran, ukuran drop, kapasitas muat, perawatan, tarif angkut, BBM, kapasitas dan jam per unit (kecuali jam orang muat dan kirim, yang diisi `JAM_AWAK_UNIT`), ruang, kapasitas normal, hapus, porsi prinsipal, uang muka prinsipal, pembiayaan persediaan, luas produk, tarif borongan, dan pool gudang termasuk tarif pool mengikuti jam alat (listrik, air, pemeliharaan alat).
- Kapasitas menganggur: utilisasi penentu 0,894 / 0,967 / 0,701, kapasitas normal 0,85. Faktor serap 1 / 1 / 0,825, sehingga kapasitas menganggur Maret Rp46,7 juta.

## Hasil mesin (`keluaran/`)
- Cek neraca 0 tiap bulan, dengan sisa pembulatan Decimal di bawah 1e-16.
- Galat: tidak ada, termasuk di pos memo. `galat.csv` hanya berisi peringatan `STOK_TARGET` BERIKUT di bulan terakhir.
- Semua CEK yang dinilai bernilai nol. Yang tidak dinilai: lima CEK AKTUAL di atas, ditambah `CEK_PERS_GL`, `CEK_PENY` (sampai 20 jt, pola sama dengan OPS-30/32), `CEK_PENY_TUJUAN`, `CEK_ALOKASI`, `CEK_SDM_BERSAMA`, `CEK_BUNGA_KAPITAL`, `CEK_TB`, dan `CEK_NERACA`. Ketiga cek yang disebut terakhir pada praktiknya nol.

## Bukti workbook (`model/`)
- `uji_ops36.sh`:
  - LibreOffice 0 galat (3425 rumus);
  - Excel lawan mesin cocok 3339 dari 3339 sel;
  - cek neraca 0 dan jumlah cek 0 tiap bulan.
- `uji_ubah_ops36.py`: 7 kasus, semuanya cocok penuh 3339/3339.
  - 5 kasus menyentuh lapis khusus: harga dan kanal; impor USD, bea, dan kurs; stok; prinsipal dan price protection; rute.
  - 1 kasus engine dan 1 kasus skenario.
- `susunan_e1.py` tidak diubah oleh paket ini. Blok USD, kurs, dan bea (`HARGA_USD`, `L1.1.KURS`, `BEA_PCT`) sudah ditambahkan agen OPS-35 dan dipakai apa adanya.
- Regresi: `uji_ops31.sh` tetap cocok penuh (2307/2307 lawan mesin, 111/111 lawan kunci).

## Celah registry yang ditemui (tidak diubah)
Celah lama hanya dirujuk: `JAM_AWAK_UNIT` satu angka untuk semua produk (E1). Di paket ini nilainya 0,047 jam/unit, baik untuk server maupun komponen.

1. `BACKEND_BID_UNIT` hanya berdimensi `p`, masuk `INSENTIF_UNIT[p]`, lalu dikali `VOL_JUAL_P` semua kanal. Akibatnya backend special bid juga dibayar atas penjualan reseller dan SI. Bukti Jan: insentif laptop = 1.467,6 unit x (40 rb + 60 rb) = 146,8 jt, padahal unit special bid laptop hanya sekitar 330.
2. `REBATE_RATE` = pencapaian x tarif, linier dan tanpa batas atau ambang. Pencapaian dihitung bulanan dari `BELI_UNIT`. Jan pencapaian 104,6% memberi tarif 2,09% (di atas tarif 2%). Menambah stok juga menaikkan rebate, tanpa periode program (kuartal).
3. Kurs: `HARGA_BELI` memakai `L1.1.KURS` bulan itu, sedangkan `SELISIH_KURS_BAYAR` hanya memo. Utang usaha prinsipal (USD) tidak direvaluasi karena `L1.12.SELISIH_KURS` hanya mencakup kas, pinjaman, dan sewa valas. Akibatnya selisih kurs pembelian masuk persediaan/HPP, bukan laba rugi selisih kurs. Feb: selisih kurs 1,75 jt per unit server, semuanya di harga perolehan.
4. `PORSI_TAHAN_KREDIT` mengurangi `PEMENUHAN`, sehingga pesanan ditahan diperlakukan hilang, tidak tertunda ke bulan berikut, padahal labelnya "tertunda". `PENJUALAN_TERTAHAN` (722 jt Jan) hanya memo.
5. Price protection (`SELISIH_HARGA_PRINSIPAL`) tidak terhubung ke `HARGA_USD_PO` maupun `HARGA_DAFTAR`. Ketiganya harus diubah serentak oleh pengguna; tidak ada cek keselarasan.
6. `KLAIM_TERBUKA[r]` sama persis dengan `PIUTANG_PRINSIPAL[r]`, dan jumlahnya sama dengan `PIUTANG_RABAT`. Ini duplikasi pos memo.

Jumlah celah registry BARU: 6.

## Yang belum selesai
- Kunci hitung tangan OPS-36 (pola `backtest/OPS-31`) belum ada.
- `KEBIJAKAN.md` paket ini masih kerangka; sengaja tidak dikerjakan.
- Lembar Ringkasan, Sensitivitas, dan Register Node belum ada.
- Sel kosong di skenario tidak punya baris di Excel, sehingga tidak bisa diubah dari workbook. Contohnya backend bid komponen.
- Baris bulanan (mis. `HARGA_USD_PO`) harus diubah per bulan. Isian tetap untuk baris itu tidak berlaku.
