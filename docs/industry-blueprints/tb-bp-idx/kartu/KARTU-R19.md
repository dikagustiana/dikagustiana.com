# KARTU R19: sisa temuan P5 (lapis 3 saja; engine tidak diubah)
Baca ATURAN-KULI.md, ATURAN-PERBAIKAN.md, dan ATURAN-PUTARAN4.md. Skripmu: bangun_K10.py, bangun_K12.py, bangun_K9.py, dan bangun_K11.py. Kerjakan satu per satu, karena hanya kamu yang bekerja sekarang.

Setelah selesai, jalankan `bash /home/claude/alat/bangun_semua.sh`. Hasilnya harus 56 dari 56 dengan 0 gagal.

1. **Wajib: harga transfer di PRD-08, 09, 10 (K10) dan OPS-33 (K12).** Pakai pola PRD-20 (K9: TRANSFER_HARGA dan TRANSFER_HARGA_E2), yaitu harga transfer = biaya dengan faktor skenario dinetralkan.
   - Harga jual kanal internal E4/E1 diisi RUMUS dari biaya unit dibagi (1 + skenario harga).
   - Harga bahan internal di pembeli (E3/E2) diisi RUMUS dari biaya yang sama, dibagi (1 + skenario bahan). Untuk E3, dikali juga (1 − refaksi) bahan sendiri.
   - Dengan begitu CEK_TRANSFER_RP nol, juga saat skenario dipakai.
   - Di OPS-33, CEK_TRANSFER_RP hanya membandingkan pembelian E2 dari kanal gudang sendiri, bukan seluruh pembelian E2.
2. **Sebaiknya: PRD-15 dan PRD-20 (K9).** `OVH_GL_E2` dan `OVH_GL_E3` saat ini AKTUAL berakun K3_OVH_GL. Jadikan RUMUS pembanding tanpa akun dari `L1.16.AKTUAL_GL[n: L3.<kode>.KELOMPOK_GL=…]`, mengikuti pola PRD-23 (`L3.PRD23.OVH_GL` dan `KELOMPOK_GL`).
3. **Wajib: OPS-44 (K11).** `L2.E6.HARGA` masih terbuka. Tambahkan CEK penjaga (bukan tie): jumlah pendapatan E6 harus kosong di OPS-44, karena armada hanya melayani kontrak E7. Tulis juga catatannya.

Hasil: hasil-R19.zip dan laporan.
