# PANDUAN BACK TEST DATA NYATA (usulan)

Untuk: pemilik model, dikerjakan sendiri di repo milik pemilik. Perangkat ini tidak pernah melihat data perusahaan.

**Status.** Semua isi folder ini berstatus usulan. Panduan ini **tidak menetapkan toleransi atau ambang** "lulus". Pembanding hanya melaporkan selisih apa adanya. Keputusan selisih itu wajar atau tidak ada pada pemilik.

**Kerahasiaan.** Data buku besar, TB, dan driver perusahaan tetap di repo pemilik. Jangan menyalinnya ke folder `backtest/`, ke zip titik simpan, atau ke percakapan.

---

## 0. Gambaran singkat

Back test ini menguji satu hal: **bila model diberi driver yang benar-benar terjadi, apakah TB yang dihasilkannya mendekati TB yang benar-benar dibukukan?**

Urutannya:

1. Pilih paket (mis. `PRD-03`) dan beberapa bulan yang sudah tutup buku (mis. Jan–Jun tahun lalu).
2. Ambil dua jenis data:
   - **driver** realisasi: volume, harga, jam, orang, tarif;
   - **TB aktual**: saldo pembuka dan saldo akhir tiap bulan.
3. Isi templat, rakit menjadi masukan mesin, lalu jalankan mesin.
4. Bandingkan TB model dengan TB aktual per akun per bulan.
5. Baca selisihnya dan putuskan sendiri: salah driver, salah peta akun, beda kebijakan, atau rumus model yang perlu ditinjau.

Semua bulan diberi status `BP`. Model **menghitung** bulan-bulan itu dari driver, tidak menyalin angka aktual. Baris bertipe AKTUAL hanya dibaca di bulan berstatus AKTUAL (MESIN.md §3), jadi untuk uji ini baris itu tidak berpengaruh, kecuali register: tanggal perolehan aset, harga perolehan awal, dan akumulasi awal.

---

## 1. Siapkan templat kosong

```
python3 -I datanyata/buat_templat.py <KODE> <folder kerja> --periode 2026-01..2026-06
```

- `<folder kerja>` sebaiknya di luar `backtest/`, mis. `data-nyata/<KODE>/` di repo pemilik.
- `--periode` diisi bulan historis yang diuji. Tanpa opsi ini, label `2027-01..2027-03` dipakai dan ada peringatan.

Keluaran ada enam berkas. Semua tanpa angka. Rincian kolom: `FORMAT-PEMBANDING.md`.

| Berkas | Isi |
|---|---|
| `isian-driver.csv` | satu baris per input paket × anggota × bulan; kolom `nilai` diisi |
| `anggota.csv` | daftar dimensi: produk, kanal, stasiun, bahan, aset, fasilitas, dan seterusnya |
| `saldo-awal.csv` | saldo pembuka per baris SALDO (dan stok kuantitas pembuka) |
| `peta-akun.csv` | akun usulan model, dengan kolom kosong untuk kode akun perusahaan |
| `tb-aktual.csv` | judul kolom TB aktual: `kode_akun, nama_akun, AWAL, <bulan>...` |
| `periode.csv` | bulan yang diuji, status `BP` |

Kolom berawalan `bantu_` hanya penjelas. Mesin dan pembanding tidak membacanya.

**Urutan kerja yang disarankan:**
1. Isi `anggota.csv` lebih dulu.
2. Bangkitkan ulang templat dengan `--anggota`, supaya `isian-driver.csv` langsung berisi satu baris per kombinasi anggota:

   ```
   python3 -I datanyata/buat_templat.py <KODE> <folder kerja> --periode 2026-01..2026-06 --anggota <folder kerja>/anggota.csv
   ```

   `anggota.csv` yang diberikan lewat `--anggota` tidak ditimpa. Lima berkas lain ditimpa, jadi isi `isian-driver.csv` sesudah langkah ini.

---

## 2. Data yang diambil

### 2a. Dari buku besar / TB

| Data | Dipakai untuk |
|---|---|
| TB per akhir bulan sebelum bulan pertama (saldo pembuka) | kolom `AWAL` di `tb-aktual.csv` → menjadi `tb_awal.csv` mesin |
| TB per akhir tiap bulan yang diuji | kolom bulan di `tb-aktual.csv` → pembanding |
| Rincian saldo pembuka per dimensi | `saldo-awal.csv` |
| Register aset tetap (tanggal perolehan, harga, akumulasi, umur, tujuan pabrik/jual/umum) | `isian-driver.csv` baris `L1.11.*` dan anggota `a` |
| Perjanjian kredit (plafon, bunga, angsuran) dan kontrak sewa | baris `L1.12.*`, anggota `f` dan `l` |

Rincian saldo pembuka per dimensi mencakup:
- piutang per kanal;
- stok bahan per bahan (nilai dan kuantitas);
- barang dalam proses dan barang jadi per produk;
- utang gaji/BPJS/THR per kelompok SDM;
- pinjaman per fasilitas;
- aset per aset.

**Tanda angka:** debit positif, kredit negatif, dalam rupiah penuh. Desimal memakai titik, tanpa pemisah ribuan. Bila ekspor TB memisahkan kolom debit dan kredit, hitung `saldo = debit − kredit`.

### 2b. Dari operasi (driver)

Kolom `bantu_sumber_saran` dan `bantu_pemilik_data` di `isian-driver.csv` memberi saran sumber per baris. Sumbernya kolom `sumber_aktual`/`pemilik` registry; bila kosong, dari kode langkah proses atau satuan. Contoh umum:
- **penjualan:** volume per produk × kanal dan harga dari faktur; potongan dan retur dari kebijakan dagang dan laporan retur;
- **produksi:** jam mesin dan jam orang per unit, resep, reject, dan energi per unit dari laporan produksi, lembar batch, dan meter;
- **SDM:** jumlah orang, gaji pokok, dan tunjangan per kelompok dari daftar gaji;
- **beban umum:** rata-rata bulanan dari buku besar;
- **modal kerja:** hari piutang, utang, dan stok dari umur saldo historis;
- **pajak:** tarif dari peraturan, porsi kena PPN dari faktur.

Persen ditulis sebagai pecahan: `0.11` berarti 11%. Format bulan dan teks enum mengikuti `backtest/KONTRAK.md`. Contoh lengkap: `backtest/PRD-03/ISIAN-MINIMUM.md`.

### 2c. Kelas isian (kolom `bantu_kelas`)

| Kelas | Arti |
|---|---|
| `WAJIB / DIANJURKAN / AMAN KOSONG (ISIAN-MINIMUM)` | diambil dari `ISIAN-MINIMUM.md` paket, bila ada (saat ini hanya PRD-03) |
| `JANGAN DIISI (diisi lapis 3)` | sel engine yang diisi baris lapis 3 lewat `masuk_ke`; isi baris lapis 3-nya |
| `AMAN KOSONG (menurut catatan registry)` | catatan registry menyebut blok netral bila kosong |
| `AKTUAL REGISTER` / `AKTUAL` | lihat bagian 0 |
| `BELUM DIKLASIFIKASI` | belum ada daftar isian minimum untuk paket ini; pemilik menilai sendiri |

Input yang tidak diisi bernilai kosong, dan kosong dihitung nol. Jadi blok yang tidak relevan boleh dibiarkan kosong. Pembagi tanpa penjaga bisa menghasilkan `GALAT` bila penyebutnya nol (MESIN.md §9.3), mis. produk yang tidak diproduksi di satu bulan. Bila itu terjadi, sel `GALAT` di keluaran mesin menunjukkan asalnya.

---

## 3. Memetakan akun TB perusahaan ke akun usulan

Buka `peta-akun.csv`. Tiap baris adalah satu akun usulan model (`akun_usulan`, `nama_akun_usulan`, `jenis_akun_usulan`). Kolom `bantu_dipakai_paket` menandai akun yang dibawa baris registry paket ini.

1. Isi `kode_akun_perusahaan` dengan kode akun buku besar perusahaan.
   - Beberapa akun perusahaan untuk satu akun usulan: tulis dipisah `;` (mis. `1101;1102`).
   - Satu kode perusahaan sebaiknya muncul **sekali saja** di seluruh peta. Bila muncul dua kali, pembanding menghitungnya penuh di kedua tempat dan menandainya di `catatan`.
2. Bila satu akun perusahaan mencakup beberapa akun usulan (mis. persediaan barang dalam proses dan barang jadi digabung di buku besar), isi `grup_banding` dengan nama yang sama di baris-baris akun usulan itu. Tulis kode perusahaannya di salah satu baris saja. Pembanding menjumlah sisi model dalam grup lalu membandingkannya sekali.
3. Akun usulan yang tidak ada padanannya: biarkan kosong. Akun itu dilaporkan `TANPA PETA`.
4. Akun perusahaan yang tidak dipetakan ke mana pun tetap dilaporkan sebagai `AKTUAL TANPA PADANAN`, tidak dibuang.

Hal yang perlu diketahui sebelum memetakan (MESIN.md §6):
- **TB model bukan pembukuan berpasangan.** Akun neraca diambil dari baris SALDO. Akun laba rugi adalah saldo awal ditambah arus.
- **Biaya produksi muncul dua kali.** TB model keseluruhan tidak seimbang, karena biaya produksi diakunkan menurut sifat (upah, listrik, penyusutan pabrik) dan lagi lewat HPP, afkir, dan kapasitas menganggur. Pemilik perlu memilih padanan akun beban produksi perusahaan, atau memakai `grup_banding`, dan menuliskan pilihannya di `bantu_catatan`.
- **Akun reklasifikasi** (menganggur, biaya bersama diserap) bisa tampil ganda. Ini keputusan pemilik yang masih terbuka.
- **Akun laba rugi berupa saldo tahun berjalan (YTD).** Saldonya ditutup di Januari. Pembanding juga menyajikan mutasi bulan.

---

## 4. Mengisi templat

| Berkas | Cara mengisi |
|---|---|
| `anggota.csv` | satu baris per anggota (produk, kanal, ...) |
| `isian-driver.csv` | isi kolom `nilai` |
| `saldo-awal.csv` | isi `nilai` (rupiah atau kuantitas pembuka) |
| `tb-aktual.csv` | satu baris per akun perusahaan; `AWAL` = saldo akhir bulan sebelum bulan pertama, lalu satu kolom per bulan (saldo akhir bulan) |
| `periode.csv` | biasanya tidak diubah; `hari_kalender` boleh kosong (mesin memakai kalender) |

Rincian per berkas:
- **`anggota.csv`:**
  - baris dengan `bantu_nama_wajib = ya` berisi nama yang dirujuk rumus registry (mis. stasiun `oven`, kelompok `LANGSUNG`). Pakai nama itu persis, atau hapus barisnya bila tidak ada di perusahaan;
  - pool `g` harus mengikuti urutan di `bantu_keterangan`;
  - atribut ditulis `ID=NILAI;ID=NILAI`. Calonnya ada di `bantu_atribut_saran`.
- **`isian-driver.csv`:**
  - nilai yang tetap sepanjang horizon boleh ditulis sekali dengan `periode` = `*`. Hapus atau kosongkan baris per bulannya, karena isian bulan menimpa `*`;
  - indeks yang masih `<isi anggota x>` harus diganti nama anggota sebelum diberi nilai.
- **`saldo-awal.csv`:** saldo pembuka harus cocok dengan `AWAL` TB, dan neraca pembuka harus seimbang.
- **`tb-aktual.csv`:** boleh juga format panjang `kode_akun, nama_akun, periode, saldo`, dengan `periode = AWAL` untuk saldo pembuka.

---

## 5. Merakit masukan dan menjalankan mesin

```
python3 -I datanyata/rakit_masukan.py <folder kerja> <folder kerja>/masukan
python3 -I mesin/hitung.py backtest/<KODE>/paket <folder kerja>/masukan <folder kerja>/keluaran
```

`rakit_masukan.py` menulis `isian.csv`, `anggota.csv`, `saldo_awal.csv`, `tb_awal.csv`, dan `periode.csv` sesuai `backtest/KONTRAK.md`. Laporannya ada di `rakit-laporan.txt`.

Cara kerjanya:
- baris bernilai kosong dibuang;
- `tb_awal.csv` = kolom `AWAL` dijumlah per akun usulan menurut peta;
- bila bulan pertama Januari, saldo laba rugi tahun lalu dipindah ke akun saldo laba, dan pemindahan itu dilaporkan;
- tidak ada angka yang dikoreksi. Jumlah `tb_awal` yang tidak nol, akun `AWAL` tanpa peta, dan kode ganda hanya dilaporkan;
- bila pemilik menyusun `tb_awal.csv` sendiri dan menaruhnya di folder kerja, berkas itu yang dipakai.

Periksa dulu `keluaran/galat.csv` (galat dan peringatan) dan `keluaran/ringkas.txt`, termasuk `CEK_NERACA` per bulan.

---

## 6. Menjalankan pembanding

```
python3 -I datanyata/banding_aktual.py <folder kerja>/keluaran <folder kerja>/tb-aktual.csv <folder kerja>/peta-akun.csv <folder kerja>/banding.csv --tb-awal <folder kerja>/masukan/tb_awal.csv
```

Keluarannya dua berkas:
- `banding.csv`: per akun (atau grup) per bulan;
- `banding_ringkas.csv`: per kelompok laporan (NERACA / LABA RUGI / MEMO), jenis akun, dan bulan.

## 7. Membaca hasil

**`banding.csv`:**
- `selisih` = model − aktual;
- `selisih_mutlak` = |selisih|;
- `selisih_persen` = selisih ÷ |aktual| × 100. Kosong bila aktual nol atau tidak ada;
- `model_mutasi`, `aktual_mutasi`, dan `selisih_mutasi` = perubahan saldo dalam bulan itu. Kolom ini berguna untuk akun laba rugi (bulan ini, bukan YTD), dan untuk melihat apakah selisih neraca muncul di satu bulan lalu terbawa.

**`status`** hanya menyatakan ketersediaan data, **bukan** lulus/gagal:

| Status | Arti |
|---|---|
| `DIBANDINGKAN` | ada nilai model dan aktual |
| `TANPA PETA` | akun model belum diberi kode perusahaan; selisih = nilai model |
| `AKTUAL TANPA PADANAN` | akun perusahaan tidak dipetakan; selisih = −aktual |
| `TIDAK ADA DI MODEL` | akun dipetakan, tetapi mesin paket ini tidak menghitung akun itu |
| `AKTUAL TIDAK ADA` | kode dipetakan, tetapi tidak ada di `tb-aktual.csv` untuk bulan itu |
| `MODEL GALAT` | sel model `GALAT`; lihat `galat.csv` |

**Saran membaca (bukan aturan):**
1. Bereskan `TANPA PETA`, `AKTUAL TANPA PADANAN`, dan `AKTUAL TIDAK ADA` dulu. Itu soal peta, bukan soal model.
2. Lihat ringkasan neraca: jumlah aset, liabilitas, dan ekuitas model lawan aktual per bulan.
3. Urutkan `banding.csv` menurut `selisih_mutlak`. Telusuri yang terbesar ke drivernya. Untuk satu sel model, pakai `python3 -I mesin/alat_analisis/lacak.py <KODE> <id> [t]`.
4. Klasifikasikan tiap selisih yang dinilai penting, dengan pola yang sama seperti `SELISIH.md` back test rekaan:

   | Klasifikasi | Contoh |
   |---|---|
   | salah driver | data yang diisi keliru atau kurang |
   | salah peta | akun dipetakan ke padanan yang salah |
   | beda kebijakan | perusahaan membukukan dengan cara lain, mis. akrual, kapitalisasi |
   | rumus perlu ditinjau | dicatat sebagai usulan perbaikan registry; jangan langsung mengubah registry |

5. Tidak ada angka "cukup dekat" yang ditetapkan di sini. Bila pemilik ingin memakai batas, batas itu keputusan pemilik dan ditulis terpisah.

---

## 8. Batas perangkat ini

- Pembanding bekerja di tingkat akun TB. Pos laporan (`hasil.csv`, mis. `L1.15.PENDAPATAN`) tidak dibandingkan dengan laporan keuangan perusahaan. Itu bisa ditambahkan kemudian lewat pemetaan pos.
- Kelas wajib/pilihan baru tersedia untuk PRD-03. Untuk paket lain, sebagian besar input `BELUM DIKLASIFIKASI`.
- Lingkup anggota di templat adalah penyederhanaan aturan MESIN.md §3.1. Di paket multi-engine, periksa kolom `lingkup` di `anggota.csv`, terutama kanal (`c`) bersama lapis 1.
- Kode akun perusahaan yang harus dibagi ke beberapa akun usulan dengan porsi tidak didukung. Pakai `grup_banding`.
- Back test ini mereproduksi bulan lampau dengan driver yang diketahui. Ini bukan uji kemampuan meramal. Uji di luar sampel (driver dari rencana, dibandingkan dengan realisasi kemudian) adalah langkah lain.
