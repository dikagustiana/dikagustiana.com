# PENASIHAT P2: periksa perbaikan atas temuan P1

Peran: PENASIHAT. Hanya membaca dan menasihati; jangan menulis berkas dan jangan memutuskan.

Mandor sudah membangun ulang registry dan validator berdasarkan 30 temuan P1. Berkas baru:
- Paket: /home/claude/kerja/bp/ (BP-SKEMA.md v2, registry-L1.csv, registry-L2-IF.csv, registry-L2-E2.csv, registry-L3-PRD-03.csv, akun-tb-usulan.csv)
- Alat: /home/claude/alat/bangun_registry.py, periksa_bp.py, uji_periksa.py (dibaca sebagai teks; boleh dijalankan)
- Perintah validator: python3 -I /home/claude/alat/periksa_bp.py /home/claude/kerja/bp /home/claude/kerja/spec56.json /home/claude/alat/scan.json /home/claude/alat/larangan.txt
- Uji negatif: python3 -I /home/claude/alat/uji_periksa.py /home/claude/kerja/bp /home/claude/kerja/spec56.json /home/claude/alat/scan.json /home/claude/alat/larangan.txt

Pertanyaan:
1. Untuk setiap temuan P1 bertingkat wajib (1–11, 15–18, 21, 23–30): sudah selesai, sebagian, atau belum? Jawab satu baris per temuan.
2. Kesalahan baru apa yang muncul akibat perbaikan? Perhatikan khusus: keseimbangan neraca (apakah ada mutasi yang tidak punya lawan di neraca atau arus kas), PPN di piutang dan utang, revolver, mutasi WIP dan barang jadi, alokasi overhead dengan faktor serap, serta hitung ganda upah.
3. Celah validator yang masih ada. Uji dengan mutasi pada salinan di /tmp/penasihat2/ saja.
4. Apakah skema dan antarmuka L2.IF siap dipakai sebagai cetakan untuk engine E1 dan E3–E8? Kalau belum, apa yang harus ditambah lebih dulu?

Format: temuan bernomor (id, masalah, tingkat wajib/sebaiknya/catatan, cara memeriksa). Maksimal sekitar 1.000 kata.
Jangan membuka /mnt/user-data/uploads dan /home/claude/bp (data klien).
