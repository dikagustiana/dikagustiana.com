### O.3 Pos memo yang tidak memengaruhi laporan

Pos berikut adalah memo, rasio, cek, atau penjumlah ulang. Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo engine:** tarif neto, pendapatan, biaya, dan margin per hari rig (tersedia dan terjual) per kelas; porsi permintaan ditolak; bagian variabel beban pokok; kebutuhan crew dan jam orang tersedia; cek kapasitas, jam orang, pembayaran di muka, uang jaminan, mutasi bahan, dan alokasi. Margin per kelas tidak memuat pendapatan dan beban pokok layanan, biaya mobilisasi dan akomodasi crew (pool 7 dan 8), serta beban kapasitas menganggur, jadi tidak menyambung ke laba kotor laporan.

**Memo lapis khusus:** hari rig tertagih; utilisasi rig; pendapatan bersih per hari rig; tarif operasi; rasio (tarif siaga + tarif pindah) terhadap tarif operasi, dijumlah, jadi di atas 1; pendapatan layanan per hari rig; beban pokok, sub-kontrak, biaya mobilisasi, penyusutan (pool 3), dan asuransi per hari rig; dan penjumlah ulang pendapatan tarif harian, layanan, potongan henti, sengketa, pendapatan masih harus ditagih, saldo mobilisasi di muka, biaya mobilisasi, bahan, persediaan, sub-kontrak, upah crew, perawatan, penyusutan, asuransi, dan piutang bruto. Penjumlah ulang "aset tetap rig" memuat **semua** aset di register (juga kendaraan dan peralatan kantor) dan aset dalam penyelesaian. Penjumlah ulang upah crew = jumlah upah langsung kedua kelas rig (K-33) **saja**; upah harian, bila ada, sudah termasuk di sana dan tidak ditambahkan lagi.
Cek hari kontrak: yang lebih kecil antara nol dan (jumlah hari kontrak tersisa kedua kelas − jumlah hari rig diminta). Nol di ketiga bulan.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai: hari rig menurut laporan harian, pendapatan jasa menurut buku besar, pembelian BBM menurut pemasok, jam crew menurut daftar hadir, penyusutan menurut register, dan tagihan yang terbit bulan berikutnya.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL, L1.16.MAP_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L3.OPS58.HARI_RIG_LAPORAN, L3.OPS58.PDPT_JASA_GL, L3.OPS58.BBM_PEMASOK, L3.OPS58.JAM_ORANG_DAFTAR_HADIR, L3.OPS58.PENY_REGISTER, L3.OPS58.TAGIHAN_BELUM_PERIODE_BERIKUT, dan pembanding beban pokok di K-36.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota). Lingkup `E5` mengisi dimensi engine dan menggantikan daftar di catatan baris DIMENSI lapis khusus.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kelas rig `t` | E5 | `rig darat`, `rig lepas pantai`; atribut `L3.OPS58.BASIS_UPAH_CREW` = `BULANAN` untuk keduanya | "tipe" di engine; K-20 sampai K-34 |
| kode tagih `c` | E5 | `tarif operasi`, `tarif siaga`, `tarif pindah dan mobilisasi` | "kanal" lapis umum; K-10 sampai K-19a, K-43, K-80, K-90 |
| lini layanan `q` | E5 | `layanan tambahan crew dan katering`, `sub-kontrak dan sewa alat diteruskan`, `mobilisasi diamortisasi` | K-15, K-23 |
| bahan `m` | E5 | `BBM`, `lumpur dan bahan kimia pengeboran`, `mata bor`, `suku cadang dan bahan perawatan`, `jasa sub-kontrak dan sewa alat` | K-24 sampai K-27 |
| energi `j` | E5 | `listrik jaringan` (tanpa isian apa pun) | K-28 |
| pool `g` | E5 | `SDM tidak langsung`, `staf operasi`, `penyusutan aset operasi`, `listrik fasilitas`, `air dan utilitas`, `pemeliharaan peralatan`, `pemeliharaan bangunan`, `kebersihan dan keamanan`, `keselamatan dan mutu`, `asuransi operasi` (**wajib sepuluh, berurutan** seperti tabel K-29) | K-29 sampai K-32 |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | K-50; dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | `rig darat dan peralatan`, `rig lepas pantai dan peralatan`, `perawatan besar rig darat` (ketiganya `PABRIK`; yang terakhir belanja Jan dan Feb, siap Maret), `kendaraan operasional` (`JUAL`; dilepas Maret), `peralatan kantor` (`UMUM`); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `kamp lapangan sewa`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E5.UNIT_TIPE, L2.E5.KANAL, L2.E5.LAYANAN, L2.E5.BAHAN, L2.E5.JENIS_ENERGI, L2.E5.POOL (lewat `anggota.csv` lingkup E5); L3.OPS58.UNIT_TIPE, L3.OPS58.KANAL, L3.OPS58.LAYANAN, L3.OPS58.BAHAN (catatannya diganti `anggota.csv`).
Input (daftar anggota lapis umum): L1.10.DEPT, L1.10.TUJUAN, L1.18.ENTITAS.

Hal yang berlaku untuk tabel di atas:
- Nama ketiga kode tagih dan kelima bahan dirujuk langsung oleh lapis khusus, jadi harus persis. Nama kelas rig dan lini layanan tidak dirujuk rumus, hanya dipakai isian.
- Urutan pool menentukan isi dan basis alokasinya (K-29). Nama pool 7 dan 8 berbeda dari isinya di paket ini.
- Isian teks lain: status `BP`; tujuan aset, tanggal perolehan, bulan siap, dan bulan lepas (`YYYY-MM`); mulai sewa. Basis upah hanya tertulis di `anggota.csv`; tujuan aset, tujuan sewa, dan jenis fasilitas tertulis di `anggota.csv` **dan** `isian.csv` dengan nilai yang sama.

**(b) Pembagi.**

Pembagi yang bernilai **nol** pada masukan ini: jumlah luas tersedia, basis pool 7 dan 8. Dijaga: kedua pool tidak dialokasikan dan masuk penuh ke beban kapasitas menganggur (K-31).

Pembagi lain yang **dijaga** (bila nol, hasilnya nol) dan tidak nol di sini: jumlah permintaan dan kapasitas per kelas (K-21), stok lalu + jumlah dibeli (K-27), jumlah jam alat dan jumlah hari rig terjual (K-29a), jumlah basis delapan pool lain (K-32), dan pembagi semua memo.

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan) dan tidak nol di sini: utilisasi normal (K-31), jumlah jam orang kedua kelas (K-33), hari kalender, umur aset, dan masa sewa (K-62, K-64). Masa mobilisasi wajib diisi pada kode tagih dan bulan yang ada penerimaan (K-18); kode operasi dan siaga tidak punya masa, tetapi penerimaannya nol sehingga bagian yang diperhitungkan nol.
