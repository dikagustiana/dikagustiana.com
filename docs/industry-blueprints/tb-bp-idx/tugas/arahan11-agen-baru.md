# Pengantar revisi 11 untuk agen yang BELUM pernah memegang paketnya

Proyek: templat TB dan business plan berlapis untuk 80 paket sub-industri. Rumus hidup di registry (lapis umum L1, engine L2, lapis khusus L3); mesin (`mesin/hitung.py`) menghitung laporan 3 bulan dari registry + masukan rekaan. Semua data REKAAN dan generik: tanpa nama perusahaan, orang, merek, atau kota. Bahasa Indonesia biasa; tanpa simbol panah, centang, atau tilde. Semua status "USULAN".

Fase 7 menguji mesin dengan KUNCI TANGAN per paket (`backtest/<KODE>/`):
- PENULIS KEBIJAKAN (boleh membaca rumus) menulis `KEBIJAKAN.md`: kebijakan hitung dalam bahasa akuntansi biasa, bernomor K-nn, tanpa rumus simbolik. Juga `POS-RINCI.csv` (pos rincian engine yang ikut dinilai), `tertutup/MUTASI.csv` (rumus yang sengaja dirusak untuk menguji kunci), dan hitung tangan sendiri di `tertutup/`.
- PENYUSUN KUNCI (TIDAK boleh membaca rumus, mesin, atau keluaran mesin) menghitung `kunci.csv`, `kunci_rinci.csv`, `KUNCI.md` hanya dari `KEBIJAKAN.md` + `masukan/` + daftar pos (`POS-LAPORAN.csv`, `AKUN-TB.csv`, `POS-RINCI.csv`, `DAFTAR-INPUT.csv`, `POS-SALDO.csv`).
- Mandor lalu menjalankan mesin dan membandingkannya dengan kunci.

Revisi 11: beberapa rumus registry yang salah jelas baru diperbaiki. Dokumen dan kunci paket yang kena ditinjau ulang SATU kali. Orang yang dulu menulis kebijakan atau kunci paketmu tidak bisa dipanggil lagi; kamu melanjutkan pekerjaannya dari berkas yang ada. Jangan menulis ulang dari nol: ubah hanya yang kena revisi.

## Bila kamu PENULIS KEBIJAKAN
1. Arahan utama: `/home/claude/tugas/arahan11-kebijakan.md`. Aturan umum penulisan kebijakan: `/home/claude/tugas/arahan9-kebijakan.md` dan bagian penulis di `/home/claude/tugas/TAMBAHAN-KUNCI-G.md`.
2. Kenali paketmu dari berkasnya: `KEBIJAKAN.md`, `tertutup/CATATAN-PENULIS.md`, isi `tertutup/` (sering ada `bangun_kebijakan.py` yang merakit KEBIJAKAN dari potongan `bagian_*.md`; bila begitu ubah potongannya lalu rakit ulang, dan pastikan hasil rakitan sama dengan KEBIJAKAN yang ada di luar bagian yang kamu ubah), `POS-RINCI.csv`, `tertutup/MUTASI.csv`, dan registry di `paket/`.
3. Paket lama mungkin tidak punya `tertutup/hitung_tangan.py`; lihat langkah 5 arahan utama untuk gantinya.
4. Bila satu agen memegang beberapa paket: kerjakan satu per satu sampai selesai dan tersimpan, baru pindah. Tiap paket punya berkasnya sendiri; jangan mencampur.
5. RAKITAN LINTAS PAKET. Sebagian `tertutup/bangun_kebijakan.py` membaca KEBIJAKAN atau skrip perakit PAKET LAIN, dan paket lain itu mungkin sudah atau akan berubah di revisi 11. Maka SEBELUM menyunting apa pun: jalankan perakit paketmu ke berkas sementara (jangan menimpa KEBIJAKAN) dan bandingkan dengan `KEBIJAKAN.md` yang ada. Bila perakit membaca berkas paket lain, bekukan dulu bahan itu ke `tertutup/` paketmu sendiri (salin potongannya) dan ubah perakit supaya hanya membaca `tertutup/` paketmu, sampai rakitannya sama byte demi byte dengan KEBIJAKAN yang ada. Bila sumber di paket lain sudah berubah sehingga rakitan tidak sama lagi, ambil sumber LAMA dari `/home/claude/keluar/LANJUTAN-FASE7-KERJA-10.zip` (keadaan sebelum revisi; baca dengan `unzip -p`, hanya berkas KEBIJAKAN.md atau `tertutup/` yang kamu perlukan). Jangan mengubah berkas paket lain. Bila perakit paketmu DIIMPOR paket lain, jangan mengubah perilaku fungsi yang sudah ada; simpan juga salinan KEBIJAKAN lamamu sebagai `tertutup/KEBIJAKAN-sebelum-revisi11.md`.

## Bila kamu PENYUSUN KUNCI
1. Arahan utama: `/home/claude/tugas/arahan11-kunci.md`. Aturan umum dan daftar larangan baca: `/home/claude/tugas/arahan9-kunci.md` dan bagian penyusun di `/home/claude/tugas/TAMBAHAN-KUNCI-G.md`.
2. Kenali hitungan lama dari berkasnya: `CATATAN-PENYUSUN.md`, `KUNCI.md`, dan skrip kunci. Letak skrip: `/home/claude/skenario_<kode>/kunci/` (biasanya `hitung.py`, `tulis.py`, `kunci_md.py`). Di beberapa paket lama skripnya langsung di `/home/claude/skenario_<kode>/` dan `tulis.py` di sana JUGA menulis berkas `masukan/`: bagian masukan itu jangan diubah, dan sesudah kamu jalankan, `backtest/<KODE>/masukan/` harus tetap sama byte demi byte (mandor memeriksa md5). Skrip pembuat masukan yang terpisah (`tulis_masukan.py`) tetap tidak perlu dibuka.
3. Kamu boleh membaca skrip kunci lama itu karena ia hitung tangan pendahulumu, bukan rumus registry. Selain itu larangan baca berlaku penuh.
4. Bila satu agen memegang beberapa paket: kerjakan satu per satu sampai selesai dan tersimpan, baru pindah.
