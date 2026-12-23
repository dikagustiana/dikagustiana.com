# Revisi 11: perubahan kebijakan PRD-72

Jenis paket: `tb`. Tidak ada angka laporan dan pos rinci yang berubah; yang berubah hanya akun TB. Berkas ini boleh dibaca penyusun kunci. Status: USULAN. Yang tidak disebut di sini tidak berubah.

## Akun TB
Saldo akun laba rugi = jumlah arus sejak Januari sampai akhir bulan itu; debit positif, kredit negatif. Definisi yang sama ada di KEBIJAKAN bagian O.1 (bagian baru).

Akun yang baru bernilai:
- **`HPP`**: nilai bahan pemeliharaan gedung yang dipakai E5 = pemakaian satuan × harga rata-rata bulan itu (K-24, K-27), dijumlah kedua zona. Debit. Bukan pembelian dan bukan beban pokok laporan. E11 tidak mengisi akun ini.
- **`KAPITALISASI_BIAYA`**: minus overhead proyek E11 yang dikapitalisasi, jumlah ketiga proyek dan kedelapan pool (K-139 butir 4; sama dengan jumlah pos rinci `L2.E11.OVH_KAPITAL`). Kredit, ditulis negatif. Tidak memuat tanah, tagihan kontraktor, bunga, dan komisi.
- **`KAPITALISASI_BUNGA`**: minus bunga dikapitalisasi total E11 (K-132; pos rinci `L2.E11.BUNGA_KAP_TOTAL`). Kredit, ditulis negatif.

Akun yang isinya tetap tetapi kini didefinisikan, supaya tidak dikurangi dua kali:
- `BUNGA_BANK`: bunga semua pinjaman secara penuh, tidak dikurangi bunga dikapitalisasi.
- `K15_OVH_PERIZINAN`, `K15_OVH_KEAMANAN`, `K15_OVH_ASURANSI`, `K15_OVH_PEML_LOKASI`: pool 5 sampai 8 E11 secara penuh (K-138).
- `K15_HPP_OVH_IDLE`: overhead proyek E11 yang tidak terserap (K-139 butir 5).
- `IDLE`: beban kapasitas menganggur E5 saja (K-31).

**Hubungan kontrol.** Jumlah akun neraca nol. Jumlah akun laba rugi = minus laba bersih kumulatif + saldo `IDLE` + saldo `K15_HPP_OVH_IDLE`. Kedua akun itu mencatat ulang biaya yang sudah ada menurut sifat dan belum punya akun lawan; ini menunggu keputusan pemilik dan bukan salah hitung.

## K-nn yang kalimatnya berubah (hasil sama)
- **K-139**: butir 4 dan 5 bertukar urutan. Overhead tidak terserap kini dinyatakan sebagai jumlah nilai delapan pool dikurangi overhead yang dikapitalisasi; cara hitung lama menjadi pembanding dan memberi angka yang sama. Ditambah rujukan ke akun `KAPITALISASI_BIAYA`.
- **K-132** dan **K-70**: ditambah rujukan ke akun `KAPITALISASI_BUNGA`; `BUNGA_BANK` tetap penuh.

## Pos rinci dan masukan
`POS-RINCI.csv` dan semua berkas masukan tidak berubah.
