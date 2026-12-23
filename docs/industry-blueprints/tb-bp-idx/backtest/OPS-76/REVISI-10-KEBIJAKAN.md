# REVISI 10: perubahan KEBIJAKAN OPS-76

Berkas ini boleh dibaca penyusun kunci. Tidak memuat rumus registry atau angka hasil mesin. Cara hitung lengkap ada di `KEBIJAKAN.md`; nomor yang tidak disebut di sini tidak berubah.

**Tidak ada angka yang berubah.** Pada masukan ini semua pos laporan, akun TB lama, dan pos rinci sama dengan sebelum revisi. Yang bertambah hanya satu akun TB bernilai nol di ketiga bulan. Kunci tidak perlu dihitung ulang.

**Cabang baru tidak teruji di masukan ini.** Jam tenaga teknologi per fase dan porsi kapitalisasinya kosong, jadi tidak ada biaya yang dikapitalisasi, dan pencatatan pengurang beban yang baru tidak pernah bernilai selain nol.

## K-nn yang berubah
- **K-229b (tenaga E10, kapitalisasi).** Biaya pengembangan yang dikapitalisasi kini lebih dulu ditulis sebagai satu jumlah tersendiri, yaitu pengurang biaya SDM (butir 5, baru). Biaya SDM operasi layanan (dulu butir 5, sekarang butir 6) dikurangi jumlah itu; hasilnya sama dengan cara lama. Ditambah satu kalimat penyajian: akun gaji di TB tetap penuh, dan pengurang dicatat di akun `KAPITALISASI_BIAYA`.
- **K-231 (pool 1 E10).** Hanya rujukannya yang menyesuaikan: K-229b butir 6, dulu butir 5. Isi pool 1 sama.

Arus kas investasi (K-103), perangkat lunak dalam pengembangan (K-229c), dan engine E5 tidak berubah.

## Bagian O dan P
- **Akun TB baru:** `KAPITALISASI_BIAYA` (pengurang beban, saldo kredit, kumulatif sejak Januari, tanpa saldo pembuka; nol di masukan ini). `AKUN-TB.csv` sudah memuatnya. Akun ini ditambahkan ke tabel akun di bagian O.3 dan di daftar akun yang bernilai nol. Kalimat bahwa beban bertanda debit diberi pengecualian untuk akun ini.
- `POS-RINCI.csv` tetap sama. Bagian P tidak berubah.

## Masukan
Tidak ada berkas masukan yang berubah.
