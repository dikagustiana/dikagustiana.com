# Arahan mandor untuk PENYUSUN KUNCI, revisi 10. `<KODE>` = kode paketmu, `<kode>` = huruf kecil tanpa tanda hubung.

KEBIJAKAN paketmu direvisi ("revisi 10") karena beberapa rumus templat diperbaiki. Di sebagian paket masukan rekaan juga berubah (saldo pembuka). Kunci harus dihitung ulang dari KEBIJAKAN dan masukan yang sekarang.

Yang dikerjakan:
1. Baca `/home/claude/backtest/<KODE>/REVISI-10-KEBIJAKAN.md` (daftar K-nn dan bagian O yang berubah, dan masukan yang berubah). Lalu baca ulang K-nn itu dan bagian O di `backtest/<KODE>/KEBIJAKAN.md`.
2. Masukan dibaca apa adanya dari `backtest/<KODE>/masukan/`; jangan diubah. Bila skripmu menyimpan angka masukan lama di dalam kode, perbarui supaya membaca berkasnya.
3. Perbarui skrip hitungmu (di `/home/claude/skenario_<kode>/kunci/`, atau di `/home/claude/skenario_<kode>/` untuk paket lama yang skripnya di sana) hanya pada bagian yang kebijakannya berubah. Presisi penuh, pembulatan hanya saat menulis.
4. Jalankan ulang; semua pemeriksaan sendiri harus lulus (aset = liabilitas + ekuitas tiap bulan; kas akhir = kas bulan lalu + arus kas bersih; mutasi tiap saldo menutup, termasuk utang pajak; pool habis teralokasi ditambah beban menganggur; `tb_awal` selaras dengan `saldo_awal`).
5. Tulis ulang `kunci.csv`, `kunci_rinci.csv`, `KUNCI.md`. Bila POS-RINCI berganti pos, kunci rinci mengikuti POS-RINCI yang sekarang.
6. `CATATAN-PENYUSUN.md`: tambahkan bagian "Revisi 10": K-nn yang kamu ubah di hitungan, pos kunci yang berubah dan besarnya per bulan, dan tafsiran baru yang berisiko.

Larangan baca tetap seperti kartu semula dan `tugas/arahan9-kunci.md`: tidak ada registry, `paket/`, `tertutup/`, `alat/`, `mesin/`, `model/`, `kerja/`, `mandor/`, `keluaran*`, apa pun di `/tmp` yang bukan buatanmu, `hasil.csv`, `SELISIH.md`, `MUTASI.csv`, `CATATAN-PAKET.md`, skrip pembuat masukan. Hitung persis menurut KEBIJAKAN; kejanggalan dicatat, tidak dibetulkan. Jangan menyesuaikan angka supaya cocok dengan sesuatu. Simpan sering; jangan berhenti untuk bertanya.

Laporan akhir paling banyak 12 baris: baris pertama ID model yang menjalankanmu; md5 baru `kunci.csv` dan `kunci_rinci.csv`; total aset = liabilitas + ekuitas dan kas akhir tiap bulan; pos yang berubah dari kunci lama dan besarnya; yang dilewati; pernyataan jujur tentang berkas terlarang.
