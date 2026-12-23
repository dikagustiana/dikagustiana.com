## O. Engine dan lapis khusus PRD-22 yang tidak memengaruhi laporan
Pos berikut adalah memo, analisis, atau cek, dan tidak masuk KUNCI kecuali yang tercantum di `POS-RINCI.csv`:
- di engine: kapasitas per bulan (dengan dan tanpa shift tambahan), cek kapasitas unit, mesin, dan jam orang, kebutuhan operator per stasiun, stasiun penentu, unit terjual per produk, harga bersih per unit, laba kotor dan margin per unit, bagian variabel beban pokok dan overhead variabel per produk, cek alokasi habis, cek upah langsung habis terbagi, cek mutasi bahan dan barang jadi (saldo Rp = unit × harga rata-rata), dan cek pemakaian lawan buku besar;
- di lapis khusus: utilisasi per stasiun dan utilisasi press curing, selisih pemakaian bahan dalam rupiah, analisis per pcs (harga bersih, beban pokok, bahan, upah, energi, overhead, barang dalam proses, margin, penyusutan pabrik per unit menurut jam mesin, biaya tunai per unit), biaya kapasitas menganggur dan persediaan total (jumlah ulang), volume jual per part, bauran kanal, yield bahan, first pass yield inspeksi, biaya mutu per pcs, output per jam mesin building, dan overhead per unit hasil.
- Lapis umum: analisis kontribusi (biaya variabel, biaya tetap, rasio kontribusi, titik impas, DOL, margin keamanan) dan cek jumlah orang (jumlah orang LANGSUNG + pekerja harian lawan kebutuhan operator).

Pembanding aktual (surat jalan, diterima, pemakaian dan opname bahan, pcs subkon dikirim, diterima, dan ditolak, jam press jalan dan berhenti, mutasi barang jadi menurut GL, input, hasil baik, dan reject fisik, penjualan bruto menurut GL, overhead menurut kelompok akun GL) kosong pada bulan BP, dan cek yang merujuknya tidak dinilai.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L3.PRD22.SJ_AKTUAL, L3.PRD22.TERIMA_AKTUAL, L3.PRD22.PAKAI_AKTUAL, L3.PRD22.OPNAME_AKHIR, L3.PRD22.SUBKON_KIRIM, L3.PRD22.SUBKON_TERIMA, L3.PRD22.SUBKON_REJECT, L3.PRD22.JAM_JALAN, L3.PRD22.JAM_HENTI, L3.PRD22.GL_MUTASI_JADI, L3.PRD22.INPUT_FISIK, L3.PRD22.BAIK_FISIK, L3.PRD22.REJECT_FISIK, L3.PRD22.PDPT_GL, L3.PRD22.KELOMPOK_GL, L2.E2.GARANSI_PAKAI_GL.

**Isi akun TB laba rugi (tambahan revisi 11).** Neraca saldo pembuka (`tb_awal.csv`) hanya berisi akun neraca, jadi setiap akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = **jumlah kumulatif** Januari sampai bulan itu, debit positif: beban bertanda positif; pendapatan dan akun pengurang beban bertanda negatif. Biaya pabrik dicatat **menurut sifatnya** di akun SDM, penyusutan, overhead, dan energi. Bagian yang bulan itu dibebankan ke produk dikeluarkan lagi dari beban lewat akun pengurang BIAYA_DISERAP karena menjadi persediaan, lalu menjadi beban lewat HPP pada saat barangnya terjual. Jadi biaya konversi **tidak** tercatat dua kali. Yang masih tercatat ulang hanya beban kapasitas menganggur: biayanya sudah ada di akun menurut sifat dan muncul sekali lagi di IDLE, akun reklasifikasi yang belum punya akun lawan. Laporan laba rugi tetap dihitung dari kebijakan K-100, bukan dari TB.

Akun biaya pabrik dan beban pokok (akun laba rugi lain mengikuti nomor kebijakannya masing-masing):

| Akun | Isi (per bulan, lalu dikumulatifkan) |
|---|---|
| BIAYA_DISERAP | Pengurang beban: biaya konversi pabrik yang bulan itu dibebankan ke produk dan masuk barang dalam proses, semua produk = upah langsung per produk (K-33, ketiga bagian, termasuk biaya shift tambahan) + energi proses (K-28) + overhead per produk (K-32: alokasi pool variabel dan tetap terserap + bagian mengikuti kegiatan K-29a). **Tidak termasuk** biaya bahan dan beban kapasitas menganggur. Nilainya menurut **produksi** bulan itu, bukan penjualan. Bersaldo **kredit**, ditulis negatif |
| KAPITALISASI_BIAYA | Pengurang beban: biaya SDM pabrik yang dikapitalisasi menjadi aset pengembangan produk; nol di paket ini karena porsi dikapitalisasi kosong (K-17). Biaya konversi yang masuk persediaan **bukan** di akun ini, melainkan di BIAYA_DISERAP |
| HPP | Beban pokok produk saja (K-35: volume jual × biaya per unit), tanpa kapasitas menganggur dan afkir |
| IDLE | Beban kapasitas menganggur (K-31) |
| AFKIR, VARIANS | Nol di paket ini (K-35, K-36) |
| ENERGI | Energi proses semua produk (K-28) |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | Biaya pool 4, 5, 6: bagian dasar + bagian mengikuti kegiatan (K-29, K-29a), sebelum alokasi |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | Biaya pool 7–10 (K-29), sebelum alokasi |
| GAJI_POKOK, THR, BONUS, dan lima akun BPJS_ | Biaya SDM menurut jenis (K-51, K-53, K-54, K-55), kelima kelompok, bukan hanya pabrik |
| UPAH_HARIAN | Upah harian dan borongan kelompok LANGSUNG, termasuk biaya shift tambahan (K-38, K-52) |
| PENY, PENY_ROU | Penyusutan aset tetap (K-62) dan aset hak guna (K-64), semua tujuan |

Hubungan kontrol TB setiap akhir bulan:
- Jumlah semua akun neraca = nol; akun SALDO_LABA di TB sudah memuat laba tahun berjalan.
- Jumlah semua akun laba rugi (kumulatif, debit positif) = − laba bersih kumulatif + saldo IDLE. IDLE satu-satunya akun reklasifikasi tanpa akun lawan di paket ini; tanpa IDLE, jumlah akun laba rugi sama dengan minus laba bersih kumulatif.
- Besar BIAYA_DISERAP (tanpa tanda) = biaya SDM kelompok LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK (K-58) + penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64) + ketujuh akun OVH_ + ENERGI − IDLE, semuanya kumulatif.
- HPP = biaya bahan yang dipakai (K-27) + besar BIAYA_DISERAP − kenaikan saldo barang dalam proses dan barang jadi sejak saldo pembuka, semuanya kumulatif. Karena itu BIAYA_DISERAP tidak sama dengan bagian konversi di beban pokok; selisihnya adalah perubahan persediaan.

---

## P. Anggota dimensi, isian teks, dan pembagi

**(a) Dimensi, anggota, dan atribut yang dipakai masukan.** Daftar resmi ada di `masukan/anggota.csv`; urutan baris di sana adalah urutan anggota.

Lingkup `E2` (daftar ini mengisi L2.E2.PRODUK, L2.E2.KANAL, L2.E2.STASIUN, L2.E2.BAHAN, L2.E2.JENIS_ENERGI, L2.E2.POOL dan menggantikan daftar di L3.PRD22.PRODUK, L3.PRD22.KANAL, L3.PRD22.STASIUN, L3.PRD22.BAHAN, L3.PRD22.JENIS_ENERGI):
- produk `p` (satuan pcs): `komponen logam`, `ban baru`, `ban vulkanisir`;
- kanal `c`: `OEM`, `aftermarket dan distributor`, `ekspor` (tanpa PPN keluaran: porsi kena PPN nol), `daring`. Kanal dipakai bersama lapis umum (piutang, cadangan, porsi kena PPN, komisi, pengiriman, listing);
- stasiun `s`, **berurutan dari hulu** (urutan ini menentukan faktor hilir dan input produksi, K-21a): `mixing compound`, `komponen dan building`, `curing`, `stamping dan machining`, `pelapisan`, `inspeksi dan kemas`. Atribut `L3.PRD22.BASIS_UPAH_L3` = basis upah (K-33): `BULANAN` untuk mixing, building, curing, dan pelapisan; `JAM` untuk stamping dan machining; `BORONG` untuk inspeksi dan kemas. Nilai yang sama juga ditulis di `isian.csv`;
- bahan `m`: `baja coil`, `karet dan polimer`, `bahan kimia karet`, `kain ban dan bead`, `cat dan pelapis`, `jasa subkon`, `kemasan`. Atribut `L3.PRD22.KELOMPOK_BAHAN` = `BOM` untuk empat bahan pertama, `LAIN` untuk tiga sisanya (K-24). Nama `cat dan pelapis`, `jasa subkon`, dan `kemasan` dirujuk langsung oleh rumus lapis khusus dan wajib persis;
- energi `j`: `listrik`, `uap`, `gas`;
- pool `g`, **berurutan** seperti tabel K-29: `SDM tidak langsung`, `staf pabrik`, `penyusutan pabrik`, `listrik pabrik`, `air dan utilitas`, `pemeliharaan mesin`, `pemeliharaan bangunan`, `rumah tangga pabrik`, `mutu dan sanitasi`, `asuransi pabrik`. Porsi variabel pool (K-30) diisi menurut nama ini.

Lingkup `L1`:
- kelompok SDM `k`: `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` (wajib persis);
- tujuan `u`: `PABRIK`, `JUAL`, `UMUM` (wajib persis);
- departemen `d`: `keuangan dan umum`;
- aset `a` dengan atribut tujuan (`L1.11.TUJUAN`): `mesin mixing building dan press` (PABRIK), `mesin stamping dan cetakan ban` (PABRIK), `press curing baru` (PABRIK; aset baru, siap pakai Februari), `kendaraan distribusi` (JUAL; dilepas Maret), `peralatan kantor` (UMUM);
- sewa `l`: `gudang barang jadi`, tujuan PABRIK (`L1.12.TUJUAN_SEWA`), mulai Februari;
- fasilitas `f` dengan atribut jenis (`L1.12.JENIS`): `kredit investasi` (BERJANGKA), `rekening koran` (REVOLVER).

Isian teks di `isian.csv` (bukan angka): status bulan `BP` (L1.1.STATUS); penanda rute `YA` (L2.E2.TIDAK_LEWAT, tujuh sel produk × stasiun, K-21); basis pakai `MASUK`, `PROSES`, `BAGUS` (L2.E2.BASIS_PAKAI, K-25); titik pakai `YA` (L2.E2.STASIUN_PROSES, hanya `pelapisan`); kelompok bahan dan basis upah seperti di atas.

**(b) Pembagi yang bisa nol dan perlakuannya.** Pada masukan ini tidak ada pembagi yang bernilai nol. Perlakuan bila nol:
- 1 − susut terima (K-26): harga landed nol;
- jam kerja kotor stasiun (K-20): bagian setup dari persen henti nol;
- jam tersedia shift dasar (K-22): utilisasi nol; jam satu shift (K-22a): tidak ada shift dibuka;
- stok satuan awal + pembelian bahan (K-27): harga rata-rata nol. Jasa subkon tidak punya stok awal, tetapi pembeliannya selalu positif selama ada produksi komponen logam;
- stok barang jadi awal + produksi (K-35): biaya per unit nol;
- jumlah basis pool semua produk (K-31, K-32): pool itu tidak dialokasi dan seluruh bagian variabel dan tetap terserapnya masuk beban kapasitas menganggur;
- jumlah jam mesin semua produk (K-29a): bagian mengikuti kegiatan tidak dialokasi ke produk; jam mesin stasiun (K-33 butir 2): biaya shift stasiun itu tidak dialokasi;
- **tanpa penjaga** (mesin memberi galat, bukan nol): utilisasi kapasitas normal (K-31), jumlah jam orang semua produk (K-33 butir 3), dan hasil kali (1 − reject) di stasiun yang dilewati (K-21a; reject 100%). Ketiganya tidak nol di masukan ini.
