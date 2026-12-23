# CATATAN PAKET PRD-59 (dua engine: E4 + E3)

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya ada empat:
- `model/p59x.xlsx` cocok dengan mesin sel demi sel: 2955 dari 2955 sel;
- hitung ulang LibreOffice: 0 galat dari 3409 rumus (3401 sebelum rute produk);
- cek neraca dan semua cek HITUNGAN bernilai 0 di setiap bulan;
- 6 dari 6 kasus ubah asumsi cocok penuh (`model/uji_prd59.sh`, `model/uji_ubah_prd59.py`).

Data REKAAN dibuat oleh `skenario_prd59/tulis_masukan.py` ke `masukan/`. KEBIJAKAN.md masih kerangka dari `siapkan_backtest.py`. Semua templat berstatus usulan.

## Cerita bisnis rekaan
Hutan tanaman industri dengan pembibitan dan pabrik chip dalam satu entitas, periode Januari–Maret 2027 (BP).
- **Kebun (E4, kohort biologis).** Satuan: pohon dan m3. Ada tiga blok:
  - blok tanam muda: tanaman 2027, ditanam 60 / 45 / 70 ha di lahan bekas tebang;
  - blok tanam menengah: 3.000 ha, dijarangkan 1% di Februari, 60% kayu jarangan dijual;
  - blok tanam siap tebang: ditebang 4% / 3,2% / 5% per bulan.
  Blok menengah dan siap tebang diukur pada nilai wajar, blok muda pada biaya akumulasi. Kayu bulat dijual ke pabrik chip sendiri atau ke pembeli log.
- **Pembibitan dan pabrik chip (E3, konversi rendemen).** Bibit siap tanam hanya dijual ke kebun sendiri. Chip kayu (ton kering) dijual ke pabrik pulp. Kulit kayu menjadi produk ikutan. Pungutan hasil hutan masuk blok royalti dan jalan hutan masuk aset kelolaan engine (blok pilihan E3 ASET_LAIN).
- **Hasil per bulan (Jan / Feb / Mar):**
  - pendapatan 7,63 / 4,68 / 8,26 miliar;
  - laba bersih 1,20 / 0,10 / 1,37 miliar;
  - keuntungan nilai wajar 505 / 241 / 559 juta;
  - rekening koran 0,04 / 0 / 4,15 miliar (dividen 3 miliar di Maret).
- **Kapasitas.**
  - Februari musim hujan, tebang dan chip turun. Pengolahan log menganggur: utilisasi 0,81 di bawah normal 0,85, beban 14,1 juta.
  - Maret satu shift tambahan pengolahan log (utilisasi 1,02, biaya 47,25 juta).
  - Kebun tidak menganggur (utilisasi 0,87–0,90).

## Aliran antar-engine (semua hidup)
1. **Bibit E3 → kebun E4.** Volume bibit (`VOL_BIBIT`) sama dengan pohon ditanam. Harganya biaya per bibit bulan lalu (`HARGA_BIBIT` = AWAL(HPP_UNIT)); untuk Januari, saldo awal `L2.E3.HPP_UNIT[bibit]` adalah 1.400. Nilainya 98 / 84 / 108 juta.
2. **Kayu bulat E4 → pabrik chip E3**, pada harga pokok kebun yang sudah memuat penyesuaian nilai wajar saat tebang: 307.937 / 309.209 / 309.446 per m3.
   - Volume 8.730 / 7.586 / 10.096 m3. Porsi kanal 0,820 / 0,923 / 0,866 dihitung dari BELI_UNIT E3 dibagi JUAL_P E4 (pola PRD-08).
   - Nilainya 2.688 / 2.346 / 3.124 juta.
   - Kedua transfer dieliminasi lewat `L2.IF.PDPT_INTERNAL` (penyaringan oleh `susunan_multi`, sekali saja).
   - `CEK_TRANSFER_BIBIT/_RP_BIBIT/_KAYU/_RP_KAYU` = 0.
3. **Pungutan hasil hutan:** tarif dikali volume tebang E4, dibebankan di E3. Nilainya 130 / 101 / 154 juta.
4. **Biaya bersama lapis umum** dibagi 85% kebun dan 15% pabrik. `CEK_PORSI_BERSAMA` dan `L1.9.CEK_SDM_BERSAMA` = 0.
5. **Kanal lapis umum** adalah gabungan kanal kedua engine.

Kasus ubah 1 dan 2 mengubah aliran ini: porsi kayu, porsi bersama, volume dan biaya bibit, skenario harga.

## Input lapis khusus
- Hidup: 87 dari 87 ASUMSI lapis khusus.
- Tidak diisi: 11 AKTUAL. Semua bulan berstatus BP.
- Diisi di sel engine (tanpa pengisi L3): pool dasar dan tarif pool listrik/sanitasi (E4) dan listrik/air/pemeliharaan mesin (E3), HARI_KOSONG, HC_HARIAN, SELISIH_PAKAI, BAURAN_HASIL, REFAKSI_PCT, shift cadangan, LUAS_PRODUK, dan produk ikutan.

## Galat memo
Mesin tidak menghasilkan galat. Isinya hanya 5 peringatan BERIKUT di bulan terakhir. Tidak ditampilkan:
- cek pembanding AKTUAL (celah dikenal);
- (sampai Des 2026) `CEK_KAP_UNIT[pengolahan]` negatif, karena arus semu bibit melewati tahap rendemen 1 (celah dikenal PRD-16 no. 2). Sesudah pengganjal dicabut nilainya 0 tiap bulan; lihat bagian "Pengganjal dicabut (Des 2026)".

## Celah registry, mesin, dan pembangkit
**BARU: 2.**
1. **Kohort yang menerima tanaman tiap bulan kehilangan umur dan volume.** Di E4, `UMUR` dan `BOBOT` direset ke nilai masuk setiap bulan `MASUK` ≠ 0. Akibatnya pohon yang ditanam bulan sebelumnya tidak menua dan tidak tumbuh.
   - Bukti: `UMUR[blok tanam muda]` 135,5 / 134,0 / 135,5 hari, padahal seharusnya naik sekitar 30 hari per bulan.
   - Dampak di rekaan ini kecil: blok muda pada biaya akumulasi, dan KG_HIDUP hanya memo.
   - Bila `PORSI_NW` blok yang terus ditanami diisi, nilai wajarnya jatuh setiap bulan tanam.
   - Butuh kohort per bulan tanam, atau umur/bobot rata-rata tertimbang.
2. **Upah borongan kebun (tebang dan tanam) ikut terbagi ke pabrik.** `L2.E4.UPAH_VARIABEL` masuk `L1.9.UPAH_HARIAN[LANGSUNG]`. Nilai ini lalu dibagi lagi ke engine lewat `PORSI_BERSAMA` (`UPAH_H` E4, `UPAH_PRODUK` E3).
   - Bukti, Januari: upah variabel E4 672 juta dari BIAYA_SDM LANGSUNG 2.103 juta; 15% darinya masuk biaya bibit dan chip.
   - Butuh upah variabel per engine yang tidak dibagi porsi bersama.

**Dikenal, mengenai paket ini:**
- REND_PCT kosong dihitung nol (PRD-16 no. 1): tahap yang tidak dilalui dulu diisi 1 di sel engine. Dicabut Des 2026 dengan penanda rute (BP-SKEMA §14).
- Kuantitas kayu transfer tidak ditautkan registry (PRD-08 no. 2).
- `FSLI_15/16/17` dan `CEK_PDPT_GL` mencampur huruf p E4 dan E3 dalam satu baris, sehingga suku E3 = 0. Bukti: FSLI_15 Januari 1,19 miliar tanpa chip 6,5 miliar (PRD-04 no. 2). Tidak ditampilkan.
- `CEK_KAP_UNIT` tidak mengenal shift tambahan; cek pembanding aktual tidak dijaga status bulan.
- `kerja/LINGKUP-L3-SISA.md`: tidak ada baris PRD-59.
- Pembangkit: AWAL dari baris TARIF (`HPP_UNIT`) butuh baris saldo awal di workbook. Ditambahkan di `susunan_prd59.py` (`SW(L2.E3.HPP_UNIT)`); berkas bersama tidak diubah.

## Berkas bersama
Tidak ada yang diubah.

## Regresi
Semua cocok penuh: `uji_prd04.sh` 3912/3912, `uji_prd01.sh` (E3) 2091/2091 dengan kunci 87/87, `uji_prd07.sh` (E4) 3147/3147 dengan kunci 107/111 (sudah tercatat: pajak lebih bayar), `uji_prd08.sh` 4338/4338.

## Pengganjal dicabut (Des 2026)
Dasar: `kerja/RUTE-PRODUK.md` bagian 5 no. 6 dan `kerja/PENJAGA-PEMBAGI.md` bagian 4 no. 31 (butir yang sama untuk PRD-59). Hanya `skenario_prd59/tulis_masukan.py` yang diubah; registry, paket, mesin, `alat/`, dan berkas bersama `model/` tidak diubah.

**Dicabut: 1 butir (2 sel).**
- `L2.E3.REND_PCT[bibit, pengolahan log]` = 1 dan `L2.E3.REND_PCT[chip, pembibitan]` = 1 dihapus dari isian.
- Gantinya penanda rute `L2.E3.TIDAK_LEWAT` = `YA` di dua pasangan yang sama (`TIDAK_LEWAT3` di skrip). Rendemen tahap itu dibiarkan kosong.
- Pemeriksaan skrip: `TIDAK_LEWAT` belum ada di `DAFTAR-INPUT.csv` (dibuat sebelum rute), jadi barisnya dibaca dari salinan registry paket (pola PRD-10).
- Tidak ada penempatan borongan yang dipaksa di paket ini (`BORONG3` kosong; pembibitan BULANAN, pengolahan JAM), jadi tidak ada yang dikembalikan.

**Dibiarkan: 0 butir pengganjal.** `PENJAGA-PEMBAGI` no. 31 berstatus BELUM untuk penjaga `INPUT_STASIUN`. Untuk PRD-59 butir itu tertutup oleh rute: tahap yang tidak dilalui kini rendemennya penuh lewat `REND_EF`, jadi tidak ada pembagi nol. Isian sel engine lain di bagian "Input lapis khusus" (`LUAS_PRODUK`, pool, `BAURAN_HASIL`, dan lainnya) tidak ada di kedua daftar dan tidak disentuh.

**Dikembalikan: 0.**

**Pengaruh ke angka** (mesin atas masukan lama ke `/tmp/p59_cabut/lama` lawan `keluaran/`, paket yang sama):

| Bulan | Laba bersih sebelum | Laba bersih sesudah | Jumlah aset sebelum | Jumlah aset sesudah |
|---|---|---|---|---|
| Jan 2027 | 1.202.032.022 | 1.202.032.022 | 164.788.202.702 | 164.788.202.702 |
| Feb 2027 | 106.047.016 | 106.047.016 | 165.329.807.825 | 165.329.807.825 |
| Mar 2027 | 1.371.976.765 | 1.371.976.765 | 167.079.703.169 | 167.079.703.169 |

- Hanya 33 sel berubah, semuanya di blok rute E3: `TIDAK_LEWAT` (6), `LEWAT` 1→0 (6), `REND_PCT` 1→kosong (6), `INPUT_STASIUN` dan `OUTPUT_STASIUN` arus semu → 0 (12), dan `CEK_KAP_UNIT[pengolahan log]` −45.712 / −88.093 / −70.387 → 0 (3).
- Arus semu yang hilang: bibit di pengolahan log 48.044 / 90.709 / 75.816 unit, chip di pembibitan 4.417 / 3.594 / 5.101 ton. Unit ini tidak punya jam mesin, jam orang, borongan, energi, atau produk ikutan, jadi tidak ada rupiah yang berubah.
- Semua cek yang dinilai (`dinilai = YA`) kini 0 tiap bulan; dulu hanya `CEK_KAP_UNIT` pengolahan yang tidak 0. Peringatan mesin tetap 5 BERIKUT, tanpa galat. `CEK_NERACA` 0 tiap bulan (sisa pembulatan 1e-16).
- Keluaran lama di `keluaran/` masih dari paket sebelum rute (Maret −73.897 karena shift tambahan belum dihitung); kini diganti.

**Bukti.**
- `bash model/uji_prd59.sh`: 0 galat dari 3409 rumus. Excel lawan mesin cocok 2955 dari 2955. Neraca dan Jumlah cek 0 tiap bulan di Excel.
- Penanda tampil di sheet Asumsi Pabrik (baris 45–46, "Tidak melalui tahap (YA)") dan dirujuk 6 sel rumus. `susunan_prd59.py` dan `uji_ubah_prd59.py` tidak perlu diubah.
- `python3 model/uji_ubah_prd59.py`: 6 dari 6 kasus cocok penuh.
- Tiap kasus juga dijalankan di mesin atas masukan lama dan baru (`/tmp/p59_cabut/banding_kasus.py`). Bedanya hanya 33 sel rute yang sama, dan laba bersih sama. Karena Excel cocok penuh dengan mesin, angka di sheet Cek pada kasus ubah juga sama dengan sebelumnya. Nilai kedua yang dicetak banding.py tidak nol di kasus 3, 5, dan 6. Nilainya 622.710.461 / 873.230.547 / 903.423.886. Kasus 1–2 terpotong dari log yang disimpan.
- Cadangan: masukan, skrip, keluaran, dan workbook lama di `/tmp/p59_cabut/`.

## Belum selesai
- Kunci hitung tangan dan KEBIJAKAN.md bagian B–E untuk PRD-59.
- Lembar Ringkasan, Sensitivitas, Register Node; skenario 12 bulan.
- Keputusan pemilik atas celah BARU 1–2 (engine E4 dan lapis umum SDM).
