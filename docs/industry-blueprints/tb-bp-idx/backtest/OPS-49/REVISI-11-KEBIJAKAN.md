# Revisi 11: perubahan kebijakan OPS-49

Boleh dibaca penyusun kunci. Kebijakan yang tidak disebut di sini tidak berubah.

**Jenis paket: `tb`.** Tidak ada angka laporan yang berubah. Kunci yang perlu diperbarui: dua akun TB di bawah saja.

## Akun TB yang berubah (O.2)

- **`HPP`, kini berisi.** Isinya hanya pemakaian bahan dalam rupiah: kedua bahan bangsal (BMHP bangsal dan makanan pasien), untuk keempat kamar dan tindakan keperawatan harian = pemakaian × harga rata-rata tertimbang bulan itu (K-24, K-27).
  - Debit (positif), dan kumulatif: saldo Februari = pemakaian Januari + Februari, dan seterusnya.
  - Tidak termasuk upah, jasa visite, energi, overhead, beban kapasitas menganggur, dan bahan layanan engine E8 (itu tetap di `K8_HPP`).
  - Pemeriksaan silang: saldo pembuka `PERS_BAHAN` + jumlah pembelian bahan sejak Januari − saldo `PERS_BAHAN` akhir bulan itu.
- **`KAPITALISASI_BUNGA`, akun baru, nol di ketiga bulan.** Pengurang beban bunga untuk bunga yang dikapitalisasi ke aset; bila berisi, saldonya kredit (negatif). `BUNGA_BANK` tetap mencatat bunga penuh.
- Akun lain tidak berubah isi maupun nilainya.

**Kontrol TB yang sekarang berlaku**
1. Jumlah semua akun neraca = 0.
2. Jumlah semua akun laba rugi = − laba bersih kumulatif sejak Januari + saldo `IDLE` + saldo `K8_BENCH`. Kedua akun itu mencatat ulang biaya yang sudah ada di akun sifatnya, tanpa akun lawan.

Kalimat lama yang dibuang karena kini salah: bahwa pemakaian bahan bangsal tidak punya akun beban dan harus ditambahkan sendiri di kontrol TB, dan bahwa `HPP` tidak muncul di TB. Catatan revisi 10 yang menyebut "bahan bangsal tetap tanpa akun beban" dengan ini tidak berlaku lagi.

## K-nn yang kalimatnya berubah

- **K-17.** Blok ini tetap kosong dan nol. Dua aturan konsesi kini dinyatakan: utang kontraktor akhir bulan dibatasi paling banyak saldo bulan lalu ditambah tagihan bulan itu, dan bunga yang dikapitalisasi punya akun TB sendiri. Tidak ada angka yang berubah.
- **K-27.** Cara hitung tetap. Ditambahkan bahwa di TB pemakaian bahan dalam rupiah didebit ke akun `HPP` dan mengurangi `PERS_BAHAN`.

## Pos rinci (O.1)

- Tidak ada pos rinci yang berubah, baik daftar, definisi, maupun nilainya.

## Masukan

Tidak ada berkas masukan yang berubah.

## Cabang yang tidak teruji di masukan ini

Batas utang kontraktor dan bunga yang dikapitalisasi, karena tidak ada perjanjian konsesi.
