# KARTU K6

Baca dulu `/home/claude/kerja/kartu/ATURAN-KULI.md`; aturannya berlaku penuh.

Tugas: engine E6 armada dan trip (armada sebagai dimensi engine; penyusutan armada tetap lewat register aset L1.11 dengan tujuan PABRIK; uang jalan sebagai aset operasi lain).
Bangun `registry-L2-E6.csv` sebagai engine baru dengan id `L2.E6.<kode>`, lalu bangun lapis 3 untuk: OPS-37, OPS-38, OPS-41.

Kedalaman harus setara E2 + PRD-03. Setiap langkah flowchart yang menghasilkan data uang atau kuantitas harus punya baris BP. Selesai berarti setiap sub-industri di atas lulus `periksa_bp.py` dengan 0 gagal, dan PETA-nya tidak lagi berstatus OTOMATIS, BELUM_ENGINE, atau BELUM_KELAS tanpa alasan.
