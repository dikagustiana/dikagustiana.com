## O. Pos memo, akun TB laba rugi, dan definisi pos rinci

**O.1 Pos yang tidak memengaruhi laporan.** Pos berikut adalah memo, analisis, peta, atau cek, dan tidak masuk KUNCI kecuali yang tercantum di `POS-RINCI.csv`:
- di engine: kapasitas per bulan (dengan dan tanpa shift tambahan), cek kapasitas unit, mesin, dan jam orang, kebutuhan operator per stasiun, stasiun penentu, unit terjual per produk, harga bersih per pak, laba kotor dan margin per pak (tanpa cukai melekat), bagian variabel beban pokok dan overhead variabel per produk, cek alokasi habis, cek upah langsung habis terbagi, cek mutasi bahan, barang jadi, pita (saldo Rp = unit × rata-rata), cukai melekat, dan cadangan NRV (saldo = kebutuhan), dan cek pemakaian lawan buku besar;
- di lapis khusus (rumus dalam kata-kata, semua per bulan):
  - yield racikan = 1 − susut racikan; kapasitas linting per jam dalam pak (K-20); upah borongan model per satuan tarif = tarif borongan per pak × batang per satuan ÷ batang per pak (nol bila batang per satuan kosong atau batang per pak nol), sebelum indeks upah; tarif borongan rata-rata stasiun linting (K-33 bagian 1; tampilan, dinilai sebagai pos rinci);
  - harga neto per pak = pendapatan neto produk semua kanal ÷ volume jual produk (nol bila volume nol); biaya per pak termasuk cukai = biaya per pak K-35 + rata-rata pungutan melekat K-35b; margin per pak = harga neto per pak − biaya per pak termasuk cukai;
  - biaya racikan per pak = biaya bahan daun + cengkeh + saus produk ÷ volume produksi; biaya kemasan per pak = biaya bahan kemasan ÷ volume produksi; konversi per pak = (overhead per produk + upah langsung produk) ÷ volume produksi; ketiganya nol bila volume produksi nol;
  - PPN hasil tembakau per pak = HJE per pak × tarif efektif; memo beban jaminan = beban jaminan K-35d; porsi saldo daun yang sudah matang = hari pematangan ÷ hari persediaan daun (nol bila hari pematangan kosong atau hari persediaan nol);
  - peta pos laporan (FSLI 1–18): pendapatan penjualan (jumlah pendapatan neto); beban pokok bahan dan konversi (jumlah beban pokok produk K-35); beban cukai dan pajak rokok (jumlah beban cukai jual + keluar + hapus); beban jaminan; persediaan tembakau dan cengkeh (saldo daun × (1 − porsi matang) + saldo cengkeh); uang muka pembelian (saldo uang muka pemasok); persediaan bahan siap racik (saldo daun × porsi matang); barang dalam proses; barang jadi (saldo barang jadi + cukai melekat); pita cukai; utang cukai; utang pajak rokok; arus potongan dagang bulan itu (bukan saldo liabilitas); piutang usaha; cadangan NRV; kerugian produksi abnormal (afkir + kapasitas menganggur + varians); PPN hasil tembakau atas pita ditebus bulan itu (pita ditebus × HJE per pak × tarif efektif; bukan saldo, tidak masuk neraca); utang usaha pemasok bahan.
- lapis umum: analisis kontribusi (biaya variabel termasuk beban cukai jual dan keluar, biaya tetap, rasio kontribusi, titik impas, DOL, margin keamanan) dan cek jumlah orang (jumlah orang LANGSUNG + 72 pelinting harian lawan kebutuhan operator).

Pembanding aktual (pak baik berpita, pita rusak, cukai dibayar, dokumen cukai dan pita, utang cukai menurut buku besar, opname daun, upah borongan menurut buku besar, setoran PPN hasil tembakau, penyisihan persediaan menurut buku besar) kosong pada bulan BP, dan cek yang merujuknya tidak dinilai (cek itu bernilai bukan nol karena pembandingnya kosong).
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L3.PRD66.PAK_BAIK_AKT, L3.PRD66.PITA_RUSAK_AKT, L3.PRD66.CUKAI_BAYAR_AKT, L3.PRD66.CUKAI_DOKUMEN_AKT, L3.PRD66.UTANG_CUKAI_GL, L3.PRD66.STOK_DAUN_FISIK, L3.PRD66.UPAH_BORONG_GL, L3.PRD66.PITA_DOKUMEN_AKT, L3.PRD66.PPN_HT_SETOR_AKT, L3.PRD66.PENYISIHAN_GL, L2.E2.GARANSI_PAKAI_GL.

**O.2 Isi akun TB laba rugi.** Neraca saldo pembuka (`tb_awal.csv`) hanya berisi akun neraca, jadi setiap akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = **jumlah kumulatif** Januari sampai bulan itu, debit positif: beban, potongan, klaim, dan retur bertanda positif; pendapatan bertanda negatif. Biaya pabrik dicatat bruto **menurut sifatnya** di akun SDM, penyusutan, overhead, dan energi. Bagian yang dibebankan ke produk bulan itu dikeluarkan lagi dari beban lewat akun pengurang **BIAYA_DISERAP** (kredit), lalu kembali sebagai beban lewat HPP dan AFKIR saat barang terjual atau dihapus. Jadi biaya pabrik **tidak** tercatat dua kali; selisih antara BIAYA_DISERAP dan bagian konversi di HPP dan AFKIR adalah perubahan persediaan barang dalam proses dan barang jadi. Bahan tidak punya akun beban menurut sifat: pembelian langsung ke persediaan.

Hubungan kontrol TB: (1) jumlah semua akun neraca = nol (SALDO_LABA sudah memuat laba berjalan); (2) jumlah semua akun laba rugi = minus laba bersih kumulatif **ditambah saldo akun IDLE**. IDLE mencatat ulang overhead tetap yang sudah ada di akun menurut sifatnya dan belum punya akun lawan; itulah satu-satunya akun reklasifikasi paket ini. Pos laporan tetap dihitung dari kebijakan K-100, bukan dari TB. Satu engine, tanpa eliminasi.

| Akun | Isi (per bulan, lalu dikumulatifkan) |
|---|---|
| PENJUALAN | Pendapatan kotor semua produk × kanal (K-10), sebelum potongan dan retur; kredit |
| POTONGAN, RETUR | Potongan dagang (K-11) dan retur (K-13) semua produk × kanal; masing-masing debit |
| KLAIM, PDPT_SAMPINGAN | Nol (K-12, K-15) |
| HPP | Beban pokok produk saja (K-35: volume jual × biaya per pak tanpa cukai), tanpa kapasitas menganggur, afkir, cukai, dan NRV |
| BIAYA_DISERAP | Biaya konversi semua produk yang dibebankan ke produksi bulan itu (K-34) = upah langsung per produk (K-33: borongan + shift tambahan + sisa SDM LANGSUNG) + energi proses (K-28) + overhead per produk (K-32: alokasi pool variabel dan tetap terserap + bagian mengikuti kegiatan). **Kredit, ditulis negatif.** Menurut produksi, bukan penjualan. Tidak termasuk bahan, cukai, dan kapasitas menganggur |
| KAPITALISASI_BIAYA | Nol (kapitalisasi pengembangan kosong, K-17) |
| IDLE | Beban kapasitas menganggur (K-31); tercatat ulang di samping akun menurut sifat, lihat hubungan kontrol di atas |
| AFKIR | Afkir barang jadi dihapus semua produk (K-35), tanpa cukai melekat |
| K18_BEBAN_CUKAI | Beban cukai barang terjual + beban cukai keluar pabrik + beban cukai barang dihapus, semua produk (K-35b, K-35c) |
| BEBAN_NRV | Beban (pemulihan) penurunan nilai ke NRV semua produk (K-35e); bisa negatif |
| K18_BEBAN_JAMINAN_CUKAI | Beban jaminan penundaan cukai (K-35d) |
| VARIANS, JUAL_KHUSUS, K18_BEBAN_GARANSI, K18_BEBAN_AMORT_PENGEMBANGAN, K3_ROYALTI, K20_BEBAN_HAK_KEMBALI | Nol (K-36, K-17) |
| ENERGI | Energi proses semua produk (K-28) |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | Nilai pool 4, 5, 6: bagian dasar + bagian mengikuti kegiatan (K-29, K-29a), sebelum alokasi |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | Nilai pool 7–10 (K-29), sebelum alokasi |
| GAJI_POKOK | Gaji bulanan termasuk lembur (K-51), lima kelompok |
| UPAH_HARIAN | Upah harian dan borongan kelompok LANGSUNG yang dikirim ke lapis umum, **termasuk** biaya shift tambahan (K-38, K-52) |
| THR, BONUS | Akrual THR dan bonus (K-53, K-54), lima kelompok |
| BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | Iuran BPJS perusahaan per program (K-55), lima kelompok |
| IMBALAN | Beban imbalan kerja (K-57) |
| KIRIM, KOMISI, PROMOSI, LISTING, CKPN_BEBAN | K-40, K-41, K-42, K-43, dan beban kerugian piutang (K-90; bisa negatif) |
| GA_\* (14 akun) | Beban umum tunai per jenis (K-45), semua departemen; di masukan ini hanya sewa kantor, jasa profesional, dan ATK yang tidak nol |
| AMORT_PREPAID | Amortisasi biaya dibayar di muka (K-65) |
| PENY | Penyusutan semua aset tetap, semua tujuan (K-62) |
| PENY_ROU | Penyusutan aset hak guna (K-64) |
| BUNGA_SEWA, BUNGA_BANK | Bunga sewa (K-64) dan bunga pinjaman berjangka + revolver (K-70, K-71) |
| PDPT_BUNGA, LAIN_LAIN | Pendapatan bunga dan pendapatan (beban) lain-lain input (K-100); kredit bila pendapatan |
| PAJAK_KINI | Beban pajak kini (K-83) |
| LABA_JUAL_ASET, PAJAK_TANGGUHAN, PPH_FINAL, PROVISI_BEBAN, JASA_MANAJEMEN, SELISIH_KURS, DERIVATIF_LR | Nol di masukan ini |

**O.3 Definisi pos rinci.** Satu kalimat per pos di `POS-RINCI.csv`; semua angka per bulan, bukan kumulatif; saldo adalah saldo akhir bulan.

| Pos | Termasuk | Tidak termasuk |
|---|---|---|
| L2.E2.INPUT_STASIUN | Unit masuk stasiun per produk × stasiun (K-21a) | — |
| L2.E2.OUTPUT_STASIUN | Unit masuk × (1 − reject stasiun) (K-21a); kemas dan pita = volume produksi | — |
| L2.E2.VOL_PROD | Pak bagus diproduksi, termasuk pengganti unit dihapus (K-23) | Reject dan susut |
| L2.E2.UNIT_HAPUS | Stok barang jadi awal bulan × persen afkir (K-23) | Reject proses |
| L2.E2.STOK_JADI_UNIT | Stok barang jadi akhir (pak) sesudah jual dan hapus (K-23) | — |
| L2.E2.JAM_MESIN | Jam mesin dibutuhkan per stasiun, semua produk (K-22) | Jam shift tambahan |
| L2.E2.JAM_MESIN_P | Jam mesin per produk, semua stasiun (K-22) | — |
| L2.E2.JAM_ORANG_P | Jam orang per produk, semua stasiun, apa pun basis upahnya (K-22) | — |
| L2.E2.FAKTOR_SERAP | min(1; utilisasi penentu ÷ normal) (K-31) | — |
| L2.E2.SHIFT_AKTIF | Jumlah shift tambahan dibuka per stasiun (bilangan bulat, K-22a) | — |
| L2.E2.BIAYA_SHIFT | Biaya shift tambahan per stasiun, sudah diindeks upah (K-22a) | — |
| L2.E2.SHIFT_PRODUK | Biaya shift tambahan yang dibebankan ke produk (K-33 bagian 2) | Upah borongan dan sisa upah |
| L2.E2.PDPT_NETO | Kotor − potongan − klaim − retur per produk × kanal (K-14) | Selisih dasar PPN hasil tembakau |
| L2.E2.PPN_HT_SELISIH | Dasar PPN setara (volume × HJE per pak × tarif efektif ÷ tarif PPN umum) − pendapatan neto, per produk × kanal (K-16a) | PPN itu sendiri |
| L2.E2.PAKAI_M | Jumlah pemakaian per bahan atas produk, termasuk selisih pemakaian (K-25) | Pita cukai |
| L2.E2.BELI_RP | Pembelian satuan × harga bahan (K-26) | PPN, penebusan pita |
| L2.E2.SALDO_BAHAN | Saldo persediaan bahan akhir (Rp) per bahan (K-27) | Pita cukai |
| L2.E2.UPAH_VARIABEL | Upah borongan linting, sudah diindeks: jumlah atas produk dari unit keluar linting × tarif borongan produk itu (K-33 bagian 1); hanya kretek lintingan tangan yang bernilai | **Biaya shift tambahan** (baru ditambahkan di angka ke lapis umum, K-38) |
| L2.E2.UPAH_VAR_PRODUK | Bagian 1 K-33 per produk: unit keluar linting × tarif borongan per pak produk itu sendiri × indeks; nol untuk kretek mesin dan rokok putih mesin | Biaya shift dan sisa upah |
| L2.E2.UPAH_PRODUK | Upah langsung per produk = bagian 1 + 2 + 3 K-33 | — |
| L2.E2.ENERGI | Listrik proses per produk (K-28) | Pool listrik pabrik |
| L2.E2.POOL_NILAI | Nilai sepuluh pool; untuk pool 4–6 hanya bagian dasar (K-29, K-32 butir 1) | Bagian mengikuti kegiatan |
| L2.E2.IDLE | Bagian tetap pool yang tidak terserap (K-31) | — |
| L2.E2.OVH_PRODUK | Alokasi pool (variabel + tetap terserap) + bagian mengikuti kegiatan per produk (K-32) | Energi proses, upah langsung |
| L2.E2.SALDO_WIP | Saldo barang dalam proses akhir (K-34) | Cukai |
| L2.E2.HPP_UNIT | Biaya rata-rata per pak barang jadi bulan itu (K-35) | Cukai melekat |
| L2.E2.HPP | Beban pokok produk = volume jual × biaya per pak (K-35) | Afkir, kapasitas menganggur, cukai, NRV |
| L2.E2.SALDO_JADI | Saldo barang jadi akhir (Rp) tanpa cukai (K-35) | Cukai melekat, cadangan NRV |
| L2.E2.PITA_TEBUS_UNIT | Pita ditebus bulan itu, dalam pak (K-35a) | Porsi dilunasi saat keluar |
| L2.E2.PITA_SALDO | Saldo persediaan pita akhir (Rp) (K-35a) | — |
| L2.E2.RATA_JADI_PUNGUT | Rata-rata cukai dan pajak rokok melekat per pak barang jadi (K-35b) | Cukai keluar pabrik |
| L2.E2.BEBAN_CUKAI_JUAL | Volume jual × rata-rata pungutan melekat (K-35b) | Cukai keluar pabrik, cukai barang dihapus |
| L2.E2.BEBAN_CUKAI_KELUAR | Volume jual × porsi dilunasi saat keluar × nilai pita per pak (K-35c) | — |
| L2.E2.BEBAN_CUKAI_HAPUS | Unit dihapus × rata-rata pungutan melekat × (1 − porsi dikembalikan) (K-35b) | Bagian yang dikembalikan |
| L2.E2.CUKAI_JADI_SALDO | Saldo cukai melekat di barang jadi akhir (K-35b) | — |
| L2.E2.UTANG_CUKAI | Saldo utang cukai ditunda akhir (K-35d) | Pajak rokok |
| L2.E2.UTANG_PAJAK_ROKOK | Saldo utang pajak rokok ditunda akhir (K-35d) | Cukai |
| L2.E2.BEBAN_JAMINAN_CUKAI | Beban jaminan atas utang cukai + utang pajak rokok akhir (K-35d) | — |
| L2.E2.BEBAN_NRV | Kebutuhan cadangan NRV − saldo cadangan awal (K-35e) | — |
| L3.PRD66.TARIF_BORONG_LINTING | Tarif borongan rata-rata stasiun linting per pak, tertimbang unit keluar linting semua produk (K-33 bagian 1), sebelum indeks upah; tampilan dan pembanding saja | Indeks upah, skenario upah |

---

## P. Anggota dimensi, isian teks, dan pembagi

**(a) Dimensi, anggota, dan atribut yang dipakai masukan.** Daftar resmi ada di `masukan/anggota.csv`; urutan baris di sana adalah urutan anggota.

Lingkup `E2` (daftar ini mengisi L2.E2.PRODUK, L2.E2.KANAL, L2.E2.STASIUN, L2.E2.BAHAN, L2.E2.JENIS_ENERGI, L2.E2.POOL dan menggantikan daftar di L3.PRD66.PRODUK, L3.PRD66.KANAL, L3.PRD66.STASIUN, L3.PRD66.BAHAN, L3.PRD66.ENERGI):
- produk `p` (satuan pak): `kretek mesin` (12 batang), `kretek lintingan tangan` (12 batang, dilinting borongan), `rokok putih mesin` (16 batang, tanpa cengkeh);
- kanal `c`: `distributor wilayah`, `grosir dan pengecer besar`. Kanal dipakai bersama lapis umum (piutang, cadangan, porsi kena PPN 100% untuk keduanya, komisi, pengiriman, listing);
- stasiun `s`, **berurutan dari hulu** (urutan ini menentukan faktor hilir dan input produksi, K-21a): `racik dan saus`, `linting`, `kemas dan pita`. Nama ketiganya dirujuk langsung oleh rumus lapis khusus (reject per stasiun, kapasitas per jam, tarif borongan linting) dan wajib persis. Basis upah (`L3.PRD66.BASIS_UPAH_ST`, diisi di `isian.csv`, bukan atribut anggota): `BULANAN` untuk racik dan saus serta kemas dan pita, `BORONG` untuk linting. Stasiun titik pakai bahan PROSES (`L2.E2.STASIUN_PROSES`): `YA` untuk linting;
- bahan `m`: `tembakau daun` (kg), `cengkeh` (kg), `saus dan perisa` (kg), `kertas rokok dan filter` (satuan), `kemasan pak dan karton` (satuan). Kelima nama dirujuk langsung oleh rumus lapis khusus (resep, harga, hari persediaan, selisih pakai, memo) dan wajib persis;
- energi `j`: `listrik pabrik` (nama dirujuk rumus lapis khusus; wajib persis);
- pool `g`, **berurutan** seperti tabel K-29: `SDM tidak langsung`, `staf pabrik`, `penyusutan pabrik`, `listrik pabrik`, `air dan utilitas`, `pemeliharaan mesin`, `pemeliharaan bangunan`, `rumah tangga pabrik`, `mutu dan sanitasi`, `asuransi pabrik`. Porsi variabel pool (K-30) diisi menurut nama ini.

Lingkup `L1`:
- kelompok SDM `k`: `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` (wajib persis);
- tujuan `u`: `PABRIK`, `JUAL`, `UMUM` (wajib persis);
- departemen `d`: `keuangan dan umum`;
- aset `a` dengan atribut tujuan (`L1.11.TUJUAN`): `mesin linting dan kemas` (PABRIK), `gudang daun dan ruang racik` (PABRIK), `mesin kemas tambahan` (PABRIK; aset baru, belanja Februari, siap pakai Maret), `kendaraan distribusi` (JUAL), `peralatan kantor` (UMUM). Tidak ada pelepasan;
- sewa `l`: `gudang pematangan daun`, tujuan PABRIK (`L1.12.TUJUAN_SEWA`), mulai Januari 2027;
- fasilitas `f` dengan atribut jenis (`L1.12.JENIS`): `kredit investasi` (BERJANGKA), `rekening koran` (REVOLVER).

Isian teks di `isian.csv` (bukan angka): status bulan `BP` (L1.1.STATUS); basis pakai `MASUK`, `PROSES`, `BAGUS` (L2.E2.BASIS_PAKAI, K-25); penanda titik pakai `YA` (L2.E2.STASIUN_PROSES); basis upah `BULANAN`, `BORONG` (L3.PRD66.BASIS_UPAH_ST); tujuan aset dan sewa, jenis fasilitas. Isian berperiode menimpa isian `*` untuk bulan itu (K-10a: harga kretek mesin ke grosir dan pengecer besar Maret; K-26: harga daun per bulan).

**(b) Pembagi yang bisa nol dan perlakuannya.** Pada masukan ini pembagi yang bernilai nol hanya **batang per satuan tarif borongan** untuk kretek mesin dan rokok putih mesin (kosong): tarif borongan per pak produk itu nol (K-33). Perlakuan bila nol:
- batang per satuan tarif borongan (K-33): tarif per pak nol; jumlah unit keluar linting semua produk (K-33): tarif borongan rata-rata stasiun (tampilan) nol;
- jam tersedia shift dasar (K-22): utilisasi nol; jam satu shift (K-22a): tidak ada shift dibuka;
- stok satuan awal + pembelian bahan (K-27): harga rata-rata nol;
- stok barang jadi awal + produksi (K-35, K-35b): biaya per pak dan rata-rata pungutan melekat nol;
- stok pita awal + pita ditebus (K-35a): nilai rata-rata pita nol;
- jumlah basis pool semua produk (K-31, K-32): pool itu tidak dialokasi dan seluruh bagian variabel dan tetap terserapnya masuk beban kapasitas menganggur;
- jumlah jam mesin semua produk (K-29a): bagian mengikuti kegiatan tidak dialokasi ke produk; jam mesin stasiun (K-33 bagian 2): biaya shift stasiun itu tidak dialokasi;
- isi pak standar (K-20, memo), volume jual dan volume produksi (memo per pak, O.1), hari persediaan daun (memo porsi matang): memo nol;
- **tanpa penjaga** (mesin memberi galat, bukan nol): utilisasi normal pabrik (K-31), jumlah jam orang semua produk (K-33 bagian 3), hasil kali (1 − reject) (K-21a; reject 100%), dan tarif PPN umum (K-16a). Keempatnya tidak nol di masukan ini.
