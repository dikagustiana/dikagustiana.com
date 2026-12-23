"""Membangkitkan berkas tugas agen per paket. Pakai: python3 buat.py <peran> <KODE> <En> "<uraian bisnis>" "<blok khas>" <KODE_POLA> <awalan_berkas>
peran: kunci | workbook | kebijakan"""
import sys
peran, K, E, bisnis, blok, POLA, aw = sys.argv[1:8]
k = K.lower().replace('-', ''); pola = POLA.lower().replace('-', '')
T = {}
T['kunci'] = f'''Kamu PENYUSUN SKENARIO DAN KUNCI untuk back test data rekaan paket {K} ({bisnis}, engine {E}). Bekerja dalam bahasa Indonesia. Tugasmu menghitung "kunci" laporan keuangan tiga bulan DENGAN TANGAN (skrip aritmetika milikmu sendiri) dari dokumen kebijakan, supaya nanti dibandingkan dengan mesin hitung yang dibuat orang lain. Nilai uji ini ada pada independensimu.

## Larangan mutlak (alasan: kunci harus independen dari model yang diuji)
JANGAN membuka, membaca, mencari (grep/find/cat/ls isi), atau menjalankan apa pun di:
- berkas `registry-*.csv` di mana pun, dan folder `paket/`, `paket-lama/`, `tertutup/` di mana pun (termasuk `/home/claude/backtest/{K}/paket/` dan `/home/claude/backtest/{K}/tertutup/`)
- `/home/claude/alat/`, `/home/claude/mesin/`, `/home/claude/model/`, `/home/claude/kerja/` (SELURUHNYA, termasuk BP-SKEMA.md), `/home/claude/kartu/`, `/home/claude/specs56/`, `/home/claude/tugas/` selain berkas tugasmu sendiri
- folder `keluaran*` mana pun, `banding*.csv`, `hasil.csv`, `SELISIH.md`, `TEMUAN-KEBIJAKAN.md`, `MUTASI.csv`, `CATATAN-PENULIS.md`, `backtest/uji_*.py`, `backtest/bandingkan.py`, `backtest/banding_rinci.py`
- jangan menjalankan mesin hitung apa pun selain skripmu sendiri. Jangan `ls` folder paket mana pun di `backtest/`; buka hanya berkas yang disebut di bawah.
Kalau kebijakan kurang jelas, JANGAN mencari jawabannya di berkas terlarang: pilih tafsiran paling wajar, pakai, dan catat.

## Yang boleh dibaca
- `/home/claude/backtest/KONTRAK.md` (format berkas masukan dan kunci)
- `/home/claude/backtest/{K}/KEBIJAKAN.md` (SUMBER UTAMA: semua aturan hitung K-nn; bagian P memuat nama anggota dan atribut wajib, pembagi yang wajib tidak nol, dan syarat skenario bernomor yang HARUS dipenuhi)
- `/home/claude/backtest/{K}/DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`
- Contoh paket lain yang SUDAH teruji cocok penuh, sebagai pola format dan pola hitung lapis umum: `/home/claude/backtest/{POLA}/masukan/*.csv`, `/home/claude/backtest/{POLA}/KEBIJAKAN.md`, `/home/claude/backtest/{POLA}/KUNCI.md`, `/home/claude/backtest/{POLA}/kunci.csv`, `/home/claude/backtest/{POLA}/kunci_rinci.csv`, `/home/claude/backtest/{POLA}/CATATAN-PENYUSUN.md`, dan skrip hitung tangannya `/home/claude/skenario_{pola}/hitung.py`, `tulis.py`, `kunci_md.py`. Juga `/home/claude/skenario_ops31/*.py`.

Petunjuk: lapis umum KEBIJAKAN {K} sebagian besar sama dengan {POLA} (butir yang diubah bertanda †), dan `skenario_{pola}/hitung.py` adalah hitung tangan lapis umum yang cocok penuh, termasuk saldo PPN dan utang PPh bertanda. Salin dan sesuaikan lapis umumnya, tetapi baca ulang SETIAP butir lapis umum di {K}, terutama yang bertanda †. Bagian B–E ({blok}) harus kamu tulis baru dari KEBIJAKAN {K}.

## Yang harus kamu hasilkan
Skrip di `/home/claude/skenario_{k}/` (`hitung.py`, `tulis.py`, `kunci_md.py`), presisi penuh (Fraction), pembulatan hanya saat menulis. Keluaran di `/home/claude/backtest/{K}/`:
1. `masukan/anggota.csv`, `masukan/isian.csv`, `masukan/saldo_awal.csv`, `masukan/tb_awal.csv`, `masukan/periode.csv` sesuai KONTRAK.md. Isi input pada lapis paling khusus: bila DAFTAR-INPUT menunjukkan baris lapis 3 `masuk_ke` sel engine, isi baris lapis 3 itu. Indeks ditulis `x=nama|y=nama` dengan urutan huruf seperti kolom `dimensi`. Lingkup di anggota.csv: `L1` untuk dimensi lapis umum, `{E}` untuk dimensi engine. Ikuti persis petunjuk KEBIJAKAN bagian P tentang nama atribut anggota.
2. `kunci.csv` (kolom `pos,periode,nilai`): semua pos POS-LAPORAN × 3 bulan, ditambah baris `AKUN:<kunci akun>` untuk saldo akun TB yang bisa kamu hitung (akun neraca: saldo akhir; akun laba rugi: kumulatif sejak Januari). TANDA baris AKUN: debit positif, kredit negatif, sama dengan `tb_awal.csv` dan kunci {POLA}.
3. `kunci_rinci.csv` (kolom `id,indeks,periode,nilai`): semua pos POS-RINCI.csv, per anggota dimensi, per bulan, 6 desimal.
4. `KUNCI.md`: cerita bisnis rekaan, angka masukan dalam bahasa biasa, langkah hitung per pos per bulan dengan aritmetika (boleh dibangkitkan skrip).
5. `CATATAN-PENYUSUN.md` (ditulis PALING AKHIR, sesudah semua berkas lain jadi): kalimat KEBIJAKAN yang ambigu atau kurang, tafsiran yang kamu pakai, pos yang terpengaruh; syarat P yang TIDAK terpenuhi dan alasannya; yang belum selesai.

## Syarat skenario
Penuhi SEMUA syarat bernomor di KEBIJAKAN bagian P dan semua "pembagi yang wajib tidak nol". Rekaan dan generik: tanpa nama perusahaan, orang, merek, atau kota. Angka wajar dan mudah diperiksa.

## Pemeriksaan sendiri sebelum selesai (wajib)
- tb_awal.csv berjumlah nol dan selaras dengan saldo_awal.csv.
- aset = liabilitas + ekuitas tiap bulan; kas akhir = kas awal + arus kas bersih; mutasi tiap saldo engine menutup; pool habis teralokasi ditambah beban menganggur.
- Semua id isian.csv ada di DAFTAR-INPUT.csv; id saldo_awal.csv ada di POS-SALDO.csv; pos kunci.csv ada di POS-LAPORAN.csv atau `AKUN:` dari AKUN-TB.csv; id kunci_rinci.csv sama dengan POS-RINCI.csv.

## Laporan akhir (PENDEK, paling banyak 20 baris)
Jumlah baris dan md5 kunci.csv dan kunci_rinci.csv, hasil pemeriksaan sendiri (satu baris), syarat P yang tidak terpenuhi, 5 tafsiran paling berisiko, yang tidak teruji. Nyatakan dengan jujur bila ada berkas terlarang yang sempat terbuka.
'''
T['workbook'] = f'''Kamu PENYUSUN WORKBOOK untuk paket {K} (engine {E}, {bisnis}). Bahasa Indonesia. Kamu boleh membaca semua berkas di /home/claude, TERMASUK registry.

## Latar
Di /home/claude/model ada pembangkit workbook Excel tiga laporan keuangan: `bangun_excel.py` (openpyxl; menerjemahkan rumus simbolik registry menjadi rumus Excel) dengan susunan berlapis: `susunan_umum.py` (lapis umum: `rangka()`, `gabung()`, `alat()`), `susunan_umum_tambah.py` (pos lapis umum tambahan lewat `lengkapi(...)`: beban umum lain, provisi, uang muka, pajak tangguhan, OCI), lalu per engine dan paket: `susunan_e1.py` + `susunan_ops31.py` (POLA UTAMA yang harus kamu tiru, memakai `lengkapi`), `susunan_e3.py` + `susunan_prd01.py`, `susunan_e5.py` + `susunan_ops40.py`. Pola uji: `uji_ops31.sh`, `uji_ubah_ops31.py` (memakai `ubah_umum.py`). Baca semuanya dulu, juga `bangun_excel.py` secukupnya.

Back test {K} sudah jalan: mesin `python3 -I /home/claude/mesin/hitung.py backtest/{K}/paket backtest/{K}/masukan <folder keluaran>` sudah dibandingkan dengan `backtest/{K}/kunci.csv`; hasil dan selisih yang diketahui ada di `backtest/{K}/SELISIH.md` (BACA DULU). Workbook harus mengikuti MESIN; pos yang menurut SELISIH.md berbeda dari kunci memang akan berbeda, selebihnya harus cocok. Registry engine: `backtest/{K}/paket/registry-L2-{E}.csv`, lapis khusus `registry-L3-{K}.csv`. Uraian: `backtest/{K}/KEBIJAKAN.md`. Pos memo yang galat di mesin (lihat `keluaran/galat.csv` sesudah menjalankan mesin) jangan ditampilkan.

## Tugas
1. Tulis `model/susunan_{E.lower()}.py` (bagian engine {E}, tidak menyebut lapis khusus) dan `model/susunan_{k}.py` (bagian paket). Blok engine yang tidak dipakai paket ini tidak perlu disusun.
2. Tulis `model/uji_{k}.sh` (keluaran `{aw}x.xlsx`/`{aw}x.json`, mesin ke `/tmp/{aw}`) dan `model/uji_ubah_{k}.py` (minimal 6 kasus ubah asumsi yang menyentuh blok khas {E}: {blok}; tiap kasus dibandingkan dengan mesin atas masukan yang diubah sama).
3. Bukti wajib (jangan menyatakan selesai karena rumus terlihat benar): hitung ulang LibreOffice (`/mnt/skills/public/xlsx/scripts/recalc.py`) tanpa galat rumus; `banding.py` Excel lawan mesin semua sel cocok; Excel lawan `kunci.csv` cocok kecuali pos yang disebut SELISIH.md; cek neraca 0 dan jumlah cek 0 tiap bulan; semua kasus ubah cocok penuh.
4. Regresi wajib di akhir: `bash uji.sh`, `bash uji_prd01.sh`, `bash uji_ops31.sh`, `bash uji_ops40.sh` tetap cocok penuh (jalankan di awal untuk angka dasar).

## Batas
- JANGAN mengubah registry, paket, masukan, kunci, mesin, atau `alat/`. Kalau workbook tidak cocok dengan mesin, yang diperbaiki susunan atau pembangkit. Kalau kamu yakin mesin/registry yang salah, berhenti dan laporkan dengan bukti.
- Berkas bersama (`bangun_excel.py`, `susunan_umum.py`, `susunan_umum_tambah.py`, `banding.py`, `ubah_umum.py`): ADA AGEN LAIN yang bekerja bersamaan untuk paket lain di folder yang sama. Ubah berkas bersama hanya bila perlu, dengan alat Edit (potongan kecil), tetap kompatibel, baca ulang sesaat sebelum mengedit. Jangan membuat pembantu lapis umum baru; bila `lengkapi` kurang, tambahkan ke `susunan_umum_tambah.py` secara kompatibel. Berkas sementara berawalan `{aw}`.
- Generik: tanpa nama perusahaan, orang, merek, kota. Jangan membuka `spec56.json`, `spec-induk.json`, `scan.json`, `larangan.txt`. Tidak menetapkan toleransi baru.

## Laporan akhir (PENDEK, paling banyak 20 baris)
Berkas dibuat/diubah (berkas bersama: apa persisnya dan mengapa); angka bukti; hasil regresi; blok {E} yang belum disusun; yang belum selesai atau meragukan.
'''
T['kebijakan'] = f'''Kamu PENULIS KEBIJAKAN (peran 2 di `/home/claude/backtest/PERAN.md`) untuk back test data rekaan paket {K} (engine {E}, {bisnis}). Bahasa Indonesia. Kamu BOLEH membaca rumus registry. Kamu TIDAK membuat masukan, kunci, atau menjalankan mesin hitung.

## Tujuan
Menulis dokumen kebijakan hitung dalam bahasa akuntansi biasa, cukup lengkap dan tidak ambigu sehingga orang lain yang DILARANG membaca rumus bisa menghitung laporan keuangan tiga bulan dengan tangan hanya dari dokumenmu, dan hasilnya sama dengan mesin. Dokumenmu tidak boleh memuat rumus simbolik registry atau id baris selain id isian yang memang ada di DAFTAR-INPUT/POS-RINCI/POS-SALDO.

## Bahan
- Yang sudah disiapkan skrip: `/home/claude/backtest/{K}/` berisi `paket/` (registry-L1.csv, registry-L2-{E}.csv, registry-L2-IF.csv, registry-L3-{K}.csv, akun-tb-usulan.csv, BP-SKEMA.md), `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, dan `KEBIJAKAN.md` kerangka dengan penanda `[SESUAIKAN]`.
- Pola yang sudah jadi dan teruji (tiru struktur, kedalaman, dan gaya): `/home/claude/backtest/{POLA}/KEBIJAKAN.md` (perlakuan lapis umum K-82/84/85/95/96/102 di sana sudah dicocokkan ke rumus L1: saldo PPN dan utang PPh bertanda, pajak tangguhan bertanda; kerangka penyiap masih memuat kalimat lama, ganti), `{POLA}/POS-RINCI.csv`, `{POLA}/tertutup/MUTASI.csv`, `{POLA}/tertutup/CATATAN-PENULIS.md`, `{POLA}/tertutup/periksa_penulis.py`, `{POLA}/tertutup/bangun_kebijakan.py`. Format berkas: `/home/claude/backtest/KONTRAK.md`. Cara mesin membaca rumus: `/home/claude/mesin/MESIN.md`. Skrip uji mutasi: `/home/claude/backtest/uji_mutasi_kunci.py` (baca untuk format MUTASI.csv).

## Yang harus kamu hasilkan di `/home/claude/backtest/{K}/`
1. `KEBIJAKAN.md` lengkap tanpa sisa `[SESUAIKAN]`: bagian A dan F–N (lapis umum) disesuaikan dengan apa yang benar-benar berlaku di paket ini (periksa tiap K-nn terhadap registry-L1 dan antarmuka L2-IF paket ini; tandai † yang kamu ubah); bagian B–E ditulis baru untuk engine {E} dan lapis khusus {K} (hanya blok yang hidup di paket ini: {blok}); bagian O (pos memo); bagian P: nama anggota dimensi dan atribut yang wajib, pembagi yang wajib tidak nol, dan syarat skenario bernomor supaya tiap cabang penting rumus teruji (termasuk blok tarif pool overhead mengikuti kegiatan bila engine ini punya, dan blok shift bila ada).
2. `POS-RINCI.csv`: 30–40 pos rincian engine (format sama dengan {POLA}).
3. `tertutup/MUTASI.csv`: sekitar 20 mutasi rumus (format persis {POLA}) yang masing-masing harus tertangkap kunci; dan `tertutup/CATATAN-PENULIS.md` (ditulis PALING AKHIR): keraguan, kemungkinan celah registry, mutasi yang hanya tertangkap kunci rinci. Potongan rumus hanya boleh ada di `tertutup/`.

## Batas
- JANGAN mengubah registry, paket, mesin, `alat/`, atau berkas paket lain. Rumus yang tampak salah ditulis di CATATAN-PENULIS.md; kebijakan tetap menggambarkan rumus apa adanya.
- Generik: tanpa nama perusahaan, orang, merek, kota. Jangan membuka `spec56.json`, `spec-induk.json`, `scan.json`, `larangan.txt`.
- Jangan menjalankan `mesin/hitung.py`. Boleh menulis skrip pemeriksa sendiri di `tertutup/`.

## Laporan akhir (PENDEK, paling banyak 20 baris)
Jumlah baris KEBIJAKAN, POS-RINCI, MUTASI; K-nn lapis umum yang diubah; apakah engine punya blok shift dan tarif pool; 5 keraguan terpenting; yang belum selesai.
'''

T['paket'] = f"""Kamu PENYUSUN PAKET untuk {K} (engine {E}). Bahasa Indonesia. Kamu boleh membaca semua berkas di /home/claude, TERMASUK registry. Tujuan: workbook Excel tiga laporan keuangan (laba rugi, neraca, arus kas) untuk paket {K} dengan data REKAAN tiga bulan, terbukti sama dengan mesin hitung.

## Latar
- Engine {E} sudah punya paket percontohan {POLA} yang lulus back test kunci hitung tangan dan sudah punya workbook: `backtest/{POLA}/` (masukan/, KEBIJAKAN.md, KUNCI.md), `model/susunan_{E.lower()}.py` (bagian engine), `model/susunan_{pola}.py` (bagian paket percontohan), `model/uji_{pola}.sh`, `model/uji_ubah_{pola}.py`. Paket {K} memakai engine yang sama; yang berbeda lapis khususnya (`registry-L3-{K}.csv`) dan blok engine mana yang hidup.
- Pembangkit: `model/bangun_excel.py`, `model/susunan_umum.py`, `model/susunan_umum_tambah.py` (`lengkapi`), `model/banding.py`, `model/ubah_umum.py`. Mesin: `python3 -I /home/claude/mesin/hitung.py <paket> <masukan> <keluaran>`; format masukan di `backtest/KONTRAK.md`; cara mesin membaca rumus di `mesin/MESIN.md`.
- Folder kerja sudah disiapkan skrip: `backtest/{K}/` (paket/, DAFTAR-INPUT.csv, POS-LAPORAN.csv, POS-SALDO.csv, AKUN-TB.csv, KEBIJAKAN.md kerangka — kerangka itu TIDAK perlu kamu lengkapi).

## Tugas
1. Pelajari lapis khusus {K} dari registry (bisnis apa, input apa yang `masuk_ke` sel engine, blok engine mana yang hidup, dimensi dan atribut anggota).
2. Buat data rekaan di `backtest/{K}/masukan/` (anggota.csv, isian.csv, saldo_awal.csv, tb_awal.csv, periode.csv; tiga bulan BP Januari–Maret 2027) dengan skrip `skenario_{k}/tulis_masukan.py`. Berangkat dari masukan {POLA} untuk lapis umum (boleh disalin dan disesuaikan besarannya), dan tulis baru isian engine dan lapis khusus sesuai bisnis {K}. Isi input pada lapis paling khusus. Skenario harus wajar (margin positif, kas tidak absurd), menghidupkan SEMUA input lapis khusus yang bermakna, membuat kapasitas sempat menganggur di satu bulan, dan mengisi tarif pool mengikuti kegiatan bila engine punya. tb_awal berjumlah nol dan selaras saldo_awal. Generik: tanpa nama perusahaan, orang, merek, kota.
3. Jalankan mesin ke `backtest/{K}/keluaran/`. Wajib: cek neraca 0 tiap bulan; tidak ada galat pada baris yang masuk laporan (galat di pos memo boleh, catat); semua baris CEK lapis khusus dan engine yang seharusnya nol memang nol, atau jelaskan.
4. Tulis `model/susunan_{k}.py` (bagian paket; pakai `susunan_{E.lower()}.py` apa adanya; bila paket ini menghidupkan blok engine yang belum disusun di sana, tambahkan ke `susunan_{E.lower()}.py` secara kompatibel), `model/uji_{k}.sh` (keluaran `{aw}x.xlsx`/`{aw}x.json`, mesin ke `/tmp/{aw}`; tanpa pembanding kunci karena paket ini tidak punya kunci tangan), dan `model/uji_ubah_{k}.py` (minimal 5 kasus ubah asumsi, sebagian besar menyentuh input LAPIS KHUSUS).
5. Bukti wajib (jangan menyatakan selesai karena rumus terlihat benar): hitung ulang LibreOffice (`/mnt/skills/public/xlsx/scripts/recalc.py`) 0 galat; `banding.py` Excel lawan mesin semua sel cocok; cek neraca 0 dan jumlah cek 0 tiap bulan di workbook; semua kasus ubah cocok penuh; regresi `bash uji_{pola}.sh` tetap cocok penuh di akhir.
6. Tulis `backtest/{K}/CATATAN-PAKET.md` (pendek): cerita bisnis rekaan, input lapis khusus yang dihidupkan dan yang tidak, galat memo, celah registry yang kamu temui, yang belum selesai. Nyatakan jelas: paket ini TIDAK punya kunci hitung tangan; buktinya Excel lawan mesin dan uji ubah asumsi.

## Batas
- JANGAN mengubah registry, paket, mesin, `alat/`, atau berkas paket lain (masukan, kunci, susunan paket lain). Kalau kamu yakin mesin/registry yang salah, catat dengan bukti di CATATAN-PAKET.md dan lanjutkan sejauh bisa; jangan mengakali dengan angka masukan yang menyembunyikannya tanpa mencatat.
- Berkas bersama (`bangun_excel.py`, `susunan_umum.py`, `susunan_umum_tambah.py`, `susunan_{E.lower()}.py`, `banding.py`, `ubah_umum.py`): ADA AGEN LAIN bekerja bersamaan untuk paket lain. Ubah hanya bila perlu, dengan alat Edit (potongan kecil), kompatibel, baca ulang sesaat sebelum mengedit. Berkas sementara berawalan `{aw}`.
- Jangan membuka `spec56.json`, `spec-induk.json`, `scan.json`, `larangan.txt`. Tidak menetapkan toleransi baru.

## Laporan akhir (PENDEK, paling banyak 15 baris)
Bisnis paket dalam satu kalimat; angka bukti (sel Excel lawan mesin, jumlah kasus ubah, regresi percontohan); berkas bersama yang diubah (apa dan mengapa); galat memo dan celah registry; yang belum selesai.
"""

open(f'/home/claude/tugas/{peran}-{K}.md', 'w').write(T[peran]); print(f'tugas/{peran}-{K}.md')
