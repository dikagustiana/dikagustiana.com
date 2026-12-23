# REVISI 11: perubahan KEBIJAKAN OPS-73

Jenis paket: `kalimat`. Berkas ini boleh dibaca penyusun kunci. Tidak memuat rumus registry atau angka hasil mesin. Cara hitung lengkap ada di `KEBIJAKAN.md`; nomor yang tidak disebut di sini tidak berubah.

**Tidak ada angka yang berubah.** Pada masukan ini semua pos laporan, akun TB, dan pos rinci sama dengan sebelum revisi. Kunci tidak perlu dihitung ulang.

**Cabang yang tidak teruji di masukan ini:** seluruh uang muka pembeli E12. Satu-satunya kanal E12 berperan AGEN, jadi NTB prinsipalnya nol, dan hari membayar di muka kosong. Kanal itu punya porsi kredit, tetapi tidak berpengaruh pada uang muka.

## K-nn yang berubah
- **K-26 (uang muka pembeli E12, tidak hidup).** Dasarnya sekarang hanya bagian NTB prinsipal bulan berikut yang tidak dijual kredit, yaitu NTB prinsipal × (1 − porsi kredit kanal itu). Dulu seluruh NTB prinsipal. Hasilnya tetap nol.
- **K-96 (liabilitas modal kerja).** Hanya keterangan di komponen uang muka pembeli: hanya bagian yang tidak dijual kredit.

Engine E10 tidak berubah.

## Bagian O dan P
- **Pos memo baru:** NTB prinsipal yang tidak dijual kredit (dasar K-26), nol. Tidak masuk kunci.
- **Akun TB:** tidak ada yang baru, keluar, atau berganti isi.
- **Kontrol TB:** kontrol akun laba rugi (tanpa `K14_BEBAN_RD` dan `IDLE`) tetap; ditambah satu kalimat bahwa jumlah akun neraca nol.
- `POS-RINCI.csv` tetap 40 pos yang sama. Bagian P tidak berubah.

## Masukan
Tidak ada berkas masukan yang berubah.
