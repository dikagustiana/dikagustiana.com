# Arahan mandor untuk PENULIS KEBIJAKAN, revisi 11. `<KODE>` = kode paketmu.

Registry direvisi lagi ("revisi registry 11"): sisa rumus engine dan lapis khusus yang salah jelas diperbaiki, dan akun TB ditambah supaya akun laba rugi cocok dengan laba; di beberapa paket masukan rekaan ikut berubah. Tugasmu: menyesuaikan dokumen paketmu dengan keadaan baru. Tidak lebih: kalimat yang rumusnya tidak berubah jangan disentuh. Sebagian paket sudah pernah disesuaikan di revisi 10 (ada `REVISI-10-KEBIJAKAN.md` dan bagian "Revisi 10" di catatan): berkas dan bagian itu JANGAN diubah atau ditimpa; revisi 11 ditulis di berkas dan bagian tersendiri.

Bahan:
- Catatan perevisi registry: `/home/claude/kerja/REVISI-11.md` (tahap a: rumus) dan `/home/claude/kerja/REVISI-11b.md` (tahap b: akun TB). Baca butir yang mengenai paketmu di KEDUA berkas, daftar baris registry yang dihapus, baru, atau berganti nama, akun yang baru atau berganti isi, perubahan masukan, dan bagian "yang harus dinyatakan eksplisit di kebijakan".
- Registry terkini paketmu: `/home/claude/backtest/<KODE>/paket/` (sudah disalin ulang mandor sesudah revisi).
- Keluaran mesin SESUDAH revisi: `/tmp/s7/f/<KODE>/hasil.csv` dan `tb_akhir.csv`. Keluaran SEBELUM revisi: `/tmp/dasar11/<KODE>/`. Kamu sendiri jangan menjalankan `mesin/hitung.py`.
- Aturan lama tetap berlaku: `/home/claude/tugas/arahan9-kebijakan.md` dan `/home/claude/tugas/TAMBAHAN-KUNCI-G.md` bagian penulis kebijakan.

Yang dikerjakan:
1. `backtest/<KODE>/KEBIJAKAN.md`: tulis ulang hanya K-nn yang rumusnya berubah, bagian O (definisi pos rinci dan isi akun TB) yang terkait, bagian P bila terkait, dan angka "di masukan ini" yang berubah. Kebijakan tetap menggambarkan rumus APA ADANYA sesudah revisi, tanpa rumus simbolik. Bila KEBIJAKAN paketmu dibangun oleh `tertutup/bangun_kebijakan.py` dari potongan di `tertutup/`, ubah potongannya lalu bangun ulang, supaya skrip dan dokumen tetap sama.
2. Tulis `backtest/<KODE>/REVISI-11-KEBIJAKAN.md` (berkas ini BOLEH dibaca penyusun kunci, jadi tanpa rumus registry dan tanpa angka hasil mesin): daftar K-nn yang berubah, tiap K-nn satu sampai tiga kalimat tentang apa yang berubah dalam bahasa biasa; bagian O yang berubah (akun TB baru, dihapus, atau berganti isi; pos rinci yang diganti); dan berkas masukan yang berubah beserta barisnya.
3. `POS-RINCI.csv`: bila memuat id baris yang dihapus atau tidak lagi dihitung mesin, ganti dengan baris lain yang hidup dan relevan (jumlah pos tetap 30 sampai 40) dan definisikan di bagian O.
4. `tertutup/MUTASI.csv`: ganti mutasi atas baris yang dihapus atau yang potongan rumusnya tidak ada lagi; tambahkan sedikitnya satu mutasi untuk tiap rumus yang baru diperbaiki. Tiap mutasi harus terpasang dan mengubah angka pos laporan, akun TB, atau pos rinci (mandor mengujinya dengan mesin).
5. Periksa kalimatmu: perbarui `tertutup/hitung_tangan.py` (dihitung dari KEBIJAKAN + masukan, bukan dari rumus) dan cocokkan dengan keluaran mesin sesudah revisi untuk SEMUA pos laporan × 3 bulan, akun TB, dan pos rinci. Bila paketmu belum punya `hitung_tangan.py`, tulis `tertutup/periksa_rev11.py` yang menghitung dari kebijakan semua pos yang BERUBAH antara `/tmp/dasar11/<KODE>` dan `/tmp/s7/f/<KODE>`, dan buktikan cocok.
6. `tertutup/CATATAN-PENULIS.md`: tambahkan bagian "Revisi 11": K-nn yang berubah, hasil pemeriksaan, dan keraguan baru atas rumus sesudah revisi (bila ada).

Larangan: jangan mengubah registry, `paket/`, `masukan/`, mesin, `alat/`, `model/`, kunci, `SELISIH.md`, atau berkas paket lain. Jangan menjalankan `alat/siapkan_backtest.py`. Jangan membuka `spec56.json`, `spec-induk.json`, `scan.json`, `larangan.txt`. Generik; tanpa simbol panah atau centang. Simpan sering; jangan berhenti untuk bertanya.

Laporan akhir paling banyak 12 baris: baris pertama ID model yang menjalankanmu; K-nn yang berubah; pos rinci dan mutasi yang diganti; hasil hitung tangan lawan mesin sesudah revisi (berapa cocok dari berapa); keraguan baru; yang belum selesai.
