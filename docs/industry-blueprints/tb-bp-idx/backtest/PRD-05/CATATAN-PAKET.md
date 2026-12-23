# CATATAN PAKET PRD-05 (engine E3, data REKAAN)

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya hanya dua: workbook Excel lawan mesin hitung, dan uji ubah asumsi. Angka di sini adalah usulan rekaan, bukan angka yang disetujui.

## Cerita bisnis rekaan
Pabrik pakan ternak. Tiga produk: pakan unggas, pakan ruminansia, dan pakan akuakultur. Satuan produk dan bahan curah adalah ton, karung dihitung per lembar.
- Tiga kanal: peternak mitra, distributor dan toko pakan, dan peternak mandiri.
- Alir empat tahap: penggilingan, pencampuran, pelet dan pendinginan, pengemasan.
- Jagung dibeli basah, lalu dipotong refaksi dan dikeringkan. Biaya pengering ikut nilai persediaan.
- Formula per ton campuran memakai jagung dan bahan kasar, bungkil, dan premix. Produk ikutannya debu dan sisa giling.
- Tahap penentu adalah pellet mill: laju 3 ton/jam, 1 lini, 2 shift.

Jalannya tiga bulan:
- **Januari:** utilisasi pelet 83,5% < kapasitas normal 85%, jadi ada **kapasitas menganggur Rp 3,2 jt**.
- **Februari:** volume turun, tetapi hari kerjanya pendek. Utilisasi 86,7%.
- **Maret:** panen raya membuat jagung lebih murah (Rp 4,7 jt/ton) tetapi lebih basah, sehingga susut air dan refaksi naik. Utilisasi 91%. Shift cadangan pelet tidak terbuka. THR dibayar, dividen Rp 500 jt, truk dijual Rp 540 jt.
- **Angka per bulan (Januari / Februari / Maret):**
  - Pendapatan Rp 8,08 / 6,77 / 9,01 M.
  - Laba kotor 12–14%, dengan margin per ton: akuakultur tertinggi, ruminansia tipis.
  - Laba bersih Rp 486 / 330 / 637 jt.
  - Kas 2,01 / 2,23 / 1,48 M. Rekening koran dilunasi di Januari.

Lapis umum disalin dari masukan PRD-01. Anggota aset dan sewa dinamai ulang, besaran disesuaikan, dan baris berkanal ditulis ulang. Saldo laba pembuka menjadi penyeimbang neraca pembuka. Pembangkit: `skenario_prd05/tulis_masukan.py`. Skrip itu juga memeriksa:
- tb_awal berjumlah nol dan selaras dengan saldo_awal;
- dimensi dan anggota setiap isian benar;
- tidak ada sel engine yang diisi padahal punya pengisi di lapis 3.

## Input lapis khusus
- **Dihidupkan, 30 ASUMSI (semuanya):** KA_BAHAN, REFAKSI_RP, HARGA_JAGUNG, BBM_DRYER, HARGA_BBM_DRYER, HARGA_BUNGKIL, HARGA_PREMIX, HARGA_KARUNG, PORSI_FORMULA, LISTRIK_GILING, LOSS_GILING, KOEF_DEBU, HARGA_DEBU, JAM_GILING, REND_CAMPUR, SELISIH_DOSING, UAP_TON, LISTRIK_PELET, HARGA_ENERGI_L3, LAJU_PELET, FINES, SHRINK, REJECT_KARUNG, OVERWEIGHT, KARUNG_TON, HENTI_TAHAP, JAM_ORANG_TAHAP, KAP_NORMAL_L3, HARI_STOK_BAHAN, HARI_STOK_JADI.
  - Yang berubah per bulan: HARGA_JAGUNG, KA_BAHAN, REFAKSI_RP, BBM_DRYER, HARGA_DEBU.
- **Tidak dihidupkan, 11 AKTUAL:** semua bulan berstatus BP. Barisnya TERIMA_AKTUAL, BASAH_AKTUAL, KERING_AKTUAL, DOSING_AKTUAL, MASH_AKTUAL, JADI_AKTUAL, KARUNG_AKTUAL, JAM_JALAN_AKTUAL, STOK_SILO_AKTUAL, PINDAH_GL, HPP_GL.
- **Diisi di sel engine karena tidak punya baris lapis 3:**
  - harga jual, diskon, klaim, retur;
  - lini, shift, jam shift, basis upah, tarif borongan;
  - KAP_JAM untuk tahap giling, campur, dan kemas;
  - shift cadangan dan biayanya;
  - jam mesin campur, pelet, dan kemas;
  - BIAYA_IKUTAN_PCT, DIO_IKUTAN, PENGHAPUSAN_PCT, HARI_WIP;
  - pool dasar dan ketiga tarif pool per jam mesin;
  - ORANG_PER_LINI dan HC_HARIAN.
- **Pool:** semua tarif pool mengikuti jam mesin (listrik, air, pemeliharaan mesin).

## Hasil mesin dan galat memo
- CEK_NERACA bernilai 0 di ketiga bulan (sisa ±1e-17).
- **Tidak ada galat.** Yang muncul hanya 4 peringatan BERIKUT di bulan terakhir (K-03), sama dengan paket lain.
- Semua cek yang dinilai YA bernilai nol, termasuk CEK_KAP_UNIT, CEK_KAP, CEK_JAM_ORANG, CEK_REND, dan mutasi bahan, jadi, dan ikutan. KAP_JAM tahap lain diisi, jadi CEK_KAP_UNIT tidak lagi negatif seperti di PRD-01 dan PRD-02.
- Cek yang merujuk AKTUAL tidak nol di bulan BP, dan memang tidak dinilai. Barisnya:
  - lapis 3: CEK_FORMULA, CEK_JAM_JALAN, CEK_KARUNG, CEK_PERS_JADI, CEK_PINDAH_BDP, CEK_SILO, CEK_TERIMA;
  - engine: CEK_MASSA, CEK_MASSA_RANTAI, CEK_SUSUT_UKUR, CEK_PAKAI_GL;
  - lapis 1: L1.11.CEK_PENY.

## Bukti workbook (`model/susunan_prd05.py`, `uji_prd05.sh`, `uji_ubah_prd05.py`)
- LibreOffice menghitung ulang 2.654 rumus dengan 0 galat.
- Excel lawan mesin: **2.499 dari 2.499 sel cocok**.
- Workbook: cek neraca 0 di setiap bulan. Semua baris Cek bernilai 0 di setiap bulan, dan jumlah cek 0.
- Uji ubah asumsi: **8 dari 8 kasus cocok penuh**. Tujuh kasus menyentuh input lapis khusus.
- Regresi `uji_prd01.sh` tetap cocok: 2.091 dari 2.091 sel lawan mesin, 87 dari 87 lawan kunci.
- `susunan_e3.py` dipakai apa adanya, dan tidak ada berkas bersama yang diubah. Baris engine yang hidup di paket ini disisipkan di `susunan_prd05.py`: KAP_JAM, KAP_BULAN, CEK_KAP_UNIT, ORANG_PER_LINI, HC_HARIAN.

## Celah registry yang ditemui (registry tidak diubah)
1. **Satuan bercampur.** HARGA_JAGUNG berlabel "per kg", BBM_DRYER "per kg basah", dan PORSI_FORMULA "kg/kg, per kg campuran". Sebaliknya, BIAYA_FORMULA berlabel "per ton campuran", HARGA_JUAL/BIAYA_UNIT "Rp/ton", dan KARUNG_TON, LISTRIK_*, UAP_TON, serta JAM_GILING "per ton". Baris AKTUAL juga bercampur kg dan ton. Skenario ini memakai ton secara konsisten: harga jagung diisi per ton dan porsi formula per ton per ton.
2. **KA_BAHAN.** Labelnya "kadar air bahan basah", tetapi `masuk_ke` mengarah ke REFAKSI_PCT, dan HARGA_BAHAN dibagi (1 − KA). Kalau diisi dengan kadar air penuh (mis. 17%), biaya per ton bahan naik ±20% dan formula menjadi berbasis bahan kering mutlak. Di skenario ini nilainya diisi sebagai **susut air sampai kadar simpan** (3–5%). Selain itu, REFAKSI_RP dan KA sama-sama mengoreksi kadar air. Arti keduanya perlu diputuskan pemilik.
3. **LAJU_PELET.** Baris ini masuk ke KAP_JAM tanpa dimensi produk, sedangkan jam mesin pelet per produk tidak punya baris lapis 3. Keselarasan jam = 1/laju dijaga manual di skenario.
4. **CEK_KAP_UNIT.** Cek ini membandingkan input dengan kapasitas **shift dasar** (KAP_BULAN memakai JAM_TERSEDIA, bukan JAM_EFEKTIF). Begitu shift cadangan terbuka, cek ini akan negatif walaupun CEK_KAP nol. Di skenario dasar tidak ada shift terbuka, jadi efek ini tidak terlihat.
   - Bukti dari kasus ubah "laju pelet 2,6": pada Februari–Maret, SHIFT_AKTIF pelet = 1 dan CEK_KAP = 0, tetapi CEK_KAP_UNIT = −67 / −125 ton.
   - Januari juga −38 ton, karena jam pelet produk lain tetap 1/3 sementara laju 2,6 (celah 3).
5. **Tidak ada baris lapis 3** untuk kapasitas tahap selain pelet, jam mesin campur/pelet/kemas, energi tahap campur dan kemas, biaya jual debu, penghapusan barang jadi, dan hari WIP. Semuanya diisi di sel engine.
6. **Pos memo yang tidak tersambung.** SELISIH_SHRINK_RP (fsli "Beban pokok – varians") dan SELISIH_FORMULA_RP (fsli "Barang dalam proses") hanya pos memo yang bernilai 0 di BP. Keduanya tidak tersambung ke HPP atau BDP.
7. **Pajak dan formula.**
   - Pakan ternak umumnya dibebaskan PPN, tetapi lapis umum tidak membebankan PPN masukan yang tak dapat dikreditkan ke biaya. Skenario ini memakai porsi kena PPN 1, sama dengan paket lain. Perlakuan pembebasan perlu diputuskan pemilik.
   - Batas gizi formula dan durabilitas pelet dinilai di luar BP, sesuai catatan registry.

## Belum selesai
- Tidak ada kunci hitung tangan dan tidak ada KEBIJAKAN.md lengkap. Bagian B–E kerangka KEBIJAKAN memang tidak dikerjakan.
- Skenario 12 bulan dan lembar Ringkasan, Sensitivitas, Register Node belum ada.
- Skenario dasar tidak membuka shift cadangan. Blok shift hanya diuji lewat kasus ubah "laju pelet 2,6 t/jam".
- Celah 1, 2, 4, dan 7 menunggu keputusan pemilik.
