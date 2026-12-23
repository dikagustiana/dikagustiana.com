# CATATAN PAKET PRD-12 (engine E3, data REKAAN)

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya hanya dua: workbook Excel lawan mesin hitung, dan uji ubah asumsi. Angka di sini adalah usulan rekaan, bukan angka yang disetujui.

## Cerita bisnis rekaan
Pabrik pengolahan hasil tani. Empat produk (pati, minyak kasar, jagung olahan, kacang olahan; satuan kg, dijual per kg dalam sak 25 kg, minyak dalam jeriken 20 kg), tiga kanal (pabrik pengguna, distributor, ekspor; ekspor tanpa PPN keluaran). Satu bahan segar dibeli per kg bayar sesudah rafaksi 4%. Alir empat tahap: persiapan bahan, ekstraksi atau pengepresan, pengeringan, sortasi dan kemas. Minyak kasar tidak melalui pengeringan (penanda rute, lihat "Pengganjal dicabut"). Produk ikutan: ampas dan onggok, bungkil, kulit dan kotoran, grade bawah. Rendemen kumulatif bahan ke barang jadi 22% (pati), 46% (minyak), 53% (jagung), 58% (kacang).
- **Januari:** stok jadi pembuka besar, jadi produksi rendah. Utilisasi tahap penentu (ekstraksi) 70,3%, di bawah kapasitas normal 85%. Akibatnya ada **kapasitas menganggur Rp 25,1 jt**.
- **Februari:** penjualan sepi, produksi menumpuk stok untuk Maret. Utilisasi 92%.
- **Maret:** panen raya, harga bahan segar turun dari Rp 2.600 ke Rp 2.450. Ekstraksi melewati jam shift dasar (102%), jadi **1 shift tambahan** terbuka (Rp 25,2 jt). THR dibayar, kendaraan lama dijual, dividen Rp 150 jt.
- **Hasil:**
  - Pendapatan Rp 2,71 / 1,93 / 3,14 M.
  - Laba kotor 25 / 25 / 30%.
  - Laba bersih Rp 267 / 160 / 430 jt.
  - Kas akhir Rp 720 / 1.575 / 840 jt. Rekening koran dilunasi di Januari dan tidak terpakai lagi.

Lapis umum disalin dari masukan PRD-01. Aset dinamai ulang, besaran disesuaikan, dan baris berkanal ditulis ulang. Saldo laba pembuka menjadi penyeimbang neraca pembuka. Pembangkitnya `skenario_prd12/tulis_masukan.py`, yang juga memeriksa:
- tb_awal berjumlah nol dan selaras dengan saldo_awal;
- dimensi dan anggota setiap isian benar;
- tidak ada sel engine yang diisi padahal punya pengisi lapis 3;
- semua ASUMSI lapis 3 terisi.

## Input lapis khusus
- **Dihidupkan: 30 ASUMSI, yaitu semuanya.** Daftarnya KADAR_UTAMA, RAFAKSI, HARGA_BAHAN_L3 (berubah per bulan), HARGA_KEMASAN, RESEP_BAHAN, REND_PERSIAPAN, KOEF_KULIT, JAM_PERSIAPAN, AIR_PROSES_KG, JAM_ORANG_TAHAP, KOEF_AMPAS, KOEF_BUNGKIL, JAM_EKSTRAKSI, SISA_AMPAS, SUSUT_AIR, BBM_KERING, LISTRIK_PROSES, HARGA_ENERGI_L3, JAM_KERING, HARGA_IKUTAN_L3 (berubah per bulan), BIAYA_OLAH_IKUTAN, PORSI_GRADE_UTAMA, KOEF_GRADE_BAWAH, JAM_KEMAS, ISI_SAK, SAK_RUSAK, HENTI_TAHAP, KAP_NORMAL_L3, HARI_STOK_JADI, SUSUT_OPNAME. KOEF_BUNGKIL hanya diisi untuk minyak kasar; untuk produk lain tidak bermakna.
- **Tidak dihidupkan: 12 AKTUAL,** karena semua bulan berstatus BP. Barisnya TERIMA_AKTUAL, DIBAYAR_AKTUAL, LOT_AKTUAL, RESTAN_AKTUAL, SAK_AKTUAL, BAHAN_AKTUAL, UTAMA_AKTUAL, SAMPING_AKTUAL, KULIT_AKTUAL, AIR_AKTUAL, LOSS_AKTUAL, OPNAME_AKTUAL.
- **Diisi di sel engine karena tidak punya baris lapis 3:**
  - harga jual, diskon, klaim, retur;
  - lini, shift, jam shift, basis upah, ORANG_PER_LINI, HC_HARIAN, tarif borongan;
  - KAP_JAM (rata-rata bauran rencana, tanpa ruang tambahan; lihat "Pengganjal dicabut");
  - penanda rute TIDAK_LEWAT (minyak kasar × pengeringan);
  - shift cadangan dan biayanya;
  - listrik di tahap pengeringan serta sortasi dan kemas;
  - hari stok bahan, hari WIP, dan hari stok ikutan;
  - selisih pakai;
  - pool dasar dan ketiga tarif pool per jam mesin (listrik, air, pemeliharaan mesin).

## Hasil mesin dan galat memo
- CEK_NERACA bernilai 0 di ketiga bulan. Sisa pembulatan Decimal tercatat sebesar ±1e-18, sama seperti di PRD-01.
- Tidak ada galat (sesudah penjaga pembagi nol, BP-SKEMA §13). Dulu galat di L3.PRD12.LOSS_TAK_JELAS, 12 sel memo, karena BAHAN_AKTUAL kosong di bulan BP; kini dijaga.
- Semua cek yang dinilai YA bernilai nol, termasuk L1.9.CEK_HC, CEK_KAP, CEK_KAP_UNIT, CEK_JAM_ORANG, dan CEK_REND.
- Cek yang merujuk AKTUAL tidak nol di bulan BP dan memang tidak dinilai:
  - lapis 3: CEK_LOT, CEK_TERIMA, CEK_SAK, CEK_OPNAME, CEK_BIAYA_TRANSFER;
  - engine: CEK_MASSA, CEK_SUSUT_UKUR, CEK_MASSA_RANTAI, CEK_PAKAI_GL;
  - lapis 1: L1.11.CEK_PENY.
- Ada 4 peringatan BERIKUT di bulan terakhir (K-03), tanpa akibat.

## Bukti workbook (`model/susunan_prd12.py`, `uji_prd12.sh`, `uji_ubah_prd12.py`)
- LibreOffice menghitung ulang 2.912 rumus dengan 0 galat.
- Excel lawan mesin: **2.808 dari 2.808 sel cocok** (Des 2026, sesudah pengganjal dicabut; dulu 2.820 dari 2.820, selisih 12 sel = isian tahap pengeringan minyak kasar yang dicabut).
- Workbook: per bulan, cek neraca 0, jumlah cek hitungan 0, dan batas operasi 0 (dicetak `uji_prd12.sh`).
- Uji ubah asumsi: **8 dari 8 kasus cocok penuh**. Tujuh kasus menyentuh input lapis khusus.
- Regresi `uji_prd01.sh` tetap cocok: 2.091 dari 2.091 sel lawan mesin, 87 dari 87 lawan kunci.
- `susunan_e3.py` dipakai apa adanya. Tidak ada berkas bersama yang diubah.

## Celah registry yang ditemui (registry tidak diubah)
1. **Satu bahan segar untuk empat produk.** HARGA_BAHAN_L3 dan RAFAKSI tidak berdimensi produk, dan anggota bahan hanya "bahan segar" dan "kemasan". Akibatnya umbi, kelapa, jagung, dan kacang dibeli dengan harga per kg yang sama. Di skenario ini harga jual disesuaikan supaya margin positif (pati Rp 18.500–19.000 per kg). Hal serupa berlaku untuk HARGA_KEMASAN (sak dan jeriken satu harga) dan HARGA_IKUTAN grade bawah (satu harga untuk semua produk).
2. **LOSS_EKSTRAKSI hanya memakai KOEF_AMPAS.** Zat utama yang tertinggal di bungkil (KOEF_BUNGKIL) tidak ikut, jadi loss minyak kasar terlalu kecil. Selain itu, label KOEF_AMPAS ("ampas dan bungkil") tumpang tindih dengan KOEF_BUNGKIL.
3. **KADAR_UTAMA wajib terisi untuk setiap produk.** LOSS_EKSTRAKSI membaginya tanpa penjaga, dan REND_EKSTRAKSI serta REND_KERING selalu berupa rumus. Akibatnya tidak ada produk yang bisa melewati tahap ekstraksi atau pengeringan, walaupun engine membaca "rendemen kosong" sebagai tahap yang tidak dilalui. Untuk minyak kasar, pengeringan diisi kecil (susut air 1%). *Des 2026: tertutup untuk pengeringan minyak kasar lewat penanda rute; lihat "Pengganjal dicabut".*
4. **LOSS_TAK_JELAS** membagi dengan BAHAN_AKTUAL tanpa penjaga nol, sehingga galat di setiap bulan BP (sama dengan PRD-02).
5. **Komponen per kg di Unit Economics menghitung kemasan dua kali.** BAHAN_UNIT menjumlah semua bahan termasuk kemasan, dan UPAH_KEMAS_KG menambah kemasan lagi. Tidak ada baris overhead per kg, sehingga komponen tidak berjumlah BIAYA_UNIT.
6. **Baris ganda.** BIAYA_GRADE sama persis dengan BIAYA_UNIT (= HPP_UNIT). HARGA_BERSIH hanya cermin HARGA_BAHAN. Keduanya dilebur di workbook.
7. **Listrik di pengeringan serta sortasi dan kemas,** dan KAP_JAM, tidak punya baris lapis 3. Nilainya diisi langsung di sel engine.
8. **Catatan engine:** KAP_BULAN memakai jam shift dasar saja, tanpa shift tambahan. Di Maret CEK_KAP_UNIT tetap nol hanya karena KAP_JAM diberi ruang. *Des 2026: tertutup (KAP_BULAN_EFEKTIF, BP-SKEMA §14); ruang dicabut.*

## Belum selesai
- Tidak ada kunci hitung tangan dan tidak ada KEBIJAKAN.md lengkap. Bagian B–E kerangka KEBIJAKAN memang tidak dikerjakan.
- Skenario 12 bulan dan lembar Ringkasan, Sensitivitas, Register Node belum ada.
- Celah 1, 2, dan 5 menunggu keputusan pemilik. Celah 3 sisa: kadar tetap wajib untuk produk yang melalui ekstraksi (lihat "Pengganjal dicabut").

## Pengganjal dicabut (Des 2026)
Dasar: `kerja/PENJAGA-PEMBAGI.md` bagian 4 (no. 15, 31) dan `kerja/RUTE-PRODUK.md` bagian 5 (no. 10, 20). Hanya `skenario_prd12/tulis_masukan.py` yang diubah; registry, paket, mesin, dan berkas model tidak diubah. Pembanding "sebelum" = masukan lama dijalankan dengan paket baru (`/tmp/p12_sebelum`).

**Dicabut (2 butir):**
1. **Pengeringan minyak kasar** (rute no. 10; penjaga no. 31 untuk PRD-12). Penanda `L2.E3.TIDAK_LEWAT[minyak kasar, pengeringan] = YA`. Dicabut: SUSUT_AIR 1% (pengganjal yang tertulis), dan isian tahap itu yang ikut mengalir semu: JAM_KERING 0,0006, JAM_ORANG_TAHAP 0,0004, BBM_KERING 0,02, listrik pengeringan 0,005 (sel engine). REND_KERING minyak kasar tetap rumus (bernilai 1), tetapi REND_EF = 1 dan unit masuk pengeringan nol. CEK_REND tetap 0.
2. **KAP_JAM diberi ruang** (rute no. 20; celah 8). Dulu 2.600 / 1.250 / 900 / 1.450 kg per jam per lini (ekstraksi dan sortasi di atas kecepatan produk tercepat). Kini rata-rata bauran rencana Jan–Mar (kg masuk ÷ jam mesin), dibulatkan ke bawah per 10 kg: 2.050 / 610 / 740 / 1.210. CEK_KAP_UNIT tetap 0 di semua bulan karena KAP_BULAN_EFEKTIF memuat shift tambahan Maret (ekstraksi 700.378 kg lawan masuk 476.629 kg). Dengan rumus lama (KAP_BULAN shift dasar 466.918 kg), Maret akan bernilai −9.711 kg: ruang itu memang dulu menutupi shift tambahan. KAP_JAM hanya sampai ke KAP_BULAN, KAP_BULAN_EFEKTIF, dan CEK_KAP_UNIT (diuji: masukan lama dengan KAP_JAM baru saja hanya mengubah tiga baris memo itu).

**Dibiarkan / dikembalikan (1 butir):**
- **KADAR_UTAMA untuk semua produk** (penjaga no. 15). LOSS_EKSTRAKSI kini dijaga, tetapi REND_EKSTRAKSI = KADAR × (1 − LOSS) tetap rumus yang masuk REND_PCT. Keempat produk memang melalui ekstraksi atau pengepresan di skenario ini (jam mesin, jam orang, ampas, listrik proses diisi), jadi kadar adalah data, bukan pengganjal. Uji cabut (kadar kacang dikosongkan, `/tmp/x_kadar_out`): REND_EKSTRAKSI = 0, INPUT_RANTAI kacang "pembagian dengan nol" (6 galat) dan CEK_NERACA GALAT ketiga bulan. Dikembalikan. Produk yang tidak diekstraksi kini bisa ditandai TIDAK_LEWAT dan kadarnya dikosongkan (REND_EF = 1); kadar kosong pada produk yang lewat tetap bagi nol (INPUT_STASIUN/INPUT_RANTAI kelas a ragu, di luar paket ini).

**Pengaruh ke angka (mesin, sebelum → sesudah):**

| | Jan | Feb | Mar |
|---|---|---|---|
| Laba bersih (Rp) | 265.732.209 → 267.278.510 (+1,55 jt) | 158.278.307 → 159.692.925 (+1,41 jt) | 426.033.529 → 429.652.197 (+3,62 jt) |
| Jumlah aset (Rp) | 7.683.361.848 → 7.682.769.928 (−0,59 jt) | 8.600.862.695 → 8.601.103.427 (+0,24 jt) | 8.857.275.859 → 8.861.752.592 (+4,48 jt) |

- Seluruh perubahan berasal dari butir 1; KAP_JAM tidak mengubah uang. Pendapatan produk utama, volume produksi, biaya shift Maret (Rp 25,2 jt), dan beban umum tidak berubah.
- Tanpa susut 1%, minyak kasar butuh bahan segar ±1% lebih sedikit, jadi pemakaian bahan turun Rp 1,8 / 2,2 / 2,8 jt dan produk ikutan dari bahan itu (ampas, bungkil, kulit) juga turun: pendapatan ikutan −0,56 / −1,01 / −1,48 jt.
- Biaya pengeringan minyak kasar hilang: energi −1,0 / −1,2 / −1,6 jt, overhead gerak per jam mesin −0,6 / −0,7 / −1,0 jt, upah jam −0,3 / −0,4 / −0,5 jt.
- Hasil bersih: HPP −2,5 / −2,7 / −6,0 jt, laba kotor +1,9 / +1,7 / +4,5 jt (25,1 / 25,3 / 29,6%). Kapasitas menganggur Januari naik 0,39 jt (Rp 25,1 jt) karena utilisasi ekstraksi turun dari 70,5% ke 70,3%. Saldo jadi, WIP, dan bahan turun 0,2–2,2 jt (biaya per kg lebih rendah); kas naik 0,8 / 3,6 / 7,6 jt.
- Perubahan ini wajar: dulu minyak kasar membayar pengeringan semu (±31–50 t/bulan masuk pengering) dan kehilangan 1% di sana.

**Bukti sesudah pencabutan:** CEK_NERACA 0 tiap bulan (sisa Decimal ±2e-18); galat.csv hanya 4 peringatan BERIKUT; semua CEK yang dinilai YA bernilai 0 (terbesar 2e-19). `bash model/uji_prd12.sh`: 2.912 rumus 0 galat, mesin cocok 2.808 dari 2.808, cek neraca, jumlah cek hitungan, dan batas operasi 0 tiap bulan. `python3 model/uji_ubah_prd12.py`: 8 dari 8 kasus cocok penuh. Penanda rute tampil di sheet Asumsi lewat `susunan_e3.py`; `susunan_prd12.py` dan `uji_ubah_prd12.py` tidak perlu diubah.

**Belum:** belum ada kasus ubah asumsi yang mengubah penanda rute di Excel (daftar kasus dibiarkan 8 seperti sebelumnya); penanda yang berbeda antarbulan belum didukung pembangkit workbook (RUTE-PRODUK bagian 6). Paket ini tetap tanpa kunci hitung tangan.

