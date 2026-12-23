# REVISI 10: perubahan KEBIJAKAN OPS-70

Berkas ini boleh dibaca penyusun kunci. Tidak memuat rumus registry atau angka hasil mesin.

## K-nn yang berubah
- **K-20 (tagihan kredit E12).** Ditambah satu hitungan: PPN di dalam tagihan kredit = dasar PPN keluaran kanal itu (K-80) × porsi kredit × porsi kena PPN × tarif PPN. Nilai ditagih, tagihan kredit, dan penerimaan tunai tidak berubah.
- **K-90 (piutang usaha).** Piutang kanal E12 sekarang = (tagihan kredit sesudah eliminasi internal + PPN di dalam tagihan kredit) × hari piutang ÷ hari kalender. Dulu PPN dikenakan pada seluruh nilai transaksi; sekarang di kanal AGEN hanya atas bagian kredit dari komisi neto dan biaya layanan. Kanal ritel tidak berubah, dan kanal iklan memberi hasil yang sama seperti dulu.
- **K-90 (saldo pembuka).** Ditulis eksplisit: saldo pembuka piutang dan cadangan kanal kredit E12 masih menurut cara lama dan dipakai apa adanya. Karena itu perubahan piutang, kas, dan beban kerugian piutang Januari memuat penyesuaian sekali.

Persen cadangan, hari piutang, PPN keluaran (K-80), dan eliminasi internal (K-242) tidak berubah.

## Pos yang ikut berubah
Turunan piutang: cadangan kerugian dan bebannya, beban penjualan, laba, PPh badan dan utangnya, saldo laba, aset dan liabilitas modal kerja, kas, arus kas operasi, serta akun TB PIUTANG, CKPN, CKPN_BEBAN, KAS, PAJAK_KINI, UTANG_PPH, dan SALDO_LABA.

## Bagian O dan P
Tidak berubah. Tidak ada akun TB yang ditambah, dihapus, atau berganti isi. POS-RINCI.csv tetap 40 pos yang sama; `L2.E12.TAGIH_KREDIT` tetap tanpa PPN.

## Masukan
Tidak ada berkas masukan yang berubah.
