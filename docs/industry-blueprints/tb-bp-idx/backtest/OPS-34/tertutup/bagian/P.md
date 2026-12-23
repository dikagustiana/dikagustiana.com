## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota). Lingkup `E1` mengisi dimensi engine dan menggantikan daftar di catatan baris DIMENSI lapis khusus.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| produk `p` | E1 | `baru` (unit mobil baru), `bekas` (unit mobil bekas tukar tambah), `part` (suku cadang, per butir) | K-10, K-25, K-26; nama wajib persis karena memo lapis khusus merujuk `baru`, `bekas`, `part` |
| kanal `c` | E1 | `tunai`, `leasing`, `korporasi` | K-10, K-15a; tidak semua pasangan produk × kanal ber-SPK (K-10) |
| prinsipal `r` | E1 | `ATPM utama`, `ATPM pendukung` | K-27, K-28c; unit bekas tanpa prinsipal |
| aktivitas `s` | E1 | `terima`, `simpan`, `ambil dan kemas`, `muat dan kirim`, `retur`; atribut `L2.E1.BASIS_UPAH` = `BORONG`, `BULANAN`, `JAM`, `BULANAN`, `JAM` | K-20 sampai K-22, K-52 |
| lini jasa `v` | E1 | `servis`, `garansi`, `refund` | K-17, K-18; nama wajib persis karena tarif lapis khusus mengisi ketiga anggota itu menurut nama |
| pool `g` | E1 | `SDM tidak langsung`, `staf gudang dan toko`, `penyusutan`, `listrik`, `air dan utilitas`, `pemeliharaan alat`, `pemeliharaan bangunan`, `keamanan dan kebersihan`, `mutu dan opname`, `asuransi persediaan` (**wajib sepuluh, berurutan** seperti tabel K-29) | K-29 |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis; mekanik masuk `JUAL` (K-18) |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | `rak dan alat angkut gudang` (`PABRIK`), `peralatan bengkel baru` (`JUAL`; belanja Jan dan Feb, siap Feb), `kendaraan operasional lama` (`JUAL`; dilepas Maret), `peralatan kantor` (`UMUM`); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `ruang pamer`, atribut `L1.12.TUJUAN_SEWA=JUAL` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E1.PRODUK, L2.E1.KANAL, L2.E1.PRINSIPAL, L2.E1.AKTIVITAS, L2.E1.LAYANAN, L2.E1.POOL (lewat `anggota.csv` lingkup E1); L3.OPS34.PRODUK, L3.OPS34.KANAL, L3.OPS34.PRINSIPAL, L3.OPS34.AKTIVITAS, L3.OPS34.LAYANAN (catatannya diganti `anggota.csv`).
Input (daftar anggota lapis umum): L1.10.DEPT, L1.10.TUJUAN, L1.18.ENTITAS.

Hal yang berlaku untuk tabel di atas:
- Nama anggota yang dirujuk lapis khusus secara langsung: produk `baru`, `bekas`, `part` (memo laba per produk) dan lini jasa `servis`, `garansi`, `refund` (tarif jasa K-17). Selain itu yang wajib persis adalah nilai atribut basis upah (`JAM`, `BORONG`, `BULANAN`), nama kelompok `k`, tujuan `u`, dan jenis fasilitas.
- Urutan pool menentukan basis alokasi (K-29).
- Isian teks lain: status `BP`; tujuan aset, tanggal perolehan, bulan siap, dan bulan lepas (`YYYY-MM`); mulai sewa.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol). Pada masukan ini satu pembagi dijaga bernilai nol: kapasitas jasa lini `refund` (kosong), sehingga utilisasi mekanik lini `refund` nol dan biaya mekanik per unit jasa lini `refund` nol (memo, O.3). Daftar lengkapnya: ukuran drop, titik antar per rute, dan kapasitas muat (K-15a), jam tersedia, kapasitas unit, dan jam orang tersedia tiap aktivitas (K-22; jam alat aktivitas `retur` nol tetapi itu pembilang), kapasitas ruang (K-23), jumlah jam alat (K-29a), jumlah basis tiap pool (K-32), stok lalu + unit layak tiap produk (K-28), jam hadir per mekanik (K-18); untuk memo: unit terjual per produk, penjualan per hari, unit dibeli, pendapatan neto total, kapasitas jasa per lini dan jumlahnya, jam terjual per lini.

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan). Pada masukan ini semuanya tidak nol: faktor terima tiap produk (K-25); kapasitas normal (K-31); jumlah jam orang semua produk (K-33); hari kalender; umur aset dan masa sewa (K-62, K-64).
