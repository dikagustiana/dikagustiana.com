# CATATAN PAKET PRD-02 (engine E3, data REKAAN)

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya hanya dua: workbook Excel lawan mesin hitung, dan uji ubah asumsi. Angka di sini adalah usulan rekaan, bukan angka yang disetujui.

## Cerita bisnis rekaan
Pabrik makanan beku olahan. Tiga produk (daging olahan beku, ikan olahan beku, siap saji beku; satuan kg, dijual per pak 500 g, 400 g, dan 1 kg), empat kanal (ritel modern, horeka dan institusi, distributor beku, daring). Alir enam tahap: thawing, penggilingan, pembentukan, pemasakan, pembekuan, pengemasan. Protein beku dibeli per kg netto berglazing. Produk ikutan: trimming dan produk turun kelas.
- Januari: stok jadi pembuka besar, produksi rendah. Utilisasi tahap penentu (pemasakan) 77% < kapasitas normal 82%, jadi **kapasitas menganggur Rp 8,2 jt**.
- Februari: penjualan sepi, produksi menumpuk stok untuk Maret.
- Maret: ramai menjelang hari raya. Pemasakan melewati jam shift dasar (106%), jadi **1 shift tambahan** terbuka. THR dibayar, dividen Rp 200 jt. Kas turun ke minimum Rp 400 jt, rekening koran terpakai Rp 473 jt dari plafon Rp 800 jt.
- Pendapatan Rp 2,64 / 1,82 / 3,36 M. Laba kotor 17–20%. Laba bersih Rp 103 / 60 / 227 jt.

Lapis umum disalin dari masukan PRD-01. Anggota aset dan sewa dinamai ulang, besaran disesuaikan, dan baris berkanal ditulis ulang. Saldo laba pembuka menjadi penyeimbang neraca pembuka. Pembangkit: `skenario_prd02/tulis_masukan.py`. Skrip itu juga memeriksa:
- tb_awal berjumlah nol dan selaras dengan saldo_awal;
- dimensi dan anggota setiap isian benar;
- tidak ada sel engine yang diisi padahal punya pengisi di lapis 3.

## Input lapis khusus
- **Dihidupkan, 31 ASUMSI:** semuanya. BERAT_PAK, GLAZING, HARGA_PROTEIN (berubah per bulan), RESEP_PROTEIN, DRIP, REND_GILING, KOEF_TRIMMING, JAM_GILING, PORSI_PENGISI, SELISIH_TAKARAN, REND_BENTUK, REWORK_BENTUK, LOSS_MASAK, GAS_KG, MINYAK_KG, HARGA_ENERGI_L3, LISTRIK_BEKU, JAM_BEKU, REND_BEKU, REJECT_KEMAS, KOEF_TURUN_KELAS, KEMASAN_PAK, KARTON_PAK, HARGA_IKUTAN_L3 (berubah per bulan), BIAYA_OLAH_IKUTAN, HENTI_TAHAP, JAM_ORANG_TAHAP, KAP_NORMAL_L3, HARI_STOK_JADI, KEDALUWARSA, UMUR_SIMPAN.
- **Tidak dihidupkan, 11 AKTUAL:** semua bulan berstatus BP. Barisnya TERIMA_AKTUAL, KELUAR_AKTUAL, DRIP_AKTUAL, TRIMMING_AKTUAL, TIMBANG_AKTUAL, LOSS_MASAK_AKTUAL, PAK_AKTUAL, REJECT_AKTUAL, JAM_JALAN_AKTUAL, JADI_AKTUAL, HPP_GL.
- **Diisi di sel engine karena tidak punya baris lapis 3:**
  - harga jual, diskon, klaim, retur;
  - lini, shift, jam shift, basis upah;
  - shift cadangan dan biayanya;
  - jam mesin thawing, bentuk, masak, dan kemas;
  - uap pemasakan siap saji dan listrik ruang kemas;
  - harga bahan selain protein, hari stok bahan dan WIP;
  - pool dasar dan ketiga tarif pool per jam mesin (listrik, air, pemeliharaan mesin);
  - ORANG_PER_LINI dan HC_HARIAN.
- **Input engine yang dibiarkan kosong:** KAP_JAM. Akibatnya L2.E3.CEK_KAP_UNIT (dinilai YA) negatif di 18 sel. Ini input pembanding, sama dengan PRD-01 K-20, dan tidak masuk laporan.

## Hasil mesin dan galat memo
- CEK_NERACA bernilai 0 di ketiga bulan.
- Galat hanya ada di L3.PRD02.LOSS_TAK_JELAS, 9 sel (3 produk x 3 bulan). Penyebabnya pembagian dengan KELUAR_AKTUAL yang kosong di bulan BP. Baris ini pos memo dan tidak masuk laporan.
- Semua cek bertanda dinilai YA bernilai nol, kecuali CEK_KAP_UNIT (lihat di atas).
- Cek yang merujuk AKTUAL tidak nol di bulan BP, dan memang tidak dinilai. Barisnya:
  - lapis 3: CEK_FORMULA, CEK_PAK, CEK_TERIMA, CEK_PERS_JADI, CEK_JAM_JALAN;
  - engine: CEK_MASSA, CEK_SUSUT_UKUR, CEK_MASSA_RANTAI, CEK_PAKAI_GL;
  - lapis 1: L1.11.CEK_PENY.

## Bukti workbook (`model/susunan_prd02.py`, `uji_prd02.sh`, `uji_ubah_prd02.py`)
- LibreOffice menghitung ulang 2.992 rumus dengan 0 galat.
- Excel lawan mesin: **2.946 dari 2.946 sel cocok**.
- Workbook: cek neraca 0 dan jumlah cek 0 di setiap bulan.
- Uji ubah asumsi: **7 dari 7 kasus cocok penuh**. Enam kasus menyentuh input lapis khusus.
- Regresi `uji_prd01.sh` tetap cocok: 2.091 dari 2.091 sel lawan mesin, 87 dari 87 lawan kunci.
- `susunan_e3.py` dipakai apa adanya. Tidak ada berkas bersama yang diubah.

## Celah registry yang ditemui (registry tidak diubah)
1. **KOEF_TURUN_KELAS.** Labelnya "porsi reject kemas dijual turun kelas", tetapi `masuk_ke` mengarah ke KOEF_IKUTAN, yaitu bagian dari **masuk tahap kemas**. Kalau diisi sebagai porsi dari reject (mis. 60%), CEK_REND menjadi negatif. Di skenario ini nilainya diisi sebagai bagian dari masuk tahap dan dijaga ≤ REJECT_KEMAS. Label atau rumusnya perlu diputuskan pemilik.
2. **LOSS_TAK_JELAS** membagi dengan KELUAR_AKTUAL tanpa penjaga nol, sehingga galat di setiap bulan BP.
3. **Pengisi dan minyak** masuk lewat RESEP_KELUAR (per kg jadi), jadi massanya tidak ikut rantai rendemen. Arti RESEP_PROTEIN ("protein per kg masuk tahap pertama") juga kabur kalau nilainya di bawah 1.
4. **REND_KUM dan REND_PROTEIN_KUM** punya rumus yang sama persis. Barisnya ganda.
5. **Energi jenis "uap"** ada sebagai anggota, tetapi tidak punya baris pemakaian lapis 3. Pemakaiannya diisi langsung di sel engine.
6. **Komponen per pak** di Unit Economics tidak berjumlah sama dengan BIAYA_UNIT. Kredit produk ikutan tidak punya baris per pak, dan BIAYA_UNIT memakai HPP rata-rata stok. Hal yang sama terjadi di PRD-01.

## Belum selesai
- Tidak ada kunci hitung tangan dan tidak ada KEBIJAKAN.md lengkap. Bagian B–E kerangka KEBIJAKAN memang tidak dikerjakan.
- Skenario 12 bulan dan lembar Ringkasan, Sensitivitas, Register Node belum ada.
- Celah 1 sampai 4 menunggu keputusan pemilik.
