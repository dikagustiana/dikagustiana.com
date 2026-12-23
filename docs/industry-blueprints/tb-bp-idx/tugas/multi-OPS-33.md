Kamu PENYUSUN PAKET MULTI-ENGINE untuk OPS-33 (engine E1+E2+E5). Bahasa Indonesia. Kamu boleh membaca semua berkas di /home/claude, TERMASUK registry. Tujuan: workbook Excel tiga laporan keuangan untuk paket OPS-33 dengan data REKAAN tiga bulan (Januari–Maret 2027), terbukti sama dengan mesin hitung.

## Latar (BACA DULU)
- `model/MULTI-ENGINE.md`: cara kerja dan cara pakai pembangkit multi-engine (`model/susunan_multi.py`). Contoh lengkap yang harus ditiru: PRD-04 (`backtest/PRD-04/CATATAN-PAKET.md`, `skenario_prd04/tulis_masukan.py`, `model/susunan_prd04.py`, `model/uji_prd04.sh`, `model/uji_ubah_prd04.py`).
- `tugas/TAMBAHAN.md`: celah yang sudah dikenal dan format laporan akhir.
- Bahan per engine: E1: `backtest/OPS-31/` dan `model/susunan_e1.py`; E2: `backtest/PRD-03/` dan `model/susunan_e2.py`; E5: `backtest/OPS-40/` dan `model/susunan_e5.py`. Paket satu-engine lain dengan engine yang sama juga ada (`ls model/susunan_*.py`).
- Mesin: `python3 -I /home/claude/mesin/hitung.py <paket> <masukan> <keluaran>`; `mesin/MESIN.md` §3.1 menjelaskan lingkup dimensi per engine; format masukan di `backtest/KONTRAK.md`.

## Tugas
1. Siapkan folder: `cd /home/claude && python3 -I alat/siapkan_backtest.py OPS-33 E1+E2+E5`; `mkdir -p skenario_ops33`.
2. Pelajari lapis khusus OPS-33: bisnis apa, apa yang mengalir antar-engine (penjualan internal, biaya bersama, kanal bersama), input apa yang `masuk_ke` sel engine, dimensi per lingkup.
3. Data rekaan `skenario_ops33/tulis_masukan.py` → `backtest/OPS-33/masukan/` (anggota ditulis PER LINGKUP). Wajar (laba tidak absurd, kas tidak absurd), menghidupkan semua input lapis khusus yang bermakna, aliran antar-engine benar-benar hidup, kapasitas sempat menganggur di satu bulan, tarif pool mengikuti kegiatan diisi bila ada. tb_awal berjumlah nol dan selaras saldo_awal. Generik: tanpa nama perusahaan, orang, merek, kota.
4. Mesin ke `backtest/OPS-33/keluaran/`: cek neraca 0 tiap bulan; tidak ada galat di baris yang masuk laporan (galat memo boleh, catat).
5. `model/susunan_ops33.py` (pakai `susunan_multi.gabung` dan susunan engine apa adanya; bila perlu blok engine yang belum disusun, tambahkan sebagai blok PILIHAN di akhir `susunan_<engine>.py` tanpa mengubah baris lama), `model/uji_ops33.sh` (keluaran `o33x.xlsx`/`o33x.json`, mesin ke `/tmp/o33`), `model/uji_ubah_ops33.py` (minimal 6 kasus; sebagian menyentuh lapis khusus, minimal satu mengubah aliran antar-engine).
6. Bukti wajib (jangan menyatakan selesai karena rumus terlihat benar): hitung ulang LibreOffice 0 galat; Excel lawan mesin semua sel cocok; cek neraca 0 dan jumlah cek 0 tiap bulan; semua kasus ubah cocok penuh; regresi di akhir: `bash uji_prd04.sh` dan uji paket percontohan tiap engine yang kamu pakai tetap cocok penuh.
7. `backtest/OPS-33/CATATAN-PAKET.md` (pendek): cerita bisnis rekaan, aliran antar-engine, input lapis khusus yang hidup dan tidak, galat memo, celah registry/mesin BARU dengan bukti, yang belum selesai. Nyatakan jelas: paket ini TIDAK punya kunci hitung tangan.

## Batas
- JANGAN mengubah registry, paket, mesin, `alat/`, atau berkas paket lain. Bila mesin/registry tampak salah, catat dengan bukti dan lanjutkan sejauh bisa; jangan menutupinya dengan angka masukan tanpa mencatat.
- Berkas bersama (`bangun_excel.py`, `susunan_multi.py`, `susunan_umum*.py`, `susunan_e*.py`, `banding.py`, `ubah_umum.py`): ADA AGEN LAIN bekerja bersamaan. Ubah hanya bila perlu, dengan Edit potongan kecil, kompatibel, baca ulang sesaat sebelum mengedit; sesudah mengubah berkas bersama jalankan `bash uji_prd04.sh` dan satu uji paket satu-engine dari tiap engine yang tersentuh.
- Jangan membuka `spec56.json`, `spec-induk.json`, `scan.json`, `larangan.txt`. Tidak menetapkan toleransi baru, tidak melonggarkan pembanding.

## Laporan akhir (paling banyak 8 baris)
Bisnis satu kalimat; aliran antar-engine satu kalimat; sel Excel lawan mesin; jumlah kasus ubah; regresi; berkas bersama yang diubah dan mengapa; jumlah celah BARU; yang belum selesai.
