# CATATAN PAKET PRD-22 (data REKAAN, 3 bulan BP Jan–Mar 2027)

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya: workbook Excel sama dengan mesin hitung sel demi sel, dan uji ubah asumsi (Excel dan mesin diubah sama, lalu dibandingkan lagi). Bukan back test.

## Cerita bisnis rekaan
Pabrik komponen otomotif tanpa nama. Tiga produk (satuan pcs): komponen logam (stamping dan machining, pelapisan, inspeksi), ban baru (mixing, building, curing, inspeksi), ban vulkanisir (mixing, building, curing, inspeksi). Tujuh bahan: baja coil, karet dan polimer, bahan kimia karet, kain ban dan bead, cat dan pelapis, jasa subkon, kemasan. Empat kanal: OEM, aftermarket dan distributor, ekspor (tanpa PPN), daring. Energi: listrik, uap (curing), gas (pelapisan).
- Harga jual = premi konversi + porsi diteruskan × Σ(resep × harga landed bahan). Harga PO karet naik di Februari, turun sedikit di Maret; baja naik di Maret.
- Pendapatan 5,59 / 4,85 / 6,87 miliar; laba kotor 14,8–15,4%; laba bersih 213 / 131 / 362 juta.
- Curing stasiun penentu. Januari utilisasi 78,9% < normal 85%: beban kapasitas menganggur ±39,7 juta. Maret 101,9%: satu shift cadangan curing terbuka (63,6 juta).
- Kas 3,02 / 3,65 miliar, Maret turun ke kas minimum 800 juta (pembayaran THR, utang bahan Februari, piutang naik, dividen 600 juta); rekening koran terpakai ±347 juta.
- Tarif pool mengikuti jam mesin diisi untuk listrik, air, dan pemeliharaan mesin.
- Neraca pembuka seimbang; saldo laba pembuka penyeimbang. `tb_awal.csv` dibangkitkan dari angka yang sama dengan `saldo_awal.csv`.

Pembangkit: `skenario_prd22/tulis_masukan.py`. Lapis umum mengikuti struktur PRD-03/PRD-17 dengan besaran baru.

## Input lapis khusus
- **Dihidupkan: semua 37 baris ASUMSI L3**, termasuk yang tidak mengisi engine (setup jam dan kali, henti lain, premi konversi, porsi diteruskan). Atribut anggota: `BASIS_UPAH_L3` (s), `KELOMPOK_BAHAN` (m).
- **Tidak dihidupkan:** semua 15 baris AKTUAL (surat jalan, diterima, pemakaian, opname, subkon kirim/terima/tolak, jam press jalan/henti, mutasi GL barang jadi, fisik input/baik/reject, penjualan GL, kelompok GL). Semua bulan BP.
- **Engine diisi langsung** karena tidak ada pengisi lapis 3: VOL_JUAL, KLAIM_PCT, BASIS_PAKAI, STASIUN_PROSES (pelapisan), LUAS_PRODUK, SHIFT_CADANGAN, BIAYA_SHIFT_DASAR, HC_HARIAN, PORSI_BERSAMA, pool dasar dan tarif.
- Blok engine opsional (cukai, garansi, royalti, NRV, usang, pengembangan, PPnBM, impor USD) tidak dihidupkan; registry L3 tidak menautkannya.

## Hasil mesin dan cek
- Cek neraca 0 tiap bulan (sisa pembulatan Decimal ≤ 1e-17). **Tidak ada galat. Galat memo: tidak ada.** Hanya 3 peringatan BERIKUT di bulan terakhir.
- Cek engine CEK_KAP, CEK_JAM_ORANG, CEK_MUTASI_BAHAN, CEK_ALOKASI, CEK_UPAH_UTUH, CEK_MUTASI_JADI dan L1.9.CEK_HC = 0.
- `L2.E2.CEK_KAP_UNIT` negatif di mixing, building, dan curing (±51–57 ribu unit). Penyebabnya bukan data: lihat celah 1. Dengan hanya produk yang lewat stasiun itu, semua stasiun di bawah kapasitas unit (diperiksa per bulan dari `INPUT_STASIUN`).
- Cek L3 bernilai nol: CEK_SUSUT_TERIMA, CEK_SUBKON, CEK_KESEIMBANGAN. Tidak nol di bulan BP: CEK_PAKAI, CEK_KESEIMBANGAN_BAHAN, CEK_JAM_PRESS, CEK_BIAYA_JADI, CEK_BAIK_MODEL, CEK_PENDAPATAN, CEK_OVERHEAD, dan L1.11.CEK_PENY: semuanya merujuk baris AKTUAL kosong (mesin: "TIDAK dinilai, merujuk AKTUAL").

## Celah registry yang ditemui (registry tidak diubah)
1. Engine E2: `INPUT_STASIUN[p,s]` tidak mengenal rute (sama dengan PRD-17). Komponen logam tetap "masuk" mixing, building, curing; ban tetap "masuk" stamping dan pelapisan. Akibatnya `CEK_KAP_UNIT` negatif. Skenario menjaga biaya tetap benar: jam mesin, jam orang, energi, dan reject diisi hanya pada stasiun rute; borongan hanya di inspeksi (dilewati semua produk); cat berbasis PROSES hanya punya resep komponen logam.
2. `L2.E2.HARGA_RATA` = (saldo awal + beli) / (stok awal + beli unit) tanpa penjaga. Bahan tanpa stok awal dan tanpa pembelian membuat bagi nol di mesin (GALAT merambat ke pemakaian, saldo bahan, laporan), sedangkan pembangkit Excel memakai `IF(penyebut=0,0,…)`. Bukti: uji ubah dengan `SUBKON_PCS` komponen = 0 → mesin GALAT pada HARGA_RATA/PAKAI_RP/SALDO_BAHAN `m=jasa subkon`, 226 dari 2841 sel tidak cocok. Kasus itu diganti 0,5 di uji ubah; celahnya tetap. Usul: `JIKA(stok awal + beli unit, …, NOL)`.
3. Jasa subkon lewat persediaan bahan (sesuai catatan registry): ikut DPO bahan dan PPN masukan; hari stok diisi 0. Kandidat naik lapis yang sudah ditulis registry: jalur jasa luar di engine.
4. Cek pembanding aktual L3 berkatalog "Hanya bulan AKTUAL", tetapi rumusnya tidak menjaga status (sama dengan PRD-17).
5. `KAP_JAM_L3` satu angka per stasiun untuk produk yang berbeda (ban baru vs vulkanisir di curing); hanya menggerakkan memo KAP_BULAN dan CEK_KAP_UNIT.
6. `BAURAN_KANAL` berlabel "OEM dan aftermarket" tetapi berdimensi semua kanal. `HARGA_JUAL_BAHAN` berdimensi p: harga daftar sama untuk semua kanal termasuk ekspor; beda kanal hanya lewat potongan.
7. `OUTPUT_JAM_BUILDING` membagi dengan jam mesin building tanpa penjaga (aman di skenario ini).
8. Garansi relevan untuk ban, tetapi blok GARANSI engine tidak ditautkan dari L3: kandidat isian lapis khusus.

## Workbook
- `model/susunan_prd22.py` memakai `susunan_e2.py` apa adanya. **Tidak ada berkas bersama yang diubah.**
- `model/uji_prd22.sh` menghasilkan `p22x.xlsx`/`p22x.json`; mesin ke `/tmp/p22`. Hasil: LibreOffice 0 galat dari 2909 rumus; Excel lawan mesin 2841/2841; cek neraca 0 dan jumlah cek 0 tiap bulan.
- `model/uji_ubah_prd22.py`: 6 kasus, semuanya menyentuh input lapis khusus (5 sebagian besar L3, 1 campur L3 dan engine shift cadangan); 6/6 cocok penuh.
- Regresi `bash uji.sh`: 7800/7800, 1968/1968, kunci 87/87.
- Baris teks (kelompok bahan, basis upah, basis pakai, stasiun titik pakai) dilebur ke rumus dan tidak bisa diubah dari Asumsi.

## Belum selesai
- Tanpa kunci hitung tangan. Kalau perlu back test sungguhan, penyusun terpisah menghitung KUNCI.md dari KEBIJAKAN.md.
- KEBIJAKAN.md bagian B–E masih kerangka (di luar tugas ini).
- Tanpa lembar Ringkasan, Sensitivitas, Register Node; tanpa skenario 12 bulan.
- Tanpa bulan AKTUAL, sehingga cek pembanding aktual L3 belum teruji.
- Celah 2 (HARGA_RATA bagi nol) belum diperbaiki di registry; workbook dan mesin berbeda bila sebuah bahan tidak dipakai dan tidak punya stok awal.

## Pengganjal dicabut (Des 2026)
Dasar: `kerja/RUTE-PRODUK.md` bagian 5 no. 14 (satu-satunya butir PRD-22; `kerja/PENJAGA-PEMBAGI.md` bagian 4 tidak memuat PRD-22) dan celah 1–2 di atas. Data tetap REKAAN.

**Dicabut/dibenahi (1 butir, rute):** `skenario_prd22/tulis_masukan.py` kini mengisi `L2.E2.TIDAK_LEWAT = YA` (engine langsung; L3 tidak punya pengisi) untuk 7 sel: komponen logam × mixing, building, curing; ban baru dan ban vulkanisir × stamping, pelapisan. Sel ini sama dengan 7 sel calon arus semu di daftar. Jam, jam orang, energi, dan reject di stasiun itu memang sudah kosong (bukan pengganjal), jadi tidak ada angka yang dicabut; yang hilang adalah arus semu. Celah 1 tertutup.

**Dibiarkan (2 hal, bukan isian pengganjal):**
- Borongan hanya di inspeksi dan kemas. Daftar tidak menyebut stasiun lain yang semestinya berbasis borongan, dan inspeksi dilewati semua produk, jadi tidak ada arus semu yang dibayar. Basis upah stasiun lain tetap seperti rancangan awal (keputusan rancangan, bukan dipaksa).
- Cat berbasis PROSES hanya punya resep komponen logam. Ini benar secara bisnis (ban tidak dicat); dengan rute, keluaran ban juga tidak lagi masuk pelapisan.

**Dikembalikan:** tidak ada.

**Pengaruh ke angka** (mesin atas masukan lama di `/tmp/p22lama` lawan masukan baru; registry/paket sama):

| Bulan | Laba bersih sebelum = sesudah | Jumlah aset sebelum = sesudah |
|---|---|---|
| Jan | 212.689.484 | 20.621.421.290 |
| Feb | 131.302.572 | 22.919.621.448 |
| Mar | 361.595.279 | 21.619.704.137 |

- Sel yang berubah 96, semuanya di luar laporan: `TIDAK_LEWAT` dan `LEWAT` (21+21, sel baru terisi), `INPUT_STASIUN` dan `OUTPUT_STASIUN` di 7 sel rute (21+21, kini nol), `CEK_KAP_UNIT` mixing, building, curing (9: dari −49 s.d. −56 ribu unit menjadi 0; semua stasiun kini 0), dan memo `L3.PRD22.OUTPUT_JAM_BUILDING` (3: 76,0 / 69,2 / 61,5 → 6,58 / 6,58 / 6,42 ban per jam mesin; dulu ikut menghitung 50–64 ribu komponen logam yang tidak lewat building).
- Tidak ada baris laporan, tidak ada biaya, dan tidak ada saldo yang berubah: borongan inspeksi dan basis PROSES cat tidak terpengaruh rute (lihat di atas), reject di stasiun yang tidak dilewati memang nol.
- Cek neraca 0 tiap bulan (sisa Decimal ≤ 1e-17). Galat: tidak ada; hanya 3 peringatan BERIKUT seperti sebelumnya.

**Celah 2 (`HARGA_RATA` bagi nol):** registry kini menjaga (`JIKA(stok awal + beli unit, …, NOL)`). Skenario tidak punya isian pengganjal untuk ini. Kasus uji ubah lama `SUBKON_PCS` komponen = 0 dicoba ulang terpisah (`/tmp/uji_subkon0.py`, tidak disimpan di `model/`): Excel lawan mesin 2862/2862. Kasus 0,5 di `uji_ubah_prd22.py` dibiarkan supaya kasus tetap sama.

**Workbook:** `model/susunan_prd22.py` dan `model/uji_ubah_prd22.py` tidak diubah (`susunan_e2.py` sudah menampilkan penanda rute di Asumsi). `bash model/uji_prd22.sh`: LibreOffice 0 galat dari 2909 rumus; Excel lawan mesin 2862/2862 (21 sel lebih banyak dari 2841: penanda rute); cek neraca 0 tiap bulan; komponen jumlah cek 0 tiap bulan, jumlah cek 0. Penanda tampil di Asumsi (7 baris) dan dirujuk 21 sel rumus. Penanda dikosongkan di Excel lalu dihitung ulang: 0 galat dan cocok 2862/2862 dengan mesin atas masukan lama. `python3 model/uji_ubah_prd22.py`: 6/6 cocok penuh.

**Belum selesai:** tidak ada dari daftar. Celah 3–8 di atas tidak berkaitan dengan pengganjal dan tetap terbuka. Hasil lama di bagian "Hasil mesin dan cek" (CEK_KAP_UNIT negatif, 2841 sel) adalah keadaan sebelum rute.
