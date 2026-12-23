## O. Pos memo, definisi pos rinci, dan isi akun TB

Pos berikut adalah memo, analisis, atau cek, dan tidak masuk KUNCI kecuali yang tercantum di `POS-RINCI.csv`:
- di engine: susut tak terpakai per tahap, ton keluar per tahap, kapasitas input per bulan (shift dasar dan termasuk shift tambahan), jam mesin per shift dan kekurangan jam, jam tersedia termasuk shift tambahan, kebutuhan operator dan jam orang tersedia, tahap penentu (nama), harga bersih per ton, margin per ton dan margin kotor per produk, bagian variabel beban pokok (HPP variabel), upah variabel dan overhead variabel per produk, posisi neto kontrak, dan semua cek (rendemen, neraca massa, kapasitas mesin, kapasitas input, jam orang, kredit produk ikutan, mutasi bahan, mutasi barang jadi, mutasi produk ikutan, alokasi habis, pemakaian lawan buku besar, dan cek blok yang tidak dipakai);
- di lapis 1: analisis biaya variabel dan tetap (kontribusi, titik impas, tingkat leverage operasi, batas aman) dan cek jumlah orang;
- di lapis khusus: spread lembaran terhadap coil per rendemen, margin per ton pesanan fabrikasi (harga bersih dikurangi bahan dan upah per ton, tanpa energi dan overhead), volume jual total, jam mill terpakai, kredit scrap per ton barang jadi, varians total (nol), harga jual bersih, biaya, margin, bahan, energi, upah, dan overhead per ton barang jadi, rendemen kumulatif, utilisasi tahap penentu, aset kontrak dan liabilitas kontrak (jumlah ulang saldo engine, K-15a), dan peta FSLI (pendapatan usaha, bahan, upah, overhead dan energi, kapasitas menganggur, persediaan bahan, BDP, dan barang jadi, penjualan afal, aset kontrak, persediaan produk ikutan). Peta FSLI hanya menjumlah ulang pos engine dan **tidak** mengikuti penyajian laporan: "pendapatan usaha" di peta hanya pendapatan neto penjualan (tanpa pendapatan progres dan tanpa produk ikutan), sedangkan "penjualan afal" yang di peta berlabel pendapatan lain-lain disajikan di laporan sebagai bagian pendapatan bersih (K-15, K-16).

Pembanding aktual (bahan diterima menurut timbangan dan menurut surat jalan, stok bahan opname, jam jalan per tahap, termin menurut faktur, aset dan liabilitas kontrak menurut buku besar, stok barang jadi opname, billet masuk furnace, scale, produk dan scrap mill, input, output baik, reject, dan susut per produk, biaya pindah ke barang jadi, beban pokok dan overhead menurut buku besar, ton terjual menurut faktur) kosong pada bulan BP, dan cek yang merujuknya tidak dinilai.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L3.PRD16.TERIMA_AKTUAL, L3.PRD16.SURAT_JALAN_AKTUAL, L3.PRD16.STOK_AKTUAL, L3.PRD16.JAM_JALAN_AKTUAL, L3.PRD16.TERMIN_AKT, L3.PRD16.ASET_KONTRAK_AKT, L3.PRD16.LIAB_KONTRAK_AKT, L3.PRD16.OPNAME_AKTUAL, L3.PRD16.BILLET_MASUK_AKT, L3.PRD16.SCALE_AKT, L3.PRD16.PRODUK_MILL_AKT, L3.PRD16.SCRAP_MILL_AKT, L3.PRD16.MASUK_AKT, L3.PRD16.BAIK_AKT, L3.PRD16.REJECT_AKT, L3.PRD16.SUSUT_AKT, L3.PRD16.PINDAH_GL, L3.PRD16.HPP_GL, L3.PRD16.OVH_GL, L3.PRD16.TON_JUAL_AKT.

### O.1 Definisi pos rinci (`POS-RINCI.csv`)

Satu kalimat per pos: apa yang termasuk dan apa yang tidak. Semua angka per bulan, kecuali saldo (akhir bulan).
- **L2.E3.INPUT_STASIUN** (p,s): ton masuk tahap menurut K-21; nol untuk tahap yang tidak dilalui produk (K-20a); tidak termasuk produk ikutan atau susut.
- **L2.E3.INPUT_UNIT** (p): ton masuk tahap pertama yang dilalui produk (input produksi, K-21), sama dengan ton masuk furnace (batang), slitting (lembaran), atau fabrikasi (struktur).
- **L2.E3.VOL_PROD** (p): ton barang jadi bagus selesai bulan itu (K-23); tidak termasuk produk ikutan dan tidak dikurangi susut opname.
- **L2.E3.JAM_MESIN** (s): jam mesin dibutuhkan tahap itu atas semua produk yang melaluinya (K-22); tidak termasuk jam shift tambahan yang tersedia.
- **L2.E3.JAM_TERSEDIA** (s): jam mesin tersedia **shift dasar** (K-20); tidak termasuk jam shift tambahan yang dibuka.
- **L2.E3.UTIL_PENENTU** (–): utilisasi tertinggi antartahap terhadap jam shift dasar (K-22); boleh di atas 1; tidak memakai jam shift tambahan.
- **L2.E3.SHIFT_AKTIF** (s): jumlah shift tambahan yang dibuka (bilangan bulat, K-22a); nol untuk tahap tanpa shift cadangan.
- **L2.E3.BIAYA_SHIFT** (s): biaya shift tambahan sesudah indeks upah dan skenario upah (K-22a); tidak termasuk upah harian dan borongan per jam atau per ton.
- **L2.E3.JAM_MESIN_P** (p): jam mesin produk itu dijumlah atas tahap yang dilaluinya (K-22).
- **L2.E3.JAM_ORANG_P** (p): jam orang produk itu dijumlah atas tahap yang dilaluinya (K-22); tidak termasuk jam operator shift tambahan.
- **L2.E3.VOL_IKUTAN** (b): ton scrap terbentuk dari mill, slitting, dan fabrikasi (K-23a); tidak termasuk scale loss furnace dan susut lain.
- **L2.E3.KREDIT_IKUTAN** (p): ton scrap asal produk itu × NRV per ton (K-23a); pengurang biaya produksi; tidak sama dengan pendapatan scrap.
- **L2.E3.VOL_JUAL_IKUTAN** (b): ton scrap terjual (K-23b).
- **L2.E3.PDPT_IKUTAN** (b): pendapatan scrap pada harga jual penuh (K-15), sebelum beban olah dan jual; tanpa PPN.
- **L2.E3.HPP_IKUTAN** (b): beban pokok scrap terjual pada nilai rata-rata (K-23b); tidak termasuk beban olah dan jual (itu beban penjualan).
- **L2.E3.SALDO_IKUTAN** (b): saldo persediaan scrap akhir bulan dalam rupiah (K-23b).
- **L2.E3.PAKAI_M** (m): ton bahan dipakai atas semua produk (K-24), sesudah pengurang pekerjaan ulang.
- **L2.E3.HARGA_BAHAN** (m): harga beli per ton sesudah potongan lot dan skenario bahan (K-25); bukan harga rata-rata.
- **L2.E3.BELI_RP** (m): nilai pembelian bahan bulan itu tanpa PPN (K-26).
- **L2.E3.SALDO_BAHAN** (m): saldo persediaan bahan akhir bulan dalam rupiah (K-27).
- **L2.E3.ENERGI** (p): energi proses gas dan listrik produk itu sesudah indeks inflasi (K-28); tidak termasuk pool listrik pabrik (pool 4).
- **L2.E3.UPAH_VARIABEL** (–): upah harian tahap JAM ditambah upah borongan tahap BORONG, sesudah indeks upah dan skenario upah (K-52); **tidak** termasuk biaya shift tambahan (biaya shift baru ditambahkan saat upah ini dibawa ke upah harian dan borongan lapis umum) dan tidak termasuk gaji bulanan.
- **L2.E3.UPAH_PRODUK** (p): bagian produk itu dari seluruh biaya SDM kelompok LANGSUNG (K-33), termasuk gaji, upah harian dan borongan, biaya shift tambahan, THR, bonus, dan BPJS.
- **L2.E3.POOL_GERAK_TOTAL** (–): jumlah bagian mengikuti kegiatan pool listrik, air, dan pemeliharaan mesin (K-29a); tidak termasuk bagian dasar pool itu.
- **L2.E3.FAKTOR_SERAP** (–): min(1; utilisasi penentu ÷ kapasitas normal) (K-31).
- **L2.E3.IDLE** (–): beban kapasitas menganggur bulan itu (K-31), termasuk pool berbasis nol bila ada; tidak termasuk bagian mengikuti kegiatan.
- **L2.E3.OVH_PRODUK** (p): alokasi sepuluh pool ditambah bagian mengikuti kegiatan untuk produk itu (K-32); tidak termasuk energi proses, upah langsung, dan beban kapasitas menganggur.
- **L2.E3.BIAYA_PROD** (p): bahan + upah langsung + energi + overhead − kredit scrap (K-34); belum dikoreksi WIP.
- **L2.E3.SALDO_WIP** (p): saldo barang dalam proses akhir bulan (K-34).
- **L2.E3.HPP_UNIT** (p): biaya rata-rata per ton barang jadi bulan itu (K-35).
- **L2.E3.HPP** (p): beban pokok ton yang dikirim (K-35); tidak termasuk kapasitas menganggur, susut opname, dan beban pokok scrap.
- **L2.E3.AFKIR** (p): nilai susut opname barang jadi (K-35).
- **L2.E3.SALDO_JADI** (p): saldo barang jadi akhir bulan dalam rupiah (K-35).
- **L2.E3.PDPT_NETO** (p,c): pendapatan neto penjualan sesudah potongan, klaim, dan retur (K-14); tidak termasuk pendapatan progres dan scrap.
- **L2.E3.TERMIN_BULAN** (c): penagihan kontrak bulan itu = pendapatan neto penjualan semua produk kanal kontrak (K-15a); nol untuk kanal tanpa nilai kontrak.
- **L2.E3.PDPT_PROGRES** (c): pendapatan kontrak menurut progres di luar penagihan, bertanda (K-15a); nol untuk kanal tanpa nilai kontrak.
- **L2.E3.SALDO_ASET_KONTRAK** (c): bagian positif posisi kontrak neto akhir bulan (K-15a).
- **L2.E3.SALDO_LIAB_KONTRAK** (c): bagian negatif posisi kontrak neto akhir bulan, ditulis positif (K-15a).
- **L3.PRD16.HARGA_DAFTAR** (p,c): harga daftar per ton sebelum skenario harga, potongan, klaim, dan retur (K-10a), juga untuk pasangan tanpa volume.
- **L3.PRD16.GAS_EFEKTIF** (p): gas per ton masuk furnace termasuk tambahan karena billet tertahan (K-28); nol untuk produk tanpa gas.

### O.2 Isi akun TB laba rugi (`tb_akhir.csv`)

Saldo akun laba rugi di TB adalah **kumulatif sejak Januari** (Februari = Januari + Februari, dan seterusnya), bertanda debit positif dan kredit negatif. Akun pendapatan bersaldo kredit (negatif); potongan, klaim, dan retur bersaldo debit. Biaya yang masuk biaya produksi (gaji, upah, BPJS, penyusutan, overhead, energi) dicatat penuh di akun menurut sifatnya. Bagian yang dibebankan ke produk dikeluarkan lagi dari beban lewat akun pengurang beban BIAYA_DISERAP, lalu kembali menjadi beban lewat HPP saat barang terjual atau AFKIR saat dihapus. Jadi biaya konversi **tidak** terhitung dua kali.
- PENJUALAN: pendapatan kotor semua produk dan kanal (volume × harga daftar × skenario, K-10), sebelum potongan, klaim, dan retur.
- POTONGAN, KLAIM, RETUR: K-11, K-12, K-13, semua produk dan kanal.
- K3_PDPT_PROGRES: pendapatan kontrak menurut progres (K-15a); pendapatan progres negatif tampil sebagai saldo debit.
- PDPT_SAMPINGAN: penjualan scrap (K-15).
- HPP: beban pokok per produk (K-35) dijumlah atas produk; tidak termasuk kapasitas menganggur, susut opname, dan beban pokok scrap.
- BIAYA_DISERAP: biaya konversi (K-34) semua produk bulan itu, bertanda **negatif**: − (upah langsung yang dibebankan ke produk, K-33 + energi proses, K-28 + overhead per produk, yaitu alokasi sepuluh pool ditambah bagian mengikuti kegiatan, K-32 dan K-29a). **Tidak termasuk** bahan, beban kapasitas menganggur, WIP awal atau akhir, dan kredit scrap (kredit tidak mengurangi angka ini).
- IDLE: beban kapasitas menganggur (K-31); akun reklasifikasi tanpa akun lawan, lihat hubungan kontrol di bawah. AFKIR: susut opname barang jadi (K-35). HPP_IKUTAN: beban pokok scrap terjual (K-23b). VARIANS: nol.
- ENERGI: energi proses semua produk (K-28) bulan itu, bukan bagian yang terjual.
- OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN: biaya pool tunai bagian dasar **ditambah** bagian mengikuti kegiatan (K-29a). OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK: pool 7–10 (K-29).
- GAJI_POKOK: gaji bulanan termasuk lembur semua lima kelompok (K-51). UPAH_HARIAN: upah harian dan borongan **termasuk** biaya shift tambahan (K-52). THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP: semua lima kelompok (K-53 s.d. K-55). IMBALAN: K-57.
- PENY: penyusutan semua aset tetap semua tujuan (K-62). PENY_ROU: penyusutan aset hak guna (K-64).
- KIRIM, KOMISI, PROMOSI, LISTING: K-40 s.d. K-43. CKPN_BEBAN: K-90. JUAL_KHUSUS: beban olah dan jual scrap (K-15).
- GA_*: 14 pos beban umum tunai (K-45). AMORT_PREPAID: K-65. JASA_MANAJEMEN: alokasi biaya bersama (nol).
- LABA_JUAL_ASET: laba (rugi) pelepasan (K-63; rugi tampil debit). LAIN_LAIN: input lain-lain (pendapatan tampil kredit). PROVISI_BEBAN: K-67.
- BUNGA_BANK: bunga pinjaman berjangka dan rekening koran (K-70, K-71). BUNGA_SEWA: K-64. PDPT_BUNGA: K-100. SELISIH_KURS, DERIVATIF_LR: nol.
- PAJAK_KINI: K-83. PAJAK_TANGGUHAN: K-85. PPH_FINAL: nol.
- Akun blok yang tidak dipakai (royalti, cukai, kemasan beredar, deplesi, provisi engine, akresi, penurunan nilai persediaan): nol.

**Tentang BIAYA_DISERAP.** Akun ini pengurang beban, bersaldo kredit (ditulis negatif), kumulatif sejak Januari 2027, tanpa saldo pembuka. Nilainya mengikuti **produksi** bulan itu, bukan penjualan. Jumlah sebulan juga sama dengan biaya SDM kelompok LANGSUNG (K-58, kali porsi biaya bersama) + energi proses + jumlah biaya sepuluh pool (bagian dasar dan bagian mengikuti kegiatan) − beban kapasitas menganggur, sehingga bisa diperiksa dari dua arah.

**Hubungan kontrol TB** (berlaku tiap akhir bulan):
- Jumlah semua akun neraca = nol. Saldo laba di neraca sudah memuat laba bersih sampai bulan itu, jadi akun laba rugi tidak ikut dijumlah di sini.
- Jumlah semua akun laba rugi + laba bersih kumulatif sejak Januari = saldo akun IDLE. IDLE satu-satunya akun reklasifikasi tanpa akun lawan di paket ini: biaya tetap yang tidak terserap sudah ada di akun gaji, penyusutan, dan overhead, lalu dicatat sekali lagi di IDLE. Dengan kata lain, jumlah akun laba rugi **selain IDLE** = minus laba bersih kumulatif.
- HPP + AFKIR + HPP_IKUTAN = pemakaian bahan kumulatif (K-27) + biaya konversi kumulatif (kebalikan tanda BIAYA_DISERAP) − kenaikan saldo barang dalam proses, barang jadi, dan persediaan scrap sejak saldo pembuka (varians nol di bulan BP). Jadi selisih antara biaya konversi yang diserap dan bagiannya di beban pokok adalah perubahan persediaan.

Dua akun dari blok hak ambil-atau-bayar bahan, K3_HAK_BAHAN (uang muka, akun neraca) dan K3_BEBAN_HAK_BAHAN (beban pokok), bernilai nol karena blok itu kosong di paket ini (K-17).

---

## P. Anggota dimensi, atribut, dan pembagi

**(a) Dimensi, anggota, dan atribut yang dipakai masukan.** Lingkup `E3` di `anggota.csv` (nama dicocokkan tanpa beda huruf besar; tulis persis):
- produk `p`: `baja batang dan profil`, `lembaran slitting`, `baja struktur fabrikasi`. Satuan produk ton. Ketiga nama dirujuk langsung oleh lapis khusus.
- kanal `c`: `distributor dan toko besi`, `proyek dan kontraktor`. Kanal ini juga kanal lapis umum (piutang, DSO, cadangan kerugian, porsi kena PPN, komisi, ongkos kirim). `proyek dan kontraktor` adalah kanal kontrak (K-15a) dan dirujuk langsung oleh lapis khusus.
- tahap `s`, **berurutan dari hulu**: `pemanasan ulang billet`, `rolling mill`, `slitting dan shearing`, `fabrikasi struktur`. Urutan menentukan alur massa (K-21). Atribut `L2.E3.BASIS_UPAH` per tahap (ditulis di kolom atribut `anggota.csv` dan juga di `isian.csv` dengan nilai sama): pemanasan ulang billet `BULANAN`, rolling mill `BULANAN`, slitting dan shearing `JAM`, fabrikasi struktur `BORONG` (K-52). Keempat nama dirujuk langsung oleh lapis khusus. Penanda rute "tidak melalui tahap" diisi `YA` untuk delapan pasangan produk × tahap di K-20a.
- bahan `m`: `billet`, `hot rolled coil`, `plat dan profil baja`, `kawat las dan cat`, `kemasan dan pengikat` (semuanya ton). Kelima nama dirujuk langsung oleh lapis khusus.
- produk ikutan `b`: `scrap mill dan afal` (ton), dirujuk langsung oleh lapis khusus.
- energi `j`: `gas furnace` (satuan gas), `listrik` (kWh); keduanya dirujuk langsung oleh lapis khusus.
- pool `g`, **sepuluh dan berurutan** seperti tabel K-29: `SDM tidak langsung`, `staf pabrik`, `penyusutan pabrik`, `listrik pabrik`, `air dan utilitas`, `pemeliharaan mesin`, `pemeliharaan bangunan`, `rumah tangga pabrik`, `mutu dan sanitasi`, `asuransi pabrik`. Porsi variabel pool (K-30) dibaca menurut nama ini.

Lingkup `L1`:
- kelompok SDM `k`: `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` (nama wajib persis);
- tujuan `u`: `PABRIK`, `JUAL`, `UMUM` (wajib persis);
- departemen `d`: `keuangan dan umum` (satu departemen; beban umum dasar diisi di sini);
- aset `a` dengan atribut `L1.11.TUJUAN`: `lini furnace dan rolling mill` (PABRIK), `mesin las otomatis baru` (PABRIK; aset baru dari belanja modal), `truk angkut` (JUAL; dilepas Maret), `peralatan kantor` (UMUM). Tujuan juga diisi di `isian.csv`;
- sewa `l` dengan atribut `L1.12.TUJUAN_SEWA`: `gudang coil sewaan` (PABRIK; penyusutan hak gunanya masuk pool 3);
- fasilitas `f` dengan atribut `L1.12.JENIS`: `kredit investasi` (BERJANGKA), `rekening koran` (REVOLVER).

Dimensi lain (kemasan beredar `q`, peta GL `n`) tidak punya anggota; blok yang memakainya netral.
Daftar dimensi (tidak diisi nilai, anggotanya dari `anggota.csv` di atas): L2.E3.PRODUK, L2.E3.KANAL, L2.E3.STASIUN, L2.E3.BAHAN, L2.E3.IKUTAN, L2.E3.JENIS_ENERGI, L2.E3.POOL, dan dimensi lapis khusus yang mengisinya L3.PRD16.PRODUK, L3.PRD16.KANAL, L3.PRD16.STASIUN, L3.PRD16.BAHAN, L3.PRD16.IKUTAN, L3.PRD16.JENIS_ENERGI.

**(b) Pembagi yang bisa nol pada masukan ini dan perlakuannya.**
- Harga rata-rata bahan, nilai rata-rata produk ikutan, dan biaya rata-rata barang jadi: nol bila (stok awal + masuk bulan itu) nol (K-27, K-23b, K-35). Pada masukan ini pembagi itu tidak nol untuk semua bahan, produk, dan bulan.
- Harga bahan: nol bila (1 − potongan lot) nol (K-25). Tidak terjadi.
- Rendemen di tahap yang tidak dilalui dianggap 1 (K-20a, K-21), jadi ton masuk tahap tidak pernah dibagi nol. Rendemen yang diisi untuk tahap yang dilalui semuanya positif.
- Utilisasi tahap: nol bila jam tersedia tahap nol (K-22). Shift tambahan: nol bila jam per shift nol atau shift cadangan kosong (K-22a). Tidak terjadi untuk jam tersedia.
- Alokasi pool dan bagian mengikuti kegiatan: bila jumlah basis atas semua produk nol, alokasi nol dan pool itu masuk beban kapasitas menganggur (K-31, K-32). Tidak terjadi: jam orang, jam mesin, luas, dan volume produksi semua produk positif.
- **Tanpa penjaga** (nol akan membuat mesin galat, bukan nol): utilisasi kapasitas normal (K-31), jumlah jam orang semua produk (K-33), dan hari kalender. Pada masukan ini ketiganya positif.
- Pos memo per ton (harga bersih, margin, biaya per ton, kredit scrap per ton, rendemen kumulatif, spread coil) bernilai nol bila volume jual, volume produksi, input produksi, atau rendemen pembaginya nol; tidak terjadi. Bagian variabel beban pokok per produk dibagi volume produksi tanpa penjaga (memo saja).
- Kontrak menurut progres tidak punya pembagi.
- Bulan terakhir (Maret 2027) memakai nilai bulan itu sendiri untuk "bulan berikut" (K-03): target stok barang jadi, bahan, dan produk ikutan.
