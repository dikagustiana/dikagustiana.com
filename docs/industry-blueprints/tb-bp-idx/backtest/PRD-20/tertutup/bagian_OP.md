## O. Pos rincian, akun TB laba rugi, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan. Satuan `unit` di `POS-RINCI.csv` berarti m³ papan untuk baris E3 dan buah mebel untuk baris E2.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.PRD20.HARGA_LANDED_E3 | Harga landed bahan E3 per satuan (K-25 butir 1) = harga pesanan + ongkos − potongan × porsi lot dipotong; **sebelum** dibagi (1 − susut terima) dan sebelum skenario bahan, jadi tidak sama dengan harga bahan kayu bulat. |
| L3.PRD20.HARGA_LANDED_E2 | Harga landed bahan E2 berkelompok BELI per satuan diterima (K-125 butir 1) = (harga pesanan + ongkos − potongan × porsi) ÷ (1 − susut terima); **nol** untuk papan kayu kering (INTERNAL), dan tidak dikali skenario bahan. |
| L3.PRD20.TRANSFER_HARGA | Harga transfer papan per m³ (K-142) = biaya rata-rata per m³ papan E3 bulan itu (K-35) ÷ (1 + skenario harga); **tidak** sama dengan harga jual papan ke pihak luar dan tidak dikurangi potongan. |
| L3.PRD20.TRANSFER_VOL | Volume transfer papan (K-142) = m³ papan yang **dibeli** E2 bulan itu ÷ (1 + skenario volume); **bukan** m³ papan yang dipakai E2 bulan itu. |
| L3.PRD20.BOM_KOTOR | Kayu kotor per unit masuk (K-124) = kayu bersih cutting list × faktor sisa; **sebelum** dikurangi porsi reject daur ulang dan sebelum selisih pemakaian kayu 2%. |
| L3.PRD20.HARGA_FOB | Harga ekspor per buah dalam rupiah (K-110) = harga kontrak USD × kurs bulan itu; **sebelum** potongan 1% dan klaim 0,6%, dan tidak dikali skenario harga. |
| L2.E3.PDPT_NETO | Pendapatan neto E3 per kanal (K-14): kotor − potongan − klaim − retur, **termasuk** kanal transfer (volume transfer × biaya per m³); **tidak** dikurangi eliminasi dan tidak termasuk penjualan sebetan. |
| L2.E3.VOL_PROD | Volume produksi papan kering dalam m³ (K-23) = jual kedua kanal + target stok − stok awal, minimal nol; **tidak** termasuk sebetan dan m³ yang hilang di rendemen. |
| L2.E3.INPUT_UNIT | Input produksi E3 (K-21): m³ kayu bulat masuk penggergajian = volume produksi ÷ 0,48; **termasuk** m³ yang kemudian menjadi sebetan dan susut, dan **tidak** dikalikan selisih pemakaian kayu 1%. |
| L2.E3.UTIL_PENENTU | Utilisasi tertinggi di antara dua tahap E3 (K-22), dari jam tersedia shift dasar; **tidak** memakai jam shift tambahan. |
| L2.E3.UPAH_VARIABEL | Upah borongan E3 (K-33 butir 1): m³ keluar penggergajian × 35.000 × indeks upah; **tidak** termasuk biaya shift tambahan (K-22a) dan tidak termasuk upah harian E2. |
| L2.E3.BELI_RP | Nilai pembelian bahan E3 per bahan (K-26) = satuan dibeli × harga bahan (sesudah dibagi susut terima), tanpa PPN; **tidak** termasuk PPN masukan. |
| L2.E3.ENERGI | Biaya energi proses papan (K-28), dari m³ **masuk** tahap, diindeks inflasi; **tidak** termasuk pool listrik pabrik (pool 4) dan bagian mengikuti kegiatannya. |
| L2.E3.KREDIT_IKUTAN | Kredit sebetan ke biaya papan (K-23a) = m³ sebetan terbentuk × nilai realisasi neto (160.000 × (1 − 15%)); **tidak** memakai harga jual penuh dan **tidak** sama dengan pendapatan sebetan. |
| L2.E3.PDPT_IKUTAN | Penjualan sebetan dan serbuk (K-15) = m³ terjual × harga jual penuh; **tidak** dikurangi beban olah dan jual 15% (beban itu di beban penjualan). |
| L2.E3.HPP_IKUTAN | Beban pokok sebetan terjual (K-23b) = m³ terjual × nilai rata-rata tertimbang persediaan sebetan; **tidak** sama dengan kredit sebetan bulan itu. |
| L2.E3.IDLE | Beban kapasitas menganggur E3 (K-31, K-32): bagian tetap pool E3 yang tidak terserap ditambah pool tanpa basis; **tidak** termasuk beban kapasitas menganggur E2. |
| L2.E3.OVH_PRODUK | Overhead papan (K-32): alokasi sepuluh pool (variabel + tetap terserap) + bagian mengikuti kegiatan (K-29a); **tidak** termasuk beban kapasitas menganggur, energi proses, dan upah langsung. |
| L2.E3.UPAH_PRODUK | Upah langsung papan (K-33 butir 2) = biaya SDM LANGSUNG seluruhnya × 0,35, **termasuk** 35% upah harian dan biaya shift E2; **tidak** termasuk bagian 65% yang dipikul mebel. |
| L2.E3.BIAYA_PROD | Biaya produksi papan (K-34) = bahan + upah langsung + energi + overhead − kredit sebetan; **tidak** termasuk perubahan barang dalam proses dan beban kapasitas menganggur. |
| L2.E3.HPP_UNIT | Biaya rata-rata per m³ papan jadi (K-35), dari saldo barang jadi awal + biaya selesai sesudah perubahan barang dalam proses; **tidak** termasuk beban kapasitas menganggur dan beban pokok sebetan. |
| L2.E3.HPP | Beban pokok papan (K-35) = volume jual kedua kanal × biaya rata-rata per m³, **termasuk** papan yang ditransfer; **tidak** dikurangi eliminasi dan tidak termasuk beban pokok sebetan. |
| L2.E3.IF_PDPT_INTERNAL | Penjualan internal E3 (K-142) = pendapatan neto kanal transfer × porsi internal 1; **tidak** termasuk penjualan papan ke pihak luar dan penjualan sebetan. |
| L2.E3.IF_HPP | Beban pokok E3 yang dikirim ke lapis umum (K-37) = beban pokok papan + beban kapasitas menganggur E3 + beban pokok sebetan; **sebelum** eliminasi penjualan internal. |
| L2.E2.PDPT_NETO | Pendapatan neto E2 per produk dan kanal (K-114): kotor − potongan − klaim − retur; **tidak** termasuk penjualan produk KW. |
| L2.E2.VOL_PROD | Volume produksi mebel jadi per produk dalam buah (K-123); **tidak** termasuk unit reject di stasiun. |
| L2.E2.INPUT_STASIUN | Unit masuk per produk dan stasiun E2 (K-121a); **tidak** sama dengan unit keluar stasiun (sesudah reject). |
| L2.E2.UTIL_PENENTU | Utilisasi tertinggi di antara empat stasiun E2 (K-122), dari jam tersedia shift dasar; **tidak** memakai jam shift tambahan. |
| L2.E2.BIAYA_SHIFT | Biaya shift tambahan per stasiun E2 (K-122a) = shift dibuka × biaya per shift × indeks upah; **tidak** termasuk upah harian dan borongan E2. |
| L2.E2.SHIFT_PRODUK | Biaya shift E2 yang dibebankan ke produk (K-133 butir 2), menurut porsi jam mesin produk di stasiun yang membuka shift; **tidak** dibagi menurut jam orang dan tidak termasuk biaya shift E3. |
| L2.E2.UPAH_VARIABEL | Upah harian dan borongan E2 (K-133 butir 1, jumlah atas produk): jam orang komponen dan finishing × 23.000 + unit keluar perakitan × 45.000, × indeks upah; **tidak** termasuk biaya shift tambahan dan tidak termasuk upah borongan E3. |
| L2.E2.UPAH_PRODUK | Upah langsung per produk mebel (K-133) = butir 1 + butir 2 + butir 3; jumlahnya = biaya SDM LANGSUNG × 0,65, **termasuk** 65% upah borongan E3 lewat butir 3. |
| L2.E2.PAKAI_M | Pemakaian per bahan E2 dalam satuan bahan (K-124) = jumlah atas produk dari input produksi × resep × (1 − porsi daur ulang) × (1 + selisih); **tidak** termasuk target stok. |
| L2.E2.BELI_UNIT | Pembelian satuan per bahan E2 (K-126) = pemakaian + target stok − stok awal, minimal nol; untuk papan sama dengan m³ transfer E3; **tidak** sama dengan pemakaian. |
| L2.E2.BELI_RP | Nilai pembelian bahan E2 per bahan (K-126) = satuan dibeli × harga bahan, tanpa PPN; papan dinilai pada harga transfer; **tidak** dikurangi penjualan internal (pengurangan itu baru di lapis umum, K-142). |
| L2.E2.ENERGI | Biaya energi proses per produk mebel (K-128), dari unit **keluar** stasiun, diindeks inflasi; **tidak** termasuk pool listrik pabrik E2. |
| L2.E2.OVH_PRODUK | Overhead per produk mebel (K-132): alokasi sepuluh pool E2 + bagian mengikuti kegiatan E2; **tidak** termasuk energi proses dan upah langsung. |
| L2.E2.PDPT_GRADE2 | Penjualan produk KW per produk (K-115) = (input produksi − volume produksi) × porsi KW × harga bersih KW; **tidak** dikurangi porsi daur ulang dan **tidak** mengurangi biaya produksi. |
| L2.E2.BIAYA_PROD | Biaya produksi per produk mebel (K-134) = bahan (termasuk papan pada harga transfer) + upah langsung + energi + overhead; **tidak** termasuk perubahan barang dalam proses. |
| L2.E2.HPP | Beban pokok per produk mebel (K-135) = volume jual × biaya rata-rata per buah; **tidak** dikurangi penjualan produk KW. |

### O.2 Isi akun TB laba rugi

Saldo TB akun laba rugi = jumlah arus Januari sampai bulan itu (tidak ada saldo pembuka laba rugi; horizon dalam satu tahun). Tanda mengikuti `KONTRAK.md`: debit positif, kredit negatif. Pendapatan bersaldo kredit, kecuali akun potongan, klaim, dan retur yang bersaldo debit. Akun pengurang beban juga bersaldo kredit.

TB **tidak** memuat eliminasi penjualan internal: akun penjualan dan beban pokok dicatat sebelum eliminasi (K-142), dan tidak ada akun eliminasi yang terisi. Jadi akun PENJUALAN dan HPP memuat transfer papan sebesar nilai yang sama. Keduanya saling menutup, jadi jumlah akun laba rugi tidak terpengaruh.

Biaya pabrik dicatat penuh **menurut sifatnya** di akun gaji, upah, BPJS, penyusutan, overhead, dan energi. Bagian yang bulan itu dibebankan ke produk dikeluarkan lagi dari beban lewat akun pengurang `BIAYA_DISERAP`, karena menjadi persediaan; ia baru menjadi beban lewat HPP saat barangnya terjual. Jadi biaya konversi **tidak** tercatat dua kali. Yang masih tercatat ulang hanya beban kapasitas menganggur: biayanya sudah ada di akun menurut sifat dan muncul sekali lagi di IDLE, akun reklasifikasi yang belum punya akun lawan.

| Akun | Engine atau lapis | Isi (arus bulanan yang dijumlah) |
|---|---|---|
| PENJUALAN | E3 + E2 | pendapatan kotor semua produk dan kanal kedua engine (K-10, K-110), **termasuk** kanal transfer E3 |
| POTONGAN, KLAIM, RETUR | E3 + E2 | K-11 sampai K-13, K-111 sampai K-113 (kanal transfer nol) |
| PDPT_SAMPINGAN | E3 + E2 | penjualan sebetan (K-15) + penjualan produk KW (K-115) |
| JUAL_KHUSUS | E3 | beban olah dan jual sebetan (K-15) |
| HPP | E3 + E2 | beban pokok per produk (K-35, K-135), sebelum eliminasi |
| HPP_IKUTAN | E3 | beban pokok sebetan (K-23b) |
| IDLE | E3 + E2 | beban kapasitas menganggur E3 (K-31, hanya Januari) + E2 (K-131, nol) |
| BIAYA_DISERAP | E3 + E2 | pengurang beban, **kredit (negatif)**: biaya konversi yang bulan itu dibebankan ke produk kedua engine = upah langsung (K-33 butir 2, K-133) + energi proses (K-28, K-128) + overhead per produk (K-32, K-132, termasuk bagian mengikuti kegiatan). **Tidak** termasuk biaya bahan (termasuk papan dari E3), beban kapasitas menganggur, dan perubahan barang dalam proses; **tidak** dikurangi kredit sebetan. Menurut produksi bulan itu, bukan penjualan |
| KAPITALISASI_BIAYA | E2 | nol: gaji pabrik yang dikapitalisasi menjadi aset pengembangan; porsi kapitalisasi kosong (K-117). Biaya konversi bukan di akun ini, melainkan di BIAYA_DISERAP |
| AFKIR, VARIANS | E3 + E2 | nol di masukan ini |
| ENERGI | E3 + E2 | energi proses (K-28, K-128), menurut sifat |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | E3 + E2 | pool 4, 5, 6 kedua engine: bagian dasar + bagian mengikuti kegiatan |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | E3 + E2 | pool 7 sampai 10 kedua engine |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | lapis umum | kelima kelompok, sebelum dibagi ke engine (K-51 sampai K-55) |
| UPAH_HARIAN | lapis umum, dari kedua engine | upah borongan E3 + biaya shift E3 (nol) + upah harian dan borongan E2 + biaya shift E2 (K-52) |
| IMBALAN, PROMOSI, LISTING, KIRIM, KOMISI, CKPN_BEBAN, AMORT_PREPAID | lapis umum | K-57, K-42, K-43, K-40, K-41, K-90, K-65 |
| GA_SEWA_KANTOR, GA_PROFESIONAL, GA_ATK | lapis umum | tiga pos beban umum tunai yang diisi (K-45); 11 akun GA lain nol |
| PENY, PENY_ROU | lapis umum | penyusutan register dan aset hak guna, semua tujuan (K-62, K-64) |
| BUNGA_BANK, BUNGA_SEWA, PDPT_BUNGA | lapis umum | K-70, K-71, K-64, K-100 |
| LABA_JUAL_ASET, LAIN_LAIN | lapis umum | K-63 (truk angkut, Maret), K-100 (Februari) |
| PAJAK_KINI, PAJAK_TANGGUHAN | lapis umum | K-83, K-85 (tangguhan nol) |
| JASA_MANAJEMEN, PROVISI_BEBAN, PPH_FINAL, SELISIH_KURS, DERIVATIF_LR | lapis umum | nol di masukan ini |
| akun blok tidak hidup (K18_*, K20_*, K3_*, BEBAN_NRV) | E3, E2 | nol (K-17, K-117); termasuk K3_BEBAN_HAK_BAHAN (hak ambil-atau-bayar bahan yang dipakai atau hangus) dan akun **neraca** K3_HAK_BAHAN (saldo uang mukanya) |

**Hubungan kontrol TB**, berlaku setiap akhir bulan:
- Jumlah semua akun neraca = nol (SALDO_LABA sudah memuat laba berjalan).
- Jumlah semua akun laba rugi = −(laba bersih kumulatif sejak Januari) + saldo akun IDLE. Tanpa akun IDLE, jumlahnya tepat minus laba bersih kumulatif. IDLE satu-satunya akun reklasifikasi yang terisi di paket ini.
- Besar BIAYA_DISERAP (tanpa tanda) = biaya SDM kelompok LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK (K-58) + penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64) + ketujuh akun OVH_ + ENERGI − IDLE, semuanya kumulatif dan untuk kedua engine bersama. Hubungan ini tidak berlaku per engine, karena biaya SDM dan penyusutan dibagi 0,35 dan 0,65 (K-141).
- BIAYA_DISERAP tidak sama dengan bagian konversi di beban pokok; selisihnya adalah perubahan barang dalam proses, barang jadi, dan persediaan papan di E2.

### O.3 Pos memo yang tidak memengaruhi laporan

Pos analisis berikut adalah memo, rasio, cek, atau penjumlah ulang. Pos ini tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo di kedua engine:**
- Kapasitas input per bulan, dengan dan tanpa shift tambahan; jam orang tersedia, dengan dan tanpa shift tambahan; kebutuhan operator per tahap atau stasiun = operator per lini × lini × (shift dasar + shift tambahan dibuka); tahap atau stasiun penentu.
- M³ atau unit keluar tahap; susut tak terpakai per tahap dan sebetan per tahap (E3).
- Harga neto per unit, laba kotor per unit, dan margin per produk; bagian variabel beban pokok, upah variabel per produk E3, dan overhead variabel per produk. Bagian variabel beban pokok membagi dengan volume produksi (tidak dijaga).
- Selisih tarif borongan per produk (nol).
- Cek: kapasitas input, kapasitas jam mesin, jam orang, rendemen, neraca massa per tahap dan sepanjang rantai (E3), kredit sebetan, mutasi bahan, barang jadi, sebetan, pita, cukai, cadangan, garansi, alokasi habis, dan upah utuh (E2). Cek neraca massa hanya bermakna di bulan aktual.
- Cek kebutuhan orang lapis umum = orang LANGSUNG (135) + pekerja harian kedua engine (4 + 15) − kebutuhan operator kedua engine; bila hasilnya positif dipakai nol. Di Februari dan Maret cek ini −9 karena shift tambahan komponen menambah kebutuhan operator 24 orang (6 × 4 lini). Cek ini tidak memengaruhi laporan.

**Memo di lapis khusus:**
- Per engine: harga jual bersih per unit, biaya per unit jadi, margin per unit, biaya bahan per m³ papan, biaya kayu bulat per m³ papan, rendemen kumulatif (volume produksi ÷ input produksi), energi, upah, kredit sebetan per m³ papan; biaya papan per buah mebel; biaya hardware, lem, dan cat per buah; overhead tetap terserap per unit (E3 dan E2); margin kotor per model mebel. Rasio dibagi volume produksi atau input produksi dan bernilai nol bila pembaginya nol.
- Cek kuantitas transfer (m³ jual kanal transfer − m³ papan dibeli E2) dan cek nilai transfer (penjualan internal E3 − pembelian papan E2 Rp): nol tiap bulan.
- Cek mutasi barang jadi, cek pemindahan biaya ke barang jadi, dan cek alokasi overhead per engine.
- Peta FSLI lapis khusus (pendapatan, bahan, upah langsung, overhead dan energi, kapasitas menganggur, persediaan, penjualan sampingan, persediaan sebetan). Peta ini hanya penjumlah ulang, bukan pos laporan.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai:
- E3: susut terukur per tahap, pemakaian bahan menurut buku besar, biaya produksi menurut buku besar dan kartu biaya.
- E2: pemakaian bahan menurut buku besar, biaya produksi menurut buku besar dan kartu biaya, pemakaian provisi garansi menurut buku besar.
- Lapis khusus: stok fisik bahan kedua engine; tally kayu bulat, papan, dan sebetan; m³ kayu keluar dan unit komponen menurut perintah kerja (pemakaian kayu lawan cutting list); volume terjual menurut faktur kedua engine; input, unit baik, reject, dan susut aktual kedua engine; kelompok akun GL overhead per engine.

Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L2.E3.SUSUT_UKUR, L2.E3.PAKAI_GL, L2.E2.PAKAI_GL, L2.E2.GARANSI_PAKAI_GL, L3.PRD20.STOK_FISIK_E3, L3.PRD20.STOK_FISIK_E2, L3.PRD20.KAYU_BULAT_AKT, L3.PRD20.PAPAN_AKT, L3.PRD20.SEBETAN_AKT, L3.PRD20.M3_KELUAR_AKT, L3.PRD20.UNIT_KOMPONEN_AKT, L3.PRD20.VOL_JUAL_AKT_E3, L3.PRD20.VOL_JUAL_AKT_E2, L3.PRD20.INPUT_AKT_E3, L3.PRD20.BAIK_AKT_E3, L3.PRD20.REJECT_AKT_E3, L3.PRD20.SUSUT_AKT_E3, L3.PRD20.INPUT_AKT_E2, L3.PRD20.BAIK_AKT_E2, L3.PRD20.REJECT_AKT_E2, L3.PRD20.SUSUT_AKT_E2, L3.PRD20.KELOMPOK_GL.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`). Lingkup `E3` dan `E2` mengisi dimensi engine itu; isinya menggantikan daftar di catatan baris DIMENSI lapis khusus.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kanal `c` | L1 | `penjualan kayu olahan ke pihak luar`, `transfer ke produksi mebel`, `ekspor per kontainer`, `pembeli lokal dan toko mebel`, `proyek dan institusi` (urutan ini) | K-140 |
| produk `p` | E3 | `papan kayu kering` | K-10 |
| kanal `c` | E3 | `penjualan kayu olahan ke pihak luar`, `transfer ke produksi mebel` | K-10, K-142 |
| tahap `s` | E3 | `penggergajian`, `pengeringan kiln` (**berurutan** hulu ke hilir); atribut basis upah `BORONG`, `BULANAN` | K-20, K-21, K-33 |
| bahan `m` | E3 | `kayu bulat`, `bahan penolong penggergajian` | K-24 sampai K-27 |
| energi `j` | E3 | `listrik`, `panas boiler` | K-28 |
| ikutan `b` | E3 | `sebetan dan serbuk` | K-15, K-23a, K-23b |
| pool `g` | E3 | `SDM tidak langsung`, `staf pabrik`, `penyusutan pabrik`, `listrik pabrik`, `air dan utilitas`, `pemeliharaan mesin`, `pemeliharaan bangunan`, `rumah tangga pabrik`, `mutu dan laboratorium`, `asuransi pabrik` | sepuluh pool K-29, **berurutan** |
| produk `p` | E2 | `mebel ruang makan`, `mebel ruang tidur`, `lemari dan rak` | K-110 |
| kanal `c` | E2 | `ekspor per kontainer`, `pembeli lokal dan toko mebel`, `proyek dan institusi` | K-110 |
| stasiun `s` | E2 | `komponen`, `perakitan`, `ampelas dan finishing`, `kemas` (**berurutan**); atribut basis upah `JAM`, `BORONG`, `JAM`, `BULANAN` | K-120, K-121a, K-133 |
| bahan `m` | E2 | `papan kayu kering` (atribut kelompok `INTERNAL`), `hardware dan fitting`, `lem`, `cat dan bahan finishing`, `amplas dan thinner`, `kemasan dan karton mebel` (atribut kelompok `BELI`) | K-124 sampai K-127 |
| energi `j` | E2 | `listrik`, `udara tekan` | K-128 |
| pool `g` | E2 | sepuluh nama yang sama dengan pool E3, urutan sama | K-129, **berurutan** |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | `lini gergaji dan kiln`, `mesin komponen CNC baru` (atribut `L1.11.TUJUAN=PABRIK`), `truk angkut` (`JUAL`), `peralatan kantor` (`UMUM`) | K-60 sampai K-63 |
| sewa `l` | L1 | `gudang kontainer sewaan`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E3.STASIUN, L2.E3.PRODUK, L2.E3.KANAL, L2.E3.BAHAN, L2.E3.JENIS_ENERGI, L2.E3.IKUTAN, L2.E3.POOL, L2.E3.KEMASAN, L2.E2.STASIUN, L2.E2.PRODUK, L2.E2.KANAL, L2.E2.BAHAN, L2.E2.JENIS_ENERGI, L2.E2.POOL (diisi lewat `anggota.csv` lingkup engine); L3.PRD20.PRODUK_E3, L3.PRD20.STASIUN_E3, L3.PRD20.BAHAN_E3, L3.PRD20.KANAL_E3, L3.PRD20.ENERGI_E3, L3.PRD20.IKUTAN_E3, L3.PRD20.PRODUK_E2, L3.PRD20.STASIUN_E2, L3.PRD20.BAHAN_E2, L3.PRD20.KANAL_E2, L3.PRD20.ENERGI_E2 (catatannya diganti `anggota.csv`). Dimensi kemasan beredar `q` E3 tidak punya anggota (K-17).
Input (daftar anggota lapis umum): L1.1.PERIODE (dari `periode.csv`), L1.9.KELOMPOK, L1.10.TUJUAN, L1.10.DEPT, L1.11.ASET, L1.12.SEWA, L1.12.FASILITAS (lewat `anggota.csv` lingkup L1). L1.16.MAP_GL dan L1.18.ENTITAS tidak punya anggota: pemetaan GL hanya untuk bulan aktual, dan tidak ada alokasi antarentitas (K-45).

Hal yang berlaku untuk tabel di atas:
- Basis upah ditulis dua kali dengan nilai sama: sebagai atribut anggota `s` dan sebagai isian (L2.E3.BASIS_UPAH; L2.E2.BASIS_UPAH untuk komponen, finishing, dan kemas; L3.PRD20.BASIS_UPAH_RAKIT untuk perakitan). Nilai teks ditulis persis `JAM`, `BORONG`, atau `BULANAN`.
- Kelompok bahan E2 juga ditulis dua kali dengan nilai sama: sebagai atribut anggota `m` E2 dan sebagai isian L3.PRD20.KELOMPOK_BAHAN_E2. Nilai teks persis `BELI` atau `INTERNAL`. Hanya bahan `BELI` yang harganya dibentuk dari harga pesanan (K-125).
- Nama anggota `papan kayu kering` dipakai tiga kali dan harus persis sama: produk E3, bahan E2, dan indeks yang dirujuk tautan transfer (K-142). Nama kanal `transfer ke produksi mebel` juga harus persis sama di lingkup L1 dan E3.
- Dimensi `g` dipakai dua engine dengan nama yang sama; porsi variabel, dasar, dan tarif pool diisi per engine, di baris engine masing-masing.
- Bahan, energi, dan tahap kedua engine adalah daftar terpisah walaupun ada nama yang sama (`listrik`). Harga energi diisi per engine.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol). Pada masukan ini tidak ada pembagi dijaga yang bernilai nol pada pos laporan atau pos rinci. Jaga ini berlaku antara lain untuk:
- harga rata-rata bahan, biaya rata-rata per unit barang jadi, dan nilai rata-rata sebetan (K-27, K-35, K-23b, K-127, K-135);
- harga bahan E3 bila (1 − susut terima) nol (K-25) dan harga landed E2 bila (1 − susut terima) nol (K-125);
- harga transfer dan volume transfer bila (1 + skenario harga), (1 + skenario bahan), atau (1 + skenario volume) nol (K-142);
- utilisasi tahap atau stasiun bila jam tersedia nol; shift tambahan bila jam per shift nol (K-22a, K-122a);
- alokasi pool dan bagian mengikuti kegiatan bila jumlah basis nol (K-29a, K-32, K-129a, K-132);
- pembagian biaya shift E2 ke produk bila jam mesin stasiun nol (K-133 butir 2);
- rasio memo lapis khusus dan harga neto per unit. Rasio pemakaian kayu lawan cutting list (memo) membagi dengan unit komponen aktual × kayu kotor; pembagi itu nol di ketiga bulan BP (aktual kosong), dan hasilnya nol;
- nilai rata-rata pita, pungutan melekat, dan cadangan (blok kosong, K-17, K-117).

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan). Pada masukan ini semuanya tidak nol, dan perhitungan tangan memakainya apa adanya:
- E3: hasil kali rendemen tahap hilir (K-21); utilisasi kapasitas normal E3 (K-31); jumlah jam orang papan (K-33); jumlah biaya produksi (pembagi varians, K-36); volume produksi papan (memo bagian variabel beban pokok).
- E2: hasil kali (1 − reject) stasiun hilir (K-121a); utilisasi kapasitas normal E2 (K-131); jumlah jam orang semua produk E2 (K-133 butir 3); jumlah biaya produksi (K-136); volume produksi tiap produk (memo).
- Lapis umum: hari kalender (dari `periode.csv`); umur aset dan masa sewa (K-62, K-64).
