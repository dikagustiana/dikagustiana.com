# Revisi 11: perubahan KEBIJAKAN OPS-70

Untuk penyusun kunci. Jenis paket: penuh (angka laporan berubah). Berkas ini hanya menunjuk apa yang berubah; cara hitung lengkap ada di `KEBIJAKAN.md`. Nomor yang tidak disebut di sini tidak berubah. Perubahan revisi 10 tetap berlaku.

## K-nn yang berubah

| K-nn | Apa yang berubah |
|---|---|
| K-26 | Saldo iklan prabayar kini hanya atas bagian NTB prinsipal yang **tidak dijual kredit**. NTB prinsipal bulan berikut dikalikan dahulu dengan (1 − porsi kredit), baru dikalikan hari cakupan saldo ÷ hari kalender bulan itu. Dahulu seluruh NTB prinsipal dipakai. Porsi penjualan internal tetap tidak dikurangkan. Porsi kredit kini ikut di baris Input. |
| K-26, saldo pembuka | Saldo pembuka 480 juta masih menurut cara lama dan dipakai apa adanya. Kas Januari karena itu memuat penyesuaian sekali. Jangan mengoreksi saldo pembuka. |
| K-96 | Hanya keterangan: saldo iklan prabayar di liabilitas operasi lain adalah yang menurut K-26 baru. Penjumlahannya tetap. |
| K-217 | Klaim saat terima dinilai pada harga perolehan **tanpa** biaya proses sendiri. Biaya proses kosong di masukan ini, jadi **tidak ada angka yang berubah** karenanya, dan cabang ini tidak teruji. |

## Pos yang ikut berubah
Liabilitas modal kerja, kas, arus kas operasi, arus kas bersih, jumlah aset, dan jumlah liabilitas. Laba rugi, pajak, PPN, piutang, pinjaman, dan ekuitas tidak berubah.

## Bagian O dan P
- **Pos rincian:** daftar tetap 40 pos yang sama. Definisi `L2.E12.UM_PELANGGAN` berubah mengikuti K-26.
- **Akun TB berganti isi:** `K16_UM_PELANGGAN` = minus saldo iklan prabayar K-26, yaitu hanya bagian yang tidak dijual kredit; akun liabilitas, saldo akhir bulan, kredit ditulis negatif. `KAS` ikut berubah nilainya, tetapi isinya tetap.
- **Akun TB baru atau dihapus:** tidak ada.
- **Kontrol TB** kini ditulis di O.2: jumlah akun neraca nol; jumlah akun laba rugi tanpa `IDLE` = minus laba bersih kumulatif. Ini penjelasan, bukan perubahan isi akun.
- **Bagian P** tidak berubah.

## Masukan
Tidak ada berkas masukan yang berubah.
