## O. Pos rincian, akun TB, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos dihitung per bulan (bukan kumulatif) menurut kebijakan yang dirujuk, dan ditulis untuk semua anggota dimensinya; yang tidak berisi bernilai nol. Pos bernama sama di E5 dan E8 adalah pos berbeda.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L2.E5.TERJUAL | Hari rawat **terisi** per kamar × penjamin (K-21), setelah batas kapasitas; **tidak** termasuk hari yang ditolak. |
| L2.E5.PDPT_KOTOR | Pendapatan kotor kamar (K-10), sebelum potongan dan selisih klaim; **tidak** termasuk layanan harian. |
| L2.E5.KLAIM | Selisih klaim kamar (K-12) = (kotor − potongan) × (selisih tarif + klaim ditolak); **tidak** termasuk potongan dan selisih klaim E8; angka positif (pengurang pendapatan). |
| L2.E5.PDPT_LAYANAN | Pendapatan visite dan tindakan per penjamin (K-15); **tidak** termasuk pendapatan kamar dan lini E8; tanpa potongan dan selisih klaim. |
| L2.E5.PDPT_NETO_KANAL | Pendapatan neto E5 per penjamin (K-16) = kamar neto + layanan harian; **tidak** termasuk E8; **belum** dikurangi uang muka diperhitungkan dan komisi. |
| L2.E5.SALDO_MUKA | **Saldo** uang muka rawat inap (K-18); **termasuk** saldo pembuka yang tidak pernah berkurang; **tidak** termasuk deposit pasien dan uang muka kontrak E8. |
| L2.E5.ASET_KONTRAK | **Saldo** aset kontrak E5 (K-19a), dari pendapatan neto **kamar**; **tanpa** layanan harian, aset kontrak E8, dan PPN. |
| L2.E5.BELI_UNIT | Jumlah bahan bangsal dibeli per bahan (K-26), dalam satuan bahan; **bukan** rupiah dan bukan pemakaian. |
| L2.E5.HARGA_RATA | Harga rata-rata tertimbang bahan bangsal (K-27), dari saldo lalu + pembelian; **bukan** harga beli bulan itu. |
| L2.E5.ENERGI_T | Energi langsung per kamar (K-28), sudah × indeks inflasi; **tidak** termasuk energi tindakan keperawatan dan pool listrik fasilitas. |
| L2.E5.UPAH_VARIABEL | Upah harian ruang intensif **+ jasa visite** (K-52), sudah × indeks upah; **tidak** termasuk upah harian E8, jasa medis, dan gaji bulanan; sebelum porsi bersama. |
| L2.E5.UPAH_T | Upah langsung per kamar (K-33) = 45% × **seluruh** biaya SDM LANGSUNG, termasuk upah harian kedua engine dan jasa visite; **tidak** termasuk TIDAK_LANGSUNG dan STAF_PABRIK. |
| L2.E5.OKUPANSI_TOTAL | Hari terisi keempat kamar ÷ kapasitas keempat kamar (K-21), tempat tidur tertutup **tidak** dihitung sebagai kapasitas; pecahan. |
| L2.E5.IDLE | Beban kapasitas menganggur E5 (K-31) = bagian tetap pool dasar yang tidak terserap; **tidak** termasuk bagian bertarif, upah langsung, dan beban menganggur E8. |
| L2.E5.OVH_T | Overhead per kamar (K-32) = alokasi (variabel + tetap terserap) sepuluh pool **+** bagian mengikuti kegiatan; **tidak** termasuk upah langsung, energi langsung, dan beban menganggur. |
| L2.E5.HPP_T | Beban pokok per kamar (K-34) = bahan + upah langsung + energi langsung + overhead; **tidak** termasuk beban pokok layanan harian dan beban menganggur. |
| L2.E5.HPP_Q | Beban pokok per layanan harian (K-34) = bahan + energi layanan itu; **tidak** termasuk jasa visite dan upah perawat; visite nol. |
| L3.OPS49.GAP_TARIF | Porsi selisih tarif kamar terhadap paket (K-12 butir 1), paling kecil nol; **tidak** termasuk porsi klaim ditolak; pecahan. |
| L3.OPS49.JASA_VISITE | Jasa dokter per layanan harian (K-15a), dalam rupiah per layanan, **sebelum** indeks upah; tindakan nol. |
| L3.OPS49.SELISIH_KLAIM_LAYANAN | Persen selisih klaim per lini × penjamin (K-114) = porsi selisih tarif **+** porsi klaim ditolak; pecahan, bukan rupiah. |
| L3.OPS49.JASA_MEDIS_UNIT | Jasa medis per layanan per lini (K-127 butir 2), dari pendapatan **kotor**, **sebelum** indeks inflasi; farmasi nol. |
| L3.OPS49.PENGURANG_KLAIM | Selisih klaim kamar (K-12) + selisih klaim layanan (K-114), kedua engine, semua penjamin; **tidak** termasuk potongan; angka positif. |
| L2.E8.VOL_KERJA_P | Layanan **dikerjakan** per lini (K-112) = ditagih + tanpa tagihan; **tidak** termasuk yang ditolak dan pekerjaan ulang. |
| L2.E8.PDPT_NETO | Pendapatan neto per lini × penjamin (K-114) = kotor − potongan − selisih klaim; **tidak** dikurangi komisi, uang muka, dan bagian belum ditagih. |
| L2.E8.ASET_BELUM_TAGIH | **Saldo** aset kontrak E8 per penjamin (K-116 butir 1), tanpa PPN; bukan kenaikannya; **tidak** termasuk aset kontrak E5. |
| L2.E8.DIAKUI_DARI_MUKA | Bagian pendapatan E8 bulan itu yang dilunasi dari uang muka kontrak (K-116 butir 3); **termasuk** pengakuan saldo pembuka; **tidak** termasuk uang muka E5; bukan tambahan pendapatan. |
| L2.E8.TAGIHAN | Dasar tagihan E8 per penjamin (K-116 butir 5), tanpa PPN; **tidak** termasuk E5 dan uang muka yang diterima. |
| L2.E8.IF_DASAR_PPN | Dasar PPN keluaran E8 per penjamin (K-116) = dasar tagihan **+** uang muka kontrak diterima bulan itu; **sebelum** dikalikan porsi kena PPN dan tarif, jadi tetap berisi walau PPN nol; **tidak** termasuk dasar PPN E5 dan saldo pembuka uang muka. |
| L2.E8.JAM_DIBUTUHKAN | Jam dibutuhkan per peran (K-120): tertagih + tanpa tagihan + ulang + mutu + tunggu; **tidak** dibatasi kapasitas; **tidak** termasuk jam perawat bangsal. |
| L2.E8.UTIL_PENENTU | Utilisasi total terbesar di antara ketiga peran (K-120), penyebut jam reguler **tanpa** lembur; bukan utilisasi tertagih. |
| L2.E8.TERSERAP_PCT | Porsi kapasitas terserap (K-120), ketiga peran digabung, penyebut **dengan** lembur, paling besar 1; dipakai upah, **bukan** faktor serap overhead. |
| L2.E8.JAM_ALAT_P | Jam alat per lini (K-122), ketiga alat, termasuk pekerjaan ulang; **tidak** termasuk porsi mutu, tunggu, dan waktu henti. |
| L2.E8.PAKAI | Pemakaian per lini × bahan (K-123) dalam satuan, termasuk pekerjaan ulang dan susut; **bukan** rupiah; **tidak** termasuk bahan bangsal. |
| L2.E8.SALDO_BAHAN | **Saldo** Rp akhir per bahan layanan (K-125); **tidak** termasuk bahan bangsal E5. |
| L2.E8.BIAYA_SUBKON | Beban jasa medis per lini (K-127 butir 3), dari layanan dikerjakan, sudah × indeks inflasi; **tidak** termasuk jasa visite E5 dan biaya langsung lain. |
| L2.E8.UPAH_VARIABEL | Upah harian pengganti E8 (K-52), sudah × indeks upah; **tidak** termasuk jasa medis, upah harian intensif, jasa visite, dan gaji bulanan; sebelum porsi bersama. |
| L2.E8.IDLE | Beban kapasitas menganggur E8 (K-131) = bagian tetap pool dasar yang tidak terserap; **tidak** termasuk beban tenaga menganggur dan beban menganggur E5. |
| L2.E8.BENCH | Beban tenaga menganggur (K-133) = 55% × seluruh biaya SDM LANGSUNG × (1 − porsi terserap); **tidak** termasuk beban kapasitas menganggur. |
| L2.E8.OVH_PRODUK | Overhead per lini (K-132) = alokasi (variabel + tetap terserap) sepuluh pool **+** bagian bertarif; **tidak** termasuk upah langsung, jasa medis, dan beban menganggur. |
| L2.E8.HPP | Beban pokok per lini (K-137) = bahan + upah langsung terserap + jasa medis + biaya langsung lain + overhead; **tidak** termasuk beban kapasitas menganggur dan beban tenaga menganggur. |

### O.2 Isi akun TB

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. Akun neraca = saldo akhir bulan (aset debit positif, liabilitas dan ekuitas kredit negatif). Beban dicatat **menurut sifat** dan **sebelum** dibagi ke engine: gaji di akun SDM, penyusutan di PENY dan PENY_ROU, pemakaian bahan bangsal di HPP, pemakaian bahan layanan di K8_HPP. Tidak ada eliminasi antar-engine, jadi "sebelum" dan "sesudah" eliminasi sama.

Kontrol TB: (1) jumlah semua akun neraca = 0, dengan SALDO_LABA yang sudah memuat laba tahun berjalan; PPH25 dan PPN_MASUK termasuk akun neraca. (2) Jumlah semua akun laba rugi = − laba bersih kumulatif sejak Januari + saldo IDLE + saldo K8_BENCH. Hanya dua akun reklasifikasi itu yang tidak punya akun lawan: keduanya mencatat ulang bagian yang tidak terserap dari biaya yang sudah ada di akun sifatnya (gaji, penyusutan, overhead). Pemakaian bahan kedua engine sudah punya akun beban, jadi tidak ada lagi yang perlu ditambahkan.

| Akun | Engine | Isi (arus bulanan yang dijumlah) |
|---|---|---|
| PENJUALAN | E5 | pendapatan kotor kamar semua penjamin (K-10); kredit |
| K5_PDPT_LAYANAN | E5 | visite dan tindakan keperawatan (K-15); kredit |
| K8_PDPT_JASA | E8 | pendapatan **kotor** kelima lini (K-113); kredit |
| POTONGAN | E5 + E8 | potongan kamar (K-11) + potongan layanan (K-114); debit |
| KLAIM | E5 | selisih klaim kamar (K-12); debit |
| K8_POT_SLA | E8 | selisih klaim layanan (K-114); debit |
| ENERGI | E5 | energi langsung keempat kamar + energi tindakan (K-28) |
| K5_OPS_LISTRIK, K5_OPS_AIR, K5_OPS_PEML_ALAT | E5 | pool 4, 5, 6: bagian dasar **+** bagian mengikuti kegiatan (K-29a), penuh sebelum faktor serap |
| K5_OPS_PEML_BANG, K5_OPS_KEBERSIHAN, K5_OPS_MUTU, K5_OPS_ASURANSI | E5 | pool 7 sampai 10 (K-29) |
| HPP | E5 | **hanya** pemakaian bahan bangsal dalam Rp (K-24, K-27): kedua bahan, untuk keempat kamar **dan** tindakan keperawatan = pemakaian × harga rata-rata; debit; **tanpa** upah, jasa visite, energi, overhead, beban menganggur, dan bahan layanan E8, walaupun nama akunnya beban pokok. Pemeriksaan silang: isinya = saldo pembuka PERS_BAHAN + jumlah pembelian bahan (K-26) sejak Januari − saldo PERS_BAHAN akhir bulan itu. |
| K8_HPP | E8 | **hanya** biaya bahan layanan kelima lini, semua bahan (K-125): pemakaian × harga rata-rata, termasuk susut dan pekerjaan ulang; **tanpa** bahan bangsal, jasa medis, upah, dan overhead, walaupun nama akunnya beban pokok |
| K8_SUBKON | E8 | jasa medis kelima lini (K-127); **tanpa** jasa visite |
| K8_LAIN | E8 | biaya langsung lain (K-128) |
| K8_OVH_PEML_ALAT, K8_OVH_KENDARAAN, K8_OVH_UTIL_OPS | E8 | pool 4, 5, 7: bagian dasar **+** bagian bertarif (K-129a) |
| K8_OVH_LISENSI, K8_OVH_ASURANSI_OPS, K8_OVH_PELATIHAN, K8_OVH_PEML_FASILITAS | E8 | pool 6, 8, 9, 10 (K-129) |
| IDLE | E5 + E8 | beban kapasitas menganggur **kedua** engine (K-31, K-131) |
| K8_BENCH | E8 | beban tenaga menganggur (K-133) |
| JUAL_KHUSUS | E5 (E8 kosong) | beban penjualan khusus engine (K-13) |
| UPAH_HARIAN | E5 + E8 | upah harian intensif + jasa visite + upah harian pengganti (K-52), penuh sebelum porsi bersama |
| GAJI_POKOK | umum | gaji bulanan termasuk tunjangan dan lembur, kelima kelompok (K-51); tanpa upah harian |
| THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | umum | beban akrual kelima kelompok (K-53 sampai K-55), bukan pembayarannya |
| IMBALAN | umum | beban imbalan kerja (K-57), tanpa pengukuran kembali |
| KOMISI, PROMOSI, LISTING | umum | K-41 (dari pendapatan neto kedua engine), K-42, K-43 |
| CKPN_BEBAN | umum | beban kerugian piutang (K-90); arus Februari kredit |
| GA_UTIL_KANTOR, GA_PROFESIONAL, GA_ATK, GA_TI, GA_KOMUNIKASI, GA_PERJALANAN, GA_IZIN | umum | beban umum tunai yang diisi (K-45) |
| JASA_MANAJEMEN | umum | alokasi biaya bersama antarentitas (K-45) |
| AMORT_PREPAID | umum | K-65 |
| PENY, PENY_ROU | umum | penyusutan aset tetap semua tujuan (K-62); penyusutan aset hak guna (K-64) |
| BUNGA_BANK, BUNGA_SEWA | umum | bunga pinjaman (K-70); bunga sewa (K-64) |
| PDPT_BUNGA, LAIN_LAIN | umum | input bulanan (K-100); kredit |
| LABA_JUAL_ASET | umum | − laba (rugi) pelepasan aset tetap (K-63); Maret rugi, jadi **debit** 1.250.000 |
| PROVISI_BEBAN | umum | K-67 |
| PAJAK_KINI, PAJAK_TANGGUHAN | umum | K-83 (arus Februari kredit), K-85 (kumulatif −2, −4, −3 juta) |
| PPH25 | umum | akun aset tanpa saldo sendiri: jumlah PPh 25 dibayar sejak Januari, tanpa PPh 29; debit |
| UTANG_PPH | umum | − (utang PPh bertanda K-84 + saldo akun PPH25) |
| SALDO_LABA | umum | − saldo laba akhir bulan (K-72); **sudah memuat** laba tahun berjalan dan dividen |
| PERS_BAHAN | E5 | saldo bahan bangsal (K-27) |
| K8_PERS_HABIS | E8 | saldo bahan layanan (K-125) |
| K5_ASET_KONTRAK, K8_ASET_KONTRAK | E5; E8 | K-19a; K-116 butir 1 |
| UM_JUAL | E5 | − saldo uang muka rawat inap (K-18) |
| K5_JAMINAN | E5 | − saldo deposit pasien (K-19) |
| K8_LIAB_MUKA | E8 | − liabilitas kontrak (K-116 butir 4); nol di ketiga bulan |
| UTANG_GAJI | umum | − utang gaji kelima kelompok, **termasuk** LANGSUNG (K-56) |
| akun neraca lain yang berisi | umum | saldo pos itu: KAS, PIUTANG (bruto), CKPN (kredit), PREPAID, ASET_TETAP, AKUM (kredit), ADP, ROU, ASET_PAJAK_TANGGUHAN, UTANG_USAHA, UTANG_LAIN, AKRUAL, UTANG_BPJS, UTANG_THR, UTANG_BONUS, LIAB_IMBALAN, PROVISI, UTANG_BANK (kedua fasilitas), LIAB_SEWA, MODAL, AKUM_OCI (Maret debit 5.000.000) |
| akun yang nol di ketiga bulan | E5 | K5_UTANG_PUNGUT, K5_INSENTIF_TANGGUH, K5_ASET_SEWA_GL, K5_PROP_INV, KAPITALISASI_BUNGA (pengurang beban bunga untuk bunga yang dikapitalisasi; kredit bila berisi; BUNGA_BANK tetap mencatat bunga penuh), dan semua akun berawalan K17 (K-17) |
| akun yang nol di ketiga bulan | E8 | K8_PDPT_ULANG, K8_DINAS, K8_UM_DINAS, K18_ASET_PENGEMBANGAN, K18_BEBAN_AMORT_PENGEMBANGAN, KAPITALISASI_BIAYA (akun lawan biaya yang dikapitalisasi) (K-115) |
| akun yang nol di ketiga bulan | umum | PPN_MASUK, UTANG_PPN, KIRIM, VARIANS, UM_BELI, PIUTANG_TALANGAN, KAS_DIBATASI_LAIN, DERIVATIF, DERIVATIF_LR, SELISIH_KURS, PPH_FINAL, UTANG_PPH_FINAL, GA_SEWA_KANTOR, GA_ASURANSI, GA_PEML_KANTOR, GA_REPRESENTASI, GA_SUMBANGAN, GA_BANK, GA_LAIN_UMUM |

ELIMINASI dan MAP tidak muncul di TB paket ini. Beban pokok laporan (K-100) tersebar di HPP, K8_HPP, dan akun sifat lain di atas; tidak ada akun yang memuat jumlahnya.

### O.3 Pos memo yang tidak memengaruhi laporan

Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo engine:** tarif neto, pendapatan, biaya, dan margin per hari rawat tersedia dan terisi; kebutuhan operator dan jam orang tersedia E5; jam menganggur, utilisasi tertagih, kebutuhan orang, dan nama peran penentu E8; jam alat tersedia dan utilisasi alat; harga, biaya, upah, dan margin per layanan; rasio biaya karyawan; bagian variabel beban pokok; dan semua cek. Cek pembagian orang per peran menunjukkan −81 orang tiap bulan (perawat bangsal); itu wajar di paket ini.

**Memo lapis khusus** (per bulan):
- BOR = okupansi per kamar (K-21). Utilisasi kamar operasi ada di K-111. Pendapatan rawat inap = pendapatan neto E5 semua penjamin; per hari rawat = angka itu ÷ hari rawat terisi.
- Pendapatan rawat jalan = pendapatan neto lini rawat jalan; pendapatan penunjang = pendapatan neto keempat lini lain.
- Beban jasa medis dokter = jasa medis E8 (sudah diindeks inflasi) + volume visite × jasa visite per layanan (**belum** diindeks upah), jadi mulai Februari lebih kecil daripada yang dibebankan.
- Beban obat, BMHP, dan reagen serta persediaan obat dan BMHP **hanya** memuat bahan E8 (1.968.247.640; 1.558.386.604; 2.228.837.698,09 untuk bebannya). Bahan bangsal tidak ikut.
- Biaya layanan total = beban pokok keempat kamar, kedua layanan harian, dan kelima lini; **tanpa** beban kapasitas menganggur dan tenaga menganggur. Karena itu margin layanan lebih besar daripada laba kotor laporan.
- Biaya tetap layanan = upah langsung + energi + overhead keempat kamar (E5 saja).
- Piutang penjamin = jumlah saldo piutang (K-90).

**Pembanding aktual** kosong pada bulan BP, dan cek yang merujuknya tidak dinilai.
Input (kosong pada bulan BP): L3.OPS49.HARI_KAMAR_TAGIH, L3.OPS49.PAKAI_OPNAME_FARMASI, L3.OPS49.JASA_UNIT_KONTRAK, L3.OPS49.KASUS_KLAIM_DIAJUKAN, L2.E8.JAM_TERTAGIH_AKTUAL, L2.E8.JAM_DIBAYAR_AKTUAL, L2.E8.PDPT_GL, L2.E8.PAKAI_GL, L2.E8.BIAYA_SDM_GL, L2.E8.UPAH_KARTU.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL, L1.16.MAP_GL) hanya dipakai di bulan aktual.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota).

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| penjamin `c` | L1, E5, E8 | `pasien BPJS`, `asuransi swasta`, `perusahaan`, `pasien umum` | satu daftar dipakai bersama (K-156) |
| kamar `t` | E5 | `kamar kelas standar`, `kamar kelas menengah`, `kamar kelas utama` (ketiganya `L2.E5.BASIS_UPAH=BULANAN`), `ruang intensif` (`L2.E5.BASIS_UPAH=JAM`) | K-10 sampai K-34 |
| layanan harian `q` | E5 | `visite dokter rawat inap`, `tindakan keperawatan harian` | K-15, K-23 |
| bahan `m` | E5 | `BMHP bangsal`, `makanan pasien` | K-24 sampai K-27 |
| energi `j` | E5 | `listrik bangsal`, `gas medis` | K-28 |
| pool `g` | E5 | `SDM tidak langsung`, `staf operasi`, `penyusutan aset operasi`, `listrik fasilitas`, `air dan utilitas`, `pemeliharaan peralatan`, `pemeliharaan bangunan`, `kebersihan dan keamanan`, `keselamatan dan mutu`, `asuransi operasi` | **wajib sepuluh, berurutan** seperti tabel K-29 |
| konsesi `o`, judul `w` | E5 | tidak ada anggota | K-17 |
| lini `p` | E8 | `kunjungan rawat jalan`, `pemeriksaan laboratorium`, `pemeriksaan radiologi`, `tindakan operasi`, `resep farmasi` | K-112 sampai K-137; nama dirujuk pos memo, wajib persis |
| peran `r` | E8 | `dokter spesialis`, `perawat poli dan penunjang`, `analis dan radiografer` | K-110, K-120 |
| alat `s` | E8 | `analyzer laboratorium`, `alat radiologi`, `kamar operasi` | K-111, K-122; nama `kamar operasi` wajib persis |
| bahan `m` | E8 | `reagen laboratorium`, `obat farmasi`, `BMHP kamar operasi`, `implan` | K-123 sampai K-125 |
| pool `g` | E8 | `upah tidak langsung`, `gaji staf penyelia`, `penyusutan peralatan layanan`, `pemeliharaan dan kalibrasi peralatan`, `kendaraan operasional`, `akreditasi dan lisensi layanan`, `utilitas operasi`, `asuransi operasi dan tanggung gugat`, `pelatihan dan sertifikasi personel`, `pemeliharaan fasilitas operasi` | **wajib sepuluh, berurutan** seperti tabel K-129 |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | nama wajib persis |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | `gedung rumah sakit`, `alat medis dan instalasi gedung`, `CT scan baru` (ketiganya `PABRIK`), `kendaraan operasional` (`JUAL`; dilepas Maret), `peralatan kantor` (`UMUM`); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `genset sewa` (`L1.12.TUJUAN_SEWA=PABRIK`) | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E5.UNIT_TIPE, L2.E5.KANAL, L2.E5.LAYANAN, L2.E5.BAHAN, L2.E5.JENIS_ENERGI, L2.E5.POOL, L2.E5.KONSESI, L2.E5.JUDUL, L2.E8.PERAN, L2.E8.JASA, L2.E8.KANAL, L2.E8.BAHAN, L2.E8.SUMBER_DAYA, L2.E8.POOL, L3.OPS49.ALIRAN, L3.OPS49.TIPE_KAMAR, L3.OPS49.PENJAMIN_INAP, L3.OPS49.LAYANAN_BANGSAL, L3.OPS49.BAHAN_BANGSAL, L3.OPS49.ENERGI, L3.OPS49.PERAN, L3.OPS49.JASA, L3.OPS49.PENJAMIN_LAYAN, L3.OPS49.BAHAN_LAYAN, L3.OPS49.ALAT (semuanya lewat `anggota.csv`).

Kombinasi tanpa isian bernilai nol: standar × asuransi; utama × BPJS. Kombinasi lini dengan peran, alat, atau bahan yang tidak tertulis di `isian.csv` juga nol.
Isian teks lain: status `BP`; tanggal perolehan, bulan siap, bulan lepas, dan bulan mulai sewa (`YYYY-MM`). Basis upah kamar, tujuan aset, tujuan sewa, dan jenis fasilitas tertulis di `anggota.csv` **dan** `isian.csv` dengan nilai yang sama.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol):
- bernilai nol di masukan ini: tarif kamar pada kombinasi tanpa isian (tarif paketnya juga kosong, jadi selisih tarif nol);
- tidak nol di masukan ini: lama rawat (K-12), jumlah permintaan dan kapasitas per kamar (K-21), jumlah kapasitas keempat kamar, volume layanan harian (K-15a), layanan ditagih per lini (K-127), layanan dikerjakan per lini (K-115), tarif layanan (K-114), jam tersedia reguler per peran dan jumlah jam kapasitas (K-120), jam alat tersedia (K-111), stok lalu + jumlah dibeli tiap bahan (K-27, K-125), dan jumlah basis tiap pool dan tarif pool kedua engine. Bila jumlah basis suatu pool nol, isinya masuk beban menganggur engine itu.

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan); semuanya tidak nol di masukan ini: jumlah jam orang keempat kamar (K-33), jumlah jam orang kelima lini (K-133), okupansi normal dan utilisasi normal (K-31, K-131), masa uang muka penjamin yang punya uang muka (K-18), umur aset, masa sewa, masa manfaat biaya dibayar di muka, dan hari kalender.
