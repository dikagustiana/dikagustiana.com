# CATATAN PAKET OPS-42 (dua engine: E1 + E6)

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya: workbook `model/o42x.xlsx` sama dengan mesin sel demi sel (3039 dari 3039; sebelum pencabutan pengganjal Des 2026: 3069),
hitung ulang LibreOffice 0 galat (3494 rumus), cek neraca 0 tiap bulan (mesin `L1.15.CEK_NERACA` 0; Excel aset − liabilitas − ekuitas 0),
semua baris BATAS OPERASI, CEK REGISTRY, dan HITUNGAN 0 tiap bulan (jumlah cek 0), dan 7 kasus ubah asumsi cocok penuh
(`model/uji_ops42.sh`, `model/uji_ubah_ops42.py`). Data REKAAN: `skenario_ops42/tulis_masukan.py` → `masukan/`.
KEBIJAKAN.md masih kerangka dari `siapkan_backtest.py`. Status: usulan.

## Cerita bisnis rekaan
Distributor BBM industri dan gas dengan depot dan armada sendiri, Januari–Maret 2027 (BP), tanpa nama perusahaan, orang, merek, atau kota:
- **Depot (E1):** tiga produk (BBM industri per liter, LPG tabung per kg, gas curah per kg), dua segmen (pelanggan industri; agen dan
  pangkalan), dua pemasok. Tebusan dibayar di muka (uang muka tebusan 2,8 / 2,35 / 3,14 M). Susut terima diklaim ke pemasok (30% dan 50% ditolak);
  susut tangki dan angkut masuk beban susut. Alokasi pemasok membatasi LPG Maret (pemenuhan 0,89). Stok BBM 50% dibiayai bank.
- **Armada (E6):** 6 truk tangki (+1 Februari), 5 truk dan skid gas, 4.000 tabung 50 kg (+300 Februari, −40 per bulan). Tanpa pendapatan sendiri.
- Februari sepi, Maret ramai. Pendapatan 31,05 / 25,63 / 33,39 M; laba kotor 996 / 609 / 1.178 jt; laba bersih 252 / −10 / 418 jt.
  Kas ditahan di kas minimum 3 M lewat rekening koran 5,6 / 5,6 / 11,5 M (plafon 20 M; Maret: dividen 1,5 M dan kenaikan modal kerja).
- Kapasitas menganggur hanya Februari: depot utilisasi 0,76 (normal 0,80), 12,1 jt; armada utilisasi 0,76 (normal 0,80), 13,8 jt.

## Aliran antar-engine (semua hidup)
1. **Volume depot → trip armada:** `TRIP_BBM`, `TRIP_GAS` = volume jual E1 per segmen / (1 − susut angkut) / isi per trip → `L2.E6.VOL_LAYANAN`
   (truk tangki 205 / 168 / 222 trip, truk gas 219 / 184 / 224 trip). `CEK_VOLUME_E1_E6_BBM` dan `_GAS` 0 tiap bulan.
2. **Biaya bersama lapis umum** dibagi 40% depot, 60% armada: diserap 329 / 335 / 343 jt dan 493 / 502 / 514 jt; `L1.9.CEK_SDM_BERSAMA` = 0.
3. **Kanal bersama:** piutang, CKPN, komisi, PPN per segmen membaca `L2.IF.*`. Penjualan internal tidak ada (`PDPT_INTERNAL` = 0; solar armada dibeli dari luar).
REKON gabungan pendapatan dan beban pokok 0 tiap bulan. Uji ubah kasus 1 dan 2 mengubah aliran 1–2 (isi per trip, susut angkut, kapasitas isi
yang mengikat, alokasi pemasok, porsi bersama termasuk yang tidak habis 45% + 50%).

## Input lapis khusus
- Hidup: semua 51 ASUMSI L3.OPS42, termasuk tabung keluar dan kembali (`TABUNG_DI_PELANGGAN`, `PUTARAN_TABUNG`, memo).
- Tidak hidup: 5 AKTUAL (`TABUNG_GUDANG`, `TABUNG_BENGKEL`, `DEPOSIT_TABUNG_GL`, `STOK_DIPPING`, `LITER_DO`), semua bulan BP; CEK yang merujuknya
  (`CEK_KESEIMBANGAN_LITER`, `CEK_DO_TERIMA`, `CEK_TABUNG`) tidak ditampilkan.
- Baris FSLI lapis khusus (pendapatan BBM dan gas, HPP pembelian, susut, persediaan, piutang klaim, aset tabung dan truk, modal tertanam) tampil
  sebagai memo di Unit Economics; masing-masing satu engine, tidak mencampur.
- Tarif pool mengikuti kegiatan diisi: E1 listrik 35 rb, air 2 rb, pompa 12 rb per jam pompa; E6 bengkel 20 rb, utilitas 5–5,5 rb per unit-hari siap.
- `TABUNG_KELUAR`, `TABUNG_KEMBALI` [c] dibaca di lingkup E1 (sudah tercatat di `kerja/LINGKUP-L3-SISA.md`); nama segmen sama di E1 dan E6, tanpa akibat.

## Galat memo (tidak ada galat di baris laporan)
Sebelum penjaga pembagi (BP-SKEMA §13): 27 galat bagi nol, semua memo (kini 0; galat.csv hanya 2 peringatan BERIKUT): `L2.E6.UTILISASI`, `HPP_UNIT`, `HPP_HARI`, `PDPT_HARI`, `HARGA_NETO` tabung; `L2.E6.MARGIN_PCT` (tanpa pendapatan);
`L3.OPS42.VOLUME_PER_TRIP` tabung (kapasitas isi 0). Blok E6 `PER UNIT-HARI SIAP` dibuang dari workbook paket ini (`susunan_ops42.py`): HPP_HARI dan
MARGIN_HARI tabung galat di mesin sedangkan Excel menulis 0 (celah dikenal). Peringatan: `STOK_TARGET` E1 dan E6 (BERIKUT bulan terakhir).

## Celah registry dan mesin BARU (bukti: `/tmp/o42exp`, masukan dasar diubah satu hal)
1. **Tabung beredar sebagai kelas armada E6 ikut unit-hari siap.** Tanpa isian `HARI_SERVIS` tabung = hari kerja (26/24/26, dipakai skenario):
   unit-hari siap tabung 104.000 / 95.040 / 109.720 masuk `UTIL_ARMADA` (0,00) dan basis tarif bengkel dan utilitas; `POOL_BENGKEL_GERAK`
   2,09 M per bulan (vs 6,0 jt), overhead 2,6 M ke tabung, laba bersih −2,28 / −2,41 / −2,32 M. `TRIP_PER_HARI` tabung diisi 1 karena
   `HARI_JALAN` tanpa penjaga (celah OPS-39 no. 2).
2. **Skenario volume dihitung dua kali di trip:** `TRIP_*` memakai `VOL_JUAL_BP` (sudah × (1+SKEN_VOL)), lalu `L2.E6.VOL_BP` mengalikan lagi.
   SKEN_VOL 10%: trip tangki industri Jan 212,07 (= 175,26 × 1,21); `CEK_VOLUME_E1_E6_BBM` −170.756 liter, `_GAS` −82.555 kg.
3. **`TRIP_BBM`/`TRIP_GAS` membagi `MUATAN_EFEKTIF` setiap segmen tanpa penjaga:** segmen tanpa BBM dan tanpa `ISI_PER_TRIP` → `TRIP_BBM` galat →
   CEK_NERACA GALAT (bukan pos memo). Skenario mengisi isi per trip semua segmen.
4. **`SUSUT_PCT_GABUNG` membagi `AWAL(STOK_UNIT)`:** produk dengan stok pembuka 0 (gas curah dinolkan) → galat → CEK_NERACA GALAT.
5. **`ASET_TABUNG_TRUK` hanya menjumlah register lapis umum** (`L1.11.NILAI_BUKU`), tidak memuat unit yang dibeli lewat E6 (`ASET_UNIT_SALDO`):
   Februari 15.864.166.667 lawan 17.418.687.500 bila truk dan tabung baru ikut. `MODAL_TERTANAM` ikut kurang.
6. **Deposit tabung pelanggan tanpa baris BP:** `DEPOSIT_TABUNG_GL` (akun Uang jaminan pelanggan, `K5_JAMINAN`) AKTUAL yang tidak dirujuk baris mana pun;
   tidak ada penggerak deposit × tabung di pelanggan. Juga: CEK lapis khusus bersatuan `Rp` padahal liter/kg/unit.

Celah dikenal yang mengenai paket ini (dirujuk saja): pembagi tanpa penjaga di pos memo; Excel menulis 0 saat mesin galat; cek pembanding aktual
tidak dijaga status bulan; `L2.E1.DROP` tanpa penjaga (OPS-39 no. 3; kini dijaga, isian `UKURAN_DROP`, `DROP_TRIP`, `KAP_MUAT` = 1 dicabut Des 2026, biaya kirim E1 tetap 0);
sisi pembeli penjualan internal (PRD-04). Unit keluar tabung (`UNIT_LEPAS`) tidak menghapus register aset lama (tanpa `UNIT_LEPAS_KELOLA`): unit saja.

## Pengganjal dicabut (Des 2026)
Sumber: `kerja/PENJAGA-PEMBAGI.md` bagian 4 (butir 24, 26, 27); `kerja/RUTE-PRODUK.md` bagian 5 tidak memuat OPS-42 (E1/E6 tanpa rantai stasiun, penanda `TIDAK_LEWAT` tidak ada di paket ini).
Pembanding: mesin atas masukan lama dengan paket baru (`/tmp/o42_lama`, salinan masukan `/tmp/o42_masukan_lama`).

| Butir | Isian | Tindakan | Alasan |
|---|---|---|---|
| 24 | `L2.E1.UKURAN_DROP`, `DROP_TRIP`, `KAP_MUAT` = 1, dua segmen | dicabut | `L2.E1.DROP` dan `TRIP` kini dijaga; pengiriman oleh engine armada, `PORSI_SENDIRI` kosong |
| 27 | `L3.OPS42.TRIP_PER_HARI` tabung = 1 (→ `L2.E6.LAYANAN_HARI`) | dicabut | `L2.E6.HARI_JALAN` kini dijaga; tabung tanpa trip |
| 26 | `L3.OPS42.ISI_PER_TRIP` semua segmen | dibiarkan | di skenario ini keempat pasangan truk × segmen punya volume nyata (BBM agen 150/120/170 rb liter, gas industri LPG + curah); isian itu parameter operasi, bukan pengganjal. Penjaga `TRIP_BBM`/`TRIP_GAS` hanya berarti segmen tanpa volume kini boleh dikosongkan |

Dikembalikan: tidak ada. Tidak termasuk daftar (tidak diubah): `HARI_SERVIS` tabung = hari kerja (celah 1, struktural, bukan bagi nol).

Pengaruh ke angka: tidak ada sel laporan yang berubah. Sel yang berubah hanya isian yang dicabut dan turunannya yang jadi nol: `L2.E1.DROP` (1,77 jt / 0,53 jt titik → 0), `L2.E1.MUATAN_TRIP` (1 → 0), `L2.E6.LAYANAN_HARI` tabung (1 → kosong); `TRIP` E1, `BIAYA_KIRIM` E1, `HARI_JALAN` dan `KAP_LAYANAN` tabung sudah 0 sebelumnya.

| | Jan | Feb | Mar |
|---|---|---|---|
| Laba bersih sebelum = sesudah | 252.462.125 | −10.187.720 | 417.822.607 |
| Jumlah aset sebelum = sesudah | 54.629.809.761 | 56.324.288.206 | 60.908.785.638 |
| `CEK_NERACA` | 0 | 0 | 0 |

Workbook: 11 baris hilang karena isian kosong (UKURAN_DROP, DROP_TRIP, KAP_MUAT, DROP × 2 segmen; TRIP_PER_HARI, KAP_LAYANAN, `L1.91.E6_KAP` tabung, semuanya 0 atau isian pengganjal). `bash model/uji_ops42.sh`: 3494 rumus 0 galat, cocok 3039 dari 3039, cek neraca dan jumlah cek 0 tiap bulan. `python3 model/uji_ubah_ops42.py`: 7 dari 7 cocok penuh. `susunan_ops42.py` dan `uji_ubah_ops42.py` tidak diubah.
Belum dikerjakan: blok E6 `PER UNIT-HARI SIAP` masih dibuang dari workbook walau HPP_HARI/MARGIN_HARI tabung kini 0 di mesin (bisa ditampilkan lagi; perlu uji ulang).

## Berkas
`skenario_ops42/tulis_masukan.py`, `masukan/`, `keluaran/`, `model/susunan_ops42.py`, `model/uji_ops42.sh`, `model/uji_ubah_ops42.py`.
Berkas bersama tidak diubah. Regresi: `uji_prd04.sh` 3912/3912, `uji_ops31.sh` (E1) 2307/2307 dan kunci 111/111, `uji_ops41.sh` (E6) 2853/2853 dan kunci 111/111.

## Belum selesai
- Kunci hitung tangan dan KEBIJAKAN.md bagian khusus OPS-42.
- Lembar Ringkasan, Sensitivitas, Register Node; skenario 12 bulan.
- Keputusan pemilik atas celah 1–6 (registry atau mesin).
