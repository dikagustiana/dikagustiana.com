## O. Pos rincian, akun TB, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan (bukan kumulatif) menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan. Sel yang tidak punya isian bernilai nol. Pos "per hari rig" semuanya dibagi dengan jumlah hari rig terjual kedua kelas dan ketiga kode tagih (139, 83, 151), bukan hari operasi saja.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.OPS58.POTONGAN_HENTI_PCT | Porsi jam henti kontraktor kelas rig itu, ditulis **sama untuk ketiga kode tagih** (juga siaga dan pindah); pecahan, **bukan** rupiah. Yang dipakai menghitung potongan hanya sel kode operasi (K-11). |
| L3.OPS58.TARIF_LAYANAN_NETO | Tarif layanan per lini × kode tagih = tarif kontrak × (1 − porsi ditolak) (K-15); **sebelum** skenario harga; tanpa PPN; nol bila tarif kontraknya kosong. |
| L2.E5.KAP_BULAN | Kapasitas per kelas rig dalam hari rig (K-20), **sudah** dikurangi rig dalam perawatan besar dan hari henti inspeksi; tidak dibatasi permintaan; **tidak** dikurangi jam henti kontraktor. |
| L2.E5.TERJUAL | Hari rig terjual per kelas × kode tagih (K-21), sesudah pembatasan kapasitas pro rata; **tidak** termasuk permintaan ditolak. |
| L2.E5.DITOLAK | Permintaan ditolak per kelas × kode tagih (K-21) = permintaan − terjual. |
| L2.E5.OKUPANSI_TOTAL | Jumlah terjual kedua kelas ÷ jumlah kapasitas kedua kelas (K-21); **termasuk** hari siaga dan pindah; **bukan** rata-rata utilisasi per kelas. |
| L2.E5.PDPT_KOTOR | Pendapatan kotor tarif harian per kelas × kode tagih (K-10); **termasuk** hari pindah penuh; **tidak** termasuk layanan; **sebelum** potongan dan sengketa. |
| L2.E5.DISKON | Potongan henti per kelas × kode tagih (K-11) = pendapatan kotor kode operasi × porsi jam henti; nol untuk siaga dan pindah; angka positif (pengurang pendapatan). |
| L2.E5.KLAIM | Tagihan disengketakan per kelas × kode tagih (K-12) = (kotor − potongan) × porsi disengketakan; **tidak** termasuk layanan yang ditolak operator; angka positif (pengurang pendapatan). |
| L2.E5.PDPT_NETO | Pendapatan neto kapasitas per kelas × kode tagih (K-14) = kotor − potongan − disengketakan; **tidak** termasuk layanan. |
| L2.E5.VOL_LAYANAN | Volume layanan per lini × kode tagih (K-23), dari hari rig **terjual**; **termasuk** sel yang tidak punya tarif. |
| L2.E5.PDPT_LAYANAN | Pendapatan layanan per lini × kode tagih (K-15), **sudah** dikurangi layanan ditolak; **tidak** ada potongan henti, sengketa, dan indeks. |
| L2.E5.PDPT_NETO_KANAL | Pendapatan neto per kode tagih (K-16) = pendapatan neto kapasitas kedua kelas + pendapatan ketiga lini layanan; **tidak** disesuaikan dengan mobilisasi di muka. |
| L3.OPS58.MOBILISASI_DITERIMA | Mobilisasi **diterima** di muka bulan itu per kode tagih (K-18) = porsi × pendapatan kotor kedua kelas; nol kecuali kode pindah; **bukan** tambahan pendapatan; **tidak** termasuk lini mobilisasi diamortisasi. |
| L2.E5.DIAKUI_MUKA | Mobilisasi di muka yang **diperhitungkan** bulan itu per kode tagih (K-18), mulai bulan penerimaan; **bukan** tambahan pendapatan; **tidak** termasuk saldo pembuka. |
| L2.E5.SALDO_MUKA | **Saldo** mobilisasi di muka per kode tagih (K-18) = lalu + diterima − diperhitungkan; **termasuk** saldo pembuka yang tidak bergerak. |
| L2.E5.ASET_KONTRAK | **Saldo** aset kontrak per kode tagih (K-19a) = pendapatan neto **kapasitas** × hari belum bernota ÷ hari kalender; **tidak** termasuk layanan; tanpa PPN; tidak menumpuk dari bulan lalu. |
| L2.E5.JAM_ORANG_T | Jam orang per kelas rig (K-23a) = terjual ketiga kode tagih × jam crew per hari rig; **bukan** jam kerja tersedia dan **bukan** dasar pembayaran upah. |
| L2.E5.JAM_MESIN_T | Jam alat per kelas rig (K-23a) = terjual ketiga kode tagih × jam operasi rig per hari rig; **tidak** dikurangi jam henti. |
| L2.E5.UPAH_T | Upah langsung per kelas rig (K-33) = **seluruh** biaya SDM kelompok LANGSUNG × porsi jam orang kelas; **termasuk** gaji, lembur, THR, bonus, BPJS. |
| L2.E5.PAKAI_M | Pemakaian per bahan (K-24) dalam satuan, **bukan** rupiah; jasa sub-kontrak **termasuk** volume kode siaga dan pindah. |
| L2.E5.BELI_RP | Nilai pembelian per bahan (K-26) = jumlah dibeli × harga beli bulan itu dalam rupiah; tanpa PPN; **bukan** nilai dipakai. |
| L2.E5.HARGA_RATA | Harga rata-rata tertimbang per bahan (K-27) dalam rupiah, juga untuk mata bor; **bukan** harga beli bulan itu. |
| L2.E5.SALDO_BAHAN | **Saldo** Rp persediaan per bahan (K-27) = lalu + pembelian − pemakaian; nol untuk jasa sub-kontrak. |
| L2.E5.POOL_LISTRIK_GERAK | Pool listrik, **hanya** bagian mengikuti kegiatan (K-29a) = tarif × jumlah jam alat kedua kelas × indeks inflasi; **tidak** termasuk bagian dasar. |
| L2.E5.POOL_AIR_GERAK | Pool air dan utilitas, **hanya** bagian mengikuti kegiatan (K-29a) = tarif × jumlah hari rig terjual × indeks inflasi; **tidak** termasuk bagian dasar. |
| L2.E5.POOL_PEML_ALAT_GERAK | Pool pemeliharaan peralatan, **hanya** bagian mengikuti kegiatan (K-29a) = tarif × jumlah jam alat kedua kelas × indeks inflasi; **tidak** termasuk perawatan rutin dasar dan suku cadang. |
| L2.E5.FAKTOR_SERAP | Faktor serap (K-31) = utilisasi total ÷ utilisasi normal, paling besar 1; satu angka untuk kedua kelas. |
| L2.E5.IDLE | Beban kapasitas menganggur (K-31) = **seluruh** pool 7 dan pool 8 + bagian tetap delapan pool lain yang tidak terserap; **tidak** termasuk bagian mengikuti kegiatan dan upah langsung. |
| L2.E5.OVH_T | Overhead per kelas rig (K-32) = alokasi (variabel + tetap terserap) delapan pool + bagian mengikuti kegiatan; **tidak** termasuk biaya mobilisasi (pool 7), akomodasi crew (pool 8), beban kapasitas menganggur, dan upah langsung. |
| L2.E5.HPP_T | Beban pokok per kelas rig (K-34) = empat bahan + upah langsung + overhead; **tidak** termasuk jasa sub-kontrak dan beban kapasitas menganggur. |
| L2.E5.HPP_Q | Beban pokok per lini layanan (K-34): **hanya** jasa sub-kontrak yang dipakai; nol untuk dua lini lain; **tidak** ada upah dan overhead. |
| L3.OPS58.F_KLAIM_DITOLAK | Nilai layanan yang ditolak operator = jumlah atas lini dan kode tagih dari volume layanan × tarif **kontrak** × porsi ditolak; **tanpa** faktor skenario harga; sudah tercermin di pendapatan layanan, jadi **tidak** dikurangkan lagi; pos memo. |
| L3.OPS58.KETERSEDIAAN_TEKNIS | Per kelas rig = 1 − hari henti inspeksi ÷ hari kalender; **tidak** memperhitungkan rig dalam perawatan besar dan jam henti kontraktor; pos memo. |
| L3.OPS58.BACKLOG | Jumlah atas kelas rig dari hari kontrak tersisa × tarif **operasi** kelas itu; **tidak** dikurangi hari terjual bulan itu; pos memo. |
| L3.OPS58.LABA_KOTOR_PER_HARI | (Pendapatan bersih − beban pokok penjualan laporan, K-37, **termasuk** beban kapasitas menganggur) ÷ hari rig terjual; pos memo. |
| L3.OPS58.CREW_PER_HARI_RIG | Upah langsung kedua kelas (K-33) ÷ hari rig terjual; upah harian yang ditambahkan di atasnya nol; **tidak** termasuk SDM tidak langsung dan staf operasi; pos memo. |
| L3.OPS58.PERAWATAN_PER_HARI_RIG | (Pool 6, bagian dasar **dan** bagian mengikuti kegiatan, **sebelum** faktor serap, + nilai suku cadang yang dipakai kedua kelas) ÷ hari rig terjual; **tidak** termasuk perawatan besar yang dikapitalisasi; pos memo. |
| L3.OPS58.BAHAN_PER_HARI_RIG | Nilai BBM, lumpur, dan mata bor yang dipakai (K-27) ÷ hari rig terjual; **tidak** termasuk suku cadang dan jasa sub-kontrak; pos memo. |
| L3.OPS58.POTONGAN_PCT_PDPT | (Potongan henti + tagihan disengketakan, semua sel) ÷ pendapatan kotor tarif harian; pembagi dan pembilang **tidak** memuat layanan; pos memo. |

### O.2 Isi akun TB

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. TB dicatat **menurut sifat**: biaya SDM operasi dan penyusutan dicatat di akun SDM dan penyusutan, bukan di akun beban pokok. Satu-satunya biaya yang lewat akun HPP adalah nilai bahan yang dipakai (K-27); nilai yang sama mengurangi akun persediaan. Beban kapasitas menganggur dicatat lagi di akunnya sendiri (IDLE) walau isinya sudah ada di akun sifat, tanpa akun lawan. Paket ini satu engine; tidak ada eliminasi.

Hubungan yang berlaku di TB setiap akhir bulan:
- jumlah semua akun neraca = nol (SALDO_LABA sudah memuat laba tahun berjalan);
- jumlah semua akun laba rugi, termasuk akun pajak = − laba bersih kumulatif sejak Januari (K-100) + saldo akun IDLE. IDLE adalah satu-satunya akun reklasifikasi di paket ini: ia mencatat ulang biaya yang sudah ada di akun sifat.

| Akun | Isi (arus bulanan yang dijumlah) |
|---|---|
| PENJUALAN | pendapatan kotor tarif harian, kedua kelas rig dan ketiga kode tagih (K-10), termasuk hari pindah, **tanpa** layanan; kredit |
| K5_PDPT_LAYANAN | pendapatan ketiga lini layanan (K-15), sudah neto dari layanan ditolak; kredit |
| POTONGAN | potongan henti kontraktor (K-11); debit |
| KLAIM | tagihan disengketakan (K-12); debit. Layanan ditolak operator **tidak** di sini |
| ENERGI | nol (K-28); BBM ada di persediaan lalu di HPP saat dipakai, listrik di K5_OPS_LISTRIK |
| K5_OPS_LISTRIK, K5_OPS_AIR, K5_OPS_PEML_ALAT | pool 4, 5, 6: bagian dasar + bagian mengikuti kegiatan (K-29a) |
| K5_OPS_PEML_BANG, K5_OPS_KEBERSIHAN, K5_OPS_MUTU, K5_OPS_ASURANSI | pool 7 (biaya mobilisasi), 8 (akomodasi crew dan keamanan), 9 (inspeksi), 10 (asuransi rig) (K-29) |
| IDLE | beban kapasitas menganggur (K-31); berisi di **ketiga** bulan. Pool 7 dan 8 jadi tercatat dua kali di TB: di akun sifatnya dan di sini |
| VARIANS | nol |
| JUAL_KHUSUS | beban penjualan khusus engine (K-13) |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | beban kelima kelompok (K-51, K-53 sampai K-55), bukan pembayarannya; GAJI_POKOK memuat gaji bulanan termasuk tunjangan dan lembur |
| UPAH_HARIAN | nol (K-52) |
| IMBALAN | beban imbalan kerja (K-57), tanpa pengukuran kembali |
| CKPN_BEBAN | beban (pemulihan) kerugian piutang (K-90); arus Februari kredit |
| KIRIM | nol (K-40) |
| KOMISI, PROMOSI, LISTING | nol (K-41); K-42; K-43 |
| GA_SEWA_KANTOR, GA_UTIL_KANTOR, GA_KOMUNIKASI, GA_ATK, GA_PERJALANAN, GA_PROFESIONAL, GA_IZIN, GA_TI | beban umum tunai yang diisi (K-45); enam akun GA lain nol |
| JASA_MANAJEMEN | alokasi biaya bersama (K-45) |
| AMORT_PREPAID | K-65 |
| PENY, PENY_ROU | penyusutan aset tetap dan aset hak guna, semua tujuan (K-62, K-64) |
| BUNGA_BANK, BUNGA_SEWA | bunga kedua fasilitas (K-70, K-71); bunga sewa (K-64) |
| PDPT_BUNGA | input bulanan; kredit |
| LAIN_LAIN | input lain-lain (K-100); kredit |
| LABA_JUAL_ASET | laba (rugi) pelepasan aset tetap (K-63); di masukan ini laba di Maret, jadi **kredit** |
| PROVISI_BEBAN | K-67 |
| PAJAK_KINI, PAJAK_TANGGUHAN | K-83 (arus Februari kredit), K-85 (manfaat = kredit) |
| PPH_FINAL, SELISIH_KURS, DERIVATIF_LR, semua akun K17_* | nol |
| HPP | nilai pemakaian **kelima** bahan pada harga rata-rata (K-24, K-27): BBM, lumpur, mata bor, dan suku cadang kedua kelas rig + jasa sub-kontrak lini layanan, termasuk volume hari siaga dan pindah; debit. Sama dengan jumlah pembelian kelima bahan (K-26) dikurangi kenaikan saldo persediaannya. **Tidak** memuat upah, overhead, dan beban kapasitas menganggur, jadi **bukan** beban pokok penjualan laporan (K-37); biaya itu ada di akun K5_OPS_*, SDM, dan penyusutan |
| KAPITALISASI_BUNGA | pengurang beban bunga: bunga pinjaman yang dikapitalisasi ke hak konsesi (K-17); bila berisi, kredit (ditulis negatif). **Nol** di paket ini, jadi BUNGA_BANK adalah seluruh bunga pinjaman |
| PPN_MASUK | akun aset tanpa saldo sendiri: jumlah PPN masukan (K-81) sejak Januari; debit |
| UTANG_PPN | − (saldo PPN bertanda K-82 + saldo akun PPN_MASUK) |
| PPH25 | akun aset tanpa saldo sendiri: jumlah PPh 25 dibayar sejak Januari (tanpa PPh 29); debit |
| UTANG_PPH | − (utang PPh bertanda K-84 + saldo akun PPH25) |
| K5_UTANG_PUNGUT, K5_JAMINAN | nol (K-17, K-19) |
| UM_JUAL | − saldo mobilisasi diterima di muka (K-18; uang muka lapis umum nol) |
| K5_ASET_KONTRAK, PERS_BAHAN | saldo aset kontrak (K-19a); saldo kelima bahan (K-27) |
| SALDO_LABA | − saldo laba akhir bulan (K-72); **sudah memuat** laba tahun berjalan dan dividen |
| akun neraca lain | saldo neraca pos itu (aset debit, liabilitas dan ekuitas kredit): KAS, PIUTANG (bruto), CKPN (kredit), PREPAID, ASET_TETAP, AKUM (kredit), ADP, ROU, ASET_PAJAK_TANGGUHAN (bertanda), UTANG_USAHA, UTANG_LAIN, AKRUAL, UTANG_GAJI, UTANG_BPJS, UTANG_THR, UTANG_BONUS, LIAB_IMBALAN, PROVISI, UTANG_BANK (kedua fasilitas), LIAB_SEWA, MODAL, AKUM_OCI |
| UM_BELI, PIUTANG_TALANGAN, KAS_DIBATASI_LAIN, DERIVATIF, UTANG_PPH_FINAL, K5_INSENTIF_TANGGUH, K5_ASET_SEWA_GL, K5_PROP_INV | nol |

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
