# Revisi 11, kebijakan PRD-02

Status: USULAN. Data rekaan. Berkas ini boleh dibaca penyusun kunci.

**Jenis paket: `tb`.** Tidak ada angka laporan, pos rinci, atau akun TB lama yang berubah. Yang perlu ditambah di kunci hanya baris akun TB baru di bawah, untuk tiga bulan.

## Akun TB baru
- **BIAYA_DISERAP** (pengurang beban, bersaldo kredit, ditulis **negatif**, kumulatif sejak Januari 2027 tanpa saldo pembuka). Nilai bulanannya = − jumlah atas semua produk dari:
  1. upah langsung per produk (K-33), ditambah
  2. energi proses per produk (K-28), ditambah
  3. overhead per produk: alokasi pool ditambah bagian mengikuti kegiatan (K-32, K-29a).

  Tidak termasuk biaya bahan, kredit produk ikutan, beban kapasitas menganggur, dan saldo barang dalam proses awal atau akhir. Dasarnya produksi bulan itu, bukan penjualan. Pemeriksaan silang: besarnya = biaya SDM LANGSUNG + jumlah biaya sepuluh pool (bagian dasar dan bagian mengikuti kegiatan) + energi proses − beban kapasitas menganggur.
- **K3_HAK_BAHAN** (aset) dan **K3_BEBAN_HAK_BAHAN** (beban): hak ambil-atau-bayar bahan. Nol di ketiga bulan karena blok itu kosong di paket ini.

Akun lama tidak berganti isi dan tidak ada akun yang keluar. HPP tetap beban pokok semua produk terjual, tanpa penghapusan barang jadi, kapasitas menganggur, dan produk ikutan. IDLE tetap beban kapasitas menganggur.

## Hubungan kontrol TB
1. Jumlah semua akun neraca = 0.
2. Jumlah semua akun laba rugi = − laba bersih kumulatif sejak Januari + saldo akun IDLE. IDLE satu-satunya akun reklasifikasi tanpa lawan di paket ini.

## Kebijakan yang kalimatnya berubah
- **K-17:** daftar blok yang tidak dipakai ditambah hak ambil-atau-bayar bahan (tiga input dan satu saldo awal, semuanya kosong).
- **K-34:** ditambah satu kalimat yang menamai upah langsung, energi proses, dan overhead per produk sebagai biaya konversi. Cara menghitung biaya produksi tetap.
- **K-95:** aset operasi lain engine kini menyebut aset kontrak dan hak ambil-atau-bayar bahan; keduanya nol.
- **Bagian O, subbagian baru "Isi akun TB: biaya konversi yang diserap dan hubungan kontrol":** definisi akun dan hubungan kontrol di atas. Kebijakan sebelumnya tidak punya isi akun TB; subbagian ini ditambahkan di akhir bagian O tanpa menomori ulang butir lama.

Pos rinci: tidak berubah. Berkas masukan: tidak berubah.
