## O. Pos memo, akun TB laba rugi, dan definisi pos rinci

**O.1 Pos yang tidak memengaruhi laporan.** Pos berikut adalah memo, analisis, atau cek, dan tidak masuk KUNCI kecuali yang tercantum di `POS-RINCI.csv`:
- di engine: kapasitas per bulan (dengan dan tanpa shift tambahan), cek kapasitas unit, mesin, dan jam orang (jam orang tersedia shift dasar = operator per lini × lini × shift × jam per shift × hari kerja; jam orang efektif menambah shift tambahan yang dibuka), kebutuhan operator per stasiun (operator per lini × lini × (shift dasar + shift tambahan dibuka)), stasiun penentu, unit terjual per produk, harga bersih per unit, laba kotor dan margin per unit, bagian variabel beban pokok dan overhead variabel per produk, cek alokasi habis, cek upah langsung habis terbagi, cek mutasi bahan dan barang jadi (saldo Rp = unit × harga rata-rata), dan cek pemakaian lawan buku besar;
- di lapis khusus: utilisasi per stasiun (salinan K-22), target pcs per jam jahit (operator per lini jahit × efisiensi target ÷ SAM; nol bila SAM kosong), selisih pemakaian bahan dalam rupiah (pemakaian rencana − pemakaian sebelum selisih, × harga rata-rata), analisis per unit (harga bersih, biaya per unit, bahan, upah, energi, overhead, margin, barang dalam proses, kain utama, aksesori dan kemasan, zat warna dan kimia, biaya bahan + energi + overhead per unit, penyusutan pabrik per unit menurut porsi jam mesin, biaya tunai per unit), biaya kapasitas menganggur (= K-31), persediaan total (jumlah ulang K-94), volume jual per produk, dan bauran produk;
- lapis umum: analisis kontribusi (biaya variabel, biaya tetap, rasio kontribusi, titik impas, DOL, margin keamanan) dan cek jumlah orang = min(0; jumlah orang LANGSUNG + pekerja harian − kebutuhan operator semua stasiun). Karena kebutuhan operator memuat shift tambahan, cek ini bisa negatif di bulan shift jahit dibuka; tetap memo.

Pembanding aktual (surat jalan dan kuantitas diterima, pemakaian bahan aktual, pcs per jam aktual, meter digelar dan pcs dipotong beserta konsumsi kain aktual, kain titipan masuk, terpakai, dan sisa, pcs potong, jahit baik, reject jahit, belum selesai, siap inspeksi, dan reject finishing, mutasi barang jadi menurut GL, input, hasil baik, dan reject fisik, penjualan bruto menurut GL, kelompok akun GL dan overhead menurut GL) kosong pada bulan BP, dan cek yang merujuknya tidak dinilai.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input memo yang diisi: L3.PRD21.EFISIENSI_TARGET. Input (kosong pada bulan BP): L3.PRD21.SJ_AKTUAL, L3.PRD21.TERIMA_AKTUAL, L3.PRD21.PAKAI_AKTUAL, L3.PRD21.PCS_JAM_AKTUAL, L3.PRD21.METER_DIGELAR, L3.PRD21.PCS_DIPOTONG, L3.PRD21.TITIPAN_MASUK, L3.PRD21.TITIPAN_TERPAKAI, L3.PRD21.TITIPAN_SISA, L3.PRD21.PCS_POTONG_T5, L3.PRD21.PCS_JAHIT_BAIK, L3.PRD21.PCS_REJECT_JAHIT, L3.PRD21.PCS_BELUM_SELESAI, L3.PRD21.PCS_SIAP_INSPEKSI, L3.PRD21.REJECT_FINISHING, L3.PRD21.GL_MUTASI_JADI, L3.PRD21.INPUT_FISIK, L3.PRD21.BAIK_FISIK, L3.PRD21.REJECT_FISIK, L3.PRD21.PDPT_GL, L3.PRD21.KELOMPOK_GL, L2.E2.GARANSI_PAKAI_GL.

**O.2 Isi akun TB laba rugi.** Neraca saldo pembuka (`tb_awal.csv`) hanya berisi akun neraca, jadi setiap akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = **jumlah kumulatif** Januari sampai bulan itu, debit positif: beban, potongan, klaim, dan retur bertanda positif; pendapatan dan akun pengurang beban bertanda negatif. Biaya pabrik dicatat penuh **menurut sifatnya** di akun gaji, upah, BPJS, penyusutan, overhead, dan energi. Bagian yang bulan itu dibebankan ke produk dikeluarkan lagi dari beban lewat akun pengurang `BIAYA_DISERAP`, karena menjadi persediaan; ia baru menjadi beban lewat HPP saat barangnya terjual. Jadi biaya konversi **tidak** tercatat dua kali. Yang masih tercatat ulang hanya beban kapasitas menganggur: biayanya sudah ada di akun menurut sifat dan muncul sekali lagi di IDLE, akun reklasifikasi yang belum punya akun lawan. Laporan laba rugi tetap dihitung dari kebijakan K-100, bukan dari TB. Paket hanya punya satu engine (E2), jadi semua akun engine diisi E2 tanpa eliminasi.

| Akun | Isi (per bulan, lalu dikumulatifkan) |
|---|---|
| PENJUALAN | Pendapatan kotor semua produk × kanal (K-10), sebelum potongan, klaim, dan retur; kredit |
| POTONGAN, KLAIM, RETUR | Potongan dagang (K-11), klaim CMT (K-12), dan retur (K-13) semua produk × kanal; masing-masing debit |
| PDPT_SAMPINGAN | Penjualan afal semua produk (K-15); kredit |
| HPP | Beban pokok produk saja (K-35: volume jual × biaya per unit), tanpa kapasitas menganggur |
| IDLE | Beban kapasitas menganggur (K-31) |
| BIAYA_DISERAP | Pengurang beban, **kredit**: biaya konversi pabrik yang bulan itu dibebankan ke produk dan masuk barang dalam proses, dijumlah atas semua produk = upah langsung per produk (K-33, seluruhnya, termasuk biaya shift tambahan) + energi proses (K-28) + overhead per produk (K-32: alokasi pool variabel dan tetap terserap + bagian mengikuti kegiatan K-29a). **Tidak** termasuk biaya bahan, beban kapasitas menganggur, dan perubahan barang dalam proses. Menurut **produksi** bulan itu, bukan penjualan. |
| KAPITALISASI_BIAYA | Nol: gaji pabrik yang dikapitalisasi menjadi aset pengembangan; porsi kapitalisasi kosong (K-17). Biaya konversi yang masuk persediaan bukan di akun ini, melainkan di BIAYA_DISERAP. |
| AFKIR | Nol (tidak ada penghapusan, K-23) |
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

**Hubungan kontrol TB**, berlaku setiap akhir bulan:
- Jumlah semua akun neraca = nol (SALDO_LABA sudah memuat laba berjalan).
- Jumlah semua akun laba rugi = −(laba bersih kumulatif sejak Januari) + saldo akun IDLE. Tanpa akun IDLE, jumlahnya tepat minus laba bersih kumulatif. IDLE satu-satunya akun reklasifikasi yang terisi di paket ini.
- Besar BIAYA_DISERAP (tanpa tanda) = biaya SDM kelompok LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK (K-58) + penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64) + ketujuh akun OVH_ + ENERGI − IDLE, semuanya kumulatif.
- HPP = biaya bahan yang dipakai (K-27) + besar BIAYA_DISERAP − kenaikan saldo barang dalam proses dan barang jadi sejak saldo pembuka, semuanya kumulatif. Karena itu BIAYA_DISERAP tidak sama dengan bagian konversi di beban pokok; selisihnya adalah perubahan persediaan.

**O.3 Definisi pos rinci.** Satu kalimat per pos di `POS-RINCI.csv`; semua angka per bulan, bukan kumulatif. Unit = pcs untuk garmen, meter untuk kain jadi.

| Pos | Termasuk | Tidak termasuk |
|---|---|---|
| L2.E2.INPUT_STASIUN | Unit masuk stasiun per produk × stasiun (K-21a) | Nol untuk stasiun yang tidak dilewati; tidak dikurangi rework |
| L2.E2.OUTPUT_STASIUN | Unit masuk × (1 − reject stasiun) (K-21a) | Nol untuk stasiun yang tidak dilewati |
| L2.E2.INPUT_UNIT | Input produksi = volume produksi ÷ hasil kali (1 − reject) stasiun yang dilewati (K-21a) | Pengurangan rework (K-25) |
| L2.E2.VOL_PROD | Unit bagus diproduksi (K-23) | Reject |
| L2.E2.STOK_JADI_UNIT | Stok barang jadi akhir (unit) sesudah jual (K-23) | — |
| L3.PRD21.HENTI_TOTAL | Persen henti stasiun = henti lain + jam setup × kali setup ÷ jam kerja kotor shift dasar (K-20) | — |
| L2.E2.JAM_TERSEDIA | Jam tersedia shift dasar (K-20) | Jam shift tambahan |
| L2.E2.JAM_MESIN | Jam mesin dibutuhkan per stasiun, semua produk (K-22) | — |
| L2.E2.JAM_MESIN_P | Jam mesin per produk, semua stasiun (K-22) | — |
| L2.E2.JAM_ORANG_P | Jam orang per produk, semua stasiun, apa pun basis upahnya (jahit dari SAM ÷ efisiensi lini, stasiun lain dari isian) (K-22) | — |
| L2.E2.UTIL_PENENTU | Utilisasi tertinggi di antara stasiun, terhadap jam shift dasar (K-22) | Jam shift tambahan |
| L2.E2.FAKTOR_SERAP | min(1; utilisasi penentu ÷ normal) (K-31) | — |
| L2.E2.SHIFT_AKTIF | Jumlah shift tambahan dibuka per stasiun (bilangan bulat, K-22a) | — |
| L2.E2.BIAYA_SHIFT | Biaya shift tambahan per stasiun, sudah diindeks upah (K-22a) | — |
| L2.E2.SHIFT_PRODUK | Biaya shift tambahan yang dibebankan ke produk (K-33 bagian 2) | Upah variabel dan sisa upah |
| L2.E2.PDPT_KOTOR | Volume jual setelah skenario × harga setelah skenario (K-10) | Afal |
| L2.E2.KLAIM | Pendapatan kotor × persen klaim CMT (K-12) | Potongan dan retur |
| L2.E2.PDPT_NETO | Kotor − potongan − klaim − retur (K-14) | Afal |
| L2.E2.PDPT_GRADE2 | Penjualan afal per produk = reject total × porsi afal terjual × harga afal (K-15) | — |
| L2.E2.HARGA_BAHAN | Harga landed per satuan diterima setelah kurs dan skenario (K-26) | PPN |
| L2.E2.PAKAI | Pemakaian rencana produk × bahan menurut basis pakai, sesudah rework (bahan MASUK) dan selisih pemakaian (K-25) | — |
| L2.E2.PAKAI_M | Jumlah pemakaian per bahan atas produk (K-25) | — |
| L2.E2.BELI_RP | Pembelian satuan × harga bahan (K-26) | PPN |
| L2.E2.HARGA_RATA | Harga rata-rata tertimbang bulan itu (K-27) | — |
| L2.E2.SALDO_BAHAN | Saldo persediaan bahan akhir (Rp) (K-27) | — |
| L2.E2.UPAH_VARIABEL | Upah jam harian (stasiun JAM: potong) + borongan (stasiun BORONG: uji dan kemas) semua produk, sudah diindeks (K-33 bagian 1) | **Biaya shift tambahan** (baru ditambahkan di angka ke lapis umum, K-38) |
| L2.E2.UPAH_VAR_PRODUK | Bagian 1 K-33 per produk | Biaya shift dan sisa upah |
| L2.E2.UPAH_PRODUK | Upah langsung per produk = bagian 1 + 2 + 3 K-33 | — |
| L2.E2.ENERGI | Energi proses per produk, listrik + gas + uap (K-28) | Pool listrik pabrik |
| L2.E2.POOL_LISTRIK_GERAK | Bagian mengikuti kegiatan pool listrik (K-29a) | Bagian dasar |
| L2.E2.POOL_PEML_MESIN_GERAK | Bagian mengikuti kegiatan pool pemeliharaan mesin (K-29a) | Bagian dasar |
| L2.E2.POOL_NILAI | Nilai sepuluh pool; untuk pool 4–6 hanya bagian dasar (K-29, K-32 butir 1) | Bagian mengikuti kegiatan |
| L2.E2.IDLE | Bagian tetap pool yang tidak terserap (K-31) | — |
| L2.E2.OVH_GERAK | Bagian mengikuti kegiatan ketiga pool yang dibebankan ke produk (K-29a) | Alokasi pool |
| L2.E2.OVH_PRODUK | Alokasi pool (variabel + tetap terserap) + bagian mengikuti kegiatan per produk (K-32) | Energi proses, upah langsung |
| L2.E2.BIAYA_PROD | Bahan + upah langsung + energi + overhead per produk (K-34) | WIP awal |
| L2.E2.SALDO_WIP | Saldo barang dalam proses akhir (K-34) | — |
| L2.E2.HPP_UNIT | Biaya rata-rata per unit barang jadi bulan itu (K-35) | — |
| L2.E2.HPP | Beban pokok produk = volume jual × biaya per unit (K-35) | Kapasitas menganggur |
| L2.E2.SALDO_JADI | Saldo barang jadi akhir (Rp) (K-35) | — |

---

## P. Anggota dimensi, isian teks, dan pembagi

**(a) Dimensi, anggota, dan atribut yang dipakai masukan.** Daftar resmi ada di `masukan/anggota.csv`; urutan baris di sana adalah urutan anggota.

Lingkup `E2` (daftar ini mengisi L2.E2.PRODUK, L2.E2.KANAL, L2.E2.STASIUN, L2.E2.BAHAN, L2.E2.JENIS_ENERGI, L2.E2.POOL dan menggantikan daftar di L3.PRD21.PRODUK, L3.PRD21.KANAL, L3.PRD21.STASIUN, L3.PRD21.BAHAN, L3.PRD21.JENIS_ENERGI):
- produk `p`: `garmen FOB atasan`, `garmen FOB bawahan`, `garmen CMT` (satuan pcs), `kain jadi` (satuan meter);
- kanal `c`: `pembeli merek FOB`, `pembeli CMT`, `distributor kain`, `ritel dan daring` (semuanya kena PPN penuh). Kanal dipakai bersama lapis umum (piutang, cadangan, porsi kena PPN, komisi, pengiriman, listing);
- stasiun `s`, **berurutan** (urutan ini menentukan faktor hilir dan input produksi, K-21a): `potong`, `jahit`, `washing dan finishing`, `tenun atau rajut`, `celup kain`, `uji dan kemas`. Dua atribut per stasiun, ditulis di `anggota.csv` dan juga di `isian.csv` dengan nilai sama: `L3.PRD21.GRUP_STASIUN` = golongan jam orang (K-22): `JAHIT` untuk jahit, `LAIN` untuk lima stasiun lain; `L3.PRD21.BASIS_UPAH_L3` = basis upah (K-33): `JAM` untuk potong, `BULANAN` untuk jahit, washing dan finishing, tenun atau rajut, dan celup kain, `BORONG` untuk uji dan kemas. Nama `jahit` dirujuk langsung oleh rumus lapis khusus (jam orang per pcs jahit, memo target jam) dan wajib persis;
- bahan `m`: `kain utama`, `benang`, `aksesori`, `zat warna dan kimia`, `karton dan kemasan`. Kelima nama dirujuk langsung oleh rumus lapis khusus (K-24) dan wajib persis. Tidak ada atribut kelompok kemasan yang diisi (K-17);
- energi `j`: `listrik`, `gas`, `uap`;
- pool `g`, **berurutan** seperti tabel K-29: `SDM tidak langsung`, `staf pabrik`, `penyusutan pabrik`, `listrik pabrik`, `air dan utilitas`, `pemeliharaan mesin`, `pemeliharaan bangunan`, `rumah tangga pabrik`, `mutu dan sanitasi`, `asuransi pabrik`. Porsi variabel pool (K-30) diisi menurut nama ini.

Lingkup `L1`:
- kelompok SDM `k`: `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` (wajib persis);
- tujuan `u`: `PABRIK`, `JUAL`, `UMUM` (wajib persis);
- departemen `d`: `keuangan dan umum`;
- aset `a` dengan atribut tujuan (`L1.11.TUJUAN`): `mesin jahit dan potong` (PABRIK), `mesin rajut dan celup` (PABRIK), `mesin stenter baru` (PABRIK; aset baru, belanja Januari dan Februari, siap pakai Februari), `kendaraan distribusi` (JUAL; dilepas Maret), `peralatan kantor` (UMUM);
- sewa `l`: `gudang barang jadi`, tujuan PABRIK (`L1.12.TUJUAN_SEWA`), mulai Februari;
- fasilitas `f` dengan atribut jenis (`L1.12.JENIS`): `kredit investasi` (BERJANGKA), `rekening koran` (REVOLVER).

Isian teks di `isian.csv` (bukan angka): status bulan `BP` (L1.1.STATUS); penanda rute `YA` (L2.E2.TIDAK_LEWAT, sepuluh sel produk × stasiun, K-21); penanda titik pakai `YA` (L2.E2.STASIUN_PROSES: washing dan finishing, celup kain, K-25); basis pakai `MASUK`, `PROSES`, `BAGUS` (L2.E2.BASIS_PAKAI, K-25); golongan stasiun dan basis upah seperti di atas; tujuan aset, tujuan sewa, dan jenis fasilitas seperti di atas. Isian berperiode menimpa isian `*` untuk bulan itu (K-26: harga pesanan kain utama dan benang).

**(b) Pembagi yang bisa nol dan perlakuannya.** Pada masukan ini pembagi yang bernilai nol hanya:
- efisiensi marker garmen CMT dan kain jadi (kosong): resep kain utama nol (K-24);
- efisiensi lini kain jadi (kosong): jam orang per meter di jahit nol (K-22); kain jadi memang tidak lewat jahit;
- harga setelah skenario untuk sembilan pasangan produk × kanal tanpa harga: persen klaim nol (K-12); pasangan itu juga tanpa volume.

Perlakuan bila nol (pembagi lain tidak nol di masukan ini):
- 1 − susut terima (K-26): harga landed nol;
- isi per kemasan (K-24): resep karton dan kemasan nol;
- jam kerja kotor stasiun (K-20): bagian setup dari persen henti nol;
- jam tersedia shift dasar (K-22): utilisasi nol; jam satu shift (K-22a): tidak ada shift dibuka;
- stok satuan awal + pembelian bahan (K-27): harga rata-rata nol;
- stok barang jadi awal + produksi (K-35): biaya per unit nol;
- jumlah basis pool semua produk (K-31, K-32): pool itu tidak dialokasi dan seluruh bagian variabel dan tetap terserapnya masuk beban kapasitas menganggur;
- jumlah jam mesin semua produk (K-29a): bagian mengikuti kegiatan tidak dialokasi ke produk; jam mesin stasiun (K-33 bagian 2): biaya shift stasiun itu tidak dialokasi (jahit punya jam mesin di ketiga bulan);
- **tanpa penjaga** (mesin memberi galat, bukan nol): utilisasi kapasitas normal (K-31), jumlah jam orang semua produk (K-33 bagian 3), dan hasil kali (1 − reject) di stasiun yang dilewati (K-21a; reject 100%). Ketiganya tidak nol di masukan ini.
