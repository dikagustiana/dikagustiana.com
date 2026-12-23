# REVISI 11, KEBIJAKAN PRD-47

Berkas ini boleh dibaca penyusun kunci. Status: USULAN. Jenis paket: `tb`. Tidak ada angka laporan dan pos rinci yang berubah; hanya isi akun TB. Revisi 10 tetap berlaku.

## Akun TB yang berubah (bagian O.2)
- **`BIAYA_DISERAP` (baru, plant).** Pengurang beban bersaldo kredit, ditulis negatif. Arus bulan = minus jumlah keempat produk dari: upah langsung (K-33, ketiga butirnya: upah harian dan borongan, biaya shift, dan sisa) + energi proses (K-28) + overhead per produk (K-32, termasuk bagian mengikuti kegiatan). Tidak memuat biaya bahan, beban kapasitas menganggur plant (K-31), biaya kirim, dan semua biaya kontrak. Nilainya menurut produksi bulan itu, bukan penjualan, dan sebelum perubahan barang dalam proses. Saldo = jumlah arus sejak Januari.
- **`KAPITALISASI_BIAYA` (keterangan berubah).** Kini dipakai kedua engine, bukan hanya kontrak: biaya SDM tidak langsung dan staf pabrik, bagian plant dan bagian kontrak, yang dikapitalisasi sebagai pengembangan. Tetap nol, karena porsi kapitalisasi kedua engine kosong.
- Akun lain tidak berubah, termasuk `HPP`, `AFKIR`, dan `IDLE`.

## Hubungan kontrol TB
Tiap akhir bulan: jumlah akun neraca = 0; jumlah semua akun laba rugi = minus laba bersih kumulatif + saldo akun `IDLE`. `IDLE` (plant + kontrak) satu-satunya akun reklasifikasi tanpa lawan. Kalimat lama bahwa jumlah akun laba rugi tidak sama dengan laba laporan sudah diganti.

## K-nn yang kalimatnya berubah
- **K-34:** upah langsung, energi proses, dan overhead per produk diberi nama biaya konversi plant. Jumlah biaya produksi tetap.
- **K-131 dan K-133:** bila tidak ada jam orang di semua kontrak, bagian kontrak (0,3) dari biaya SDM LANGSUNG kini masuk beban kapasitas menganggur kontrak; dulu jumlah itu tidak dibebankan ke mana pun. Jam orang tidak pernah nol di masukan ini, jadi angkanya sama.
- **K-17:** ditambah keterangan akun kapitalisasi plant yang nol.

Tidak teruji di masukan ini: jam orang kontrak nol dan kapitalisasi pengembangan.

## Bagian O.1, P, pos rinci, dan masukan
- **O.1:** definisi `L2.E7.IDLE` ditambah tenaga langsung tanpa jam orang (nol di sini).
- **P(b):** butir pembagi jam orang kontrak menyebut ke mana jumlahnya pindah.
- `POS-RINCI.csv` tidak berubah. Tidak ada berkas masukan yang berubah.
