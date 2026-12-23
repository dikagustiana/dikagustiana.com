## O. Pos rincian, akun TB, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan (bukan kumulatif) menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan. Sel yang tidak punya isian (misalnya biaya dinas lingkup kebersihan) bernilai nol, bukan kosong.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.OPS53.VOL_LAYANAN | Volume layanan per lingkup × lokasi (K-12 butir 1): m² untuk lingkup kontrak, order masuk untuk pekerjaan tambahan; **sebelum** dikurangi order ditolak; **tidak** termasuk order tanpa tagihan. |
| L3.OPS53.HARGA_UNIT | Tarif per satuan lingkup per lingkup × lokasi (K-13) = biaya dasar × (1 + markup); tanpa PPN; **sebelum** potongan KPI; per m² per bulan atau per order. |
| L3.OPS53.JAM_UNIT_LOKASI | Jam orang per satuan lingkup per lingkup × peran (K-20): bagian kontrak + bagian order; **sebelum** porsi pekerjaan ulang, mutu, dan tunggu; memakai hari **kerja**; nol untuk pasangan yang tidak diisi. |
| L3.OPS53.POTONGAN_KPI_PCT | Persen potongan KPI per lingkup × lokasi (K-14), pecahan; pembagi pendapatan kotor − diskon sel itu, **bukan** pendapatan neto atau pendapatan seluruh lokasi. |
| L3.OPS53.TUGAS_TERJADWAL | Tugas pemeliharaan terjadwal per lingkup × lokasi = jumlah aset dilayani × tugas per aset lingkup itu; memo, tidak memengaruhi jam, biaya, atau laporan. |
| L3.OPS53.JAM_RENCANA_LOKASI | Jam orang rencana per lokasi (K-38); jam semua peran, **termasuk** ulang, mutu, tunggu, dan jam order tanpa tagihan yang tersebar menurut order ditagih; **tidak** dikurangi jam pos kosong. |
| L3.OPS53.BIAYA_LOKASI | Biaya langsung per lokasi (K-38) = bagian lokasi itu atas beban pokok semua lingkup, **termasuk** overhead; **tidak** termasuk beban kapasitas menganggur, beban tenaga menganggur, dan amortisasi pengembangan. |
| L3.OPS53.MARGIN_LOKASI | Margin per lokasi (K-38) = pendapatan neto lokasi − biaya langsung lokasi; **tidak** termasuk penagihan ulang biaya dinas dan beban penjualan. |
| L2.E8.VOL_KERJA_P | Satuan lingkup dikerjakan per lingkup (K-12) = ditagih + tanpa tagihan; **tidak** termasuk order ditolak dan pekerjaan ulang. |
| L2.E8.PDPT_KOTOR | Pendapatan kotor per lingkup × lokasi (K-13), **sebelum** potongan KPI; **tidak** termasuk penagihan ulang biaya dinas dan order tanpa tagihan. |
| L2.E8.POTONGAN_SLA | Potongan KPI per lingkup × lokasi (K-14), rupiah; angka positif (pengurang pendapatan). |
| L2.E8.PDPT_NETO | Pendapatan neto per lingkup × lokasi (K-16) = kotor − diskon (nol) − potongan KPI; **tidak** termasuk penagihan ulang biaya dinas; **tidak** dikurangi uang muka dan bagian yang belum ditagih. |
| L2.E8.PDPT_TAGIH_DINAS | Pendapatan penagihan ulang biaya dinas per lingkup (K-15), tanpa PPN, hanya atas order yang **ditagih**; **tidak** memuat dinas order tanpa tagihan; terpisah dari pendapatan neto, tetapi ikut pendapatan bersih laporan. |
| L2.E8.ASET_BELUM_TAGIH | **Saldo** aset kontrak per lokasi (K-19 butir 1), tanpa PPN; bukan kenaikannya. |
| L2.E8.DIAKUI_DARI_MUKA | Bagian pendapatan bulan itu yang dilunasi dari uang muka, per lokasi (K-19 butir 3); **termasuk** pengakuan saldo pembuka; **bukan** tambahan pendapatan. |
| L2.E8.TAGIHAN | Dasar tagihan per lokasi (K-19 butir 5), **tanpa** PPN; **tidak** termasuk penagihan ulang biaya dinas dan uang muka diterima. |
| L2.E8.IF_DASAR_PPN | Dasar PPN keluaran per lokasi (K-19 butir 6) = dasar tagihan + uang muka kontrak diterima bulan itu; **sebelum** porsi kena PPN dan tarif; **tidak** termasuk saldo pembuka uang muka dan penagihan ulang biaya dinas. |
| L2.E8.JAM_TERSEDIA | Jam tersedia **reguler** per peran (K-10); termasuk pekerja harian; **tidak** termasuk jam lembur. |
| L2.E8.JAM_DIBUTUHKAN | Jam dibutuhkan per peran (K-21): tertagih + tanpa tagihan + ulang + mutu + tunggu; **tidak** termasuk jam menganggur dan **tidak** dibatasi kapasitas. |
| L2.E8.UTIL_PENENTU | Utilisasi total terbesar di antara keempat peran (K-21), penyebut jam reguler **tanpa** lembur; **bukan** utilisasi tertagih. |
| L2.E8.TERSERAP_PCT | Porsi kapasitas orang terserap (K-21), keempat peran digabung, penyebut **dengan** lembur, paling besar 1; dipakai upah, **bukan** faktor serap overhead. |
| L2.E8.JAM_ORANG_P | Jam orang per lingkup (K-22), semua peran, **termasuk** ulang, mutu, tunggu, dan order tanpa tagihan. |
| L2.E8.JAM_ALAT_P | Jam alat per lingkup (K-22), ketiga peralatan dijumlah, termasuk pekerjaan ulang dan order tanpa tagihan; **tidak** termasuk porsi mutu, tunggu, dan waktu henti. |
| L2.E8.PAKAI | Pemakaian per lingkup × material (K-23) dalam satuan, **termasuk** pekerjaan ulang dan selisih pemakaian; **bukan** rupiah. |
| L2.E8.BELI_RP | Nilai pembelian per material (K-24) = jumlah dibeli × harga beli bulan itu, tanpa PPN; **bukan** nilai dipakai. |
| L2.E8.HARGA_RATA | Harga rata-rata tertimbang per material (K-25); **bukan** harga beli bulan itu. |
| L2.E8.SALDO_BAHAN | **Saldo** Rp persediaan per material (K-25). |
| L2.E8.BIAYA_DINAS | Biaya dinas per lingkup (K-26), sesudah indeks inflasi, **bruto** (tidak dikurangi penagihan ulang), **termasuk** dinas order tanpa tagihan; **tidak** termasuk pool kendaraan. |
| L2.E8.BIAYA_SUBKON | Biaya subkontraktor per lingkup (K-27), sesudah indeks inflasi; **tidak** termasuk biaya langsung lain. |
| L2.E8.KAPITAL_PENGEMBANGAN | Biaya SDM TIDAK_LANGSUNG dan STAF_PABRIK yang dikapitalisasi **bulan itu** (K-28); bukan saldo. |
| L2.E8.AMORT_PENGEMBANGAN | Amortisasi bulan itu (K-28) atas kapitalisasi sejak Januari 2027, termasuk kapitalisasi bulan itu; amortisasi saldo pembuka nol karena sisa masanya kosong. |
| L2.E8.SALDO_PENGEMBANGAN | **Saldo** aset pengembangan (K-28), termasuk saldo pembuka 60 juta yang tidak berkurang. |
| L2.E8.UPAH_VARIABEL | Upah harian (K-52); **tidak** termasuk gaji bulanan, lembur, THR, bonus, dan BPJS; engine tanpa biaya shift. |
| L2.E8.OVH_GERAK | Overhead mengikuti kegiatan per lingkup (K-29a), jumlah bagian bertarif pool 4, 5, dan 7; **tidak** termasuk bagian dasar pool. |
| L2.E8.FAKTOR_SERAP | Faktor serap (K-31) = utilisasi peran penentu ÷ 0,90, paling besar 1. |
| L2.E8.IDLE | Beban kapasitas menganggur (K-31) = bagian tetap sepuluh pool (bagian dasar) yang tidak terserap; **tidak** termasuk bagian mengikuti kegiatan dan beban tenaga menganggur. |
| L2.E8.OVH_PRODUK | Overhead per lingkup (K-32) = alokasi (variabel + tetap terserap) sepuluh pool + bagian mengikuti kegiatan; **tidak** termasuk beban kapasitas menganggur, upah langsung, dan amortisasi pengembangan. |
| L2.E8.UPAH_PRODUK | Upah langsung per lingkup (K-33) = biaya SDM LANGSUNG (gaji, lembur, upah harian, THR, bonus, BPJS) × porsi terserap × porsi jam orang lingkup; **tidak** termasuk beban tenaga menganggur. |
| L2.E8.BENCH | Beban tenaga menganggur (K-33) = biaya SDM LANGSUNG × (1 − porsi terserap); satu angka untuk semua peran. |
| L2.E8.HPP | Beban pokok per lingkup (K-37) = material + upah langsung + biaya dinas + subkontraktor + biaya langsung lain + overhead; **tidak** termasuk beban kapasitas menganggur, beban tenaga menganggur, dan amortisasi pengembangan. |

### O.2 Isi akun TB

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. TB dicatat **menurut sifat**: biaya SDM dan penyusutan dicatat di akun SDM dan penyusutan, bukan di akun beban pokok, dan beban kapasitas menganggur serta beban tenaga menganggur dicatat lagi di akunnya sendiri walau isinya sudah ada di akun sifat. Nilai material yang dipakai dicatat di akun K8_HPP, dan biaya SDM yang dikapitalisasi dikurangkan lewat akun KAPITALISASI_BIAYA (akun SDM-nya sendiri tetap penuh). Karena itu jumlah semua akun laba rugi TB = −(laba bersih kumulatif) + saldo akun IDLE + saldo akun K8_BENCH; laba rugi laporan dihitung dari K-100, bukan dari jumlah akun. Paket ini satu engine; tidak ada eliminasi.

| Akun | Isi (arus bulanan yang dijumlah) |
|---|---|
| K8_PDPT_JASA | pendapatan **kotor** semua lingkup dan lokasi (K-13), sebelum potongan KPI; kredit |
| POTONGAN | diskon kontrak (K-14); nol di masukan ini |
| K8_POT_SLA | potongan KPI (K-14); debit |
| K8_PDPT_ULANG | pendapatan penagihan ulang biaya dinas (K-15); kredit |
| JUAL_KHUSUS | beban penjualan khusus engine (K-18), tanpa komisi |
| K8_DINAS, K8_SUBKON, K8_LAIN | biaya dinas bruto (K-26); subkontraktor; biaya langsung lain (K-27) |
| K8_HPP | nilai material yang dipakai saja: biaya material semua lingkup dan kedua material (K-25); **tidak** memuat upah, biaya dinas, overhead, dan unsur beban pokok lain; debit |
| K8_OVH_PEML_ALAT, K8_OVH_KENDARAAN, K8_OVH_UTIL_OPS | pool 4, 5, 7: bagian dasar + bagian mengikuti kegiatan (K-29, K-29a) |
| K8_OVH_LISENSI, K8_OVH_ASURANSI_OPS, K8_OVH_PELATIHAN, K8_OVH_PEML_FASILITAS | pool 6, 8, 9, 10 (K-29) |
| IDLE | beban kapasitas menganggur (K-31); hanya arus Februari yang berisi |
| K8_BENCH | beban tenaga menganggur (K-33) |
| K18_BEBAN_AMORT_PENGEMBANGAN | amortisasi aset pengembangan (K-28) |
| VARIANS | nol |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | beban **kelima** kelompok (K-51, K-53 sampai K-55), bukan pembayarannya dan tanpa dikurangi kapitalisasi; GAJI_POKOK memuat gaji bulanan termasuk tunjangan dan lembur |
| KAPITALISASI_BIAYA | pengurang beban: biaya SDM TIDAK_LANGSUNG dan STAF_PABRIK yang dikapitalisasi (K-28); **kredit** |
| UPAH_HARIAN | upah harian (K-52) |
| IMBALAN | beban imbalan kerja (K-57), tanpa pengukuran kembali |
| CKPN_BEBAN | beban (pemulihan) kerugian piutang (K-90); arus Januari kredit |
| KIRIM, KOMISI, LISTING | nol (K-40, K-41, K-43) |
| PROMOSI | K-42 |
| GA_SEWA_KANTOR, GA_UTIL_KANTOR, GA_KOMUNIKASI, GA_ATK, GA_PROFESIONAL, GA_TI, GA_BANK | beban umum tunai yang diisi (K-45), kedua departemen dijumlah; tujuh akun GA lain nol |
| JASA_MANAJEMEN | alokasi biaya bersama (K-45) |
| AMORT_PREPAID | K-65 |
| PENY, PENY_ROU | penyusutan aset tetap dan aset hak guna, semua tujuan (K-62, K-64); tanpa amortisasi pengembangan |
| BUNGA_BANK, BUNGA_SEWA | bunga kedua fasilitas (K-70, K-71); bunga sewa (K-64) |
| PDPT_BUNGA | input bulanan; kredit |
| LAIN_LAIN | input lain-lain (K-100); kredit |
| LABA_JUAL_ASET | laba (rugi) pelepasan aset tetap (K-63); di masukan ini laba di Maret, jadi **kredit** |
| PROVISI_BEBAN | K-67 |
| PAJAK_KINI, PAJAK_TANGGUHAN | K-83, K-85 (beban = debit); arus pajak kini Februari kredit |
| PPH_FINAL, SELISIH_KURS, DERIVATIF_LR | nol |
| ELIMINASI, MAP | tidak muncul di TB paket ini; beban pokok tersebar di akun K8_HPP, K8_DINAS, K8_SUBKON, K8_LAIN, K8_OVH_*, SDM, dan penyusutan |
| PPN_MASUK | akun aset tanpa saldo sendiri: jumlah PPN masukan sejak Januari (K-81); debit |
| UTANG_PPN | − (saldo PPN bertanda K-82 + saldo akun PPN_MASUK) |
| PPH25 | akun aset tanpa saldo sendiri: jumlah PPh 25 dibayar sejak Januari (tanpa PPh 29); debit |
| UTANG_PPH | − (utang PPh bertanda K-84 + saldo akun PPH25) |
| K8_ASET_KONTRAK, K8_LIAB_MUKA | saldo aset kontrak semua lokasi (K-19); liabilitas kontrak nol di akhir tiap bulan |
| K8_PERS_HABIS, K8_UM_DINAS | saldo kedua material (K-25); saldo uang muka dinas (K-26) |
| UTANG_GAJI | − utang gaji kelima kelompok, **termasuk** LANGSUNG (K-56) |
| K18_ASET_PENGEMBANGAN | saldo aset pengembangan (K-28) |
| SALDO_LABA | − saldo laba akhir bulan (K-72); **sudah memuat** laba tahun berjalan dan dividen |
| akun neraca lain | saldo neraca pos itu (aset debit, liabilitas dan ekuitas kredit): KAS, PIUTANG (bruto), CKPN (kredit), UM_BELI, PREPAID, ASET_TETAP, AKUM (kredit), ADP, ROU, ASET_PAJAK_TANGGUHAN (bertanda; kredit di Maret), UTANG_USAHA, UTANG_LAIN, AKRUAL, UTANG_BPJS, UTANG_THR, UTANG_BONUS, LIAB_IMBALAN, PROVISI, UTANG_BANK (kedua fasilitas), LIAB_SEWA, MODAL, AKUM_OCI (bertanda; debit di Maret) |
| UM_JUAL, PIUTANG_TALANGAN, KAS_DIBATASI_LAIN, DERIVATIF, UTANG_PPH_FINAL | nol |

### O.3 Pos memo yang tidak memengaruhi laporan

Pos berikut adalah memo, rasio, cek, atau penjumlah ulang. Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo engine:** jam alat tersedia, utilisasi alat, dan cek kapasitas alat; jam menganggur per peran, utilisasi tertagih dan utilisasi total per peran, nama peran penentu, cek kapasitas jam orang, kebutuhan orang per peran, cek pembagian orang per peran; tarif bersih, biaya, upah, dan margin per satuan ditagih, markup atas biaya tenaga, rasio biaya karyawan; bagian variabel beban pokok; cek mutasi persediaan dan cek alokasi.

**Memo lapis khusus:** nilai kontrak bulanan (luas × tarif, tanpa pekerjaan tambahan); nilai potongan KPI dalam rupiah (menjadi persen, lalu dibukukan di potongan KPI engine, K-14); tugas pemeliharaan terjadwal dan kepatuhannya (nol di bulan BP); penyusutan, biaya orang, biaya, pendapatan, dan margin per lokasi (K-38); material per m² (pembilangnya memuat material pekerjaan tambahan, pembaginya hanya luas); biaya order tanpa tagihan; margin per order tambahan; serta penjumlah ulang pendapatan kontrak dan tambahan, beban tim lokasi (tanpa beban tenaga menganggur), beban material, subkontraktor, dan penyusutan peralatan (bagian yang teralokasi), persediaan, dan piutang. Cek jumlah margin lokasi terhadap laba kotor wajar tidak nol (K-38).
Input (memo saja, tidak memengaruhi laporan): L3.OPS53.ASET_DILAYANI, L3.OPS53.TUGAS_PER_ASET.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai: jam tertagih dan jam dibayar, pendapatan, pemakaian bahan, biaya SDM langsung menurut buku besar, upah per lingkup menurut kartu biaya, jam orang per lokasi, tugas pemeliharaan selesai, order tambahan selesai, dan stok material menurut kartu.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL, L1.16.MAP_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L2.E8.JAM_TERTAGIH_AKTUAL, L2.E8.JAM_DIBAYAR_AKTUAL, L2.E8.PDPT_GL, L2.E8.PAKAI_GL, L2.E8.BIAYA_SDM_GL, L2.E8.UPAH_KARTU, L3.OPS53.JAM_ORANG_AKTUAL, L3.OPS53.PPM_SELESAI_AKTUAL, L3.OPS53.ORDER_SELESAI_AKTUAL, L3.OPS53.STOK_MATERIAL_AKTUAL, dan pembanding biaya layanan di K-36.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota). Lingkup `E8` mengisi dimensi engine dan menggantikan daftar di catatan baris DIMENSI lapis khusus. Anggota engine tidak punya atribut.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| lingkup `p` | E8 | `kebersihan`, `keamanan`, `mekanikal elektrikal`, `taman`, `pest control`, `pekerjaan tambahan` | K-12 sampai K-38; nama `pekerjaan tambahan` dirujuk rumus, wajib persis |
| lokasi `c` | E8 | `lokasi gedung perkantoran`, `lokasi pabrik`, `lokasi kawasan komersial` | dipakai bersama lapis umum; K-12 sampai K-19, K-38, K-80, K-90 |
| peran `r` | E8 | `petugas kebersihan`, `petugas keamanan`, `teknisi mekanikal elektrikal`, `petugas taman dan pest control` | K-10, K-20, K-21 |
| peralatan `s` | E8 | `mesin poles dan peralatan kebersihan`, `genset portabel dan peralatan teknik`, `kendaraan operasional lokasi` | K-11, K-22 |
| material `m` | E8 | `bahan kimia kebersihan`, `material dan suku cadang` | K-23 sampai K-25 |
| pool `g` | E8 | `upah tidak langsung`, `gaji staf penyelia`, `penyusutan peralatan layanan`, `pemeliharaan dan kalibrasi peralatan`, `kendaraan operasional`, `akreditasi dan lisensi layanan`, `utilitas operasi`, `asuransi operasi dan tanggung gugat`, `pelatihan dan sertifikasi personel`, `pemeliharaan fasilitas operasi` (**wajib sepuluh, berurutan** seperti tabel K-29) | K-29 sampai K-32; nama `penyusutan peralatan layanan` dirujuk rumus |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | K-50; dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan`, `SDM dan umum` | K-45 |
| aset `a` | L1 | `peralatan layanan lama`, `kendaraan operasi`, `peralatan layanan baru` (ketiganya `PABRIK`; yang terakhir belanja Jan dan Feb, siap Februari), `kendaraan pemasaran` (`JUAL`; dilepas Maret), `peralatan kantor` (`UMUM`); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `gudang dan mes operasi`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E8.JASA, L2.E8.KANAL, L2.E8.PERAN, L2.E8.SUMBER_DAYA, L2.E8.BAHAN, L2.E8.POOL (lewat `anggota.csv` lingkup E8); L3.OPS53.JASA, L3.OPS53.KANAL, L3.OPS53.PERAN, L3.OPS53.PERALATAN, L3.OPS53.BAHAN (catatannya diganti `anggota.csv`).
Input (daftar anggota lapis umum): L1.10.DEPT, L1.10.TUJUAN, L1.18.ENTITAS.

Hal yang berlaku untuk tabel di atas:
- Di `isian.csv`, periode `*` berarti semua bulan; indeks dua dimensi ditulis `p=...|c=...`.
- Kelima belas pasangan lingkup kontrak × lokasi punya luas, dan ketiga lokasi punya order tambahan. Yang kosong (nol): luas pekerjaan tambahan; order kelima lingkup kontrak; jam pos kosong dan potongan per jam di luar tiga pasangan K-14; aset dan tugas untuk kebersihan, taman, dan pekerjaan tambahan; order tanpa tagihan di pabrik; pasangan lingkup × peran, × peralatan, dan × material di luar yang diisi.
- `lokasi pabrik` (lokasi pelanggan) tidak ada hubungannya dengan tujuan `PABRIK` atau kelompok `STAF_PABRIK` (operasi layanan). `kendaraan operasional lokasi` (peralatan `s`), `kendaraan operasional` (pool `g`), dan `kendaraan operasi` (aset `a`) juga tiga hal terpisah.
- Isian teks lain: status `BP`; tujuan aset, tanggal perolehan, bulan siap, dan bulan lepas (`YYYY-MM`); mulai sewa. Tujuan aset, tujuan sewa, dan jenis fasilitas tertulis di `anggota.csv` **dan** `isian.csv` dengan nilai yang sama.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol): produktivitas m² (K-20; kosong untuk pasangan yang tidak relevan dan pekerjaan tambahan, jadi bagian kontraknya nol), pendapatan kotor − diskon per lingkup × lokasi (K-14), jam tersedia reguler per peran dan jumlah jam kapasitas (K-21), stok lalu + jumlah dibeli (K-25), jumlah basis bagian mengikuti kegiatan (K-29a), jumlah basis tiap pool (K-32; bila nol, isi pool masuk beban menganggur), unit ditagih lingkup (K-38), unit dikerjakan lingkup (K-15), sisa masa saldo pembuka aset pengembangan (K-28), dan pembagi semua memo. Pada masukan ini semuanya tidak nol, kecuali produktivitas yang kosong itu, sisa masa yang kosong itu, dan tugas terjadwal (pembagi memo kepatuhan pemeliharaan) untuk kebersihan, taman, dan pekerjaan tambahan.

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan): utilisasi kapasitas normal (K-31), jumlah jam orang semua lingkup (K-33), hari kalender, umur aset, masa sewa, dan masa amortisasi aset pengembangan yang diisi nol (K-28). Pada masukan ini semuanya tidak nol.
