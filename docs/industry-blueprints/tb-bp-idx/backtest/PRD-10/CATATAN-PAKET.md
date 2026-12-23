# CATATAN PAKET PRD-10 (dua engine: E4 + E3)

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya: workbook `model/p10x.xlsx` sama dengan mesin sel demi sel (4551 dari 4551),
hitung ulang LibreOffice 0 galat (4948 rumus), cek neraca dan semua cek HITUNGAN 0 tiap bulan, dan 6 kasus ubah asumsi cocok penuh
(`model/uji_prd10.sh`, `model/uji_ubah_prd10.py`). Data REKAAN: `skenario_prd10/tulis_masukan.py` → `masukan/`. KEBIJAKAN.md masih kerangka.

## Cerita bisnis rekaan
Kebun dan pabrik pengolahan hasil perkebunan dalam satu entitas, Januari–Maret 2027 (BP):
- **Kebun (E4):** karet belum menghasilkan 300 ha (sisip 20 ha Februari, biaya dikapitalisasi), karet menghasilkan 1.200 ha (sadap; gugur daun
  Februari–Maret menurunkan hasil), tebu tanaman pertama 120 ha (tanam Januari, dikapitalisasi), tebu keprasan 400 ha (tebang 17/15/20%),
  kakao menghasilkan 250 ha. Populasi karet dan kakao dalam pokok, tebu dalam hektare. Blok menghasilkan diamortisasi sepanjang sisa umur ekonomis.
- **Pabrik (E3):** karet remah (giling dan cuci, pengeringan, pres dan kemas), gula kristal (giling dan ekstraksi nira, pemurnian dan
  kristalisasi; tetes serta ampas dan blotong sebagai produk samping), biji kakao kering (fermentasi, pengeringan). Bahan dari kebun sendiri dan
  dari petani (karet per kg kering = harga basah/KKK, tebu rakyat bagi hasil = porsi petani × rendemen gula × harga gula acuan).
- Pendapatan 21,30 / 12,20 / 20,43 miliar; laba bersih 3,94 / 1,24 / 2,38 miliar; kas 6,6 / 9,1 / 5,8 miliar (dividen 3 miliar Maret, rekening koran tidak terpakai).
- Kapasitas: pabrik menganggur Februari (utilisasi tahap penentu 0,72 di bawah normal 0,80; beban 67,1 juta); Januari 0,81, Maret 0,90.

## Aliran antar-engine (semua hidup)
1. **Transfer hasil kebun pada harga pokok, dieliminasi.** E4 menjual ke kanal `pabrik pengolahan sendiri` pada `HARGA_TRANSFER_* = HPP_KG`
   (karet 18.093 / 25.523 / 23.585, tebu 304 / 316 / 329, kakao basah 12.884 / 20.170 / 21.158 per kg); E3 membeli `* kebun sendiri` pada
   `HARGA_BAHAN_SENDIRI_*` (nilai sama). `PORSI_INTERNAL` = 1 (rumus L3). `L2.IF.PDPT_INTERNAL` 4.789 / 4.653 / 4.867 juta dieliminasi sekali
   oleh `susunan_multi` (REKON gabungan 0). `CEK_TRANSFER_KARET/TEBU/KAKAO/RP` = 0.
2. **Biaya bersama lapis umum** dibagi 62% kebun, 38% pabrik: diserap 3.158 / 3.185 / 3.185 juta dan 1.935 / 1.952 / 1.952 juta;
   `L1.9.CEK_SDM_BERSAMA` dan `CEK_PORSI_BERSAMA` = 0.
3. **Kanal lapis umum** = gabungan empat kanal kedua engine.
Uji ubah kasus 1 dan 2 mengubah aliran ini (porsi kanal, porsi bahan sendiri, porsi bersama tidak habis; harga transfer lewat biaya kebun dan skenario).

## Input lapis khusus
Hidup: 63 dari 63 ASUMSI lapis khusus (tidak ada AKTUAL di L3 PRD-10). Diisi langsung di engine karena tanpa pengisi L3: E4 `PORSI_BULAN`,
`JAM_ORANG_HARI`, `HC_HARIAN`, `SELISIH_PAKAI`, `SUSUT_PCT`, `DISKON_PCT`, `KAP_NORMAL`, pool dan tarif pool (per populasi-hari);
E3 `JAM_ORANG_UNIT`, `BASIS_UPAH` (atribut anggota; JAM di pres karet dan fermentasi, sisanya BULANAN), `HARI_WIP`, `LUAS_PRODUK`, `REFAKSI_PCT`
(bahan petani), `SELISIH_PAKAI`, `KLAIM/RETUR_PCT`, `HC_HARIAN`, `KAP_NORMAL`, pool dan tarif pool (per jam mesin). Tidak dipakai: nilai wajar,
plasma, afkir jual, blok pilihan E3, shift cadangan.

Kuantitas transfer tidak ditautkan registry (sama dengan PRD-08 celah 2): skrip mengisi porsi bahan sendiri dari pasokan kebun, lalu porsi kanal
pabrik sendiri = `BELI_UNIT` bahan sendiri / `JUAL_P` dari jalan mesin sementara (Decimal 34 digit).

## Galat memo (mesin)
3 galat bagi nol, semua memo: `L2.E4.FCR[blok karet belum menghasilkan]` (tanpa pakan dan tanpa hasil). Tidak ada galat di baris laporan.

## Celah registry dan mesin BARU (dengan bukti)
1. **Populasi-hari menjumlah satuan berbeda.** Registry L3 menetapkan populasi tebu dalam hektare, karet dan kakao dalam pokok. Basis JAM_MESIN E4
   (`EKOR_HARI`: listrik, sanitasi, asuransi, `OVH_GERAK`) dan `UTIL_RATA` menjumlah keduanya. Bukti hasil.csv Jan `L2.E4.ALOKASI[g=listrik dan air kebun]`:
   tebu keprasan 400 ha 11.100 Rp, karet menghasilkan 1.200 ha 14,43 juta (28 lawan 12.025 Rp/ha). `UTIL_RATA` praktis hanya karet dan kakao.
2. **Sisip/tanam ke kohort yang sudah berisi mengulang umur seluruh kohort** (engine E4 `UMUR` = `UMUR_MASUK` + hari bila `MASUK` ≠ 0; `BOBOT` sama).
   Bukti: `L2.E4.UMUR[blok karet belum menghasilkan]` 931 → 134 hari di Februari (sisip 20 ha). Tidak berdampak di sini (porsi produktif 0, tanpa
   amortisasi), tetapi sisip di blok menghasilkan akan mengubah `SISA_HARI_PRODUKSI` dan amortisasi; tebu keprasan yang masuk ke kohort berbobot akan mengulang bobot.
3. **`PENOLONG_KG` berlabel "per kg masuk" tetapi `masuk_ke` `RESEP_KELUAR`** (dikali `VOL_PROD`, kg produk). Di sini diisi per kg produk
   (gula 0,02, karet 0,005); bila diisi per kg tebu masuk, pemakaian gula 13 kali lebih kecil dari maksudnya.
Yang sudah dikenal, mengenai paket ini (dirujuk saja):
- (Des 2026: pengganjal rendemen 1 sudah dicabut, lihat "Pengganjal dicabut" di bawah.) Rendemen kosong = 0 → tahap yang tidak dilalui diisi 1 (PRD-16 no. 1); `CEK_KAP_UNIT` negatif di 6 dari 7 tahap karena arus semu (PRD-16 no. 2, PRD-17);
  borongan dihindari karena sebab yang sama.
- Satu `PORSI_BERSAMA` juga membagi penyusutan pabrik ke kebun (OPS-62 no. 3); upah harian/borongan ikut dibagi porsi bersama (OPS-49 no. 2).
- Kuantitas transfer tidak ditautkan (PRD-08 no. 2). `kerja/LINGKUP-L3-SISA.md`: tidak ada baris PRD-10; `BEBAN_SADAP_PANEN` (huruf s E4 dan p E3
  dalam satu baris) dihitung benar di mesin (Jan 257,9 + 510,6 = 768,5 juta, diperiksa tangan).

## Pengganjal dicabut (Des 2026)
Dasar: `kerja/RUTE-PRODUK.md` bagian 5 no. 5 (bisa) dan `kerja/PENJAGA-PEMBAGI.md` bagian 4 no. 31 (pengganjal yang sama; di paket penjaga
BELUM karena `INPUT_STASIUN` kelas a ragu, kini ditutup rute: BP-SKEMA §14, `REND_EF`). Pembanding: masukan lama dijalankan dengan paket baru ke `/tmp/p10_lama`.

**Dicabut (1 butir, 14 sel).** Rendemen 1 di tahap yang tidak dilalui (`L3.PRD10.REND_TAHAP`): karet remah di 4 tahap gula/kakao, gula kristal di
5 tahap karet/kakao, biji kakao kering di 5 tahap karet/gula. Kini sel rendemen itu kosong dan `L2.E3.TIDAK_LEWAT[p,s]` = `YA` (14 sel, isian
engine; tidak ada pengisi L3). Rendemen tahap yang dilalui tidak berubah. Skrip: `REND` hanya tahap yang dilalui; `periksa()` mengambil baris
`TIDAK_LEWAT` dari `paket/registry-L2-E3.csv` karena `DAFTAR-INPUT.csv` dibuat sebelum penanda rute (berkas itu belum dibangkitkan ulang).

**Dibiarkan (1 butir).** "Borongan dihindari": daftar tidak menyebut tahap mana yang semestinya borongan dan skenario tidak punya tarif borongan;
memasang borongan berarti angka dan keputusan baru, bukan mencabut pengganjal. `BASIS_UPAH` tetap (JAM di pres karet dan fermentasi, sisanya
BULANAN). Secara teknis kini aman: produk yang tidak lewat tidak punya `OUTPUT_STASIUN` di tahap itu. Keputusan pemilik.

**Dikembalikan: tidak ada.** Galat: 0 sel GALAT di hasil.csv, sebelum dan sesudah (galat.csv hanya 5 peringatan BERIKUT bulan terakhir, sama).
`CEK_NERACA` 0 tiap bulan (sisa 1e-17).

**Pengaruh ke angka.** 10.428 sel sebelum dan sesudah, 270 sel berubah, semuanya non-Rp: blok rute (`TIDAK_LEWAT`, `LEWAT`, `REND_TAHAP`,
`REND_PCT`, `INPUT_STASIUN`, `OUTPUT_STASIUN`, 42 sel masing-masing = 14 pasangan × 3 bulan) dan `CEK_KAP_UNIT` 18 sel. Tidak ada baris laporan yang berubah:

| Bulan | Laba bersih sebelum = sesudah | Jumlah aset sebelum = sesudah |
|---|---|---|
| Jan 2027 | 3.942.255.936,88 | 129.301.863.543,92 |
| Feb 2027 | 1.244.792.531,60 | 131.901.027.824,88 |
| Mar 2027 | 2.378.059.354,24 | 129.571.099.441,21 |

Wajar: arus semu dulu hanya membawa kg (tanpa jam mesin, jam orang, energi, borongan, dan produk ikutan di tahap asing), jadi tidak ada uang yang
pindah. Yang berubah hanya cek kapasitas: `CEK_KAP_UNIT` (kg) dulu negatif di 6 dari 7 tahap, kini 0 di 5 tahap (giling/cuci karet −8,27 juta → 0
Jan; pengeringan karet, pres karet, fermentasi, pengeringan kakao juga 0 ketiga bulan). Giling tebu 0 sebelum dan sesudah.

**Celah yang belum tertutup (bukan pengganjal, tidak diubah).** `CEK_KAP_UNIT[pemurnian dan kristalisasi gula]` tetap negatif: −4,40 / −3,07 / −5,23
juta kg (dulu −4,66 / −3,33 / −5,51 juta; selisihnya arus semu karet dan kakao). Penyebabnya data: `KAP_JAM_TAHAP` pemurnian 1.900 kg/jam
(kapasitas 1,03 juta kg/bulan) melawan nira masuk 5,43 juta kg Januari (tebu 8,48 juta kg × rendemen giling 0,64); angka itu tampak berskala
keluaran gula, bukan kg masuk. Memperbaikinya mengubah skenario (keputusan penyusun data rekaan), jadi dibiarkan.

**Bukti.** `bash model/uji_prd10.sh`: 0 galat rumus (4.965 rumus; dulu 4.948 karena baris rute di paket baru), Excel lawan mesin 4.551 dari 4.551;
cek neraca dan jumlah cek 0 (sheet Cek); penanda tampil di Asumsi Pabrik ("Tidak melalui tahap (YA)", 14 sel). `python3 model/uji_ubah_prd10.py`:
6 kasus cocok penuh dari 6; jumlah cek tiap kasus sama persis dengan uji yang sama atas masukan lama (kasus 1–6: 1.283.090.755 / 0 / 750.929.425 /
235.779.630 / 286.827.420 / 585.422.409; cek neraca 0 di semua kasus). `model/susunan_prd10.py` dan `uji_ubah_prd10.py` tidak diubah.

**Belum selesai.** `DAFTAR-INPUT.csv` paket ini belum memuat `L2.E3.TIDAK_LEWAT` (perlu dibangkitkan ulang dari paket; `alat/siapkan_backtest.py`
juga menimpa KEBIJAKAN.md, jadi tidak dijalankan). Borongan dan kapasitas pemurnian: keputusan pemilik.

## Belum selesai
- Kunci hitung tangan dan KEBIJAKAN.md bagian B–E untuk PRD-10.
- Lembar Ringkasan, Sensitivitas, Register Node; skenario 12 bulan; regenerasi keprasan sesudah tebang tidak dimodelkan.
- Keputusan pemilik atas celah 1–3.
