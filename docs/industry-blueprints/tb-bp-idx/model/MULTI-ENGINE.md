# Workbook paket multi-engine

Contoh lengkap: PRD-04 (E3 lini susu + E2 lini minuman). Berkas: `susunan_multi.py`, `susunan_prd04.py`, `uji_prd04.sh`, `uji_ubah_prd04.py`,
`uji_struktur_multi.py` (struktur semua kombinasi engine di 25 paket multi-engine).

## Rancangan
1. `bangun_excel.py` masuk mode multi-engine bila paket punya lebih dari satu engine (`Paket.engines`). Paket satu engine tidak berubah (sel demi sel sama).
2. Anggota dimensi dibaca per lingkup oleh fungsi mesin sendiri (`Mesin.anggota`, `Paket.lingkup_huruf`, MESIN.md §3.1 termasuk langkah 3b), bukan salinan.
   Baris susunan (dan baris registry yang rumusnya diganti susunan) mengambil lingkup dari rujukannya; `JUMLAH_x` di baris susunan memakai lingkup
   rujukan di argumennya, jadi satu baris boleh menjumlah dua engine. Rujukan ke anggota yang tidak ada di lingkup tujuan = 0 (seperti mesin).
3. `susunan_multi.gabung(U, [(E3M, 'Susu', spek), (E2M, 'Minuman', spek)], KHUSUS, UT=susunan_umum_tambah)`:
   - sheet milik engine jadi `<sheet> <Nama>`; blok Asumsi engine (termasuk tarif borongan dan saldo awal engine) pindah ke `Asumsi <Nama>`;
     baris lapis umum yang disusun dua engine (misal KALENDER DAN INDEKS) ditempatkan sekali;
   - cek engine `L1.91.X` jadi `L1.91.<En>_X`, label diberi `(nama)`; cek upah langsung memakai `PORSI_BERSAMA` engine itu;
   - kode laporan engine diberi awalan (`L1.90.<En>_PDPT`, `L1.90.N_<En>_BAHAN`, `L1.90.N_<En>_GARANSI`, ...) juga di rumus blok pilihan;
     ditambah eliminasi `L2.IF.PDPT_INTERNAL` di pendapatan dan beban pokok;
   - cek REKON yang membandingkan total laporan (L1.15.*) dengan ekspor satu engine dibuang, diganti REKON gabungan lawan `L2.IF.*`;
     REKON per engine lainnya (persediaan, aset/liabilitas operasi lain, ...) tetap per engine;
   - baris eliminasi milik engine (`INTERNAL`/`HPP_INTERNAL` = −`IF_PDPT_INTERNAL` di E1, E4, E8, E9, E12) dibuang otomatis, supaya penjualan
     antar-engine hanya dieliminasi sekali (temuan OPS-49);
   - judul sheet blok pilihan ikut dibawa (`JUDUL` blok, misal E5.KONSESI → 'KONSESI JASA - <NAMA>'; tanpa JUDUL: nama sheet); paket boleh menimpanya
     lewat `JUDUL` di KHUSUS atau sesudah gabung (temuan OPS-62);
   - `SATUKAN` (porsi biaya bersama = 1) dibuang; `L1.9.CEK_SDM_BERSAMA` tampil di blok `CEK REGISTRY TANPA PEMBULATAN`, versi bulatnya di HITUNGAN.
4. `spek = susunan_multi.spek(modul, 'OPSI', 'CUKAI', ...)`: daftar rangka dan `lengkapi` engine seperti paket satu engine, ditambah blok pilihan
   (`PILIHAN`: E2 OPSI/CUKAI/LISENSI/JUAL_KHUSUS, E3 KONTRAK/ASET_LAIN/PUNGUT/KEMASAN/HAK_BAHAN/JUAL_KHUSUS, E5 KONSESI/SEWA, E7 KEMBANG). Engine yang di paket satu
   engine memakai `lengkapi` (E1, E4–E9, E12) selalu mendapat spek lengkapi; `lengkapi` lalu dijalankan sekali untuk gabungan, dengan pengganti
   per engine untuk ekspor yang dibuang lengkapi (`IF_PL_LAIN`, `IF_ASET_TETAP_LAIN`, `IF_KAS_DIBATASI`, `IF_INVESTASI` ...).
   E5 di paket satu engine memakai `perluas`/`konsesi_luas`/`properti` (susunan_ops40, susunan_e5); di sini dinyatakan sebagai daftar lengkapi setara.
   `spek(E5M, 'KONSESI', 'SEWA')` memakai `susunan_e5.konsesi_sewa`: ekspor `IF_ASET_TETAP_LAIN`/`IF_CAPEX_LAIN` memuat hak dan properti
   sekaligus, jadi `REKON_HAK` diganti satu cek gabungan (hak + properti, penambahan hak + perolehan properti) dan `REKON_PROPERTI`,
   `REKON_CAPEX_PROPERTI` dibuang (temuan OPS-76; dulu ditambal di susunan_ops76). Paket satu engine yang memakai keduanya: `KS, SK = E5.konsesi_sewa()`
   sebagai pengganti `E5.KONSESI`, `E5.SEWA` di `U.gabung` (belum ada paket seperti itu; OPS-56 hanya SEWA, OPS-75 hanya KONSESI, PRD-72 hanya SEWA: tidak berubah).
5. `bangun_excel.py`: baris CEK di sheet Cek tanpa `TOTAL` dari susunan selalu diberi Total = jumlah bulan, apa pun satuannya (kg, m3, ekor, pohon, ha,
   %, kWh, ...), supaya ikut `Jumlah cek` (temuan OPS-78; dulu ditambal `TOTAL` di susunan_ops78). Sebelumnya hanya Rp/unit/jam/satuan/hari/orang:
   cek kuantitas di HITUNGAN PRD-06, 07, 08, 09, 10, 20, 59 dan OPS-78 tidak ikut `Jumlah cek`. Cek pembanding di sheet lain (CEK_ACUAN OPS-56) tidak berubah.
6. Letak aset keuangan konsesi, aset sewa garis lurus, dan insentif sewa ditangguhkan: registry menjumlahnya lewat `L2.IF.ASET_OPS_LAIN` ke
   `L1.15.MK_ASET` (aset modal kerja, mutasinya di arus kas operasi), jadi pembangkit mengikuti registry dan menaruhnya di aset lancar (lengkapi
   `aset_lancar_lain`). Celah registry (keputusan pemilik): aset keuangan konsesi jangka panjang semestinya tidak lancar. Pengecualian yang masih ada:
   `konsesi_luas` (OPS-75, satu engine) dan tambalan lokal `susunan_prd77.py` menaruh aset keuangan konsesi di aset tidak lancar (jumlah aset sama).

## Cara pakai untuk paket lain
1. `python3 -I alat/siapkan_backtest.py <KODE> E1+E6` (engine digabung `+`).
2. `masukan/anggota.csv`: anggota PER LINGKUP (`p,E1,...` dan `p,E6,...`), juga `c,L1,...` untuk kanal bersama. Jangan andalkan catatan DIMENSI.
3. `susunan_<kode>.py`: `globals().update(MM.gabung(U, [(E1M, 'Nama1', MM.spek(E1M)), (E6M, 'Nama2', MM.spek(E6M))], KHUSUS, UT=UT))`;
   SISIP lapis khusus menyebut sheet baru (`Asumsi Nama1`, `Operasi Nama2`, ...). Cek lapis khusus tanpa pembulatan masuk blok `MM.BLOK_CEK`,
   versi `BULAT(ABS())` ke HITUNGAN.
   Di `SELESAI` pakai `MM.ringkas_cek` (bukan `U.ringkas_cek`): cek HITUNGAN yang jadi "tetap" (misal porsi biaya bersama dari isian konstan) ikut
   `Jumlah cek` lewat kolom D (temuan OPS-62; `U.ringkas_cek` hanya menjumlah kolom Total).
4. Uji seperti paket satu engine: hitung ulang 0 galat, `banding.py` lawan mesin, `uji_ubah_<kode>.py` dengan kasus yang mengubah aliran antar-engine.

## Bukti dan batas
- `uji_struktur_multi.py`: 24 dari 24 (12 kombinasi × dasar/penuh) lolos struktur. Angka: PRD-04 dasar dan PRD-04 dengan semua blok pilihan E2/E3
  plus lengkapi sama-sama cocok penuh lawan mesin (blok pilihan nol di data PRD-04, jadi hanya rangka dan lengkapi yang teruji angka).
- E10 punya `susunan_e10.py` sejak OPS-69 (E5+E10; tanpa kunci hitung tangan): `MM.spek(E10M)` cukup (TAMBAH: aset kontrak, liabilitas kontrak, beban R&D di pl_lain, perangkat lunak dan perangkat dipasang di aset tetap lain dan arus kas investasi); semua blok registry E10 kecuali pembanding aktual teruji angka (OPS-69 dasar 2535/2535, varian dengan pengembangan, lisensi, pemeliharaan, kompensasi, porsi internal E10 2601/2601). E5 punya blok PILIHAN `KONTEN` (pustaka konten; `MM.spek(E5M, 'KONTEN')`, boleh bersama 'KONSESI'); isian per bulan yang diuji KOSONG() (NILAI_PULIH, SISA_TAYANG) perlu `KOSONG_SEL` di susunan paket. E11 punya `susunan_e11.py` sejak PRD-72 (E5+E11; tanpa kunci hitung tangan, tanpa blok tarif pool): pasang `baris_info=E11M.BARIS_INFO` di spek untuk baris info bunga dikapitalisasi; `bangun_excel.py` kini menyebar YTD atas ekspor yang dilebur (L2.IF.KOREKSI_FISKAL). Cek E5 `REKON_AMORT` (merujuk L1.15.PENY_TOTAL) ikut dibuang. Blok pilihan selain PRD-04 belum teruji angka.
- Lingkup baris lapis 3 yang masih salah sesudah langkah 3b: `kerja/LINGKUP-L3-SISA.md`.
