# CATATAN PAKET OPS-39 (dua engine: E6 + E1)

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya: workbook `model/o39x.xlsx` sama dengan mesin sel demi sel (2733 dari 2733),
hitung ulang LibreOffice 0 galat (2927 rumus), cek neraca dan semua baris HITUNGAN 0 tiap bulan (jumlah cek 0), dan 7 kasus ubah asumsi
cocok penuh (`model/uji_ops39.sh`, `model/uji_ubah_ops39.py`). Data REKAAN: `skenario_ops39/tulis_masukan.py` → `masukan/`.
KEBIJAKAN.md masih kerangka dari `siapkan_backtest.py`. Status: usulan.

## Cerita bisnis rekaan
Freight forwarder dengan gudang konsolidasi (CFS), Januari–Maret 2027 (BP), tanpa nama perusahaan, orang, merek, atau kota:
- **Operasi freight (E6):** lima moda (laut FCL, laut LCL konsolidasi, udara, darat dan domestik, pickup dan trucking lokal), dua kanal
  (pelanggan kontrak, spot). Chargeable weight = maks(berat aktual, m3 × faktor volumetrik); sell dan buy rate per kg chargeable; pendapatan
  bruto, beban carrier di beban pokok. Semua moda 100% carrier, kecuali pickup (35% kontrak, 50% spot ke vendor) yang memakai 8 pickup sendiri.
- **Gudang konsolidasi dan jasa (E1, mode jasa):** satu "produk" kargo konsolidasi (m3) milik pelanggan: harga beli, harga jual, saldo
  persediaan kosong; yang hidup kapasitas tiga aktivitas, jam handling, pool gudang, dan tiga jasa (kepabeanan dan dokumen, agen tujuan, handling).
- Februari sepi, Maret ramai. Pendapatan 6,87 / 5,22 / 7,62 M; laba kotor 1,07 / 0,59 / 1,07 M; laba bersih 428 / 44 / 392 jt; kas 6,05 / 5,76 / 4,44 M.
- Kapasitas menganggur hanya Februari: freight utilisasi 0,69 (normal 0,80), beban menganggur 30,5 jt; gudang utilisasi 0,74 (normal 0,80), 17,0 jt.
- Talangan bea dan pajak 950 / 760 / 1.050 jt per bulan → piutang talangan 552 / 489 / 610 jt (bukan pendapatan, bukan beban).

## Aliran antar-engine (semua hidup, bukan nol)
1. **Volume LCL → gudang:** `M3_KONSOL[c]` = shipment LCL E6 × m3 per shipment → `L2.E1.VOL_PESAN` (848 / 598 / 940 m3).
2. **Shipment freight → volume jasa E1:** `VOL_KEPABEANAN` 233 / 172 / 259 dan `VOL_AGEN` 175 / 132 / 193 dari `L2.E6.VOL_BP`; `VOL_HANDLING` dari m3 keluar gudang.
3. **Biaya bersama lapis umum** dibagi 45% freight, 55% gudang: diserap 237 / 253 / 255 jt dan 289 / 309 / 311 jt; `L1.9.CEK_SDM_BERSAMA` = 0.
4. **Kanal bersama:** piutang, CKPN, komisi, PPN per kanal membaca `L2.IF.*` kedua engine. Penjualan internal tidak ada (`PDPT_INTERNAL` = 0).
REKON gabungan pendapatan dan beban pokok 0 tiap bulan. Uji ubah kasus 1 dan 2 mengubah aliran 1–3 (termasuk porsi bersama tidak habis).

## Input lapis khusus
- Hidup: semua 32 ASUMSI L3.OPS39 (`PORSI_BELUM_TAGIH` hanya ke memo `AKRUAL_CARRIER`).
- Tidak hidup: 5 AKTUAL (`TALANGAN_GL`, `BIAYA_PER_SHIPMENT`, `BIAYA_AKTUAL_CARRIER`, `AKRUAL_CARRIER_GL`, `M3_GUDANG_TERIMA`), semua bulan BP.
- `CEK_KARGO_BUKAN_MILIK` = 0 secara statis (harga E1 kosong), jadi tidak tampil di workbook (pembangkit menyembunyikan baris nol statis).
- Tarif pool mengikuti kegiatan diisi: E6 bengkel 15 rb dan utilitas 4–4,5 rb per unit-hari siap; E1 listrik 12 rb, air 1,5 rb, alat 9 rb per jam forklift.

## Galat memo (tidak ada galat di baris laporan)
45 galat: `L2.E6.UTILISASI`, `PDPT_HARI`, `HPP_HARI` untuk 4 moda tanpa unit (bagi nol; Excel menulis 0), `L2.E1.MARGIN_PCT` (harga nol),
`L3.OPS39.CEK_KONSOL_KELUAR_MASUK` (galat struktural `p` tak terikat, sudah tercatat di TINJAUAN). Peringatan: `STOK_TARGET` E1 dan E6 (BERIKUT).

## Celah registry dan mesin BARU (bukti: `/tmp/o39exp`, masukan dikurangi satu kelompok isian)
1. **E6 tidak jalan tanpa armada dan awak sendiri,** padahal catatan `L3.OPS39.ARMADA` "aset sendiri kosong" dan `JAM_HANDLING` "engine armada
   tidak mengisi awak". Tanpa `AWAK_UNIT`: `UPAH_ARMADA`, `UPAH_VAR_ARMADA`, `ALOKASI`, `OVH_VAR_ARMADA` bagi nol, 123 galat, CEK_NERACA GALAT.
   Skenario memakai 8 pickup sendiri dengan 1 sopir.
2. **`L2.E6.HARI_JALAN` = VOL_SENDIRI_V / LAYANAN_HARI tanpa penjaga.** Moda 100% carrier tanpa `LAYANAN_HARI` → galat ke UTIL_ARMADA,
   FAKTOR_SERAP, IDLE, CEK_NERACA GALAT. Skenario mengisi `LAYANAN_HARI` = 1 di moda carrier (tanpa akibat angka). **Tertutup Des 2026** (penjaga, BP-SKEMA §13); isian dicabut.
3. **`L2.E1.DROP` = UNIT_KANAL / UKURAN_DROP tanpa penjaga** walau `PORSI_SENDIRI` = 0 (gudang jasa tidak mengirim). Tanpa isian: CEK_NERACA
   GALAT. Skenario mengisi `UKURAN_DROP`, `DROP_TRIP`, `KAP_MUAT` = 1 (biaya kirim 0). **Tertutup Des 2026**; isian dicabut.
4. **Overhead E6 hanya bisa jatuh ke moda berarmada sendiri** (basis HARI_ORANG, UNIT_HARI_SIAP, VOL_SENDIRI_V). Seluruh pool E6 dan 45% SDM
   bersama masuk ke pickup: `MARGIN_LAYANAN` pickup −129 rb / −345 rb / −106 rb per shipment, moda carrier tanpa overhead.
5. **`CEK_GP_FINAL` tidak bisa nol bila `BIAYA_TAMBAHAN` diisi:** final GP memuat surcharge, diskon, demurrage, overhead; GP penawaran hanya
   selisih rate. Bukti LCL Januari 39.000.000 = 140 × 150.000 + 90 × 200.000. (Tidak dinilai di bulan BP.)
6. **Pendapatan jasa E1 lewat `PDPT_SAMPINGAN` tanpa piutang dan tanpa kanal:** jasa 669 / 492 / 741 jt per bulan dianggap tunai (tidak masuk
   DSO, CKPN, komisi). PPN keluaran penuh atas PDPT_SAMPINGAN sudah tercatat (PRD-06).

Celah yang sudah dikenal, mengenai paket ini: baris FSLI mencampur dua engine (pola PRD-04 celah 2): `PENDAPATAN_FORWARDING` dan
`BIAYA_PIHAK_KETIGA` (huruf v dibaca di E6) kehilangan suku E1: Januari 6.197.236.672 = pendapatan 6.866.348.672 − jasa 669.112.000;
`BIAYA_PIHAK_KETIGA` = `BEBAN_CARRIER`. `BEBAN_TRUCKING_HANDLING` (v di E1, pickup lewat anggota tetap) benar. Baris FSLI tidak ditampilkan.
Pembagi tanpa penjaga di pos memo; cek pembanding aktual tidak dijaga status bulan; Excel menulis 0 saat mesin galat. `kerja/LINGKUP-L3-SISA.md`
tidak mengenai OPS-39 (lingkup huruf semua baris L3 sesuai).

## Pengganjal dicabut (Des 2026)
Sumber: `kerja/PENJAGA-PEMBAGI.md` bagian 4 (butir 23, 24, 32). `kerja/RUTE-PRODUK.md` bagian 5 tidak memuat OPS-39 (tidak ada E2/E3), jadi tidak ada penanda `TIDAK_LEWAT`.
Paket, registry, mesin, susunan, dan uji ubah tidak diubah; hanya `skenario_ops39/tulis_masukan.py` lalu `masukan/` dan `keluaran/` dibangkitkan ulang.

Dicabut (2 butir, 10 baris isian; isian 390 → 380):
- Butir 23: `L2.E6.LAYANAN_HARI` = 1 untuk laut FCL, laut LCL, udara, darat (4 baris). Pickup tetap 1,3 (isian nyata). `HARI_JALAN` kini dijaga.
- Butir 24: `L2.E1.UKURAN_DROP`, `DROP_TRIP`, `KAP_MUAT` = 1 per kanal (6 baris). `L2.E1.DROP` dan `TRIP` kini dijaga; gudang jasa tidak mengirim.

Dibiarkan (1 butir):
- Butir 32: armada dan awak sendiri (8 pickup, 1 sopir, `AWAK_UNIT` pickup). Daftar: BELUM (kelas b, `L2.E6.UPAH_ARMADA` tanpa pos penampung sisa). Selain itu pickup sendiri bagian cerita bisnis, bukan isian kosong. Celah 1 tetap terbuka.

Dikembalikan: tidak ada.

Bukti (pembanding: masukan lama `/tmp/o39lama/masukan` dihitung dengan paket yang sama ke `/tmp/o39lama/out`):
- Mesin: `CEK_NERACA` 0 / −1e-17 / 0 (sama dengan sebelum). Galat 6 + 2 peringatan, sama persis dengan masukan lama: hanya `L3.OPS39.CEK_KONSOL_KELUAR_MASUK` (`p` tak terikat, struktural) dan `STOK_TARGET` BERIKUT. Tidak ada galat di baris laporan.
- Laba bersih dan jumlah aset IDENTIK sampai digit terakhir:

| Bulan | Laba bersih sebelum = sesudah | Jumlah aset sebelum = sesudah |
|---|---|---|
| Jan 2027 | 428.356.017 | 21.021.737.895 |
| Feb 2027 | 43.863.540 | 21.193.656.948 |
| Mar 2027 | 391.998.733 | 21.503.020.880 |

- Sel hasil yang berubah: 42 (14 per bulan), semua memo/isian: 10 isian jadi kosong; `L2.E1.DROP` 532 / 380 / 589 (kontrak) dan 259,2 / 178,56 / 288 (spot) → 0; `L2.E1.MUATAN_TRIP` 1 → 0. Angka DROP lama adalah arus semu dari pengganjal (drop tanpa kiriman). Tidak ada perubahan berarti di laporan.
- Workbook (`bash model/uji_ops39.sh`): 0 galat rumus (2927 rumus), cocok 2733 dari 2733, cek neraca dan jumlah cek 0 tiap bulan. Sebelum: 2793 sel, 2965 rumus (masukan lama, susunan sama). Selisih 60 sel = 20 baris × 3 bulan yang kini nol statis dan disembunyikan pembangkit: isian yang dicabut (10), `HARI_JALAN` dan `HARI_MENGANGGUR` empat moda carrier (8), `L2.E1.DROP` dua kanal (2).
- `python3 model/uji_ubah_ops39.py`: 7 dari 7 cocok penuh (2733/2733 tiap kasus), jumlah cek 0 kecuali kasus 2 (165.387.638, porsi bersama sengaja tidak habis, seperti rancangan kasus).
- Celah 4 (overhead E6 hanya ke moda berarmada sendiri) tidak berubah oleh pencabutan.

## Berkas
`skenario_ops39/tulis_masukan.py`, `masukan/`, `keluaran/`, `model/susunan_ops39.py`, `model/uji_ops39.sh`, `model/uji_ubah_ops39.py`.
Berkas bersama tidak diubah. Regresi: `uji_prd04.sh` 3912/3912, `uji_ops31.sh` (E1) 2307/2307 dan kunci 111/111, `uji_ops41.sh` (E6) 2853/2853 dan kunci 111/111.

## Belum selesai
- Kunci hitung tangan dan KEBIJAKAN.md bagian khusus OPS-39.
- Lembar Ringkasan, Sensitivitas, Register Node; skenario 12 bulan.
- Keputusan pemilik atas celah 1–6 (registry atau mesin).
