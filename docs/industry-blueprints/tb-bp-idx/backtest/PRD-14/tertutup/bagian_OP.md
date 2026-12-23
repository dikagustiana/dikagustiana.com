## O. Pos memo, isi akun TB laba rugi, dan definisi pos rinci

### O.1 Engine dan lapis khusus PRD-14 yang tidak memengaruhi laporan
Pos berikut adalah memo, analisis, atau cek, dan tidak masuk KUNCI kecuali yang tercantum di `POS-RINCI.csv`:
- di engine: tanda melalui tahap dan rendemen efektif per produk × tahap, unit keluar tahap, susut tak terpakai per tahap, kapasitas input per bulan (shift dasar dan termasuk shift tambahan), kebutuhan operator per tahap (termasuk operator shift tambahan, K-22a) dan jam orang tersedia (shift dasar) serta termasuk shift tambahan, tahap penentu (nama), harga bersih per unit, margin per unit dan margin kotor per produk, bagian variabel beban pokok (HPP variabel), upah variabel dan overhead variabel per produk, jam mesin per shift dan kekurangan jam, jam tersedia termasuk shift tambahan, dan semua cek (rendemen, kapasitas mesin, kapasitas input, jam orang, kredit produk ikutan, mutasi bahan, mutasi barang jadi, mutasi produk ikutan, alokasi habis, neraca massa per tahap dan per rantai);
- di lapis 1: analisis biaya variabel dan tetap (kontribusi, titik impas, tingkat leverage operasi, batas aman) dan cek jumlah orang (operator LANGSUNG + pekerja harian − kebutuhan operator semua tahap; negatif di Maret karena operator shift tambahan pengantongan ikut dihitung);
- di lapis khusus (semua memo, nol bila pembaginya nol):
  - faktor klinker per produk (1 − porsi gypsum − porsi aditif; juga dipakai K-21 dan K-24) dan batubara per ton klinker (panas spesifik ÷ nilai kalor);
  - utilisasi kiln (sama dengan engine);
  - bauran semen kantong = volume jual semen kantong ÷ (volume jual semen kantong + semen curah);
  - harga jual bersih per unit, biaya per unit barang jadi (sama dengan engine), dan margin kotor per unit;
  - biaya per ton klinker = (biaya batu kapur produk itu + **seluruh** energi proses produk itu, semua tahap dan jenis) ÷ unit keluar kiln produk itu (yaitu ton masuk penggilingan semen, K-21); biaya bahan baku per ton klinker = biaya batu kapur ÷ unit keluar kiln; biaya per ton raw meal = biaya batu kapur ÷ unit keluar penggilingan bahan baku. Untuk bata ringan dan mortar ketiganya nol (unit keluar tahap itu nol);
  - biaya gypsum dan aditif per unit = (biaya gypsum + biaya aditif) ÷ volume produksi;
  - biaya listrik penggilingan per unit = (ton masuk penggilingan bahan baku × kWh per ton + ton masuk penggilingan semen × kWh per ton) × tarif listrik **tanpa** indeks inflasi ÷ volume produksi;
  - biaya kantong per unit = biaya kantong dan kemasan produk itu ÷ volume produksi;
  - penyusutan pabrik per unit = pool penyusutan pabrik ÷ jumlah volume produksi semua produk (ton dan m³ dijumlah apa adanya);
  - energi per m³ bata ringan = energi bata ringan ÷ volume produksi bata ringan; biaya per m³ bata ringan = biaya per unit bata ringan;
  - peta FSLI (persediaan bahan, biaya penambangan bahan, bahan bakar, listrik, BDP, barang jadi, kemasan dan susut, pendapatan usaha, persediaan produk ikutan). Peta FSLI hanya menjumlah ulang pos engine; FSLI bahan bakar dan FSLI listrik **sama-sama** berisi jumlah seluruh energi proses (tidak dipisah per jenis), jadi keduanya tidak boleh dijumlahkan; FSLI kemasan dan susut = biaya kantong semua produk + susut opname barang jadi.

Cek lapis khusus (cek pembelian batu kapur lawan ton digali, stok bahan lawan survei, pembelian lawan bahan diterima, produksi curah lawan timbangan, produksi lawan sak terisi, keseimbangan klinker, faktor klinker lawan resep (memakai faktor klinker semen kantong untuk seluruh semen), biaya pindah ke barang jadi lawan buku besar, produksi mortar lawan sak, opname barang jadi) merujuk data aktual, kosong pada bulan BP, dan tidak dinilai. Isi bersih sak mortar yang kedua hanya dipakai cek produksi mortar.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP, atau hanya untuk cek): L3.PRD14.TERIMA_AKTUAL, L3.PRD14.DIGALI_AKTUAL, L3.PRD14.STOK_PILE_AKTUAL, L3.PRD14.CURAH_AKTUAL, L3.PRD14.SAK_AKTUAL, L3.PRD14.SEMEN_AKTUAL, L3.PRD14.PAKAI_FINISH_AKTUAL, L3.PRD14.KLINKER_AWAL_AKTUAL, L3.PRD14.KLINKER_PROD_AKTUAL, L3.PRD14.KLINKER_BELI_AKTUAL, L3.PRD14.KLINKER_AKHIR_AKTUAL, L3.PRD14.PINDAH_GL, L3.PRD14.MORTAR_AKTUAL, L3.PRD14.OPNAME_AKTUAL, L3.PRD14.ISI_SAK_MORTAR.

### O.2 Isi akun TB laba rugi
Saldo akun laba rugi di `tb_akhir.csv` (kunci `AKUN:<akun>`) = jumlah **kumulatif sejak Januari 2027** sampai bulan itu dari arus bulanan di bawah (tidak ada saldo pembuka akun laba rugi). Tanda: debit positif, kredit negatif. Akun beban dan akun pengurang pendapatan (potongan, klaim, retur) bersaldo debit; akun pendapatan bersaldo kredit (angka negatif). Biaya yang masuk biaya produksi (gaji, upah, BPJS, penyusutan, overhead, energi) dicatat penuh di akun menurut sifatnya. Bagian yang dibebankan ke produk dikeluarkan lagi dari beban lewat akun pengurang beban BIAYA_DISERAP, lalu kembali menjadi beban lewat HPP saat barang terjual atau AFKIR saat dihapus. Jadi biaya konversi **tidak** terhitung dua kali. Pembelian bahan tidak punya akun laba rugi (masuk persediaan bahan); biaya bahan hanya muncul lewat akun HPP.

| Akun | Arus bulanan yang dijumlah |
|---|---|
| PENJUALAN | − pendapatan kotor semua produk dan kanal (K-10) |
| POTONGAN | potongan dagang (K-11) |
| KLAIM | klaim pelanggan (K-12) |
| RETUR | retur (K-13) |
| PDPT_SAMPINGAN | − penjualan produk ikutan, harga penuh (K-15) |
| HPP | beban pokok keempat produk (K-35), tanpa kapasitas menganggur, susut opname, dan produk ikutan |
| AFKIR | susut opname barang jadi (K-35) |
| IDLE | beban kapasitas menganggur (K-31); akun reklasifikasi tanpa akun lawan, lihat hubungan kontrol di bawah |
| BIAYA_DISERAP | biaya konversi (K-34) semua produk bulan itu, bertanda **negatif**: − (upah langsung yang dibebankan ke produk, K-33 + energi proses, K-28 + overhead per produk, yaitu alokasi sepuluh pool ditambah bagian mengikuti kegiatan, K-32 dan K-29a). **Tidak termasuk** bahan, beban kapasitas menganggur, WIP awal atau akhir, dan kredit produk ikutan (kredit tidak mengurangi angka ini) |
| VARIANS | varians produksi (nol di BP) |
| HPP_IKUTAN | beban pokok produk ikutan terjual (K-23b) |
| ENERGI | energi proses semua produk, tahap, dan jenis (batubara, listrik, bahan bakar boiler; K-28), penuh sebelum kapitalisasi |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | pool 4, 5, 6: bagian dasar **+** bagian mengikuti kegiatan (K-29, K-29a), penuh |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | pool 7–10 (K-29), penuh |
| GAJI_POKOK | gaji bulanan termasuk lembur, semua kelompok (K-51) |
| UPAH_HARIAN | upah harian dan borongan LANGSUNG **termasuk** biaya shift tambahan (K-52) |
| THR, BONUS | akrual THR dan bonus semua kelompok (K-53, K-54), bukan pembayarannya |
| BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | iuran perusahaan per program, semua kelompok (K-55) |
| IMBALAN | beban imbalan kerja (K-57) |
| PENY | penyusutan aset tetap semua tujuan (K-62) |
| PENY_ROU | penyusutan aset hak guna semua tujuan (K-64) |
| KIRIM, KOMISI, PROMOSI, LISTING | K-40, K-41, K-42, K-43 (listing nol) |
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
| SELISIH_KURS, DERIVATIF_LR, PPH_FINAL, PAJAK_TANGGUHAN, BEBAN_NRV, akun K3_ dan K18_ | nol di masukan ini |
| PAJAK_KINI | beban pajak kini bulanan (K-83) |

**Tentang BIAYA_DISERAP.** Akun ini pengurang beban, bersaldo kredit (ditulis negatif), kumulatif sejak Januari 2027, tanpa saldo pembuka. Nilainya mengikuti **produksi** bulan itu, bukan penjualan. Jumlah sebulan juga sama dengan biaya SDM kelompok LANGSUNG (K-58, kali porsi biaya bersama) + energi proses + jumlah biaya sepuluh pool (bagian dasar dan bagian mengikuti kegiatan) − beban kapasitas menganggur, sehingga bisa diperiksa dari dua arah.

**Hubungan kontrol TB** (berlaku tiap akhir bulan):
- Jumlah semua akun neraca = nol. Saldo laba di neraca sudah memuat laba bersih sampai bulan itu, jadi akun laba rugi tidak ikut dijumlah di sini.
- Jumlah semua akun laba rugi + laba bersih kumulatif sejak Januari = saldo akun IDLE. IDLE satu-satunya akun reklasifikasi tanpa akun lawan di paket ini: biaya tetap yang tidak terserap sudah ada di akun gaji, penyusutan, dan overhead, lalu dicatat sekali lagi di IDLE. Dengan kata lain, jumlah akun laba rugi **selain IDLE** = minus laba bersih kumulatif.
- HPP + AFKIR + HPP_IKUTAN = pemakaian bahan kumulatif (K-27) + biaya konversi kumulatif (kebalikan tanda BIAYA_DISERAP) − kenaikan saldo barang dalam proses, barang jadi, dan persediaan produk ikutan sejak saldo pembuka (varians nol di bulan BP). Jadi selisih antara biaya konversi yang diserap dan bagiannya di beban pokok adalah perubahan persediaan.

Dua akun dari blok hak ambil-atau-bayar bahan, K3_HAK_BAHAN (uang muka, akun neraca) dan K3_BEBAN_HAK_BAHAN (beban pokok), bernilai nol karena blok itu kosong di paket ini (K-17).

### O.3 Definisi pos rinci (`POS-RINCI.csv`)
Satuan "unit" di registry berarti ton (semen kantong, semen curah, mortar, dan semua bahan kecuali kantong), m³ (bata ringan dan produk ikutan), atau lembar (kantong dan kemasan). Pos berindeks tahap ditulis untuk ketujuh tahap; produk yang tidak melalui suatu tahap bernilai nol di sana (kecuali bila definisi menyebut lain).
- L2.E3.INPUT_STASIUN [p,s]: unit masuk tahap per produk (K-21); termasuk massa yang nanti menjadi susut dan produk ikutan; nol di tahap yang tidak dilalui; tidak termasuk refraksi pembelian, gypsum, aditif, dan klinker beli sebagai massa terpisah.
- L2.E3.VOL_PROD [p]: unit barang jadi keluar tahap terakhir yang dilalui (K-23); tidak termasuk produk ikutan.
- L2.E3.JAM_MESIN [s]: jam mesin dibutuhkan per tahap, semua produk (K-22); tidak dibatasi jam tersedia.
- L2.E3.JAM_TERSEDIA [s]: jam tersedia shift **dasar** sesudah henti (K-20); tidak termasuk shift tambahan.
- L2.E3.UTIL_PENENTU: utilisasi tertinggi antartahap terhadap shift dasar (K-22); tidak dibatasi 1.
- L2.E3.SHIFT_AKTIF [s]: jumlah shift tambahan dibuka, bilangan bulat (K-22a); tidak termasuk shift dasar.
- L2.E3.BIAYA_SHIFT [s]: biaya shift tambahan tahap sesudah indeks upah (K-22a); tidak termasuk upah harian, borongan, atau gaji.
- L2.E3.JAM_MESIN_P [p]: jam mesin produk, jumlah atas tahap yang dilalui (K-22).
- L2.E3.JAM_ORANG_P [p]: jam orang produk, jumlah atas tahap yang dilalui (K-22); tidak termasuk jam operator shift tambahan sebagai tambahan tersendiri.
- L2.E3.VOL_IKUTAN [b]: m³ produk ikutan terbentuk di pencetakan (K-23a); tidak termasuk stok awal.
- L2.E3.KREDIT_IKUTAN [p]: nilai NRV produk ikutan asal produk itu (K-23a; hanya bata ringan, produk lain nol); bukan pendapatan produk ikutan.
- L2.E3.VOL_JUAL_IKUTAN [b]: m³ produk ikutan terjual (K-23b).
- L2.E3.PDPT_IKUTAN [b]: penjualan produk ikutan pada harga penuh (K-15); tidak dikurangi biaya olah dan jual, tanpa PPN.
- L2.E3.HPP_IKUTAN [b]: beban pokok produk ikutan terjual pada nilai rata-rata (K-23b); tidak termasuk biaya olah dan jual.
- L2.E3.SALDO_IKUTAN [b]: saldo Rp persediaan produk ikutan akhir bulan (K-23b).
- L2.E3.PAKAI_M [m]: pemakaian per bahan, semua produk (K-24): ton untuk bahan, lembar untuk kantong dan kemasan; termasuk kantong pecah; tidak termasuk refraksi dan klinker produksi sendiri.
- L2.E3.HARGA_BAHAN [m]: harga beli per satuan bersih sesudah refraksi dan skenario (K-25); bukan harga rata-rata; untuk batu kapur berupa biaya penambangan per ton bersih.
- L2.E3.BELI_RP [m]: nilai pembelian bahan tanpa PPN (K-26).
- L2.E3.HARGA_RATA [m]: harga rata-rata tertimbang bulan itu (K-27).
- L2.E3.SALDO_BAHAN [m]: saldo Rp persediaan bahan akhir bulan (K-27).
- L2.E3.BIAYA_BAHAN [p,m]: pemakaian produk × bahan × harga rata-rata bahan (K-24, K-27); nol untuk pasangan yang tidak memakai bahan itu; tidak termasuk energi.
- L2.E3.ENERGI [p]: energi proses produk, semua tahap dan jenis, sesudah indeks inflasi (K-28); tidak termasuk pool listrik pabrik.
- L2.E3.UPAH_VARIABEL: upah harian (tahap JAM: pencetakan dan pencampuran) dan borongan (pengantongan atau curah, dengan tarif per produk untuk semen curah) engine sesudah indeks upah (K-33); **tidak** termasuk biaya shift tambahan dan gaji bulanan.
- L2.E3.UPAH_PRODUK [p]: seluruh biaya SDM LANGSUNG yang dialokasi ke produk (K-33); termasuk gaji bulanan, upah harian dan borongan, biaya shift tambahan, THR, bonus, dan BPJS kelompok LANGSUNG.
- L2.E3.POOL_LISTRIK_GERAK: bagian mengikuti kegiatan pool listrik pabrik (K-29a); tidak termasuk bagian dasar.
- L2.E3.OVH_GERAK [p]: jumlah ketiga bagian mengikuti kegiatan (listrik, air, pemeliharaan mesin) yang dibebankan ke produk menurut jam mesin (K-29a).
- L2.E3.FAKTOR_SERAP: min(1; utilisasi penentu ÷ kapasitas normal) (K-31).
- L2.E3.IDLE: beban kapasitas menganggur (K-31).
- L2.E3.OVH_PRODUK [p]: alokasi sepuluh pool (variabel + tetap terserap) + bagian mengikuti kegiatan (K-32); tidak termasuk energi proses, upah langsung, dan kapasitas menganggur.
- L2.E3.BIAYA_PROD [p]: biaya produksi bulan itu sesudah dikurangi kredit produk ikutan (K-34); tidak termasuk WIP awal.
- L2.E3.SALDO_WIP [p]: saldo Rp barang dalam proses akhir bulan (K-34).
- L2.E3.HPP_UNIT [p]: biaya rata-rata per unit barang jadi (K-35).
- L2.E3.HPP [p]: beban pokok produk terjual (K-35); tidak termasuk susut opname, kapasitas menganggur, dan produk ikutan.
- L2.E3.AFKIR [p]: susut opname barang jadi dalam Rp (K-35).
- L2.E3.SALDO_JADI [p]: saldo Rp barang jadi akhir bulan (K-35).
- L2.E3.PDPT_NETO [p,c]: pendapatan neto sesudah potongan, klaim, dan retur (K-14); tanpa PPN, tidak termasuk produk ikutan; nol untuk pasangan tanpa volume.
- L3.PRD14.REND_KILN [p]: ton klinker per ton umpan ÷ [faktor klinker × (1 − porsi klinker beli)] (K-21); untuk bata ringan dan mortar nol (bukan 1), karena ton klinker per ton umpan kosong; bukan rendemen efektif.
- L3.PRD14.KLINKER_BELI_TON [p]: ton klinker beli per ton volume produksi = faktor klinker × porsi klinker beli (K-24); nol untuk bata ringan dan mortar.
- L3.PRD14.KANTONG_RESEP [p]: kantong (lembar) per unit volume produksi termasuk pecah = (1 ÷ isi per sak) × (1 + persen pecah) (K-24); diisi untuk keempat produk.
- L3.PRD14.BATUBARA_UMPAN [p]: ton batubara per ton umpan kiln = panas spesifik ÷ nilai kalor × ton klinker per ton umpan (K-28); nol untuk bata ringan dan mortar.

---

## P. Anggota dimensi, atribut, dan pembagi

**(a) Dimensi, anggota, dan atribut yang dipakai masukan.** Lingkup `E3` di `anggota.csv` (nama dicocokkan tanpa beda huruf besar; tulis persis):
- produk `p`: `semen kantong` (ton, sak 50 kg), `semen curah` (ton), `bata ringan AAC` (m³), `mortar instan` (ton, sak 40 kg). Keempat nama dirujuk lapis khusus (bauran semen, cek curah, cek mortar, memo bata ringan, faktor klinker semen kantong di cek).
- kanal `c`: `toko bangunan dan distributor`, `proyek dan kontraktor`, `pabrik beton`. Kanal ini juga kanal lapis umum (piutang, DSO, cadangan kerugian, porsi kena PPN, komisi, ongkos kirim, listing).
- tahap `s`, **berurutan dari hulu**: `penggilingan bahan baku`, `pembakaran klinker`, `penggilingan semen`, `pengantongan atau curah`, `pencetakan bata ringan`, `autoklaf`, `pencampuran mortar`. Urutan menentukan alur massa (K-21): hasil kali rendemen "dari tahap s sampai tahap ketujuh". Atribut `L2.E3.BASIS_UPAH` per tahap (ditulis di kolom atribut `anggota.csv` dan juga di `isian.csv` dengan nilai sama): `BULANAN` untuk penggilingan bahan baku, pembakaran klinker, penggilingan semen, dan autoklaf; `BORONG` untuk pengantongan atau curah; `JAM` untuk pencetakan bata ringan dan pencampuran mortar (K-33, K-52). Ketujuh nama dirujuk langsung oleh lapis khusus.
- tanda rute `L2.E3.TIDAK_LEWAT` per produk × tahap (`isian.csv`, nilai teks `YA`): 17 pasangan menurut K-21 (kedua semen × tiga tahap bata ringan dan mortar; bata ringan × lima tahap selain pencetakan dan autoklaf; mortar × enam tahap selain pencampuran). Pasangan tanpa isian berarti dilalui.
- bahan `m`: `batu kapur dan tanah liat`, `klinker beli`, `gypsum`, `aditif dan fly ash`, `pasir dan kapur`, `semen untuk bata ringan` (ton), `kantong dan kemasan` (lembar). Ketujuh nama dirujuk langsung oleh lapis khusus. Tidak ada bahan bertanda kelompok kemasan lain.
- produk ikutan `b`: `reject bata ringan dan sisa produk` (m³); dirujuk langsung oleh lapis khusus.
- energi `j`: `batubara` (ton), `listrik` (kWh), `bahan bakar boiler` (satuan bahan bakar); ketiganya dirujuk langsung oleh lapis khusus.
- pool `g`, **sepuluh dan berurutan** seperti tabel K-29: `SDM tidak langsung`, `staf pabrik`, `penyusutan pabrik`, `listrik pabrik`, `air dan utilitas`, `pemeliharaan mesin`, `pemeliharaan bangunan`, `rumah tangga pabrik`, `mutu dan sanitasi`, `asuransi pabrik`. Porsi variabel pool (K-30) dibaca menurut nama ini.

Lingkup `L1`:
- kelompok SDM `k`: `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` (nama wajib persis);
- tujuan `u`: `PABRIK`, `JUAL`, `UMUM` (wajib persis);
- departemen `d`: `keuangan dan umum` (satu departemen; beban umum dasar diisi di sini);
- aset `a` dengan atribut `L1.11.TUJUAN`: `kiln dan penggilingan` (PABRIK), `mesin cetak bata ringan baru` (PABRIK; aset baru dari belanja modal Januari dan Februari, siap pakai Februari), `truk curah` (JUAL; dilepas Maret), `peralatan kantor` (UMUM). Tujuan juga diisi di `isian.csv`;
- sewa `l` dengan atribut `L1.12.TUJUAN_SEWA`: `gudang semen sewaan` (PABRIK; mulai Februari; penyusutan hak gunanya masuk pool 3);
- fasilitas `f` dengan atribut `L1.12.JENIS`: `kredit investasi` (BERJANGKA), `rekening koran` (REVOLVER).

Dimensi lain (kemasan beredar `q`, peta GL `n`) tidak punya anggota; blok yang memakainya netral.
Daftar dimensi (tidak diisi nilai, anggotanya dari `anggota.csv` di atas): L2.E3.PRODUK, L2.E3.KANAL, L2.E3.STASIUN, L2.E3.BAHAN, L2.E3.IKUTAN, L2.E3.JENIS_ENERGI, L2.E3.POOL, dan dimensi lapis khusus yang mengisinya L3.PRD14.PRODUK, L3.PRD14.KANAL, L3.PRD14.STASIUN, L3.PRD14.BAHAN, L3.PRD14.IKUTAN, L3.PRD14.JENIS_ENERGI.

Isian teks di `isian.csv` (bukan angka): status bulan `BP` (L1.1.STATUS), basis upah per tahap, tanda rute `YA`, tujuan aset dan sewa, jenis fasilitas, dan bulan (`2019-07` dan seterusnya) untuk tanggal register, bulan siap pakai, bulan lepas, dan bulan mulai sewa.

**(b) Pembagi yang bisa nol pada masukan ini dan perlakuannya.**
- Harga rata-rata bahan, nilai rata-rata produk ikutan, dan biaya rata-rata barang jadi: nol bila (stok awal + masuk bulan itu) nol (K-27, K-23b, K-35). Pada masukan ini pembagi itu tidak nol untuk semua bahan, produk, dan bulan (setiap bahan, produk, dan produk ikutan punya stok awal).
- Harga bahan: nol bila (1 − refraksi) nol (K-25). Kantong per unit: nol bila isi per sak nol (K-24). Rendemen kiln: nol bila faktor klinker × (1 − porsi klinker beli) nol (K-21). Batubara per ton umpan: nol bila nilai kalor nol (K-28). Tidak terjadi.
- Rendemen kiln bata ringan dan mortar bernilai **nol** (ton klinker per ton umpan kosong), tetapi tidak dipakai sebagai pembagi karena kedua produk tidak melalui kiln (rendemen efektif 1, K-21).
- Utilisasi tahap: nol bila jam tersedia tahap nol (K-22). Shift tambahan: nol bila jam per shift nol (K-22a). Tidak terjadi.
- Alokasi pool dan bagian mengikuti kegiatan: bila jumlah basis atas semua produk nol, alokasi nol dan pool itu masuk beban kapasitas menganggur (K-31, K-32). Tidak terjadi: jam orang, jam mesin, luas, dan volume produksi keempat produk positif.
- **Tanpa penjaga** (nol akan membuat mesin galat, bukan nol): utilisasi kapasitas normal (K-31), jumlah jam orang semua produk (K-33), hasil kali rendemen efektif hilir (K-21; rendemen tahap yang dilalui diisi nol), dan hari kalender. Pada masukan ini semuanya positif.
- Pos memo lapis khusus per unit (biaya per ton klinker, bahan baku per ton klinker, biaya raw meal, gypsum dan aditif per unit, listrik per unit, kantong per unit, penyusutan per unit, energi per m³, bauran semen kantong) bernilai nol bila pembaginya nol; **terjadi** untuk bata ringan dan mortar pada pos yang dibagi unit keluar kiln atau penggilingan bahan baku. Bagian variabel beban pokok per produk dibagi volume produksi tanpa penjaga (memo saja; volume produksi positif).
- Bulan terakhir (Maret 2027) memakai nilai bulan itu sendiri untuk "bulan berikut" (K-03): target stok barang jadi, bahan, dan produk ikutan.
