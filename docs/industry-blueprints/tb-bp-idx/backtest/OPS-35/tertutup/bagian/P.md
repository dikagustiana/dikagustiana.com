## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota). Lingkup `E1` mengisi dimensi engine dan menggantikan daftar di catatan baris DIMENSI lapis khusus.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| produk `p` | E1 | `bearing dan perkakas`, `valve dan kabel`, `bahan kimia`, `alat safety dan suku cadang` | K-10, K-25, K-26; satuan unit |
| kanal `c` | E1 | `pabrik`, `proyek`, `stockist dan reseller` | K-10, K-15, K-15a; keempat produk dijual ke ketiga kanal |
| prinsipal `r` | E1 | `pemasok impor`, `pemasok lokal` | K-27, K-28c; keduanya menagih dalam USD |
| aktivitas `s` | E1 | `terima`, `simpan`, `ambil dan kemas`, `muat dan kirim`, `retur`; atribut `L2.E1.BASIS_UPAH` = `BORONG`, `BULANAN`, `JAM`, `JAM`, `JAM` | K-20 sampai K-22, K-52; jam awak K-15b masuk ke anggota bernama persis `muat dan kirim` |
| lini jasa `v` | E1 | **tidak ada anggota** | K-17; jumlah atas lini jasa = nol |
| pool `g` | E1 | `SDM tidak langsung`, `staf gudang dan toko`, `penyusutan`, `listrik`, `air dan utilitas`, `pemeliharaan alat`, `pemeliharaan bangunan`, `keamanan dan kebersihan`, `mutu dan opname`, `asuransi persediaan` (**wajib sepuluh, berurutan** seperti tabel K-29) | K-29 |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | `rak dan alat angkut gudang` (`PABRIK`), `forklift dan rak baru` (`PABRIK`; belanja Jan dan Feb, siap Feb), `kendaraan operasional lama` (`JUAL`; dilepas Maret), `peralatan kantor` (`UMUM`); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `kantor penjualan cabang`, atribut `L1.12.TUJUAN_SEWA=JUAL` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E1.PRODUK, L2.E1.KANAL, L2.E1.PRINSIPAL, L2.E1.AKTIVITAS, L2.E1.POOL (lewat `anggota.csv` lingkup E1; L2.E1.LAYANAN tanpa anggota, K-17); L3.OPS35.PRODUK, L3.OPS35.KANAL, L3.OPS35.PRINSIPAL, L3.OPS35.AKTIVITAS (catatannya diganti `anggota.csv`).
Input (daftar anggota lapis umum): L1.10.DEPT, L1.10.TUJUAN, L1.18.ENTITAS.

Hal yang berlaku untuk tabel di atas:
- Satu-satunya nama anggota engine yang dirujuk lapis khusus secara langsung adalah aktivitas `muat dan kirim` (K-15b). Selain itu yang wajib persis adalah nilai atribut basis upah (`JAM`, `BORONG`, `BULANAN`), nama kelompok `k`, tujuan `u`, dan jenis fasilitas.
- Urutan pool menentukan basis alokasi (K-29).
- Isian teks lain: status `BP`; tujuan aset, tanggal perolehan, bulan siap, dan bulan lepas (`YYYY-MM`); mulai sewa.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol). Pada masukan ini **tidak ada** pembagi dijaga yang bernilai nol. Daftarnya: ukuran drop, titik antar per rute, dan kapasitas muat (K-15a), jumlah unit ditangani `muat dan kirim` (jam awak, K-15b), jam tersedia, kapasitas unit, dan jam orang tersedia tiap aktivitas (K-22; jam alat per unit aktivitas `muat dan kirim` dan `retur` kosong, tetapi itu pembilang), kapasitas ruang (K-23), jumlah jam alat (K-29a), jumlah basis tiap pool (K-32), dan stok lalu + unit layak tiap produk (K-28); untuk memo: unit terjual, penjualan per hari, unit dibeli, titik antar, drop size, unit dipesan, dan pendapatan neto total.

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan). Pada masukan ini semuanya tidak nol: faktor terima tiap produk (K-25); kapasitas normal (K-31); jumlah jam orang semua produk (K-33); hari kalender; umur aset dan masa sewa (K-62, K-64).
