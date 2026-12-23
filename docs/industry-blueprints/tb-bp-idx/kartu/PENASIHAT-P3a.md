# PENASIHAT P3a: tinjau engine E1, E3, E4 dan contoh lapis 3

Peran: PENASIHAT. Hanya membaca dan menasihati; jangan menulis di /home/claude/kerja atau /home/claude/alat, dan jangan memutuskan.

Konteks:
- Skema: /home/claude/kerja/bp/BP-SKEMA.md
- Engine acuan yang sudah dua kali ditinjau: registry-L2-E2.csv
- Engine baru dibangun kuli (Sonnet): /home/claude/kerja/bp/registry-L2-<E>.csv
- Lapis 3: /home/claude/kerja/bp/registry-L3-<KODE>.csv
- Paket terakit: /home/claude/kerja/paket/<KODE>/
- Catatan mandor: /home/claude/kerja/TINJAUAN.md (bagian Fase 2)
- Validator: python3 -I /home/claude/alat/periksa_bp.py /home/claude/kerja/paket/<KODE> /home/claude/kerja/spec56.json /home/claude/alat/scan.json /home/claude/alat/larangan.txt

Tinjau engine E1, E3, E4 dan sub-industri contoh: OPS-27, OPS-30, OPS-36, PRD-13 (E1); PRD-01, PRD-11, PRD-16, PRD-45 (E3); PRD-06, PRD-07 (E4).

Pertanyaan:
1. Kesalahan akuntansi di tiap engine: mutasi persediaan/aset tanpa lawan, hitung ganda dengan L1 (upah, THR, penyusutan, PPN), pendapatan atau beban yang tidak sampai laba rugi, saldo yang tidak sampai neraca, dan baris SUBTOTAL ber-FSLI beban/aset yang sebenarnya harus berakun (contoh yang sudah diketahui: PRD-45 DEPLESI/AKRESI, PRD-16 ASET_KONTRAK).
2. Apakah engine mencapai isi minimum di BP-SKEMA §6 dan kedalaman setara E2?
3. Akal-akalan yang meloloskan validator tanpa makna ekonomi (input disambungkan secara artifisial supaya menjangkau akun, langkah yang tidak relevan, CEK identitas).
4. Celah validator baru yang terlihat dari hasil kuli, dengan usul aturan yang bisa diuji.
5. Kandidat naik lapis dari laporan kuli di TINJAUAN.md: mana yang benar-benar perlu ke lapis 1 atau antarmuka, mana yang cukup di engine.

Format: temuan bernomor (berkas dan id, masalah, tingkat wajib/sebaiknya/catatan, cara memeriksa). Maksimal sekitar 1.200 kata. Jangan membuka /mnt/user-data/uploads atau /home/claude/bp.
