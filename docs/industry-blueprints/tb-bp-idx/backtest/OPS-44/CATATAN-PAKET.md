# CATATAN PAKET OPS-44 (dua engine: E7 kontrak + E6 armada)

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya: workbook `model/o44x.xlsx` sama dengan mesin sel demi sel (3114 dari 3114; sebelum pencabutan pengganjal 3138),
hitung ulang LibreOffice 0 galat (3630 rumus), cek neraca dan jumlah cek HITUNGAN 0 tiap bulan, 6 kasus ubah asumsi cocok penuh
(`model/uji_ops44.sh`, `model/uji_ubah_ops44.py`). Data REKAAN: `skenario_ops44/tulis_masukan.py` → `masukan/`. KEBIJAKAN.md masih kerangka. Status: usulan.

## Cerita bisnis rekaan
Kontraktor jasa pertambangan dengan armada alat sendiri, Januari–Maret 2027 (BP), tanpa nama perusahaan, orang, merek, atau kota:
- **Kontrak (E7):** kontrak pengupasan dan penambangan (pemilik swasta, berjalan sejak 2026, ±36%), kontrak hauling (badan usaha, tanda tangan Januari,
  uang muka 10%, item mobilisasi ditagih 2,5 M), kontrak sewa alat (badan usaha, 50% dikerjakan alat sewa pihak ketiga, selesai dan serah terima akhir Maret:
  retensi cair 1,32 M, demobilisasi 350 jt). Nilai kontrak = volume × tarif efektif (tarif dasar + eskalasi solar menurut indeks 1,04 / 1,04 / 1,08).
- **Armada (E6):** 6 excavator, 36 dump truck (+4 dibeli Februari, 9,6 M, dibiayai kredit investasi 8 M), 6 alat bantu (1 dihapus Maret).
  Satuan layanan = jam operasi (volume kerja / produktivitas). Solar, ban, pelumas, servis per work order, kerusakan (klaim asuransi 50–60%), premi operator.
- Pendapatan 15,99 / 13,56 / 19,77 M; laba bersih 1,69 / 0,91 / 3,26 M; kas 14,17 / 10,69 / 5,89 M (kas minimum 5 M; rekening koran tidak terpakai).
- Kapasitas menganggur hanya Februari (hujan): armada utilisasi 0,73 < normal 0,78, beban 118,9 jt; kontrak 0,67 < 0,70, beban 22,4 jt.

## Aliran antar-engine (semua hidup)
1. **Volume kerja armada dari kontrak:** `VOL_BCM` per jenis pekerjaan = volume kontrak × porsi bulan × (1 − porsi alat sewa) + pekerjaan tambah
   (ditulis `tulis_masukan.py`; pengupasan 431,5 / 352,5 / 467 rb BCM).
2. **Biaya armada ke progres kontrak:** `BIAYA_ARMADA_E7` → `L2.E7.BIAYA_ENGINE_LAIN` (11,16 / 9,96 / 12,82 M) masuk BIAYA_KUM dan EAC; bebannya tetap di E6.
3. **Biaya bersama** 85% armada, 15% kontrak: diserap 2,83 / 2,86 / 2,87 M dan 0,50 / 0,51 / 0,51 M; `CEK_SDM_BERSAMA` 0.
4. **Kanal lapis umum** = dua kelas pemilik. Tidak ada penjualan internal (porsi internal kosong, sesuai ALIRAN); `CEK_E6_TANPA_PENDAPATAN` = 0.
Uji ubah kasus 1 dan 2 mengubah aliran 1–3 (harga solar → EAC dan pendapatan; kurva dan volume kerja; porsi bersama 80/20 dan 80/10 tidak habis).

## Input lapis khusus
Hidup: semua 40 ASUMSI L3.OPS44 (`PORSI_BBM_TARIF` mobilisasi sengaja kosong; `UNIT_KELUAR` Maret hanya mengubah unit akhir). `KELOMPOK_INPUT` (teks)
di masukan, tidak tampil. Tidak hidup: 3 AKTUAL (`BCM_SURVEI`, `LITER_FUELMAN`, `MARGIN_TUTUP`); cek pembandingnya dan `GAP_SURVEI` tidak ditampilkan.
Tarif pool mengikuti kegiatan diisi: E6 bengkel 25 rb dan utilitas 8–8,5 rb per unit-hari siap; E7 uji mutu 0,04% nilai terpasang.
Galat memo: tidak ada lagi sejak penjaga pembagi (dulu `L2.E6.MARGIN_PCT` 9 sel, kini 0). Tidak ada galat di baris laporan.

## Celah registry dan mesin BARU (6 celah + 1 catatan; bukti: mesin dengan masukan dikurangi/diubah, `/tmp`)
1. **`JAM_OP_PLAN = VOL_BCM / PRODUKTIVITAS` tanpa penjaga** (baris operasi, bukan memo). Kombinasi kelas–jenis yang tidak dikerjakan: 12 galat, CEK_NERACA GALAT
   tiap bulan. Data dulu mengisi `PRODUKTIVITAS` = 1 di kombinasi itu (volume 0); kini dijaga, isian dicabut (lihat bagian Pengganjal dicabut).
2. **ALIRAN menyuruh bahan, sumber daya, pool, dan upah E7 kosong, tetapi E7 tidak jalan tanpanya.** (a) `HARGA_RATA` E7 = saldo/stok tanpa penjaga: material
   tanpa stok → CEK_NERACA GALAT. Data dulu: stok pembuka 400 × 25 rb, tanpa pemakaian; kini dijaga, dicabut (lihat bagian Pengganjal dicabut). (b) Tanpa sumber daya dan jam orang: `UTILISASI`, `HC_LAPANGAN`,
   `FAKTOR_SERAP` galat (27 galat), CEK_NERACA GALAT; `UPAH_PROYEK` 0 padahal `IF_SDM_DISERAP` E7 499 jt (porsi SDM langsung hilang dari beban).
   Catatan `PORSI_BERSAMA_E7` sendiri menyebut basis jam orang kontrak. Data: regu survei dan pengawas lapangan (bukan armada) dan pool lapangan kecil.
3. **`MOBIL_SISA` tidak konsisten dengan `BEBAN_MOBIL`.** BEBAN_MOBIL = BIAYA_MOBILISASI × EV/BAC tiap bulan (benar bila isian = total kontrak, `*`);
   MOBIL_SISA menambahkan BIAYA_MOBILISASI tiap bulan: kontrak utama 2.880 / 5.781 / 8.649 jt untuk biaya total 3.000 jt. Isian sekali di bulan bayar
   membuat beban hanya terakui sebulan. Mobilisasi dikapitalisasi juga tanpa akun neraca (memo): kas keluar mengikuti amortisasi. MOBIL_SISA tidak ditampilkan.
4. **Eskalasi solar menilai ulang seluruh nilai kontrak** (`NILAI_TARIF` → `NILAI_KONTRAK_LANGSUNG`): indeks Maret 1,04 → 1,08 menaikkan pendapatan Maret
   2.081 jt (19.773 lawan 17.692; kontrak utama +1.679 jt), padahal eskalasi atas volume Maret ±0,2 M. Sejenis PRD-47 celah 2: `BUKU_PESANAN` kontrak sewa alat
   Maret −313 jt.
5. **Alokasi biaya armada memakai EV yang memuat RAP alat sewa pihak ketiga.** Kontrak sewa alat (50% alat sewa) menerima 1.313 jt biaya armada Januari,
   sekitar dua kali porsi RAP alat sendirinya (±650 jt); kontrak utama kekurangan. Persentase penyelesaian dan pendapatan antar kontrak bergeser.
6. **`TOT_BCM` menjumlah volume per kelas alat:** pengupasan yang sama dihitung excavator, dump truck, dan alat bantu, dan batubara dihitung di coal getting
   dan hauling: 1,42 juta lawan volume fisik 0,56 juta (Januari). Semua biaya/margin per satuan dan `CEK_SURVEI`/`GAP_SURVEI` lawan survei bias.
7. **Catatan `L2.E6.HARGA`/ALIRAN lawan rumus `RAP_BIAYA_E7 → RAP_UPAH_UNIT`:** biaya armada rencana masuk "upah RAP" (label saja; BAC dan EAC konsisten). Catatan.
Celah dikenal yang mengenai paket ini: pembagi tanpa penjaga di pos memo (MARGIN_PCT); cek pembanding aktual tidak dijaga status bulan; Excel menulis 0 saat
mesin galat. Porsi bersama tunggal untuk SDM langsung dan penyusutan sama dengan PRD-47 celah 3. `kerja/LINGKUP-L3-SISA.md` tidak memuat OPS-44.

## Pengganjal dicabut (Des 2026)
Dasar: `kerja/PENJAGA-PEMBAGI.md` bagian 4 butir 28, 29, 33 (BP-SKEMA §13). `kerja/RUTE-PRODUK.md` bagian 5 tidak memuat OPS-44 (E6/E7 tidak punya rute produk), jadi tidak ada penanda `TIDAK_LEWAT`.
Pembanding: mesin atas masukan lama dengan paket baru (`/tmp/o44_lama`, salinan masukan `/tmp/o44_lama_mas`).

**Dicabut (2):**
1. No. 28 `PRODUKTIVITAS` = 1 di 4 kombinasi kelas–jenis yang tidak dikerjakan (excavator–hauling, dump truck–coal getting, alat bantu–coal getting, alat bantu–hauling).
   `L3.OPS44.JAM_OP_PLAN` kini dijaga: kombinasi itu bernilai 0 seperti sebelumnya, tanpa galat.
2. No. 29 stok pembuka material kontrak 400 × 25 rb (10 jt) tanpa pemakaian. Anggota material tetap ada, stok dan saldo nol. `L2.E7.HARGA_RATA` kini dijaga (0, dulu 25 rb).

**Dibiarkan (1):** no. 33 regu survei, pengawas lapangan, dan pool lapangan kecil E7: status BELUM (`FAKTOR_SERAP` kelas a ragu; upah proyek kelas b tanpa pos penampung).
Selain itu `PORSI_BERSAMA_E7` memakai jam orang kontrak sebagai basis (celah 2b). **Dikembalikan: 0.**

**Bukti:** mesin `keluaran/` 0 galat (2 peringatan `STOK_TARGET` seperti sebelumnya), CEK_NERACA 0 tiap bulan. `bash model/uji_ops44.sh`: 0 galat rumus (3630),
Excel lawan mesin 3114 dari 3114, cek neraca dan jumlah cek hitungan 0 tiap bulan. `python3 model/uji_ubah_ops44.py`: 6 kasus cocok penuh dari 6 (sama dengan sebelumnya).
Berkurang 24 sel/13 baris workbook karena baris bernilai nol tidak ditampilkan: 4 baris `PRODUKTIVITAS`, blok mutasi material, `N_E7_MATERIAL` di neraca,
cek `E7_BAHAN` dan `E7_REKON_SEDIA` (tidak ada material lagi). `susunan_ops44.py` dan `uji_ubah_ops44.py` tidak diubah.

**Pengaruh ke angka** (39 sel berubah dari 7.377; semua karena butir 2, butir 1 tidak mengubah angka hitungan):

| Bulan | Laba bersih sebelum | sesudah | Jumlah aset sebelum | sesudah |
|---|---|---|---|---|
| 2027-01 | 1.693.762.070 | 1.693.762.070 | 111.347.552.371 | 111.337.552.371 |
| 2027-02 | 911.375.768 | 911.375.768 | 118.025.914.258 | 118.015.914.258 |
| 2027-03 | 3.264.595.589 | 3.264.595.589 | 117.112.935.571 | 117.102.935.571 |

Laba bersih tidak berubah. Jumlah aset turun 10 jt tiap bulan = persediaan material yang dicabut; lawannya saldo laba pembuka (penyeimbang neraca pembuka)
25.130.147.045 → 25.120.147.045, sehingga ekuitas juga turun 10 jt. Sel lain yang berubah: `L2.IF.SALDO_PERSEDIAAN`, `MK_ASET` (−10 jt), memo stok/harga material.

## Berkas
`skenario_ops44/tulis_masukan.py`, `masukan/`, `keluaran/`, `model/susunan_ops44.py`, `model/uji_ops44.sh`, `model/uji_ubah_ops44.py`. Berkas bersama tidak diubah.
Regresi: `uji_prd04.sh` 3912/3912 (percobaan pertama BadZipFile karena dijalankan bersamaan, ulang lulus), `uji_ops41.sh` (E6) 2853/2853 dan kunci 111/111,
`uji_ops46.sh` (E7) 4002/4002 dan kunci 111/111.
Pencabutan Des 2026 hanya mengubah `skenario_ops44/tulis_masukan.py`, `masukan/`, `keluaran/`, `model/o44x.*`, dan catatan ini.

## Belum selesai
- Kunci hitung tangan dan KEBIJAKAN.md bagian khusus OPS-44.
- Keputusan pemilik atas celah 1–6 dan catatan 7 (registry atau mesin); penyimpangan data dari ALIRAN (butir 2) menunggu keputusan itu.
- Lembar Ringkasan, Sensitivitas, Register Node; skenario 12 bulan.
