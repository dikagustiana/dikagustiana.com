# PENASIHAT P4: tinjauan akhir sebelum rilis 56 paket

Peran: PENASIHAT. Kamu hanya membaca dan memberi nasihat. Jangan menulis di /home/claude/kerja atau /home/claude/alat, dan jangan memutuskan. Jangan membuka /mnt/user-data/uploads atau /home/claude/bp.

Konteks:
- Skema: /home/claude/kerja/bp/BP-SKEMA.md
- Lapis 1: registry-L1.csv
- Engine: registry-L2-E1 sampai E8
- Lapis 3: registry-L3-*.csv
- Paket: /home/claude/kerja/paket/<KODE>/
- Log mandor: /home/claude/kerja/TINJAUAN.md (bagian Fase 3, R1 sampai R12, dan "Mandor: lapis 1 tambahan")
- Validator: /home/claude/alat/periksa_bp.py dan evaluasi.py. Saat ini 56 dari 56 lulus dengan 0 gagal.

Pertanyaan:
1. **Lapis 1 dan antarmuka baru.** Periksa PORSI_BERSAMA, PORSI_INTERNAL dan eliminasinya, DASAR_PPN, BEBAN_KEUANGAN, ASET_TETAP_LAIN, CAPEX_LAIN, PENY_LAIN, PELEPASAN_LAIN, dan L1.14.TALANGAN. Apakah ada jalur kas, laba rugi, atau neraca yang tidak seimbang atau terhitung ganda? Contohnya: PENY_LAIN dalam EBITDA, eliminasi internal terhadap HPP dan persediaan, atau PELEPASAN_LAIN dengan laba pelepasan di PL_LAIN.
2. **Hal ragu di TINJAUAN.md.** Beri rekomendasi untuk masing-masing:
   - baris AKTUAL yang memakai akun yang sama dengan baris model (risiko hitung ganda di TB aktual);
   - E7.BIAYA_KARTU yang diubah dari AKTUAL menjadi ASUMSI supaya bisa jadi target masuk_ke;
   - OVH_GL berakun MAP (R2);
   - biaya armada E6 di OPS-44 yang dibebankan ke kontrak E7;
   - plasma yang dikapitalisasi ke persediaan (R4);
   - pendapatan progres E3 dan komisi kanal (R3);
   - royalti tanpa utang;
   - CEK lapis 3 tanpa penjaga bulan AKTUAL (R10).
3. **Celah validator yang tersisa.** Contohnya identitas lewat definisi berantai antar-engine, yang dilaporkan R10. Untuk tiap celah, usulkan aturan yang bisa diuji tanpa melonggarkan aturan lain.
4. **Akal-akalan yang masih tersisa.** Ambil sampel minimal 6 paket dari keluarga berbeda dan cari jalur yang disambung hanya supaya menjangkau akun.
5. **Daftar BELUM.** Mana yang harus selesai sebelum templat dipakai untuk back test di repo, dan mana yang boleh tetap tercatat?

Format jawaban: temuan bernomor, masing-masing berisi berkas dan id, masalah, tingkat (wajib, sebaiknya, atau catatan), dan cara memeriksa. Paling banyak sekitar 1.500 kata.
