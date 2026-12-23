## O. Pos rincian, akun TB, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan (bukan kumulatif, kecuali yang namanya kumulatif atau saldo) menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan. Sel yang tidak punya isian bernilai nol, bukan kosong.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.OPS63.HARGA_EFEKTIF_HW | Harga pengakuan perangkat keras per unit (K-13) = harga jual − (1 − porsi prinsipal) × harga beli; **sebelum** diskon 2%; tanpa skenario harga; satu angka untuk semua unit, prinsipal dan agen. |
| L3.OPS63.HARGA_EFEKTIF_LIS | Harga pengakuan lisensi per unit (K-13), cara yang sama dengan porsi prinsipal 0,25; **bukan** harga jual 4 juta. |
| L3.OPS63.FSLI_5 | Biaya subkontraktor kedua engine: subkontraktor konsultasi (K-27) + subkontraktor **dan sewa kapasitas** proyek (K-125); **termasuk** jam konsultan internal, jadi **sebelum** eliminasi. |
| L3.OPS63.FSLI_10 | Aset kontrak proyek kedua kontrak (K-119a) + pekerjaan belum ditagih konsultasi semua kanal (K-19 butir 1); **tidak** termasuk piutang retensi dan uang muka perjalanan. |
| L3.OPS63.FSLI_11 | Liabilitas kontrak kedua kontrak (K-119a) + saldo uang muka **proyek harga tetap** (K-119) + liabilitas kontrak konsultasi (K-19 butir 4); **tidak** termasuk saldo uang muka layanan terkelola dan provisi. |
| L2.E8.VOL_KERJA_P | Unit dikerjakan per lini jasa (K-12) = ditagih + tanpa tagihan; **tidak** termasuk pengerjaan ulang dan permintaan yang tidak dilayani. |
| L2.E8.PDPT_NETO | Pendapatan neto konsultasi per lini × kanal (K-16) = kotor − diskon − potongan capaian layanan; **termasuk** penjualan internal; **tidak** termasuk penagihan ulang perjalanan. |
| L2.E8.IF_PDPT_INTERNAL | Penjualan internal konsultasi (K-142) = 10% pendapatan neto kanal `jam orang (T&M)`; **bukan** 10% dasar tagihan dan bukan biaya jamnya. |
| L2.E8.ASET_BELUM_TAGIH | **Saldo** pekerjaan belum ditagih per kanal (K-19 butir 1), tanpa PPN, **tanpa** dikurangi porsi internal; bukan kenaikannya. |
| L2.E8.DIAKUI_DARI_MUKA | Bagian pendapatan bulan itu yang dilunasi dari uang muka, per kanal (K-19 butir 3), **termasuk** saldo pembuka 300 juta di Januari; **bukan** tambahan pendapatan. |
| L2.E8.TAGIHAN | Dasar tagihan konsultasi per kanal (K-19 butir 5), tanpa PPN; **sebelum** dikali (1 − porsi internal), jadi **bukan** dasar piutang; tidak termasuk penagihan di muka. |
| L2.E8.IF_DASAR_PPN | Dasar PPN keluaran konsultasi per kanal (K-19 butir 7) = (dasar tagihan + penagihan di muka diterima bulan itu) × (1 − porsi internal); **tidak** termasuk penagihan ulang perjalanan, saldo pembuka uang muka, dan dasar PPN proyek; rupiah dasar, bukan PPN-nya. |
| L2.E8.JAM_TERSEDIA | Jam tersedia **reguler** per peran (K-10), termasuk tenaga lepas di junior; **tidak** termasuk jam lembur. |
| L2.E8.JAM_DIBUTUHKAN | Jam dibutuhkan per peran (K-21 butir 1), **termasuk** jam tanpa tagihan, pengerjaan ulang, tinjauan mutu, dan tunggu; **tidak** termasuk jam menganggur. |
| L2.E8.TERSERAP_PCT | Porsi kapasitas orang terserap (K-21 butir 4), ketiga peran digabung, penyebut **dengan** lembur, paling besar 1; **bukan** faktor serap overhead. |
| L2.E8.JAM_ORANG_P | Jam orang per lini jasa (K-22), ketiga peran, termasuk jam tidak tertagih. |
| L2.E8.PAKAI | Pemakaian per lini × barang (K-23) dalam **unit**, hanya porsi prinsipal, **termasuk** pengerjaan ulang dan selisih pakai; bukan rupiah. |
| L2.E8.BELI_RP | Nilai pembelian perangkat dan lisensi per barang (K-24), tanpa PPN; **tidak** termasuk porsi agen, cloud proyek, dan subkontraktor. |
| L2.E8.SALDO_BAHAN | **Saldo** Rp persediaan per barang (K-25), porsi prinsipal saja. |
| L2.E8.BIAYA_DINAS | Biaya perjalanan per lini (K-26), bruto, sudah diindeks; **tidak** dikurangi bagian yang ditagih balik. |
| L2.E8.AMORT_PENGEMBANGAN | Amortisasi bulan itu (K-28) atas kapitalisasi sejak Januari 2027, termasuk kapitalisasi bulan itu; **tidak** ada amortisasi atas saldo pembuka 400 juta karena sisa masanya kosong. |
| L2.E8.UPAH_VARIABEL | Upah harian tenaga lepas (K-52), penuh 100%; **tidak** termasuk gaji bulanan, lembur, THR, bonus, BPJS, dan subkontraktor; engine tanpa biaya shift. |
| L2.E8.FAKTOR_SERAP | Faktor serap konsultasi (K-31) = utilisasi peran penentu ÷ 0,75, paling besar 1; **bukan** faktor proyek. |
| L2.E8.OVH_PRODUK | Overhead per lini jasa (K-32) = alokasi (variabel + tetap terserap) sepuluh pool + bagian mengikuti kegiatan; **tidak** termasuk upah langsung, biaya perjalanan, subkontraktor, dan amortisasi pengembangan. |
| L2.E8.UPAH_PRODUK | Upah langsung per lini jasa (K-33) = biaya SDM LANGSUNG × 0,65 × porsi terserap × porsi jam orang lini; **tidak** termasuk beban tenaga menganggur. |
| L2.E8.BENCH | Beban tenaga menganggur (K-33) = biaya SDM LANGSUNG × 0,65 × (1 − porsi terserap); **tidak** termasuk beban kapasitas menganggur. |
| L2.E8.HPP | Beban pokok per lini jasa (K-37) = barang + upah langsung + perjalanan + subkontraktor + biaya langsung lain + overhead; **tidak** termasuk beban kapasitas menganggur, beban tenaga menganggur, dan amortisasi pengembangan; sebelum eliminasi. |
| L2.E7.NILAI_EFEKTIF | Nilai kontrak efektif per kontrak (K-112) = nilai kontrak awal + VO **sah** kumulatif; **tidak** termasuk 20% VO yang belum sah. |
| L2.E7.EV_BULAN | Nilai terpasang bulan itu per kontrak menurut **anggaran** (K-113), termasuk seluruh volume VO; bukan biaya sebenarnya dan bukan kumulatif. |
| L2.E7.PROGRES_KUM | Progres fisik kumulatif per kontrak (K-113), pembagi termasuk VO; **bukan** persentase penyelesaian berbasis biaya. |
| L2.E7.EAC | Estimasi biaya sampai selesai per kontrak (K-114); **tidak** termasuk beban garansi, kerugian kontrak, lisensi tidak terpakai, dan beban kapasitas menganggur. |
| L2.E7.POC_KUM | Persentase penyelesaian kumulatif per kontrak (K-114) = min(1; biaya kontrak kumulatif ÷ EAC). |
| L2.E7.PDPT_POC | Pendapatan bulan itu per kontrak (K-115); **bukan** termin dan bukan kumulatif. |
| L2.E7.TAGIH_PIUTANG | Dasar piutang per kontrak (K-119) = termin bruto − pelunasan uang muka − retensi ditahan + retensi ditagih; **tanpa** PPN dan **tidak** termasuk uang muka diterima. |
| L2.E7.BELI_RP | Nilai lisensi dan cloud proyek diterima (K-121), tanpa PPN; **tidak** termasuk subkontraktor dan sewa. |
| L2.E7.BIAYA_SUBKON_SEWA | Biaya subkontraktor dan sewa kapasitas per kontrak (K-125), **termasuk** jam konsultan internal; **tidak** termasuk subkontraktor konsultasi. |
| L2.E7.UPAH_PROYEK | Upah langsung per kontrak (K-133) = biaya SDM LANGSUNG × 0,35 × porsi jam orang kontrak; **termasuk** 35% upah tenaga lepas konsultasi. |
| L2.E7.IDLE | Beban kapasitas menganggur proyek (K-131) = bagian tetap pool proyek yang tidak terserap + isi pool yang basisnya nol + biaya tenaga langsung × 0,35 di bulan tanpa jam orang (dua yang terakhir nol di masukan ini); **tidak** termasuk beban kapasitas menganggur konsultasi (K-31) dan bukan biaya kontrak. |
| L2.E7.OVH_PROYEK | Overhead per kontrak (K-132) = alokasi sepuluh pool proyek + bagian mengikuti kegiatan; **tidak** termasuk overhead keterlambatan dan biaya transisi. |
| L2.E7.BIAYA_KONTRAK | Biaya kontrak bulan itu per kontrak (K-134) = bahan + upah langsung + subkontraktor dan sewa + overhead + overhead keterlambatan + biaya transisi; **tidak** termasuk beban garansi, lisensi tidak terpakai, dan beban kapasitas menganggur; sebelum eliminasi. |

### O.2 Isi akun TB

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. TB dicatat **menurut sifat** dan **sebelum eliminasi**: penjualan internal ada di K8_PDPT_JASA, pasangannya ada di HPP_SUBKON_KONTRAK, dan tidak ada akun eliminasi yang terisi. Biaya SDM dan penyusutan dicatat di akunnya sendiri, dan beban tenaga menganggur dicatat lagi walau isinya sudah ada di akun sifat. Beban kapasitas menganggur juga dicatat lagi di IDLE. Karena itu jumlah akun laba rugi TB tidak sama dengan laba bersih laporan (K-100): bebannya lebih besar sebesar K8_BENCH + IDLE. Selain dua akun itu keduanya sama; jumlah semua akun neraca nol.

| Akun | Engine atau lapis | Isi (arus bulanan yang dijumlah) |
|---|---|---|
| K8_PDPT_JASA | konsultasi | pendapatan **kotor** semua lini dan kanal (K-13), termasuk penjualan internal; kredit |
| POTONGAN, K8_POT_SLA | konsultasi | diskon; potongan capaian layanan (K-14); debit |
| K8_PDPT_ULANG | konsultasi | penagihan ulang biaya perjalanan, hanya bagian pekerjaan yang ditagih (K-15); kredit |
| K8_HPP | konsultasi | biaya perangkat dan lisensi yang **dipakai**, semua lini (K-25); hanya porsi prinsipal; **bukan** seluruh beban pokok konsultasi dan bukan pembelian; debit |
| K8_DINAS, K8_SUBKON, K8_LAIN | konsultasi | K-26 (bruto); subkontraktor konsultasi dan biaya langsung lain (K-27) |
| K8_OVH_PEML_ALAT, K8_OVH_KENDARAAN, K8_OVH_UTIL_OPS | konsultasi | pool 4, 5, 7: bagian dasar + bagian mengikuti kegiatan (K-29, K-29a) |
| K8_OVH_LISENSI, K8_OVH_ASURANSI_OPS, K8_OVH_PELATIHAN, K8_OVH_PEML_FASILITAS | konsultasi | pool 6, 8, 9, 10 (K-29) |
| K8_BENCH | konsultasi | beban tenaga menganggur (K-33) |
| K18_BEBAN_AMORT_PENGEMBANGAN | konsultasi | amortisasi aset pengembangan (K-28) |
| KAPITALISASI_BIAYA | konsultasi + proyek | pengurang beban: biaya SDM TIDAK_LANGSUNG dan STAF_PABRIK yang dikapitalisasi bulan itu (K-28); **kredit**; bagian proyek nol (K-117) |
| PDPT_KONSTRUKSI | proyek | pendapatan menurut progres **kedua** kontrak, termasuk layanan terkelola (K-115); kredit |
| HPP_BAHAN_KONTRAK | proyek | biaya bahan kedua kontrak (K-122) |
| HPP_SUBKON_KONTRAK, HPP_SEWA_ALAT_KONTRAK | proyek | subkontraktor (K-124), termasuk jam konsultan internal; sewa kapasitas (K-125) |
| K7_HPP_MOBIL_DEMOB, HPP_OVH_TUNDA | proyek | biaya transisi; overhead keterlambatan (K-126) |
| HPP_PEMELIHARAAN | proyek | beban garansi (K-119b) |
| HPP_RUGI_KONTRAK | proyek | nol (K-119c) |
| BEBAN_NRV | proyek | beban lisensi tidak terpakai (K-123); arus boleh kredit |
| OVH_LAP_UTIL_LAP, OVH_LAP_PEML_ALAT, OVH_LAP_UJI_MUTU | proyek | pool 5, 6, 10: bagian dasar + bagian mengikuti kegiatan (K-129, K-129a) |
| OVH_LAP_KANTOR_LAP, OVH_LAP_KESELAMATAN, OVH_LAP_ASURANSI_CAR, OVH_LAP_PENGAMANAN | proyek | pool 4, 7, 8, 9 (K-129) |
| IDLE | konsultasi + proyek | beban kapasitas menganggur kedua engine (K-31 + K-131); bagian proyek ikut memuat tenaga langsung di bulan tanpa jam orang (nol di masukan ini); debit |
| JUAL_KHUSUS | konsultasi + proyek | K-18 + beban tender dan jaminan K-118 |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | lapis umum | beban **kelima** kelompok (K-51, K-53 sampai K-55), bukan pembayarannya, sebelum dibagi ke engine dan tanpa dikurangi kapitalisasi (pengurangnya di KAPITALISASI_BIAYA); GAJI_POKOK memuat tunjangan dan lembur |
| UPAH_HARIAN | lapis umum, dari konsultasi | upah tenaga lepas (K-52); proyek nol |
| IMBALAN | lapis umum | beban imbalan kerja (K-57), tanpa pengukuran kembali |
| KIRIM, KOMISI, PROMOSI, LISTING, CKPN_BEBAN | lapis umum | K-40, K-41, K-42, K-43, K-90; arus CKPN_BEBAN Januari kredit |
| GA_SEWA_KANTOR, GA_UTIL_KANTOR, GA_KOMUNIKASI, GA_ATK, GA_PROFESIONAL, GA_TI, GA_BANK | lapis umum | beban umum tunai yang diisi (K-45), kedua departemen dijumlah; tujuh akun GA lain nol |
| JASA_MANAJEMEN, AMORT_PREPAID | lapis umum | alokasi biaya bersama entitas lain (K-45); K-65 |
| PENY, PENY_ROU | lapis umum | penyusutan aset tetap dan aset hak guna, semua tujuan, sebelum dibagi ke engine; tanpa amortisasi pengembangan |
| BUNGA_BANK, BUNGA_SEWA, PDPT_BUNGA | lapis umum | bunga kedua fasilitas (K-70, K-71); K-64; input bulanan (kredit) |
| LAIN_LAIN, LABA_JUAL_ASET, PROVISI_BEBAN | lapis umum | K-100 (kredit, Februari); K-63 (laba: kredit, Maret); K-67 |
| PAJAK_KINI, PAJAK_TANGGUHAN | lapis umum | K-83 (arus Februari kredit), K-85 (manfaat: kredit) |
| VARIANS, VARIANS_KONTRAK, K20_BEBAN_AMORT_LUAR_HPP, PPH_FINAL, SELISIH_KURS, DERIVATIF_LR | semua | nol |

| Akun neraca | Isi (saldo akhir bulan; aset debit, liabilitas dan ekuitas kredit) |
|---|---|
| PPN_MASUK | akun aset tanpa saldo sendiri: jumlah PPN masukan sejak Januari (K-81); debit |
| UTANG_PPN | − (saldo PPN bertanda K-82 + saldo akun PPN_MASUK) |
| PPH25 | akun aset tanpa saldo sendiri: jumlah PPh 25 dibayar sejak Januari (tanpa PPh 29); debit |
| UTANG_PPH | − (utang PPh bertanda K-84 + saldo akun PPH25) |
| K8_ASET_KONTRAK, K8_LIAB_MUKA | konsultasi: pekerjaan belum ditagih semua kanal; liabilitas kontrak (nol tiap akhir bulan) (K-19) |
| K8_PERS_HABIS, K8_UM_DINAS | konsultasi: saldo perangkat dan lisensi (K-25); uang muka perjalanan (K-26) |
| K18_ASET_PENGEMBANGAN | konsultasi: saldo aset pengembangan (K-28) |
| ASET_KONTRAK, LIAB_KONTRAK | proyek: K-119a, jumlah kedua kontrak |
| UM_KONTRAK, PIUTANG_RETENSI | proyek: saldo uang muka **kedua** kontrak; piutang retensi (K-119) |
| PROVISI_PEMELIHARAAN, PROVISI_RUGI_KONTRAK | proyek: saldo provisi garansi **sesudah** biaya perbaikan (K-119b); biaya perbaikan tidak punya akun lain; nol (K-119c) |
| PERS_MATERIAL, PENYISIHAN_PERS | proyek: saldo lisensi dan cloud sebelum cadangan (K-122); cadangan (K-123, kredit) |
| UTANG_GAJI | utang gaji kelima kelompok, **termasuk** LANGSUNG (K-56); satu-satunya akun utang gaji |
| SALDO_LABA | − saldo laba akhir bulan (K-72); **sudah memuat** laba tahun berjalan dan dividen |
| akun neraca lain | saldo neraca pos itu: KAS, PIUTANG (bruto), CKPN (kredit), UM_BELI, PREPAID, ASET_TETAP, AKUM (kredit), ADP, ROU, ASET_PAJAK_TANGGUHAN, UTANG_USAHA, UTANG_LAIN, AKRUAL, UTANG_BPJS, UTANG_THR, UTANG_BONUS, LIAB_IMBALAN, PROVISI (hanya provisi umum K-67), UTANG_BANK (kedua fasilitas), LIAB_SEWA, MODAL, AKUM_OCI (bertanda; debit di Maret) |
| UM_JUAL, PIUTANG_TALANGAN, KAS_DIBATASI_LAIN, DERIVATIF, UTANG_PPH_FINAL | nol |

Akun HPP_JASA, PENJUALAN, PERS_BAHAN, ELIMINASI, dan MAP tidak muncul di TB paket ini.

### O.3 Pos memo yang tidak memengaruhi laporan

Pos berikut adalah memo, rasio, cek, atau penjumlah ulang. Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo konsultasi:** jam lingkungan tersedia, utilisasi alat, dan cek kapasitas alat; jam tertagih, jam menganggur, dan utilisasi tertagih per peran; nama peran penentu; kebutuhan orang per peran; cek pembagian orang per peran (−45,5 orang, karena porsi peran berjumlah 0,65; abaikan); tarif bersih, biaya, upah, dan margin per unit ditagih; markup atas biaya tenaga; rasio biaya SDM; bagian variabel beban pokok; cek mutasi persediaan dan cek alokasi.

**Memo proyek:** RAB dan margin rencana; harga kontrak per item; buku pesanan dan kontrak baru; porsi penyelesaian kumulatif dan ceknya; kebutuhan tenaga dan cek jam orang; biaya per item; margin per kontrak; termin kumulatif dan ceknya; selisih harga beli terhadap harga anggaran; bagian variabel beban pokok; cek alokasi dan cek mutasi bahan.

**Memo lapis khusus:** jumlah pendapatan, beban pokok, dan laba kotor semua kanal; pendapatan per jenis; biaya orang; beban tenaga menganggur; penjumlah ulang per pos laporan keuangan. Semuanya **sebelum** eliminasi antar-engine dan tanpa penagihan ulang perjalanan, jadi tidak sama dengan K-142. Uang muka layanan terkelola disajikan di pos peta "pendapatan diterima di muka".

**Memo lapis umum:** analisis kontribusi; cek jumlah orang; cek biaya bersama (nol karena 0,65 + 0,35 = 1).

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL, L1.16.MAP_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L2.E8.JAM_TERTAGIH_AKTUAL, L2.E8.JAM_DIBAYAR_AKTUAL, L2.E8.PDPT_GL, L2.E8.PAKAI_GL, L2.E8.BIAYA_SDM_GL, L2.E8.UPAH_KARTU, L2.E7.ASET_KONTRAK_GL, L2.E7.LIAB_KONTRAK_GL, L2.E7.PDPT_GL, L2.E7.PAKAI_GL, L3.OPS63.JAM_FAKTUR_AKT, L3.OPS63.PDPT_GL, L3.OPS63.SUBKON_FAKTUR_AKT, L3.OPS63.POSISI_KONTRAK_GL, L3.OPS63.MUKA_GL, L3.OPS63.PDPT_PERANGKAT_FAKTUR, L3.OPS63.BELI_VENDOR_AKT.
Saldo awal memo: L2.E7.BUKU_PESANAN, L2.E7.TERMIN_KUM, L2.E7.KURVA_S_KUM.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota). Lingkup `E8` dan `E7` mengisi dimensi engine itu dan menggantikan daftar di catatan baris DIMENSI lapis khusus.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kanal `c` | L1, E8, E7 (sama) | `jam orang (T&M)`, `perangkat dan lisensi pihak ketiga`, `proyek harga tetap dan milestone`, `layanan terkelola berlangganan` | K-140 |
| lini jasa `p` | E8 | `jam konsultasi dan implementasi`, `perangkat keras pihak ketiga`, `lisensi pihak ketiga` | K-12 sampai K-37; nama dirujuk rumus, wajib persis |
| peran `r` | E8 | `konsultan senior`, `konsultan menengah`, `konsultan junior` | K-10, K-20, K-21 |
| lingkungan `s` | E8 | `lingkungan pengembangan dan uji internal` | K-11, K-22 |
| barang `m` | E8 | `perangkat keras untuk dijual kembali`, `lisensi untuk dijual kembali` | K-23 sampai K-25; nama wajib persis |
| pool `g` | E8 | sepuluh, **berurutan** seperti tabel K-29 | K-29 sampai K-32 |
| kontrak `r` | E7 | `proyek harga tetap per milestone`, `layanan terkelola berlangganan` | B.2; nama wajib persis |
| item `i` | E7 | `analisis dan desain`, `pembangunan dan integrasi`, `operasi dan dukungan`; atribut `L2.E7.BASIS_UPAH=BULANAN` | K-110, K-128 |
| bahan `m` | E7 | `lisensi dan layanan cloud proyek` | K-120 sampai K-123 |
| sumber daya `s` | E7 | `lingkungan pengembangan dan uji proyek` | K-125 |
| pool `g` | E7 | sepuluh, **berurutan** seperti tabel K-129 | K-129 sampai K-132 |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan`, `SDM dan umum` | K-45 |
| aset `a` | L1 | `server dan perangkat jaringan`, `laptop konsultan`, `perangkat lab pengujian baru` (ketiganya `PABRIK`), `kendaraan pemasaran` (`JUAL`), `peralatan kantor` (`UMUM`); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `ruang kantor proyek`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E8.PERAN, L2.E8.JASA, L2.E8.KANAL, L2.E8.BAHAN, L2.E8.SUMBER_DAYA, L2.E8.POOL, L2.E7.PROYEK, L2.E7.ITEM, L2.E7.KANAL, L2.E7.BAHAN, L2.E7.SUMBER, L2.E7.POOL (lewat `anggota.csv` lingkup engine); L3.OPS63.PERAN_E8, L3.OPS63.JASA_E8, L3.OPS63.KANAL_E8, L3.OPS63.BAHAN_E8, L3.OPS63.SUMBER_DAYA_E8, L3.OPS63.KONTRAK_E7, L3.OPS63.ITEM_E7, L3.OPS63.KANAL_E7, L3.OPS63.BAHAN_E7, L3.OPS63.SUMBER_E7 (catatannya diganti `anggota.csv`).
Input (daftar anggota lapis umum): L1.1.PERIODE, L1.10.DEPT, L1.10.TUJUAN, L1.18.ENTITAS (kosong).

Hal yang berlaku untuk tabel di atas:
- Di `isian.csv`, periode `*` berarti semua bulan; isian berperiode menimpa `*` untuk bulan itu saja; indeks dua dimensi ditulis `p=...|c=...`.
- Huruf `r`, `m`, `s`, dan `g` dipakai kedua engine dengan daftar terpisah. `layanan terkelola berlangganan` dipakai dua kali: sebagai kanal `c` dan sebagai kontrak `r`.
- Isian teks lain: status `BP`; bulan tanda tangan dan serah terima akhir (`2026-10`, `2027-09`; `2027-01`, `2028-08`); tujuan aset, tanggal perolehan, bulan siap, dan bulan lepas; mulai sewa.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol): unit dikerjakan lini di penagihan ulang perjalanan (K-15), sisa masa saldo pembuka aset pengembangan (K-28; kosong di masukan ini, jadi cicilannya nol), jam tersedia reguler per peran dan jumlah jam kapasitas (K-21), stok lalu + jumlah dibeli kedua engine (K-25, K-122), jam tersedia lingkungan proyek (K-125), jumlah basis bagian mengikuti kegiatan dan jumlah basis tiap pool kedua engine (bila basis pool nol, isinya masuk beban menganggur; K-32, K-132), jumlah jam orang proyek (K-133; bila nol, biaya tenaganya masuk beban menganggur, K-131), EAC (K-114), dan pembagi semua memo. Pada masukan ini semuanya tidak nol, kecuali sisa masa itu.

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan): utilisasi normal kedua engine (K-31, K-131), jumlah jam orang semua lini konsultasi (K-33), jumlah anggaran biaya langsung per kontrak (K-112) dan anggaran termasuk VO (K-113), hari kalender, umur aset, masa sewa, dan masa amortisasi aset pengembangan yang diisi nol (K-28). Pada masukan ini semuanya tidak nol.
