# KARTU K8

Baca dulu `/home/claude/kerja/kartu/ATURAN-KULI.md`; aturannya berlaku penuh.

Tugas: engine E8 jam orang (headcount billable, jam tersedia, utilisasi, tarif, pekerjaan belum ditagih lewat IF_ASET_OPS_LAIN).
Bangun `registry-L2-E8.csv` sebagai engine baru dengan id `L2.E8.<kode>`, lalu bangun lapis 3 untuk: OPS-50, OPS-52, OPS-53, OPS-54.

Kedalaman harus setara E2 + PRD-03. Setiap langkah flowchart yang menghasilkan data uang atau kuantitas harus punya baris BP. Selesai berarti setiap sub-industri di atas lulus `periksa_bp.py` dengan 0 gagal, dan PETA-nya tidak lagi berstatus OTOMATIS, BELUM_ENGINE, atau BELUM_KELAS tanpa alasan.
