## O. Pos rincian, akun TB laba rugi, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L2.E8.JAM_TERSEDIA | Jam tersedia reguler per peran (K-10) = (orang bulanan peran + pekerja harian) × jam kerja per hari × (hari kerja − hari tidak hadir); **tidak** termasuk jam lembur terencana. |
| L2.E8.VOL_KERJA_P | Unit dikerjakan per lini jasa (K-12) = unit ditagih setelah skenario + unit tanpa tagihan; **tidak** termasuk permintaan yang ditolak. |
| L2.E8.PDPT_NETO | Pendapatan neto E8 per lini dan kanal (K-16) = kotor − diskon kontrak − potongan SLA; **tidak** termasuk penagihan ulang biaya perjalanan dan **tidak** dikurangi penjualan internal. |
| L2.E8.PDPT_TAGIH_DINAS | Penagihan ulang biaya perjalanan per lini (K-15) = biaya perjalanan dinas lini × porsi ditagih ulang × (unit ditagih ÷ unit dikerjakan), tanpa PPN; **tidak** termasuk perjalanan untuk unit tanpa tagihan dan **tidak** masuk pendapatan neto per kanal. |
| L2.E8.ASET_BELUM_TAGIH | Saldo aset kontrak E8 per kanal (K-19 butir 1) = pendapatan neto kanal × hari belum ditagih ÷ hari kalender; **tidak** dikurangi porsi internal. |
| L2.E8.DIAKUI_DARI_MUKA | Pendapatan diakui dari uang muka kontrak per kanal (K-19 butir 3), paling besar pendapatan neto kanal bulan itu; **tidak** termasuk uang muka yang masih tersisa sebagai liabilitas. |
| L2.E8.TAGIHAN | Dasar tagihan E8 per kanal (K-19 butir 5) sebelum porsi internal dan sebelum PPN, boleh negatif; **tidak** termasuk penagihan ulang biaya perjalanan dan uang muka kontrak diterima. |
| L2.E8.JAM_DIBUTUHKAN | Jam dibutuhkan per peran (K-21): tertagih + tanpa tagihan + revisi + mutu + tunggu; **tidak** dibatasi jam kapasitas. |
| L2.E8.UTIL_PENENTU | Utilisasi total terbesar di antara peran E8 (K-21), penyebut jam tersedia reguler; **tidak** memakai jam lembur. |
| L2.E8.TERSERAP_PCT | Porsi kapasitas orang terserap (K-21) = min(1; jam dibutuhkan semua peran ÷ jam kapasitas semua peran termasuk lembur); **tidak** sama dengan utilisasi peran penentu. |
| L2.E8.HARGA_RATA | Harga rata-rata tertimbang bahan per satuan (K-25) dari saldo awal bulan dan pembelian bulan itu; **tidak** sama dengan harga beli bulan itu bila stok awal berharga lain. |
| L2.E8.KAPITAL_PENGEMBANGAN | Biaya pengembangan dikapitalisasi E8 (K-28) = (SDM TIDAK_LANGSUNG + STAF_PABRIK) × porsi bersama E8 × porsi dikapitalisasi; **tidak** termasuk kapitalisasi perangkat lunak E10. |
| L2.E8.AMORT_PENGEMBANGAN | Amortisasi aset pengembangan E8 (K-28), cicilan mulai bulan kapitalisasi; **tidak** termasuk amortisasi perangkat lunak E10; amortisasi saldo pembuka nol karena sisa masanya kosong. |
| L2.E8.UPAH_VARIABEL | Upah harian E8 (K-52) = jam pekerja harian semua peran × tarif jam harian × indeks upah × (1 + skenario upah); **tidak** termasuk gaji bulanan, lembur, BPJS, dan biaya shift (tidak ada shift). |
| L2.E8.OVH_GERAK | Bagian pool mengikuti kegiatan per lini (K-29a) dari pool 4, 5, 7; **tidak** termasuk bagian dasar pool itu dan tidak terkena faktor serap. |
| L2.E8.IDLE | Beban kapasitas menganggur E8 (K-31, K-32); **tidak** termasuk beban tenaga menganggur (K-33) dan beban menganggur E10. |
| L2.E8.UPAH_PRODUK | Upah langsung per lini (K-33) = SDM LANGSUNG × porsi bersama E8 × porsi terserap × porsi jam orang lini; **tidak** termasuk beban tenaga menganggur dan bagian E10. |
| L2.E8.BENCH | Beban tenaga menganggur (K-33) = SDM LANGSUNG × porsi bersama E8 × (1 − porsi terserap); **tidak** termasuk beban kapasitas menganggur overhead. |
| L2.E8.IF_DASAR_PPN | Dasar PPN keluaran E8 per kanal (K-19 butir 6) = (dasar tagihan + uang muka kontrak diterima bulan itu) × (1 − porsi internal); **sebelum** porsi kena PPN dan **bukan** PPN-nya; **tidak** termasuk penagihan ulang biaya perjalanan, saldo pembuka uang muka, dan dasar PPN E10 (kanal milik E10 nol). |
| L2.E8.HPP | Beban pokok per lini jasa E8 (K-37): bahan + upah langsung + perjalanan dinas + subkontraktor + biaya lain + overhead; **tidak** termasuk beban menganggur, tenaga menganggur, dan amortisasi pengembangan. |
| L2.E8.IF_PDPT_INTERNAL | Penjualan internal E8 (K-242) = pendapatan neto kanal implementasi × porsi internal; **tidak** termasuk penagihan ulang biaya perjalanan. |
| L2.E10.PEL_TAGIH | Pelanggan ditagih per paket dan kanal (K-211 butir 4); **tidak** sama dengan pelanggan akhir (pelanggan baru hanya sebesar porsi bulan ditagih). |
| L2.E10.PDPT_PAKAI | Pendapatan pemakaian berjenjang (K-213) = pelanggan ditagih × tagihan per pelanggan; **tidak** termasuk paket tetap, kompensasi, dan diskon. |
| L2.E10.PDPT_KOMPENSASI | Kompensasi tarif (K-214a) = volume tertagih × kompensasi per transaksi; **tidak** dikurangi diskon atau kredit SLA. |
| L2.E10.PDPT_PEMELIHARAAN | Pendapatan pemeliharaan per paket dan kanal (K-215 butir 5) dari lisensi terpasang bulan lalu **kanal yang sama**; **tidak** memakai pelanggan pemeliharaan. |
| L2.E10.PDPT_PERANGKAT | Pendapatan perangkat bundel pada penyerahan (K-215a butir 3) = unit bundel × harga hasil alokasi; **tidak** sama dengan perangkat ditagih dan tidak dikurangi realisasi. |
| L2.E10.ASET_BUNDEL | Saldo aset kontrak bundel akhir (K-215a butir 6); **tidak** termasuk pendapatan belum ditagih. |
| L2.E10.PDPT_AKTIVASI | Pendapatan aktivasi (K-215b) = saldo ditangguhkan bulan lalu ÷ umur pelanggan; **tidak** termasuk aktivasi ditagih bulan itu. |
| L2.E10.PDPT_NETO | Pendapatan neto E10 per paket dan kanal (K-216): kotor (termasuk kompensasi, lisensi, pemeliharaan, perangkat, aktivasi, kedaluwarsa) − diskon − kredit SLA − realisasi bundel; **tidak** dikurangi pungutan regulator. |
| L2.E10.SALDO_MUKA | Saldo prabayar akhir (K-220); **tidak** termasuk aktivasi ditangguhkan. |
| L2.E10.TAGIH | Tagihan terbit selain prabayar (K-222), sebelum PPN dan porsi internal; **tidak** termasuk kas prabayar diterima. |
| L2.E10.ASET_KOMISI | Saldo aset biaya memperoleh kontrak (K-223); **tidak** termasuk komisi lapis umum (K-41) dan komisi perpanjangan. |
| L2.E10.PUNGUTAN | Pungutan regulator per paket dan kanal (K-224) = pendapatan kotor × persen kanal; **tidak** dihitung dari pendapatan neto. |
| L2.E10.HPP_PERANGKAT | Beban pokok perangkat bundel terjual per jenis (K-228 butir 3) = unit dijual × harga rata-rata; **tidak** termasuk pengadaan perangkat dipasang. |
| L2.E10.ASET_PERANGKAT | Nilai buku perangkat dipasang akhir per jenis (K-228 butir 5); **tidak** termasuk persediaan perangkat untuk dijual. |
| L2.E10.KAPITAL_TOTAL | Biaya tenaga teknologi dikapitalisasi E10 (K-229b butir 3), semua fase; **tidak** termasuk kapitalisasi E8. |
| L2.E10.RD_TOTAL | Beban penelitian dan pengembangan E10 (K-229b butir 4), semua fase; **tidak** termasuk jam operasi layanan. |
| L2.E10.ASET_PL_SIAP | Saldo perangkat lunak siap pakai akhir (K-229c) = awal + rilis − amortisasi; **tidak** termasuk perangkat lunak dalam pengembangan. |
| L2.E10.OVH_PLAN | Overhead per paket E10 (K-235): alokasi delapan pool + bagian mengikuti kegiatan; **tidak** termasuk biaya per pemakaian, dukungan, pungutan, garansi, dan beban menganggur. |
| L2.E10.IDLE | Beban kapasitas menganggur E10 (K-234, K-235); **tidak** termasuk beban menganggur E8. |

### O.2 Isi akun TB laba rugi

Saldo TB akun laba rugi = jumlah arus Januari sampai bulan itu (tidak ada saldo pembuka laba rugi). Tanda mengikuti `KONTRAK.md`: debit positif, kredit negatif; pendapatan bersaldo kredit, akun potongan bersaldo debit. TB **tidak** memuat eliminasi penjualan internal: pendapatan jasa E8 dan biaya pasokan E10 dicatat sebelum eliminasi (K-242). TB juga disusun menurut sifat: biaya SDM, penyusutan, dan overhead tunai dicatat di akun sifatnya walaupun angka yang sama sudah masuk beban pokok per lini atau per paket atau beban riset. Biaya SDM yang dikapitalisasi kedua engine dikurangkan lewat akun KAPITALISASI_BIAYA; akun SDM-nya sendiri tetap penuh. Beban kapasitas menganggur, beban tenaga menganggur, dan beban penelitian dan pengembangan dicatat lagi di akunnya sendiri walaupun isinya sudah ada di akun sifat. Karena itu jumlah semua akun laba rugi TB = −(laba bersih kumulatif) + saldo akun IDLE + saldo akun K8_BENCH + saldo akun K14_BEBAN_RD; laba rugi laporan dihitung dari K-100, bukan dari jumlah akun.

| Akun | Engine atau lapis | Isi (arus bulanan yang dijumlah) |
|---|---|---|
| K8_PDPT_JASA | E8 | pendapatan **kotor** semua lini dan kanal (K-13), termasuk bagian internal |
| POTONGAN | E8 | diskon kontrak (K-14) |
| K8_POT_SLA | E8 | potongan SLA (K-14) |
| K8_PDPT_ULANG | E8 | penagihan ulang biaya perjalanan (K-15) |
| K8_DINAS, K8_SUBKON, K8_LAIN | E8 | perjalanan dinas, subkontraktor, biaya langsung lain (K-26, K-27) |
| K8_BENCH | E8 | beban tenaga menganggur (K-33) |
| K8_HPP | E8 | nilai bahan yang dipakai saja, semua lini (K-25), debit; **tidak** memuat upah, perjalanan, overhead, dan unsur beban pokok lain |
| K8_OVH_PEML_ALAT, K8_OVH_KENDARAAN, K8_OVH_UTIL_OPS | E8 | pool 4, 5, 7: bagian dasar + bagian mengikuti kegiatan |
| K8_OVH_LISENSI, K8_OVH_ASURANSI_OPS, K8_OVH_PELATIHAN, K8_OVH_PEML_FASILITAS | E8 | pool 6, 8, 9, 10 |
| K18_BEBAN_AMORT_PENGEMBANGAN | E8 | amortisasi aset pengembangan (K-28) |
| KAPITALISASI_BIAYA | E10 + E8 | pengurang beban, **kredit**: biaya tenaga teknologi dikapitalisasi E10 (K-229b butir 3) + biaya pengembangan dikapitalisasi E8 (K-28); **tidak** termasuk komisi E10 yang dikapitalisasi dan pengadaan perangkat |
| JUAL_KHUSUS | E8 | beban penjualan khusus (K-18) |
| IDLE | E10 + E8 | beban kapasitas menganggur E10 (K-234) + E8 (K-31) |
| VARIANS | E10 + E8 | nol di bulan BP |
| K14_PDPT_LANGGANAN, K14_PDPT_PEMAKAIAN | E10 | pendapatan paket tetap (K-212) dan pemakaian (K-213) |
| K14_PDPT_KOMPENSASI | E10 | kompensasi tarif (K-214a) |
| K14_PDPT_LISENSI, K14_PDPT_PEMELIHARAAN | E10 | lisensi dan pemeliharaan, kedua kanal (K-215) |
| K14_PDPT_PERANGKAT, K14_POT_BUNDEL | E10 | pendapatan perangkat dan realisasi aset kontrak bundel (K-215a) |
| K14_PDPT_AKTIVASI | E10 | pendapatan aktivasi (K-215b) |
| K14_PDPT_KEDALUWARSA | E10 | pendapatan saldo prabayar kedaluwarsa (K-220) |
| K14_POT_DISKON, K14_POT_SLA | E10 | diskon dan kredit SLA (K-214) |
| K14_HPP_PEMAKAIAN, K14_HPP_DUKUNGAN | E10 | biaya per pemakaian dan dukungan (K-229) |
| K14_HPP_PASOKAN | E10 | biaya pasokan dari E8 (K-229a), **sebelum** eliminasi |
| K14_HPP_PERANGKAT, K14_PENY_PERANGKAT | E10 | beban pokok perangkat dijual dan penyusutan perangkat dipasang (K-228) |
| K14_AMORT_PL | E10 | amortisasi perangkat lunak (K-229c) |
| K14_BEBAN_GARANSI, K14_HPP_PUNGUTAN, K14_HPP_RUGI | E10 | beban garansi, pungutan regulator, penambahan provisi kontrak merugi (K-229d, K-224) |
| K14_HPP_KARTU | E10 | nol (hanya pembanding aktual) |
| K14_BEBAN_RD | E10 | beban penelitian dan pengembangan (K-229b) |
| K14_KOMISI_AMORT, K14_KOMISI_PERP | E10 | amortisasi komisi dan komisi perpanjangan (K-223) |
| K14_OVH_PUSAT_DATA, K14_OVH_PEML_PLATFORM | E10 | pool 5 dan 7: bagian dasar + bagian mengikuti kegiatan |
| K14_OVH_KEAMANAN, K14_OVH_ASURANSI | E10 | pool 6 dan 8 |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | lapis umum | kelima kelompok, sebelum dibagi ke engine dan sebelum kapitalisasi (K-51 sampai K-55) |
| UPAH_HARIAN | lapis umum, dari E8 | upah harian E8 (K-52) |
| IMBALAN, PROMOSI, CKPN_BEBAN, AMORT_PREPAID, JASA_MANAJEMEN | lapis umum | K-57, K-42, K-90, K-65, K-45 |
| GA_SEWA_KANTOR sampai GA_LAIN_UMUM | lapis umum | 14 pos beban umum tunai (K-45) |
| PENY, PENY_ROU | lapis umum | penyusutan register dan aset hak guna, semua tujuan (K-62, K-64) |
| BUNGA_BANK, BUNGA_SEWA, PDPT_BUNGA | lapis umum | K-70, K-71, K-64, K-100 |
| LABA_JUAL_ASET, LAIN_LAIN, PROVISI_BEBAN | lapis umum | K-63, K-100, K-67 |
| PAJAK_KINI, PAJAK_TANGGUHAN | lapis umum | K-83, K-85 |
| KIRIM, KOMISI, LISTING, PPH_FINAL, SELISIH_KURS, DERIVATIF_LR | lapis umum | nol di masukan ini |

### O.3 Pos memo yang tidak memengaruhi laporan

Pos analisis berikut adalah memo, rasio, cek, atau penjumlah ulang. Pos ini tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo di E8:** jam alat tersedia, utilisasi alat, dan cek kapasitas alat; jam menganggur, utilisasi tertagih, dan utilisasi total per peran; nama peran penentu; cek kapasitas jam orang; kebutuhan orang per peran; cek pembagian orang ke peran (tidak nol di masukan ini, K-10); tarif bersih, biaya, upah, dan margin per unit ditagih; markup atas biaya tenaga; rasio biaya SDM langsung terhadap pendapatan; bagian variabel beban pokok; cek mutasi bahan dan cek alokasi.

**Memo di E10:**
- ARR = pelanggan akhir × harga paket setelah skenario × 12. ARR awal = pelanggan akhir bulan lalu × harga paket bulan lalu × 12; untuk Januari harga bulan lalu dibaca dari saldo awal. ARR hilang = pelanggan berhenti × harga bulan lalu × 12. Ekspansi = (pelanggan bulan lalu − berhenti) × (harga bulan itu − harga bulan lalu) × 12. Retensi pendapatan neto per paket = (ARR awal − ARR hilang + ekspansi) ÷ ARR awal; untuk paket lisensi ARR awal nol, sehingga retensinya nol (pembagi dijaga; lihat P(b)).
- Pendapatan berulang (K-216) dan pendapatan pascabayar (K-221) sebagai angka tersendiri.
- Laba kotor langsung per pelanggan; bagian variabel beban pokok dan overhead variabel per paket.
- Utilisasi dan segmen penentu (K-230); volume tertagih total; susut dan persen susut (K-229a, tidak bermakna).
- Kebutuhan orang tenaga teknologi (K-229b).
- Cek: kapasitas segmen, kapitalisasi tidak melebihi biaya SDM, alokasi habis, mutasi perangkat.

**Memo di lapis khusus:** pendapatan langganan (paket tetap + pemakaian + kompensasi), lisensi, pemeliharaan, implementasi; kredit SLA kedua engine (kredit SLA E10 + potongan SLA E8); pendapatan neto kedua engine dan beban pokok kedua engine **sebelum** eliminasi internal (tidak sama dengan pendapatan bersih dan beban pokok laporan); ARR, retensi, ARR hilang, nilai perpanjangan; utilisasi konsultan; aset kontrak dan liabilitas kontrak total; piutang, hari piutang, cadangan kerugian; saldo dan amortisasi perangkat lunak, beban riset, rasio kapitalisasi; biaya hosting, dukungan, implementasi; aset dan beban komisi; provisi kontrak merugi, provisi dan beban garansi; memo di luar laba kotor; laba kotor per pelanggan; margin pemeliharaan; tagihan total dan tagihan dibayar di muka; cek porsi biaya bersama (porsi E10 + porsi E8 − 1, nol) dan cek kepemilikan kanal (nol).

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai:
- E8: jam tertagih, jam dibayar, pendapatan, pemakaian bahan, biaya layanan, dan biaya SDM langsung menurut buku besar atau rekap; upah per lini menurut kartu biaya.
- E10: pelanggan dan pendapatan menurut sistem billing; saldo diterima di muka, persediaan perangkat, amortisasi, dan aset komisi menurut buku besar; susut menurut meter.
- Lapis khusus: liabilitas kontrak menurut billing, aset kontrak menurut tonggak, tagihan cloud, perangkat lunak menurut buku besar, konfirmasi piutang, pendapatan menurut timesheet.

Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L2.E8.JAM_TERTAGIH_AKTUAL, L2.E8.JAM_DIBAYAR_AKTUAL, L2.E8.PDPT_GL, L2.E8.PAKAI_GL, L2.E8.BIAYA_SDM_GL, L2.E8.UPAH_KARTU, L2.E10.PEL_BILLING, L2.E10.PDPT_BILLING, L2.E10.SALDO_MUKA_GL, L2.E10.PERSEDIAAN_GL, L2.E10.AMORT_GL, L2.E10.ASET_KOMISI_GL, L2.E10.SUSUT_METER, L3.OPS74.LIAB_KONTRAK_TAGIHAN, L3.OPS74.ASET_KONTRAK_TONGGAK, L3.OPS74.TAGIHAN_CLOUD, L3.OPS74.PL_DEV_GL, L3.OPS74.PL_SIAP_GL, L3.OPS74.PIUTANG_KONFIRMASI, L3.OPS74.PDPT_TIMESHEET.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`). Lingkup `E10` dan `E8` mengisi dimensi engine itu; isinya menggantikan daftar di catatan baris DIMENSI lapis khusus.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kanal `c` | L1, E10, E8 | `langganan perusahaan`, `langganan usaha kecil dan menengah`, `lisensi perpetual`, `pemeliharaan dan dukungan berulang`, `implementasi dan kustomisasi`, `dukungan berbayar berbasis jam` (urutan ini, sama di ketiga lingkup) | K-240; tiap engine hanya mengisi kanal miliknya |
| paket `o` | E10 | `paket langganan perusahaan`, `paket langganan usaha kecil dan menengah`, `paket lisensi perpetual dengan pemeliharaan` | K-210 |
| jenjang `t` | E10 | `jenjang dasar`, `jenjang tambahan` | urut dari volume rendah ke tinggi (K-213) |
| perangkat `v` | E10 | `perangkat gerbang pelanggan`, `perangkat akses pelanggan` | K-215a, K-228 |
| segmen `w` | E10 | `kluster server utama`, `kluster penyewa bersama` | K-230 |
| jenis biaya `y` | E10 | `hosting cloud per penyewa`, `lisensi pihak ketiga per pengguna`, `bagi hasil mitra`, `konektivitas dan interkoneksi` | K-229; `hosting cloud per penyewa` dirujuk memo lapis khusus, nama wajib persis |
| fase `h` | E10 | `riset`, `pengembangan`, `pemeliharaan` | K-229b |
| pool `g` | E10 | `biaya SDM operasi layanan`, `upah tidak langsung`, `gaji staf layanan`, `penyusutan fasilitas layanan`, `pusat data dan kolokasi`, `keamanan siber dan kepatuhan`, `pemeliharaan platform dan jaringan`, `asuransi layanan dan tanggung gugat` | delapan pool K-231, **berurutan** |
| peran `r` | E8 | `konsultan implementasi`, `analis bisnis`, `manajer proyek` | K-10 |
| lini jasa `p` | E8 | `implementasi dan kustomisasi`, `dukungan berbayar berbasis jam` | K-12 |
| bahan `m` | E8 | `lisensi alat bantu proyek` | K-23 |
| sumber daya `s` | E8 | `lingkungan uji dan staging` | K-11 |
| pool `g` | E8 | `upah tidak langsung`, `gaji staf penyelia`, `penyusutan peralatan layanan`, `pemeliharaan dan kalibrasi peralatan`, `kendaraan operasional`, `akreditasi dan lisensi layanan`, `utilitas operasi`, `asuransi operasi dan tanggung gugat`, `pelatihan dan sertifikasi personel`, `pemeliharaan fasilitas operasi` | sepuluh pool K-29, **berurutan** |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | lima aset; atribut `L1.11.TUJUAN` = PABRIK untuk server dan perangkat jaringan, perangkat kerja konsultan, dan kluster server baru; JUAL untuk kendaraan operasional; UMUM untuk peralatan kantor | K-60 sampai K-63 |
| sewa `l` | L1 | `kantor operasi sewa`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E10.PAKET, L2.E10.KANAL, L2.E10.JENJANG, L2.E10.PERANGKAT, L2.E10.SEGMEN, L2.E10.JENIS_BIAYA, L2.E10.FASE, L2.E10.POOL, L2.E8.PERAN, L2.E8.JASA, L2.E8.KANAL, L2.E8.BAHAN, L2.E8.SUMBER_DAYA, L2.E8.POOL (diisi lewat `anggota.csv` lingkup engine); L3.OPS74.PAKET_E10, L3.OPS74.KANAL_E10, L3.OPS74.JENJANG_E10, L3.OPS74.PERANGKAT_E10, L3.OPS74.SEGMEN_E10, L3.OPS74.JENIS_BIAYA_E10, L3.OPS74.FASE_E10, L3.OPS74.POOL_E10, L3.OPS74.PERAN_E8, L3.OPS74.JASA_E8, L3.OPS74.KANAL_E8, L3.OPS74.BAHAN_E8, L3.OPS74.SUMBER_DAYA_E8 (catatannya diganti `anggota.csv`).

Hal yang berlaku untuk tabel di atas:
- Nama pool yang sama di kedua engine (`upah tidak langsung`) adalah pool yang berbeda; porsi variabel diisi per engine menurut nama.
- Isian berdimensi `o,c` hanya bermakna pada pasangan paket dan kanal yang sesuai (B.2). Harga lisensi diisi untuk kanal `lisensi perpetual` **dan** `pemeliharaan dan dukungan berulang` (K-215).
- Engine tidak punya atribut teks pada anggotanya.

**(b) Pembagi yang bisa nol pada masukan ini.**

Pembagi yang **dijaga** (bila nol, hasilnya nol):
- harga rata-rata perangkat dan bahan (stok + pembelian nol); di masukan ini tidak nol;
- alokasi pool bila jumlah basis nol (K-32, K-235); utilisasi segmen bila kapasitas kosong; utilisasi peran bila jam tersedia nol; porsi kapasitas terserap bila jumlah jam kapasitas nol (K-21); penagihan ulang perjalanan bila unit dikerjakan lini nol (K-15); amortisasi saldo pembuka aset pengembangan bila sisa masanya kosong (K-28; kosong di masukan ini); rasio memo lapis khusus dan engine.

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat). Pada masukan ini semuanya tidak nol:
- E10: umur pelanggan di **setiap** paket (K-215a, K-215b, K-223), termasuk paket lisensi; harga jual berdiri sendiri perangkat + layanan berulang untuk **setiap** pasangan paket dan perangkat (paket lisensi: harga perangkat saja); sisa umur perangkat dipasang; umur manfaat perangkat lunak; jam operasi + jumlah jam fase; utilisasi kapasitas normal E10.
- E8: jumlah jam orang semua lini (K-33); utilisasi kapasitas normal E8 (K-31); masa amortisasi pengembangan (diisi 36).
- Lapis umum: hari kalender (`periode.csv`).

Satu pembagi memo bernilai nol pada masukan ini: retensi pendapatan neto paket lisensi (ARR awal nol). Pembagi itu dijaga, jadi nilainya nol; catatan paket menyebut workbook menampilkan 0/0 di sel itu. Pos itu tidak masuk laporan.

Cabang rumus yang tidak teruji oleh masukan ini didaftar di `tertutup/CATATAN-PENULIS.md`.
