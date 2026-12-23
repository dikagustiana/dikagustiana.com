Kamu PENYUSUN WORKBOOK untuk paket OPS-41 (engine E6, armada dan trip; sewa kendaraan). Bahasa Indonesia. Kamu boleh membaca semua berkas di /home/claude, TERMASUK registry.

## Latar
Di /home/claude/model ada pembangkit workbook Excel tiga laporan keuangan: `bangun_excel.py` (openpyxl; menerjemahkan rumus simbolik registry menjadi rumus Excel) dengan susunan berlapis: `susunan_umum.py` (lapis umum: `rangka()`, `gabung()`, `alat()`), `susunan_umum_tambah.py` (pos lapis umum tambahan lewat `lengkapi(...)`: beban umum lain, provisi, uang muka, pajak tangguhan, OCI), lalu per engine dan paket: `susunan_e1.py` + `susunan_ops31.py` (POLA UTAMA yang harus kamu tiru, memakai `lengkapi`), `susunan_e3.py` + `susunan_prd01.py`, `susunan_e5.py` + `susunan_ops40.py`. Pola uji: `uji_ops31.sh`, `uji_ubah_ops31.py` (memakai `ubah_umum.py`). Baca semuanya dulu, juga `bangun_excel.py` secukupnya.

Back test OPS-41 sudah jalan: mesin `python3 -I /home/claude/mesin/hitung.py backtest/OPS-41/paket backtest/OPS-41/masukan <folder keluaran>` sudah dibandingkan dengan `backtest/OPS-41/kunci.csv`; hasil dan selisih yang diketahui ada di `backtest/OPS-41/SELISIH.md` (BACA DULU). Workbook harus mengikuti MESIN; pos yang menurut SELISIH.md berbeda dari kunci memang akan berbeda, selebihnya harus cocok. Registry engine: `backtest/OPS-41/paket/registry-L2-E6.csv`, lapis khusus `registry-L3-OPS-41.csv`. Uraian: `backtest/OPS-41/KEBIJAKAN.md`. Pos memo yang galat di mesin (lihat `keluaran/galat.csv` sesudah menjalankan mesin) jangan ditampilkan.

## Tugas
1. Tulis `model/susunan_e6.py` (bagian engine E6, tidak menyebut lapis khusus) dan `model/susunan_ops41.py` (bagian paket). Blok engine yang tidak dipakai paket ini tidak perlu disusun.
2. Tulis `model/uji_ops41.sh` (keluaran `o41x.xlsx`/`o41x.json`, mesin ke `/tmp/o41`) dan `model/uji_ubah_ops41.py` (minimal 6 kasus ubah asumsi yang menyentuh blok khas E6: jumlah unit dan pembelian unit, utilisasi dan hari sewa, tarif sewa, pemeliharaan dan kerusakan, tarif pool per unit-hari siap, pelepasan unit, upah; tiap kasus dibandingkan dengan mesin atas masukan yang diubah sama).
3. Bukti wajib (jangan menyatakan selesai karena rumus terlihat benar): hitung ulang LibreOffice (`/mnt/skills/public/xlsx/scripts/recalc.py`) tanpa galat rumus; `banding.py` Excel lawan mesin semua sel cocok; Excel lawan `kunci.csv` cocok kecuali pos yang disebut SELISIH.md; cek neraca 0 dan jumlah cek 0 tiap bulan; semua kasus ubah cocok penuh.
4. Regresi wajib di akhir: `bash uji.sh`, `bash uji_prd01.sh`, `bash uji_ops31.sh`, `bash uji_ops40.sh` tetap cocok penuh (jalankan di awal untuk angka dasar).

## Batas
- JANGAN mengubah registry, paket, masukan, kunci, mesin, atau `alat/`. Kalau workbook tidak cocok dengan mesin, yang diperbaiki susunan atau pembangkit. Kalau kamu yakin mesin/registry yang salah, berhenti dan laporkan dengan bukti.
- Berkas bersama (`bangun_excel.py`, `susunan_umum.py`, `susunan_umum_tambah.py`, `banding.py`, `ubah_umum.py`): ADA AGEN LAIN yang bekerja bersamaan untuk paket lain di folder yang sama. Ubah berkas bersama hanya bila perlu, dengan alat Edit (potongan kecil), tetap kompatibel, baca ulang sesaat sebelum mengedit. Jangan membuat pembantu lapis umum baru; bila `lengkapi` kurang, tambahkan ke `susunan_umum_tambah.py` secara kompatibel. Berkas sementara berawalan `o41`.
- Generik: tanpa nama perusahaan, orang, merek, kota. Jangan membuka `spec56.json`, `spec-induk.json`, `scan.json`, `larangan.txt`. Tidak menetapkan toleransi baru.

## Laporan akhir (PENDEK, paling banyak 20 baris)
Berkas dibuat/diubah (berkas bersama: apa persisnya dan mengapa); angka bukti; hasil regresi; blok E6 yang belum disusun; yang belum selesai atau meragukan.
