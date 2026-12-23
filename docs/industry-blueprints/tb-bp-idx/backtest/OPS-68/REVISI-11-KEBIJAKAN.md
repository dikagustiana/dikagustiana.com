# Revisi 11: perubahan KEBIJAKAN OPS-68

Untuk penyusun kunci. Jenis paket: penuh (angka laporan berubah). Berkas ini hanya menunjuk apa yang berubah; cara hitung lengkap ada di `KEBIJAKAN.md`. Nomor yang tidak disebut di sini tidak berubah. Perubahan revisi 10 tetap berlaku.

## K-nn yang berubah

| K-nn | Apa yang berubah |
|---|---|
| K-26 | Uang muka pengiklan kini hanya atas bagian NTB prinsipal yang **tidak dijual kredit**. NTB prinsipal bulan berikut dikalikan dahulu dengan (1 − porsi kredit), baru dikalikan hari membayar sebelum tayang ÷ hari kalender bulan itu. Dahulu seluruh NTB prinsipal dipakai. Porsi kredit kini ikut di baris Input. |
| K-26, saldo pembuka | Saldo pembuka 1.900 juta masih menurut cara lama dan dipakai apa adanya. Kas Januari karena itu memuat penyesuaian sekali. Jangan mengoreksi saldo pembuka. |
| K-02 | Ditambah satu catatan saldo pembuka untuk uang muka pengiklan, dengan arti yang sama seperti di K-26. |
| K-71 | Hanya keterangan pemakaian rekening koran di masukan ini: kini ada penarikan di Maret. Cara hitung tetap. |
| K-96 | Hanya keterangan: uang muka pengiklan di liabilitas operasi lain adalah yang menurut K-26 baru. Penjumlahannya tetap. |

K-140 diperiksa dan tidak berubah: uang muka yang disebut di sana milik lapis umum dan tetap nol.

## Pos yang ikut berubah
Liabilitas modal kerja, kas, arus kas operasi, arus kas bersih, jumlah aset, dan jumlah liabilitas. Di Maret juga pinjaman rekening koran dan arus kas pendanaan. Laba rugi, pajak, PPN, piutang, dan ekuitas tidak berubah.

## Bagian O dan P
- **Pos rincian:** daftar tetap 40 pos yang sama. Definisi `L2.E12.UM_PELANGGAN` berubah mengikuti K-26.
- **Akun TB berganti isi:** `K16_UM_PELANGGAN` = minus saldo uang muka pengiklan K-26, yaitu hanya bagian yang tidak dijual kredit; akun liabilitas, saldo akhir bulan, kredit ditulis negatif. `KAS` dan `UTANG_BANK` ikut berubah nilainya, tetapi isinya tetap.
- **Akun TB baru atau dihapus:** tidak ada.
- **Kontrol TB** tetap: jumlah akun neraca nol; jumlah akun laba rugi tanpa `IDLE` dan `K8_BENCH` = minus laba bersih kumulatif.
- **Bagian P** tidak berubah.

## Masukan
Tidak ada berkas masukan yang berubah.
