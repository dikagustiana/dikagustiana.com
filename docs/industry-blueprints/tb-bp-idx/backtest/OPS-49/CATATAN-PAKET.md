# CATATAN PAKET OPS-49 (dua engine: E5 + E8), workbook tiga bulan, data REKAAN

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya hanya ini:
- workbook `model/o49x.xlsx` sama dengan mesin sel demi sel (4350 dari 4350);
- hitung ulang LibreOffice 0 galat (4809 rumus);
- cek neraca 0 (pembuka dan tiap bulan), jumlah cek 0 tiap bulan;
- 6 kasus ubah asumsi cocok penuh (`model/uji_ops49.sh`, `model/uji_ubah_ops49.py`).

Data REKAAN dibuat `skenario_ops49/tulis_masukan.py` → `masukan/`. Status usulan. KEBIJAKAN.md masih kerangka dari `siapkan_backtest.py`.

## Cerita bisnis rekaan
Rumah sakit umum 150 tempat tidur, Januari–Maret 2027. Penjamin: BPJS, asuransi swasta, perusahaan, pasien umum.
- **Rawat inap (E5, kapasitas per hari rawat).** Kamar standar 80, menengah 40, utama 20, ruang intensif 10.
  - Hari rawat diminta = admisi × lama rawat.
  - Selisih klaim = selisih tarif terhadap paket BPJS per hari + klaim ditolak.
  - Layanan harian: visite dokter (jasa dokter 60%, borongan) dan tindakan keperawatan.
  - Bahan: BMHP bangsal, makanan pasien. Energi: listrik, gas medis.
- **Layanan (E8, jam tenaga).** Rawat jalan, laboratorium, radiologi, kamar operasi, farmasi untuk semua penjamin, termasuk pasien rawat inap.
  - Jasa medis dokter mitra = tarif rata-rata × porsi jasa medis.
  - Bahan: reagen, obat, BMHP kamar operasi, implan. Alat: analyzer, alat radiologi (CT scan baru siap Maret), kamar operasi.
- Angka:
  - Pendapatan 10,63 / 8,09 / 12,08 M; laba bersih 1,05 / −0,13 / 1,45 M.
  - Kas akhir 8,28 / 3,97 / 2,00 M. Maret: rekening koran 3,53 M untuk dividen 2,5 M, THR, dan PPh 29.
- Kapasitas:
  - Februari sepi: BOR 63% di bawah normal 72%, menganggur rawat inap 97 jt. Utilisasi tenaga layanan 0,67 di bawah normal 0,80, menganggur layanan 146 jt.
  - Maret: ruang intensif penuh (65 hari rawat ditolak), operasi dan poli BPJS sebagian ditolak.

## Aliran antar-engine
1. **Biaya bersama lapis umum** dibagi `PORSI_BERSAMA_E5/_E8` = 45/55. Biaya ini: SDM langsung, tidak langsung, staf, penyusutan gedung dan alat.
   - Diserap E5 1,48 / 1,48 / 1,61 M; E8 1,81 / 1,81 / 1,97 M.
   - `L1.9.CEK_SDM_BERSAMA` = 0.
2. **Penjamin bersama.** Piutang, CKPN, fee TPA, dan DSO per penjamin di lapis umum membaca `L2.IF.*` jumlah kedua engine.
   - Contoh Januari, dasar piutang BPJS 3,82 M = E5 1,23 M + E8 2,79 M dikurangi perubahan aset kontrak.
   - Cek REKON gabungan 0 tiap bulan.
3. **Penjualan antar-engine** tidak ada di skenario: registry (`L3.OPS49.ALIRAN`) menyatakan porsi internal kosong.
   - `PORSI_INTERNAL` kedua engine tetap tampil sebagai isian dan jalur eliminasi.
   - Uji ubah kasus 2 mengisinya (E8 10% perusahaan, E5 5% umum) dan cocok penuh. Kasus 1 mengubah porsi bersama dan penjamin bersama.

## Input lapis khusus
- Dihidupkan: 47 dari 47 baris ASUMSI L3.OPS49.
- Tidak diisi: 4 baris AKTUAL (`HARI_KAMAR_TAGIH`, `PAKAI_OPNAME_FARMASI`, `JASA_UNIT_KONTRAK`, `KASUS_KLAIM_DIAJUKAN`). Semua bulan BP, jadi 4 cek pembandingnya tidak ditampilkan (celah dikenal: tidak dijaga status bulan).
- Tidak ditampilkan: `BEBAN_OBAT_BMHP` dan `PERSEDIAAN_OBAT` (celah 4).
- Galat memo: tidak ada. `galat.csv` hanya 2 peringatan BERIKUT di bulan terakhir.

## Celah registry, mesin, dan susunan (dengan bukti)
1. **BARU (mesin): anggota hantu dari catatan DIMENSI.**
   - Catatan `L2.E5.KONSESI` (o) dan `L2.E5.JUDUL` (w) berbunyi "Anggota ditulis di lapis khusus; tiap anggota ...". Paket yang tidak mengisi o atau w di `anggota.csv` mendapat satu anggota bernama kalimat itu (MESIN.md §3.1 langkah 3 membuang butir "Tiap ...", tetapi tidak membuang butir pertama).
   - Bukti: `hasil.csv` OPS-49 memuat 171 sel `o=Anggota ditulis di lapis khusus` (OPS-48, satu engine: 147 sel). Nilainya 0.
   - Akibat di workbook multi-engine: ekspor `L2.E5.IF_ASET_TETAP_LAIN` dan `IF_BUNGA_DIKAPITALISASI` dirujuk lengkapi gabungan. Ekspor itu menjumlah baris konsesi berdimensi o, sehingga pembangkit meminta baris konsesi ditempatkan.
   - Penanganan: `susunan_ops49.py` menulis `L2.E5.BLOK_ASET_TETAP` dan `BLOK_BUNGA_KAP` sebagai 0 (blok konsesi tidak dipakai paket ini). Bila paket E5 multi-engine lain menghidupkan konsesi, pakai `MM.spek(E5, 'KONSESI')`.
2. **BARU (registry): upah harian dan borongan engine ikut dibagi porsi bersama.**
   - `L1.9.UPAH_HARIAN[k=LANGSUNG]` = `L2.IF.UPAH_VARIABEL` (jumlah kedua engine). Nilai itu masuk `BIAYA_SDM[LANGSUNG]`, lalu dibagi `PORSI_BERSAMA` ke kedua engine.
   - Akibat: jasa visite dokter (borongan E5, dari `L3.OPS49.JASA_VISITE`) dan jam perawat ruang intensif sebagian dibebankan ke engine layanan.
   - Bukti Januari: upah variabel E5 409,36 jt = 3.928 visite × 82.219 + 2.700 jam × 32.000. Sebesar 55% (225,1 jt) masuk upah terserap dan tenaga menganggur E8. Upah variabel E8 31,8 jt × 45% masuk E5. Total laporan benar; laba kotor per engine tidak.
3. **BARU (registry): orang langsung tidak dibagi per engine.**
   - E8 `HC_PERAN = L1.9.HC[LANGSUNG] × PORSI_PERAN`, dan `CEK_HC_PERAN` meminta jumlah porsi peran 100%.
   - E5 `JAM_ORANG_TERSEDIA` juga memakai seluruh `L1.9.HC[LANGSUNG]`.
   - Di skenario ini porsi peran layanan 46% (69 orang). Akibatnya cek batas operasi "Orang langsung tidak habis terbagi ke peran (layanan)" = 81 orang tiap bulan (perawat bangsal; peringatan, tidak masuk jumlah cek).
   - Jam tersedia E5 31.200 jam Januari = (150 + 6) × 8 × 25 hari, termasuk 69 orang layanan. Butuh porsi orang per engine.
4. **Pola sudah dikenal (PRD-04 no. 2), kasus baru: baris L3 mencampur huruf m dua engine.**
   - `BEBAN_OBAT_BMHP` = `JUMLAH_m(E8.PAKAI_RP) + JUMLAH_m(E5.PAKAI_RP)`. Mesin mengikat m ke lingkup E8, jadi suku E5 = 0.
   - Bukti Januari: 1.968.247.640 = bahan E8 saja (346,3 + 736,3 + 333,4 + 552,3 jt). Bahan E5 590,3 jt tidak ikut.
   - Sama untuk `PERSEDIAAN_OBAT` (1.537.190.277 = E8 saja).
   - `PENGURANG_KLAIM` (huruf c) benar karena nama penjamin di kedua engine sama: 473,96 jt = 142,63 + 331,33.
5. **Susunan (bukan registry): eliminasi ganda penjualan antar-engine E8 di workbook multi-engine.**
   - `susunan_e8.PENDAPATAN/BEBAN_POKOK` memuat `INTERNAL`/`HPP_INTERNAL` (−`IF_PDPT_INTERNAL`). `susunan_multi.gabung` menambah `ELIM_PDPT/ELIM_HPP` (−`L2.IF.PDPT_INTERNAL`) lagi.
   - Bukti: tanpa saringan, kasus ubah 2 cocok 4326 dari 4350. Pendapatan Januari Excel 10.349.770.340 lawan mesin 10.475.515.940; selisih 125,7 jt = penjualan internal E8.
   - Diatasi di `susunan_ops49.py` (baris itu dibuang dari spek E8). Pola sama ada di `susunan_e1/e4/e9/e12`. `susunan_multi.py` tidak diubah.
6. Sudah dikenal, cukup dirujuk: cek pembanding aktual tidak dijaga status bulan; pembagi tanpa penjaga di pos memo (tidak terjadi di skenario ini).

## Belum selesai
- Kunci hitung tangan tidak ada.
- KEBIJAKAN.md bagian B–E, O, P belum ditulis.
- Celah 1–5 belum diperbaiki di registry, mesin, atau `susunan_multi.py`.
- Lembar Ringkasan, Sensitivitas, dan Register Node belum ada.
