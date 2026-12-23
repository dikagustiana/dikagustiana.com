# CATATAN PAKET PRD-71 (data REKAAN, 3 bulan BP Jan–Mar 2027)

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya hanya dua: workbook Excel sama dengan mesin hitung sel demi sel, dan uji ubah asumsi (Excel dan mesin diubah sama, lalu dibandingkan lagi). Ini bukan back test. Status: usulan.

## Cerita bisnis rekaan
Pabrik farmasi tanpa nama. Satuan produk kotak. Tiga produk:
- **obat produksi sendiri**: bahan aktif impor 0,0031 kg, eksipien 0,006 kg, satu set kemasan per kotak;
- **obat lisensi prinsipal**: bahan aktif 0,009 kg, eksipien 0,008 kg, satu set kemasan; royalti 6% dari pendapatan neto, minimum 450 juta per bulan, dibayar 45 hari;
- **jasa produksi maklon**: bahan aktif dan eksipien milik pemberi maklon; pabrik hanya menambah 0,25 set kemasan per kotak. Tarif jasa 8.000 per kotak.

Tiga tahap: granulasi dan pencampuran, kompresi dan pengisian, kemas (dua lini, dua shift, 7,5 jam). Kanal: distributor, rumah sakit dan program jaminan, apotek dan klinik, pemberi maklon.
- Bahan aktif: nilai pabean 80 USD/kg, bea masuk 5%. Kurs 16.200 / 16.350 / 16.300; kurs catat 16.100. Memo selisih kurs 27 / 36 / 27 juta.
- Pendapatan 18,2 / 22,2 / 23,8 miliar. Laba kotor 54,2% / 59,0% / 57,0%. Laba bersih 3,85 / 6,22 / 6,65 miliar.
- Royalti 450 / 523 / 570 juta. Januari minimum mengikat (6% hanya ±420 juta).
- 15% biaya SDM tidak langsung dan staf pabrik dikapitalisasi sebagai aset pengembangan (138,5 juta per bulan, amortisasi 60 bulan). Saldo pembuka 6 miliar, sisa masa 40 bulan. Aset pengembangan 5,99 / 5,97 / 5,95 miliar.
- Penentu kapasitas: tahap kemas. Utilisasi 69,8% / 91,9% / 83,5%, normal 80%. **Januari menganggur**: beban kapasitas menganggur 355 juta. Januari menurunkan stok barang jadi pembuka.
- Rabat 3–10% dan retur 0,5–2,5% terutang 60 dan 45 hari; hak pengembalian 20–25% (retur kedaluwarsa umumnya dimusnahkan). Kedaluwarsa 0,2–0,3% stok per bulan; cadangan usang bahan dan barang jadi.
- Tarif pool mengikuti jam mesin diisi untuk listrik, air, dan pemeliharaan mesin.
- Kas 20,0 / 13,6 / 15,9 miliar, di atas kas minimum 5 miliar. Februari arus kas operasi −4,2 miliar karena piutang rumah sakit (90 hari) naik bersama penjualan. Rekening koran tidak terpakai.
- `tb_awal.csv` berjumlah nol dan dibangkitkan dari angka yang sama dengan `saldo_awal.csv`; saldo laba pembuka sebagai penyeimbang.

Pembangkit: `skenario_prd71/tulis_masukan.py`. Lapis umum mengikuti struktur PRD-03/PRD-61 dengan besaran baru.

## Input lapis khusus
- **Dihidupkan: 50 dari 51 baris ASUMSI L3.** `PORSI_BERSAMA_PABRIK` terisi 1, tetapi workbook memakai SATUKAN engine, jadi barisnya tidak tampil.
- **Tidak dihidupkan:** `PORSI_INTERNAL_C` (celah PRD-61 no. 1, sama persis); 8 baris AKTUAL (semua bulan BP).
- **Engine diisi langsung** (tanpa pengisi lapis 3): LUAS_PRODUK, POOL_AIR_DASAR, POOL_PEML_BANG_DASAR, POOL_RT_PABRIK_DASAR, tiga tarif pool, POOL_VAR_PCT, SISA_MASA_PENGEMBANGAN_AWAL. Tidak dipakai: SHIFT_CADANGAN (tampil kosong; dipakai uji ubah kasus 4), BASIS_UPAH, HC_HARIAN.
- Blok engine yang hidup: rabat dan retur terutang, hak pengembalian, cadangan usang, harga USD, rework, penghapusan, **royalti**, **pengembangan**.

## Hasil mesin dan cek
- Cek neraca 0 tiap bulan (sisa Decimal ≤ 1e-16). **Tidak ada galat, termasuk galat memo.** Hanya 3 peringatan BERIKUT di bulan terakhir.
- Cek yang dinilai mesin semuanya 0, termasuk CEK_KAP, CEK_KAP_UNIT, CEK_JAM_ORANG, CEK_MUTASI_BAHAN, CEK_UPAH_UTUH, L1.9.CEK_HC, CEK_ROU_TUJUAN, CEK_TERPETAKAN. CEK_KAP_UNIT nol karena jam mesin per kotak dibuat sama untuk semua produk.
- Cek L3 (8 baris) semuanya merujuk AKTUAL kosong; mesin menandainya "TIDAK dinilai". Nilainya bukan nol, tetapi tidak bermakna di bulan BP (celah yang sudah dikenal).

## Celah registry yang ditemui (registry tidak diubah)
**Baru: 4.**
1. **Peta pos beban pokok tidak lengkap.** `FSLI_2` hanya obat sendiri + lisensi. Beban pokok jasa maklon, beban cadangan usang, dan beban hak pengembalian tidak punya peta pos; piutang bruto engine (rabat + retur) juga tidak.
   - Bukti Januari: `L1.15.HPP` − (FSLI_2 + FSLI_13 + FSLI_14 + FSLI_16) = 925,6 juta = HPP maklon 896,6 + beban usang 31,3 − hak kembali 2,3.
2. **`FSLI_13` berlabel "Beban riset dan pengembangan", tetapi engine membebankan `AMORT_PENGEMBANGAN` ke beban pokok** (`IF_HPP`). Workbook mengikuti engine.
3. **Catatan `REJECT_PS` tidak sesuai engine.** Catatan: yield di bawah standar menjadi beban kerugian produksi abnormal. Di engine, biaya reject menempel ke biaya per kotak (input > output). `AFKIR` hanya dari penghapusan kedaluwarsa, yang dipetakan `FSLI_14` sebagai kerugian produksi abnormal.
   - Bukti Februari: FSLI_14 = 21,6 juta, seluruhnya afkir kedaluwarsa (10,3 + 11,4), walau reject tercatat ±22 ribu kotak.
4. **`KURS_BEDA_MEMO` memakai harga bahan aktif termasuk bea masuk.** Bea dibayar rupiah saat impor, sehingga memo selisih kurs lebih besar sebesar tarif bea (5%).

Dirujuk saja, sudah dikenal: `PORSI_INTERNAL_C` dieliminasi sebagai penjualan antar-engine (PRD-61 no. 1). `FSLI_20`/`CEK_PENG_TERPULIH` dengan nilai terpulihkan kosong = seluruh nilai buku, 5,99 miliar di Januari (pola PRD-61 no. 3). Cek pembanding aktual tidak dijaga status bulan.

## Workbook
- `model/susunan_prd71.py` memakai `susunan_e2.py` (+ `OPSI`) dan `susunan_umum_tambah.lengkapi`.
- **Berkas bersama yang diubah: `model/susunan_e2.py`, hanya ditambah di akhir** blok pilihan `BEBAN_POKOK_LISENSI`, `LIAB_LISENSI`, `TAMBAH_LISENSI`, `LISENSI`. Isinya: royalti dan utang royalti, kapitalisasi, amortisasi, dan saldo aset pengembangan, serta cek REKON liabilitas (versi beroyalti), REKON aset pengembangan, REKON arus kas investasi, dan mutasi aset pengembangan. Baris lama tidak berubah. Belum untuk paket yang juga memakai `CUKAI` (REKON_LIAB saling timpa).
- `model/uji_prd71.sh` → `p71x.xlsx`/`p71x.json`, mesin ke `/tmp/p71`. LibreOffice: 0 galat dari 2664 rumus. Excel lawan mesin: **2349 dari 2349 sel cocok**. Lembar Cek: neraca 0 dan semua baris cek 0 tiap bulan; jumlah cek 0.
- `model/uji_ubah_prd71.py`: 6 kasus. Semuanya menyentuh input lapis khusus; dua juga engine/skenario (shift cadangan, sisa masa pengembangan, skenario upah). **6 dari 6 cocok penuh** (2349/2349).
- Regresi `bash uji.sh` sesudahnya: 7800/7800, 1968/1968, kunci 87/87.

## Belum selesai
- Tanpa kunci hitung tangan. KEBIJAKAN.md bagian B–E masih kerangka (di luar tugas ini).
- Tanpa lembar Ringkasan, Sensitivitas, Register Node; tanpa skenario 12 bulan; tanpa bulan AKTUAL, jadi cek pembanding L3 belum teruji.
- Celah 1–4 belum diperbaiki di registry/engine. Blok LISENSI belum diuji bersama CUKAI.
