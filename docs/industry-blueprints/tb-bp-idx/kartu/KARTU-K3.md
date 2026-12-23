# KARTU K3

Baca dulu `/home/claude/kerja/kartu/ATURAN-KULI.md`; aturannya berlaku penuh.

Tugas: engine E3 konversi yield (bahan masuk, rendemen per tahap, neraca massa, produk ikutan).
Bangun `registry-L2-E3.csv` sebagai engine baru dengan id `L2.E3.<kode>`, lalu bangun lapis 3 untuk: PRD-01, PRD-02, PRD-05, PRD-11, PRD-12, PRD-14, PRD-16, PRD-19, PRD-45.

Kedalaman harus setara E2 + PRD-03. Setiap langkah flowchart yang menghasilkan data uang atau kuantitas harus punya baris BP. Selesai berarti setiap sub-industri di atas lulus `periksa_bp.py` dengan 0 gagal, dan PETA-nya tidak lagi berstatus OTOMATIS, BELUM_ENGINE, atau BELUM_KELAS tanpa alasan.
