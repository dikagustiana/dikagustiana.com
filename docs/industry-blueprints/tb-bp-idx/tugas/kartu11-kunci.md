# Kartu kerja PENYUSUN KUNCI, revisi 11 (berlaku untuk semua paket yang disebut di pesan tugasmu)

Folder tiap paket: `/home/claude/backtest/<KODE>/`; `<kode>` = huruf kecil tanpa tanda hubung. Jenis tiap paket (`penuh` atau `tb`) ada di `/home/claude/mandor/antre11.txt`.

Baca berurutan sebelum bekerja:
1. `/home/claude/tugas/arahan11-agen-baru.md`: pengantar proyek dan bagian "Bila kamu PENYUSUN KUNCI" (letak skrip kunci pendahulumu; jebakan `tulis.py` paket lama yang juga menulis masukan).
2. `/home/claude/tugas/arahan11-kunci.md`: arahan utama dan larangan baca. Berlaku penuh untuk paket berjenis `penuh`.
3. `/home/claude/tugas/arahan11-kunci-tb.md`: penyesuaian untuk paket berjenis `tb`. Butir 3 dan 5 di sana berlaku JUGA untuk paket `penuh` yang akun TB-nya ikut berubah.
Lalu per paket mulai dari `backtest/<KODE>/REVISI-11-KEBIJAKAN.md` dan baca ulang K-nn serta bagian O yang disebutnya di `KEBIJAKAN.md`.

Aturan tetap: masukan dibaca apa adanya dari `backtest/<KODE>/masukan/` dan tidak boleh berubah (mandor memeriksa md5); skrip pembuat masukan terpisah (`tulis_masukan.py`) tidak dibuka dan tidak dijalankan. Simpan dulu salinan kunci lama (misalnya folder `lama10/` di folder skripmu) supaya bisa melaporkan baris yang berubah. `kunci.csv` memuat akun yang kini disebut bagian O kebijakan dan tidak lagi memuat akun yang keluar dari `AKUN-TB.csv`; `kunci_rinci.csv` mengikuti `POS-RINCI.csv` yang sekarang. Hitung persis menurut KEBIJAKAN; kejanggalan dicatat, tidak dibetulkan. Jangan menyesuaikan angka supaya cocok dengan sesuatu.

Larangan baca berlaku penuh: tidak ada registry, `paket/`, `tertutup/`, `alat/`, `mesin/`, `model/`, `kerja/`, `mandor/`, `keluaran*`, `/tmp` yang bukan buatanmu, `hasil.csv`, `SELISIH*.md`, `RIWAYAT-SELISIH.md`, `MUTASI.csv`, `banding*.csv`, `CATATAN-PAKET.md`.

Bila memegang beberapa paket: kerjakan satu sampai selesai dan tersimpan, baru pindah; jangan memindahkan angka antar paket. Agen lain bekerja bersamaan di paket lain: sentuh hanya berkas kunci paketmu dan folder skripnya. Jangan berhenti untuk bertanya; tidak ada yang menjawab.

Laporan akhir: baris pertama ID model yang menjalankanmu; lalu per paket paling banyak 5 baris: md5 baru `kunci.csv` dan `kunci_rinci.csv`; total aset = liabilitas + ekuitas dan kas akhir tiap bulan; baris yang berubah dari kunci lama dan besarnya (untuk jenis `tb`: bukti pos laporan tidak berubah); hasil kontrol TB; yang dilewati; pernyataan jujur tentang berkas terlarang.
