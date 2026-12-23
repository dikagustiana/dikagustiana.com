### O.3 Pos memo yang tidak memengaruhi laporan

Pos berikut adalah memo, rasio, cek, atau penjumlah ulang. Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo engine:** tarif neto, pendapatan, biaya, dan margin per satuan (tersedia dan terjual) per tipe; porsi permintaan ditolak; kebutuhan staf dan jam orang tersedia; cek kapasitas, jam orang, uang muka, deposit, mutasi bahan, dan alokasi. Margin per tipe tidak memuat pendapatan belanja.

**Memo lapis khusus:** kemampuan wahana per hari dan ceknya (K-20a); porsi permintaan ditolak; okupansi per tipe; pengunjung per hari buka; uang muka yang diperhitungkan, ketiga kanal; food cost (bahan makanan minuman ÷ pendapatan makanan dan minuman); margin belanja per pengunjung (pendapatan belanja − bahan kedua lini, ÷ pengunjung terjual); pendapatan per pengunjung (tiket + belanja, tanpa venue); staf per pengunjung; utilitas dan perawatan (pool 4 sampai 7 penuh + bahan kimia, tanpa energi langsung) dan angkanya per hari buka; penyusutan per hari buka; pendapatan neto ketiga kanal per hari buka dikurangi biaya tetap per hari buka (tanpa biaya variabel); margin venue (pendapatan neto venue − beban pokok tipe venue); dan penjumlah ulang pendapatan tiket, belanja, venue, beban pokok makanan minuman dan merchandise, gaji dan utilitas dan penyusutan, komisi, uang muka, serta persediaan makanan minuman dan merchandise (tanpa bahan kimia). Penjumlah ulang ini tidak menyambung penuh ke beban pokok laporan.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai: pengunjung menurut pemindaian gerbang dan stok akhir outlet menurut opname.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL, L1.16.MAP_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L3.OPS55.PENGUNJUNG_GERBANG, L3.OPS55.STOK_OPNAME, dan pembanding beban pokok di K-36.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota). Lingkup `E5` mengisi dimensi engine dan menggantikan daftar di catatan baris DIMENSI lapis khusus.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| tipe `t` | E5 | `kuota pengunjung`, `slot venue`; atribut `L2.E5.BASIS_UPAH` = `JAM`, `BULANAN` | K-20 sampai K-34 |
| kanal `c` | E5 | `kanal loket`, `kanal online`, `kanal agen` | dipakai bersama lapis umum; K-10 sampai K-19b, K-41, K-43, K-80, K-90 |
| lini layanan `q` | E5 | `makanan dan minuman`, `merchandise`, `wahana berbayar` | belanja pengunjung; K-15, K-23 |
| bahan `m` | E5 | `bahan makanan minuman`, `stok merchandise`, `bahan kimia kolam` | K-24 sampai K-27 |
| energi `j` | E5 | `listrik`, `air` | K-28 |
| pool `g` | E5 | `SDM tidak langsung`, `staf operasi`, `penyusutan aset operasi`, `listrik fasilitas`, `air dan utilitas`, `pemeliharaan peralatan`, `pemeliharaan bangunan`, `kebersihan dan keamanan`, `keselamatan dan mutu`, `asuransi operasi` (**wajib sepuluh, berurutan** seperti tabel K-29) | K-29 sampai K-32 |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | K-50; dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | `bangunan dan kolam`, `wahana dan mesin`, `wahana baru` (ketiganya `PABRIK`; yang terakhir belanja Jan dan Feb, siap Maret), `kendaraan operasional` (`JUAL`; dilepas Maret), `peralatan kantor` (`UMUM`); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `kereta wisata sewa`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E5.UNIT_TIPE, L2.E5.KANAL, L2.E5.LAYANAN, L2.E5.BAHAN, L2.E5.JENIS_ENERGI, L2.E5.POOL (lewat `anggota.csv` lingkup E5); L3.OPS55.UNIT_TIPE, L3.OPS55.KANAL, L3.OPS55.LAYANAN, L3.OPS55.BAHAN, L3.OPS55.JENIS_ENERGI (catatannya diganti `anggota.csv`).
Input (daftar anggota lapis umum): L1.10.DEPT, L1.10.TUJUAN, L1.18.ENTITAS.

Hal yang berlaku untuk tabel di atas:
- Nama kedua tipe, ketiga lini layanan, dan ketiga bahan dirujuk langsung oleh lapis khusus, jadi harus persis.
- Urutan pool menentukan isi dan basis alokasinya (K-29).
- Isian teks lain: status `BP`; basis upah; tujuan aset, tanggal perolehan, bulan siap, dan bulan lepas (`YYYY-MM`); mulai sewa. Basis upah, tujuan aset, tujuan sewa, dan jenis fasilitas tertulis di `anggota.csv` **dan** `isian.csv` dengan nilai yang sama.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol): jumlah permintaan dan kapasitas per tipe (K-21), jam operasi wahana × hari jual (K-12), stok lalu + jumlah dibeli (K-27), jumlah jam alat serta jumlah terjual kedua tipe (K-29a), jumlah basis tiap pool (K-32), dan pembagi semua memo. Pada masukan ini semuanya tidak nol.

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan): okupansi normal (K-31), jumlah jam orang kedua tipe (K-33), hari kalender, umur aset, dan masa sewa (K-62, K-64). Pada masukan ini semuanya tidak nol. Masa uang muka wajib diisi pada kanal dan bulan yang ada penerimaan (K-18); masa kanal loket kosong, tetapi penerimaannya nol sehingga bagian yang diperhitungkan nol.
