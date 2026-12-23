# Revisi 11 kebijakan OPS-40

Status: USULAN. Jenis paket: `tb`. Tidak ada pos laporan, pos rinci, atau saldo akun neraca yang berubah. Yang berubah hanya isi akun laba rugi di TB. Masukan tidak berubah.

## Akun TB yang berubah (bagian O.2)

**`HPP`, "Beban pokok penjualan – per produk": kini berisi nilai bahan yang dipakai.**
- Komponen per bulan: biaya bahan semua tipe posisi (refrigeran, dari palet-hari terjual) + biaya bahan semua lini layanan (bahan pembungkus, dari palet handling masuk). Tiap komponen = pemakaian satuan (K-24) × harga rata-rata tertimbang bulan itu (K-27).
- Tanda debit (positif). Saldonya kumulatif sejak Januari.
- Tidak termasuk: upah langsung, energi langsung, overhead, dan beban kapasitas menganggur. Semuanya tetap di akun menurut sifat. Jadi saldo akun ini bukan beban pokok penjualan di laporan (K-37).
- Kontrol: saldo pembuka persediaan bahan + nilai pembelian bahan sejak Januari − saldo `PERS_BAHAN` akhir bulan.
- Kebijakan lama tidak menyebut isi akun TB sama sekali. Bagian O kini dibagi dua: O.1 (pos memo, isinya tidak berubah) dan O.2 (isi akun TB, baru). Pengisian akun `HPP` dengan seluruh beban pokok per tipe dan layanan **tidak sesuai** dengan O.2.

**`KAPITALISASI_BUNGA`, "Pengurang beban bunga – bunga dikapitalisasi ke aset": akun baru, nol di ketiga bulan.** Isinya bunga pinjaman yang dikapitalisasi ke hak konsesi, bersaldo kredit (negatif) bila ada. Paket ini tidak punya konsesi.

**`BUNGA_BANK`:** isi dan nilai tetap. Ditegaskan bahwa saldonya bruto, sebelum bunga dikapitalisasi.

## Hubungan kontrol TB yang berlaku sekarang
- Jumlah semua akun neraca = nol.
- Jumlah semua akun laba rugi = − laba bersih kumulatif + saldo `IDLE`. `IDLE` satu-satunya akun reklasifikasi yang bernilai di paket ini; isinya sudah ada di akun SDM, penyusutan, dan pool, dan belum punya akun lawan.

## K-nn yang kalimatnya berubah
- **K-17:** ditambah dua aturan blok konsesi yang tidak hidup di paket ini. Saldo utang kontraktor dibatasi paling banyak saldo bulan lalu + tagihan bulan itu; bunga yang dikapitalisasi dicatat di akun `KAPITALISASI_BUNGA`. Keduanya nol dan tidak teruji di masukan ini.

K-24, K-27, K-34, dan K-37 tidak berubah.

## Untuk kunci
Baris `AKUN:HPP` ketiga bulan dihitung ulang menurut O.2. Baris akun lain yang sudah ada di kunci tidak berubah definisinya. Akun yang dulu tidak ditulis karena isinya tidak disebut (SDM, penyusutan, energi, pool operasi, `LAIN_LAIN`) kini terdefinisi di O.2 dan boleh ditambahkan; dengan itu hubungan kontrol bisa diperiksa. `AKUN:KAPITALISASI_BUNGA` bernilai nol.

## Berkas
`POS-RINCI.csv` dan `masukan/` tidak berubah.
