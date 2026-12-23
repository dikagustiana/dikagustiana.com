# CATATAN PAKET PRD-72 (dua engine: E11 + E5)

**Paket ini TIDAK punya kunci hitung tangan. Engine E11 TIDAK pernah diuji dengan kunci hitung tangan** (E11 hanya ada di paket
multi-engine; `model/susunan_e11.py` pertama kali disusun di sini). Buktinya hanya: workbook `model/p72x.xlsx` sama dengan mesin sel
demi sel (3783 dari 3783 sesudah pengganjal dicabut; 3819 sebelumnya), hitung ulang LibreOffice 0 galat, cek neraca dan jumlah cek 0 tiap bulan, dan 6 kasus ubah asumsi cocok
penuh (`model/uji_prd72.sh`, `model/uji_ubah_prd72.py`). Data REKAAN: `skenario_prd72/tulis_masukan.py` → `masukan/`. KEBIJAKAN.md
masih kerangka dari `siapkan_backtest.py`. Status usulan.

## Cerita bisnis rekaan
Pengembang properti, satu entitas, Januari–Maret 2027 (BP):
- **Penjualan unit (E11):** tiga proyek: kluster rumah tapak tahap awal (subsidi dan komersial; serah terima berjalan), tahap lanjutan
  (baru diluncurkan, tanah tambahan dibeli Februari dengan uang muka Januari, belum ada serah), kawasan apartemen dan ruko (diakui
  sepanjang waktu menurut tagihan kontraktor / nilai kontrak, 63% → 69%). Uang muka pembeli, KPR dengan dana ditahan bank, komisi
  dikapitalisasi, garansi, NRV pada lima rumah komersial sudut yang tidak laku, bunga dikapitalisasi 573 / 553 / 619 juta.
- **Sewa (E5, blok SEWA):** ruang ritel 14.000 m² dan perkantoran 18.000 m² per m²-hari, service charge dan parkir, sewa di muka,
  deposit, sewa garis lurus (masa bebas sewa kantor), kontribusi fit-out penyewa jangkar Februari, renovasi properti investasi.
- Pendapatan 24,0 / 20,5 / 29,7 miliar (properti 17,7 / 14,6 / 23,2; sewa 6,8 / 6,4 / 7,1); laba bersih 4,98 / 3,40 / 6,62 miliar.
  Kas 45 → 10 miliar (pembelian tanah 18 miliar Februari; rekening koran terpakai 0,36 miliar Maret).
- Kapasitas menganggur Februari di kedua engine: lokasi proyek aktif 85.000 dari normal 110.000 m² (overhead tidak terserap 312 juta);
  okupansi sewa 75,3% di bawah normal 77% (41,8 juta).

## Aliran antar-engine (semua hidup)
1. **Biaya bersama lapis umum** (SDM langsung, SDM tidak langsung, staf, penyusutan PABRIK) dibagi `PORSI_E11` 65% / `PORSI_E5` = 1 −
   `PORSI_E11`: diserap 1,22 / 1,28 / 1,31 miliar dan 0,66 / 0,69 / 0,71 miliar; `L1.9.CEK_SDM_BERSAMA` = 0. Di E11 bagian ini masuk
   pool overhead proyek dan dikapitalisasi ke persediaan real estat.
2. **Penjualan internal:** 5% penjualan kelas apartemen dan ruko (lantai ruko untuk disewakan). `L2.IF.PDPT_INTERNAL` 504 / 447 / 734 juta
   dieliminasi sekali (susunan_multi). Uji ubah kasus 2 juga menghidupkan arah sebaliknya (E5 → E11, 5% sewa ritel).
3. **Kelas penjualan bersama:** piutang, CKPN, komisi, PPN keluaran per kelas di lapis umum membaca `L2.IF.*` dua engine (kelas
   penjualan unit milik E11, kelas sewa milik E5; anggota ditulis per lingkup).

## Input lapis khusus
Hidup: 78 dari 78 ASUMSI lapis khusus (termasuk `SEPANJANG_L3` untuk proyek apartemen, `HARI_TUTUP_SEWA` satu hari Maret). Tidak diisi:
semua AKTUAL (bulan BP). Engine: `POOL_VAR_PCT` E11, isian E5 yang tidak diisi lapis khusus (jam, bahan, energi, tarif pool mengikuti
kegiatan E5: listrik, air, pemeliharaan alat; `TARIF_SELISIH`, `INSENTIF_BAYAR`). E11 tidak punya blok tarif pool mengikuti kegiatan.

## Galat memo (boleh, tidak masuk laporan)
`V_LAHAN_M2`, `V_KONSTRUKSI_M2`, `V_BERSAMA_M2`, `V_BUNGA_M2` Februari: bagi nol (tidak ada unit mulai dibangun); celah yang sudah
dikenal (pembagi tanpa penjaga di pos memo); baris itu tidak ditampilkan. **Des 2026: sudah hilang** (penjaga pembagi nol di registry; `galat.csv` kini 0 galat). Cek pembanding AKTUAL tidak nol di bulan BP (sudah dikenal).

## Celah registry/mesin BARU (dengan bukti)
1. **`L2.E11.BIAYA_M2` = BIAYA_ALOKASI / (UNIT_RENCANA × LUAS_JUAL) tanpa penjaga, di jalur beban pokok (bukan memo).** Pasangan
   proyek–tipe tanpa unit (rumah tapak tidak punya apartemen) memberi galat bagi nol yang merambat ke HPP dan neraca. Bukti (run pertama,
   rencana tapak hanya pasangan nyata): `galat.csv` 6 baris `BIAYA_M2 … pembagian dengan nol`, dan `L1.15.CEK_NERACA` = GALAT ketiga bulan.
   **Sudah ditutup di registry (penjaga pembagi nol, BP-SKEMA §13); pengganjal dicabut Des 2026, lihat bagian di bawah.** Dulu jalan sementara di masukan: pasangan kosong diisi 1 unit berharga nol (nilai jual relatif nol, biaya teralokasi nol).
   Efek samping: penyebut `PCT_TERJUAL` (dasar bunga proyek sepanjang waktu) dan `V_LUAS_JUAL`/`V_TINGKAT_JUAL` naik 2 unit per proyek.
   Perbaikan yang diusulkan: penjaga `JIKA(SAMA(UNIT_RENCANA,0),0,…)` di registry.
2. **Eliminasi penjualan internal salah bila pembeli mengkapitalisasi (properti investasi), bukan membeli bahan.** Registry mengurangkan
   `PDPT_INTERNAL` dari `L1.15.HPP`, dari dasar `UTANG_BAHAN` dan dari dasar `PPN_MASUKAN` (`IF_BELI − IF_PDPT_INTERNAL`). E5 di sini tidak
   membeli bahan dari E11; pembeliannya lewat `CAPEX_PROPERTI` (isian, tidak tertaut ke `IF_PDPT_INTERNAL`). Bukti:
   `L1.14.UTANG_BAHAN` = −357.695.850 / −341.785.145 / −616.784.091 (IF_BELI 164 / 154 / 148 juta < PDPT_INTERNAL 504 / 447 / 734 juta);
   beban pokok gabungan turun sebesar harga jual internal, bukan sebesar biaya E11; properti investasi tidak dikurangi laba internal.
   Ini varian celah 3 PRD-04 (sisi pembeli tidak dimodelkan) dengan akibat baru: utang usaha negatif. Tidak ditutup dengan angka.

## Pengganjal dicabut (Des 2026)
Sumber daftar: `kerja/PENJAGA-PEMBAGI.md` bagian 4 (satu butir PRD-72) dan `kerja/RUTE-PRODUK.md` bagian 5 (tidak ada butir PRD-72;
E11 dan E5 tidak punya stasiun/tahap, jadi penanda `TIDAK_LEWAT` tidak dipakai). Registry di `paket/` sudah memuat
`L2.E11.BIAYA_M2 = JIKA(UNIT_RENCANA × LUAS_JUAL, …, NOL)`.

- **Dicabut (1):** no. 22, enam pasangan proyek–tipe kosong `L3.PRD72.UNIT_PER_TIPE` = 1 (tapak tanpa apartemen/ruko, kawasan apartemen
  tanpa rumah tapak). Baris isian di `skenario_prd72/tulis_masukan.py` dihapus, diganti komentar. Isian 479 → 473 baris; berkas masukan
  lain tidak berubah.
- **Dibiarkan:** tidak ada. **Dikembalikan:** tidak ada.

Bukti sesudah cabut (`keluaran/`): `galat.csv` 0 galat (1 peringatan lama `L2.E5.STOK_TARGET`); empat galat memo `V_*_M2` Februari
juga hilang (penjaga registry, bukan pencabutan). `L1.15.CEK_NERACA` ±1E-16 tiap bulan (sisa pembulatan desimal mesin, sama dengan
paket lain); cek ber-nilai (`dinilai = YA`) tidak ada yang bukan nol, sama dengan sebelum. Workbook: hitung ulang 0 galat dari 4628 rumus,
mesin cocok 3783 dari 3783 (36 sel `UNIT_RENCANA`/`UNIT_PER_TIPE` pasangan kosong hilang), Neraca cek 0 tiap kolom, Jumlah cek 0;
`uji_ubah_prd72.py` 6 dari 6 kasus cocok penuh. `susunan_prd72.py` dan `uji_ubah_prd72.py` tidak diubah.

Pengaruh (pembanding: mesin atas masukan lama dengan paket yang sama, `/tmp/p72_lama`):

| Bulan | Laba bersih sebelum | sesudah | selisih | Jumlah aset sebelum | sesudah | selisih |
|---|---|---|---|---|---|---|
| Jan | 4.984.583.680 | 4.983.883.808 | −699.872 | 672.103.687.276 | 672.102.579.896 | −1.107.380 |
| Feb | 3.395.498.200 | 3.394.283.734 | −1.214.466 | 671.309.230.754 | 671.307.097.036 | −2.133.718 |
| Mar | 6.622.384.415 | 6.622.553.537 | +169.121 | 680.663.528.194 | 680.660.530.441 | −2.997.753 |

Perubahan kecil (≤0,04% laba) dan berasal dari efek samping yang sudah dicatat di celah 1: penyebut `PCT_TERJUAL` turun 2 unit per
proyek (kawasan apartemen 362 → 360), jadi porsi terjual apartemen naik (63,5% → 63,9% Jan) dan `DASAR_BUNGA` proyek sepanjang
waktu turun; bunga dikapitalisasi turun 1,85 / 1,89 / 1,96 juta (573,0 → 571,2 juta Jan) dan beban keuangan naik sebesar itu. Biaya
proyek apartemen yang lebih kecil juga menurunkan beban pokok sepanjang waktu 0,74 / 0,86 / 1,09 juta (laba kotor naik). PPh
mengikuti (Feb: PPh YTD 0,2 juta → 0, utang PPh Feb 0). Memo `V_LUAS_JUAL` 59.956 → 59.520 m², `V_TINGKAT_JUAL` 59,7% → 60,0% Jan,
`V_HARGA_M2` naik ±0,7%: kini tanpa unit semu. Pasangan nyata (rumah tapak di kluster, apartemen/ruko di kawasan) tidak bergeser selain
lewat bunga. Angka di bagian "Cerita bisnis rekaan" (laba 4,98 / 3,40 / 6,62 miliar; bunga 573 / 553 / 619 juta) adalah angka sebelum
cabut; sesudah: laba 4,98 / 3,39 / 6,62 miliar, bunga 571 / 552 / 617 juta.

## Berkas bersama yang diubah
- `model/bangun_excel.py`: `YTD(...)` atas ekspor engine yang dilebur (bukan rujukan langsung) menghentikan pembangkit (IndexError);
  E11 adalah engine pertama dengan `IF_KOREKSI_FISKAL` tidak nol (dirujuk `L1.13.PPH_YTD`). Fungsi `ytd` baru menyebar YTD atas
  jumlah, selisih, dan negasi; bentuk lain berhenti dengan pesan. Regresi: PRD-04 3912/3912, OPS-40 2187/2187 + kunci 114/114,
  OPS-49 4350/4350, OPS-62 2757/2757, PRD-01 2091/2091 + kunci 87/87.
- `model/MULTI-ENGINE.md`: satu baris (E11 kini punya susunan).
- Baru: `model/susunan_e11.py` (bagian engine saja), `model/susunan_prd72.py`, `model/uji_prd72.sh`, `model/uji_ubah_prd72.py`.

## Belum selesai
- Kunci hitung tangan PRD-72 dan untuk engine E11; KEBIJAKAN.md bagian B–E.
- Perbaikan celah 1 dan 2 (keputusan pemilik: registry). Lantai ruko yang dipindah ke properti investasi belum tertaut (catatan registry
  `PEROLEHAN_PROPERTI_SEWA`). Penyusutan atau nilai wajar properti investasi dan PPh final sewa belum dimodelkan engine E5 (V_PENY_PROP_INV,
  V_PPH_FINAL_SEWA kosong menurut registry).
- Piutang pembeli di laporan memakai DSO lapis umum atas `TAGIHAN_SISA`, sedangkan engine menagihnya sebulan kemudian lewat
  `KAS_DITERIMA`: belum diperiksa apakah ini disengaja (catatan, bukan celah terbukti).
- Lembar Ringkasan, Sensitivitas, Register Node; skenario 12 bulan.
