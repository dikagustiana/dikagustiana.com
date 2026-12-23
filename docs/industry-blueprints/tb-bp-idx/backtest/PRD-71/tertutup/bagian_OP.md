## O. Pos memo, akun TB laba rugi, dan definisi pos rinci

**O.1 Pos yang tidak memengaruhi laporan.** Pos berikut adalah memo, analisis, atau cek, dan tidak masuk KUNCI kecuali yang tercantum di `POS-RINCI.csv`:
- di engine: kapasitas per bulan (dengan dan tanpa shift tambahan), cek kapasitas unit, mesin, dan jam orang, kebutuhan operator per tahap, tahap penentu, unit terjual per produk, harga bersih per unit, laba kotor dan margin per unit, bagian variabel beban pokok dan overhead variabel per produk, unit retur (bagian dari K-13b), cek alokasi habis, cek upah langsung habis terbagi, cek mutasi bahan dan barang jadi (saldo Rp = unit × harga rata-rata), dan cek pemakaian lawan buku besar;
- lapis umum: analisis kontribusi (biaya variabel, biaya tetap, rasio kontribusi, titik impas, DOL, margin keamanan) dan cek jumlah orang (jumlah orang LANGSUNG + pekerja harian lawan kebutuhan operator). Bagian variabel beban pokok yang dipakai analisis kontribusi memuat royalti sebesar **persen** royalti × pendapatan neto, tanpa tambahan karena minimum.

Memo lapis khusus (dihitung dari angka engine; tidak mengubah laporan):

| Memo | Isi |
|---|---|
| Margin, harga neto, dan biaya per kotak obat produksi sendiri | Harga bersih per kotak (pendapatan neto ÷ volume jual), biaya per kotak barang jadi (K-35), dan selisihnya |
| Bahan aktif per kotak; eksipien dan kemasan per kotak | Biaya bahan obat produksi sendiri (K-27) ÷ volume produksi; nol bila volume produksi nol |
| Yield | Volume produksi ÷ input produksi obat produksi sendiri (K-21a) |
| Biaya konversi per kotak | (Overhead + upah langsung + energi) obat produksi sendiri ÷ volume produksi |
| Tarif maklon | Harga bersih per kotak jasa produksi maklon |
| Beban pemasaran dan detailing | Promosi (K-42) + biaya SDM kelompok JUAL; sudah termasuk di beban penjualan |
| Selisih kurs bahan aktif | Harga USD bahan aktif **termasuk bea masuk** × pembelian satuan bahan aktif bulan itu × (kurs bulan itu − kurs catat 16.100). Memo saja; laba rugi kurs lapis umum tetap nol |
| Porsi menunggu rilis | min(1; hari rilis QA ÷ hari stok barang jadi) per produk; nol bila hari rilis kosong atau hari stok nol |
| Pos penyajian FSLI_1–FSLI_20 | Pendapatan tanpa jasa maklon; beban pokok obat produksi sendiri + obat lisensi (tanpa jasa maklon, usang, dan hak pengembalian); saldo bahan; WIP; barang jadi dipecah menunggu rilis dan sisanya menurut porsi di atas; cadangan usang; piutang usaha; liabilitas rabat; liabilitas retur; utang royalti; aset pengembangan; amortisasi pengembangan; afkir + kapasitas menganggur + varians; selisih kurs memo; beban royalti; aset hak pengembalian; pendapatan jasa maklon; beban pemasaran; penurunan nilai pengembangan = max(0; saldo aset pengembangan − nilai terpulihkan aktual), dengan nilai terpulihkan kosong di bulan BP |

Pembanding aktual (unit diterima gudang, unit reject, stok bahan fisik, pendapatan menurut GL, liabilitas retur menurut nota, selisih kurs menurut GL, nilai terpulihkan pengembangan, persediaan menunggu rilis menurut catatan karantina, dan pemakaian garansi menurut GL) kosong pada bulan BP, dan cek yang merujuknya tidak dinilai.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input memo: L3.PRD71.KURS_CATAT, L3.PRD71.HARI_RILIS_QA.
Input (kosong pada bulan BP): L3.PRD71.UNIT_GUDANG_AKT, L3.PRD71.UNIT_REJECT_AKT, L3.PRD71.STOK_BAHAN_FISIK, L3.PRD71.PDPT_GL, L3.PRD71.LIAB_RETUR_NOTA, L3.PRD71.KURS_GL, L3.PRD71.TERPULIH_AKT, L3.PRD71.TUNGGU_RILIS_GL, L2.E2.GARANSI_PAKAI_GL.

**O.2 Isi akun TB laba rugi.** Neraca saldo pembuka (`tb_awal.csv`) hanya berisi akun neraca, jadi setiap akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = **jumlah kumulatif** Januari sampai bulan itu, debit positif: beban, potongan, klaim, dan retur bertanda positif; pendapatan bertanda negatif. Biaya pabrik dicatat **menurut sifatnya** di akun SDM, penyusutan, overhead, dan energi. Bagian biaya SDM yang dikapitalisasi (K-29b) tetap tercatat penuh di akun SDM; pengurangnya ada di akun KAPITALISASI_BIAYA, dan asetnya di akun neraca aset pengembangan. Akun BIAYA_DISERAP adalah lawan dari pencatatan menurut sifat itu: biaya pabrik yang dibebankan ke produk (biaya konversi, K-34) dikurangkan lagi dari beban, lalu masuk beban pokok (akun HPP dan AFKIR) saat barangnya keluar dari persediaan. Jadi biaya pabrik **tidak** terhitung dua kali di TB. Nilai BIAYA_DISERAP bulan itu juga sama dengan seluruh biaya pabrik menurut sifat (biaya SDM kelompok LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK (dua yang terakhir sesudah dikurangi bagian yang dikapitalisasi), penyusutan bertujuan PABRIK, pool 4–10 termasuk bagian mengikuti kegiatan, dan energi proses) dikurangi beban kapasitas menganggur. Dan setiap bulan: biaya bahan yang dipakai + biaya konversi = beban pokok produk + afkir + kenaikan saldo barang dalam proses + kenaikan saldo barang jadi (saldo rupiah sebelum cadangan usang).

Hubungan kontrol di setiap akhir bulan:
- jumlah semua akun **neraca** di TB sama dengan nol. Saldo laba di TB sudah memuat laba tahun berjalan, jadi akun laba rugi tidak dijumlahkan bersama akun neraca;
- jumlah semua akun **laba rugi** di TB = minus laba bersih kumulatif sejak Januari (K-100) **+ saldo akun IDLE**. IDLE satu-satunya akun reklasifikasi yang masih tanpa akun lawan di paket ini: beban kapasitas menganggur sudah tercatat menurut sifat di akun gaji, penyusutan, dan overhead, lalu tercatat sekali lagi di IDLE.

Laporan tetap dihitung dari kebijakan K-100, bukan dari TB.

| Akun | Isi (per bulan, lalu dikumulatifkan) |
|---|---|
| PENJUALAN | Pendapatan kotor semua produk × kanal (K-10), **termasuk jasa maklon**, sebelum rabat dan retur; kredit |
| POTONGAN, RETUR | Rabat (K-11) dan retur (K-13) semua produk × kanal; masing-masing debit |
| KLAIM, PDPT_SAMPINGAN | Nol (K-12, K-15) |
| HPP | Beban pokok produk saja (K-35: volume jual × biaya per kotak), semua produk termasuk jasa maklon; tanpa kapasitas menganggur, afkir, royalti, amortisasi, usang, dan hak pengembalian |
| IDLE | Beban kapasitas menganggur (K-31); hanya Januari tidak nol |
| AFKIR | Afkir barang kedaluwarsa semua produk (K-35) |
| K3_ROYALTI | Beban royalti (K-16a) |
| K18_BEBAN_AMORT_PENGEMBANGAN | Amortisasi pengembangan (K-29b), saldo pembuka dan kapitalisasi baru |
| K20_BEBAN_HAK_KEMBALI | Beban (pemulihan) hak pengembalian semua produk (K-13b); kumulatifnya bisa negatif |
| BEBAN_NRV | Beban usang bahan dan barang jadi (K-27a, K-35a); bisa negatif di suatu bulan |
| VARIANS, JUAL_KHUSUS, K18_BEBAN_CUKAI, K18_BEBAN_JAMINAN_CUKAI, K18_BEBAN_GARANSI | Nol (K-36, K-17) |
| BIAYA_DISERAP | Biaya konversi yang diserap ke persediaan bulan itu, semua produk: jumlah upah langsung per produk (K-33, ketiga bagian) + energi proses per produk (K-28) + overhead per produk (K-32, alokasi pool + bagian mengikuti kegiatan). **Tidak** termasuk biaya bahan dan **tidak** termasuk beban kapasitas menganggur (K-31). Mengikuti produksi bulan itu, bukan penjualan. Pengurang beban: kredit, ditulis negatif. Overhead di sini sudah tanpa bagian yang dikapitalisasi, karena pool 1 dan 2 dihitung sesudah kapitalisasi (K-29) |
| KAPITALISASI_BIAYA | Kapitalisasi pengembangan bulan itu (K-29b): (biaya SDM TIDAK_LANGSUNG + biaya SDM STAF_PABRIK) × porsi biaya bersama × porsi dikapitalisasi. Amortisasinya **tidak** di sini (K18_BEBAN_AMORT_PENGEMBANGAN). Pengurang beban: kredit, ditulis negatif |
| ENERGI | Energi proses semua produk (K-28), seluruhnya; bagian yang diserap ke persediaan dikurangkan lewat BIAYA_DISERAP |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | Nilai pool 4, 5, 6: bagian dasar + bagian mengikuti kegiatan (K-29, K-29a), sebelum alokasi |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | Nilai pool 7–10 (K-29), sebelum alokasi |
| GAJI_POKOK | Gaji bulanan termasuk lembur (K-51), lima kelompok |
| UPAH_HARIAN | Upah harian dan borongan yang dikirim engine (K-38, K-52): nol |
| THR, BONUS | Akrual THR dan bonus (K-53, K-54), lima kelompok |
| BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | Iuran BPJS perusahaan per program (K-55), lima kelompok |
| IMBALAN | Beban imbalan kerja (K-57) |
| KIRIM, KOMISI, PROMOSI, LISTING, CKPN_BEBAN | K-40, K-41, K-42, K-43, dan beban kerugian piutang (K-90) |
| GA_\* (14 akun) | Beban umum tunai per jenis (K-45), semua departemen; di masukan ini hanya sewa kantor, jasa profesional, ATK, dan perizinan yang tidak nol |
| AMORT_PREPAID | Amortisasi biaya dibayar di muka (K-65) |
| PENY | Penyusutan semua aset tetap, semua tujuan (K-62) |
| PENY_ROU | Penyusutan aset hak guna (K-64) |
| BUNGA_SEWA, BUNGA_BANK | Bunga sewa (K-64) dan bunga pinjaman berjangka + revolver (K-70, K-71) |
| PDPT_BUNGA, LAIN_LAIN | Pendapatan bunga dan pendapatan (beban) lain-lain input (K-100); kredit bila pendapatan |
| LABA_JUAL_ASET | Laba (rugi) pelepasan aset tetap (K-63); nol di masukan ini |
| PAJAK_KINI | Beban pajak kini (K-83) |
| PAJAK_TANGGUHAN, PPH_FINAL, PROVISI_BEBAN, JASA_MANAJEMEN, SELISIH_KURS, DERIVATIF_LR | Nol di masukan ini (selisih kurs memo lapis khusus tidak dibukukan) |

**O.3 Definisi pos rinci.** Satu kalimat per pos di `POS-RINCI.csv`; semua angka per bulan, bukan kumulatif, kecuali saldo (akhir bulan).

| Pos | Termasuk | Tidak termasuk |
|---|---|---|
| L2.E2.INPUT_STASIUN | Unit masuk tahap per produk × tahap = volume produksi ÷ faktor hilir tahap itu (K-21a) | — |
| L2.E2.INPUT_UNIT | Input produksi = unit masuk tahap granulasi dan pencampuran (K-21a) | Unit dihapus kedaluwarsa |
| L2.E2.VOL_PROD | Unit bagus diproduksi, termasuk pengganti unit dihapus (K-23) | Reject |
| L2.E2.UNIT_HAPUS | Stok barang jadi awal bulan × persen kedaluwarsa (K-23) | Reject proses, unit retur |
| L2.E2.JAM_MESIN_P | Jam mesin per produk, ketiga tahap (K-22) | — |
| L2.E2.JAM_ORANG_P | Jam orang per produk, ketiga tahap (K-22) | — |
| L2.E2.UTIL_PENENTU | Utilisasi tertinggi di antara tahap, terhadap jam shift dasar (K-22) | Jam shift tambahan |
| L2.E2.FAKTOR_SERAP | min(1; utilisasi penentu ÷ kapasitas normal) (K-31) | — |
| L2.E2.PDPT_KOTOR | Volume jual setelah skenario × harga setelah skenario, per produk × kanal (K-10) | Afal |
| L2.E2.DISKON | Rabat = kotor × persen rabat, per produk × kanal (K-11) | Retur |
| L2.E2.RETUR | (Kotor − rabat) × persen retur, per produk × kanal (K-13) | Biaya tarik dan musnah |
| L2.E2.PDPT_NETO | Kotor − rabat − klaim − retur, per produk × kanal (K-14) | Afal; PPN |
| L2.E2.LIAB_DISKON | Saldo rabat terutang: rabat bulan itu × hari rabat ÷ hari kalender (K-13a) | Rabat bulan lalu |
| L2.E2.LIAB_RETUR | Saldo retur terutang: retur bulan itu × hari retur ÷ hari kalender (K-13a) | Aset hak pengembalian |
| L2.E2.ASET_HAK | Saldo aset hak pengembalian: unit retur × biaya per kotak × porsi dipulihkan × hari retur ÷ hari kalender (K-13b) | Barang retur yang dimusnahkan |
| L2.E2.BEBAN_HAK_KEMBALI | Aset hak pengembalian bulan lalu − bulan itu; negatif bila aset naik (K-13b) | — |
| L2.E2.BEBAN_ROYALTI | max(minimum; neto produk × persen royalti) (K-16a) | PPN; produk tanpa lisensi (nol) |
| L2.E2.SALDO_UTANG_ROYALTI | Beban royalti bulan itu × hari bayar ÷ hari kalender (K-16a) | — |
| L2.E2.HARGA_BAHAN | Harga per satuan: harga rupiah + harga USD (termasuk bea masuk) × kurs, setelah skenario (K-26) | PPN |
| L2.E2.PAKAI_M | Pemakaian rencana per bahan, jumlah atas produk, sesudah rework dan selisih pemakaian (K-25) | — |
| L2.E2.BELI_RP | Pembelian satuan × harga bahan (K-26) | PPN |
| L2.E2.HARGA_RATA | Harga rata-rata tertimbang bulan itu (K-27) | Cadangan usang |
| L2.E2.SALDO_BAHAN | Saldo persediaan bahan akhir (Rp) sebelum cadangan usang (K-27) | Cadangan usang |
| L2.E2.CAD_USANG_BAHAN | Saldo bahan akhir × persen usang bahan (K-27a) | — |
| L2.E2.CAD_USANG_JADI | Saldo barang jadi akhir × persen usang produk (K-35a) | — |
| L2.E2.BEBAN_USANG | Perubahan cadangan usang bahan + barang jadi (K-35a) | — |
| L2.E2.ENERGI | Energi proses per produk (K-28) | Pool listrik pabrik |
| L2.E2.POOL_NILAI | Nilai sepuluh pool; pool 1–2 sesudah kapitalisasi, pool 4–6 hanya bagian dasar (K-29, K-32 butir 1) | Bagian mengikuti kegiatan; bagian dikapitalisasi |
| L2.E2.IDLE | Bagian tetap pool yang tidak terserap (K-31) | — |
| L2.E2.OVH_PRODUK | Alokasi pool (variabel + tetap terserap) + bagian mengikuti kegiatan per produk (K-32) | Energi proses, upah langsung |
| L2.E2.UPAH_PRODUK | Upah langsung per produk = bagian 1 + 2 + 3 K-33 (di paket ini seluruhnya bagian 3) | Pool SDM tidak langsung dan staf pabrik |
| L2.E2.KAPITAL_PENGEMBANGAN | (Biaya SDM tidak langsung + staf pabrik) × porsi bersama × porsi dikapitalisasi (K-29b) | PPN |
| L2.E2.AMORT_PENGEMBANGAN | Amortisasi kapitalisasi baru + cicilan saldo pembuka (K-29b) | — |
| L2.E2.SALDO_PENGEMBANGAN | Saldo aset pengembangan akhir (K-29b) | Penurunan nilai |
| L2.E2.BIAYA_PROD | Bahan + upah langsung + energi + overhead per produk (K-34) | WIP awal |
| L2.E2.SALDO_WIP | Saldo barang dalam proses akhir (K-34) | — |
| L2.E2.HPP_UNIT | Biaya rata-rata per kotak barang jadi bulan itu (K-35) | Royalti, usang |
| L2.E2.HPP | Beban pokok produk = volume jual × biaya per kotak (K-35) | Afkir, kapasitas menganggur, royalti, amortisasi, usang, hak pengembalian |
| L2.E2.AFKIR | Unit dihapus kedaluwarsa × biaya per kotak (K-35) | — |
| L2.E2.SALDO_JADI | Saldo barang jadi akhir (Rp) sebelum cadangan usang (K-35) | Cadangan usang |

---

## P. Anggota dimensi, isian teks, dan pembagi

**(a) Dimensi, anggota, dan atribut yang dipakai masukan.** Daftar resmi ada di `masukan/anggota.csv`; urutan baris di sana adalah urutan anggota.

Lingkup `E2` (daftar ini mengisi L2.E2.PRODUK, L2.E2.KANAL, L2.E2.STASIUN, L2.E2.BAHAN, L2.E2.JENIS_ENERGI, L2.E2.POOL dan menggantikan daftar di L3.PRD71.PRODUK, L3.PRD71.KANAL, L3.PRD71.STASIUN, L3.PRD71.BAHAN, L3.PRD71.ENERGI):
- produk `p` (satuan kotak): `obat produksi sendiri`, `obat lisensi prinsipal`, `jasa produksi maklon`. Ketiga nama dirujuk langsung oleh rumus lapis khusus (resep, royalti, memo) dan wajib persis;
- kanal `c`: `distributor`, `rumah sakit dan program jaminan`, `apotek dan klinik`, `pemberi maklon`. Semua kena PPN keluaran penuh. Kanal dipakai bersama lapis umum (piutang, cadangan, porsi kena PPN, komisi, pengiriman, listing);
- tahap `s`, **berurutan dari hulu** (urutan ini menentukan faktor hilir dan input produksi, K-21a): `granulasi dan pencampuran`, `kompresi dan pengisian`, `kemas`. Tidak ada atribut tahap;
- bahan `m`: `bahan aktif impor` (kg, harga USD), `eksipien dan bahan pembantu` (kg), `kemasan primer dan sekunder` (set). Ketiga nama dirujuk langsung oleh rumus lapis khusus dan wajib persis;
- energi `j`: `listrik dan gas ruang bersih`;
- pool `g`, **berurutan** seperti tabel K-29: `SDM tidak langsung`, `staf pabrik`, `penyusutan pabrik`, `listrik pabrik`, `air dan utilitas`, `pemeliharaan mesin`, `pemeliharaan bangunan`, `rumah tangga pabrik`, `mutu dan laboratorium`, `asuransi pabrik`. Porsi variabel pool (K-30) diisi menurut nama ini; sifat dan basis mengikuti urutan, bukan nama.

Lingkup `L1`:
- kelompok SDM `k`: `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` (wajib persis);
- tujuan `u`: `PABRIK`, `JUAL`, `UMUM` (wajib persis);
- departemen `d`: `keuangan dan umum`;
- aset `a` dengan atribut tujuan (`L1.11.TUJUAN`): `bangunan pabrik dan ruang bersih`, `mesin granulasi, cetak, dan kemas`, `peralatan laboratorium mutu` (ketiganya PABRIK, aset lama), `mesin kemas tambahan` (PABRIK; aset baru, belanja Januari dan Februari, siap pakai Maret), `kendaraan operasional` (JUAL), `peralatan kantor` (UMUM). Tidak ada pelepasan;
- sewa `l`: `gudang karantina bahan`, tujuan PABRIK (`L1.12.TUJUAN_SEWA`), mulai Februari;
- fasilitas `f` dengan atribut jenis (`L1.12.JENIS`): `kredit investasi` (BERJANGKA), `rekening koran` (REVOLVER).

Isian teks di `isian.csv` (bukan angka): status bulan `BP` (L1.1.STATUS); tujuan aset dan sewa serta jenis fasilitas seperti di atas; bulan (`YYYY-MM`) di tanggal perolehan, bulan siap pakai, dan mulai sewa. Tidak ada isian teks engine (rute, basis pakai, basis upah, titik pakai kosong). Isian berperiode menimpa isian `*` untuk bulan itu (K-10a, K-11, K-26).

**(b) Pembagi yang bisa nol dan perlakuannya.** Pada masukan ini **tidak ada** pembagi yang bernilai nol. Perlakuan bila nol:
- jam tersedia shift dasar (K-22): utilisasi nol; jam satu shift (K-22a): tidak ada shift dibuka;
- stok satuan awal + pembelian bahan (K-27): harga rata-rata nol;
- stok barang jadi awal + produksi (K-35): biaya per kotak nol (aset hak pengembalian juga nol);
- jumlah basis pool semua produk (K-31, K-32): pool itu tidak dialokasi dan seluruh bagian variabel dan tetap terserapnya masuk beban kapasitas menganggur;
- jumlah jam mesin semua produk (K-29a): bagian mengikuti kegiatan tidak dialokasi ke produk; jam mesin tahap (K-33 bagian 2): biaya shift tahap itu tidak dialokasi;
- sisa masa saldo pembuka pengembangan (K-29b): cicilan saldo pembuka nol; sisa masa kosong memakai masa amortisasi;
- volume jual produk (harga bersih per kotak, memo) dan volume produksi obat produksi sendiri (memo per kotak lapis khusus): nol;
- **tanpa penjaga** (mesin memberi galat, bukan nol): utilisasi kapasitas normal (K-31), jumlah jam orang semua produk (K-33 bagian 3), hasil kali (1 − reject) (K-21a; reject 100%), masa amortisasi pengembangan bila kapitalisasi tidak nol (K-29b), dan volume produksi di bagian variabel beban pokok (memo). Semuanya tidak nol di masukan ini.
