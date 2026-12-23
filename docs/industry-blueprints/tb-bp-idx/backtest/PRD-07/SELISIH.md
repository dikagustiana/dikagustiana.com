# SELISIH PRD-07 (mandor, 22 Des 2026)

Kunci hitung tangan dari KEBIJAKAN dan masukan yang sudah ada (masukan tidak diubah; penyusun kunci tidak membaca rumus). md5 `kunci.csv` berawalan 5ad58fcd.

- Pos laporan dan akun: 371 dari 375 cocok.
- Pos rinci: 483 dari 483 cocok.
- Uji mutasi rumus: 25 tertangkap dari 25.

## Selisih
- `L1.15.MK_ASET` 2027-02 : kunci 8701662648, mesin 8562156049.017201483833390648, status SELISIH.
- `L1.15.MK_LIAB` 2027-02 : kunci 2367535114, mesin 2228028515.444265298620538471, status SELISIH.
- `L1.15.TOTAL_ASET` 2027-02 : kunci 12810498651, mesin 12670992052.29500410075219351, status SELISIH.
- `L1.15.TOTAL_LIAB` 2027-02 : kunci 3773004968, mesin 3633498369.006714825393564556, status SELISIH.

Klasifikasi mandor: beda kebijakan, perlu keputusan pemilik, selisih lama. Di Februari saldo PPN dan utang PPh sama-sama lebih bayar; kunci mengikuti kalimat kebijakan (lebih bayar disajikan sebagai aset), rumus lapis umum membiarkannya bertanda negatif di liabilitas modal kerja. Laba, ekuitas, kas, dan aset bersih sama; yang berbeda hanya jumlah aset dan jumlah liabilitas, sama besar. Selisih ini sama dengan catatan sebelum revisi 11 (pos dan bulan yang sama; lihat `SELISIH-SEBELUM-REVISI-11.md`) dan bukan akibat revisi 11.
Kunci tidak diubah.

## Batas bukti
- Cabang yang tidak teruji ada di `CATATAN-PENYUSUN.md` dan `tertutup/CATATAN-PENULIS.md`.
- Keraguan penulis kebijakan atas rumus terbawa apa adanya dan TIDAK dijawab oleh cocoknya kunci.
- Semua berstatus usulan.

## Riwayat penerimaan (mandor, 22 Des 2026)
Revisi registry 11 (22 Des 2026): rumus templat diperbaiki (rincian di `kerja/REVISI-11.md` dan `kerja/REVISI-11b.md`), lalu kebijakan dan kunci paket ini ditinjau ulang satu kali oleh penulis kebijakan dan penyusun kunci; kunci dihitung ulang dari kebijakan dan masukan yang baru, bukan disesuaikan ke mesin. Hasil sebelum revisi: pos laporan dan akun 368 dari 372; pos rinci 483 dari 483; uji mutasi 24 dari 24 (catatan lengkapnya di `SELISIH-SEBELUM-REVISI-11.md`). md5 `kunci.csv` lama 196627e3, baru 5ad58fcd; `kunci_rinci.csv` lama f26d5fc0, baru f26d5fc0. Hasil sesudah revisi ada di bagian atas berkas ini.
