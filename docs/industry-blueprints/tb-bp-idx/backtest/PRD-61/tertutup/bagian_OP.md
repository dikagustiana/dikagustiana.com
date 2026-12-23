## O. Pos memo, akun TB laba rugi, dan definisi pos rinci

**O.1 Pos yang tidak memengaruhi laporan.** Pos berikut adalah memo, analisis, atau cek, dan tidak masuk KUNCI kecuali yang tercantum di `POS-RINCI.csv`:
- di engine: kapasitas unit per bulan (dengan dan tanpa shift tambahan), cek kapasitas unit, mesin, dan jam orang, jam orang tersedia, kebutuhan operator per stasiun, stasiun penentu, unit terjual per produk, unit retur, harga bersih per unit, laba kotor dan margin per unit, bagian variabel beban pokok dan overhead variabel per produk, upah variabel dan biaya shift per produk, pungutan PPnBM per produk × kanal sebelum dijadikan saldo, pemakaian provisi garansi, cek alokasi habis, cek upah langsung habis terbagi, cek mutasi bahan dan barang jadi (saldo Rp = unit × harga rata-rata), dan cek pemakaian lawan buku besar;
- di lapis khusus: laba kotor per unit rakitan dan per suku cadang, harga neto per unit rakitan, biaya unit persediaan per unit rakitan, beban pokok per suku cadang, porsi unit rakitan dalam unit terjual, bahan dan komponen per unit rakitan, bea masuk kit per unit dan bea masuk bulan itu, jam orang per unit rakitan, utilisasi pusat kerja penentu, efek kurs kit impor terhadap kurs catat (= harga USD kit × kit dibeli × (kurs bulan itu − kurs catat); **tidak** dibukukan ke laba rugi), penyusutan pabrik per unit sebagai pendekatan amortisasi perkakas, dan 21 baris peta pos lapis khusus (pendapatan, beban pokok, persediaan, piutang dealer, liabilitas insentif, provisi garansi, perkakas, kerugian produksi abnormal, selisih kurs, usang, PPnBM). Peta pos itu hanya penjumlahan ulang angka engine dan lapis umum; baris perkakas memakai seluruh register aset (batas atas), dan memo penurunan nilai perkakas pada bulan BP sama dengan seluruh nilai buku register karena nilai terpulihkan kosong. Tidak satu pun memengaruhi laporan;
- lapis umum: analisis kontribusi (biaya variabel, biaya tetap, rasio kontribusi, titik impas, DOL, margin keamanan) dan cek jumlah orang (jumlah orang LANGSUNG + pekerja harian lawan kebutuhan operator).

Pembanding aktual (unit terkirim menurut surat jalan, pendapatan menurut buku besar, hitung fisik komponen, realisasi klaim garansi, bea masuk menurut dokumen pabean, nilai terpulihkan perkakas, selisih kurs kit menurut buku besar, pemakaian provisi garansi menurut buku besar) kosong pada bulan BP, dan cek yang merujuknya tidak dinilai.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L3.PRD61.UNIT_KIRIM_AKT, L3.PRD61.PDPT_GL, L3.PRD61.STOK_KOMPONEN_FISIK, L3.PRD61.KLAIM_GARANSI_GL, L3.PRD61.BEA_DOKUMEN, L3.PRD61.TERPULIH_AKT, L3.PRD61.KURS_GL, L2.E2.GARANSI_PAKAI_GL.

**O.2 Isi akun TB laba rugi.** Neraca saldo pembuka (`tb_awal.csv`) hanya berisi akun neraca, jadi setiap akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = **jumlah kumulatif** Januari sampai bulan itu, debit positif: beban, potongan, dan retur bertanda positif; pendapatan dan pemulihan bertanda negatif. PPnBM tidak punya akun laba rugi (K-16a). Biaya pabrik dicatat **menurut sifatnya** di akun SDM, penyusutan, overhead, dan energi. Akun BIAYA_DISERAP adalah lawan dari pencatatan menurut sifat itu: biaya pabrik yang dibebankan ke produk (biaya konversi, K-34) dikurangkan lagi dari beban, lalu masuk beban pokok (akun HPP dan AFKIR) saat barangnya keluar dari persediaan. Jadi biaya pabrik **tidak** terhitung dua kali di TB. Nilai BIAYA_DISERAP bulan itu juga sama dengan seluruh biaya pabrik menurut sifat (biaya SDM kelompok LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK, penyusutan bertujuan PABRIK, pool 4–10 termasuk bagian mengikuti kegiatan, dan energi proses) dikurangi beban kapasitas menganggur. Dan setiap bulan: biaya bahan yang dipakai + biaya konversi = beban pokok produk + afkir + kenaikan saldo barang dalam proses + kenaikan saldo barang jadi (saldo rupiah bruto, sebelum cadangan usang).

Hubungan kontrol di setiap akhir bulan:
- jumlah semua akun **neraca** di TB sama dengan nol. Saldo laba di TB sudah memuat laba tahun berjalan, jadi akun laba rugi tidak dijumlahkan bersama akun neraca;
- jumlah semua akun **laba rugi** di TB = minus laba bersih kumulatif sejak Januari (K-100) **+ saldo akun IDLE**. IDLE satu-satunya akun reklasifikasi yang masih tanpa akun lawan di paket ini: beban kapasitas menganggur sudah tercatat menurut sifat di akun gaji, penyusutan, dan overhead, lalu tercatat sekali lagi di IDLE.

Laporan tetap dihitung dari kebijakan K-100, bukan dari TB.

| Akun | Isi (per bulan, lalu dikumulatifkan) |
|---|---|
| PENJUALAN | Pendapatan kotor semua produk × kanal (K-10), sebelum insentif dan retur; kredit |
| POTONGAN | Insentif dealer dan potongan dagang semua produk × kanal (K-11); debit |
| RETUR | Retur semua produk × kanal (K-13); debit |
| KLAIM, PDPT_SAMPINGAN | Nol (K-12, K-15) |
| HPP | Beban pokok produk saja (K-35: volume jual × biaya per unit), kedua produk; tanpa kapasitas menganggur, afkir, garansi, hak pengembalian, dan usang |
| IDLE | Beban kapasitas menganggur (K-31) |
| AFKIR | Afkir barang jadi dihapus (K-35); di masukan ini hanya suku cadang |
| K18_BEBAN_GARANSI | Beban garansi dan recall kedua produk (K-16b) |
| K20_BEBAN_HAK_KEMBALI | Beban penyesuaian hak pengembalian kedua produk (K-13b); kredit (negatif) bila aset hak pengembalian naik |
| BEBAN_NRV | Beban penurunan nilai persediaan **usang** (K-35a: perubahan cadangan usang bahan dan barang jadi); boleh negatif. Penurunan nilai ke nilai bersih terealisasi nol (K-17) |
| VARIANS, JUAL_KHUSUS, K18_BEBAN_CUKAI, K18_BEBAN_JAMINAN_CUKAI, K18_BEBAN_AMORT_PENGEMBANGAN, K3_ROYALTI | Nol (K-36, K-17) |
| BIAYA_DISERAP | Biaya konversi yang diserap ke persediaan bulan itu, semua produk: jumlah upah langsung per produk (K-33, ketiga bagian) + energi proses per produk (K-28) + overhead per produk (K-32, alokasi pool + bagian mengikuti kegiatan). **Tidak** termasuk biaya bahan dan **tidak** termasuk beban kapasitas menganggur (K-31). Mengikuti produksi bulan itu, bukan penjualan. Pengurang beban: kredit, ditulis negatif. Suku cadang tidak punya upah langsung dan energi, jadi bagiannya hanya overhead yang dialokasikan kepadanya |
| KAPITALISASI_BIAYA | Nol: tidak ada biaya SDM pabrik yang dikapitalisasi (K-17) |
| ENERGI | Energi proses semua produk (K-28), seluruhnya; bagian yang diserap ke persediaan dikurangkan lewat BIAYA_DISERAP |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | Nilai pool 4, 5, 6: bagian dasar + bagian mengikuti kegiatan (K-29, K-29a), sebelum alokasi |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | Nilai pool 7–10 (K-29), sebelum alokasi |
| GAJI_POKOK | Gaji bulanan termasuk lembur (K-51), lima kelompok |
| UPAH_HARIAN | Upah harian kelompok LANGSUNG yang dikirim ke lapis umum, **termasuk** biaya shift tambahan (K-38, K-52) |
| THR, BONUS | Akrual THR dan bonus (K-53, K-54), lima kelompok |
| BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | Iuran BPJS perusahaan per program (K-55), lima kelompok |
| IMBALAN | Beban imbalan kerja (K-57) |
| KIRIM, KOMISI, PROMOSI, LISTING | K-40 (hanya penjualan armada punya ongkos kirim), K-41 (hanya penjualan armada punya komisi), K-42, K-43 (hanya dealer resmi) |
| CKPN_BEBAN | Beban kerugian piutang (K-90); kredit (negatif) bila cadangan turun |
| GA_\* (14 akun) | Beban umum tunai per jenis (K-45), semua departemen; di masukan ini hanya sewa kantor, jasa profesional, dan ATK yang tidak nol |
| AMORT_PREPAID | Amortisasi biaya dibayar di muka (K-65) |
| PENY | Penyusutan semua aset tetap, semua tujuan (K-62) |
| PENY_ROU | Penyusutan aset hak guna (K-64) |
| BUNGA_SEWA, BUNGA_BANK | Bunga sewa (K-64) dan bunga pinjaman berjangka + revolver (K-70, K-71) |
| PDPT_BUNGA | Pendapatan bunga (K-100); kredit |
| PAJAK_KINI | Beban pajak kini (K-83) |
| LAIN_LAIN, LABA_JUAL_ASET, PAJAK_TANGGUHAN, PPH_FINAL, PROVISI_BEBAN, JASA_MANAJEMEN, SELISIH_KURS, DERIVATIF_LR | Nol di masukan ini (memo efek kurs kit tidak dibukukan, O.1) |

**O.3 Definisi pos rinci.** Satu kalimat per pos di `POS-RINCI.csv`; semua angka per bulan, bukan kumulatif; saldo adalah saldo akhir bulan.

| Pos | Termasuk | Tidak termasuk |
|---|---|---|
| L2.E2.INPUT_STASIUN | Unit masuk stasiun per produk × stasiun (K-21a) | Nol untuk stasiun yang tidak dilewati; suku cadang nol di ketiga stasiun |
| L2.E2.INPUT_UNIT | Input produksi = volume produksi ÷ hasil kali (1 − reject) stasiun yang dilewati (K-21a); suku cadang = volume produksinya | Unit dihapus di gudang; pengurangan rework (K-25) |
| L2.E2.VOL_PROD | Unit bagus diproduksi (suku cadang: unit diterima), termasuk pengganti unit dihapus (K-23) | Reject |
| L2.E2.UNIT_HAPUS | Stok barang jadi awal bulan × persen penghapusan (K-23) | Reject proses; unit retur |
| L2.E2.JAM_MESIN | Jam mesin dibutuhkan per stasiun, semua produk (K-22) | Jam shift tambahan yang tersedia |
| L2.E2.JAM_ORANG_P | Jam orang per produk, semua stasiun, apa pun basis upahnya (K-22) | — |
| L2.E2.UTIL_PENENTU | Utilisasi tertinggi di antara stasiun, terhadap jam shift dasar (K-22) | Jam shift tambahan |
| L2.E2.FAKTOR_SERAP | min(1; utilisasi penentu ÷ normal) (K-31) | — |
| L2.E2.SHIFT_AKTIF | Jumlah shift tambahan dibuka per stasiun (bilangan bulat, K-22a) | — |
| L2.E2.BIAYA_SHIFT | Biaya shift tambahan per stasiun, sudah diindeks upah (K-22a) | Upah jam harian |
| L2.E2.PDPT_KOTOR | Volume jual setelah skenario × harga setelah skenario (K-10) | PPN, PPnBM |
| L2.E2.DISKON | Insentif dan potongan per produk × kanal = pendapatan kotor × persen insentif (K-11) | Saldo yang belum dikreditkan (K-13a) |
| L2.E2.PDPT_NETO | Kotor − insentif − klaim (nol) − retur (K-14) | PPN, PPnBM, afal |
| L2.E2.HARGA_BAHAN | Harga per satuan setelah kurs dan skenario; kit = harga USD termasuk bea masuk × kurs bulan itu (K-26) | PPN |
| L2.E2.PAKAI_M | Jumlah pemakaian per bahan atas produk, sesudah rework dan selisih pemakaian (K-25) | — |
| L2.E2.BELI_RP | Pembelian satuan × harga bahan (K-26) | PPN |
| L2.E2.SALDO_BAHAN | Saldo persediaan bahan akhir (Rp), bruto (K-27) | Cadangan usang bahan |
| L2.E2.UPAH_VARIABEL | Upah jam harian stasiun JAM (+ borongan stasiun BORONG, tidak ada) semua produk, sudah diindeks (K-33 bagian 1) | **Biaya shift tambahan** (baru ditambahkan di angka ke lapis umum, K-38) |
| L2.E2.UPAH_PRODUK | Upah langsung per produk = bagian 1 + 2 + 3 K-33 | — |
| L2.E2.ENERGI | Energi proses per produk (K-28) | Pool listrik pabrik |
| L2.E2.POOL_NILAI | Nilai sepuluh pool; untuk pool 4–6 hanya bagian dasar (K-29, K-32 butir 1) | Bagian mengikuti kegiatan |
| L2.E2.IDLE | Bagian tetap pool yang tidak terserap (K-31) | — |
| L2.E2.OVH_PRODUK | Alokasi pool (variabel + tetap terserap) + bagian mengikuti kegiatan per produk (K-32) | Energi proses, upah langsung |
| L2.E2.BIAYA_PROD | Bahan + upah langsung + energi + overhead per produk (K-34) | WIP awal; garansi |
| L2.E2.SALDO_WIP | Saldo barang dalam proses akhir (K-34) | — |
| L2.E2.HPP_UNIT | Biaya rata-rata per unit barang jadi bulan itu (K-35) | Garansi, cadangan usang |
| L2.E2.HPP | Beban pokok produk = volume jual × biaya per unit (K-35) | Afkir, kapasitas menganggur, garansi, hak pengembalian, usang |
| L2.E2.AFKIR | Unit dihapus × biaya per unit (K-35) | — |
| L2.E2.SALDO_JADI | Saldo barang jadi akhir (Rp), bruto (K-35) | Cadangan usang barang jadi |
| L2.E2.CAD_USANG_BAHAN | Saldo bahan akhir × porsi usang bahan (K-27a) | — |
| L2.E2.CAD_USANG_JADI | Saldo barang jadi akhir × porsi usang produk (K-35a) | — |
| L2.E2.BEBAN_USANG | Perubahan cadangan usang bahan + barang jadi bulan itu (K-35a), boleh negatif | — |
| L2.E2.BEBAN_GARANSI | Volume jual × provisi garansi dan recall per unit (K-16b) | Pemakaian provisi |
| L2.E2.SALDO_GARANSI | Saldo provisi garansi dan recall akhir = awal + beban − pemakaian (K-16b) | Provisi umum lapis umum |
| L2.E2.LIAB_DISKON | Insentif bulan itu (semua kanal) × hari insentif terutang ÷ hari kalender (K-13a) | — |
| L2.E2.LIAB_RETUR | Retur bulan itu (semua kanal) × hari retur terutang ÷ hari kalender (K-13a) | — |
| L2.E2.ASET_HAK | Unit retur × biaya per unit × porsi dapat dipulihkan × hari retur terutang ÷ hari kalender (K-13b) | — |
| L2.E2.BEBAN_HAK_KEMBALI | Aset hak pengembalian bulan lalu − bulan itu (K-13b), boleh negatif | — |
| L2.E2.UTANG_PPNBM | Pungutan PPnBM bulan itu (semua kanal) × hari setor ÷ hari kalender (K-16a) | PPN |
| L2.E2.PIUTANG_PPNBM | Jumlah atas kanal dari pungutan PPnBM × hari piutang kanal ÷ hari kalender (K-16a) | Piutang usaha K-90 |

---

## P. Anggota dimensi, isian teks, dan pembagi

**(a) Dimensi, anggota, dan atribut yang dipakai masukan.** Daftar resmi ada di `masukan/anggota.csv`; urutan baris di sana adalah urutan anggota.

Lingkup `E2` (daftar ini mengisi L2.E2.PRODUK, L2.E2.KANAL, L2.E2.STASIUN, L2.E2.BAHAN, L2.E2.JENIS_ENERGI, L2.E2.POOL dan menggantikan daftar di L3.PRD61.PRODUK, L3.PRD61.KANAL, L3.PRD61.STASIUN, L3.PRD61.BAHAN, L3.PRD61.ENERGI):
- produk `p` (satuan unit): `unit rakitan` (satu kendaraan), `suku cadang purna jual` (satu suku cadang). Kedua nama dirujuk langsung oleh rumus lapis khusus (resep, memo, peta pos) dan wajib persis;
- kanal `c`: `dealer resmi`, `penjualan armada`. Keduanya kena PPN penuh (porsi kena PPN 1). Kanal dipakai bersama lapis umum (piutang, cadangan, porsi kena PPN, komisi, pengiriman, listing) dan piutang PPnBM (K-16a);
- stasiun `s`, **berurutan dari hulu** (urutan ini menentukan faktor hilir dan input produksi, K-21a): `press dan las`, `cat`, `rakit dan uji akhir`. Basis upah (L2.E2.BASIS_UPAH, isian teks): `JAM` untuk cat; dua stasiun lain kosong (K-33);
- bahan `m`: `komponen lokal` (satuan set), `kit terurai impor` (satuan kit), `suku cadang beli jadi` (satuan unit), `cat dan bahan habis` (satuan liter). Keempat nama dirujuk langsung oleh rumus lapis khusus dan wajib persis. Basis pakai (L2.E2.BASIS_PAKAI) kosong untuk semua bahan (berarti MASUK, K-25);
- energi `j`: `listrik pabrik`;
- pool `g`, **berurutan** seperti tabel K-29: `SDM tidak langsung`, `staf pabrik`, `penyusutan pabrik`, `listrik pabrik`, `air dan utilitas`, `pemeliharaan mesin`, `pemeliharaan bangunan`, `rumah tangga pabrik`, `mutu dan uji tipe`, `asuransi pabrik`. Porsi variabel pool (K-30) diisi menurut nama ini; isi tiap pool ditentukan oleh urutannya, bukan oleh namanya.

Lingkup `L1`:
- kelompok SDM `k`: `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` (wajib persis);
- tujuan `u`: `PABRIK`, `JUAL`, `UMUM` (wajib persis);
- departemen `d`: `keuangan dan umum`;
- aset `a` dengan atribut tujuan (`L1.11.TUJUAN`): `lini press, las, dan cat` (PABRIK), `lini rakit dan fasilitas uji` (PABRIK), `perkakas dan cetakan model berjalan` (PABRIK), `perkakas dan cetakan model baru` (PABRIK; aset baru tanpa saldo pembuka, belanja Januari 4 miliar dan Februari 3 miliar, siap pakai Maret, umur 48 bulan), `kendaraan operasional` (JUAL), `peralatan kantor` (UMUM). Tidak ada pelepasan aset;
- sewa `l`: `gudang suku cadang`, tujuan PABRIK (`L1.12.TUJUAN_SEWA`), mulai Februari, 36 bulan;
- fasilitas `f` dengan atribut jenis (`L1.12.JENIS`): `kredit investasi` (BERJANGKA), `rekening koran` (REVOLVER).

Isian teks di `isian.csv` (bukan angka): status bulan `BP` (L1.1.STATUS); penanda rute `YA` (L2.E2.TIDAK_LEWAT, tiga sel suku cadang × stasiun, K-21); basis upah `JAM` (L2.E2.BASIS_UPAH, stasiun cat); tujuan aset, tujuan sewa, dan jenis fasilitas seperti di atas; tanggal perolehan dan bulan siap pakai aset (`YYYY-MM`), bulan mulai sewa. Isian berperiode menimpa isian `*` untuk bulan itu (K-10a, K-11): harga unit rakitan ke dealer resmi Maret dan insentif unit rakitan ke dealer resmi Januari–Maret.

**(b) Pembagi yang bisa nol dan perlakuannya.** Pada masukan ini tidak ada pembagi bernilai nol yang memengaruhi pos laporan atau pos rinci: semua stasiun punya jam tersedia, rakit dan uji akhir punya jam mesin, setiap bahan punya stok awal, setiap produk punya volume produksi dan stok, dan jumlah basis setiap pool positif. Suku cadang tanpa stasiun tidak menimbulkan pembagian nol: hasil kali (1 − reject) atas stasiun yang tidak dilewati bernilai 1 (K-21a). Perlakuan bila nol:
- jam tersedia shift dasar (K-22): utilisasi nol; jam satu shift (K-22a): tidak ada shift dibuka;
- stok satuan awal + pembelian bahan (K-27): harga rata-rata nol;
- stok barang jadi awal + produksi (K-35): biaya per unit nol (dan aset hak pengembalian K-13b ikut nol);
- jumlah basis pool semua produk (K-31, K-32): pool itu tidak dialokasi dan seluruh bagian variabel dan tetap terserapnya masuk beban kapasitas menganggur;
- jumlah jam mesin semua produk (K-29a): bagian mengikuti kegiatan tidak dialokasi ke produk; jam mesin stasiun (K-33 bagian 2): biaya shift stasiun itu tidak dialokasi;
- volume jual produk (memo harga neto dan margin per unit): nol; volume produksi unit rakitan dan jumlah volume jual (memo lapis khusus per unit dan porsi unit): nol;
- **tanpa penjaga** (mesin memberi galat, bukan nol): utilisasi kapasitas normal (K-31), jumlah jam orang semua produk (K-33 bagian 3), hasil kali (1 − reject) di stasiun yang dilewati (K-21a; reject 100%), dan volume produksi per produk di memo bagian variabel beban pokok. Semuanya tidak nol di masukan ini.
