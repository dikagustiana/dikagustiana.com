# CATATAN PAKET PRD-61 (data REKAAN, 3 bulan BP Jan–Mar 2027)

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya: workbook Excel sama dengan mesin hitung sel demi sel, dan uji ubah asumsi (Excel dan mesin diubah sama, lalu dibandingkan lagi). Ini bukan back test.

## Cerita bisnis rekaan
Pabrik perakitan kendaraan bermotor tanpa nama. Ada dua produk:
- **unit rakitan**: satu kit terurai impor, satu set komponen lokal, dan 14 liter cat per unit. Prosesnya press dan las, lalu cat, lalu rakit dan uji akhir.
- **suku cadang purna jual**: dibeli jadi, lalu dijual kembali lewat dealer tanpa melewati pusat kerja.

Kanal penjualan: dealer resmi dan penjualan armada.
- Kit: nilai pabean 7.500 USD dan bea masuk 10%. Kurs 16.200 / 16.350 / 16.300; kurs catat 16.100, sehingga memo selisih kurs 270 / 791 / 514 juta.
- Unit terjual 270 / 330 / 360. Harga daftar dealer 198 juta, naik ke 201 juta di Maret. Insentif dealer 4–5%, armada 6%. PPnBM 15% atas unit, disetor 30 hari.
- Garansi 1,5 juta per unit, ditambah recall 0,4% × 8 juta. Pemakaian provisi 8% per bulan.
- Pendapatan 55,1 / 67,0 / 74,3 miliar. Laba kotor 13,8% / 14,5% / 12,6%. Laba bersih 3,61 / 5,13 / 4,82 miliar.
- Margin per unit rakitan 28,4 / 28,8 / 25,2 juta. Margin per suku cadang 76 / 73 / 70 ribu.
- Lini rakit adalah pusat kerja penentu.
  - Januari: utilisasi 74,8%, di bawah normal 85%. Beban kapasitas menganggur 343 juta.
  - Februari: utilisasi 100,1%. Maret: 109,8% (hari kerja turun karena hari raya). Satu shift cadangan terbuka di kedua bulan, 180 juta per shift.
- Kas 43,5 / 38,6 / 19,3 miliar, di atas kas minimum 10 miliar. Maret turun karena THR, dividen 8 miliar, dan modal kerja naik. Rekening koran tidak terpakai.
- Tarif pool yang mengikuti jam mesin diisi untuk listrik, air, dan pemeliharaan mesin.
- Neraca pembuka seimbang dengan saldo laba pembuka sebagai penyeimbang. `tb_awal.csv` berjumlah nol dan dibangkitkan dari angka yang sama dengan `saldo_awal.csv`.

Pembangkit: `skenario_prd61/tulis_masukan.py`. Lapis umum mengikuti struktur PRD-03/PRD-24 dengan besaran baru.

## Input lapis khusus
- **Dihidupkan: 47 dari 48 baris ASUMSI L3.** `PORSI_BERSAMA_PABRIK` terisi 1, tetapi workbook memakai SATUKAN engine, sehingga barisnya tidak tampil.
- **Tidak dihidupkan:**
  - `PORSI_INTERNAL_PC` (celah 1).
  - 7 baris AKTUAL (unit kirim, pendapatan GL, stok fisik, klaim garansi GL, bea dokumen, nilai terpulihkan perkakas, kurs GL). Semua bulan berstatus BP.
- **Engine diisi langsung** karena tidak ada pengisi lapis 3:
  - kapasitas dan upah: SHIFT_CADANGAN, BIAYA_SHIFT_DASAR (lini rakit), BASIS_UPAH (cat = JAM), HC_HARIAN;
  - retur: HARI_LIAB_RETUR, HAK_KEMBALI_PCT;
  - overhead: LUAS_PRODUK, POOL_AIR_DASAR, POOL_RT_PABRIK_DASAR, tiga tarif pool, POOL_VAR_PCT.
- Blok engine yang **dihidupkan paket ini**: garansi dan recall, rabat dan retur terutang (termasuk hak pengembalian), PPnBM, cadangan persediaan usang, harga bahan USD, rework, penghapusan.
- Blok yang tidak dihidupkan (registry L3 tidak menautkannya): cukai, PPN hasil tembakau, NRV, royalti, pengembangan.

## Hasil mesin dan cek
- Cek neraca 0 tiap bulan (sisa Decimal ≤ 1e-16). **Tidak ada galat, termasuk galat memo.** Hanya 3 peringatan BERIKUT di bulan terakhir.
- Cek engine yang dinilai bernilai 0: CEK_KAP, CEK_JAM_ORANG, CEK_MUTASI_BAHAN, CEK_UPAH_UTUH, L1.9.CEK_HC, CEK_ROU_TUJUAN, CEK_TERPETAKAN.
- Pengecualian: `L2.E2.CEK_KAP_UNIT` negatif di ketiga pusat kerja. Ini celah yang sudah dikenal: rute tidak dikenali, dan suku cadang (±11–16 ribu per bulan) ikut dihitung sebagai unit masuk semua pusat kerja.
- Cek L3 semuanya merujuk baris AKTUAL yang kosong; mesin menandainya "TIDAK dinilai".

## Celah registry yang ditemui (registry tidak diubah)
Semua di bawah ini celah **baru**.
1. **`PORSI_INTERNAL_PC` (penjualan ke pihak berelasi dalam grup) masuk ke `L2.E2.PORSI_INTERNAL`.** Engine membacanya sebagai penjualan antar-engine dalam paket, lalu mengeliminasinya.
   - Bukti: dengan porsi armada 30%, pendapatan turun 2,14 / 2,68 / 2,68 miliar dan beban pokok turun dengan jumlah persis sama, sehingga laba kotor tetap.
   - Akibat lain: piutang armada turun 30%, dan PPnBM tidak dipungut atas porsi itu. Penjualan ke pihak berelasi di luar entitas bukan eliminasi.
   - Penanganan: input dibiarkan kosong.
2. **Satuan campur di basis lapis umum dan engine.** Unit kendaraan dan suku cadang dijumlah sebagai "unit".
   - `L1.8.KIRIM_UNIT` per kanal dikalikan `IF_VOL_JUAL`. Di kanal dealer, 11.230 unit di Januari hampir semuanya suku cadang. Karena itu ongkos kirim hanya diisi untuk armada.
   - Pool mutu dan uji tipe berbasis VOL_OUTPUT. Di Januari, suku cadang menyerap 258 juta dari 265 juta, padahal suku cadang tidak diuji tipe. Biaya per suku cadang naik dan biaya per unit rakitan turun.
3. **`FSLI_20` dan `CEK_PERKAKAS_TERPULIH` tanpa penjaga status.**
   - Dengan `TERPULIH_AKT` kosong, memo penurunan nilai perkakas = seluruh nilai buku register: 59,5 miliar di Januari.
   - Akibatnya, memo bulan BP menyiratkan seluruh aset turun nilai. Masuk keluarga celah "cek pembanding aktual tidak dijaga status bulan", tetapi `FSLI_20` adalah baris peta pos, bukan CEK.
4. Peta pos perkakas (`FSLI_12` sampai `FSLI_14`, `PERKAKAS_PENY_UNIT`) memakai seluruh register aset dan penyusutan pabrik. Hasilnya hanya batas atas; registry sendiri sudah mencatatnya.

Celah yang sudah dikenal, hanya dirujuk: `CEK_KAP_UNIT` tidak mengenal rute dan shift tambahan (E2); cek pembanding aktual tidak dijaga status bulan.

## Workbook
- `model/susunan_prd61.py` memakai `susunan_e2.py` dan `susunan_umum_tambah.lengkapi` (untuk aset dan liabilitas operasi lain).
- **Berkas bersama yang diubah:** `model/susunan_e2.py`. Hanya **ditambah di akhir** satu bagian blok opsional: `BEBAN_POKOK_OPSI`, `PERSEDIAAN_OPSI`, `ASET_LANCAR_LAIN`, `LIAB_LAIN`, dan `OPSI`.
  - Isinya: garansi dan recall, rabat dan retur terutang, PPnBM, cadangan usang, harga USD, serta cek REKON (pendapatan, beban pokok, persediaan, aset/liabilitas operasi lain lawan ekspor engine) dan cek mutasi provisi garansi.
  - Nama lama tidak berubah, sehingga paket E2 lain tidak tersentuh. Bukti: PRD-24 tetap 3258/3258.
- `model/uji_prd61.sh` menghasilkan `p61x.xlsx`/`p61x.json`; mesin ke `/tmp/p61`.
  - LibreOffice: 0 galat dari 2320 rumus.
  - Excel lawan mesin: **1941 dari 1941 sel cocok**.
  - Lembar Cek: neraca 0 dan semua baris cek 0 tiap bulan; jumlah cek 0.
- `model/uji_ubah_prd61.py`: 6 kasus. Semuanya menyentuh input lapis khusus (penjualan, kit dan kurs, PPnBM dan garansi, pusat kerja, bahan dan stok, overhead). Dua kasus juga mengubah engine dan skenario upah. **6 dari 6 cocok penuh** (1941/1941).
- Regresi `bash uji.sh` sesudahnya: 7800/7800, 1968/1968, kunci 87/87. Regresi PRD-24: 3258/3258.
- Tidak ditampilkan: baris AKTUAL, cek pembanding aktual L3, dan `PORSI_BERSAMA_PABRIK`.

## Pengganjal dicabut (Des 2026)
Sumber: `kerja/PENJAGA-PEMBAGI.md` bagian 4 (tidak ada butir PRD-61), `kerja/RUTE-PRODUK.md` bagian 5 no. 19 ("arus semu di stasiun, tidak ada pengganjal tertulis, sel 3, tandai rute bila perlu"), dan catatan paket ini. Registry, paket, mesin, dan berkas bersama `model/` tidak diubah. Kalimat lama di "Hasil mesin dan cek" tentang `L2.E2.CEK_KAP_UNIT` negatif menggambarkan keadaan sebelum pencabutan.
- **Dicabut (1): arus semu suku cadang di ketiga pusat kerja.** Suku cadang purna jual dibeli jadi, tetapi tanpa penanda rute unitnya masuk press dan las, cat, serta rakit dan uji akhir (tanpa jam mesin, jam orang, reject, atau energi). Kini `L2.E2.TIDAK_LEWAT[p=suku cadang purna jual, s=ketiga pusat kerja] = YA` (3 baris isian, diisi langsung di engine karena tidak ada pengisi lapis 3; `skenario_prd61/tulis_masukan.py`, bagian kapasitas dan jam). Tidak ada penempatan yang dipaksa untuk dikembalikan: basis upah cat JAM adalah pilihan cerita (pembantu cat per jam), press dan rakit tanpa borongan, jam dan energi suku cadang memang tidak pernah diisi.
- **Dibiarkan (0 butir pengganjal).** Bukan rute, tetap seperti semula: ongkos kirim hanya armada dan pool mutu berbasis `VOL_OUTPUT` (celah 2, satuan campur; perlu perubahan registry), `PORSI_INTERNAL_PC` kosong (celah 1), `LUAS_PRODUK` suku cadang 3.000 (luas simpan nyata, bukan pembagi).
- **Dikembalikan (0).**
- **Pengaruh** (mesin atas masukan lama di `/tmp/cabut61/lama` lawan `keluaran/`): 45 sel berubah, semuanya blok rute suku cadang (`TIDAK_LEWAT` kosong → YA, `LEWAT` 1 → 0, `INPUT_STASIUN`/`OUTPUT_STASIUN` 10.728 / 15.733 / 11.020 → 0 per pusat kerja) dan `CEK_KAP_UNIT` ketiga pusat kerja (−10,5 s.d. −15,7 ribu unit → 0). Celah lama "`CEK_KAP_UNIT` negatif karena rute tidak dikenali" tertutup untuk paket ini. `INPUT_UNIT` suku cadang tetap (tanpa reject).

| Bulan | Laba bersih lama = baru | Jumlah aset lama = baru |
|---|---|---|
| Jan | 3.609.269.233 | 259.834.705.670 |
| Feb | 5.128.767.101 | 296.970.374.130 |
| Mar | 4.823.037.783 | 268.007.884.375 |

  Sama persis. Cek neraca 0 tiap bulan (sisa ≤ 1e-16); `galat.csv` tetap 3 peringatan BERIKUT, tidak ada galat di baris laporan.
- **Workbook:** `susunan_prd61.py` dan `uji_ubah_prd61.py` tidak diubah (penanda tampil di Asumsi lewat `susunan_e2.TEKS_HIDUP`, baris 81–83). `bash model/uji_prd61.sh`: 0 galat dari 2.320 rumus, Excel lawan mesin **1.950 dari 1.950** (naik 9 sel: penanda rute 3 × 3 bulan), lembar Cek semua baris 0 tiap bulan, cek neraca dan jumlah cek 0. `python3 model/uji_ubah_prd61.py`: 6 dari 6 cocok penuh (1.950/1.950).
- Catatan: `DAFTAR-INPUT.csv` paket ini dibuat sebelum rute produk dan belum memuat `L2.E2.TIDAK_LEWAT`; pembaruannya (`alat/siapkan_backtest.py`) di luar paket kerja ini. `tulis_masukan.py` PRD-61 tidak membaca DAFTAR-INPUT, jadi tidak perlu perubahan lain.

## Belum selesai
- Tanpa kunci hitung tangan. Kalau perlu back test sungguhan, penyusun terpisah menghitung KUNCI.md dari KEBIJAKAN.md.
- KEBIJAKAN.md bagian B–E masih kerangka (di luar tugas ini).
- Tanpa lembar Ringkasan, Sensitivitas, Register Node; tanpa skenario 12 bulan.
- Tanpa bulan AKTUAL, sehingga cek pembanding aktual L3 belum teruji.
- Blok E2 opsional yang belum disusun di workbook: cukai, PPN hasil tembakau, NRV, royalti, pengembangan, porsi internal.
- Celah 1–3 belum diperbaiki di registry/engine.
