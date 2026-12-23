## O. Pos rincian, akun TB laba rugi, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L2.E5.KAP_BULAN | Kapasitas per tipe unit (K-20): unit tersedia × hari jual × putaran; untuk paket lisensi sama dengan paket tersedia. **Tidak** dibatasi permintaan dan **tidak** dikurangi minimum kontrak. |
| L2.E5.TAGIH | Unit-waktu ditagih per tipe × kanal (K-22): yang lebih besar antara terjual dan minimum kontrak. **Tidak** dipakai untuk jam, energi, pool, okupansi, atau unit terjual lapis umum (semuanya memakai terjual). |
| L2.E5.PDPT_NETO | Pendapatan neto per tipe × kanal (K-14): kotor − potongan − klaim, **termasuk** bagian lisensi yang dipasok ke platform. **Tidak** dikurangi eliminasi internal, pembayaran di muka yang diperhitungkan, atau royalti. |
| L2.E5.DIAKUI_MUKA | Pembayaran di muka yang diperhitungkan per kanal (K-18): jumlah cicilan penerimaan sejak Januari 2027 yang masanya masih berjalan, termasuk penerimaan bulan itu. **Tidak** termasuk cicilan atas saldo pembuka dan **tidak** dibatasi pendapatan kanal. |
| L2.E5.SALDO_MUKA | Pendapatan diterima di muka E5 per kanal (K-18): saldo bulan lalu + penerimaan − yang diperhitungkan; saldo pembuka tetap terbawa. **Tidak** termasuk uang jaminan atau saldo prabayar E10. |
| L2.E5.ASET_KONTRAK | Aset kontrak E5 per kanal (K-19a): pendapatan neto semua tipe kanal itu × hari belum bernota ÷ hari kalender, tanpa PPN. **Tidak** mengurangi piutang dan **tidak** termasuk pendapatan belum ditagih E10. |
| L2.E5.OKUPANSI_TOTAL | Jumlah terjual semua tipe ÷ jumlah kapasitas semua tipe (K-21), detik dan paket dijumlah lurus. Memakai terjual, **bukan** ditagih. |
| L2.E5.FAKTOR_SERAP | Faktor serap biaya tetap E5 (K-31): okupansi total ÷ okupansi normal, paling besar 1. **Tidak** terkait faktor serap E10. |
| L2.E5.IDLE | Beban kapasitas menganggur E5 (K-31, K-32): bagian tetap pool E5 yang tidak terserap ditambah pool tanpa basis. **Tidak** termasuk beban menganggur E10. |
| L2.E5.OVH_T | Overhead per tipe E5 (K-32): alokasi (variabel + tetap terserap) sepuluh pool + bagian mengikuti kegiatan pool 4–6. **Tidak** termasuk upah langsung, energi langsung, atau beban menganggur. |
| L2.E5.HPP_T | Beban pokok per tipe E5 (K-34): bahan (nol) + upah langsung + energi langsung + overhead tipe. **Tidak** termasuk amortisasi hak, royalti dan bagi hasil, konten, atau beban menganggur. |
| L2.E5.AMORT_HAK | Amortisasi hak per perjanjian (K-25): untuk hak frekuensi (saldo bulan lalu + penambahan bulan itu) ÷ sisa masa izin; nol untuk royalti dan bagi hasil. **Tidak** termasuk akresi liabilitas atau amortisasi konten. |
| L2.E5.SALDO_HAK | Saldo hak per perjanjian (K-25): saldo bulan lalu + penambahan (kewajiban konsesi) − amortisasi. **Tidak** dikurangi pembayaran konsesi (pembayaran mengurangi liabilitas, K-25a). |
| L2.E5.SALDO_LIAB_KONS | Liabilitas konsesi per perjanjian (K-25a): saldo bulan lalu + kewajiban baru + akresi − pembayaran tetap. **Tidak** termasuk utang bagi hasil. |
| L2.E5.BAGI_HASIL | Royalti atau bagi hasil per perjanjian (K-25b): pendapatan neto E5 semua kanal **sebelum** eliminasi × porsi dikaitkan (1) × persen. **Tidak** termasuk pendapatan E10; nol untuk hak frekuensi. |
| L2.E5.AMORT_KONTEN | Amortisasi konten per judul (K-28a): (saldo bulan lalu + kapitalisasi bulan itu) × min(1; penayangan ÷ sisa penayangan); nol bila sisa penayangan kosong. **Tidak** termasuk penurunan nilai. |
| L2.E5.PENURUNAN_KONTEN | Penurunan nilai konten per judul (K-28b), hanya pada bulan nilai terpulihkan diisi: yang lebih besar antara 0 dan (saldo sesudah amortisasi − nilai terpulihkan). **Tidak** termasuk amortisasi bulan itu. |
| L2.E5.SALDO_KONTEN | Saldo pustaka konten per judul (K-28a): saldo bulan lalu + kapitalisasi − amortisasi − penurunan nilai. **Tidak** termasuk hak frekuensi. |
| L2.E5.IF_PDPT_INTERNAL | Penjualan internal E5 (K-242): jumlah atas kanal dari pendapatan neto E5 × porsi internal kanal itu. **Tidak** termasuk porsi internal E10 dan **bukan** biaya pasokan E10 (walaupun di masukan ini nilainya sama). |
| L2.E10.PEL_TAGIH | Pelanggan ditagih per paket × kanal (K-211 butir 4): pelanggan akhir bulan lalu − berhenti + pelanggan baru × porsi bulan ditagih. **Bukan** pelanggan akhir. |
| L2.E10.PDPT_PERANGKAT | Pendapatan perangkat bundel (K-215): perangkat bundel diserahkan × harga perangkat hasil alokasi. **Bukan** perangkat ditagih dan **tidak** termasuk perangkat dipasang. |
| L2.E10.ASET_BUNDEL | Aset kontrak bundel (K-215): saldo bulan lalu + pendapatan perangkat − perangkat ditagih − realisasi (saldo bulan lalu ÷ umur pelanggan). **Tidak** termasuk aset komisi atau pendapatan belum ditagih. |
| L2.E10.SALDO_AKTIVASI | Aktivasi ditangguhkan (K-215): saldo bulan lalu + aktivasi ditagih − pendapatan aktivasi (saldo bulan lalu ÷ umur pelanggan). **Tidak** termasuk saldo prabayar. |
| L2.E10.TERIMA_MUKA | Kas prabayar diterima (K-220 butir 4): target − saldo bulan lalu + diakui + kedaluwarsa, paling kecil 0. **Bukan** pendapatan diakui. |
| L2.E10.SALDO_MUKA | Saldo prabayar E10 per paket × kanal (K-220 butir 5). **Tidak** termasuk pendapatan diterima di muka E5. |
| L2.E10.ASET_BELUM_TAGIH | Pendapatan belum ditagih (K-221): pendapatan pascabayar × hari belum ditagih ÷ hari kalender. **Tidak** termasuk aset kontrak bundel. |
| L2.E10.PDPT_NETO | Pendapatan neto E10 (K-216): kotor (paket tetap, pemakaian, perangkat, aktivasi, kedaluwarsa) − diskon − kredit SLA − realisasi bundel. **Tidak** dikurangi pungutan regulator atau eliminasi. |
| L2.E10.TAGIH | Tagihan terbit (K-222). **Tidak** termasuk kas prabayar diterima (yang hanya masuk dasar PPN). |
| L2.E10.ASET_KOMISI | Aset biaya memperoleh kontrak (K-223): saldo bulan lalu + komisi dikapitalisasi − amortisasi. **Tidak** termasuk komisi perpanjangan. |
| L2.E10.PUNGUTAN | Pungutan regulator per paket × kanal (K-224): pendapatan kotor × persen pungutan kanal. **Bukan** saldo utang pungutan. |
| L2.E10.HPP_PERANGKAT | Beban pokok perangkat bundel (K-228 butir 7): perangkat dijual × harga rata-rata. **Tidak** termasuk penyusutan perangkat dipasang atau beban garansi. |
| L2.E10.SALDO_PERANGKAT | Persediaan perangkat akhir bulan (K-228 butir 8). **Tidak** termasuk nilai buku perangkat dipasang. |
| L2.E10.ASET_PERANGKAT | Nilai buku perangkat dipasang (K-228). **Tidak** termasuk persediaan perangkat. |
| L2.E10.BIAYA_PAKAI_O | Sewa transponder per paket (K-229): transponder disewa × porsi paket × sewa per transponder. **Tidak** termasuk biaya dukungan dan **tidak** bergantung pada jumlah pelanggan. |
| L2.E10.SALDO_GARANSI | Provisi garansi (K-229d): saldo bulan lalu + beban garansi − klaim diselesaikan. **Tidak** termasuk provisi kontrak merugi. |
| L2.E10.FAKTOR_SERAP | Faktor serap overhead tetap E10 (K-234): utilisasi penentu ÷ utilisasi normal, paling besar 1. **Tidak** terkait faktor serap E5. |
| L2.E10.IDLE | Beban kapasitas menganggur E10 (K-234, K-235). **Tidak** termasuk beban menganggur E5 atau provisi kontrak merugi. |
| L2.E10.OVH_PLAN | Overhead per paket (K-235): alokasi delapan pool + bagian mengikuti kegiatan pool 5 dan 7. **Tidak** termasuk sewa transponder, dukungan, pungutan, atau garansi. |
| L2.E10.HPP_O | Beban pokok langsung per paket (K-237): sewa transponder + dukungan + overhead + pungutan + garansi. **Tidak** termasuk perangkat bundel, biaya pasokan, amortisasi perangkat lunak, penyusutan perangkat, beban menganggur, atau provisi kontrak merugi. |

### O.2 Pos memo

Pos analisis berikut adalah memo atau subtotal ulang dan tidak masuk KUNCI.

**Memo di engine stasiun (E5):**
- Okupansi per tipe, unit ditolak dan porsi ditolak, tarif neto per unit terjual, pendapatan per unit tersedia, margin per tipe, biaya per unit tersedia dan terjual (semua rasio bernilai nol bila penyebutnya nol).
- Bagian variabel beban pokok dan upah variabel per tipe.
- Kebutuhan operator dan jam orang tersedia (K-23a).
- Lalu lintas periode per perjanjian (K-25), penanda akhir masa konsesi, dan penambahan hak (sebagai langkah K-25).
- Semua cek engine: kapasitas, pembayaran di muka tidak melebihi pendapatan, uang jaminan tidak negatif, mutasi bahan, alokasi habis, hak dan liabilitas konsesi habis di akhir masa, nilai tercatat hak dan konten tidak negatif, model konsesi, kanal konstruksi dan kompensasi, serta bunga dikapitalisasi.

**Memo di engine platform (E10):**
- ARR = pelanggan akhir × harga paket setelah skenario × 12.
- ARR awal bulan = pelanggan akhir bulan lalu × harga paket bulan lalu × 12. Untuk Januari, harga paket bulan lalu dibaca dari saldo awal harga paket.
- ARR hilang karena berhenti = pelanggan berhenti × harga paket bulan lalu × 12.
- Ekspansi ARR = (pelanggan bulan lalu − berhenti) × (harga paket bulan itu − harga paket bulan lalu) × 12.
- Retensi pendapatan neto per paket = (ARR awal − ARR hilang + ekspansi) ÷ ARR awal; nol bila ARR awal nol.
- Laba kotor langsung per pelanggan; bagian variabel beban pokok dan overhead variabel per paket.
- Utilisasi dan segmen penentu (K-230); volume tertagih total.
- Susut jaringan dan persennya (K-229a). Pos ini tidak bermakna di paket ini karena volume paket lisensi dan volume film pay-per-view berbeda satuan.
- Kebutuhan orang tenaga teknologi (K-229b).
- Cek kapasitas segmen, cek kapitalisasi tidak melebihi biaya SDM, cek alokasi habis, dan cek mutasi perangkat.

**Memo di lapis khusus OPS-69:**
- Pendapatan neto kedua engine, beban pokok kedua engine, dan laba kotor. Ketiganya dihitung **sebelum** eliminasi internal (K-242), jadi berbeda dari pendapatan bersih dan beban pokok laporan; laba kotornya sama.
- Beban akuisisi pelanggan di luar beban pokok (beban penjualan engine E10) dan biaya akuisisi per pelanggan baru (komisi dikapitalisasi ÷ pelanggan baru; nol bila pelanggan baru nol).
- Porsi detik iklan terjual terhadap tersedia; porsi permintaan iklan ditolak (berlabel "tayang sesuai order", K-21); tingkat berhenti per paket.
- Biaya konten baru, porsi nilai tercatat konten yang diamortisasi bulan itu, dan biaya transmisi per jam siar (beban transmisi ÷ jam siar; nol bila jam siar nol).
- Baris penyajian FSLI:
  - pendapatan iklan, potongan agensi, pendapatan langganan, dan pendapatan lisensi (sebelum eliminasi);
  - piutang agensi, piutang pelanggan, dan piutang lisensi (salinan piutang lapis umum per kanal);
  - pendapatan diterima di muka iklan, langganan, dan lisensi;
  - aset konten dalam proses (judul dengan sisa penayangan kosong) dan siap tayang;
  - uang muka hak siar (salinan uang muka pemasok lapis umum), utang usaha hak siar dan utang pajak lain (keduanya salinan utang lain-lain lapis umum);
  - amortisasi dan penurunan nilai konten, royalti dan bagi hasil, utang royalti, dan beban hak frekuensi;
  - beban transmisi (biaya sewa transponder E10 + pool listrik, pemeliharaan peralatan, dan pemeliharaan bangunan E5) dan penyusutan peralatan siaran (pool penyusutan kedua engine + penyusutan perangkat dipasang);
  - provisi denda dan sengketa (salinan provisi umum lapis umum).
- Cek porsi biaya bersama (= porsi E5 + porsi E10 − 1) dan cek kepemilikan kanal. Keduanya bernilai nol di masukan ini.

Jam siar menurut rencana hanya dipakai memo biaya transmisi per jam.
Input: L3.OPS69.JAM_SIAR.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai:
- E5: pendapatan kapasitas, pemakaian bahan, dan beban pokok operasi menurut buku besar (K-36).
- E10: pelanggan dan pendapatan menurut sistem billing; saldo diterima di muka, persediaan perangkat, amortisasi, dan aset komisi menurut buku besar; susut menurut meter; beban pokok menurut buku besar dan kartu biaya (K-236).
- Lapis khusus: pendapatan iklan menurut faktur, detik tayang menurut pemantauan, pendapatan langganan menurut billing dan bank, aset konten menurut kontrak, royalti menurut tagihan, beban transmisi menurut tagihan penyedia, dan jam siar menurut log.

Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L2.E10.PEL_BILLING, L2.E10.PDPT_BILLING, L2.E10.SALDO_MUKA_GL, L2.E10.PERSEDIAAN_GL, L2.E10.AMORT_GL, L2.E10.ASET_KOMISI_GL, L2.E10.SUSUT_METER, L3.OPS69.PDPT_IKLAN_FAKTUR, L3.OPS69.DETIK_PEMANTAUAN, L3.OPS69.PDPT_LANGGANAN_BANK, L3.OPS69.ASET_KONTEN_KONTRAK, L3.OPS69.ROYALTI_TAGIHAN, L3.OPS69.TRANSMISI_TAGIHAN, L3.OPS69.JAM_SIAR_LOG.
Saldo awal: L2.E10.SALDO_MUKA_GL, L2.E10.PERSEDIAAN_GL, L2.E10.ASET_KOMISI_GL, L3.OPS69.ASET_KONTEN_KONTRAK (kosong; tidak dipakai).

### O.3 Akun TB laba rugi

Bila kunci memuat baris `AKUN:<kunci akun>`, isi akun laba rugi mengikuti aturan berikut:
- Saldo akun laba rugi di TB adalah jumlah **kumulatif tahun berjalan** (Januari sampai bulan itu), bukan angka bulan itu. Pendapatan bertanda negatif (kredit). Beban serta akun potongan dan klaim bertanda positif (debit), kecuali `KAPITALISASI_BIAYA` dan `KAPITALISASI_BUNGA`, akun pengurang beban yang bertanda negatif (kredit).
- TB tidak memuat eliminasi internal (K-242). Bagian lisensi yang dijual ke platform tetap ada di akun penjualan E5, dan biaya pasokannya tetap ada di akun pasokan E10.
- Biaya dibukukan menurut sifatnya. Tidak ada akun beban pokok total: akun `HPP` hanya memuat pemakaian bahan E5. Biaya SDM dan penyusutan yang masuk pool atau upah langsung tetap berada di akun gaji dan penyusutan lapis umum. Beban kapasitas menganggur dicatat di akunnya sendiri, **di samping** akun sifat biayanya. Akun `IDLE` itu belum punya akun lawan, jadi jumlah semua akun laba rugi TB **tanpa** `IDLE` = − laba bersih kumulatif. `K14_BEBAN_RD` bersifat sama bila fase riset hidup; di masukan ini nol.
- Jumlah semua akun neraca TB = nol.

Isi akun (yang tidak disebut bernilai nol di masukan ini):

| Akun | Isi |
|---|---|
| `PENJUALAN` | pendapatan kotor kapasitas E5 kedua tipe (K-10), sebelum potongan, klaim, dan eliminasi |
| `POTONGAN` | potongan E5 (K-11); amortisasi insentif E5 (nol) |
| `KLAIM` | klaim E5 (K-12) |
| `K14_PDPT_LANGGANAN` | pendapatan paket tetap E10 (K-212) |
| `K14_PDPT_PEMAKAIAN` | pendapatan pemakaian E10 (K-213) |
| `K14_PDPT_PERANGKAT` | pendapatan perangkat bundel E10 (K-215) |
| `K14_PDPT_AKTIVASI` | pendapatan aktivasi E10 (K-215) |
| `K14_PDPT_KEDALUWARSA` | pendapatan saldo prabayar kedaluwarsa E10 (K-220) |
| `K14_POT_DISKON`, `K14_POT_SLA`, `K14_POT_BUNDEL` | diskon, kredit SLA, dan realisasi aset kontrak bundel E10 (K-214, K-215) |
| `ENERGI` | energi langsung E5 (K-28) |
| `K5_OPS_LISTRIK`, `K5_OPS_AIR`, `K5_OPS_PEML_ALAT` | pool 4, 5, 6 E5: bagian dasar + bagian mengikuti kegiatan (K-29, K-29a) |
| `K5_OPS_PEML_BANG`, `K5_OPS_KEBERSIHAN`, `K5_OPS_MUTU`, `K5_OPS_ASURANSI` | pool 7 sampai 10 E5 |
| `K17_BEBAN_AMORT_HAK` | amortisasi hak frekuensi (K-25) |
| `K17_BEBAN_BAGI_HASIL` | royalti musik + bagi hasil pemilik hak (K-25b) |
| `K17_BEBAN_AKRESI_LIAB` | akresi liabilitas konsesi (K-25a) |
| `K17_BEBAN_AMORT_KONTEN`, `K17_BEBAN_TURUN_KONTEN` | amortisasi dan penurunan nilai konten (K-28a, K-28b) |
| `K14_HPP_PEMAKAIAN` | biaya sewa transponder E10 (K-229) |
| `K14_HPP_DUKUNGAN` | biaya dukungan pelanggan E10 (K-229) |
| `K14_HPP_PASOKAN` | biaya pasokan E10 (K-229a), sebelum eliminasi |
| `K14_HPP_PERANGKAT`, `K14_PENY_PERANGKAT` | beban pokok perangkat bundel dan penyusutan perangkat dipasang (K-228) |
| `K14_AMORT_PL` | amortisasi perangkat lunak (K-229c) |
| `K14_HPP_PUNGUTAN`, `K14_BEBAN_GARANSI`, `K14_HPP_RUGI` | pungutan regulator, beban garansi, dan penambahan provisi kontrak merugi (K-224, K-229d) |
| `K14_OVH_PUSAT_DATA`, `K14_OVH_PEML_PLATFORM` | pool 5 dan 7 E10: bagian dasar + bagian mengikuti kegiatan (K-231, K-232) |
| `K14_OVH_KEAMANAN`, `K14_OVH_ASURANSI` | pool 6 dan 8 E10 |
| `K14_KOMISI_AMORT`, `K14_KOMISI_PERP` | amortisasi biaya memperoleh kontrak dan komisi perpanjangan E10 (K-223) |
| `IDLE` | beban kapasitas menganggur E5 (K-31) + E10 (K-234) |
| `JUAL_KHUSUS` | beban penjualan khusus E5 (K-13) |
| `KAPITALISASI_BIAYA` | pengurang beban: biaya pengembangan yang dikapitalisasi ke perangkat lunak dalam pengembangan, semua fase (K-229b butir 5); bertanda negatif (kredit), kumulatif sejak Januari, tanpa saldo pembuka. **Tidak** termasuk komisi yang dikapitalisasi (K-223) atau kapitalisasi konten E5 (K-28a). Nol di masukan ini |
| `HPP` | pemakaian bahan E5 = pemakaian × harga rata-rata, untuk semua tipe (per unit-waktu) dan semua lini layanan (K-24); debit, kumulatif sejak Januari. **Tidak** termasuk upah, energi, atau overhead E5, yang tetap di akun menurut sifat, dan tidak termasuk beban pokok E10. Nol di masukan ini |
| `KAPITALISASI_BUNGA` | pengurang beban bunga: bunga pinjaman yang dikapitalisasi ke hak konsesi, semua perjanjian (K-25c); bertanda negatif (kredit), kumulatif sejak Januari, tanpa saldo pembuka. Nol di masukan ini |
| `GAJI_POKOK`, `THR`, `BONUS`, `BPJS_KES`, `BPJS_JHT`, `BPJS_JKK`, `BPJS_JKM`, `BPJS_JP` | komponen biaya SDM kelima kelompok (K-51, K-53 sampai K-55), termasuk bagian yang dipikul engine |
| `IMBALAN` | beban imbalan kerja (K-57) |
| `PROMOSI` | promosi (K-42) |
| `CKPN_BEBAN` | beban kerugian piutang (K-90) |
| `GA_...` (14 akun) | beban umum tunai per pos (K-45) |
| `JASA_MANAJEMEN` | alokasi biaya bersama dari entitas lain (K-45) |
| `AMORT_PREPAID` | amortisasi biaya dibayar di muka (K-65) |
| `PENY` | penyusutan semua aset tetap register, semua tujuan (K-62) |
| `PENY_ROU` | penyusutan aset hak guna (K-64) |
| `BUNGA_BANK`, `BUNGA_SEWA`, `PDPT_BUNGA` | bunga pinjaman, bunga sewa, dan pendapatan bunga (K-64, K-70, K-100); `BUNGA_BANK` bruto, sebelum dikurangi bunga yang dikapitalisasi |
| `LABA_JUAL_ASET` | laba (rugi) pelepasan aset register (K-63) |
| `LAIN_LAIN` | input lain-lain lapis umum + uang jaminan E5 dipotong (K-19, K-100) |
| `PROVISI_BEBAN` | beban provisi umum (K-67) |
| `PAJAK_KINI`, `PAJAK_TANGGUHAN` | beban pajak kini dan pajak tangguhan (K-83, K-85) |

Akun berikut bernilai nol di masukan ini: `KIRIM`, `KOMISI`, `LISTING`, `UPAH_HARIAN`, `VARIANS`, `HPP`, `PPH_FINAL`, `SELISIH_KURS`, `DERIVATIF_LR`, `K5_PDPT_LAYANAN`, `K14_PDPT_KOMPENSASI`, `K14_PDPT_LISENSI`, `K14_PDPT_PEMELIHARAAN`, `K14_BEBAN_RD`, `KAPITALISASI_BIAYA`, `KAPITALISASI_BUNGA`, `K14_HPP_KARTU`, akun konsesi lain berawalan `K17_`, dan `K22_HPP_TRANSMISI` (hanya diisi pembanding aktual).

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`). Lingkup `E5` dan `E10` mengisi dimensi engine itu; isinya menggantikan daftar di catatan baris DIMENSI lapis khusus.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kanal `c` | L1, E5, E10 | `agensi iklan dan sponsor`, `mitra lisensi dan distributor hak`, `langganan TV berbayar`, `langganan layanan streaming` (urutan ini) | kanal lapis umum dan kedua engine (K-240) |
| tipe unit `t` | E5 | `detik slot iklan`, `paket lisensi dan hak siar`; keduanya beratribut `L2.E5.BASIS_UPAH=BULANAN` | K-10, K-20, K-33 |
| layanan `q` | E5 | `layanan tambahan tidak dipakai` | blok tidak hidup (K-15) |
| bahan `m` | E5 | `perlengkapan siaran tidak dipakai` | blok tidak hidup (K-24) |
| energi `j` | E5 | `listrik pemancar` | K-28 |
| perjanjian `o` | E5 | `hak penggunaan frekuensi siaran`, `royalti hak cipta musik`, `bagi hasil pemilik hak lisensi`; nama hak frekuensi, royalti, dan bagi hasil dirujuk lapis khusus, wajib persis | K-25 sampai K-25b |
| judul `w` | E5 | `judul produksi sendiri`, `judul lisensi pihak ketiga` | K-28a |
| pool `g` | E5 | `upah tidak langsung siaran`, `gaji staf siaran`, `penyusutan peralatan siaran`, `listrik pemancar`, `air fasilitas siaran`, `pemeliharaan peralatan siaran`, `pemeliharaan bangunan studio`, `kebersihan dan keamanan studio`, `kepatuhan dan mutu siaran`, `asuransi siaran` | sepuluh pool K-29, **berurutan** |
| paket `o` | E10 | `paket TV berbayar`, `paket layanan streaming` | K-210 |
| jenjang `t` | E10 | `jenjang dasar` | K-213 |
| perangkat `v` | E10 | `perangkat penerima dan dekoder` | K-215, K-228 |
| segmen `w` | E10 | `platform siaran dan streaming` | K-230 |
| jenis biaya `y` | E10 | `sewa transponder dan menara` (dirujuk lapis khusus, wajib persis) | K-229 |
| fase `h` | E10 | `fase teknologi tidak dipakai` | K-229b |
| pool `g` | E10 | `biaya SDM operasi platform`, `upah tidak langsung platform`, `gaji staf platform`, `penyusutan fasilitas platform`, `pusat data dan distribusi digital`, `keamanan siber`, `pemeliharaan platform`, `asuransi platform` | delapan pool K-231, **berurutan** |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | lima aset; atribut `L1.11.TUJUAN` = PABRIK untuk menara dan pemancar, peralatan studio dan master control, dan peralatan siaran baru; JUAL untuk kendaraan operasional; UMUM untuk peralatan kantor | K-60 sampai K-63 |
| sewa `l` | L1 | `gedung studio sewa`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E5.UNIT_TIPE, L2.E5.KANAL, L2.E5.LAYANAN, L2.E5.BAHAN, L2.E5.JENIS_ENERGI, L2.E5.POOL, L2.E5.KONSESI, L2.E5.JUDUL, L2.E10.PAKET, L2.E10.KANAL, L2.E10.JENJANG, L2.E10.PERANGKAT, L2.E10.SEGMEN, L2.E10.JENIS_BIAYA, L2.E10.FASE, L2.E10.POOL (diisi lewat `anggota.csv` lingkup engine); L3.OPS69.UNIT_TIPE_E5, L3.OPS69.KANAL_E5, L3.OPS69.LAYANAN_E5, L3.OPS69.BAHAN_E5, L3.OPS69.ENERGI_E5, L3.OPS69.KONSESI_E5, L3.OPS69.JUDUL_E5, L3.OPS69.POOL_E5, L3.OPS69.PAKET_E10, L3.OPS69.KANAL_E10, L3.OPS69.JENJANG_E10, L3.OPS69.PERANGKAT_E10, L3.OPS69.SEGMEN_E10, L3.OPS69.JENIS_BIAYA_E10, L3.OPS69.FASE_E10, L3.OPS69.POOL_E10 (catatannya diganti `anggota.csv`).

Hal yang berlaku untuk tabel di atas:
- Huruf `o`, `t`, `w`, dan `g` dipakai kedua engine dengan arti berbeda (perjanjian lawan paket, tipe unit lawan jenjang, judul lawan segmen, pool siaran lawan pool platform). Lingkup anggota memisahkannya.
- Porsi variabel pool diisi menurut nama pool. Nama pool dengan kata serupa ("upah tidak langsung ...") di kedua engine adalah pool yang berbeda.
- Model konsesi ditulis di `isian.csv` lewat `L3.OPS69.MODE_KONSESI_E5` = `ASET_TAKBERWUJUD` untuk hak frekuensi, periode `*`.
- Isian berdimensi `o,c` E10 hanya bermakna pada pasangan paket dan kanal yang sesuai (B.2). Isian berdimensi `t,c` E5 hanya bermakna pada detik iklan × agensi dan paket lisensi × mitra lisensi.
- Isian yang diuji **kosong** oleh rumus (sisa penayangan dan nilai terpulihkan konten, K-28a, K-28b; sisa bulan dan sisa lalu lintas konsesi, K-25; batas atas jenjang, K-213) harus dibiarkan tidak diisi pada bulan yang tidak berlaku. Mengisinya dengan 0 mengubah hitungan.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol). Pada masukan ini pembagi berikut bernilai nol:
- harga rata-rata bahan E5 (stok dan pembelian bahan nol, K-27): hasilnya nol, jadi persediaan dan biaya bahan E5 nol;
- putaran paket lisensi bila hari jualnya nol (tidak terjadi);
- pemakaian transponder per pelanggan bila pelanggan ditagih paket nol (tidak terjadi);
- rasio memo E5 dan E10 dengan penyebut nol (mis. retensi pendapatan neto, margin per tipe, biaya transmisi per jam).

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan). Pada masukan ini semuanya tidak nol, dan perhitungan tangan memakainya apa adanya:
- E5:
  - okupansi normal (K-31);
  - jumlah jam orang semua tipe (K-33);
  - masa pembayaran di muka pada bulan ada penerimaan (K-18);
  - sisa masa izin frekuensi (K-25, bila diisi) dan sisa penayangan judul (K-28a, bila diisi).
- E10:
  - umur pelanggan di **setiap** paket (K-215, K-223);
  - harga jual berdiri sendiri perangkat + layanan berulang untuk setiap paket dan jenis perangkat (K-215);
  - sisa umur perangkat dipasang (K-228);
  - umur manfaat perangkat lunak (K-229c);
  - jam operasi + jumlah jam fase (K-229b);
  - utilisasi kapasitas normal E10 (K-234).
- Lapis umum: hari kalender (dari `periode.csv`).

Pembagi lain dijaga di registry: terjual pro rata dan okupansi bila permintaan atau kapasitas nol (K-21), alokasi pool bila jumlah basis nol (K-32, K-235), bagian pool mengikuti kegiatan bila jumlah basis nol (K-29a, K-232), utilisasi segmen bila kapasitas kosong (K-230), harga rata-rata perangkat bila stok dan pembelian nol (K-228), dan rasio memo.
