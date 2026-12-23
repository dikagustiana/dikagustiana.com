# SELISIH PRD-02 (mandor, 19 Des 2026)

Kunci hitung tangan dari KEBIJAKAN dan masukan yang sudah ada (masukan tidak diubah; penyusun kunci tidak membaca rumus). md5 `kunci.csv` berawalan 08429bee.

- Pos laporan dan akun: 231 dari 231 cocok.
- Pos rinci: 422 dari 423 cocok.
- Uji mutasi rumus: 23 dari 23 tertangkap.

## Selisih
- `UPAH_VARIABEL` (pos rinci, bulan dengan shift tambahan terbuka): kunci memasukkan biaya shift tambahan, mesin tidak. Baris engine itu memang upah jam dan borongan saja; biaya shift baru ditambahkan di baris antarmuka ke lapis umum. Jumlah yang masuk laporan sama (semua pos laporan cocok). Klasifikasi: **beda kalimat kebijakan** (K-52 menulis "ditambah biaya shift" tanpa membedakan baris engine dan antarmuka). Bukan salah model, bukan salah hitung kunci. Kunci tidak diubah.

## Batas bukti
- Skenario tidak dirancang untuk menguji semua cabang; cabang yang tidak teruji ada di `CATATAN-PENYUSUN.md` dan `tertutup/CATATAN-PENULIS.md`.
- Keraguan penulis kebijakan atas rumus (di `tertutup/CATATAN-PENULIS.md`) terbawa apa adanya dan TIDAK dijawab oleh cocoknya kunci: kebijakan menggambarkan rumus apa adanya.
- Semua berstatus usulan.
