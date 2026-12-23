# CATATAN PAKET OPS-34 (engine E1): workbook tiga bulan, data REKAAN

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya hanya dua: workbook Excel lawan mesin hitung (sel demi sel) dan uji ubah asumsi. Status: usulan.

## Cerita bisnis rekaan
Satu diler mobil dengan ruang pamer, gudang unit dan suku cadang, dan bengkel. Ada tiga produk: unit baru (dibeli dari prinsipal utama, dibiayai wholesale financing 80% dari saldo persediaan), unit bekas (dari tukar tambah, tanpa prinsipal), dan suku cadang (dari dua prinsipal). Ada tiga kanal: tunai, leasing, dan korporasi. Volume dihitung dari SPK terbuka x konversi ke faktur x pemenuhan. Bengkel menjual jam servis dan jam garansi yang ditagih ke prinsipal. Refund leasing dicatat sebagai jasa pendukung ketiga. 10 mekanik dihitung dari jam hadir dan masuk SDM kelompok JUAL.

Alur tiga bulan:
- Februari: harga perolehan unit baru naik, sehingga prinsipal memberi kompensasi harga atas stok. Stok unit baru juga ditambah 5 hari untuk mengejar target.
- Maret: SPK turun dan harga daftar unit baru naik.
- THR dibayar Maret dan dividen dibayar Maret.

Angka utama per bulan (Jan, Feb, Mar):

| Pos | Jan | Feb | Mar |
|---|---|---|---|
| Pendapatan | Rp17,2 M | 16,5 M | 12,7 M |
| Laba kotor | 1,81 M | 1,63 M | 1,37 M |
| Laba bersih | 888 jt | 728 jt | 561 jt |
| Kas akhir | 4,1 M | 4,4 M | 6,0 M |
| Wholesale financing | 8,8 M | 8,8 M | 6,7 M |

Margin kotor sekitar 10-11%. Rekening koran tidak terpakai. Kas Maret naik karena stok unit turun mengikuti SPK. Tanpa nama perusahaan, orang, merek, atau kota; "ATPM" dipakai sebagai istilah umum untuk prinsipal.

Masukan: `masukan/` dibuat `skenario_ops34/tulis_masukan.py`. Lapis umum disalin dari masukan OPS-31 lalu disesuaikan:
- jumlah karyawan, DSO, DPO 7 hari, dan tanda jadi SPK (uang muka pelanggan);
- PPN, PPh 25, dividen, dan kas minimum;
- promosi dan program armada (listing) untuk kanal korporasi;
- sewa ruang pamer tambahan mulai Februari;
- aset `perlengkapan toko baru` diganti nama menjadi `peralatan bengkel baru` (tujuan JUAL);
- utang SDM diskalakan menurut jumlah karyawan.

Saldo laba pembuka adalah penyeimbang. `tb_awal` berjumlah nol dan selaras `saldo_awal` (diperiksa skrip).

## Input lapis khusus
- **Dihidupkan:** semua 33 baris ASUMSI L3.OPS34:
  - SPK dan konversi, harga daftar, diskon;
  - harga perolehan atau appraisal, PDI (jam dan tarif), rekondisi, BBN aktual dan BBN dalam OTR, rusak dan kurang terima;
  - waktu tunggu, siklus, hari pengaman dan tambahan, umur lama, potongan NRV, selisih opname;
  - porsi dan bunga wholesale;
  - capai target, tarif rabat, insentif per unit, hari tagih;
  - unit masuk bengkel per hari, jam per unit, kapasitas jasa, jam hadir mekanik, tarif servis dan garansi;
  - nilai pembiayaan dan persen refund leasing.
- **Diisi nol atau kosong dengan sengaja:**
  - `KAPASITAS_JASA[refund]`: refund tidak memakai jam mekanik;
  - selisih terima, opname, dan insentif untuk unit bekas;
  - `HARI_STOK_TAMBAH` selain unit baru bulan Februari.
- **Tidak dihidupkan:** tiga baris AKTUAL (`STOK_OPNAME`, `RABAT_DITERIMA`, `JAM_DITAGIH`). Mesin mengosongkan AKTUAL di bulan BP. Akibatnya `CEK_ARUS_STOK`, `CEK_RABAT`, dan `CEK_JAM_TERJUAL` bukan nol tetapi berstatus "TIDAK dinilai" di `keluaran/cek.csv`. Ketiganya tidak ditampilkan di workbook.
- **Engine yang diisi langsung** (tidak punya pengisi L3 di paket ini):
  - penjualan: pemenuhan, promo (aksesori hadiah unit baru), retur dan layak jual suku cadang, komisi saluran;
  - garansi diler unit bekas (`GARANSI_PCT`), bahan habis pakai bengkel (`BIAYA_JASA_UNIT`);
  - seluruh blok pengiriman;
  - kapasitas dan jam aktivitas gudang, ruang simpan, ongkos masuk, penghapusan suku cadang;
  - prinsipal: porsi prinsipal, klaim rusak, klaim ditolak, PP (kompensasi harga) Februari, uang muka prinsipal;
  - pool gudang, `PORSI_BERSAMA` = 1.
- **Kapasitas menganggur:** utilisasi penentu 0,893 / 0,945 / 0,696 (aktivitas ambil dan kemas, jam orang). Kapasitas normal 0,85, sehingga faktor serap 1 / 1 / 0,819 dan kapasitas menganggur hanya Maret, Rp20,6 juta. Tarif pool mengikuti jam alat diisi untuk listrik, air, dan pemeliharaan alat. Utilisasi mekanik (analisis) 0,85 / 0,80 / 0,71 untuk servis.

## Hasil mesin (`keluaran/`)
- Cek neraca 0 tiap bulan (sisa pembulatan Decimal di bawah 1e-16).
- **Galat memo:** `L3.OPS34.UTIL_MEKANIK[v=refund]` bagi nol di tiga bulan (3 sel), karena `KAPASITAS_JASA[refund]` kosong. Baris ini analisis dan tidak masuk laporan. Di workbook sel itu tidak tampil (pembangkit mencatat "bagi nol statis"). Peringatan lain hanya `STOK_TARGET` memakai BERIKUT di bulan terakhir (K-03).
- Semua CEK yang dinilai (engine dan lapis umum) bernilai nol. CEK yang tidak dinilai: tiga CEK AKTUAL di atas, ditambah `CEK_PERS_GL` dan `CEK_PENY` (merujuk AKTUAL).

## Bukti workbook (`model/`)
- `uji_ops34.sh`:
  - LibreOffice 0 galat (2823 rumus);
  - Excel lawan mesin 2688 dari 2688 sel cocok;
  - cek neraca 0 dan jumlah cek 0 tiap bulan.
- `uji_ubah_ops34.py`: 7 kasus, semua cocok penuh 2688/2688. Lima kasus menyentuh input lapis khusus (37 sel L3), satu kasus menyentuh engine, satu kasus skenario.
- `susunan_e1.py` dipakai apa adanya. Blok jasa pendukung dan garansi sudah ditambahkan agen OPS-32 sesaat sebelum paket ini disusun; tidak ada berkas bersama yang saya ubah.
- Regresi `uji_ops31.sh` tetap cocok penuh: 2307/2307 lawan mesin dan 111/111 lawan kunci.

## Celah registry yang ditemui (tidak diubah)
1. **Refund leasing masuk pendapatan usaha.** `L3.OPS34.REFUND_PER_UNIT` mengisi `TARIF_JASA[v=refund]`, sehingga refund masuk `PDPT_JASA`, yaitu pendapatan usaha (jasa pendukung). Padahal `L3.OPS34.PENDAPATAN_REFUND` menunjuk FSLI F5 "Pendapatan lain – insentif leasing". Workbook mengikuti mesin. Bukti: Jan Rp171,3 juta ada di baris Pendapatan jasa pendukung.
2. **Volume refund tidak terkait unit leasing.** Volume refund diisi lewat `UNIT_ENTRY_HARI[refund] x HARI_KAL x JAM_PER_ENTRY[refund]` ("unit masuk bengkel per hari"), tidak terkait unit yang benar-benar dijual lewat leasing. Bukti Jan: volume refund 40,3 lawan unit baru leasing terjual 38,0. Penyusun harus menyelaraskan secara manual.
3. **`KAPASITAS_JASA[refund]` tidak punya pilihan yang benar.** Bila dikosongkan, `UTIL_MEKANIK[refund]` bagi nol tanpa penjaga. Bila diisi, kapasitas itu ikut `HC_MEKANIK` (masuk `L1.9.HC_KHUSUS[k=JUAL]`) dan menambah gaji mekanik fiktif.
4. **Biaya bengkel menanggung seluruh SDM kelompok JUAL.** `BIAYA_MEKANIK_UNIT`, `LABA_BENGKEL`, dan `LABA_KOTOR_DILER` mengurangkan seluruh `L1.9.BIAYA_SDM[k=JUAL]`, padahal kelompok itu juga memuat 14 tenaga penjual (`HC_DASAR`). Akibatnya biaya mekanik dan laba bengkel terdistorsi sekitar 14/24. Ini temuan yang sama dengan OPS-30 butir 2.
5. **`MARGIN_UNIT_BARU` menambahkan refund ke semua unit baru.** `REFUND_PER_UNIT` ditambahkan ke setiap unit baru, termasuk unit tunai dan korporasi yang tidak memberi refund. Pos memo.
6. **BBN dalam harga OTR tidak punya pasangan biaya.** Hanya selisih BBN (aktual dikurangi BBN dalam OTR) yang dikapitalisasi. Bila harga daftar adalah harga OTR, BBN yang ditagih ke pelanggan menjadi pendapatan tanpa biaya. Bila harga daftar tanpa BBN, input `BBN_DALAM_OTR_UNIT` tidak bermakna. Skenario ini memperlakukan harga daftar tanpa BBN dan hanya mengisi selisih kecil (Rp300 ribu per unit baru).
7. **Satuan unit bercampur di engine.** `UNIT_KANAL` dan aktivitas gudang menjumlahkan mobil dan butir suku cadang dalam satu satuan "unit". Drop, trip, dan jam aktivitas didominasi suku cadang. Ini sifat engine E1 untuk produk bersatuan beda, bukan galat hitung.
8. **SPK untuk suku cadang.** `SPK_TERBUKA` dan `KONVERSI_SPK` adalah satu-satunya jalur volume lapis khusus. Volume suku cadang terpaksa diisi sebagai "SPK" (pesanan butir).
9. **CEK lapis khusus belum bisa diuji.** Tiga baris CEK lapis khusus hanya bermakna di bulan AKTUAL; di skenario BP tidak bisa diuji.

## Yang belum selesai
- Kunci hitung tangan OPS-34 (pola `backtest/OPS-31`): belum ada.
- `KEBIJAKAN.md` paket ini masih kerangka (bagian B–E belum ditulis; sengaja tidak dikerjakan di tugas ini).
- Lembar Ringkasan, Sensitivitas, dan Register Node untuk OPS-34 belum ada.
- Workbook hanya menampilkan input yang terisi. Input yang kosong di skenario (mis. `KAPASITAS_JASA[refund]`, retur unit mobil, harga USD) tidak punya baris di Excel, sehingga tidak bisa diubah dari workbook.
