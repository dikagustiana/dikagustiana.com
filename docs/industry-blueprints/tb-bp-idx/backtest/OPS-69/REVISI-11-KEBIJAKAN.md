# REVISI 11: perubahan KEBIJAKAN OPS-69

Jenis paket: `kalimat`. Berkas ini boleh dibaca penyusun kunci. Tidak memuat rumus registry atau angka hasil mesin. Cara hitung lengkap ada di `KEBIJAKAN.md`; nomor yang tidak disebut di sini tidak berubah.

**Tidak ada angka yang berubah.** Pada masukan ini semua pos laporan, akun TB lama, dan pos rinci sama dengan sebelum revisi. Yang bertambah hanya dua akun TB bernilai nol di ketiga bulan. Kunci tidak perlu dihitung ulang.

**Cabang yang tidak teruji di masukan ini:** utang kontraktor konsesi (biaya konstruksi dan hari bayar kosong), pemakaian bahan E5 (pemakaian per unit kosong), dan bunga yang dikapitalisasi ke hak konsesi (tingkat kapitalisasi kosong).

## K-nn yang berubah
- **K-24 (pemakaian bahan E5, tidak hidup).** Ditambah satu kalimat penyajian: biaya bahan dicatat di TB di akun `HPP`.
- **K-25c (bagian blok konsesi yang tidak hidup).** Utang kontraktor kini ditulis lengkap. Saldonya yang lebih kecil antara (a) utang akhir bulan lalu + tagihan bulan itu dan (b) tagihan bulan itu × hari bayar ÷ hari kalender; tagihan termasuk PPN. Dulu hanya (b). Ditambah juga: bunga yang dikapitalisasi dicatat di TB di akun `KAPITALISASI_BUNGA`.

Engine E10 tidak berubah.

## Bagian O dan P
- **Akun TB baru di daftar akun, keduanya nol di masukan ini:**
  - `HPP`: pemakaian bahan E5 = pemakaian × harga rata-rata, semua tipe dan semua lini layanan; debit; kumulatif sejak Januari. Tidak termasuk upah, energi, atau overhead E5, dan tidak termasuk beban pokok E10.
  - `KAPITALISASI_BUNGA`: bunga pinjaman yang dikapitalisasi ke hak konsesi, semua perjanjian; pengurang beban, jadi bertanda negatif (kredit); kumulatif sejak Januari; tanpa saldo pembuka.
- **`BUNGA_BANK`:** isinya sama; ditegaskan bahwa akun ini bruto.
- **Kontrol TB:** kalimat lama bahwa jumlah akun laba rugi tidak sama dengan laba diganti: jumlah akun laba rugi tanpa `IDLE` = − laba bersih kumulatif. Jumlah akun neraca nol.
- `POS-RINCI.csv` tetap sama. Bagian P tidak berubah.

## Masukan
Tidak ada berkas masukan yang berubah.
