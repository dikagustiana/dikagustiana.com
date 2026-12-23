# KARTU K5

Baca dulu `/home/claude/kerja/kartu/ATURAN-KULI.md`; aturannya berlaku penuh.

Tugas: engine E5 kapasitas × waktu (unit tersedia, okupansi, tarif, pendapatan diterima di muka dan deposit lewat IF_LIAB_OPS_LAIN).
Bangun `registry-L2-E5.csv` sebagai engine baru dengan id `L2.E5.<kode>`, lalu bangun lapis 3 untuk: OPS-40, OPS-43, OPS-48, OPS-51, OPS-55, OPS-56.

Kedalaman harus setara E2 + PRD-03. Setiap langkah flowchart yang menghasilkan data uang atau kuantitas harus punya baris BP. Selesai berarti setiap sub-industri di atas lulus `periksa_bp.py` dengan 0 gagal, dan PETA-nya tidak lagi berstatus OTOMATIS, BELUM_ENGINE, atau BELUM_KELAS tanpa alasan.
