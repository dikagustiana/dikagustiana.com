# KARTU R12: perbaikan lapis 3 multi-engine milik K12

Baca `ATURAN-KULI.md`, `ATURAN-PERBAIKAN.md`, dan `KARTU-K12.md` di `/home/claude/kerja/kartu/`. Skripmu: `/home/claude/alat/kuli/bangun_K12.py`. Engine sudah diperbaiki kuli R1–R8. **Jangan mengubah engine dan jangan menjalankan tambal_engine.py.**

Sub-industri: OPS-33, OPS-39, OPS-42.

Tugas:
1. **Biaya bersama.** Untuk setiap engine dalam paket, buat baris lapis 3 ASUMSI "porsi biaya bersama <tahap atau engine>" dengan `masuk_ke` ke `L2.E<n>.PORSI_BERSAMA`. Basisnya ditulis di catatan, mis. jam orang atau luas.
2. **Transfer internal.** Untuk setiap kanal transfer antar-engine, isi `L2.E<n>.PORSI_INTERNAL[c=<kanal>]` lewat `masuk_ke` di engine penjual. Sejak itu pendapatan, beban pokok, piutang, PPN, dan pembelian internal dieliminasi di lapis 1. Pertahankan CEK kuantitas keluar = masuk.
3. Selesaikan semua kegagalan validator di paketmu yang berasal dari lapis 3. Pembanding GL berupa Rp MEMO dijadikan AKTUAL berakun. CEK identitas diganti pembanding nyata.
4. Kegagalan yang berasal dari engine dilaporkan dan tidak diakali.

Selesai berarti setiap sub-industri lulus dengan 0 gagal. Hasil akhir: `/home/claude/kerja/hasil-R12.zip` dan laporan.
