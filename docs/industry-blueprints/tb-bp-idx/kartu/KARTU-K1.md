# KARTU K1

Baca dulu `/home/claude/kerja/kartu/ATURAN-KULI.md`; aturannya berlaku penuh.

Tugas: engine E1 arus persediaan (distribusi, ritel, perdagangan).
Bangun `registry-L2-E1.csv` sebagai engine baru dengan id `L2.E1.<kode>`, lalu bangun lapis 3 untuk: OPS-27, OPS-28, OPS-29, OPS-30, OPS-31, OPS-32, OPS-34, OPS-35, OPS-36, PRD-13.

Kedalaman harus setara E2 + PRD-03. Setiap langkah flowchart yang menghasilkan data uang atau kuantitas harus punya baris BP. Selesai berarti setiap sub-industri di atas lulus `periksa_bp.py` dengan 0 gagal, dan PETA-nya tidak lagi berstatus OTOMATIS, BELUM_ENGINE, atau BELUM_KELAS tanpa alasan.
