# SELISIH PRD-72 (mandor, 22 Des 2026)

Kunci hitung tangan dari KEBIJAKAN dan masukan yang sudah ada (masukan tidak diubah; penyusun kunci tidak membaca rumus). md5 `kunci.csv` berawalan 74264ed4.

- Pos laporan dan akun: 409 dari 411 cocok.
- Pos rinci: 780 dari 780 cocok.
- Uji mutasi rumus: 28 tertangkap dari 28.

## Selisih
- `AKUN:POTONGAN` 2027-02 : kunci 606660000, mesin 639993333.3333333333333333333, status SELISIH.
- `AKUN:POTONGAN` 2027-03 : kunci 930260000, mesin 996926666.6666666666666666666, status SELISIH.

Klasifikasi mandor: beda pemetaan akun TB, selisih lama. Kunci hanya memuat potongan engine sewa di akun potongan; mesin juga memasukkan potongan engine real estat ke akun yang sama. Semua pos laporan cocok. Kebijakan tidak menyebut isi akun itu per engine. Selisih ini sama dengan catatan sebelum revisi 11 (pos dan bulan yang sama; lihat `SELISIH-SEBELUM-REVISI-11.md`) dan bukan akibat revisi 11.
Kunci tidak diubah.

## Batas bukti
- Cabang yang tidak teruji ada di `CATATAN-PENYUSUN.md` dan `tertutup/CATATAN-PENULIS.md`.
- Keraguan penulis kebijakan atas rumus terbawa apa adanya dan TIDAK dijawab oleh cocoknya kunci.
- Semua berstatus usulan.

## Riwayat penerimaan (mandor, 22 Des 2026)
Revisi registry 11 (22 Des 2026): rumus templat diperbaiki (rincian di `kerja/REVISI-11.md` dan `kerja/REVISI-11b.md`), lalu kebijakan dan kunci paket ini ditinjau ulang satu kali oleh penulis kebijakan dan penyusun kunci; kunci dihitung ulang dari kebijakan dan masukan yang baru, bukan disesuaikan ke mesin. Hasil sebelum revisi: pos laporan dan akun 382 dari 384; pos rinci 780 dari 780 (catatan lengkapnya di `SELISIH-SEBELUM-REVISI-11.md`). md5 `kunci.csv` lama f2375d7e, baru 74264ed4; `kunci_rinci.csv` lama 0ce2adaf, baru 0ce2adaf. Hasil sesudah revisi ada di bagian atas berkas ini.
