# CATATAN PAKET PRD-25 (data REKAAN, 3 bulan BP Jan–Mar 2027)

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya hanya dua: workbook Excel sama dengan mesin hitung sel demi sel, dan uji ubah asumsi (Excel dan mesin diubah sama, lalu dibandingkan lagi). Ini bukan back test. Status: usulan.

## Cerita bisnis rekaan
Pabrik produk perawatan diri dan rumah tangga tanpa nama. Satuan produk pcs. Empat produk dan rutenya:
- produk cair (sampo dan sabun cair, botol 0,4 kg): mixing bulk → filling dan capping → labeling dan packing → uji dan rilis;
- deterjen bubuk (pouch 0,5 kg): rute sama;
- maklon private label (refill 0,8 kg): rute sama, dijual hanya ke kanal pemilik merek maklon;
- sabun batangan: plodding dan stamping → labeling dan packing → uji dan rilis (noodle sabun, tanpa bulk).

Enam bahan: bahan baku bulk, noodle sabun, pewangi dan aktif, kemasan primer, label, karton. Energi: listrik dan uap. Kanal: ritel modern, distributor dan grosir, pemilik merek maklon, daring.
- Pendapatan 3,20 / 3,84 / 4,09 miliar (Februari–Maret naik menjelang hari raya). Laba kotor 30 / 30 / 28%. Laba bersih 326 / 444 / 460 juta. Margin per pcs positif untuk semua produk tiap bulan (sabun batangan paling tipis, ±0,7–0,9 ribu).
- Filling stasiun penentu. **Januari utilisasi 80,9% < normal 85%: beban kapasitas menganggur ±17,0 juta.** Februari 105,4%: satu shift cadangan filling terbuka (63,9 juta). Maret 99,7%.
- Kas 1,44 / 0,87 / 0,73 miliar (kas minimum 600 juta); rekening koran tidak terpakai. Maret: THR, dividen 400 juta, mesin filling tambahan, penjualan kendaraan.
- Tarif pool mengikuti jam mesin diisi untuk listrik, air, dan pemeliharaan mesin.
- Neraca pembuka seimbang; saldo laba pembuka penyeimbang. `tb_awal.csv` dibangkitkan dari angka yang sama dengan `saldo_awal.csv` (jumlah nol, diperiksa skrip).

Pembangkit: `skenario_prd25/tulis_masukan.py`. Lapis umum mengikuti struktur PRD-03/PRD-24 dengan besaran baru.

## Input lapis khusus
- **Dihidupkan: semua 41 baris ASUMSI L3**, termasuk yang tidak mengisi engine (setup jam dan kali, henti lain, berat batangan standar). Atribut anggota: `BASIS_UPAH_L3` (s).
- **Tidak dihidupkan:** 17 baris AKTUAL (surat jalan, diterima, pemakaian, berat batangan aktual, kg bulk dibuat/terisi/dibuang/sisa tangki, kemasan keluar/terpakai/reject, mutasi GL barang jadi, fisik input/baik/reject, penjualan GL, kelompok GL). Semua bulan BP.
- Sengaja kosong secara bisnis: noodle untuk produk non-batangan, label deterjen bubuk (pouch tercetak), afal produk cair dan maklon (reject dibuang), regrind deterjen dan maklon.
- **Engine diisi langsung** karena tidak ada pengisi lapis 3: `VOL_JUAL`, `KLAIM_PCT` (cair di ritel modern), `BASIS_PAKAI`, `LUAS_PRODUK`, `SHIFT_CADANGAN`, `BIAYA_SHIFT_DASAR`, `HC_HARIAN`, `PORSI_BERSAMA`, pool dasar dan tarif. Blok engine opsional (cukai, garansi, royalti, NRV, usang, pengembangan, PPnBM, impor USD) tidak dihidupkan; registry L3 tidak menautkannya.

## Hasil mesin dan cek (`keluaran/`)
- Cek neraca 0 tiap bulan (sisa Decimal ≤ 1e-17). **Tidak ada galat, termasuk galat memo.** Hanya 3 peringatan BERIKUT di bulan terakhir.
- Cek engine yang dinilai bernilai nol: CEK_KAP, CEK_JAM_ORANG, CEK_MUTASI_BAHAN, CEK_UPAH_UTUH, L1.9.CEK_HC, dan cek pita/cukai (netral).
- Pengecualian: `L2.E2.CEK_KAP_UNIT` negatif di filling dan plodding. Ini celah yang sudah dikenal: rute dan shift tambahan tidak dikenali (E2). *Des 2026: kini 0, lihat "Pengganjal dicabut".*
- Cek L3 bernilai nol: CEK_SUSUT_TERIMA, CEK_BULK, CEK_KEMASAN, CEK_KESEIMBANGAN. Tidak nol: CEK_PAKAI, CEK_BERAT_BATANG, CEK_BIAYA_JADI, CEK_BAIK_MODEL, CEK_PENDAPATAN, CEK_OVERHEAD. Semuanya merujuk baris AKTUAL yang kosong; mesin menandainya "TIDAK dinilai".

## Celah registry yang ditemui (registry tidak diubah)
Yang sudah dikenal cukup dirujuk: rute dan shift tambahan pada `CEK_KAP_UNIT` (E2), cek pembanding aktual tidak dijaga status bulan, pembagi tanpa penjaga.
1. **BARU: `BULK_PER_PCS` membagi `RENDEMEN_BULK[p]` tanpa penjaga, dan hasilnya masuk ke laporan** lewat `RESEP[p, m=bahan baku bulk]`. Sabun batangan tidak memakai bulk.
   - Rendemen kosong berarti GALAT di resep, lalu merambat ke HPP dan neraca.
   - *Des 2026: tertutup oleh penjaga; isian dicabut, lihat "Pengganjal dicabut".*
   - **Dulu diakali dengan isian:** sabun batangan diisi takaran 0 dan rendemen 1, sehingga bulk = 0 tepat. Nilai ini terlihat di Asumsi.
   - Usul: `JIKA(L3.PRD25.RENDEMEN_BULK[p], …, NOL)`.
   - Pola ini sama dengan `SIKLUS_PER_BOX` di PRD-24.
2. **BARU: `HARGA_PO` hanya berdimensi m, sedangkan `KEMASAN_PCS` berdimensi p.** Botol, pouch, dan refill dipaksa memakai satu harga kemasan primer.
   - Skenario mengisi kemasan dalam "unit setara" dengan harga 1.000 per unit setara.
   - Selain itu, satuan `HARGA_PO` tertulis Rp/kg untuk semua bahan, termasuk kemasan, label, dan karton yang dihitung per unit.
3. **BARU: `BERAT_BATANG_STD` tidak terhubung ke `NOODLE_PCS`.** Berat standar hanya dipakai di `CEK_BERAT_BATANG`. Akibatnya, mengubah berat batangan tidak mengubah resep noodle.
4. Turunan celah rute yang sudah dikenal:
   - memo `OUTPUT_JAM_LINI` ±1.430–1.500 pcs per jam, padahal kapasitas filling 600; pembilangnya ikut memuat sabun batangan yang tidak lewat filling;
   - `OUTPUT_JAM_LINI` juga membagi `JAM_MESIN[filling]` tanpa penjaga;
   - biaya tetap benar karena jam, energi, dan reject diisi hanya pada stasiun rute.

**Jumlah celah registry BARU: 3** (butir 1–3).

## Workbook
- `model/susunan_prd25.py` memakai `susunan_e2.py` apa adanya. **Tidak ada berkas bersama yang diubah.**
- `model/uji_prd25.sh` menghasilkan `p25x.xlsx`/`p25x.json`; mesin ke `/tmp/p25`.
  - LibreOffice: 0 galat dari 3173 rumus.
  - Excel lawan mesin: 3087 dari 3087 sel cocok.
  - Lembar Cek: neraca 0 tiap bulan dan semua baris cek 0; jumlah cek 0.
- `model/uji_ubah_prd25.py`: 6 kasus, semuanya menyentuh input lapis khusus. Isinya:
  - harga dan kanal (juga VOL_JUAL engine);
  - takaran dan bulk;
  - kemasan dan noodle;
  - lini filling;
  - harga bahan dan stok;
  - upah, energi, dan overhead (juga shift cadangan engine dan skenario upah).

  **6 dari 6 cocok penuh** (3087/3087).
- Regresi `bash uji.sh` di akhir: 7800/7800, 1968/1968, kunci 87/87.
  - Satu putaran sebelumnya sempat 2693/7800 karena agen lain menjalankan `uji.sh` bersamaan dan memakai berkas sementara yang sama (`m12x`, `k12`).
  - Diulang tanpa perubahan apa pun, hasilnya cocok penuh.
- Tidak ditampilkan:
  - semua baris AKTUAL;
  - cek pembanding aktual L3;
  - OVH_GL;
  - basis upah dan basis pakai (dilebur ke rumus).

## Belum selesai
- Tanpa kunci hitung tangan. Kalau perlu back test sungguhan, penyusun terpisah menghitung KUNCI.md dari KEBIJAKAN.md.
- KEBIJAKAN.md bagian B–E masih kerangka (di luar tugas ini).
- Tanpa lembar Ringkasan, Sensitivitas, Register Node; tanpa skenario 12 bulan.
- Tanpa bulan AKTUAL, sehingga cek pembanding aktual L3 belum teruji.
- Celah 1–3 belum diperbaiki di registry.

## Pengganjal dicabut (Des 2026)
Dasar: penjaga pembagi (`kerja/PENJAGA-PEMBAGI.md` bagian 4 no. 12, BP-SKEMA §13) dan rute produk (`kerja/RUTE-PRODUK.md` bagian 5 no. 17, BP-SKEMA §14). Registry, paket, mesin, dan berkas bersama `model/` tidak diubah.

**Dicabut (2 butir):**
1. Takaran 0 dan rendemen 1 sabun batangan (`L3.PRD25.TAKARAN_ISI`, `RENDEMEN_BULK`): kini kosong. `BULK_PER_PCS` dijaga, hasil tetap 0; resep bulk sabun batangan tetap 0. Celah registry no. 1 di atas tertutup oleh penjaga.
2. Rute: `L2.E2.TIDAK_LEWAT = YA` (diisi di engine, tanpa pengisi lapis 3) untuk sabun batangan di mixing dan filling, serta produk cair, deterjen bubuk, dan maklon di plodding (5 sel = "sel 5" di daftar rute). Jam, energi, dan reject di stasiun itu tetap kosong seperti sebelumnya. Tidak ada penempatan yang dulu dipaksa: borongan memang di labeling dan packing yang dilewati semua produk.

**Dibiarkan:** tidak ada butir PRD-25 lain di kedua daftar. Celah no. 2 (`HARGA_PO` hanya dimensi m, kemasan dalam unit setara) dan no. 3 (`BERAT_BATANG_STD` tidak terhubung ke `NOODLE_PCS`) bukan pembagi nol atau rute; isian unit setara tetap.

**Dikembalikan:** tidak ada.

**Pengaruh ke angka** (mesin atas masukan lama di `/tmp/p25cb/lama` lawan `keluaran/`):
| | Jan | Feb | Mar |
|---|---|---|---|
| Laba bersih sebelum = sesudah | 325.844.427 | 443.614.270 | 460.026.860 |
| Jumlah aset sebelum = sesudah | 11.689.700.704 | 13.274.775.004 | 12.359.401.351 |

- Laporan, HPP, persediaan, kas: tidak ada sel yang berubah. Neraca 0 tiap bulan; galat 0 (hanya 3 peringatan BERIKUT, sama).
- Sel yang berubah hanya: `INPUT_STASIUN`/`OUTPUT_STASIUN` di 5 sel rute (kini 0), `LEWAT`/`TIDAK_LEWAT`, isian yang dicabut, dan dua hasil cek/memo:
  - `L2.E2.CEK_KAP_UNIT` filling dan plodding: dulu negatif (−17,9 ribu s.d. −232,1 ribu pcs), kini **0 tiap bulan**. Pengecualian di "Hasil mesin dan cek" di atas tertutup.
  - memo `L3.PRD25.OUTPUT_JAM_LINI`: 1.504 / 1.491 / 1.427 → **572 / 572 / 570 pcs per jam** (di bawah kapasitas filling 600). Turunan celah no. 4 tertutup. Pembaginya kini dijaga.
- `INPUT_UNIT` tidak berubah: sabun batangan tidak punya reject di mixing/filling, dan produk lain tidak punya reject di plodding.

**Bukti workbook:** `bash model/uji_prd25.sh`: LibreOffice 0 galat dari 3173 rumus; Excel lawan mesin 3099 dari 3099 (dulu 3087; tambahan 12 sel dari baris penanda rute yang kini tampil di Asumsi). Penanda dirujuk 15 rumus. Lembar Cek: neraca 0 tiap bulan, semua cek 0, jumlah cek 0. `model/susunan_prd25.py`: hanya dua kalimat CATATAN (rendemen sabun batangan, rute). `python3 model/uji_ubah_prd25.py`: 6 dari 6 kasus cocok penuh (3099/3099 tiap kasus), seperti sebelumnya. Salinan berkas sebelum pencabutan: `/tmp/p25cb/`.

Belum selesai dari bagian ini: tidak ada. Celah no. 2 dan 3 tetap terbuka (registry).
