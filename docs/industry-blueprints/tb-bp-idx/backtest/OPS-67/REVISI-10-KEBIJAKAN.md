# REVISI 10: perubahan KEBIJAKAN OPS-67

Berkas ini boleh dibaca penyusun kunci. Tidak memuat rumus registry atau angka hasil mesin. Cara hitung lengkap ada di `KEBIJAKAN.md`; nomor yang tidak disebut di sini tidak berubah.

## K-nn yang berubah
- **K-20 (tagihan kredit).** Ditambah satu hitungan: PPN di dalam tagihan kredit = dasar PPN keluaran kanal itu (K-80) × porsi kredit × porsi kena PPN × tarif PPN. Nilai ditagih, tagihan kredit, dan penerimaan tunai tidak berubah.
- **K-90 (piutang usaha).** Piutang kanal sekarang = (tagihan kredit + PPN di dalam tagihan kredit) × hari piutang ÷ hari kalender. Dulu PPN dikenakan pada seluruh tagihan kredit; sekarang di kanal AGEN hanya atas bagian kredit dari komisi neto dan biaya layanan. Di masukan ini hanya kanal `korporat berkredit` yang kena.
- **K-90 (saldo pembuka).** Ditulis eksplisit: saldo pembuka piutang dan cadangan kanal kredit masih menurut cara lama dan dipakai apa adanya. Karena itu perubahan piutang, kas, dan beban kerugian piutang Januari memuat penyesuaian sekali.

Persen cadangan, hari piutang, dan PPN keluaran (K-80) tidak berubah.

## Pos yang ikut berubah
Turunan piutang: cadangan kerugian dan bebannya, beban penjualan, laba, PPh badan dan utangnya, saldo laba, aset dan liabilitas modal kerja, kas, arus kas operasi, serta akun TB PIUTANG, CKPN, CKPN_BEBAN, KAS, PAJAK_KINI, UTANG_PPH, dan SALDO_LABA.

## Bagian O dan P
Tidak berubah. Tidak ada akun TB yang ditambah, dihapus, atau berganti isi. POS-RINCI.csv tetap 39 pos yang sama; `L2.E12.TAGIH_KREDIT` tetap tanpa PPN.

## Masukan
Tidak ada berkas masukan yang berubah.
