## O. Pos memo, isi akun TB laba rugi, dan definisi pos rincian

### O.1 Pos yang tidak memengaruhi laporan
Pos berikut adalah memo, analisis, atau cek, dan tidak masuk KUNCI kecuali yang tercantum di `POS-RINCI.csv`:
- di engine: kapasitas per bulan (dengan dan tanpa shift tambahan), jam tersedia termasuk shift tambahan, cek kapasitas unit, mesin, dan jam orang, kebutuhan operator per stasiun, stasiun penentu, unit terjual per produk, unit retur, harga bersih per unit, laba kotor dan margin per unit, bagian variabel beban pokok dan overhead variabel per produk, cek alokasi habis, cek upah langsung habis terbagi, cek mutasi bahan dan barang jadi (saldo Rp = unit × harga rata-rata), dan cek pemakaian lawan buku besar;
- di lapis khusus: utilisasi per stasiun (sama dengan utilisasi K-22), selisih pemakaian bahan dalam rupiah, analisis per pcs (harga bersih, beban pokok, bahan, bahan bulk, bahan kemasan, upah, energi, overhead, konversi, barang dalam proses, margin, penyusutan pabrik per unit menurut jam mesin, biaya tunai per unit), biaya mutu per pcs, biaya kapasitas menganggur dan persediaan total (jumlah ulang), volume jual per SKU, output per jam mesin lini filling, dan cek berat batangan;
- lapis umum: analisis kontribusi (biaya variabel, biaya tetap, rasio kontribusi, titik impas, DOL, margin keamanan) dan cek jumlah orang (jumlah orang LANGSUNG + pekerja harian lawan kebutuhan operator).

Pembanding aktual (surat jalan dan kuantitas diterima, pemakaian bahan aktual, berat batangan aktual, kg bulk dibuat, terisi, dibuang, dan sisa di tangki, kemasan keluar gudang, terpakai, dan reject, mutasi barang jadi menurut GL, input, hasil baik, dan reject fisik, penjualan bruto menurut GL, kelompok akun GL dan overhead menurut GL) kosong pada bulan BP, dan cek yang merujuknya tidak dinilai.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L3.PRD25.SJ_AKTUAL, L3.PRD25.TERIMA_AKTUAL, L3.PRD25.PAKAI_AKTUAL, L3.PRD25.BERAT_BATANG_AKT, L3.PRD25.KG_BULK_DIBUAT, L3.PRD25.KG_TERISI, L3.PRD25.KG_DIBUANG, L3.PRD25.KG_SISA_TANGKI, L3.PRD25.KEMASAN_KELUAR, L3.PRD25.KEMASAN_TERPAKAI, L3.PRD25.KEMASAN_REJECT, L3.PRD25.GL_MUTASI_JADI, L3.PRD25.INPUT_FISIK, L3.PRD25.BAIK_FISIK, L3.PRD25.REJECT_FISIK, L3.PRD25.PDPT_GL, L3.PRD25.KELOMPOK_GL, L2.E2.GARANSI_PAKAI_GL.

### O.2 Isi akun TB laba rugi
Saldo akun laba rugi di neraca saldo akhir bulan adalah **jumlah kumulatif Januari sampai bulan itu** (tahun berjalan; saldo pembuka akun laba rugi nol). Tanda: debit positif, kredit negatif. Akun pendapatan bersaldo kredit (negatif); potongan, klaim, dan retur bersaldo debit (positif); akun beban bersaldo debit; akun pengurang beban bersaldo kredit (negatif). Paket ini satu engine, tanpa eliminasi. Isi tiap akun yang bisa dihitung:

| Akun | Isi per bulan (dijumlah kumulatif) |
|---|---|
| PENJUALAN | pendapatan kotor semua produk × kanal (K-10), kredit |
| POTONGAN | potongan dagang semua produk × kanal (K-11), debit |
| KLAIM | klaim pelanggan (K-12), debit |
| RETUR | retur penjualan (K-13), debit |
| PDPT_SAMPINGAN | penjualan afal semua produk (K-15), kredit |
| HPP | beban pokok semua produk = volume jual × biaya per unit (K-35); **tidak** termasuk afkir dan beban kapasitas menganggur |
| AFKIR | afkir semua produk (K-35) |
| IDLE | beban kapasitas menganggur (K-31) |
| BIAYA_DISERAP | pengurang beban: biaya konversi pabrik yang bulan itu dibebankan ke produk dan masuk barang dalam proses, semua produk = upah langsung per produk (K-33, ketiga bagian, termasuk biaya shift tambahan) + energi proses (K-28) + overhead per produk (K-32: alokasi pool variabel dan tetap terserap + bagian mengikuti kegiatan K-29a). **Tidak termasuk** biaya bahan dan beban kapasitas menganggur. Nilainya menurut **produksi** bulan itu, bukan penjualan. Bersaldo **kredit**, ditulis negatif |
| KAPITALISASI_BIAYA | pengurang beban: biaya SDM pabrik yang dikapitalisasi menjadi aset pengembangan produk; nol di paket ini karena porsi dikapitalisasi kosong (K-17). Biaya konversi yang masuk persediaan **bukan** di akun ini, melainkan di BIAYA_DISERAP |
| VARIANS | varians produksi (nol, K-36) |
| ENERGI | energi proses semua produk (K-28) |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | biaya pool 4, 5, 6: bagian dasar **+** bagian mengikuti kegiatan (K-29, K-29a) |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | biaya pool 7–10 (K-29) |
| GAJI_POKOK | gaji bulanan (termasuk lembur) **semua lima kelompok** (K-51) |
| UPAH_HARIAN | upah harian dan borongan kelompok LANGSUNG **termasuk biaya shift tambahan** (K-52) |
| THR, BONUS | akrual THR dan bonus semua kelompok (K-53, K-54) |
| BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | iuran perusahaan per program, semua kelompok (K-55) |
| IMBALAN | beban imbalan kerja (K-57) |
| KIRIM, KOMISI, PROMOSI, LISTING | K-40 sampai K-43 |
| CKPN_BEBAN | beban kerugian piutang (K-90) |
| JUAL_KHUSUS | beban penjualan khusus engine (nol) |
| GA_SEWA_KANTOR, GA_PROFESIONAL, GA_ATK, dan GA_ lain | beban umum tunai per pos (K-45); pos tanpa dasar bernilai nol |
| JASA_MANAJEMEN | alokasi biaya bersama antarentitas (nol) |
| AMORT_PREPAID | amortisasi biaya dibayar di muka (K-65) |
| PENY | penyusutan **semua** aset tetap, semua tujuan (K-62), termasuk yang dibebankan lewat pool 3 |
| PENY_ROU | penyusutan aset hak guna (K-64) |
| BUNGA_BANK | bunga pinjaman berjangka dan revolver (K-70, K-71) |
| BUNGA_SEWA | bunga sewa (K-64) |
| PDPT_BUNGA | pendapatan bunga, kredit |
| LABA_JUAL_ASET | laba (rugi) pelepasan aset (K-63); laba bersaldo kredit |
| LAIN_LAIN | pendapatan (beban) lain-lain dari input; pendapatan bersaldo kredit |
| PROVISI_BEBAN | beban provisi (nol) |
| PAJAK_KINI | beban pajak kini (K-83); kumulatifnya sama dengan PPh badan tahun berjalan |
| PAJAK_TANGGUHAN, PPH_FINAL, SELISIH_KURS, DERIVATIF_LR | nol di paket ini |
| BEBAN_NRV dan akun blok netral (cukai, garansi, pengembangan, hak pengembalian, royalti) | nol (K-17) |

Biaya pabrik dicatat **menurut sifatnya** di akun SDM, penyusutan, overhead, dan energi. Bagian yang bulan itu dibebankan ke produk dikeluarkan lagi dari beban lewat akun pengurang BIAYA_DISERAP karena menjadi persediaan, lalu menjadi beban lewat HPP dan AFKIR pada saat barangnya terjual atau dihapus. Jadi biaya konversi **tidak** tercatat dua kali. Yang masih tercatat ulang hanya beban kapasitas menganggur: biayanya sudah ada di akun menurut sifat dan muncul sekali lagi di IDLE, akun reklasifikasi yang belum punya akun lawan. Laporan laba rugi tetap dihitung dari kebijakan K-100, bukan dari TB.

Hubungan kontrol neraca saldo setiap akhir bulan:
- Jumlah semua akun neraca = nol; akun SALDO_LABA di TB sudah memuat laba tahun berjalan.
- Jumlah semua akun laba rugi (kumulatif, debit positif) = − laba bersih kumulatif + saldo IDLE. IDLE satu-satunya akun reklasifikasi tanpa akun lawan di paket ini; tanpa IDLE, jumlah akun laba rugi sama dengan minus laba bersih kumulatif.
- Besar BIAYA_DISERAP (tanpa tanda) = biaya SDM kelompok LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK (K-58) + penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64) + ketujuh akun OVH_ + ENERGI − IDLE, semuanya kumulatif.
- HPP + AFKIR = biaya bahan yang dipakai (K-27) + besar BIAYA_DISERAP − kenaikan saldo barang dalam proses dan barang jadi sejak saldo pembuka, semuanya kumulatif. Karena itu BIAYA_DISERAP tidak sama dengan bagian konversi di beban pokok; selisihnya adalah perubahan persediaan.

### O.3 Definisi pos rincian (`POS-RINCI.csv`)
Satu kalimat per pos; nilai per bulan (bukan kumulatif), Rp tanpa PPN.
- **Unit masuk stasiun** (p, s): unit produk yang masuk stasiun menurut K-21a, nol di stasiun yang tidak dilewati; rework tidak mengubah unit (hanya bahan, K-25).
- **Unit keluar stasiun** (p, s): unit masuk × (1 − reject stasiun); nol di stasiun yang tidak dilewati.
- **Input produksi setara unit** (p): volume produksi ÷ hasil kali (1 − reject) stasiun yang dilewati (K-21a); tidak dikurangi rework.
- **Produksi barang bagus** (p): volume produksi K-23, termasuk unit pengganti barang yang dihapus.
- **Unit barang jadi dihapus** (p): stok barang jadi awal bulan × persen penghapusan (K-23).
- **Stok barang jadi akhir** (p): unit, sesudah dikurangi penjualan dan unit dihapus (K-23).
- **Jam mesin tersedia** (s): jam tersedia shift dasar K-20, **tidak** termasuk shift tambahan.
- **Jam mesin dibutuhkan** (s): jumlah unit masuk × jam mesin per unit masuk atas produk (K-22).
- **Jam mesin per produk** dan **jam orang per produk** (p): jumlah atas semua stasiun (K-22).
- **Utilisasi stasiun penentu** (pecahan): utilisasi tertinggi terhadap jam tersedia shift dasar (K-22), boleh di atas 1; tidak memakai jam shift tambahan.
- **Faktor serap overhead tetap** (pecahan): K-31, paling tinggi 1.
- **Shift tambahan yang dibuka** (s): bilangan bulat K-22a.
- **Biaya shift tambahan** (s) dan **biaya shift tambahan per produk** (p): K-22a dan K-33 butir 2; termasuk indeks upah.
- **Pendapatan kotor** dan **pendapatan bersih** (p, c): K-10 dan K-14; pendapatan bersih sesudah potongan, klaim, dan retur; tidak termasuk penjualan afal.
- **Penjualan produk KW** (p): penjualan afal K-15.
- **Bahan bulk per pcs termasuk overfill** (p) dan **karton per pcs** (p): resep K-24 (kg bulk per pcs; karton per pcs), sebelum selisih pemakaian dan rework.
- **Harga landed per satuan diterima** (m): K-26 butir 1, sebelum skenario bahan; Rp per satuan bahan (kg atau unit) meskipun label satuannya Rp/kg.
- **Pemakaian rencana** (p, m) dan **pemakaian per bahan** (m): satuan bahan, sesudah rework dan selisih pemakaian (K-25).
- **Nilai pembelian bahan** (m): pembelian satuan × harga bahan (K-26), tanpa PPN.
- **Harga rata-rata tertimbang** (m) dan **saldo persediaan bahan** (m): K-27.
- **Upah harian dan borongan** (tanpa dimensi): jumlah upah jam di stasiun berbasis JAM dan borongan di stasiun berbasis BORONG semua produk (K-33 butir 1), **tidak termasuk biaya shift tambahan**; biaya shift baru ditambahkan pada angka yang diserahkan ke lapis umum (K-38, akun UPAH_HARIAN).
- **Upah variabel per produk** (p): K-33 butir 1 per produk, tanpa biaya shift.
- **Upah langsung per produk** (p): K-33 butir 1 + 2 + 3; jumlahnya = biaya SDM LANGSUNG.
- **Biaya energi proses per produk** (p): K-28.
- **Listrik pabrik, bagian mengikuti kegiatan**: K-29a untuk pool 4 saja, tidak termasuk bagian dasar.
- **Nilai pool** (g): isi tabel K-29 per pool; untuk pool 4–6 **hanya bagian dasar** (tanpa bagian mengikuti kegiatan).
- **Beban kapasitas menganggur**: K-31.
- **Overhead per produk** (p): alokasi pool (variabel + tetap terserap) + bagian mengikuti kegiatan (K-32); tidak termasuk energi proses dan upah langsung.
- **Biaya produksi** (p): K-34, sebelum mutasi WIP.
- **Saldo barang dalam proses** (p): K-34.
- **Biaya rata-rata per unit barang jadi** (p): K-35.
- **Beban pokok penjualan per produk** (p): volume jual × biaya per unit (K-35); tidak termasuk afkir dan beban kapasitas menganggur.
- **Penghapusan barang jadi** (p): afkir K-35.
- **Saldo barang jadi** (p): K-35, dalam Rp.

---

## P. Anggota dimensi, isian teks, dan pembagi

**(a) Dimensi, anggota, dan atribut yang dipakai masukan.** Daftar resmi ada di `masukan/anggota.csv`; urutan baris di sana adalah urutan anggota.

Lingkup `E2` (daftar ini mengisi L2.E2.PRODUK, L2.E2.KANAL, L2.E2.STASIUN, L2.E2.BAHAN, L2.E2.JENIS_ENERGI, L2.E2.POOL dan menggantikan daftar di L3.PRD25.PRODUK, L3.PRD25.KANAL, L3.PRD25.STASIUN, L3.PRD25.BAHAN, L3.PRD25.JENIS_ENERGI):
- produk `p` (satuan pcs): `produk cair (sampo dan sabun cair)` (botol 0,4 kg), `deterjen bubuk` (pouch 0,5 kg), `sabun batangan`, `maklon private label` (refill 0,8 kg, dijual hanya ke kanal pemilik merek maklon);
- kanal `c`: `ritel modern`, `distributor dan grosir`, `pemilik merek maklon`, `daring`. Semua kanal kena PPN penuh (porsi kena PPN 1). Kanal dipakai bersama lapis umum (piutang, cadangan, porsi kena PPN, komisi, pengiriman, listing);
- stasiun `s`, **berurutan dari hulu** (urutan ini menentukan faktor hilir dan input produksi, K-21a): `penimbangan dan mixing bulk`, `filling dan capping`, `plodding dan stamping`, `labeling dan packing`, `uji dan rilis`. Atribut `L3.PRD25.BASIS_UPAH_L3` = basis upah (K-33): `JAM` untuk filling dan capping; `BORONG` untuk labeling dan packing; `BULANAN` untuk mixing, plodding, dan uji dan rilis. Nilai yang sama juga ditulis di `isian.csv`;
- bahan `m`: `bahan baku bulk` (kg), `noodle sabun` (kg), `pewangi dan aktif` (kg), `kemasan primer` (unit), `label` (unit), `karton` (unit). Nama `bahan baku bulk`, `noodle sabun`, `pewangi dan aktif`, `kemasan primer`, `label`, dan `karton` dirujuk langsung oleh resep lapis khusus (K-24) dan wajib persis;
- energi `j`: `listrik`, `uap`;
- pool `g`, **berurutan** seperti tabel K-29: `SDM tidak langsung`, `staf pabrik`, `penyusutan pabrik`, `listrik pabrik`, `air dan utilitas`, `pemeliharaan mesin`, `pemeliharaan bangunan`, `rumah tangga pabrik`, `mutu dan sanitasi`, `asuransi pabrik`. Porsi variabel pool (K-30) diisi menurut nama ini.

Lingkup `L1`:
- kelompok SDM `k`: `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` (wajib persis);
- tujuan `u`: `PABRIK`, `JUAL`, `UMUM` (wajib persis);
- departemen `d`: `keuangan dan umum`;
- aset `a` dengan atribut tujuan (`L1.11.TUJUAN`): `tangki mixing dan lini filling` (PABRIK), `lini plodding dan stamping` (PABRIK), `mesin filling tambahan` (PABRIK; aset baru, belanja Februari, siap pakai Maret), `kendaraan distribusi` (JUAL; dilepas Maret), `peralatan kantor` (UMUM);
- sewa `l`: `gudang bahan kemasan`, tujuan PABRIK (`L1.12.TUJUAN_SEWA`), mulai Februari;
- fasilitas `f` dengan atribut jenis (`L1.12.JENIS`): `kredit investasi` (BERJANGKA), `rekening koran` (REVOLVER).

Isian teks di `isian.csv` (bukan angka): status bulan `BP` (L1.1.STATUS); penanda rute `YA` (L2.E2.TIDAK_LEWAT, lima sel produk × stasiun, K-21); basis pakai `MASUK` dan `BAGUS` (L2.E2.BASIS_PAKAI, K-25); basis upah seperti di atas; tujuan aset dan sewa, jenis fasilitas, dan bulan (`2027-02`, `2027-03`, tanggal register `YYYY-MM`) di lapis umum.

Isian yang punya nilai `*` dan nilai bulan tertentu sekaligus (harga daftar maklon, harga pesanan bahan): nilai bulan itu yang berlaku untuk bulan itu, nilai `*` untuk bulan lain.

**(b) Pembagi yang bisa nol dan perlakuannya.** Pada masukan ini pembagi yang bernilai nol hanya rendemen bulk sabun batangan (kosong) dan pcs per karton yang tidak ada (tidak terjadi: keempat produk diisi). Perlakuan bila nol:
- rendemen bulk (K-24): resep bulk nol (berlaku untuk sabun batangan); pcs per karton (K-24): resep karton nol;
- 1 − susut terima (K-26): harga landed nol;
- jam kerja kotor stasiun (K-20): bagian setup dari persen henti nol;
- jam tersedia shift dasar (K-22): utilisasi nol; jam satu shift (K-22a): tidak ada shift dibuka;
- stok satuan awal + pembelian bahan (K-27): harga rata-rata nol (tidak terjadi: semua bahan punya stok awal);
- stok barang jadi awal + produksi (K-35): biaya per unit nol;
- jumlah basis pool semua produk (K-31, K-32): pool itu tidak dialokasi dan seluruh bagian variabel dan tetap terserapnya masuk beban kapasitas menganggur;
- jumlah jam mesin semua produk (K-29a): bagian mengikuti kegiatan tidak dialokasi ke produk; jam mesin stasiun (K-33 butir 2): biaya shift stasiun itu tidak dialokasi;
- **tanpa penjaga** (mesin memberi galat, bukan nol): utilisasi kapasitas normal (K-31), jumlah jam orang semua produk (K-33 butir 3), dan hasil kali (1 − reject) di stasiun yang dilewati (K-21a; reject 100%). Ketiganya tidak nol di masukan ini.
