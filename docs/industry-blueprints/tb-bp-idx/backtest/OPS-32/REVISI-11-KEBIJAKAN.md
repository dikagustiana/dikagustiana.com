# Revisi 11: perubahan kebijakan OPS-32

Boleh dibaca penyusun kunci. Jenis paket: penuh (angka laporan berubah). Kebijakan yang tidak disebut di sini tidak berubah.

## K-nn yang berubah
- **K-28a butir 2 (persen selisih biaya terhadap nilai realisasi), pengurang.** Dulu penurunan harga dikurangi price protection bulan itu saja. Sekarang dikurangi price protection **kumulatif** sejak Januari, jadi kompensasi yang diterima bulan lalu tetap dihitung di bulan berikutnya. Penurunan harga yang diisi dibaca sebagai penurunan kumulatif yang masih berlaku: dipakai apa adanya, tidak dijumlahkan antarbulan. Kumulatif price protection mulai dari nol di Januari.
- **K-28a butir 2, pembagi.** Dulu dibagi harga perolehan unit yang dibeli bulan itu. Sekarang dibagi biaya rata-rata per unit persediaan bulan itu (K-28), untuk semua produk dan ketiga bulan.
- **K-28a butir 4.** Cara hitung beban tetap; keterangan tandanya di masukan ini diganti: Januari dan Maret negatif (pemulihan), Februari positif.
- **K-27 (klaim saat terima).** Kini dinilai dengan harga perolehan dikurangi biaya proses per unit. Biaya proses kosong di paket ini, jadi angkanya **tidak berubah**.

Rumus kebijakan lain tetap, tetapi angkanya ikut bergerak karena memakai beban penurunan nilai: beban pokok laporan (K-37), PPh dan utang PPh (K-83, K-84), persediaan di neraca setelah penyisihan (K-94), lalu laba dan ekuitas. Yang tidak bergerak: pendapatan, nilai price protection (K-27), biaya rata-rata dan saldo persediaan sebelum penyisihan (K-28), pembiayaan persediaan, PPN, utang usaha, dan kas.

## Bagian O dan P
- **O.1.** Definisi `L2.E1.PENYISIHAN_SALDO` dan `L3.OPS32.NRV_MODEL_LAMA` diganti menurut K-28a baru. Daftar pos rinci tidak berubah (40 pos).
- **O.2.** Tidak ada akun TB baru, dihapus, atau berganti isi. Paragraf pengantar dibetulkan: biaya gudang hanya tercatat di akun menurut sifat; biaya layan tidak punya akun sendiri. Hubungan kontrol kini dinyatakan: jumlah akun neraca nol; jumlah akun laba rugi sama dengan minus laba bersih kumulatif ditambah saldo akun `IDLE`, satu-satunya akun reklasifikasi di paket ini.
- Akun yang angkanya ikut bergerak: `BEBAN_NRV`, `PENYISIHAN_PERS`, `PAJAK_KINI`, `UTANG_PPH`, `SALDO_LABA`.
- **O.3.** Memo baru: price protection kumulatif per unit stok (`L3.OPS32.PP_KUM_UNIT`), tidak ikut dinilai. Memo risiko stok model lama kini juga memakai price protection kumulatif.
- **P(b).** Pembagi yang dijaga di K-28a kini biaya rata-rata per unit, bukan harga perolehan.

## Masukan
Tidak ada berkas `masukan/` yang berubah. `POS-SALDO.csv` bertambah satu baris, `L3.OPS32.PP_KUM_UNIT`; saldo pembukanya tidak diisi, jadi nol. Di `DAFTAR-INPUT.csv` hanya catatan `L3.OPS32.PENURUNAN_HARGA_UNIT` yang bertambah.
