# KARTU R14: E6 (OPS-37, 38, 41, 44)
Baca ATURAN-KULI.md, ATURAN-PERBAIKAN.md, dan ATURAN-PUTARAN4.md. Skripmu: bangun_K6.py.

1. **Wajib:** sesuaikan dengan antarmuka baru.
   - `IF_PELEPASAN_LAIN` = hasil kas pelepasan, yaitu unit dilepas × HASIL_LEPAS_UNIT. Ini bukan nilai buku.
   - `IF_LABA_LEPAS_LAIN` = LABA_LEPAS. LABA_LEPAS tetap ikut IF_PL_LAIN.
2. **Sebaiknya:** `LEPAS_KELOLA = MIN(UNIT_LEPAS, unit kelolaan)` juga memakan unit lama milik register L1.11. Pisahkan unit dilepas yang dikelola engine (input sendiri) dari unit lama.
3. **Wajib sebelum back test:** saldo awal docking dan unit kelolaan tidak pernah disusutkan, karena garis lurus hanya dihitung atas arus bulan model. Tambahkan amortisasi atas saldo pembuka dengan sisa umur (input), supaya saldo awal dari TB aktual ikut teramortisasi.
4. **Wajib untuk OPS-44:** `E6.HARGA` terbuka tanpa PORSI_INTERNAL. Di OPS-44 armada E6 hanya melayani kontrak E7, jadi catat bahwa harga dan pendapatan E6 harus kosong. Sambungkan dengan kartu R15 untuk biaya armada ke EAC.

Selesai bila OPS-37, 38, 41, dan 44 lulus dengan 0 gagal. Hasil: hasil-R14.zip dan laporan.
