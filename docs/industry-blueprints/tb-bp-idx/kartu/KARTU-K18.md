# KARTU K18: blok pungutan per unit (cukai), garansi, dan kapitalisasi pengembangan di E2 dan E3 + paket PRD-66 dan PRD-65
Baca `ATURAN-F5.md` dulu.
Tulis alat `/home/claude/alat/tambal_e2e3_blok.py` (idempoten; menambah baris ke `registry-L2-E2.csv` dan `registry-L2-E3.csv`, menyunting rumus ekspor engine bila perlu, netral bila tidak diisi), `bangun_K18.py` → `registry-L3-PRD-66.csv` (E2), `registry-L3-PRD-65.csv` (E3), `akun-tambahan-K18.csv`, PETA keduanya.
Isi: KEPUTUSAN-P6 (cukai, garansi, pengembangan) dan LAPORAN-P6 T11, T26, T10, B-21 sampai B-25. Wajib:
- Blok pungutan per unit di E2 dan E3 (rumus sama, dimensi produk masing-masing engine): tarif per produk, pita ditebus (pemicu tebus) atau cukai saat keluar pabrik (pemicu keluar), saldo pita (ke IF_SALDO_PERSEDIAAN), cukai melekat ke barang jadi lalu IF_HPP saat jual, utang cukai berjangka (IF_LIAB_OPS_LAIN), pajak rokok sebagai persen cukai. Tidak lewat IF_BELI. Arus kas keluar lewat perubahan saldo utang dan persediaan (tidak ada kas langsung di engine).
- PPN hasil tembakau: dasar harga jual eceran lewat IF_DASAR_PPN engine untuk produk yang ditandai.
- Garansi (E2): dasar unit atau pendapatan, beban ke IF_HPP, saldo IF_LIAB_OPS_LAIN, pemakaian aktual.
- Kapitalisasi pengembangan (E2): porsi pool SDM dikapitalisasi ke aset engine (IF_ASET_TETAP_LAIN, amortisasi IF_PENY_LAIN dan IF_HPP), keluar dari HPP periode.
- PRD-65: kemasan beredar (botol, krat, keg) sebagai aset dengan penyusutan dan jaminan kemasan sebagai liabilitas; bila butuh baris engine, tambahkan di blok tambalmu secara netral.
- Regresi: semua paket lama yang memakai E2 atau E3 (lihat list-induk) tetap 0 gagal dan seimbang setelah tambal.
- Tambahkan baris pemanggilan alat tambalmu ke laporan supaya mandor memasukkannya ke `bangun_semua.sh`.
