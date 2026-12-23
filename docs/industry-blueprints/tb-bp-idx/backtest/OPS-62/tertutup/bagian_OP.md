## O. Pos rincian, akun TB, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos dihitung per bulan (bukan kumulatif) menurut kebijakan yang dirujuk, dan ditulis untuk semua anggota dimensinya; yang tidak berisi bernilai nol. Pos bernama sama di E5 dan E6 adalah pos berbeda.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L2.E5.TERJUAL | Ton **terolah** per jalur × kanal (K-21) = ton diterima × (1 − porsi ditolak), dibatasi kapasitas; **tidak** memuat minimum tagih. |
| L2.E5.TAGIH | Ton **ditagih** per jalur × kanal (K-22) = yang lebih besar antara ton terolah dan minimum tagih. |
| L2.E5.PDPT_KOTOR | Pendapatan kotor tonase (K-10) = ton ditagih × tarif; sebelum potongan dan klaim; **tidak** termasuk retainer, surcharge, pungutan titipan, dan PPN. |
| L2.E5.KLAIM | Tagihan disengketakan (K-12) = (kotor − potongan) × persen; **tidak** termasuk potongan; angka positif. |
| L2.E5.PDPT_LAYANAN | Pendapatan retainer dan surcharge per komponen × kanal (K-15) = ton **terolah** × intensitas × tarif; **tidak** termasuk pendapatan tonase. |
| L2.E5.PDPT_NETO_KANAL | Pendapatan neto kanal (K-16) = tonase neto kedua jalur + retainer + surcharge; **belum** dikurangi uang muka diperhitungkan dan komisi; tanpa pungutan titipan. |
| L2.E5.DIAKUI_MUKA | Uang muka yang diperhitungkan (K-18) = bagian bulan itu dari penerimaan sejak Januari 2027; **tidak** memuat saldo pembuka; bukan pendapatan tambahan. |
| L2.E5.SALDO_MUKA | Saldo uang muka pelanggan akhir bulan (K-18); **termasuk** saldo pembuka yang tidak pernah berkurang; **tidak** termasuk uang jaminan. |
| L2.E5.PUNGUT | Pungutan titipan bulan itu (K-19b) = 2% × (kotor − potongan); klaim, retainer, dan surcharge **tidak** memengaruhinya; bukan setorannya. |
| L2.E5.ASET_KONTRAK | Aset kontrak akhir bulan (K-19a), dari pendapatan neto **tonase**; **tanpa** retainer, surcharge, dan PPN. |
| L2.E5.BELI_UNIT | Jumlah bahan olah dibeli per bahan (K-26); satuan bahan, bukan rupiah. |
| L2.E5.HARGA_RATA | Harga rata-rata tertimbang bahan olah (K-27), dari saldo lalu + pembelian; **bukan** harga beli bulan itu. |
| L2.E5.ENERGI_T | Energi langsung per jalur (K-28), sudah × indeks inflasi; **tidak** termasuk pool listrik fasilitas dan solar alat berat. |
| L2.E5.UPAH_VARIABEL | Upah harian E5 (K-52) = jam orang jalur sortir × tarif jam × indeks upah; **tidak** termasuk upah harian dan premi E6, gaji bulanan, dan jalur timbun; sebelum porsi bersama. |
| L2.E5.UPAH_T | Upah operator per jalur (K-33) = 55% × **seluruh** biaya SDM LANGSUNG (termasuk upah harian kedua engine, THR, bonus, BPJS); **tidak** termasuk TIDAK_LANGSUNG dan STAF_PABRIK. |
| L2.E5.OKUPANSI_TOTAL | Ton terolah kedua jalur ÷ kapasitas kedua jalur (K-21); **tidak** memakai ton ditagih. |
| L2.E5.IDLE | Beban kapasitas menganggur E5 (K-31) = bagian tetap pool dasar yang tidak terserap; **tidak** termasuk bagian bertarif, upah operator, penyisihan, dan beban menganggur E6. |
| L2.E5.OVH_T | Overhead per jalur (K-32) = alokasi (variabel + tetap terserap) sepuluh pool **+** bagian mengikuti kegiatan; **tidak** termasuk upah operator, energi langsung, dan beban menganggur. |
| L2.E5.HPP_T | Beban pokok per jalur (K-34) = bahan + upah operator + energi langsung + overhead; **tidak** termasuk beban menganggur, penyisihan penutupan, dan biaya angkut E6. |
| L2.E5.SALDO_PROVISI | Saldo provisi per kewajiban (K-19c); hanya penutupan lahan urug berisi; **tidak** termasuk provisi umum K-67 dan sanksi. |
| L3.OPS62.TON_TIMBUN | Ton ditimbun (K-19c butir 1) = 60% ton terolah jalur timbun + 30% ton terolah jalur sortir, semua kanal; **bukan** dari ton ditagih. |
| L3.OPS62.PENYISIHAN_BULAN | Penyisihan penutupan bulan itu (K-19c butir 3); **tidak** termasuk akresi. |
| L3.OPS62.TRIP_ANGKUT | Trip per truk × kanal (K-150), dari ton **ditagih**; **termasuk** trip yang diserahkan ke pihak ketiga; sebelum skenario volume. |
| L3.OPS62.HPP_PER_TON | (Beban pokok E5, K-37 + beban pokok E6, K-137) ÷ ton jasa. Ton jasa = ton **ditagih** kanal umum dan berbahaya di kedua jalur; ton material **tidak** ikut pembagi, walaupun biayanya ikut pembilang. |
| L3.OPS62.HARI_PIUTANG | Hari piutang gabungan = jumlah piutang usaha bruto ketiga kanal akhir bulan (K-90; **termasuk** PPN, sebelum cadangan) × hari kalender ÷ (pendapatan jasa + pendapatan material). Kedua pendapatan itu pos memo di O.3: pendapatan kotor tonase ketiga kanal + retainer dan surcharge, **sebelum** potongan dan klaim, tanpa PPN. Aset kontrak **tidak** ikut pembilang; uang muka diperhitungkan sudah mengurangi piutang (K-90) tetapi **tidak** mengurangi pembagi. |
| L2.E6.VOL_SENDIRI | Trip dilayani truk sendiri (K-110) = trip × (1 − porsi subkontrak). |
| L2.E6.SEWA_VENDOR | Beban angkutan pihak ketiga per kelas (K-120) = trip pihak ketiga × tarif; tidak diindeks. |
| L2.E6.UNIT_HARI_SIAP | Unit-hari siap per kelas (K-111) = truk tersedia (akhir **bulan lalu**) × hari siap. |
| L2.E6.JARAK_TOTAL | Km total per kelas (K-113) = km bermuatan ÷ (1 − porsi km kosong); **termasuk** km kosong; **tidak** termasuk trip pihak ketiga. |
| L2.E6.SALDO_BAHAN | Saldo Rp akhir per input armada (K-119); **tidak** termasuk PPN, kasbon, dan bahan olah E5. |
| L2.E6.BEBAN_SERVIS | Servis per kelas (K-121), sudah × indeks inflasi; **tidak** termasuk ban dan pelumas, perbaikan darurat, docking, dan pool pemeliharaan. |
| L2.E6.UPAH_VARIABEL | Upah harian dan premi awak E6 (K-52), sudah × indeks upah; **tidak** termasuk upah harian sortir E5, gaji bulanan, dan uang jalan; sebelum porsi bersama. |
| L2.E6.UTIL_ARMADA | Unit-hari terpakai ÷ unit-hari siap (K-112); **tidak** memuat trip pihak ketiga. |
| L2.E6.IDLE | Beban kapasitas menganggur E6 (K-131); **tidak** termasuk bagian bertarif, upah awak, penyusutan truk, dan beban menganggur E5. |
| L2.E6.OVH_ARMADA | Overhead per kelas (K-132) = alokasi sembilan pool + bagian bertarif; **tidak** termasuk upah awak, servis, penyusutan truk, docking, dan beban menganggur. |
| L2.E6.DOCKING_AMORT | Amortisasi docking per kelas (K-123) = pengeluaran baru + saldo pembuka. |
| L2.E6.PENY_UNIT | Penyusutan truk kelolaan engine per kelas (K-124) = saldo pembuka + pembelian baru; **tidak** termasuk truk yang dilepas sejak bulan lepas, amortisasi docking, dan penyusutan register lapis umum. |
| L2.E6.ASET_UNIT_SALDO | Nilai buku truk per kelas akhir bulan (K-124), setelah pembelian, penyusutan, dan nilai buku yang dilepas; **tidak** termasuk saldo docking. |
| L2.E6.LABA_LEPAS | Laba (rugi negatif) pelepasan truk (K-125); **tidak** termasuk pelepasan aset register (K-63). |
| L2.E6.HPP | Beban pokok per kelas truk (K-137), semua komponennya; **tidak** termasuk beban kapasitas menganggur. |

### O.2 Isi akun TB

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. Akun neraca = saldo akhir bulan (aset debit positif, liabilitas dan ekuitas kredit negatif). Beban dicatat **menurut sifat** dan **sebelum** dibagi ke engine: gaji operator dan awak di akun SDM, penyusutan register di PENY. Tidak ada eliminasi antar-engine.

Kontrol TB: jumlah semua akun neraca = 0, dan jumlah akun laba rugi **tanpa IDLE** = − laba bersih kumulatif. Bila IDLE ikut dijumlah, selisihnya tepat sebesar saldo IDLE, karena IDLE mencatat ulang bagian overhead yang tidak terserap, yang biayanya sudah ada di akun sifatnya, dan belum punya akun lawan. IDLE satu-satunya akun seperti itu di paket ini.

| Akun | Engine | Isi (arus bulanan yang dijumlah) |
|---|---|---|
| PENJUALAN | E5 | pendapatan kotor tonase semua kanal (K-10); kredit |
| K5_PDPT_LAYANAN | E5 | retainer dan surcharge (K-15); kredit |
| POTONGAN, KLAIM | E5 | K-11, K-12; debit |
| HPP | E5 | biaya pemakaian kedua bahan olah di kedua jalur: pemakaian (K-24) × harga rata-rata (K-27); debit. **Hanya bahan**: upah operator, energi, overhead, penyisihan penutupan, dan seluruh biaya armada E6 tidak ada di sini (BBM, ban, dan pelumas di ARM_BBM dan ARM_BAHAN_AWAT). Lawannya PERS_BAHAN |
| ENERGI | E5 | energi langsung kedua jalur (K-28) |
| K5_OPS_LISTRIK, K5_OPS_AIR, K5_OPS_PEML_ALAT | E5 | pool 4, 5, 6: bagian dasar **+** bagian mengikuti kegiatan (K-29a), penuh sebelum faktor serap |
| K5_OPS_PEML_BANG, K5_OPS_KEBERSIHAN, K5_OPS_MUTU, K5_OPS_ASURANSI | E5 | pool 7 sampai 10 (K-29) |
| K17_BEBAN_PEML_PERIODIK | E5 | penyisihan penutupan (K-19c butir 3) |
| K17_BEBAN_AKRESI_PROVISI | E5 | akresi provisi penutupan (K-19c butir 4) |
| K17_BEBAN_DENDA | E5 | sanksi lingkungan (K-19d) |
| ARM_BBM, ARM_BAHAN_AWAT | E6 | beban BBM; beban ban dan pelumas (K-119) |
| ARM_SERVIS, ARM_DARURAT | E6 | K-121; perbaikan darurat bruto (K-122) |
| ARM_UJ, ARM_RUTE, ARM_SEWA_VENDOR | E6 | uang jalan (dibayar tunai lewat kasbon, tidak ada di AKRUAL, UTANG_LAIN, dan PPN_MASUK); tol dan retribusi; angkutan pihak ketiga (K-120) |
| ARM_AMORT_DOCKING, ARM_PENY_UNIT | E6 | K-123; K-124 |
| ARM_PDPT_KLAIM | E6 | klaim asuransi yang pulih (K-122); kredit |
| OVH_ARM_ASURANSI, OVH_ARM_IZIN, OVH_ARM_TELEMATIKA, OVH_ARM_RT | E6 | pool 4, 5, 7, 9 (K-129) |
| OVH_ARM_BENGKEL, OVH_ARM_UTILITAS | E6 | pool 6 dan 8: bagian dasar **+** bagian bertarif (K-129a) |
| IDLE | E5 + E6 | beban kapasitas menganggur **kedua** engine (K-31, K-131); hanya Februari berisi, 67.753.928 |
| JUAL_KHUSUS | E5 | beban penjualan khusus engine (K-13) |
| LABA_JUAL_ASET | umum + E6 | − (laba pelepasan aset register K-63 + laba (rugi) pelepasan truk K-125); Maret debit 133.333.333 |
| LAIN_LAIN | umum + E5 | − (input lain-lain + uang jaminan dipotong, K-19); kredit |
| GAJI_POKOK | umum | gaji bulanan termasuk tunjangan dan lembur, kelima kelompok (K-51); tanpa upah harian |
| UPAH_HARIAN | E5 + E6 | upah harian sortir + upah harian dan premi awak (K-52) |
| THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | umum | beban akrual kelima kelompok (K-53 sampai K-55), bukan pembayarannya |
| IMBALAN | umum | beban imbalan kerja (K-57), tanpa pengukuran kembali |
| KOMISI, PROMOSI | umum | K-41, K-42 |
| CKPN_BEBAN | umum | beban kerugian piutang (K-90) |
| GA_SEWA_KANTOR, GA_UTIL_KANTOR, GA_KOMUNIKASI, GA_ATK, GA_PERJALANAN, GA_PROFESIONAL, GA_IZIN, GA_ASURANSI, GA_TI, GA_BANK | umum | beban umum tunai yang diisi (K-45); GA_PEML_KANTOR, GA_REPRESENTASI, GA_SUMBANGAN, dan GA_LAIN_UMUM nol |
| JASA_MANAJEMEN | umum | alokasi biaya bersama antarentitas (K-45) |
| AMORT_PREPAID | umum | K-65 |
| PENY, PENY_ROU | umum | penyusutan register semua tujuan (K-62), tanpa truk dan docking; penyusutan aset hak guna (K-64) |
| BUNGA_BANK, BUNGA_SEWA | umum | bunga pinjaman (K-70); bunga sewa (K-64) |
| PDPT_BUNGA | umum | input bulanan (K-100); kredit |
| PROVISI_BEBAN | umum | beban provisi umum (K-67) |
| PAJAK_KINI, PAJAK_TANGGUHAN | umum | K-83, K-85 (pajak tangguhan kredit) |
| PPN_MASUK, PPH25 | umum | akun aset tanpa saldo sendiri: jumlah PPN masukan (K-81) dan jumlah PPh 25 dibayar sejak Januari; debit |
| UTANG_PPN | umum | − (saldo PPN bertanda K-82 + saldo akun PPN_MASUK) |
| UTANG_PPH | umum | − (utang PPh bertanda K-84 + saldo akun PPH25) |
| SALDO_LABA | umum | − saldo laba akhir bulan (K-72); **sudah memuat** laba tahun berjalan dan dividen |
| PERS_BAHAN | E5 | saldo bahan olah (K-27) |
| K5_ASET_KONTRAK | E5 | K-19a |
| UM_JUAL | E5 | − saldo uang muka pelanggan engine (K-18); uang muka lapis umum nol |
| K5_JAMINAN, K5_UTANG_PUNGUT | E5 | − uang jaminan (K-19); − pungutan titipan (K-19b) |
| K17_PROVISI_PEML | E5 | − saldo provisi penutupan (K-19c); nama akunnya "pemeliharaan besar konsesi" |
| ARM_PERS_OPS, ARM_UM_OPS, ARM_PIUTANG_KLAIM | E6 | persediaan BBM, ban dan pelumas (K-119); kasbon (K-120); piutang klaim (K-122) |
| ARM_DOCKING, ARM_ASET_UNIT | E6 | saldo docking (K-123); nilai buku truk (K-124), neto tanpa akun akumulasi |
| ASET_TETAP, AKUM, ADP | umum | register: harga perolehan, akumulasi penyusutan (kredit), aset dalam penyelesaian |
| KAS_DIBATASI_LAIN | umum | K-68 |
| akun neraca lain yang berisi | umum | saldo pos itu: KAS, PIUTANG (bruto), CKPN (kredit), PREPAID, ROU, ASET_PAJAK_TANGGUHAN (bertanda), UTANG_USAHA, UTANG_LAIN, AKRUAL, UTANG_GAJI, UTANG_BPJS, UTANG_THR, UTANG_BONUS, LIAB_IMBALAN, PROVISI (umum saja), UTANG_BANK (kedua fasilitas), LIAB_SEWA, MODAL, AKUM_OCI |
| akun yang nol di ketiga bulan | E5 | VARIANS, KAPITALISASI_BUNGA (pengurang beban bunga, kredit; tidak ada bunga yang dikapitalisasi ke hak konsesi), K5_INSENTIF_TANGGUH, K5_ASET_SEWA_GL, K5_PROP_INV, K17_HAK_KONSESI, K17_PIUT_KONSESI, K17_PIUT_KOMPENSASI, K17_ASET_KONTEN, K17_UTANG_KONTRAKTOR, K17_LIAB_KONSESI, K17_UTANG_PEMBERI, K17_PDPT_KONSTRUKSI, K17_PDPT_KOMPENSASI, K17_PDPT_BUNGA_EFEKTIF, K17_BEBAN_KONSTRUKSI, K17_BEBAN_AMORT_HAK, K17_BEBAN_BAGI_HASIL, K17_BEBAN_LAYANAN_BAYAR, K17_BEBAN_AMORT_KONTEN, K17_BEBAN_TURUN_KONTEN, K17_BEBAN_AKRESI_LIAB (K-17) |
| akun yang nol di ketiga bulan | E6 | ARM_PDPT_DASAR, ARM_PDPT_TAMBAHAN, ARM_PDPT_LEWAT, ARM_TANGANI, ARM_INPUT_LAIN |
| akun yang nol di ketiga bulan | umum | KIRIM, LISTING, UM_BELI, PIUTANG_TALANGAN, PPH_FINAL, UTANG_PPH_FINAL, SELISIH_KURS, DERIVATIF, DERIVATIF_LR |

Beban pokok laporan (K-100) tersebar di akun sifat di atas dan akun HPP (bahan olah saja); tidak ada akun yang memuat jumlahnya.

### O.3 Pos memo yang tidak memengaruhi laporan

Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo engine:** tarif neto, pendapatan, biaya, dan margin per ton tersedia dan terjual per jalur; kebutuhan operator; kapasitas trip, km kosong, unit-hari menganggur; langkah antara penyusutan truk (porsi unit dilepas, harga perolehan pembelian yang ikut dilepas dan yang masih dimiliki, dasar penyusutan; K-124); pendapatan, beban pokok, dan margin per trip dan per unit-hari armada (pendapatannya nol, jadi marginnya negatif sebesar beban pokok); bagian variabel beban pokok; dan semua cek.

**Memo lapis khusus** (per bulan; semua angka per ton memakai pembagi ton jasa seperti di O.1):
- Pendapatan jasa = pendapatan kotor tonase kanal umum dan berbahaya + retainer dan surcharge, **sebelum** potongan dan klaim (6.402.987.500; 5.045.972.500; 7.113.352.500). Pendapatan material = pendapatan kotor tonase kanal material. Jumlahnya lebih besar dari pendapatan bersih K-100; jangan memakainya sebagai pendapatan laporan. Laba kotor per ton memakai angka kotor ini.
- Amortisasi kapasitas lahan urug = nilai buku **semua** aset register × volume sel terpakai ÷ kapasitas urug; tidak masuk laba rugi. "Aset sel" menjumlah nilai buku semua aset register dan AdP, bukan hanya sel.
- Hari piutang memakai jumlah kedua pendapatan di atas sebagai pembagi; pos ini masuk `POS-RINCI.csv` dan didefinisikan di O.1.
- Persediaan material pulihan nol. Penjumlah ulang beban per sifat (BBM, kru, olah, perbaikan, penyusutan) tidak menyambung penuh ke beban pokok laporan.

**Pembanding aktual** kosong pada bulan BP, dan cek yang merujuknya tidak dinilai.
Input (kosong pada bulan BP): L3.OPS62.TON_TIMBANG, L3.OPS62.PDPT_JASA_GL, L3.OPS62.M3_SURVEI, L3.OPS62.BBM_PEMASOK, L3.OPS62.TON_MANIFEST_BERBAHAYA, L3.OPS62.PROVISI_GL, L2.E6.UNIT_REGISTER, L2.E6.PAKAI_GL, L2.E6.ASET_UNIT_GL, L2.E6.HARI_JALAN_AKTUAL.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota).

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kanal `c` | L1, E5, E6 | `jasa limbah umum`, `jasa limbah industri berbahaya`, `material pulihan dan energi` | satu daftar dipakai bersama (K-156) |
| jalur `t` | E5 | `jalur penimbunan dan insinerasi` (`L2.E5.BASIS_UPAH=BULANAN`), `jalur sortir dan daur ulang` (`L2.E5.BASIS_UPAH=JAM`) | K-10 sampai K-34; nama dirujuk K-19c, wajib persis |
| komponen layanan `q` | E5 | `retainer bulanan pelanggan`, `surcharge limbah khusus` | K-15, K-23 |
| bahan olah `m` | E5 | `bahan kimia pengolahan`, `solar alat berat` | K-24 sampai K-27 |
| energi `j` | E5 | `listrik proses` | K-28 |
| kewajiban `o` | E5 | `penutupan lahan urug`, `sanksi lingkungan` | K-19c, K-19d; nama wajib persis |
| judul `w` | E5 | tidak ada anggota | K-17 |
| pool `g` | E5 | `SDM tidak langsung`, `staf operasi`, `penyusutan aset operasi`, `listrik fasilitas`, `air dan utilitas`, `pemeliharaan peralatan`, `pemeliharaan bangunan`, `kebersihan dan keamanan`, `keselamatan dan mutu`, `asuransi operasi` | **wajib sepuluh, berurutan** seperti tabel K-29 |
| truk `v` | E6 | `truk angkut limbah umum`, `truk khusus limbah berbahaya` | K-110 sampai K-137 |
| input armada `m` | E6 | `BBM`, `ban dan pelumas` | K-117 sampai K-119; nama wajib persis |
| pool `g` | E6 | `sdm tidak langsung`, `staf armada`, `penyusutan armada`, `asuransi armada`, `izin dan uji berkala`, `pemeliharaan pool`, `telematika`, `utilitas pool`, `rumah tangga pool` | **wajib sembilan, berurutan** seperti tabel K-129 |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | nama wajib persis |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | `sel penimbunan dan lahan urug`, `insinerator dan instalasi olah`, `alat berat baru` (ketiganya `PABRIK`), `kendaraan operasional` (`JUAL`; dilepas Maret), `peralatan kantor` (`UMUM`); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `ekskavator sewa` (`L1.12.TUJUAN_SEWA=PABRIK`) | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E5.UNIT_TIPE, L2.E5.KANAL, L2.E5.LAYANAN, L2.E5.BAHAN, L2.E5.JENIS_ENERGI, L2.E5.POOL, L2.E5.KONSESI, L2.E6.ARMADA, L2.E6.KANAL, L2.E6.BAHAN_OPS, L2.E6.POOL, L3.OPS62.UNIT_TIPE, L3.OPS62.KANAL_E5, L3.OPS62.KANAL_E6, L3.OPS62.LAYANAN, L3.OPS62.BAHAN_E5, L3.OPS62.ARMADA, L3.OPS62.BAHAN_E6, L3.OPS62.KONSESI (semuanya lewat `anggota.csv`).

Isian teks lain: status `BP`; kelompok input armada `BBM` dan `PERAWATAN`; tanggal perolehan, bulan siap, bulan lepas, dan bulan mulai sewa (`YYYY-MM`).

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol):
- bernilai nol di masukan ini: muatan per trip untuk pasangan truk × kanal yang tidak diisi (tripnya nol);
- tidak nol di masukan ini: unit kelolaan bulan lalu (porsi unit dilepas K-124 dan nilai buku per unit K-125), jumlah ton diminta dan kapasitas per jalur (K-21), jumlah kapasitas kedua jalur, stok lalu + jumlah dibeli tiap bahan dan input (K-27, K-119), jumlah basis tiap pool kedua engine, kepadatan dan kapasitas urug (K-19c), 1 − porsi km kosong (K-113), trip per truk per hari, jumlah unit-hari siap (K-112), ton jasa (O.1), dan jumlah pendapatan jasa dan material (hari piutang, O.1).

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan); semuanya tidak nol di masukan ini: jumlah jam orang kedua jalur (K-33), jumlah kebutuhan awak kedua kelas (K-133), utilisasi normal kedua engine (K-31, K-131), masa uang muka kanal yang punya uang muka, interval docking dan umur unit baru yang punya pengeluaran, umur aset, masa sewa, masa manfaat biaya dibayar di muka, dan hari kalender (bulan itu, dan bulan lalu untuk piutang klaim K-122).
