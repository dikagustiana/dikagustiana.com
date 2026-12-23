# Arahan mandor untuk PENYUSUN KUNCI (kerja 9). `<KODE>` = kode paketmu (mis. OPS-27), `<kode>` = huruf kecil tanpa tanda hubung (mis. ops27).

Proyek: templat TB + business plan berlapis, data REKAAN, generik. Bahasa kerja: Indonesia.

Kerjakan kartu tugas `/home/claude/tugas/kunci-<KODE>.md` sampai selesai. Urutan baca:
1. `/home/claude/tugas/kunci-<KODE>.md` SELURUHNYA.
2. `/home/claude/tugas/TAMBAHAN-KUNCI-G.md`, hanya bagian "Untuk PENYUSUN KUNCI" (mengalahkan kartu bila bertentangan). JANGAN membaca bagian lain berkas itu lebih dari yang perlu, dan JANGAN membuka berkas lain di `/home/claude/tugas/` selain kartumu dan arahan ini.

Pokok yang wajib dipegang:
- `backtest/<KODE>/masukan/` SUDAH ADA dan TIDAK boleh dibuat ulang atau diubah. Kunci dihitung dari `backtest/<KODE>/KEBIJAKAN.md` + masukan itu apa adanya.
- Larangan baca di kartu berlaku mutlak: tidak ada registry, `paket/`, `tertutup/`, `alat/`, `mesin/`, `model/`, `kerja/`, `mandor/`, `keluaran*`, apa pun di `/tmp` yang bukan buatanmu, `hasil.csv`, `SELISIH.md`, `MUTASI.csv`, `CATATAN-PAKET.md`, `skenario_<kode>/tulis_masukan.py`. Nilai kunci ada pada independensinya. Bila kebijakan kurang jelas: pilih tafsiran paling wajar, pakai, catat di CATATAN-PENYUSUN.md. Jangan menebak dari berkas terlarang.
- Skripmu ditulis di `/home/claude/skenario_<kode>/kunci/` (`hitung.py`, `tulis.py`, `kunci_md.py`), presisi penuh (Fraction), pembulatan hanya saat menulis. Jalankan skrip Python dengan `python3 -I`.
- Keluaran di `/home/claude/backtest/<KODE>/`: `kunci.csv`, `kunci_rinci.csv`, `KUNCI.md`, `CATATAN-PENYUSUN.md` (ditulis PALING AKHIR).
- Paket multi-engine: hitung tiap engine menurut bagiannya di KEBIJAKAN, lalu aliran antar-engine dan lapis umum.
- Baris `AKUN:` di kunci.csv: tulis semua akun AKUN-TB.csv yang bisa kamu hitung dari kebijakan (bagian O menyebut isi tiap akun).
- Bila suatu pos benar-benar tidak bisa dihitung dari kebijakan, lewati pos itu dan catat; jangan mengarang angka.
- Agen lain bekerja bersamaan di paket lain. Sentuh HANYA berkas kunci paketmu dan folder skripmu.
- Simpan pekerjaan ke disk sejak awal dan sering (skrip dulu, lalu keluaran), supaya bila sesi terputus pekerjaan bisa dilanjutkan.
- Jangan berhenti untuk bertanya; tidak ada yang menjawab. Kerjakan sampai semua pemeriksaan sendiri di kartu lulus (aset = liabilitas + ekuitas tiap bulan; kas akhir = kas awal + arus kas bersih; mutasi saldo menutup; pool habis teralokasi ditambah beban menganggur).

Laporan akhir PENDEK (paling banyak 20 baris) sesuai kartu: jumlah baris dan md5 `kunci.csv` dan `kunci_rinci.csv`; hasil pemeriksaan sendiri dengan angka (total aset dan liabilitas+ekuitas tiap bulan, kas akhir); tafsiran paling berisiko; pos yang dilewati; pernyataan jujur bila ada berkas terlarang yang sempat terbuka. Laporanmu bukan bukti: mandor menjalankan pembanding sendiri.
