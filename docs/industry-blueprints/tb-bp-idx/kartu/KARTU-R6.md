# KARTU R6: perbaikan engine E6 dan lapis 3 milik K6

Baca `ATURAN-KULI.md` dan `ATURAN-PERBAIKAN.md` di `/home/claude/kerja/kartu/`. Kamu meneruskan pekerjaan K6, dengan skrip `/home/claude/alat/kuli/bangun_K6.py`.

Sub-industri: OPS-37, OPS-38, OPS-41.

Temuan penasihat yang harus diselesaikan:
- **Wajib:** BEBAN_BBM dan BEBAN_BAHAN_AWAT hanya menangkap jenis BBM dan PERAWATAN, sementara persediaan dikredit untuk semua input. Tambahkan CEK JUMLAH_m(PAKAI_RP) lawan total beban, dan pastikan semua jenis dibebankan.
- **Wajib:** capex dan pelepasan per unit armada. UNIT_BELI × harga unit menjadi IF_CAPEX_LAIN dan IF_ASET_TETAP_LAIN (atau terhubung ke register L1.11) dengan penyusutan.
- **Wajib:** docking lewat IF_ASET_TETAP_LAIN, IF_CAPEX_LAIN, dan IF_PENY_LAIN, bukan aset operasi lain.
- **Wajib:** CEK_HARI_UNIT dan OPS-38 CEK_HARI_KAPAL (identitas) diganti pembanding nyata.
- **Wajib:** L3.OPS38.AWAK_HARI dirujuk ke langkah gaji awak yang benar.
- **Sebaiknya:** DARURAT dan BEBAN_TANGANI ikut IF_OVH_TUNAI.

Kegagalan validator saat ini di paketmu:
- (tidak ada)

Selesai berarti setiap sub-industri di atas lulus dengan 0 gagal, dan setiap temuan wajib diselesaikan atau ditulis BELUM dengan alasan dan letaknya. Hasil akhir: `/home/claude/kerja/hasil-R6.zip` dan laporan.
