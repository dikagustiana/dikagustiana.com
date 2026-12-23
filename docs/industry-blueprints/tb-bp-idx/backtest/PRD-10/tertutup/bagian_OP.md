## O. Pos rincian, akun TB laba rugi, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan menurut kebijakan yang dirujuk. Label registry kebun memakai kata "ekor" dan "kandang"; di paket ini artinya populasi (pokok atau ha) dan hamparan. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L2.E4.POP | Populasi akhir bulan per kohort (K-119 butir 5): pokok untuk karet dan kakao, ha untuk tebu; termasuk populasi sisip atau tanam bulan itu; **tidak** termasuk populasi mati dan ha ditebang bulan itu. |
| L2.E4.EKOR_HARI | Populasi-hari terisi per kohort (K-120) = (populasi awal + mutasi bersih × porsi bulan) × hari kalender; **tidak** dikali porsi populasi menghasilkan dan tidak memakai hari kerja. |
| L2.E4.UMUR | Umur kohort akhir bulan dalam hari (K-121); pada bulan ada populasi masuk = umur saat tercatat + hari × porsi bulan untuk **seluruh** kohort; **tidak** dirata-ratakan dengan populasi lama. |
| L2.E4.BOBOT | Biomassa tebu per ha akhir bulan (K-121), nol untuk karet dan kakao; **tidak** dikali populasi (bobot populasi hanya memo). |
| L2.E4.PANEN_KG | Kg tebu ditebang per kohort (K-121) = ha ditebang × biomassa per ha akhir bulan; **tidak** termasuk hasil sadap karet dan panen kakao (itu hasil berulang). |
| L2.E4.HASIL_KG | Hasil berulang per kohort dalam kg (K-122) = populasi-hari produktif × target hasil × berat per satuan × (1 + skenario volume); **tidak** termasuk kg tebu ditebang. |
| L2.E4.UTIL_RATA | Utilisasi rata-rata hamparan kebun (K-123) = jumlah populasi-hari terisi semua hamparan ÷ jumlah kapasitas semua hamparan; **tidak** sama dengan rata-rata utilisasi per hamparan dan tidak terkait utilisasi pabrik. |
| L2.E4.JAM_KURANG | Jam orang kurang per hamparan yang dibayar harian (K-123a butir 4) = jam dibutuhkan − jam tersedia pekerja bulanan, minimal nol; **tidak** dinetto antarhamparan. |
| L3.PRD10.TARIF_UPAH_POPULASI | Upah borongan dan premi per populasi-hari per hamparan (K-123a butir 6; mengisi L2.E4.TARIF_UPAH_EKOR) = borongan perawatan + premi per kg × hasil rata-rata per populasi-hari, pada harga Desember 2026; **tidak** dikali indeks upah. |
| L2.E4.UPAH_VARIABEL | Upah harian dan borongan kebun (K-133) = (jam kurang × tarif jam harian + populasi-hari terisi × tarif borongan per hamparan) × indeks upah × (1 + skenario upah); **tidak** termasuk upah harian pabrik dan tidak dibagi porsi bersama. |
| L2.E4.BELI_RP | Nilai pembelian pupuk atau pestisida (K-126) = unit dibeli × harga × (1 + skenario bahan), tanpa PPN; **tidak** termasuk pembelian bibit. |
| L2.E4.BELI_MASUK | Pembelian bibit atau bahan tanam per kohort (K-128) = populasi masuk × harga bibit; **tidak** termasuk pupuk dan pestisida, dan tidak lewat persediaan bahan. |
| L2.E4.UPAH_H | Upah langsung per kohort (K-133) = biaya SDM LANGSUNG seluruhnya × 0,62 × porsi jam orang kohort; termasuk upah harian kedua engine yang ada di biaya SDM LANGSUNG; **tidak** termasuk bagian pabrik 0,38. |
| L2.E4.OVH_H | Overhead per kohort (K-132): alokasi sembilan pool (variabel + tetap terserap) + bagian mengikuti kegiatan; **tidak** termasuk beban kapasitas menganggur, upah langsung, dan bahan. |
| L2.E4.BIAYA_PERIODE | Biaya kohort bulan itu (K-134) = bahan + upah langsung + overhead (varians nol); **tidak** termasuk pembelian bibit dan amortisasi. |
| L2.E4.KEMATIAN_RP | Beban kematian tanaman per kohort (K-135 butir 3) = populasi mati × biaya per populasi; **tidak** termasuk biaya ha ditebang. |
| L2.E4.AMORT | Amortisasi aset biologis per kohort (K-135 butir 7), hanya kohort dengan porsi menghasilkan; **tidak** termasuk biaya langsung hasil dan tidak masuk penyusutan total (K-101). |
| L2.E4.BIO_BIAYA | Saldo aset biologis biaya akumulasi akhir per kohort (K-135 butir 8), termasuk bibit dan biaya dikapitalisasi; **tidak** termasuk penyesuaian nilai wajar (nol) dan persediaan hasil. |
| L2.E4.JUAL_P | Volume jual hasil kebun per produk dalam kg (K-136b), semua kanal termasuk ke pabrik sendiri; **tidak** termasuk susut persediaan. |
| L2.E4.HPP_KG | Harga pokok rata-rata per kg hasil kebun (K-136b), juga harga transfer ke pabrik; **tidak** termasuk beban kematian, susut, dan beban kapasitas menganggur. |
| L2.E4.SALDO_HASIL | Saldo persediaan hasil kebun akhir per produk dalam rupiah (K-136b); **tidak** termasuk persediaan bahan kebun dan bahan kebun sendiri yang sudah diterima pabrik. |
| L2.E4.PDPT_NETO | Pendapatan neto kebun per produk dan kanal (K-113), termasuk kanal `pabrik pengolahan sendiri`; **tidak** dikurangi eliminasi penjualan internal. |
| L2.E3.VOL_PROD | Volume produksi barang jadi pabrik per produk dalam kg (K-23); **tidak** termasuk produk ikutan dan barang dalam proses. |
| L2.E3.INPUT_STASIUN | Kg masuk per produk per tahap (K-21); nol di tahap yang tidak dilalui; **tidak** sama dengan kg keluar tahap. |
| L2.E3.UTIL_PENENTU | Utilisasi tertinggi di antara tujuh tahap pabrik (K-22), dari jam tersedia shift dasar; **tidak** terkait utilisasi kebun. |
| L2.E3.FAKTOR_SERAP | Faktor serap overhead tetap pabrik (K-31), paling besar 1; **tidak** terkait faktor serap kebun. |
| L2.E3.IDLE | Beban kapasitas menganggur pabrik (K-31, K-32); **tidak** termasuk beban kapasitas menganggur kebun. |
| L2.E3.HARGA_BAHAN | Harga bahan pabrik per satuan sesudah refaksi dan skenario (K-25); untuk bahan kebun sendiri = harga pokok per kg kebun; **tidak** termasuk PPN dan tidak diindeks. |
| L2.E3.BELI_RP | Nilai pembelian bahan pabrik per bahan (K-26), termasuk bahan kebun sendiri pada harga transfer; **tidak** dikurangi eliminasi dan tidak termasuk pembelian kebun. |
| L2.E3.UPAH_VARIABEL | Upah harian pabrik (K-33) = jam orang di tahap berbasis JAM × tarif jam harian × indeks upah × (1 + skenario upah); **tidak** termasuk biaya shift (nol) dan upah borongan kebun. |
| L2.E3.ENERGI | Biaya energi proses per produk (K-28), diindeks inflasi; **tidak** termasuk pool listrik pabrik (pool 4) dan bagian mengikuti kegiatannya. |
| L2.E3.KREDIT_IKUTAN | Kredit produk ikutan per produk (K-23a) = kg ikutan terbentuk × NRV; **tidak** sama dengan penjualan produk ikutan. |
| L2.E3.PDPT_IKUTAN | Penjualan produk ikutan per jenis (K-15) = kg terjual × harga jual penuh × (1 + skenario harga); **tidak** dikurangi beban olah dan jual. |
| L2.E3.OVH_PRODUK | Overhead per produk pabrik (K-32): alokasi sepuluh pool + bagian mengikuti kegiatan; **tidak** termasuk beban kapasitas menganggur, energi, dan upah langsung. |
| L2.E3.BIAYA_PROD | Biaya produksi per produk (K-34) = bahan + upah langsung + energi + overhead − kredit ikutan; **tidak** termasuk perubahan barang dalam proses. |
| L2.E3.HPP_UNIT | Biaya rata-rata per kg barang jadi (K-35), sesudah perubahan barang dalam proses; **tidak** termasuk beban kapasitas menganggur dan susut gudang. |
| L2.E3.SALDO_JADI | Saldo barang jadi pabrik akhir per produk (K-35); **tidak** termasuk barang dalam proses dan produk ikutan. |
| L2.E3.PDPT_NETO | Pendapatan neto pabrik per produk dan kanal (K-14) = kotor − potongan mutu − klaim − retur; **tidak** termasuk penjualan produk ikutan. |
| L2.IF.PDPT_INTERNAL | Penjualan internal yang dieliminasi (K-142) = pendapatan neto kanal `pabrik pengolahan sendiri` kebun; **tidak** termasuk penjualan kebun ke pembeli luar. |

### O.2 Isi akun TB laba rugi

Saldo TB akun laba rugi = jumlah arus Januari sampai bulan itu (tidak ada saldo pembuka laba rugi). Tanda mengikuti `KONTRAK.md`: debit positif, kredit negatif; pendapatan bersaldo kredit, kecuali akun potongan, klaim, dan retur (debit).
- TB **tidak** memuat eliminasi penjualan internal: akun penjualan dan beban pokok dicatat sebelum eliminasi (K-142).
- Biaya gaji, penyusutan, overhead, dan energi dicatat menurut sifat; bagian yang sudah masuk biaya produk dan biaya kohort dikurangkan lagi lewat akun BIAYA_DISERAP, jadi tidak tercatat dua kali.

| Akun | Engine atau lapis | Isi (arus bulanan yang dijumlah) |
|---|---|---|
| PENJUALAN | E3 + E4 | pendapatan kotor semua produk dan kanal pabrik (K-10) + kebun (K-111), **termasuk** kanal pabrik sendiri |
| POTONGAN | E3 + E4 | potongan mutu pabrik (K-11) + potongan kebun (K-112) |
| KLAIM, RETUR | E3 (+ E4, nol) | K-12, K-13 |
| PDPT_SAMPINGAN | E3 (+ E4 afkir, nol) | penjualan produk ikutan (K-15) |
| JUAL_KHUSUS | E3 (+ E4, nol) | beban olah dan jual produk ikutan (K-15) |
| HPP_IKUTAN | E3 | beban pokok produk ikutan terjual (K-23b) |
| HPP | E3 + E4 | beban pokok produk pabrik (K-35) + beban pokok hasil kebun terjual (K-136b), termasuk yang diserahkan ke pabrik |
| IDLE | E3 + E4 | beban kapasitas menganggur pabrik (K-31) + kebun (K-131, nol) |
| AFKIR | E3 | susut gudang barang jadi (K-35) |
| BEBAN_DEPLESI | E4 | beban kematian tanaman (K-135 butir 3) |
| SUSUT_PERS | E4 | beban susut persediaan hasil kebun (K-136b) |
| BIAYA_DISERAP | E3 + E4 | pengurang beban, saldo kredit (negatif): biaya konversi pabrik (K-33, K-28, K-32) + biaya konversi kebun (K-133, K-132); komponen dan yang tidak termasuk di bawah tabel |
| ENERGI | E3 | energi proses (K-28), menurut sifat |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | E3 | pool 4, 5, 6 pabrik: bagian dasar + bagian mengikuti kegiatan |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | E3 | pool 7 sampai 10 pabrik |
| OVH_T_LISTRIK, OVH_T_SANITASI | E4 | pool 4 dan 6 kebun: bagian dasar + bagian mengikuti kegiatan |
| OVH_T_PEML_KDG, OVH_T_RT_FARM, OVH_T_LAB_KESEHATAN, OVH_T_ASURANSI_TERNAK | E4 | pool 5, 7, 8, 9 kebun |
| VARIANS, UNTUNG_NW | E3, E4 | nol pada masukan ini |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | lapis umum | kelima kelompok, sebelum dibagi ke engine (K-51 sampai K-55) |
| UPAH_HARIAN | lapis umum | upah harian pabrik + upah harian dan borongan kebun (K-52) |
| KIRIM, KOMISI, PROMOSI, LISTING, CKPN_BEBAN | lapis umum | K-40 sampai K-43, K-90 |
| IMBALAN, AMORT_PREPAID, JASA_MANAJEMEN | lapis umum | K-57, K-65, K-45 |
| GA_SEWA_KANTOR sampai GA_LAIN_UMUM | lapis umum | 14 pos beban umum tunai (K-45) |
| PENY, PENY_ROU | lapis umum | penyusutan register dan aset hak guna, semua tujuan (K-62, K-64) |
| BUNGA_BANK, BUNGA_SEWA, PDPT_BUNGA | lapis umum | K-70, K-71, K-64, K-100 |
| LABA_JUAL_ASET, LAIN_LAIN, PROVISI_BEBAN | lapis umum | K-63, K-100, K-67 |
| PAJAK_KINI, PAJAK_TANGGUHAN | lapis umum | K-83, K-85 |
| PPH_FINAL, SELISIH_KURS, DERIVATIF_LR, akun K3_ dan K18_, BEBAN_NRV | lapis umum dan E3 | nol pada masukan ini |

**Akun BIAYA_DISERAP.** Biaya konversi yang bulan itu dibebankan ke produk pabrik dan ke kohort kebun, dicatat **kredit (negatif)**, kumulatif sejak Januari. Nilai per bulan adalah jumlah dua sumber:
1. Pabrik (E3): jumlah semua produk dari upah langsung (K-33) + energi proses (K-28) + overhead per produk (K-32). Ini biaya produksi K-34 tanpa bahan dan **sebelum** dikurangi kredit produk ikutan (K-23a).
2. Kebun (E4): jumlah semua kohort dari upah langsung (K-133) + overhead per kohort (K-132). Ini biaya kohort K-134 tanpa bahan, seluruhnya, baik yang dikapitalisasi ke aset biologis maupun yang langsung menjadi biaya hasil.

Tidak termasuk: pupuk dan pestisida (K-127) serta bahan pabrik (K-27), pembelian bibit (K-128) dan amortisasi aset biologis (K-135), dan beban kapasitas menganggur kedua engine. Hasil kebun yang dikirim ke pabrik sendiri adalah bahan bagi pabrik; upah kebun di dalamnya tidak dihitung lagi sebagai biaya konversi pabrik. Nilainya mengikuti **produksi dan pekerjaan** bulan itu, bukan penjualan. Biaya ini kembali ke laba rugi lewat HPP, HPP_IKUTAN, AFKIR, SUSUT_PERS, dan BEBAN_DEPLESI saat barang terjual, susut, atau populasi mati; yang belum kembali masih berada di aset biologis tanaman dan persediaan.

**Hubungan kontrol TB.** Jumlah semua akun neraca = nol. Jumlah semua akun laba rugi = minus laba bersih kumulatif (K-100) + saldo IDLE. IDLE adalah satu-satunya akun reklasifikasi yang masih tanpa lawan di paket ini: overhead yang tidak terserap sudah tercatat di akun gaji, penyusutan, dan overhead, tidak ikut dikurangkan lewat BIAYA_DISERAP, lalu dicatat sekali lagi di IDLE. Penjualan internal tidak menimbulkan selisih, karena penjualan dan beban pokoknya sama-sama bruto di TB (K-142).

Akun K3_HAK_BAHAN (uang muka hak ambil-atau-bayar bahan, neraca) dan K3_BEBAN_HAK_BAHAN (beban ambil-atau-bayar bahan, laba rugi) ada di daftar akun tetapi nol, karena paket ini tidak punya kontrak ambil-atau-bayar.
Input (kosong di masukan ini): L2.E3.BAYAR_HAK_BAHAN, L2.E3.PAKAI_HAK_BAHAN, L2.E3.HANGUS_HAK_BAHAN.
Saldo awal (nol): L2.E3.SALDO_HAK_BAHAN.

### O.3 Pos memo yang tidak memengaruhi laporan

Pos analisis berikut adalah memo, rasio, cek, atau penjumlah ulang. Pos ini tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo di pabrik (E3):** kapasitas input per bulan, jam orang tersedia, kebutuhan operator, tahap penentu, kg keluar dan susut per tahap, harga neto dan margin per produk, bagian variabel beban pokok, cek kapasitas, cek jam orang, cek rendemen, cek massa, cek kredit ikutan, dan cek mutasi persediaan (K-38).

**Memo di kebun (E4):**
- populasi masuk dan keluar kumulatif dan deplesi kumulatif;
- bobot populasi dan pertambahan biomassa;
- kapasitas, utilisasi, dan cek kapasitas per hamparan;
- kebutuhan pekerja bulanan;
- rasio konversi pakan (nol: tidak ada bahan bertanda pakan);
- tanaman belum menghasilkan dan menghasilkan (K-135a);
- bagian variabel beban pokok;
- harga neto per kg;
- cek bauran, cek alokasi, dan cek mutasi.

**Memo di lapis khusus:**
- saldo tanaman belum dan sudah menghasilkan, beban pemeliharaan kebun, biaya pemeliharaan per ha, hasil per ha;
- rendemen kumulatif, bahan per kg, biaya olah per kg, kredit produk samping per kg, biaya dan margin per kg, utilisasi pabrik, penyusutan dan amortisasi per kg, hari stok, modal kerja persediaan;
- beban sadap, tebang angkut, dan panen. Pos ini memakai tarif borongan per populasi-hari **tanpa** indeks upah, ditambah jasa tebang di pabrik, jadi tidak sama dengan upah harian kebun di laporan;
- persediaan bahan dari petani, utang petani, dan utang petani tebu (tanpa PPN). Ini hanya penjumlah ulang dan tidak menambah utang usaha bahan, karena pembeliannya sudah ada di K-91;
- gula bagian pabrik dan bagian petani;
- cek karet, gula, kakao, cek transfer kuantitas dan nilai, dan cek porsi bersama. Semua cek ini nol di masukan ini.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai:
- pabrik: susut terukur, pemakaian bahan menurut buku besar, biaya produksi menurut buku besar dan kartu biaya;
- kebun: pemakaian bahan menurut buku besar, biaya kohort menurut kartu biaya dan buku besar, aset biologis menurut buku besar, rasio konversi pakan menurut rekap.

Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`). Lingkup `E3` dan `E4` mengisi dimensi engine itu; isinya menggantikan catatan baris DIMENSI lapis khusus. Nama dicocokkan tanpa membedakan huruf besar kecil.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kanal `c` | L1 | `pembeli domestik`, `pembeli ekspor`, `pabrik pengolahan sendiri`, `pembeli luar` (urutan ini) | kanal lapis umum (K-140) |
| kanal `c` | E3 | `pembeli domestik`, `pembeli ekspor` | kanal pabrik (K-10) |
| kanal `c` | E4 | `pabrik pengolahan sendiri`, `pembeli luar` | kanal kebun (K-110); yang pertama kanal internal |
| produk `p` | E3 | `karet remah`, `gula kristal`, `biji kakao kering` | K-10, K-21 |
| tahap `s` | E3 | tujuh tahap K-21 (**berurutan** hulu ke hilir); atribut basis upah `JAM` untuk `pengepresan dan kemas karet` dan `fermentasi kakao`, `BULANAN` untuk lima lainnya | K-20 sampai K-22, K-33 |
| bahan `m` | E3 | `karet kebun sendiri`, `karet petani`, `tebu kebun sendiri`, `tebu rakyat`, `biji kakao basah kebun sendiri`, `biji kakao basah petani`, `jasa tebang dan angkut tebu`, `bahan penolong olah`, `kemasan dan karung` | K-24 sampai K-27; tiga yang bernama "kebun sendiri" wajib persis karena dirujuk rumus harga transfer |
| ikutan `b` | E3 | `tetes tebu`, `ampas dan blotong` | K-15, K-23a |
| energi `j` | E3 | `bahan bakar dryer dan boiler`, `listrik jaringan` | K-28 |
| pool `g` | E3 | sepuluh nama pool K-29 (**berurutan**) | porsi variabel diisi per nama |
| kohort `h` | E4 | `blok karet belum menghasilkan`, `blok karet menghasilkan`, `petak tebu tanaman pertama`, `petak tebu keprasan`, `blok kakao menghasilkan` | K-118 sampai K-122 |
| hamparan `s` | E4 | `hamparan karet`, `hamparan tebu`, `hamparan kakao` | K-118, K-123, K-123a |
| bahan `m` | E4 | `pupuk`, `pestisida dan herbisida` | K-124 sampai K-127; keduanya wajib persis karena dirujuk pengisi harga lapis khusus |
| produk `p` | E4 | `karet kering kebun`, `tebu tebang kebun`, `biji kakao basah kebun` | K-136a; wajib persis karena dirujuk rumus harga transfer |
| pool `g` | E4 | sembilan nama pool K-129 (**berurutan**) | porsi variabel diisi per nama |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | `pabrik gula dan gilingan`, `pabrik karet dan kakao`, `dryer karet baru` (atribut `L1.11.TUJUAN=PABRIK`), `truk angkut produk` (`JUAL`, dilepas Maret), `peralatan kantor` (`UMUM`) | K-60 sampai K-63 |
| sewa `l` | L1 | `gudang penyangga sewaan`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E3.PRODUK, L2.E3.KANAL, L2.E3.STASIUN, L2.E3.BAHAN, L2.E3.IKUTAN, L2.E3.JENIS_ENERGI, L2.E3.POOL, L2.E4.KOHORT, L2.E4.KANDANG, L2.E4.BAHAN, L2.E4.PRODUK, L2.E4.KANAL, L2.E4.POOL (diisi lewat `anggota.csv` lingkup engine); L3.PRD10.BLOK, L3.PRD10.HAMPARAN, L3.PRD10.BAHAN_K, L3.PRD10.PRODUK_K, L3.PRD10.KANAL_K, L3.PRD10.TAHAP, L3.PRD10.IKUTAN, L3.PRD10.PRODUK_P, L3.PRD10.KANAL_P, L3.PRD10.BAHAN_P, L3.PRD10.ENERGI (catatannya diganti `anggota.csv`).

Hal yang berlaku untuk tabel di atas:
- Basis upah tahap pabrik hanya diisi sebagai atribut anggota `s` E3, dengan teks persis `JAM`, `BORONG`, atau `BULANAN`.
- Penanda rute L2.E3.TIDAK_LEWAT diisi teks persis `YA` per pasangan produk dan tahap (14 sel, K-21). Sel tanpa penanda berarti tahap dilalui.
- Hamparan tiap kohort (L3.PRD10.HAMPARAN_BLOK) diisi teks nama anggota hamparan E4, ejaan persis.
- Dimensi `s`, `m`, `p`, `c`, dan `g` dipakai kedua engine dengan anggota berbeda. Isian lapis khusus diarahkan ke engine tujuannya; misalnya L3.PRD10.DIO_BAHAN_KEBUN berindeks bahan kebun, dan L3.PRD10.DIO_BAHAN_PABRIK berindeks bahan pabrik.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol). Pada masukan ini tidak ada pembagi dijaga yang nol pada baris laporan atau pos rinci:
- jumlah populasi awal + masuk tiap kohort tidak nol, termasuk petak tebu tanaman pertama di Januari (0 + 120 ha);
- stok + pembelian setiap bahan, dan stok + hasil masuk setiap produk kebun, tidak nol;
- populasi-hari setiap hamparan tidak nol (hasil rata-rata per populasi-hari, K-123a);
- keluaran kohort dijumlah atas kohort tidak nol (pool 8 kebun).

Satu-satunya pembagi nol ada di memo: rasio konversi pakan blok karet belum menghasilkan (pertambahan bobot dan hasil sama-sama nol). Mesin memberi nol.

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan). Pada masukan ini semuanya tidak nol, dan perhitungan tangan memakainya apa adanya:
- utilisasi normal pabrik (K-31) dan kebun (K-131);
- jumlah jam orang semua produk pabrik (K-33) dan semua kohort kebun (K-133);
- jumlah biaya produksi semua produk dan jumlah biaya kohort (pembagi varians, K-36, K-136);
- hasil kali rendemen tahap hilir pada rute tiap produk (K-21);
- volume produksi tiap produk pabrik (memo bagian variabel beban pokok);
- hari kalender (target stok, barang dalam proses, pemakaian per populasi-hari, jam orang per populasi-hari).

Pembagi lain dijaga di registry:
- harga rata-rata bahan dan biaya rata-rata per kg barang jadi dan hasil kebun;
- harga bahan bila (1 − refaksi) nol;
- harga karet petani bila kadar karet kering kosong;
- jam orang per populasi-hari bila kepadatan kosong;
- harga transfer bila (1 + skenario harga) nol;
- harga bahan kebun sendiri bila (1 + skenario bahan) nol;
- utilisasi tahap bila jam tersedia nol;
- sisa hari produksi (paling sedikit hari kalender);
- alokasi pool bila jumlah basis nol (K-32, K-132);
- bagian mengikuti kegiatan bila jumlah basis nol (K-29a, K-129a);
- rasio memo.
