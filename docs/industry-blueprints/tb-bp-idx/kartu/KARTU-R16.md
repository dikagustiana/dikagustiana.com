# KARTU R16: E5 (OPS-40, 43, 48, 51, 55, 56)
Baca ATURAN-KULI.md, ATURAN-PERBAIKAN.md, dan ATURAN-PUTARAN4.md. Skripmu: bangun_K5.py.

1. **Wajib:** `L2.E5.IF_DASAR_PPN` belum dikali (1 − PORSI_INTERNAL[c]), padahal IF_DASAR_PIUTANG sudah. Samakan.
2. **Sebaiknya:** `L3.OPS55` dan `L3.OPS56.KOMISI_AGEN` masuk BEBAN_JUAL_LAIN engine, sementara L1.8.KOMISI tetap terbuka di kanal yang sama. Pakai pola OPS-48 (lewat L1.8.KOMISI saja), atau tulis "L1.8.KOMISI_PCT kanal itu harus kosong" di catatan.
3. **Catatan:** `L3.OPS56.F_PROPERTI` merujuk AKTUAL tanpa penjaga STATUS. Pastikan baris itu analisis tanpa akun, atau beri penjaga.
4. **Sebaiknya:** buat akun properti investasi sendiri (K5_) untuk OPS-56, menggantikan ASET_TETAP pada NILAI_PROPERTI.

Selesai bila keenam sub-industri dan OPS-33 serta OPS-49 (pemakai E5) lulus dengan 0 gagal. Hasil: hasil-R16.zip dan laporan.
