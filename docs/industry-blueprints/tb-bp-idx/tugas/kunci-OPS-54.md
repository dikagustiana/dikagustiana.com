Kamu PENYUSUN SKENARIO DAN KUNCI untuk back test data rekaan paket OPS-54 (jasa berbasis orang; jasa inspeksi, engine E8). Bekerja dalam bahasa Indonesia. Tugasmu menghitung "kunci" laporan keuangan tiga bulan DENGAN TANGAN (skrip aritmetika milikmu sendiri) dari dokumen kebijakan, supaya nanti dibandingkan dengan mesin hitung yang dibuat orang lain. Nilai uji ini ada pada independensimu.

## Larangan mutlak (alasan: kunci harus independen dari model yang diuji)
JANGAN membuka, membaca, mencari (grep/find/cat/ls isi), atau menjalankan apa pun di:
- berkas `registry-*.csv` di mana pun, dan folder `paket/`, `paket-lama/`, `tertutup/` di mana pun (termasuk `/home/claude/backtest/OPS-54/paket/` dan `/home/claude/backtest/OPS-54/tertutup/`)
- `/home/claude/alat/`, `/home/claude/mesin/`, `/home/claude/model/`, `/home/claude/kerja/` (SELURUHNYA, termasuk BP-SKEMA.md), `/home/claude/kartu/`, `/home/claude/specs56/`, `/home/claude/tugas/` selain berkas tugasmu sendiri
- folder `keluaran*` mana pun, `banding*.csv`, `hasil.csv`, `SELISIH.md`, `TEMUAN-KEBIJAKAN.md`, `MUTASI.csv`, `CATATAN-PENULIS.md`, `backtest/uji_*.py`, `backtest/bandingkan.py`, `backtest/banding_rinci.py`
- jangan menjalankan mesin hitung apa pun selain skripmu sendiri. Jangan `ls` folder paket mana pun di `backtest/`; buka hanya berkas yang disebut di bawah.
Kalau kebijakan kurang jelas, JANGAN mencari jawabannya di berkas terlarang: pilih tafsiran paling wajar, pakai, dan catat.

## Yang boleh dibaca
- `/home/claude/backtest/KONTRAK.md` (format berkas masukan dan kunci)
- `/home/claude/backtest/OPS-54/KEBIJAKAN.md` (SUMBER UTAMA: semua aturan hitung K-nn; bagian P memuat nama anggota dan atribut wajib, pembagi yang wajib tidak nol, dan syarat skenario bernomor yang HARUS dipenuhi)
- `/home/claude/backtest/OPS-54/DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`
- Contoh paket lain yang SUDAH teruji cocok penuh, sebagai pola format dan pola hitung lapis umum: `/home/claude/backtest/OPS-41/masukan/*.csv`, `/home/claude/backtest/OPS-41/KEBIJAKAN.md`, `/home/claude/backtest/OPS-41/KUNCI.md`, `/home/claude/backtest/OPS-41/kunci.csv`, `/home/claude/backtest/OPS-41/kunci_rinci.csv`, `/home/claude/backtest/OPS-41/CATATAN-PENYUSUN.md`, dan skrip hitung tangannya `/home/claude/skenario_ops41/hitung.py`, `tulis.py`, `kunci_md.py`. Juga `/home/claude/skenario_ops31/*.py`.

Petunjuk: lapis umum KEBIJAKAN OPS-54 sebagian besar sama dengan OPS-41 (butir yang diubah bertanda †), dan `skenario_ops41/hitung.py` adalah hitung tangan lapis umum yang cocok penuh, termasuk saldo PPN dan utang PPh bertanda. Salin dan sesuaikan lapis umumnya, tetapi baca ulang SETIAP butir lapis umum di OPS-54, terutama yang bertanda †. Bagian B–E (penugasan, jam orang, tarif, utilisasi, pendapatan, uang muka kontrak dan dasar tagihan, bahan, alat, aset pengembangan, utang gaji engine, pool dan tarif pool, upah) harus kamu tulis baru dari KEBIJAKAN OPS-54.

## Yang harus kamu hasilkan
Skrip di `/home/claude/skenario_ops54/` (`hitung.py`, `tulis.py`, `kunci_md.py`), presisi penuh (Fraction), pembulatan hanya saat menulis. Keluaran di `/home/claude/backtest/OPS-54/`:
1. `masukan/anggota.csv`, `masukan/isian.csv`, `masukan/saldo_awal.csv`, `masukan/tb_awal.csv`, `masukan/periode.csv` sesuai KONTRAK.md. Isi input pada lapis paling khusus: bila DAFTAR-INPUT menunjukkan baris lapis 3 `masuk_ke` sel engine, isi baris lapis 3 itu. Indeks ditulis `x=nama|y=nama` dengan urutan huruf seperti kolom `dimensi`. Lingkup di anggota.csv: `L1` untuk dimensi lapis umum, `E8` untuk dimensi engine. Ikuti persis petunjuk KEBIJAKAN bagian P tentang nama atribut anggota.
2. `kunci.csv` (kolom `pos,periode,nilai`): semua pos POS-LAPORAN × 3 bulan, ditambah baris `AKUN:<kunci akun>` untuk saldo akun TB yang bisa kamu hitung (akun neraca: saldo akhir; akun laba rugi: kumulatif sejak Januari). TANDA baris AKUN: debit positif, kredit negatif, sama dengan `tb_awal.csv` dan kunci OPS-41.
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
