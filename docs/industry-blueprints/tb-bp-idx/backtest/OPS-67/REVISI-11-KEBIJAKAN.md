# REVISI 11: perubahan KEBIJAKAN OPS-67

Jenis paket: `kalimat`. Berkas ini boleh dibaca penyusun kunci. Tidak memuat rumus registry atau angka hasil mesin. Cara hitung lengkap ada di `KEBIJAKAN.md`; nomor yang tidak disebut di sini tidak berubah.

**Tidak ada angka yang berubah.** Pada masukan ini semua pos laporan, akun TB, dan pos rinci sama dengan sebelum revisi. Kunci tidak perlu dihitung ulang.

**Cabang yang tidak teruji di masukan ini:** kanal PRINSIPAL yang sebagian dijual kredit. Porsi kredit kedua kanal PRINSIPAL (`paket tur grup` dan `perjalanan ibadah`) kosong, jadi dasar uang muka sama dengan seluruh NTB prinsipal.

## K-nn yang berubah
- **K-26 (uang muka pelanggan).** Dasarnya sekarang hanya bagian NTB prinsipal bulan berikut yang tidak dijual kredit, yaitu NTB prinsipal × (1 − porsi kredit kanal itu). Dulu seluruh NTB prinsipal. Hari muka, hari kalender, dan perlakuan Maret tetap.
- **K-96 (liabilitas modal kerja).** Hanya keterangan di komponen uang muka pelanggan engine: hanya bagian yang tidak dijual kredit.

## Bagian O dan P
- **Pos rinci `L2.E12.UM_PELANGGAN`** kini punya definisi tertulis. Pos ini tetap ada di `POS-RINCI.csv`, dan daftar 39 pos tidak berubah.
- **Pos memo baru:** NTB prinsipal yang tidak dijual kredit (dasar K-26). Tidak masuk kunci.
- **Akun TB:** tidak ada yang baru, keluar, atau berganti isi. Saldo uang muka pelanggan engine tetap di `K16_UM_PELANGGAN`.
- **Kontrol TB (baru ditulis):** jumlah akun neraca nol; jumlah akun laba rugi tanpa `IDLE` = − laba bersih kumulatif.
- Bagian P tidak berubah.

## Masukan
Tidak ada berkas masukan yang berubah.
