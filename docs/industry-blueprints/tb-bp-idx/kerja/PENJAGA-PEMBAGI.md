# Penjaga pembagi nol (paket kerja pertama perbaikan registry)

Status: USULAN. Rincian per operasi bagi: `kerja/PENJAGA-PEMBAGI.csv` (inventaris registry SEBELUM tambal, kolom `aksi` dan `alasan`).
Rumus lama dan baru tiap baris yang diubah: `alat/data/penjaga.csv`. Aturan: BP-SKEMA §13.

## 1. Inventaris (`alat/analisis_pembagi.py`)

Semua simpul bagi `a / d` di registry L1, L2 (12 engine), dan L3 (80 paket), diurai dengan tata bahasa mesin.

| | operasi bagi |
|---|---|
| Jumlah (di 1.253 baris) | 1.325 |
| Sudah aman sebelum paket ini: pembagi konstan (`L1.0.*`, `L1.1.HARI_KAL`) | 164 |
| Sudah aman sebelum paket ini: dijaga `JIKA(d, ..)` atau `JIKA(SAMA(d, NOL), ..)` | 146 |
| Tanpa penjaga | 987 |
| Dijaga sebagian (hanya `KOSONG(..)` atau syarat lain) | 28 |

Dari 1.015 yang belum aman, 299 menjangkau baris laporan L1.15 (laba rugi, neraca, arus kas) lewat rumus atau `masuk_ke`; 716 hanya memo atau CEK.

## 2. Rancangan dan hasil

| Aksi | Operasi bagi | Ke laporan | Memo/CEK |
|---|---|---|---|
| Dijaga sekarang, kelas a (hasil nol) | 903 | 227 | 676 |
| Dijaga sekarang, kelas b (alokasi pool; sisa ke kapasitas menganggur) | 21 | 11 | 10 |
| Sengaja tidak diubah | 91 | 61 | 30 |

Baris registry yang diubah: 911 (kelas a 879; kelas b 32 = 11 `ALOKASI`, 10 overhead variabel per objek biaya, 11 `IDLE`); L1 4, L2 121, L3 786.

- **Kelas a**: `a / d` → `JIKA(d, a / d, L1.0.NOL)`. Rasio, tarif, rata-rata (harga rata-rata tanpa stok, biaya per unit tanpa produksi), kuantitas per unit proses, dan memo.
- **Kelas b**: `ALOKASI` E1–E8, E10, E11, E12 dijaga, dan `IDLE` engine itu ditambah `JUMLAH_g(JIKA(JUMLAH_x(DRIVER[g,x]), NOL, POOL_VAR[g] + TETAP_DISERAP[g]))`. Pool yang tidak punya basis dibebankan penuh ke kapasitas menganggur (pola yang sudah ada), jadi uang tetap sampai laba rugi dan `CEK_ALOKASI` tetap nol. Overhead variabel per objek biaya (memo) dijaga sama.
- **Sengaja tidak diubah (91)**, alasan per baris di CSV:
  - 7 CEK: validator melarang `L1.0.NOL` di CEK; tidak sampai laporan.
  - 65 kelas b tanpa pos penampung sisa yang sudah ada: upah langsung per objek biaya (`UPAH_PRODUK`, `UPAH_ARMADA`, `UPAH_T`, `UPAH_H`, `UPAH_KANAL`), varians, `PPN_HT_SELISIH`, `KEM_PENY`, amortisasi/penyusutan/deplesi per masa atau cadangan, nilai memo Rp yang masuk engine, penyajian FSLI lapis khusus, alokasi harga transaksi perangkat dan biaya per jam E10, `HARGA_KONTRAK` E7.
  - 19 kelas a ragu (kosong punya arti lain, atau hasil nol memindah uang menurut keputusan yang belum diambil): `FAKTOR_SERAP` 11 engine, `INPUT_STASIUN` E2 dan E3, `BELI_UNIT` E1, `TERSERAP_PCT` E8, `PROGRES_KUM` E7, `L3.OPS41.UMUR_EFEKTIF`, `L3.OPS41.PELEPASAN_UNIT`, `L3.OPS32.GARANSI_DARI_SERVIS`.

## 3. Bukti
- Garis dasar 79 paket berisian (`/tmp/gd_penjaga`): sel GALAT 376. Sesudah: 21 (sisa: dua CEK lapis khusus dan indeks tak terikat OPS-39). 355 sel yang dulu GALAT kini bernilai; 0 sel yang dulu bernilai berubah atau menjadi GALAT (`alat/banding_garis_dasar.py`).
- Back test ber-kunci tidak berubah; `backtest/uji_penjaga.py` (21 pemeriksaan, harapan tangan dari KUNCI) dan `--mutasi` (7 dari 7).
- Rincian angka semua bukti: laporan akhir paket kerja ini.

## 4. Isian pengganjal yang kini bisa dicabut (paket kerja berikutnya; data rekaan TIDAK diubah di sini)

Sumber: `kerja/CELAH-REGISTRY.md` dan `backtest/<KODE>/CATATAN-PAKET.md`. "Bisa" berarti baris pembaginya kini dijaga, sehingga isian itu tidak lagi dibutuhkan untuk menghindari galat. Hasil angka akan berubah bila dicabut; kunci paket ber-kunci harus ditinjau dulu.

| No | Paket | Isian pengganjal | Baris pembagi | Status |
|---|---|---|---|---|
| 1 | PRD-13 | luas kontrak kecil untuk semua produk | `L3.PRD13.LOLOS_SERT` | bisa |
| 2 | PRD-13 | daya kecambah komoditas = minimum | `L3.PRD13.PORSI_GAGAL_UJI` | bisa |
| 3 | PRD-13 | drop per trip dan muatan pabrik pakan | `L2.E1.TRIP` | bisa |
| 4 | PRD-13 | ruang simpan | `L2.E1.UTIL_RUANG` | bisa |
| 5 | PRD-17 | cavity satu untuk kantong | `L3.PRD17.JAM_MESIN_MOLDING` | bisa; memo `PENY_CETAKAN_UNIT` (tidak diubah) tetap galat |
| 6 | PRD-21 | `MARKER_EFF` satu untuk CMT dan kain jadi | `L3.PRD21.KONSUMSI_KAIN` | bisa |
| 7 | PRD-21 | `EFISIENSI_LINI` kain jadi satu | `L3.PRD21.JAM_ORANG_JAHIT` | bisa |
| 8 | PRD-21 | `PCS_PER_KARTON` kain jadi (meter per gulungan) | `L3.PRD21.KARTON_PER_PCS` | bisa |
| 9 | PRD-21 | `HARGA_FOB_CMT` untuk pasangan tanpa penjualan | `L3.PRD21.KLAIM_CMT` | bisa |
| 10 | PRD-23 | panjang drum panel dan lampu | `L3.PRD23.DRUM_PER_UNIT` | bisa; isian itu juga mewakili peti/karton nyata, perlu bahan kemasan terpisah dulu |
| 11 | PRD-24 | box per palet produk tidak steril sangat besar | `L3.PRD24.SIKLUS_PER_BOX` | bisa |
| 12 | PRD-25 | takaran nol dan rendemen satu sabun batangan | `L3.PRD25.BULK_PER_PCS` | bisa |
| 13 | PRD-14 | isi sak curah dan bata ringan | `L3.PRD14.KANTONG_TON` | bisa; isian juga mewakili segel/bungkus nyata |
| 14 | PRD-19 | kecepatan, lebar, gramatur karton di mesin kertas | `L3.PRD19.JAM_MESIN_KERTAS` | bisa |
| 15 | PRD-12 | kadar utama diisi untuk semua produk | `L3.PRD12.LOSS_EKSTRAKSI` | bisa untuk loss; susut pengeringan kecil minyak kasar BELUM (rendemen, lihat 31) |
| 16 | PRD-65 | porsi lunas saat keluar bir 0,6 (bukan 1) | `L2.E3.PITA_RATA` | bisa |
| 17 | PRD-57 | kondensat diisi sebagai produk ikutan | `L2.E3.HARGA_RATA_IKUTAN` | bisa |
| 18 | OPS-78 | endapan lumpur 0,2% tanpa nilai jual | `L2.E3.HARGA_RATA_IKUTAN` | bisa |
| 19 | OPS-69 | stok diam 50 unit di saldo awal | `L2.E5.HARGA_RATA` | bisa |
| 20 | OPS-70 | stok awal satu unit bernilai nol, dua kanal marketplace | `L2.E12.HARGA_RATA` | bisa |
| 21 | OPS-73 | stok perangkat satu unit bernilai nol | `L2.E10.HARGA_RATA` | bisa |
| 22 | PRD-72 | pasangan proyek–tipe kosong diisi satu unit berharga nol | `L2.E11.BIAYA_M2` | bisa |
| 23 | OPS-39 | `LAYANAN_HARI` satu di moda carrier | `L2.E6.HARI_JALAN` | bisa |
| 24 | OPS-39, OPS-42 | `UKURAN_DROP`, `DROP_TRIP`, `KAP_MUAT` satu | `L2.E1.DROP`, `L2.E1.TRIP` | bisa |
| 25 | OPS-29 | `KAP_MUAT` diisi langsung di engine | `L2.E1.TRIP` | bisa |
| 26 | OPS-42 | isi per trip semua segmen | `L3.OPS42.TRIP_BBM`, `TRIP_GAS` | bisa |
| 27 | OPS-42 | `TRIP_PER_HARI` tabung satu | `L2.E6.HARI_JALAN` | bisa |
| 28 | OPS-44 | produktivitas satu di kombinasi tanpa volume | `L3.OPS44.JAM_OP_PLAN` | bisa |
| 29 | OPS-44 | stok material pembuka tanpa pemakaian | `L2.E7.HARGA_RATA` | bisa |
| 30 | OPS-58, PRD-65 | luas unit/produk diisi di sel engine untuk pool berbasis luas | `L2.E5.ALOKASI`, `L2.E3.ALOKASI` | bisa secara teknis; dicabut berarti pool itu masuk kapasitas menganggur (keputusan pemilik) |
| 31 | PRD-10, PRD-14, PRD-16, PRD-59, OPS-78, PRD-12 | rendemen tahap yang tidak dilalui diisi satu atau 100% | `L2.E3.INPUT_STASIUN` | BELUM (kelas a ragu) |
| 32 | OPS-39 | armada dan awak sendiri (8 pickup, 1 sopir) | `L2.E6.UPAH_ARMADA` | BELUM (kelas b) |
| 33 | OPS-44 | regu survei dan pool lapangan kecil | `L2.E7.FAKTOR_SERAP`, upah proyek | BELUM (kelas a ragu dan kelas b) |
| 34 | OPS-73 | SSP perangkat satu, umur satu | `L2.E10.ALOK_PERANGKAT`, `PENY_PERANGKAT` | BELUM (kelas b) |

Uji coba di salinan sementara (masukan back test tidak diubah): mencabut butir 5, 11, dan 20 memberi `CEK_NERACA` GALAT di registry lama dan 0 di registry baru (PRD-24 galat 519 → 0, PRD-17 666 → 6 memo, OPS-70 193 → 0). Butir lain dinilai dari rumus saja.

Ringkas: 30 butir bisa dicabut (dua dengan catatan isian mewakili kemasan nyata, satu dengan keputusan pemilik), 4 butir belum.

## 5. Belum selesai (diperbarui paket kerja ketujuh, 20 Des 2026; `kerja/SISA-REGISTRY-7.md` butir C)
- Paket kelima: `L3.PRD17.PENY_CETAKAN_UNIT` dan `L3.PRD57.DEV_BOE` dijaga kelas a (`alat/data/penjaga.csv` 913 baris).
- Paket ketujuh (`alat/tambal_sisa7.py`, butir C; kolom aksi CSV untuk delapan baris ini kini `JAGA_A`):
  - **7 pembagi di CEK: dijaga.** Validator kini mengizinkan bentuk baku `JIKA(d, a / d, L1.0.NOL)` di CEK (syarat persis sama dengan
    pembagi, pembagian di tingkat atas argumen kedua, tanpa konstanta nol lain); bentuk lain tetap ditolak (`uji_periksa.py`: satu kontrol
    positif dan enam mutasi negatif). Baris: `L3.OPS37.CEK_BBM_KM`, `L3.OPS42.CEK_VOLUME_E1_E6_BBM`, `..._GAS` (dua pembagi),
    `L3.OPS44.CEK_LABA_KONTRAK`, `L3.PRD05.CEK_KARUNG`, `L3.PRD19.CEK_PCS`. Galat 15 sel (OPS-37 12, PRD-19 3) kini bernilai sisi lain cek.
  - **19 kelas a ragu: 1 dijaga, 18 tetap.**
    - Dijaga: `L2.E8.TERSERAP_PCT`. Tanpa jam kapasitas tidak ada jam yang bisa menyerap upah, jadi porsi terserap nol dan seluruh upah
      langsung engine itu masuk `BENCH` (pos menganggur yang sudah ada, pola sama dengan pool tanpa basis §13). Uang tidak hilang.
      Uji `uji_sisa7.py` C54 (OPS-54 tanpa jam kapasitas: bench = SDM langsung) dan dua mutasi.
    - Tetap, dengan alasan:
      - `FAKTOR_SERAP` 11 engine: kapasitas normal kosong berarti kapasitas normal belum ditetapkan; nol = seluruh overhead tetap ke
        menganggur, satu = serap penuh. Itu kebijakan (PSAK 14 kapasitas normal), bukan hasil yang pasti benar.
      - `INPUT_STASIUN` E2 (reject penuh) dan E3 (rendemen diisi nol): input yang dibutuhkan tak hingga; nol menghilangkan bahan. Galat
        adalah sinyal yang benar. Tahap yang tidak dilalui sudah ditangani rute (§14).
      - `L2.E1.BELI_UNIT`: faktor terima kosong berarti isian kurang; pembelian nol menghilangkan biaya.
      - `L2.E7.PROGRES_KUM`: anggaran biaya kosong; pendapatan nol bukan perlakuan PSAK 72 (bila hasil tidak dapat diukur andal,
        pendapatan diakui sebesar biaya yang terpulihkan).
      - `L3.OPS41.UMUR_EFEKTIF` (jarak tempuh nol = umur tak hingga, bukan nol) dan `L3.OPS41.PELEPASAN_UNIT` (pola per masa).
      - `L3.OPS32.GARANSI_DARI_SERVIS`: biaya servis dibagi pendapatan lalu dikali pendapatan lagi; produk tanpa pendapatan bulan itu
        kehilangan biaya servisnya. Perbaikan yang benar adalah membebankan biaya servis langsung, bukan penjaga.
  - **63 pembagian uang tanpa pos penampung sisa (65 dikurangi dua yang dijaga paket kelima): TIDAK diubah; usulan di bagian 6.**

## 6. Usulan untuk 63 pembagian uang tanpa pos sisa (keputusan pemilik; tidak ada yang diterapkan)
Semua kelompok hanya bermasalah bila pembaginya nol. Di data rekaan 80 paket tidak ada yang nol, jadi pilihan mana pun tidak mengubah
angka rekaan dan kunci tangan; yang berubah hanya perilaku saat isian kosong.

| Kelompok | Jumlah | Contoh baris | Pilihan | Akibat |
|---|---|---|---|---|
| 1. Upah langsung per objek biaya (dan memo bagian variabelnya) | 14 | `UPAH_PRODUK` E1/E2/E3/E8, `UPAH_H` E4, `UPAH_T` E5, `UPAH_ARMADA` E6, `UPAH_KANAL` E12, `UPAH_VAR_*` | (a) sisa ke beban kapasitas menganggur engine (`IDLE`, pola §13); (b) ke pos tenaga menganggur seperti `L2.E8.BENCH`; (c) biarkan galat | (a)/(b): laba tetap, beban pokok turun, beban menganggur naik sebesar upah tanpa jam; neraca tetap seimbang. (c): galat sampai neraca (sinyal isian kurang) |
| 2. Varians biaya produksi | 3 | `VARIANS_P` E2/E3, `VARIANS_H` E4 | (a) varians tanpa produksi langsung beban pokok periode; (b) ke menganggur; (c) biarkan | (a) sesuai praktik varians tidak terserap; laba sama, letak di beban pokok |
| 3. Bagian variabel beban pokok (memo) | 2 | `HPP_VAR` E2/E3 | (a) penjaga kelas a (memo nol); (b) pakai biaya per unit bulan lalu bila jual dari stok tanpa produksi | memo impas saja; (b) lebih tepat tetapi rumus baru |
| 4. Selisih PPN harga transaksi | 2 | `PPN_HT_SELISIH` E2/E3 (dibagi tarif PPN) | (a) penjaga kelas a: tarif nol berarti tidak ada PPN, selisih nol | tampaknya benar secara akuntansi; usul diterapkan bila pemilik setuju |
| 5. Uang per masa atau per cadangan | 19 | `KEM_PENY` E3, `AMORT_HAK`, `TAMBAH_PROVISI`, `AMORT_KONTEN` E5, `DOCKING_AMORT_BUKA`, `PENY_UNIT_BUKA` E6, lima baris E10, `PRD59.PENY_JALAN`, `PRD80.PROVISI_BULAN`, `OPS56.SEWA_EFEKTIF`, deplesi PRD-45/PRD-57 | (a) masa sisa nol: seluruh sisa saldo dibebankan bulan itu; (b) nol (saldo tidak pernah habis); (c) biarkan | (a) praktik umum (habiskan sisa nilai di akhir masa); (b) menyimpan aset tanpa beban |
| 6. Pos FSLI dan memo lapis khusus | 13 | `OPS43.F_TKBM`, `OPS51.F_SPP`, `PRD57.FSLI_*`, `PRD59.FSLI_21`, `PRD77.F_SUSUT_BAHAN`, `PRD80.FSLI_*` | (a) penjaga kelas a (memo nol); (b) biarkan | tidak sampai laporan; (a) menghilangkan galat memo saja |
| 7. Memo rupiah yang masuk engine | 7 | `L2.E11.BIAYA_ALOKASI`, `L2.E7.NILAI_RAB`, `OPS44.BEBAN_MOBIL`, `PRD57.BAGIAN_MITRA`, `PRD80.AMORT_TOP/KAT/TA` | per baris: sisa ke pos menganggur engine tujuan, atau biarkan | sampai laporan lewat engine; perlu keputusan per baris |
| 8. Alokasi harga transaksi dan tarif bersama | 3 | `L2.E10.ALOK_PERANGKAT` (SSP), `L2.E10.BIAYA_JAM`, `L2.E7.HARGA_KONTRAK` | (a) SSP nol: seluruh harga ke kewajiban berulang; (b) biarkan | PSAK 72 alokasi menurut SSP relatif; tanpa SSP tidak ada dasar, sebaiknya tetap galat |

Rincian id per kelompok: kolom `aksi` = `TETAP` di `kerja/PENJAGA-PEMBAGI.csv`.

## Kemajuan (berkas kerja)
- [x] garis dasar 79 paket `/tmp/gd_penjaga` (hasil.csv, galat.csv, salinan bp dan paket awal)
- [x] inventaris dan rencana; `alat/tambal_penjaga.py` di `alat/bangun_semua.sh` sesudah `tambal_gerak.py`; BP-SKEMA §13
- [x] bukti 2, 3, 4, 7
- [x] bukti 5 dan 6 dijalankan ulang sesudah rencana final (911 baris); semua lulus
