## O. Pos rincian, akun TB, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan (bukan kumulatif) menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan. Sel yang tidak punya isian (misalnya pemeriksaan klinik rujukan × kontrak korporasi) bernilai nol.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.OPS50.SAMPEL_UJI | Sampel masuk antrean uji per lini × pelanggan (K-12 butir 1), sesudah tolak sampel; dalam **sampel**, bukan parameter; **tidak** dikurangi order ditolak karena kapasitas; **tidak** termasuk sampel QC dan pekerjaan tanpa tagihan. |
| L3.OPS50.HENTI_PCT | Porsi waktu henti per instrumen (K-11) = (jam kalibrasi + jam henti) ÷ jam operasi kotor seluruh unit; pecahan; tidak memengaruhi laporan. |
| L3.OPS50.JAM_ANALIS_PARAM | Jam analis per parameter per lini (K-20) = preparasi per sampel ÷ parameter per sampel + jam run; **sebelum** porsi pekerjaan ulang, QC, dan tunggu; **tidak** termasuk jam verifikasi dan jam instrumen. |
| L3.OPS50.JAM_SAMPLING_PARAM | Jam petugas sampling per parameter per lini (K-20) = jam per order ÷ (sampel per order × parameter per sampel); **sebelum** porsi pekerjaan ulang, QC, dan tunggu. |
| L3.OPS50.PORSI_QC | Porsi QC per lini (K-20) = sampel QC ÷ sampel per batch; pembagi **tidak** memuat sampel QC; pecahan. |
| L3.OPS50.KM_PER_PARAM | Jarak perjalanan per parameter per lini (K-26), dalam km; **bukan** rupiah dan belum dikalikan volume. |
| L3.OPS50.GAS_PER_PARAM | Gas instrumen per parameter per lini (K-23) = injeksi × gas per injeksi; **sebelum** pekerjaan ulang dan kedaluwarsa; nol untuk lini tanpa injeksi. |
| L2.E8.JAM_TERSEDIA | Jam tersedia **reguler** per peran (K-10); termasuk pekerja harian; **tidak** termasuk jam lembur terencana. |
| L2.E8.VOL_KERJA_P | Parameter dikerjakan per lini (K-12) = ditagih + tanpa tagihan; **tidak** termasuk parameter ditolak, sampel QC, dan pekerjaan ulang. |
| L2.E8.PDPT_KOTOR | Pendapatan kotor per lini × pelanggan (K-13), **sebelum** diskon kontrak dan potongan SLA; **tidak** termasuk penagihan ulang perjalanan dan pekerjaan tanpa tagihan. |
| L2.E8.POTONGAN_SLA | Potongan SLA per lini × pelanggan (K-14) = persen × (kotor − diskon); **tidak** termasuk diskon kontrak; angka positif (pengurang pendapatan). |
| L2.E8.PDPT_NETO | Pendapatan neto per lini × pelanggan (K-16) = kotor − diskon − potongan SLA; **tidak** termasuk penagihan ulang perjalanan; **tidak** dikurangi komisi, uang muka, dan bagian yang belum ditagih. |
| L2.E8.PDPT_TAGIH_DINAS | Pendapatan penagihan ulang perjalanan per lini (K-15), hanya atas parameter yang ditagih, tanpa PPN; **tidak** termasuk perjalanan pekerjaan tanpa tagihan; terpisah dari pendapatan neto, tetapi ikut pendapatan bersih laporan. |
| L2.E8.ASET_BELUM_TAGIH | **Saldo** aset kontrak per pelanggan (K-19 butir 1), tanpa PPN; bukan kenaikannya. |
| L2.E8.DIAKUI_DARI_MUKA | Bagian pendapatan bulan itu yang dilunasi dari uang muka, per pelanggan (K-19 butir 3); **termasuk** pengakuan saldo pembuka; **bukan** tambahan pendapatan. |
| L2.E8.PDPT_MUKA | **Saldo** liabilitas kontrak per pelanggan (K-19 butir 4); bukan uang muka yang diterima bulan itu. |
| L2.E8.TAGIHAN | Dasar tagihan per pelanggan (K-19 butir 5), **tanpa** PPN; **tidak** termasuk penagihan ulang perjalanan dan uang muka diterima. |
| L2.E8.IF_DASAR_PPN | Dasar PPN keluaran per pelanggan (K-19 butir 6) = dasar tagihan + uang muka kontrak diterima bulan itu; **sebelum** dikali porsi kena PPN (jadi klinik mitra ditulis penuh) dan **bukan** PPN-nya; **tidak** termasuk penagihan ulang perjalanan dan saldo pembuka uang muka. |
| L2.E8.JAM_DIBUTUHKAN | Jam dibutuhkan per peran (K-21): tertagih + tanpa tagihan + ulang + QC + tunggu; **tidak** termasuk jam menganggur dan **tidak** dibatasi kapasitas. |
| L2.E8.UTIL_PENENTU | Utilisasi total terbesar di antara ketiga peran (K-21), penyebut jam reguler **tanpa** lembur; **bukan** utilisasi tertagih dan tidak dibatasi 1. |
| L2.E8.TERSERAP_PCT | Porsi kapasitas orang terserap (K-21), ketiga peran digabung, penyebut **dengan** lembur, paling besar 1; dipakai upah, **bukan** faktor serap overhead. |
| L2.E8.JAM_ORANG_P | Jam orang per lini (K-22), ketiga peran, **termasuk** ulang, QC, tunggu, dan pekerjaan tanpa tagihan. |
| L2.E8.JAM_ALAT_P | Jam instrumen per lini (K-22), semua instrumen, termasuk pekerjaan ulang dan tanpa tagihan; **tidak** termasuk QC, tunggu, kalibrasi, dan waktu henti. |
| L2.E8.PAKAI | Pemakaian per lini × bahan (K-23) dalam satuan, termasuk pekerjaan ulang dan kedaluwarsa; **tidak** termasuk kebutuhan sampel QC; **bukan** rupiah. |
| L2.E8.BELI_RP | Nilai pembelian per bahan (K-24) = jumlah dibeli × harga beli bulan itu, tanpa PPN; **bukan** nilai dipakai. |
| L2.E8.HARGA_RATA | Harga rata-rata tertimbang per bahan (K-25); **bukan** harga beli bulan itu. |
| L2.E8.SALDO_BAHAN | **Saldo** Rp persediaan per bahan (K-25). |
| L2.E8.BIAYA_DINAS | Biaya perjalanan sampling per lini (K-26), sesudah indeks inflasi, **bruto** (tidak dikurangi penagihan ulang) dan termasuk pekerjaan tanpa tagihan; **tidak** termasuk upah petugas sampling dan pool kendaraan. |
| L2.E8.BIAYA_SUBKON | Biaya subkontraktor per lini (K-27), sesudah indeks inflasi; **tidak** termasuk biaya langsung lain. |
| L2.E8.KAPITAL_PENGEMBANGAN | Biaya SDM TIDAK_LANGSUNG dan STAF_PABRIK yang dikapitalisasi **bulan itu** (K-28); bukan saldo. |
| L2.E8.AMORT_PENGEMBANGAN | Amortisasi bulan itu (K-28) atas kapitalisasi sejak Januari 2027, termasuk kapitalisasi bulan itu; amortisasi saldo pembuka nol karena sisa masanya kosong. |
| L2.E8.SALDO_PENGEMBANGAN | **Saldo** aset pengembangan (K-28), termasuk saldo pembuka 150 juta yang tidak berkurang. |
| L2.E8.UPAH_VARIABEL | Upah harian (K-52); **tidak** termasuk gaji bulanan, lembur, THR, bonus, dan BPJS; engine tanpa biaya shift. |
| L2.E8.OVH_GERAK | Overhead mengikuti kegiatan per lini (K-29a), jumlah bagian bertarif pool 4, 5, dan 7; **tidak** termasuk bagian dasar pool. |
| L2.E8.FAKTOR_SERAP | Faktor serap (K-31) = utilisasi peran penentu ÷ 0,85, paling besar 1. |
| L2.E8.IDLE | Beban kapasitas menganggur (K-31) = bagian tetap sepuluh pool (bagian dasar) yang tidak terserap; **tidak** termasuk bagian mengikuti kegiatan dan beban tenaga menganggur. |
| L2.E8.OVH_PRODUK | Overhead per lini (K-32) = alokasi (variabel + tetap terserap) sepuluh pool + bagian mengikuti kegiatan; **tidak** termasuk beban kapasitas menganggur, upah langsung, dan amortisasi pengembangan. |
| L2.E8.UPAH_PRODUK | Upah langsung per lini (K-33) = biaya SDM LANGSUNG (gaji, lembur, upah harian, THR, bonus, BPJS) × porsi terserap × porsi jam orang lini; **tidak** termasuk beban tenaga menganggur. |
| L2.E8.BENCH | Beban tenaga menganggur (K-33) = biaya SDM LANGSUNG × (1 − porsi terserap); satu angka untuk semua peran. |
| L2.E8.HPP | Beban pokok per lini (K-37) = bahan + upah langsung + perjalanan sampling + subkontraktor + biaya langsung lain + overhead; **tidak** termasuk beban kapasitas menganggur, beban tenaga menganggur, dan amortisasi pengembangan. |

### O.2 Isi akun TB

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. TB dicatat **menurut sifat**: biaya SDM dan penyusutan dicatat di akun SDM dan penyusutan, bukan di akun beban pokok, dan beban kapasitas menganggur serta beban tenaga menganggur dicatat lagi di akunnya sendiri walau isinya sudah ada di akun sifat. Nilai bahan yang dipakai dicatat di akun K8_HPP, dan biaya SDM yang dikapitalisasi dikurangkan lewat akun KAPITALISASI_BIAYA (akun SDM-nya sendiri tetap penuh). Karena itu jumlah semua akun laba rugi TB = −(laba bersih kumulatif) + saldo akun IDLE + saldo akun K8_BENCH; laba rugi laporan dihitung dari K-100, bukan dari jumlah akun. Paket ini satu engine; tidak ada eliminasi.

| Akun | Isi (arus bulanan yang dijumlah) |
|---|---|
| K8_PDPT_JASA | pendapatan **kotor** semua lini dan pelanggan (K-13), sebelum diskon dan potongan SLA; kredit |
| POTONGAN | diskon kontrak (K-14); debit |
| K8_POT_SLA | potongan SLA (K-14); debit |
| K8_PDPT_ULANG | pendapatan penagihan ulang perjalanan (K-15); kredit |
| JUAL_KHUSUS | beban penjualan khusus engine (K-18), tanpa komisi |
| K8_HPP | nilai bahan yang dipakai saja: biaya bahan semua lini dan keempat bahan (K-25); **tidak** memuat upah, perjalanan, overhead, dan unsur beban pokok lain; debit |
| K8_DINAS, K8_SUBKON, K8_LAIN | biaya perjalanan sampling bruto (K-26); subkontraktor; biaya langsung lain (K-27) |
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
| CKPN_BEBAN | beban (pemulihan) kerugian piutang (K-90); arus Januari dan Februari kredit |
| KIRIM | nol (K-40) |
| KOMISI, PROMOSI, LISTING | K-41, K-42, K-43 |
| GA_SEWA_KANTOR, GA_UTIL_KANTOR, GA_KOMUNIKASI, GA_ATK, GA_PROFESIONAL, GA_TI, GA_BANK | beban umum tunai yang diisi (K-45), kedua departemen dijumlah; tujuh akun GA lain nol |
| JASA_MANAJEMEN | alokasi biaya bersama (K-45) |
| AMORT_PREPAID | K-65 |
| PENY, PENY_ROU | penyusutan aset tetap dan aset hak guna, semua tujuan (K-62, K-64); tanpa amortisasi pengembangan |
| BUNGA_BANK, BUNGA_SEWA | bunga kedua fasilitas (K-70, K-71); bunga sewa (K-64) |
| PDPT_BUNGA | input bulanan; kredit |
| LAIN_LAIN | input lain-lain (K-100); kredit |
| LABA_JUAL_ASET | laba (rugi) pelepasan aset tetap (K-63); di masukan ini laba di Maret, jadi **kredit** |
| PROVISI_BEBAN | K-67 |
| PAJAK_KINI, PAJAK_TANGGUHAN | K-83, K-85 (beban = debit) |
| PPH_FINAL, SELISIH_KURS, DERIVATIF_LR | nol |
| ELIMINASI, MAP | tidak muncul di TB paket ini |
| PPN_MASUK | akun aset tanpa saldo sendiri: jumlah PPN masukan sejak Januari (K-81); debit |
| UTANG_PPN | − (saldo PPN bertanda K-82 + saldo akun PPN_MASUK) |
| PPH25 | akun aset tanpa saldo sendiri: jumlah PPh 25 dibayar sejak Januari (tanpa PPh 29); debit |
| UTANG_PPH | − (utang PPh bertanda K-84 + saldo akun PPH25) |
| K8_ASET_KONTRAK, K8_LIAB_MUKA | saldo aset kontrak; − saldo liabilitas kontrak (K-19), semua pelanggan |
| K8_PERS_HABIS, K8_UM_DINAS | saldo keempat bahan (K-25); saldo uang muka dinas (K-26) |
| UTANG_GAJI | − utang gaji kelima kelompok, **termasuk** LANGSUNG (K-56) |
| K18_ASET_PENGEMBANGAN | saldo aset pengembangan (K-28) |
| SALDO_LABA | − saldo laba akhir bulan (K-72); **sudah memuat** laba tahun berjalan dan dividen |
| akun neraca lain | saldo neraca pos itu (aset debit, liabilitas dan ekuitas kredit): KAS, PIUTANG (bruto), CKPN (kredit), UM_BELI, PREPAID, ASET_TETAP, AKUM (kredit), ADP, ROU, ASET_PAJAK_TANGGUHAN (bertanda; kredit di Maret), UTANG_USAHA, UTANG_LAIN, AKRUAL, UTANG_BPJS, UTANG_THR, UTANG_BONUS, LIAB_IMBALAN, PROVISI, UTANG_BANK (kedua fasilitas), LIAB_SEWA, MODAL, AKUM_OCI (bertanda; debit di Maret) |
| UM_JUAL, PIUTANG_TALANGAN, KAS_DIBATASI_LAIN, DERIVATIF, UTANG_PPH_FINAL | nol |

### O.3 Pos memo yang tidak memengaruhi laporan

Pos berikut adalah memo, rasio, cek, atau penjumlah ulang. Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo engine:** jam instrumen tersedia, utilisasi instrumen, dan cek kapasitas instrumen; jam menganggur per peran, utilisasi tertagih dan utilisasi total per peran, nama peran penentu, cek kapasitas jam orang, kebutuhan orang per peran, cek pembagian orang per peran; harga bersih, biaya, upah, dan margin per parameter ditagih, markup atas biaya tenaga, rasio biaya karyawan; bagian variabel beban pokok; cek mutasi persediaan bahan dan cek alokasi.

**Memo lapis khusus:** nilai parameter yang ditolak karena kapasitas; pendapatan, biaya perjalanan, upah, bahan, penyusutan, biaya, dan margin per sampel; margin per parameter; biaya bahan per injeksi; penyusutan per jam instrumen; biaya tenaga langsung per jam tersedia; jam ulang dan QC; umur stok reagen; serta penjumlah ulang pendapatan, beban analis, beban bahan, beban penyusutan instrumen, beban sampling, persediaan, piutang, dan pendapatan diterima di muka.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai: jam tertagih dan jam dibayar, pendapatan, pemakaian bahan, biaya SDM langsung menurut buku besar, upah per lini menurut kartu biaya, stok reagen menurut kartu, nilai laporan hasil uji terbit, serta order selesai, terbit, dan tepat waktu.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL, L1.16.MAP_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L2.E8.JAM_TERTAGIH_AKTUAL, L2.E8.JAM_DIBAYAR_AKTUAL, L2.E8.PDPT_GL, L2.E8.PAKAI_GL, L2.E8.BIAYA_SDM_GL, L2.E8.UPAH_KARTU, L3.OPS50.STOK_REAGEN_AKTUAL, L3.OPS50.NILAI_LHU_AKTUAL, L3.OPS50.ORDER_SELESAI_AKTUAL, L3.OPS50.ORDER_TERBIT_AKTUAL, L3.OPS50.ORDER_TEPAT_AKTUAL, dan pembanding biaya layanan di K-36.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota). Lingkup `E8` mengisi dimensi engine dan menggantikan daftar di catatan baris DIMENSI lapis khusus. Anggota engine tidak punya atribut.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| lini jasa `p` | E8 | `uji air dan lingkungan`, `uji pangan dan pakan`, `uji mikrobiologi`, `kalibrasi alat`, `pemeriksaan klinik rujukan` | K-12 sampai K-37 |
| jenis pelanggan `c` | E8 | `kontrak korporasi`, `pelanggan per order`, `instansi pemerintah`, `klinik mitra` | dipakai bersama lapis umum; K-12 sampai K-19, K-41, K-43, K-80, K-90 |
| peran `r` | E8 | `analis laboratorium`, `petugas sampling`, `penyelia mutu` | K-10, K-20, K-21; nama dirujuk rumus, wajib persis |
| instrumen `s` | E8 | `kromatograf gas`, `kromatograf cair`, `spektrometer serapan atom`, `spektrometer plasma`, `inkubator mikrobiologi` | K-11, K-22 |
| bahan `m` | E8 | `reagen kimia`, `standar acuan`, `gas instrumen`, `kolom dan filter` | K-23 sampai K-25; nama dirujuk rumus, wajib persis |
| pool `g` | E8 | `upah tidak langsung`, `gaji staf penyelia`, `penyusutan peralatan layanan`, `pemeliharaan dan kalibrasi peralatan`, `kendaraan operasional`, `akreditasi dan lisensi layanan`, `utilitas operasi`, `asuransi operasi dan tanggung gugat`, `pelatihan dan sertifikasi personel`, `pemeliharaan fasilitas operasi` (**wajib sepuluh, berurutan** seperti tabel K-29) | K-29 sampai K-32 |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | K-50; dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan`, `SDM dan umum` | K-45 |
| aset `a` | L1 | `peralatan uji lama`, `kendaraan operasi`, `peralatan laboratorium baru` (ketiganya `PABRIK`; yang terakhir belanja Jan dan Feb, siap Februari), `kendaraan pemasaran` (`JUAL`; dilepas Maret), `peralatan kantor` (`UMUM`); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `gedung laboratorium`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E8.JASA, L2.E8.KANAL, L2.E8.PERAN, L2.E8.SUMBER_DAYA, L2.E8.BAHAN, L2.E8.POOL (lewat `anggota.csv` lingkup E8); L3.OPS50.JASA, L3.OPS50.KANAL, L3.OPS50.PERAN, L3.OPS50.INSTRUMEN, L3.OPS50.BAHAN (catatannya diganti `anggota.csv`).
Input (daftar anggota lapis umum): L1.10.DEPT, L1.10.TUJUAN, L1.18.ENTITAS.

Hal yang berlaku untuk tabel di atas:
- Di `isian.csv`, periode `*` berarti semua bulan; indeks dua dimensi ditulis `p=...|c=...`.
- Kombinasi lini × pelanggan tanpa isian: uji air dan lingkungan, uji pangan dan pakan, dan kalibrasi alat × klinik mitra; uji mikrobiologi × instansi pemerintah; pemeriksaan klinik rujukan × kontrak korporasi dan × instansi pemerintah. Semua nilainya nol.
- Isian teks lain: status `BP`; tujuan aset, tanggal perolehan, bulan siap, dan bulan lepas (`YYYY-MM`); mulai sewa. Tujuan aset, tujuan sewa, dan jenis fasilitas tertulis di `anggota.csv` **dan** `isian.csv` dengan nilai yang sama.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol): parameter per sampel (K-20, K-23), sampel per order × parameter per sampel (K-20, K-26), sampel per batch (K-20), jam operasi kotor instrumen (K-11), jam tersedia reguler per peran dan jumlah jam kapasitas (K-21), stok lalu + jumlah dibeli (K-25), jumlah basis bagian mengikuti kegiatan (K-29a), jumlah basis tiap pool (K-32; bila nol, isi pool masuk beban menganggur), unit dikerjakan per lini (K-15), sisa masa saldo pembuka aset pengembangan (K-28; kosong), dan pembagi semua memo. Pada masukan ini semuanya tidak nol, kecuali sisa masa itu dan injeksi uji mikrobiologi dan kalibrasi alat di memo biaya bahan per injeksi (nilainya nol).

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan): utilisasi kapasitas normal (K-31), jumlah jam orang semua lini (K-33), hari kalender, umur aset, masa sewa, dan masa amortisasi aset pengembangan yang diisi nol (K-28). Pada masukan ini semuanya tidak nol.
