# CATATAN PAKET PRD-21 (data REKAAN, 3 bulan BP Jan–Mar 2027)

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya: workbook Excel sama dengan mesin hitung sel demi sel, dan uji ubah asumsi (Excel dan mesin diubah sama, lalu dibandingkan lagi). Ini bukan back test.

## Cerita bisnis rekaan
Pabrik garmen dan kain tanpa nama. Empat produk: garmen FOB atasan dan garmen FOB bawahan (pcs, kain dibeli sendiri), garmen CMT (pcs, jasa jahit atas kain titipan pembeli), kain jadi (meter, rajut lalu celup). Enam stasiun: potong, jahit, washing dan finishing, tenun atau rajut, celup kain, uji dan kemas. Bahan: kain utama, benang, aksesori, zat warna dan kimia, karton dan kemasan. Energi: listrik, gas, uap. Empat kanal: pembeli merek FOB, pembeli CMT, distributor kain, ritel dan daring.
- Pendapatan 4,47 / 3,45 / 5,13 miliar. Laba kotor 790 / 558 / 897 juta (16–18%). Laba bersih 293 / 139 / 369 juta. Margin per produk positif tiap bulan (CMT tipis: 1–7%).
- Februari sepi pesanan, Maret ramai menjelang hari raya (libur 8 hari, THR dibayar).
- Jahit stasiun penentu di Januari dan Maret. Januari utilisasi 82,5% < normal 85%: beban kapasitas menganggur ±13,8 juta. Februari penentu tenun atau rajut (88,5%). Maret jahit 110%: satu shift cadangan jahit terbuka (180 juta).
- Kas 1,14 / 1,94 miliar, Maret turun ke kas minimum 500 juta (THR, dividen 400 juta, capex stenter, stok naik). Rekening koran terpakai ±1,07 miliar.
- Klaim CMT: konsumsi 1,33 m vs jatah 1,30 m × 30 rb / ongkos jahit 25 rb = 3,6% dari ongkos jahit.
- Tarif pool mengikuti jam mesin diisi untuk listrik, air, dan pemeliharaan mesin.
- Neraca pembuka seimbang; saldo laba pembuka adalah penyeimbang. `tb_awal.csv` dibangkitkan dari angka yang sama dengan `saldo_awal.csv` (jumlah nol).

Pembangkit: `skenario_prd21/tulis_masukan.py`. Lapis umum mengikuti struktur PRD-03/PRD-17 dengan besaran baru.

## Input lapis khusus
- **Dihidupkan: semua 45 baris ASUMSI L3**, termasuk yang hanya ke memo (SETUP, EFISIENSI_TARGET, KAP_JAM_L3, ORANG_LINI).
- **Tidak dihidupkan:** 21 baris AKTUAL (surat jalan, diterima, pemakaian, output per jam, gelar dan potong, kain titipan, kartu ikat, finishing, fisik, GL mutasi jadi, pendapatan GL, kelompok GL). Semua bulan BP.
- Sengaja kosong secara bisnis: aksesori CMT (dipasok pembeli), afal CMT (reject milik pembeli), pola kain untuk CMT dan kain jadi.
- **Engine diisi langsung** karena tidak ada pengisi lapis 3: VOL_JUAL, BASIS_PAKAI, STASIUN_PROSES, LUAS_PRODUK, SHIFT_CADANGAN, BIAYA_SHIFT_DASAR, HC_HARIAN, PORSI_BERSAMA, pool dasar dan tarif. Blok engine opsional (cukai, garansi, royalti, NRV, usang, pengembangan, PPnBM) tidak dihidupkan; tidak ada di `susunan_e2.py`.

## Hasil mesin dan cek
- Cek neraca 0 tiap bulan (sisa pembulatan Decimal ≤ 3e-18). Tidak ada galat di baris laporan.
- **Galat memo (15 sel, 5 per bulan), bagi nol, tidak masuk laporan:**
  - `L3.PRD21.TARGET_JAM[kain jadi]` = ORANG_PER_LINI × EFISIENSI_TARGET / SAM_JAM; kain jadi tanpa SAM. Merambat ke CEK_TARGET_JAM kain.
  - `L3.PRD21.METER_PCS_AKT[p]` (4 produk) = METER_DIGELAR / PCS_DIPOTONG; AKTUAL kosong di bulan BP. Merambat ke CEK_KONSUMSI_KAIN.
- Cek engine yang dinilai: CEK_KAP, CEK_JAM_ORANG, CEK_HC, CEK_ALOKASI, CEK_UPAH_UTUH, mutasi bahan dan jadi = 0. Pengecualian: `L2.E2.CEK_KAP_UNIT` negatif di beberapa stasiun (celah 3; tidak ditampilkan di workbook).
- Cek lapis khusus semuanya pembanding AKTUAL dan tidak nol di bulan BP (mesin: "TIDAK dinilai, merujuk AKTUAL"). Tidak ada cek L3 yang bisa ditampilkan di workbook.

## Celah registry yang ditemui (registry tidak diubah)
1. **Bagi nol tanpa penjaga yang masuk laporan; diakali dengan isian dan DICATAT di sini:**
   - `KONSUMSI_KAIN = METER_PCS_STD / MARKER_EFF`. Catatan registry: "kosong untuk garmen CMT dan pabrik kain", tetapi MARKER_EFF kosong membuat galat di RESEP → laporan. Isian: MARKER_EFF = 1 untuk CMT dan kain jadi.
   - `JAM_ORANG_JAHIT = SAM_JAM / EFISIENSI_LINI`. Kain jadi tidak lewat jahit. Isian: EFISIENSI_LINI kain jadi = 1.
   - `KARTON_PER_PCS = 1 / PCS_PER_KARTON` untuk semua produk. Kain jadi diisi meter per kemasan gulungan (80).
   - `KLAIM_CMT` membagi dengan `HARGA_BP[p,c]` untuk SEMUA pasangan p,c. Isian: HARGA_FOB_CMT diisi untuk 16 pasangan, termasuk yang tidak berpenjualan.
   - Usul: `JIKA(pembagi, …, NOL)`, dan KLAIM_CMT hanya untuk p berkain titipan.
2. `TARGET_JAM` dan `METER_PCS_AKT` bagi nol di memo (lihat di atas). Cek "Hanya bulan AKTUAL" tidak dijaga status.
3. Engine E2: `INPUT_STASIUN[p,s]` tidak mengenal rute (sama dengan PRD-17). Kain jadi "masuk" potong, jahit, dan washing; garmen "masuk" tenun dan celup. Akibatnya:
   - CEK_KAP_UNIT negatif;
   - CEK_POTONG_MODEL memakai unit masuk stasiun pertama (potong) untuk kain;
   - bahan PROSES dijumlah atas semua stasiun bertanda YA. Karena itu hanya washing dan finishing yang bertanda YA, dan zat warna kain jadi dihitung di keluaran washing (bukan celup; beda kecil karena reject tenun).
   - Upah borongan ditaruh di uji dan kemas (dilewati semua produk). Jam mesin, jam orang, energi, dan reject aman karena isiannya nol di stasiun yang tidak dilewati.
4. `L2.E2.CEK_JAM_ORANG` tidak menghitung operator shift cadangan. Bila utilisasi jahit di atas ±1/(1 − henti) ≈ 111%, cek ini negatif walau shift tambahan sudah dibayar. Skenario Maret dijaga 110%.
5. `BIAYA_KAIN_M` (biaya kain jadi per meter) dihitung untuk semua produk; hanya bermakna untuk kain jadi.
6. `KELOMPOK_GL` adalah atribut dimensi n (akun GL), AKTUAL; tidak diisi.

## Workbook
- `model/susunan_prd21.py` memakai `susunan_e2.py` apa adanya. **Tidak ada berkas bersama yang diubah.**
- `model/uji_prd21.sh` menghasilkan `p21x.xlsx`/`p21x.json`; mesin ke `/tmp/p21`. Hitung ulang LibreOffice 0 galat (3065 rumus); Excel lawan mesin 3093 dari 3093 sel cocok. Lembar Cek: neraca 0 dan jumlah cek 0 tiap bulan.
- `model/uji_ubah_prd21.py`: 6 kasus, semuanya menyentuh input lapis khusus (sebagian juga engine atau skenario); 6 dari 6 cocok penuh (3093/3093).
- Regresi `model/uji.sh` setelahnya: 7800/7800, 1968/1968, kunci 87/87.
- Tidak ditampilkan: TARGET_JAM, EFISIENSI_TARGET (memo galat), METER_PCS_AKT, OVH_GL, semua baris AKTUAL dan cek pembanding aktual. Golongan stasiun, basis upah, dan basis pakai dilebur ke rumus.

## Pengganjal dicabut (Des 2026)
Dasar: `kerja/PENJAGA-PEMBAGI.md` bagian 4 (butir 6–9) dan `kerja/RUTE-PRODUK.md` bagian 5 (butir 13, 21); BP-SKEMA §13–§14. Registry, paket, mesin, dan berkas bersama `model/` tidak diubah. Yang diubah: `skenario_prd21/tulis_masukan.py` (lalu `masukan/` dan `keluaran/` dibangkitkan ulang) dan tiga kalimat lembar Catatan di `model/susunan_prd21.py`. Status tetap usulan, data tetap REKAAN.

**Dicabut (4 butir):**
1. `MARKER_EFF` = 1 untuk CMT dan kain jadi (PENJAGA no. 6). Kini kosong; `KONSUMSI_KAIN` dijaga dan bernilai 0 (pola juga kosong). Angka tidak berubah.
2. `EFISIENSI_LINI` kain jadi = 1 (PENJAGA no. 7, RUTE no. 13). Kini kosong; `JAM_ORANG_JAHIT` kain jadi 0 seperti sebelumnya. Angka tidak berubah.
3. `HARGA_FOB_CMT` untuk 9 pasangan tanpa penjualan (PENJAGA no. 9). Kini harga hanya di 7 pasangan berpenjualan (skrip menegaskan pasangan harga = pasangan volume). `KLAIM_CMT` dan `KLAIM_PCT` di pasangan itu 0 (dulu juga 0, karena konsumsi dan jatah hanya untuk CMT). Baris laporan tidak berubah; yang berubah hanya 99 sel memo harga dan klaim pasangan kosong.
4. Rute (RUTE no. 13). 10 penanda `L2.E2.TIDAK_LEWAT[p,s] = YA`, diturunkan dari stasiun berjam mesin (skrip menegaskan rute = kunci `JM`): garmen atasan dan bawahan tidak lewat rajut dan celup; CMT tidak lewat potong, rajut, celup; kain jadi tidak lewat potong, jahit, washing. Penempatan zat warna dikembalikan: `STASIUN_PROSES` kini washing **dan celup kain**, jadi zat warna kain jadi dihitung dari keluaran celup (dulu keluaran washing, yang di urutan stasiun ada sebelum rajut).

**Dibiarkan (2 butir):**
- Borongan di uji dan kemas (bagian RUTE no. 13). Uji dan kemas memang dilewati semua produk, jadi borongan di sana tidak membayar arus semu. Catatan lama tidak menyebut stasiun asal yang "semestinya". Memindah borongan ke jahit (lazim di garmen) berarti mengubah basis upah jahit (BULANAN, shift cadangan) dan memasang tarif baru: itu keputusan pemilik, bukan pencabutan pengganjal (pola sama dengan PRD-10).
- Maret dijaga di bawah batas jam orang shift dasar (RUTE no. 21, BELUM). `CEK_JAM_ORANG` tetap tidak menghitung operator shift cadangan. Celah 4 tetap.

**Dikembalikan (1 butir):**
- `PCS_PER_KARTON` kain jadi = 80 meter per gulungan (PENJAGA no. 8, "bisa"). Dicoba dicabut (`/tmp/p21c/k_karton`): tidak ada galat, neraca 0, tetapi pemakaian karton dan kemasan turun dari 15,5 / 15,8 / 18,1 jt menjadi 8,6 / 8,2 / 10,4 jt. Kemasan gulungan kain jadi hilang (Rp 6,9 / 7,7 / 7,7 jt per bulan), dan laba bersih naik 3,4 / 4,4 / 6,1 jt. Isian ini mewakili kemasan gulungan nyata, bukan sekadar penghindar bagi nol. Pencabutan yang benar butuh baris kemasan per meter atau anggota bahan kemasan gulungan terpisah (perubahan registry L3; sama dengan PRD-14 `ISI_SAK`). Celah yang belum tertutup: label "pcs per karton" dipakai sebagai "meter per gulungan".

**Pengaruh ke angka** (pembanding: masukan lama dijalankan ke `/tmp/p21c/lama`; per butir di `/tmp/p21c/k_harga`, `k_efisiensi`, `k_rute`):

| Bulan | Laba bersih lama | Laba bersih baru | Selisih | Total aset lama | Total aset baru | Selisih |
|---|---|---|---|---|---|---|
| Jan | 293.411.391 | 295.574.997 | +2.163.606 | 14.337.698.813 | 14.331.762.305 | −5.936.508 |
| Feb | 138.729.866 | 141.466.998 | +2.737.132 | 15.790.702.444 | 15.791.205.078 | +502.634 |
| Mar | 369.451.127 | 373.283.226 | +3.832.099 | 15.651.566.289 | 15.644.018.714 | −7.547.576 |

- Butir 1–3: tidak satu pun baris laporan berubah (efisiensi 9 sel isian saja; harga 99 sel memo).
- **Seluruh selisih laporan berasal dari zat warna kain jadi** (butir 4). Basisnya kini keluaran celup, bukan keluaran washing, sehingga reject rajut 2% dan celup 3% tidak lagi ikut dicelup: pemakaian standar kain jadi × 0,9506 (2.203 → 2.094 kg Januari). Biaya zat warna kain jadi turun 4,36 / 4,83 / 4,86 jt. HPP turun 2,77 / 3,51 / 4,91 jt (sisanya tertahan di persediaan jadi lalu terjual bulan berikut). Pembelian zat warna ikut turun lewat target stok, sehingga persediaan bahan lebih rendah. Laba bersih naik 0,7% / 2,0% / 1,0%. Ini koreksi salah tempat yang dulu dicatat (celah 3 "beda kecil karena reject tenun"), bukan efek pengganjal.
- Rute tanpa titik pakai celup (diuji di `/tmp/p21c/k_ruteonly`) membuat zat warna kain jadi 0 karena kain jadi tidak lewat washing. Karena itu penanda rute dan `STASIUN_PROSES` celup harus dipasang bersama.
- `CEK_KAP_UNIT` potong, jahit, rajut, celup kini 0 di ketiga bulan (dulu negatif, 15 sel). Washing dan finishing tetap negatif −5,8 / −6,7 / −18,4 rb unit. Penyebabnya: `KAP_JAM_L3` washing 60 pcs per lini-jam lebih rendah daripada laju yang tersirat di `JAM_MESIN_STD` (atasan 167, bawahan 50, CMT 200 per jam). Jam mesin washing tetap di bawah kapasitas (`CEK_KAP` 0). Ini isian memo yang tidak selaras (temuan baru, bukan pengganjal dalam daftar); tidak diubah.
- Tetap: peringatan BERIKUT 3, galat 0 (galat memo TARGET_JAM dan METER_PCS_AKT sudah hilang oleh penjaga registry sebelum pencabutan), CEK_NERACA ≤ 5e-18 tiap bulan.

**Bukti workbook sesudah pencabutan:**
- `bash model/uji_prd21.sh`: 3.062 rumus, 0 galat. Excel lawan mesin **3.078 dari 3.078** sel cocok (dulu 3.093; baris isian pengganjal yang dicabut tidak lagi tampil). Di sheet Neraca, cek 0 untuk pembuka dan tiap bulan. Sheet Cek: cek neraca 0, jumlah cek 0.
- `python3 model/uji_ubah_prd21.py`: **6 dari 6 kasus** cocok penuh (3.078/3.078), sama dengan sebelumnya. Kasus tidak diubah.
- Penanda rute tampil sendiri di Asumsi (10 baris "Tidak melewati stasiun (YA)") lewat `susunan_e2.py`. `susunan_prd21.py` hanya tiga kalimat Catatan (harga, rute, titik pakai zat warna); `uji_ubah_prd21.py` tidak diubah.

**Bagian lama yang kini usang:** celah 1 butir MARKER_EFF, EFISIENSI_LINI, dan HARGA_FOB_CMT (tertutup lewat BP-SKEMA §13); celah 3 (tertutup lewat BP-SKEMA §14, kecuali borongan yang dibiarkan); angka laba di Cerita bisnis; "Galat memo (15 sel)" (kini 0); hitungan 3.065 rumus dan 3.093 sel. Celah 1 `KARTON_PER_PCS` (label) dan celah 2, 4–6 tetap.

**Perlu registry atau berkas bersama (dicatat saja):** baris kemasan gulungan per meter untuk kain jadi di L3 PRD-21 (supaya butir dikembalikan bisa dicabut); `CEK_JAM_ORANG` menghitung shift cadangan (E2).

## Pengganjal dicabut, gelombang kedua (Des 2026)
Dasar: `kerja/SISA-CELAH.md` bagian 3 (PRD-21: "Maret dijaga di bawah batas jam orang shift dasar", RUTE no. 21) dan BP-SKEMA §15 (`JAM_ORANG_EFEKTIF`, `CEK_JAM_ORANG` menghitung operator shift tambahan; `TARIF_BORONG_PRODUK`). Registry, paket, mesin, alat, dan berkas bersama `model/` tidak diubah. Yang diubah: `skenario_prd21/tulis_masukan.py` (lalu `masukan/` dan `keluaran/` dibangkitkan ulang) dan `model/susunan_prd21.py`. Status tetap usulan, data tetap REKAAN.

**Dicabut (1 butir):**
- Maret tidak lagi dijaga di bawah jam orang shift dasar jahit. Volume Maret garmen FOB atasan / FOB bawahan / CMT naik dari 23.500 / 14.000 / 17.000 menjadi 25.500 / 15.500 / 18.500 pcs (REKAAN; porsi kanal tetap; kain jadi tetap). Utilisasi jahit Maret 110,1% → 120,5%. Jam orang jahit 22.245 jam, di atas jam orang shift dasar 20.700 (cek lama akan −1.545), tetapi di bawah `JAM_ORANG_EFEKTIF` 41.400 (satu shift cadangan × 20 orang × 6 lini × 7,5 jam × 23 hari). `CEK_JAM_ORANG` 0 di semua stasiun tiap bulan. Shift cadangan tetap satu (`KURANG_JAM` jahit 94 → 189 jam, di bawah satu shift 923 jam); biaya shift 191,7 jt tidak berubah.

**Dibiarkan (1 butir):**
- Borongan di uji dan kemas, satu tarif 220 per unit untuk garmen (pcs) dan kain jadi (meter). Tidak ada catatan bahwa tarif ini rata-rata atau dipindah karena tarif tidak bisa per produk: dulu ditaruh di uji dan kemas karena rute (gelombang pertama membiarkannya karena memindah ke jahit mengubah basis upah jahit BULANAN). `TARIF_BORONG_PRODUK` tidak dipakai; tarif kain jadi per meter yang berbeda adalah angka baru yang perlu keputusan pemilik. Karena itu tidak ada kasus uji ubah tarif produk.
- Tetap dari gelombang pertama: `PCS_PER_KARTON` kain jadi = meter per gulungan (butuh baris kemasan terpisah, `kerja/SISA-CELAH.md` bagian 4).

**Dikembalikan:** tidak ada.

**Pengaruh ke angka** (pembanding: masukan sebelum gelombang kedua dijalankan ke `/tmp/p21d/lama`):

| Bulan | Laba bersih lama | Laba bersih baru | Selisih | Total aset lama | Total aset baru | Selisih |
|---|---|---|---|---|---|---|
| Jan | 295.574.997 | 295.555.305 | −19.691 | 14.331.762.305 | 14.359.567.188 | +27.804.883 |
| Feb | 141.466.998 | 170.963.401 | +29.496.403 | 15.791.205.078 | 15.932.318.422 | +141.113.344 |
| Mar | 373.283.226 | 528.302.655 | +155.019.429 | 15.644.018.714 | 16.282.085.389 | +638.066.676 |

- Ini bukan pengganjal netral: angkanya berubah karena volume penjualan Maret memang naik (yang dulu ditahan). Maret: pendapatan +346,0 jt, HPP +138,1 jt, laba kotor +207,9 jt; biaya shift tetap (sudah dibuka), jadi tambahan volume hanya menanggung biaya variabel. Rekening koran Maret 1.052 → 1.313 jt (piutang dan stok naik; kas tetap di minimum 500 jt, plafon 2 miliar).
- Februari: stok jadi target akhir Februari mengikuti penjualan Maret, jadi produksi Februari naik (utilisasi jahit 87,6% → 91,1%). Overhead tetap yang terserap ke persediaan naik, HPP Februari turun 37,3 jt; pendapatan Februari hanya +0,6 jt (pendapatan sampingan barang grade 2 dari produksi yang lebih besar).
- Januari: pembelian bahan naik 28,9 jt (target stok bahan mengikuti pemakaian Februari); laba bersih −19,7 rb karena harga rata-rata bahan.
- `CEK_KAP_UNIT` washing dan finishing Maret −18,4 rb → −23,3 rb unit (temuan gelombang pertama: `KAP_JAM_L3` washing tidak selaras dengan `JAM_MESIN_STD`; isian memo, tidak diubah). `CEK_KAP` washing 0 (utilisasi 84,7% → 93,0%). Cek lain tidak berubah; peringatan BERIKUT 3, galat 0, `CEK_NERACA` ≤ 5e-18 tiap bulan.

**Workbook:**
- `model/susunan_prd21.py`: Produksi KAPASITAS kini menampilkan `JAM_ORANG_TERSEDIA` dan `JAM_ORANG_EFEKTIF`; Cek BATAS OPERASI menampilkan `CEK_JAM_ORANG`; satu kalimat Catatan. `uji_ubah_prd21.py` tidak diubah.
- `bash model/uji_prd21.sh`: 3.134 rumus, 0 galat. Excel lawan mesin **3.132 dari 3.132** sel cocok (dulu 3.078; tambahan baris jam orang dan cek). Sheet Cek: cek jam orang 0 tiap stasiun dan bulan, cek neraca 0, jumlah cek 0; Neraca cek 0 pembuka dan tiap bulan.
- `python3 model/uji_ubah_prd21.py`: **6 dari 6 kasus** cocok penuh (3.132/3.132).

**Bagian lama yang kini usang:** Cerita bisnis (angka pendapatan dan laba Maret, "Maret jahit 110%", rekening koran ±1,07 miliar); celah 4 (tertutup lewat BP-SKEMA §15); hitungan 3.062 rumus dan 3.078 sel.

**Perlu registry atau berkas bersama (dicatat saja):** `HC_STASIUN` belum menghitung shift tambahan (`L1.9.CEK_HC` masih 0 di sini karena basisnya jumlah orang shift dasar); baris kemasan gulungan kain jadi (SISA-CELAH bagian 4).

## Belum selesai
- Tanpa kunci hitung tangan. Kalau perlu back test sungguhan, penyusun terpisah menghitung KUNCI.md dari KEBIJAKAN.md.
- KEBIJAKAN.md bagian B–E masih kerangka (di luar tugas ini).
- Tanpa lembar Ringkasan, Sensitivitas, Register Node; tanpa skenario 12 bulan.
- Tanpa bulan AKTUAL, sehingga cek pembanding aktual L3 (termasuk kain titipan) belum teruji.
