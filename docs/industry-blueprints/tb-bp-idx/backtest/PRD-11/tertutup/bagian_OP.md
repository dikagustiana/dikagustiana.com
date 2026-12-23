## O. Pos memo, isi akun TB laba rugi, dan definisi pos rinci

### O.1 Engine dan lapis khusus PRD-11 yang tidak memengaruhi laporan
Pos berikut adalah memo, analisis, atau cek, dan tidak masuk KUNCI kecuali yang tercantum di `POS-RINCI.csv`:
- di engine: susut tak terpakai per tahap, kapasitas input per bulan (shift dasar dan termasuk shift tambahan), kebutuhan operator (termasuk operator shift tambahan) dan jam orang tersedia, tahap penentu (nama), harga bersih per kg, margin per kg dan margin kotor per produk, bagian variabel beban pokok (HPP variabel), upah variabel dan overhead variabel per produk, jam mesin per shift dan kekurangan jam, jam tersedia termasuk shift tambahan, dan semua cek (rendemen, kapasitas mesin, kapasitas input, jam orang, kredit produk ikutan, mutasi bahan, mutasi barang jadi, mutasi produk ikutan, alokasi habis, neraca massa);
- di lapis 1: analisis biaya variabel dan tetap (kontribusi, titik impas, tingkat leverage operasi, batas aman) dan cek jumlah orang;
- di lapis khusus:
  - harga gabah dan gandum bersih per kg (sama dengan harga bahan K-25);
  - biaya per kg gabah kering giling: (biaya bahan gabah produk itu + **seluruh** energi proses produk itu, semua tahap) ÷ kg keluar tahap pembersihan dan pengeringan; nol bila kg keluar itu nol. Untuk tepung bagian bahannya nol karena tepung tidak memakai gabah;
  - spread giling: harga jual bersih per kg − (jumlah atas bahan dari kg bahan per kg masuk tahap pertama × harga bahan) ÷ rendemen tahap penyosohan atau penggilingan roller saja (nol bila rendemen itu nol);
  - biaya beras atau tepung per kg = biaya produksi ÷ volume produksi;
  - harga jual, biaya, margin, bahan, upah, dan kredit produk ikutan per kg barang jadi; rendemen kumulatif = volume produksi ÷ input produksi; utilisasi tahap penentu (sama dengan engine);
  - modal kerja persediaan jadi = hari stok jadi × biaya per kg × volume jual ÷ hari kalender (memo; bukan saldo barang jadi di neraca);
  - loss tak terjelaskan terhadap gabah kering (memakai data aktual; nol di bulan BP);
  - peta FSLI (persediaan bahan, utang usaha, energi, BDP, produk samping, barang jadi, upah langsung dan kemasan, susut persediaan, pendapatan usaha, overhead). Peta FSLI hanya menjumlah ulang pos engine dan lapis umum; FSLI energi dan FSLI overhead sama-sama memuat jumlah energi proses, jadi keduanya tidak boleh dijumlahkan.

Pembanding aktual (bahan diterima dan dibayar sesudah refraksi, stok silo, gabah basah masuk pengering, gabah kering giling, beras atau tepung dihasilkan, menir, dedak, sekam, loss, gandum masuk, air tempering, tepung, bran, beras kepala, beras patah, reject sortasi, sak terisi, opname barang jadi) kosong pada bulan BP, dan cek yang merujuknya tidak dinilai. Cek biaya transfer (biaya produksi lawan kartu biaya) juga merujuk data aktual.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L3.PRD11.TERIMA_AKTUAL, L3.PRD11.DIBAYAR_AKTUAL, L3.PRD11.STOK_SILO_AKTUAL, L3.PRD11.BASAH_AKTUAL, L3.PRD11.GKG_AKTUAL, L3.PRD11.BERAS_AKTUAL, L3.PRD11.MENIR_AKTUAL, L3.PRD11.DEDAK_AKTUAL, L3.PRD11.SEKAM_AKTUAL, L3.PRD11.LOSS_AKTUAL, L3.PRD11.GANDUM_AKTUAL, L3.PRD11.AIR_AKTUAL, L3.PRD11.TEPUNG_AKTUAL, L3.PRD11.BRAN_AKTUAL, L3.PRD11.LOSS_GANDUM_AKTUAL, L3.PRD11.KEPALA_AKTUAL, L3.PRD11.PATAH_AKTUAL, L3.PRD11.REJECT_SORTASI_AKTUAL, L3.PRD11.SAK_AKTUAL, L3.PRD11.OPNAME_AKTUAL.

### O.2 Isi akun TB laba rugi
Saldo akun laba rugi di `tb_akhir.csv` (kunci `AKUN:<akun>`) = jumlah **kumulatif sejak Januari 2027** sampai bulan itu dari arus bulanan di bawah (tidak ada saldo pembuka akun laba rugi). Tanda: debit positif, kredit negatif. Akun beban dan akun pengurang pendapatan (potongan, klaim, retur) bersaldo debit; akun pendapatan bersaldo kredit (angka negatif). Akun laba rugi dicatat **menurut sifat biaya sebelum dikapitalisasi**: biaya yang sebagian masuk persediaan (gaji, upah, BPJS, penyusutan, overhead, energi) dicatat penuh di akunnya; bagian yang dibebankan ke produk dikeluarkan lagi lewat akun BIAYA_DISERAP, lalu kembali menjadi beban lewat akun HPP dan AFKIR saat barang terjual atau susut. Jadi biaya pabrik tidak tercatat dua kali, dan jumlah akun laba rugi TB sama dengan laba laporan kecuali sebesar akun IDLE (lihat hubungan kontrol di bawah tabel).

| Akun | Arus bulanan yang dijumlah |
|---|---|
| PENJUALAN | − pendapatan kotor semua produk dan kanal (K-10) |
| POTONGAN | potongan dagang (K-11) |
| KLAIM | klaim pelanggan (K-12) |
| RETUR | retur (K-13) |
| PDPT_SAMPINGAN | − penjualan produk ikutan, harga penuh (K-15) |
| BIAYA_DISERAP | − biaya konversi kedua produk (K-34); definisi lengkap di bawah tabel |
| HPP | beban pokok kedua produk (K-35), berisi bahan dan biaya konversi yang ikut terjual sesudah dikurangi kredit produk ikutan; tanpa kapasitas menganggur, susut opname, dan produk ikutan |
| AFKIR | susut opname barang jadi (K-35) |
| IDLE | beban kapasitas menganggur (K-31); akun reklasifikasi, biayanya sudah tercatat di akun menurut sifat dan belum punya akun lawan |
| K3_BEBAN_HAK_BAHAN | beban hak ambil-atau-bayar bahan (nol, blok kosong, K-17); akun neracanya K3_HAK_BAHAN juga nol |
| VARIANS | varians produksi (nol di BP) |
| HPP_IKUTAN | beban pokok produk ikutan terjual (K-23b) |
| ENERGI | energi proses semua produk dan tahap (K-28), penuh sebelum kapitalisasi |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | pool 4, 5, 6: bagian dasar **+** bagian mengikuti kegiatan (K-29, K-29a), penuh |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | pool 7–10 (K-29), penuh |
| GAJI_POKOK | gaji bulanan termasuk lembur, semua kelompok (K-51) |
| UPAH_HARIAN | upah harian dan borongan LANGSUNG **termasuk** biaya shift tambahan (K-52) |
| THR, BONUS | akrual THR dan bonus semua kelompok (K-53, K-54), bukan pembayarannya |
| BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | iuran perusahaan per program, semua kelompok (K-55) |
| IMBALAN | beban imbalan kerja (K-57) |
| PENY | penyusutan aset tetap semua tujuan (K-62) |
| PENY_ROU | penyusutan aset hak guna semua tujuan (K-64) |
| KIRIM, KOMISI, PROMOSI, LISTING | K-40, K-41, K-42, K-43 |
| CKPN_BEBAN | beban kerugian piutang (K-90) |
| JUAL_KHUSUS | beban olah dan jual produk ikutan (K-15) + beban penjualan khusus engine (kosong) |
| GA_SEWA_KANTOR, GA_ATK, GA_PROFESIONAL (dan GA_ lain, nol) | beban umum tunai per pos (K-45) |
| AMORT_PREPAID | amortisasi biaya dibayar di muka (K-65) |
| JASA_MANAJEMEN | alokasi biaya bersama (nol) |
| LABA_JUAL_ASET | − laba pelepasan aset tetap (K-63); rugi tampil positif |
| LAIN_LAIN | − pendapatan (beban) lain-lain input (K-100) |
| PROVISI_BEBAN | beban provisi (nol) |
| PDPT_BUNGA | − pendapatan bunga |
| BUNGA_BANK | bunga pinjaman berjangka dan revolver (K-70) |
| BUNGA_SEWA | bunga sewa (K-64) |
| SELISIH_KURS, DERIVATIF_LR, PPH_FINAL, PAJAK_TANGGUHAN | nol di masukan ini |
| PAJAK_KINI | beban pajak kini bulanan (K-83) |

**BIAYA_DISERAP** (pengurang beban, bersaldo kredit, ditulis **negatif**) = − jumlah atas semua produk dari biaya konversi bulan itu, dijumlah sejak Januari. Biaya konversi produk = upah langsung per produk (K-33) + energi proses per produk (K-28) + overhead per produk, yaitu alokasi pool ditambah bagian mengikuti kegiatan (K-32, K-29a). **Tidak termasuk** biaya bahan, kredit produk ikutan, beban kapasitas menganggur, dan saldo barang dalam proses awal atau akhir. Dasarnya produksi bulan itu, bukan penjualan. Pemeriksaan silang: besarnya sama dengan biaya SDM LANGSUNG + jumlah biaya sepuluh pool (bagian dasar dan bagian mengikuti kegiatan) + energi proses − beban kapasitas menganggur. Selisihnya terhadap biaya konversi di dalam HPP dan AFKIR adalah perubahan persediaan barang dalam proses dan barang jadi.

**Hubungan kontrol TB.** (1) Jumlah semua akun neraca = 0; akun SALDO_LABA sudah memuat laba bersih berjalan. (2) Jumlah semua akun laba rugi = − laba bersih kumulatif sejak Januari + saldo akun IDLE. IDLE adalah satu-satunya akun reklasifikasi tanpa lawan di paket ini.

### O.3 Definisi pos rinci (`POS-RINCI.csv`)
Satuan "unit" di registry berarti kg (produk, produk ikutan, gabah, gandum) atau sak (kemasan).
- L2.E3.INPUT_STASIUN [p,s]: kg masuk tahap per produk (K-21); termasuk bahan yang nanti menjadi susut dan produk ikutan; tidak termasuk refraksi pembelian.
- L2.E3.VOL_PROD [p]: kg barang jadi keluar pengemasan (K-23); tidak termasuk produk ikutan.
- L2.E3.JAM_MESIN [s]: jam mesin dibutuhkan per tahap, semua produk (K-22); tidak dibatasi jam tersedia.
- L2.E3.JAM_TERSEDIA [s]: jam tersedia shift **dasar** (K-20); tidak termasuk shift tambahan.
- L2.E3.UTIL_PENENTU: utilisasi tertinggi antartahap terhadap shift dasar (K-22); tidak dibatasi 1.
- L2.E3.SHIFT_AKTIF [s]: jumlah shift tambahan dibuka, bilangan bulat (K-22a).
- L2.E3.BIAYA_SHIFT [s]: biaya shift tambahan tahap sesudah indeks upah (K-22a); tidak termasuk upah harian, borongan, atau gaji.
- L2.E3.JAM_MESIN_P [p]: jam mesin produk, jumlah kelima tahap (K-22).
- L2.E3.JAM_ORANG_P [p]: jam orang produk, jumlah kelima tahap (K-22); tidak termasuk jam operator shift tambahan.
- L2.E3.VOL_IKUTAN [b]: kg produk ikutan terbentuk, semua produk (K-23a); tidak termasuk stok awal.
- L2.E3.KREDIT_IKUTAN [p]: nilai NRV produk ikutan asal produk itu (K-23a); bukan pendapatan produk ikutan.
- L2.E3.VOL_JUAL_IKUTAN [b]: kg produk ikutan terjual (K-23b).
- L2.E3.PDPT_IKUTAN [b]: penjualan produk ikutan pada harga penuh (K-15); tidak dikurangi biaya olah dan jual, tanpa PPN.
- L2.E3.HPP_IKUTAN [b]: beban pokok produk ikutan terjual pada nilai rata-rata (K-23b); tidak termasuk biaya olah dan jual.
- L2.E3.SALDO_IKUTAN [b]: saldo Rp persediaan produk ikutan akhir bulan (K-23b).
- L2.E3.PAKAI_M [m]: pemakaian per bahan, semua produk (K-24): kg untuk gabah dan gandum, sak untuk kemasan; termasuk sak rusak.
- L2.E3.HARGA_BAHAN [m]: harga beli per satuan bersih sesudah refraksi dan skenario (K-25); bukan harga rata-rata.
- L2.E3.BELI_RP [m]: nilai pembelian bahan tanpa PPN (K-26).
- L2.E3.HARGA_RATA [m]: harga rata-rata tertimbang bulan itu (K-27).
- L2.E3.SALDO_BAHAN [m]: saldo Rp persediaan bahan akhir bulan (K-27).
- L2.E3.ENERGI [p]: energi proses produk, semua tahap dan jenis, sesudah indeks inflasi (K-28); tidak termasuk pool listrik pabrik.
- L2.E3.UPAH_VARIABEL: upah harian (tahap JAM) dan borongan (tahap BORONG) engine sesudah indeks upah (K-33); **tidak** termasuk biaya shift tambahan dan gaji bulanan.
- L2.E3.UPAH_PRODUK [p]: seluruh biaya SDM LANGSUNG yang dialokasi ke produk (K-33); termasuk gaji bulanan, upah harian dan borongan, biaya shift tambahan, THR, bonus, dan BPJS kelompok LANGSUNG.
- L2.E3.POOL_LISTRIK_GERAK, L2.E3.POOL_AIR_GERAK, L2.E3.POOL_PEML_MESIN_GERAK: bagian mengikuti kegiatan pool 4, 5, 6 (K-29a); tidak termasuk bagian dasar.
- L2.E3.OVH_GERAK [p]: jumlah ketiga bagian mengikuti kegiatan yang dibebankan ke produk menurut jam mesin (K-29a).
- L2.E3.FAKTOR_SERAP: min(1; utilisasi penentu ÷ kapasitas normal) (K-31).
- L2.E3.IDLE: beban kapasitas menganggur (K-31).
- L2.E3.OVH_PRODUK [p]: alokasi sepuluh pool (variabel + tetap terserap) + bagian mengikuti kegiatan (K-32); tidak termasuk energi proses, upah langsung, dan kapasitas menganggur.
- L2.E3.BIAYA_PROD [p]: biaya produksi bulan itu sesudah dikurangi kredit produk ikutan (K-34); tidak termasuk WIP awal.
- L2.E3.SALDO_WIP [p]: saldo Rp barang dalam proses akhir bulan (K-34).
- L2.E3.HPP_UNIT [p]: biaya rata-rata per kg barang jadi (K-35).
- L2.E3.HPP [p]: beban pokok produk terjual (K-35); tidak termasuk susut opname, kapasitas menganggur, dan produk ikutan.
- L2.E3.AFKIR [p]: susut opname barang jadi dalam Rp (K-35).
- L2.E3.SALDO_JADI [p]: saldo Rp barang jadi akhir bulan (K-35).
- L2.E3.PDPT_NETO [p,c]: pendapatan neto sesudah potongan, klaim, dan retur (K-14); tanpa PPN, tidak termasuk produk ikutan.
- L3.PRD11.REND_KERING [p]: rendemen tahap pembersihan dan pengeringan = 1 − susut pengeringan (K-21).
- L3.PRD11.KEMASAN_KG [p]: sak per kg barang jadi termasuk sak rusak (K-24).
- L3.PRD11.REND_KEMAS [p]: rendemen tahap pengemasan sesudah reject dan kelebihan isi (K-21).

---

## P. Anggota dimensi, atribut, dan pembagi

**(a) Dimensi, anggota, dan atribut yang dipakai masukan.** Lingkup `E3` di `anggota.csv` (nama dicocokkan tanpa beda huruf besar; tulis persis):
- produk `p`: `beras sosoh kemasan` (sak 5 kg), `tepung terigu kemasan` (sak 25 kg). Satuan produk kg. Kedua nama dirujuk langsung oleh lapis khusus (kg bahan per kg masuk).
- kanal `c`: `distributor dan grosir`, `industri pengguna`, `ritel modern`. Kanal ini juga kanal lapis umum (piutang, DSO, cadangan kerugian, porsi kena PPN, komisi, ongkos kirim, listing).
- tahap `s`, **berurutan dari hulu**: `pembersihan dan pengeringan`, `pecah kulit atau tempering`, `penyosohan atau penggilingan roller`, `sortasi dan grading`, `pengemasan`. Urutan menentukan alur massa (K-21) dan tahap pertama (input produksi). Atribut `L2.E3.BASIS_UPAH` per tahap (ditulis di kolom atribut `anggota.csv` dan juga di `isian.csv` dengan nilai sama): pembersihan dan pengeringan `JAM`, pecah kulit atau tempering `BULANAN`, penyosohan atau penggilingan roller `BULANAN`, sortasi dan grading `JAM`, pengemasan `BORONG` (K-33, K-52). Kelima nama dirujuk langsung oleh lapis khusus.
- bahan `m`: `gabah`, `gandum` (kg), `kemasan` (sak, satu anggota untuk kedua ukuran sak). Ketiga nama dirujuk langsung oleh lapis khusus.
- produk ikutan `b`: `menir`, `dedak`, `sekam`, `beras patah`, `bran dan pollard` (kg); kelima nama dirujuk langsung oleh lapis khusus.
- energi `j`: `listrik` (kWh), `bahan bakar pengering` (satuan bahan bakar); keduanya dirujuk langsung oleh lapis khusus.
- pool `g`, **sepuluh dan berurutan** seperti tabel K-29: `SDM tidak langsung`, `staf pabrik`, `penyusutan pabrik`, `listrik pabrik`, `air dan utilitas`, `pemeliharaan mesin`, `pemeliharaan bangunan`, `rumah tangga pabrik`, `mutu dan sanitasi`, `asuransi pabrik`. Porsi variabel pool (K-30) dibaca menurut nama ini.

Lingkup `L1`:
- kelompok SDM `k`: `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` (nama wajib persis);
- tujuan `u`: `PABRIK`, `JUAL`, `UMUM` (wajib persis);
- departemen `d`: `keuangan dan umum` (satu departemen; beban umum dasar diisi di sini);
- aset `a` dengan atribut `L1.11.TUJUAN`: `lini penggilingan` (PABRIK), `pengering gabah baru` (PABRIK; aset baru dari belanja modal Januari dan Februari, siap pakai Februari), `truk distribusi` (JUAL; dilepas Maret), `peralatan kantor` (UMUM). Tujuan juga diisi di `isian.csv`;
- sewa `l` dengan atribut `L1.12.TUJUAN_SEWA`: `gudang gabah sewaan` (PABRIK; mulai Februari; penyusutan hak gunanya masuk pool 3);
- fasilitas `f` dengan atribut `L1.12.JENIS`: `kredit investasi` (BERJANGKA), `rekening koran` (REVOLVER).

Dimensi lain (kemasan beredar `q`, peta GL `n`) tidak punya anggota; blok yang memakainya netral.
Daftar dimensi (tidak diisi nilai, anggotanya dari `anggota.csv` di atas): L2.E3.PRODUK, L2.E3.KANAL, L2.E3.STASIUN, L2.E3.BAHAN, L2.E3.IKUTAN, L2.E3.JENIS_ENERGI, L2.E3.POOL, dan dimensi lapis khusus yang mengisinya L3.PRD11.PRODUK, L3.PRD11.KANAL, L3.PRD11.STASIUN, L3.PRD11.BAHAN, L3.PRD11.IKUTAN, L3.PRD11.JENIS_ENERGI.

Isian teks di `isian.csv` (bukan angka): status bulan `BP` (L1.1.STATUS), basis upah per tahap (di atas), tujuan aset dan sewa, jenis fasilitas, dan bulan (`2021-06` dan seterusnya) untuk tanggal register, bulan siap pakai, bulan lepas, dan bulan mulai sewa.

**(b) Pembagi yang bisa nol pada masukan ini dan perlakuannya.**
- Harga rata-rata bahan, nilai rata-rata produk ikutan, dan biaya rata-rata barang jadi: nol bila (stok awal + masuk bulan itu) nol (K-27, K-23b, K-35). Pada masukan ini pembagi itu tidak nol untuk semua bahan, jenis produk ikutan, produk, dan bulan (setiap jenis produk ikutan punya stok awal).
- Harga gabah dan gandum: nol bila (1 − refraksi) nol (K-25). Sak per kg: nol bila isi per sak nol (K-24). Rendemen kemas: nol bila (1 + kelebihan isi) nol (K-21). Tidak terjadi.
- Utilisasi tahap: nol bila jam tersedia tahap nol (K-22). Shift tambahan: nol bila jam per shift nol (K-22a). Tidak terjadi.
- Alokasi pool dan bagian mengikuti kegiatan: bila jumlah basis atas semua produk nol, alokasi nol dan pool itu masuk beban kapasitas menganggur (K-31, K-32). Tidak terjadi: jam orang, jam mesin, luas, dan volume produksi kedua produk positif.
- **Tanpa penjaga** (nol akan membuat mesin galat, bukan nol): utilisasi kapasitas normal (K-31), jumlah jam orang semua produk (K-33), hasil kali rendemen hilir (K-21; rendemen tahap yang diisi nol), dan hari kalender. Pada masukan ini semuanya positif.
- Pos memo per kg (harga bersih, margin, biaya, bahan, upah, kredit per kg, rendemen kumulatif, biaya gabah kering giling, spread giling) bernilai nol bila pembaginya nol; tidak terjadi. Bagian variabel beban pokok per produk dibagi volume produksi tanpa penjaga (memo saja).
- Bulan terakhir (Maret 2027) memakai nilai bulan itu sendiri untuk "bulan berikut" (K-03): target stok barang jadi, bahan, dan produk ikutan.
