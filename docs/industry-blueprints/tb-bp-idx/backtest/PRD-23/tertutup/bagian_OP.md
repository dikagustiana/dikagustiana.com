## O. Pos memo, akun TB laba rugi, dan definisi pos rinci

**O.1 Pos yang tidak memengaruhi laporan.** Pos berikut adalah memo, analisis, atau cek, dan tidak masuk KUNCI kecuali yang tercantum di `POS-RINCI.csv`:
- di engine: kapasitas per bulan (dengan dan tanpa shift tambahan), cek kapasitas unit, mesin, dan jam orang (jam orang tersedia shift dasar dan jam orang termasuk shift tambahan), kebutuhan operator per stasiun (K-20, termasuk shift tambahan), stasiun penentu, unit terjual per produk, harga bersih per unit, laba kotor dan margin per unit, bagian variabel beban pokok dan overhead variabel per produk, cek alokasi habis, cek upah langsung habis terbagi, cek mutasi bahan dan barang jadi (saldo Rp = unit × harga rata-rata), dan cek pemakaian lawan buku besar;
- di lapis khusus: utilisasi per stasiun dan utilisasi stranding dan ekstrusi, selisih pemakaian bahan dalam rupiah, analisis per unit (harga bersih, biaya per unit, bahan, upah, energi, overhead, biaya konversi, barang dalam proses, margin, margin panel, biaya box panel dari pelat dan cat, penyusutan pabrik per unit menurut jam mesin, biaya tunai per unit), nilai tembaga per unit (resep rod × harga rata-rata rod), premi konversi (harga bersih − nilai tembaga), selisih waktu harga tembaga (harga beli bulan itu − harga rata-rata, × resep rod), hasil tembaga di drawing (unit keluar ÷ unit masuk drawing; nol untuk produk yang tidak lewat drawing), harga lot terpakai (= harga rata-rata bahan), volume jual per produk, pendapatan neto kabel dan panel, biaya kapasitas menganggur, persediaan total (jumlah ulang), dan cek jam teknisi lawan jam estimasi panel;
- lapis umum: analisis kontribusi (biaya variabel, biaya tetap, rasio kontribusi, titik impas, DOL, margin keamanan) dan cek jumlah orang (jumlah orang LANGSUNG + pekerja harian lawan kebutuhan operator semua stasiun, K-20).

Pembanding aktual (surat jalan dan kuantitas diterima, pemakaian bahan aktual, komponen kurang, neraca massa tembaga: kg rod keluar, kg di kabel, kg scrap, kg susut; biaya pesanan panel diserahkan, meter keluar ekstruder, dirilis, grade B, dan dipotong; mutasi barang jadi menurut GL; input, hasil baik, dan reject fisik; penjualan bruto menurut GL; kelompok akun GL dan overhead menurut GL) kosong pada bulan BP, dan cek yang merujuknya tidak dinilai.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L3.PRD23.SJ_AKTUAL, L3.PRD23.TERIMA_AKTUAL, L3.PRD23.PAKAI_AKTUAL, L3.PRD23.KOMPONEN_KURANG, L3.PRD23.KG_ROD_KELUAR, L3.PRD23.KG_DI_KABEL, L3.PRD23.KG_SCRAP_CU, L3.PRD23.KG_SUSUT_CU, L3.PRD23.BIAYA_PESANAN_SERAH, L3.PRD23.M_KELUAR_EXTRUDER, L3.PRD23.M_DIRILIS, L3.PRD23.M_GRADE_B, L3.PRD23.M_DIPOTONG, L3.PRD23.GL_MUTASI_JADI, L3.PRD23.INPUT_FISIK, L3.PRD23.BAIK_FISIK, L3.PRD23.REJECT_FISIK, L3.PRD23.PDPT_GL, L3.PRD23.KELOMPOK_GL, L2.E2.GARANSI_PAKAI_GL.

**O.2 Isi akun TB laba rugi.** Neraca saldo pembuka (`tb_awal.csv`) hanya berisi akun neraca, jadi setiap akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = **jumlah kumulatif** Januari sampai bulan itu, debit positif: beban, potongan, klaim, dan retur bertanda positif; pendapatan dan akun pengurang beban bertanda negatif. Biaya pabrik dicatat **menurut sifatnya** di akun SDM, penyusutan, overhead, dan energi. Bagian yang bulan itu dibebankan ke produk dikeluarkan lagi dari beban lewat akun pengurang BIAYA_DISERAP karena menjadi persediaan, lalu menjadi beban lewat HPP pada saat barangnya terjual. Jadi biaya konversi **tidak** tercatat dua kali. Yang masih tercatat ulang hanya beban kapasitas menganggur: biayanya sudah ada di akun menurut sifat dan muncul sekali lagi di IDLE, akun reklasifikasi yang belum punya akun lawan. Laporan laba rugi tetap dihitung dari kebijakan K-100, bukan dari TB.

| Akun | Isi (per bulan, lalu dikumulatifkan) |
|---|---|
| PENJUALAN | Pendapatan kotor semua produk × kanal (K-10, K-10a), sebelum potongan, klaim, dan retur; kredit |
| POTONGAN, KLAIM, RETUR | Potongan dagang (K-11), klaim (K-12; nol), dan retur (K-13) semua produk × kanal; masing-masing debit |
| PDPT_SAMPINGAN | Penjualan afal semua produk (K-15): kabel instalasi, kabel daya, lampu; kredit |
| HPP | Beban pokok produk saja (K-35: volume jual × biaya per unit), tanpa kapasitas menganggur dan afkir |
| IDLE | Beban kapasitas menganggur (K-31); di masukan ini hanya Februari yang menambah |
| AFKIR | Afkir barang jadi dihapus (K-35); nol di paket ini |
| BIAYA_DISERAP | Pengurang beban: biaya konversi pabrik yang bulan itu dibebankan ke produk dan masuk barang dalam proses, semua produk = upah langsung per produk (K-33, ketiga bagian, termasuk biaya shift tambahan) + energi proses (K-28) + overhead per produk (K-32: alokasi pool variabel dan tetap terserap + bagian mengikuti kegiatan K-29a). **Tidak termasuk** biaya bahan dan beban kapasitas menganggur. Nilainya menurut **produksi** bulan itu, bukan penjualan. Bersaldo **kredit**, ditulis negatif |
| KAPITALISASI_BIAYA | Pengurang beban: biaya SDM pabrik yang dikapitalisasi menjadi aset pengembangan produk; nol di paket ini karena porsi dikapitalisasi kosong (K-17). Biaya konversi yang masuk persediaan **bukan** di akun ini, melainkan di BIAYA_DISERAP |
| VARIANS, BEBAN_NRV, JUAL_KHUSUS, K18_\*, K3_ROYALTI, K20_BEBAN_HAK_KEMBALI | Nol (K-36, K-17) |
| ENERGI | Energi proses semua produk (K-28) |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | Nilai pool 4, 5, 6: bagian dasar + bagian mengikuti kegiatan (K-29, K-29a), sebelum alokasi |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | Nilai pool 7–10 (K-29), sebelum alokasi |
| GAJI_POKOK | Gaji bulanan termasuk lembur (K-51), lima kelompok |
| UPAH_HARIAN | Upah harian dan borongan kelompok LANGSUNG yang dikirim ke lapis umum, **termasuk** biaya shift tambahan (K-38, K-52) |
| THR, BONUS | Akrual THR dan bonus (K-53, K-54), lima kelompok |
| BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | Iuran BPJS perusahaan per program (K-55), lima kelompok |
| IMBALAN | Beban imbalan kerja (K-57) |
| KIRIM, KOMISI, PROMOSI, LISTING, CKPN_BEBAN | K-40, K-41, K-42, K-43, dan beban kerugian piutang (K-90) |
| GA_\* (14 akun) | Beban umum tunai per jenis (K-45), semua departemen; di masukan ini hanya sewa kantor, jasa profesional, dan ATK yang tidak nol |
| AMORT_PREPAID | Amortisasi biaya dibayar di muka (K-65) |
| PENY | Penyusutan semua aset tetap, semua tujuan (K-62) |
| PENY_ROU | Penyusutan aset hak guna (K-64) |
| BUNGA_SEWA, BUNGA_BANK | Bunga sewa (K-64) dan bunga pinjaman berjangka + revolver (K-70, K-71) |
| PDPT_BUNGA, LAIN_LAIN | Pendapatan bunga dan pendapatan (beban) lain-lain input (K-100); kredit bila pendapatan |
| LABA_JUAL_ASET | Laba (rugi) pelepasan aset tetap (K-63); kredit bila laba |
| PAJAK_KINI | Beban pajak kini (K-83) |
| PAJAK_TANGGUHAN, PPH_FINAL, PROVISI_BEBAN, JASA_MANAJEMEN, SELISIH_KURS, DERIVATIF_LR | Nol di masukan ini |

Hubungan kontrol TB setiap akhir bulan:
- Jumlah semua akun neraca = nol; akun SALDO_LABA di TB sudah memuat laba tahun berjalan.
- Jumlah semua akun laba rugi (kumulatif, debit positif) = − laba bersih kumulatif + saldo IDLE. IDLE satu-satunya akun reklasifikasi tanpa akun lawan di paket ini; tanpa IDLE, jumlah akun laba rugi sama dengan minus laba bersih kumulatif.
- Besar BIAYA_DISERAP (tanpa tanda) = biaya SDM kelompok LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK (K-58) + penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64) + ketujuh akun OVH_ + ENERGI − IDLE, semuanya kumulatif.
- HPP = biaya bahan yang dipakai (K-27) + besar BIAYA_DISERAP − kenaikan saldo barang dalam proses dan barang jadi sejak saldo pembuka, semuanya kumulatif. Karena itu BIAYA_DISERAP tidak sama dengan bagian konversi di beban pokok; selisihnya adalah perubahan persediaan.

**O.3 Definisi pos rinci.** Satu kalimat per pos di `POS-RINCI.csv`; semua angka per bulan, bukan kumulatif. "Unit" berarti meter untuk kabel dan unit untuk panel dan lampu.

| Pos | Termasuk | Tidak termasuk |
|---|---|---|
| L2.E2.INPUT_STASIUN | Unit masuk stasiun per produk × stasiun (K-21a) | Nol untuk stasiun yang tidak dilewati |
| L2.E2.OUTPUT_STASIUN | Unit masuk × (1 − reject stasiun) (K-21a) | Nol untuk stasiun yang tidak dilewati |
| L2.E2.INPUT_UNIT | Input produksi = unit masuk stasiun pertama yang dilewati (K-21a) | Pengurangan rework (rework hanya mengurangi pemakaian bahan MASUK, K-25) |
| L2.E2.VOL_PROD | Unit bagus diproduksi (K-23) | Reject |
| L2.E2.STOK_JADI_UNIT | Stok barang jadi akhir (unit) sesudah jual (K-23) | — |
| L2.E2.JAM_TERSEDIA | Jam tersedia shift dasar (K-20) | Jam shift tambahan |
| L2.E2.JAM_MESIN | Jam mesin dibutuhkan per stasiun, semua produk (K-22) | — |
| L2.E2.JAM_ORANG | Jam orang dibutuhkan per stasiun, semua produk, dengan jam orang per unit menurut golongan stasiun (K-22) | Jam estimasi panel |
| L2.E2.JAM_MESIN_P | Jam mesin per produk, semua stasiun (K-22) | — |
| L2.E2.JAM_ORANG_P | Jam orang per produk, semua stasiun, apa pun basis upahnya (K-22) | — |
| L2.E2.UTIL_PENENTU | Utilisasi tertinggi di antara stasiun, terhadap jam shift dasar, sebagai pecahan (K-22) | Jam shift tambahan |
| L2.E2.FAKTOR_SERAP | min(1; utilisasi penentu ÷ normal) (K-31) | — |
| L2.E2.SHIFT_AKTIF | Jumlah shift tambahan dibuka per stasiun (bilangan bulat, K-22a) | — |
| L2.E2.BIAYA_SHIFT | Biaya shift tambahan per stasiun, sudah diindeks upah (K-22a) | — |
| L2.E2.HC_STASIUN | Kebutuhan operator per stasiun = operator per lini × lini × (shift dasar + shift tambahan dibuka) (K-20) | Pekerja harian |
| L2.E2.SHIFT_PRODUK | Biaya shift tambahan yang dibebankan ke produk (K-33 bagian 2) | Upah variabel dan sisa upah |
| L2.E2.PDPT_KOTOR | Volume jual setelah skenario × harga daftar terikat tembaga setelah skenario (K-10, K-10a) | Afal |
| L2.E2.PDPT_NETO | Kotor − potongan − klaim − retur (K-14) | Afal |
| L2.E2.PDPT_GRADE2 | Penjualan afal per produk (K-15) | — |
| L2.E2.HARGA_BAHAN | Harga landed per satuan diterima setelah kurs dan skenario (K-26) | PPN |
| L2.E2.PAKAI_STD | Pemakaian menurut basis pakai sesudah rework (MASUK), dari unit keluar stasiun titik pakai (PROSES), atau dari unit bagus (BAGUS) (K-25) | Selisih pemakaian |
| L2.E2.PAKAI | Pemakaian rencana produk × bahan = pemakaian menurut basis × (1 + selisih pemakaian) (K-25) | — |
| L2.E2.PAKAI_M | Jumlah pemakaian rencana per bahan atas produk (K-25) | — |
| L2.E2.BELI_RP | Pembelian satuan × harga bahan (K-26) | PPN |
| L2.E2.HARGA_RATA | Harga rata-rata tertimbang bulan itu (K-27) | — |
| L2.E2.SALDO_BAHAN | Saldo persediaan bahan akhir (Rp) (K-27) | — |
| L2.E2.UPAH_VARIABEL | Upah jam harian (stasiun JAM: fabrikasi box panel) + borongan (stasiun BORONG: perakitan lampu) semua produk, sudah diindeks (K-33 bagian 1) | **Biaya shift tambahan** (baru ditambahkan di angka ke lapis umum, K-38) |
| L2.E2.UPAH_VAR_PRODUK | Bagian 1 K-33 per produk | Biaya shift dan sisa upah |
| L2.E2.UPAH_PRODUK | Upah langsung per produk = bagian 1 + 2 + 3 K-33 | — |
| L2.E2.ENERGI | Energi proses per produk (K-28) | Pool listrik pabrik |
| L2.E2.POOL_LISTRIK_GERAK | Bagian mengikuti kegiatan pool listrik (K-29a) | Bagian dasar |
| L2.E2.POOL_NILAI | Nilai sepuluh pool; untuk pool 4–6 hanya bagian dasar (K-29, K-32 butir 1) | Bagian mengikuti kegiatan |
| L2.E2.IDLE | Bagian tetap pool yang tidak terserap (K-31) | — |
| L2.E2.OVH_GERAK | Bagian mengikuti kegiatan ketiga pool yang dibebankan ke produk (K-29a) | Alokasi pool |
| L2.E2.OVH_PRODUK | Alokasi pool (variabel + tetap terserap) + bagian mengikuti kegiatan per produk (K-32) | Energi proses, upah langsung |
| L2.E2.BIAYA_PROD | Bahan + upah langsung + energi + overhead per produk (K-34) | WIP awal |
| L2.E2.SALDO_WIP | Saldo barang dalam proses akhir (K-34) | — |
| L2.E2.HPP_UNIT | Biaya rata-rata per unit barang jadi bulan itu (K-35) | — |
| L2.E2.HPP | Beban pokok produk = volume jual × biaya per unit (K-35) | Afkir, kapasitas menganggur |
| L2.E2.SALDO_JADI | Saldo barang jadi akhir (Rp) (K-35) | — |

---

## P. Anggota dimensi, isian teks, dan pembagi

**(a) Dimensi, anggota, dan atribut yang dipakai masukan.** Daftar resmi ada di `masukan/anggota.csv`; urutan baris di sana adalah urutan anggota.

Lingkup `E2` (daftar ini mengisi L2.E2.PRODUK, L2.E2.KANAL, L2.E2.STASIUN, L2.E2.BAHAN, L2.E2.JENIS_ENERGI, L2.E2.POOL dan menggantikan daftar di L3.PRD23.PRODUK, L3.PRD23.KANAL, L3.PRD23.STASIUN, L3.PRD23.BAHAN, L3.PRD23.JENIS_ENERGI):
- produk `p`: `kabel instalasi` (meter), `kabel daya` (meter), `panel listrik` (unit), `lampu dan perlengkapan` (unit). Nama `kabel instalasi`, `kabel daya`, dan `panel listrik` dirujuk langsung oleh memo lapis khusus;
- kanal `c`: `distributor listrik`, `kontraktor dan proyek`, `pabrik pengguna`, `daring`; semuanya kena PPN penuh (porsi kena PPN 1). Kanal dipakai bersama lapis umum (piutang, cadangan, porsi kena PPN, komisi, pengiriman, listing);
- stasiun `s`, **berurutan dari hulu** (urutan ini menentukan faktor hilir dan input produksi, K-21a): `drawing dan annealing`, `stranding dan ekstrusi`, `uji dan rilis kabel`, `fabrikasi box panel`, `perakitan dan FAT panel`, `perakitan lampu`. Dua atribut:
  - `L3.PRD23.GRUP_STASIUN` = golongan sumber jam orang (K-22): `PANEL` untuk perakitan dan FAT panel; `LAIN` untuk lima stasiun lainnya;
  - `L3.PRD23.BASIS_UPAH_L3` = basis upah (K-33): `BULANAN` untuk drawing dan annealing, stranding dan ekstrusi, uji dan rilis kabel, dan perakitan dan FAT panel; `JAM` untuk fabrikasi box panel; `BORONG` untuk perakitan lampu.
  Nilai yang sama juga ditulis di `isian.csv`. Nama `perakitan dan FAT panel` (tujuan jam teknisi), `drawing dan annealing`, dan `stranding dan ekstrusi` dirujuk langsung oleh rumus atau memo lapis khusus dan wajib persis;
- bahan `m`: `rod tembaga` (kg), `compound insulasi dan selubung` (kg), `komponen panel` (satuan komponen), `pelat baja` (kg), `cat` (kg), `komponen lampu` (satuan komponen), `kemasan dan drum` (satu drum, peti, atau karton). Ketujuh nama dirujuk langsung oleh baris resep lapis khusus (K-24) dan wajib persis. Atribut kelompok kemasan (`L3.PRD23.KELOMPOK_KEMASAN`) tidak diisi untuk bahan mana pun;
- energi `j`: `listrik`, `gas`;
- pool `g`, **berurutan** seperti tabel K-29: `SDM tidak langsung`, `staf pabrik`, `penyusutan pabrik`, `listrik pabrik`, `air dan utilitas`, `pemeliharaan mesin`, `pemeliharaan bangunan`, `rumah tangga pabrik`, `mutu dan sanitasi`, `asuransi pabrik`. Porsi variabel pool (K-30) diisi menurut nama ini.

Lingkup `L1`:
- kelompok SDM `k`: `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` (wajib persis);
- tujuan `u`: `PABRIK`, `JUAL`, `UMUM` (wajib persis);
- departemen `d`: `keuangan dan umum`;
- aset `a` dengan atribut tujuan (`L1.11.TUJUAN`): `mesin drawing dan ekstrusi` (PABRIK), `peralatan uji dan panel` (PABRIK), `lini ekstrusi baru` (PABRIK; aset baru, belanja Januari dan Februari, siap pakai Maret), `kendaraan distribusi` (JUAL; dilepas Maret), `peralatan kantor` (UMUM);
- sewa `l`: `gudang drum dan barang jadi`, tujuan PABRIK (`L1.12.TUJUAN_SEWA`), mulai Februari;
- fasilitas `f` dengan atribut jenis (`L1.12.JENIS`): `kredit investasi` (BERJANGKA), `rekening koran` (REVOLVER).

Isian teks di `isian.csv` (bukan angka): status bulan `BP` (L1.1.STATUS); penanda rute `YA` (L2.E2.TIDAK_LEWAT, lima belas sel produk × stasiun, K-21); penanda titik pakai `YA` (L2.E2.STASIUN_PROSES: fabrikasi box panel dan perakitan lampu, K-25); basis pakai `MASUK`, `PROSES`, `BAGUS` (L2.E2.BASIS_PAKAI, K-25); golongan stasiun dan basis upah seperti di atas. Isian berperiode menimpa isian `*` untuk bulan itu.

**(b) Pembagi yang bisa nol dan perlakuannya.** Pada masukan ini tidak ada pembagi bernilai nol di hitungan yang sampai ke laporan: panjang per drum diisi untuk keempat produk, semua stasiun punya jam kerja kotor, jam tersedia, dan jam mesin positif, setiap bahan punya stok awal, setiap produk punya stok awal dan produksi, dan jumlah basis setiap pool positif. Pembagi nol hanya muncul di memo hasil tembaga di drawing untuk panel dan lampu (unit masuk drawing nol, hasil nol). Perlakuan bila nol:
- panjang per drum (K-24): resep kemasan dan drum nol;
- 1 − susut terima (K-26): harga landed nol;
- jam kerja kotor stasiun (K-20): bagian setup dari persen henti nol;
- jam tersedia shift dasar (K-22): utilisasi nol; jam satu shift (K-22a): tidak ada shift dibuka;
- stok satuan awal + pembelian bahan (K-27): harga rata-rata nol;
- stok barang jadi awal + produksi (K-35): biaya per unit nol;
- jumlah basis pool semua produk (K-31, K-32): pool itu tidak dialokasi dan seluruh bagian variabel dan tetap terserapnya masuk beban kapasitas menganggur;
- jumlah jam mesin semua produk (K-29a): bagian mengikuti kegiatan tidak dialokasi ke produk; jam mesin stasiun (K-33 bagian 2): biaya shift stasiun itu tidak dialokasi;
- volume jual produk (harga bersih per unit, memo) dan volume produksi produk (analisis per unit, memo): nol;
- **tanpa penjaga** (mesin memberi galat, bukan nol): utilisasi kapasitas normal (K-31), jumlah jam orang semua produk (K-33 bagian 3), dan hasil kali (1 − reject) di stasiun yang dilewati (K-21a; reject 100%). Ketiganya tidak nol di masukan ini.
