# REVISI 11: PERUBAHAN KEBIJAKAN PRD-80

Status: USULAN. Data rekaan. Jenis paket: `penuh` (angka laporan, akun TB, dan pos rinci berubah). Berkas ini boleh dibaca penyusun kunci; isinya tanpa rumus registry dan tanpa angka hasil mesin. Dasar hitung tetap `KEBIJAKAN.md`; berkas ini hanya menunjukkan apa yang berubah.

## 1. K-nn yang berubah
**Hak ambil-atau-bayar gas menjadi aset operasi**
- **K-39b (baru).** Hak ambil-atau-bayar gas dipindah dari K-39 ke butir sendiri. Cara menghitung kekurangan volume, pembayaran, bagian hangus, dan pemakaian hak tidak berubah. Yang berubah tempatnya: saldo hak adalah aset operasi, beban hak (pemakaian + bagian hangus) adalah beban pokok yang bukan penyusutan, dan pembayarannya arus kas operasi.
- **K-39.** Aset kelolaan engine kini hanya katalis dan turnaround. Belanja, beban, saldo, dan saldo pembukanya tidak lagi memuat ambil-atau-bayar. Nomor langkah berubah: belanja langkah 3, beban langkah 4, saldo langkah 5.
- **K-37.** Beban hak ambil-atau-bayar disebut sebagai pos beban pokok tersendiri di samping beban aset kelolaan engine. Penempatannya di beban pokok sama seperti dulu.
- **K-81.** Dasar PPN masukan = seperti dulu, tetapi pembayaran ambil-atau-bayar disebut terpisah dari belanja aset kelolaan engine. Tetap tanpa utang lain-lain dan tetap di luar dasar pembelian non-bahan.
- **K-95.** Aset operasi lain engine kini berisi saldo hak ambil-atau-bayar (dulu nol), termasuk di neraca pembuka.
- **K-101.** Penyusutan total tidak lagi memuat pemakaian dan bagian hangus ambil-atau-bayar, jadi EBITDA menanggung beban itu.
- **K-103.** Pembayaran ambil-atau-bayar keluar dari arus kas investasi dan masuk operasi lewat perubahan aset modal kerja.
- **K-17, K-32, K-34, K-66.** Hanya kalimat: K-17 menyebut blok hak bahan sebagai blok yang dipakai; K-32, K-34, dan K-66 menegaskan bahwa beban hak tidak masuk pool dan biaya produksi, dan pembayarannya tidak masuk dasar akrual.

**Bobot nilai jual relatif**
- **K-24.** Rata-rata nilai jual di titik pisah kini ditimbang dengan ton umpan masuk unit tiap produk (input produksi menurut K-21, sebelum dikurangi porsi olah ulang), bukan dengan hasil persen. Urutan hitungnya ditulis: volume, produksi, dan input produksi dulu, baru bobot. Bobot dipakai pemakaian umpan (K-24), jam mesin dan jam orang unit utama (K-22), dan energi unit utama (K-28), sehingga semuanya ikut berubah.
- **K-22, K-31.** Cara hitung tetap; angka utilisasi unit utama yang disebut di kalimat diperbarui.

**Harga gas bakar**
- **K-28, K-07.** Gas bakar proses dibebankan pada harga dolar × kurs bulan itu, tanpa indeks inflasi. Listrik dan uap beli, semua pool, dan tarif pool tetap diindeks.

**Biaya konversi diserap**
- **K-34.** Cara hitung biaya produksi tetap. Jumlah upah langsung + energi proses + overhead per produk kini punya nama (biaya konversi diserap) karena menjadi dasar akun TB baru.

## 2. Bagian O dan P
**Akun TB baru**
- `BIAYA_DISERAP`: minus (upah langsung + energi proses + overhead per produk, yaitu alokasi pool + bagian mengikuti kegiatan), dijumlah atas kelima produk termasuk jasa olah. Bersaldo kredit, ditulis negatif, kumulatif sejak Januari. Menurut produksi bulan itu, bukan penjualan. Tidak termasuk bahan, kredit produk ikutan, kapasitas menganggur, beban aset kelolaan engine, beban hak, dan provisi.
- `K3_BEBAN_HAK_BAHAN`: pemakaian hak + bagian hangus ambil-atau-bayar. Debit, kumulatif sejak Januari.
- `K3_HAK_BAHAN` (neraca): saldo hak ambil-atau-bayar akhir bulan. Debit.

**Akun TB yang berganti isi**
- `K3_DEPLESI`: tinggal amortisasi katalis, amortisasi turnaround, dan inspeksi lama dihapus.
- `K3_ASET_ENGINE` (neraca): tinggal saldo katalis + turnaround.

**Hubungan kontrol TB (O.2).** Jumlah akun neraca nol. Jumlah akun laba rugi = minus laba bersih kumulatif + saldo `IDLE`. `IDLE` satu-satunya akun reklasifikasi tanpa lawan di paket ini. Kalimat lama bahwa biaya pabrik tercatat dua kali di TB dihapus.

**Pos rinci (O.3).** Tidak ada id yang diganti; tetap 40 pos. Definisi yang ditulis ulang: L2.E3.SALDO_ASET_LAIN dan L3.PRD80.DEPLESI_TOTAL (tanpa ambil-atau-bayar), L3.PRD80.BOBOT_RSV, L3.PRD80.BAYAR_TOP, L2.E3.ENERGI. Definisi L2.E3.BELI_RP, L2.E3.OVH_PRODUK, L2.E3.BIAYA_PROD, dan L2.E3.HPP hanya dipertegas. Label L3.PRD80.DEPLESI_TOTAL di `POS-RINCI.csv` mengikuti daftar baris terbaru.

**O.1 dan P.** Keterangan memo peta pos laporan untuk aset hak, dua cek saldo aset, syarat nol bobot nilai jual relatif, dan rujukan langkah.

## 3. Masukan yang berubah
| Berkas | Dulu | Sekarang |
|---|---|---|
| `masukan/saldo_awal.csv` | L2.E3.SALDO_ASET_LAIN 48.000.000.000 | L2.E3.SALDO_ASET_LAIN 46.000.000.000 dan baris baru L2.E3.SALDO_HAK_BAHAN 2.000.000.000 |
| `masukan/tb_awal.csv` | K3_ASET_ENGINE 48.000.000.000 | K3_ASET_ENGINE 46.000.000.000 dan baris baru K3_HAK_BAHAN 2.000.000.000 |

L3.PRD80.SALDO_TOP tetap 2.000.000.000; itu hak yang sama dengan L2.E3.SALDO_HAK_BAHAN, jangan dijumlah. Jumlah aset pembuka tidak berubah, tetapi 2.000.000.000 pindah dari aset kelolaan engine ke aset modal kerja pembuka, jadi arus kas Januari harus dihitung dari pembagian baru itu.

## 4. Akibat bagi kunci
Bobot baru mengubah hampir semua pos sesudah rencana produksi, jadi kunci perlu dihitung ulang penuh. Yang tidak berubah: volume jual, rencana produksi, alur massa, produk ikutan, harga beli bahan, biaya SDM, aset tetap lapis umum, sewa, dan provisi pembongkaran.
