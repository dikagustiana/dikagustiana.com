## O. Pos rincian, akun TB laba rugi, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L2.E4.POP | Pokok hidup akhir bulan per blok (K-119) = awal + ditanam (bruto) − mati (termasuk bibit afkir) − culling − panen; **tidak** dikali porsi bulan. |
| L2.E4.EKOR_HARI | Pokok-hari terisi per blok (K-120), dengan mutasi bersih × porsi bulan 0,5; **tidak** dikali porsi tanaman menghasilkan (itu pokok-hari produktif). |
| L2.E4.UMUR | Umur blok akhir bulan dalam hari (K-121); di bulan tanam blok itu = umur tanam + hari kalender × porsi bulan, **tidak** dirata-ratakan dengan pokok lama. |
| L2.E4.HASIL_KG | Kg TBS dipanen per blok (K-122) = pokok-hari produktif × janjang per pokok per hari × BJR; **tidak** dikurangi susut pengolahan 1% (K-136a). |
| L2.E4.JAM_ORANG_H | Jam orang dibutuhkan per blok (K-123a) = pokok-hari terisi × jam orang per pokok-hari dari isian pokok per hektare; **tidak** dikurangi jam tersedia. |
| L2.E4.JAM_KURANG | Jam kurang per hamparan (K-123a), minimal nol; **tidak** saling menutup antarhamparan dan tidak dikali tarif. |
| L2.E4.SALDO_HASIL | Saldo persediaan TBS di kebun akhir bulan dalam rupiah (K-136b); **tidak** termasuk TBS kebun sendiri yang sudah diterima PKS (itu persediaan bahan PKS, K-27). |
| L2.E4.UPAH_VARIABEL | Upah harian dan borongan **kebun** (K-52 butir 2) = (jam kurang × tarif jam + pokok-hari hamparan × tarif borongan per pokok-hari) × indeks upah; **tidak** termasuk upah harian dan borongan PKS. |
| L2.E4.PAKAI_M | Pemakaian pupuk (kg) dan herbisida (liter) semua blok (K-125), termasuk selisih pemakaian; **tidak** termasuk target stok. |
| L2.E4.BELI_RP | Nilai pembelian pupuk dan herbisida (K-126), tanpa PPN; **tidak** termasuk pembelian bibit (K-128). |
| L2.E4.UTIL_RATA | Utilisasi rata-rata kebun (K-123) = jumlah pokok-hari terisi ÷ jumlah kapasitas pokok-hari hamparan; **tidak** sama dengan rata-rata utilisasi per hamparan. |
| L2.E4.UPAH_H | Upah langsung per blok (K-133) = biaya SDM LANGSUNG seluruhnya × 0,65 × porsi jam orang blok; **termasuk** upah harian dan borongan kedua engine; **tidak** termasuk bagian PKS 0,35. |
| L2.E4.OVH_H | Overhead per blok (K-132) = alokasi sembilan pool (variabel + tetap terserap) + bagian mengikuti kegiatan; **tidak** termasuk pupuk, upah langsung, dan beban kapasitas menganggur. |
| L2.E4.KAPITAL | Biaya blok yang dikapitalisasi ke aset biologis (K-134); **tidak** termasuk pembelian bibit. |
| L2.E4.KEMATIAN_RP | Beban kematian pokok per blok (K-135 butir 3) = (pokok mati + culling) × biaya per pokok; **termasuk** bibit afkir saat tanam. |
| L2.E4.AMORT | Amortisasi tanaman menghasilkan ke biaya TBS (K-135 butir 7); **tidak** termasuk penyusutan aset tetap register dan tidak masuk penyusutan total. |
| L2.E4.BIO_BIAYA | Saldo aset biologis per blok menurut biaya akumulasi (K-135 butir 8); **tidak** termasuk penyesuaian nilai wajar (nol). |
| L2.E4.HPP_KG | Biaya rata-rata per kg TBS (K-136b) = (saldo awal + biaya masuk) ÷ (stok awal + TBS jadi); sama dengan harga transfer ke PKS dan harga bahan TBS kebun sendiri; **tidak** termasuk refaksi PKS. |
| L2.E4.JUAL_P | Kg TBS terjual ke kedua kanal (K-136b), **termasuk** yang ditransfer ke PKS sendiri; **tidak** termasuk susut persediaan. |
| L2.E4.IF_HPP | Beban pokok kebun yang dikirim ke lapis umum (K-137), **sebelum** eliminasi; termasuk beban kematian dan susut TBS; **tidak** termasuk amortisasi dan biaya blok tanaman menghasilkan yang masih di persediaan TBS. |
| L2.E3.VOL_PROD | Produksi CPO (kg) (K-23) = jual + target stok + susut tangki − stok awal; **tidak** termasuk produk ikutan. |
| L2.E3.INPUT_UNIT | TBS diolah (kg masuk sterilisasi) (K-21 butir 4); **tidak** sama dengan TBS dibeli (beda karena stok TBS di PKS) dan **tidak** termasuk jasa angkut. |
| L2.E3.UTIL_PENENTU | Utilisasi tertinggi di antara tiga tahap PKS (K-22), dari jam tersedia shift dasar; **tidak** terkait utilisasi kebun. |
| L2.E3.FAKTOR_SERAP | Faktor serap overhead tetap PKS (K-31), paling besar 1; **tidak** terkait faktor serap kebun. |
| L2.E3.UPAH_VARIABEL | Upah harian dan borongan **PKS** (K-52 butir 1) = (jam orang pengepresan × tarif jam + kg keluar klarifikasi × 25) × indeks upah; **tidak** termasuk biaya shift tambahan dan upah kebun. |
| L2.E3.PAKAI_M | Pemakaian per bahan PKS (kg) (K-24) = TBS diolah × porsi bahan × (1 + selisih); **tidak** termasuk target stok. |
| L2.E3.HARGA_BAHAN | Harga per kg bersih sesudah refaksi dan skenario (K-25); untuk TBS kebun sendiri sama dengan biaya per kg TBS kebun; **tidak** termasuk PPN. |
| L2.E3.BELI_RP | Nilai pembelian bahan PKS (K-26), **termasuk** TBS kebun sendiri sebelum eliminasi; **tidak** termasuk pembelian kebun. |
| L2.E3.VOL_IKUTAN | Kg produk ikutan terbentuk per jenis (K-23a); **tidak** sama dengan kg terjual (K-23b). |
| L2.E3.PDPT_IKUTAN | Penjualan produk ikutan per jenis (K-15) = kg terjual × harga penuh; **tidak** dikurangi beban olah dan jual dan tidak dinilai pada NRV. |
| L2.E3.SALDO_IKUTAN | Saldo persediaan produk ikutan per jenis (K-23b) pada nilai rata-rata NRV; **tidak** termasuk CPO. |
| L2.E3.KREDIT_IKUTAN | Kredit produk ikutan ke biaya CPO (K-23a) = kg terbentuk × NRV, dijumlah atas jenis; **tidak** memakai kg terjual. |
| L2.E3.OVH_PRODUK | Overhead CPO (K-32) = sepuluh pool (variabel + tetap terserap) + bagian mengikuti kegiatan; **tidak** termasuk beban kapasitas menganggur, energi, dan upah langsung. |
| L2.E3.BIAYA_PROD | Biaya produksi CPO (K-34) = bahan + upah langsung + energi + overhead − kredit produk ikutan; **tidak** termasuk perubahan barang dalam proses. |
| L2.E3.HPP_UNIT | Biaya rata-rata per kg CPO (K-35), sesudah perubahan barang dalam proses; **tidak** termasuk beban kapasitas menganggur dan susut tangki. |
| L2.E3.IDLE | Beban kapasitas menganggur PKS (K-31, K-32); **tidak** termasuk beban kapasitas menganggur kebun. |
| L2.E3.IF_HPP | Beban pokok PKS yang dikirim ke lapis umum (K-37) = beban pokok CPO + menganggur + susut tangki + beban pokok produk ikutan; **tidak** dikurangi eliminasi. |
| L2.IF.PDPT_INTERNAL | Penjualan internal TBS (K-142) = pendapatan neto kanal `PKS sendiri` × porsi internal 1; **tidak** termasuk TBS ke pabrik pihak ketiga. |
| L2.IF.UPAH_VARIABEL | Upah harian dan borongan yang masuk kelompok LANGSUNG (K-52 butir 3) = PKS + biaya shift (nol) + kebun; **tidak** termasuk gaji bulanan. |

### O.2 Isi akun TB laba rugi

Saldo TB akun laba rugi = jumlah arus Januari sampai bulan itu (tidak ada saldo pembuka laba rugi; horizon dalam satu tahun). Tanda mengikuti `KONTRAK.md`: debit positif, kredit negatif; akun pendapatan bersaldo kredit (negatif) bila hasilnya pendapatan, akun potongan dan klaim bersaldo debit; laba pelepasan yang rugi tampil debit. TB **tidak** memuat eliminasi penjualan internal: penjualan TBS ke PKS sendiri ada di akun penjualan dan beban pokoknya ada di akun beban pokok (K-142). Biaya gaji, penyusutan, overhead, dan energi dicatat menurut sifat; bagian yang sudah masuk biaya CPO dan biaya blok dikurangkan lagi lewat akun BIAYA_DISERAP, jadi tidak tercatat dua kali.

| Akun | Engine atau lapis | Isi (arus bulanan yang dijumlah) |
|---|---|---|
| PENJUALAN | E3 + E4 | pendapatan kotor CPO kedua kanal (K-10) + pendapatan kotor TBS kedua kanal (K-111), **termasuk** kanal PKS sendiri |
| POTONGAN | E3 | potongan FFA (K-11); potongan kebun nol |
| KLAIM | E3 | klaim ekspor (K-12) |
| RETUR | E3 + E4 | nol |
| PDPT_SAMPINGAN | E3 (+ E4) | penjualan produk ikutan (K-15) + penjualan pokok culling (nol) |
| JUAL_KHUSUS | E3 (+ E4) | beban olah dan jual produk ikutan (K-15) + beban penjualan khusus (nol) |
| HPP | E3 + E4 | beban pokok CPO (K-35) + beban pokok TBS terjual kedua kanal (K-136b), sebelum eliminasi |
| HPP_IKUTAN | E3 | beban pokok produk ikutan (K-23b) |
| AFKIR | E3 | susut tangki CPO (K-35) |
| IDLE | E3 + E4 | beban kapasitas menganggur PKS (K-31) + kebun (nol, K-131) |
| VARIANS | E3 + E4 | nol pada bulan BP |
| BIAYA_DISERAP | E3 + E4 | pengurang beban, saldo kredit (negatif): biaya konversi PKS (K-33, K-28, K-32) + biaya konversi kebun (K-133, K-132); komponen dan yang tidak termasuk di bawah tabel |
| ENERGI | E3 | energi proses (K-28), menurut sifat |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | E3 | pool 4, 5, 6 PKS: bagian dasar + bagian mengikuti kegiatan |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | E3 | pool 7 sampai 10 PKS |
| OVH_T_LISTRIK, OVH_T_SANITASI | E4 | pool 4 dan 6 kebun (listrik dan air emplasemen; pengendalian hama dan sanitasi): bagian dasar + bagian mengikuti kegiatan |
| OVH_T_PEML_KDG, OVH_T_RT_FARM, OVH_T_LAB_KESEHATAN, OVH_T_ASURANSI_TERNAK | E4 | pool 5, 7, 8, 9 kebun (pemeliharaan jalan dan jembatan; rumah tangga dan keamanan; riset agronomi; asuransi tanaman) |
| BEBAN_DEPLESI | E4 | beban kematian pokok (K-135 butir 3) |
| SUSUT_PERS | E4 | beban susut persediaan TBS (K-136b) |
| UNTUNG_NW | E4 | nol |
| K3_*, K18_*, BEBAN_NRV | E3 | nol |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | lapis umum | kelima kelompok, sebelum dibagi ke engine (K-51 sampai K-55) |
| UPAH_HARIAN | lapis umum, dari kedua engine | upah harian dan borongan PKS + kebun (K-52 butir 3) |
| IMBALAN, PROMOSI, CKPN_BEBAN, AMORT_PREPAID, JASA_MANAJEMEN | lapis umum | K-57, K-42, K-90, K-65, K-45 (jasa manajemen nol) |
| GA_SEWA_KANTOR sampai GA_LAIN_UMUM | lapis umum | 14 pos beban umum tunai (K-45) |
| KIRIM, KOMISI, LISTING | lapis umum | K-40, K-41, K-43 |
| PENY, PENY_ROU | lapis umum | penyusutan register dan aset hak guna, semua tujuan (K-62, K-64) |
| BUNGA_BANK, BUNGA_SEWA, PDPT_BUNGA | lapis umum | K-70, K-71, K-64, K-100 |
| LABA_JUAL_ASET, LAIN_LAIN, PROVISI_BEBAN | lapis umum | K-63, K-100, K-67 |
| PAJAK_KINI, PAJAK_TANGGUHAN | lapis umum | K-83, K-85 |
| PPH_FINAL, SELISIH_KURS, DERIVATIF_LR | lapis umum | nol di masukan ini |

**Akun BIAYA_DISERAP.** Biaya konversi yang bulan itu dibebankan ke produk PKS dan ke blok kebun, dicatat **kredit (negatif)**, kumulatif sejak Januari. Nilai per bulan adalah jumlah dua sumber:
1. PKS (E3): jumlah semua produk dari upah langsung (K-33) + energi proses (K-28) + overhead per produk (K-32). Ini biaya produksi K-34 tanpa bahan dan **sebelum** dikurangi kredit produk ikutan (K-23a).
2. Kebun (E4): jumlah semua blok dari upah langsung (K-133) + overhead per blok (K-132). Ini biaya blok K-134 tanpa bahan, seluruhnya, baik yang dikapitalisasi ke aset biologis maupun yang langsung menjadi biaya hasil.

Tidak termasuk: pupuk dan herbisida (K-127) serta bahan PKS (K-27), pembelian bibit (K-128) dan amortisasi aset biologis (K-135), dan beban kapasitas menganggur kedua engine. TBS yang dikirim ke PKS sendiri adalah bahan bagi PKS; upah kebun di dalamnya tidak dihitung lagi sebagai biaya konversi PKS. Nilainya mengikuti **produksi dan pekerjaan** bulan itu, bukan penjualan. Biaya ini kembali ke laba rugi lewat HPP, HPP_IKUTAN, AFKIR, SUSUT_PERS, dan BEBAN_DEPLESI saat barang terjual, susut, atau populasi mati; yang belum kembali masih berada di aset biologis tanaman dan persediaan.

**Hubungan kontrol TB.** Jumlah semua akun neraca = nol. Jumlah semua akun laba rugi = minus laba bersih kumulatif (K-100) + saldo IDLE. IDLE adalah satu-satunya akun reklasifikasi yang masih tanpa lawan di paket ini: overhead yang tidak terserap sudah tercatat di akun gaji, penyusutan, dan overhead, tidak ikut dikurangkan lewat BIAYA_DISERAP, lalu dicatat sekali lagi di IDLE. Penjualan internal tidak menimbulkan selisih, karena penjualan dan beban pokoknya sama-sama bruto di TB (K-142).

Akun K3_HAK_BAHAN (uang muka hak ambil-atau-bayar bahan, neraca) dan K3_BEBAN_HAK_BAHAN (beban ambil-atau-bayar bahan, laba rugi) ada di daftar akun tetapi nol, karena paket ini tidak punya kontrak ambil-atau-bayar.
Input (kosong di masukan ini): L2.E3.BAYAR_HAK_BAHAN, L2.E3.PAKAI_HAK_BAHAN, L2.E3.HANGUS_HAK_BAHAN.
Saldo awal (nol): L2.E3.SALDO_HAK_BAHAN.

### O.3 Pos memo yang tidak memengaruhi laporan

Pos analisis berikut adalah memo, rasio, cek, atau penjumlah ulang. Pos ini tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo di PKS (E3):**
- Kapasitas kg per bulan (shift dasar dan termasuk shift tambahan), jam orang tersedia, kebutuhan operator per tahap (orang per lini × lini × (shift dasar + shift tambahan)), tahap penentu.
- Susut tak terpakai (oil losses) per tahap, kg keluar tahap, produk ikutan per tahap, nilai produk ikutan.
- Harga neto per kg, margin per kg dan persen; bagian variabel beban pokok, upah variabel per produk, dan overhead variabel per produk. Bagian variabel beban pokok membagi dengan volume produksi.
- Cek: kapasitas kg dan jam mesin, jam orang, rendemen, neraca massa per tahap dan sepanjang rantai, kredit produk ikutan, mutasi bahan, barang jadi, produk ikutan, pita, cukai, cadangan, kemasan, alokasi habis. Cek massa hanya bermakna di bulan aktual.

**Memo di kebun (E4):**
- Kapasitas pokok-hari dan utilisasi per hamparan, orang per hamparan (jumlah ancak × orang per ancak), jam orang tersedia.
- Pokok masuk dan keluar kumulatif dan deplesi kumulatif (pokok keluar kumulatif ÷ pokok masuk kumulatif), janjang dipanen, kg TBS kumulatif, bobot hidup, pertambahan kg, rasio konversi pakan.
- Aset biologis tanaman belum menghasilkan dan tanaman menghasilkan secara terpisah (K-135), aset biologis total.
- Bagian variabel beban pokok TBS, overhead variabel per blok, harga neto per kg TBS.
- Cek: kapasitas hamparan, alokasi habis, bauran, mutasi bahan dan persediaan TBS.

**Memo di lapis khusus PRD-09 (rumus analisis, tidak menggerakkan laporan):**
- Biaya bibit per pokok (bulan tanpa tanam bernilai nol), biaya tanaman belum menghasilkan per hektare, luas tanaman belum menghasilkan dan menghasilkan, saldo tanaman belum menghasilkan, saldo tanaman menghasilkan, dan amortisasi tanaman menghasilkan total.
- Beban pemeliharaan (pupuk dan herbisida semua blok), biaya pemeliharaan per hektare ((pupuk + upah langsung blok) ÷ luas), janjang rata-rata per hamparan (dipakai tarif borongan, K-123b), kg TBS per hektare tanaman menghasilkan.
- **Beban panen dan angkut** = jumlah atas hamparan dari pokok-hari × tarif borongan per pokok-hari + biaya jasa angkut TBS yang dipakai PKS. Angka ini **tidak** dikali indeks upah, jadi berbeda dari upah borongan kebun di K-52 butir 2; ia hanya ringkasan dan tidak masuk laporan.
- Persediaan TBS gabungan (TBS di tiga persediaan bahan PKS + TBS di kebun), utang TBS plasma dan pihak ketiga (sudah termasuk dalam utang usaha bahan lapis umum), rendemen minyak (OER) dan rendemen inti (KER), utilisasi PKS, biaya olah per kg dan beban olah (upah langsung + energi + overhead CPO), margin CPO, kredit inti per kg, biaya CPO per kg, biaya TBS per kg CPO, biaya TBS kebun sendiri per kg, penyusutan dan amortisasi per kg CPO, hari stok CPO, persediaan CPO dan produk ikutan, pendapatan usaha (pendapatan neto CPO + produk ikutan + TBS ke pihak ketiga).
- Cek porsi biaya bersama (= porsi E4 + porsi E3 − 1), cek transfer TBS dalam kg (kg TBS ke PKS sendiri − kg TBS kebun sendiri dibeli PKS) dan dalam rupiah (penjualan internal − pembelian TBS kebun sendiri). Ketiganya nol di masukan ini.

**Memo di lapis umum:** biaya variabel dan tetap, kontribusi, titik impas, DOL, MOS; cek biaya bersama diserap; cek kebutuhan operator (orang LANGSUNG + pekerja harian kedua engine − kebutuhan operator kedua engine; negatif bila kurang, nol bila cukup); cek penyusutan per tujuan.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai:
- PKS: susut terukur per tahap, pemakaian bahan menurut buku besar, biaya produksi menurut buku besar dan kartu biaya, stok CPO menurut sounding tangki, restan TBS menurut hitung fisik.
- Kebun: pemakaian bahan menurut buku besar, biaya blok menurut kartu biaya dan buku besar, aset biologis menurut buku besar, rasio konversi pakan aktual.

Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L2.E3.SUSUT_UKUR, L2.E3.PAKAI_GL, L2.E3.COGM_GL, L2.E3.COGM_KARTU, L2.E4.PAKAI_GL, L2.E4.COGM_KARTU, L2.E4.COGM_GL, L2.E4.BIO_GL, L2.E4.FCR_AKTUAL, L3.PRD09.CPO_SOUNDING, L3.PRD09.TBS_RESTAN_FISIK.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`). Lingkup `E3` dan `E4` mengisi dimensi engine itu; isinya menggantikan daftar di catatan baris DIMENSI lapis khusus.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kanal `c` | L1 | `kilang dan pembeli domestik`, `pembeli ekspor`, `PKS sendiri`, `pabrik kelapa sawit pihak ketiga` (urutan ini) | kanal lapis umum (K-140) |
| kanal `c` | E3 | `kilang dan pembeli domestik`, `pembeli ekspor` | kanal CPO (K-10) |
| kanal `c` | E4 | `PKS sendiri`, `pabrik kelapa sawit pihak ketiga` | kanal TBS (K-110); PKS sendiri = transfer internal |
| produk `p` | E3 | `CPO` | satu-satunya produk PKS |
| tahap `s` | E3 | `sterilisasi dan perontokan`, `pengepresan dan pemisahan inti`, `klarifikasi dan pemurnian minyak` (**berurutan** hulu ke hilir); atribut basis upah `BULANAN`, `JAM`, `BORONG` | K-20 sampai K-23a, K-52 |
| ikutan `b` | E3 | `tandan kosong`, `inti sawit`, `cangkang` | K-15, K-23a, K-23b |
| bahan `m` | E3 | `TBS kebun sendiri`, `TBS plasma`, `TBS pihak ketiga`, `jasa angkut TBS`, `bahan kimia dan penolong PKS` | K-24 sampai K-27; nama TBS kebun sendiri dipakai rumus harga transfer |
| energi `j` | E3 | `listrik jaringan`, `solar` | K-28 |
| pool `g` | E3 | `SDM tidak langsung`, `staf PKS`, `penyusutan PKS`, `listrik PKS`, `air dan utilitas`, `pemeliharaan mesin`, `pemeliharaan bangunan`, `rumah tangga PKS`, `mutu dan laboratorium`, `asuransi PKS` | sepuluh pool K-29, **berurutan** |
| blok `h` | E4 | `blok tanaman belum menghasilkan`, `blok tanaman menghasilkan muda`, `blok tanaman menghasilkan prima`, `blok tanaman menghasilkan tua` | K-118 sampai K-136a |
| hamparan `s` | E4 | `hamparan tanaman belum menghasilkan`, `hamparan tanaman menghasilkan` | K-118, K-123 sampai K-123b |
| bahan `m` | E4 | `pupuk`, `herbisida dan pestisida` | K-124 sampai K-127; nama dipakai pengisi harga lapis khusus |
| produk `p` | E4 | `TBS panen kebun` | K-136a, K-136b; nama dipakai rumus harga transfer |
| pool `g` | E4 | `SDM tidak langsung`, `staf kebun`, `penyusutan kebun`, `listrik dan air emplasemen`, `pemeliharaan jalan dan jembatan`, `pengendalian hama dan sanitasi`, `rumah tangga dan keamanan kebun`, `riset agronomi dan analisa daun`, `asuransi tanaman` | sembilan pool K-129, **berurutan** |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | `mesin dan instalasi PKS`, `jalan jembatan dan bangunan kebun`, `boiler dan turbin baru` (atribut `L1.11.TUJUAN=PABRIK`), `truk tangki CPO` (`JUAL`), `peralatan kantor` (`UMUM`) | K-60 sampai K-63 |
| sewa `l` | L1 | `tangki timbun sewaan`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E3.STASIUN, L2.E3.IKUTAN, L2.E3.PRODUK, L2.E3.KANAL, L2.E3.POOL, L2.E3.BAHAN, L2.E3.JENIS_ENERGI, L2.E3.KEMASAN, L2.E4.KOHORT, L2.E4.KANDANG, L2.E4.BAHAN, L2.E4.PRODUK, L2.E4.KANAL, L2.E4.POOL (diisi lewat `anggota.csv` lingkup engine; dimensi kemasan E3 tidak punya anggota); L3.PRD09.BLOK, L3.PRD09.HAMPARAN, L3.PRD09.BAHAN_K, L3.PRD09.PRODUK_K, L3.PRD09.KANAL_K, L3.PRD09.TAHAP, L3.PRD09.IKUTAN, L3.PRD09.PRODUK_M, L3.PRD09.KANAL_M, L3.PRD09.BAHAN_M, L3.PRD09.ENERGI (catatannya diganti `anggota.csv`).

Hal yang berlaku untuk tabel di atas:
- Basis upah tahap PKS hanya ditulis sebagai atribut anggota `s` lingkup E3 (`L2.E3.BASIS_UPAH=...`), nilai teks persis `JAM`, `BORONG`, atau `BULANAN`. Huruf `s` dipakai kedua engine dengan arti berbeda (tahap di E3, hamparan di E4).
- Penempatan blok di hamparan diisi teks persis nama anggota hamparan (K-118).
- Dimensi `g` dipakai dua engine dengan nama pool berbeda; porsi variabel diisi menurut nama pool di lingkup engine masing-masing. Nama `SDM tidak langsung` ada di kedua lingkup.
- Nama anggota yang dirujuk rumus lapis khusus (`TBS kebun sendiri`, `TBS plasma`, `TBS pihak ketiga`, `jasa angkut TBS`, `bahan kimia dan penolong PKS`, `pupuk`, `herbisida dan pestisida`, `TBS panen kebun`, `PKS sendiri`, `pabrik kelapa sawit pihak ketiga`, `CPO`, `inti sawit`) wajib persis; nama lain hanya label.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol). Pada masukan ini pembagi berikut bernilai nol, dan hasilnya nol:
- biaya bibit per pokok di blok dan bulan tanpa tanam (memo lapis khusus);
- kg TBS per hektare tanaman menghasilkan di blok tanaman belum menghasilkan (luas tanaman menghasilkan nol; memo);
- rasio konversi pakan blok tanaman belum menghasilkan (pertambahan kg dan hasil nol; memo);
- nilai rata-rata pita, pungutan melekat, cadangan, dan nilai neto kemasan PKS: blok kosong (K-17).

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan). Pada masukan ini semuanya tidak nol, dan perhitungan tangan memakainya apa adanya:
- PKS: hasil kali rendemen tahap hilir (K-21); utilisasi kapasitas normal PKS (K-31); jumlah jam orang semua produk (K-33); jumlah biaya produksi semua produk (pembagi varians per produk, K-36); volume produksi CPO (memo bagian variabel beban pokok); hari kalender (barang dalam proses, target stok).
- Kebun: utilisasi normal kebun (K-131); jumlah jam orang semua blok (K-133); jumlah biaya blok semua blok (pembagi varians per blok, K-136); hari kalender (pemakaian per pokok-hari, jam orang per pokok-hari, target stok).
- Lapis umum: hari kalender (dari `periode.csv`).

Pembagi lain dijaga di registry: harga rata-rata bahan PKS dan kebun, biaya rata-rata per kg CPO, TBS, dan produk ikutan, harga bahan bila (1 − refaksi) nol, harga transfer bila (1 + skenario harga) nol, harga lokal TBS kebun sendiri bila (1 + skenario bahan) nol, jam orang per pokok-hari bila pokok per hektare kosong, janjang rata-rata hamparan bila pokok-hari hamparan nol, biaya per pokok bila pokok awal + masuk nol, porsi amortisasi bila sisa hari nol (sisa hari paling sedikit hari kalender), utilisasi tahap bila jam tersedia nol, utilisasi kebun bila kapasitas nol, shift tambahan bila jam per shift nol, alokasi pool bila jumlah basis nol (K-32, K-132), bagian mengikuti kegiatan bila jumlah basis nol (K-29a, K-129a), dan rasio memo.
