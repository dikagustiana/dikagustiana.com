# CATATAN PAKET PRD-18 (engine E2, data REKAAN, 3 bulan BP Jan–Mar 2027)

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya hanya dua: workbook Excel sama dengan mesin hitung sel demi sel, dan uji ubah asumsi (Excel dan mesin diubah sama, lalu dibandingkan lagi). Ini bukan back test. Semua angka usulan rekaan, bukan angka yang disetujui.

## Cerita bisnis rekaan
Pabrik cat dan kimia formulasi tanpa nama. Empat produk (satuan liter): cat dekoratif air, cat dekoratif solvent, cat industri dan coating, kimia formulasi. Lima kanal: distributor dan toko cat, kontraktor dan proyek, pabrik pengguna, ritel modern, daring. Lima stasiun: penimbangan dan premix, dispersi dan penggilingan, let-down dan tinting, blending kimia, uji dan pengisian. Delapan bahan: titanium dioksida, pigmen dan ekstender, resin dan binder, pelarut dan air, aditif, bahan aktif kimia, tinter, kaleng dan kemasan. Energi: listrik dan uap.
- Resep dari kartu formula: kg bahan per batch dibagi liter per batch. Kimia formulasi memakai bahan aktif dengan kelebihan dosis 2%.
- Harga PO titanium dioksida naik di Februari, resin naik sedikit di Maret.
- Pendapatan 3,58 / 4,02 / 5,11 miliar. Laba kotor 25 / 29 / 27%. Laba bersih 313 / 553 / 696 juta.
- Dispersi dan penggilingan adalah stasiun penentu (1 lini, 2 shift). Januari utilisasi 74% < normal 85%: **kapasitas menganggur ±38,8 juta**. Februari (menumpuk stok untuk Maret) 125% dan Maret 102%: **1 shift cadangan dispersi terbuka**, ±40,3 juta per bulan.
- Kas 500 juta / 1,27 miliar / 500 juta. Rekening koran terpakai 431 juta (Jan), lunas (Feb), 1,26 miliar dari plafon 1,5 miliar (Mar: dividen 400 juta, capex mesin giling, piutang naik).
- Tarif pool mengikuti jam mesin diisi untuk listrik, air, dan pemeliharaan mesin.
- Neraca pembuka seimbang; saldo laba pembuka adalah penyeimbang. `tb_awal.csv` dibangkitkan dari angka yang sama dengan `saldo_awal.csv`.

Pembangkit: `skenario_prd18/tulis_masukan.py`. Lapis umum mengikuti struktur PRD-03 (lewat pola PRD-17) dengan besaran baru. Skrip itu juga memeriksa: tb_awal berjumlah nol, akun ada di AKUN-TB, dimensi dan anggota setiap isian benar, dan tidak ada sel engine yang diisi padahal punya pengisi lapis 3.

## Input lapis khusus
- **Dihidupkan: semua 40 baris ASUMSI L3**, termasuk yang tidak langsung mengisi engine: LITER_BATCH, TAKARAN_BATCH, KELEBIHAN_AKTIF, JAM_GILING_BATCH, ULANG_GILING_PCT, JAM_MESIN_LAIN, SETUP_JAM, SETUP_KALI, HENTI_LAIN_PCT, HARGA_PO, POTONGAN_LOT, ONGKOS_ANGKUT, SUSUT_TERIMA. Atribut teks (KELOMPOK_BAHAN, GRUP_STASIUN, BASIS_UPAH_L3) diisi di anggota dan isian.
- **Tidak dihidupkan: 9 baris AKTUAL** (SJ_AKTUAL, TERIMA_AKTUAL, PAKAI_AKTUAL, GL_MUTASI_JADI, INPUT_FISIK, BAIK_FISIK, REJECT_FISIK, PDPT_GL, KELOMPOK_GL). Semua bulan berstatus BP.
- **Engine diisi langsung** karena tidak ada pengisi lapis 3: VOL_JUAL, HARGA (harga jual tidak punya baris lapis 3), KLAIM_PCT, BASIS_PAKAI, STASIUN_PROSES, SHIFT_CADANGAN, BIAYA_SHIFT_DASAR, HC_HARIAN, LUAS_PRODUK, PORSI_BERSAMA, pool dasar dan tiga tarif pool.

## Hasil mesin dan cek
- CEK_NERACA 0 tiap bulan (sisa pembulatan Decimal ≤ 1e-17). **Tidak ada galat sama sekali, jadi tidak ada galat memo.** Hanya 3 peringatan BERIKUT di bulan terakhir (STOK_TARGET, STOK_JADI_TARGET, PITA_TARGET_UNIT).
- Semua cek dinilai YA bernilai nol, kecuali `L2.E2.CEK_KAP_UNIT` (tidak ditampilkan di workbook):
  - *Des 2026: keduanya kini 0 (penanda rute dan `KAP_BULAN_EFEKTIF`); lihat "Pengganjal dicabut". Rincian di bawah adalah keadaan lama.*
  - blending kimia: −34.525 L (Feb) dan −20.833 L (Mar). Sebabnya celah 1, bukan kapasitas sungguhan (jam mesin blending hanya 15–18% dari jam tersedia).
  - dispersi: −16.848 L (Feb). Sebabnya celah 2.
- Cek lapis khusus yang tidak nol di bulan BP: CEK_PAKAI, CEK_BIAYA_JADI, CEK_BAIK_MODEL, CEK_PENDAPATAN, CEK_OVERHEAD. Semuanya membandingkan dengan AKTUAL yang kosong; mesin menandainya "TIDAK dinilai". Juga L2.E2.CEK_PAKAI_GL dan L1.11.CEK_PENY (sama sebabnya). CEK_SUSUT_TERIMA dan CEK_KESEIMBANGAN nol karena seluruh isinya AKTUAL kosong.

## Workbook
- `model/susunan_prd18.py` memakai `susunan_e2.py` apa adanya. **Tidak ada berkas bersama yang diubah.**
- `model/uji_prd18.sh`: `p18x.xlsx`/`p18x.json`, mesin ke `/tmp/p18`. LibreOffice 3.481 rumus, 0 galat. Excel lawan mesin **3.486 dari 3.486 sel cocok**. Cek neraca 0 dan jumlah cek 0 tiap bulan.
- `model/uji_ubah_prd18.py`: **6 dari 6 kasus cocok penuh**; keenamnya menyentuh input lapis khusus (dua juga input engine, dua juga skenario lapis umum).
- Regresi `bash uji.sh` (PRD-03) di akhir: 7.800/7.800 dan 1.968/1.968 lawan mesin, 87/87 lawan kunci.
- Baris teks (kelompok bahan, golongan stasiun, basis upah, basis pakai, kelompok aset) dilebur ke rumus dan tidak bisa diubah dari Asumsi.

## Celah registry yang ditemui (registry tidak diubah)
1. **Rute stasiun.** `L2.E2.INPUT_STASIUN[p,s]` tidak mengenal rute: cat ikut "masuk" blending kimia, kimia formulasi ikut "masuk" dispersi dan let-down. Akibatnya CEK_KAP_UNIT blending negatif. Jam mesin, jam orang, energi, dan reject aman karena isiannya nol di stasiun yang tidak dilewati. Sama dengan PRD-17 celah 2. **Dicatat, tidak disembunyikan**: KAP_JAM blending tidak dinaikkan. *Des 2026: ditutup dengan penanda rute, lihat bagian "Pengganjal dicabut".*
2. **KAP_BULAN memakai jam shift dasar** (`JAM_TERSEDIA`), bukan `JAM_EFEKTIF`. Di bulan shift tambahan terbuka, CEK_KAP_UNIT stasiun penentu bisa negatif walau jam mesin tertampung (dispersi Feb). *Des 2026: ditutup di registry (`KAP_BULAN_EFEKTIF`).*
3. **REWORK_L3** berlabel "porsi batch reject dipakai ulang", tetapi `masuk_ke` REWORK_PCT mengurangi semua bahan berbasis MASUK per unit masuk, termasuk bahan aktif. Diisi sebagai porsi dari input (0,5–1%), bukan porsi dari reject.
4. **GRUP_STASIUN=GILING tidak dipakai rumus mana pun.** JAM_MESIN_GILING menulis langsung ke `s=dispersi dan penggilingan`. Kalau golongan dispersi diubah ke LAIN, dua pengisi menulis sel yang sama.
5. **Kemasan satu anggota.** KEMASAN_L dan harga "kaleng dan kemasan" satu harga untuk semua ukuran; BAURAN_UKURAN berlabel "per SKU dan ukuran" tetapi hanya per produk. Tidak ada dimensi ukuran.
6. **Harga jual** tidak punya baris lapis 3; DISKON_KANAL sama untuk semua produk di satu kanal (sesuai catatan registry).
7. `SPREAD_KG` berlabel "per liter" tetapi id-nya KG.
8. Cek pembanding aktual L3 berkatalog "Hanya bulan AKTUAL" tanpa penjaga status di rumus (sama dengan PRD-17 celah 3).

## Belum selesai
- Tanpa kunci hitung tangan. Kalau perlu back test sungguhan, penyusun terpisah menghitung KUNCI.md dari KEBIJAKAN.md.
- KEBIJAKAN.md bagian B–E masih kerangka (di luar tugas ini).
- Tanpa lembar Ringkasan, Sensitivitas, Register Node; tanpa skenario 12 bulan.
- Tanpa bulan AKTUAL, sehingga cek pembanding aktual L3 belum teruji.
- Celah 1 sampai 5 menunggu keputusan pemilik.

## Pengganjal dicabut (Des 2026)
Sumber: `kerja/RUTE-PRODUK.md` bagian 5 (butir 12) dan `kerja/PENJAGA-PEMBAGI.md` bagian 4 (tidak ada butir PRD-18). Registry, paket, mesin, dan berkas bersama `model/` tidak diubah.

**Dibenahi (1 butir, penanda saja, tanpa isian pengganjal yang dicabut):**
- RUTE butir 12 / celah 1: `L2.E2.TIDAK_LEWAT = YA` untuk 5 pasangan: tiga produk cat × blending kimia; kimia formulasi × dispersi dan penggilingan, × let-down dan tinting (`skenario_prd18/tulis_masukan.py`, daftar `TIDAK_LEWAT`). Isian lain tidak berubah: jam mesin, jam orang, energi, reject di stasiun yang tidak dilewati memang tidak pernah diisi, dan KAP_JAM blending memang tidak dinaikkan. Jadi tidak ada angka pengganjal yang dicabut. Isian 464 → 469 baris.

**Dibiarkan:** tidak ada butir PRD-18 lain di kedua daftar. RUTE butir 20 (KAP_JAM "diberi ruang") tidak menyebut PRD-18; KAP_JAM paket ini kapasitas nominal. **Dikembalikan:** tidak ada.

**Pengaruh ke angka** (mesin atas masukan lama ke `/tmp/p18_lama` lawan `keluaran/`):

| Bulan | Laba bersih sebelum | sesudah | Jumlah aset sebelum | sesudah |
|---|---|---|---|---|
| Jan | 313.045.655 | 313.045.655 | 13.814.389.155 | 13.814.389.155 |
| Feb | 553.019.915 | 553.019.915 | 17.157.217.710 | 17.157.217.710 |
| Mar | 695.877.557 | 695.877.557 | 17.285.786.603 | 17.285.786.603 |

- Sama persis (seluruh digit). Hanya 62 sel berubah, semua di blok rute/kapasitas: `TIDAK_LEWAT` 15 (kosong → YA), `LEWAT` 15 (1 → 0), `INPUT_STASIUN` 15 dan `OUTPUT_STASIUN` 15 di pasangan yang tidak dilewati (→ 0), `CEK_KAP_UNIT` blending kimia Feb −34.525 → 0 dan Mar −20.833 → 0. Tidak ada baris laporan yang bergerak karena unit semu itu dulu dikali isian nol (jam, energi, reject, borongan hanya di uji dan pengisian yang dilewati semua produk).
- `CEK_KAP_UNIT` dispersi Feb (−16.848, celah 2) sudah 0 sebelum pencabutan karena perbaikan registry `KAP_BULAN_EFEKTIF`.
- Kini semua `CEK_KAP_UNIT` nol di tiga bulan. Galat 0; tetap 3 peringatan BERIKUT. CEK_NERACA 0 tiap bulan (sisa pembulatan Decimal ≤ 1e-17).

**Bukti ulang:**
- `bash model/uji_prd18.sh`: LibreOffice 3.481 rumus, 0 galat; Excel lawan mesin **3.501 dari 3.501** cocok (sebelumnya 3.486; tambahan 15 sel penanda rute). Penanda tampil di Asumsi blok KAPASITAS DAN JAM (5 baris, lewat `susunan_e2.py` yang sudah ada) dan dirujuk 15 sel rumus. Cek neraca dan jumlah cek 0 tiap bulan.
- `python3 model/uji_ubah_prd18.py`: 6 dari 6 kasus cocok penuh (sama dengan sebelumnya).
- `model/susunan_prd18.py` dan `model/uji_ubah_prd18.py` tidak perlu diubah.

**Belum selesai / perlu berkas bersama:** tidak ada dari pencabutan ini. Celah 3–8 tetap.
