# SELISIH PRD-18 (mandor, 22 Des 2026)

Kunci hitung tangan dari KEBIJAKAN dan masukan yang sudah ada (masukan tidak diubah; penyusun kunci tidak membaca rumus). md5 `kunci.csv` berawalan 6ead70cf.

- Pos laporan dan akun: 276 dari 276 cocok.
- Pos rinci: 664 dari 666 cocok.
- Uji mutasi rumus: 27 tertangkap dari 27.

## Selisih
- `L2.E2.UPAH_VARIABEL`  2027-02: kunci 63046830.496583, mesin 22766830.4965829108289074689, status SELISIH.
- `L2.E2.UPAH_VARIABEL`  2027-03: kunci 61682508.908904, mesin 21402508.90890421353909468447, status SELISIH.

Klasifikasi mandor: beda kalimat kebijakan, selisih lama. Kunci memasukkan biaya shift tambahan ke pos rinci upah variabel, mesin tidak: baris engine itu hanya upah jam dan borongan, biaya shift baru ditambahkan di baris antarmuka ke lapis umum. Jumlah yang masuk laporan sama (semua pos laporan cocok). Bukan salah model, bukan salah hitung kunci. Selisih ini sama dengan catatan sebelum revisi 11 (pos dan bulan yang sama; lihat `SELISIH-SEBELUM-REVISI-11.md`) dan bukan akibat revisi 11.
Kunci tidak diubah.

## Batas bukti
- Cabang yang tidak teruji ada di `CATATAN-PENYUSUN.md` dan `tertutup/CATATAN-PENULIS.md`.
- Keraguan penulis kebijakan atas rumus terbawa apa adanya dan TIDAK dijawab oleh cocoknya kunci.
- Semua berstatus usulan.

## Riwayat penerimaan (mandor, 22 Des 2026)
Revisi registry 11 (22 Des 2026): rumus templat diperbaiki (rincian di `kerja/REVISI-11.md` dan `kerja/REVISI-11b.md`), lalu kebijakan dan kunci paket ini ditinjau ulang satu kali oleh penulis kebijakan dan penyusun kunci; kunci dihitung ulang dari kebijakan dan masukan yang baru, bukan disesuaikan ke mesin. Hasil sebelum revisi: pos laporan dan akun 273 dari 273; pos rinci 664 dari 666 (catatan lengkapnya di `SELISIH-SEBELUM-REVISI-11.md`). md5 `kunci.csv` lama 12795257, baru 6ead70cf; `kunci_rinci.csv` lama 7049fbb1, baru 7049fbb1. Hasil sesudah revisi ada di bagian atas berkas ini.
