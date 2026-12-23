## O. Pos rincian, akun TB laba rugi, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.PRD08.TEBAR | Ekor masuk bruto per kohort (K-119 butir 1) = luas kolam ditebar × kepadatan; **tidak** dikurangi benur ditolak saat tiba. |
| L2.E4.EKOR_HARI | Ekor-hari terisi per kohort (K-120), dengan mutasi bersih dikali porsi bulan; **tidak** dikali porsi produktif dan **tidak** memakai populasi akhir penuh. |
| L2.E4.PANEN_KG | Bobot hidup dipanen per kohort (K-121) = ekor dipanen × bobot akhir bulan; **tidak** dikurangi susut pengolahan (K-136a) dan tidak termasuk ekor dibuang. |
| L2.E4.UTIL_RATA | Utilisasi rata-rata kolam (K-123) = jumlah ekor-hari terisi ÷ jumlah kapasitas ekor-hari; **tidak** rata-rata utilisasi per kelas dan tidak dibatasi 1. |
| L2.E4.JAM_KURANG | Jam orang kurang per kelas kolam (K-123a), minimal nol per kelas; **tidak** dikurangi kelebihan jam kelas lain. |
| L2.E4.UPAH_VARIABEL | Upah harian E4 (K-52 butir 2) = jumlah jam kurang × tarif jam harian × indeks upah × (1 + skenario upah); **tidak** termasuk upah harian dan borongan E3 maupun biaya shift. |
| L2.E4.BELI_RP | Nilai pembelian bahan tambak (K-126) = unit dibeli × harga; **tidak** termasuk pembelian benur (K-128). |
| L2.E4.OVH_H | Overhead per kohort (K-132): alokasi sembilan pool (variabel + tetap terserap) + bagian mengikuti kegiatan; **tidak** termasuk beban kapasitas menganggur dan upah langsung. |
| L2.E4.UPAH_H | Upah langsung per kohort (K-133) = biaya SDM LANGSUNG × porsi E4 × porsi jam orang kohort; **tidak** termasuk bagian E3. |
| L2.E4.FAKTOR_SERAP | Faktor serap overhead tetap E4 (K-131), paling besar 1; **tidak** sama dengan faktor serap E3. |
| L2.E4.IDLE | Beban kapasitas menganggur E4 (K-131, K-132); **tidak** termasuk beban kapasitas menganggur E3. |
| L2.E4.BELI_MASUK | Pembelian benur atau bibit per kohort (K-128) = ekor masuk bruto × harga per ekor; **tidak** lewat persediaan bahan. |
| L2.E4.KEMATIAN_RP | Beban kematian per kohort (K-135 butir 3) = (ekor mati + ekor dibuang) × biaya per ekor; **tidak** dikurangi hasil jual ekor dibuang (K-114). |
| L2.E4.BIO_BIAYA | Saldo aset biologis per kohort akhir bulan menurut biaya akumulasi (K-135 butir 6); **tidak** termasuk persediaan hasil panen. |
| L2.E4.PROD_KG_P | Kg hasil panen masuk persediaan per produk (K-136a), sesudah susut pengolahan; **tidak** termasuk stok awal. |
| L2.E4.JUAL_P | Volume jual per produk E4 (K-136b), kedua kanal termasuk yang diserahkan ke pabrik; **tidak** termasuk susut persediaan. |
| L2.E4.HPP_KG | Biaya rata-rata per kg hasil panen (K-136b) = (saldo awal + biaya masuk) ÷ (stok awal + kg masuk); **tidak** termasuk beban kematian, susut persediaan, dan beban kapasitas menganggur. |
| L2.E4.SALDO_HASIL | Saldo persediaan hasil panen segar akhir per produk (K-136b); **tidak** termasuk aset biologis dan bahan segar di pabrik. |
| L2.E4.PDPT_NETO | Pendapatan neto E4 per produk dan kanal (K-113), termasuk kanal `pabrik pengolahan sendiri`; **tidak** dikurangi eliminasi. |
| L2.E4.PDPT_AFKIR | Penjualan ekor dibuang per kohort (K-114); **tidak** masuk kanal dan tidak termasuk hasil panen. |
| L3.PRD08.HARGA_TRANSFER_UDANG | Harga transfer udang ke pabrik per kg (K-111) = biaya rata-rata per kg udang panen segar ÷ (1 + skenario harga); **tidak** sama dengan harga pasar segar. |
| L3.PRD08.HARGA_TRANSFER_IKAN | Harga transfer ikan ke pabrik per kg (K-111), dengan cara yang sama untuk ikan panen segar; **tidak** sama dengan harga pasar segar. |
| L2.E4.IF_PDPT_INTERNAL | Penjualan internal E4 (K-242) = pendapatan neto kanal `pabrik pengolahan sendiri`; **tidak** termasuk penjualan ke pasar segar. |
| L2.E4.IF_HPP | Beban pokok E4 yang dikirim ke lapis umum (K-137), sebelum eliminasi; termasuk kematian, susut persediaan, dan beban kapasitas menganggur E4; **tidak** termasuk biaya E3. |
| L2.E3.PDPT_NETO | Pendapatan neto E3 per produk dan kanal (K-14): kotor − potongan − klaim − retur; **tidak** termasuk penjualan produk ikutan. |
| L2.E3.INPUT_UNIT | Input produksi per produk (K-21) = kg masuk tahap cuci dan potong kepala atau kupas; **tidak** sama dengan pembelian bahan segar (yang memuat perubahan stok). |
| L2.E3.UTIL_PENENTU | Utilisasi tertinggi di antara empat tahap (K-22) dari jam tersedia shift dasar; **tidak** memakai jam shift tambahan. |
| L2.E3.FAKTOR_SERAP | Faktor serap overhead tetap E3 (K-31), paling besar 1; **tidak** terkait faktor serap E4. |
| L2.E3.IDLE | Beban kapasitas menganggur E3 (K-31, K-32); **tidak** termasuk beban kapasitas menganggur E4. |
| L2.E3.UPAH_VARIABEL | Upah harian dan borongan engine E3 (K-33): jam orang tahap JAM × tarif jam + kg keluar tahap BORONG × tarif borongan, × indeks upah × (1 + skenario upah); **tidak** termasuk biaya shift tambahan (K-22a) dan upah jam kurang E4. |
| L2.E3.BIAYA_SHIFT | Biaya shift tambahan per tahap (K-22a) = shift dibuka × biaya per shift × indeks upah × (1 + skenario upah); **tidak** termasuk upah harian dan borongan engine. |
| L2.E3.BELI_UNIT | Satuan bahan pabrik dibeli (K-26), termasuk kg tambak sendiri; **tidak** sama dengan pemakaian bila ada perubahan stok. |
| L2.E3.BELI_RP | Nilai pembelian bahan pabrik (K-26), termasuk bahan tambak sendiri pada harga transfer; **tidak** dikurangi eliminasi. |
| L2.E3.ENERGI | Energi proses per produk (K-28), diindeks inflasi; **tidak** termasuk pool listrik pabrik dan bagian mengikuti kegiatannya. |
| L2.E3.KREDIT_IKUTAN | Kredit produk ikutan per produk (K-23a) = kg ikutan terbentuk asal produk × NRV per kg; **tidak** memakai harga jual penuh. |
| L2.E3.OVH_PRODUK | Overhead per produk E3 (K-32): alokasi sepuluh pool + bagian mengikuti kegiatan; **tidak** termasuk energi proses, upah langsung, dan beban kapasitas menganggur. |
| L2.E3.UPAH_PRODUK | Upah langsung per produk E3 (K-33) = biaya SDM LANGSUNG × porsi E3 × porsi jam orang produk, termasuk upah harian dan biaya shift di dalam biaya SDM LANGSUNG; **tidak** termasuk bagian E4. |
| L2.E3.BIAYA_PROD | Biaya produksi per produk (K-34) = bahan + upah langsung + energi + overhead − kredit ikutan; **tidak** termasuk perubahan barang dalam proses. |
| L2.E3.HPP_UNIT | Biaya rata-rata per kg barang jadi (K-35), sesudah perubahan barang dalam proses; **tidak** termasuk beban kapasitas menganggur dan susut cold storage. |
| L2.E3.IF_HPP | Beban pokok E3 yang dikirim ke lapis umum (K-37), termasuk susut cold storage, beban pokok ikutan, dan beban kapasitas menganggur E3; **tidak** dikurangi eliminasi. |

### O.2 Isi akun TB laba rugi

Saldo TB akun laba rugi = jumlah arus Januari sampai bulan itu (horizon dalam satu tahun buku). Tanda mengikuti `KONTRAK.md`: debit positif, kredit negatif. TB **tidak** memuat eliminasi penjualan internal: akun penjualan dan beban pokok berisi angka kedua engine sebelum eliminasi (K-242).

| Akun | Engine atau lapis | Isi (arus bulanan yang dijumlah) |
|---|---|---|
| PENJUALAN | E3 + E4 | pendapatan kotor E3 (K-10) + pendapatan kotor E4 kedua kanal, **termasuk** kanal pabrik sendiri (K-111) |
| POTONGAN | E3 + E4 | potongan mutu E3 (K-11) + potongan E4 di kanal pasar (K-112) |
| KLAIM, RETUR | E3 (+ E4, nol) | K-12, K-13 |
| PDPT_SAMPINGAN | E3 + E4 | penjualan produk ikutan (K-15) + penjualan ekor dibuang (K-114) |
| JUAL_KHUSUS | E3 | beban olah dan jual produk ikutan (K-15); beban khusus kanal nol |
| HPP | E3 + E4 | beban pokok per produk E3 (K-35) + beban pokok hasil panen E4 (K-136b), termasuk yang diserahkan ke pabrik |
| IDLE | E3 + E4 | beban kapasitas menganggur E3 (K-31) + E4 (K-131) |
| AFKIR | E3 | susut cold storage barang jadi (K-35) |
| HPP_IKUTAN | E3 | beban pokok produk ikutan (K-23b) |
| BEBAN_DEPLESI | E4 | beban kematian kohort (K-135) |
| SUSUT_PERS | E4 | beban susut persediaan hasil panen (K-136b) |
| BIAYA_DISERAP | E3 + E4 | pengurang beban, saldo kredit (negatif): biaya konversi pabrik pembekuan (K-33, K-28, K-32) + biaya konversi tambak (K-133, K-132); komponen dan yang tidak termasuk di bawah tabel |
| ENERGI | E3 | energi proses (K-28), menurut sifat |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | E3 | pool 4, 5, 6 E3: bagian dasar + bagian mengikuti kegiatan |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | E3 | pool 7 sampai 10 E3 |
| OVH_T_LISTRIK, OVH_T_SANITASI | E4 | pool 4 dan 6 E4: bagian dasar + bagian mengikuti kegiatan |
| OVH_T_PEML_KDG, OVH_T_RT_FARM, OVH_T_LAB_KESEHATAN, OVH_T_ASURANSI_TERNAK | E4 | pool 5, 7, 8, 9 E4 |
| VARIANS, UNTUNG_NW | E3, E4 | nol |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | lapis umum | kelima kelompok, sebelum dibagi ke engine (K-51 sampai K-55) |
| UPAH_HARIAN | lapis umum, dari kedua engine | upah harian dan borongan E3 + biaya shift E3 + upah jam kurang E4 (K-52) |
| KIRIM, KOMISI, PROMOSI, LISTING, CKPN_BEBAN | lapis umum | K-40 sampai K-43, K-90 |
| IMBALAN, AMORT_PREPAID, JASA_MANAJEMEN | lapis umum | K-57, K-65, K-45 |
| GA_SEWA_KANTOR sampai GA_LAIN_UMUM | lapis umum | 14 pos beban umum tunai (K-45); di masukan ini hanya sewa kantor, ATK, dan jasa profesional yang diisi |
| PENY, PENY_ROU | lapis umum | penyusutan register dan aset hak guna, semua tujuan (K-62, K-64) |
| BUNGA_BANK, BUNGA_SEWA, PDPT_BUNGA | lapis umum | K-70, K-71, K-64, K-100 |
| LABA_JUAL_ASET, LAIN_LAIN, PROVISI_BEBAN | lapis umum | K-63, K-100, K-67 |
| PAJAK_KINI, PAJAK_TANGGUHAN | lapis umum | K-83, K-85 |
| PPH_FINAL, SELISIH_KURS, DERIVATIF_LR, akun K3_ dan K18_ laba rugi, BEBAN_NRV | lapis umum dan E3 | nol di masukan ini |

**Akun BIAYA_DISERAP.** Biaya konversi yang bulan itu dibebankan ke produk pabrik pembekuan dan ke kohort tambak, dicatat **kredit (negatif)**, kumulatif sejak Januari. Nilai per bulan adalah jumlah dua sumber:
1. Pabrik pembekuan (E3): jumlah semua produk dari upah langsung (K-33) + energi proses (K-28) + overhead per produk (K-32). Ini biaya produksi K-34 tanpa bahan dan **sebelum** dikurangi kredit produk ikutan (K-23a).
2. Tambak (E4): jumlah semua kohort kolam dari upah langsung (K-133) + overhead per kohort (K-132). Ini biaya kohort K-134 tanpa bahan, seluruhnya, baik yang dikapitalisasi ke aset biologis maupun yang langsung menjadi biaya hasil.

Tidak termasuk: bahan tambak (K-127) dan bahan pabrik (K-27), pembelian benur dan bibit (K-128), dan beban kapasitas menganggur kedua engine. Udang dan ikan yang dikirim ke pabrik pembekuan sendiri adalah bahan bagi pabrik pembekuan; upah tambak di dalamnya tidak dihitung lagi sebagai biaya konversi pabrik pembekuan. Nilainya mengikuti **produksi dan pekerjaan** bulan itu, bukan penjualan. Biaya ini kembali ke laba rugi lewat HPP, HPP_IKUTAN, AFKIR, SUSUT_PERS, dan BEBAN_DEPLESI saat barang terjual, susut, atau populasi mati; yang belum kembali masih berada di aset biologis kolam dan persediaan.

**Hubungan kontrol TB.** Jumlah semua akun neraca = nol. Jumlah semua akun laba rugi = minus laba bersih kumulatif (K-100) + saldo IDLE. IDLE adalah satu-satunya akun reklasifikasi yang masih tanpa lawan di paket ini: overhead yang tidak terserap sudah tercatat di akun gaji, penyusutan, dan overhead, tidak ikut dikurangkan lewat BIAYA_DISERAP, lalu dicatat sekali lagi di IDLE. Penjualan internal tidak menimbulkan selisih, karena penjualan dan beban pokoknya sama-sama bruto di TB (K-242).

Akun K3_HAK_BAHAN (uang muka hak ambil-atau-bayar bahan, neraca) dan K3_BEBAN_HAK_BAHAN (beban ambil-atau-bayar bahan, laba rugi) ada di daftar akun tetapi nol, karena paket ini tidak punya kontrak ambil-atau-bayar.
Input (kosong di masukan ini): L2.E3.BAYAR_HAK_BAHAN, L2.E3.PAKAI_HAK_BAHAN, L2.E3.HANGUS_HAK_BAHAN.
Saldo awal (nol): L2.E3.SALDO_HAK_BAHAN.

### O.3 Pos memo yang tidak memengaruhi laporan

Pos berikut adalah memo, rasio, cek, atau penjumlah ulang. Pos ini tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo di E4:** kapasitas ekor-hari dan utilisasi per kelas kolam; kebutuhan teknisi; ekor masuk dan keluar kumulatif dan deplesi kumulatif; bobot hidup masuk dan pertambahan bobot; hasil kumulatif; pakan dipakai dan rasio konversi pakan; pemisahan aset biologis belum menghasilkan dan menghasilkan; nilai tercatat bagian bernilai wajar; porsi ekor dipanen; harga bersih per kg; bagian variabel beban pokok dan overhead variabel per kohort; cek kapasitas, mutasi bahan, mutasi persediaan hasil, alokasi habis, bauran menutup biaya.

**Memo di E3:** kapasitas input per bulan (dengan dan tanpa shift), jam orang tersedia dan efektif, kebutuhan operator per tahap (termasuk shift dibuka), tahap penentu; kg keluar, susut tak terpakai, dan ikutan per tahap; harga neto, margin per kg dan persen; bagian variabel beban pokok (membagi dengan volume produksi, tidak dijaga), upah variabel dan overhead variabel per produk; selisih tarif borongan per produk (nol); cek kapasitas, jam orang, rendemen, neraca massa, kredit ikutan, mutasi bahan, barang jadi, ikutan, pita, cukai, cadangan, kemasan, alokasi habis.

**Memo di lapis khusus:** biaya benur per ekor tebar dan biaya benur total; rasio konversi pakan bulan berjalan; tingkat kelangsungan hidup; biomassa hidup dan biaya per kg biomassa; proyeksi bobot panen; beban mortalitas per kg panen; aset biologis kolam (penjumlah ulang); kerugian aset biologis dan susut (menjumlahkan beban kematian E4, susut persediaan E4, dan susut cold storage E3; suku E3 tercatat nol di mesin, lihat catatan penulis); ukuran panen (ekor per kg); biaya per kg panen; cek transfer kg udang, kg ikan, dan Rp (nol); bahan segar diterima dan persediaan bahan segar; bahan segar, upah, energi, kemasan dan glazing, dan kredit ikutan per kg produk; rendemen kumulatif; bauran ukuran terjual; beban bahan baku, upah langsung, overhead dan kemasan; persediaan barang dalam proses dan barang jadi; pendapatan produk ikutan; biaya, harga bersih, dan margin per kg; hari stok; modal kerja persediaan per produk; cek massa lot; cek porsi biaya bersama (nol). Harga bahan sendiri udang dan ikan (K-25) juga rumus lapis khusus yang nilainya sama dengan biaya rata-rata per kg E4.

Pos memo rasio yang pembaginya nol pada suatu bulan bernilai nol (dijaga): biaya benur per ekor di bulan tanpa tebar, biaya per kg biomassa untuk kohort tanpa populasi, beban mortalitas per kg dan biaya per kg panen di bulan tanpa panen, rasio konversi pakan bila pertambahan bobot nol.

**Pembanding aktual** kosong pada bulan BP, dan cek yang merujuknya tidak dinilai: pemakaian bahan menurut buku besar (E3, E4), biaya produksi menurut buku besar dan kartu biaya (E3), biaya kohort menurut kartu dan buku besar (E4), aset biologis menurut buku besar, rasio konversi pakan aktual, susut terukur per tahap, bahan segar diterima menurut timbangan.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L2.E4.PAKAI_GL, L2.E4.BIO_GL, L2.E4.FCR_AKTUAL, L3.PRD08.KG_TERIMA_TIMBANG.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`). Lingkup `E3` dan `E4` mengisi dimensi engine itu; isinya menggantikan daftar di catatan baris DIMENSI lapis khusus.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kanal `c` | L1 | `pembeli ekspor`, `distributor dalam negeri`, `pabrik pengolahan sendiri`, `pasar segar dan pengepul` (urutan ini) | kanal lapis umum (K-240) |
| kohort `h` | E4 | `kohort kolam udang intensif` (panen habis Januari, tebar ulang Februari), `kohort kolam udang tradisional` (tebar Januari, panen 15% Maret), `kohort kolam ikan` (panen 40% Januari, panen habis Februari, tebar ulang Maret) | K-118 sampai K-121 |
| kelas kolam `s` | E4 | `kolam udang intensif`, `kolam udang tradisional`, `kolam ikan`; nama ini juga nilai teks penempatan kohort (K-118) | K-123 |
| bahan `m` | E4 | `pakan pelet`, `kapur dan probiotik persiapan`, `obat dan kimia tambak` (kg) | K-124 sampai K-127 |
| produk `p` | E4 | `udang panen segar`, `ikan panen segar` (kg) | K-136a; nama dirujuk rumus lapis khusus harga transfer dan cek transfer |
| kanal `c` | E4 | `pabrik pengolahan sendiri`, `pasar segar dan pengepul` | K-110; nama kanal internal dirujuk rumus lapis khusus |
| pool `g` | E4 | `SDM tidak langsung`, `staf tambak`, `penyusutan tambak`, `listrik dan aerasi`, `pemeliharaan kolam`, `sanitasi dan biosekuriti`, `rumah tangga tambak`, `laboratorium kualitas air`, `asuransi tambak` | sembilan pool K-129, **berurutan** |
| produk `p` | E3 | `udang beku headless ukuran besar`, `udang beku headless ukuran kecil`, `udang beku kupas`, `fillet ikan beku` | K-10 |
| kanal `c` | E3 | `pembeli ekspor`, `distributor dalam negeri` | K-10 |
| tahap `s` | E3 | `cuci dan potong kepala atau kupas`, `sortir ukuran`, `pembekuan`, `glazing dan kemas` (**berurutan**); atribut basis upah `BORONG`, `JAM`, `BULANAN`, `BORONG` | K-20 sampai K-22a, K-33 |
| bahan `m` | E3 | `udang segar tambak sendiri`, `udang segar pemasok`, `ikan segar tambak sendiri`, `ikan segar pemasok`, `karton dan kemasan`, `air dan es glazing` | K-24 sampai K-27; nama bahan tambak sendiri dirujuk rumus lapis khusus |
| ikutan `b` | E3 | `kepala dan kulit udang`, `tulang dan kepala ikan` | K-15, K-23a, K-23b |
| energi `j` | E3 | `listrik jaringan`, `bahan bakar genset` | K-28 |
| pool `g` | E3 | `SDM tidak langsung`, `staf pabrik`, `penyusutan pabrik`, `listrik pabrik`, `air dan utilitas`, `pemeliharaan mesin`, `pemeliharaan bangunan`, `rumah tangga pabrik`, `mutu dan sanitasi`, `asuransi pabrik` | sepuluh pool K-29, **berurutan** |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | `lini pembekuan dan cold storage`, `kolam dan saluran tambak`, `kincir dan pompa tambak baru` (atribut `L1.11.TUJUAN=PABRIK`; yang terakhir dibangun Januari–Februari, siap pakai Februari), `truk berpendingin` (`JUAL`, dilepas Maret), `peralatan kantor` (`UMUM`) | K-60 sampai K-63 |
| sewa `l` | L1 | `cold storage sewaan`, atribut `L1.12.TUJUAN_SEWA=PABRIK`, mulai Februari | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E4.KOHORT, L2.E4.KANDANG, L2.E4.BAHAN, L2.E4.PRODUK, L2.E4.KANAL, L2.E4.POOL, L2.E3.STASIUN, L2.E3.IKUTAN, L2.E3.PRODUK, L2.E3.KANAL, L2.E3.POOL, L2.E3.BAHAN, L2.E3.JENIS_ENERGI, L2.E3.KEMASAN (diisi lewat `anggota.csv` lingkup engine; kemasan beredar tanpa anggota); L3.PRD08.KOHORT, L3.PRD08.KOLAM, L3.PRD08.BAHAN_T, L3.PRD08.PRODUK_T, L3.PRD08.KANAL_T, L3.PRD08.TAHAP, L3.PRD08.IKUTAN, L3.PRD08.PRODUK_P, L3.PRD08.KANAL_P, L3.PRD08.BAHAN_P, L3.PRD08.ENERGI (daftar anggota lapis khusus; isinya sama dengan tabel di atas).

Hal yang berlaku untuk tabel di atas:
- Basis upah tahap ditulis dua kali dengan nilai sama: sebagai atribut anggota `s` E3 dan sebagai isian `L3.PRD08.BASIS_UPAH_TAHAP`. Nilai teks persis `JAM`, `BORONG`, atau `BULANAN`.
- Dimensi `s`, `m`, `p`, `c`, dan `g` dipakai kedua engine dengan anggota berbeda; isian engine diisi menurut nama anggota di lingkup engine masing-masing.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol): harga rata-rata bahan (K-27, K-127), biaya per ekor (K-135), biaya rata-rata per kg hasil panen dan barang jadi (K-136b, K-35), nilai rata-rata ikutan (K-23b), harga bahan bila (1 − reject) nol (K-25), harga transfer bila (1 + skenario harga) nol (K-111), dosis persiapan bila kepadatan nol (K-124), es per kg bila (1 − glazing) nol (K-24), utilisasi tahap dan utilisasi rata-rata kolam bila kapasitas nol, shift dibuka bila jam per shift nol, alokasi pool bila jumlah basis nol (masuk beban kapasitas menganggur, K-32, K-132), bagian mengikuti kegiatan bila jumlah basis nol. Pada masukan ini tidak satu pun pembagi laporan itu bernilai nol:
- setiap kohort punya populasi awal atau ekor masuk di setiap bulan (tradisional menebar Januari, intensif Februari, ikan Maret), jadi biaya per ekor selalu terhitung;
- setiap produk E4 punya stok awal atau kg masuk (udang Februari dan ikan Maret hanya dari stok);
- basis luas pool 3 dan 5 E4 hanya terisi untuk satu kohort per bulan, tetapi jumlahnya tidak nol; basis keluaran kg pool 8 E4 tidak nol di setiap bulan;
- bahan tambak sendiri bersaldo awal nol tetapi dibeli setiap bulan;
- tahap cuci tidak punya jam mesin (utilisasi nol, bukan galat).

Pos memo rasio dengan pembagi nol pada bulan tertentu bernilai nol (O.3).

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan). Pada masukan ini semuanya tidak nol, dan perhitungan tangan memakainya apa adanya:
- hasil kali rendemen tahap hilir E3 (K-21);
- utilisasi kapasitas normal E3 dan E4 (K-31, K-131);
- jumlah jam orang semua produk E3 (K-33) dan semua kohort E4 (K-133);
- jumlah biaya produksi semua produk E3 dan jumlah biaya kohort semua kohort E4 (pembagi varians per objek; varians nol di bulan BP, K-36, K-136);
- volume produksi tiap produk E3 (memo bagian variabel beban pokok);
- hari kalender (dari `periode.csv`).
