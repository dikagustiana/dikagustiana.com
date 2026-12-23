## O. Pos rincian, akun TB, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan (bukan kumulatif) menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan. Sel yang tidak punya isian (misalnya ruang pertemuan × OTA) bernilai nol.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.OPS48.KAMAR_TUTUP | Rata-rata unit tidak tersedia per tipe (K-20 langkah 1) = unit-hari out of order ÷ hari kalender; dalam unit, **bukan** unit-hari; **tidak** termasuk hari tutup ruang pertemuan. |
| L2.E5.KAP_BULAN | Kapasitas per tipe dalam malam atau sesi (K-20 langkah 4), **sudah** dikurangi unit tidak tersedia dan hari tutup; tidak dibatasi permintaan. |
| L2.E5.TERJUAL | Malam atau sesi terjual per tipe × kanal (K-21), sesudah pembatasan kapasitas pro rata; **termasuk** malam no-show; **tidak** termasuk permintaan ditolak. |
| L2.E5.DITOLAK | Permintaan ditolak per tipe × kanal (K-21) = permintaan − terjual. |
| L2.E5.OKUPANSI_TOTAL | Jumlah terjual kedua tipe ÷ jumlah kapasitas kedua tipe (K-21); **bukan** rata-rata okupansi per tipe dan **bukan** okupansi kamar saja. |
| L2.E5.PDPT_KOTOR | Pendapatan kotor kamar dan ruang per tipe × kanal (K-10), **sebelum** potongan; **tidak** termasuk layanan, pungutan, dan tagihan no-show. |
| L2.E5.DISKON | Potongan per tipe × kanal (K-11) = pendapatan kotor × persen potongan; dasarnya **tidak** termasuk layanan; angka positif (pengurang pendapatan). |
| L2.E5.PDPT_NETO | Pendapatan neto kapasitas per tipe × kanal (K-14) = kotor − potongan − klaim (nol); **tidak** termasuk layanan dan **tidak** dikurangi komisi. |
| L2.E5.VOL_LAYANAN | Volume layanan per lini × kanal (K-23), dalam cover, pax, atau transaksi; dihitung dari malam atau sesi **terjual**. |
| L2.E5.PDPT_LAYANAN | Pendapatan layanan per lini × kanal (K-15) = volume × tarif; **tanpa** potongan, pungutan, dan indeks. |
| L2.E5.PDPT_NETO_KANAL | Pendapatan neto per kanal (K-16) = pendapatan neto kapasitas kedua tipe + pendapatan ketiga layanan; **tidak** dikurangi komisi dan uang muka; **tidak** termasuk pungutan dan no-show ditagih. |
| L3.OPS48.MUKA_TERIMA | Uang muka **diterima** bulan itu per kanal (K-18) = porsi × pendapatan kotor kamar **dan** ruang pertemuan; **tidak** termasuk layanan dan deposit jaminan. |
| L2.E5.DIAKUI_MUKA | Uang muka yang **diperhitungkan** bulan itu per kanal (K-18), mulai bulan penerimaan; **bukan** tambahan pendapatan; **tidak** termasuk saldo pembuka. |
| L2.E5.SALDO_MUKA | **Saldo** uang muka per kanal (K-18) = lalu + diterima − diperhitungkan; **termasuk** saldo pembuka yang tidak bergerak; **tidak** termasuk deposit jaminan. |
| L3.OPS48.JAMINAN_TERIMA | Deposit jaminan **diterima** bulan itu per kanal (K-19) = porsi jaminan × pendapatan kotor **kamar**; **tidak** termasuk ruang pertemuan dan uang muka; arus, bukan saldo. |
| L3.OPS48.NOSHOW_TAGIH | No-show ditagih per kanal (K-19) = porsi no-show × porsi ditagih × pendapatan kotor **kamar**; masuk pendapatan lain-lain, **bukan** pendapatan bersih. |
| L2.E5.SALDO_DEPOSIT | **Saldo** deposit jaminan per kanal (K-19); **tidak** termasuk uang muka; sama dengan saldo pembuka di semua bulan. |
| L2.E5.PUNGUT | Pajak daerah **dan** service charge yang ditagih bulan itu per kanal (K-19b) = 15% × (kotor − potongan) kamar dan ruang; **tidak** termasuk pungutan atas layanan (tidak ada). |
| L2.E5.SALDO_PUNGUT | **Saldo** utang pungutan per kanal (K-19b) = lalu + ditagih − disetor; setoran = saldo bulan lalu, jadi saldonya sama dengan pungutan bulan itu. |
| L2.E5.ASET_KONTRAK | **Saldo** aset kontrak per kanal (K-19a) = pendapatan neto **kapasitas** × hari belum bernota ÷ hari kalender; **tidak** termasuk layanan dan pungutan; tidak menumpuk dari bulan lalu. |
| L2.E5.JAM_ORANG_T | Jam orang per tipe (K-23a) = terjual tipe × jam per shift ÷ unit per attendant; **termasuk** ruang pertemuan walaupun upahnya bulanan; **bukan** jam kerja tersedia. |
| L2.E5.JAM_MESIN_T | Jam alat per tipe (K-23a) = terjual tipe × jam alat per malam atau sesi. |
| L2.E5.UPAH_VARIABEL | Upah harian (K-52) = jam orang **kamar saja** × tarif jam × indeks upah; **tidak** termasuk gaji bulanan, lembur, THR, bonus, dan BPJS; engine tanpa biaya shift. |
| L2.E5.UPAH_T | Upah langsung per tipe (K-33) = **seluruh** biaya SDM kelompok LANGSUNG × porsi jam orang tipe; **termasuk** gaji, upah harian, THR, bonus, BPJS. |
| L2.E5.PAKAI_M | Pemakaian per bahan (K-24) dalam satuan, **bukan** rupiah. |
| L2.E5.BELI_RP | Nilai pembelian per bahan (K-26) = jumlah dibeli × harga beli bulan itu; **bukan** nilai dipakai. |
| L2.E5.HARGA_RATA | Harga rata-rata tertimbang per bahan (K-27) = (saldo Rp lalu + pembelian Rp) ÷ (stok lalu + jumlah dibeli); **bukan** harga beli bulan itu. |
| L2.E5.SALDO_BAHAN | **Saldo** Rp persediaan per bahan (K-27) = lalu + pembelian − pemakaian. |
| L2.E5.ENERGI_T | Listrik, air, dan gas kamar (K-28), sesudah indeks inflasi; nol untuk ruang pertemuan; **tidak** termasuk pool 4 dan 5 dan gas dapur. |
| L2.E5.ENERGI_Q | Gas dapur per lini layanan (K-28), sesudah indeks inflasi; nol untuk minibar dan laundry. |
| L2.E5.POOL_LISTRIK_GERAK | Pool listrik, **hanya** bagian mengikuti kegiatan (K-29a) = tarif × jumlah jam alat kedua tipe × indeks inflasi; **tidak** termasuk bagian dasar. |
| L2.E5.POOL_AIR_GERAK | Pool air dan utilitas, **hanya** bagian mengikuti kegiatan (K-29a) = tarif × jumlah malam dan sesi terjual × indeks inflasi; **tidak** termasuk bagian dasar. |
| L2.E5.POOL_PEML_ALAT_GERAK | Pool pemeliharaan peralatan, **hanya** bagian mengikuti kegiatan (K-29a) = tarif × jumlah jam alat kedua tipe × indeks inflasi; **tidak** termasuk bagian dasar dan suku cadang. |
| L2.E5.FAKTOR_SERAP | Faktor serap (K-31) = okupansi total ÷ okupansi normal, paling besar 1; satu angka untuk kedua tipe. |
| L2.E5.IDLE | Beban kapasitas menganggur (K-31) = bagian tetap sepuluh pool (bagian dasar) yang tidak terserap; **tidak** termasuk bagian mengikuti kegiatan, upah langsung, dan energi langsung. |
| L2.E5.OVH_T | Overhead per tipe (K-32) = alokasi (variabel + tetap terserap) sepuluh pool + bagian mengikuti kegiatan; **tidak** termasuk beban kapasitas menganggur, upah langsung, dan energi langsung. |
| L2.E5.HPP_T | Beban pokok per tipe (K-34) = bahan + upah langsung + energi langsung + overhead; **tidak** termasuk beban kapasitas menganggur, komisi, dan beban pokok layanan. |
| L2.E5.HPP_Q | Beban pokok per lini layanan (K-34): **hanya** bahan makanan dan minuman + gas dapur; **tidak** ada upah dan overhead. |
| L3.OPS48.ADR_BERSIH | Tarif rata-rata kamar setelah komisi = (pendapatan neto **kamar** ketiga kanal − **seluruh** komisi K-41, termasuk komisi atas layanan) ÷ malam kamar terjual ketiga kanal; pos memo. |
| L3.OPS48.BIAYA_OPS_KAMAR | Biaya operasi per kamar tersedia = (beban pokok kedua tipe + ketiga lini layanan + beban kapasitas menganggur + **seluruh komisi**) ÷ kapasitas **kamar** (malam, K-20); **tidak** termasuk beban penjualan lain dan beban umum; pos memo. |

### O.2 Isi akun TB

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. TB dicatat **menurut sifat**: biaya SDM operasi, penyusutan, energi langsung, dan pool overhead tunai dicatat di akunnya masing-masing, bukan di akun `HPP`. Akun `HPP` **hanya** memuat nilai bahan yang dipakai (amenities dan linen, suku cadang perbaikan, serta bahan makanan dan minuman); jadi saldonya bukan beban pokok penjualan di laporan (K-37). Paket ini satu engine; tidak ada eliminasi.

Hubungan kontrol yang berlaku setiap akhir bulan:
- Jumlah semua akun neraca = nol (`SALDO_LABA` sudah memuat laba tahun berjalan dan dividen).
- Jumlah semua akun laba rugi = − laba bersih kumulatif sejak Januari + saldo akun `IDLE`. `IDLE` adalah satu-satunya akun reklasifikasi yang bernilai di paket ini: isinya bagian biaya tetap yang sudah tercatat di akun SDM, penyusutan, dan pool, dicatat sekali lagi tanpa akun lawan.
- Saldo akun `HPP` = saldo pembuka persediaan bahan + nilai pembelian bahan sejak Januari (K-26) − saldo `PERS_BAHAN` akhir bulan itu.

| Akun | Isi (arus bulanan yang dijumlah) |
|---|---|
| PENJUALAN | pendapatan kotor kamar dan ruang pertemuan, semua kanal (K-10), **tanpa** layanan dan pungutan; kredit |
| K5_PDPT_LAYANAN | pendapatan ketiga lini layanan (K-15); kredit |
| POTONGAN | potongan (K-11); debit |
| KLAIM | nol (K-12) |
| ENERGI | energi langsung kamar **+** gas restoran dan banquet (K-28) |
| K5_OPS_LISTRIK, K5_OPS_AIR, K5_OPS_PEML_ALAT | pool 4, 5, 6: bagian dasar + bagian mengikuti kegiatan (K-29a) |
| K5_OPS_PEML_BANG, K5_OPS_KEBERSIHAN, K5_OPS_MUTU, K5_OPS_ASURANSI | pool 7, 8, 9, 10 (K-29) |
| IDLE | beban kapasitas menganggur (K-31); hanya Februari yang berisi arus, jadi saldo Maret sama dengan saldo Februari; debit. Akun reklasifikasi: isinya sudah ada di akun SDM, penyusutan, dan pool |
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
| BUNGA_BANK, BUNGA_SEWA | bunga kedua fasilitas (K-70, K-71); bunga sewa (K-64); BUNGA_BANK **bruto**, sebelum bunga dikapitalisasi |
| PDPT_BUNGA | input bulanan; kredit |
| LAIN_LAIN | input lain-lain (K-100) **dan** no-show ditagih dari deposit, ketiga kanal (K-19); kredit |
| LABA_JUAL_ASET | laba (rugi) pelepasan aset tetap (K-63); di masukan ini rugi, jadi **debit** 2,5 juta di Maret |
| PROVISI_BEBAN | K-67 |
| PAJAK_KINI, PAJAK_TANGGUHAN | K-83, K-85 (manfaat = kredit) |
| PPH_FINAL, SELISIH_KURS, DERIVATIF_LR, semua akun K17_* | nol |
| HPP | nilai bahan yang dipakai (K-24, K-27): biaya bahan tipe kamar (amenities dan linen + suku cadang perbaikan) + biaya bahan restoran dan banquet (bahan makanan dan minuman), masing-masing pemakaian satuan × harga rata-rata tertimbang bulan itu; debit. **Tidak** termasuk upah langsung, energi langsung, overhead, dan beban kapasitas menganggur, yang ada di akun ENERGI, K5_OPS_*, SDM, penyusutan, dan IDLE |
| KAPITALISASI_BUNGA | pengurang beban bunga: bunga pinjaman yang dikapitalisasi ke hak konsesi; bersaldo kredit (negatif) bila ada. Nol di paket ini (K-17) |
| PPN_MASUK, UTANG_PPN | nol (K-80 sampai K-82) |
| PPH25 | akun aset tanpa saldo sendiri: jumlah PPh 25 dibayar sejak Januari (tanpa PPh 29); debit |
| UTANG_PPH | − (utang PPh bertanda K-84 + saldo akun PPH25) |
| K5_UTANG_PUNGUT | − saldo utang pungutan ketiga kanal (K-19b). Pungutan **tidak** punya akun pendapatan maupun beban |
| K5_JAMINAN, UM_JUAL | − saldo deposit jaminan (K-19); − saldo uang muka tamu (K-18; uang muka lapis umum nol) |
| K5_ASET_KONTRAK, PERS_BAHAN | saldo aset kontrak (K-19a); saldo ketiga bahan (K-27) |
| SALDO_LABA | − saldo laba akhir bulan (K-72); **sudah memuat** laba tahun berjalan dan dividen |
| akun neraca lain | saldo neraca pos itu (aset debit, liabilitas dan ekuitas kredit): KAS, PIUTANG (bruto), CKPN (kredit), PREPAID, ASET_TETAP, AKUM (kredit), ADP, ROU, ASET_PAJAK_TANGGUHAN (bertanda), UTANG_USAHA, UTANG_LAIN, AKRUAL, UTANG_GAJI, UTANG_BPJS, UTANG_THR, UTANG_BONUS, LIAB_IMBALAN, PROVISI, UTANG_BANK (kedua fasilitas), LIAB_SEWA, MODAL, AKUM_OCI |
| UM_BELI, PIUTANG_TALANGAN, KAS_DIBATASI_LAIN, DERIVATIF, UTANG_PPH_FINAL, K5_INSENTIF_TANGGUH, K5_ASET_SEWA_GL, K5_PROP_INV | nol |

### O.3 Pos memo yang tidak memengaruhi laporan

Pos berikut adalah memo, rasio, cek, atau penjumlah ulang. Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo engine:** tarif neto, pendapatan, biaya, dan margin per malam atau sesi (tersedia dan terjual) per tipe; porsi permintaan ditolak; bagian variabel beban pokok; kebutuhan operator dan jam orang tersedia; cek kapasitas, jam orang, uang muka, deposit, mutasi bahan, dan alokasi. Margin per tipe tidak memuat pendapatan layanan.

**Memo lapis khusus:** porsi kamar-malam out of order; bauran kanal; okupansi per tipe dan utilisasi ruang; pendapatan per kamar tersedia (pendapatan neto kamar ÷ kapasitas kamar); biaya kamar per kamar terjual (amenities + upah langsung kamar, ÷ malam kamar terjual); pemakaian bahan teoritis; food cost (bahan ÷ pendapatan restoran dan banquet) dan margin makanan dan minuman per kamar tersedia (keduanya tanpa gas); energi per kamar tersedia (tanpa gas dapur); laba operasi per kamar tersedia (pendapatan neto ketiga kanal ÷ kapasitas kamar − biaya operasi per kamar tersedia); biaya tetap per kamar tersedia; dan penjumlah ulang pendapatan kamar, pendapatan makanan dan minuman (termasuk sewa ruang pertemuan), pendapatan lain (minibar dan laundry + no-show ditagih, jadi mencampur pendapatan bersih dan pendapatan lain-lain), uang muka tamu (uang muka + deposit), piutang city ledger (OTA + korporat), beban pokok makanan dan minuman, amenities dan komisi, energi dan pemeliharaan, serta utang pungutan.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai: hari out of order menurut front office, kamar terisi menurut housekeeping, tarif rata-rata menurut night audit, dan pemakaian bahan menurut opname.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL, L1.16.MAP_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L3.OPS48.HARI_OOO_FO, L3.OPS48.KAMAR_TERISI_HK, L3.OPS48.ADR_AUDIT, L3.OPS48.BAHAN_OPNAME, dan pembanding beban pokok di K-36.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota). Lingkup `E5` mengisi dimensi engine dan menggantikan daftar di catatan baris DIMENSI lapis khusus.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| tipe `t` | E5 | `kamar hotel`, `ruang pertemuan`; atribut `L2.E5.BASIS_UPAH` = `JAM`, `BULANAN` | K-20 sampai K-34 |
| kanal `c` | E5 | `kanal langsung`, `kanal OTA`, `kanal korporat` | dipakai bersama lapis umum; K-10 sampai K-19b, K-41, K-43, K-80, K-90 |
| lini layanan `q` | E5 | `restoran`, `banquet`, `minibar dan laundry` | K-15, K-23 |
| bahan `m` | E5 | `amenities dan linen`, `bahan makanan dan minuman`, `suku cadang perbaikan` | K-24 sampai K-27 |
| energi `j` | E5 | `listrik`, `air`, `gas` | K-28 |
| pool `g` | E5 | `SDM tidak langsung`, `staf operasi`, `penyusutan aset operasi`, `listrik fasilitas`, `air dan utilitas`, `pemeliharaan peralatan`, `pemeliharaan bangunan`, `kebersihan dan keamanan`, `keselamatan dan mutu`, `asuransi operasi` (**wajib sepuluh, berurutan** seperti tabel K-29) | K-29 sampai K-32 |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | K-50; dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | `bangunan hotel`, `mesin dan instalasi gedung`, `renovasi kamar` (ketiganya `PABRIK`; yang terakhir belanja Jan dan Feb, siap Maret), `kendaraan operasional` (`JUAL`; dilepas Maret), `peralatan kantor` (`UMUM`); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `kendaraan antar jemput sewa`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E5.UNIT_TIPE, L2.E5.KANAL, L2.E5.LAYANAN, L2.E5.BAHAN, L2.E5.JENIS_ENERGI, L2.E5.POOL (lewat `anggota.csv` lingkup E5); L3.OPS48.UNIT_TIPE, L3.OPS48.KANAL, L3.OPS48.LAYANAN, L3.OPS48.BAHAN, L3.OPS48.JENIS_ENERGI (catatannya diganti `anggota.csv`).
Input (daftar anggota lapis umum): L1.10.DEPT, L1.10.TUJUAN, L1.18.ENTITAS.

Hal yang berlaku untuk tabel di atas:
- Nama kedua tipe, ketiga lini layanan, ketiga bahan, ketiga energi, `kanal OTA`, dan `kanal korporat` dirujuk langsung oleh lapis khusus, jadi harus persis.
- Urutan pool menentukan isi dan basis alokasinya (K-29).
- Isian teks lain: status `BP`; basis upah; tujuan aset, tanggal perolehan, bulan siap, dan bulan lepas (`YYYY-MM`); mulai sewa. Basis upah, tujuan aset, tujuan sewa, dan jenis fasilitas tertulis di `anggota.csv` **dan** `isian.csv` dengan nilai yang sama.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol): jumlah permintaan dan kapasitas per tipe (K-21), unit per attendant (K-23a), stok lalu + jumlah dibeli (K-27), jumlah jam alat serta jumlah malam dan sesi terjual (K-29a), jumlah basis tiap pool (K-32), dan pembagi semua memo. Pada masukan ini semuanya tidak nol.

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan): okupansi normal (K-31), jumlah jam orang kedua tipe (K-33), hari kalender, umur aset, dan masa sewa (K-62, K-64). Pada masukan ini semuanya tidak nol. Masa uang muka wajib diisi pada kanal dan bulan yang ada penerimaan (K-18); masa OTA kosong, tetapi penerimaannya nol sehingga bagian yang diperhitungkan nol.
