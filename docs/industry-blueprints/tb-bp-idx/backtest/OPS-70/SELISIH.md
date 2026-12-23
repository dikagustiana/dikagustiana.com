# SELISIH OPS-70 (mandor, 22 Des 2026)

Kunci hitung tangan dari KEBIJAKAN dan masukan yang sudah ada (masukan tidak diubah; penyusun kunci tidak membaca rumus). md5 `kunci.csv` berawalan 9e0bb4cf.

- Pos laporan dan akun: 567 dari 567 cocok.
- Pos rinci: 357 dari 357 cocok.
- Uji mutasi rumus: 28 tertangkap dari 28.

## Selisih
Tidak ada.

## Batas bukti
- Cabang yang tidak teruji ada di `CATATAN-PENYUSUN.md` dan `tertutup/CATATAN-PENULIS.md`.
- Keraguan penulis kebijakan atas rumus terbawa apa adanya dan TIDAK dijawab oleh cocoknya kunci.
- Semua berstatus usulan.

## Riwayat penerimaan (mandor, 22 Des 2026)
Pada penerimaan pertama, kunci md5 berawalan 83ae0d60 berselisih 18 pos (9 di Februari, 9 di Maret). Semuanya turunan satu salah hitung di kunci: saldo utang PPh Februari dan Maret memakai beban pajak kini bulan lalu sebagai saldo awal, bukan saldo utang akhir bulan lalu (K-84). Klasifikasi: KUNCI SALAH HITUNG; bukan salah model, bukan beda kebijakan. Penyusun kunci menyetujui, membetulkan satu baris itu di `skenario_ops70/kunci/hitung.py`, dan mencatatnya di `CATATAN-PENYUSUN.md` bagian F. Kunci sesudah perbaikan md5 berawalan 3bd3b815, hasilnya angka di atas. Angka mesin tidak diperlihatkan kepada penyusun; yang ditunjukkan hanya baris hitungannya. Pemeriksaan sendiri penyusun semula tidak menangkapnya karena kas dihitung tidak langsung dari perubahan liabilitas, sehingga neraca dan kas tetap menutup.

Revisi registry 10 (22 Des 2026): rumus templat diperbaiki (rincian di `kerja/REVISI-10.md` dan `kerja/REVISI-10b.md`), lalu kebijakan dan kunci paket ini ditinjau ulang satu kali oleh penulis kebijakan dan penyusun kunci; kunci dihitung ulang dari kebijakan dan masukan yang baru, bukan disesuaikan ke mesin. Hasil sebelum revisi: pos laporan dan akun 567 dari 567; pos rinci 357 dari 357; uji mutasi 24 dari 24 (catatan lengkapnya di `SELISIH-SEBELUM-REVISI-10.md`). md5 `kunci.csv` lama 3bd3b815, baru 4e30db24; `kunci_rinci.csv` lama efcd8e79, baru efcd8e79. Hasil sesudah revisi ada di bagian atas berkas ini.

Revisi registry 11 (22 Des 2026): rumus templat diperbaiki (rincian di `kerja/REVISI-11.md` dan `kerja/REVISI-11b.md`), lalu kebijakan dan kunci paket ini ditinjau ulang satu kali oleh penulis kebijakan dan penyusun kunci; kunci dihitung ulang dari kebijakan dan masukan yang baru, bukan disesuaikan ke mesin. Hasil sebelum revisi: pos laporan dan akun 567 dari 567; pos rinci 357 dari 357; uji mutasi 27 dari 27 (catatan lengkapnya di `SELISIH-SEBELUM-REVISI-11.md`). md5 `kunci.csv` lama 4e30db24, baru 9e0bb4cf; `kunci_rinci.csv` lama efcd8e79, baru a57d7948. Hasil sesudah revisi ada di bagian atas berkas ini.
