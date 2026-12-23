# CATATAN PAKET PRD-24 (data REKAAN, 3 bulan BP Jan–Mar 2027)

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya: workbook Excel sama dengan mesin hitung sel demi sel, dan uji ubah asumsi (Excel dan mesin diubah sama, lalu dibandingkan lagi). Ini bukan back test.

## Cerita bisnis rekaan
Pabrik alat kesehatan sekali pakai tanpa nama. Satuan produk box. Empat produk dan rutenya:
- sarung tangan: compounding → lini celup → inspeksi dan kemas;
- masker medis: perakitan masker → inspeksi dan kemas;
- kasa dan perban: potong dan lipat kasa → inspeksi dan kemas;
- produk steril: potong dan lipat kasa → sterilisasi (persiapan muat dan aerasi) → inspeksi dan kemas. Sterilisasi EO memakai jasa luar.

Tujuh bahan: lateks atau nitril, bahan kimia compound, non-woven, kain kasa (berkelompok FORMULA), jasa sterilisasi EO, kemasan primer, box dan karton. Energi: listrik dan gas (oven lini celup). Kanal: distributor alat kesehatan, rumah sakit dan klinik, ritel dan apotek, ekspor (tanpa PPN).
- Volume jual = permintaan × (1 − SKU tertahan izin edar). Varian produk steril baru tertahan 20% di Januari dan 10% di Februari; satu varian masker tertahan 2% sepanjang kuartal.
- Pendapatan 5,33 / 5,45 / 6,55 miliar. Laba kotor 19–21%. Laba bersih 387 / 455 / 504 juta. Margin per box positif untuk semua produk tiap bulan (masker dan kasa tipis).
- Lini celup stasiun penentu. Januari utilisasi 72,4% < normal 85%: beban kapasitas menganggur ±65,8 juta. Februari 105,5% (stok dibangun untuk Maret): satu shift cadangan lini celup terbuka (79,9 juta). Maret 97,3%.
- Sterilisasi EO: 15 juta per siklus + angkut 0,5 juta, 60 box per palet × 20 palet per siklus → ±12,9 ribu per box steril.
- Kas 1,87 / 1,47 miliar, lalu Maret turun ke kas minimum 700 juta (THR, dividen 500 juta, capex ruang aerasi, piutang naik). Rekening koran terpakai ±720 juta.
- Tarif pool mengikuti jam mesin diisi untuk listrik, air, dan pemeliharaan mesin.
- Neraca pembuka seimbang; saldo laba pembuka penyeimbang. `tb_awal.csv` dibangkitkan dari angka yang sama dengan `saldo_awal.csv` (jumlah nol).

Pembangkit: `skenario_prd24/tulis_masukan.py`. Lapis umum mengikuti struktur PRD-03/PRD-22 dengan besaran baru.

## Input lapis khusus
- **Dihidupkan: semua 40 baris ASUMSI L3.** Atribut anggota: `KELOMPOK_BAHAN` (m), `BASIS_UPAH_L3` (s).
- **Tidak dihidupkan:** 18 baris AKTUAL (surat jalan, diterima, pemakaian, jam jalan dan henti, box rilis dan gudang, pcs hasil lini, reject B, sampel QC, musnah, dikemas, mutasi GL barang jadi, fisik input/baik/reject, penjualan GL, kelompok GL). Semua bulan BP.
- Sengaja kosong secara bisnis: grade B produk steril (reject dimusnahkan), hari karantina masker dan kasa, harga untuk pasangan produk–kanal yang tidak dilayani.
- **Engine diisi langsung** karena tidak ada pengisi lapis 3: KLAIM_PCT (sarung tangan ke rumah sakit), BASIS_PAKAI, LUAS_PRODUK, SHIFT_CADANGAN, BIAYA_SHIFT_DASAR, HC_HARIAN, PORSI_BERSAMA, pool dasar dan tarif. STASIUN_PROSES tidak perlu (tidak ada bahan berbasis PROSES). Blok engine opsional (cukai, garansi, royalti, NRV, usang, pengembangan, PPnBM, impor USD) tidak dihidupkan; registry L3 tidak menautkannya.

## Hasil mesin dan cek
- Cek neraca 0 tiap bulan (sisa Decimal ≤ 1e-17). **Tidak ada galat, termasuk galat memo.** Hanya 3 peringatan BERIKUT di bulan terakhir.
- Cek engine yang dinilai: CEK_KAP, CEK_JAM_ORANG, CEK_MUTASI_BAHAN, CEK_ALOKASI, CEK_UPAH_UTUH, CEK_MUTASI_JADI, L1.9.CEK_HC = 0.
- Pengecualian: `L2.E2.CEK_KAP_UNIT` negatif di lini celup, perakitan masker, potong dan lipat kasa, sterilisasi, dan compounding (celah 2).
- Cek L3 bernilai nol: CEK_SUSUT_TERIMA, CEK_RILIS_GUDANG, CEK_PCS_BATCH, CEK_KESEIMBANGAN. Tidak nol: CEK_PAKAI, CEK_JAM_LINI, CEK_BIAYA_JADI, CEK_BAIK_MODEL, CEK_PENDAPATAN, CEK_OVERHEAD (juga L2.E2.CEK_PAKAI_GL dan L1.11.CEK_PENY). Semuanya merujuk baris AKTUAL yang kosong; mesin menandainya "TIDAK dinilai, merujuk AKTUAL".

## Celah registry yang ditemui (registry tidak diubah)
1. **`SIKLUS_PER_BOX` membagi nol tanpa penjaga dan masuk ke laporan.** Rumusnya 1 / (BOX_PER_PALET[p] × PALET_PER_SIKLUS) untuk semua p, padahal catatannya "hanya produk steril". Hasil ini masuk ke `RESEP[p, m=jasa sterilisasi EO]`.
   - Bukti: dengan box per palet diisi hanya untuk produk steril, mesin GALAT pada SIKLUS_PER_BOX untuk tiga produk lain, lalu merambat ke laporan (519 sel GALAT, CEK_NERACA GALAT).
   - **Diakali dengan isian dan dicatat di sini:** BOX_PER_PALET produk tidak steril = 10^12, sehingga ±7,75e-7 rupiah per box. Nilai ini tampil di Asumsi.
   - Usul: `JIKA(BOX_PER_PALET[p], …, NOL)`.
2. Engine E2: `INPUT_STASIUN[p,s]` tidak mengenal rute (sama dengan PRD-17/21/22). Semua produk "masuk" semua stasiun. Akibatnya:
   - `CEK_KAP_UNIT` negatif;
   - **memo L3 `OUTPUT_JAM_LINI` dan `OUTPUT_JAM_MASKER` salah makna:** pembilangnya output semua produk di stasiun itu. Hasilnya ±305–318 dan ±254 box per jam, padahal standar lini 120 dan 110.
   - Biaya tetap benar karena isian dijaga: jam mesin, jam orang, energi, dan reject diisi hanya pada stasiun rute, dan borongan hanya di inspeksi dan kemas.
3. Jasa sterilisasi EO lewat persediaan bahan (sesuai catatan registry): ikut DPO bahan dan PPN masukan; hari stok 0. Celah PRD-22 (HARGA_RATA bagi nol bila bahan tanpa stok awal dan tanpa pembelian) tetap ada. Di skenario ini aman karena EO dibeli tiap bulan. Kandidat naik lapis yang sudah ditulis registry: jalur jasa luar di engine.
4. `CEK_KAP_UNIT` dan `KAP_JAM_L3` tidak menghitung shift cadangan. Di Februari lini celup tetap tampak lewat kapasitas unit walau shift tambahan sudah dibayar.
5. Cek pembanding aktual L3 berkatalog "Hanya bulan AKTUAL", tetapi rumusnya tidak menjaga status (sama dengan PRD-17/22). `CEK_JAM_LINI` bahkan tanpa catatan "Hanya bulan AKTUAL".
6. `KELOMPOK_GL` adalah atribut dimensi n (akun GL), AKTUAL; tidak diisi.

## Workbook
- `model/susunan_prd24.py` memakai `susunan_e2.py` apa adanya. **Tidak ada berkas bersama yang diubah.** Penghapusan barang jadi (HAPUS_PCT → PENGHAPUSAN_PCT) disisipkan di blok STOK seperti PRD-03.
- `model/uji_prd24.sh` menghasilkan `p24x.xlsx`/`p24x.json`; mesin ke `/tmp/p24`.
  - LibreOffice: 0 galat dari 3411 rumus.
  - Excel lawan mesin: 3258 dari 3258 sel cocok.
  - Lembar Cek: neraca 0 dan semua baris cek 0 tiap bulan; jumlah cek 0.
- `model/uji_ubah_prd24.py`: 6 kasus. Semuanya menyentuh input lapis khusus (permintaan dan izin, sterilisasi dan kemasan, lini celup, harga bahan, stok dan mutu); satu kasus juga engine (shift cadangan) dan skenario upah. **6 dari 6 cocok penuh** (3258/3258).
- Regresi `bash uji.sh` sesudahnya: 7800/7800, 1968/1968, kunci 87/87.
- Tidak ditampilkan: semua baris AKTUAL, cek pembanding aktual L3, OVH_GL. Kelompok bahan, basis upah, dan basis pakai dilebur ke rumus.

## Pengganjal dicabut (Des 2026)
Dasar: `kerja/PENJAGA-PEMBAGI.md` bagian 4 (butir 11) dan `kerja/RUTE-PRODUK.md` bagian 5 (butir 16); BP-SKEMA §13–§14. Registry, paket, dan mesin tidak diubah. Hanya `skenario_prd24/tulis_masukan.py` yang diubah, lalu masukan dan keluaran dibangkitkan ulang. Status tetap usulan, data tetap REKAAN.

**Dicabut (2 butir):**
1. `BOX_PER_PALET` = 10^12 untuk sarung tangan, masker, dan kasa (PENJAGA no. 11; celah 1). Tiga baris isian dihapus; hanya produk steril yang diisi (60). `SIKLUS_PER_BOX` kini dijaga registry dan bernilai 0 tepat untuk tiga produk itu (dulu 5e-14 siklus per box, ±7,75e-7 rupiah per box).
2. Rute (RUTE no. 16; celah 2). 14 penanda `L2.E2.TIDAK_LEWAT[p,s] = YA` (engine tanpa pengisi lapis 3), diturunkan dari pasangan tanpa jam mesin di `JM`: sarung tangan tidak lewat perakitan masker, potong dan lipat kasa, sterilisasi; masker hanya lewat perakitan masker dan inspeksi; kasa hanya lewat potong dan lipat kasa dan inspeksi; produk steril tidak lewat compounding, lini celup, perakitan masker. Tidak ada isian angka yang perlu dicabut: jam, energi, dan reject sejak awal hanya diisi di stasiun rute.

**Dibiarkan (1 hal):**
- Borongan tetap hanya di inspeksi dan kemas (`BASIS_UPAH_L3` dan `TARIF_BORONG_L3` tidak diubah). Daftar RUTE no. 16 menyebutnya sebagai gejala, tetapi tidak menyebut stasiun lain yang semestinya borongan. Semua produk memang lewat inspeksi dan kemas, jadi tarif di sana tidak pernah membayar arus semu. Memindah borongan ke stasiun lain (mis. perakitan masker atau potong dan lipat kasa, kini basis JAM) adalah keputusan basis upah oleh pemilik.

**Dikembalikan:** tidak ada. Sesudah pencabutan: CEK_NERACA 0 tiap bulan (tepat 0; dulu sisa Decimal 1e-17), tidak ada galat, dan tetap hanya 3 peringatan "BERIKUT".

**Pengaruh ke angka** (pembanding: masukan lama dijalankan ke `/tmp/p24c/lama`; rute saja tanpa butir 1 ke `/tmp/p24c/rute`):

| Bulan | Laba bersih lama | Laba bersih baru | Selisih | Total aset lama | Total aset baru | Selisih |
|---|---|---|---|---|---|---|
| Jan | 386.658.422,61 | 386.658.422,67 | +0,06 | 20.153.630.866,54 | 20.153.630.866,49 | −0,05 |
| Feb | 454.614.453,39 | 454.614.453,48 | +0,09 | 22.497.332.155,97 | 22.497.332.155,99 | +0,01 |
| Mar | 504.250.173,38 | 504.250.173,50 | +0,12 | 21.724.747.978,74 | 21.724.747.978,63 | −0,10 |

- Semua selisih laporan di bawah satu rupiah dan seluruhnya dari butir 1: pembelian jasa EO turun 0,13 / 0,16 / 0,15 rupiah (siklus semu tiga produk hilang). Akibatnya HPP, persediaan, PPN masukan, utang bahan, PPh, dan kas ikut bergeser pecahan rupiah. Aset bisa turun walau laba naik karena persediaan dan kas (PPN, PPh) juga turun.
- **Rute saja:** semua baris laporan identik dengan yang lama. Yang berubah hanya:
  - `CEK_KAP_UNIT` lini celup, perakitan masker, potong dan lipat kasa, dan sterilisasi menjadi 0 di ketiga bulan; compounding Februari juga 0 (dulu −14,9 ribu sampai −189 ribu box). Lini celup Februari kini juga 0 karena `KAP_BULAN_EFEKTIF` menghitung shift cadangan (celah 4 untuk `CEK_KAP_UNIT` tertutup; `KAP_JAM_L3` tetap);
  - memo `OUTPUT_JAM_LINI` kini 115,2 box per jam tiap bulan (dulu 304–318) dan `OUTPUT_JAM_MASKER` 107,8 (dulu 254–256). Keduanya sama dengan kapasitas standar × (1 − reject stasiun): 120 × 0,96 dan 110 × 0,98. Makna memo kini benar;
  - 42 sel arus semu `INPUT_STASIUN`/`OUTPUT_STASIUN` per bulan menjadi 0.

**Bukti workbook sesudah pencabutan:**
- `bash model/uji_prd24.sh`: 3.363 rumus, 0 galat. Excel lawan mesin **3.246 dari 3.246** sel cocok. Neraca: cek 0 pembuka dan tiap bulan. Lembar Cek: semua baris 0 tiap bulan, jumlah cek 0.
- Hitungan turun dari 3.411 rumus dan 3.258 sel karena baris yang kini nol untuk tiga produk tidak steril tidak ditampilkan pembangkit (`SIKLUS_PER_BOX`, `STERIL_U`, `BOX_PER_PALET`, serta `PAKAI_STD`, `PAKAI`, `BIAYA_BAHAN` jasa EO). 14 baris penanda rute tampil di Asumsi ("Tidak melewati stasiun (YA)") lewat `susunan_e2.py`. Pembanding workbook lama dibangun ulang dari masukan lama: 3.411 rumus, 3.258/3.258 cocok.
- `python3 model/uji_ubah_prd24.py`: **6 dari 6 kasus** cocok penuh (3.246/3.246).
- `susunan_prd24.py`: hanya dua kalimat lembar Catatan diperbarui (box per palet dan rute). `uji_ubah_prd24.py` tidak diubah.

**Bagian lama yang kini usang:** kalimat "diakali dengan isian" di celah 1; akibat celah 2 (`CEK_KAP_UNIT` negatif dan memo `OUTPUT_JAM_*` salah makna); pengecualian `CEK_KAP_UNIT` di "Hasil mesin dan cek"; hitungan 3.411 rumus dan 3.258 sel; celah 4 sejauh menyangkut `CEK_KAP_UNIT`. Celah 1 dan 2 tertutup untuk paket ini lewat BP-SKEMA §13–§14.

## Belum selesai
- Tanpa kunci hitung tangan. Kalau perlu back test sungguhan, penyusun terpisah menghitung KUNCI.md dari KEBIJAKAN.md.
- KEBIJAKAN.md bagian B–E masih kerangka (di luar tugas ini).
- Tanpa lembar Ringkasan, Sensitivitas, Register Node; tanpa skenario 12 bulan.
- Tanpa bulan AKTUAL, sehingga cek pembanding aktual L3 belum teruji.
- Celah 1 dan 2 tertutup lewat BP-SKEMA §13–§14 dan pencabutan Des 2026. Celah 3, 5, 6 dan `KAP_JAM_L3` tanpa shift cadangan (celah 4) tetap.
- `DAFTAR-INPUT.csv` belum memuat `L2.E2.TIDAK_LEWAT`; berkas itu dibangkitkan `alat/siapkan_backtest.py` (di luar lingkup).
- Basis upah borongan hanya di inspeksi dan kemas: keputusan pemilik.
