# REVISI 10: perubahan KEBIJAKAN OPS-73

Berkas ini boleh dibaca penyusun kunci. Tidak memuat rumus registry atau angka hasil mesin. Cara hitung lengkap ada di `KEBIJAKAN.md`; nomor yang tidak disebut di sini tidak berubah.

## K-nn yang berubah
- **K-20 (tagihan kredit E12).** Ditambah satu hitungan: PPN di dalam tagihan kredit = dasar PPN keluaran kanal itu (K-80, sudah sesudah eliminasi internal) × porsi kredit × porsi kena PPN × tarif PPN. Nilai ditagih, tagihan kredit, dan penerimaan tunai tidak berubah.
- **K-90 (piutang usaha).** Piutang kanal `komisi transaksi platform` sekarang = (tagihan kredit sesudah eliminasi internal + PPN di dalam tagihan kredit) × hari piutang ÷ hari kalender. Dulu PPN dikenakan pada seluruh tagihan kredit; sekarang hanya atas bagian kredit dari komisi neto dan biaya layanan. Piutang kedua kanal E10 tidak berubah.
- **K-90 (saldo pembuka).** Ditulis eksplisit: saldo pembuka piutang dan cadangan kanal kredit E12 masih menurut cara lama dan dipakai apa adanya. Karena itu perubahan piutang, kas, dan beban kerugian piutang Januari memuat penyesuaian sekali.
- **K-229b (kapitalisasi pengembangan E10).** Ditambah satu kalimat penyajian: jumlah yang dikapitalisasi dicatat di TB sebagai pengurang beban di akun `KAPITALISASI_BIAYA`. Jumlah kapitalisasi, beban riset, dan pool 1 dihitung seperti dulu.
- **K-240 dan K-242.** Hanya penjelasan: PPN di dalam piutang mengikuti engine pemilik kanal, dan PPN piutang E12 sudah sesudah eliminasi internal, jadi tidak dikalikan faktor eliminasi lagi.

Persen cadangan, hari piutang, PPN keluaran (K-80), dan arus kas investasi tidak berubah.

## Pos yang ikut berubah
- Turunan piutang: cadangan kerugian dan bebannya, beban penjualan, laba, PPh badan dan utangnya, saldo laba, aset dan liabilitas modal kerja, kas, arus kas operasi, serta akun TB PIUTANG, CKPN, CKPN_BEBAN, KAS, PAJAK_KINI, UTANG_PPH, dan SALDO_LABA.
- Akun lawan kapitalisasi hanya mengubah TB, bukan pos laporan.

## Bagian O dan P
- **Akun TB baru:** `KAPITALISASI_BIAYA` (beban, saldo kredit, kumulatif sejak Januari, tanpa saldo pembuka). `AKUN-TB.csv` sudah memuatnya.
- **Bagian O:** ditambah tabel akun TB untuk biaya SDM dan tenaga teknologi E10 (akun gaji, K14_BEBAN_RD, KAPITALISASI_BIAYA, IDLE) dan satu kontrol jumlah akun laba rugi. Isi akun gaji, K14_BEBAN_RD, dan IDLE sendiri tidak berubah; dulu isinya hanya belum ditulis.
- POS-RINCI.csv tetap 40 pos yang sama; `L2.E12.TAGIH_KREDIT` tetap tanpa PPN dan sebelum eliminasi. Bagian P tidak berubah.

## Masukan
Tidak ada berkas masukan yang berubah.
