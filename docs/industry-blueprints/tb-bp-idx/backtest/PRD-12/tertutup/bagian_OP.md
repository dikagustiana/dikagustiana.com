## O. Engine dan lapis khusus PRD-12 yang tidak memengaruhi laporan
Pos berikut adalah memo, cek, atau subtotal ulang dan tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`:
- **Kapasitas dan orang (engine):** kapasitas input per bulan shift dasar = jam tersedia (K-20) × kapasitas input per jam per lini; kapasitas termasuk shift tambahan = jam tersedia termasuk shift tambahan (K-22a) × kapasitas per jam, dan cek kapasitas input (negatif bila kg masuk semua produk melebihinya); cek jam mesin terhadap jam tersedia termasuk shift tambahan; kebutuhan operator = operator per lini × lini × shift dasar; jam orang tersedia (shift dasar, dan termasuk operator shift tambahan) dan cek jam orang; tahap penentu (nama tahap dengan utilisasi tertinggi); cek jumlah orang LANGSUNG + pekerja harian terhadap kebutuhan operator (L1).
- **Massa dan biaya (engine):** susut tak terpakai per tahap (K-21 butir 5), cek rendemen dan produk ikutan tidak melebihi kg masuk, neraca massa per tahap dan sepanjang rantai lawan susut terukur, cek kredit produk ikutan sama dengan nilai persediaan ikutan, cek mutasi bahan, barang jadi, dan produk ikutan (saldo Rp = kg × rata-rata), cek alokasi overhead habis, upah variabel per produk dan overhead variabel per produk, bagian variabel beban pokok, harga bersih per kg, laba kotor per kg dan margin per produk, serta ekspor kebutuhan operator dan pekerja harian.
- **Lapis khusus PRD-12:** loss ekstraksi dan rendemen ekstraksi dan pengeringan sebagai angka tersendiri (dipakai K-21), harga bahan bersih per kg (cermin harga bahan segar sesudah rafaksi, K-26), kemasan per kg (dipakai K-24), analisis per kg barang jadi (harga jual bersih, biaya per kg dan biaya per kg per grade yang sama dengan biaya rata-rata barang jadi K-35, margin, biaya bahan per kg termasuk kemasan, upah langsung dan kemasan per kg, energi per kg, kredit produk samping per kg, biaya per kg produk kering), rendemen kumulatif bahan ke barang jadi (volume produksi ÷ input produksi), modal kerja persediaan jadi menurut hari stok, dan peta FSLI (persediaan bahan dikurangi utang bahan, upah langsung, BDP, energi, barang jadi, persediaan dan penjualan produk samping, susut persediaan, pendapatan usaha, overhead ditambah energi). Komponen per kg tidak dijumlahkan menjadi biaya per kg (kemasan terhitung dua kali dan overhead tidak punya baris sendiri).
- **Analisis lapis umum:** biaya variabel, kontribusi, titik impas, DOL, dan margin keamanan (lapis umum bagian 7).

Pembanding aktual (bahan diterima dan kg dibayar sesudah rafaksi, lot dan restan menunggu, sak terisi, bahan olah, produk utama, produk samping, kulit, air menguap, dan loss per lot, opname barang jadi, susut terukur per tahap, pemakaian bahan dan biaya produksi menurut buku besar dan kartu biaya) kosong pada bulan BP. Cek yang merujuknya (lot, terima, kg dibayar, sak, opname, neraca massa lot, kadar, biaya transfer, neraca massa engine, susut terukur, pemakaian GL) dan rasio loss tak terjelaskan (dijaga: nol bila bahan olah kosong) tidak dinilai.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L3.PRD12.TERIMA_AKTUAL, L3.PRD12.DIBAYAR_AKTUAL, L3.PRD12.LOT_AKTUAL, L3.PRD12.RESTAN_AKTUAL, L3.PRD12.SAK_AKTUAL, L3.PRD12.BAHAN_AKTUAL, L3.PRD12.UTAMA_AKTUAL, L3.PRD12.SAMPING_AKTUAL, L3.PRD12.KULIT_AKTUAL, L3.PRD12.AIR_AKTUAL, L3.PRD12.LOSS_AKTUAL, L3.PRD12.OPNAME_AKTUAL, L2.E3.SUSUT_UKUR, L2.E3.PAKAI_GL, L2.E3.COGM_KARTU, L2.E3.COGM_GL.

### Isi akun TB laba rugi
Saldo akun laba rugi di `tb_akhir.csv` (kunci `AKUN:<akun>`) = jumlah **kumulatif sejak Januari 2027** sampai bulan itu dari arus bulanan di bawah; tidak ada saldo pembuka akun laba rugi. Tanda: debit positif, kredit negatif. Akun beban dan akun pengurang pendapatan (potongan, klaim, retur) bersaldo debit; akun pendapatan dan akun pengurang beban bersaldo kredit (angka negatif). Biaya yang masuk biaya produksi (gaji, upah, BPJS, penyusutan, overhead, energi) dicatat penuh di akun menurut sifatnya. Bagian yang dibebankan ke produk dikeluarkan lagi dari beban lewat akun pengurang beban BIAYA_DISERAP, lalu kembali menjadi beban lewat HPP saat barang terjual atau AFKIR saat dihapus. Jadi biaya konversi **tidak** terhitung dua kali. Bahan tidak punya akun laba rugi sendiri; biayanya muncul lewat HPP.

| Akun | Arus bulanan yang dijumlah |
|---|---|
| PENJUALAN | − pendapatan kotor semua produk dan kanal (K-10) |
| POTONGAN, KLAIM, RETUR | K-11, K-12, K-13 |
| PDPT_SAMPINGAN | − penjualan produk ikutan (K-15) |
| HPP | beban pokok keempat produk (K-35), tanpa kapasitas menganggur, susut opname, dan produk ikutan |
| AFKIR | susut opname barang jadi (K-35) |
| HPP_IKUTAN | beban pokok produk ikutan terjual (K-23b) |
| IDLE | beban kapasitas menganggur (K-31); akun reklasifikasi tanpa akun lawan, lihat hubungan kontrol di bawah |
| BIAYA_DISERAP | biaya konversi (K-34) semua produk bulan itu, bertanda **negatif**: − (upah langsung yang dibebankan ke produk, K-33 + energi proses, K-28 + overhead per produk, yaitu alokasi sepuluh pool ditambah bagian mengikuti kegiatan, K-32 dan K-29a). **Tidak termasuk** bahan, beban kapasitas menganggur, WIP awal atau akhir, dan kredit produk ikutan (kredit tidak mengurangi angka ini) |
| ENERGI | energi proses semua produk, tahap, dan jenis (K-28), bukan hanya bagian yang terjual |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | pool 4, 5, 6: bagian dasar ditambah bagian mengikuti kegiatan (K-29, K-29a) |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | pool 7 sampai 10 (K-29) |
| GAJI_POKOK | gaji bulanan termasuk lembur, semua kelompok (K-51) |
| UPAH_HARIAN | upah harian dan borongan LANGSUNG termasuk biaya shift tambahan (K-52) |
| THR, BONUS | akrual THR dan bonus semua kelompok (K-53, K-54), bukan pembayarannya |
| BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | iuran perusahaan per program, semua kelompok (K-55) |
| IMBALAN | beban imbalan kerja (K-57) |
| PENY, PENY_ROU | penyusutan aset tetap (K-62) dan aset hak guna (K-64), semua tujuan |
| KIRIM, KOMISI, PROMOSI, LISTING | K-40, K-41, K-42, K-43 |
| CKPN_BEBAN | beban kerugian piutang (K-90) |
| JUAL_KHUSUS | beban olah dan jual produk ikutan (K-15) |
| GA_ (14 akun) | beban umum tunai per pos (K-45) |
| AMORT_PREPAID | amortisasi biaya dibayar di muka (K-65) |
| LABA_JUAL_ASET | − laba pelepasan aset tetap (K-63); rugi tampil positif |
| LAIN_LAIN | − pendapatan (beban) lain-lain (K-100) |
| BUNGA_BANK, BUNGA_SEWA | bunga pinjaman (K-70, K-71) dan bunga sewa (K-64) |
| PDPT_BUNGA | − pendapatan bunga |
| PAJAK_KINI | beban pajak kini bulanan (K-83) |
| akun laba rugi lain | nol di masukan ini |

**Tentang BIAYA_DISERAP.** Akun ini pengurang beban, bersaldo kredit (ditulis negatif), kumulatif sejak Januari 2027, tanpa saldo pembuka. Nilainya mengikuti **produksi** bulan itu, bukan penjualan. Jumlah sebulan juga sama dengan biaya SDM kelompok LANGSUNG (K-58, kali porsi biaya bersama) + energi proses + jumlah biaya sepuluh pool (bagian dasar dan bagian mengikuti kegiatan) − beban kapasitas menganggur, sehingga bisa diperiksa dari dua arah.

**Hubungan kontrol TB** (berlaku tiap akhir bulan):
- Jumlah semua akun neraca = nol. Saldo laba di neraca sudah memuat laba bersih sampai bulan itu, jadi akun laba rugi tidak ikut dijumlah di sini.
- Jumlah semua akun laba rugi + laba bersih kumulatif sejak Januari = saldo akun IDLE. IDLE satu-satunya akun reklasifikasi tanpa akun lawan di paket ini: biaya tetap yang tidak terserap sudah ada di akun gaji, penyusutan, dan overhead, lalu dicatat sekali lagi di IDLE. Dengan kata lain, jumlah akun laba rugi **selain IDLE** = minus laba bersih kumulatif.
- HPP + AFKIR + HPP_IKUTAN = pemakaian bahan kumulatif (K-27) + biaya konversi kumulatif (kebalikan tanda BIAYA_DISERAP) − kenaikan saldo barang dalam proses, barang jadi, dan persediaan produk ikutan sejak saldo pembuka (varians nol di bulan BP). Jadi selisih antara biaya konversi yang diserap dan bagiannya di beban pokok adalah perubahan persediaan.

Dua akun dari blok hak ambil-atau-bayar bahan, K3_HAK_BAHAN (uang muka, akun neraca) dan K3_BEBAN_HAK_BAHAN (beban pokok), bernilai nol karena blok itu kosong di paket ini (K-17).

---

## P. Anggota dimensi dan pembagi pada masukan ini

Masukan (`masukan/`) sudah ditetapkan dan tidak diubah. Bagian ini menjelaskan isinya supaya kebijakan di atas bisa dipakai menghitung.

**(a) Dimensi, anggota, dan atribut yang dipakai masukan.** Anggota engine ditulis di `anggota.csv` dengan lingkup `E3`; daftar ini mengisi L2.E3.PRODUK, L2.E3.KANAL, L2.E3.STASIUN, L2.E3.BAHAN, L2.E3.IKUTAN, L2.E3.JENIS_ENERGI, L2.E3.POOL dan menggantikan daftar di L3.PRD12.PRODUK, L3.PRD12.KANAL, L3.PRD12.STASIUN, L3.PRD12.BAHAN, L3.PRD12.IKUTAN, L3.PRD12.JENIS_ENERGI.
- produk `p` (satuan kg): `produk pati`, `produk minyak kasar`, `produk jagung olahan`, `produk kacang olahan`. Pati, jagung olahan, dan kacang olahan dikemas dalam sak 25 kg, minyak kasar dalam jeriken 20 kg (isi per sak, K-24).
- kanal `c`: `pabrik pengguna`, `distributor`, `ekspor`. Kanal ini juga kanal lapis umum (piutang, cadangan kerugian, porsi kena PPN, komisi, ongkos kirim, listing). `ekspor` berporsi kena PPN nol (tanpa PPN keluaran dan piutang tanpa PPN); dua kanal lain berporsi 1.
- tahap `s`, **berurutan dari hulu** (urutan menentukan K-21): `persiapan bahan`, `ekstraksi atau pengepresan`, `pengeringan`, `sortasi dan kemas`. Atribut basis upah (L2.E3.BASIS_UPAH) di `anggota.csv` dan di `isian.csv` (sama): `persiapan bahan` = JAM, `ekstraksi atau pengepresan` = BULANAN, `pengeringan` = JAM, `sortasi dan kemas` = BORONG (K-52).
- rute: L2.E3.TIDAK_LEWAT = `YA` hanya untuk `produk minyak kasar` × `pengeringan` (K-21).
- bahan `m`: `bahan segar` (kg; satu bahan dan satu harga untuk keempat produk), `kemasan` (sak atau jeriken; satu harga).
- produk ikutan `b`: `ampas dan onggok`, `bungkil`, `kulit dan kotoran`, `grade bawah` (K-23a).
- energi `j`: `bahan bakar pengering`, `listrik`, `air proses` (K-28).
- pool `g`, **berurutan seperti tabel K-29**: `SDM tidak langsung`, `staf pabrik`, `penyusutan pabrik`, `listrik pabrik`, `air dan utilitas`, `pemeliharaan mesin`, `pemeliharaan bangunan`, `rumah tangga pabrik`, `mutu dan sanitasi`, `asuransi pabrik`. Porsi variabel pool (K-30) diisi menurut nama ini: SDM tidak langsung, listrik pabrik, air dan utilitas, pemeliharaan mesin, dan mutu dan sanitasi; pool lain kosong (seluruhnya tetap).
- lapis umum: kelompok SDM `k` = `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM`; tujuan `u` = `PABRIK`, `JUAL`, `UMUM`; departemen `d` = `keuangan dan umum`; aset `a` dengan atribut tujuan (L1.11.TUJUAN): `lini ekstraksi dan pengepresan` (PABRIK, aset lama), `pengering bahan bakar baru` (PABRIK, aset dalam penyelesaian yang siap pakai Februari), `kendaraan distribusi` (JUAL, dilepas Maret), `peralatan kantor` (UMUM); sewa `l` = `gudang barang jadi` dengan atribut tujuan sewa PABRIK (mulai Februari); fasilitas `f` dengan atribut jenis: `kredit investasi` (BERJANGKA), `rekening koran` (REVOLVER).
- Nama kelompok, tujuan, dan jenis fasilitas wajib persis karena dirujuk rumus.

**(b) Pembagi yang bisa nol pada masukan ini dan perlakuannya.**
- Kg masuk pengeringan minyak kasar nol (rute). Tidak ada pos yang membagi dengan angka ini kecuali memo biaya per kg produk kering, yang bernilai nol untuk minyak kasar.
- Rendemen ekstraksi memakai kadar sebagai pembagi loss; kadar diisi untuk keempat produk, sehingga tidak ada bagi nol. Bila kadar suatu produk yang melalui ekstraksi kosong, rendemen nol dan kg masuk tahap hulu tidak terhitung (galat), bukan nol.
- Isi per sak diisi untuk keempat produk; bila kosong, kemasan per kg = 0 (dijaga, K-24).
- Rafaksi 4% (bukan 100%), jadi pembagi harga bahan segar tidak nol; rafaksi kemasan kosong berarti pembagi 1.
- Pembagi yang tidak dijaga dan bukan nol pada masukan ini: hasil kali rendemen efektif hilir (K-21), jumlah jam orang semua produk (upah langsung, K-33), utilisasi kapasitas normal 85% (K-31), dan jumlah biaya produksi semua produk (pembagian varians, nol di bulan BP).
- Pembagi yang dijaga (hasil nol bila pembagi nol) dan bukan nol pada masukan ini: jam tersedia (utilisasi), jam per shift (shift tambahan), jumlah basis tiap pool dan jumlah jam mesin (alokasi), stok awal + pembelian (harga rata-rata bahan), stok awal + produksi (biaya per kg barang jadi), stok awal + terbentuk (nilai rata-rata produk ikutan), dan volume jual per produk (harga bersih per kg, memo).
- Pembagi pos memo lapis khusus yang dijaga: volume produksi (analisis per kg), input produksi (rendemen kumulatif), kg keluar pengeringan (biaya per kg produk kering), dan bahan olah aktual (rasio loss tak terjelaskan, nol di bulan BP).
