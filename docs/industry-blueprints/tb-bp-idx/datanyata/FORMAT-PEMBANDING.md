# FORMAT BERKAS BACK TEST DATA NYATA (usulan)

Semua CSV: UTF-8, pemisah koma, angka memakai titik desimal tanpa pemisah ribuan, rupiah penuh, persen sebagai pecahan (`0.11` = 11%), saldo TB debit positif dan kredit negatif. Kolom "Dibaca oleh" menyebut program yang memakai kolom itu. Kolom berawalan `bantu_` hanya penjelas dan tidak dibaca program mana pun.

Program:
- `buat_templat.py`: membuat templat kosong;
- `rakit_masukan.py`: templat terisi → masukan mesin (`backtest/KONTRAK.md` butir 1–5);
- `mesin/hitung.py`: menghitung;
- `banding_aktual.py`: membandingkan TB model dengan TB aktual.

## 1. Templat (keluaran `buat_templat.py <KODE> <folder> [--periode ..] [--anggota ..]`)

### 1.1 `isian-driver.csv` → `isian.csv`
Satu baris per input (tipe ASUMSI atau AKTUAL di `DAFTAR-INPUT.csv`) × kombinasi anggota × periode. Tanpa `--anggota`, indeks berisi tempat isi `x=<isi anggota x>`.

| Kolom | Dibaca oleh | Isi |
|---|---|---|
| `id` | rakit → mesin | id baris registry |
| `indeks` | rakit → mesin | `huruf=anggota\|huruf=anggota`; kosong untuk skalar |
| `periode` | rakit → mesin | `YYYY-MM` atau `*` (semua bulan; isian bulan menimpa `*`) |
| `nilai` | rakit → mesin | **diisi pemilik**; kosong = tidak diisi (dibuang saat dirakit) |
| `bantu_label` | – | label registry |
| `bantu_satuan` | – | satuan registry |
| `bantu_tipe` | – | ASUMSI / AKTUAL |
| `bantu_dimensi` | – | huruf dimensi baris |
| `bantu_kelas` | – | lihat PANDUAN §2c |
| `bantu_sumber_saran` | – | kolom `sumber_aktual` registry; bila kosong, diturunkan dari kode `langkah` atau satuan |
| `bantu_pemilik_data` | – | kolom `pemilik` registry |
| `bantu_boleh_bintang` | – | `ya` bila nilai lazimnya tetap (teks, tanggal, daftar, register), sehingga cukup diisi sekali dengan `*` |
| `bantu_catatan` | – | catatan registry, ditambah keterangan pengisi lapis 3 (`masuk_ke`) |

### 1.2 `anggota.csv` → `anggota.csv`
| Kolom | Dibaca oleh | Isi |
|---|---|---|
| `dimensi` | rakit → mesin | huruf dimensi |
| `lingkup` | rakit → mesin | `L1`, `E<n>`, atau `L3` (MESIN.md §3.1) |
| `anggota` | rakit → mesin | **diisi pemilik**, satu baris per anggota; baris kosong dibuang |
| `atribut` | rakit → mesin | `ID=NILAI;ID=NILAI`, boleh kosong |
| `bantu_baris_dimensi` | – | id baris DIMENSI asal |
| `bantu_keterangan` | – | catatan registry; untuk pool `g`, urutan wajib menurut `SUSUN_g` |
| `bantu_atribut_saran` | – | id baris yang dipakai sebagai atribut anggota huruf ini |
| `bantu_nama_wajib` | – | `ya` = nama anggota dirujuk rumus registry; tulis persis atau hapus barisnya |

### 1.3 `saldo-awal.csv` → `saldo_awal.csv`
Isinya baris bertipe SALDO, ditambah baris lain yang dibaca lewat `AWAL()`/`SEBELUM_YTD()`. Baris subtotal dan teks tidak dimasukkan.

| Kolom | Dibaca oleh | Isi |
|---|---|---|
| `id` | rakit → mesin | id baris |
| `indeks` | rakit → mesin | seperti 1.1 |
| `nilai` | rakit → mesin | **diisi pemilik**: saldo atau kuantitas pembuka; kosong = nol |
| `bantu_label` | – | label registry |
| `bantu_satuan` | – | satuan registry |
| `bantu_jenis_baris` | – | `SALDO`, `KUANTITAS dibaca AWAL`, atau lainnya |
| `bantu_akun` | – | akun penampung |
| `bantu_kelas` | – | saran pengisian |

### 1.4 `peta-akun.csv` (dibaca `rakit_masukan.py` dan `banding_aktual.py`)
Satu baris per akun usulan (`AKUN-TB.csv` paket; bila tidak ada, `paket/akun-tb-usulan.csv`).

| Kolom | Dibaca oleh | Isi |
|---|---|---|
| `akun_usulan` | rakit, banding | kunci akun usulan (sama dengan `akun` di `tb_akhir.csv`) |
| `nama_akun_usulan` | rakit (cari saldo laba), banding | nama akun usulan |
| `jenis_akun_usulan` | rakit, banding | aset / liabilitas / ekuitas / pendapatan / beban / memo |
| `kode_akun_perusahaan` | rakit, banding | **diisi pemilik**; beberapa kode dipisah `;`; kosong = tanpa peta |
| `grup_banding` | banding | opsional; akun usulan bergrup sama dijumlah dan dibandingkan sekali |
| `bantu_kelompok_laporan` | – | NERACA / LABA RUGI / MEMO |
| `bantu_dipakai_paket` | – | `ya` bila ada baris registry paket yang membawa akun ini |
| `bantu_pos_laporan` | – | id pos `POS-LAPORAN.csv` yang berakun ini |
| `bantu_nama_akun_perusahaan` | – | bebas |
| `bantu_catatan` | – | alasan pemetaan |

### 1.5 `tb-aktual.csv` (dibaca `rakit_masukan.py` untuk kolom AWAL, dan `banding_aktual.py`)
Format lebar (templat):

| Kolom | Isi |
|---|---|
| `kode_akun` | kode akun buku besar perusahaan |
| `nama_akun` | nama akun perusahaan (hanya untuk laporan) |
| `AWAL` | saldo akhir bulan sebelum periode pertama |
| `YYYY-MM` (satu per periode) | saldo akhir bulan itu |

Format panjang juga diterima: `kode_akun, nama_akun, periode, saldo`, dengan `periode = AWAL` untuk saldo pembuka. Kode yang muncul lebih dari sekali dijumlah.

### 1.6 `periode.csv` → `periode.csv`
Kolomnya `periode`, `hari_kalender` (boleh kosong), dan `status` (`BP`; `AKTUAL` hanya bila sengaja).

## 2. Keluaran `rakit_masukan.py <folder templat> <folder masukan>`
- `isian.csv`, `anggota.csv`, `saldo_awal.csv`, `tb_awal.csv`, `periode.csv`: format `backtest/KONTRAK.md`.
- `rakit-laporan.txt` berisi:
  - jumlah baris;
  - galat yang menghentikan rakit: indeks belum diisi, periode tidak dikenal, status salah;
  - catatan yang tidak menghentikan rakit: isian ganda, `*` ditimpa bulan, kode ganda, AWAL tanpa peta, pemindahan tutup tahun, `TB_AWAL TIDAK NOL`.

## 3. Keluaran `banding_aktual.py <keluaran mesin> <tb-aktual.csv> <peta-akun.csv> <keluar.csv> [--tb-awal <tb_awal.csv>]`

### 3.1 `<keluar.csv>`: satu baris per kunci banding × periode mesin, ditambah akun aktual tanpa padanan
| Kolom | Isi |
|---|---|
| `kunci_banding` | akun usulan; `GRUP:<nama>` untuk grup; `AKTUAL:<kode>` untuk akun aktual tanpa padanan |
| `akun_usulan` | akun usulan yang dijumlah (dipisah `;`) |
| `nama_akun_usulan` | nama akun usulan |
| `kelompok_laporan` | NERACA / LABA RUGI / MEMO / CAMPURAN / TIDAK DIKETAHUI |
| `jenis_akun` | jenis akun usulan |
| `kode_akun_perusahaan` | kode akun perusahaan yang dijumlah |
| `nama_akun_perusahaan` | nama akun perusahaan |
| `periode` | `YYYY-MM` |
| `model_saldo` | Σ `tb_akhir.csv` akun usulan; `GALAT` bila sel model galat; kosong bila tidak dihitung mesin |
| `aktual_saldo` | Σ saldo tb-aktual kode terpeta; kosong bila tidak ada |
| `selisih` | model − aktual, sisi yang kosong dihitung nol (status menjelaskan); kosong bila model `GALAT` |
| `selisih_mutlak` | \|selisih\| |
| `selisih_persen` | selisih ÷ \|aktual\| × 100; kosong bila aktual nol atau tidak ada |
| `model_mutasi` | saldo bulan ini − bulan lalu, lihat catatan di bawah |
| `aktual_mutasi` | sama, untuk aktual |
| `selisih_mutasi` | model_mutasi − aktual_mutasi |
| `status` | `DIBANDINGKAN`, `TANPA PETA`, `AKTUAL TANPA PADANAN`, `TIDAK ADA DI MODEL`, `AKTUAL TIDAK ADA`, `MODEL GALAT` |
| `catatan` | kode ganda; kode di peta yang tidak ada di tb-aktual |

Catatan mutasi:
- Bulan pertama: model memakai `--tb-awal`, aktual memakai `AWAL`. Bila sumbernya tidak ada, mutasi kosong.
- Akun laba rugi di bulan Januari: bulan lalu dianggap nol (tutup tahun).

### 3.2 `<keluar>_ringkas.csv`: per kelompok laporan × jenis akun × periode
| Kolom | Isi |
|---|---|
| `kelompok_laporan`, `jenis_akun`, `periode` | kunci ringkasan |
| `jumlah_model` | Σ model_saldo (yang ada) |
| `jumlah_aktual` | Σ aktual_saldo (yang ada) |
| `selisih_jumlah` | jumlah_model − jumlah_aktual |
| `jumlah_selisih_mutlak` | Σ \|selisih\| baris |
| `n_dibandingkan` … `n_model_galat` | jumlah baris per status |

Tidak ada kolom lulus/gagal, toleransi, atau ambang. Angka ditulis dengan presisi penuh hasil mesin, tanpa pembulatan.
