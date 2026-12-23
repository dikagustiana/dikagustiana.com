# KARTU R18: lapis 3 PRD-08, PRD-09, PRD-10 (K10), PRD-17 dan PRD-23 (K2)
Baca ATURAN-KULI.md, ATURAN-PERBAIKAN.md, dan ATURAN-PUTARAN4.md. Skripmu: bangun_K10.py dan bangun_K2.py. Engine jangan diubah.

1. **Wajib (PRD-08, 09, 10):** nilai transfer E4 ke E3 belum dijaga. Sisi jual memakai HARGA × skenario harga; sisi beli memakai HARGA_BAHAN × skenario bahan / (1 − refaksi). Tambahkan CEK nilai Rp: `IF_PDPT_INTERNAL` E4 lawan pembelian bahan internal di E3. Tulis di catatan bahwa harga transfer = biaya dan skenario harus sama.
2. **Sebaiknya (PRD-17):** `PENY_CETAKAN_UNIT` merujuk NILAI_CETAKAN (AKTUAL) tanpa penjaga STATUS. Pakai ASUMSI nilai cetakan model; aktual hanya untuk pembanding.
3. **Sebaiknya (PRD-17 sampai PRD-26, `OVH_GL` berakun MAP):** ganti menjadi RUMUS pembanding, yaitu jumlah `L1.16.AKTUAL_GL[n]` menurut atribut kelompok overhead pabrik di `L1.16.MAP_GL`, memakai selektor atribut. Hapus akun MAP dari baris itu. Kalau selektor atribut tidak memungkinkan, tulis BELUM.

Selesai bila PRD-08, 09, 10 dan PRD-17, 18, 21–26 lulus dengan 0 gagal. Hasil: hasil-R18.zip dan laporan.
