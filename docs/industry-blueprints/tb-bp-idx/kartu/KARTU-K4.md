# KARTU K4

Baca dulu `/home/claude/kerja/kartu/ATURAN-KULI.md`; aturannya berlaku penuh.

Tugas: engine E4 kohort biologis (populasi, mortalitas, pakan, nilai wajar aset biologis lewat IF_ASET_OPS_LAIN dan IF_PL_LAIN).
Bangun `registry-L2-E4.csv` sebagai engine baru dengan id `L2.E4.<kode>`, lalu bangun lapis 3 untuk: PRD-06, PRD-07.

Kedalaman harus setara E2 + PRD-03. Setiap langkah flowchart yang menghasilkan data uang atau kuantitas harus punya baris BP. Selesai berarti setiap sub-industri di atas lulus `periksa_bp.py` dengan 0 gagal, dan PETA-nya tidak lagi berstatus OTOMATIS, BELUM_ENGINE, atau BELUM_KELAS tanpa alasan.
