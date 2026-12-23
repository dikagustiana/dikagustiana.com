## O. Pos rincian, akun TB, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan (bukan kumulatif, kecuali yang namanya kumulatif atau saldo) menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan. Sel yang kombinasinya tidak punya isian bernilai nol.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.OPS44.JAM_OP_PLAN | Jam operasi rencana per kelas alat × jenis pekerjaan (K-12) = volume pekerjaan rencana ÷ produktivitas; **sebelum** skenario volume; nol bila produktivitas kosong; **tidak** termasuk jam alat sewa pihak ketiga. |
| L2.E6.UNIT_HARI_SIAP | Unit-hari siap per kelas (K-11) = unit tersedia (unit akhir **bulan lalu**) × hari siap per unit; **tidak** memuat unit yang masuk bulan itu. |
| L2.E6.HARI_JALAN | Unit-hari terpakai per kelas (K-31) = jam operasi kelas ÷ jam operasi per hari siap; **tidak** sama dengan unit-hari siap dan tidak dibatasi olehnya. |
| L2.E6.UTIL_ARMADA | Utilisasi armada (K-31) = jumlah unit-hari terpakai ÷ jumlah unit-hari siap ketiga kelas; **bukan** rata-rata utilisasi per kelas dan bukan fleet utilisation isian. |
| L2.E6.FAKTOR_SERAP | Faktor serap armada (K-31) = min(1; utilisasi armada ÷ 0,78); **tidak** sama dengan faktor serap kontrak. |
| L2.E6.BELI_RP | Nilai pembelian per input armada (K-22) = jumlah dibeli × harga beli bulan itu, tanpa PPN; **tidak** termasuk servis, perbaikan, atau pembelian unit. |
| L2.E6.HARGA_RATA | Harga rata-rata tertimbang per input (K-23) = (saldo Rp lalu + pembelian) ÷ (stok lalu + jumlah dibeli); **tidak** sama dengan harga beli bulan itu. |
| L2.E6.BEBAN_BBM | Beban solar per kelas (K-23) = pemakaian solar **termasuk** selisih pemakaian 2% × harga rata-rata; **tidak** termasuk pelumas. |
| L2.E6.BEBAN_BAHAN_AWAT | Beban ban dan pelumas per kelas (K-23), pada harga rata-rata; **tidak** termasuk servis dan suku cadang. |
| L2.E6.BEBAN_SERVIS | Beban servis dan suku cadang per kelas (K-26) = jam operasi × biaya per jam × indeks inflasi; **tidak** termasuk ban, pelumas, dan perbaikan kerusakan. |
| L2.E6.PIUTANG_KLAIM | Saldo piutang klaim kerusakan (K-27) = klaim yang pulih bulan itu semua kelas (dikalikan 60 ÷ hari kalender, paling banyak 1) + bagian klaim **bulan lalu** yang belum cair; **tidak** memuat klaim yang lebih tua dari bulan lalu, dan tidak pernah lebih besar dari klaim dua bulan itu. |
| L2.E6.PENY_UNIT | Penyusutan unit armada baru per kelas (K-28), mulai bulan pembelian; **tidak** termasuk penyusutan armada lama di register; unit kelolaan yang dilepas tidak disusutkan sejak bulan lepas (tidak ada di masukan ini, K-14). |
| L2.E6.UPAH_VARIABEL | Upah harian dan premi operator armada (K-33a), sudah × indeks upah; **tidak** termasuk gaji bulanan, THR, bonus, BPJS; tidak ada biaya shift; sebelum dibagi 85/15. |
| L2.E6.UPAH_ARMADA | Upah operator per kelas (K-33) = biaya SDM LANGSUNG (**termasuk** upah harian dan premi) × 0,85 × porsi kebutuhan operator kelas; **tidak** termasuk 15% yang dipikul kontrak. |
| L2.E6.POOL_GERAK_TOTAL | Bagian mengikuti kegiatan pool pemeliharaan pool + utilitas pool (K-29a); **tidak** termasuk bagian dasar kedua pool itu. |
| L2.E6.OVH_ARMADA | Overhead per kelas (K-32) = alokasi sembilan pool (variabel + tetap terserap) + bagian mengikuti kegiatan; **tidak** termasuk upah operator, servis, penyusutan unit baru, dan beban kapasitas menganggur. |
| L2.E6.IDLE | Beban kapasitas menganggur armada (K-31) = jumlah bagian tetap pool × (1 − faktor serap armada); **tidak** termasuk beban kapasitas menganggur kontrak. |
| L2.E6.HPP | Beban pokok per kelas alat (K-37), perbaikan kerusakan bruto; **tidak** termasuk beban kapasitas menganggur dan tidak dikurangi klaim yang pulih. |
| L2.E6.IF_OVH_TUNAI | Overhead tunai armada (K-38) = pool 4–9 (dasar + mengikuti kegiatan) + servis + perbaikan kerusakan; **tidak** termasuk solar, ban, pelumas, upah, penyusutan, dan uang jalan (nol, dibayar lewat kasbon, K-14). |
| L3.OPS44.TARIF_EFEKTIF | Tarif efektif per kontrak × item (K-111) = tarif dasar + eskalasi solar bulan itu; tanpa PPN; juga dipakai sebagai harga pekerjaan tambah (K-112); **tidak** sama dengan memo harga kontrak per satuan item. |
| L3.OPS44.BIAYA_ARMADA_E7 | Biaya armada yang dibagikan per kontrak (K-142) = jumlah beban pokok ketiga kelas × porsi nilai terpasang bulan itu; **tidak** termasuk beban kapasitas menganggur armada, dan bukan bagian biaya kontrak bulan itu. |
| L3.OPS44.BEBAN_MOBIL | Beban mobilisasi dan demobilisasi per kontrak (K-126) = biaya mobilisasi × nilai terpasang bulan itu ÷ anggaran biaya langsung termasuk VO + demobilisasi di bulan serah terima akhir; **tidak** termasuk tagihan mobilisasi ke pemilik. |
| L2.E7.NILAI_KONTRAK_AWAL | Nilai kontrak awal per kontrak (K-111) = Januari: seluruh volume kontrak × tarif efektif; sesudahnya: nilai bulan lalu + perubahan tarif × volume yang belum dikerjakan di awal bulan (+ tambahan volume kontrak × tarif bulan itu, nol di sini); semua item termasuk mobilisasi; **bukan** seluruh volume × tarif bulan itu; **tidak** termasuk VO sah. |
| L2.E7.NILAI_VO_SAH | Nilai VO sah bulan itu per kontrak (K-112) = volume VO × tarif efektif item bulan itu × porsi sah; **bukan** kumulatif dan tidak memakai harga sebaran anggaran. |
| L2.E7.EV_BULAN | Nilai terpasang bulan itu per kontrak menurut anggaran (K-113), **termasuk** VO (sah maupun tidak) dan bagian alat sewa pihak ketiga; **bukan** pendapatan dan bukan biaya sesungguhnya. |
| L2.E7.PROGRES_KUM | Progres fisik kumulatif per kontrak (K-113) = nilai terpasang kumulatif ÷ anggaran biaya langsung termasuk VO; **tidak** sama dengan persentase penyelesaian. |
| L2.E7.EAC | Estimasi biaya sampai selesai per kontrak (K-114) = biaya kumulatif (**termasuk** biaya armada yang dibagikan) + sisa biaya langsung + sisa overhead; **tidak** termasuk beban pemeliharaan, kapasitas menganggur kedua engine, dan sisa mobilisasi. |
| L2.E7.POC_KUM | Persentase penyelesaian kumulatif per kontrak (K-114) = min(1; biaya kumulatif ÷ EAC). |
| L2.E7.PDPT_POC | Pendapatan bulan itu per kontrak (K-115) = nilai kontrak efektif × persentase penyelesaian − pendapatan kumulatif bulan lalu; **bukan** termin dan bukan volume × tarif. |
| L2.E7.POTONG_UM | Pelunasan uang muka dari termin per kontrak (K-119) = min(saldo lalu + uang muka diterima; termin bruto × porsi uang muka); **tidak** sama dengan uang muka diterima. |
| L2.E7.RETENSI_CAIR | Retensi ditagih per kontrak (K-119), hanya di bulan serah terima akhir = saldo retensi lalu + retensi ditahan bulan itu; tanpa PPN. |
| L2.E7.TAGIH_PIUTANG | Dasar piutang per kontrak (K-119) = termin bruto − pelunasan uang muka − retensi ditahan + retensi ditagih; **tanpa** PPN; **tidak** termasuk uang muka diterima. |
| L2.E7.ASET_KONTRAK | Aset kontrak per kontrak (K-119a) = posisi neto bila positif; **tidak** termasuk piutang retensi dan tidak dikurangi saldo uang muka. |
| L2.E7.LIAB_KONTRAK | Liabilitas kontrak per kontrak (K-119a) = nilai mutlak posisi neto bila negatif; **tidak** termasuk saldo uang muka kontrak. |
| L2.E7.UTIL_PENENTU | Utilisasi tertinggi di antara kedua regu lapangan (K-125); **tidak** memakai utilisasi alat. |
| L2.E7.BIAYA_SUBKON_SEWA | Biaya alat sewa pihak ketiga per kontrak (K-124); **tidak** termasuk biaya armada sendiri. |
| L2.E7.UPAH_PROYEK | Upah langsung per kontrak (K-133) = biaya SDM LANGSUNG (**termasuk** premi operator armada) × 0,15 × porsi jam orang kontrak. |
| L2.E7.OVH_PROYEK | Overhead lapangan per kontrak (K-132) = alokasi pool kontrak (variabel + tetap terserap) + bagian mengikuti kegiatan uji mutu; **tidak** termasuk upah langsung, mobilisasi, dan beban kapasitas menganggur. |
| L2.E7.IDLE | Beban kapasitas menganggur kontrak (K-131), termasuk biaya SDM LANGSUNG bagian kontrak bila jam orang total nol (nol di masukan ini); **tidak** termasuk milik armada dan bukan biaya kontrak. |
| L2.E7.BIAYA_KONTRAK | Biaya kontrak bulan itu per kontrak (K-134) = upah langsung + alat sewa pihak ketiga + overhead lapangan + mobilisasi dan demobilisasi; **tidak** termasuk biaya armada yang dibagikan, beban pemeliharaan, dan beban kapasitas menganggur. |

### O.2 Isi akun TB

Debit positif, kredit negatif. Akun laba rugi mulai dari nol (neraca saldo pembuka hanya berisi akun neraca); saldonya akhir bulan = jumlah arus Januari sampai bulan itu. TB dicatat **menurut sifat**. Tidak ada penjualan internal, jadi tidak ada beda sebelum dan sesudah eliminasi. Biaya armada yang dibagikan ke kontrak (K-142) **tidak** punya akun: ia hanya angka progres. Biaya operasi dicatat di akun sifatnya (SDM, penyusutan, solar, servis, overhead); karena beban kapasitas menganggur adalah bagian dari biaya yang sudah tercatat menurut sifat, akun IDLE mencatatnya sekali lagi, dan IDLE adalah satu-satunya akun reklasifikasi tanpa lawan di paket ini. Hubungan kontrolnya setiap bulan: jumlah akun neraca nol; jumlah akun laba rugi = saldo IDLE − laba bersih kumulatif sejak Januari (K-100).

| Akun | Engine atau lapis | Isi (arus bulanan yang dijumlah) |
|---|---|---|
| PDPT_KONSTRUKSI | kontrak | pendapatan menurut progres ketiga kontrak (K-115); kredit |
| ARM_PDPT_DASAR, ARM_PDPT_TAMBAHAN, ARM_PDPT_LEWAT, POTONGAN, KLAIM | armada | nol (K-13) |
| ARM_PDPT_KLAIM | armada | klaim kerusakan yang pulih (K-27); kredit |
| ARM_BBM, ARM_BAHAN_AWAT | armada | beban solar; beban ban dan pelumas, semua kelas (K-23) |
| ARM_SERVIS, ARM_DARURAT | armada | K-26; perbaikan kerusakan bruto (K-27) |
| ARM_PENY_UNIT | armada | penyusutan unit baru (K-28) |
| OVH_ARM_ASURANSI, OVH_ARM_IZIN, OVH_ARM_BENGKEL, OVH_ARM_TELEMATIKA, OVH_ARM_UTILITAS, OVH_ARM_RT | armada | pool 4 sampai 9 (K-29); pool 6 dan 8 **termasuk** bagian mengikuti kegiatan (K-29a) |
| ARM_UJ, ARM_RUTE, ARM_TANGANI, ARM_SEWA_VENDOR, ARM_INPUT_LAIN, ARM_AMORT_DOCKING | armada | nol (K-14) |
| IDLE | armada + kontrak | beban kapasitas menganggur armada (K-31) + kontrak (K-131, termasuk tenaga langsung tanpa jam orang, nol di sini) |
| HPP_SUBKON_KONTRAK | kontrak | biaya alat sewa pihak ketiga (K-124) |
| K7_HPP_MOBIL_DEMOB | kontrak | mobilisasi dan demobilisasi (K-126) |
| HPP_PEMELIHARAAN | kontrak | beban pemeliharaan (K-119b) |
| OVH_LAP_KANTOR_LAP, OVH_LAP_KESELAMATAN, OVH_LAP_PENGAMANAN, OVH_LAP_UJI_MUTU | kontrak | pool 4, 7, 9, 10 (K-129); pool 10 **termasuk** bagian mengikuti kegiatan |
| OVH_LAP_UTIL_LAP, OVH_LAP_PEML_ALAT, OVH_LAP_ASURANSI_CAR, HPP_BAHAN_KONTRAK, HPP_SEWA_ALAT_KONTRAK, HPP_OVH_TUNDA, HPP_RUGI_KONTRAK, BEBAN_NRV, K20_BEBAN_AMORT_LUAR_HPP | kontrak | nol |
| KAPITALISASI_BIAYA | kontrak | pengurang beban (kredit): upah tidak langsung lapangan dan gaji staf proyek yang dikapitalisasi sebagai pengembangan; nol di ketiga bulan karena porsi kapitalisasinya kosong (K-117) |
| VARIANS, VARIANS_KONTRAK | armada, kontrak | nol pada bulan BP |
| JUAL_KHUSUS | kontrak | beban tender dan jaminan (K-118); armada nol |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | lapis umum | kelima kelompok, sebelum dibagi ke engine (K-51, K-53 sampai K-55) |
| UPAH_HARIAN | lapis umum, dari armada | upah harian dan premi operator (K-33a, K-52); kontrak nol |
| IMBALAN | lapis umum | K-57 |
| PROMOSI, CKPN_BEBAN | lapis umum | K-42; beban kerugian piutang K-90 (kumulatifnya negatif di Januari dan Maret, positif di Februari) |
| KIRIM, KOMISI, LISTING | lapis umum | nol |
| GA_SEWA_KANTOR, GA_UTIL_KANTOR, GA_KOMUNIKASI, GA_ATK, GA_PERJALANAN, GA_PROFESIONAL, GA_IZIN, GA_TI, GA_BANK | lapis umum | beban umum tunai yang diisi (K-45), kedua departemen; lima akun GA lain nol |
| JASA_MANAJEMEN | lapis umum | alokasi biaya bersama entitas lain (K-45) |
| AMORT_PREPAID | lapis umum | K-65 |
| PENY, PENY_ROU | lapis umum | penyusutan register semua tujuan (K-62) **tanpa** unit baru; penyusutan aset hak guna (K-64); sebelum dibagi ke engine |
| BUNGA_BANK, BUNGA_SEWA, PDPT_BUNGA | lapis umum | K-70 dan K-71; K-64; K-100 (kredit) |
| LAIN_LAIN, LABA_JUAL_ASET, PROVISI_BEBAN | lapis umum | K-100 (Februari, kredit); K-63 (Maret, kredit); K-67 (Januari) |
| PAJAK_KINI, PAJAK_TANGGUHAN | lapis umum | K-83, K-85 |
| PPH_FINAL, SELISIH_KURS, DERIVATIF_LR | lapis umum | nol |

Akun neraca = saldo akhir bulan menurut kebijakannya: KAS; PIUTANG dan CKPN (K-90; CKPN kredit); PREPAID (K-65); UM_BELI (uang muka pemasok, K-93); ARM_PERS_OPS (K-23); ARM_PIUTANG_KLAIM (K-27); ARM_ASET_UNIT (nilai buku unit baru, K-28); ASET_KONTRAK, LIAB_KONTRAK (K-119a); PIUTANG_RETENSI, UM_KONTRAK (K-119); PROVISI_PEMELIHARAAN (K-119b); ASET_TETAP, AKUM, ADP (register, K-60 sampai K-63); ROU, LIAB_SEWA (K-64); ASET_PAJAK_TANGGUHAN (K-85); UTANG_USAHA, UTANG_LAIN, AKRUAL, UTANG_GAJI, UTANG_BPJS, UTANG_THR, UTANG_BONUS, LIAB_IMBALAN, PROVISI, UTANG_BANK (kedua fasilitas), MODAL, AKUM_OCI, SALDO_LABA (sudah memuat laba berjalan). Dua pasang akun pajak dicatat **bruto**:
- PPN_MASUK (debit) = jumlah PPN masukan (K-81) Januari sampai bulan itu. UTANG_PPN (kredit) = saldo PPN bertanda (K-82) + PPN_MASUK.
- PPH25 (debit) = jumlah angsuran PPh 25 Januari sampai bulan itu. UTANG_PPH (kredit) = saldo utang PPh bertanda (K-84) + PPH25.

Akun lain di `AKUN-TB.csv` bernilai nol.

### O.3 Pos memo yang tidak memengaruhi laporan

Pos berikut adalah memo, rasio, cek, atau penjumlah ulang. Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo armada:** kapasitas jam operasi per bulan, kebutuhan operator, utilisasi per kelas, unit-hari menganggur, tidak siap, dan libur; beban pokok per jam operasi dan per unit-hari siap (marginnya negatif sebesar beban pokok karena armada tanpa pendapatan); unit lama dilepas; porsi unit kelolaan dilepas dan harga perolehan yang ikut dilepas (nol, K-14); harga perolehan unit pembelian yang masih dimiliki (9,6 M sejak Februari); dasar penyusutan unit pembelian (9,6 M di Februari); bagian variabel beban pokok; semua cek. **Cek hari klaim** bernilai 0 / −1 / −1 hari: di Februari dan Maret 60 hari klaim melebihi 59 hari kalender dua bulan; ini peringatan, bukan salah hitung (K-27).

**Memo kontrak:** nilai RAB, penanda kontrak sudah berlaku (1 untuk ketiga kontrak sejak Januari; tanpa pengaruh karena nilai kontraknya langsung, K-111), margin rencana, harga kontrak per item, buku pesanan dan kontrak baru, porsi kurva kumulatif, termin kumulatif, jam dan utilisasi per regu, kebutuhan tenaga lapangan, tenaga langsung tanpa jam orang kontrak (nol, K-131), biaya per item, laba kotor per kontrak (**tanpa** biaya armada, jadi bukan margin sesungguhnya), bagian variabel beban pokok; semua cek. Buku pesanan awal ditambah kontrak baru dan VO sah dikurangi pendapatan; kenaikan nilai kontrak karena indeks solar tidak menambahnya, sehingga buku pesanan kontrak sewa alat Maret negatif.

**Memo lapis khusus:**
- Ketersediaan alat (PA) = hari siap ÷ hari kalender.
- Sisa mobilisasi belum diamortisasi = saldo lalu + biaya mobilisasi − amortisasi bulan itu. Biaya mobilisasi yang berlaku setiap bulan ditambahkan **tiap bulan**, jadi angkanya membesar dan tidak bermakna sebagai sisa; ia tidak masuk neraca.
- Pendapatan mobilisasi ditagih = volume mobilisasi terpasang × tarif efektif (2,5 M di Januari); bukan pendapatan yang diakui (K-115).
- Volume pekerjaan total = jumlah volume pekerjaan rencana atas **semua** kelas dan jenis, jadi pekerjaan yang sama terhitung lebih dari sekali; semua "per satuan volume" (solar, perawatan, operator, kepemilikan, biaya, margin) memakai pembagi itu.
- Aset kontrak dan piutang retensi, beban sewa alat, beban bahan bakar, beban suku cadang, ban, dan perawatan: penjumlah ulang.
- Cek armada tanpa pendapatan: nol.

**Memo lapis umum:** analisis kontribusi; cek jumlah orang; cek biaya bersama (nol karena 0,85 + 0,15 = 1).

**Pembanding aktual** berikut kosong pada bulan BP; cek yang merujuknya tidak dinilai (cek pembanding lapis khusus tidak dijaga status bulan, jadi nilainya bisa tidak nol di bulan BP; abaikan). Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L2.E6.UNIT_REGISTER, L2.E6.PAKAI_GL, L2.E6.ASET_UNIT_GL, L2.E6.HARI_JALAN_AKTUAL, L2.E7.ASET_KONTRAK_GL, L2.E7.LIAB_KONTRAK_GL, L2.E7.PDPT_GL, L2.E7.PAKAI_GL, L3.OPS44.BCM_SURVEI, L3.OPS44.LITER_FUELMAN, L3.OPS44.MARGIN_TUTUP.
Saldo awal memo: L2.E7.BUKU_PESANAN, L2.E7.TERMIN_KUM, L3.OPS44.MOBIL_SISA. L2.E7.KURVA_S_KUM bukan memo saja: ia dipakai K-111.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota). Lingkup `E6` dan `E7` mengisi dimensi engine itu dan menggantikan daftar di catatan baris DIMENSI lapis khusus.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kanal `c` | L1 | `pemilik tambang swasta`, `pemilik tambang badan usaha` | K-140; nama sama dengan lingkup E7 |
| kelas alat `v` | E6 | `excavator`, `dump truck`, `alat bantu` | K-10 sampai K-37 |
| jenis pekerjaan `c` | E6 | `pengupasan`, `coal getting`, `hauling` | K-12; bukan kanal lapis umum |
| input `m` | E6 | `solar` (kelompok `BBM`), `ban`, `pelumas` (kelompok `PERAWATAN`) | K-21 sampai K-23; nama wajib persis |
| pool `g` | E6 | `sdm tidak langsung`, `staf armada`, `penyusutan armada`, `asuransi armada`, `izin dan uji berkala`, `pemeliharaan pool`, `telematika`, `utilitas pool`, `rumah tangga pool` (**berurutan** seperti tabel K-29) | K-29, K-30 |
| kontrak `r` | E7 | `kontrak pengupasan dan penambangan`, `kontrak hauling`, `kontrak sewa alat` | B.2 |
| item `i` | E7 | `pengupasan overburden`, `coal getting`, `hauling batubara`, `mobilisasi` | K-110, K-128 |
| kelas pemilik `c` | E7 | `pemilik tambang swasta`, `pemilik tambang badan usaha` | K-116 |
| material `m` | E7 | `patok dan perlengkapan survei` (terdaftar, tanpa angka) | K-117 |
| sumber daya `s` | E7 | `regu survei`, `regu pengawas lapangan` | K-125 |
| pool `g` | E7 | `sdm tidak langsung lapangan`, `staf proyek`, `penyusutan lapangan`, `kantor lapangan`, `utilitas lapangan`, `pemeliharaan alat`, `keselamatan kerja`, `asuransi konstruksi`, `pengamanan lokasi`, `survei dan uji mutu` (**berurutan** seperti tabel K-129) | K-129, K-130 |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan`, `SDM dan umum` | K-45 |
| aset `a` | L1 | `armada alat berat`, `bengkel dan workshop`, `peralatan bengkel baru` (belanja Januari, siap Februari), `kendaraan sarana lapangan` (dilepas Maret), keempatnya `PABRIK`; `kendaraan pemasaran` (`JUAL`); `peralatan kantor` (`UMUM`); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `mess dan base camp`, atribut `L1.12.TUJUAN_SEWA=PABRIK`, mulai Februari | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E6.ARMADA, L2.E6.KANAL, L2.E6.BAHAN_OPS, L2.E6.POOL, L2.E7.PROYEK, L2.E7.ITEM, L2.E7.KANAL, L2.E7.BAHAN, L2.E7.SUMBER, L2.E7.POOL (lewat `anggota.csv` lingkup engine); L3.OPS44.KONTRAK, L3.OPS44.ITEM, L3.OPS44.PEMILIK, L3.OPS44.ARMADA, L3.OPS44.JENIS_KERJA, L3.OPS44.BAHAN (catatannya diganti `anggota.csv`); L3.OPS44.ALIRAN hanya uraian teks, tanpa anggota.
Input (daftar anggota lapis umum): L1.1.PERIODE (dari `periode.csv`), L1.9.KELOMPOK, L1.10.TUJUAN, L1.10.DEPT, L1.11.ASET, L1.12.SEWA, L1.12.FASILITAS. L1.16.MAP_GL dan L1.18.ENTITAS tidak punya anggota.

Hal yang berlaku untuk tabel di atas:
- Dimensi `c`, `m`, dan `g` dipakai kedua engine dengan daftar terpisah; huruf yang sama di dua engine berarti hal yang berbeda.
- `coal getting` adalah jenis pekerjaan armada **dan** item kontrak; keduanya berdiri sendiri (K-141).
- Nama yang dirujuk langsung oleh lapis khusus dan wajib persis: `solar`, `ban`, `pelumas`, `mobilisasi`, `penyusutan armada`.
- Kelompok input armada diisi di `isian.csv` (L3.OPS44.KELOMPOK_INPUT) dengan teks persis `BBM` atau `PERAWATAN`; basis upah item (L2.E7.BASIS_UPAH) dengan teks `BULANAN`; kelas pemilik kontrak (L2.E7.PEMILIK) dengan nama kelas persis.
- Bulan ditulis `YYYY-MM`: tanda tangan dan serah terima akhir kontrak (utama `2026-04` dan `2028-04`; hauling `2027-01` dan `2028-07`; sewa alat `2026-10` dan `2027-03`), tanggal perolehan, siap, dan lepas aset, dan mulai sewa.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol atau sesuai aturan kebijakan). Yang benar-benar nol pada masukan ini:
- produktivitas di empat kombinasi yang tidak dikerjakan (excavator hauling; dump truck coal getting; alat bantu coal getting dan hauling), jadi jam operasinya nol (K-12);
- stok lalu + jumlah diterima material kontrak, jadi harga rata-ratanya nol (K-117);
- unit kelolaan bulan lalu (memo nilai buku per unit, dan porsi unit dilepas, K-14) dan pembagi margin armada (memo).

Dijaga dan tidak nol: jam antar servis (K-26); jam operasi per hari siap, jumlah unit-hari siap, jumlah basis tiap pool kedua engine (K-29a, K-31, K-32, K-129a, K-132); stok + pembelian input armada (K-23); jam tersedia regu (K-125); jam orang total kontrak (K-133, K-131); jumlah nilai terpasang ketiga kontrak (K-142); EAC (K-114). Pool kontrak 5, 6, dan 8 bernilai nol tetapi basisnya tidak nol.

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan). Pada masukan ini semuanya tidak nol:
- armada: kapasitas normal (K-31), jumlah kebutuhan operator (K-33), umur unit di bulan ada pembelian (K-28);
- kontrak: jumlah anggaran biaya langsung tiap kontrak (memo harga kontrak per item, K-112), anggaran biaya langsung termasuk VO tiap kontrak (K-113, K-126), kapasitas normal (K-131), dan 1 − markup (memo RAB);
- piutang klaim: hari kalender bulan itu dan bulan lalu (K-27);
- lapis umum: hari kalender, umur aset, dan masa sewa (K-62, K-64).
