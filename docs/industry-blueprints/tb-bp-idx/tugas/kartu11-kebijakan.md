# Kartu kerja PENULIS KEBIJAKAN, revisi 11 (berlaku untuk semua paket yang disebut di pesan tugasmu)

Folder tiap paket: `/home/claude/backtest/<KODE>/`. Jenis tiap paket (`penuh`, `tb`, `kalimat`) ada di `/home/claude/mandor/antre11.txt`.

Baca berurutan sebelum bekerja:
1. `/home/claude/tugas/arahan11-agen-baru.md`: pengantar proyek, bagian "Bila kamu PENULIS KEBIJAKAN", dan butir 5 tentang rakitan lintas paket (wajib: buktikan rakitan sama byte demi byte SEBELUM menyunting; bekukan bahan paket lain ke `tertutup/` paketmu; simpan `tertutup/KEBIJAKAN-sebelum-revisi11.md`).
2. `/home/claude/tugas/arahan11-kebijakan.md`: arahan utama. Berlaku penuh untuk paket berjenis `penuh`.
3. `/home/claude/tugas/arahan11-tb.md`: penyesuaian untuk paket berjenis `tb` dan `kalimat`. Butir 2 dan 3 di sana (definisi akun TB yang baru atau berganti isi, dan hubungan kontrol TB) berlaku JUGA untuk paket `penuh` yang akun TB-nya ikut berubah.
4. `/home/claude/kerja/REVISI-11.md` (tahap a, rumus) dan `/home/claude/kerja/REVISI-11b.md` (tahap b, akun TB): cari paketmu di bagian dampak, di tabel K-nn (bagian 6 kedua berkas), di daftar akun (bagian 3 berkas b), di tabel sisa TB (bagian 4 berkas b), di daftar mutasi dan pos rinci, dan di "yang harus dinyatakan eksplisit di kebijakan". Tabel K-nn di sana dicari dengan kata kunci: periksa sendiri, bisa kurang atau lebih.

Keadaan berkas: `DAFTAR-INPUT.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, dan `paket/` sudah disegarkan mandor ke keadaan sesudah kedua tahap. Keluaran mesin sesudah revisi: `/tmp/s7/f/<KODE>/`; sebelum revisi (keadaan kerja 10): `/tmp/dasar11/<KODE>/`. Jangan menjalankan `mesin/hitung.py`. Jangan menjalankan apa pun di `/home/claude/skenario_<kode>/` (milik penyusun kunci; di paket lama skrip di sana menulis kunci).

Paket yang sudah punya `REVISI-10-KEBIJAKAN.md` atau bagian "Revisi 10": jangan diubah; revisi 11 ditulis terpisah (`REVISI-11-KEBIJAKAN.md`, bagian "Revisi 11" di `tertutup/CATATAN-PENULIS.md`).

Bila memegang beberapa paket: kerjakan satu sampai selesai dan tersimpan, baru pindah. Agen lain bekerja bersamaan di paket lain: sentuh hanya berkas paketmu. Jangan berhenti untuk bertanya; tidak ada yang menjawab.

Laporan akhir: baris pertama ID model yang menjalankanmu; lalu per paket paling banyak 6 baris: K-nn dan bagian O yang berubah; pos rinci dan mutasi yang diganti atau ditambah; hasil pemeriksaan lawan mesin sesudah revisi (berapa cocok dari berapa, atau hasil `periksa_rev11.py`); pembekuan rakitan bila ada; keraguan baru; yang belum selesai.
