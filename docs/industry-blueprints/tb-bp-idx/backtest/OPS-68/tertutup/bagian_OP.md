## O. Pos rincian, akun TB, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos dihitung per bulan (bukan kumulatif) menurut kebijakan yang dirujuk, dan ditulis untuk semua anggota dimensinya; yang tidak berisi bernilai nol, bukan kosong. Pos bernama sama di `L2.E12` dan `L2.E8` adalah pos berbeda.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L2.E12.KOMISI_BATAL | Komisi yang dibalik (K-14) = refund agen × tingkat komisi × porsi dibalik; angka positif; **tidak** termasuk rebate dan fee kinerja; nol di luar ruang. |
| L2.E12.PDPT_NETO | Pendapatan neto per kanal media (K-16), sesudah komisi batal, refund prinsipal, dan promo; di kanal AGEN **tidak** memuat nilai media. |
| L2.E12.TAGIH_KREDIT | Tagihan kredit per kanal (K-20) = (NTB − refund + fee kinerja) × porsi kredit; **tanpa** PPN; di kanal AGEN memuat nilai media penuh; tidak dikurangi promo. |
| L2.E12.SETOR_T | Setoran ke pemilik media dari dana titipan (K-22 butir 4), bagian **tunai** saja; **tidak** termasuk setoran atas penjualan kredit (K-23). |
| L2.E12.DANA_TITIPAN | **Saldo** dana titipan akhir bulan (K-22 butir 5); nol di luar ruang. |
| L2.E12.PIUT_REFUND | **Saldo** piutang refund (K-21), hanya dari refund bagian tunai; bukan refund dibayar bulan itu. |
| L2.E12.UTANG_PEMASOK | **Saldo** utang pemilik media atas penjualan kredit peran agen (K-23), tanpa PPN; **tidak** termasuk utang blok dan biaya pemasangan. |
| L2.E12.UM_PELANGGAN | **Saldo** uang muka pengiklan (K-26), dari NTB prinsipal bulan **berikut** yang **tidak dijual kredit**; tanpa PPN; **tidak** termasuk uang muka kontrak engine kreatif. |
| L2.E12.SALDO_BLOK | **Saldo** Rp blok titik reklame (K-28a), tanpa PPN dan tanpa biaya pemasangan. |
| L2.E12.HANGUS_RP | Kerugian blok hangus (K-28a) = 3% stok akhir bulan lalu × harga rata-rata; **tidak** termasuk unit batal, yang kembali ke blok. |
| L2.E12.DEPOSIT | **Saldo** deposit akhir bulan (K-28b); nol di ketiga bulan. |
| L2.E12.BIAYA_TUR | Biaya pemasangan media luar ruang (K-29), sudah × indeks inflasi; atas unit **dipakai**, bukan unit terjual; tanpa PPN. |
| L2.E12.UTANG_BIAYA | **Saldo** utang blok dan biaya pemasangan (K-29c), termasuk PPN dan sesudah dikurangi deposit dipakai. |
| L2.E12.UPAH_KANAL | Upah layanan per kanal (K-31) = 25% **seluruh** biaya SDM LANGSUNG (gaji, lembur, upah harian kedua engine, THR, bonus, BPJS), menurut jam layanan; **tidak** termasuk TIDAK_LANGSUNG dan STAF_PABRIK. |
| L2.E12.POOL_PUSAT_LAYANAN_GERAK | Bagian bertarif pusat layanan (K-32a) = tarif per jam × jumlah jam layanan × indeks inflasi; **tidak** termasuk bagian dasar pool. |
| L2.E12.FAKTOR_SERAP | Faktor serap engine media (K-34) = utilisasi layanan ÷ 0,85, paling besar 1. |
| L2.E12.IDLE | Beban kapasitas menganggur engine media (K-34); **tidak** termasuk bagian bertarif, upah layanan, dan beban menganggur engine kreatif. |
| L2.E12.OVH_KANAL | Overhead per kanal (K-35) = alokasi (variabel + tetap terserap) sembilan pool **+** bagian bertarif; **tidak** termasuk upah layanan dan beban menganggur. |
| L2.E12.BIAYA_LANGSUNG | Beban pokok per kanal (K-37) = blok terjual + hangus + pemasangan + selisih tagihan + upah + overhead; **tidak** termasuk beban menganggur; belum dieliminasi. |
| L2.E12.PPN_PIUTANG | PPN atas tagihan kredit per kanal (K-20) = dasar PPN keluaran × porsi kredit × porsi kena PPN × tarif; sudah berupa **rupiah PPN**, bukan dasarnya; belum dikalikan hari piutang; hanya kanal media. |
| L2.E8.VOL_KERJA_P | Unit dikerjakan per lini (K-112) = ditagih + tanpa tagihan; **tidak** termasuk permintaan yang ditolak. |
| L2.E8.PDPT_NETO | Pendapatan neto per lini × kanal (K-116), sesudah diskon dan potongan KPI; **tidak** termasuk penagihan ulang biaya dinas; **sebelum** eliminasi internal. |
| L2.E8.PDPT_TAGIH_DINAS | Penagihan ulang biaya dinas per lini (K-115), tanpa PPN; hanya bagian unit **ditagih**; **tidak** termasuk perjalanan untuk unit tanpa tagihan. |
| L2.E8.ASET_BELUM_TAGIH | **Saldo** aset kontrak per kanal (K-119 butir 1), tanpa PPN dan tanpa pengurangan porsi internal; bukan kenaikannya. |
| L2.E8.DIAKUI_DARI_MUKA | Pendapatan yang dilunasi dari uang muka (K-119 butir 3); **termasuk** pengakuan saldo pembuka; bukan tambahan pendapatan. |
| L2.E8.TAGIHAN | Dasar tagihan per kanal (K-119 butir 5), tanpa PPN, **sebelum** dikalikan (1 − porsi internal). |
| L2.E8.JAM_DIBUTUHKAN | Jam dibutuhkan per peran (K-121): tertagih + tanpa tagihan + ulang + mutu + tunggu; tidak dibatasi kapasitas. |
| L2.E8.UTIL_PENENTU | Utilisasi total terbesar di antara ketiga peran (K-121), penyebut jam reguler **tanpa** lembur; bukan utilisasi tertagih. |
| L2.E8.TERSERAP_PCT | Porsi kapasitas terserap (K-121), ketiga peran digabung, penyebut **dengan** lembur, paling besar 1; dipakai upah, bukan overhead. |
| L2.E8.JAM_ORANG_P | Jam orang per lini (K-122), termasuk ulang, mutu, tunggu, dan unit tanpa tagihan. |
| L2.E8.JAM_ALAT_P | Jam alat per lini (K-122), kedua peralatan dijumlah, termasuk pekerjaan ulang; **tidak** termasuk porsi mutu, tunggu, dan waktu henti. |
| L2.E8.HARGA_RATA | Harga rata-rata tertimbang bahan (K-125); **bukan** harga beli bulan itu. |
| L2.E8.UPAH_PRODUK | Upah langsung per lini (K-133) = 75% biaya SDM LANGSUNG × porsi terserap × porsi jam orang lini; **tidak** termasuk beban tenaga menganggur. |
| L2.E8.BENCH | Beban tenaga menganggur (K-133) = 75% biaya SDM LANGSUNG × (1 − porsi terserap). |
| L2.E8.IDLE | Beban kapasitas menganggur engine kreatif (K-131); **tidak** termasuk beban tenaga menganggur dan beban menganggur engine media. |
| L2.E8.OVH_PRODUK | Overhead per lini (K-132) = alokasi sepuluh pool **+** bagian bertarif; **tidak** termasuk upah langsung dan beban menganggur. |
| L2.E8.HPP | Beban pokok per lini (K-137); **tidak** termasuk beban kapasitas menganggur dan beban tenaga menganggur; **belum** dieliminasi. |
| L2.IF.PDPT_INTERNAL | Penjualan internal (K-142) = 3% pendapatan neto kanal fee proyek kampanye; angka positif yang dikurangkan dari pendapatan dan beban pokok. |
| L3.OPS68.HC_PITCH | Orang pitch (K-50) = jam pitch ÷ jam produktif per orang; sudah termasuk di jumlah orang JUAL, bukan tambahan lagi. |
| L3.OPS68.SELISIH_MODAL_KERJA_MEDIA | Saldo piutang usaha bruto **keenam** kanal (K-90, termasuk kanal kreatif, sebelum cadangan) − (dana titipan + utang pemilik media + utang biaya langsung, semua kanal media); uang muka pengiklan dan piutang refund **tidak** ikut. |

### O.2 Isi akun TB

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. Akun neraca = saldo akhir bulan (aset debit positif, liabilitas dan ekuitas kredit negatif).

TB dicatat **menurut sifat, sebelum dibagi ke engine, dan sebelum eliminasi**: penjualan internal (K-142) tidak dikurangkan di akun mana pun, biaya SDM dan penyusutan ada di akun SDM dan penyusutan, dan IDLE serta K8_BENCH dicatat lagi walau isinya sudah ada di akun sifat. Karena itu akun per pos tidak selalu sama dengan baris laba rugi laporan (K-100).

Kontrol TB: jumlah semua akun neraca = 0, dan jumlah semua akun laba rugi **tanpa IDLE dan K8_BENCH** = − laba bersih kumulatif. Penjualan internal tidak mengganggu kontrol ini karena mengurangi pendapatan dan beban pokok sama besar.

| Akun | Engine | Isi (arus bulanan yang dijumlah) |
|---|---|---|
| K16_PDPT_KOMISI, K16_PDPT_INSENTIF, K16_PDPT_LAYANAN | media | komisi; rebate; fee kinerja (K-12); kredit |
| K16_PDPT_PAKET | media | penjualan media bruto prinsipal (K-13), sebelum refund; kredit |
| K16_POT_KOMISI_BATAL, K16_POT_REFUND_PRINS, K16_POT_PROMO | media | komisi batal; refund prinsipal (K-14); pengurang pendapatan karena promo (K-15); debit |
| K16_HPP_BLOK, K16_HPP_HANGUS, K16_HPP_TUR, K16_HPP_SELISIH | media | K-28a; K-28a; K-29; K-29a |
| K16_OVH_SISTEM, K16_OVH_PUSAT_LAYANAN | media | pool 4 dan 5: bagian dasar **+** bagian bertarif (K-32, K-32a), penuh sebelum faktor serap |
| K16_OVH_GATEWAY, K16_OVH_PLATFORM, K16_OVH_JAMINAN, K16_OVH_RUANG | media | pool 6 sampai 9 (K-32) |
| K8_PDPT_JASA | kreatif | pendapatan **kotor** (K-113); kredit |
| POTONGAN, K8_POT_SLA | kreatif | diskon kontrak; potongan KPI (K-114); debit |
| K8_PDPT_ULANG | kreatif | penagihan ulang biaya dinas (K-115); kredit |
| K8_HPP | kreatif | **hanya** biaya bahan kedua lini (K-125: pemakaian × harga rata-rata); bukan seluruh beban pokok engine |
| K8_DINAS, K8_SUBKON, K8_LAIN | kreatif | biaya dinas bruto (K-126); subkontraktor; biaya langsung lain (K-127) |
| K8_OVH_PEML_ALAT, K8_OVH_KENDARAAN, K8_OVH_UTIL_OPS | kreatif | pool 4, 5, 7: bagian dasar **+** bagian bertarif (K-129, K-129a) |
| K8_OVH_LISENSI, K8_OVH_ASURANSI_OPS, K8_OVH_PELATIHAN, K8_OVH_PEML_FASILITAS | kreatif | pool 6, 8, 9, 10 (K-129) |
| K8_BENCH | kreatif | beban tenaga menganggur (K-133) |
| IDLE | media + kreatif | beban kapasitas menganggur **kedua** engine (K-34, K-131) |
| JUAL_KHUSUS | media + kreatif | beban penjualan khusus engine (K-18, K-118), tanpa komisi dan promo |
| UPAH_HARIAN | media + kreatif | upah harian kedua engine (K-52) |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | umum | beban **kelima** kelompok termasuk tenaga pitch (K-51, K-53 sampai K-55), bukan pembayarannya; GAJI_POKOK memuat tunjangan dan lembur |
| IMBALAN | umum | beban imbalan kerja (K-57), tanpa pengukuran kembali |
| KOMISI, PROMOSI | umum | K-41, K-42 |
| CKPN_BEBAN | umum | beban (pemulihan) kerugian piutang (K-90) |
| GA_SEWA_KANTOR, GA_UTIL_KANTOR, GA_KOMUNIKASI, GA_ATK, GA_PROFESIONAL, GA_TI, GA_BANK | umum | beban umum tunai yang diisi (K-45), kedua departemen dijumlah |
| JASA_MANAJEMEN | umum | alokasi biaya bersama antarentitas (K-45) |
| AMORT_PREPAID | umum | K-65 |
| PENY, PENY_ROU | umum | penyusutan aset tetap dan aset hak guna, semua tujuan (K-62, K-64) |
| BUNGA_BANK, BUNGA_SEWA | umum | bunga kedua fasilitas (K-70, K-71); bunga sewa (K-64) |
| PDPT_BUNGA, LAIN_LAIN | umum | input bulanan (K-100); kredit |
| LABA_JUAL_ASET | umum | laba pelepasan aset (K-63); Maret kredit |
| PROVISI_BEBAN | umum | K-67 |
| PAJAK_KINI, PAJAK_TANGGUHAN | umum | K-83; K-85 (manfaat, jadi kredit) |
| PPN_MASUK, PPH25 | umum | akun aset tanpa saldo sendiri: jumlah PPN masukan (K-81) dan jumlah PPh 25 dibayar sejak Januari, tanpa PPh 29; debit |
| UTANG_PPN | umum | − (saldo PPN bertanda K-82 + saldo akun PPN_MASUK) |
| UTANG_PPH | umum | − (utang PPh bertanda K-84 + saldo akun PPH25) |
| SALDO_LABA | umum | − saldo laba akhir bulan (K-72); **sudah memuat** laba tahun berjalan dan dividen |
| K16_PERS_BLOK, K16_DEPOSIT_PEMASOK, K16_PIUT_REFUND | media | saldo K-28a; K-28b; K-21 |
| K16_DANA_TITIPAN, K16_UTANG_PEMASOK, K16_UM_PELANGGAN, K16_UTANG_BIAYA | media | − saldo K-22; K-23; K-26 (hanya bagian yang tidak dijual kredit); K-29c |
| K8_ASET_KONTRAK, K8_UM_DINAS, K8_PERS_HABIS | kreatif | saldo K-119; K-126; K-125 |
| K8_LIAB_MUKA | kreatif | − liabilitas kontrak (nol di akhir tiap bulan) |
| UTANG_GAJI | umum | − utang gaji kelima kelompok, **termasuk** LANGSUNG (K-56); satu-satunya akun utang gaji |
| akun neraca lain yang berisi | umum | saldo pos itu: KAS, PIUTANG (bruto, keenam kanal), CKPN (kredit), UM_BELI, PREPAID, ASET_TETAP, AKUM (kredit), ADP, ROU, ASET_PAJAK_TANGGUHAN, UTANG_USAHA, UTANG_LAIN, AKRUAL, UTANG_BPJS, UTANG_THR, UTANG_BONUS, LIAB_IMBALAN, PROVISI, UTANG_BANK (kedua fasilitas), LIAB_SEWA, MODAL, AKUM_OCI (debit di Maret) |
| akun yang nol di ketiga bulan | media | K16_PDPT_POIN, K16_HPP_PIHAK3, K16_HPP_PAYMENT, K16_HPP_KOMP, K16_HPP_FRAUD, K16_BEBAN_PROMO, K16_KAS_TITIPAN, K16_UM_PEMANDU, K16_DANA_JAMAAH, K16_UTANG_PUNGUTAN, K16_LIAB_POIN, K16_LIAB_DOMPET (K-15, K-17) |
| akun yang nol di ketiga bulan | kreatif | VARIANS, K18_ASET_PENGEMBANGAN, K18_BEBAN_AMORT_PENGEMBANGAN, KAPITALISASI_BIAYA (pengurang beban untuk biaya yang dikapitalisasi, K-128) |
| akun yang nol di ketiga bulan | umum | KIRIM, LISTING, GA_PERJALANAN, GA_IZIN, GA_ASURANSI, GA_PEML_KANTOR, GA_REPRESENTASI, GA_SUMBANGAN, GA_LAIN_UMUM, UM_JUAL, PIUTANG_TALANGAN, KAS_DIBATASI_LAIN, DERIVATIF, DERIVATIF_LR, SELISIH_KURS, PPH_FINAL, UTANG_PPH_FINAL |

Akun ELIMINASI dan MAP tidak dihitung di TB paket ini.

### O.3 Pos memo yang tidak memengaruhi laporan

Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo engine:** NTB dan pendapatan menurut peran dan rasionya; laba kotor dan margin per kanal; kebutuhan staf; penerimaan tunai; cek kuota blok; utilisasi alat dan cek kapasitas; jam menganggur, utilisasi tertagih, dan kebutuhan orang per peran; margin dan biaya per unit ditagih; bagian variabel beban pokok; dan semua cek mutasi dan alokasi. Cek pembagian orang per peran wajar bernilai −20 orang, yaitu tim media (K-110).

**Memo lapis khusus.** Hati-hati, beberapa baris hanya memuat satu engine dan **bukan** angka laporan:
- pendapatan neto seluruh kanal, pendapatan agensi, dan pendapatan fee dan komisi hanya menjumlah engine media; laba kotor kampanye karena itu negatif;
- uang muka pengiklan belum terpakai bernilai nol, walaupun saldo K-26 berisi;
- beban pokok kampanye kedua engine adalah angka **sebelum** eliminasi internal.

Memo lain yang benar isinya: fee retainer dan proyek, komisi media, media bruto, rebate, fee kinerja, biaya staf kreatif (tanpa beban tenaga menganggur), jam tertagih dan utilisasinya, produksi pihak ketiga, biaya media prinsipal, piutang pengiklan, utang media, klaim kurang tayang, dan aset kontrak. Cek porsi bersama dan cek kepemilikan kanal bernilai nol.

**Pembanding aktual** kosong pada bulan BP, dan cek yang merujuknya tidak dinilai.
Input (kosong pada bulan BP): L2.E12.GTV_SISTEM_AKTUAL, L2.E12.SETOR_BANK_TITIPAN_AKTUAL, L2.E12.SETOR_BANK_OPERASI_AKTUAL, L2.E12.SALDO_PENAMPUNG_AKTUAL, L2.E12.KONFIRMASI_PEMASOK_AKTUAL, L2.E12.KOMISI_NOTA_AKTUAL, L2.E12.UM_GL_AKTUAL, L2.E12.PIUT_REFUND_GL_AKTUAL, L2.E12.STOK_BLOK_GL_AKTUAL, L2.E12.DEPOSIT_KONFIRMASI_AKTUAL, L3.OPS68.TIKET_TERBIT_AKTUAL_E12 (L2.E12.TIKET_TERBIT_AKTUAL), L3.OPS68.TIKET_SETEL_AKTUAL_E12 (L2.E12.TIKET_SETEL_AKTUAL), L3.OPS68.JAM_TERTAGIH_AKTUAL_E8 (L2.E8.JAM_TERTAGIH_AKTUAL), L2.E8.JAM_DIBAYAR_AKTUAL, L2.E8.PDPT_GL, L2.E8.PAKAI_GL, L2.E8.BIAYA_SDM_GL, L2.E8.UPAH_KARTU, L3.OPS68.FAKTUR_MEDIA_BLOK, L3.OPS68.ASET_KONTRAK_GL.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL, L1.16.MAP_GL) hanya dipakai di bulan aktual.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota).

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kanal `c` | L1 | `media televisi`, `media digital dan performa`, `media luar ruang`, `media cetak dan radio`, `retainer kreatif`, `fee proyek kampanye` | gabungan kedua engine (K-140) |
| kanal `c` | E12 | keempat kanal media di atas | K-10 sampai K-37 |
| kanal `c` | E8 | `retainer kreatif`, `fee proyek kampanye` | K-112 sampai K-119 |
| peran `w` | E12 | `AGEN`, `PRINSIPAL` | jenis peran; nama wajib persis |
| komponen `m` | E12 | `cetak dan pasang materi luar ruang`, `izin dan pajak reklame` | biaya pemasangan (K-29) |
| pool `g` | E12 | `upah tidak langsung`, `gaji staf layanan`, `penyusutan ruang dan peralatan layanan`, `sistem reservasi dan distribusi`, `pusat layanan pelanggan`, `biaya tetap gerbang pembayaran dan bank`, `pemeliharaan platform dan konten`, `asuransi dan jaminan usaha perjalanan`, `utilitas dan perawatan ruang layanan` | **sembilan, berurutan** seperti tabel K-32 |
| lini `p` | E8 | `retainer kreatif bulanan`, `proyek kampanye dan produksi konten` | K-112 sampai K-137 |
| peran `r` | E8 | `perencana strategi dan media`, `kreator dan desainer`, `manajer akun` | K-110, K-120, K-121; tidak ada hubungannya dengan peran `w` |
| peralatan `s` | E8 | `stasiun kerja desain dan sunting`, `peralatan studio foto dan video` | K-111, K-122 |
| bahan `m` | E8 | `bahan cetak contoh dan properti produksi` | K-123 sampai K-125 |
| pool `g` | E8 | `upah tidak langsung`, `gaji staf penyelia`, `penyusutan peralatan layanan`, `pemeliharaan dan kalibrasi peralatan`, `kendaraan operasional`, `akreditasi dan lisensi layanan`, `utilitas operasi`, `asuransi operasi dan tanggung gugat`, `pelatihan dan sertifikasi personel`, `pemeliharaan fasilitas operasi` | **sepuluh, berurutan** seperti tabel K-129 |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | nama wajib persis |
| departemen `d` | L1 | `keuangan`, `SDM dan umum` | K-45 |
| aset `a` | L1 | `komputer dan peralatan studio kreatif`, `kendaraan produksi`, `sistem manajemen aset digital` (ketiganya `PABRIK`), `kendaraan pemasaran` (`JUAL`; dilepas Maret), `peralatan kantor` (`UMUM`); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `studio produksi`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka; lewat `anggota.csv`): L2.E12.KANAL, L2.E12.JENIS_PERAN, L2.E12.KOMPONEN, L2.E12.POOL, L2.E8.JASA, L2.E8.KANAL, L2.E8.PERAN, L2.E8.SUMBER_DAYA, L2.E8.BAHAN, L2.E8.POOL, L3.OPS68.KANAL_E12, L3.OPS68.KANAL_E8, L3.OPS68.PERAN_PENDAPATAN, L3.OPS68.POOL_E12, L3.OPS68.PERAN_E8, L3.OPS68.JASA_E8, L3.OPS68.POOL_E8.
Input (daftar anggota lapis umum): L1.10.DEPT, L1.10.TUJUAN, L1.18.ENTITAS.

Hal yang berlaku untuk tabel di atas:
- Di `isian.csv`, periode `*` berarti semua bulan; indeks dua dimensi ditulis `p=...|r=...`.
- Pool `upah tidak langsung` ada di kedua engine dengan porsi variabel berbeda; pakai isian engine masing-masing.
- Peran AGEN atau PRINSIPAL dan pelanggan menurut kontrak ditulis di `isian.csv`. Tujuan aset, tujuan sewa, dan jenis fasilitas tertulis di `anggota.csv` **dan** `isian.csv` dengan nilai yang sama.
- Isian teks lain: status `BP`; tanggal perolehan, bulan siap, bulan lepas, dan bulan mulai sewa (`YYYY-MM`).

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol): stok lalu + pembelian blok (K-28a) dan stok lalu + jumlah dibeli bahan (K-125), jam tersedia engine media (K-30), jam tersedia per peran dan jumlah jam kapasitas (K-121), jumlah basis tiap pool dan bagian bertarif kedua engine (bila nol, isi pool masuk beban menganggur), jam produktif per orang pitch (K-50), unit dikerjakan per lini (K-115), dan pembagi semua memo. Pada masukan ini semuanya tidak nol.

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan): utilisasi normal kedua engine (K-34, K-131), jumlah jam layanan semua kanal (K-31), jumlah jam orang kedua lini (K-133), hari kalender, umur aset, masa sewa, dan masa manfaat biaya dibayar di muka. Pada masukan ini semuanya tidak nol.
