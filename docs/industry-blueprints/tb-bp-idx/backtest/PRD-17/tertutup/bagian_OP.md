## O. Pos memo, pos rinci, dan isi akun TB

### O.1 Pos engine dan lapis khusus PRD-17 yang tidak memengaruhi laporan
Pos berikut adalah memo, analisis, atau cek, dan tidak masuk KUNCI kecuali yang tercantum di `POS-RINCI.csv`:
- di engine: kapasitas per bulan (dengan dan tanpa shift tambahan), cek kapasitas unit, mesin, dan jam orang, kebutuhan operator per stasiun, stasiun penentu, unit terjual per produk, harga bersih per unit, laba kotor dan margin per unit, bagian variabel beban pokok dan overhead variabel per produk, cek alokasi habis, cek upah langsung habis terbagi, cek mutasi bahan dan barang jadi (saldo Rp = unit × harga rata-rata), dan cek pemakaian lawan buku besar;
- di lapis khusus: utilisasi per stasiun dan utilisasi molding, selisih pemakaian bahan dalam rupiah, analisis per pcs (harga bersih, beban pokok, bahan, upah, energi, overhead, barang dalam proses, margin, penyusutan pabrik per unit menurut jam mesin, biaya tunai per unit), biaya kapasitas menganggur dan persediaan total (jumlah ulang), harga bersih per kg setara, volume jual dalam kg, bahan per kg hasil baik, tinta, perekat, dan masterbatch per kg, overhead per jam mesin, biaya roll film per kg, berat film dari ketebalan × densitas resin × luas film dan cek berat BOM kantong lawan berat itu, nilai perolehan cetakan per produk menurut model (porsi cetakan × harga perolehan aset bertanda cetakan) dan penyusutan cetakan per pcs (nilai itu ÷ (umur shot × cavity aktif)). Untuk kantong cavity aktif kosong, sehingga penyusutan cetakan per pcs kantong nol (pembagi nol dijaga). Semua memo ini tidak mengalir ke laporan;
- lapis umum: analisis kontribusi (biaya variabel, biaya tetap, rasio kontribusi, titik impas, DOL, margin keamanan) dan cek jumlah orang (jumlah orang LANGSUNG + pekerja harian lawan kebutuhan operator).

Input yang hanya menggerakkan memo di atas: L3.PRD17.TEBAL_FILM, L3.PRD17.DENSITAS_RESIN, L3.PRD17.LUAS_FILM_PCS, L3.PRD17.UMUR_SHOT, L3.PRD17.PORSI_CETAKAN, L3.PRD17.KELAS_CETAKAN (atribut aset; hanya `cetakan dan silinder cetak` bertanda CETAKAN). Berat per pcs (L3.PRD17.GRAM_PCS) dipakai resep dan harga (K-24, K-10a) dan juga memo per kg.

Pembanding aktual (surat jalan, diterima, pemakaian bahan, berat aktual per pcs, nilai perolehan dan penyusutan cetakan menurut register, mutasi barang jadi menurut GL, input, hasil baik, dan reject fisik, penjualan bruto menurut GL, overhead menurut kelompok akun GL, kWh meter dan kWh tagihan) kosong pada bulan BP, dan cek yang merujuknya tidak dinilai. Nilai perolehan cetakan per produk adalah cermin register aset (sudah termasuk di aset tetap lapis umum) dan tidak punya saldo pembuka terpisah.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L3.PRD17.SJ_AKTUAL, L3.PRD17.TERIMA_AKTUAL, L3.PRD17.PAKAI_AKTUAL, L3.PRD17.GRAM_AKTUAL, L3.PRD17.NILAI_CETAKAN, L3.PRD17.PENY_CETAKAN_REGISTER, L3.PRD17.GL_MUTASI_JADI, L3.PRD17.INPUT_FISIK, L3.PRD17.BAIK_FISIK, L3.PRD17.REJECT_FISIK, L3.PRD17.PDPT_GL, L3.PRD17.KELOMPOK_GL, L3.PRD17.KWH_METER, L3.PRD17.KWH_TAGIHAN, L2.E2.GARANSI_PAKAI_GL.

### O.2 Definisi pos rinci (`POS-RINCI.csv`)
Satu kalimat per pos: apa yang termasuk dan apa yang tidak. Semua pos per bulan; pos Rp dalam rupiah penuh.

| Pos | Isi |
|---|---|
| L2.E2.INPUT_STASIUN | Unit masuk produk × stasiun menurut K-21a, termasuk unit yang nanti di-reject di stasiun itu dan sesudahnya; nol di stasiun yang tidak dilewati. |
| L2.E2.OUTPUT_STASIUN | Unit masuk × (1 − reject stasiun itu); tidak dikurangi reject stasiun hilir; nol di stasiun yang tidak dilewati. |
| L2.E2.INPUT_UNIT | Input produksi produk (K-21a) = unit masuk stasiun pertama dalam daftar; termasuk semua unit reject, tidak dikurangi regrind. |
| L2.E2.VOL_PROD | Volume produksi unit bagus (K-23); tidak termasuk reject. |
| L2.E2.STOK_JADI_UNIT | Stok barang jadi akhir bulan dalam pcs (K-23); bukan target stok, melainkan hasil mutasi. |
| L3.PRD17.HENTI_TOTAL | Persen henti stasiun = henti lain + bagian setup (K-20), sebagai pecahan; tidak termasuk jam shift tambahan. |
| L2.E2.JAM_TERSEDIA | Jam mesin tersedia shift dasar per stasiun (K-20); **tidak** termasuk jam shift tambahan. |
| L2.E2.JAM_MESIN | Jam mesin dibutuhkan per stasiun = Σ produk unit masuk × jam mesin per unit masuk (K-22). |
| L2.E2.JAM_MESIN_P | Jam mesin per produk dijumlah atas semua stasiun (K-22); basis pool 3–6 dan 10 serta bagian mengikuti kegiatan. |
| L2.E2.JAM_ORANG_P | Jam orang per produk dijumlah atas semua stasiun (K-22), termasuk stasiun berbasis BULANAN dan BORONG; basis pool 1, 2, 8 dan sisa upah langsung. |
| L2.E2.UTIL_PENENTU | Utilisasi tertinggi di antara stasiun terhadap jam tersedia shift dasar (pecahan, boleh > 1); tidak memakai jam shift tambahan. |
| L2.E2.FAKTOR_SERAP | min(1; utilisasi penentu ÷ utilisasi normal) (K-31). |
| L2.E2.SHIFT_AKTIF | Jumlah shift tambahan dibuka per stasiun, bilangan bulat setelah pembulatan ke atas dan batas cadangan (K-22a). |
| L2.E2.BIAYA_SHIFT | Biaya shift tambahan per stasiun setelah indeks upah dan skenario upah (K-22a). |
| L2.E2.SHIFT_PRODUK | Bagian biaya shift tambahan semua stasiun yang dibebankan ke produk menurut jam mesin produk di stasiun itu (K-33 butir 2); tidak termasuk upah borongan. |
| L3.PRD17.HARGA_JUAL_RESIN | Harga daftar per pcs sebelum skenario harga (K-10a): premi konversi + porsi diteruskan × harga resin × resep resin; tanpa bahan selain resin. |
| L2.E2.PDPT_KOTOR | Volume jual × harga setelah skenario per produk × kanal (K-10); sebelum potongan, klaim, dan retur; tanpa afal. |
| L2.E2.PDPT_NETO | Kotor − potongan − klaim − retur per produk × kanal (K-14); tanpa penjualan afal dan tanpa PPN. |
| L2.E2.PDPT_GRADE2 | Penjualan afal per produk (K-15) = unit reject total × porsi afal terjual × harga bersih afal; tidak termasuk pendapatan neto produk. |
| L3.PRD17.RESEP_CAMPURAN | Resep resin dan masterbatch dalam kg per pcs (K-24) = gram per pcs × porsi ÷ 1.000; nol untuk bahan bukan CAMPURAN; sebelum regrind dan selisih pemakaian. |
| L3.PRD17.HARGA_LANDED | Harga landed per satuan diterima (K-26) sebelum skenario bahan dan tanpa unsur USD. |
| L2.E2.PAKAI | Pemakaian rencana produk × bahan dalam satuan bahan (K-25), termasuk selisih pemakaian dan sudah dikurangi regrind untuk bahan MASUK. |
| L2.E2.PAKAI_M | Pemakaian per bahan = Σ produk pemakaian rencana. |
| L2.E2.BELI_RP | Pembelian bahan dalam Rp tanpa PPN (K-26) = pembelian satuan × harga bahan. |
| L2.E2.HARGA_RATA | Harga rata-rata tertimbang bulanan per satuan bahan (K-27). |
| L2.E2.SALDO_BAHAN | Saldo persediaan bahan akhir dalam Rp (K-27). |
| L2.E2.UPAH_VARIABEL | Upah harian dan borongan **engine** (K-33 butir 1) setelah indeks upah dan skenario; **tidak** termasuk biaya shift tambahan (yang baru ditambahkan di lapis umum, K-38) dan tidak termasuk gaji bulanan. |
| L2.E2.UPAH_VAR_PRODUK | Bagian upah harian dan borongan engine per produk (K-33 butir 1); tanpa biaya shift dan tanpa sisa upah. |
| L2.E2.UPAH_PRODUK | Upah langsung per produk = butir 1 + butir 2 (biaya shift) + butir 3 (sisa) K-33. |
| L2.E2.ENERGI | Energi proses per produk (K-28), dijumlah atas stasiun dan jenis energi; tidak termasuk pool listrik pabrik. |
| L2.E2.POOL_LISTRIK_GERAK | Bagian listrik pabrik yang mengikuti kegiatan (K-29a) = tarif × jumlah jam mesin semua produk × indeks inflasi × skenario energi; tanpa bagian dasar. |
| L2.E2.POOL_NILAI | Nilai sepuluh pool sebagai dasar pemisahan variabel/tetap (K-29, K-32 langkah 1); pool 4–6 **hanya bagian dasar**, tanpa bagian mengikuti kegiatan. |
| L2.E2.IDLE | Beban kapasitas menganggur (K-31): bagian tetap tidak terserap ditambah pool tanpa basis (nol di paket ini). |
| L2.E2.OVH_GERAK | Bagian mengikuti kegiatan pool 4–6 yang dibebankan ke produk menurut porsi jam mesin (K-29a). |
| L2.E2.OVH_PRODUK | Overhead per produk = alokasi sepuluh pool (variabel + tetap terserap) + bagian mengikuti kegiatan (K-32); tanpa energi proses, upah, dan beban menganggur. |
| L2.E2.BIAYA_PROD | Biaya produksi bulan itu per produk = bahan + upah langsung + energi + overhead (K-34); sebelum mutasi WIP. |
| L2.E2.SALDO_WIP | Saldo akhir barang dalam proses per produk dalam Rp (K-34). |
| L2.E2.HPP_UNIT | Biaya rata-rata per pcs barang jadi bulan itu (K-35). |
| L2.E2.HPP | Beban pokok per produk = volume jual × biaya per unit (K-35); tanpa beban menganggur. |
| L2.E2.SALDO_JADI | Saldo akhir barang jadi per produk dalam Rp (K-35). |

### O.3 Isi akun TB (`AKUN-TB.csv`)
Tanda: debit positif, kredit negatif. Akun laba rugi tidak punya saldo pembuka, sehingga saldo akun laba rugi bulan t = **jumlah sejak Januari sampai bulan t** (kumulatif, belum ditutup). Akun beban dan akun pengurang pendapatan (potongan, klaim, retur) positif; akun pendapatan dan akun pengurang beban negatif.

Biaya pabrik dicatat penuh **menurut sifatnya** di akun gaji, upah, BPJS, penyusutan, overhead, dan energi. Bagian yang bulan itu dibebankan ke produk dikeluarkan lagi dari beban lewat akun pengurang `BIAYA_DISERAP`, karena menjadi persediaan; ia baru menjadi beban lewat HPP saat barangnya terjual. Jadi biaya konversi **tidak** tercatat dua kali. Yang masih tercatat ulang hanya beban kapasitas menganggur: biayanya sudah ada di akun menurut sifat dan muncul sekali lagi di IDLE, akun reklasifikasi yang belum punya akun lawan.

Akun laba rugi yang terisi di masukan ini (semua engine E2 = satu-satunya engine; tidak ada eliminasi):

| Akun | Isi bulanan yang dijumlah sejak Januari |
|---|---|
| PENJUALAN | − pendapatan kotor semua produk dan kanal (K-10). |
| POTONGAN | + potongan dagang (K-11). |
| KLAIM | + klaim pelanggan (K-12). |
| RETUR | + retur penjualan (K-13). |
| PDPT_SAMPINGAN | − penjualan afal semua produk (K-15). |
| HPP | + beban pokok semua produk (K-35), tanpa beban menganggur. |
| IDLE | + beban kapasitas menganggur (K-31). |
| BIAYA_DISERAP | − (pengurang beban, saldo kredit) biaya konversi pabrik yang bulan itu dibebankan ke produk dan masuk barang dalam proses, dijumlah atas semua produk = upah langsung per produk (K-33, seluruhnya, termasuk biaya shift tambahan) + energi proses (K-28) + overhead per produk (K-32: alokasi pool variabel dan tetap terserap + bagian mengikuti kegiatan K-29a). **Tidak** termasuk biaya bahan, beban kapasitas menganggur, dan perubahan barang dalam proses. Menurut **produksi** bulan itu, bukan penjualan. |
| ENERGI | + energi proses semua produk (K-28), seluruhnya, termasuk bagian yang masih di persediaan. |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | + biaya pool 4, 5, 6 masing-masing = bagian dasar + bagian mengikuti kegiatan (K-29, K-29a). |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | + biaya pool 7, 8, 9, 10 (dasar × indeks inflasi). |
| GAJI_POKOK | + gaji bulanan (gaji pokok, tunjangan, lembur) lima kelompok (K-51). |
| UPAH_HARIAN | + upah harian dan borongan kelompok LANGSUNG di lapis umum (K-52) = upah harian dan borongan engine + biaya shift tambahan. |
| THR, BONUS | + beban THR dan bonus lima kelompok (K-53, K-54). |
| BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | + iuran BPJS bagian perusahaan per program, lima kelompok (K-55). |
| IMBALAN | + beban imbalan kerja (K-57). |
| KIRIM, KOMISI, PROMOSI, LISTING | + beban pengiriman, komisi, promosi, listing (K-40 sampai K-43). |
| CKPN_BEBAN | + beban kerugian piutang (K-90); negatif bila cadangan turun. |
| GA_SEWA_KANTOR, GA_ATK, GA_PROFESIONAL | + beban umum tunai pos itu (K-45); pos beban umum lain nol. |
| PENY | + penyusutan semua aset tetap, semua tujuan (K-62), termasuk aset pabrik yang masuk pool 3. |
| PENY_ROU | + penyusutan aset hak guna (K-64). |
| AMORT_PREPAID | + amortisasi biaya dibayar di muka (K-65). |
| BUNGA_BANK, BUNGA_SEWA | + bunga pinjaman (berjangka dan revolver) dan bunga sewa (K-70, K-71, K-64). |
| PDPT_BUNGA | − pendapatan bunga (K-100). |
| LAIN_LAIN | − input pendapatan lain-lain (positif = pendapatan) (K-100). |
| LABA_JUAL_ASET | − laba pelepasan aset (K-63); positif bila rugi. |
| PAJAK_KINI | + beban pajak kini (K-83). |

Akun laba rugi lain (PROVISI_BEBAN, PAJAK_TANGGUHAN, PPH_FINAL, SELISIH_KURS, DERIVATIF_LR, JASA_MANAJEMEN, JUAL_KHUSUS, VARIANS, AFKIR, BEBAN_NRV, KAPITALISASI_BIAYA, semua K18_, K20_, dan K3_ beban, serta GA_ selain tiga di atas) bernilai nol. KAPITALISASI_BIAYA nol: gaji pabrik yang dikapitalisasi menjadi aset pengembangan; porsi kapitalisasi kosong (K-17). Biaya konversi yang masuk persediaan bukan di akun ini, melainkan di BIAYA_DISERAP.

Akun neraca: saldo akhir bulan (bukan kumulatif arus), dengan tanda alami: KAS, PIUTANG (piutang bruto termasuk PPN), CKPN (− cadangan), PREPAID, PERS_BAHAN, PERS_WIP, PERS_JADI, ASET_TETAP (harga perolehan semua aset), AKUM (− akumulasi penyusutan), ADP, ROU (nilai aset hak guna setelah penyusutan), UTANG_USAHA, UTANG_LAIN, AKRUAL, UTANG_THR, UTANG_GAJI, UTANG_BPJS, UTANG_BONUS, LIAB_IMBALAN, UTANG_BANK (berjangka + revolver), LIAB_SEWA, MODAL, SALDO_LABA (termasuk laba berjalan) masing-masing = saldo pos itu di K-60 sampai K-96 (liabilitas dan ekuitas negatif). Pajak disajikan **bruto**: PPN_MASUK = + PPN masukan kumulatif sejak Januari; UTANG_PPN = − (saldo PPN bertanda K-82 + PPN masukan kumulatif); PPH25 = + angsuran PPh 25 kumulatif sejak Januari; UTANG_PPH = − (utang PPh bertanda K-84 + PPh 25 kumulatif).

**Hubungan kontrol TB**, berlaku setiap akhir bulan:
- Jumlah semua akun neraca = nol (SALDO_LABA sudah memuat laba berjalan).
- Jumlah semua akun laba rugi = −(laba bersih kumulatif sejak Januari) + saldo akun IDLE. Tanpa akun IDLE, jumlahnya tepat minus laba bersih kumulatif. IDLE satu-satunya akun reklasifikasi yang terisi di paket ini.
- Besar BIAYA_DISERAP (tanpa tanda) = biaya SDM kelompok LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK (K-58) + penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64) + ketujuh akun OVH_ + ENERGI − IDLE, semuanya kumulatif.
- HPP = biaya bahan yang dipakai (K-27) + besar BIAYA_DISERAP − kenaikan saldo barang dalam proses dan barang jadi sejak saldo pembuka, semuanya kumulatif. Karena itu BIAYA_DISERAP tidak sama dengan bagian konversi di beban pokok; selisihnya adalah perubahan persediaan.

---

## P. Anggota dimensi, isian teks, dan pembagi

**(a) Dimensi, anggota, dan atribut yang dipakai masukan.** Daftar resmi ada di `masukan/anggota.csv`; urutan baris di sana adalah urutan anggota.

Lingkup `E2` (daftar ini mengisi L2.E2.PRODUK, L2.E2.KANAL, L2.E2.STASIUN, L2.E2.BAHAN, L2.E2.JENIS_ENERGI, L2.E2.POOL dan menggantikan daftar di L3.PRD17.PRODUK, L3.PRD17.KANAL, L3.PRD17.STASIUN, L3.PRD17.BAHAN, L3.PRD17.JENIS_ENERGI):
- produk `p` (satuan pcs): `ember dan tutup` (cetak injeksi), `botol dan jeriken` (cetak tiup), `kantong film cetak` (ekstrusi, cetak dan laminasi, potong);
- kanal `c`: `distributor dan grosir`, `pabrik pengguna kemasan`, `ritel modern`. Kanal `daring` dari catatan registry **tidak** dipakai (tidak ada di `anggota.csv`). Kanal dipakai bersama lapis umum (piutang, cadangan, porsi kena PPN, komisi, pengiriman, listing); ketiganya berporsi kena PPN 1;
- stasiun `s`, **berurutan dari hulu** (urutan ini menentukan faktor hilir dan input produksi, K-21a): `pencampuran`, `molding`, `ekstrusi film`, `cetak dan laminasi`, `potong dan kantong`, `uji dan kemas`. Dua atribut: golongan stasiun `L3.PRD17.GRUP_STASIUN` (K-22) = `SIKLUS` untuk molding, `LAIN` untuk lima stasiun lain; basis upah `L3.PRD17.BASIS_UPAH_L3` (K-33) = `BULANAN` untuk pencampuran, molding, ekstrusi film, dan cetak dan laminasi; `BORONG` untuk potong dan kantong serta uji dan kemas. Nilai yang sama juga ditulis di `isian.csv`. Nama `molding` dirujuk langsung oleh rumus lapis khusus dan wajib persis;
- bahan `m`: `resin`, `masterbatch`, `tinta cetak`, `film laminasi`, `perekat`. Atribut `L3.PRD17.KELOMPOK_BAHAN` = `CAMPURAN` untuk resin dan masterbatch, `PENOLONG` untuk tinta cetak dan perekat, `LAMINASI` untuk film laminasi (hanya CAMPURAN yang berarti bagi hitungan, K-24). Nama `resin`, `masterbatch`, `tinta cetak`, `film laminasi`, dan `perekat` dirujuk langsung oleh rumus lapis khusus dan wajib persis. Satuan: resin, masterbatch, tinta, perekat dalam kg; film laminasi dalam m²;
- energi `j`: `listrik`, `gas`;
- pool `g`, **berurutan** seperti tabel K-29: `SDM tidak langsung`, `staf pabrik`, `penyusutan pabrik`, `listrik pabrik`, `air dan utilitas`, `pemeliharaan mesin`, `pemeliharaan bangunan`, `rumah tangga pabrik`, `mutu dan sanitasi`, `asuransi pabrik`. Porsi variabel pool (K-30) diisi menurut nama ini.

Lingkup `L1`:
- kelompok SDM `k`: `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` (wajib persis);
- tujuan `u`: `PABRIK`, `JUAL`, `UMUM` (wajib persis);
- departemen `d`: `keuangan dan umum`;
- aset `a` dengan atribut tujuan (`L1.11.TUJUAN`): `mesin injeksi dan tiup` (PABRIK), `cetakan dan silinder cetak` (PABRIK; juga bertanda `L3.PRD17.KELAS_CETAKAN` = CETAKAN, hanya untuk memo O.1), `mesin ekstrusi baru` (PABRIK; aset baru, siap pakai Februari), `kendaraan distribusi` (JUAL; dilepas Maret), `peralatan kantor` (UMUM);
- sewa `l`: `gudang barang jadi`, tujuan PABRIK (`L1.12.TUJUAN_SEWA`), mulai Februari;
- fasilitas `f` dengan atribut jenis (`L1.12.JENIS`): `kredit investasi` (BERJANGKA), `rekening koran` (REVOLVER).

Isian teks di `isian.csv` (bukan angka): status bulan `BP` (L1.1.STATUS); penanda rute `YA` (L2.E2.TIDAK_LEWAT, tujuh sel produk × stasiun, K-21); basis pakai `MASUK` dan `PROSES` (L2.E2.BASIS_PAKAI, K-25); titik pakai `YA` (L2.E2.STASIUN_PROSES, hanya `cetak dan laminasi`); golongan stasiun, basis upah, dan kelompok bahan seperti di atas.

**(b) Pembagi yang bisa nol dan perlakuannya.** Pada masukan ini satu-satunya pembagi yang bernilai nol adalah **cavity aktif kantong** (kosong): jam mesin per pcs kantong di molding nol (K-22; kantong memang tidak lewat molding), dan penyusutan cetakan per pcs kantong (memo O.1) nol. Pembagi lain tidak nol. Perlakuan bila nol:
- cavity aktif (K-22): jam mesin molding produk itu nol; umur shot × cavity aktif (memo O.1): penyusutan cetakan per pcs nol;
- 1 − susut terima (K-26): harga landed nol;
- jam kerja kotor stasiun (K-20): bagian setup dari persen henti nol;
- jam tersedia shift dasar (K-22): utilisasi nol; jam satu shift (K-22a): tidak ada shift dibuka;
- stok satuan awal + pembelian bahan (K-27): harga rata-rata nol;
- stok barang jadi awal + produksi (K-35): biaya per unit nol;
- jumlah basis pool semua produk (K-31, K-32): pool itu tidak dialokasi dan seluruh bagian variabel dan tetap terserapnya masuk beban kapasitas menganggur;
- jumlah jam mesin semua produk (K-29a): bagian mengikuti kegiatan tidak dialokasi ke produk; jam mesin stasiun (K-33 butir 2): biaya shift stasiun itu tidak dialokasi;
- **tanpa penjaga** (mesin memberi galat, bukan nol): utilisasi kapasitas normal (K-31), jumlah jam orang semua produk (K-33 butir 3), dan hasil kali (1 − reject) di stasiun yang dilewati (K-21a; reject 100%). Ketiganya tidak nol di masukan ini.
