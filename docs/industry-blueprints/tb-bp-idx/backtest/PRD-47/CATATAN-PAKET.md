# CATATAN PAKET PRD-47 (dua engine: E2 plant + E7 kontrak pasang)

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya: workbook `model/p47x.xlsx` sama dengan mesin sel demi sel (3738 dari 3738 sesudah pencabutan Des 2026; dulu 3723),
hitung ulang LibreOffice 0 galat, cek neraca dan jumlah cek HITUNGAN 0 tiap bulan, 6 kasus ubah asumsi cocok penuh (`model/uji_prd47.sh`,
`model/uji_ubah_prd47.py`). Data REKAAN: `skenario_prd47/tulis_masukan.py` → `masukan/`. KEBIJAKAN.md masih kerangka dari `siapkan_backtest.py`.

## Cerita bisnis rekaan
Plant beton siap pakai dan precast yang juga memasang precast lewat kontraknya sendiri, Januari–Maret 2027 (BP):
- **Plant (E2):** beton siap pakai mutu rendah dan mutu tinggi (m3, kanal penjualan ready mix), precast struktur dan precast pelat dan dinding
  (unit, kanal penjualan precast putus dan pasokan ke kontrak sendiri). Stasiun batching, pencetakan precast, curing dan finishing.
- **Kontrak pasang (E7):** kontrak precast gedung (pemilik swasta, nilai tetap 19,5 M, sekitar 72% selesai di awal, serah terima dan retensi cair
  Maret) dan kontrak precast infrastruktur (pemilik pemerintah, ditandatangani Februari, uang muka 15%). Item ereksi struktur, ereksi pelat dan dinding,
  sambungan dan grouting.
- (Angka di bawah sebelum pencabutan Des 2026; sesudahnya lihat "Pengganjal dicabut".) Pendapatan 10,52 / 9,94 / 12,38 M; laba bersih 441 / 281 / 295 jt; kas 4,36 / 5,43 / 3,00 M (Maret menyentuh kas minimum, rekening koran 2,06 M).
- Kapasitas: Januari menganggur di kedua engine (plant utilisasi 0,66 < normal 0,75, beban 35,9 jt; kontrak 0,45 < 0,60, beban 40,6 jt);
  Februari shift tambahan pencetakan precast (utilisasi 1,01, biaya 47,7 jt).

## Aliran antar-engine (semua hidup)
1. **Pasokan elemen ke kontrak sendiri, dieliminasi:** volume pasok = pemakaian elemen kontrak (`PASOK_STRUKTUR/PELAT` 96/141/180 dan 240/328/336 unit),
   harga jual internal = harga transfer = HPP per unit plant (`HARGA_PASOK_*`, `TRANSFER_*` ke harga RAP elemen). `PORSI_INTERNAL_PASOK` = 1:
   `L2.IF.PDPT_INTERNAL` 1,03 / 1,49 / 1,75 M dikurangkan dari pendapatan, beban pokok, piutang, PPN, dan utang bahan.
   `CEK_TRANSFER_STRUKTUR/PELAT` dan `CEK_ELIMINASI_INTERNAL` 0 tiap bulan.
2. **Biaya bersama lapis umum** dibagi 70% plant, 30% kontrak (`PORSI_BERSAMA_E2/_E7`): diserap 562 / 640 / 619 jt dan 241 / 274 / 265 jt; `CEK_SDM_BERSAMA` 0.
3. **Kanal lapis umum:** lima kanal (3 kanal plant, 2 kelas pemilik) per piutang, CKPN, DSO, PPN membaca `L2.IF.*` gabungan.
Uji ubah kasus 1 dan 2 mengubah aliran ini (kurva pasang, porsi bersama 60/40 dan 65/30 yang tidak habis, eliminasi 50%, harga elemen di kontrak).

## Input lapis khusus
Hidup: semua ASUMSI lapis khusus, kecuali `KIRIM_PER_M3[c=pasokan ke kontrak precast]` (sengaja kosong: angkut ke lokasi kontrak dipikul kontrak).
Tidak hidup: AKTUAL (`PAKAI_OPNAME`, `M3_BATCH_TIKET`, `TIKET_KIRIM`, `UNIT_LEMBAR_COR`); cek pembandingnya tidak nol di bulan BP (celah dikenal) dan tidak ditampilkan.
`BASIS_UPAH` (teks) diisi di masukan, tidak tampil di workbook. Engine tanpa pengisi lapis khusus yang diisi: kelas pemilik, nilai kontrak gedung, uang muka,
garansi, VO, tender, sumber daya kontrak, pool kedua engine termasuk tarif pool mengikuti kegiatan, shift cadangan pencetakan.
Galat memo: tidak ada (galat.csv hanya 4 peringatan BERIKUT bulan terakhir).

## Celah registry dan mesin BARU (dengan bukti)
1. **Harga beli elemen di kontrak tidak punya pengisi, dan catatan `L3.PRD47.ALIRAN` bertentangan dengan rumus.** ALIRAN menyuruh harga beli elemen
   di engine kontrak dibiarkan kosong, tetapi `HARGA_PASOK_*` memberi plant pendapatan internal yang lalu dieliminasi dari beban pokok
   (`L1.15.HPP = IF_HPP − PDPT_INTERNAL`), dan `CEK_ELIMINASI_INTERNAL` membandingkannya dengan `L2.E7.BELI_RP[elemen]`. Bukti (mesin, masukan
   tanpa baris `L2.E7.HARGA_LOKAL[m=elemen]`): `CEK_ELIMINASI_INTERNAL` = 1.029 / 1.486 / 1.754 jt, laba kotor 2.505 / 2.471 / 2.914 jt lawan
   1.692 / 1.399 / 1.602 jt (biaya elemen hilang dari laporan), POC infrastruktur 0,02/0,04 lawan 0,05/0,11. Di paket ini `L2.E7.HARGA_LOKAL[m=elemen]`
   diisi tangan sebesar `L2.E2.HPP_UNIT` hasil mesin (dibaca `tulis_masukan.py` dari keluaran putaran sebelumnya). Akibatnya di uji ubah yang menggeser
   HPP plant cek ini tidak nol (angka tetap cocok dengan mesin). Butuh baris registry `TRANSFER_* → L2.E7.HARGA_LOKAL[m=elemen]` dan ALIRAN diperbaiki.
2. **Nilai kontrak yang dihitung dari RAP mengambang tiap bulan.** RAP elemen = HPP per unit plant bulan berjalan, jadi `NILAI_KONTRAK_AWAL`
   kontrak infrastruktur (tanpa nilai langsung) 14.375 jt (Feb, bulan tanda tangan, = `KONTRAK_BARU`) lalu 14.619 jt (Mar) tanpa VO. `BUKU_PESANAN`
   Maret 12.703 jt tidak memuat kenaikan 243,6 jt itu, dan pendapatan POC ikut mengejar. Butuh nilai kontrak dibekukan di bulan tanda tangan.
3. **Upah variabel dan biaya shift satu engine dibagi ke engine lain.** `L1.9.UPAH_HARIAN[k=LANGSUNG] = L2.IF.UPAH_VARIABEL` (jumlah dua engine;
   Feb 198,9 jt = plant 144,5 + kontrak 54,4, termasuk shift tambahan pencetakan 47,7 jt), lalu dibagi `PORSI_BERSAMA`. Kontrak ikut memikul 30% shift
   plant (14,3 jt Februari) dan plant 70% upah variabel kru ereksi. Butuh upah variabel tiap engine dikeluarkan dari pembagian porsi bersama.
4. **Borongan stasiun E2 dihitung untuk produk yang tidak melewati stasiun itu.** `UPAH_VARIABEL` E2 = `OUTPUT_STASIUN[p,s: BASIS_UPAH=BORONG] × TARIF_BORONG[s]`
   untuk semua p; ready mix tercatat keluar dari pencetakan dan curing (`OUTPUT_STASIUN[ready mix, curing]` = 5.532 m3 Januari). Bila curing borongan
   25.000, ready mix kena ±138 jt/bulan upah yang tidak ada. Dihindari di data (borongan hanya di batching). Sejenis celah `CEK_KAP_UNIT` tanpa rute
   yang sudah dikenal, tetapi yang ini mengubah biaya, bukan hanya cek. (Des 2026: tertutup oleh penanda rute BP-SKEMA §14; lihat "Pengganjal dicabut".)
Celah dikenal yang mengenai paket ini: `CEK_KAP_UNIT` tanpa rute (pencetakan −5.284 unit Januari, karena ready mix ikut dihitung; Des 2026 tertutup kecuali sisa satuan campur Maret, lihat di bawah); cek pembanding aktual tidak dijaga status bulan.
`kerja/LINGKUP-L3-SISA.md` tidak memuat PRD-47; baris lapis khusus yang mencampur huruf dua engine (`PDPT_PRECAST`: p plant + r kontrak) dihitung benar.

## Berkas bersama yang diubah
`model/susunan_e2.py` (blok pilihan `BEBAN_JUAL_KHUSUS` di akhir berkas) dan `model/susunan_multi.py` (satu entri `PILIHAN[('E2','JUAL_KHUSUS')]`):
biaya kirim plant masuk `L2.E2.BEBAN_JUAL_LAIN` lewat `KIRIM_TOTAL` dan butuh baris laporan. Regresi sesudahnya: `uji_prd04.sh` 3912/3912,
`uji.sh` (PRD-03) 7800/7800, 1968/1968, kunci 87/87, `uji_ops46.sh` 4002/4002, kunci 111/111, `uji_struktur_multi.py` 24/24.

## Pengganjal dicabut (Des 2026)
Dasar: `kerja/RUTE-PRODUK.md` bagian 5 no. 18 (bisa); `kerja/PENJAGA-PEMBAGI.md` bagian 4 tidak memuat PRD-47. Registry, paket, mesin, dan
berkas bersama tidak diubah; hanya `skenario_prd47/tulis_masukan.py`, lalu `masukan/` dan `keluaran/` dibangkitkan ulang (dua putaran: harga
elemen di kontrak dibaca dari `HPP_UNIT` putaran sebelumnya; putaran ketiga identik). Pembanding: masukan lama dijalankan dengan paket yang sama
ke `/tmp/cabut47/lama`; rute saja (masukan lama + 4 penanda) ke `/tmp/cabut47/rute`.

**Dicabut (2 butir):**
1. Rute: `L2.E2.TIDAK_LEWAT = YA` untuk 4 pasangan (beton siap pakai mutu rendah dan mutu tinggi × pencetakan precast, curing dan finishing;
   `TIDAK_LEWAT2` di skrip). Tidak ada isian angka yang dicabut: jam, energi, dan reject ready mix di dua stasiun itu memang tidak pernah diisi.
2. Borongan dikembalikan ke curing dan finishing: `BASIS_UPAH` BULANAN → BORONG, `TARIF_BORONG[curing]` Rp 25.000 per unit keluar (REKAAN,
   tarif yang disebut celah 4 di atas). Dulu borongan dipaksa hanya di batching karena ready mix ikut "keluar" dari curing. **Stasiun dan tarif
   adalah tafsiran pencabut** dari celah 4 (catatan lama hanya berkata "bila curing borongan 25.000"); perlu konfirmasi pemilik. Kembali ke
   BULANAN cukup dua baris (`BASIS2`, `BORONG2`). Pencetakan tetap JAM, batching tetap BORONG 8.000 (dilewati semua produk).
- Skrip: `DAFTAR-INPUT.csv` dibuat sebelum rute produk; baris ASUMSI yang belum ada di sana (mis. `L2.E2.TIDAK_LEWAT`) kini dibaca dari registry `paket/`.

**Dibiarkan (0 butir pengganjal).** Bukan pengganjal, tidak diubah: `HARGA_LOKAL[m=elemen]` diisi tangan (celah 1, butuh registry);
`KIRIM_PER_M3[pasokan ke kontrak]` kosong (keputusan cerita). **Dikembalikan: tidak ada.**

**Hasil mesin.** `CEK_NERACA` 0 tiap bulan; 0 sel GALAT; galat.csv tetap 4 peringatan BERIKUT; `CEK_ELIMINASI_INTERNAL`, `CEK_TRANSFER_*` tetap 0.

**Pengaruh ke angka** (Rp):

| Bulan | Laba bersih lama | baru | selisih | Jumlah aset lama | baru | selisih |
|---|---|---|---|---|---|---|
| Jan | 441.468.068 | 402.269.973 | −39.198.096 | 31.342.802.753 | 31.295.527.548 | −47.275.205 |
| Feb | 280.818.605 | 252.216.293 | −28.602.313 | 35.302.378.385 | 35.227.615.165 | −74.763.220 |
| Mar | 295.013.931 | 272.684.624 | −22.329.307 | 35.217.886.809 | 35.180.137.385 | −37.749.424 |

- **Rute saja: laba bersih dan jumlah aset sama persis** (60 sel berubah, semuanya non-Rp: `TIDAK_LEWAT`, `LEWAT`, `INPUT_STASIUN`,
  `OUTPUT_STASIUN` 12 sel masing-masing, `CEK_KAP_UNIT` 6, `L3.PRD47.CEK_CETAK` ready mix 6 menjadi 0). `CEK_KAP_UNIT` pencetakan
  −5.284 / −4.384 / −6.047 → 0 / 0 / −21,3; curing −4.896 / −4.504 / −5.653 → 0.
- **Seluruh selisih Rp berasal dari borongan curing** (perubahan asumsi upah, bukan efek pengganjal): unit precast keluar curing 780 / 1.061 / 1.040
  × 25.000 × indeks upah 1,06 = `UPAH_VARIABEL` E2 +20,7 / +28,1 / +27,6 jt. Jalurnya: (a) HPP per unit precast naik (pelat +12,7 / +18,2 / +20,0 rb;
  struktur +7,8 / +12,4 / +14,0 rb), sebagian tertahan di WIP dan barang jadi; ready mix −95 per m3 (bagi ulang upah langsung lapis umum);
  (b) harga transfer elemen naik, pendapatan internal +3,8 / +7,7 / +9,3 jt (dieliminasi, cek 0), EAC kontrak gedung +49 / +77 / +90 jt sehingga
  progres biaya turun dan pendapatan POC gedung −36,0 / −17,7 / −6,5 jt; nilai kontrak infrastruktur dari RAP ikut naik (celah 2);
  (c) 30% upah variabel plant ikut porsi bersama ke kontrak (celah 3). Laba kotor −50,3 / −36,7 / −28,6 jt; sesudah pajak −39,2 / −28,6 / −22,3 jt.
  Aset turun karena kas (−17,3 / −36,2 jt Jan/Feb) dan aset kontrak; Maret rekening koran ditarik 67,1 jt lebih banyak (kas di minimum).
- **Celah sisa (bukan pengganjal, tidak diubah):** `CEK_KAP_UNIT[pencetakan]` Maret −21,3 unit: precast masuk 1.077 unit lawan
  `KAP_PER_JAM` 1,5 × 704 jam = 1.056, padahal jam mesin 638 < 704 (`CEK_KAP` 0). Satu `KAP_PER_JAM` untuk dua produk dengan jam mesin
  0,9 dan 0,45 per unit adalah satuan campur (sejenis RUTE no. 24). Memperbaikinya mengubah skenario; keputusan penyusun data.

**Bukti workbook:** `bash model/uji_prd47.sh`: 4.168 rumus 0 galat; Excel lawan mesin **3.738 dari 3.738** (+15: 4 penanda rute dan tarif
borongan curing × 3 bulan, tampil lewat `susunan_e2` bersama); cek neraca 0 dan jumlah cek HITUNGAN 0 tiap bulan. `python3 model/uji_ubah_prd47.py`:
**6 dari 6** cocok penuh (cek neraca 0; jumlah cek tidak nol di kasus yang menggeser HPP plant, seperti sebelumnya, celah 1). `model/susunan_prd47.py`
dan `uji_ubah_prd47.py` tidak diubah.

## Belum selesai
- Kunci hitung tangan dan KEBIJAKAN.md PRD-47.
- Perbaikan celah 1–3 (keputusan pemilik: registry atau mesin); celah 4 tertutup rute.
- Konfirmasi pemilik: borongan curing Rp 25.000 (tafsiran pencabut); `DAFTAR-INPUT.csv` belum memuat `L2.E2.TIDAK_LEWAT` (`alat/siapkan_backtest.py`, di luar paket ini).
- Lembar Ringkasan, Sensitivitas, Register Node; skenario 12 bulan.
