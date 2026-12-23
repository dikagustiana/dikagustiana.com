# KARTU R10: perbaikan lapis 3 multi-engine milik K10

Baca `ATURAN-KULI.md`, `ATURAN-PERBAIKAN.md`, dan `KARTU-K10.md` di `/home/claude/kerja/kartu/`. Skripmu: `/home/claude/alat/kuli/bangun_K10.py`. Engine sudah diperbaiki kuli R1–R8. **Jangan mengubah engine dan jangan menjalankan tambal_engine.py.**

Sub-industri: PRD-08, PRD-09, PRD-10.

Tugas:
1. **Biaya bersama.** Untuk setiap engine dalam paket, buat baris lapis 3 ASUMSI "porsi biaya bersama <tahap atau engine>" dengan `masuk_ke` ke `L2.E<n>.PORSI_BERSAMA`. Basisnya ditulis di catatan, mis. jam orang atau luas.
2. **Transfer internal.** Untuk setiap kanal transfer antar-engine, isi `L2.E<n>.PORSI_INTERNAL[c=<kanal>]` lewat `masuk_ke` di engine penjual. Sejak itu pendapatan, beban pokok, piutang, PPN, dan pembelian internal dieliminasi di lapis 1. Pertahankan CEK kuantitas keluar = masuk.
3. Selesaikan semua kegagalan validator di paketmu yang berasal dari lapis 3. Pembanding GL berupa Rp MEMO dijadikan AKTUAL berakun. CEK identitas diganti pembanding nyata.
4. Kegagalan yang berasal dari engine dilaporkan dan tidak diakali.

Selesai berarti setiap sub-industri lulus dengan 0 gagal. Hasil akhir: `/home/claude/kerja/hasil-R10.zip` dan laporan.

Tambahan dari mandor: E4 tidak mengisi `IF_ASET_TETAP_LAIN`. Untuk tanaman perkebunan (TBM/TM) di PRD-08 sampai PRD-10, putuskan di lapis 3 apakah memakai register L1.11 atau baris aset lapis 3. Tulis keputusan itu di catatan, atau tandai BELUM lengkap dengan letaknya.
