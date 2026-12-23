
## O. Pos rincian, akun TB laba rugi, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan (bukan kumulatif) menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan. Sel yang tidak punya isian (misalnya truk tangki pada `muatan balik`) bernilai nol.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.OPS37.HARGA_TRIP | Tarif per trip per kelas × jenis order (K-13) = tarif kontrak bila diisi, selain itu tarif per ton × muatan efektif; **sebelum** skenario harga; **tidak** termasuk surcharge, waktu tunggu, potongan, dan klaim; tanpa PPN. |
| L2.E6.UNIT_AKHIR | Unit armada akhir bulan per kelas (K-10) = akhir bulan lalu + truk baru − truk dilepas; **termasuk** truk baru yang belum beroperasi; **termasuk** truk lama dan unit kelolaan engine; **bukan** unit tersedia. |
| L2.E6.UNIT_HARI_SIAP | Unit-hari siap per kelas (K-11) = unit akhir **bulan lalu** × (hari kerja + hari libur tetap jalan − hari servis); **tidak** termasuk truk yang dibeli bulan itu dan truk vendor. |
| L2.E6.VOL_SENDIRI | Trip armada sendiri per kelas × jenis order (K-12) = trip terjual × (1 + skenario volume) × (1 − porsi vendor); **tidak** termasuk trip vendor. |
| L2.E6.PDPT_KOTOR | Pendapatan tarif dasar per kelas × jenis order (K-13) = **seluruh** trip (termasuk vendor) × tarif setelah skenario; **tidak** termasuk surcharge dan waktu tunggu; **sebelum** potongan dan klaim. |
| L2.E6.PDPT_TAMBAHAN | Surcharge BBM per kelas × jenis order (K-14) = seluruh trip (termasuk vendor) × surcharge per trip; **tidak** termasuk waktu tunggu. |
| L2.E6.PDPT_LEWAT | Pendapatan waktu tunggu per kelas × jenis order (K-14) = seluruh trip (termasuk vendor) × jam lewat per trip × tarif per jam; tidak diindeks. |
| L2.E6.DISKON | Potongan kontrak per kelas × jenis order (K-15) = pendapatan tarif dasar × persen potongan; dasarnya **tidak** termasuk surcharge dan waktu tunggu. |
| L2.E6.KLAIM | Klaim susut per kelas × jenis order (K-15) = pendapatan tarif dasar × susut muatan × rasio klaim; dasarnya **tidak** dikurangi potongan; **tidak** termasuk klaim asuransi. |
| L2.E6.PDPT_NETO | Pendapatan neto per kelas × jenis order (K-16) = tarif dasar + surcharge + waktu tunggu − potongan − klaim susut; **tidak** dikurangi komisi dan sewa vendor; tanpa PPN. |
| L3.OPS37.LF | Muatan terhadap kapasitas per kelas × jenis order = tonase per trip × (1 − susut muatan) ÷ kapasitas muat; **tidak** dibatasi kapasitas dan **bukan** muatan efektif; pos memo, tidak memengaruhi laporan. |
| L2.E6.JARAK_TOTAL | Km total per kelas (K-20) = km bermuatan trip armada sendiri ÷ (1 − porsi km kosong); **termasuk** km kosong; **tidak** termasuk km truk vendor. |
| L2.E6.PAKAI | Pemakaian rencana per kelas × input (K-21) = km total × pemakaian standar per km × (1 + selisih pemakaian); dalam satuan (liter, buah), **bukan** rupiah. |
| L2.E6.BELI_UNIT | Jumlah input dibeli per input (K-22) = pemakaian semua kelas + target stok akhir − stok akhir bulan lalu, minimal nol; tidak dibulatkan. |
| L2.E6.HARGA_RATA | Harga rata-rata tertimbang per input (K-23) = (saldo Rp lalu + nilai pembelian) ÷ (stok lalu + jumlah dibeli); **bukan** harga beli bulan itu; tanpa PPN. |
| L2.E6.SALDO_BAHAN | Saldo Rp persediaan per input akhir bulan (K-23) = saldo lalu + nilai pembelian − nilai dipakai. |
| L2.E6.BEBAN_BBM | Beban solar per kelas (K-23) = pemakaian rencana solar × harga rata-rata; **tidak** termasuk ban, pelumas, dan BBM truk vendor. |
| L2.E6.BEBAN_BAHAN_AWAT | Beban ban **dan** pelumas per kelas (K-23) = pemakaian rencana × harga rata-rata; **tidak** termasuk servis dan suku cadang. |
| L2.E6.BEBAN_UJ | Uang jalan dan tol per kelas (K-24) = trip armada sendiri × uang jalan per trip × indeks inflasi; **tidak** termasuk premi sopir, biaya rute, dan trip vendor; dibayar tunai lewat kasbon, jadi tidak berakrual, berutang, atau berPPN masukan. |
| L2.E6.BEBAN_RUTE | Biaya rute (pelabuhan dan agen) per kelas (K-24) = trip armada sendiri × biaya rute per trip × indeks inflasi; **tidak** termasuk uang jalan dan tol. |
| L2.E6.BEBAN_TANGANI | Penanganan muatan per kelas (K-24) = trip armada sendiri × muatan efektif per trip × tarif per ton × indeks inflasi. |
| L2.E6.KASBON_SALDO | **Saldo** kasbon sopir (K-24) = jumlah beban uang jalan dan tol semua kelas × hari kasbon ÷ hari kalender; **tidak** termasuk biaya rute, penanganan, dan uang muka pemasok. |
| L2.E6.SEWA_VENDOR | Sewa truk vendor per kelas (K-25) = trip vendor × tarif vendor per trip; tidak diindeks; **tidak** dikurangi pendapatan trip vendor. |
| L2.E6.BEBAN_SERVIS | Servis dan suku cadang per kelas (K-26) = (km total × servis per km + unit tersedia × servis tetap per unit) × indeks inflasi; **tidak** termasuk ban, pelumas, biaya darurat, dan pool bengkel. |
| L2.E6.KLAIM_PULIH | Klaim asuransi yang pulih per kelas (K-27) = biaya darurat × porsi diklaim; **arus** bulan itu, pendapatan lain-lain; **bukan** klaim susut. |
| L2.E6.PIUTANG_KLAIM | **Saldo** piutang klaim asuransi (K-27) = klaim pulih semua kelas bulan itu yang belum cair + sisa klaim pulih **bulan lalu** yang belum cair (hanya bila hari klaim melebihi hari kalender bulan itu; Januari tanpa sisa bulan lalu); paling banyak sebesar klaim kedua bulan itu; **tidak** memuat saldo pembuka, klaim yang lebih lama, dan klaim susut. |
| L2.E6.LABA_LEPAS | Laba (rugi) pelepasan unit kelolaan per kelas (K-28b) = hasil kas − nilai buku unit dilepas; **tidak** termasuk laba pelepasan aset di register (K-63). |
| L2.E6.PENY_UNIT | Penyusutan unit kelolaan engine per kelas (K-28a) = cicilan saldo pembuka + cicilan pembelian baru; mulai bulan pembelian; **tidak** memuat porsi unit yang dilepas, sejak bulan lepas; **tidak** termasuk penyusutan armada lama di register. |
| L2.E6.ASET_UNIT_SALDO | Nilai buku akhir unit kelolaan engine per kelas (K-28a) = lalu + pembelian − penyusutan − nilai buku dilepas; **tidak** termasuk armada lama. |
| L2.E6.UPAH_VARIABEL | Upah harian dan premi sopir (K-52) = (jam awak trip armada sendiri × tarif jam + premi) × indeks upah; **tidak** termasuk gaji bulanan, lembur, THR, bonus, dan BPJS; engine tanpa biaya shift. |
| L2.E6.UPAH_ARMADA | Upah awak per kelas (K-33) = **seluruh** biaya SDM kelompok LANGSUNG × porsi kebutuhan awak kelas; **termasuk** upah harian, premi, THR, bonus, BPJS; **tidak** termasuk uang jalan. |
| L2.E6.POOL_ASURANSI | Asuransi armada (pool 4, K-29) = jumlah (unit tersedia × premi per tahun) ÷ 12 × indeks inflasi; **tidak** termasuk truk yang dibeli bulan itu. |
| L2.E6.POOL_BENGKEL_GERAK | Pool pemeliharaan, **hanya** bagian mengikuti kegiatan (K-29a) = tarif × jumlah unit-hari siap × indeks inflasi; **tidak** termasuk bagian dasar. |
| L2.E6.POOL_UTILITAS_GERAK | Pool utilitas, **hanya** bagian mengikuti kegiatan (K-29a) = tarif × jumlah unit-hari siap × indeks inflasi × (1 + skenario energi); **tidak** termasuk bagian dasar. |
| L2.E6.UTIL_ARMADA | Utilisasi armada (K-31) = jumlah hari jalan semua kelas ÷ jumlah unit-hari siap semua kelas; **bukan** rata-rata utilisasi per kelas; **tidak** memuat trip vendor. |
| L2.E6.FAKTOR_SERAP | Faktor serap (K-31) = min(1; utilisasi armada ÷ kapasitas normal). |
| L2.E6.IDLE | Beban kapasitas menganggur (K-31) = bagian tetap sembilan pool (bagian dasar) yang tidak terserap; **tidak** termasuk bagian mengikuti kegiatan, upah awak, dan penyusutan unit kelolaan. |
| L2.E6.OVH_ARMADA | Overhead per kelas (K-32) = alokasi (variabel + tetap terserap) sembilan pool + bagian mengikuti kegiatan; **tidak** termasuk beban kapasitas menganggur, upah awak, dan servis per km. |
| L2.E6.HPP | Beban pokok per kelas (K-37); **termasuk** sewa vendor, biaya darurat bruto, dan penyusutan unit kelolaan; **tidak** termasuk beban kapasitas menganggur. |
| L3.OPS37.MT_KM | Ban, servis, dan penyusutan per km per kelas = ban per km × harga rata-rata ban + servis per km (**tanpa** indeks inflasi, tanpa servis tetap) + alokasi pool penyusutan armada (pool 3, sesudah faktor serap, K-32) ÷ km total; **tidak** termasuk pelumas dan penyusutan unit kelolaan; pos memo. |

### O.2 Isi akun TB

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. TB dicatat **menurut sifat**: biaya SDM armada dan penyusutan dicatat di akun SDM dan penyusutan, bukan di akun beban pokok, dan beban kapasitas menganggur dicatat lagi di akunnya sendiri walau isinya sudah ada di akun sifat. Paket ini satu engine; tidak ada eliminasi.

Kontrol TB: jumlah semua akun neraca = 0, dan jumlah akun laba rugi **tanpa IDLE** = − laba bersih kumulatif (K-100). IDLE adalah satu-satunya akun reklasifikasi di paket ini: ia mencatat ulang biaya yang sudah ada di akun sifatnya dan belum punya akun lawan. Bila IDLE ikut dijumlahkan, jumlah akun laba rugi berbeda dari laba tepat sebesar saldo IDLE.

| Akun | Isi (arus bulanan yang dijumlah) |
|---|---|
| ARM_PDPT_DASAR | pendapatan tarif dasar semua kelas dan jenis order (K-13); kredit |
| ARM_PDPT_TAMBAHAN | surcharge BBM (K-14); kredit |
| ARM_PDPT_LEWAT | pendapatan waktu tunggu (K-14); kredit |
| POTONGAN, KLAIM | potongan kontrak, klaim susut (K-15); debit |
| ARM_BBM, ARM_BAHAN_AWAT | beban BBM; beban ban dan pelumas (K-23) |
| ARM_INPUT_LAIN | nol |
| ARM_UJ, ARM_RUTE, ARM_TANGANI | uang jalan dan tol; biaya rute; penanganan muatan (K-24) |
| ARM_SEWA_VENDOR | sewa truk vendor (K-25) |
| ARM_SERVIS | servis dan suku cadang (K-26) |
| ARM_DARURAT | biaya darurat di jalan, bruto (K-27) |
| ARM_PDPT_KLAIM | klaim asuransi yang pulih (K-27); kredit |
| ARM_PENY_UNIT | penyusutan unit kelolaan engine (K-28a) |
| ARM_AMORT_DOCKING | nol |
| OVH_ARM_ASURANSI, OVH_ARM_IZIN, OVH_ARM_TELEMATIKA, OVH_ARM_RT | pool 4, 5, 7, 9 (K-29) |
| OVH_ARM_BENGKEL, OVH_ARM_UTILITAS | pool 6 dan 8: bagian dasar + bagian mengikuti kegiatan (K-29a) |
| IDLE | beban kapasitas menganggur (K-31) |
| VARIANS | nol |
| JUAL_KHUSUS | beban penjualan khusus engine (K-18) |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | kelima kelompok (K-51, K-53 sampai K-55); GAJI_POKOK memuat gaji bulanan termasuk tunjangan dan lembur |
| UPAH_HARIAN | upah harian dan premi sopir (K-52) |
| IMBALAN | K-57 |
| CKPN_BEBAN | beban (pemulihan) kerugian piutang (K-90); bisa kredit |
| KIRIM | nol (K-40) |
| KOMISI, PROMOSI, LISTING | K-41, K-42, K-43 |
| GA_SEWA_KANTOR, GA_UTIL_KANTOR, GA_KOMUNIKASI, GA_ATK, GA_PROFESIONAL, GA_TI, GA_BANK | beban umum tunai yang diisi, jumlah kedua departemen (K-45); tujuh akun GA lain nol |
| JASA_MANAJEMEN | alokasi biaya bersama (K-45) |
| AMORT_PREPAID | K-65 |
| PENY, PENY_ROU | penyusutan register dan aset hak guna, semua tujuan (K-62, K-64); **tidak** termasuk ARM_PENY_UNIT |
| BUNGA_BANK, BUNGA_SEWA | K-70, K-71, K-64 |
| PDPT_BUNGA, LAIN_LAIN | input bulanan; kredit |
| LABA_JUAL_ASET | laba pelepasan aset register (K-63) **dan** laba (rugi) pelepasan unit kelolaan engine (K-28b); kredit bila laba |
| PROVISI_BEBAN | K-67 |
| PAJAK_KINI, PAJAK_TANGGUHAN | K-83, K-85 |
| PPH_FINAL, SELISIH_KURS, DERIVATIF_LR | nol |
| HPP | tidak dipakai engine ini dan tidak muncul di TB; beban pokok tersebar di akun ARM_*, OVH_ARM_*, SDM, penyusutan |
| PPN_MASUK, PPH25 | akun aset tanpa saldo sendiri: jumlah PPN masukan (K-81) dan jumlah PPh 25 dibayar sejak Januari (tanpa PPh 29); debit |
| UTANG_PPN | − (saldo PPN bertanda K-82 + saldo akun PPN_MASUK) |
| UTANG_PPH | − (utang PPh bertanda K-84 + saldo akun PPH25) |
| akun neraca lain | saldo neraca pos itu (aset debit, liabilitas dan ekuitas kredit): ARM_PERS_OPS dari K-23, ARM_UM_OPS (kasbon) dari K-24, ARM_PIUTANG_KLAIM dari K-27, ARM_ASET_UNIT dari K-28a, ARM_DOCKING nol, UM_JUAL dan UM_BELI dari K-93, CKPN dari K-90; ASET_TETAP, AKUM, dan ADP hanya register |

### O.3 Pos memo yang tidak memengaruhi laporan

Pos berikut adalah memo, rasio, cek, atau penjumlah ulang. Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo engine:** kapasitas trip per bulan; unit lama yang dilepas lewat register; porsi unit kelolaan dilepas serta harga perolehan pembelian yang dilepas, yang masih dimiliki, dan yang disusutkan (langkah antara K-28a dan K-28b); pendapatan neto, beban pokok, dan margin per trip; pendapatan, beban pokok, dan margin per unit-hari siap; utilisasi per kelas; unit-hari menganggur, tidak siap, dan libur tidak beroperasi; bagian variabel beban pokok; km kosong; cek kapasitas, cek mutasi persediaan input, cek pemakaian lawan beban, cek pelepasan unit kelolaan, cek hari klaim (K-27), dan cek alokasi.

**Memo lapis khusus:** porsi BBM yang diteruskan (surcharge ÷ beban BBM); margin trip vendor (tarif per trip setelah skenario − tarif vendor, tanpa surcharge dan klaim); upah sopir per trip; BBM per trip (km bermuatan ÷ (1 − porsi km kosong) × solar per km × harga rata-rata, **tanpa** selisih pemakaian); kecepatan rata-rata; tonase bongkar per trip; piutang trip (= seluruh piutang usaha, penjumlah ulang); porsi km kosong terhadap km total; pendapatan per km total; ban per km dalam satuan dan rupiah; penyusutan armada per km; biaya dan margin per trip; trip per truk per bulan.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai: unit menurut register, pemakaian input dan beban pokok menurut buku besar, nilai buku unit menurut buku besar, unit-hari menurut log perjalanan, saldo kasbon menurut buku, liter solar menurut voucher, km menurut pelacak, dan trip ditagih menurut faktur.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL, L1.16.MAP_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L2.E6.UNIT_REGISTER, L2.E6.PAKAI_GL, L2.E6.ASET_UNIT_GL, L2.E6.HARI_JALAN_AKTUAL, L3.OPS37.KASBON_BUKU, L3.OPS37.LITER_VOUCHER, L3.OPS37.KM_GPS, L3.OPS37.TRIP_FAKTUR, dan pembanding beban pokok di K-36.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota). Lingkup `E6` mengisi dimensi engine dan menggantikan daftar di catatan baris DIMENSI lapis khusus.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kelas armada `v` | E6 | `truk engkel`, `truk tronton`, `trailer kontainer`, `truk tangki` | K-10 sampai K-37 |
| jenis order `c` | E6 | `kontrak dedicated`, `order spot`, `muatan balik` | "kanal" lapis umum; K-12 sampai K-16, K-41, K-43, K-80, K-90, K-93 |
| input operasi `m` | E6 | `solar`, `ban`, `pelumas`; atribut `L3.OPS37.KELOMPOK_INPUT` = `BBM`, `PERAWATAN`, `PERAWATAN` | K-21 sampai K-23 |
| pool `g` | E6 | `sdm tidak langsung`, `staf armada`, `penyusutan armada`, `asuransi armada`, `izin dan uji berkala`, `pemeliharaan pool`, `telematika`, `utilitas pool`, `rumah tangga pool` (**wajib sembilan, berurutan** seperti tabel K-29) | K-29 sampai K-32 |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | K-50; dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan`, `SDM dan umum` | K-45 |
| aset `a` | L1 | `armada lama truk engkel`, `armada lama truk tronton`, `armada lama trailer kontainer`, `armada lama truk tangki`, `peralatan bengkel baru` (semuanya `PABRIK`), `kendaraan pemasaran` (`JUAL`; dilepas Maret), `peralatan kantor` (`UMUM`); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `lahan pool`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E6.ARMADA, L2.E6.KANAL, L2.E6.BAHAN_OPS, L2.E6.POOL (lewat `anggota.csv` lingkup E6); L3.OPS37.ARMADA, L3.OPS37.KANAL, L3.OPS37.BAHAN (catatannya diganti `anggota.csv`).
Input (daftar anggota lapis umum): L1.10.DEPT, L1.10.TUJUAN, L1.18.ENTITAS.

Hal yang berlaku untuk tabel di atas:
- Nama yang dirujuk langsung oleh rumus engine dan lapis khusus: input `solar` dan `ban` (menerima pemakaian standar dan harga dari lapis khusus, K-21, K-22) dan pool `penyusutan armada` (pos memo). Nama kelas armada dan jenis order tidak dirujuk.
- Nilai atribut kelompok input wajib persis `BBM`, `PERAWATAN`, atau `LAIN`; atribut ini hanya ditulis di `anggota.csv`.
- Urutan pool menentukan basis alokasi (K-29).
- Isian teks lain: status `BP`; tujuan aset, tanggal perolehan, bulan siap, dan bulan lepas (`YYYY-MM`); mulai sewa.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol). Pada masukan ini yang bernilai nol:
- jam jalan per trip untuk truk tangki pada `muatan balik` (sel tanpa trip): kecepatan rata-rata (memo) = 0;
- unit kelolaan akhir bulan lalu: nol di trailer kontainer (setiap bulan), di truk tronton pada Januari, dan di truk tangki setiap bulan (2 truk yang dibeli Maret baru terhitung sebagai unit bulan lalu sesudah horizon): nilai buku per unit dan porsi unit dilepas (K-28b) = 0;
- km menurut pelacak (pembanding aktual kosong): hanya cek memo.

Dijaga dan tidak nol pada masukan ini: 1 − porsi km kosong (K-20), umur ban dan km antar servis (K-21, K-26), stok lalu + jumlah dibeli (K-23), trip per hari jalan (K-31), jumlah unit-hari siap dan jumlah orang-hari siap (K-29a, K-31, K-32), kapasitas muat, trip terjual per kelas, dan km total per kelas.

Isian kosong yang bukan pembagi: sisa umur unit kelolaan kosong di tronton, trailer, dan tangki (penyusutan saldo pembuka nol; saldonya juga nol), dan sisa umur serta interval perawatan besar kosong di semua kelas (K-28).

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan). Pada masukan ini semuanya tidak nol: utilisasi kapasitas normal (0,82; K-31), jumlah kebutuhan awak semua kelas (K-33), hari kalender, umur ekonomis unit di bulan ada pembelian (tronton dan tangki 120; K-28a), sisa umur saldo pembuka truk engkel (40), umur aset dan masa sewa (K-62, K-64).
