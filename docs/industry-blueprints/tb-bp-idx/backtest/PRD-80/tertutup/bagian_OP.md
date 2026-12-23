## O. Pos memo, isi akun TB laba rugi, dan definisi pos rinci

### O.1 Engine dan lapis khusus PRD-80 yang tidak memengaruhi laporan
Pos berikut adalah memo, analisis, atau cek, dan tidak masuk KUNCI kecuali yang tercantum di `POS-RINCI.csv`:
- di engine: tanda melalui tahap dan rendemen efektif, unit keluar tahap, susut per tahap, kapasitas unit per bulan (juga yang efektif), kebutuhan operator per unit, jam orang tersedia, tahap penentu (nama), harga bersih per unit, margin per unit dan margin kotor, bagian variabel beban pokok, upah variabel dan overhead variabel per produk, jam per shift dan kekurangan jam, nilai produk ikutan terbentuk, dan semua cek (rendemen, kapasitas, kapasitas unit, jam orang, kredit produk ikutan, mutasi bahan, barang jadi, dan produk ikutan, alokasi habis, neraca massa per tahap dan per rantai);
- di lapis 1: analisis biaya variabel dan tetap (kontribusi, titik impas, leverage operasi, batas aman) dan cek jumlah orang;
- di lapis khusus (semua memo):
  - cek kuota penugasan (volume kanal pemerintah tidak melebihi kuota) dan cek stok wajib (stok barang jadi akhir tidak di bawah stok wajib); keduanya hanya melapor, tidak mengubah volume;
  - susut dan suar bakar terhadap umpan = jumlah susut unit utama produk gabungan ÷ umpan gabungan diolah;
  - **penurunan nilai persediaan** menurut uji nilai realisasi neto = max(0; biaya per unit − harga komersial × (1 + skenario harga) × (1 − biaya jual 3%)) × stok barang jadi akhir, per produk, dan jumlahnya (FSLI penurunan nilai). Angka ini **tidak dibukukan**: cadangan penurunan nilai engine kosong (K-17), jadi tidak ada beban dan tidak ada cadangan di neraca;
  - **selisih kurs utang bahan** (FSLI) = utang usaha bahan akhir bulan lalu × porsi utang valas (60%) × perubahan kurs bulan itu terhadap bulan lalu (kurs pembuka 16.100). Angka ini **tidak dibukukan**: selisih kurs di laba rugi hanya timbul dari porsi valas lapis umum (K-09), yang kosong;
  - piutang subsidi (FSLI) = piutang kanal pemerintah × (klaim subsidi × volume kanal pemerintah) ÷ pendapatan kotor kanal pemerintah;
  - rasio per satuan umpan (umpan gabungan + umpan jasa olah): pendapatan, beban pokok, biaya umpan, energi dan utilitas, katalis dan bahan kimia (amortisasi katalis + biaya bahan kimia), konversi, kapasitas menganggur, kredit produk ikutan, turnaround, margin kotor; harga komersial rata-rata, selisih harga terhadap umpan, subsidi rata-rata, dan gas per ton produk. Semua nol bila pembaginya nol;
  - energi menurut model per jenis (memo untuk cek meter);
  - peta FSLI lain (persediaan bahan, WIP, produk, katalis; aset katalis, aset hak ambil-atau-bayar, aset turnaround; beban bahan, energi, katalis, konversi, turnaround; kapasitas menganggur; susut; kredit ikutan; pendapatan komersial, subsidi, jasa olah, produk ikutan; distribusi; lingkungan; provisi; akresi; piutang; utang). Peta FSLI hanya menjumlah ulang pos engine. Aset hak ambil-atau-bayar = saldo hak (K-39b langkah 6) apa adanya. Pembagian aset dan beban kelolaan engine per komponen (katalis, turnaround) membagi dengan jumlah komponen atau jumlah beban tanpa penjaga;
  - cek saldo aset kelolaan engine sama dengan katalis + turnaround, dan cek saldo hak bahan engine sama dengan saldo hak menurut lapis khusus (keduanya nol).

Cek lapis khusus yang merujuk data aktual (umpan menurut meter, susut terukur, amortisasi dan nilai buku menurut buku besar, penyisihan, selisih kurs, provisi, opname, persediaan buku tangki, volume tagihan umpan, energi menurut meter, pendapatan buku besar, subsidi menurut berita acara) kosong pada bulan BP dan tidak dinilai. Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP, atau hanya untuk memo dan cek): L3.PRD80.UMPAN_METER_AKT, L3.PRD80.AMORT_BUKU_AKT, L3.PRD80.ASET_BUKU_AKT, L3.PRD80.PENYISIHAN_AKT, L3.PRD80.SELISIH_KURS_AKT, L3.PRD80.PROVISI_AKT, L3.PRD80.OPNAME_AKT, L3.PRD80.PERS_TANGKI_AKT, L3.PRD80.UMPAN_TAGIHAN_AKT, L3.PRD80.ENERGI_METER_AKT, L3.PRD80.PDPT_GL_AKT, L3.PRD80.SUBSIDI_VERIF_AKT, L3.PRD80.BIAYA_JUAL_NRV, L3.PRD80.PORSI_VALAS_UTANG.

### O.2 Isi akun TB laba rugi
Saldo akun laba rugi di `tb_akhir.csv` (kunci `AKUN:<akun>`) = jumlah **kumulatif sejak Januari 2027** sampai bulan itu dari arus bulanan di bawah (tidak ada saldo pembuka akun laba rugi). Tanda: debit positif, kredit negatif. Akun beban dan akun pengurang pendapatan (potongan, klaim, retur) bersaldo debit; akun pendapatan bersaldo kredit (angka negatif). Akun laba rugi dicatat **menurut sifat biaya sebelum dikapitalisasi**: biaya yang sebagian masuk persediaan (gaji, BPJS, penyusutan, overhead, energi) dicatat penuh di akunnya. Bagian yang diserap ke produk bulan itu dikeluarkan lagi lewat akun pengurang BIAYA_DISERAP (kredit), lalu menjadi beban lewat akun HPP saat produk terjual; jadi biaya konversi tidak terhitung dua kali. Pembelian bahan tidak punya akun laba rugi (masuk persediaan bahan); biaya bahan hanya muncul lewat akun HPP. Paket hanya berisi satu engine, jadi tidak ada eliminasi.

Hubungan kontrol TB yang berlaku di ketiga bulan:
- jumlah semua akun neraca = nol (aset debit; liabilitas dan ekuitas kredit; saldo laba sudah memuat laba kumulatif);
- jumlah semua akun laba rugi = − laba bersih kumulatif sejak Januari **+ saldo akun IDLE**. IDLE satu-satunya akun reklasifikasi tanpa lawan di paket ini: overhead tetap yang tidak terserap sudah tercatat di akun menurut sifat (gaji, penyusutan, overhead) dan dicatat ulang di IDLE. Di Januari, saat IDLE nol, jumlah akun laba rugi persis minus laba bersih.

| Akun | Arus bulanan yang dijumlah |
|---|---|
| PENJUALAN | − pendapatan kotor semua produk dan kanal, termasuk kanal pemerintah pada HET + klaim subsidi dan jasa olah (K-10 s.d. K-14) |
| POTONGAN | potongan volume kanal komersial (K-11) |
| KLAIM | klaim mutu kanal komersial + koreksi verifikasi kanal pemerintah (K-11, K-12) |
| RETUR | nol |
| PDPT_SAMPINGAN | − penjualan belerang dan gas sisa, harga penuh (K-15) |
| HPP | beban pokok kelima produk (K-35; bahan dan biaya konversi yang melekat pada produk terjual, sesudah kredit produk ikutan), tanpa kapasitas menganggur, susut, produk ikutan, beban aset kelolaan engine, beban hak ambil-atau-bayar, dan provisi |
| BIAYA_DISERAP | **−** (upah langsung K-33 + energi proses K-28 + overhead per produk K-32, yaitu alokasi pool + bagian mengikuti kegiatan), dijumlah atas kelima produk termasuk jasa olah (K-34). Akun pengurang beban, bersaldo **kredit** (negatif). Menurut **produksi** bulan itu, bukan penjualan. Tidak termasuk bahan, kredit produk ikutan, kapasitas menganggur, beban aset kelolaan engine, beban hak, dan provisi |
| AFKIR | susut penyimpanan barang jadi (K-35) |
| IDLE | beban kapasitas menganggur (K-31; arusnya hanya di Februari); akun reklasifikasi, lihat hubungan kontrol di atas |
| VARIANS | nol |
| HPP_IKUTAN | beban pokok produk ikutan terjual (K-23b) |
| K3_DEPLESI | beban aset kelolaan engine (K-39 langkah 4: amortisasi katalis, amortisasi turnaround, inspeksi lama dihapus); **tidak** termasuk ambil-atau-bayar |
| K3_BEBAN_HAK_BAHAN | beban hak ambil-atau-bayar (K-39b langkah 5: pemakaian hak + bagian hangus) |
| K3_BEBAN_PROVISI | penambahan provisi pembongkaran (K-39a) |
| K3_AKRESI | akresi provisi pembongkaran (K-39a) |
| ENERGI | energi proses semua produk, tahap, dan jenis (K-28), penuh sebelum kapitalisasi |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | pool 4, 5, 6: bagian dasar **+** bagian mengikuti kegiatan (K-29, K-29a), penuh; pemeliharaan mesin termasuk perawatan turnaround yang dibebankan |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | pool 7–10 (K-29), penuh |
| GAJI_POKOK | gaji bulanan termasuk lembur, semua kelompok (K-51) |
| UPAH_HARIAN | upah harian dan borongan LANGSUNG termasuk biaya shift tambahan (K-52); nol di paket ini |
| THR, BONUS | akrual THR dan bonus semua kelompok (K-53, K-54), bukan pembayarannya |
| BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | iuran perusahaan per program, semua kelompok (K-55) |
| IMBALAN | beban imbalan kerja (K-57) |
| PENY | penyusutan aset tetap lapis umum semua tujuan (K-62); tidak termasuk amortisasi aset engine |
| PENY_ROU | penyusutan aset hak guna (K-64) |
| KIRIM, KOMISI, LISTING | nol (K-40, K-41, K-43) |
| PROMOSI | K-42 |
| CKPN_BEBAN | beban kerugian piutang (K-90) |
| JUAL_KHUSUS | beban distribusi (K-19) + beban penjualan produk ikutan (K-15) |
| GA_SEWA_KANTOR, GA_ATK, GA_PROFESIONAL (dan GA_ lain, nol) | beban umum tunai per pos (K-45) |
| AMORT_PREPAID | amortisasi biaya dibayar di muka (K-65) |
| JASA_MANAJEMEN | nol |
| LABA_JUAL_ASET | − laba pelepasan aset tetap (K-63); rugi pelepasan truk tangki Maret tampil positif |
| LAIN_LAIN | − pendapatan (beban) lain-lain input (K-100) |
| PROVISI_BEBAN | beban provisi umum (nol) |
| PDPT_BUNGA | − pendapatan bunga |
| BUNGA_BANK | bunga pinjaman berjangka dan rekening koran (K-70) |
| BUNGA_SEWA | bunga sewa (K-64) |
| PAJAK_KINI | beban pajak kini bulanan (K-83) |
| SELISIH_KURS, DERIVATIF_LR, PPH_FINAL, PAJAK_TANGGUHAN, BEBAN_NRV, K3_ROYALTI, K3_PDPT_PROGRES, akun K18_ | nol di masukan ini |

Akun neraca engine: K3_ASET_ENGINE = saldo aset kelolaan engine, katalis + turnaround saja (K-39), K3_HAK_BAHAN = saldo hak ambil-atau-bayar (K-39b; debit, terpisah dari K3_ASET_ENGINE), K3_PROVISI_ENGINE = − saldo provisi pembongkaran (K-39a), PERS_IKUTAN = saldo produk ikutan (K-23b), PERS_JADI = saldo barang jadi tanpa produk ikutan.

### O.3 Definisi pos rinci (`POS-RINCI.csv`)
Satuan "unit" di registry berarti ton (kelima produk, produk ikutan, dan umpan olah), mmbtu (gas umpan), atau satuan bahan kimia. Pos berindeks tahap ditulis untuk ketiga unit; produk yang tidak melalui suatu unit bernilai nol di sana. Setiap kalimat menyebut apa yang termasuk dan tidak.
- L2.E3.INPUT_STASIUN [p,s]: ton masuk unit per produk (K-21); termasuk massa yang nanti menjadi produk ikutan dan susut; nol di unit yang tidak dilalui; tidak termasuk umpan pelanggan sebagai bahan (jasa olah tetap punya ton masuk).
- L2.E3.VOL_PROD [p]: ton barang jadi keluar unit terakhir yang dilalui (K-23); termasuk jasa olah; tidak termasuk produk ikutan.
- L2.E3.JAM_MESIN [s]: jam mesin dibutuhkan per unit, semua produk (K-22); tidak dibatasi jam tersedia.
- L2.E3.JAM_TERSEDIA [s]: jam tersedia sesudah henti, termasuk hari henti turnaround (K-20); tanpa shift tambahan.
- L2.E3.UTIL_PENENTU: utilisasi tertinggi antarunit (K-22); tidak dibatasi 1 dan bukan faktor serap.
- L2.E3.JAM_MESIN_P [p]: jam mesin produk, jumlah atas unit yang dilalui (K-22).
- L2.E3.JAM_ORANG_P [p]: jam orang produk, jumlah atas unit yang dilalui (K-22).
- L2.E3.VOL_IKUTAN [b]: ton produk ikutan terbentuk di unit utama bulan itu (K-23a); tidak termasuk stok awal.
- L2.E3.KREDIT_IKUTAN [p]: nilai NRV produk ikutan asal produk itu (kedua produk ikutan, K-23a); nol untuk urea dan jasa olah; bukan pendapatan produk ikutan.
- L2.E3.VOL_JUAL_IKUTAN [b]: ton produk ikutan terjual (K-23b).
- L2.E3.PDPT_IKUTAN [b]: penjualan produk ikutan pada harga penuh (K-15); tidak dikurangi biaya penjualan, tanpa PPN.
- L2.E3.HPP_IKUTAN [b]: beban pokok produk ikutan terjual pada nilai rata-rata (K-23b); tidak termasuk biaya penjualan produk ikutan.
- L2.E3.SALDO_IKUTAN [b]: saldo Rp persediaan produk ikutan akhir bulan (K-23b).
- L2.E3.PAKAI_M [m]: pemakaian per bahan semua produk (K-24): ton umpan olah, mmbtu gas umpan, satuan bahan kimia; sudah dikurangi porsi olah ulang; tidak termasuk umpan pelanggan jasa olah, gas bakar, dan katalis terpasang di unit (K-39).
- L2.E3.HARGA_BAHAN [m]: harga beli per satuan sesudah kurs dan skenario (K-25); bukan harga rata-rata.
- L2.E3.BELI_RP [m]: nilai pembelian bahan tanpa PPN (K-26); tidak termasuk pembayaran ambil-atau-bayar (K-39b).
- L2.E3.HARGA_RATA [m]: harga rata-rata tertimbang bulan itu (K-27).
- L2.E3.SALDO_BAHAN [m]: saldo Rp persediaan bahan akhir bulan (K-27).
- L2.E3.BIAYA_BAHAN [p,m]: pemakaian produk × bahan × harga rata-rata (K-24, K-27); nol untuk pasangan yang tidak memakai bahan itu; tidak termasuk energi dan amortisasi katalis.
- L2.E3.ENERGI [p]: energi proses produk (gas bakar pada harga dolar × kurs tanpa indeks; listrik dan uap sesudah indeks inflasi; K-28); tidak termasuk pool listrik pabrik dan gas umpan.
- L2.E3.UPAH_PRODUK [p]: seluruh biaya SDM LANGSUNG yang dialokasi ke produk menurut jam orang (K-33); termasuk gaji, THR, bonus, dan BPJS kelompok LANGSUNG; upah harian, borongan, dan biaya shift tambahan nol.
- L2.E3.OVH_GERAK [p]: jumlah ketiga bagian mengikuti kegiatan (listrik, air, pemeliharaan mesin) yang dibebankan ke produk menurut jam mesin (K-29a); tidak termasuk bagian dasar pool.
- L2.E3.FAKTOR_SERAP: min(1; utilisasi penentu ÷ kapasitas normal) (K-31).
- L2.E3.IDLE: beban kapasitas menganggur (K-31); tidak termasuk amortisasi turnaround.
- L2.E3.OVH_PRODUK [p]: alokasi sepuluh pool (variabel + tetap terserap) + bagian mengikuti kegiatan (K-32); tidak termasuk energi proses, upah langsung, kapasitas menganggur, beban aset kelolaan engine, dan beban hak ambil-atau-bayar.
- L2.E3.BIAYA_PROD [p]: biaya produksi bulan itu sesudah dikurangi kredit produk ikutan (K-34); tidak termasuk WIP awal, beban aset kelolaan engine, beban hak ambil-atau-bayar, dan provisi.
- L2.E3.SALDO_WIP [p]: saldo Rp barang dalam proses akhir bulan (K-34).
- L2.E3.HPP_UNIT [p]: biaya rata-rata per ton barang jadi (K-35); juga dasar klaim subsidi.
- L2.E3.HPP [p]: beban pokok produk terjual (K-35); tidak termasuk susut, kapasitas menganggur, produk ikutan, beban aset kelolaan engine, beban hak ambil-atau-bayar, dan provisi.
- L2.E3.AFKIR [p]: susut penyimpanan barang jadi dalam Rp (K-35).
- L2.E3.SALDO_JADI [p]: saldo Rp barang jadi akhir bulan (K-35); tanpa produk ikutan.
- L2.E3.PDPT_NETO [p,c]: pendapatan neto sesudah potongan dan klaim (K-14); termasuk klaim subsidi di kanal pemerintah; tanpa PPN; tidak termasuk produk ikutan; nol untuk pasangan tanpa volume.
- L2.E3.SALDO_ASET_LAIN: saldo aset kelolaan engine akhir bulan = katalis + turnaround (K-39 langkah 5); tidak termasuk hak ambil-atau-bayar (K-39b) dan aset tetap lapis umum.
- L2.E3.SALDO_PROVISI_LAIN: saldo provisi pembongkaran akhir bulan (K-39a); tidak termasuk provisi umum lapis umum.
- L3.PRD80.UMPAN_OLAH: umpan gabungan diolah bulan itu (K-10); tidak termasuk umpan pelanggan jasa olah; bukan pemakaian bahan umpan.
- L3.PRD80.BOBOT_RSV [p]: bobot nilai jual relatif terhadap massa = NRV di titik pisah produk ÷ rata-rata NRV tertimbang ton masuk unit (K-24); tonnya sebelum dikurangi porsi olah ulang; urea dan jasa olah 1; bukan bobot unit utama.
- L3.PRD80.SUBSIDI_TON [p]: klaim subsidi per ton sebelum koreksi verifikasi (K-12); nol untuk produk tanpa HET.
- L3.PRD80.BAYAR_TOP: pembayaran ambil-atau-bayar bulan itu (K-39b langkah 2); termasuk bagian yang hangus; tanpa PPN; bukan belanja aset kelolaan engine; hanya bagian hangusnya yang langsung menjadi beban bulan itu.
- L3.PRD80.DEPLESI_TOTAL: beban aset kelolaan engine bulan itu = amortisasi katalis + amortisasi turnaround + inspeksi lama dihapus (K-39 langkah 4); tidak termasuk pemakaian dan bagian hangus ambil-atau-bayar (K-39b) dan perawatan turnaround yang dibebankan lewat pool.
- L3.PRD80.BEBAN_DIST [c]: beban distribusi per kanal (K-19); tidak termasuk beban penjualan produk ikutan dan ongkos kirim lapis umum.

---

## P. Anggota dimensi, atribut, dan pembagi

**(a) Dimensi, anggota, dan atribut yang dipakai masukan.** Lingkup `E3` di `anggota.csv` (nama dicocokkan tanpa beda huruf besar; tulis persis):
- produk `p`, **berurutan**: `produk ringan`, `produk tengah`, `produk berat`, `pupuk urea`, `jasa olah umpan pelanggan` (semuanya ton). Nama `jasa olah umpan pelanggan` dirujuk lapis khusus (umpan gabungan, tarif olah).
- kanal `c`: `pembeli komersial`, `pemerintah penugasan`, `pelanggan jasa olah`. Dua yang pertama dirujuk langsung lapis khusus (harga, potongan, klaim, kuota). Kanal ini juga kanal lapis umum (piutang, DSO, cadangan kerugian, porsi kena PPN).
- tahap `s`, **berurutan dari hulu**: `unit proses utama`, `blending dan tangki penerima`, `unit amonia dan urea`. Urutan menentukan alur massa (K-21). Atribut `L2.E3.BASIS_UPAH` = `BULANAN` untuk ketiganya (kolom atribut `anggota.csv` dan juga `isian.csv`, nilai sama). Nama unit utama dan unit pupuk dirujuk langsung lapis khusus.
- tanda rute `L2.E3.TIDAK_LEWAT` (teks `YA`) lima pasangan: produk ringan, tengah, berat, dan jasa olah × unit amonia dan urea; pupuk urea × unit proses utama. Pasangan tanpa isian berarti dilalui.
- bahan `m`: `umpan olah` (ton), `gas umpan` (mmbtu), `katalis dan bahan kimia penolong` (satuan bahan); ketiganya dirujuk langsung lapis khusus.
- produk ikutan `b`: `belerang`, `gas sisa terjual` (ton).
- energi `j`: `gas bakar proses` (mmbtu), `listrik dan uap beli` (kWh); dirujuk langsung lapis khusus.
- pool `g`, **sepuluh dan berurutan** seperti tabel K-29: `SDM tidak langsung`, `staf pabrik`, `penyusutan pabrik`, `listrik pabrik`, `air dan utilitas`, `pemeliharaan mesin`, `pemeliharaan bangunan`, `rumah tangga pabrik`, `mutu dan sanitasi`, `asuransi pabrik`. Porsi variabel pool (K-30) dibaca menurut nama ini.

Lingkup `L1`:
- kelompok SDM `k`: `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM`;
- tujuan `u`: `PABRIK`, `JUAL`, `UMUM`;
- departemen `d`: `keuangan dan umum` (satu departemen);
- aset `a` dengan atribut `L1.11.TUJUAN`: `peralatan kilang dan pabrik pupuk` (PABRIK), `tangki timbun baru` (PABRIK; belanja Januari dan Februari, siap pakai Februari), `truk tangki distribusi` (JUAL; dilepas Maret), `peralatan kantor` (UMUM). Tujuan juga diisi di `isian.csv`;
- sewa `l` dengan atribut `L1.12.TUJUAN_SEWA`: `gudang pupuk sewaan` (PABRIK; mulai Februari);
- fasilitas `f` dengan atribut `L1.12.JENIS`: `kredit investasi` (BERJANGKA), `rekening koran` (REVOLVER).

Dimensi lain (kemasan beredar `q`, peta GL `n`) tidak punya anggota; blok yang memakainya netral.
Daftar dimensi (tidak diisi nilai, anggotanya dari `anggota.csv`): L2.E3.PRODUK, L2.E3.KANAL, L2.E3.STASIUN, L2.E3.BAHAN, L2.E3.IKUTAN, L2.E3.JENIS_ENERGI, L2.E3.POOL, dan dimensi lapis khusus yang mengisinya L3.PRD80.PRODUK, L3.PRD80.KANAL, L3.PRD80.STASIUN, L3.PRD80.BAHAN, L3.PRD80.IKUTAN, L3.PRD80.JENIS_ENERGI.

Isian teks di `isian.csv` (bukan angka): status bulan `BP`, basis upah, tanda rute `YA`, tujuan aset dan sewa, jenis fasilitas, dan bulan (`2022-01` dan seterusnya) untuk tanggal register, bulan siap pakai, bulan lepas, dan bulan mulai sewa. HET yang **kosong** (bukan nol) untuk produk ringan, berat, dan jasa olah menandai produk tanpa harga kanal pemerintah (K-12).

**(b) Pembagi yang bisa nol pada masukan ini dan perlakuannya.**
- Harga rata-rata bahan, nilai rata-rata produk ikutan, dan biaya rata-rata barang jadi: nol bila (stok awal + masuk bulan itu) nol (K-27, K-23b, K-35). Pada masukan ini tidak terjadi (gas umpan dan gas sisa berstok awal nol tetapi selalu ada pembelian atau produk terbentuk; jasa olah berstok nol tetapi selalu berproduksi).
- Bobot nilai jual relatif: nol bila nilai jual relatif ketiga produk gabungan nol (K-24); harga kanal pemerintah dan porsi subsidi: nol bila HET kosong atau harga kanal pemerintah nol (K-12). Utilisasi: nol bila jam tersedia nol. Tidak terjadi.
- Alokasi pool dan bagian mengikuti kegiatan: bila jumlah basis atas semua produk nol, alokasi nol dan pool masuk beban kapasitas menganggur (K-31, K-32). Tidak terjadi.
- **Tanpa penjaga** (nol akan membuat mesin galat, bukan nol): utilisasi kapasitas normal (K-31), jumlah jam orang semua produk (K-33), hasil kali rendemen efektif hilir (K-21), hari kalender, umur pakai katalis tersisa dan bulan menuju turnaround berikutnya (K-39; keduanya harus diisi setiap bulan), volume gas susulan yang masih dapat diambil (K-39b langkah 4; diisi setiap bulan **walaupun** gas susulan diambil kosong, seperti Februari), dan bulan tersisa sampai pembongkaran (K-39a). Pada masukan ini semuanya positif.
- Pos memo FSLI pembagian per komponen aset engine dan rasio per satuan umpan: lihat O.1; nol bila pembagi dijaga, galat bila tidak (tidak terjadi).
- Bulan terakhir (Maret 2027) memakai nilai bulan itu sendiri untuk "bulan berikut" (K-03): target stok barang jadi, bahan, dan produk ikutan.
