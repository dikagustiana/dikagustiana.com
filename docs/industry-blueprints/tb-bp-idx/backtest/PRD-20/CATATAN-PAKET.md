# CATATAN PAKET PRD-20 (dua engine: E3 + E2)

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya: workbook `model/p20x.xlsx` sama dengan mesin sel demi sel (3336 dari 3336),
hitung ulang LibreOffice 0 galat (3551 rumus), cek neraca dan jumlah cek 0 tiap bulan, dan 6 kasus ubah asumsi cocok penuh (`model/uji_prd20.sh`,
`model/uji_ubah_prd20.py`). Data REKAAN: `skenario_prd20/tulis_masukan.py` → `masukan/`. KEBIJAKAN.md masih kerangka dari `siapkan_backtest.py`.

## Cerita bisnis rekaan
Industri kayu olahan dan mebel dalam satu entitas, Januari–Maret 2027 (BP):
- **Unit kayu olahan (E3, konversi rendemen, satuan m³ papan):** kayu bulat digergaji (rendemen 50%, sebetan dan serbuk 44% jadi produk ikutan
  pada NRV, susut ukur 6%), lalu dikeringkan di kiln (susut pecah/melengkung 4%, panas boiler 1,2 GJ/m³). Papan kering dijual ke pihak luar
  dan ditransfer ke unit mebel.
- **Unit mebel (E2, produksi diskret, satuan buah):** mebel ruang makan, ruang tidur, lemari dan rak. Komponen (CNC), perakitan (borongan),
  ampelas dan finishing (ulang finishing menambah cat dan jam), kemas. Kayu kotor per unit = cutting list × faktor sisa. Reject sebagian dijual KW.
- Kanal mebel: ekspor per kontainer (harga kontrak USD × kurs, tanpa PPN keluaran), pembeli lokal dan toko, proyek dan institusi.
- Februari sepi (hujan, bulan pendek), Maret ramai. Pendapatan 7,11 / 5,68 / 8,29 miliar; laba bersih 606 / 620 / 861 juta;
  kas akhir 1,40 / 1,98 / 1,20 miliar (Maret menyentuh kas minimum, rekening koran 1,29 miliar).
- Kapasitas: unit kayu menganggur di Januari (kiln penentu, utilisasi 0,748 < normal 0,85; faktor serap 0,88; beban menganggur 19,6 juta).
  Unit mebel shift tambahan komponen di Februari dan Maret (42 juta per bulan). Tarif pool mengikuti jam mesin diisi di kedua engine.

## Aliran antar-engine (semua hidup)
1. **Penjualan internal ditautkan registry, bukan isian:** `TRANSFER_VOL` = beli papan unit mebel (244 / 342 / 323 m³), `TRANSFER_HARGA` = biaya
   per m³ papan (6.595.536 / 6.552.835 / 6.732.594), `TRANSFER_HARGA_E2` = harga papan di unit mebel; `PORSI_INTERNAL_E3` = 1.
   `L2.IF.PDPT_INTERNAL` 1,61 / 2,24 / 2,17 miliar = `L2.E2.BELI_RP[papan]`; `CEK_TRANSFER_KUANTITAS` dan `CEK_TRANSFER_NILAI` 0 tiap bulan,
   tetap 0 dengan faktor skenario harga, bahan, dan volume (kasus ubah 2 dan 6). Dieliminasi dari pendapatan, beban pokok, piutang, utang bahan, PPN.
   Harga transfer = biaya, jadi tidak ada laba antar-unit di persediaan.
2. **Biaya bersama lapis umum** dibagi 35% kayu, 65% mebel: diserap 495 / 536 / 541 juta dan 919 / 995 / 1.004 juta; `L1.9.CEK_SDM_BERSAMA` = 0.
3. **Kanal:** registry memisah kanal per engine (tidak ada kanal bersama); lapis umum membaca `L2.IF.*` per kanal gabungan. Parameter lapis umum
   kanal transfer dikosongkan (catatan `KANAL_E3`).
Kasus ubah 1–3 mengubah aliran ini (cutting list dan stok papan; biaya papan dan faktor skenario; porsi internal 80% dan porsi bersama 35/55
yang tidak habis — jumlah cek ikut tidak nol, sesuai harapan).

## Input lapis khusus
Hidup: semua 57 baris ASUMSI lapis khusus (termasuk teks `KELOMPOK_BAHAN_E2` dan `BASIS_UPAH_RAKIT`, yang dibaca saat bangun dan tidak tampil sebagai sel).
Tidak hidup: semua AKTUAL dan CEK pembandingnya (stok fisik, tally, cutting list aktual, overhead buku besar, faktur, kuantitas) karena semua
bulan BP; baris itu dan peta FSLI tidak ditampilkan. Di luar lapis khusus yang ditambahkan isian: `L1.1.KURS` (dirujuk `HARGA_FOB`).
Workbook: `MARGIN_MODEL` merujuk `L2.E2.MARGIN_PCT` yang tidak ditempatkan `susunan_e2.py`; dilebur di `susunan_prd20.py` (LEBUR paket, seperti E3).

## Galat memo
`L3.PRD20.KAYU_VS_BOM` galat bagi nol 9 sel (3 produk × 3 bulan; pembagi aktual kosong di bulan BP) — pembagi tanpa penjaga di pos memo
(dikenal), tidak ditampilkan. Selain itu 7 peringatan BERIKUT bulan terakhir. Cek dinilai YA yang tidak nol hanya `L2.E2.CEK_KAP_UNIT[komponen]`
Februari −243 dan Maret −120 unit, saat shift tambahan terbuka (dikenal).

## Celah registry/mesin
BARU (1):
1. **`CEK_PDPT_E3` (dan `CEK_PDPT_E2` bila ada transfer) memakai harga bersih campuran dan seluruh pendapatan termasuk kanal transfer**, padahal
   catatan `KANAL_E3` menyatakan transfer tidak ditagih (tidak ada faktur). Di bulan AKTUAL, dengan volume faktur = volume pihak luar, cek tidak nol
   secara struktural. Bukti dari angka BP Januari: `HARGA_NETO` 7.042.421 = (1.799.272.800 + 1.610.076.897) / 484; 240 m³ faktur × 7.042.421 −
   3.409.349.697 = −1.719.168.698, padahal penjualan luar persis 240 × 7.496.970 = 1.799.272.800. Usul: pembanding pakai kanal non-internal
   (`PDPT_NETO × (1 − PORSI_INTERNAL)`). Hanya berpengaruh di bulan AKTUAL; tidak diuji dengan isian aktual.

Sudah dikenal, terlihat di paket ini: upah variabel dan shift tambahan satu engine ikut dibagi porsi bersama (PRD-15 celah 1; di sini Februari
shift komponen mebel 42 juta, 35% = 14,7 juta dibebankan ke papan); gugus AKTUAL `*_AKT_E2`/`CEK_KUANTITAS_E2` salah lingkup (`kerja/LINGKUP-L3-SISA.md`;
cek.csv menulis `CEK_KUANTITAS_E2` dengan indeks `p=papan kayu kering`); baris FSLI mencampur dua engine (PRD-04 celah 2); `CEK_KAP_UNIT` dan shift
tambahan; cek pembanding aktual tidak dijaga status bulan (`CEK_ALOKASI_E2/E3`, `CEK_PDPT_E2/E3`, `CEK_STOK_E2/E3` tidak nol di bulan BP, dinilai TIDAK);
pembagi tanpa penjaga di pos memo. `KELOMPOK_BAHAN_E2` sekarang terbaca di E2 (harga lem 39.394 = (38.000 + 1.000) / 0,99).

## Berkas bersama
Tidak ada yang diubah. `susunan_e2.py`, `susunan_e3.py`, `susunan_multi.py` dipakai apa adanya (tidak perlu blok PILIHAN).
Regresi sesudah selesai: `uji_prd04.sh` 3912/3912, `uji.sh` (PRD-03, E2) 7800/7800 dan 1968/1968 + kunci 87/87, `uji_prd01.sh` (E3) 2091/2091 + kunci 87/87.

## Belum selesai
- Kunci hitung tangan dan KEBIJAKAN.md bagian B–E, O, P untuk PRD-20.
- Lembar Ringkasan, Sensitivitas, Register Node; skenario 12 bulan; uji bulan AKTUAL (celah baru 1 dan gugus salah lingkup).
- Isian teks (BASIS_UPAH, KELOMPOK_BAHAN_E2) tidak tampil sebagai sel yang bisa diubah; tidak ada kasus ubah untuknya.
- Keputusan pemilik atas celah baru 1 dan celah antar-engine yang sudah dikenal.
