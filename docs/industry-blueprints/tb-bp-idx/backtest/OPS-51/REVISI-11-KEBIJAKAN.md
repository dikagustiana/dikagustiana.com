# Revisi 11: perubahan kebijakan OPS-51

Boleh dibaca penyusun kunci. Kebijakan yang tidak disebut di sini tidak berubah.

**Jenis paket: `tb`.** Tidak ada angka laporan yang berubah. Kunci yang perlu diperbarui: dua akun TB di bawah dan pos rinci `L3.OPS51.F_GURU`.

## Akun TB yang berubah (O.2)

- **`HPP`, kini berisi.** Isinya hanya pemakaian bahan dalam rupiah: kedua bahan (bahan katering serta buku dan seragam) = pemakaian × harga rata-rata tertimbang bulan itu (K-24, K-27).
  - Debit (positif), dan kumulatif: saldo Februari = pemakaian Januari + Februari, dan seterusnya.
  - Tidak termasuk gas katering, upah, honor, overhead, dan beban kapasitas menganggur.
  - Pemeriksaan silang: saldo pembuka `PERS_BAHAN` + jumlah pembelian bahan sejak Januari − saldo `PERS_BAHAN` akhir bulan itu.
- **`KAPITALISASI_BUNGA`, akun baru, nol di ketiga bulan.** Pengurang beban bunga untuk bunga yang dikapitalisasi ke aset; bila berisi, saldonya kredit (negatif). `BUNGA_BANK` tetap mencatat bunga penuh.
- Akun lain tidak berubah isi maupun nilainya.

**Kontrol TB yang sekarang berlaku**
1. Jumlah semua akun neraca = 0.
2. Jumlah semua akun laba rugi = − laba bersih kumulatif sejak Januari + saldo `IDLE`. Akun itu mencatat ulang bagian overhead tetap yang tidak terserap, tanpa akun lawan.

Kalimat lama yang dibuang karena kini salah: bahwa pemakaian bahan tidak muncul di akun beban mana pun, bahwa jumlah akun laba rugi TB tidak sama dengan laba laporan, dan bahwa `HPP` tidak dipakai.

## K-nn yang kalimatnya berubah

- **K-17.** Blok ini tetap kosong dan nol. Dua aturan konsesi kini dinyatakan: utang kontraktor akhir bulan dibatasi paling banyak saldo bulan lalu ditambah tagihan bulan itu, dan bunga yang dikapitalisasi punya akun TB sendiri. Tidak ada angka yang berubah.
- **K-27.** Cara hitung tetap. Ditambahkan bahwa di TB pemakaian bahan dalam rupiah didebit ke akun `HPP` dan mengurangi `PERS_BAHAN`.

## Pos rinci (O.1)

- **`L3.OPS51.F_GURU` berganti definisi dan nilainya berubah di ketiga bulan.**
  - Sekarang: upah langsung jenis kursi kelas saja (K-33) = biaya SDM kelompok LANGSUNG × porsi jam orang kursi kelas. Angkanya sama dengan baris `kursi kelas` pada pos `L2.E5.UPAH_T`.
  - Dulu: angka itu ditambah kursi terisi × honor jam lebih per kursi, tanpa indeks upah. Tambahan itu dibuang karena honor jam lebih sudah ada di biaya SDM kelompok LANGSUNG.
  - Pos memo; laba rugi tidak terkena.
- Daftar pos rinci dan definisi 39 pos lain tidak berubah.
- O.3: biaya guru per kursi (memo, tidak dinilai) mengikuti: upah langsung kursi kelas ÷ kursi tersedia.

## Masukan

Tidak ada berkas masukan yang berubah.

## Cabang yang tidak teruji di masukan ini

Batas utang kontraktor dan bunga yang dikapitalisasi, karena tidak ada perjanjian konsesi.
