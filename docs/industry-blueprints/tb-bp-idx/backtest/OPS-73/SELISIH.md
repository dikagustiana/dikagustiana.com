# SELISIH OPS-73 (mandor, 22 Des 2026)

Kunci hitung tangan dari KEBIJAKAN dan masukan yang sudah ada (masukan tidak diubah; penyusun kunci tidak membaca rumus). md5 `kunci.csv` berawalan c20c4308.

- Pos laporan dan akun: 567 dari 570 cocok.
- Pos rinci: 369 dari 369 cocok.
- Uji mutasi rumus: 33 tertangkap dari 33.

## Selisih
- `AKUN:K14_HPP_KARTU` 2027-01 : kunci 0, mesin (tidak ada), status TIDAK ADA DI MODEL.
- `AKUN:K14_HPP_KARTU` 2027-02 : kunci 0, mesin (tidak ada), status TIDAK ADA DI MODEL.
- `AKUN:K14_HPP_KARTU` 2027-03 : kunci 0, mesin (tidak ada), status TIDAK ADA DI MODEL.

Klasifikasi mandor: beda penyajian akun: 3 baris (AKUN:K14_HPP_KARTU) berkunci nol dan akun itu tidak dikeluarkan mesin. Semua pos laporan dan pos rinci cocok. Bukan salah model, bukan salah hitung.
Kunci tidak diubah.

## Batas bukti
- Cabang yang tidak teruji ada di `CATATAN-PENYUSUN.md` dan `tertutup/CATATAN-PENULIS.md`.
- Keraguan penulis kebijakan atas rumus terbawa apa adanya dan TIDAK dijawab oleh cocoknya kunci.
- Semua berstatus usulan.

## Riwayat penerimaan (mandor, 22 Des 2026)
Revisi registry 10 (22 Des 2026): rumus templat diperbaiki (rincian di `kerja/REVISI-10.md` dan `kerja/REVISI-10b.md`), lalu kebijakan dan kunci paket ini ditinjau ulang satu kali oleh penulis kebijakan dan penyusun kunci; kunci dihitung ulang dari kebijakan dan masukan yang baru, bukan disesuaikan ke mesin. Hasil sebelum revisi: pos laporan dan akun 564 dari 567; pos rinci 369 dari 369 (catatan lengkapnya di `SELISIH-SEBELUM-REVISI-10.md`). md5 `kunci.csv` lama 5def9450, baru c20c4308; `kunci_rinci.csv` lama 477159f1, baru 477159f1. Hasil sesudah revisi ada di bagian atas berkas ini.

Revisi registry 11 (22 Des 2026): rumus templat di paket ini berubah tanpa mengubah angka pada masukan rekaan ini (baris atau akun baru bernilai nol, atau rumus yang hasilnya sama selama cabang barunya tidak hidup; rincian di `kerja/REVISI-11.md` dan `kerja/REVISI-11b.md`). Kebijakan disesuaikan penulis kebijakan (lihat `REVISI-11-KEBIJAKAN.md`). Kunci TIDAK dihitung ulang: md5 `kunci.csv` tetap c20c4308 dan tetap dibandingkan dengan mesin sesudah revisi. Batas bukti: cabang rumus yang baru tidak teruji oleh kunci ini, dan akun baru bernilai nol tidak ada di kunci. Hasil sebelum revisi: pos laporan dan akun 567 dari 570; pos rinci 369 dari 369; uji mutasi 33 dari 33 (catatan lengkapnya di `SELISIH-SEBELUM-REVISI-11.md`). Hasil sesudah revisi ada di bagian atas berkas ini.
