# Revisi 11: perubahan kebijakan PRD-13

Boleh dibaca penyusun kunci. Jenis paket: penuh (angka laporan berubah). Kebijakan yang tidak disebut di sini tidak berubah. Perubahan revisi 10 ada di `REVISI-10-KEBIJAKAN.md` dan tetap berlaku.

## K-nn yang berubah
- **K-27 (klaim saat terima).** Dulu kg yang diklaim dinilai dengan harga perolehan termasuk biaya proses per kg. Sekarang dinilai **tanpa** biaya proses per kg: harga beli per kg ditambah biaya masuk per kg (kemasan dan ongkos pindah), dasar yang sama dengan nilai pembelian. Biaya proses dikapitalisasi (K-26) tidak berubah: tetap atas seluruh kg dibeli, termasuk kg yang diklaim.

Rumus kebijakan lain tetap, tetapi angkanya ikut bergerak karena memakai klaim saat terima: klaim terhitung (K-28c), biaya rata-rata, beban pokok barang, barang rusak dari retur, susut, penghapusan, dan saldo persediaan (K-28), penyisihan (K-28a), beban pokok laporan (K-37), PPh dan utang PPh (K-83, K-84), lalu laba, kas, dan ekuitas. Yang tidak bergerak: pendapatan, kg dibeli, harga perolehan, nilai pembelian, biaya proses dikapitalisasi, biaya gudang, upah, PPN, dan utang usaha.

## Bagian O dan P
- **O.1.** Definisi `L2.E1.KLAIM_TERIMA_RP` diganti menurut K-27 baru. Daftar pos rinci tidak berubah (40 pos).
- **O.2.** Tidak ada akun TB baru, dihapus, atau berganti isi. Paragraf pengantar dibetulkan: biaya gudang hanya tercatat di akun menurut sifat; biaya layan tidak punya akun sendiri. Hubungan kontrol kini dinyatakan: jumlah akun neraca nol; jumlah akun laba rugi sama dengan minus laba bersih kumulatif ditambah saldo akun `IDLE`, satu-satunya akun reklasifikasi di paket ini.
- Akun yang angkanya ikut bergerak: `HPP`, `RUSAK_RETUR`, `SUSUT_SELISIH`, `AFKIR`, `BEBAN_NRV`, `PAJAK_KINI`, `PERS_DAGANG`, `PENYISIHAN_PERS`, `KAS`, `UTANG_PPH`, `SALDO_LABA`.
- **P.** Tidak berubah.

## Masukan
Tidak ada berkas masukan yang berubah.
