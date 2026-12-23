## O. Pos rincian, akun TB, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan (bukan kumulatif) menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan. Sel yang tidak punya isian (misalnya slot venue × loket) bernilai nol.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.OPS55.HARGA_EFEKTIF | Harga tiket efektif per kanal (K-10) = harga dasar × (1 + premi musim); **sebelum** diskon paket, kompensasi, dan komisi; **tidak** termasuk pajak hiburan; bukan harga venue. |
| L3.OPS55.KLAIM_HENTI | Persen kompensasi per kanal (K-12 langkah 2) = porsi tiket dikompensasi × porsi jam henti; pecahan, **bukan** rupiah. |
| L2.E5.KAP_BULAN | Kapasitas per tipe sebulan dalam pengunjung atau slot (K-20 langkah 4), **sudah** dikurangi hari tutup; tidak dibatasi permintaan dan tidak dibatasi kemampuan wahana. |
| L2.E5.TERJUAL | Pengunjung atau slot terjual per tipe × kanal (K-21), sesudah pembatasan kapasitas pro rata; **termasuk** tiket yang kemudian hangus; **tidak** termasuk permintaan ditolak. |
| L2.E5.DITOLAK | Permintaan ditolak per tipe × kanal (K-21) = permintaan − terjual. |
| L2.E5.OKUPANSI_TOTAL | Jumlah terjual kedua tipe ÷ jumlah kapasitas kedua tipe (K-21); **bukan** rata-rata okupansi per tipe dan **bukan** okupansi kuota pengunjung saja. |
| L2.E5.PDPT_KOTOR | Pendapatan kotor tiket dan venue per tipe × kanal (K-10), **sesudah** premi musim, **sebelum** potongan dan kompensasi; **tidak** termasuk belanja pengunjung, pungutan, dan tiket hangus. |
| L2.E5.DISKON | Potongan per tipe × kanal (K-11) = pendapatan kotor tiket × persen diskon; nol untuk venue; **tidak** termasuk kompensasi; angka positif (pengurang pendapatan). |
| L2.E5.KLAIM | Kompensasi jam henti per tipe × kanal (K-12) = (kotor − potongan) tiket × persen kompensasi; nol untuk venue; angka positif (pengurang pendapatan). |
| L2.E5.PDPT_NETO | Pendapatan neto kapasitas per tipe × kanal (K-14) = kotor − potongan − kompensasi; **tidak** termasuk belanja pengunjung dan **tidak** dikurangi komisi. |
| L2.E5.PDPT_LAYANAN | Pendapatan belanja per lini × kanal (K-15) = transaksi × nilai per transaksi; **tanpa** potongan, kompensasi, pungutan, dan indeks. |
| L2.E5.PDPT_NETO_KANAL | Pendapatan neto per kanal (K-16) = pendapatan neto kapasitas kedua tipe + pendapatan ketiga lini belanja; **tidak** dikurangi komisi dan uang muka; **tidak** termasuk pungutan dan tiket hangus. |
| L3.OPS55.MUKA_TERIMA | Uang muka **diterima** bulan itu per kanal (K-18) = porsi × pendapatan kotor tiket **dan** venue; **tidak** termasuk belanja pengunjung dan tiket hangus; **tidak** dikurangi potongan dan kompensasi. |
| L2.E5.DIAKUI_MUKA | Uang muka yang **diperhitungkan** bulan itu per kanal (K-18), mulai bulan penerimaan; **bukan** tambahan pendapatan; **tidak** termasuk saldo pembuka. |
| L2.E5.SALDO_MUKA | **Saldo** uang muka per kanal (K-18) = lalu + diterima − diperhitungkan; **termasuk** saldo pembuka yang tidak bergerak. |
| L3.OPS55.TIKET_HANGUS | Tiket hangus per kanal (K-19) = porsi tidak dipakai × pendapatan kotor **tiket**; **tidak** termasuk venue; masuk pendapatan lain-lain, **bukan** pendapatan bersih. |
| L2.E5.PUNGUT | Pajak hiburan yang ditagih bulan itu per kanal (K-19b) = 10% × (kotor − potongan) tiket dan venue; **tidak** dikurangi kompensasi; **tidak** termasuk pungutan atas belanja (tidak ada). |
| L2.E5.SALDO_PUNGUT | **Saldo** utang pungutan per kanal (K-19b) = lalu + ditagih − disetor; setoran = saldo bulan lalu, jadi saldonya sama dengan pungutan bulan itu. |
| L2.E5.ASET_KONTRAK | **Saldo** aset kontrak per kanal (K-19a) = pendapatan neto **kapasitas** × hari belum bernota ÷ hari kalender; **tidak** termasuk belanja pengunjung dan pungutan; tidak menumpuk dari bulan lalu. |
| L2.E5.JAM_ORANG_T | Jam orang per tipe (K-23a) = terjual tipe × jam staf per satuan; **termasuk** slot venue walaupun upahnya bulanan; **bukan** jam kerja tersedia. |
| L2.E5.JAM_MESIN_T | Jam alat per tipe (K-23a) = terjual tipe × jam alat per satuan; **bukan** jam operasi wahana. |
| L2.E5.UPAH_VARIABEL | Upah harian (K-52) = jam orang **kuota pengunjung saja** × tarif jam × indeks upah; **tidak** termasuk gaji bulanan, lembur, THR, bonus, BPJS, dan jam orang slot venue; engine tanpa biaya shift. |
| L2.E5.UPAH_T | Upah langsung per tipe (K-33) = **seluruh** biaya SDM kelompok LANGSUNG × porsi jam orang tipe; **termasuk** gaji, upah harian, THR, bonus, BPJS. |
| L2.E5.PAKAI_M | Pemakaian per bahan (K-24) dalam satuan, **bukan** rupiah. |
| L2.E5.BELI_RP | Nilai pembelian per bahan (K-26) = jumlah dibeli × harga beli bulan itu; **bukan** nilai dipakai. |
| L2.E5.HARGA_RATA | Harga rata-rata tertimbang per bahan (K-27) = (saldo Rp lalu + pembelian Rp) ÷ (stok lalu + jumlah dibeli); **bukan** harga beli bulan itu. |
| L2.E5.SALDO_BAHAN | **Saldo** Rp persediaan per bahan (K-27) = lalu + pembelian − pemakaian. |
| L2.E5.ENERGI_T | Listrik dan air langsung per tipe (K-28), sesudah indeks inflasi; **termasuk** slot venue; **tidak** termasuk pool 4 dan 5. |
| L2.E5.POOL_LISTRIK_GERAK | Pool listrik, **hanya** bagian mengikuti kegiatan (K-29a) = tarif × jumlah jam alat kedua tipe × indeks inflasi; **tidak** termasuk bagian dasar dan energi langsung. |
| L2.E5.POOL_AIR_GERAK | Pool air dan utilitas, **hanya** bagian mengikuti kegiatan (K-29a) = tarif × jumlah pengunjung dan slot terjual × indeks inflasi; **tidak** termasuk bagian dasar dan energi langsung. |
| L2.E5.POOL_PEML_ALAT_GERAK | Pool pemeliharaan peralatan, **hanya** bagian mengikuti kegiatan (K-29a) = tarif × jumlah jam alat kedua tipe × indeks inflasi; **tidak** termasuk bagian dasar (perawatan preventif). |
| L2.E5.FAKTOR_SERAP | Faktor serap (K-31) = okupansi total ÷ okupansi normal, paling besar 1; satu angka untuk kedua tipe. |
| L2.E5.IDLE | Beban kapasitas menganggur (K-31) = bagian tetap sepuluh pool (bagian dasar) yang tidak terserap; **tidak** termasuk bagian mengikuti kegiatan, upah langsung, dan energi langsung. |
| L2.E5.OVH_T | Overhead per tipe (K-32) = alokasi (variabel + tetap terserap) sepuluh pool + bagian mengikuti kegiatan; **tidak** termasuk beban kapasitas menganggur, upah langsung, dan energi langsung. |
| L2.E5.HPP_T | Beban pokok per tipe (K-34) = bahan kimia + upah langsung + energi langsung + overhead; **tidak** termasuk beban kapasitas menganggur, komisi, dan beban pokok belanja. |
| L2.E5.HPP_Q | Beban pokok per lini belanja (K-34): **hanya** bahan makanan minuman dan stok merchandise yang dipakai; nol untuk wahana berbayar; **tidak** ada upah, energi, dan overhead. |
| L3.OPS55.TIKET_NETO | Harga tiket neto setelah komisi = (pendapatan neto **tiket** ketiga kanal, K-14, − **seluruh** komisi K-41, termasuk komisi atas venue dan belanja) ÷ pengunjung terjual ketiga kanal; pos memo. |
| L3.OPS55.BIAYA_TETAP_HARI | Biaya tetap per hari buka = jumlah bagian tetap sepuluh pool (K-30, **sebelum** faktor serap) ÷ hari jual kuota pengunjung (K-20); **tidak** termasuk upah langsung bulanan, beban penjualan, dan beban umum; pos memo. |
| L3.OPS55.MARGIN_PENGUNJUNG | Margin kontribusi per pengunjung = (pendapatan neto ketiga kanal, K-16, **termasuk** venue dan belanja, − bagian variabel beban pokok) ÷ pengunjung terjual. Bagian variabel beban pokok = pemakaian Rp ketiga bahan (K-27) + upah harian (K-52) + energi langsung kedua tipe (K-28) + bagian variabel pool (K-30) + bagian mengikuti kegiatan ketiga pool (K-29a). **Tidak** dikurangi komisi, upah bulanan LANGSUNG, dan promosi; pos memo. |
| L3.OPS55.PENGUNJUNG_IMPAS | Pengunjung impas per hari = biaya tetap per hari buka ÷ margin kontribusi per pengunjung (kedua pos di atas); pos memo. |

### O.2 Isi akun TB

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. TB dicatat **menurut sifat**: biaya SDM operasi dan penyusutan dicatat di akun SDM dan penyusutan, bukan di akun beban pokok, dan beban kapasitas menganggur dicatat lagi di akunnya sendiri walau isinya sudah ada di akun sifat. Nilai bahan yang dipakai dicatat di akun HPP dan mengurangi akun persediaan. Paket ini satu engine; tidak ada eliminasi.

Kontrol TB: (1) jumlah semua akun neraca = 0, dengan SALDO_LABA yang sudah memuat laba tahun berjalan; PPH25 dan PPN_MASUK termasuk akun neraca. (2) Jumlah semua akun laba rugi = − laba bersih kumulatif sejak Januari + saldo IDLE. IDLE satu-satunya akun reklasifikasi tanpa akun lawan: ia mencatat ulang bagian overhead tetap yang tidak terserap, yang biayanya sudah ada di akun SDM, penyusutan, dan K5_OPS_*.

| Akun | Isi (arus bulanan yang dijumlah) |
|---|---|
| PENJUALAN | pendapatan kotor tiket dan venue, semua kanal (K-10), **tanpa** belanja pengunjung dan pungutan; kredit |
| K5_PDPT_LAYANAN | pendapatan ketiga lini belanja pengunjung (K-15); kredit |
| POTONGAN | potongan (K-11); debit |
| KLAIM | kompensasi jam henti wahana (K-12); debit |
| ENERGI | energi langsung kedua tipe (K-28); listrik dan air fasilitas **tidak** di sini |
| K5_OPS_LISTRIK, K5_OPS_AIR, K5_OPS_PEML_ALAT | pool 4, 5, 6: bagian dasar + bagian mengikuti kegiatan (K-29a) |
| K5_OPS_PEML_BANG, K5_OPS_KEBERSIHAN, K5_OPS_MUTU, K5_OPS_ASURANSI | pool 7, 8, 9, 10 (K-29) |
| IDLE | beban kapasitas menganggur (K-31); hanya Februari yang berisi |
| VARIANS | nol |
| JUAL_KHUSUS | beban penjualan khusus engine (K-13), tanpa komisi |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | beban kelima kelompok (K-51, K-53 sampai K-55), bukan pembayarannya; GAJI_POKOK memuat gaji bulanan termasuk tunjangan dan lembur |
| UPAH_HARIAN | upah harian (K-52) |
| IMBALAN | beban imbalan kerja (K-57), tanpa pengukuran kembali |
| CKPN_BEBAN | beban (pemulihan) kerugian piutang (K-90); arus Februari kredit |
| KIRIM | nol (K-40) |
| KOMISI, PROMOSI, LISTING | K-41, K-42, K-43 |
| GA_UTIL_KANTOR, GA_KOMUNIKASI, GA_ATK, GA_PERJALANAN, GA_PROFESIONAL, GA_IZIN, GA_TI | beban umum tunai yang diisi (K-45); tujuh akun GA lain nol |
| JASA_MANAJEMEN | alokasi biaya bersama (K-45) |
| AMORT_PREPAID | K-65 |
| PENY, PENY_ROU | penyusutan aset tetap dan aset hak guna, semua tujuan (K-62, K-64) |
| BUNGA_BANK, BUNGA_SEWA | bunga kedua fasilitas (K-70, K-71); bunga sewa (K-64) |
| PDPT_BUNGA | input bulanan; kredit |
| LAIN_LAIN | input lain-lain (K-100) **dan** tiket hangus ketiga kanal (K-19); kredit |
| LABA_JUAL_ASET | laba (rugi) pelepasan aset tetap (K-63); di masukan ini laba di Maret, jadi **kredit** |
| PROVISI_BEBAN | K-67 |
| PAJAK_KINI, PAJAK_TANGGUHAN | K-83, K-85 (manfaat = kredit) |
| PPH_FINAL, SELISIH_KURS, DERIVATIF_LR, semua akun K17_* | nol |
| HPP | **hanya** pemakaian bahan dalam Rp (K-24, K-27): bahan makanan minuman + stok merchandise + bahan kimia kolam = pemakaian × harga rata-rata; debit; **tanpa** upah, energi, overhead, dan beban menganggur, walaupun nama akunnya beban pokok. Beban pokok selebihnya ada di akun ENERGI, K5_OPS_*, SDM, dan penyusutan. Pemeriksaan silang: isinya = saldo pembuka PERS_BAHAN + jumlah pembelian bahan (K-26) sejak Januari − saldo PERS_BAHAN akhir bulan itu. |
| KAPITALISASI_BUNGA | nol (K-17); pengurang beban bunga untuk bunga yang dikapitalisasi, kredit bila berisi; BUNGA_BANK tetap mencatat bunga penuh |
| PPN_MASUK, UTANG_PPN | nol (K-80 sampai K-82) |
| PPH25 | akun aset tanpa saldo sendiri: jumlah PPh 25 dibayar sejak Januari (tanpa PPh 29); debit |
| UTANG_PPH | − (utang PPh bertanda K-84 + saldo akun PPH25) |
| K5_UTANG_PUNGUT | − saldo utang pungutan ketiga kanal (K-19b). Pungutan **tidak** punya akun pendapatan maupun beban |
| K5_JAMINAN, UM_JUAL | − saldo deposit (K-19; nol); − saldo uang muka tiket dan venue (K-18; uang muka lapis umum nol) |
| K5_ASET_KONTRAK, PERS_BAHAN | saldo aset kontrak (K-19a); saldo ketiga bahan (K-27) |
| SALDO_LABA | − saldo laba akhir bulan (K-72); **sudah memuat** laba tahun berjalan dan dividen |
| akun neraca lain | saldo neraca pos itu (aset debit, liabilitas dan ekuitas kredit): KAS, PIUTANG (bruto), CKPN (kredit), PREPAID, ASET_TETAP, AKUM (kredit), ADP, ROU, ASET_PAJAK_TANGGUHAN (bertanda), UTANG_USAHA, UTANG_LAIN, AKRUAL, UTANG_GAJI, UTANG_BPJS, UTANG_THR, UTANG_BONUS, LIAB_IMBALAN, PROVISI, UTANG_BANK (kedua fasilitas), LIAB_SEWA, MODAL, AKUM_OCI |
| UM_BELI, PIUTANG_TALANGAN, KAS_DIBATASI_LAIN, DERIVATIF, UTANG_PPH_FINAL, K5_INSENTIF_TANGGUH, K5_ASET_SEWA_GL, K5_PROP_INV | nol |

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
