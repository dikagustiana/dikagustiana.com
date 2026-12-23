## O. Pos rincian, akun TB laba rugi, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L2.E5.KAP_BULAN | Kapasitas per tipe unit (K-20): unit tersedia × hari jual × putaran (= 1 ÷ hari jual), jadi sama dengan unit tersedia (slot: situs × slot per situs − slot tidak dapat dijual). **Tidak** dibatasi permintaan dan **tidak** dikurangi hari tidak buka. |
| L2.E5.TAGIH | Unit-bulan ditagih per tipe × kanal (K-22): yang lebih besar antara terjual dan minimum kontrak. **Tidak** dipakai untuk jam, bahan, energi, upah borongan, pool, okupansi, atau unit terjual lapis umum (semuanya memakai terjual). |
| L2.E5.PDPT_NETO | Pendapatan neto per tipe × kanal (K-14): kotor − potongan − klaim, **termasuk** bagian jalur sewa yang dipakai sendiri oleh E10. **Tidak** dikurangi amortisasi insentif, selisih sewa garis lurus, pembayaran di muka yang diperhitungkan, atau eliminasi internal. |
| L2.E5.INSENTIF_AMORT | Amortisasi insentif per kanal (K-17b): jumlah cicilan pembayaran insentif sejak Januari 2027 yang masanya masih berjalan, mulai bulan bayar. **Tidak** termasuk cicilan atas saldo pembuka insentif. |
| L2.E5.PDPT_NETO_KANAL | Pendapatan neto E5 per kanal (K-16): jumlah pendapatan neto tipe − amortisasi insentif. **Tidak** dikurangi eliminasi internal, selisih sewa garis lurus, atau pungutan. |
| L2.E5.SELISIH_SEWA | Selisih sewa garis lurus per kanal (K-17a): unit-bulan **ditagih** × selisih tarif. **Tidak** mengubah pendapatan; hanya mengurangi dasar tagihan dan dasar PPN. |
| L2.E5.PUNGUT | Pungutan atas nama pihak ketiga per kanal (K-17d): (kotor − potongan) × persen pungutan. **Bukan** pendapatan, beban, atau pungutan regulator (K-25b, K-224); **tidak** dikurangi klaim. |
| L2.E5.DIAKUI_MUKA | Pembayaran di muka yang diperhitungkan per kanal (K-18): jumlah cicilan penerimaan sejak Januari 2027 yang masanya masih berjalan, termasuk penerimaan bulan itu. **Tidak** termasuk cicilan atas saldo pembuka dan **tidak** dibatasi pendapatan kanal. |
| L2.E5.SALDO_MUKA | Pendapatan diterima di muka E5 per kanal (K-18): saldo bulan lalu + penerimaan − yang diperhitungkan; saldo pembuka tetap terbawa. **Tidak** termasuk uang jaminan, pungutan, atau saldo prabayar E10. |
| L2.E5.ASET_KONTRAK | Aset kontrak E5 per kanal (K-19a): pendapatan neto semua tipe kanal itu (sebelum amortisasi insentif) × hari belum bernota ÷ hari kalender, tanpa PPN. **Tidak** mengurangi piutang dan **tidak** termasuk aset sewa garis lurus atau pendapatan belum ditagih E10. |
| L2.E5.HARGA_RATA | Harga rata-rata tertimbang suku cadang (K-27): (saldo Rp bulan lalu + pembelian Rp) ÷ (stok bulan lalu + pembelian satuan). **Bukan** harga beli bulan itu. |
| L2.E5.BELI_RP | Nilai pembelian suku cadang (K-26): pembelian satuan (dengan target stok dari pemakaian bulan berikut) × harga beli rupiah + USD × kurs. **Tanpa** PPN; **tidak** termasuk pembelian perangkat E10. |
| L2.E5.UPAH_VARIABEL | Upah borongan E5 (K-33, K-52): unit-bulan terjual slot menara × tarif borongan × indeks upah. **Tidak** termasuk gaji bulanan; nol untuk jalur sewa (BULANAN). |
| L2.E5.UPAH_T | Upah langsung per tipe (K-33): biaya SDM LANGSUNG (termasuk upah borongan) × porsi biaya bersama E5 × porsi jam orang tipe. **Bukan** upah borongan tipe itu sendiri. |
| L2.E5.FAKTOR_SERAP | Faktor serap biaya tetap E5 (K-31): okupansi total ÷ okupansi normal, paling besar 1. **Tidak** terkait faktor serap E10. |
| L2.E5.IDLE | Beban kapasitas menganggur E5 (K-31, K-32): bagian tetap pool E5 yang tidak terserap ditambah pool tanpa basis. **Tidak** termasuk beban menganggur E10. |
| L2.E5.OVH_T | Overhead per tipe E5 (K-32): alokasi (variabel + tetap terserap) sepuluh pool + bagian mengikuti kegiatan pool 4–6. **Tidak** termasuk bahan, upah langsung, energi langsung, atau beban menganggur. |
| L2.E5.HPP_T | Beban pokok per tipe E5 (K-34): bahan + upah langsung + energi langsung + overhead tipe. **Tidak** termasuk amortisasi hak, pungutan regulator grosir, atau beban menganggur. |
| L2.E5.AMORT_HAK | Amortisasi hak per perjanjian (K-25): untuk hak frekuensi (saldo bulan lalu + penambahan bulan itu) ÷ sisa masa hak; nol untuk pungutan regulator. **Tidak** termasuk akresi liabilitas. |
| L2.E5.SALDO_LIAB_KONS | Liabilitas konsesi per perjanjian (K-25a): saldo bulan lalu + kewajiban baru + akresi − pembayaran tetap. **Tidak** termasuk utang bagi hasil (pungutan regulator). |
| L2.E5.BAGI_HASIL | Pungutan regulator atas pendapatan grosir per perjanjian (K-25b): pendapatan neto E5 semua kanal **sebelum** eliminasi (sesudah amortisasi insentif) × porsi dikaitkan (1) × persen. **Tidak** termasuk pendapatan E10; nol untuk hak frekuensi. |
| L2.E5.IF_PDPT_INTERNAL | Penjualan internal E5 (K-242): jumlah atas kanal dari pendapatan neto E5 kanal × porsi internal kanal itu. **Tidak** termasuk porsi internal E10 dan **bukan** biaya pasokan E10 (walaupun di masukan ini nilainya sama). |
| L2.E10.PEL_TAGIH | Pelanggan ditagih per paket × kanal (K-211 butir 4): pelanggan akhir bulan lalu − berhenti + pelanggan baru × porsi bulan ditagih; untuk mitra interkoneksi = jumlah mitra. **Bukan** pelanggan akhir. |
| L2.E10.PDPT_PAKAI | Pendapatan pemakaian berjenjang (K-213): pelanggan ditagih × jumlah atas jenjang (satuan di jenjang × tarif jenjang). **Tidak** termasuk harga paket tetap dan **tidak** dikurangi diskon. |
| L2.E10.PDPT_PERANGKAT | Pendapatan perangkat bundel (K-215): perangkat bundel diserahkan × harga perangkat hasil alokasi. **Bukan** perangkat ditagih dan **tidak** termasuk modem yang dipasang. |
| L2.E10.ASET_BUNDEL | Aset kontrak bundel (K-215): saldo bulan lalu + pendapatan perangkat − perangkat ditagih − realisasi (saldo bulan lalu ÷ umur pelanggan). **Tidak** termasuk aset komisi atau pendapatan belum ditagih. |
| L2.E10.TERIMA_MUKA | Kas prabayar diterima (K-220 butir 4): target − saldo bulan lalu + diakui + kedaluwarsa, paling kecil 0. **Bukan** pendapatan diakui. |
| L2.E10.SALDO_MUKA | Saldo prabayar E10 per paket × kanal (K-220 butir 5). **Tidak** termasuk pendapatan diterima di muka E5. |
| L2.E10.ASET_BELUM_TAGIH | Pendapatan belum ditagih (K-221): pendapatan pascabayar × hari belum ditagih ÷ hari kalender. **Tidak** termasuk aset kontrak bundel. |
| L2.E10.PDPT_NETO | Pendapatan neto E10 (K-216): kotor (paket tetap, pemakaian, perangkat, aktivasi, kedaluwarsa) − diskon − kredit SLA − realisasi bundel. **Tidak** dikurangi pungutan regulator atau eliminasi. |
| L2.E10.TAGIH | Tagihan terbit (K-222). **Tidak** termasuk kas prabayar diterima (yang hanya masuk dasar PPN). |
| L2.E10.ASET_KOMISI | Aset biaya memperoleh kontrak (K-223): saldo bulan lalu + komisi dikapitalisasi − amortisasi. **Tidak** termasuk komisi perpanjangan. |
| L2.E10.PUNGUTAN | Pungutan regulator E10 per paket × kanal (K-224): pendapatan kotor × persen pungutan kanal. **Bukan** saldo utang pungutan dan **bukan** pungutan grosir E5. |
| L2.E10.HPP_PERANGKAT | Beban pokok perangkat bundel (K-228 butir 7): perangkat dijual × harga rata-rata. **Tidak** termasuk penyusutan perangkat dipasang atau beban garansi. |
| L2.E10.ASET_PERANGKAT | Nilai buku perangkat dipasang (K-228). **Tidak** termasuk persediaan perangkat. |
| L2.E10.BIAYA_PAKAI_O | Biaya per pemakaian per paket (K-229): jumlah empat jenis biaya (menit keluar interkoneksi, hak frekuensi, sewa situs, listrik situs). **Tidak** termasuk biaya dukungan, biaya pasokan, atau pungutan. |
| L2.E10.FAKTOR_SERAP | Faktor serap overhead tetap E10 (K-234): utilisasi penentu ÷ utilisasi normal, paling besar 1. **Tidak** terkait faktor serap E5. |
| L2.E10.IDLE | Beban kapasitas menganggur E10 (K-234, K-235). **Tidak** termasuk beban menganggur E5 atau provisi kontrak merugi. |
| L2.E10.OVH_PLAN | Overhead per paket (K-235): alokasi delapan pool + bagian mengikuti kegiatan pool 5 dan 7. **Tidak** termasuk biaya per pemakaian, dukungan, pungutan, atau garansi. |
| L2.E10.HPP_O | Beban pokok langsung per paket (K-237): biaya per pemakaian + dukungan + overhead + pungutan + garansi. **Tidak** termasuk perangkat bundel, biaya pasokan, amortisasi perangkat lunak, penyusutan perangkat, beban menganggur, atau provisi kontrak merugi. |

### O.2 Pos memo

Pos analisis berikut adalah memo atau subtotal ulang dan tidak masuk KUNCI.

**Memo di engine grosir dan menara (E5):**
- Okupansi per tipe, unit ditolak dan porsi ditolak, tarif neto per unit terjual, pendapatan per unit tersedia, margin per tipe, biaya per unit tersedia dan terjual (semua rasio bernilai nol bila penyebutnya nol).
- Bagian variabel beban pokok dan upah variabel per tipe.
- Kebutuhan operator dan jam orang tersedia (K-23a).
- Lalu lintas periode per perjanjian (K-25), penanda akhir masa konsesi, dan penambahan hak (sebagai langkah K-25).
- Semua cek engine: kapasitas, pembayaran di muka tidak melebihi pendapatan, uang jaminan tidak negatif, mutasi bahan, alokasi habis, jam orang, hak dan liabilitas konsesi habis di akhir masa, nilai tercatat hak dan konten tidak negatif, model konsesi, kanal konstruksi dan kompensasi, serta bunga dikapitalisasi.

**Memo di engine pelanggan (E10):**
- ARR = pelanggan akhir × harga paket setelah skenario × 12.
- ARR awal bulan = pelanggan akhir bulan lalu × harga paket bulan lalu × 12. Untuk Januari, harga paket bulan lalu dibaca dari saldo awal harga paket.
- ARR hilang karena berhenti = pelanggan berhenti × harga paket bulan lalu × 12.
- Ekspansi ARR = (pelanggan bulan lalu − berhenti) × (harga paket bulan itu − harga paket bulan lalu) × 12.
- Retensi pendapatan neto per paket = (ARR awal − ARR hilang + ekspansi) ÷ ARR awal; nol bila ARR awal nol.
- Laba kotor langsung per pelanggan; bagian variabel beban pokok dan overhead variabel per paket.
- Utilisasi per segmen, utilisasi penentu, dan segmen penentu (K-230); volume tertagih total.
- Susut jaringan dan persennya (K-229a). Pos ini tidak bermakna di paket ini karena volume jalur sewa (unit-bulan) dan volume pemakaian (GB dan menit) berbeda satuan.
- Kebutuhan orang tenaga teknologi (K-229b).
- Cek kapasitas segmen, cek kapitalisasi tidak melebihi biaya SDM, cek alokasi habis, dan cek mutasi perangkat.

**Memo di lapis khusus OPS-76:**
- Pelanggan tertagih per paket, pendapatan neto per pelanggan tertagih, pemakaian per pelanggan tertagih, dan tarif pemakaian rata-rata per satuan (semua rasio nol bila penyebutnya nol).
- Pendapatan neto kedua engine, beban pokok kedua engine, dan laba kotor. Ketiganya dihitung **sebelum** eliminasi internal (K-242), jadi pendapatan dan beban pokoknya lebih besar dari laporan sebesar penjualan internal; laba kotornya sama.
- Beban di luar beban pokok dari engine (beban penjualan engine E10).
- Baris penyajian FSLI:
  - pendapatan seluler prabayar, pascabayar dan fixed broadband, interkoneksi, kapasitas grosir, sewa menara, dan perangkat (sebelum eliminasi); komisi distributor (diskon paket prabayar);
  - pendapatan diterima di muka kontrak (E5) dan prabayar (E10);
  - piutang "pascabayar" (berisi jumlah piutang **semua** kanal, bukan hanya pascabayar), piutang interkoneksi (piutang kanal interkoneksi), piutang distributor (kas prabayar diterima × hari tempo distributor ÷ hari kalender; bukan piutang neraca), cadangan kerugian kredit; utang interkoneksi (berisi seluruh utang lain-lain lapis umum);
  - aset izin spektrum (saldo hak frekuensi), aset dalam pembangunan, aset tetap jaringan (nilai buku register), provisi pembongkaran (provisi umum), aset hak guna dan liabilitas sewa;
  - beban hak frekuensi, sewa situs, interkoneksi (bagian jenis biaya E10), beban listrik (listrik situs E10 + pool listrik E5), beban perawatan (pool pemeliharaan E10 + pool pemeliharaan alat dan bangunan E5), penyusutan dan amortisasi (pool penyusutan kedua engine + penyusutan perangkat + amortisasi hak), persediaan dan beban pokok perangkat, aset kontrak (E10 bundel + belum ditagih + aset kontrak E5), aset dan amortisasi komisi, beban pungutan regulator (E10 + pungutan grosir E5) dan utangnya.
- Cek porsi biaya bersama (= porsi E5 + porsi E10 − 1) dan cek kepemilikan kanal. Keduanya bernilai nol di masukan ini.

Hari tempo distributor hanya dipakai memo piutang distributor.
Input: L3.OPS76.HARI_TEMPO_DISTRIBUTOR.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai:
- E5: pendapatan kapasitas, pemakaian bahan, dan beban pokok operasi menurut buku besar (K-36).
- E10: pelanggan dan pendapatan menurut sistem billing; saldo diterima di muka, persediaan perangkat, amortisasi, dan aset komisi menurut buku besar; susut menurut meter; beban pokok menurut buku besar dan kartu biaya (K-236).
- Lapis khusus: pendapatan prabayar menurut buku besar, saldo pulsa aktif, beban interkoneksi menurut penyelesaian mitra, sewa situs menurut tagihan pemilik, biaya frekuensi dan pungutan menurut tagihan regulator, pendapatan sewa menara menurut faktur, dan piutang distributor menurut laporan distributor.

Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L2.E10.PEL_BILLING, L2.E10.PDPT_BILLING, L2.E10.SALDO_MUKA_GL, L2.E10.PERSEDIAAN_GL, L2.E10.AMORT_GL, L2.E10.ASET_KOMISI_GL, L2.E10.SUSUT_METER, L3.OPS76.PDPT_PRABAYAR_GL, L3.OPS76.SALDO_PULSA_AKTIF, L3.OPS76.BEBAN_IC_MITRA, L3.OPS76.SEWA_SITUS_FAKTUR, L3.OPS76.FREKUENSI_TAGIHAN, L3.OPS76.PUNGUTAN_TAGIHAN, L3.OPS76.FAKTUR_SEWA_MENARA, L3.OPS76.PIUTANG_DISTRIBUTOR_LAPORAN.
Saldo awal: L2.E10.SALDO_MUKA_GL, L2.E10.PERSEDIAAN_GL, L2.E10.ASET_KOMISI_GL, L3.OPS76.SALDO_PULSA_AKTIF, L3.OPS76.PIUTANG_DISTRIBUTOR_LAPORAN (kosong; tidak dipakai).

### O.3 Akun TB laba rugi

Bila kunci memuat baris `AKUN:<kunci akun>`, isi akun laba rugi mengikuti aturan berikut:
- Saldo akun laba rugi di TB adalah jumlah **kumulatif tahun berjalan** (Januari sampai bulan itu), bukan angka bulan itu. Pendapatan bertanda negatif (kredit). Beban serta akun potongan dan klaim bertanda positif (debit), kecuali `KAPITALISASI_BIAYA` dan `KAPITALISASI_BUNGA`, akun pengurang beban yang bertanda negatif (kredit).
- TB tidak memuat eliminasi internal (K-242). Bagian jalur sewa yang dipakai E10 tetap ada di akun penjualan E5, dan biaya pasokannya tetap ada di akun pasokan E10.
- Biaya dibukukan menurut sifatnya. Tidak ada akun beban pokok total; akun `HPP` hanya berisi suku cadang E5 yang dipakai. Biaya SDM dan penyusutan yang masuk pool atau upah langsung tetap berada di akun gaji, upah harian, dan penyusutan lapis umum. Beban kapasitas menganggur dicatat di akunnya sendiri, **di samping** akun sifat biayanya, tanpa akun lawan. Pemakaian suku cadang E5 (K-27) mengurangi akun persediaan bahan dan masuk akun `HPP` dengan nilai yang sama.
- Hubungan yang berlaku setiap akhir bulan: jumlah semua akun neraca = nol (akun saldo laba sudah memuat laba tahun berjalan); jumlah semua akun laba rugi, termasuk akun pajak = − laba bersih kumulatif sejak Januari (K-100) + saldo akun `IDLE`. `IDLE` (kedua engine) adalah satu-satunya akun reklasifikasi yang berisi di masukan ini; `K14_BEBAN_RD` bersifat sama tetapi nol. Penjualan internal tidak mengganggu hubungan ini karena pendapatan dan biaya pasokannya sama-sama dicatat bruto.

Isi akun (yang tidak disebut bernilai nol di masukan ini). Kolom engine menyebut engine yang mengisi akun itu.

| Akun | Engine | Isi |
|---|---|---|
| `PENJUALAN` | E5 | pendapatan kotor kapasitas kedua tipe (K-10), sebelum potongan, klaim, dan eliminasi |
| `POTONGAN` | E5 | potongan penyewa jangkar (K-11) + amortisasi insentif (K-17b) |
| `KLAIM` | E5 | klaim (K-12) |
| `K14_PDPT_LANGGANAN` | E10 | pendapatan paket tetap keempat paket (K-212) |
| `K14_PDPT_PEMAKAIAN` | E10 | pendapatan pemakaian (K-213) |
| `K14_PDPT_PERANGKAT` | E10 | pendapatan perangkat bundel (K-215) |
| `K14_PDPT_AKTIVASI` | E10 | pendapatan aktivasi (K-215) |
| `K14_PDPT_KEDALUWARSA` | E10 | pendapatan saldo prabayar kedaluwarsa (K-220) |
| `K14_POT_DISKON`, `K14_POT_SLA`, `K14_POT_BUNDEL` | E10 | diskon (termasuk marjin distributor), kredit SLA, dan realisasi aset kontrak bundel (K-214, K-215) |
| `ENERGI` | E5 | energi langsung, listrik dan genset (K-28) |
| `K5_OPS_LISTRIK`, `K5_OPS_AIR`, `K5_OPS_PEML_ALAT` | E5 | pool 4, 5, 6: bagian dasar + bagian mengikuti kegiatan (K-29, K-29a) |
| `K5_OPS_PEML_BANG`, `K5_OPS_KEBERSIHAN`, `K5_OPS_MUTU`, `K5_OPS_ASURANSI` | E5 | pool 7 sampai 10 |
| `K17_BEBAN_AMORT_HAK` | E5 | amortisasi hak frekuensi (K-25) |
| `K17_BEBAN_BAGI_HASIL` | E5 | pungutan regulator atas pendapatan grosir (K-25b) |
| `K17_BEBAN_AKRESI_LIAB` | E5 | akresi liabilitas konsesi (K-25a) |
| `HPP` | E5 | nilai pemakaian suku cadang situs kedua tipe pada harga rata-rata (K-24, K-27); debit. Sama dengan nilai pembelian suku cadang (K-26) dikurangi kenaikan saldo suku cadang. **Tidak** memuat upah, energi, overhead, beban menganggur, atau perangkat E10 (perangkat bundel ada di `K14_HPP_PERANGKAT`), jadi **bukan** beban pokok E5 atau beban pokok laporan (K-37, K-242) |
| `KAPITALISASI_BUNGA` | E5 | pengurang beban bunga: bunga pinjaman yang dikapitalisasi ke hak konsesi (K-25c); bertanda negatif (kredit) bila berisi, kumulatif sejak Januari. Nol di masukan ini, jadi `BUNGA_BANK` adalah seluruh bunga pinjaman |
| `JUAL_KHUSUS` | E5 | beban penjualan khusus (K-13) |
| `K14_HPP_PEMAKAIAN` | E10 | biaya per pemakaian, keempat jenis biaya (K-229) |
| `K14_HPP_DUKUNGAN` | E10 | biaya dukungan pelanggan (K-229) |
| `K14_HPP_PASOKAN` | E10 | biaya pasokan (K-229a), sebelum eliminasi |
| `K14_HPP_PERANGKAT`, `K14_PENY_PERANGKAT` | E10 | beban pokok perangkat bundel dan penyusutan perangkat dipasang (K-228) |
| `K14_AMORT_PL` | E10 | amortisasi perangkat lunak (K-229c) |
| `K14_HPP_PUNGUTAN`, `K14_BEBAN_GARANSI`, `K14_HPP_RUGI` | E10 | pungutan regulator E10, beban garansi, dan penambahan provisi kontrak merugi (K-224, K-229d) |
| `K14_OVH_PUSAT_DATA`, `K14_OVH_PEML_PLATFORM` | E10 | pool 5 dan 7: bagian dasar + bagian mengikuti kegiatan (K-231, K-232) |
| `K14_OVH_KEAMANAN`, `K14_OVH_ASURANSI` | E10 | pool 6 dan 8 |
| `K14_KOMISI_AMORT`, `K14_KOMISI_PERP` | E10 | amortisasi biaya memperoleh kontrak dan komisi perpanjangan (K-223) |
| `IDLE` | E5 + E10 | beban kapasitas menganggur E5 (K-31) + E10 (K-234) |
| `UPAH_HARIAN` | lapis umum (dari E5) | upah borongan slot menara (K-33, K-52) |
| `KAPITALISASI_BIAYA` | E10 | pengurang beban: biaya pengembangan yang dikapitalisasi ke perangkat lunak dalam pengembangan, semua fase (K-229b butir 5); bertanda negatif (kredit), kumulatif sejak Januari, tanpa saldo pembuka. **Tidak** termasuk komisi yang dikapitalisasi (K-223). Nol di masukan ini |
| `GAJI_POKOK`, `THR`, `BONUS`, `BPJS_KES`, `BPJS_JHT`, `BPJS_JKK`, `BPJS_JKM`, `BPJS_JP` | lapis umum | komponen biaya SDM kelima kelompok (K-51, K-53 sampai K-55), termasuk bagian yang dipikul engine |
| `IMBALAN` | lapis umum | beban imbalan kerja (K-57) |
| `PROMOSI` | lapis umum | promosi (K-42) |
| `CKPN_BEBAN` | lapis umum | beban kerugian piutang (K-90) |
| `GA_...` (14 akun) | lapis umum | beban umum tunai per pos (K-45) |
| `JASA_MANAJEMEN` | lapis umum | alokasi biaya bersama dari entitas lain (K-45) |
| `AMORT_PREPAID` | lapis umum | amortisasi biaya dibayar di muka (K-65) |
| `PENY` | lapis umum | penyusutan semua aset tetap register, semua tujuan (K-62) |
| `PENY_ROU` | lapis umum | penyusutan aset hak guna (K-64) |
| `BUNGA_BANK`, `BUNGA_SEWA`, `PDPT_BUNGA` | lapis umum | bunga pinjaman, bunga sewa, dan pendapatan bunga (K-64, K-70, K-100) |
| `LABA_JUAL_ASET` | lapis umum | laba (rugi) pelepasan aset register (K-63) |
| `LAIN_LAIN` | lapis umum + E5 | input lain-lain lapis umum + uang jaminan E5 dipotong (K-19, K-100) |
| `PROVISI_BEBAN` | lapis umum | beban provisi umum (K-67) |
| `PAJAK_KINI`, `PAJAK_TANGGUHAN` | lapis umum | beban pajak kini dan pajak tangguhan (K-83, K-85) |

Akun berikut bernilai nol di masukan ini: `KIRIM`, `KOMISI`, `LISTING`, `VARIANS`, `PPH_FINAL`, `SELISIH_KURS`, `DERIVATIF_LR`, `K5_PDPT_LAYANAN`, `K14_PDPT_KOMPENSASI`, `K14_PDPT_LISENSI`, `K14_PDPT_PEMELIHARAAN`, `K14_BEBAN_RD`, `KAPITALISASI_BIAYA`, `KAPITALISASI_BUNGA`, `K14_HPP_KARTU`, akun konsesi dan konten lain berawalan `K17_`, serta `K22_HPP_SEWA_SITUS` dan `K22_HPP_FREKUENSI` (hanya diisi pembanding aktual; sewa situs dan frekuensi model ada di `K14_HPP_PEMAKAIAN`).

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`). Lingkup `E5` dan `E10` mengisi dimensi engine itu; isinya menggantikan daftar di catatan baris DIMENSI lapis khusus.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kanal `c` | L1, E5, E10 | `penjualan prabayar lewat distributor`, `langganan pascabayar`, `layanan fixed broadband`, `interkoneksi dan roaming`, `grosir dan korporasi kapasitas`, `penyewa menara dan serat` (urutan ini) | kanal lapis umum dan kedua engine (K-240) |
| tipe unit `t` | E5 | `jalur sewa dan hak guna` (`L2.E5.BASIS_UPAH=BULANAN`), `slot menara dan serat` (`L2.E5.BASIS_UPAH=BORONG`); nama keduanya dirujuk lapis khusus, wajib persis | K-10, K-20, K-33 |
| layanan `q` | E5 | `layanan tambahan tidak dipakai` | blok tidak hidup (K-15) |
| bahan `m` | E5 | `suku cadang situs` | K-24 sampai K-27 |
| energi `j` | E5 | `listrik situs menara`, `bahan bakar genset` | K-28 |
| perjanjian `o` | E5 | `hak penggunaan frekuensi`, `pungutan regulator pendapatan grosir`; dirujuk lapis khusus, wajib persis | K-25 sampai K-25b |
| judul `w` | E5 | `judul tidak dipakai` | blok tidak hidup (K-28a) |
| pool `g` | E5 | `upah tidak langsung situs`, `gaji staf situs`, `penyusutan menara dan serat`, `listrik situs`, `air situs`, `pemeliharaan alat situs`, `pemeliharaan bangunan situs`, `kebersihan dan keamanan situs`, `mutu dan keselamatan situs`, `asuransi situs` | sepuluh pool K-29, **berurutan** |
| paket `o` | E10 | `paket seluler prabayar`, `paket seluler pascabayar`, `paket fixed broadband`, `mitra interkoneksi dan roaming`; dirujuk lapis khusus, wajib persis | K-210 |
| jenjang `t` | E10 | `jenjang dasar`, `jenjang tambahan` | K-213 |
| perangkat `v` | E10 | `perangkat genggam bundel`, `modem dan router pelanggan` | K-215, K-228 |
| segmen `w` | E10 | `jaringan akses seluler`, `jaringan akses tetap` | K-230 |
| jenis biaya `y` | E10 | `interkoneksi menit keluar`, `hak penggunaan frekuensi`, `sewa situs pihak lain`, `listrik situs` (dirujuk lapis khusus, wajib persis) | K-229 |
| fase `h` | E10 | `fase teknologi tidak dipakai` | K-229b |
| pool `g` | E10 | `biaya SDM operasi jaringan`, `upah tidak langsung jaringan`, `gaji staf jaringan`, `penyusutan fasilitas jaringan`, `pusat data dan kolokasi`, `keamanan jaringan`, `pemeliharaan jaringan dan platform`, `asuransi jaringan` | delapan pool K-231, **berurutan** |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | lima aset; atribut `L1.11.TUJUAN` = PABRIK untuk serat optik dan transmisi, perangkat jaringan inti dan radio, dan perangkat radio baru; JUAL untuk kendaraan operasional; UMUM untuk peralatan kantor | K-60 sampai K-63 |
| sewa `l` | L1 | `lahan situs sewa`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E5.UNIT_TIPE, L2.E5.KANAL, L2.E5.LAYANAN, L2.E5.BAHAN, L2.E5.JENIS_ENERGI, L2.E5.POOL, L2.E5.KONSESI, L2.E5.JUDUL, L2.E10.PAKET, L2.E10.KANAL, L2.E10.JENJANG, L2.E10.PERANGKAT, L2.E10.SEGMEN, L2.E10.JENIS_BIAYA, L2.E10.FASE, L2.E10.POOL (diisi lewat `anggota.csv` lingkup engine); L3.OPS76.UNIT_TIPE_E5, L3.OPS76.KANAL_E5, L3.OPS76.LAYANAN_E5, L3.OPS76.BAHAN_E5, L3.OPS76.ENERGI_E5, L3.OPS76.KONSESI_E5, L3.OPS76.JUDUL_E5, L3.OPS76.POOL_E5, L3.OPS76.PAKET_E10, L3.OPS76.KANAL_E10, L3.OPS76.JENJANG_E10, L3.OPS76.PERANGKAT_E10, L3.OPS76.SEGMEN_E10, L3.OPS76.JENIS_BIAYA_E10, L3.OPS76.FASE_E10, L3.OPS76.POOL_E10 (catatannya diganti `anggota.csv`).

Hal yang berlaku untuk tabel di atas:
- Huruf `o`, `t`, `w`, dan `g` dipakai kedua engine dengan arti berbeda (perjanjian lawan paket, tipe unit lawan jenjang, judul lawan segmen, pool situs lawan pool jaringan). Lingkup anggota memisahkannya. Nama `hak penggunaan frekuensi` dipakai dua kali: sebagai perjanjian E5 (aset takberwujud, K-25) dan sebagai jenis biaya E10 (biaya pemakaian pita, K-229); keduanya pos berbeda.
- Porsi variabel pool diisi menurut nama pool. Nama pool dengan kata serupa ("upah tidak langsung ...") di kedua engine adalah pool yang berbeda.
- Model konsesi ditulis di `isian.csv` lewat `L3.OPS76.MODE_KONSESI_E5` = `ASET_TAKBERWUJUD` untuk hak frekuensi, periode `*`. Basis upah ditulis dua kali dengan isi sama: atribut anggota tipe dan isian `L3.OPS76.BASIS_UPAH_E5`.
- Isian berdimensi `o,c` E10 hanya bermakna pada pasangan paket dan kanal yang sesuai (B.2). Isian berdimensi `t,c` E5 hanya bermakna pada jalur sewa × grosir dan slot menara × penyewa menara.
- Isian yang diuji **kosong** oleh rumus (sisa bulan dan sisa lalu lintas konsesi, K-25; batas atas jenjang, K-213; sisa penayangan dan nilai terpulihkan konten, K-28a) harus dibiarkan tidak diisi bila tidak berlaku. Mengisinya dengan 0 mengubah hitungan; misalnya batas atas jenjang tambahan yang diisi 0 membuat pemakaian di atas kuota tidak bertarif.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol). Pada masukan ini tidak ada yang bernilai nol kecuali rasio memo dengan penyebut nol; contoh penjaga yang relevan:
- putaran per tipe bila hari jual nol (K-20);
- pemakaian pita, situs, dan listrik per pelanggan bila pelanggan ditagih paket nol (K-229; tidak terjadi, porsi paket yang kosong sudah membuat biayanya nol);
- harga rata-rata bahan dan perangkat bila stok dan pembelian nol (K-27, K-228; tidak terjadi);
- terjual pro rata dan okupansi bila permintaan atau kapasitas nol (K-21), alokasi pool bila jumlah basis nol (K-32, K-235), bagian pool mengikuti kegiatan bila jumlah basis nol (K-29a, K-232), utilisasi segmen bila kapasitas kosong (K-230), sisa bulan dan sisa lalu lintas konsesi bila kosong (K-25);
- rasio memo E5, E10, dan lapis khusus (mis. retensi pendapatan neto, margin per tipe, pendapatan per pelanggan tertagih).

Pembagi yang **tidak dijaga** (registry per 20 Des 2026; bila nol, mesin memberi galat yang merambat ke laporan). Pada masukan ini semuanya tidak nol, dan perhitungan tangan memakainya apa adanya:
- E5:
  - okupansi normal (K-31);
  - jumlah jam orang semua tipe (K-33);
  - masa pembayaran di muka pada bulan ada penerimaan (K-18) dan masa insentif pada bulan ada pembayaran (K-17b);
  - sisa masa hak frekuensi (K-25, bila diisi).
- E10:
  - umur pelanggan di **setiap** paket, termasuk mitra interkoneksi (K-215, K-223);
  - harga jual berdiri sendiri perangkat + layanan berulang untuk setiap paket dan jenis perangkat (K-215);
  - sisa umur setiap jenis perangkat dipasang (K-228), termasuk perangkat genggam yang nilai bukunya nol;
  - umur manfaat perangkat lunak (K-229c);
  - jam operasi + jumlah jam fase (K-229b);
  - utilisasi kapasitas normal E10 (K-234).
- Lapis umum dan lapis khusus: hari kalender (dari `periode.csv`).
