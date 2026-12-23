# CATATAN PAKET PRD-14 (engine E3, data REKAAN)

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya hanya dua: workbook Excel lawan mesin hitung, dan uji ubah asumsi. Semua angka di sini usulan rekaan, bukan angka yang disetujui.

## Cerita bisnis rekaan
Pabrik semen terpadu dengan unit bata ringan dan mortar. Ada empat produk:
- semen kantong 50 kg dan semen curah (ton);
- bata ringan AAC (m3);
- mortar instan sak 40 kg (ton).

Ada tiga kanal: toko bangunan dan distributor, proyek dan kontraktor, dan pabrik beton.

Alir tahap tiap produk:
- **Semen:** penggilingan bahan baku → kiln → penggilingan semen → pengantongan atau curah.
- **Bata ringan:** pencetakan → autoklaf.
- **Mortar:** pencampuran.

Batu kapur ditambang sendiri. Klinker sebagian dibeli (8% dari kebutuhan, 15% di Maret).

Per bulan:
- **Januari:** musim hujan, penjualan sedang. Tahap penentu adalah kiln, dengan utilisasi 85,9%.
- **Februari:** bulan pendek dan sepi. Tahap penentu adalah pencetakan bata ringan, dengan utilisasi 77,7% (di bawah kapasitas normal 85%). Akibatnya **kapasitas menganggur Rp 94,3 jt**.
- **Maret:** ramai. Jam kiln per ton naik karena umpan basah, nilai kalor batubara turun (5,2 → 4,9 jt kkal/t), dan harga batubara naik (1,25 → 1,32 jt). Pengantongan mencapai 106% jam shift dasar, sehingga **1 shift tambahan (Rp 47,3 jt)** terbuka. Ada dividen Rp 2,5 M.

Angka per bulan:
- pendapatan Rp 20,14 / 13,08 / 24,12 M;
- laba kotor 33,3 / 34,6 / 36,7%;
- laba bersih Rp 3,76 / 2,49 / 4,62 M;
- kas akhir Rp 10,2 / 15,8 / 11,1 M. Rekening koran pembuka Rp 2 M lunas di Januari.

Lapis umum disalin dari masukan PRD-01:
- anggota aset dan sewa dinamai ulang (kiln dan penggilingan, mesin cetak bata ringan baru, truk curah, gudang semen sewaan);
- besarannya disesuaikan;
- baris berkanal ditulis ulang;
- saldo laba pembuka menjadi penyeimbang.

Pembangkitnya `skenario_prd14/tulis_masukan.py`. Skrip itu juga memeriksa:
- tb_awal berjumlah nol dan selaras dengan saldo_awal;
- dimensi dan anggota benar, dan anggota lapis 3 sama dengan registry;
- tidak ada sel engine yang diisi padahal punya pengisi lapis 3;
- semua 48 ASUMSI lapis 3 terisi.

## Input lapis khusus
**Dihidupkan: 48 dari 48 ASUMSI.**
- Empat di antaranya berubah per bulan: JAM_KILN, PORSI_KLINKER_BELI, NILAI_KALOR, dan HARGA_BATUBARA. Ditambah HARGA_KLINKER_BELI dan HARGA_IKUTAN_L3.
- Beberapa baris diisi **nilai netral** untuk produk yang tidak melewati tahapnya (lihat celah 1–3). Nilai itu bukan asumsi bisnis:
  - REND_KLINKER_FISIK = 1 untuk bata ringan dan mortar;
  - LOSS_FINISH dan REND_PACK = 1 untuk bata ringan dan mortar;
  - LOSS_MORTAR = 1 untuk semen dan bata ringan;
  - REND_PCT autoklaf = 1 di sel engine, untuk selain bata ringan.

**Tidak dihidupkan: 14 AKTUAL**, karena semua bulan berstatus BP. Contohnya TERIMA_AKTUAL, DIGALI_AKTUAL, KLINKER_*_AKTUAL, SAK_AKTUAL, OPNAME_AKTUAL, dan PINDAH_GL.

**Diisi di sel engine karena tidak punya baris lapis 3:**
- harga jual, diskon, klaim, dan retur;
- lini, shift, jam shift, basis upah, KAP_JAM, shift cadangan dan biayanya;
- HENTI_PCT tahap selain kiln, penggilingan bahan baku, dan penggilingan semen;
- jam mesin pengantongan dan pencampuran;
- listrik kiln, pengantongan, pencetakan, autoklaf, dan pencampuran;
- HARI_WIP dan LUAS_PRODUK;
- pool dasar, tiga tarif pool per jam mesin, dan porsi variabel pool;
- ORANG_PER_LINI dan HC_HARIAN.

TARIF_BORONG sengaja kosong (celah 3).

## Hasil mesin dan galat memo
- CEK_NERACA mendekati nol di ketiga bulan. Sisanya residu presisi mesin, paling besar 3e-17 rupiah. Di workbook nilainya tepat 0.
- **Tidak ada galat.** Yang muncul hanya 4 peringatan "BERIKUT di bulan terakhir".
- CEK yang dinilai YA bernilai 0, **kecuali L2.E3.CEK_KAP_UNIT**. Nilainya negatif di kiln, pencetakan, autoklaf, dan pencampuran, di ketiga bulan. Penyebabnya bukan kelebihan beban: arus produk yang tidak melewati tahap itu ikut terhitung (celah 3). Kalau dihitung hanya dengan produk yang benar-benar lewat, input setiap tahap di bawah KAP_BULAN di semua bulan. Yang bernilai 0 termasuk CEK_HC, CEK_JAM_ORANG, CEK_KAP, CEK_REND, dan CEK_KREDIT_IKUTAN.
- CEK yang merujuk AKTUAL tidak nol di bulan BP, dan memang tidak dinilai:
  - lapis 3: semua 10 CEK;
  - engine: CEK_MASSA, CEK_SUSUT_UKUR, CEK_MASSA_RANTAI, CEK_PAKAI_GL;
  - lapis 1: L1.11.CEK_PENY.

## Bukti workbook (`model/susunan_prd14.py`, `uji_prd14.sh`, `uji_ubah_prd14.py`)
- LibreOffice menghitung ulang 3.203 rumus dengan 0 galat.
- Excel lawan mesin: **3.081 dari 3.081 sel cocok**.
- Di workbook, cek neraca 0 (pembuka dan tiap bulan) dan semua baris cek 0 di setiap bulan. Jumlah cek = 0.
- Uji ubah asumsi: **8 dari 8 kasus cocok penuh**. Tujuh kasus menyentuh input lapis khusus.
- Regresi `uji_prd01.sh` tetap cocok: 2.091 dari 2.091 sel lawan mesin, dan 87 dari 87 lawan kunci.
- `susunan_e3.py` dan berkas bersama lain dipakai apa adanya. Tidak ada yang diubah.

## Celah registry yang ditemui (registry dan mesin tidak diubah)
1. **Rendemen kosong.** Catatan L2.E3.REND_PCT berbunyi "kosong = tahap tidak dilalui, rendemen penuh". Tetapi mesin (dan K-04) menghitung kosong sebagai 0, sehingga INPUT_STASIUN membagi nol di semua produk. Pengisi lapis 3 juga ikut bermasalah:
   - REND_KILN = REND_KLINKER_FISIK / (…) bernilai 0 untuk produk tanpa klinker;
   - LOSS_FINISH, REND_PACK, dan LOSS_MORTAR yang kosong meneruskan kosong.

   Akibatnya semua tahap yang tidak dilalui harus diisi 1.
2. **Label tertukar.** LOSS_FINISH dan LOSS_MORTAR berlabel susut, tetapi `masuk_ke` langsung REND_PCT, padahal LOSS_RAW lewat REND_RAW = 1 − LOSS_RAW. Di sini keduanya diisi rendemen (0,99 dan 0,985). Kalau diisi susut, rendemennya akan menjadi 1%.
3. **E3 tidak punya rute per produk.** Produk yang tidak melewati suatu tahap tetap mengalir di INPUT_STASIUN dan OUTPUT_STASIUN tahap itu. Ada tiga akibat:
   - CEK_KAP_UNIT negatif (lihat di atas);
   - CEK_MASSA dan CEK_MASSA_RANTAI ikut memuat arus semu;
   - upah BORONG akan membayar output semu, misalnya bata ringan dan mortar di pengantongan.

   Karena itu pengantongan memakai basis JAM.
4. **KANTONG_TON = 1 / ISI_SAK untuk semua p.** Semen curah dan bata ringan tidak berkantong, tetapi ISI_SAK kosong berarti bagi nol. Di sini dipakai satu segel muatan per 30 t untuk curah dan satu bungkus palet per 2 m3 untuk bata ringan, dengan harga kantong yang sama. CEK_SAK juga dinilai untuk curah dan bata ringan. ISI_SAK[mortar] dan ISI_SAK_MORTAR adalah dua isian untuk besaran yang sama.
5. **Semen untuk bata ringan dan mortar dimodelkan sebagai bahan beli** (HARGA_SEMEN_BATA). Tidak ada transfer internal dari semen produksi sendiri. Mortar memakai SEMEN_M3 dan PASIR_M3, yang berlabel per m3.
6. **Biaya tambang sendiri** (BIAYA_QUARRY) masuk sebagai harga beli bahan. Akibatnya biaya itu ikut utang usaha bahan, DPO, dan PPN masukan (porsi PPN masukan hanya satu angka). Selain itu, royalti atau iuran tambang dan provisi reklamasi tidak punya baris lapis 3, padahal blok engine untuk keduanya tersedia.
7. **FSLI_3 dan FSLI_4 identik** (JUMLAH ENERGI).
8. **CEK_FAKTOR_KLINKER memakai FAKTOR_KLINKER semen kantong** untuk seluruh semen, padahal faktor curah berbeda.
9. **Satuan campuran.** DA_TON membagi penyusutan dengan jumlah volume ton dan m3. Kiln berjalan terus, tetapi jam tersedia memakai hari kerja lapis 1, karena tidak ada kalender per tahap. KAP_JAM tidak punya baris lapis 3. Di skenario ini KAP_JAM diisi kebalikan jam mesin per unit tercepat.

## Pengganjal dicabut (Des 2026)
Dasar: `kerja/PENJAGA-PEMBAGI.md` bagian 4 (butir 13, 31) dan `kerja/RUTE-PRODUK.md` bagian 5 (butir 1, 2, 20); BP-SKEMA §13–§14. Registry, paket, dan mesin tidak diubah. Hanya `skenario_prd14/tulis_masukan.py` yang diubah, lalu masukan dan keluaran dibangkitkan ulang. Status tetap usulan, data tetap REKAAN.

**Dicabut (2 butir):**
1. Rute (RUTE no. 1; juga PENJAGA no. 31, yang di sana masih BELUM karena `INPUT_STASIUN` tanpa penjaga, kini tuntas lewat `REND_EF`). 17 penanda `L2.E3.TIDAK_LEWAT[p,s] = YA`, diturunkan dari tahap tanpa jam mesin di `JM`. Semen kantong dan curah tidak lewat pencetakan, autoklaf, dan pencampuran. Bata ringan hanya lewat pencetakan dan autoklaf. Mortar hanya lewat pencampuran. Isian netral yang dicabut (12 baris isian):
   - `REND_KLINKER_FISIK` = 1 untuk bata ringan dan mortar;
   - `LOSS_FINISH` dan `REND_PACK` = 1 untuk bata ringan dan mortar;
   - `LOSS_MORTAR` = 1 untuk kedua semen dan bata ringan;
   - `L2.E3.REND_PCT[autoklaf]` = 1 di sel engine, untuk kedua semen dan mortar.

   `REND_KILN` (rumus L3) kini 0 untuk bata ringan dan mortar. Tidak masalah, karena tahapnya ditandai tidak lewat sehingga `REND_EF` = 1.
2. Basis upah pengantongan (RUTE no. 2). Basis dikembalikan dari JAM ke BORONG, dengan `TARIF_BORONG[pengantongan atau curah]` = Rp 1.950 per ton keluar (REKAAN). Dulu dipakai JAM hanya karena borongan akan membayar output semu bata ringan dan mortar. Kini output tahap ini hanya semen kantong dan curah. Tarif dipilih dekat biaya jam lama per ton keluar (Rp 1.942 / 1.978 / 1.974). Basis upah tetap keputusan pemilik: kembali ke JAM cukup dua baris (`BASIS` dan `TARIF_BORONG`).

**Dibiarkan (2 butir):**
- `ISI_SAK` curah 30 t dan bata ringan 2 m3, yang masuk `KANTONG_TON` (PENJAGA no. 13, "bisa"). Pembaginya kini dijaga, tetapi isian ini mewakili segel muatan dan bungkus palet nyata. Kalau dicabut, biaya kemasan curah dan bata ringan hilang. Pencabutan yang benar butuh anggota bahan kemasan terpisah dan harganya sendiri (perubahan registry L3). Celah 4 tetap.
- `KAP_JAM` = kebalikan jam mesin per unit tercepat (RUTE no. 20). Di PRD-14 isian ini bukan ruang tambahan untuk bulan shift tambahan: pengantongan tidak pernah negatif. Tahap satu produk atau satu laju (bahan baku, kiln, pencetakan, autoklaf, pencampuran) memakai laju mesinnya sendiri. Penggilingan semen dan pengantongan mencampur laju kantong dan curah dalam satu angka per tahap. Itu satuan campur (celah 9), yang menurut daftar tetap ada.

**Dikembalikan:** tidak ada. Sesudah pencabutan: CEK_NERACA ≤ 6e-17 tiap bulan (workbook 0), tidak ada galat, dan tetap hanya 4 peringatan "BERIKUT".

**Pengaruh ke angka** (pembanding: masukan lama dijalankan ke `/tmp/p14c/lama`; rute saja tanpa borongan ke `/tmp/p14c/rute/kel`):

| Bulan | Laba bersih lama | Laba bersih baru | Selisih | Total aset lama | Total aset baru | Selisih |
|---|---|---|---|---|---|---|
| Jan | 3.759.636.171 | 3.759.561.893 | −74.278 | 108.560.038.320 | 108.559.962.571 | −75.749 |
| Feb | 2.490.017.301 | 2.490.172.103 | +154.801 | 113.699.096.712 | 113.699.138.564 | +41.852 |
| Mar | 4.618.392.069 | 4.618.741.628 | +349.559 | 118.096.428.556 | 118.096.903.836 | +475.280 |

- **Rute saja:** semua baris laporan identik dengan yang lama. Yang berubah hanya hal berikut:
  - `CEK_KAP_UNIT` kiln, pencetakan, autoklaf, dan pencampuran menjadi 0 di ketiga bulan (dulu −1.032 sampai −23.438). Ini memastikan catatan lama bahwa kapasitas cukup bila dihitung dengan produk yang benar-benar lewat;
  - memo `BIAYA_KLINKER` bata ringan dan mortar menjadi 0 (dulu Rp 72 rb dan 9 rb per unit, semu);
  - `REND_KILN` memo, dan 51 sel arus semu `INPUT_STASIUN`/`OUTPUT_STASIUN` menjadi 0.
- **Borongan:** upah variabel berubah +0,12 / −0,34 / −0,47 jt. Selisih ini ikut ke HPP dan persediaan (lewat alokasi upah per produk menurut jam orang), lalu ke PPh dan kas. Perubahannya di bawah 0,01% laba bersih.
- Masih memuat arus semu atau satuan campur (tidak dinilai di bulan BP): `CEK_MASSA` dan `CEK_MASSA_RANTAI`. Keduanya tidak diperiksa di sini.

**Bukti workbook sesudah pencabutan:**
- `bash model/uji_prd14.sh`: 3.201 rumus, 0 galat. Excel lawan mesin **3.093 dari 3.093** sel cocok. Di sheet Neraca, cek 0 pembuka dan tiap bulan. Jumlah cek 0.
- `python3 model/uji_ubah_prd14.py`: **8 dari 8 kasus** cocok penuh.
- `susunan_prd14.py` dan `uji_ubah_prd14.py` tidak diubah. Penanda rute tampil sendiri di Asumsi (17 baris "Tidak melalui tahap (YA)") lewat `susunan_e3.py`. Tarif borongan juga tampil di Asumsi.

**Bagian lama yang kini usang:**
- daftar "nilai netral" di Input lapis khusus;
- kalimat "TARIF_BORONG sengaja kosong" dan "pengantongan memakai basis JAM" (celah 3);
- CEK_KAP_UNIT negatif;
- hitungan 3.203 rumus dan 3.081 sel;
- celah 1 dan 3, yang tertutup untuk paket ini lewat BP-SKEMA §14. Celah 2 (label susut yang diisi rendemen) tetap.

`skenario_prd14/tulis_masukan.py` kini juga menerima id dari `paket/registry-L2-E3.csv` yang belum ada di `DAFTAR-INPUT.csv` (penanda rute). `DAFTAR-INPUT.csv` belum dibangkitkan ulang: itu dibuat `alat/siapkan_backtest.py`, yang ada di luar lingkup ini.

## Pengganjal dicabut, gelombang kedua (Des 2026)
Dasar: `kerja/SISA-CELAH.md` bagian 3 (baris PRD-14) dan BP-SKEMA §15 (`TARIF_BORONG_PRODUK`, `JAM_ORANG_EFEKTIF`). Registry, paket, mesin, `alat/`, dan berkas bersama `model/` tidak diubah. Yang diubah: `skenario_prd14/tulis_masukan.py` (masukan dan keluaran dibangkitkan ulang) dan `model/uji_ubah_prd14.py` (satu kasus baru). Status tetap usulan, data tetap REKAAN.

**Dicabut (1 butir):** satu tarif borongan rata-rata untuk semen kantong dan curah di tahap pengantongan atau curah (Rp 1.950 per ton keluar, dipilih dekat biaya jam lama karena tarif belum bisa per produk). Kini:
- `L2.E3.TARIF_BORONG[pengantongan atau curah]` = Rp 2.650 per ton keluar = tarif semen kantong (≈ jam orang 0,12 × tarif jam 22.000 / rendemen 0,995);
- `L2.E3.TARIF_BORONG_PRODUK[semen curah, pengantongan atau curah]` = Rp 660 (≈ 0,03 × 22.000 / 0,998). Bata ringan dan mortar ditandai tidak lewat, jadi tidak perlu tarif.
Kedua tarif REKAAN, diturunkan dari `JAM_ORANG_TAHAP` yang sudah ada, bukan tarif nyata. Bila pemilik memberi tarif lain, cukup dua baris itu.

**Diperiksa, tidak ada yang perlu dicabut:** pengganjal jam orang. Tidak ada bulan yang dijaga di bawah jam orang shift dasar: rasio `JAM_ORANG` terhadap `JAM_ORANG_TERSEDIA` shift dasar paling tinggi 66,8% (pengantongan Maret, 1.667 dari 2.496 jam; dengan shift tambahan `JAM_ORANG_EFEKTIF` 3.744). `CEK_JAM_ORANG` 0 di semua tahap dan bulan, sebelum dan sesudah. `ORANG_PER_LINI` dan `JAM_ORANG_TAHAP` tidak diubah.

**Dibiarkan (sama dengan gelombang pertama):** `ISI_SAK` curah 30 t dan bata ringan 2 m3 (butuh anggota bahan kemasan terpisah, usulan di `kerja/SISA-CELAH.md` bagian 4, perubahan registry L3); `KAP_JAM` satuan campur (celah 9). **Dikembalikan:** tidak ada.

**Pengaruh ke angka** (pembanding: masukan sebelum gelombang ini dijalankan dengan paket sekarang ke `/tmp/p14c2/lama`; hasilnya sama persis dengan angka "baru" gelombang pertama, jadi blok §15 netral di sini):

| Bulan | Laba bersih sebelum | Laba bersih sesudah | Selisih | Total aset sebelum | Total aset sesudah | Selisih |
|---|---|---|---|---|---|---|
| Jan | 3.759.561.893 | 3.759.660.598 | +98.704 | 108.559.962.571 | 108.560.063.230 | +100.659 |
| Feb | 2.490.172.103 | 2.490.037.452 | −134.651 | 113.699.138.564 | 113.699.148.182 | +9.617 |
| Mar | 4.618.741.628 | 4.618.430.628 | −311.000 | 118.096.903.836 | 118.096.526.947 | −376.889 |

- Upah variabel berubah −0,16 / +0,31 / +0,42 jt (kantong lebih mahal, curah lebih murah; porsi kantong naik di Feb–Mar). Selisih ikut ke HPP, persediaan WIP dan jadi, PPh, dan kas (329 sel, 65 id). Di bawah 0,01% laba bersih.
- E3 tetap membagi seluruh upah langsung ke produk menurut jam orang (BP-SKEMA §11, §15). Jadi tarif per produk mengubah upah variabel total, bukan langsung upah per ton curah. Ini sifat engine, bukan celah paket.
- Cek neraca ≤ 4e-17 tiap bulan (workbook 0). Tidak ada galat, tetap hanya 4 peringatan "BERIKUT".

**Bukti workbook:**
- `bash model/uji_prd14.sh`: 3.201 rumus, 0 galat. Excel lawan mesin **3.096 dari 3.096** sel cocok. Cek neraca 0 pembuka dan tiap bulan; semua baris cek 0; Jumlah cek 0. Tarif produk tampil di Asumsi ("Tarif borongan per produk di tahap", semen curah, 660).
- `python3 model/uji_ubah_prd14.py`: **9 dari 9 kasus** cocok penuh. Kasus baru: tarif borongan per produk semen curah 900 dan tarif pengantongan 3.000 (di mesin upah variabel Jan naik 4,8 jt, jadi kasusnya bukan tanpa efek).
- `susunan_prd14.py` tidak diubah.

**Belum selesai:** baris kemasan terpisah (registry L3, celah 4); `HC_STASIUN` belum menghitung shift tambahan (tidak berpengaruh di sini, `CEK_HC` 0); tarif produk yang diisi nol dibaca kosong oleh pembangkit workbook (tidak dipakai di sini). `DAFTAR-INPUT.csv` belum memuat `TARIF_BORONG_PRODUK` (pembangkit membaca registry paket; `alat/siapkan_backtest.py` di luar lingkup).

## Belum selesai
- Tidak ada kunci hitung tangan, dan KEBIJAKAN.md masih kerangka. Kerangka KEBIJAKAN memang tidak dikerjakan.
- Skenario 12 bulan dan lembar Ringkasan, Sensitivitas, dan Register Node belum ada.
- Celah 1–6 menunggu keputusan pemilik. Basis CEK_KAP_UNIT (rute per produk dan jam efektif) juga menunggu keputusan pemilik.
