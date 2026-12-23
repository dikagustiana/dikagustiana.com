# Catatan penulis kebijakan PRD-03

Status: USULAN. Data rekaan. Tertutup bagi penyusun kunci. Catatan sebelum revisi 11 ada di `TEMUAN-KEBIJAKAN.md`.

## Revisi 11
**Yang berubah.** `KEBIJAKAN.md` ditambah bagian P (K-110, K-111, K-112) di akhir. Teks lama tetap sama byte demi byte. Salinannya: `KEBIJAKAN-sebelum-revisi11.md`, sama dengan berkas di arsip keadaan kerja 10. Paket ini tidak punya skrip perakit.

**Kalimat lama yang diperiksa.** Tidak ada kalimat lama tentang isi akun TB laba rugi. K-34 tetap benar: biaya produksi kini dikelompokkan sebagai bahan + biaya konversi, dan nilainya sama. K-16 dan K-29 (tanpa kapitalisasi pengembangan) tetap benar.

**Pemeriksaan.** `periksa_rev11.py`, dijalankan dengan `python3 -I`: semua cocok.
- 4.098 sel lama `hasil.csv` dan 354 sel lama `tb_akhir.csv` sama. Selisih terbesar 1E-19 rupiah, dari urutan penjumlahan.
- Sel tambahan: 12 di `hasil.csv` dan 6 di `tb_akhir.csv`, semuanya dari baris dan akun baru.
- `BIAYA_DISERAP` cocok di tiga bulan lewat dua jalan: tiga komponen K-111, dan biaya pabrik menurut sifat dikurangi beban menganggur. Kumulatif kredit: 163.007.531 / 340.678.982 / 521.616.108.
- `KAPITALISASI_BIAYA` nol di tiga bulan.
- Akun neraca berjumlah nol. Jumlah akun laba rugi = minus laba kumulatif + `IDLE`. Sisanya 3.815.158 di ketiga akhir bulan, karena kapasitas menganggur hanya timbul di Januari.
- Mutasi WIP dan barang jadi (butir terakhir K-112) cocok.

**Kunci.** `kunci.csv` memuat 26 akun neraca × 3 bulan dan tidak memuat akun laba rugi. Tidak perlu baris baru.

**Mutasi.** `uji_mutasi.csv` tidak diubah dan mutasi baru tidak dibuat, sesuai arahan paket ini. Karena kunci tidak memuat akun laba rugi, kerusakan yang hanya mengenai akun `BIAYA_DISERAP` tidak akan tertangkap kunci. Penjaganya di paket ini hanya `periksa_rev11.py`.

**Cabang tak teruji.** Porsi kapitalisasi pengembangan (kosong), pool tanpa basis alokasi, biaya shift tambahan, bagian pool yang mengikuti kegiatan, varians di bulan aktual.

**Keraguan baru.** Tidak ada, selain `IDLE` yang tetap tanpa akun lawan dan menunggu keputusan pemilik.
