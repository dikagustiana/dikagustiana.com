# CATATAN PAKET PRD-60 (data REKAAN, 3 bulan BP Jan–Mar 2027)

**Paket ini TIDAK punya kunci hitung tangan.** Buktinya: workbook Excel sama dengan mesin hitung sel demi sel, dan uji ubah asumsi (Excel dan mesin diubah sama, lalu dibandingkan lagi). Ini bukan back test.

## Cerita bisnis rekaan
Industri dirgantara dan pertahanan tanpa nama. Semua pendapatan diakui sepanjang waktu lewat engine E7 (proyek dan kontrak).

Tiga kontrak:
- **kontrak produksi serial**: pelanggan komersial dan ekspor; berjalan sejak 2025-10; harga 52 M.
- **kontrak sistem pertahanan**: pelanggan pemerintah; berjalan sejak 2025-04; harga nominal 30 M.
  - Ada denda keterlambatan 0,1% per hari, batas 5%. Estimasi terlambat 30 hari di Januari, lalu 40 hari sejak Februari. Denda 0,9 M menjadi 1,2 M, dan pendapatan kumulatif terkoreksi di Februari.
  - Kelebihan biaya sisa 6%. Ada overhead keterlambatan Feb–Mar.
- **kontrak purna jual dan perawatan**: pelanggan pemerintah; ditandatangani 2027-01 dengan uang muka 20%; harga 11 M.
  - Serah terima akhir Maret (POC 100%, retensi cair Maret).

Rincian lain:
- Item: rekayasa kontrak (basis upah BULANAN), produksi dan integrasi (JAM), uji penerimaan (BULANAN).
- Bahan:
  - bahan baku dan komponen long-lead, dibeli dalam rupiah;
  - elektronik dan avionik, dibeli dalam USD dengan kurs bulanan; kurs catat 16.000 hanya memo;
  - suku cadang, usang 3%.
- Sumber daya: mesin perkakas dan oven komposit (20% jam disewa), fasilitas uji.

Angka utama per bulan (Jan / Feb / Mar):
- Pendapatan 6,86 / 10,66 / 9,55 M.
- Laba kotor 20,0% / 21,7% / 19,5%.
- Laba bersih 542 / 1.192 / 861 jt.
- **Kapasitas menganggur hanya Januari:** utilisasi penentu 49,7% di bawah normal 85%, beban 339,5 jt. Februari 90,2% (mesin) dan Maret 90,1% (fasilitas uji).
- Kas 10,14 / 5,11 / 1,50 M.
  - Maret di kas minimum; rekening koran terpakai 0,47 M dari plafon 12 M.
  - Penyebabnya piutang pemerintah naik, uang muka kontrak terpotong termin, THR, dan dividen 600 jt.
- Biaya pengembangan dikapitalisasi 15% dari biaya SDM tidak langsung dan staf, ±91,6 jt per bulan, diamortisasi 60 bulan di luar beban pokok.
- Tarif pool mengikuti kegiatan diisi:
  - listrik/utilitas lini rakit per jam mesin;
  - pemeliharaan mesin per jam mesin;
  - inspeksi mutu per rupiah nilai terpasang.
- Neraca pembuka seimbang. Saldo laba pembuka menjadi penyeimbang. `tb_awal.csv` berjumlah nol dan dibangkitkan dari angka yang sama dengan `saldo_awal.csv`.
- Posisi pembuka kontrak berjalan diturunkan dari anggaran di skrip.

Pembangkit: `skenario_prd60/tulis_masukan.py`. Lapis umum berstruktur OPS-46, tetapi anggota dan besarannya baru.

## Input lapis khusus
- **Dihidupkan: 50 dari 51 baris ASUMSI L3**, termasuk kurs catat, kapitalisasi, dan masa amortisasi.
- **Tidak dihidupkan: `PORSI_INTERNAL_C`** (lihat celah 1). Lima baris AKTUAL juga kosong karena semua bulan BP.
- `PEMILIK_R1..R3` (teks) dan `BULAN_TTD`/`BULAN_SERAH` diisi. `PORSI_BERSAMA_E7` = 1 diisi, tetapi workbook memakai SATUKAN engine (=1).
- **Engine diisi langsung** karena tidak ada pengisi lapis 3:
  - `BASIS_UPAH` (atribut anggota i);
  - `POOL_VAR_PCT`, `LUAS_LOKASI`, dan tiga tarif pool;
  - `OVH_TUNDA`, `MOBIL_DEMOB`;
  - tender (`NILAI_DITAWAR`/`DILEWATI`, `WIN_RATE`, `TARIF_TELAAH`/`AWAL`);
  - lapis umum `L1.1.KURS`.
- VO, `BIAYA_ENGINE_LAIN`, dan borongan tidak dipakai.

## Hasil mesin dan cek
- Cek neraca 0 tiap bulan (sisa Decimal ≤ 1e-17).
- **Tidak ada galat, termasuk galat memo.** Hanya 1 peringatan BERIKUT di bulan terakhir (`STOK_TARGET`).
- Semua cek yang dinilai mesin = 0: CEK_KAP, CEK_JAM_ORANG, CEK_TERMIN_KUM, CEK_KURVA_S, CEK_MUTASI_BAHAN, L1.9.CEK_HC, dan cek lain.
- Cek L3 (`CEK_PDPT`, `CEK_POSISI_KONTRAK`, `CEK_STOK_MATERIAL`, `CEK_STOK_SERI`, `CEK_BIAYA_KONTRAK`, `CEK_KURS`) dan cek pembanding engine merujuk AKTUAL yang kosong. Mesin menandainya "TIDAK dinilai".
  - Rumusnya tidak dijaga status bulan: celah yang sudah dikenal.

## Celah registry yang ditemui (registry tidak diubah)
1. **BARU: `L3.PRD60.PORSI_INTERNAL_C` salah makna.**
   - Labelnya "porsi pendapatan dari pihak berelasi dalam grup", tetapi `masuk_ke` = `L2.E7.PORSI_INTERNAL`. Baris engine itu adalah porsi penjualan ke engine lain dalam paket.
   - Lapis umum mengeliminasinya dari pendapatan **dan** beban pokok (`L1.15.PENDAPATAN`/`HPP` dikurangi `L2.IF.PDPT_INTERNAL`), juga dari piutang dan PPN.
   - Di paket satu engine, mengisinya akan menghapus penjualan nyata ke pihak berelasi. Karena itu sengaja dikosongkan.
   - Usul: pisahkan baris memo pihak berelasi dari eliminasi antar-engine.
2. **BARU: saldo pembuka aset pengembangan tidak pernah diamortisasi.**
   - `AMORT_PENGEMBANGAN` = `GARIS_LURUS(KAPITAL_PENGEMBANGAN, …, PERIODE)` hanya menyusutkan kapitalisasi di dalam horizon. `AWAL(SALDO_PENGEMBANGAN)` tidak ikut.
   - Skenario ini memakai saldo pembuka 0, jadi angkanya tidak terdampak.
3. **BARU (catatan): `KOEF[i,m]` tidak berdimensi kontrak.**
   - Pekerjaan purna jual dan perawatan memakai koefisien bahan yang sama dengan produksi serial: per unit produksi dan integrasi = 1 kit, 1 set avionik, 4 suku cadang.
   - Akibatnya, `FSLI_8` (persediaan suku cadang) tidak benar-benar memisahkan bahan purna jual. Skenario menerima keterbatasan ini.
4. Celah yang sudah dikenal dan hanya dirujuk: pembagi tanpa penjaga di pos memo (`TARIF_JAM_MEMO` dibagi `JAM_ORANG_TOTAL`, `FSLI_19` dibagi `NILAI_EFEKTIF`; di skenario ini tidak nol); cek pembanding aktual tidak dijaga status bulan.

## Workbook
- `model/susunan_prd60.py` memakai `susunan_e7.py`.
- **Berkas bersama yang diubah: `model/susunan_e7.py`.** Saya menambah blok pilihan biaya pengembangan `TAMBAH_KEMBANG` dan `KEMBANG`:
  - amortisasi di laba rugi lain;
  - aset pengembangan di aset tidak lancar;
  - kapitalisasi di arus kas investasi;
  - blok ASET PENGEMBANGAN di Biaya Proyek;
  - `REKON_LAIN`, `REKON_ASET_TETAP`, dan `REKON_INVESTASI` sebagai pengganti.

  `TAMBAH` dan `BARIS` lama tidak berubah, jadi OPS-46 tetap sama (dibuktikan regresi). Docstring juga diperbarui.
- `L1.1.KURS` disisipkan oleh paket di blok KALENDER DAN INDEKS.
- `model/uji_prd60.sh` menghasilkan `p60x.xlsx`/`p60x.json`; mesin ke `/tmp/p60`.
  - LibreOffice: 0 galat dari 3064 rumus.
  - Excel lawan mesin: **2676 dari 2676 sel cocok**.
  - Cek neraca 0 dan jumlah cek HITUNGAN 0 tiap bulan.
- `model/uji_ubah_prd60.py`: 6 kasus. Lima kasus didominasi input L3; satu kasus kapasitas dan pool mencampur L3, tarif engine, dan skenario. **6 dari 6 cocok penuh** (2676/2676). Kasusnya:
  - harga dan denda;
  - progres dan estimasi, dengan kelebihan biaya 45%;
  - bahan dan kurs;
  - kapasitas dan pool;
  - tagihan dan serah terima;
  - kapitalisasi dan tenaga.
- Regresi `bash uji_ops46.sh` sesudahnya: 4002/4002 lawan mesin, kunci 111/111, cek 0.

## Belum selesai
- Tanpa kunci hitung tangan. Back test sungguhan butuh penyusun terpisah dan `KEBIJAKAN.md` bagian B–E, yang masih kerangka (di luar tugas ini).
- Tanpa bulan AKTUAL: cek pembanding L3 dan varians biaya GL belum teruji.
- Beban kerugian kontrak, VO, dan penjualan internal tidak hidup di skenario dasar. Kasus ubah 2 (kelebihan biaya 45%) dimaksudkan untuk menyentuhnya, tetapi belum diperiksa apakah benar menimbulkan kerugian.
- Tanpa lembar Ringkasan, Sensitivitas, dan Register Node; tanpa skenario 12 bulan.
- Celah 1–3 belum diperbaiki di registry/engine.
