## O. Pos rincian, akun TB, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos dihitung per bulan (bukan kumulatif). Semua angka positif kecuali disebut. Pos berdimensi dihitung untuk setiap anggota engine itu; sel tanpa isian bernilai nol.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L2.E1.VOL_JUAL_BP | Unit terjual ritel per produk × kanal (K-201), sesudah tingkat pemenuhan; **sebelum** retur; pesanan tak terpenuhi **tidak** termasuk. |
| L2.E1.PDPT_KOTOR | Pendapatan kotor ritel per produk × kanal (K-201); **sebelum** potongan, promo, dan retur. |
| L2.E1.RETUR | Nilai retur per produk × kanal (K-203), dari pendapatan sesudah potongan dan promo; **bukan** biaya barang rusak. |
| L2.E1.PDPT_NETO | Pendapatan neto ritel per produk × kanal (K-204); **tidak** termasuk jasa pemenuhan dan **tidak** dikurangi biaya saluran. |
| L2.E1.BIAYA_KIRIM | Biaya pengiriman per kanal (K-207) = BBM + perawatan + biaya trip lain + kurir; **tidak** termasuk biaya saluran, beban khusus, dan gaji awak. |
| L2.E1.BELI_UNIT | Unit **dibeli** per produk (K-215 butir 4), termasuk yang diklaim saat terima; **bukan** unit layak masuk stok. |
| L2.E1.BELI_RP | Nilai pembelian **bruto** per produk (K-216); **sebelum** rabat, klaim, dan kompensasi; termasuk ongkos masuk, penanganan, dan bea; tanpa PPN. |
| L2.E1.HPP_UNIT | Biaya rata-rata tertimbang per unit (K-218), **sesudah** dikurangi klaim terima, rabat, dan kompensasi; **tidak** memuat biaya gudang. |
| L2.E1.HPP_BARANG | Beban pokok barang terjual per produk (K-218) = (terjual − seluruh retur) × biaya rata-rata; **tidak** termasuk barang rusak, susut, penghapusan, dan biaya gudang. |
| L2.E1.SALDO_DAGANG | **Saldo** persediaan Rp per produk (K-218), **sebelum** penyisihan. |
| L2.E1.PENYISIHAN_SALDO | **Saldo** penyisihan per produk (K-219), angka positif; **bukan** beban bulan itu. |
| L2.E1.KLAIM_TERHITUNG | Klaim, insentif, kompensasi, **dan** rabat terhitung per pemasok (K-221); **sebelum** dikurangi yang ditolak. |
| L2.E1.PIUTANG_PRINSIPAL | **Saldo** piutang klaim dan rabat per pemasok (K-221), **sesudah** dikurangi yang ditolak; tanpa PPN; tidak termasuk uang muka. |
| L2.E1.JAM_ORANG | Jam orang **dibutuhkan** per aktivitas (K-212), semua basis upah; **bukan** jam tersedia. |
| L2.E1.UTILISASI | Utilisasi per aktivitas (K-212), terbesar dari tiga rasio; pecahan; **bukan** faktor serap dan tidak memuat ruang simpan. |
| L2.E1.UPAH_VARIABEL | Upah harian dan borongan **E1 saja** (K-52 butir pertama), sesudah indeks upah; **tidak** termasuk tenaga lepas E12, gaji bulanan, THR, bonus, dan BPJS; engine tanpa biaya shift; **sebelum** dikalikan porsi biaya bersama. |
| L2.E1.FAKTOR_SERAP | Faktor serap E1 (K-234), paling besar 1. |
| L2.E1.IDLE | Beban kapasitas menganggur **E1 saja** (K-234); tidak termasuk bagian pool mengikuti kegiatan dan upah langsung. |
| L2.E1.OVH_PRODUK | Biaya gudang per produk (K-235 butir 2): alokasi sepuluh pool + bagian mengikuti kegiatan; **tidak** termasuk upah layan langsung dan beban menganggur. |
| L2.E1.BIAYA_LAYAN | Biaya gudang dan layan per produk (K-235 butir 3) = pos di atas + upah layan langsung; **tidak** termasuk beban menganggur. |
| L2.E12.GTV | NTB per kanal (K-11), kedua peran; sebelum refund dan promo; tidak termasuk biaya layanan. |
| L2.E12.KOMISI_BATAL | Komisi batal per kanal (K-14); **bukan** nilai refund; nol di kanal iklan. |
| L2.E12.PENGURANG_PROMO | Pengurang pendapatan per kanal (K-15a butir 6); di sini insentif penjual; **tidak** termasuk voucher pembeli dan poin. |
| L2.E12.BEBAN_PROMO | Beban promo per kanal (K-15a butir 7); di sini voucher pembeli + poin diterbitkan; **tidak** termasuk insentif penjual dan beban khusus E12. |
| L2.E12.PDPT_NETO | Pendapatan neto per kanal (K-16), **sebelum** eliminasi penjualan internal; termasuk poin kedaluwarsa. |
| L2.E12.TAGIH_KREDIT | Tagihan kredit per kanal (K-20); nilai transaksi penuh sesudah refund, termasuk biaya layanan; tanpa PPN; **sebelum** eliminasi internal; **bukan** saldo piutang. |
| L2.E12.IF_DASAR_PPN | Dasar PPN keluaran per kanal E12 (K-80), **sebelum** dikalikan tarif; iklan **sesudah** eliminasi internal; **tidak** dikurangi pengurang pendapatan. |
| L2.E12.LIAB_POIN | **Saldo** liabilitas poin per kanal (K-15). |
| L2.E12.DANA_TITIPAN | **Saldo** dana titipan per kanal (K-22), bagian tunai saja; tidak termasuk utang atas penjualan kredit. |
| L2.E12.UTANG_PEMASOK | **Saldo** utang kepada penjual atas penjualan kredit per kanal (K-23); tidak termasuk dana titipan. |
| L2.E12.KAS_DIBATASI_E | **Saldo** kas dibatasi per kanal (K-24); tidak termasuk dompet dan kas operasi. |
| L2.E12.UM_PELANGGAN | **Saldo** iklan prabayar (K-26), dari NTB prinsipal bulan **berikut** yang **tidak dijual kredit**; tanpa PPN; tidak dikurangi porsi internal. |
| L2.E12.BIAYA_TUR | Biaya penayangan iklan per kanal (K-29), kedua komponen, dari satuan tayang **sesudah** pembatalan, sesudah indeks inflasi; tidak termasuk biaya pihak ketiga. |
| L2.E12.UTANG_BIAYA | **Saldo** utang biaya langsung per kanal (K-29c), **termasuk** PPN. |
| L2.E12.UPAH_VARIABEL | Upah tenaga lepas harian **E12 saja** (K-52 butir kedua), sesudah indeks upah; **sebelum** dikalikan porsi biaya bersama. |
| L2.E12.FAKTOR_SERAP | Faktor serap E12 (K-34), paling besar 1. |
| L2.E12.IDLE | Beban kapasitas menganggur **E12 saja** (K-34). |
| L2.E12.OVH_KANAL | Overhead per kanal (K-35): alokasi sembilan pool + bagian mengikuti kegiatan; **tidak** termasuk upah layanan dan beban menganggur. |
| L2.E12.BIAYA_LANGSUNG | Biaya langsung per kanal (K-37), termasuk upah layanan dan overhead; **tidak** termasuk beban menganggur dan beban promo; **sebelum** eliminasi internal. |
| L2.IF.PDPT_INTERNAL | Penjualan internal (K-242), jumlah kedua engine; di sini hanya 12% pendapatan neto kanal iklan. |

### O.2 Isi akun TB

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. TB dicatat **menurut sifat** dan **sebelum eliminasi internal** (K-242): tidak ada akun eliminasi. Biaya SDM dan penyusutan dicatat penuh di akun SDM dan penyusutan, bukan di akun beban pokok, dan beban kapasitas menganggur dicatat lagi di akunnya sendiri. Karena itu akun per pos tidak selalu sama dengan baris laba rugi laporan, yang dihitung dari K-100.

Kontrol TB: jumlah semua akun neraca = 0, dan jumlah semua akun laba rugi **tanpa IDLE** = − laba bersih kumulatif. IDLE satu-satunya akun yang mencatat ulang biaya yang sudah ada di akun lain. Penjualan internal tidak mengganggu kontrol ini karena mengurangi pendapatan dan beban pokok sama besar.

| Akun | Isi (arus bulanan yang dijumlah) | Engine |
|---|---|---|
| PENJ_DAGANG | pendapatan kotor ritel (K-201); kredit | E1 |
| POTONGAN, PROMO_RAFAKSI, RETUR | potongan, promo (K-202), nilai retur (K-203); debit | E1 |
| PDPT_JASA, HPP_JASA | pendapatan (kredit) dan beban pokok jasa pemenuhan (K-205) | E1 |
| HPP | beban pokok barang terjual (K-218) saja | E1 |
| RUSAK_RETUR, SUSUT_SELISIH, AFKIR | barang rusak dari retur, susut, penghapusan (K-218) | E1 |
| BEBAN_NRV | beban (pemulihan) penurunan nilai (K-219) | E1 |
| PENGURANG_PRINSIPAL | insentif + klaim barang rusak (K-220); kredit | E1 |
| BEBAN_KLAIM_TOLAK | klaim dan rabat ditolak (K-221) | E1 |
| GDG_LISTRIK, GDG_AIR, GDG_PEML_ALAT | pool 4, 5, 6: bagian dasar + bagian mengikuti kegiatan (K-231, K-232) | E1 |
| GDG_PEML_BANG, GDG_KEAMANAN, GDG_MUTU, GDG_ASURANSI | pool 7, 8, 9, 10 (K-231) | E1 |
| BIAYA_SALURAN, BEBAN_GARANSI | K-206 | E1 |
| KIRIM_BBM, KIRIM_PERAWATAN, KIRIM_TOL, KIRIM_JASA | keempat komponen biaya pengiriman (K-207) | E1 |
| BEBAN_BUNGA_STOK | bunga pembiayaan persediaan (K-222) | E1 |
| K16_PDPT_KOMISI, K16_PDPT_LAYANAN, K16_PDPT_PAKET, K16_PDPT_POIN | komisi **sebelum** komisi batal, biaya layanan (K-12), penjualan iklan bruto (K-13), poin kedaluwarsa (K-15); kredit | E12 |
| K16_POT_KOMISI_BATAL, K16_POT_REFUND_PRINS, K16_POT_PROMO | komisi batal, refund iklan (K-14), pengurang pendapatan (K-15a); debit | E12 |
| K16_BEBAN_PROMO | beban promo (K-15a) | E12 |
| K16_HPP_TUR, K16_HPP_PIHAK3 | biaya penayangan, biaya pihak ketiga (K-29) | E12 |
| K16_HPP_PAYMENT, K16_HPP_KOMP, K16_HPP_FRAUD | biaya pembayaran, kompensasi, penipuan (K-29a) | E12 |
| K16_OVH_SISTEM, K16_OVH_PUSAT_LAYANAN | pool 4, 5: bagian dasar + bagian mengikuti kegiatan (K-32, K-32a) | E12 |
| K16_OVH_GATEWAY, K16_OVH_PLATFORM, K16_OVH_JAMINAN, K16_OVH_RUANG | pool 6, 7, 8, 9 (K-32) | E12 |
| IDLE | beban kapasitas menganggur E1 (K-234) **+** E12 (K-34) | E1 + E12 |
| JUAL_KHUSUS | beban penjualan khusus E1 (K-206) **+** E12 (K-18) | E1 + E12 |
| UPAH_HARIAN | upah harian dan borongan E1 **+** tenaga lepas E12 (K-52) | E1 + E12 |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | beban kelima kelompok (K-51, K-53 sampai K-55), bukan pembayarannya; GAJI_POKOK memuat gaji bulanan termasuk tunjangan dan lembur | umum |
| IMBALAN | beban imbalan kerja (K-57), tanpa pengukuran kembali | umum |
| CKPN_BEBAN | beban (pemulihan) kerugian piutang (K-90); saldo kumulatif Februari kredit | umum |
| KOMISI, PROMOSI, LISTING | K-41 (sebelum eliminasi), K-42, K-43 | umum |
| GA_SEWA_KANTOR, GA_UTIL_KANTOR, GA_KOMUNIKASI, GA_ATK, GA_PERJALANAN, GA_PROFESIONAL, GA_ASURANSI, GA_TI, GA_BANK | beban umum tunai yang diisi (K-45); lima akun GA lain nol | umum |
| AMORT_PREPAID | K-65 | umum |
| PENY, PENY_ROU | penyusutan aset tetap dan aset hak guna, semua tujuan (K-62, K-64) | umum |
| BUNGA_BANK, BUNGA_SEWA | bunga kedua fasilitas (K-70, K-71); bunga sewa (K-64) | umum |
| PDPT_BUNGA, LAIN_LAIN | input bulanan; kredit | umum |
| LABA_JUAL_ASET | laba (rugi) pelepasan aset tetap (K-63); laba = kredit | umum |
| PROVISI_BEBAN | K-67 | umum |
| PAJAK_KINI, PAJAK_TANGGUHAN | K-83, K-85 (manfaat = kredit) | umum |

Akun neraca (aset debit, liabilitas dan ekuitas kredit) berisi saldo akhir bulan:

| Akun | Isi |
|---|---|
| KAS, PIUTANG, CKPN | kas; piutang bruto kelima kanal; cadangan (kredit) (K-90) |
| PERS_DAGANG, PENYISIHAN_PERS | saldo barang dagang bruto (K-218); penyisihan (kredit, K-219) |
| PIUTANG_PRINSIPAL, UM_PRINSIPAL, UTANG_PEMBIAYAAN | K-221, K-221, K-222 |
| K16_PIUT_REFUND, K16_KAS_TITIPAN | piutang refund (K-21); kas dibatasi (K-24); debit |
| K16_DANA_TITIPAN, K16_UTANG_PEMASOK, K16_UTANG_BIAYA, K16_UM_PELANGGAN, K16_UTANG_PUNGUTAN, K16_LIAB_POIN, K16_LIAB_DOMPET | K-22, K-23, K-29c, K-26 (hanya bagian yang tidak dijual kredit), K-27a, K-15, K-27; kredit |
| PPN_MASUK | akun aset tanpa saldo sendiri: jumlah PPN masukan (K-81) sejak Januari; debit |
| UTANG_PPN | − (saldo PPN bertanda K-82 + saldo akun PPN_MASUK) |
| PPH25 | akun aset tanpa saldo sendiri: jumlah PPh 25 dibayar sejak Januari; debit |
| UTANG_PPH | − (utang PPh bertanda K-84 + saldo akun PPH25) |
| SALDO_LABA | − saldo laba akhir bulan (K-72); **sudah memuat** laba tahun berjalan dan dividen |
| PREPAID, ASET_TETAP, AKUM, ADP, ROU, UM_BELI, ASET_PAJAK_TANGGUHAN | K-65; harga perolehan; akumulasi (kredit); K-61; K-64; uang muka pemasok lapis umum (K-93); K-85 (bertanda) |
| UTANG_USAHA, UTANG_LAIN, AKRUAL, UTANG_GAJI, UTANG_BPJS, UTANG_THR, UTANG_BONUS, LIAB_IMBALAN, PROVISI, UTANG_BANK, LIAB_SEWA, MODAL, AKUM_OCI | saldo pos itu; UTANG_BANK = kedua fasilitas |

Akun lain di `AKUN-TB.csv` bernilai nol di masukan ini: KIRIM, JASA_MANAJEMEN, VARIANS_GUDANG, SELISIH_KURS, DERIVATIF, DERIVATIF_LR, PPH_FINAL, UTANG_PPH_FINAL, KAS_DIBATASI_LAIN, PIUTANG_TALANGAN, UM_JUAL, K16_PDPT_INSENTIF, K16_HPP_SELISIH, K16_HPP_BLOK, K16_HPP_HANGUS, K16_PERS_BLOK, K16_DEPOSIT_PEMASOK, K16_DANA_JAMAAH, K16_UM_PEMANDU, dan lima akun GA yang tidak diisi (GA_IZIN, GA_PEML_KANTOR, GA_REPRESENTASI, GA_SUMBANGAN, GA_LAIN_UMUM).

### O.3 Pos memo yang tidak memengaruhi laporan

Pos berikut adalah memo, rasio, cek, atau penjumlah ulang. Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.
- **Memo E1:** penjualan hilang, titik pesan ulang, komitmen pembelian, hari stok, harga bersih, margin dan kontribusi per unit, biaya kirim per unit, bagian variabel beban pokok, muatan per trip, kebutuhan operator, dan semua cek kapasitas, muatan, klaim, mutasi, dan alokasi.
- **Memo E12:** nilai transaksi dan pendapatan menurut peran dan rasionya, laba kotor per kanal dan per unit, bagian variabel beban pokok, kebutuhan staf, penyelesaian kepada penjual seluruhnya, dan semua cek kapasitas, kuota, struktur kas dibatasi, dan alokasi.
- **Memo lapis khusus:** penjumlah ulang pendapatan, voucher, retur, biaya, persediaan, saldo, dan rasio per pesanan. Beberapa baris yang menjumlah kanal kedua engine sekaligus (pendapatan neto total, voucher dan subsidi total, retur dan refund total, biaya pembayaran total, dan laba kotor per pesanan) hanya memuat kanal **salah satu** engine, jadi tidak sama dengan pos laporan; jangan dipakai sebagai kontrol. Beban pokok kedua engine di lapis khusus adalah angka **sebelum** eliminasi internal.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai. Peta GL (L1.16.POSISI, L1.16.AKTUAL_GL, L1.16.MAP_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L2.E1.STOK_AKTUAL_GL, L2.E12.GTV_SISTEM_AKTUAL, L2.E12.SETOR_BANK_TITIPAN_AKTUAL, L2.E12.SETOR_BANK_OPERASI_AKTUAL, L2.E12.SALDO_PENAMPUNG_AKTUAL, L2.E12.KONFIRMASI_PEMASOK_AKTUAL, L2.E12.KOMISI_NOTA_AKTUAL, L2.E12.UM_GL_AKTUAL, L2.E12.PIUT_REFUND_GL_AKTUAL, L2.E12.STOK_BLOK_GL_AKTUAL, L2.E12.DEPOSIT_KONFIRMASI_AKTUAL, L2.E12.TIKET_TERBIT_AKTUAL, L2.E12.TIKET_SETEL_AKTUAL, L3.OPS70.PIUTANG_MITRA_LAPORAN, L3.OPS70.TAGIHAN_KURIR.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota). Daftar per engine di sana menggantikan daftar di catatan baris DIMENSI lapis khusus.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kanal `c` | L1 | kelima kanal, urut seperti tabel awal bagian B | K-240 |
| kanal `c` | E1 | `penjualan langsung situs dan aplikasi`, `penjualan langsung siaran langsung dan homeshop` | kanal ritel |
| kanal `c` | E12 | `marketplace barang konsumen`, `marketplace elektronik dan rumah tangga`, `iklan penjual` | kanal marketplace |
| produk `p` | E1 | `barang konsumen cepat laku`, `elektronik dan rumah tangga`, `fashion dan perlengkapan` | K-201 |
| pemasok `r` | E1 | `pemasok utama`, `pemasok lokal` | K-217, K-221 |
| aktivitas `s` | E1 | `terima` (BORONG), `simpan` (BULANAN), `ambil dan kemas` (JAM), `muat dan kirim` (BULANAN), `retur` (JAM); atribut `L2.E1.BASIS_UPAH` | K-210 sampai K-212, K-52 |
| lini jasa `v` | E1 | `jasa pemenuhan untuk penjual` | K-205 |
| pool `g` | E1 | sepuluh pool, **berurutan** seperti tabel K-231 | K-231 |
| peran `w` | E12 | `AGEN`, `PRINSIPAL` | jenis peran |
| komponen `m` | E12 | `server dan penayangan iklan`, `data dan pengukuran iklan` | K-29 |
| pool `g` | E12 | sembilan pool, **berurutan** seperti tabel K-32 | K-32 |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | K-50 |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | K-62 |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | `rak dan konveyor gudang pemenuhan`, `server dan perangkat platform`, `van pengiriman`, `sistem sortir otomatis` (keempatnya PABRIK), `kendaraan pemasaran` (JUAL), `peralatan kantor` (UMUM); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `gudang pemenuhan tambahan`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Peran dan pelanggan menurut kontrak per kanal E12 ditulis di `isian.csv` (K-10), bukan sebagai atribut anggota. Nama pool yang sama di kedua engine ("upah tidak langsung") adalah pool yang berbeda dengan porsi variabel yang berbeda.
Input (daftar anggota, bukan angka): L2.E1.AKTIVITAS, L2.E1.PRODUK, L2.E1.KANAL, L2.E1.PRINSIPAL, L2.E1.LAYANAN, L2.E1.POOL, L2.E12.KANAL, L2.E12.JENIS_PERAN, L2.E12.KOMPONEN, L2.E12.POOL, L3.OPS70.KANAL_E1, L3.OPS70.KANAL_E12, L3.OPS70.PERAN_PENDAPATAN, L3.OPS70.POOL_E12, L3.OPS70.AKTIVITAS_E1, L3.OPS70.PRODUK_E1, L3.OPS70.PRINSIPAL_E1, L3.OPS70.POOL_E1, L1.10.DEPT, L1.10.TUJUAN, L1.18.ENTITAS.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol): unit per titik antar, titik antar per trip, dan kapasitas muat (K-207); jam tersedia, kapasitas unit, dan jam orang tersedia per aktivitas (K-212); kapasitas ruang (K-213); stok lalu + unit masuk (K-218); jam tersedia E12 (K-30); jumlah basis tiap pool (K-235, K-35) dan basis bagian mengikuti kegiatan; pembagi semua memo. Yang benar-benar nol pada masukan ini hanya stok + pembelian blok di kedua kanal marketplace (K-28a): harga rata-rata bloknya nol.

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat): utilisasi kapasitas normal kedua engine (K-234, K-34), faktor terima (K-215), jumlah jam orang ketiga produk (K-230), jumlah jam layanan ketiga kanal (K-31), hari kalender, umur aset, dan masa sewa. Pada masukan ini semuanya tidak nol.
