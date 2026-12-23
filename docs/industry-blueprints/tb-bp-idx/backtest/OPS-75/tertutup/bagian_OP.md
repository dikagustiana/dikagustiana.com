## O. Pos rincian, akun TB, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan (bukan kumulatif) menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan. Sel yang tidak punya isian (misalnya ruang komersial × pengguna tunai, atau hak konsesi jalur rel) bernilai nol.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L2.E5.TARIF_BP | Tarif berlaku per tipe × kanal (K-10) × (1 + skenario harga, di sini 0): tarif usulan bila terisi, selain itu tarif lama; **sebelum** potongan; **tidak** termasuk PPN; nol pada sel tanpa tarif. |
| L2.E5.KAP_BULAN | Kapasitas per tipe sebulan dalam satuan waktu (K-20 langkah 4), **sudah** dikurangi lajur yang ditutup di Februari; tidak dibatasi permintaan. |
| L2.E5.TERJUAL | Satuan waktu terjual per tipe × kanal (K-21); **termasuk** transaksi tak terbayar; **tidak** memuat tambahan karena minimum kontrak. |
| L2.E5.TAGIH | Satuan waktu ditagih per tipe × kanal (K-22) = yang lebih besar antara terjual dan minimum kontrak; hanya berbeda dari terjual pada ruang komersial di Februari. |
| L2.E5.OKUPANSI_TOTAL | Jumlah terjual ketiga tipe ÷ jumlah kapasitas ketiga tipe (K-21); **termasuk** ruang komersial; **bukan** rata-rata per tipe. |
| L2.E5.PDPT_KOTOR | Pendapatan kotor tarif dan sewa per tipe × kanal (K-10) = ditagih × tarif berlaku; **sebelum** potongan dan transaksi tak terbayar; **tidak** termasuk bagi hasil omzet, konstruksi, kompensasi, dan PPN. |
| L2.E5.KLAIM | Nilai transaksi tak terbayar per tipe × kanal (K-12) = (kotor − potongan) × persen; angka positif (pengurang pendapatan); **tidak** termasuk potongan dan cadangan kerugian piutang. |
| L2.E5.PDPT_NETO | Pendapatan neto kapasitas per tipe × kanal (K-14) = kotor − potongan − transaksi tak terbayar; **tidak** termasuk bagi hasil omzet; **tidak** dikurangi biaya layanan pembayaran dan komisi. |
| L2.E5.PDPT_LAYANAN | Bagi hasil omzet dari penyewa per lini × kanal (K-15) = ruang **terjual** × omzet × 7%; hanya penyewa komersial; **bukan** bagi hasil kepada pemberi konsesi. |
| L2.E5.PDPT_NETO_KANAL | Pendapatan neto per kanal (K-16 langkah 1) = pendapatan neto kapasitas + bagi hasil omzet; **tidak** termasuk konstruksi dan kompensasi, jadi nol untuk kanal pemberi konsesi dan konstruksi. |
| L2.E5.IF_PDPT_NETO | Pendapatan **bersih** per kanal (K-16 langkah 2) = pendapatan neto kanal + konstruksi + kompensasi; **tidak** termasuk bunga efektif dan pembayaran ketersediaan; jumlahnya = pendapatan laporan. |
| L2.E5.DIAKUI_MUKA | Penerimaan di muka yang **diperhitungkan** bulan itu per kanal (K-18); **bukan** tambahan pendapatan; **tidak** termasuk saldo pembuka. |
| L2.E5.SALDO_MUKA | **Saldo** penerimaan di muka per kanal (K-18) = lalu + diterima − diperhitungkan; **termasuk** saldo pembuka yang tidak bergerak; **tidak** termasuk uang jaminan dan PPN. |
| L2.E5.ASET_KONTRAK | **Saldo** aset kontrak per kanal (K-19a) = pendapatan neto **kapasitas** × hari belum bernota ÷ hari kalender; **tidak** termasuk bagi hasil omzet dan PPN; tidak menumpuk dari bulan lalu. |
| L2.E5.JAM_ORANG_T | Jam orang per tipe (K-23a) = terjual × jam per satuan waktu; **termasuk** tipe yang upahnya bulanan; **bukan** jam kerja tersedia. |
| L2.E5.UPAH_VARIABEL | Upah harian (K-52) = jam orang **terminal dan landasan saja** × tarif jam × indeks upah; **tidak** termasuk gaji bulanan, lembur, THR, bonus, BPJS; engine tanpa biaya shift. |
| L2.E5.UPAH_T | Upah langsung per tipe (K-33) = **seluruh** biaya SDM kelompok LANGSUNG × porsi jam orang tipe; **termasuk** gaji, upah harian, THR, bonus, BPJS. |
| L2.E5.BELI_RP | Nilai pembelian material (K-26) = jumlah dibeli × harga beli bulan itu, tanpa PPN; **bukan** nilai dipakai; **tidak** termasuk konstruksi dan pekerjaan pemeliharaan besar. |
| L2.E5.ENERGI_T | Energi langsung per tipe (K-28), sesudah indeks inflasi; **tidak** termasuk pool listrik fasilitas. |
| L2.E5.FAKTOR_SERAP | Faktor serap (K-31) = utilisasi total ÷ utilisasi normal, paling besar 1; satu angka untuk ketiga tipe. |
| L2.E5.IDLE | Beban kapasitas menganggur (K-31) = bagian tetap sepuluh pool (bagian dasar) yang tidak terserap; **tidak** termasuk bagian mengikuti kegiatan, upah langsung, dan amortisasi hak. |
| L2.E5.OVH_T | Overhead per tipe (K-32) = alokasi (variabel + tetap terserap) sepuluh pool + bagian mengikuti kegiatan; **tidak** termasuk beban kapasitas menganggur, upah langsung, dan energi langsung. |
| L2.E5.HPP_T | Beban pokok per tipe (K-34) = material + upah langsung + energi langsung + overhead; **tidak** termasuk beban kapasitas menganggur dan **semua** beban konsesi (konstruksi, amortisasi hak, bagi hasil, provisi, biaya layanan pembayaran). |
| L2.E5.BUNGA_KAPITAL | Bunga dikapitalisasi per perjanjian (K-35c) = saldo hak **bulan lalu** × tingkat ÷ 12, dibatasi bunga pinjaman bulan itu; hanya bandara. |
| L2.E5.TAMBAH_HAK | Penambahan hak per perjanjian (K-35d) = bagian takberwujud pendapatan konstruksi (dengan margin) + bunga dikapitalisasi + kewajiban tetap baru; **tidak** dikurangi amortisasi; **tidak** termasuk bagian dijamin. |
| L2.E5.LALIN_PERIODE | Lalu lintas perjanjian (K-35e langkah 1) = jumlah terjual **ketiga** tipe × porsi lalu lintas perjanjian; **termasuk** m²-hari ruang komersial; dihitung juga untuk rel dan bandara. |
| L2.E5.AMORT_HAK | Amortisasi hak per perjanjian (K-35e); hanya jalan tol yang berisi; dasarnya saldo lalu **+** penambahan bulan itu. |
| L2.E5.SALDO_HAK | **Saldo** hak konsesi per perjanjian (K-35d) = lalu + penambahan − amortisasi; **tidak** termasuk piutang konsesi; **termasuk** hak yang masih dibangun. |
| L2.E5.BUNGA_EFEKTIF | Bunga efektif piutang konsesi per perjanjian (K-35f) = saldo **bulan lalu** × suku bunga ÷ 12; **tidak** memuat bunga atas penambahan bulan itu. |
| L2.E5.SALDO_PIUT_KONS | **Saldo** piutang konsesi per perjanjian (K-35f) = lalu + bagian dijamin + bunga efektif − pembayaran ketersediaan; **tidak** termasuk piutang kompensasi. |
| L2.E5.UTANG_KONTRAKTOR | **Saldo** utang kontraktor per perjanjian (K-35b) = biaya konstruksi bulan itu × 1,11 × 45 ÷ hari kalender, paling banyak saldo perjanjian itu akhir bulan lalu + biaya konstruksi bulan itu × 1,11; **termasuk** PPN; **tidak** termasuk margin; saldo bulan lalu hanya dipakai di batas. |
| L2.E5.BAGI_HASIL | Bagi hasil **kepada** pemberi konsesi bulan itu per perjanjian (K-35g), sebagai beban; **bukan** setorannya; dasarnya pendapatan neto seluruh kanal tanpa konstruksi dan kompensasi. |
| L2.E5.SALDO_LIAB_KONS | **Saldo** liabilitas konsesi per perjanjian (K-35h) = lalu + kewajiban baru + akresi − pembayaran tetap; **tidak** termasuk utang bagi hasil. |
| L2.E5.SALDO_PROVISI | **Saldo** provisi pemeliharaan besar per perjanjian (K-35i) = lalu + tambahan + akresi − pekerjaan dibayar; **tidak** termasuk provisi umum K-67. |
| L2.E5.BIAYA_PEMBAYARAN | Biaya layanan pembayaran per kanal (K-35l) = pendapatan neto kapasitas × 1%; hanya uang elektronik; **tidak** termasuk komisi 0,2% dan PPN. |
| L3.OPS75.LALIN_TOTAL | Lalu lintas total (K-21) = terjual lajur + terjual terminal, semua kanal; **tanpa** ruang komersial; pembagi semua pos "per unit lalu lintas" di bawah; pos memo. |
| L3.OPS75.YIELD_UNIT | Yield per unit lalu lintas = (pendapatan **neto** keenam kanal, K-16 langkah 1, + kompensasi, K-35j, + bunga efektif, K-35f) ÷ lalu lintas total; **tidak** termasuk pendapatan konstruksi; pos memo. |
| L3.OPS75.BIAYA_UNIT | Biaya per unit lalu lintas = (beban pokok penjualan laporan, K-37, − biaya konstruksi, K-35a) ÷ lalu lintas total; **termasuk** amortisasi hak, bagi hasil, tambahan provisi, dan beban kapasitas menganggur; **tidak** termasuk akresi dan denda; pos memo. |
| L3.OPS75.PEML_RUTIN_LAJUR | Pemeliharaan rutin per lajur-km = (biaya material tipe **lajur saja**, K-27, + **seluruh** pool pemeliharaan bangunan + **seluruh** pool pemeliharaan peralatan termasuk bagian mengikuti kegiatan) ÷ lajur-km **tersedia** (148 di Februari); **tidak** termasuk tambahan provisi dan pekerjaan besar; pos memo. |
| L3.OPS75.F_ADP | Aset konsesi dalam pengerjaan = jumlah saldo hak perjanjian yang **sisa lalu lintasnya kosong** bulan itu, yaitu seluruh hak bandara (rel nol); **tidak** termasuk aset dalam penyelesaian register (K-61) dan piutang konsesi; penyajian ulang dari saldo hak, bukan tambahan aset. |

### O.2 Isi akun TB

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. TB dicatat **menurut sifat**: biaya SDM operasi dan penyusutan dicatat di akun SDM dan penyusutan, bukan di akun beban pokok. Material yang dipakai dicatat di akun HPP. Bunga pinjaman dicatat penuh di BUNGA_BANK, dan bagian yang dikapitalisasi dikurangkan lewat akun KAPITALISASI_BUNGA (kredit). Beban kapasitas menganggur dicatat lagi di akun IDLE walau isinya sudah ada di akun sifat, dan belum punya akun lawan. Paket ini satu engine; tidak ada eliminasi.

Hubungan kontrol setiap akhir bulan:
- jumlah semua akun **neraca** (termasuk PPN_MASUK dan PPH25, dan SALDO_LABA yang sudah memuat laba tahun berjalan) = nol;
- jumlah semua akun **laba rugi** = − laba bersih kumulatif sejak Januari (K-100) + saldo akun IDLE. IDLE satu-satunya akun yang mencatat ulang biaya tanpa lawan, jadi selisihnya nol di Januari dan sebesar beban kapasitas menganggur Februari sejak akhir Februari.

| Akun | Isi (arus bulanan yang dijumlah) |
|---|---|
| PENJUALAN | pendapatan kotor tarif dan sewa, semua tipe dan kanal (K-10), **tanpa** bagi hasil omzet, konstruksi, kompensasi, dan PPN; kredit |
| K5_PDPT_LAYANAN | bagi hasil omzet dari penyewa (K-15); kredit |
| POTONGAN, KLAIM | potongan langganan (K-11); transaksi tak terbayar (K-12); debit |
| K17_PDPT_KONSTRUKSI | pendapatan konstruksi ketiga perjanjian, **dengan** margin (K-35a); kredit |
| K17_PDPT_KOMPENSASI | klaim kompensasi (K-35j), bukan kas diterima; kredit |
| K17_PDPT_BUNGA_EFEKTIF | bunga efektif (K-35f); kredit |
| K17_BEBAN_KONSTRUKSI | biaya konstruksi tanpa margin dan tanpa PPN (K-35a) |
| K17_BEBAN_AMORT_HAK | amortisasi hak (K-35e) |
| K17_BEBAN_BAGI_HASIL | bagi hasil kepada pemberi konsesi (K-35g), bukan setorannya |
| K17_BEBAN_PEML_PERIODIK | tambahan provisi (K-35i), bukan pekerjaan yang dibayar |
| K17_BEBAN_AKRESI_LIAB, K17_BEBAN_AKRESI_PROVISI | akresi liabilitas konsesi (K-35h); akresi provisi (K-35i) |
| K17_BEBAN_DENDA | denda pelayanan (K-35k) |
| K17_BEBAN_LAYANAN_BAYAR | biaya layanan pembayaran (K-35l) |
| ENERGI | energi langsung ketiga tipe (K-28); listrik fasilitas **tidak** di sini |
| K5_OPS_LISTRIK, K5_OPS_AIR, K5_OPS_PEML_ALAT | pool 4, 5, 6: bagian dasar + bagian mengikuti kegiatan (K-29a) |
| K5_OPS_PEML_BANG, K5_OPS_KEBERSIHAN, K5_OPS_MUTU, K5_OPS_ASURANSI | pool 7, 8, 9, 10 (K-29) |
| IDLE | beban kapasitas menganggur (K-31); arus hanya di Februari; mencatat ulang biaya yang sudah ada di akun SDM, penyusutan, dan K5_OPS_* |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | beban kelima kelompok (K-51, K-53 sampai K-55), bukan pembayarannya; GAJI_POKOK memuat gaji bulanan termasuk tunjangan dan lembur |
| UPAH_HARIAN | upah harian (K-52) |
| IMBALAN | beban imbalan kerja (K-57), tanpa pengukuran kembali |
| CKPN_BEBAN | beban (pemulihan) kerugian piutang (K-90); arus Januari dan Februari kredit |
| KOMISI, PROMOSI | K-41, K-42 |
| GA_UTIL_KANTOR, GA_KOMUNIKASI, GA_ATK, GA_PERJALANAN, GA_PROFESIONAL, GA_IZIN, GA_ASURANSI, GA_TI, GA_BANK | beban umum tunai yang diisi (K-45); lima akun GA lain nol |
| JASA_MANAJEMEN | alokasi biaya bersama (K-45) |
| AMORT_PREPAID | K-65 |
| PENY, PENY_ROU | penyusutan aset tetap dan aset hak guna, semua tujuan (K-62, K-64); **tanpa** amortisasi hak konsesi |
| BUNGA_BANK, BUNGA_SEWA | bunga kedua fasilitas, **penuh**, sebelum dikurangi bunga dikapitalisasi (K-70, K-71); bunga sewa (K-64) |
| KAPITALISASI_BUNGA | pengurang beban bunga: − bunga dikapitalisasi semua perjanjian (K-35c), sama dengan jumlah pos rinci L2.E5.BUNGA_KAPITAL; hanya bandara yang berisi; **kredit**, ditulis negatif |
| PDPT_BUNGA, LAIN_LAIN | input bulanan (K-100); kredit. Bunga efektif dan denda **tidak** di sini |
| LABA_JUAL_ASET | laba (rugi) pelepasan aset tetap (K-63); laba di Maret, jadi **kredit** |
| PROVISI_BEBAN | K-67 |
| PAJAK_KINI, PAJAK_TANGGUHAN | K-83, K-85 (manfaat = kredit) |
| KIRIM, LISTING, JUAL_KHUSUS, VARIANS, PPH_FINAL, SELISIH_KURS, DERIVATIF_LR, K17_BEBAN_AMORT_KONTEN, K17_BEBAN_TURUN_KONTEN | nol |
| HPP | **hanya** nilai material pemeliharaan yang dipakai (pemakaian × harga rata-rata, K-24 dan K-27), tipe lajur dan terminal; bagian ruang komersial dan lini bagi hasil omzet nol; debit. Bukan nilai pembelian dan bukan beban pokok laporan: energi, overhead, dan beban konsesi ada di akun ENERGI, K5_OPS_*, dan K17_BEBAN_*, sedangkan upah dan penyusutan ada di akun SDM dan penyusutan |
| PPN_MASUK | akun aset tanpa saldo sendiri: jumlah PPN masukan sejak Januari (K-81); debit, tidak pernah dipindah |
| UTANG_PPN | − (saldo PPN bertanda K-82 + saldo akun PPN_MASUK) |
| PPH25 | akun aset tanpa saldo sendiri: jumlah PPh 25 dibayar sejak Januari (tanpa PPh 29); debit |
| UTANG_PPH | − (utang PPh bertanda K-84 + saldo akun PPH25) |
| UM_JUAL, K5_JAMINAN | − saldo penerimaan di muka (K-18; uang muka lapis umum nol); − saldo uang jaminan (K-19) |
| K5_ASET_KONTRAK, PERS_BAHAN | saldo aset kontrak (K-19a); saldo material (K-27) |
| K17_HAK_KONSESI, K17_PIUT_KONSESI, K17_PIUT_KOMPENSASI | saldo hak (K-35d), piutang konsesi (K-35f), piutang kompensasi (K-35j), ketiga perjanjian; debit |
| K17_UTANG_KONTRAKTOR, K17_UTANG_PEMBERI, K17_LIAB_KONSESI, K17_PROVISI_PEML | − saldo utang kontraktor (K-35b), utang bagi hasil (K-35g), liabilitas konsesi (K-35h), provisi pemeliharaan besar (K-35i) |
| SALDO_LABA | − saldo laba akhir bulan (K-72); **sudah memuat** laba tahun berjalan |
| akun neraca lain | saldo neraca pos itu (aset debit, liabilitas dan ekuitas kredit): KAS, PIUTANG (bruto), CKPN (kredit), PREPAID, ASET_TETAP, AKUM (kredit), ADP (aset register saja), ROU, ASET_PAJAK_TANGGUHAN (bertanda), UTANG_USAHA, UTANG_LAIN, AKRUAL, UTANG_GAJI, UTANG_BPJS, UTANG_THR, UTANG_BONUS, LIAB_IMBALAN, PROVISI (umum), UTANG_BANK (kedua fasilitas), LIAB_SEWA, MODAL, AKUM_OCI |
| UM_BELI, PIUTANG_TALANGAN, KAS_DIBATASI_LAIN, DERIVATIF, UTANG_PPH_FINAL, K5_UTANG_PUNGUT, K5_INSENTIF_TANGGUH, K5_ASET_SEWA_GL, K5_PROP_INV, K17_ASET_KONTEN | nol |

### O.3 Pos memo yang tidak memengaruhi laporan

Pos berikut adalah memo, rasio, cek, atau penjumlah ulang. Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo engine:** tarif neto, pendapatan, biaya, dan margin per satuan waktu (tersedia dan terjual) per tipe, tanpa beban konsesi dan tanpa bagi hasil omzet; porsi permintaan ditolak; kebutuhan staf dan jam orang tersedia; penanda bulan terakhir masa konsesi; cek kapasitas, jam orang, penerimaan di muka, uang jaminan, mutasi bahan, alokasi, porsi kanal konstruksi dan kompensasi, komisi kanal, bunga dikapitalisasi, hak negatif, provisi, model akuntansi, dan saldo habis di akhir masa.

**Memo lapis khusus** (dibagi lalu lintas total K-21 bila "per unit"): kenaikan tarif usulan terhadap tarif lama; utilisasi lajur dan terminal (tanpa ruang komersial); komposisi lalu lintas per kanal; okupansi ruang komersial; tarif rata-rata tertimbang; pendapatan komersial, kompensasi, bunga efektif, amortisasi, dan operasi per unit; laba kotor per unit (yield − biaya); provisi setahun (tambahan bulanan × 12); bagi hasil ÷ pendapatan neto keenam kanal; margin konstruksi; akresi liabilitas dan provisi; biaya konstruksi ÷ (lajur-km + unit terminal **terpasang**); sisa masa konsesi; dan penjumlah ulang per pos laporan (pendapatan tarif, aeronautika, komersial, kompensasi, konstruksi; hak di luar yang dalam pengerjaan; aset keuangan; piutang kompensasi; piutang penerbit uang elektronik; pemeliharaan rutin dan periodik; denda; bagi hasil; liabilitas; gaji, energi, dan operasi; bunga efektif; biaya layanan pembayaran; provisi; akresi). Penjumlah ulang ini tidak menambah angka laporan dan tidak menyambung penuh ke beban pokok laporan.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek serta rasio yang merujuknya tidak dinilai (rasio kebocoran menjadi nol).
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL, L1.16.MAP_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L3.OPS75.TAK_BAYAR_AKTUAL, L3.OPS75.PDPT_TARIF_GL, L3.OPS75.SETTLEMENT_PENERBIT, L3.OPS75.LALIN_PENCACAH, L3.OPS75.AMORT_GL, L3.OPS75.PIUT_PEMBERI, L3.OPS75.RENT_ROLL, L3.OPS75.PROVISI_TEKNIK, dan pembanding beban pokok di K-36.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota). Lingkup `E5` mengisi dimensi engine dan menggantikan daftar di catatan baris DIMENSI lapis khusus.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| tipe `t` | E5 | `kapasitas lajur jalan atau rel`, `kapasitas terminal dan landasan`, `ruang komersial`; atribut `L2.E5.BASIS_UPAH` = `BULANAN`, `JAM`, `BULANAN` | K-20 sampai K-34 |
| kanal `c` | E5 | `pengguna tunai`, `pengguna uang elektronik`, `maskapai dan operator kereta`, `penyewa komersial`, `pemberi konsesi`, `konstruksi` | dipakai bersama lapis umum; K-10 sampai K-19a, K-41, K-80, K-90 |
| lini layanan `q` | E5 | `bagi hasil omzet penyewa` | K-15, K-23 |
| bahan `m` | E5 | `material pemeliharaan jalan dan rel` | K-24 sampai K-27 |
| energi `j` | E5 | `listrik dan bahan bakar operasi` | K-28 |
| perjanjian `o` | E5 | `konsesi jalan tol`, `konsesi jalur rel`, `konsesi bandara`; atribut `L2.E5.MODE_KONSESI` = `ASET_TAKBERWUJUD`, `ASET_KEUANGAN`, `CAMPURAN` | K-35a sampai K-35m |
| pool `g` | E5 | `SDM tidak langsung`, `staf operasi`, `penyusutan aset operasi`, `listrik fasilitas`, `air dan utilitas`, `pemeliharaan peralatan`, `pemeliharaan bangunan`, `kebersihan dan keamanan`, `keselamatan dan mutu`, `asuransi operasi` (**wajib sepuluh, berurutan** seperti tabel K-29) | K-29 sampai K-32 |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | K-50; dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | `gedung kantor dan gerbang`, `peralatan tol dan sistem`, `peralatan gerbang baru` (ketiganya `PABRIK`; yang terakhir belanja Jan dan Feb, siap Maret), `kendaraan operasional` (`JUAL`; dilepas Maret), `peralatan kantor` (`UMUM`); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `kendaraan patroli sewa`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E5.UNIT_TIPE, L2.E5.KANAL, L2.E5.LAYANAN, L2.E5.BAHAN, L2.E5.JENIS_ENERGI, L2.E5.KONSESI, L2.E5.POOL (lewat `anggota.csv` lingkup E5); L3.OPS75.UNIT_TIPE, L3.OPS75.KANAL, L3.OPS75.LAYANAN, L3.OPS75.BAHAN, L3.OPS75.JENIS_ENERGI, L3.OPS75.KONSESI (catatannya diganti `anggota.csv`).
Input (daftar anggota lapis umum): L1.10.DEPT, L1.10.TUJUAN, L1.18.ENTITAS.

Hal yang berlaku untuk tabel di atas:
- Nama ketiga tipe, lini `bagi hasil omzet penyewa`, serta kanal `pengguna uang elektronik` dan `penyewa komersial` dirujuk langsung oleh lapis khusus, jadi harus persis.
- Urutan pool menentukan isi dan basis alokasinya (K-29).
- Isian teks lain: status `BP`; basis upah; model akuntansi konsesi; tujuan aset, tanggal perolehan, bulan siap, dan bulan lepas (`YYYY-MM`); mulai sewa. Basis upah, model akuntansi, tujuan aset, tujuan sewa, dan jenis fasilitas tertulis di `anggota.csv` **dan** `isian.csv` dengan nilai yang sama.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol atau kosong, hasilnya nol): jumlah permintaan dan kapasitas per tipe (K-21), stok lalu + jumlah dibeli (K-27), jumlah jam alat serta jumlah terjual ketiga tipe (K-29a), jumlah basis tiap pool (K-32), sisa lalu lintas proyeksi yang **kosong** (K-35e), panjang siklus yang **kosong** (K-35i), lalu lintas total dan pembagi memo lain. Yang kosong pada masukan ini: sisa lalu lintas rel dan bandara (amortisasi nol) dan panjang siklus rel (tambahan provisi nol). Permintaan untuk kombinasi tipe × kanal tanpa isian nol, tetapi jumlah per tipenya tidak nol.

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan): utilisasi normal (K-31), jumlah jam orang ketiga tipe (K-33), hari kalender, umur aset, dan masa sewa (K-62, K-64); juga sisa lalu lintas dan panjang siklus bila diisi **angka nol** alih-alih dikosongkan. Pada masukan ini semuanya tidak nol. Masa pengakuan wajib diisi pada kanal dan bulan yang ada penerimaan di muka (K-18); kanal lain masanya kosong tetapi penerimaannya nol, sehingga bagian yang diperhitungkan nol.
