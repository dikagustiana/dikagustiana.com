# SELISIH OPS-28 (mandor, 22 Des 2026)

Kunci hitung tangan dari KEBIJAKAN dan masukan yang sudah ada (masukan tidak diubah; penyusun kunci tidak membaca rumus). md5 `kunci.csv` berawalan 8b6e736a.

- Pos laporan dan akun: 456 dari 459 cocok.
- Pos rinci: 612 dari 612 cocok.
- Uji mutasi rumus: 24 tertangkap dari 24.

## Selisih
- `AKUN:K1_PIUTANG_KARYAWAN` 2027-01 : kunci 0, mesin (tidak ada), status TIDAK ADA DI MODEL.
- `AKUN:K1_PIUTANG_KARYAWAN` 2027-02 : kunci 0, mesin (tidak ada), status TIDAK ADA DI MODEL.
- `AKUN:K1_PIUTANG_KARYAWAN` 2027-03 : kunci 0, mesin (tidak ada), status TIDAK ADA DI MODEL.

Klasifikasi mandor: beda penyajian akun: 3 baris (AKUN:K1_PIUTANG_KARYAWAN) berkunci nol dan akun itu tidak dikeluarkan mesin. Semua pos laporan dan pos rinci cocok. Bukan salah model, bukan salah hitung.
Kunci tidak diubah.

## Batas bukti
- Cabang yang tidak teruji ada di `CATATAN-PENYUSUN.md` dan `tertutup/CATATAN-PENULIS.md`.
- Keraguan penulis kebijakan atas rumus terbawa apa adanya dan TIDAK dijawab oleh cocoknya kunci.
- Semua berstatus usulan.

## Riwayat penerimaan (mandor, 22 Des 2026)
Revisi registry 10 (22 Des 2026): rumus templat diperbaiki (rincian di `kerja/REVISI-10.md` dan `kerja/REVISI-10b.md`), lalu kebijakan dan kunci paket ini ditinjau ulang satu kali oleh penulis kebijakan dan penyusun kunci; kunci dihitung ulang dari kebijakan dan masukan yang baru, bukan disesuaikan ke mesin. Hasil sebelum revisi: pos laporan dan akun 456 dari 459; pos rinci 612 dari 612; uji mutasi 23 dari 23 (catatan lengkapnya di `SELISIH-SEBELUM-REVISI-10.md`). md5 `kunci.csv` lama b280d871, baru 8b6e736a; `kunci_rinci.csv` lama c9c30847, baru ac8d1d01. Hasil sesudah revisi ada di bagian atas berkas ini.
