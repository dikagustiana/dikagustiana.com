## O. Pos rincian, akun TB, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan (bukan kumulatif) menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan. Sel yang tidak punya isian bernilai nol, bukan kosong.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.OPS52.FILL_RATE | Tingkat terisi per lini × klien (K-12 butir 1), pecahan; pembagi posisi kontrak × hari **kalender**; tanpa isian posisi kosong nilainya 1; **tidak** memperhitungkan tenaga cadangan. |
| L3.OPS52.ORANG_BULAN | Orang-bulan ditempatkan per lini × klien (K-12 butir 2), sesudah posisi kosong; **tidak** termasuk orang-bulan tanpa tagihan. |
| L3.OPS52.IDX_TARIF | Indeks tarif kumulatif per klien (K-13), termasuk eskalasi bulan itu; **bukan** indeks upah atau inflasi. |
| L3.OPS52.HARGA_KONTRAK | Tarif per orang-bulan per lini × klien (K-13) = biaya kontrak × (1 + markup) × indeks tarif; tanpa PPN; **sebelum** potongan SLA. |
| L3.OPS52.JAM_TETAP_UNIT | Jam tenaga tetap per orang-bulan per lini (K-20), sesudah dikurangi porsi pengganti; **tidak** termasuk lembur. |
| L3.OPS52.JAM_GANTI_UNIT | Jam tenaga pengganti per orang-bulan per lini (K-20) = jam per orang-bulan × porsi pengganti. |
| L3.OPS52.HC_PENGGANTI | Orang tenaga pengganti (K-10) = jam dibutuhkannya ÷ (8 jam × hari hadir); satu angka semua lini, pecahan; **termasuk** kebutuhan untuk satpam cadangan tanpa tagihan. |
| L3.OPS52.DITERIMA_ORANG | Tenaga baru diterima per lini (K-23) = keluar + penambahan; **bukan** kandidat diproses dan tidak mengubah jumlah orang yang digaji. |
| L3.OPS52.BIAYA_REKRUT | Biaya rekrutmen per lini (K-27), rupiah, tanpa indeks inflasi; **tidak** termasuk seragam dan pelatihan. |
| L3.OPS52.SERAGAM_UNIT | Set seragam per orang-bulan **dikerjakan** per lini (K-23), **sebelum** selisih pemakaian 2%. |
| L3.OPS52.SELISIH_HARI_KAS | Selisih hari per klien = hari piutang klien itu (K-90) − hari gaji belum dibayar lapis umum (K-56, 5 hari); dalam hari; **tidak** termasuk hari pekerjaan belum ditagih; tidak memengaruhi laporan. |
| L3.OPS52.UTANG_GAJI_BPJS | **Saldo** utang gaji + utang BPJS kelompok LANGSUNG saja (K-56), termasuk upah harian tenaga pengganti; **tidak** termasuk utang THR, bonus, dan kelompok lain. |
| L2.E8.VOL_KERJA_P | Orang-bulan dikerjakan per lini (K-12) = ditagih + tanpa tagihan. |
| L2.E8.PDPT_KOTOR | Pendapatan kotor per lini × klien (K-13), **sebelum** potongan SLA; **tidak** termasuk orang-bulan tanpa tagihan dan lembur tertagih. |
| L2.E8.POTONGAN_SLA | Potongan SLA per lini × klien (K-14), rupiah; angka positif (pengurang pendapatan). |
| L2.E8.PDPT_NETO | Pendapatan neto per lini × klien (K-16) = kotor − diskon (nol) − potongan SLA; **tidak** dikurangi komisi, uang muka, dan bagian yang belum ditagih. |
| L2.E8.ASET_BELUM_TAGIH | **Saldo** aset kontrak per klien (K-19 butir 1), tanpa PPN; bukan kenaikannya. |
| L2.E8.DIAKUI_DARI_MUKA | Bagian pendapatan bulan itu yang dilunasi dari uang muka, per klien (K-19 butir 3); hanya klien ritel Maret yang berisi; **bukan** tambahan pendapatan. |
| L2.E8.TAGIHAN | Dasar tagihan per klien (K-19 butir 5), **tanpa** PPN; **tidak** termasuk uang muka diterima, jadi pada bulan uang muka diterima ia lebih kecil daripada dasar PPN keluaran (K-80). |
| L2.E8.JAM_TERSEDIA | Jam tersedia **reguler** per peran (K-10); untuk tenaga pengganti dari orang yang dihitung; **tidak** termasuk jam lembur. |
| L2.E8.JAM_DIBUTUHKAN | Jam dibutuhkan per peran (K-21 butir 1), **termasuk** jam tanpa tagihan; **tidak** termasuk jam menganggur dan lembur. |
| L2.E8.UTIL_TOTAL | Utilisasi total per peran (K-21 butir 2), penyebut jam reguler **tanpa** lembur; tidak dibatasi 1. |
| L2.E8.TERSERAP_PCT | Porsi kapasitas orang terserap (K-21 butir 4), kedua peran digabung, penyebut **dengan** lembur, paling besar 1; dipakai upah, **bukan** faktor serap overhead. |
| L2.E8.JAM_ORANG_P | Jam orang per lini (K-22), kedua peran, **termasuk** pekerjaan tanpa tagihan. |
| L2.E8.JAM_ALAT_P | Jam alat per lini (K-22), kedua peralatan dijumlah, termasuk pekerjaan tanpa tagihan; **bukan** jam alat tersedia. |
| L2.E8.PAKAI | Pemakaian seragam per lini × bahan (K-23) dalam set, **termasuk** selisih pemakaian; **bukan** rupiah. |
| L2.E8.BELI_RP | Nilai pembelian seragam (K-24), tanpa PPN; **bukan** nilai dipakai. |
| L2.E8.HARGA_RATA | Harga rata-rata tertimbang seragam (K-25); **bukan** harga beli bulan itu. |
| L2.E8.SALDO_BAHAN | **Saldo** Rp persediaan seragam (K-25). |
| L2.E8.BIAYA_BAHAN | Biaya seragam per lini (K-25) = pemakaian lini × harga rata-rata; **tidak** termasuk biaya rekrutmen. |
| L2.E8.KAPITAL_PENGEMBANGAN | Biaya SDM TIDAK_LANGSUNG dan STAF_PABRIK yang dikapitalisasi **bulan itu** (K-28); bukan saldo; nol di Maret. |
| L2.E8.AMORT_PENGEMBANGAN | Amortisasi bulan itu (K-28) atas kapitalisasi sejak Januari 2027, termasuk kapitalisasi bulan itu; **tidak** ada amortisasi atas saldo pembuka karena sisa masanya kosong. |
| L2.E8.SALDO_PENGEMBANGAN | **Saldo** aset pengembangan (K-28), termasuk saldo pembuka 60 juta yang tidak berkurang. |
| L2.E8.UPAH_VARIABEL | Upah harian tenaga pengganti (K-52); **tidak** termasuk gaji bulanan, lembur, THR, bonus, dan BPJS; engine tanpa biaya shift. |
| L2.E8.OVH_GERAK | Overhead mengikuti kegiatan per lini (K-29a), jumlah bagian bertarif pool 4, 5, dan 7; **tidak** termasuk bagian dasar pool. |
| L2.E8.FAKTOR_SERAP | Faktor serap (K-31) = utilisasi peran penentu ÷ 0,90, paling besar 1; di masukan ini 1. |
| L2.E8.OVH_PRODUK | Overhead per lini (K-32) = alokasi (variabel + tetap terserap) sepuluh pool + bagian mengikuti kegiatan; **tidak** termasuk upah langsung, biaya rekrutmen, dan amortisasi pengembangan. |
| L2.E8.UPAH_PRODUK | Upah langsung per lini (K-33) = biaya SDM LANGSUNG (gaji, lembur, upah harian, THR, BPJS) × porsi terserap × porsi jam orang lini; **tidak** termasuk beban tenaga menganggur. |
| L2.E8.BENCH | Beban tenaga menganggur (K-33) = biaya SDM LANGSUNG × (1 − porsi terserap); satu angka untuk kedua peran. |
| L2.E8.HPP | Beban pokok per lini (K-37) = seragam + upah langsung + rekrutmen + overhead; **tidak** termasuk beban kapasitas menganggur, beban tenaga menganggur, dan amortisasi pengembangan. |

### O.2 Isi akun TB

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. TB dicatat **menurut sifat**: biaya SDM dan penyusutan dicatat di akun SDM dan penyusutan, bukan di akun beban pokok, dan beban tenaga menganggur dicatat lagi di akunnya sendiri walau isinya sudah ada di akun sifat. Nilai seragam yang dipakai dicatat di K8_HPP. Biaya yang dikapitalisasi tetap ada penuh di akun SDM dan dikurangkan lewat KAPITALISASI_BIAYA. Karena beban tenaga menganggur tercatat dua kali, jumlah akun laba rugi TB tidak sama dengan laba rugi laporan (K-100): laba laporan lebih besar tepat sebesar saldo K8_BENCH (ditambah IDLE, yang nol di masukan ini). Paket ini satu engine; tidak ada eliminasi.

| Akun | Isi (arus bulanan yang dijumlah) |
|---|---|
| K8_PDPT_JASA | pendapatan **kotor** semua lini dan klien (K-13), sebelum potongan SLA; kredit |
| POTONGAN | diskon kontrak (K-14); nol di masukan ini |
| K8_POT_SLA | potongan SLA (K-14); debit |
| K8_PDPT_ULANG, K8_DINAS, K8_SUBKON | nol di masukan ini (K-15, K-26, K-27) |
| K8_HPP | nilai seragam dipakai semua lini (K-25: pemakaian × harga rata-rata, termasuk selisih pemakaian); debit; **bukan** seluruh beban pokok dan **bukan** nilai pembelian |
| KAPITALISASI_BIAYA | − biaya SDM yang dikapitalisasi (K-28), TIDAK_LANGSUNG dan STAF_PABRIK dijumlah; kredit; tanpa arus di Maret |
| K8_LAIN | biaya rekrutmen semua lini (K-27); debit |
| JUAL_KHUSUS | beban penjualan khusus engine (K-18), tanpa komisi |
| K8_OVH_PEML_ALAT, K8_OVH_KENDARAAN, K8_OVH_UTIL_OPS | pool 4, 5, 7: bagian dasar + bagian mengikuti kegiatan (K-29, K-29a) |
| K8_OVH_LISENSI, K8_OVH_ASURANSI_OPS, K8_OVH_PELATIHAN, K8_OVH_PEML_FASILITAS | pool 6, 8, 9, 10 (K-29) |
| IDLE | beban kapasitas menganggur (K-31); nol di masukan ini |
| K8_BENCH | beban tenaga menganggur (K-33) |
| K18_BEBAN_AMORT_PENGEMBANGAN | amortisasi aset pengembangan (K-28) |
| VARIANS | nol |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | beban **kelima** kelompok (K-51, K-53 sampai K-55), bukan pembayarannya dan tanpa dikurangi kapitalisasi; GAJI_POKOK memuat gaji bulanan termasuk tunjangan dan lembur; BONUS tidak memuat LANGSUNG (faktornya nol) |
| UPAH_HARIAN | upah harian tenaga pengganti (K-52) |
| IMBALAN | beban imbalan kerja (K-57), tanpa pengukuran kembali |
| CKPN_BEBAN | beban (pemulihan) kerugian piutang (K-90); arus Maret kredit |
| KIRIM, LISTING | nol (K-40, K-43) |
| KOMISI, PROMOSI | K-41, K-42 |
| GA_SEWA_KANTOR, GA_UTIL_KANTOR, GA_KOMUNIKASI, GA_ATK, GA_PROFESIONAL, GA_TI, GA_BANK | beban umum tunai yang diisi (K-45), kedua departemen dijumlah; tujuh akun GA lain nol |
| JASA_MANAJEMEN | alokasi biaya bersama (K-45) |
| AMORT_PREPAID | K-65 |
| PENY, PENY_ROU | penyusutan aset tetap dan aset hak guna, semua tujuan (K-62, K-64); tanpa amortisasi pengembangan |
| BUNGA_BANK, BUNGA_SEWA | bunga kedua fasilitas (K-70, K-71); bunga sewa (K-64) |
| PDPT_BUNGA | input bulanan; kredit |
| LAIN_LAIN | input lain-lain (K-100); kredit |
| LABA_JUAL_ASET | laba (rugi) pelepasan aset tetap (K-63); di masukan ini laba di Maret, jadi **kredit** |
| PROVISI_BEBAN | K-67 |
| PAJAK_KINI, PAJAK_TANGGUHAN | K-83, K-85 (beban = debit) |
| PPH_FINAL, SELISIH_KURS, DERIVATIF_LR | nol |
| ELIMINASI, MAP | tidak muncul di TB paket ini. Beban pokok laporan tersebar di akun K8_HPP (seragam saja), K8_LAIN, K8_OVH_*, SDM, KAPITALISASI_BIAYA, penyusutan, dan amortisasi pengembangan |
| PPN_MASUK | akun aset tanpa saldo sendiri: jumlah PPN masukan sejak Januari (K-81); debit |
| UTANG_PPN | − (saldo PPN bertanda K-82 + saldo akun PPN_MASUK) |
| PPH25 | akun aset tanpa saldo sendiri: jumlah PPh 25 dibayar sejak Januari (tanpa PPh 29); debit |
| UTANG_PPH | − (utang PPh bertanda K-84 + saldo akun PPH25) |
| K8_ASET_KONTRAK, K8_LIAB_MUKA | saldo aset kontrak semua klien (K-19); liabilitas kontrak nol di akhir tiap bulan |
| K8_PERS_HABIS, K8_UM_DINAS | saldo seragam (K-25); uang muka dinas nol |
| UTANG_GAJI | − utang gaji kelima kelompok, termasuk LANGSUNG dan upah harian (K-56); satu-satunya akun utang gaji |
| K18_ASET_PENGEMBANGAN | saldo aset pengembangan (K-28) |
| SALDO_LABA | − saldo laba akhir bulan (K-72); **sudah memuat** laba tahun berjalan dan dividen |
| akun neraca lain | saldo neraca pos itu (aset debit, liabilitas dan ekuitas kredit): KAS, PIUTANG (bruto), CKPN (kredit), UM_BELI, PREPAID, ASET_TETAP, AKUM (kredit), ADP, ROU, ASET_PAJAK_TANGGUHAN (bertanda; kredit di Maret), UTANG_USAHA, UTANG_LAIN, AKRUAL, UTANG_BPJS, UTANG_THR, UTANG_BONUS, LIAB_IMBALAN, PROVISI, UTANG_BANK (kedua fasilitas), LIAB_SEWA, MODAL, AKUM_OCI (bertanda; debit di Maret) |
| UM_JUAL, PIUTANG_TALANGAN, KAS_DIBATASI_LAIN, DERIVATIF, UTANG_PPH_FINAL | nol |

### O.3 Pos memo yang tidak memengaruhi laporan

Pos berikut adalah memo, rasio, cek, atau penjumlah ulang. Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo engine:** jam alat tersedia, utilisasi alat, dan cek kapasitas alat; jam menganggur per peran, utilisasi tertagih per peran, nama peran penentu, cek kapasitas jam orang, kebutuhan orang per peran, cek pembagian orang per peran; tarif bersih, biaya, upah, dan margin per orang-bulan ditagih, markup atas biaya tenaga, rasio biaya karyawan; bagian variabel beban pokok; cek mutasi persediaan dan cek alokasi; amortisasi dan sisa saldo pembuka aset pengembangan (keduanya tercantum di `POS-SALDO.csv` sebagai memo tanpa saldo pembuka; amortisasinya nol, sisanya tetap 60 juta).

**Memo lapis khusus:** tingkat pergantian tenaga; biaya rekrutmen per orang diterima; jam lembur tertagih dan tidak tertagih serta ceknya; rasio jam tertagih; potongan SLA per orang-bulan; tarif efektif, upah, biaya, margin, dan markup aktual per orang-bulan; akrual THR per orang; penjumlah ulang pendapatan, beban gaji dan BPJS, beban THR, beban seragam, piutang, dan liabilitas imbalan kerja jangka pendek. Pembanding markup kontrak terhadap markup aktual memakai dua dasar yang berbeda, jadi wajar tidak nol.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai: jam tertagih dan jam dibayar, pendapatan, pemakaian bahan, biaya SDM langsung menurut buku besar, upah per lini menurut kartu biaya, orang-bulan digaji per klien, dan utang THR menurut daftar akrual.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL, L1.16.MAP_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L2.E8.JAM_TERTAGIH_AKTUAL, L2.E8.JAM_DIBAYAR_AKTUAL, L2.E8.PDPT_GL, L2.E8.PAKAI_GL, L2.E8.BIAYA_SDM_GL, L2.E8.UPAH_KARTU, L3.OPS52.ORANG_BULAN_GAJI_AKTUAL, L3.OPS52.UTANG_THR_AKTUAL, dan pembanding biaya layanan di K-36. L3.OPS52.UTANG_THR_AKTUAL juga tercantum di `POS-SALDO.csv`, tetapi tidak punya saldo pembuka dan tidak dipakai; utang THR neraca berasal dari K-53.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota). Lingkup `E8` mengisi dimensi engine dan menggantikan daftar di catatan baris DIMENSI lapis khusus. Anggota engine tidak punya atribut.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| lini penempatan `p` | E8 | `satpam`, `petugas kebersihan`, `pengemudi`, `tenaga administrasi`, `tenaga produksi dan gudang`, `promotor penjualan` | K-12 sampai K-37 |
| jenis klien `c` | E8 | `klien manufaktur`, `klien perkantoran`, `klien ritel`, `klien jasa keuangan` | dipakai bersama lapis umum; K-12 sampai K-19, K-41, K-80, K-90 |
| peran `r` | E8 | `tenaga penempatan tetap`, `tenaga pengganti dan harian` | K-10, K-20, K-21; nama dirujuk rumus, wajib persis |
| peralatan `s` | E8 | `peralatan pos dan komunikasi`, `kendaraan antar-jemput dan patroli` | K-11, K-22 |
| bahan `m` | E8 | `seragam dan perlengkapan` | K-23 sampai K-25; nama dirujuk rumus, wajib persis |
| pool `g` | E8 | `upah tidak langsung`, `gaji staf penyelia`, `penyusutan peralatan layanan`, `pemeliharaan dan kalibrasi peralatan`, `kendaraan operasional`, `akreditasi dan lisensi layanan`, `utilitas operasi`, `asuransi operasi dan tanggung gugat`, `pelatihan dan sertifikasi personel`, `pemeliharaan fasilitas operasi` (**wajib sepuluh, berurutan** seperti tabel K-29) | K-29 sampai K-32 |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | K-50; dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan`, `SDM dan umum` | K-45 |
| aset `a` | L1 | `peralatan pos dan komunikasi`, `kendaraan antar-jemput`, `kendaraan patroli baru` (ketiganya `PABRIK`; yang terakhir belanja Jan dan Feb, siap Februari), `kendaraan pemasaran` (`JUAL`; dilepas Maret), `peralatan kantor` (`UMUM`); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `kantor cabang dan mes`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Nama `peralatan pos dan komunikasi` dipakai di dua dimensi yang terpisah: peralatan `s` (jam alat) dan aset `a` (penyusutan). Keduanya tidak terhubung.
Input (daftar anggota, bukan angka): L2.E8.JASA, L2.E8.KANAL, L2.E8.PERAN, L2.E8.SUMBER_DAYA, L2.E8.BAHAN, L2.E8.POOL (lewat `anggota.csv` lingkup E8); L3.OPS52.JASA, L3.OPS52.KANAL, L3.OPS52.PERAN, L3.OPS52.PERALATAN, L3.OPS52.BAHAN (catatannya diganti `anggota.csv`).
Input (daftar anggota lapis umum): L1.10.DEPT, L1.10.TUJUAN, L1.18.ENTITAS.

Hal yang berlaku untuk tabel di atas:
- Di `isian.csv`, periode `*` berarti semua bulan; indeks dua dimensi ditulis `p=...|c=...`.
- Kedua puluh empat kombinasi lini × klien punya posisi kontrak, biaya per orang, dan markup. Posisi kosong tidak diisi untuk sepuluh kombinasi (nol): pengemudi × manufaktur dan ritel; tenaga administrasi × manufaktur, perkantoran, dan ritel; tenaga produksi dan gudang × perkantoran dan jasa keuangan; promotor penjualan × manufaktur, perkantoran, dan jasa keuangan.
- Isian teks lain: status `BP`; tujuan aset, tanggal perolehan, bulan siap, dan bulan lepas (`YYYY-MM`); mulai sewa. Tujuan aset, tujuan sewa, dan jenis fasilitas tertulis di `anggota.csv` **dan** `isian.csv` dengan nilai yang sama.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol): jam kerja × hari hadir tenaga pengganti (K-10), posisi kontrak × hari kalender (K-12), unit dikerjakan lini (K-15, K-23), sisa masa saldo pembuka aset pengembangan (K-28), tenaga baru diterima (K-27), jam tersedia reguler per peran dan jumlah jam kapasitas (K-21), stok lalu + jumlah dibeli (K-25), jumlah basis bagian mengikuti kegiatan (K-29a), jumlah basis tiap pool (K-32; bila nol, isi pool masuk beban menganggur), dan pembagi semua memo. Pada masukan ini semuanya tidak nol, kecuali sisa masa saldo pembuka aset pengembangan yang kosong.

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan): utilisasi kapasitas normal (K-31), jumlah jam orang semua lini (K-33), hari kalender, umur aset, masa sewa, dan masa amortisasi aset pengembangan yang diisi nol (K-28). Pada masukan ini semuanya tidak nol.
