## O. Pos rincian, akun TB laba rugi, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L2.E3.PDPT_NETO | Pendapatan neto E3 per produk dan kanal (K-14): kotor − potongan − klaim − retur, termasuk kanal internal `distribusi ritel sendiri`; **tidak** dikurangi eliminasi penjualan internal. |
| L2.E3.INPUT_UNIT | Input produksi per produk (K-21 butir 5): unit masuk rantai di tahap `penerimaan`, termasuk untuk produk jasa yang tidak melalui tahap itu; **tidak** dikurangi proses ulang (proses ulang hanya mengurangi bahan, K-24). |
| L2.E3.UTIL_PENENTU | Utilisasi tertinggi di antara empat tahap E3 (K-22), dari jam tersedia shift dasar; **tidak** memakai jam shift tambahan. |
| L2.E3.FAKTOR_SERAP | Faktor serap overhead tetap E3 (K-31), paling besar 1; **tidak** terkait faktor serap E10. |
| L2.E3.IDLE | Beban kapasitas menganggur E3 (K-31, K-32): bagian tetap pool E3 yang tidak terserap ditambah pool tanpa basis; **tidak** termasuk beban kapasitas menganggur E10. |
| L2.E3.UPAH_VARIABEL | Upah harian E3 (K-52 butir 1): jam orang di tahap berbasis JAM × tarif jam harian (+ borongan) × indeks upah × (1 + skenario upah); **tidak** termasuk biaya shift tambahan (K-22a). |
| L2.E3.PAKAI_M | Pemakaian per bahan E3 dalam satuan bahan (K-24): jumlah atas produk sesudah proses ulang dan selisih pemakaian; **tidak** termasuk target stok. |
| L2.E3.BELI_RP | Nilai pembelian bahan E3 (K-26): unit dibeli × harga sesudah kurs, refaksi, dan skenario, tanpa PPN; **tidak** termasuk biaya pasokan E10 atau perangkat E10. |
| L2.E3.SALDO_BAHAN | Saldo persediaan bahan E3 akhir bulan dalam rupiah (K-27), termasuk material pipa dan meter yang tidak bergerak; **tidak** termasuk persediaan perangkat E10. |
| L2.E3.ENERGI | Biaya energi proses per produk E3 (K-28), diindeks inflasi; **tidak** termasuk pool listrik instalasi (pool 4) dan bagian mengikuti kegiatannya. |
| L2.E3.POOL_GERAK_TOTAL | Jumlah bagian mengikuti kegiatan pool 4, 5, dan 6 E3 (K-29a); **tidak** termasuk bagian dasar pool itu dan tidak termasuk bagian mengikuti kegiatan E10. |
| L2.E3.OVH_PRODUK | Overhead per produk E3 (K-32): alokasi sepuluh pool (variabel + tetap terserap) + bagian mengikuti kegiatan; **tidak** termasuk beban kapasitas menganggur, energi proses, dan upah langsung. |
| L2.E3.UPAH_PRODUK | Upah langsung per produk E3 (K-33): biaya SDM LANGSUNG seluruhnya × porsi E3 menurut jam orang, termasuk upah harian dan biaya shift; **tidak** termasuk bagian E10. |
| L2.E3.BIAYA_PROD | Biaya produksi per produk E3 (K-34): bahan + upah langsung + energi + overhead − kredit ikutan; **tidak** termasuk perubahan barang dalam proses, retribusi, deplesi, dan provisi. |
| L2.E3.SALDO_WIP | Saldo barang dalam proses akhir per produk (K-34) = biaya produksi bulan itu × hari barang dalam proses ÷ hari kalender; **tidak** dilacak dalam unit. |
| L2.E3.HPP_UNIT | Biaya rata-rata per unit barang jadi E3 (K-35), sesudah perubahan barang dalam proses; sama dengan harga transfer gas dan air (K-16); **tidak** termasuk retribusi dan beban kapasitas menganggur. |
| L2.E3.HPP | Beban pokok per produk E3 (K-35) = volume jual semua kanal × biaya rata-rata per unit, termasuk gas dan air yang dijual ke E10; **tidak** dikurangi eliminasi. |
| L3.OPS78.RETRIBUSI_AIR | Retribusi air baku (K-17b) = pemakaian air baku × tarif retribusi; **tidak** termasuk harga air baku dan tidak masuk biaya produksi. |
| L2.E3.SALDO_ASET_LAIN | Saldo aset instalasi kelolaan E3 akhir bulan (K-17a) = awal + pengeluaran − deplesi; **tidak** termasuk register aset tetap lapis umum. |
| L2.E3.SALDO_PROVISI_LAIN | Saldo provisi pembongkaran E3 akhir bulan (K-17a) = awal + penambahan + akresi − realisasi; **tidak** termasuk provisi umum lapis umum. |
| L2.E3.IF_PDPT_INTERNAL | Penjualan internal E3 (K-242) = pendapatan neto kanal `distribusi ritel sendiri` × porsi internal; **tidak** termasuk jasa pihak ketiga. |
| L2.E3.IF_HPP | Beban pokok E3 yang dikirim ke lapis umum (K-37), sebelum eliminasi; termasuk retribusi, deplesi, penambahan provisi, dan beban kapasitas menganggur E3; **tidak** termasuk akresi provisi. |
| L2.E10.PEL_TAGIH | Pelanggan ditagih per golongan dan kanal (K-211 butir 4); **tidak** sama dengan pelanggan akhir, karena pelanggan baru hanya dihitung sebesar porsi bulan ditagih. |
| L2.E10.PDPT_PAKAI | Pendapatan pemakaian tarif blok (K-213) = pelanggan ditagih × tagihan pemakaian per pelanggan; **tidak** termasuk abonemen, kompensasi, dan diskon. |
| L2.E10.PDPT_KOMPENSASI | Kompensasi tarif dari pemerintah (K-214a) = volume tertagih × kompensasi per m3; **tidak** dikurangi diskon atau kredit SLA. |
| L2.E10.PDPT_PERANGKAT | Pendapatan pipa sambung bundel pada penyerahan (K-215a) = unit bundel × harga hasil alokasi; **tidak** sama dengan perangkat ditagih dan tidak dikurangi realisasi aset kontrak. |
| L2.E10.ASET_BUNDEL | Saldo aset kontrak bundel akhir (K-215a) = awal + pendapatan perangkat − perangkat ditagih − realisasi; **tidak** termasuk pendapatan belum ditagih. |
| L2.E10.PDPT_AKTIVASI | Pendapatan biaya sambung bulan itu (K-215b) = saldo ditangguhkan bulan lalu ÷ umur pelanggan; **tidak** termasuk biaya sambung yang ditagih bulan itu. |
| L2.E10.PDPT_NETO | Pendapatan neto E10 per golongan dan kanal (K-216): kotor (termasuk kompensasi, perangkat, biaya sambung, kedaluwarsa) − diskon − kredit SLA − realisasi bundel; **tidak** dikurangi iuran badan pengatur. |
| L2.E10.SALDO_MUKA | Saldo prabayar akhir (K-220); **tidak** termasuk biaya sambung ditangguhkan. |
| L2.E10.ASET_BELUM_TAGIH | Saldo pendapatan pascabayar belum ditagih (K-221), termasuk kompensasi; **tidak** termasuk pendapatan perangkat dan biaya sambung. |
| L2.E10.TAGIH | Tagihan terbit selain prabayar (K-222), sebelum PPN dan sebelum porsi internal; **tidak** termasuk kas prabayar diterima. |
| L2.E10.ASET_KOMISI | Saldo aset komisi sambungan akhir (K-223) = awal + dikapitalisasi − amortisasi; **tidak** termasuk komisi lapis umum (K-41). |
| L2.E10.PUNGUTAN | Iuran badan pengatur per golongan dan kanal (K-224) = pendapatan kotor × persen iuran kanal; **tidak** dihitung dari pendapatan neto. |
| L2.E10.HPP_PERANGKAT | Beban pokok perangkat bundel terjual (K-228 butir 3) = unit dijual × harga rata-rata persediaan; **tidak** termasuk pengadaan perangkat dipasang. |
| L2.E10.ASET_PERANGKAT | Nilai buku perangkat dipasang akhir (K-228 butir 5) = awal + pengadaan − penyusutan; **tidak** termasuk persediaan perangkat untuk dijual. |
| L2.E10.OVH_PLAN | Overhead per golongan E10 (K-235): alokasi delapan pool + bagian mengikuti kegiatan; **tidak** termasuk biaya per pemakaian, dukungan, iuran, dan beban kapasitas menganggur. |
| L2.E10.IDLE | Beban kapasitas menganggur E10 (K-234, K-235); **tidak** termasuk beban kapasitas menganggur E3. |
| L2.E10.IF_HPP | Beban pokok E10 yang dikirim ke lapis umum (K-237), termasuk biaya pasokan dari E3; **tidak** dikurangi eliminasi. |

### O.2 Isi akun TB laba rugi

Saldo TB akun laba rugi = jumlah arus Januari sampai bulan itu (tidak ada saldo pembuka laba rugi; horizon dalam satu tahun). Tanda mengikuti `KONTRAK.md`: debit positif, kredit negatif; pendapatan bersaldo kredit, kecuali akun potongan, klaim, dan retur (debit); beban bersaldo debit, kecuali KAPITALISASI_BIAYA dan BIAYA_DISERAP, akun pengurang beban yang bersaldo kredit. TB **tidak** memuat eliminasi penjualan internal: akun pendapatan E3 dan beban pokok kedua engine dicatat sebelum eliminasi (K-242); penjualan internal di `PENJUALAN` dan biaya pasokan di `K14_HPP_PASOKAN` saling menutup.

Biaya instalasi E3 (gaji, upah, BPJS, penyusutan, overhead, energi) dicatat penuh **menurut sifat** di akunnya masing-masing. Bagian yang dibebankan ke produk E3 dikeluarkan lagi lewat akun `BIAYA_DISERAP`, lalu kembali sebagai beban pokok di akun `HPP` saat produk terjual; selisih keduanya (di luar bahan) adalah perubahan barang dalam proses. Overhead dan biaya SDM E10 hanya tercatat menurut sifat, karena E10 tidak punya persediaan dan beban pokok per golongannya tidak punya akun sendiri. Jadi biaya kedua engine tidak tercatat dua kali, kecuali beban kapasitas menganggur.

| Akun | Engine atau lapis | Isi (arus bulanan yang dijumlah) |
|---|---|---|
| PENJUALAN | E3 | pendapatan kotor semua produk dan kanal E3, **termasuk** kanal internal (sebelum eliminasi) |
| POTONGAN, KLAIM, RETUR | E3 | K-11, K-12, K-13 |
| PDPT_SAMPINGAN, JUAL_KHUSUS, HPP_IKUTAN | E3 | nol (K-15, K-17) |
| HPP | E3 | beban pokok per produk E3 (K-35), termasuk gas dan air yang dijual ke E10 |
| IDLE | E3 + E10 | beban kapasitas menganggur E3 (K-31) + E10 (K-234) |
| BIAYA_DISERAP | E3 | − biaya konversi yang diserap ke persediaan = −(upah langsung E3 (K-33) + energi proses (K-28) + overhead per produk E3 (K-32: alokasi pool terserap + bagian mengikuti kegiatan)), jumlah semua produk E3 termasuk produk jasa. Pengurang beban: bertanda negatif (kredit), kumulatif sejak Januari. Dihitung dari **produksi** bulan itu, bukan penjualan. **Tidak** termasuk biaya bahan, beban kapasitas menganggur, dan biaya E10 mana pun; tidak dikurangi perubahan barang dalam proses |
| VARIANS, AFKIR | E3 (+ E10 untuk varians) | nol pada bulan BP |
| ENERGI | E3 | energi proses (K-28), menurut sifat |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | E3 | pool 4, 5, 6: bagian dasar + bagian mengikuti kegiatan |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | E3 | pool 7 sampai 10 |
| K3_DEPLESI, K3_BEBAN_PROVISI | E3 | deplesi aset kelolaan dan penambahan provisi (K-17a) |
| K3_AKRESI | E3 | akresi provisi (beban keuangan, K-17a) |
| K3_ROYALTI | E3 | retribusi air baku (K-17b) |
| K14_PDPT_LANGGANAN, K14_PDPT_PEMAKAIAN | E10 | abonemen (K-212) dan pendapatan pemakaian (K-213) |
| K14_PDPT_KOMPENSASI | E10 | kompensasi tarif (K-214a) |
| K14_PDPT_PERANGKAT, K14_POT_BUNDEL | E10 | pendapatan perangkat dan realisasi aset kontrak bundel (K-215a) |
| K14_PDPT_AKTIVASI | E10 | pendapatan biaya sambung (K-215b) |
| K14_PDPT_KEDALUWARSA | E10 | pendapatan saldo prabayar kedaluwarsa (K-220) |
| K14_POT_DISKON, K14_POT_SLA | E10 | diskon dan kredit SLA (K-214) |
| K14_HPP_PEMAKAIAN, K14_HPP_DUKUNGAN | E10 | biaya per pemakaian dan dukungan (K-229) |
| K14_HPP_PASOKAN | E10 | biaya pasokan dari E3 (K-229a), **sebelum** eliminasi |
| K14_HPP_PERANGKAT, K14_PENY_PERANGKAT | E10 | beban pokok pipa sambung dijual dan penyusutan perangkat dipasang (K-228) |
| K14_AMORT_PL | E10 | amortisasi perangkat lunak (K-229c) |
| K14_BEBAN_GARANSI, K14_HPP_PUNGUTAN | E10 | beban garansi (K-229d) dan iuran badan pengatur (K-224) |
| K14_OVH_PUSAT_DATA, K14_OVH_PEML_PLATFORM | E10 | pool 5 dan 7: bagian dasar + bagian mengikuti kegiatan |
| K14_OVH_KEAMANAN, K14_OVH_ASURANSI | E10 | pool 6 dan 8 |
| K14_KOMISI_AMORT | E10 | amortisasi komisi sambungan (K-223) |
| K14_PDPT_LISENSI, K14_PDPT_PEMELIHARAAN, K14_HPP_RUGI, K14_BEBAN_RD, K14_KOMISI_PERP | E10 | nol |
| KAPITALISASI_BIAYA | E10 | pengurang beban: biaya pengembangan yang dikapitalisasi ke perangkat lunak dalam pengembangan, semua fase (K-229b butir 4); bertanda negatif (kredit), kumulatif sejak Januari, tanpa saldo pembuka. **Tidak** termasuk komisi yang dikapitalisasi (K-223). Nol di masukan ini |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | lapis umum | kelima kelompok, sebelum dibagi ke engine (K-51 sampai K-55) |
| UPAH_HARIAN | lapis umum, dari E3 | upah harian E3 + biaya shift tambahan (K-52 butir 2) |
| IMBALAN, PROMOSI, CKPN_BEBAN, AMORT_PREPAID, JASA_MANAJEMEN | lapis umum | K-57, K-42, K-90, K-65, K-45 |
| GA_SEWA_KANTOR sampai GA_LAIN_UMUM | lapis umum | 14 pos beban umum tunai (K-45) |
| PENY, PENY_ROU | lapis umum | penyusutan register dan aset hak guna, semua tujuan (K-62, K-64) |
| BUNGA_BANK, BUNGA_SEWA, PDPT_BUNGA | lapis umum | K-70, K-71, K-64, K-100 |
| LABA_JUAL_ASET, LAIN_LAIN, PROVISI_BEBAN | lapis umum | K-63, K-100, K-67 |
| PAJAK_KINI, PAJAK_TANGGUHAN | lapis umum | K-83, K-85 |
| KIRIM, KOMISI, LISTING, PPH_FINAL, SELISIH_KURS, DERIVATIF_LR | lapis umum | nol di masukan ini |

`K3_BEBAN_HAK_BAHAN` (beban pokok ambil-atau-bayar bahan) dan akun neraca `K3_HAK_BAHAN` (uang muka hak ambil-atau-bayar bahan) bernilai nol karena blok itu kosong di paket ini (K-17).

**Kontrol TB** (berlaku tiap bulan):
1. Jumlah semua akun neraca = nol.
2. Jumlah semua akun laba rugi, termasuk `PAJAK_KINI` = − laba bersih kumulatif sejak Januari + saldo akun `IDLE`.

`IDLE` adalah satu-satunya akun reklasifikasi yang bernilai di paket ini. Isinya bagian overhead tetap E3 (K-31) dan E10 (K-234) yang tidak terserap, yang sudah tercatat di akun gaji, penyusutan, dan overhead, dan belum punya akun lawan. Karena itu hanya jumlah inilah yang tercatat dua kali di TB. Akun reklasifikasi E10 lain, `K14_BEBAN_RD`, nol di masukan ini.

### O.3 Pos memo yang tidak memengaruhi laporan

Pos analisis berikut adalah memo, rasio, cek, atau penjumlah ulang. Pos ini tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo di E3:**
- Kapasitas input per bulan (dengan dan tanpa shift tambahan), jam orang tersedia, kebutuhan operator per tahap, tahap penentu.
- Susut tak terpakai per tahap, unit keluar tahap, produk ikutan per tahap.
- Harga neto per unit, laba kotor per unit, dan margin per produk; bagian variabel beban pokok, upah variabel per produk, dan overhead variabel per produk. Bagian variabel beban pokok membagi dengan volume produksi (tidak dijaga).
- Selisih tarif borongan per produk (nol).
- Cek: kapasitas input, kapasitas jam mesin, jam orang, rendemen, neraca massa per tahap dan sepanjang rantai, kredit ikutan, mutasi bahan, barang jadi, ikutan, pita, cukai, cadangan, kemasan, alokasi habis. Cek massa hanya bermakna di bulan aktual.

**Memo di E10:**
- ARR = pelanggan akhir × abonemen setelah skenario × 12. ARR awal = pelanggan akhir bulan lalu × abonemen bulan lalu × 12; untuk Januari abonemen bulan lalu dibaca dari saldo awal. ARR hilang = pelanggan berhenti × abonemen bulan lalu × 12. Ekspansi = (pelanggan bulan lalu − berhenti) × (abonemen bulan itu − abonemen bulan lalu) × 12. Retensi pendapatan neto = (ARR awal − ARR hilang + ekspansi) ÷ ARR awal; nol bila ARR awal nol.
- Pendapatan berulang (K-216) dan pendapatan pascabayar (K-221) sebagai angka tersendiri.
- Laba kotor langsung per pelanggan; bagian variabel beban pokok dan overhead variabel per golongan.
- Utilisasi dan segmen penentu (K-230); volume tertagih total; susut jaringan dan persennya (K-229a).
- Kebutuhan orang tenaga layanan (K-229b).
- Cek: kapasitas segmen, kapitalisasi tidak melebihi biaya SDM, alokasi habis, mutasi perangkat.

**Memo di lapis khusus:**
- Ambil-atau-bayar pasokan: kekurangan volume terhadap minimum kontrak = minimum − pemakaian bahan, minimal nol; nilainya = kekurangan × harga bahan; bagian dapat ditebus kemudian (aset) dan sisanya (beban), serta per unit dipakai. **Belum dibukukan** (tidak masuk laporan).
- Selisih biaya pasang di atas biaya sambung ditagih: jumlah atas golongan dan kanal dari (jumlah biaya perolehan perangkat dipasang semua jenis − biaya sambung per pelanggan, minimal nol) × pelanggan baru. **Belum dibukukan.**
- Volume terjual, tarif rata-rata, porsi volume di blok progresif, abonemen per m3, volume per pelanggan per golongan.
- Biaya per m3 terjual per golongan = (beban pokok golongan + biaya pasokan per m3 × volume terjual golongan) ÷ volume terjual; laba kotor per m3. Biaya pasokan per m3 adalah satu tarif campuran gas dan air (K-229a), sehingga angka ini tidak menggambarkan biaya gas atau air masing-masing.
- Rendemen seluruh tahap per produk; utilisasi instalasi; biaya olah per m3 keluar; pemeliharaan jaringan per m3; penyusutan per m3 terjual; biaya sambung per pelanggan baru; hari tagih; retribusi per m3 terjual; pendapatan, utilisasi, dan biaya transmisi per m3 diangkut.
- Penjumlah ulang pos neraca dan laba rugi (persediaan bahan dan perangkat, beban pasokan, bahan kimia dan energi, pendapatan air dan gas, belum ditagih, kas, piutang, cadangan, kompensasi, aset dalam pengerjaan, biaya sambung ditangguhkan dan pendapatannya, uang jaminan, aset jaringan, pemeliharaan dan penyusutan jaringan, provisi pembongkaran, pendapatan dan biaya transmisi dan terminal).
- Cek porsi biaya bersama (= porsi E3 + porsi E10 − 1), cek kepemilikan kanal, dan cek volume pasok E3 terhadap volume masuk jaringan E10. Ketiganya nol di masukan ini.

Input lapis khusus yang hanya dipakai memo: L3.OPS78.VOL_MIN_KONTRAK, L3.OPS78.PORSI_TEBUS.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai:
- E3: susut terukur per tahap, pemakaian bahan menurut buku besar, biaya produksi menurut buku besar dan kartu biaya.
- E10: pelanggan dan pendapatan menurut sistem billing; saldo diterima di muka, persediaan perangkat, amortisasi, dan aset komisi menurut buku besar; susut menurut meter induk; beban pokok menurut buku besar dan kartu biaya.
- Lapis khusus: kehilangan menurut meter zona, volume pada tagihan pemasok, pendapatan menurut buku besar, aset ambil-atau-bayar menurut pemasok, volume uji meter, volume berita acara transmisi, dan stok opname bahan kimia.

Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L2.E3.SUSUT_UKUR, L2.E3.PAKAI_GL, L2.E10.PEL_BILLING, L2.E10.PDPT_BILLING, L2.E10.SALDO_MUKA_GL, L2.E10.PERSEDIAAN_GL, L2.E10.AMORT_GL, L2.E10.ASET_KOMISI_GL, L3.OPS78.SUSUT_UKUR_ZONA (mengisi L2.E10.SUSUT_METER; jangan mengisi L2.E10.SUSUT_METER), L3.OPS78.VOL_TAGIHAN_PEMASOK, L3.OPS78.PDPT_GL, L3.OPS78.ASET_TOP_PEMASOK, L3.OPS78.VOL_METER_UJI, L3.OPS78.VOL_BERITA_ACARA, L3.OPS78.STOK_OPNAME.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`). Lingkup `E3` dan `E10` mengisi dimensi engine itu; isinya menggantikan daftar di catatan baris DIMENSI lapis khusus.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kanal `c` | L1 | `ritel gas`, `ritel air`, `distribusi ritel sendiri`, `pengguna transmisi pihak ketiga`, `penyewa terminal pihak ketiga` (urutan ini) | kanal lapis umum (K-240) |
| kanal `c` | E3 dan E10 | kelima kanal yang sama | tiap engine hanya mengisi kanal miliknya (K-240) |
| produk `p` | E3 | `gas bumi olahan`, `air bersih olahan`, `jasa transmisi gas per volume`, `jasa transmisi gas kapasitas dipesan`, `jasa sewa tangki`, `jasa lewat terminal` | K-10 |
| tahap `s` | E3 | `penerimaan`, `pengolahan`, `transmisi`, `terminal` (**berurutan** hulu ke hilir); atribut basis upah `BULANAN`, `BULANAN`, `BULANAN`, `JAM` | K-20, K-21, K-52 |
| ikutan `b` | E3 | `produk ikutan olah tidak dipakai` | K-15, tidak hidup |
| bahan `m` | E3 | `gas dari pemasok`, `air baku`, `bahan kimia olah`, `material pipa dan meter` | K-24 sampai K-27 |
| energi `j` | E3 | `listrik instalasi`, `bahan bakar kompresor` | K-28 |
| kemasan `q` | E3 | `kemasan tidak dipakai` | K-17, tidak hidup |
| pool `g` | E3 | `upah tidak langsung instalasi`, `gaji staf instalasi`, `penyusutan instalasi dan jaringan`, `listrik instalasi`, `air instalasi`, `pemeliharaan mesin instalasi`, `pemeliharaan bangunan instalasi`, `rumah tangga instalasi`, `mutu dan laboratorium`, `asuransi instalasi` | sepuluh pool K-29, **berurutan** |
| golongan `o` | E10 | `rumah tangga gas`, `komersial dan industri gas`, `rumah tangga air`, `niaga dan industri air` | K-210 |
| blok `t` | E10 | `blok dasar`, `blok progresif` | urut dari volume rendah ke tinggi (K-213) |
| perangkat `v` | E10 | `meter pelanggan`, `pipa sambung pelanggan` | K-215a, K-228 |
| segmen `w` | E10 | `jaringan gas`, `jaringan air` | K-230 |
| jenis biaya `y` | E10 | `pemeliharaan jaringan distribusi`, `baca meter dan tagih` | K-229 |
| fase `h` | E10 | `fase teknologi tidak dipakai` | K-229b, tidak hidup |
| pool `g` | E10 | `biaya SDM operasi layanan`, `upah tidak langsung layanan`, `gaji staf layanan`, `penyusutan fasilitas layanan`, `pusat data tagihan`, `keamanan jaringan`, `pemeliharaan jaringan distribusi umum`, `asuransi jaringan` | delapan pool K-231, **berurutan** |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | `instalasi pengolahan gas dan air`, `pipa transmisi dan jaringan distribusi`, `perluasan jaringan pipa` (atribut `L1.11.TUJUAN=PABRIK`), `kendaraan operasional` (`JUAL`), `peralatan kantor` (`UMUM`) | K-60 sampai K-63 |
| sewa `l` | L1 | `tangki terminal sewaan`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E3.STASIUN, L2.E3.IKUTAN, L2.E3.PRODUK, L2.E3.KANAL, L2.E3.POOL, L2.E3.BAHAN, L2.E3.JENIS_ENERGI, L2.E3.KEMASAN, L2.E10.PAKET, L2.E10.KANAL, L2.E10.JENJANG, L2.E10.PERANGKAT, L2.E10.SEGMEN, L2.E10.JENIS_BIAYA, L2.E10.FASE, L2.E10.POOL (diisi lewat `anggota.csv` lingkup engine); L3.OPS78.PRODUK_E3, L3.OPS78.KANAL_E3, L3.OPS78.STASIUN_E3, L3.OPS78.IKUTAN_E3, L3.OPS78.BAHAN_E3, L3.OPS78.ENERGI_E3, L3.OPS78.KEMASAN_E3, L3.OPS78.POOL_E3, L3.OPS78.PAKET_E10, L3.OPS78.KANAL_E10, L3.OPS78.JENJANG_E10, L3.OPS78.PERANGKAT_E10, L3.OPS78.SEGMEN_E10, L3.OPS78.JENIS_BIAYA_E10, L3.OPS78.FASE_E10, L3.OPS78.POOL_E10 (catatannya diganti `anggota.csv`).

Hal yang berlaku untuk tabel di atas:
- Basis upah tahap ditulis dua kali dengan nilai sama: sebagai atribut anggota `s` dan sebagai isian lapis khusus `L3.OPS78.BASIS_UPAH_E3` (mengisi L2.E3.BASIS_UPAH; jangan mengisi L2.E3.BASIS_UPAH). Nilai teks ditulis persis `JAM`, `BORONG`, atau `BULANAN`.
- Penanda rute `L2.E3.TIDAK_LEWAT` diisi teks persis `YA` per pasangan produk dan tahap (K-21). Sel tanpa penanda berarti tahap dilalui.
- Dimensi `g` dipakai dua engine dengan nama pool berbeda; porsi variabel diisi menurut nama pool di lingkup engine masing-masing.
- Isian berdimensi `o,c` hanya bermakna pada pasangan golongan dan kanal yang sesuai (K-210 sampai K-216). Pasangan lain bernilai nol.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol). Pada masukan ini pembagi berikut bernilai nol:
- nilai rata-rata produk ikutan E3 (stok dan unit terbentuk nol, K-15): hasilnya nol, sehingga beban pokok ikutan nol;
- nilai rata-rata pita, pungutan melekat, cadangan, dan nilai neto kemasan E3: blok kosong, hasilnya nol (K-17).

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan). Pada masukan ini semuanya tidak nol, dan perhitungan tangan memakainya apa adanya:
- E3:
  - hasil kali rendemen efektif tahap hilir (K-21);
  - utilisasi kapasitas normal E3 (K-31);
  - jumlah jam orang semua produk (K-33);
  - jumlah biaya produksi semua produk (pembagi varians per produk, K-36);
  - volume produksi tiap produk (memo bagian variabel beban pokok);
  - hari kalender (barang dalam proses, target stok).
- E10:
  - umur pelanggan di **setiap** golongan (K-215a, K-215b, K-223);
  - harga jual berdiri sendiri perangkat + layanan berulang untuk setiap pasangan golongan dan jenis perangkat, termasuk meter (K-215a);
  - sisa umur perangkat dipasang setiap jenis (K-228);
  - umur manfaat perangkat lunak (K-229c);
  - jam operasi + jumlah jam fase (K-229b);
  - utilisasi kapasitas normal E10 (K-234).
- Lapis umum: hari kalender (dari `periode.csv`).

Pembagi lain dijaga di registry: harga rata-rata bahan dan perangkat, biaya rata-rata per unit barang jadi, harga bahan bila (1 − refaksi) nol, utilisasi tahap bila jam tersedia nol, shift tambahan bila jam per shift nol, alokasi pool bila jumlah basis nol (K-32, K-235), bagian mengikuti kegiatan bila jumlah basis nol (K-29a, K-232), utilisasi segmen bila kapasitas kosong (K-230), biaya pasokan per m3 bila volume masuk jaringan nol (K-229a), harga transfer bila (1 + skenario harga) nol (K-16), dan rasio memo.
