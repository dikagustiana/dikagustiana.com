# KARTU R13: E3 dan lapis 3 milik K3 dan K9 (PRD-15, PRD-16, PRD-20, PRD-45)
Baca ATURAN-KULI.md, ATURAN-PERBAIKAN.md, dan ATURAN-PUTARAN4.md. Skripmu: bangun_K3.py (engine E3 dan L3 K3), lalu bangun_K9.py (L3 PRD-15 dan PRD-20).

Temuan penasihat P4:
1. **Wajib:** `L2.E3.TERMIN_BULAN` masih ASUMSI bebas, padahal harus sama dengan penjualan kontrak. Ubah menjadi RUMUS dari `PDPT_NETO` kanal proyek, atau dari dasar tagihan kanal proyek, supaya pendapatan PRD-16 tidak ganda atau kurang.
   - Sebaiknya: dasar komisi kanal proyek adalah tagihan, bukan pendapatan progres. Tulis keputusannya di catatan.
2. **Wajib (sebelum back test):** liabilitas kontrak PRD-16. Bila saldo aset kontrak negatif, saldonya pindah ke liabilitas kontrak lewat `IF_LIAB_OPS_LAIN`, dengan akun K3_ sendiri. Pakai MAKS dan MIN terhadap NOL.
3. **Sebaiknya:** utang royalti PRD-45. Buat saldo utang = beban royalti × hari bayar / HARI_KAL, masuk `IF_LIAB_OPS_LAIN`, dengan akun utang royalti.
4. **Wajib:** di PRD-15 dan PRD-20, `CEK_ALOKASI_E2` dan `CEK_ALOKASI_E3` (T4) hanya salinan CEK_ALOKASI engine, jadi validator menolaknya sebagai identitas. Ganti dengan pembanding nyata, yaitu model lawan AKTUAL (mis. overhead dibebankan menurut kartu biaya atau GL), atau gunakan CEK engine dan hapus duplikat lapis 3 dengan tie dipindah. Validator tidak boleh dilonggarkan.
5. **Wajib:** di PRD-20, harga transfer antar-engine bebas, sehingga laba antar-engine di persediaan tidak dieliminasi. Tetapkan harga transfer = biaya (HPP unit E3), atau tulis BELUM di catatan paket. Pastikan juga ada CEK nilai: penjualan internal E3 lawan pembelian internal E2.

Selesai bila PRD-01, 02, 05, 11, 12, 14, 16, 19, 45 dan PRD-04, 08, 09, 10, 15, 20 semuanya lulus dengan 0 gagal. Hasil: hasil-R13.zip dan laporan.
