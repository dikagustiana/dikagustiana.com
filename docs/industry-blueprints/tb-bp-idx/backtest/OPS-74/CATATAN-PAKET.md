# CATATAN PAKET OPS-74 (dua engine: E10 + E8), data REKAAN tiga bulan

**Paket ini TIDAK punya kunci hitung tangan. Engine E10 belum pernah diuji dengan kunci hitung tangan** (`model/susunan_e10.py` dari OPS-69, dipakai apa adanya).
Buktinya hanya: workbook `model/o74x.xlsx` sama dengan mesin sel demi sel (3183 dari 3183), hitung ulang LibreOffice 0 galat (3668 rumus), cek neraca 0 dan
jumlah cek 0 tiap bulan, 6 kasus ubah asumsi cocok penuh (`model/uji_ops74.sh`, `model/uji_ubah_ops74.py`). Data: `skenario_ops74/tulis_masukan.py` → `masukan/`.
Status: usulan. KEBIJAKAN.md masih kerangka dari `siapkan_backtest.py`.

## Cerita bisnis rekaan
Perusahaan perangkat lunak, satu entitas, Januari–Maret 2027 (BP). Tanpa nama perusahaan, orang, merek, atau kota.
- **Langganan (E10):** paket perusahaan (420 pelanggan, 16 jt/bulan naik 16,5 jt di Maret, prabayar 40%, gerbang bundel 30% dijual, aktivasi 15 jt, kredit SLA
  Februari 218,9 jt karena gangguan 130 menit); paket usaha kecil (6.500 pelanggan, 450 rb, transaksi berjenjang 25/15 per transaksi, subsidi program
  digitalisasi 10 per transaksi, perangkat akses bundel); lisensi perpetual (4/2/5 lisensi × 450 jt) dan pemeliharaan 20% per tahun atas basis terpasang 160.
  Dua kluster, tenaga teknologi per fase (pengembangan dikapitalisasi, rilis 60% di Maret = 2.469 jt), pool platform bertarif per jam server dan per pelanggan.
- **Implementasi (E8):** paket implementasi modul (45/35/50, Maret 5 ditolak, 60 jt, diskon 5%, potongan SLA 1%) dan dukungan berbayar per jam (450 rb);
  tiga peran, lingkungan uji, lisensi alat bantu dalam USD, perjalanan dinas 60% ditagih ulang, subkontraktor, akselerator dikapitalisasi 10% Feb–Mar.
- Pendapatan 15,27 / 13,69 / 16,58 M; laba bersih 2,43 / 1,05 / 2,97 M; kas 18,4 / 19,8 / 10,3 M (Maret dividen 6 M, PPh 29, kluster baru).
- **Kapasitas menganggur:** implementasi Februari (utilisasi penentu 0,731 < normal 0,85; 86,4 jt), langganan Maret (kluster baru siap, utilisasi 0,665 < 0,75; 197,3 jt).

## Aliran antar-engine (semua hidup)
1. **Penjualan internal:** 20% paket di kanal implementasi adalah orientasi pelanggan perusahaan untuk engine langganan (`PORSI_INTERNAL_E8`); E10 mencatat
   `VOL_DISTRIBUSI × BIAYA_PASOKAN_UNIT` = 9/7/10 paket × 56,43 jt = 507,9 / 395,0 / 564,3 jt = `L2.IF.PDPT_INTERNAL`; dieliminasi sekali (ELIM susunan_multi).
2. **Biaya bersama lapis umum** dibagi 55% langganan, 45% implementasi: diserap 2.260 / 2.389 / 2.425 jt dan 1.849 / 1.955 / 1.984 jt; `CEK_SDM_BERSAMA`, `CEK_PORSI_BERSAMA` = 0.
3. **Kanal bersama:** enam kanal di lapis umum dan kedua engine; piutang, CKPN, PPN per kanal membaca L2.IF; `CEK_KEPEMILIKAN_KANAL` = 0 di mesin.
Uji ubah kasus 1–2 mengubah aliran ini (porsi internal E8 30% dengan pasokan yang tidak sama, E10 menjual 5% internal, porsi bersama 60/35 tidak utuh).

## Input lapis khusus
- Hidup: 114 dari 116 ASUMSI L3 (semuanya lewat `masuk_ke`); engine diisi langsung hanya tarif pool (E10 pusat data, pemeliharaan platform; E8 alat, kendaraan, utilitas).
- Tidak diisi: `PORSI_INTERNAL_E10` (langganan tidak menjual ke engine lain; tampil sebagai isian, diuji di kasus 1), `HARGA_LOKAL_E8` (harga USD dipakai).
- 7 AKTUAL L3 tidak diisi (bulan BP); 6 CEK pembandingnya tidak ditampilkan. `kerja/LINGKUP-L3-SISA.md` tidak memuat OPS-74; baris L3 dua engine
  (`PDPT_NETO_TOTAL`, `KREDIT_SLA_TOTAL`, `ASET/LIAB_KONTRAK_TOTAL`, `TAGIHAN_TOTAL`, `HPP_TOTAL`) sama dengan jumlah tangan (`kerja_ops74/cek_campur.py`).

## Galat memo
`L2.E10.NRR[paket lisensi perpetual]` 0/0 tiga bulan (paket tanpa harga berulang; tidak masuk laporan). Selain itu hanya 2 peringatan BERIKUT.

## Celah BARU (dengan bukti)
1. **Registry E10: pemeliharaan atas lisensi baru jatuh di kanal lisensi.** `PDPT_PEMELIHARAAN[o,c]` memakai `LIS_TERPASANG[o,c]` kanal yang sama; tidak ada jalur
   pindah basis terpasang ke kanal pemeliharaan. Bukti: `PDPT_PEMELIHARAAN[perpetual, lisensi perpetual]` 0 / 30 / 45 jt (4 × 450 jt × 20% / 12 di Februari).
2. **Registry E8: `UTANG_GAJI` = (`GAJI_BULANAN[LANGSUNG]` + upah variabel) × hari / hari kalender, di samping `L1.9.UTANG_GAJI[LANGSUNG]`** atas gaji yang sama,
   dan tanpa `PORSI_BERSAMA` (ikut gaji tenaga teknologi E10). Bukti Januari: gaji LANGSUNG 2.420 jt; `L2.E8.UTANG_GAJI` 241,8 jt dan `L1.9.UTANG_GAJI[LANGSUNG]` 322,4 jt.
   Diperiksa pemilik: apakah utang gaji jasa memang pos terpisah.
3. **Registry: tidak ada cek yang menautkan biaya pasokan engine pembeli dengan penjualan internal engine penjual.** Perluasan PRD-04 no. 3: di sini sisi pembeli
   ada (`L2.E10.BIAYA_PASOKAN`), tetapi kesamaannya hanya dari data. Bukti: kasus ubah 1 (internal E8 30% ≈ 761,8 jt Januari, pasokan 660 jt) jumlah cek tetap 0.
4. **Registry L3: `PDPT_NETO_TOTAL`, `HPP_TOTAL`, `LABA_KOTOR_PEL` sebelum eliminasi internal** (memo). Bukti Januari: `HPP_TOTAL` 9.520,5 jt lawan `L1.15.HPP` 9.012,7 jt (selisih 507,9 jt).
Sudah dikenal, hanya dirujuk: orang langsung tidak dibagi per engine (OPS-49 no. 3; peringatan "orang langsung tidak habis terbagi ke peran" 60,5 orang = tenaga
teknologi E10); `VOL_DISTRIBUSI` dua arti (OPS-69 no. 3; `SUSUT_JARINGAN` ≈ −9,07 jt satuan); pembagi tanpa penjaga di pos memo; cek pembanding aktual tidak
dijaga status bulan. Pembangkit (catatan, bukan registry): baris CEK yang statis nol dibuang, jadi `CEK_KEPEMILIKAN_KANAL` tidak tampil di workbook (juga OPS-69).

## Berkas
Skenario `skenario_ops74/tulis_masukan.py`; susunan `model/susunan_ops74.py`; uji `model/uji_ops74.sh`, `model/uji_ubah_ops74.py`; alat bantu `kerja_ops74/`.
Berkas bersama: tidak diubah. Regresi: `uji_prd04.sh` 3912/3912, `uji_ops54.sh` (E8) 2391/2391 + kunci 111/111, `uji_ops69.sh` (E10) 2535/2535.

## Belum selesai
- Kunci hitung tangan untuk OPS-74 dan E10; KEBIJAKAN.md bagian B–E.
- Blok pembanding aktual E10 dan varians GL belum disusun; perbaikan celah 1–4 (keputusan pemilik).
- Lembar Ringkasan, Sensitivitas, Register Node; skenario 12 bulan.
