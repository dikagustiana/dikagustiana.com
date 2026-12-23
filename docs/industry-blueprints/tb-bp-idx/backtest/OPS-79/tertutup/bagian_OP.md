## O. Pos rincian, akun TB, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos dihitung per bulan (bukan kumulatif) menurut kebijakan yang dirujuk. Pos berdimensi ditulis untuk semua anggota; yang tidak berisi bernilai nol. Pos bernama sama di E5 dan E6 adalah pos berbeda.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.OPS79.TIKET_DIMUKA_NETO | Penerimaan tiket di muka per kanal bulan itu (K-18) = porsi di muka × (1 − refund) × pendapatan **kotor** angkutan; dasarnya **tidak** dikurangi potongan dan **tidak** memuat nontarif; ini arus penerimaan, **bukan** saldo. |
| L3.OPS79.BEBAN_PENJUALAN_KANAL | Komisi agen + biaya pembayaran per kanal (K-13), dari pendapatan kotor angkutan; **tidak** termasuk promosi, SDM penjualan, dan PPN. |
| L3.OPS79.PENYISIHAN_KEMBALI | Penyisihan pengembalian kapal sewa bulan itu (K-17a), setelah dikurangi bagian yang diklaim dari deposit; **tidak** termasuk akresi. |
| L2.E5.KAP_BULAN | Kapasitas per tipe (K-20) = tempat tersedia × hari jual × km per tempat per hari; **setelah** tempat tutup dan hari tutup; kapasitas-km. |
| L2.E5.TERJUAL | Kapasitas-km terjual per tipe × kanal (K-21), setelah skenario dan batas kapasitas; **termasuk** layanan publik. |
| L2.E5.OKUPANSI_TOTAL | Jumlah terjual kedua tipe ÷ jumlah kapasitas kedua tipe (K-21); **bukan** rata-rata okupansi per tipe; tidak dibatasi utilisasi normal. |
| L2.E5.PDPT_NETO | Pendapatan neto angkutan per tipe × kanal (K-14) = kotor − potongan − klaim (nol); **tidak** termasuk nontarif, kompensasi layanan publik, dan PPN. |
| L2.E5.PDPT_LAYANAN | Pendapatan nontarif per komponen × kanal (K-15); **tidak** termasuk pendapatan angkutan dan PPN. |
| L2.E5.PDPT_NETO_KANAL | Pendapatan neto kanal (K-16) = angkutan neto kedua tipe + ketiga komponen nontarif; **tidak** termasuk kompensasi layanan publik; **tidak** dikurangi beban penjualan kanal. |
| L2.E5.SALDO_MUKA | Saldo akhir tiket di muka per kanal (K-18) = saldo lalu + penerimaan − yang diperhitungkan; tanpa PPN; **tidak** termasuk uang jaminan dan pungutan. |
| L2.E5.SALDO_PUNGUT | Saldo akhir pungutan pihak ketiga per kanal (K-19b) = pungutan bulan itu, karena saldo lalu disetor penuh. |
| L2.E5.ASET_KONTRAK | Angkutan selesai belum bernota per kanal (K-19a), dari pendapatan neto angkutan dan hari kalender; tanpa PPN; **tidak** termasuk piutang usaha dan piutang kompensasi. |
| L2.E5.SALDO_PIUT_KOMP | Saldo akhir piutang kompensasi pemerintah (K-17), di anggota `kompensasi layanan publik`; dua anggota lain nol. |
| L2.E5.SALDO_PROVISI | Saldo akhir provisi pengembalian kapal sewa (K-17a), di anggota `kondisi pengembalian armada`; **termasuk** akresi dan dikurangi pekerjaan dibayar; **tidak** termasuk provisi umum. |
| L2.E5.SALDO_BAHAN | Saldo Rp akhir makanan penumpang (K-27); tanpa PPN; **tidak** termasuk persediaan armada. |
| L2.E5.ENERGI_T | Listrik langsung terminal dan dermaga per tipe (K-28), sudah diindeks; **tidak** termasuk pool listrik terminal. |
| L2.E5.UPAH_T | Upah langsung per tipe (K-33) = 30% × **seluruh** biaya SDM LANGSUNG (termasuk premi awak, THR, bonus, BPJS) menurut jam orang; **tidak** termasuk TIDAK_LANGSUNG dan STAF_PABRIK. |
| L2.E5.OVH_GERAK | Bagian mengikuti kegiatan pool 4, 5, dan 6 per tipe (K-29a); **tanpa** faktor serap; **tidak** termasuk bagian dasar dan listrik langsung. |
| L2.E5.OVH_T | Overhead per tipe (K-32) = alokasi (variabel + tetap terserap) sepuluh pool + bagian bertarif; **tidak** termasuk upah langsung, listrik langsung, dan beban menganggur. |
| L2.E5.IDLE | Beban kapasitas menganggur E5 (K-31) = bagian tetap pool dasar yang tidak terserap; **tidak** termasuk beban menganggur E6. |
| L2.E5.HPP_T | Beban pokok per tipe (K-34) = upah + listrik langsung + overhead; **tidak** termasuk makanan, beban menganggur, penyisihan pengembalian, dan biaya armada E6. |
| L2.E5.HPP_Q | Beban pokok per komponen nontarif (K-34) = biaya makanan; hanya pendapatan tambahan yang berisi. |
| L2.E6.UNIT_HARI_SIAP | Unit-hari siap per kelas (K-118) = unit tersedia (**akhir bulan lalu**) × hari siap; kapal baru ikut mulai bulan berikutnya; termasuk kapal sewa. |
| L2.E6.JARAK_TOTAL | Km total per kelas (K-120), **termasuk** km posisi kosong. |
| L2.E6.BELI_UNIT | Jumlah bahan bakar dan komponen dibeli (K-122) = pemakaian + target stok − stok lalu, minimal nol; satuan input, bukan rupiah. |
| L2.E6.HARGA_RATA | Harga rata-rata tertimbang per input (K-123), dari saldo lalu + pembelian; rupiah; **bukan** harga beli bulan itu. |
| L2.E6.BEBAN_BBM | Beban bahan bakar per kelas (K-123) = pemakaian (termasuk selisih 2%) × harga rata-rata; **tidak** termasuk komponen. |
| L2.E6.BEBAN_SERVIS | Servis per kelas (K-126), bagian per km + bagian per unit, sudah diindeks; **tidak** termasuk komponen, perbaikan darurat, docking, dan pool bengkel. |
| L2.E6.BEBAN_RUTE | Jasa prasarana per kelas (K-124), sudah diindeks; **tidak** termasuk tunjangan awak. |
| L2.E6.UTIL_ARMADA | Utilisasi armada (K-119) = unit-hari terpakai ÷ unit-hari siap, kedua kelas dijumlah; tidak dibatasi 1. |
| L2.E6.UPAH_VARIABEL | Premi awak kedua kelas (K-52), sudah × indeks upah; **tidak** termasuk gaji bulanan, THR, bonus, BPJS, tunjangan awak (K-124), dan biaya shift (tidak ada); **sebelum** porsi bersama. |
| L2.E6.UPAH_ARMADA | Upah awak per kelas (K-133) = 70% × **seluruh** biaya SDM LANGSUNG menurut porsi awak; **tidak** termasuk tunjangan awak dan pool SDM. |
| L2.E6.DOCKING_SALDO | Saldo docking dikapitalisasi per kelas (K-128) = saldo lalu + pengeluaran − amortisasi; **tidak** termasuk nilai buku kapal. |
| L2.E6.ASET_UNIT_SALDO | Nilai buku kapal kelolaan engine per kelas (K-128a), lama dan baru; **tidak** termasuk docking dan aset hak guna kapal sewa. |
| L2.E6.PENY_UNIT | Penyusutan kapal kelolaan per kelas (K-128a), saldo pembuka + pembelian baru, tanpa kapal yang dilepas sejak bulan lepas (tidak ada di masukan ini); **tidak** termasuk amortisasi docking dan pool penyusutan. |
| L2.E6.OVH_ARMADA | Overhead per kelas (K-132) = alokasi (variabel + tetap terserap) sembilan pool + bagian bertarif; **tidak** termasuk upah awak, servis, docking, penyusutan kapal, dan beban menganggur. |
| L2.E6.IDLE | Beban kapasitas menganggur E6 (K-131); **tidak** termasuk beban menganggur E5, docking, dan penyusutan kapal. |
| L2.E6.HPP | Beban pokok per kelas (K-137), semua komponennya; **tidak** termasuk beban menganggur. |
| L3.OPS79.LABA_KOTOR_PER_PERJALANAN | (Pendapatan bersih laporan, termasuk kompensasi layanan publik − beban pokok kedua engine, termasuk beban menganggur dan penyisihan pengembalian) ÷ jumlah perjalanan kedua kelas (K-112). |
| L3.OPS79.PERAWATAN_PER_PERJALANAN | (Servis, K-126 + beban komponen, K-123 + amortisasi docking, K-128) kedua kelas ÷ jumlah perjalanan; **tidak** termasuk perbaikan darurat, pool bengkel, dan penyisihan pengembalian. |

### O.2 Isi akun TB

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. Akun neraca = saldo akhir bulan (aset debit positif, liabilitas dan ekuitas kredit negatif). Beban dicatat **menurut sifat** dan **sebelum** dibagi ke engine: gaji di akun SDM, penyusutan di akun PENY dan PENY_ROU. Tidak ada eliminasi antar-engine.

Kontrol TB: jumlah semua akun neraca = 0, dan jumlah akun laba rugi **tanpa IDLE** = − laba bersih kumulatif. Bila IDLE ikut dijumlah, selisihnya tepat sebesar saldo IDLE, karena IDLE mencatat ulang bagian overhead yang tidak terserap, yang biayanya sudah ada di akun sifatnya, dan belum punya akun lawan. IDLE satu-satunya akun seperti itu di paket ini.

| Akun | Engine | Isi (arus bulanan yang dijumlah) |
|---|---|---|
| PENJUALAN | E5 | pendapatan **kotor** angkutan (K-10), sebelum potongan; tanpa nontarif dan kompensasi; kredit |
| POTONGAN | E5 | K-11; debit |
| K5_PDPT_LAYANAN | E5 | pendapatan ketiga komponen nontarif (K-15); kredit |
| K17_PDPT_KOMPENSASI | E5 | klaim kompensasi layanan publik (K-17), bukan kas yang diterima; kredit |
| K17_BEBAN_PEML_PERIODIK | E5 | penyisihan pengembalian kapal sewa (K-17a) |
| K17_BEBAN_AKRESI_PROVISI | E5 | akresi provisi pengembalian (K-17a) |
| K17_BEBAN_DENDA | E5 | kompensasi penumpang (K-17b) |
| HPP | E5 | biaya makanan penumpang: pemakaian (K-24) × harga rata-rata (K-27); debit. **Hanya bahan**: upah, listrik, overhead, penyisihan pengembalian, dan seluruh biaya armada E6 tidak ada di sini (bahan bakar dan komponen di ARM_BBM dan ARM_BAHAN_AWAT). Lawannya PERS_BAHAN |
| ENERGI | E5 | listrik langsung (K-28) |
| K5_OPS_LISTRIK, K5_OPS_AIR, K5_OPS_PEML_ALAT | E5 | pool 4, 5, 6: bagian dasar **+** bagian bertarif (K-29a) |
| K5_OPS_PEML_BANG, K5_OPS_KEBERSIHAN, K5_OPS_MUTU, K5_OPS_ASURANSI | E5 | pool 7 sampai 10 (K-29), penuh sebelum faktor serap |
| JUAL_KHUSUS | E5 | beban penjualan kanal (K-13) |
| ARM_BBM, ARM_BAHAN_AWAT | E6 | beban bahan bakar; beban komponen (K-123) |
| ARM_SERVIS, ARM_DARURAT | E6 | K-126; perbaikan darurat bruto (K-127) |
| ARM_UJ, ARM_RUTE | E6 | tunjangan awak (dibayar tunai lewat kasbon, tidak ada di AKRUAL, UTANG_LAIN, dan PPN_MASUK); jasa prasarana (K-124) |
| ARM_AMORT_DOCKING, ARM_PENY_UNIT | E6 | K-128; K-128a |
| ARM_PDPT_KLAIM | E6 | klaim asuransi yang pulih (K-127); kredit |
| OVH_ARM_ASURANSI, OVH_ARM_IZIN, OVH_ARM_TELEMATIKA, OVH_ARM_RT | E6 | pool 4, 5, 7, 9 (K-129), penuh sebelum faktor serap |
| OVH_ARM_BENGKEL, OVH_ARM_UTILITAS | E6 | pool 6 dan 8: bagian dasar **+** bagian bertarif (K-129a) |
| IDLE | E5 + E6 | beban kapasitas menganggur **kedua** engine (K-31, K-131); hanya Februari berisi, 87.089.103 |
| GAJI_POKOK | umum | gaji bulanan termasuk tunjangan dan lembur, kelima kelompok (K-51); tanpa premi awak |
| UPAH_HARIAN | E6 | premi awak (K-52) |
| THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | umum | beban akrual kelima kelompok (K-53 sampai K-55), bukan pembayarannya |
| IMBALAN | umum | beban imbalan kerja (K-57), tanpa pengukuran kembali |
| PROMOSI | umum | K-42 |
| CKPN_BEBAN | umum | beban kerugian piutang (K-90); bisa kredit |
| GA_SEWA_KANTOR, GA_UTIL_KANTOR, GA_KOMUNIKASI, GA_ATK, GA_PERJALANAN, GA_PROFESIONAL, GA_IZIN, GA_ASURANSI, GA_TI, GA_BANK | umum | sepuluh beban umum tunai yang diisi (K-45); empat akun GA lain nol |
| JASA_MANAJEMEN | umum | alokasi biaya bersama antarentitas (K-45) |
| AMORT_PREPAID | umum | K-65 |
| PENY, PENY_ROU | umum | penyusutan register semua tujuan (K-62); penyusutan aset hak guna (K-64). **Tidak** termasuk docking dan kapal kelolaan |
| BUNGA_BANK, BUNGA_SEWA | umum | bunga pinjaman (K-70); bunga sewa (K-64) |
| PDPT_BUNGA | umum | input bulanan (K-100); kredit |
| LAIN_LAIN | umum + E5 | input lain-lain (K-100) **+ uang jaminan pelanggan yang dipotong** (K-19); kredit |
| PROVISI_BEBAN | umum | beban provisi umum (K-67) |
| PAJAK_KINI, PAJAK_TANGGUHAN | umum | K-83 (turun di Februari), K-85 (kredit) |
| PPN_MASUK, PPH25 | umum | akun aset tanpa saldo sendiri: jumlah PPN masukan (K-81) dan jumlah PPh 25 dibayar sejak Januari; debit |
| UTANG_PPN | umum | − (saldo PPN bertanda K-82 + saldo akun PPN_MASUK) |
| UTANG_PPH | umum | − (utang PPh bertanda K-84 + saldo akun PPH25) |
| SALDO_LABA | umum | − saldo laba akhir bulan (K-72); **sudah memuat** laba tahun berjalan dan dividen |
| PERS_BAHAN | E5 | saldo makanan (K-27) |
| K5_ASET_KONTRAK, K17_PIUT_KOMPENSASI | E5 | aset kontrak (K-19a); piutang kompensasi (K-17) |
| UM_JUAL | E5 | − saldo tiket di muka (K-18); uang muka pelanggan lapis umum nol |
| K5_JAMINAN, K5_UTANG_PUNGUT, K17_PROVISI_PEML | E5 | − uang jaminan (K-19); − pungutan (K-19b); − provisi pengembalian (K-17a) |
| ARM_PERS_OPS, ARM_UM_OPS, ARM_PIUTANG_KLAIM | E6 | persediaan bahan bakar dan komponen (K-123); kasbon (K-124); piutang klaim (K-127) |
| ARM_ASET_UNIT, ARM_DOCKING | E6 | nilai buku kapal kelolaan (K-128a); saldo docking (K-128) |
| ASET_TETAP, AKUM, ADP | umum | harga perolehan register, akumulasi penyusutan (kredit), aset dalam penyelesaian (Januari 1,5 M) |
| AKUM_OCI | umum | − akumulasi penghasilan komprehensif lain (K-72; Maret debit 20 juta) |
| akun neraca lain yang berisi | umum | saldo pos itu: KAS, PIUTANG (bruto), CKPN (kredit), UM_BELI (uang muka pemasok), PREPAID, ROU, ASET_PAJAK_TANGGUHAN, UTANG_USAHA, UTANG_LAIN, AKRUAL, UTANG_GAJI, UTANG_BPJS, UTANG_THR, UTANG_BONUS, LIAB_IMBALAN, PROVISI (umum), UTANG_BANK (kedua fasilitas), LIAB_SEWA, MODAL |
| akun yang nol di ketiga bulan | E5 | KLAIM, KAPITALISASI_BUNGA (pengurang beban bunga, kredit; tidak ada bunga yang dikapitalisasi ke hak konsesi), K5_ASET_SEWA_GL, K5_INSENTIF_TANGGUH, K5_PROP_INV, K17_BEBAN_KONSTRUKSI, K17_PDPT_KONSTRUKSI, K17_HAK_KONSESI, K17_BEBAN_AMORT_HAK, K17_PIUT_KONSESI, K17_PDPT_BUNGA_EFEKTIF, K17_BEBAN_BAGI_HASIL, K17_UTANG_PEMBERI, K17_LIAB_KONSESI, K17_BEBAN_AKRESI_LIAB, K17_UTANG_KONTRAKTOR, K17_BEBAN_LAYANAN_BAYAR, K17_ASET_KONTEN, K17_BEBAN_AMORT_KONTEN, K17_BEBAN_TURUN_KONTEN |
| akun yang nol di ketiga bulan | E6 | ARM_PDPT_DASAR, ARM_PDPT_TAMBAHAN, ARM_PDPT_LEWAT, ARM_TANGANI, ARM_SEWA_VENDOR, ARM_INPUT_LAIN, VARIANS |
| akun yang nol di ketiga bulan | umum | KIRIM, KOMISI, LISTING, GA_PEML_KANTOR, GA_REPRESENTASI, GA_SUMBANGAN, GA_LAIN_UMUM, LABA_JUAL_ASET, SELISIH_KURS, DERIVATIF, DERIVATIF_LR, PPH_FINAL, UTANG_PPH_FINAL, PIUTANG_TALANGAN, KAS_DIBATASI_LAIN |

Beban pokok laporan (K-100) tersebar di akun sifat di atas dan akun HPP (makanan saja); tidak ada akun yang memuat jumlahnya.

### O.3 Pos memo yang tidak memengaruhi laporan

Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo engine:** permintaan ditolak, okupansi dan biaya per kapasitas-km per tipe, margin per tipe, kebutuhan operator dan jam orang tersedia, muatan efektif per perjalanan, kapasitas perjalanan, unit-hari menganggur, km kosong, langkah antara penyusutan kapal (porsi unit dilepas, harga perolehan pembelian yang ikut dilepas dan yang masih dimiliki, dasar penyusutan; K-128a), bagian variabel beban pokok, beban pokok per perjalanan dan per unit-hari, dan semua cek. Margin per kelas E6 hanya berisi biaya (margin persennya nol) karena armada tidak punya pendapatan; abaikan.

**Memo lapis khusus** (per bulan):
- Perjalanan, penumpang menurut model (= kapasitas-km penumpang terjual ÷ jarak rata-rata per penumpang), dan per perjalanan: pendapatan, beban pokok, bahan bakar, jasa prasarana, awak (upah awak + tunjangan awak), perawatan, kepemilikan armada, dan beban penjualan kanal.
- Penyusutan armada menurut lapis khusus = pool 3 E6 + penyusutan kapal kelolaan + amortisasi docking. Amortisasi docking ada **juga** di perawatan per perjalanan; jangan menjumlahkan keduanya.
- Pecahan uang muka pemasok (K-93) menurut porsi pembelian, deposit sewa, dan dana perawatan. Hanya tampilan.
- Program loyalitas: pendapatan = (poin ditukar + poin kedaluwarsa) × nilai wajar; liabilitas = poin beredar × nilai wajar. Tidak ada di laba rugi, neraca, atau TB.
- Antarpengangkut = (porsi diangkut untuk pengangkut lain − porsi diterima) × pendapatan neto angkutan tipe penumpang. Tidak ada di laba rugi atau neraca.
- Pendapatan, beban, dan saldo lain di lapis khusus hanya menampilkan ulang pos K-10 sampai K-137.

Input memo: L3.OPS79.JARAK_RATA_PENUMPANG, L3.OPS79.PORSI_UM_PEMBELIAN, L3.OPS79.PORSI_DEPOSIT_SEWA, L3.OPS79.PORSI_DEPOSIT_PERAWATAN, L3.OPS79.POIN_DIBERIKAN, L3.OPS79.POIN_DITUKAR, L3.OPS79.POIN_KEDALUWARSA, L3.OPS79.NILAI_WAJAR_POIN, L3.OPS79.PORSI_DITERIMA_DARI_PENGANGKUT, L3.OPS79.PORSI_DIANGKUT_UNTUK_PENGANGKUT.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai.
Input (kosong pada bulan BP): L3.OPS79.POIN_AWAL, L3.OPS79.POIN_SISTEM, L3.OPS79.BAGIAN_NETO_CLEARING, L3.OPS79.PDPT_PENUMPANG_GL, L3.OPS79.BAHAN_BAKAR_PEMASOK, L3.OPS79.PENUMPANG_BOARDING, L3.OPS79.KOMPENSASI_PEMERINTAH, L3.OPS79.LIAB_SEWA_LESSOR, L3.OPS79.UM_TIKET_GL, L3.OPS79.LIAB_POIN_GL, L2.E6.UNIT_REGISTER, L2.E6.PAKAI_GL, L2.E6.ASET_UNIT_GL, L2.E6.HARI_JALAN_AKTUAL.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota).

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kanal `c` | L1, E5, E6 | `penumpang berjadwal`, `barang kendaraan dan pos`, `layanan publik bersubsidi` | satu daftar dipakai bersama (K-154) |
| tipe `t` | E5 | `kapasitas penumpang`, `kapasitas barang dan kendaraan` (keduanya `L2.E5.BASIS_UPAH=BULANAN`) | K-10, K-20 |
| komponen `q` | E5 | `pendapatan tambahan penumpang`, `biaya administrasi dan penalti refund`, `tiket kedaluwarsa tidak terpakai` | K-15 |
| bahan `m` | E5 | `makanan dan minuman penumpang` | K-24 sampai K-27 |
| energi `j` | E5 | `listrik terminal dan dermaga` | K-28 |
| konsesi `o` | E5 | `kompensasi layanan publik`, `kondisi pengembalian armada`, `kompensasi penumpang` | K-17, K-17a, K-17b; nama wajib persis |
| pool `g` | E5 | `SDM tidak langsung`, `staf operasi`, `penyusutan aset operasi`, `listrik terminal`, `air dan utilitas`, `pemeliharaan peralatan`, `pemeliharaan terminal`, `kebersihan dan keamanan`, `keselamatan dan mutu`, `asuransi operasi` | **wajib sepuluh, berurutan** seperti tabel K-29 |
| kelas `v` | E6 | `armada penumpang`, `armada barang dan kendaraan` | K-112 sampai K-137 |
| input armada `m` | E6 | `bahan bakar` (BBM), `komponen perawatan` (PERAWATAN); kelompoknya diisi lewat L3.OPS79.KELOMPOK_INPUT_ARMADA | K-121 sampai K-123; nama wajib persis |
| pool `g` | E6 | `sdm tidak langsung`, `staf armada`, `penyusutan armada`, `asuransi armada`, `izin dan kelaikan`, `hangar galangan dan bengkel`, `sistem operasi`, `utilitas pool`, `rumah tangga pool` | **wajib sembilan, berurutan** seperti tabel K-129 |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | nama wajib persis |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | `dermaga dan terminal`, `peralatan terminal dan tiket`, `gangway dan peralatan sandar baru` (ketiganya `PABRIK`), `kendaraan operasional` (`JUAL`), `peralatan kantor` (`UMUM`); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `kapal roro sewa` (`L1.12.TUJUAN_SEWA=PABRIK`) | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E5.UNIT_TIPE, L2.E5.KANAL, L2.E5.LAYANAN, L2.E5.BAHAN, L2.E5.JENIS_ENERGI, L2.E5.POOL, L2.E5.KONSESI, L2.E6.ARMADA, L2.E6.KANAL, L2.E6.BAHAN_OPS, L2.E6.POOL, L3.OPS79.UNIT_TIPE, L3.OPS79.KANAL_E5, L3.OPS79.KANAL_E6, L3.OPS79.LAYANAN, L3.OPS79.BAHAN_E5, L3.OPS79.ARMADA, L3.OPS79.BAHAN_E6, L3.OPS79.KONSESI (semuanya lewat `anggota.csv`).

Isian teks lain: status `BP`; tanggal perolehan, bulan siap, dan bulan mulai sewa (`YYYY-MM`).

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol); semuanya tidak nol di masukan ini: jumlah permintaan per tipe dan jumlah kapasitas (K-21), jam sampai pengembalian (K-17a), stok lalu + jumlah dibeli tiap bahan dan input (K-27, K-123), jumlah basis tiap pool kedua engine, 1 − porsi km kosong (K-120), perjalanan per unit per hari siap dan jumlah unit-hari siap (K-119, K-129a), unit kelolaan bulan lalu (porsi unit dilepas dan nilai buku per unit, K-128a), jumlah perjalanan (O.1). Pendapatan per perjalanan E6 nol (K-110), jadi margin persennya (memo) nol.

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan); semuanya tidak nol di masukan ini: jumlah jam orang kedua tipe (K-33), jumlah awak kedua kelas (K-133), utilisasi normal kedua engine (K-31, K-131), masa tiket di muka bagi kanal yang menerima tiket di muka (K-18), sisa umur docking dan kapal kelolaan bila diisi nol (K-128, K-128a), interval docking dan umur kapal baru bila ada pengeluaran, umur aset, masa sewa, masa manfaat biaya dibayar di muka, dan hari kalender (bulan itu, dan bulan lalu untuk piutang klaim K-127).
