# SELISIH OPS-70 (mandor, 22 Des 2026)

Kunci hitung tangan dari KEBIJAKAN dan masukan yang sudah ada (masukan tidak diubah; penyusun kunci tidak membaca rumus). md5 `kunci.csv` berawalan 3bd3b815.

- Pos laporan dan akun: 567 dari 567 cocok.
- Pos rinci: 357 dari 357 cocok.
- Uji mutasi rumus: 24 tertangkap dari 24.

## Selisih
Tidak ada.

## Batas bukti
- Cabang yang tidak teruji ada di `CATATAN-PENYUSUN.md` dan `tertutup/CATATAN-PENULIS.md`.
- Keraguan penulis kebijakan atas rumus terbawa apa adanya dan TIDAK dijawab oleh cocoknya kunci.
- Semua berstatus usulan.

## Riwayat penerimaan (mandor, 22 Des 2026)
Pada penerimaan pertama, kunci md5 berawalan 83ae0d60 berselisih 18 pos (9 di Februari, 9 di Maret). Semuanya turunan satu salah hitung di kunci: saldo utang PPh Februari dan Maret memakai beban pajak kini bulan lalu sebagai saldo awal, bukan saldo utang akhir bulan lalu (K-84). Klasifikasi: KUNCI SALAH HITUNG; bukan salah model, bukan beda kebijakan. Penyusun kunci menyetujui, membetulkan satu baris itu di `skenario_ops70/kunci/hitung.py`, dan mencatatnya di `CATATAN-PENYUSUN.md` bagian F. Kunci sesudah perbaikan md5 berawalan 3bd3b815, hasilnya angka di atas. Angka mesin tidak diperlihatkan kepada penyusun; yang ditunjukkan hanya baris hitungannya. Pemeriksaan sendiri penyusun semula tidak menangkapnya karena kas dihitung tidak langsung dari perubahan liabilitas, sehingga neraca dan kas tetap menutup.
