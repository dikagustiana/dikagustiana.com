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

Revisi registry 11 (22 Des 2026): rumus templat di paket ini berubah tanpa mengubah angka pada masukan rekaan ini (baris atau akun baru bernilai nol, atau rumus yang hasilnya sama selama cabang barunya tidak hidup; rincian di `kerja/REVISI-11.md` dan `kerja/REVISI-11b.md`). Kebijakan disesuaikan penulis kebijakan (lihat `REVISI-11-KEBIJAKAN.md`). Kunci TIDAK dihitung ulang: md5 `kunci.csv` tetap 8b6e736a dan tetap dibandingkan dengan mesin sesudah revisi. Batas bukti: cabang rumus yang baru tidak teruji oleh kunci ini, dan akun baru bernilai nol tidak ada di kunci. Hasil sebelum revisi: pos laporan dan akun 456 dari 459; pos rinci 612 dari 612; uji mutasi 24 dari 24 (catatan lengkapnya di `SELISIH-SEBELUM-REVISI-11.md`). Hasil sesudah revisi ada di bagian atas berkas ini.
