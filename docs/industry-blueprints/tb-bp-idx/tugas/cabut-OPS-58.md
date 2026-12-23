Kamu PENCABUT PENGGANJAL untuk paket OPS-58. Bahasa Indonesia. Boleh membaca semua berkas di /home/claude kecuali `spec56.json`, `spec-induk.json`, `scan.json`, `larangan.txt`.

## Latar
Data rekaan paket OPS-58 (`skenario_ops58/tulis_masukan.py` → `backtest/OPS-58/masukan/`) memuat "isian pengganjal": angka yang diisi hanya supaya rumus registry tidak membagi nol atau supaya produk yang tidak melewati suatu stasiun/tahap tetap terhitung (rendemen satu, cavity satu, stok dummy, harga di pasangan kosong, borongan dipindah stasiun, dan sejenisnya). Dua perbaikan registry sudah dipasang dan salinan `backtest/OPS-58/paket/` sudah yang baru:
- penjaga pembagi nol: `kerja/PENJAGA-PEMBAGI.md` (bagian 4 = daftar pengganjal yang kini bisa dicabut, per paket), BP-SKEMA §13;
- rute produk E2/E3: `kerja/RUTE-PRODUK.md` (bagian 5 = daftar pengganjal rute, per paket; penanda `TIDAK_LEWAT[p,s]` diisi teks `YA`), BP-SKEMA §14.
Catatan paket sendiri: `backtest/OPS-58/CATATAN-PAKET.md`.

## Tugas
1. Baca butir untuk OPS-58 di kedua daftar dan catatan paket. Untuk tiap pengganjal: cabut dari `skenario_ops58/tulis_masukan.py` (untuk rute: isi penanda `TIDAK_LEWAT` dan cabut pengganjalnya; kembalikan juga penempatan yang dulu dipaksa, mis. borongan ke stasiun yang semestinya, bila daftar menyebutnya). Butir yang menurut daftar BELUM bisa dicabut dibiarkan. Jangan mengubah bagian skenario lain.
2. Bangkitkan ulang masukan, jalankan mesin ke `backtest/OPS-58/keluaran/`: cek neraca 0 tiap bulan, tidak ada galat di baris laporan. Bila sesudah dicabut laporan galat atau angkanya jadi tidak masuk akal, KEMBALIKAN butir itu dan catat sebagai celah yang belum tertutup, dengan bukti.
3. Catat pengaruhnya: laba bersih dan jumlah aset tiap bulan sebelum dan sesudah pencabutan (jalankan mesin atas masukan lama ke /tmp dulu sebagai pembanding). Pengganjal yang benar seharusnya hampir tidak mengubah angka; jelaskan tiap perubahan yang berarti.
4. Sesuaikan `model/susunan_ops58.py` dan `model/uji_ubah_ops58.py` hanya bila perlu (mis. menampilkan penanda rute), lalu buktikan lagi: `bash model/uji_ops58.sh` 0 galat rumus dan Excel lawan mesin cocok penuh, cek neraca dan jumlah cek 0 tiap bulan; `python3 model/uji_ubah_ops58.py` semua kasus seperti sebelumnya.
5. Perbarui `backtest/OPS-58/CATATAN-PAKET.md`: bagian baru "Pengganjal dicabut (Des 2026)" berisi butir yang dicabut, yang dibiarkan dan alasannya, dan pengaruh ke angka.

## Batas
- JANGAN mengubah registry, paket, mesin, `alat/`, kunci, berkas bersama `model/` (bangun_excel, susunan_umum*, susunan_multi, susunan_e*), atau berkas paket lain. Agen lain bekerja bersamaan di paket lain. Bila butuh perubahan berkas bersama, catat saja.
- Tidak melonggarkan pembanding. Data tetap REKAAN dan generik.

## Laporan akhir (paling banyak 6 baris)
Jumlah butir dicabut / dibiarkan / dikembalikan; laba bersih tiga bulan sebelum dan sesudah; Excel lawan mesin; kasus ubah; hal yang perlu perubahan berkas bersama atau registry.
