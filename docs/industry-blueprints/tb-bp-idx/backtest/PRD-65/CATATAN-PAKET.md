# CATATAN PAKET PRD-65 (engine E3, data REKAAN)

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya hanya dua: workbook Excel lawan mesin hitung, dan uji ubah asumsi. Semua angka di sini usulan rekaan, bukan angka yang disetujui. Tarif cukai per liter adalah angka ilustrasi rekaan, bukan tarif berlaku.

## Cerita bisnis rekaan
Pabrik minuman beralkohol kecil dengan tiga produk (satuan botol): **bir dan malt** (0,62 l), **anggur** (0,75 l), **spirit dan minuman campuran** (0,7 l). Semua produk melalui tiga stasiun yang sama: fermentasi dan distilasi → pematangan → pembotolan dan pita. Penjualan hanya ke pihak berizin: distributor dan pengecer.
- Bahan: molase dan gula, buah dan anggur (lokal); malt dan ragi (impor, harga USD × kurs, bea dan angkut 10–12%); tutup dan label. Produk ikutan: ampas dan ragi bekas, karbon dioksida.
- Cukai: bir seluruhnya dilunasi saat keluar pabrik (tanpa pita; sebelum Des 2026 diisi 60% sebagai pengganjal, lihat bagian akhir); anggur dan spirit seluruhnya lewat tebus pita (stok pita 30 hari). Bir ditunda 100% selama 30 hari, anggur dan spirit 80% selama 60 hari, dengan jaminan bank 1,2% per tahun. Separuh cukai barang musnah bir dan anggur dikembalikan.
- Kemasan beredar: botol, krat, dan keg dengan uang jaminan dari distributor; disusutkan per putaran (20 / 50 / 100), yang hilang dihapus dan jaminannya hangus menjadi pendapatan.
- **Januari:** stok bir pembuka besar (90 rb botol), jadi produksi rendah. Utilisasi pembotolan (stasiun penentu) 76% < kapasitas normal 85%, sehingga **kapasitas menganggur Rp 28,9 jt**. Rekening koran Rp 1,5 M dilunasi.
- **Februari:** bulan pendek; produksi menumpuk stok untuk Maret, pembotolan 99,9%. Program cuci gudang anggur: harga distributor turun ke 56 rb, NRV 40 rb di bawah biaya + cukai melekat, sehingga **cadangan penurunan nilai anggur Rp 14,1 jt**.
- **Maret:** permintaan naik, NRV anggur pulih (cadangan anggur dibalik). Dividen Rp 1 M. (Cadangan bir Rp 0,6 jt yang dulu muncul hilang sesudah pengganjal dicabut; lihat bagian akhir dan celah 4.)
- **Angka per bulan (sesudah pencabutan Des 2026):** pendapatan Rp 7,83 / 6,79 / 8,91 M; cukai dalam beban pokok Rp 4,15 / 3,74 / 4,72 M; laba kotor 24,7 / 26,0 / 24,3%; laba bersih Rp 1,05 / 0,95 / 1,11 M; kas akhir Rp 2,92 / 3,31 / 2,27 M (kas minimum 1,5 M); utang cukai Rp 5,87 / 6,41 / 5,38 M.

Lapis umum disalin dari masukan PRD-01 (anggota aset dan sewa dinamai ulang, besaran disesuaikan, baris berkanal ditulis ulang, kurs ditambah). Saldo laba pembuka Rp 1,91 M (dulu 2,71 M, sebelum pita dan cukai melekat bir pembuka dicabut) menjadi penyeimbang neraca pembuka. Pembangkit: `skenario_prd65/tulis_masukan.py`; skrip itu juga memeriksa tb_awal berjumlah nol dan selaras saldo_awal (termasuk pita, cukai melekat, utang cukai, kemasan, jaminan), dimensi dan anggota, anggota lapis 3 sama dengan registry, tidak ada sel engine diisi padahal punya pengisi lapis 3, dan semua ASUMSI lapis 3 terisi.

## Input lapis khusus
- **Dihidupkan: 60 dari 60 ASUMSI.** Berubah per bulan: VOL_BOTOL, HARGA_BOTOL (anggur), HARGA_BAHAN_LOKAL (tutup dan label), HARGA_LISTRIK, NRV_BOTOL (anggur), BELI_KEMASAN; kurs lapis umum juga per bulan.
- Sebagian hanya bermakna untuk sebagian anggota: KOMPOSISI_MALT kosong untuk anggur; PORSI_LUNAS_KELUAR hanya bir; REFUND_PCT bir dan anggur; AFKIR_PCT bir dan anggur; HARGA_IMPOR dan BEA_ANGKUT hanya malt dan ragi; HARGA_BAHAN_LOKAL hanya bahan lokal.
- **Tidak dihidupkan: 11 AKTUAL**, karena semua bulan BP: BOTOL_BAIK_AKT, PITA_RUSAK_AKT, CUKAI_BAYAR_AKT, UTANG_CUKAI_GL, CUKAI_DOKUMEN_AKT, LITER_TANGKI_AKT, PDPT_GL, KEMASAN_REGISTER, JAMINAN_GL, KURS_GL, PENYISIHAN_GL.
- **Diisi di sel engine karena tidak punya baris lapis 3:** HC_HARIAN, LUAS_PRODUK, BASIS_UPAH (atribut stasiun), BIAYA_IKUTAN_PCT, DIO_IKUTAN, lima pool dasar, tiga tarif pool per jam mesin (listrik, air, pemeliharaan mesin), dan POOL_VAR_PCT.
- Tidak diisi: KLAIM_PCT, shift cadangan, TARIF_BORONG (pembotolan berbasis JAM), REWORK_PCT, pajak rokok, PPN harga jual eceran, royalti, kontrak, provisi.

## Hasil mesin dan galat memo
- **Galat: 0**, termasuk di pos memo. Peringatan 4, semuanya BERIKUT di bulan terakhir.
- CEK_NERACA 0 / 0 / 0.
- Semua CEK yang dinilai YA bernilai 0, termasuk CEK_KAP_UNIT, CEK_KAP, CEK_REND, CEK_JAM_ORANG, CEK_PITA_MUTASI, CEK_CUKAI_JADI, CEK_CAD_NRV, CEK_KEM_MUTASI, dan CEK_JAMINAN_MUTASI. Ketiga produk melalui semua stasiun, jadi celah rendemen kosong (PRD-16) tidak muncul.
- CEK yang merujuk AKTUAL tidak nol di bulan BP dan memang tidak dinilai: lapis 3 CEK_PITA_PAKAI, CEK_UTANG_CUKAI, CEK_CUKAI_TIMBUL, CEK_CUKAI_BAYAR, CEK_VOLUME_CAIRAN, CEK_PDPT, CEK_KEMASAN_PASAR, CEK_JAMINAN, CEK_KURS, CEK_CADANGAN; engine CEK_MASSA, CEK_SUSUT_UKUR, CEK_MASSA_RANTAI, CEK_PAKAI_GL; lapis 1 CEK_PENY.

## Bukti workbook (`model/susunan_prd65.py`, `uji_prd65.sh`, `uji_ubah_prd65.py`)
- LibreOffice menghitung ulang 3.132 rumus dengan 0 galat (sebelum pencabutan 3.138).
- Excel lawan mesin: **2.865 dari 2.865 sel cocok** (sebelum pencabutan 2.874 dari 2.874; selisih = baris pita bir yang dihapus).
- Di workbook, cek neraca 0 (pembuka dan tiap bulan) dan jumlah nilai mutlak semua cek 0 di tiap bulan, termasuk rekonsiliasi beban pokok, persediaan, aset kemasan, dan liabilitas operasi lain lawan ekspor engine.
- Uji ubah asumsi: **8 dari 8 kasus cocok penuh**; tujuh kasus menyentuh input lapis khusus (cukai dan pita, penundaan dan refund, NRV, kemasan, resep dan yield, impor dan kurs, stok dan kapasitas).
- Regresi tetap cocok penuh: `uji_prd01.sh` 2.091/2.091 sel dan 87/87 kunci; `uji_prd16.sh` 2.316/2.316; `uji_prd11.sh` 2.355/2.355; `uji_prd45.sh` 1.992/1.992; `uji_prd57.sh` 2.145/2.145.
- **Berkas bersama yang diubah: hanya `susunan_e3.py`, ditambah di akhir** (blok cukai dan kemasan beredar yang belum disusun):
  - BEBAN_POKOK_PUNGUT, PERSEDIAAN_PUNGUT, TAMBAH_PUNGUT, dict PUNGUT: isian cukai dan NRV disisipkan ke blok Asumsi STOK, blok Produksi "CUKAI DAN PITA" dan "PENURUNAN NILAI PERSEDIAAN", saldo awal, cek pita, cek cukai melekat, rekonsiliasi beban pokok dan persediaan;
  - BEBAN_POKOK_KEMASAN, TAMBAH_KEMASAN, dict KEMASAN: isian disisipkan ke blok Asumsi PENJUALAN, blok Penjualan "KEMASAN BEREDAR", aset kemasan di aset tidak lancar, pembelian di arus kas investasi, jaminan hangus di pendapatan lain, cek nilai kemasan dan jaminan, rekonsiliasi aset.
  - URUT_BLOK Asumsi tidak berubah. Paket E3 lain tidak memakainya, jadi tidak berubah (regresi di atas).

## Celah registry baru (registry dan mesin tidak diubah)
1. **[TERTUTUP Des 2026: dijaga BP-SKEMA §13; skenario kini memakai porsi 1]** **PITA_RATA membagi nol bila produk seluruhnya dilunasi saat keluar.** Penjaganya hanya KOSONG(PUNGUT_TARIF). Bukti: run pertama dengan PORSI_LUNAS_KELUAR bir = 1 menghasilkan galat "bagi nol" di L2.E3.PITA_RATA[bir], yang merambat sampai CEK_NERACA GALAT di ketiga bulan. Skenario memakai porsi 0,6 (bir sebagian berpita). Mode lunas-keluar penuh per golongan belum bisa dipakai.
2. **SUSUT_PENGUAPAN berlabel "per bulan pematangan", tetapi REND_PEMATANGAN = 1 − susut**, tidak dikalikan lama pematangan (HARI_MATANG). Spirit 90 hari dan bir 14 hari kena susut yang sama.
3. **Barang dalam proses berumur panjang memperbesar gejolak.** SALDO_WIP = BIAYA_PROD × HARI_WIP / HARI_KAL. Bila HARI_WIP jauh di atas 30 hari, perubahan produksi bulanan dikalikan beberapa kali di BIAYA_SELESAI. Bukti: run awal dengan pematangan anggur 60 dan spirit 90 hari memberi BIAYA_SELESAI Februari negatif (anggur −122,6 jt, spirit −202,1 jt) dan HPP per botol melompat 44,5 rb → 13,2 rb. Skenario memendekkan pematangan (30 hari).
4. **BIAYA_BOTOL dan MARGIN_BOTOL tidak memuat cukai lunas-keluar** (BEBAN_CUKAI_KELUAR); hanya cukai melekat. Margin bir per botol terlalu tinggi ±5.580 (60% × 9.300). Hal yang sama di CAD_TARGET: NRV dibandingkan dengan biaya tanpa cukai lunas-keluar.
5. **KEMASAN_KELUAR = jumlah penjualan semua produk × koefisien per kemasan.** Tidak ada koefisien per produk, padahal anggur dan spirit tidak memakai botol beredar. Skenario memakai koefisien rata-rata (botol 0,85 per botol terjual).
6. **Satuan produk ikutan dan rugi ganda.** KOEF_AMPAS dan KOEF_CO2 relatif terhadap input stasiun dalam setara botol, jadi HARGA_AMPAS dan HARGA_CO2 per setara botol, bukan per kg. Resep bahan dibagi YIELD_ALKOHOL sementara INPUT_UNIT sudah dibesarkan oleh REND_FERMENTASI, sehingga susut fermentasi bisa terhitung dua kali. Arti keduanya perlu dipastikan pemilik.
7. **BEA_ANGKUT bercatatan "pengali harga landed", tetapi engine membagi (1 − refaksi)**: 10% menjadi 11,1%.

Catatan (bukan galat): refund cukai barang musnah mengurangi CUKAI_JADI_SALDO penuh tetapi beban hanya (1 − refund); tidak ada baris piutang refund, jadi mesin memperlakukan refund sebagai kas masuk bulan itu lewat perubahan persediaan. Neraca tetap seimbang (diuji dengan refund 50%). Pool pemeliharaan bangunan berbasis LUAS menghasilkan galat ALOKASI bila LUAS_PRODUK kosong; LUAS_PRODUK tidak punya baris lapis 3 (pola temuan terbuka pembagi nol tanpa penjaga), jadi diisi di sel engine.

## Belum selesai
- Tidak ada kunci hitung tangan dan KEBIJAKAN.md lengkap (kerangka memang tidak dikerjakan).
- Skenario 12 bulan dan lembar Ringkasan, Sensitivitas, Register Node belum ada.
- Celah 1–7 menunggu keputusan pemilik; celah 1, 3, dan 4 menyentuh engine E3 dan berlaku untuk paket E3 lain yang memakai blok cukai.

## Pengganjal dicabut (Des 2026)
Sumber daftar: `kerja/PENJAGA-PEMBAGI.md` bagian 4 (butir 16 dan 30) dan `kerja/RUTE-PRODUK.md` bagian 5 (tidak ada butir PRD-65: ketiga produk melalui ketiga stasiun, jadi `TIDAK_LEWAT` tidak diisi). Registry, paket, mesin, dan berkas bersama `model/` tidak diubah. Pembanding: mesin atas masukan lama di `/tmp/p65_lama` (salinan masukan lama `/tmp/p65_lama_mas`, pembangkit lama `/tmp/p65_tulis_lama.py`).

**Dicabut (1):** PENJAGA no. 16, porsi lunas saat keluar bir 0,6. Di `skenario_prd65/tulis_masukan.py`:
- `PORSI_LUNAS_KELUAR` bir 0,6 → 1 (bir seluruhnya lunas saat keluar, sesuai maksud awal);
- isian yang ikut menopang pengganjal itu dicabut juga: pita bir di saldo awal (50.000 lembar, Rp 465 jt), cukai melekat bir pembuka (40% × 90.000 botol, Rp 336,1 jt), `PITA_RUSAK` bir 0,4% dan `HARI_PITA` bir 20 (keduanya dikali 1 − porsi = 0, jadi tanpa makna). Saldo laba pembuka turun Rp 801,1 jt menjadi Rp 1,91 M.
- Penjaga terbukti bekerja: `PITA_RATA[bir]` kini 0 (pembagi nol) dan tidak ada galat.

**Dibiarkan (1):** PENJAGA no. 30, `LUAS_PRODUK` diisi di sel engine (dasar alokasi pool pemeliharaan bangunan). Alasan: daftar menyebut "bisa secara teknis; dicabut berarti pool itu masuk kapasitas menganggur (keputusan pemilik)". Isian luas lantai juga mewakili dasar alokasi nyata, bukan sekadar penghindar galat; mencabutnya memindah Rp 8 jt/bulan ke kapasitas menganggur. Menunggu keputusan pemilik dan baris lapis 3 untuk luas.

**Dikembalikan (0).**

**Hasil mesin sesudah pencabutan** (`backtest/PRD-65/keluaran/`): galat 0, peringatan 4 (BERIKUT di bulan terakhir, sama seperti sebelumnya); 123 CEK yang dinilai bernilai 0. `CEK_NERACA` −2×10⁻¹⁷ / 0 / −1×10⁻¹⁷ (sisa pembulatan titik mengambang, bukan selisih rupiah; sebelumnya tepat 0). Di workbook cek neraca dan jumlah cek 0 di pembuka dan tiap bulan.

**Pengaruh ke angka** (lama → baru, Rp):

| Bulan | Laba bersih | Jumlah aset |
|---|---|---|
| Jan | 1.051.023.691 → 1.053.829.270 (+2,81 jt) | 32.595.673.994 → 31.868.783.726 (−726,9 jt) |
| Feb | 943.559.115 → 946.175.886 (+2,62 jt) | 35.386.711.082 → 34.400.230.353 (−986,5 jt) |
| Mar | 1.110.960.920 → 1.114.540.049 (+3,58 jt) | 33.889.193.877 → 33.179.034.950 (−710,2 jt) |

Penjelasan perubahan yang berarti:
- **Jumlah aset turun Rp 0,71–0,99 M:** persediaan pita bir (Rp 476–554 jt) dan cukai melekat pada barang jadi bir (Rp 247–346 jt) hilang, karena bir tidak lagi lewat pita. Ini bukan arus semu yang dibuang, tetapi pindahnya waktu pembayaran: cukai bir kini timbul saat keluar dan masuk utang cukai (ditunda 30 hari), bukan ditebus di muka sebagai pita. Kas Feb −87 jt dan Mar +102 jt karena pergeseran waktu yang sama; utang cukai +71 / −192 / +79 jt.
- **Beban pokok:** cukai bir pindah dari `BEBAN_CUKAI_JUAL` (Rp 0,64–0,81 M/bulan) ke `BEBAN_CUKAI_KELUAR` (naik Rp 0,64–0,80 M); jumlah cukai di beban pokok hampir sama.
- **Laba bersih naik Rp 2,6–3,6 jt (≈0,3%)**: pita rusak bir 0,4% tidak ada lagi, cukai barang musnah bir (Rp 0,6–0,9 jt) hilang karena barang musnah di pabrik belum keluar, cadangan NRV bir Maret Rp 0,59 jt hilang, beban jaminan cukai bergeser ±0,2 jt, sesudah pajak.
- **Catatan kewajaran:** hilangnya cadangan NRV bir bukan karena bir menjadi untung, melainkan celah 4: `CAD_TARGET`, `BIAYA_BOTOL`, dan `MARGIN_BOTOL` tidak memuat cukai lunas-keluar. Dengan porsi 1 seluruh cukai bir (±9.300/botol) tidak ikut uji NRV dan margin per botol, jadi celah 4 kini berdampak penuh untuk bir. Angka laporan (laba, neraca) tetap benar; yang menyimpang memo margin dan uji NRV bir. Perlu perbaikan registry E3 (di luar paket ini).

**Bukti workbook:** `bash model/uji_prd65.sh`: 3.132 rumus 0 galat, Excel lawan mesin 2.865/2.865 cocok, cek neraca dan jumlah cek 0 di pembuka dan tiap bulan. `python3 model/uji_ubah_prd65.py`: 8 dari 8 kasus cocok penuh (kasus "bir 80% lunas keluar" kini mengubah 1 → 0,8 dan menghidupkan pita bir dari stok nol). `susunan_prd65.py` dan `uji_ubah_prd65.py` tidak perlu diubah.

**Perlu registry atau berkas bersama (dicatat saja):**
- celah 4 (cukai lunas-keluar di `BIAYA_BOTOL`, `MARGIN_BOTOL`, `CAD_TARGET`), kini nyata untuk bir;
- baris lapis 3 untuk `LUAS_PRODUK` dan keputusan pemilik soal pool tanpa basis luas (butir 30).

