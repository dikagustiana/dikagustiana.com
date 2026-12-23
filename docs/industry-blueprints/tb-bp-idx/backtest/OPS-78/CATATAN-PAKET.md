# CATATAN PAKET OPS-78 (dua engine: E3 + E10), data REKAAN tiga bulan

**Paket ini TIDAK punya kunci hitung tangan. Engine E10 tetap belum pernah diuji dengan kunci hitung tangan** (`model/susunan_e10.py` dari
OPS-69 dipakai apa adanya). Buktinya hanya: workbook `model/o78x.xlsx` sama dengan mesin sel demi sel (4191 dari 4191 sesudah pencabutan pengganjal Des 2026; dulu 4215), hitung ulang LibreOffice
0 galat (4553 rumus; dulu 4569), cek neraca 0 dan jumlah cek 0 tiap bulan, 7 kasus ubah asumsi cocok penuh (`model/uji_ops78.sh`, `model/uji_ubah_ops78.py`).
Data: `skenario_ops78/tulis_masukan.py` → `masukan/`. Status: usulan. KEBIJAKAN.md masih kerangka dari `siapkan_backtest.py`.

## Cerita bisnis rekaan
Utilitas gas dan air terpadu, satu entitas, Januari–Maret 2027 (BP). Tanpa nama perusahaan, orang, merek, atau kota.
- **Instalasi (E3):** gas pemasok (0,24 USD/m3, refaksi 0,5%) dan air baku (150 Rp/m3, retribusi 110 Rp/m3) melewati penerimaan, pengolahan,
  transmisi; gas dan air olahan seluruhnya dipasok ke jaringan ritel sendiri. Jasa pihak ketiga: transmisi gas per volume (430 Rp/m3; Februari
  nominasi turun ke 4,6 jt m3) dan kapasitas dipesan (10 jt m3 × 110), sewa tangki (42 rb m3 × 92 rb) dan lewat terminal (14,5 rb/m3).
  Aset kelolaan engine (pipa intake dan katup, capex Februari 2,5 M), provisi pembongkaran pipa (tambah Februari 0,4 M, akresi, realisasi Maret).
- **Ritel (E10):** 45 rb pelanggan rumah tangga gas, 600 komersial dan industri gas, 120 rb rumah tangga air, 6 rb niaga air; abonemen dan tarif
  dua blok; kompensasi pemerintah 450 Rp/m3 untuk rumah tangga air (≈1 M/bulan); meter dipasang milik perusahaan, 40% pipa sambung dibeli
  pelanggan (alokasi harga bundel, aset kontrak); prabayar air 25%; kredit SLA industri gas Februari 162,6 jt; iuran badan pengatur 0,3%.
- Pendapatan 44,60 / 41,03 / 46,43 M; laba bersih 7,32 / 4,43 / 7,87 M; kas 37,4 / 35,6 / 18,2 M (Maret dividen 15 M, PPh 29 3 M, THR).
- **Kapasitas menganggur:** instalasi Februari (utilisasi penentu 0,73 < normal 0,80; 312,1 jt), ritel Maret (jaringan baru, 0,71 < 0,80; 408,7 jt).

## Aliran antar-engine (semua hidup)
1. **Penjualan internal:** kanal 'distribusi ritel sendiri' E3 (PORSI_INTERNAL_RITEL = 1) dengan harga = HPP per m3 (HARGA_TRANSFER_GAS/AIR);
   E10 mencatat VOL_DISTRIBUSI × BIAYA_PASOKAN_UNIT (rumus L3 = penjualan internal / volume masuk jaringan) = 19,48 / 18,95 / 20,07 M =
   `L2.IF.PDPT_INTERNAL`, dieliminasi sekali (ELIM susunan_multi). `CEK_VOL_ENGINE` = 0.
2. **Biaya bersama lapis umum** 55% instalasi, 45% ritel: diserap 3.318 / 3.502 / 3.522 jt dan 2.715 / 2.865 / 2.882 jt; `CEK_SDM_BERSAMA`, `CEK_PORSI_BERSAMA` = 0.
3. **Kanal bersama:** kelima kanal di lapis umum dan kedua engine; kanal milik engine lain kosong (`CEK_KEPEMILIKAN_KANAL` = 0 di mesin; di workbook
   baris ini tidak tampil karena semua selnya mati dan dipangkas pembangkit, sama seperti OPS-69).
Uji ubah kasus 1–2 mengubah aliran ini (pasok gas tidak sama dengan volume masuk jaringan → cek 115.000 m3; harga gas pemasok; porsi bersama 65/30).

## Input lapis khusus
- Hidup: 91 dari 94 ASUMSI L3; 93 dari 97 baris `masuk_ke` (non-DIMENSI) diisi atau berumus.
- Tidak diisi: `PENGHAPUSAN_PCT_E3` (gas dan air tidak disimpan sebagai barang jadi), `CAD_NRV_UNIT_E3` (harga transfer = biaya), `TARIF_BORONG_E3`
  (celah 2). 7 baris AKTUAL tidak diisi (bulan BP); 6 CEK pembanding L3 tidak ditampilkan.
- Engine diisi langsung: E3 `TIDAK_LEWAT` (rute; dulu `KOEF_IKUTAN` celah 1, dicabut Des 2026), `DIO_IKUTAN`, shift cadangan terminal, tarif pool; E10 SSP/bayar perangkat/komitmen,
  tiket, komisi sambungan, garansi, SLA, pungutan, jam operasi, umur sistem tagihan, tarif pool.
- Tidak hidup: E10 lisensi, pemeliharaan, pengembangan perangkat lunak (fase "tidak dipakai"), kontrak merugi, komisi perpanjangan, porsi internal;
  E3 kontrak progres, cukai, kemasan, cadangan NRV, shift tambahan (cadangan terminal tidak terpakai di data dasar).
- `kerja/LINGKUP-L3-SISA.md` tidak memuat OPS-78; pemeriksaan `Paket.lingkup_huruf`: tidak ada baris data L3 berlingkup salah.

## Galat memo
Tidak ada galat mesin di data dasar (hanya peringatan BERIKUT bulan terakhir).

## Celah BARU (dengan bukti)
1. **Registry E3, `HARGA_RATA_IKUTAN[b]` tanpa penjaga 0/0**, padahal DIMENSI L3 `IKUTAN_E3` hanya memberi "produk ikutan olah tidak dipakai". Run
   pertama: galat `L2.E3.HARGA_RATA_IKUTAN` Januari, `L1.15.CEK_NERACA` = GALAT tiga bulan. Stok pembuka tidak menolong (terjual habis bulan
   pertama). Diakali dengan endapan lumpur 0,2% di tahap pengolahan air, tanpa nilai jual (dicatat di `tulis_masukan.py`). Pola sama dengan celah 1 OPS-69 (E5).
2. **Catatan L3 `REND_PCT_E3` "kosong berarti tahap tidak dilalui dan dianggap rendemen penuh" tidak sesuai mesin:** kosong = 0, `INPUT_STASIUN`
   bagi nol. Bukti: tanpa `REND_PCT_E3[jasa sewa tangki, penerimaan]` → galat `L2.E3.INPUT_STASIUN` tiga bulan, `CEK_NERACA` = GALAT. Diisi 100%.
   Akibatnya semua produk tetap "lewat" semua tahap: `INPUT/OUTPUT_STASIUN[gas, terminal]` = 3,15 jt m3; `CEK_KAP_UNIT` menjumlah satuan campur
   dan upah borongan akan membayar volume yang hanya lewat, sehingga `TARIF_BORONG_E3` tidak diisi (terminal memakai basis JAM).
3. **Registry L3, `BIAYA_PASOKAN_RITEL` satu tarif campuran gas dan air** (VOL_DISTRIBUSI skalar): 3.034 Rp/m3 Januari, padahal HPP gas 4.444 dan air
   1.677. Memo `BIAYA_UNIT[o]` jadi salah arah: rumah tangga air 4.521, industri gas 3.303 (di bawah biaya gasnya). Total pasokan tetap = penjualan
   internal (laporan tidak terdampak). Memo.
4. **Registry L3, `CEK_VOL_ENGINE`** membandingkan `VOL_JUAL_BP` (ikut skenario volume) dengan `VOL_DISTRIBUSI` (tidak ikut): uji ubah kasus 7
   (volume +10%) menyalakan cek 1.924.500 m3 walau data konsisten; volume masuk jaringan juga harus diisi terpisah dari pasok (dua isian). Catatan.
Pembangkit (bukan registry): cek bersatuan selain Rp/unit/jam/satuan/hari/orang (di sini m3) tidak mendapat kolom Total, sehingga tidak ikut
`Jumlah cek`. Kini diperbaiki terpusat di `bangun_excel.py` (baris CEK di sheet Cek selalu diberi Total); tambalan `TOTAL` di `susunan_ops78.py`
dibuang (workbook sel demi sel sama). PRD-08 dan PRD-59 memang kena (cek kg, m3, pohon, ha, ekor di HITUNGAN), juga PRD-06, 07, 09, 10, 20.
Sudah dikenal, hanya dirujuk: pembagi tanpa penjaga di pos memo; cek pembanding aktual tidak dijaga status bulan; Excel menulis 0 saat mesin galat bagi nol.

## Pengganjal dicabut (Des 2026)
Dasar: `kerja/PENJAGA-PEMBAGI.md` §4 (BP-SKEMA §13) dan `kerja/RUTE-PRODUK.md` §5 (BP-SKEMA §14). Hanya `skenario_ops78/tulis_masukan.py` yang diubah.
Pembanding: mesin (registry baru) atas masukan lama → `/tmp/o78lama/out` (salinan masukan lama `/tmp/o78lama/masukan`).

**Dicabut (2):**
1. Penjaga no. 18 – endapan lumpur 0,2% tanpa nilai jual (`L2.E3.KOEF_IKUTAN[air, ikutan, pengolahan]`). `HARGA_RATA_IKUTAN` kini 0 tanpa galat. Celah baru 1 tertutup.
2. Rute no. 7 – 18 isian `REND_PCT_E3` = 1 dicabut. 15 sel yang hanya dilewati ditandai `L2.E3.TIDAK_LEWAT` = `YA` di sel engine (L3 tidak punya baris
   rute): gas dan air di terminal; transmisi per volume di penerimaan, pengolahan, terminal; kapasitas dipesan di keempat tahap (tanpa arus fisik);
   sewa tangki dan lewat terminal di penerimaan, pengolahan, transmisi. 3 sel lain (transmisi per volume di transmisi, sewa tangki dan lewat terminal
   di terminal) dikosongkan: kosong = rendemen penuh. Celah baru 2 tertutup di mesin; catatan L3 `REND_PCT_E3` ("kosong berarti tahap tidak dilalui")
   masih teks lama di registry L3 (lihat bawah).

**Dibiarkan (2):**
- Rute no. 7 bagian borongan: `TARIF_BORONG_E3` tetap kosong, terminal tetap basis JAM. Daftar tidak menyebut stasiun atau tarif semula dan skenario
  tidak pernah punya tarif borongan; memilihnya = keputusan rancangan skenario baru, bukan pengembalian. Sekarang borongan aman dipakai (tidak
  membayar arus semu); terminal tetap mencampur m3 sewa tangki dan m3 lewat (satuan campur), jadi basis JAM tetap masuk akal.
- Penjaga no. 31 (rendemen tahap tidak dilalui, `INPUT_STASIUN` BELUM): untuk OPS-78 sudah terselesaikan lewat rute no. 7; tidak ada isian tersisa.
- `L2.E3.DIO_IKUTAN[ikutan]` = 0 dan saldo awal ikutan 0 tetap (bukan pengganjal; tanpa arus).

**Dikembalikan: 0.**

**Pengaruh ke angka (mesin, sebelum = sesudah, selisih 0 rupiah):**

| Bulan | Laba bersih | Jumlah aset |
|---|---|---|
| Jan 2027 | 7.317.713.171 | 853.664.227.343 |
| Feb 2027 | 4.432.057.495 | 870.734.409.176 |
| Mar 2027 | 7.870.176.265 | 854.712.845.228 |

Pendapatan, HPP, `CEK_NERACA` (≈0 tiap bulan), galat (hanya 5 peringatan BERIKUT) juga sama. Yang berubah hanya kuantitas dan memo E3 (318 sel):
- `INPUT_STASIUN`/`OUTPUT_STASIUN` 15 sel × 3 bulan menjadi 0 (dulu arus semu, mis. gas 3,15 jt m3 di terminal, kapasitas dipesan 10 jt m3 di
  semua tahap). Tidak ada jam, energi, borongan, atau basis pool di sel itu, jadi tidak ada uang yang pindah; `CEK_KAP_UNIT` tetap 0.
- Endapan: `VOL_IKUTAN` 6.916 / 6.768 / 7.234 m3 → 0; `SUSUT_PCT` air pengolahan 3,8% → 4%; `SUSUT_UNIT` naik sama besar (131.409 → 138.325 m3
  Jan). Endapan tidak bernilai, jadi biaya air olahan tidak berubah. Memo `CEK_MASSA`/`CEK_MASSA_RANTAI` air (hanya bermakna bulan AKTUAL) ikut naik.

**Bukti sesudah:** `bash model/uji_ops78.sh`: 0 galat (4553 rumus), mesin cocok 4191 dari 4191; cek neraca 0, jumlah cek hitungan 0, peringatan
batas operasi 0 tiap bulan; Jumlah cek 0. Penanda tampil di Asumsi Instalasi (15 baris "Tidak melalui tahap (YA)"). `python3 model/uji_ubah_ops78.py`:
7 dari 7 cocok penuh (kasus 7 tetap menyalakan `CEK_VOL_ENGINE` 1.924.500 m3, celah 4). `susunan_ops78.py` dan `uji_ubah_ops78.py` tidak diubah.

**Perlu berkas bersama / registry (dicatat, tidak diubah):**
- `L3.OPS78.REND_PCT_E3` catatan masih "kosong berarti tahap tidak dilalui"; seharusnya "kosong = rendemen penuh; tahap tidak dilalui ditandai
  `L2.E3.TIDAK_LEWAT`". L3 OPS-78 juga tidak punya baris rute, jadi penanda diisi di sel engine.
- `backtest/OPS-78/DAFTAR-INPUT.csv` dibuat sebelum tambal rute (tanpa `L2.E3.TIDAK_LEWAT`); pemeriksaan `tulis_masukan.py` kini mengambil baris
  ASUMSI yang tidak ada di daftar itu dari registry paket. Bangkitkan ulang lewat `alat/siapkan_backtest.py` bila pemilik setuju.

## Berkas
Skenario `skenario_ops78/tulis_masukan.py`; susunan `model/susunan_ops78.py`; uji `model/uji_ops78.sh`, `model/uji_ubah_ops78.py`; bantu `kerja_ops78/ringkas.py`.
Berkas bersama: **tidak diubah** (`susunan_e3.py` blok ASET_LAIN dan `susunan_e10.py` dipakai apa adanya). Regresi sesudahnya: `uji_prd04.sh` 3912/3912,
`uji_prd01.sh` (E3) 2091/2091 + kunci 87/87, `uji_ops69.sh` (E10) 2535/2535.

## Belum selesai
- Kunci hitung tangan untuk OPS-78 dan E10; KEBIJAKAN.md bagian B–E.
- Perbaikan celah 3–4 (keputusan pemilik; celah 1–2 tertutup registry Des 2026, pengganjal dicabut); tarif pasokan per produk di E10.
- Ambil-atau-bayar dan sambung baru tidak tertagih masih memo (belum dibukukan); kandidat naik lapis.
- Lembar Ringkasan, Sensitivitas, Register Node; skenario 12 bulan.
