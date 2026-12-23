# KARTU R15: E7 dan lapis 3 OPS-46, OPS-44, PRD-47
Baca ATURAN-KULI.md, ATURAN-PERBAIKAN.md, dan ATURAN-PUTARAN4.md. Skripmu: bangun_K7.py, lalu bangun_K11.py (L3 OPS-44 dan PRD-47).

1. **Wajib:** kembalikan `L2.E7.BIAYA_KARTU` ke tipe AKTUAL. Pengisi AKTUAL kini boleh mengisi sel AKTUAL. OPS-46 sekarang gagal karena hal ini.
2. **Wajib (OPS-44):** `E7.POC_KUM = BIAYA_KUM / EAC`, padahal BIAYA_KUM tidak memuat biaya armada milik sendiri (E6). Akibatnya progres dan pendapatan tertahan.
   - Tambahkan sel E7 bertipe ASUMSI MEMO "biaya dari engine lain dalam paket" per proyek. Sel ini masuk BIAYA_KUM dan EAC, tetapi tidak masuk IF_HPP, karena bebannya sudah ada di engine asal.
   - Di OPS-44, isi sel itu dari biaya armada E6 lewat baris L3 RUMUS dengan masuk_ke.
3. **Wajib (OPS-44):** `L3.OPS44.BEBAN_MOBIL` masuk ke `E7.OVH_TUNDA`, yang akunnya untuk overhead akibat keterlambatan. Buat sel dan akun mobilisasi sendiri di E7: biaya mobilisasi dan demobilisasi per proyek, akun K7_ berawalan.
4. **Sebaiknya:** E7 punya mode nilai kontrak langsung (kontrak bertarif), supaya OPS-44 tidak dipaksa lewat `MARKUP_TARIF = 1 − RAP/NILAI` dan `AKTIVITAS_JAM = SATU`. Kalau terlalu besar, tulis kandidat naik lapis.
5. **Sebaiknya (PRD-47):** `KIRIM_TOTAL` masuk BEBAN_JUAL_LAIN engine, sementara L1.8.KIRIM tetap terbuka. Pilih satu jalur dan tulis "L1.8.KIRIM_UNIT harus kosong" di catatan.

Selesai bila OPS-46, OPS-44, PRD-47, dan OPS-49 lulus dengan 0 gagal. Hasil: hasil-R15.zip dan laporan.
