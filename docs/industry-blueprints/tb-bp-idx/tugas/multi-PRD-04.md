Kamu PERINTIS MULTI-ENGINE. Bahasa Indonesia. Kamu boleh membaca semua berkas di /home/claude, TERMASUK registry. Tujuan: pembangkit workbook mendukung paket yang memakai LEBIH DARI SATU engine, dibuktikan pada paket PRD-04 (engine E2 dan E3) dengan data REKAAN tiga bulan, tanpa merusak 47 workbook satu-engine yang sudah ada.

## Latar
- 55 paket satu-engine sudah atau sedang dikerjakan dengan pola: `alat/siapkan_backtest.py <KODE> <ENGINE>` → `backtest/<KODE>/` (paket, DAFTAR-INPUT, POS-*), data rekaan `skenario_<kode>/tulis_masukan.py` → `backtest/<KODE>/masukan/`, mesin `python3 -I mesin/hitung.py <paket> <masukan> <keluaran>`, susunan `model/susunan_<engine>.py` + `model/susunan_<kode>.py`, uji `model/uji_<kode>.sh` + `model/uji_ubah_<kode>.py`, catatan `backtest/<KODE>/CATATAN-PAKET.md`. Contoh lengkap: PRD-17 (E2), PRD-02 (E3). Baca `tugas/paket-PRD-17.md` dan `tugas/TAMBAHAN.md` untuk standar bukti.
- 25 paket multi-engine ada di `kerja/paket/` (yang punya lebih dari satu `registry-L2-E*.csv`). `model/bangun_excel.py` baris 19–20 menolak paket yang huruf dimensinya dipakai dua lingkup dengan anggota berbeda. `alat/siapkan_backtest.py` hanya menerima satu engine. Mesin (`mesin/hitung.py`, `mesin/MESIN.md`) SUDAH mendukung multi-engine: pelajari bagaimana lingkup dimensi per engine dan antarmuka `L2.IF.*` (termasuk eliminasi antar-engine dan `PRODUK_HILIR`) bekerja di sana.

## Tugas
1. Pelajari PRD-04: lapis khusus, hubungan antara E2 dan E3 (apa yang mengalir dari satu engine ke engine lain), dimensi tiap lingkup.
2. Perluas `alat/siapkan_backtest.py` supaya menerima beberapa engine (mis. `PRD-04 E2+E3`) dengan keluaran yang kompatibel untuk pemakaian satu engine (jalankan ulang pada satu paket satu-engine ke folder sementara dan buktikan keluarannya identik dengan yang ada). Ini satu-satunya berkas di `alat/` yang boleh kamu ubah.
3. Buat data rekaan PRD-04 (`skenario_prd04/tulis_masukan.py` → `backtest/PRD-04/masukan/`), berangkat dari masukan PRD-03 dan PRD-01. Mesin: cek neraca 0 tiap bulan, tanpa galat di baris laporan, aliran antar-engine benar-benar hidup (bukan nol).
4. Perluas `model/bangun_excel.py` (dan bila perlu `susunan_umum.py`, `susunan_umum_tambah.py`, `banding.py`, `ubah_umum.py`) supaya anggota dimensi dibaca per lingkup engine dan susunan dua engine bisa digabung dalam satu workbook (sheet per engine, satu set tiga laporan). Sedapat mungkin pakai ulang `susunan_e2.py` dan `susunan_e3.py` apa adanya; bila harus diubah, perubahan harus kompatibel. Rancang supaya paket dengan engine lain (E1..E12, dua atau tiga engine) memakai mekanisme yang sama: tulis cara pakainya di `model/MULTI-ENGINE.md` (pendek).
5. Tulis `model/susunan_prd04.py`, `model/uji_prd04.sh` (keluaran `p04x.xlsx`/`p04x.json`, mesin ke `/tmp/p04`), `model/uji_ubah_prd04.py` (minimal 6 kasus, termasuk kasus yang mengubah aliran antar-engine).
6. Bukti wajib (jangan menyatakan selesai karena rumus terlihat benar): hitung ulang LibreOffice 0 galat; Excel lawan mesin semua sel cocok; cek neraca 0 dan jumlah cek 0 tiap bulan; semua kasus ubah cocok penuh; DAN regresi penuh `bash model/uji_semua_workbook.sh` (hasil di `/tmp/uji_wb.txt`): semua paket tetap 0 galat rumus dan cocok penuh dengan mesin (PRD-07 lawan kunci memang 107 dari 111). Jalankan regresi itu sekali di awal untuk angka dasar dan sekali di akhir.
7. Tulis `backtest/PRD-04/CATATAN-PAKET.md`: cerita bisnis rekaan, aliran antar-engine, celah registry, yang belum selesai; nyatakan paket ini TIDAK punya kunci hitung tangan.

## Batas
- JANGAN mengubah registry, paket, mesin, atau berkas paket lain. Bila mesin/registry tampak salah, catat dengan bukti dan lanjutkan sejauh bisa.
- Tidak melonggarkan pembanding, tidak menetapkan toleransi baru.
- Generik: tanpa nama perusahaan, orang, merek, kota. Jangan membuka `spec56.json`, `spec-induk.json`, `scan.json`, `larangan.txt`.
- Tidak ada agen lain yang bekerja bersamaan; kamu boleh mengedit berkas bersama, tetapi dengan Edit potongan kecil dan uji regresi sesudahnya.

## Laporan akhir (PENDEK, paling banyak 20 baris)
Rancangan multi-engine dalam 3 kalimat; berkas bersama yang diubah dan mengapa; angka bukti PRD-04; hasil regresi penuh (jumlah paket, ada yang berubah atau tidak); apa yang masih kurang supaya 24 paket multi-engine lain bisa dikerjakan agen paket biasa; celah registry.
