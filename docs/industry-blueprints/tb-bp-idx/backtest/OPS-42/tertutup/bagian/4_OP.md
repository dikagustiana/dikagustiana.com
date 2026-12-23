
## O. Pos rincian, akun TB, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos dihitung per bulan (bukan kumulatif) menurut kebijakan yang dirujuk. Label registry E1 memakai kata gudang ("gudang" = depot, "prinsipal" = pemasok, "unit" = liter atau kg, "jam alat" = jam pompa). Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.OPS42.PEMENUHAN_ALOKASI | Tingkat pemenuhan (K-10) = min(1; alokasi ÷ jumlah volume dibutuhkan semua segmen produk itu), sama untuk kedua segmen, juga di sel tanpa volume; **tidak** memuat skenario volume. |
| L2.E1.VOL_JUAL_BP | Volume jual per produk × segmen (K-10) = dibutuhkan × pemenuhan × (1 + skenario volume), yaitu yang diterima pelanggan; **tidak** termasuk susut angkut. |
| L2.E1.PDPT_NETO | Pendapatan kotor − potongan per produk × segmen (K-14), tanpa PPN; **tidak** dikurangi komisi, insentif, dan biaya angkut. |
| L2.E1.UNIT_SUSUT | Unit susut per produk (K-24) = (susut tangki + susut angkut) × unit terjual; **tidak** termasuk susut terima. |
| L2.E1.STOK_TARGET | Target stok akhir per produk (K-25), dari unit terjual bulan **berikut**; Maret memakai penjualan Maret. |
| L2.E1.BELI_UNIT | Unit ditebus per produk (K-25) = kebutuhan unit layak ÷ (1 − susut terima); **termasuk** unit yang diklaim saat terima. |
| L2.E1.BELI_RP | Nilai pembelian per produk (K-26) = unit ditebus × harga beli; **tidak** dikurangi rabat, klaim, dan kompensasi, tanpa PPN. |
| L2.E1.RABAT_BELI_RP | Rabat pembelian per produk (K-27) = nilai pembelian × jumlah (porsi pemasok × persen rabat); **tidak** termasuk insentif dan **tidak** dikurangi klaim ditolak. |
| L2.E1.HPP_UNIT | Biaya rata-rata per unit (K-28), sesudah rabat, klaim saat terima, dan kompensasi; **tidak** termasuk biaya depot dan biaya angkut. |
| L2.E1.HPP_BARANG | Beban pokok barang terjual per produk (K-28) = unit terjual × biaya rata-rata; **tidak** termasuk beban susut, insentif, dan biaya layan. |
| L2.E1.SALDO_DAGANG | Saldo persediaan Rp akhir per produk (K-28); **tidak** termasuk persediaan solar, ban, dan pelumas armada. |
| L2.E1.KLAIM_TERHITUNG | Klaim, insentif, kompensasi, dan rabat per pemasok (K-28c), **sebelum** klaim ditolak. |
| L2.E1.PIUTANG_PRINSIPAL | Saldo piutang klaim per pemasok (K-28c) = (klaim terhitung − klaim ditolak) × hari tagih ÷ hari kalender; **tidak** termasuk uang muka tebusan. |
| L2.E1.BUNGA_PEMBIAYAAN | Bunga pembiayaan stok (K-28d) dari saldo **akhir bulan lalu**; **tidak** termasuk bunga revolver dan kredit investasi. |
| L2.E1.UNIT_AKTIVITAS | Unit ditangani per produk × aktivitas (K-21); arus masuk memakai unit **ditebus**, bukan unit layak; liter dan kg tidak dikonversi. |
| L2.E1.UTILISASI | Utilisasi per aktivitas depot (K-22) = yang terbesar dari tiga rasio; **tidak** dibatasi 1 dan **tidak** memuat utilisasi ruang tangki. |
| L2.E1.UTIL_RUANG | Utilisasi ruang tangki (K-23), dari stok **akhir** × ruang per unit; **tidak** dari stok rata-rata. |
| L2.E1.FAKTOR_SERAP | Faktor serap depot (K-31) = min(1; utilisasi acuan ÷ 0,80); **tidak** terkait faktor serap armada. |
| L2.E1.UPAH_VARIABEL | Upah borongan depot (K-52) sesudah indeks upah, seluruhnya sebelum dibagi porsi 40/60; **tidak** termasuk premi trip armada, gaji bulanan, dan biaya shift (tidak ada). |
| L2.E1.OVH_PRODUK | Biaya gudang per produk (K-32) = alokasi sepuluh pool + bagian bertarif; **tidak** termasuk beban kapasitas menganggur dan upah layan. |
| L2.E1.BIAYA_LAYAN | Biaya gudang dan layan per produk (K-34) = upah layan langsung (40% SDM LANGSUNG) + biaya gudang; **tidak** termasuk beban kapasitas menganggur dan biaya armada. |
| L2.E1.IDLE | Beban kapasitas menganggur depot (K-31); **tidak** termasuk bagian armada. |
| L3.OPS42.TRIP_BBM | Trip truk tangki per segmen (K-150) = volume BBM industri **sebelum** skenario volume ÷ (1 − susut angkut) ÷ muatan efektif; pecahan; trip dasar, **tidak** memuat skenario volume (faktornya masuk di K-112). |
| L3.OPS42.TRIP_GAS | Trip truk dan skid gas per segmen (K-150), LPG tabung **dan** gas curah, **sebelum** skenario volume; pecahan; trip dasar, **tidak** memuat skenario volume (faktornya masuk di K-112). |
| L2.E6.UNIT_HARI_SIAP | Unit-hari siap per kelas (K-111), dari armada **akhir bulan lalu**; unit yang masuk bulan itu **tidak** ikut; tabung nol. |
| L2.E6.JARAK_TOTAL | Jarak total per kelas (K-120), **termasuk** km tanpa muatan. |
| L2.E6.PAKAI | Pemakaian rencana per kelas × input (K-121) dalam liter atau satuan, **termasuk** selisih pemakaian; **tidak** termasuk tambahan stok. |
| L2.E6.BELI_UNIT | Pembelian per input (K-122) dalam satuan = pemakaian + target stok − stok lalu; **tidak** termasuk produk depot. |
| L2.E6.SALDO_BAHAN | Saldo persediaan per input akhir bulan dalam rupiah (K-123); **tidak** termasuk stok depot. |
| L2.E6.BEBAN_BBM | Beban solar per kelas (K-123) = pemakaian × harga rata-rata; **tidak** termasuk ban dan pelumas. |
| L2.E6.BEBAN_SERVIS | Servis per kelas (K-126) = (km total × tarif + unit tersedia × tarif bulanan) × indeks inflasi; **tidak** termasuk ban, pelumas, dan perbaikan darurat. |
| L2.E6.BEBAN_UJ | Uang jalan per kelas (K-124) sesudah indeks inflasi; **tidak** termasuk premi trip (upah) dan solar; dibayar tunai lewat kasbon, jadi tidak berakrual, berutang, atau berPPN masukan. |
| L2.E6.UPAH_VARIABEL | Premi trip armada (K-52) sesudah indeks upah, seluruhnya sebelum dibagi porsi 40/60; **tidak** termasuk upah borongan depot dan gaji bulanan. |
| L2.E6.UTIL_ARMADA | Utilisasi armada (K-131) = unit-hari terpakai ÷ unit-hari siap, truk tangki dan truk gas digabung; tabung **tidak** memengaruhi. |
| L2.E6.UPAH_ARMADA | Upah awak per kelas (K-133) = 60% SDM LANGSUNG menurut kebutuhan awak; **tidak** termasuk bagian depot. |
| L2.E6.OVH_ARMADA | Overhead per kelas (K-132) = alokasi sembilan pool + bagian bertarif; **tidak** termasuk beban kapasitas menganggur dan penyusutan unit baru; tabung nol. |
| L2.E6.HPP | Beban pokok per kelas (K-137), **termasuk** perbaikan darurat bruto dan penyusutan unit baru; **tidak** termasuk beban kapasitas menganggur dan klaim asuransi. |
| L2.E6.IDLE | Beban kapasitas menganggur armada (K-131); **tidak** termasuk bagian depot. |
| L2.E6.ASET_UNIT_SALDO | Nilai buku akhir unit baru per kelas (K-128); **tidak** termasuk truk dan tabung lama di register dan **tidak** berkurang oleh tabung keluar. |
| L2.IF.OVH_TUNAI | Overhead tunai gabungan (K-152) = pool tunai kedua engine + servis + perbaikan darurat; **tidak** termasuk uang jalan, beban umum, promosi, SDM, penyusutan, solar, ban, dan pelumas. |

### O.2 Isi akun TB

Saldo TB akun laba rugi = jumlah arus Januari sampai bulan itu (tidak ada saldo pembuka laba rugi). Tanda mengikuti `KONTRAK.md`: debit positif, kredit negatif; pendapatan bersaldo kredit, kecuali akun potongan (debit). Tidak ada eliminasi (K-153), jadi angka sebelum dan sesudah eliminasi sama. TB tidak seimbang menurut fungsi: biaya SDM, penyusutan, dan pool kedua engine dicatat menurut sifat, dan bagian tetap yang tidak terserap dicatat **sekali lagi** di `IDLE`. Biaya layan per produk, upah awak, dan overhead per kelas tidak punya akun sendiri. Akun `HPP` hanya memuat beban pokok barang terjual depot, bukan beban pokok penjualan di laporan.

Kontrol TB: jumlah semua akun neraca = 0, dan jumlah akun laba rugi **tanpa `IDLE`** = − laba bersih kumulatif sejak Januari. `IDLE` satu-satunya akun yang mencatat ulang biaya tanpa akun lawan.

| Akun | Engine atau lapis | Isi (arus bulanan yang dijumlah) |
|---|---|---|
| PENJ_DAGANG | E1 | pendapatan kotor (K-10), kredit |
| POTONGAN | E1 (E6 nol) | potongan (K-11), debit |
| HPP | E1 | beban pokok barang terjual semua produk (K-28); **tidak** memuat beban pokok armada |
| SUSUT_SELISIH | E1 | beban susut tangki dan angkut (K-28) |
| IDLE | E1 + E6 | beban kapasitas menganggur kedua engine (K-31, K-131) |
| BEBAN_KLAIM_TOLAK | E1 | klaim ditolak semua pemasok (K-28c) |
| PENGURANG_PRINSIPAL | E1 | insentif pemasok (K-28b), **kredit** |
| BEBAN_BUNGA_STOK | E1 | bunga pembiayaan stok (K-28d) |
| GDG_LISTRIK, GDG_AIR, GDG_PEML_ALAT | E1 | pool 4, 5, 6 depot: bagian dasar + bagian bertarif |
| GDG_PEML_BANG, GDG_KEAMANAN, GDG_MUTU, GDG_ASURANSI | E1 | pool 7 (tangki), 8 (keamanan), 9 (tera dan dipping), 10 (asuransi) depot |
| ARM_BBM, ARM_BAHAN_AWAT | E6 | beban solar; beban ban dan pelumas (K-123) |
| ARM_UJ, ARM_SERVIS, ARM_DARURAT | E6 | K-124, K-126, K-127 (bruto) |
| ARM_PENY_UNIT | E6 | penyusutan unit armada baru (K-128) |
| ARM_PDPT_KLAIM | E6 | klaim asuransi yang pulih (K-127), kredit |
| OVH_ARM_ASURANSI, OVH_ARM_IZIN, OVH_ARM_TELEMATIKA, OVH_ARM_RT | E6 | pool 4, 5, 7, 9 armada |
| OVH_ARM_BENGKEL, OVH_ARM_UTILITAS | E6 | pool 6 dan 8 armada: bagian dasar + bagian bertarif |
| UPAH_HARIAN | lapis umum, isi dari E1 + E6 | upah borongan depot + premi trip armada, sebelum dibagi 40/60 (K-52) |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | lapis umum | kelima kelompok, sebelum dibagi ke engine (K-51 sampai K-55); GAJI_POKOK memuat tunjangan dan lembur |
| PENY, PENY_ROU | lapis umum | penyusutan register dan aset hak guna, semua tujuan (K-62, K-64); **tidak** termasuk unit armada baru |
| KOMISI, PROMOSI, LISTING, CKPN_BEBAN | lapis umum | K-41, K-42, K-43, K-90 |
| GA_SEWA_KANTOR, GA_UTIL_KANTOR, GA_KOMUNIKASI, GA_ATK, GA_PROFESIONAL, GA_TI, GA_BANK | lapis umum | pos beban umum tunai, kedua departemen (K-45); pos GA_ lain nol |
| IMBALAN, AMORT_PREPAID, JASA_MANAJEMEN | lapis umum | K-57, K-65, alokasi biaya bersama entitas (K-45) |
| BUNGA_BANK, BUNGA_SEWA, PDPT_BUNGA | lapis umum | bunga kredit investasi dan revolver (K-70, K-71); K-64; K-100 (kredit) |
| LABA_JUAL_ASET, LAIN_LAIN, PROVISI_BEBAN | lapis umum | laba pelepasan register (kredit, K-63); input lain-lain (kredit); beban provisi (debit, K-67) |
| PAJAK_KINI, PAJAK_TANGGUHAN | lapis umum | K-83, K-85 |
| KLAIM, RETUR, PROMO_RAFAKSI, PDPT_JASA, HPP_JASA, RUSAK_RETUR, AFKIR, BEBAN_NRV, VARIANS, VARIANS_GUDANG, JUAL_KHUSUS, KIRIM, KIRIM_BBM, KIRIM_PERAWATAN, KIRIM_TOL, KIRIM_JASA, BIAYA_SALURAN, BEBAN_GARANSI, ARM_PDPT_DASAR, ARM_PDPT_TAMBAHAN, ARM_PDPT_LEWAT, ARM_RUTE, ARM_TANGANI, ARM_SEWA_VENDOR, ARM_AMORT_DOCKING, ARM_INPUT_LAIN, PPH_FINAL, SELISIH_KURS, DERIVATIF_LR | — | nol di masukan ini |

Akun neraca: saldo akhir pos yang bersangkutan (aset debit, liabilitas dan ekuitas kredit). Catatan khusus:
- `PERS_DAGANG` = persediaan produk depot; `ARM_PERS_OPS` = solar, ban, dan pelumas; `PIUTANG_PRINSIPAL` = piutang klaim pemasok; `UM_PRINSIPAL` = uang muka tebusan; `UTANG_PEMBIAYAAN` = pembiayaan stok; `ARM_UM_OPS` = kasbon; `ARM_PIUTANG_KLAIM` = piutang klaim asuransi (K-127: klaim bulan itu ditambah sisa klaim bulan lalu yang belum cair); `ARM_ASET_UNIT` = nilai buku unit armada baru (neto, tanpa akun akumulasi).
- `UM_BELI` = uang muka pemasok lapis umum; `UM_JUAL` = uang muka pelanggan; `UTANG_BANK` = kredit investasi + revolver; `ASET_TETAP` dan `AKUM` = register lapis umum saja.
- `UTANG_PPN` = −(saldo PPN bertanda + PPN masukan kumulatif sejak Januari), dan `PPN_MASUK` = PPN masukan kumulatif (debit). `UTANG_PPH` = −(utang PPh bertanda + PPh 25 kumulatif), dan `PPH25` = PPh 25 kumulatif (debit).
- `ASET_PAJAK_TANGGUHAN` = saldo bertanda. `AKUM_OCI` = −akumulasi penghasilan komprehensif lain. `SALDO_LABA` = −saldo laba akhir (sudah memuat laba berjalan).
- `PENYISIHAN_PERS`, `ARM_DOCKING`, `K5_JAMINAN`, `PIUTANG_TALANGAN`, `UTANG_PPH_FINAL`, `DERIVATIF`, `KAS_DIBATASI_LAIN`, `ELIMINASI`, `MAP` nol.

### O.3 Pos memo yang tidak memengaruhi laporan

- **Tabung di tangan pelanggan** = saldo akhir bulan lalu + jumlah tabung keluar semua segmen − jumlah tabung kembali semua segmen (2.660; 2.600; 2.730). Putaran tabung = jumlah tabung kembali ÷ tabung beredar akhir bulan (K-110). Keduanya terpisah dari unit keluar K-110 dan tidak masuk laporan.
Input: L3.OPS42.TABUNG_KELUAR, L3.OPS42.TABUNG_KEMBALI.
Saldo awal: L3.OPS42.TABUNG_DI_PELANGGAN.
- Depot: pendapatan hilang karena alokasi, titik pesan, hari stok, PO terbuka, margin dan kontribusi per unit, bagian variabel beban pokok, semua cek.
- Armada: porsi unit kelolaan dilepas serta harga perolehan pembelian yang dilepas, yang masih dimiliki, dan yang disusutkan (langkah antara K-128 dan K-128a), kapasitas layanan, hari menganggur, hari tutup, beban pokok dan margin per trip dan per unit-hari, bagian variabel beban pokok, semua cek, termasuk cek hari klaim (nol selama hari klaim tidak melebihi hari kalender bulan itu ditambah bulan lalu; nol di ketiga bulan, K-127).
- Lapis khusus: spread, margin per unit setelah angkut (biaya angkut per unit = beban pokok semua kelas armada, tanpa kapasitas menganggur, ÷ unit terjual semua produk, satu angka untuk semua produk), hari penyesuaian harga, susut per unit, volume per trip terhadap kapasitas, hari piutang, penjumlah ulang pendapatan, beban pokok pembelian, nilai susut, persediaan, piutang klaim, aset tabung dan truk (nilai buku **seluruh** register lapis umum, termasuk aset kantor, tetapi tanpa unit baru K-128), modal tertanam, cek volume antar-engine.

Pembanding aktual kosong pada bulan BP, dan cek yang merujuknya tidak dinilai.
Input (kosong pada bulan BP): L3.OPS42.TABUNG_GUDANG, L3.OPS42.TABUNG_BENGKEL, L3.OPS42.DEPOSIT_TABUNG_GL, L3.OPS42.STOK_DIPPING, L3.OPS42.LITER_DO. Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**P-a Dimensi, anggota, dan atribut yang dipakai `masukan/anggota.csv`.**
- Segmen `c` (lapis umum, E1, dan E6, nama sama): `pelanggan industri`, `agen dan pangkalan`.
- E1, produk `p`: `BBM industri` (liter), `LPG tabung` (kg), `gas curah` (kg). Pemasok `r`: `pemasok utama`, `pemasok pendukung`.
- E1, aktivitas `s`: `bongkar dan terima` dan `timbun dan dipping` (atribut basis upah `BULANAN`), `pengisian dan muat` (`BORONG`).
- E1, lini jasa `v`: `jasa pendukung` (tanpa isian). Huruf `v` di E1 **bukan** kelas armada.
- E1, pool `g`, sepuluh dan **berurutan** seperti tabel K-29: `SDM tidak langsung`, `staf depot`, `penyusutan depot`, `listrik`, `air dan utilitas`, `pemeliharaan pompa`, `pemeliharaan tangki`, `keamanan depot`, `tera dan dipping`, `asuransi stok dan depot`. Urutan menentukan isi pool; porsi variabel diisi per nama.
- E6, kelas armada `v`: `truk tangki BBM` (membawa BBM industri), `truk dan skid gas` (membawa LPG tabung dan gas curah), `tabung beredar` (tabung 50 kg; tanpa trip, awak, dan unit-hari siap).
- E6, input `m`: `solar` (kelompok `BBM`), `ban` dan `pelumas` (kelompok `PERAWATAN`).
- E6, pool `g`, sembilan dan **berurutan** seperti tabel K-129: `sdm tidak langsung`, `staf armada`, `penyusutan armada`, `asuransi armada`, `izin dan uji berkala`, `pemeliharaan pool`, `telematika`, `utilitas pool`, `rumah tangga pool`.
- Lapis umum: kelompok SDM `k`: `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM`; tujuan `u`: `PABRIK`, `JUAL`, `UMUM`; departemen `d`: `keuangan`, `SDM dan umum`; fasilitas `f`: `kredit investasi` (BERJANGKA), `rekening koran` (REVOLVER); sewa `l`: `lahan pool truk` (PABRIK); aset `a` beratribut tujuan: `tangki timbun dan pipa depot`, `pompa, meter, dan filling plant`, `truk tangki dan truk gas`, `tabung gas lama`, `sistem otomasi tangki` (PABRIK), `kendaraan pemasaran` (JUAL), `peralatan kantor dan sistem` (UMUM).

Baris daftar anggota (tidak diisi angka): L2.E1.AKTIVITAS, L2.E1.PRODUK, L2.E1.KANAL, L2.E1.PRINSIPAL, L2.E1.LAYANAN, L2.E1.POOL, L2.E6.ARMADA, L2.E6.KANAL, L2.E6.BAHAN_OPS, L2.E6.POOL, L3.OPS42.PRODUK, L3.OPS42.KANAL, L3.OPS42.PRINSIPAL, L3.OPS42.ARMADA, L3.OPS42.KANAL_E6, L3.OPS42.BAHAN_OPS.

**P-b Pembagi yang bisa nol pada masukan ini dan perlakuannya.**
- Tabung beredar: trip per hari, kapasitas isi, isi per trip, unit-hari siap, dan jarak semuanya nol. Hasil bagi yang memakainya (unit-hari terpakai, utilisasi kelas, volume per trip terhadap kapasitas, angka per trip dan per unit-hari) bernilai nol.
- Unit kelolaan akhir bulan lalu nol: truk gas di ketiga bulan, truk tangki dan tabung di Januari dan Februari; porsi unit dilepas dan nilai buku per unit (K-128a) = 0.
- Armada tanpa pendapatan: rasio terhadap pendapatan armada nol.
- Gas curah × agen dan pangkalan: volume nol; pemenuhan tetap dihitung per produk (= 1).
- Tidak nol di masukan ini, sehingga perlakuan pembagi nol tidak terpakai: volume dibutuhkan per produk, stok pembuka per produk, 1 − susut angkut, 1 − susut terima, muatan efektif kedua kelas truk di kedua segmen, 1 − porsi km kosong, semua jumlah basis pool kedua engine, utilisasi normal kedua engine, kapasitas tangki, jam tersedia dan jam orang tersedia tiap aktivitas, jumlah kebutuhan awak.
- Lapis umum: masa manfaat dan sisa masa biaya dibayar di muka, masa sewa, diskonto, umur aset, dan hari kalender tidak nol.
