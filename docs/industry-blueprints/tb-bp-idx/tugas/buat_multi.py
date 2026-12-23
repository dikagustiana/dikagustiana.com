"""Berkas tugas agen untuk paket multi-engine. Pakai: python3 buat_multi.py <KODE> <E..+E..>"""
import sys
K, EN = sys.argv[1:3]; k = K.lower().replace('-', ''); aw = k.replace('prd', 'p').replace('ops', 'o')
POLA = {'E1': 'OPS-31', 'E2': 'PRD-03', 'E3': 'PRD-01', 'E4': 'PRD-07', 'E5': 'OPS-40', 'E6': 'OPS-41', 'E7': 'OPS-46', 'E8': 'OPS-54', 'E9': 'OPS-64', 'E12': 'OPS-67'}
es = EN.split('+')
pola = '; '.join(f'{e}: `backtest/{POLA[e]}/` dan `model/susunan_{e.lower()}.py`' for e in es if e in POLA)
baru = [e for e in es if e not in POLA]
tb = ''
if baru:
    tb = f'''
## Engine tanpa susunan: {", ".join(baru)}
Engine ini belum punya paket percontohan, kunci hitung tangan, maupun `model/susunan_{baru[0].lower()}.py`. Sebelum menyusun paket, periksa dulu apakah agen lain sudah membuat `model/susunan_{baru[0].lower()}.py`; bila sudah, pakai dan lengkapi secara kompatibel (blok PILIHAN di akhir). Bila belum, tulis berkas itu dengan pola `model/susunan_e8.py` / `model/susunan_e6.py` (bagian engine saja, tidak menyebut lapis khusus). Catat di CATATAN-PAKET.md bahwa engine ini TIDAK pernah diuji dengan kunci hitung tangan.
'''
t = f'''Kamu PENYUSUN PAKET MULTI-ENGINE untuk {K} (engine {EN}). Bahasa Indonesia. Kamu boleh membaca semua berkas di /home/claude, TERMASUK registry. Tujuan: workbook Excel tiga laporan keuangan untuk paket {K} dengan data REKAAN tiga bulan (Januari–Maret 2027), terbukti sama dengan mesin hitung.

## Latar (BACA DULU)
- `model/MULTI-ENGINE.md`: cara kerja dan cara pakai pembangkit multi-engine (`model/susunan_multi.py`). Contoh lengkap yang harus ditiru: PRD-04 (`backtest/PRD-04/CATATAN-PAKET.md`, `skenario_prd04/tulis_masukan.py`, `model/susunan_prd04.py`, `model/uji_prd04.sh`, `model/uji_ubah_prd04.py`).
- `tugas/TAMBAHAN.md`: celah yang sudah dikenal dan format laporan akhir.
- Bahan per engine: {pola}. Paket satu-engine lain dengan engine yang sama juga ada (`ls model/susunan_*.py`).
- Mesin: `python3 -I /home/claude/mesin/hitung.py <paket> <masukan> <keluaran>`; `mesin/MESIN.md` §3.1 menjelaskan lingkup dimensi per engine; format masukan di `backtest/KONTRAK.md`.
{tb}
## Tugas
1. Siapkan folder: `cd /home/claude && python3 -I alat/siapkan_backtest.py {K} {EN}`; `mkdir -p skenario_{k}`.
2. Pelajari lapis khusus {K}: bisnis apa, apa yang mengalir antar-engine (penjualan internal, biaya bersama, kanal bersama), input apa yang `masuk_ke` sel engine, dimensi per lingkup.
3. Data rekaan `skenario_{k}/tulis_masukan.py` → `backtest/{K}/masukan/` (anggota ditulis PER LINGKUP). Wajar (laba tidak absurd, kas tidak absurd), menghidupkan semua input lapis khusus yang bermakna, aliran antar-engine benar-benar hidup, kapasitas sempat menganggur di satu bulan, tarif pool mengikuti kegiatan diisi bila ada. tb_awal berjumlah nol dan selaras saldo_awal. Generik: tanpa nama perusahaan, orang, merek, kota.
4. Mesin ke `backtest/{K}/keluaran/`: cek neraca 0 tiap bulan; tidak ada galat di baris yang masuk laporan (galat memo boleh, catat).
5. `model/susunan_{k}.py` (pakai `susunan_multi.gabung` dan susunan engine apa adanya; bila perlu blok engine yang belum disusun, tambahkan sebagai blok PILIHAN di akhir `susunan_<engine>.py` tanpa mengubah baris lama), `model/uji_{k}.sh` (keluaran `{aw}x.xlsx`/`{aw}x.json`, mesin ke `/tmp/{aw}`), `model/uji_ubah_{k}.py` (minimal 6 kasus; sebagian menyentuh lapis khusus, minimal satu mengubah aliran antar-engine).
6. Bukti wajib (jangan menyatakan selesai karena rumus terlihat benar): hitung ulang LibreOffice 0 galat; Excel lawan mesin semua sel cocok; cek neraca 0 dan jumlah cek 0 tiap bulan; semua kasus ubah cocok penuh; regresi di akhir: `bash uji_prd04.sh` dan uji paket percontohan tiap engine yang kamu pakai tetap cocok penuh.
7. `backtest/{K}/CATATAN-PAKET.md` (pendek): cerita bisnis rekaan, aliran antar-engine, input lapis khusus yang hidup dan tidak, galat memo, celah registry/mesin BARU dengan bukti, yang belum selesai. Nyatakan jelas: paket ini TIDAK punya kunci hitung tangan.

## Batas
- JANGAN mengubah registry, paket, mesin, `alat/`, atau berkas paket lain. Bila mesin/registry tampak salah, catat dengan bukti dan lanjutkan sejauh bisa; jangan menutupinya dengan angka masukan tanpa mencatat.
- Berkas bersama (`bangun_excel.py`, `susunan_multi.py`, `susunan_umum*.py`, `susunan_e*.py`, `banding.py`, `ubah_umum.py`): ADA AGEN LAIN bekerja bersamaan. Ubah hanya bila perlu, dengan Edit potongan kecil, kompatibel, baca ulang sesaat sebelum mengedit; sesudah mengubah berkas bersama jalankan `bash uji_prd04.sh` dan satu uji paket satu-engine dari tiap engine yang tersentuh.
- Jangan membuka `spec56.json`, `spec-induk.json`, `scan.json`, `larangan.txt`. Tidak menetapkan toleransi baru, tidak melonggarkan pembanding.

## Laporan akhir (paling banyak 8 baris)
Bisnis satu kalimat; aliran antar-engine satu kalimat; sel Excel lawan mesin; jumlah kasus ubah; regresi; berkas bersama yang diubah dan mengapa; jumlah celah BARU; yang belum selesai.
'''
open(f'/home/claude/tugas/multi-{K}.md', 'w').write(t); print(f'tugas/multi-{K}.md')
