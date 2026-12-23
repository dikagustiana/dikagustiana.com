# KARTU SX5: spec baru PRD-80 kilang, petrokimia, dan pupuk
Baca `/home/claude/kartu/ATURAN-SX.md` dulu.
Tulis berkas baru `/home/claude/kerja/idx/spec/PRD-80-refining-petrochemicals-and-fertilisers.json` (slug `prd80`). Kode IDX-IC: A111 (bagian penyulingan), B111, B112. Engine E3.
Isi minimum ada di LAPORAN-P6 bagian 4: 8 halaman PR-E1 sampai PR-E8, baris fsli_map wajib, ue_tree, dan minimal 5 tie pembanding nyata.
Keputusan untuk dua hal terbuka di laporan:
- Produk gabungan dari satu umpan: tulis di halaman proses sebagai alokasi biaya gabungan menurut nilai jual relatif dengan neraca massa gabungan (umpan = Σ produk + ikutan + loss), dan kredit produk ikutan menurut nilai realisasi neto.
- Subsidi pupuk: kanal penjualan "pemerintah" (piutang subsidi dengan hari tagih dan porsi PPN sendiri), bukan aset khusus.
Acuan gaya: spec PRD lama di spec56.json yang berbasis E3 (mis. PRD-12, PRD-14, PRD-16) dan bagian kilang pada spec PRD-57 versi awal (baca dari `/home/claude/in5/idx/spec/PRD-57-oil-and-gas-upstream-and-refining.json`; jangan ubah berkas itu).
