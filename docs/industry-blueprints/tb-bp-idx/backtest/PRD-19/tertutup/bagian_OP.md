## O. Pos memo, isi akun TB laba rugi, dan definisi pos rinci

### O.1 Engine dan lapis khusus PRD-19 yang tidak memengaruhi laporan
Pos berikut adalah memo, analisis, atau cek, dan tidak masuk KUNCI kecuali yang tercantum di `POS-RINCI.csv`:
- di engine: susut tak terpakai per tahap, kapasitas input per bulan (shift dasar dan termasuk shift tambahan), kebutuhan operator (termasuk operator shift tambahan) dan jam orang tersedia, tahap penentu (nama), harga bersih per ton, margin per ton dan margin kotor per produk, bagian variabel beban pokok (HPP variabel), upah variabel dan overhead variabel per produk, jam mesin per shift dan kekurangan jam, jam tersedia termasuk shift tambahan, penanda produk melalui tahap, ton keluar tahap, dan semua cek (rendemen, kapasitas mesin, kapasitas input, jam orang, kredit produk ikutan, mutasi bahan, mutasi barang jadi, mutasi produk ikutan, alokasi habis, neraca massa);
- di lapis 1: analisis biaya variabel dan tetap (kontribusi, titik impas, tingkat leverage operasi, batas aman) dan cek jumlah orang;
- di lapis khusus:
  - kapasitas mesin kertas per jam (ton per jam, K-22) dan kg kertas per pcs karton (K-24): angka antara yang dipakai pos rinci, bukan pos laporan;
  - biaya bahan bakar per ton uap = harga bahan bakar boiler (K-25) ÷ (rasio uap × (1 − susut uap)); nol bila pembagi nol;
  - energi per ton kertas = uap per ton × biaya bahan bakar per ton uap + energi proses produk ÷ volume produksi (nol bila volume nol). Memo ini **menjumlahkan** biaya bahan bakar (yang di laporan adalah bahan) dengan energi listrik;
  - volume jual total, jam mesin kertas terpakai (= jam mesin tahap mesin kertas, K-22), utilisasi tahap penentu (sama dengan engine), varians total (nol);
  - harga jual bersih per ton, biaya per ton barang jadi (= biaya rata-rata K-35), margin per ton, dan bahan, energi, upah, overhead, serta kredit afal per ton barang jadi (masing-masing ÷ volume produksi; nol bila volume nol); rendemen kumulatif = volume produksi ÷ input produksi (nol bila input nol);
  - peta FSLI (pendapatan usaha, bahan baku, upah langsung, overhead termasuk energi, kapasitas menganggur, persediaan bahan + BDP + barang jadi, penjualan afal, persediaan bahan bakar, persediaan produk ikutan). Peta FSLI hanya menjumlah ulang pos engine. FSLI persediaan bahan sudah memuat bahan bakar boiler, dan FSLI persediaan bahan bakar memuatnya lagi; FSLI bahan baku memuat bahan bakar boiler (bukan FSLI energi); FSLI penjualan afal berlabel "pendapatan lain-lain" padahal di laporan afal masuk pendapatan bersih (K-16). Jangan menjumlahkan FSLI satu sama lain.

Pembanding aktual (bahan diterima, surat jalan, stok opname bahan, OCC basah dan kering, reject pulper, sludge, serat bersih, jam jalan, jumbo roll, bahan bakar dan uap boiler, pcs karton baik, opname barang jadi, masuk, baik, reject, dan susut per tahap, biaya pindah, beban pokok, dan overhead menurut buku besar, ton terjual menurut faktur) kosong pada bulan BP, dan cek yang merujuknya tidak dinilai. Cek pcs karton untuk **kertas kemasan** galat (membagi dengan pcs per ton yang kosong) di ketiga bulan; ini pos cek memo dan tidak memengaruhi laporan maupun kunci.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L3.PRD19.TERIMA_AKTUAL, L3.PRD19.SURAT_JALAN_AKTUAL, L3.PRD19.STOK_AKTUAL, L3.PRD19.OCC_BASAH_AKT, L3.PRD19.OCC_KERING_AKT, L3.PRD19.REJECT_PULPER_AKT, L3.PRD19.SLUDGE_AKT, L3.PRD19.SERAT_BERSIH_AKT, L3.PRD19.JAM_JALAN_AKTUAL, L3.PRD19.JUMBO_AKT, L3.PRD19.BBM_AKT, L3.PRD19.UAP_BOILER_AKT, L3.PRD19.UAP_MESIN_AKT, L3.PRD19.UAP_SUSUT_AKT, L3.PRD19.PCS_BAIK_AKT, L3.PRD19.OPNAME_AKTUAL, L3.PRD19.MASUK_AKT, L3.PRD19.BAIK_AKT, L3.PRD19.REJECT_AKT, L3.PRD19.SUSUT_AKT, L3.PRD19.PINDAH_GL, L3.PRD19.HPP_GL, L3.PRD19.OVH_GL, L3.PRD19.TON_JUAL_AKT.

### O.2 Isi akun TB laba rugi
Saldo akun laba rugi di `tb_akhir.csv` (kunci `AKUN:<akun>`) = jumlah **kumulatif sejak Januari 2027** sampai bulan itu dari arus bulanan di bawah (tidak ada saldo pembuka akun laba rugi). Tanda: debit positif, kredit negatif. Akun beban dan akun pengurang pendapatan (potongan, klaim, retur) bersaldo debit; akun pendapatan bersaldo kredit (angka negatif). Biaya yang masuk biaya produksi (gaji, upah, BPJS, penyusutan, overhead, energi) dicatat penuh di akun menurut sifatnya. Bagian yang dibebankan ke produk dikeluarkan lagi dari beban lewat akun pengurang beban BIAYA_DISERAP, lalu kembali menjadi beban lewat HPP saat barang terjual atau AFKIR saat dihapus. Jadi biaya konversi **tidak** terhitung dua kali. Pemakaian bahan (termasuk bahan bakar boiler) **tidak** punya akun laba rugi sendiri; ia masuk lewat HPP.

| Akun | Arus bulanan yang dijumlah |
|---|---|
| PENJUALAN | − pendapatan kotor semua produk dan kanal (K-10) |
| POTONGAN | potongan dagang (K-11) |
| KLAIM | klaim pelanggan (K-12) |
| RETUR | retur (K-13) |
| PDPT_SAMPINGAN | − penjualan afal, harga penuh (K-15) |
| HPP | beban pokok kedua produk (K-35), tanpa kapasitas menganggur, susut opname, dan afal |
| AFKIR | susut opname barang jadi (K-35) |
| IDLE | beban kapasitas menganggur (K-31); akun reklasifikasi tanpa akun lawan, lihat hubungan kontrol di bawah |
| BIAYA_DISERAP | biaya konversi (K-34) semua produk bulan itu, bertanda **negatif**: − (upah langsung yang dibebankan ke produk, K-33 + energi proses, K-28 + overhead per produk, yaitu alokasi sepuluh pool ditambah bagian mengikuti kegiatan, K-32 dan K-29a). **Tidak termasuk** bahan, beban kapasitas menganggur, WIP awal atau akhir, dan kredit afal (kredit tidak mengurangi angka ini) |
| VARIANS | varians produksi (nol di BP) |
| HPP_IKUTAN | beban pokok afal terjual (K-23b) |
| ENERGI | energi proses (listrik) semua produk dan tahap (K-28), penuh sebelum kapitalisasi |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | pool 4, 5, 6: bagian dasar **+** bagian mengikuti kegiatan (K-29, K-29a), penuh |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | pool 7–10 (K-29), penuh |
| GAJI_POKOK | gaji bulanan termasuk lembur, semua kelompok (K-51) |
| UPAH_HARIAN | upah harian LANGSUNG **termasuk** biaya shift tambahan (K-52) |
| THR, BONUS | akrual THR dan bonus semua kelompok (K-53, K-54), bukan pembayarannya |
| BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | iuran perusahaan per program, semua kelompok (K-55) |
| IMBALAN | beban imbalan kerja (K-57) |
| PENY | penyusutan aset tetap semua tujuan (K-62) |
| PENY_ROU | penyusutan aset hak guna semua tujuan (K-64) |
| KIRIM, KOMISI, PROMOSI, LISTING | K-40, K-41, K-42, K-43 (listing nol) |
| CKPN_BEBAN | beban kerugian piutang (K-90) |
| JUAL_KHUSUS | beban olah dan jual afal (K-15) + beban penjualan khusus engine (kosong) |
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
| K3_DEPLESI, K3_BEBAN_PROVISI, K3_AKRESI | blok engine netral (nol); royalti dan pendapatan kontrak juga nol |
| PAJAK_KINI | beban pajak kini bulanan (K-83) |

**Tentang BIAYA_DISERAP.** Akun ini pengurang beban, bersaldo kredit (ditulis negatif), kumulatif sejak Januari 2027, tanpa saldo pembuka. Nilainya mengikuti **produksi** bulan itu, bukan penjualan. Jumlah sebulan juga sama dengan biaya SDM kelompok LANGSUNG (K-58, kali porsi biaya bersama) + energi proses + jumlah biaya sepuluh pool (bagian dasar dan bagian mengikuti kegiatan) − beban kapasitas menganggur, sehingga bisa diperiksa dari dua arah.

**Hubungan kontrol TB** (berlaku tiap akhir bulan):
- Jumlah semua akun neraca = nol. Saldo laba di neraca sudah memuat laba bersih sampai bulan itu, jadi akun laba rugi tidak ikut dijumlah di sini.
- Jumlah semua akun laba rugi + laba bersih kumulatif sejak Januari = saldo akun IDLE. IDLE satu-satunya akun reklasifikasi tanpa akun lawan di paket ini: biaya tetap yang tidak terserap sudah ada di akun gaji, penyusutan, dan overhead, lalu dicatat sekali lagi di IDLE. Dengan kata lain, jumlah akun laba rugi **selain IDLE** = minus laba bersih kumulatif.
- HPP + AFKIR + HPP_IKUTAN = pemakaian bahan kumulatif (K-27) + biaya konversi kumulatif (kebalikan tanda BIAYA_DISERAP) − kenaikan saldo barang dalam proses, barang jadi, dan persediaan afal sejak saldo pembuka (varians nol di bulan BP). Jadi selisih antara biaya konversi yang diserap dan bagiannya di beban pokok adalah perubahan persediaan.

Dua akun dari blok hak ambil-atau-bayar bahan, K3_HAK_BAHAN (uang muka, akun neraca) dan K3_BEBAN_HAK_BAHAN (beban pokok), bernilai nol karena blok itu kosong di paket ini (K-17).

Akun kontrol overhead menurut buku besar (`K3_OVH_GL` di usulan akun, berjenis beban) hanya diisi dari data aktual; ia tidak muncul di `tb_akhir.csv` bulan BP dan tidak menambah beban.

### O.3 Definisi pos rinci (`POS-RINCI.csv`)
Satuan "unit" dan "satuan" di registry berarti ton (produk, afal, dan keenam bahan).
- L2.E3.INPUT_STASIUN [p,s]: ton masuk tahap per produk (K-21); termasuk bahan yang nanti menjadi susut dan afal; **nol** untuk tahap yang tidak dilalui produk (K-17); tidak dikurangi broke.
- L2.E3.VOL_PROD [p]: ton barang jadi keluar tahap terakhir yang dilalui (K-23); tidak termasuk afal.
- L2.E3.JAM_MESIN [s]: jam mesin dibutuhkan per tahap, semua produk (K-22); tidak dibatasi jam tersedia.
- L2.E3.UTIL_PENENTU: utilisasi tertinggi antartahap terhadap jam tersedia shift **dasar** (K-22); tidak dibatasi 1.
- L2.E3.SHIFT_AKTIF [s]: jumlah shift tambahan dibuka, bilangan bulat (K-22a).
- L2.E3.BIAYA_SHIFT [s]: biaya shift tambahan tahap sesudah indeks upah (K-22a); tidak termasuk upah harian atau gaji.
- L2.E3.JAM_MESIN_P [p]: jam mesin produk, jumlah semua tahap yang dilalui (K-22).
- L2.E3.JAM_ORANG_P [p]: jam orang produk, jumlah semua tahap yang dilalui (K-22); tidak termasuk jam operator shift tambahan.
- L2.E3.VOL_IKUTAN [b]: ton afal terbentuk bulan itu, dari rewinding dan converting (K-23a); tidak termasuk stok awal.
- L2.E3.KREDIT_IKUTAN [p]: nilai NRV afal asal produk itu (K-23a); bukan pendapatan afal.
- L2.E3.VOL_JUAL_IKUTAN [b]: ton afal terjual (K-23b).
- L2.E3.PDPT_IKUTAN [b]: penjualan afal pada harga penuh (K-15); tidak dikurangi biaya olah dan jual, tanpa PPN.
- L2.E3.HPP_IKUTAN [b]: beban pokok afal terjual pada nilai rata-rata (K-23b); tidak termasuk biaya olah dan jual.
- L2.E3.SALDO_IKUTAN [b]: saldo Rp persediaan afal akhir bulan (K-23b).
- L2.E3.PAKAI_M [m]: pemakaian per bahan, semua produk, dalam ton (K-24); OCC sudah dikurangi broke; termasuk bahan bakar boiler.
- L2.E3.HARGA_BAHAN [m]: harga beli per ton sesudah potongan lot dan skenario (K-25); bukan harga rata-rata.
- L2.E3.BELI_RP [m]: nilai pembelian bahan tanpa PPN (K-26).
- L2.E3.HARGA_RATA [m]: harga rata-rata tertimbang bulan itu (K-27).
- L2.E3.SALDO_BAHAN [m]: saldo Rp persediaan bahan akhir bulan (K-27).
- L2.E3.ENERGI [p]: energi proses (listrik) produk, semua tahap, sesudah indeks inflasi (K-28); tidak termasuk pool listrik pabrik dan bahan bakar boiler.
- L2.E3.UPAH_VARIABEL: upah harian engine (tahap JAM: rewinding dan converting) sesudah indeks upah (K-33); **tidak** termasuk biaya shift tambahan dan gaji bulanan.
- L2.E3.UPAH_PRODUK [p]: seluruh biaya SDM LANGSUNG yang dialokasi ke produk (K-33); termasuk gaji bulanan, upah harian, biaya shift tambahan, THR, bonus, dan BPJS kelompok LANGSUNG.
- L2.E3.POOL_LISTRIK_GERAK, L2.E3.POOL_PEML_MESIN_GERAK: bagian mengikuti kegiatan pool 4 dan 6 (K-29a); tidak termasuk bagian dasar.
- L2.E3.OVH_GERAK [p]: jumlah ketiga bagian mengikuti kegiatan (listrik, air, pemeliharaan mesin) yang dibebankan ke produk menurut jam mesin (K-29a).
- L2.E3.FAKTOR_SERAP: min(1; utilisasi penentu ÷ kapasitas normal) (K-31).
- L2.E3.IDLE: beban kapasitas menganggur (K-31).
- L2.E3.OVH_PRODUK [p]: alokasi sepuluh pool (variabel + tetap terserap) + bagian mengikuti kegiatan (K-32); tidak termasuk energi proses, upah langsung, dan kapasitas menganggur.
- L2.E3.BIAYA_PROD [p]: biaya produksi bulan itu sesudah dikurangi kredit afal (K-34); tidak termasuk WIP awal.
- L2.E3.SALDO_WIP [p]: saldo Rp barang dalam proses akhir bulan (K-34).
- L2.E3.HPP_UNIT [p]: biaya rata-rata per ton barang jadi (K-35).
- L2.E3.HPP [p]: beban pokok produk terjual (K-35); tidak termasuk susut opname, kapasitas menganggur, dan afal.
- L2.E3.AFKIR [p]: susut opname barang jadi dalam Rp (K-35).
- L2.E3.SALDO_JADI [p]: saldo Rp barang jadi akhir bulan (K-35).
- L2.E3.PDPT_NETO [p,c]: pendapatan neto sesudah potongan, klaim, dan retur (K-14); tanpa PPN, tidak termasuk afal.
- L3.PRD19.REND_STOCK [p]: rendemen pulping = (1 − kadar air) × (1 − kadar sampah) (K-21); karton = 1.
- L3.PRD19.JAM_MESIN_KERTAS [p]: jam mesin kertas per ton masuk = 1 ÷ kapasitas per jam, nol bila kapasitas nol (K-22); karton = 0.
- L3.PRD19.BBM_TON [p]: ton bahan bakar boiler per ton barang jadi (K-24); karton = 0.
- L3.PRD19.RESEP_KERTAS [p]: ton kertas roll per ton input produksi (K-24); kertas kemasan = 0; tidak dikurangi broke.
- L3.PRD19.HARGA_DAFTAR [p,c]: harga daftar per ton sesudah bauran mutu, sebelum skenario dan potongan (K-10); nol untuk sel tanpa harga dasar.

---

## P. Anggota dimensi, atribut, dan pembagi

**(a) Dimensi, anggota, dan atribut yang dipakai masukan.** Lingkup `E3` di `anggota.csv` (nama dicocokkan tanpa beda huruf besar; tulis persis):
- produk `p`: `kertas kemasan`, `karton gelombang` (ton). Kedua nama dirujuk lapis khusus.
- kanal `c`: `pabrik karton dan konverter`, `pabrik pengguna kemasan`. Kanal ini juga kanal lapis umum (piutang, DSO, cadangan kerugian, porsi kena PPN, komisi, ongkos kirim, listing).
- tahap `s`, **berurutan dari hulu**: `pulping dan pembersihan stock`, `mesin kertas`, `rewinding dan potong`, `converting karton gelombang`. Urutan menentukan alur massa dan tahap pertama (K-21). Atribut `L2.E3.BASIS_UPAH` per tahap (ditulis di kolom atribut `anggota.csv` dan juga di `isian.csv` dengan nilai sama): pulping `BULANAN`, mesin kertas `BULANAN`, rewinding dan potong `JAM`, converting karton gelombang `JAM` (K-33, K-52). Keempat nama dirujuk langsung oleh lapis khusus (jam, listrik, henti, rendemen, trim).
- penanda rute `L2.E3.TIDAK_LEWAT` (isian teks `YA`, periode `*`) untuk pasangan produk × tahap: karton gelombang × tiga tahap pertama, kertas kemasan × converting karton gelombang (K-17).
- bahan `m` (ton): `kertas bekas OCC`, `pulp beli`, `pati dan bahan kimia`, `bahan bakar boiler`, `kertas roll untuk converting`, `lem tinta dan kemasan`. Keenam nama dirujuk langsung oleh lapis khusus.
- produk ikutan `b`: `afal kertas dan trim` (ton); dirujuk langsung oleh lapis khusus.
- energi `j`: `listrik` (kWh); dirujuk langsung oleh lapis khusus.
- pool `g`, **sepuluh dan berurutan** seperti tabel K-29: `SDM tidak langsung`, `staf pabrik`, `penyusutan pabrik`, `listrik pabrik`, `air dan utilitas`, `pemeliharaan mesin`, `pemeliharaan bangunan`, `rumah tangga pabrik`, `mutu dan sanitasi`, `asuransi pabrik`. Porsi variabel pool (K-30) dibaca menurut nama ini.

Lingkup `L1`:
- kelompok SDM `k`: `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` (nama wajib persis);
- tujuan `u`: `PABRIK`, `JUAL`, `UMUM` (wajib persis);
- departemen `d`: `keuangan dan umum` (satu departemen; beban umum dasar diisi di sini);
- aset `a` dengan atribut `L1.11.TUJUAN`: `lini mesin kertas` (PABRIK), `corrugator baru` (PABRIK; aset baru dari belanja modal Januari dan Februari, siap pakai Februari), `truk angkut` (JUAL; dilepas Maret), `peralatan kantor` (UMUM). Tujuan juga diisi di `isian.csv`;
- sewa `l` dengan atribut `L1.12.TUJUAN_SEWA`: `gudang roll sewaan` (PABRIK; mulai Februari; penyusutan hak gunanya masuk pool 3);
- fasilitas `f` dengan atribut `L1.12.JENIS`: `kredit investasi` (BERJANGKA), `rekening koran` (REVOLVER).

Dimensi lain (kemasan beredar `q`, peta GL `n`) tidak punya anggota; blok yang memakainya netral.
Daftar dimensi (tidak diisi nilai, anggotanya dari `anggota.csv` di atas): L2.E3.PRODUK, L2.E3.KANAL, L2.E3.STASIUN, L2.E3.BAHAN, L2.E3.IKUTAN, L2.E3.JENIS_ENERGI, L2.E3.POOL, dan dimensi lapis khusus yang mengisinya L3.PRD19.PRODUK, L3.PRD19.KANAL, L3.PRD19.STASIUN, L3.PRD19.BAHAN, L3.PRD19.IKUTAN, L3.PRD19.JENIS_ENERGI.

Isian teks di `isian.csv` (bukan angka): status bulan `BP` (L1.1.STATUS), basis upah per tahap, penanda rute `YA`, tujuan aset dan sewa, jenis fasilitas, dan bulan (`2019-01` dan seterusnya) untuk tanggal register, bulan siap pakai, bulan lepas, dan bulan mulai sewa.

**(b) Pembagi yang bisa nol pada masukan ini dan perlakuannya.**
- Harga rata-rata bahan, nilai rata-rata afal, dan biaya rata-rata barang jadi: nol bila (stok awal + masuk bulan itu) nol (K-27, K-23b, K-35). Pada masukan ini pembagi itu tidak nol untuk semua bahan, produk, dan bulan (setiap bahan dan afal punya stok awal).
- Harga bahan: nol bila (1 − potongan lot) nol (K-25). Tidak terjadi.
- Jam mesin kertas per ton: nol bila kapasitas mesin kertas per jam nol (K-22). **Terjadi** untuk karton gelombang (parameter mesinnya kosong), dan memang dimaksudkan: karton tidak melalui mesin kertas.
- Bahan bakar boiler per ton dan biaya bahan bakar per ton uap: nol bila rasio uap × (1 − susut uap) nol (K-24). Tidak terjadi.
- Resep kertas roll: nol bila kg per ton nol (K-24). Tidak terjadi.
- Utilisasi tahap: nol bila jam tersedia tahap nol (K-22). Shift tambahan: nol bila jam per shift nol (K-22a). Tidak terjadi.
- Alokasi pool dan bagian mengikuti kegiatan: bila jumlah basis atas semua produk nol, alokasi nol dan pool itu masuk beban kapasitas menganggur (K-31, K-32). Tidak terjadi: jam orang, jam mesin, luas, dan volume produksi kedua produk positif.
- **Tanpa penjaga** (nol akan membuat mesin galat, bukan nol): utilisasi kapasitas normal (K-31), jumlah jam orang semua produk (K-33), hasil kali rendemen hilir (K-21; rendemen tahap dilalui yang diisi nol), dan hari kalender. Pada masukan ini semuanya positif.
- Pos memo per ton dan rendemen kumulatif bernilai nol bila pembaginya nol; tidak terjadi. Bagian variabel beban pokok per produk dibagi volume produksi tanpa penjaga (memo saja). Cek pcs karton membagi dengan pcs per ton tanpa penjaga: galat untuk kertas kemasan (memo, O.1).
- Bulan terakhir (Maret 2027) memakai nilai bulan itu sendiri untuk "bulan berikut" (K-03): target stok barang jadi, bahan, dan afal.
