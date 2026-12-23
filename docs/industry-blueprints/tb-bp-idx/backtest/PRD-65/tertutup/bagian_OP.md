## O. Pos memo, isi akun TB, dan definisi pos rinci

### O.1 Engine dan lapis khusus PRD-65 yang tidak memengaruhi laporan
Pos berikut adalah memo, analisis, atau cek, dan tidak masuk KUNCI kecuali yang tercantum di `POS-RINCI.csv`:
- di engine: susut tak terpakai per tahap, kapasitas per bulan (dan termasuk shift tambahan, sama karena tanpa shift), kebutuhan operator dan jam orang tersedia, tahap penentu (nama: pembotolan dan pita), harga neto per botol, margin per botol dan margin kotor per produk (tanpa cukai), bagian variabel beban pokok (HPP variabel; memuat juga beban cukai atas penjualan dan lunas saat keluar dan penyusutan kemasan), upah variabel dan overhead variabel per produk, jam satu shift dan kekurangan jam, target stok pita, nilai pungutan per botol (= tarif per botol), kemasan kembali, kemasan hilang, kemasan dimiliki, nilai buku kemasan per unit, dan semua cek (rendemen, kapasitas, jam orang, kredit produk ikutan, mutasi bahan, barang jadi, produk ikutan, pita, cukai melekat, cadangan, kemasan, jaminan, alokasi habis, neraca massa);
- di lapis 1: analisis biaya variabel dan tetap (kontribusi, titik impas, tingkat leverage operasi, batas aman) dan cek jumlah orang;
- di lapis khusus (semua per produk kecuali disebut lain; nol bila pembaginya nol):
  - harga neto per botol = pendapatan neto produk (semua kanal) ÷ botol terjual;
  - biaya per botol termasuk cukai melekat = biaya per botol (K-35) + cukai melekat rata-rata (K-18a); **tidak** memuat cukai lunas saat keluar, jadi untuk bir sama dengan biaya tanpa cukai; laba kotor per botol = harga neto per botol − angka itu;
  - biaya cairan per botol = biaya bahan molase, malt, buah, dan ragi produk itu ÷ volume produksi; biaya kemasan sekali pakai per botol = biaya tutup dan label ÷ volume produksi; konversi per botol = (overhead per produk + upah langsung + energi proses) ÷ volume produksi;
  - penyusutan kemasan beredar per botol terjual (satu angka) = jumlah penyusutan per putaran semua jenis kemasan (tanpa penghapusan) ÷ jumlah botol terjual semua produk;
  - liabilitas jaminan kemasan (memo) = jumlah saldo jaminan semua jenis (sama dengan K-19a);
  - porsi WIP dalam proses = hari proses ÷ hari barang dalam proses; porsi WIP dalam pematangan = hari pematangan ÷ hari barang dalam proses;
  - kebutuhan bahan per unit (molase, malt, buah), porsi buah, rendemen pematangan, tarif cukai per botol, hari barang dalam proses, dan kemasan keluar: lihat K-24, K-21, K-18, K-34, K-19a;
  - selisih opname cairan (satu angka) = liter hasil opname (aktual; kosong di bulan BP) − jumlah atas produk dari volume produksi × isi liter per botol; di bulan BP bernilai minus liter buku;
  - peta FSLI (19 angka, satu angka per bulan): pendapatan penjualan (pendapatan neto semua produk dan kanal, tanpa produk ikutan); beban pokok bahan dan konversi (beban pokok produk K-35 saja); beban cukai dalam beban pokok (ketiga beban cukai); persediaan bahan baku (empat bahan cair dan ragi); persediaan kemasan dan botol (tutup dan label); WIP dalam proses, dalam pematangan, dan cairan siap botol (saldo WIP × porsi proses, × porsi pematangan, × (1 − kedua porsi)); persediaan barang jadi (saldo barang jadi + cukai melekat); persediaan pita; utang cukai; liabilitas diskon dan retur (arus potongan + retur bulan itu, bukan saldo); piutang usaha bruto; cadangan penurunan nilai; beban kerugian produksi abnormal (afkir + kapasitas menganggur + varians); selisih kurs bahan impor (jumlah atas bahan dari harga impor USD × unit dibeli × (kurs bulan itu − kurs pencatatan)); kemasan beredar neto; penyusutan dan penghapusan kemasan; liabilitas jaminan kemasan. Peta FSLI hanya menjumlah ulang pos engine dan lapis umum. Selisih kurs bahan impor **tidak** dibukukan ke laba rugi (selisih kurs lapis umum nol, K-09).

Kurs pencatatan bahan impor hanya dipakai memo selisih kurs di atas.
Input: L3.PRD65.KURS_CATAT.
Pembanding aktual (botol baik berpita, pita rusak, cukai dibayar, utang cukai buku besar, cukai menurut dokumen, liter di tangki, pendapatan buku besar, register kemasan, jaminan buku besar, selisih kurs buku besar, penyisihan buku besar) kosong pada bulan BP, dan cek yang merujuknya tidak dinilai.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L3.PRD65.BOTOL_BAIK_AKT, L3.PRD65.PITA_RUSAK_AKT, L3.PRD65.CUKAI_BAYAR_AKT, L3.PRD65.UTANG_CUKAI_GL, L3.PRD65.CUKAI_DOKUMEN_AKT, L3.PRD65.LITER_TANGKI_AKT, L3.PRD65.PDPT_GL, L3.PRD65.KEMASAN_REGISTER, L3.PRD65.JAMINAN_GL, L3.PRD65.KURS_GL, L3.PRD65.PENYISIHAN_GL.

### O.2 Isi akun TB laba rugi
Saldo akun laba rugi di `tb_akhir.csv` (kunci `AKUN:<akun>`) = jumlah **kumulatif sejak Januari 2027** sampai bulan itu dari arus bulanan di bawah (tidak ada saldo pembuka akun laba rugi). Tanda: debit positif, kredit negatif. Akun beban (kecuali pengurang beban `BIAYA_DISERAP`) dan akun pengurang pendapatan (potongan, klaim, retur) bersaldo debit; akun pendapatan bersaldo kredit (angka negatif). Biaya pabrik (gaji, upah, BPJS, penyusutan, overhead, energi) dicatat penuh **menurut sifat** di akunnya masing-masing. Bagian yang dibebankan ke produk dikeluarkan lagi lewat akun pengurang beban `BIAYA_DISERAP`, lalu kembali sebagai beban pokok di akun HPP, AFKIR, atau HPP_IKUTAN saat barang keluar dari persediaan. Jadi biaya pabrik yang diserap produk tidak tercatat dua kali; selisih antara `BIAYA_DISERAP` dan bagian konversi di beban pokok adalah perubahan persediaan. Paket berengine tunggal: semua akun diisi engine E3 dan lapis umum, tanpa eliminasi.

| Akun | Arus bulanan yang dijumlah |
|---|---|
| PENJUALAN | − pendapatan kotor semua produk dan kanal (K-10) |
| POTONGAN | potongan dagang (K-11) |
| KLAIM | klaim pelanggan (nol, K-12) |
| RETUR | retur (K-13) |
| PDPT_SAMPINGAN | − penjualan produk ikutan, harga penuh (K-15) |
| HPP | beban pokok ketiga produk (K-35), tanpa cukai, kapasitas menganggur, afkir, produk ikutan, NRV, dan kemasan |
| AFKIR | afkir barang jadi tanpa cukai (K-35) |
| IDLE | beban kapasitas menganggur (K-31) |
| VARIANS | varians produksi (nol di BP) |
| HPP_IKUTAN | beban pokok produk ikutan terjual (K-23b) |
| K18_BEBAN_CUKAI | beban cukai atas penjualan + beban cukai lunas saat keluar + beban cukai barang musnah (K-18a) |
| BEBAN_NRV | beban (pembalikan) penurunan nilai persediaan (K-19), bertanda; kumulatif Maret nol karena cadangan Februari dibalik |
| K18_BEBAN_PENY_KEMASAN | penyusutan kemasan beredar per putaran (K-19a) |
| K18_BEBAN_HAPUS_KEMASAN | penghapusan kemasan hilang (K-19a) |
| K18_PDPT_JAMINAN_HANGUS | − jaminan kemasan hangus (K-19a) |
| K18_BEBAN_JAMINAN_CUKAI | biaya jaminan penundaan cukai (K-18b) |
| BIAYA_DISERAP | − biaya konversi yang diserap ke persediaan = −(upah langsung (K-33) + energi proses (K-28) + overhead per produk (K-32: alokasi pool terserap + bagian mengikuti kegiatan)), jumlah semua produk. Pengurang beban: bersaldo kredit, ditulis negatif. Dihitung dari **produksi** bulan itu, bukan penjualan. **Tidak** termasuk biaya bahan, cukai dan pita, kemasan beredar, kapasitas menganggur (K-31), dan kredit produk ikutan; tidak dikurangi perubahan barang dalam proses |
| ENERGI | energi proses semua produk dan tahap (K-28), penuh sebelum kapitalisasi |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | pool 4, 5, 6: bagian dasar **+** bagian mengikuti kegiatan (K-29, K-29a), penuh |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | pool 7–10 (K-29), penuh |
| GAJI_POKOK | gaji bulanan termasuk lembur, semua kelompok (K-51) |
| UPAH_HARIAN | upah harian LANGSUNG (K-52); tanpa borongan dan tanpa shift tambahan (keduanya nol) |
| THR, BONUS | akrual THR dan bonus semua kelompok (K-53, K-54), bukan pembayarannya |
| BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | iuran perusahaan per program, semua kelompok (K-55) |
| IMBALAN | beban imbalan kerja (K-57) |
| PENY | penyusutan aset tetap semua tujuan (K-62); tanpa kemasan beredar |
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
| K3_ (deplesi, provisi engine, akresi, royalti, pendapatan progres) | nol (K-17) |

`K3_BEBAN_HAK_BAHAN` (beban pokok ambil-atau-bayar bahan) dan akun neraca `K3_HAK_BAHAN` (uang muka hak ambil-atau-bayar bahan) bernilai nol karena blok itu kosong di paket ini (K-17).

**Kontrol TB** (berlaku tiap bulan):
1. Jumlah semua akun neraca = nol.
2. Jumlah semua akun laba rugi, termasuk `PAJAK_KINI` = − laba bersih kumulatif sejak Januari + saldo akun `IDLE`.

`IDLE` adalah satu-satunya akun reklasifikasi yang bernilai di paket ini. Isinya overhead tetap yang tidak terserap (K-31), yang sudah tercatat di akun gaji, penyusutan, dan overhead, dan belum punya akun lawan. Karena itu hanya jumlah inilah yang tercatat dua kali di TB.

### O.2b Isi akun TB neraca
Akun neraca = saldo akhir bulan dengan tanda alami (aset positif; liabilitas, ekuitas, dan pengurang aset negatif). Isinya sama dengan pos neraca kebijakan, dengan rincian berikut:
- PERS_BAHAN = saldo kelima bahan termasuk tutup dan label (K-27); PERS_WIP (K-34); PERS_IKUTAN (K-23b);
- PERS_JADI = saldo barang jadi tanpa cukai (K-35) **+** saldo cukai melekat (K-18a), semua produk;
- K18_PERS_PITA = saldo pita (K-18c); PENYISIHAN_PERS = − saldo cadangan NRV (K-19);
- K18_KEMASAN_BEREDAR = nilai tercatat neto kemasan (K-19a); K18_JAMINAN_KEMASAN = − liabilitas jaminan; K18_UTANG_CUKAI = − jumlah utang cukai (K-18b); K18_UTANG_PAJAK_ROKOK nol;
- ASET_TETAP = harga perolehan aset tetap; AKUM = − akumulasi penyusutan; UTANG_BANK = − (pinjaman berjangka + revolver);
- pajak disajikan **bruto per akun**: PPN_MASUK = PPN masukan kumulatif sejak Januari; UTANG_PPN = − (saldo PPN K-82 + PPN masukan kumulatif sejak Januari); PPH25 = angsuran PPh 25 kumulatif sejak Januari; UTANG_PPH = − (utang PPh K-84 + PPh 25 kumulatif sejak Januari);
- SALDO_LABA = − saldo laba neraca akhir bulan (saldo awal + laba bersih kumulatif − dividen).

### O.3 Definisi pos rinci (`POS-RINCI.csv`)
Satuan "unit" di registry berarti setara botol (produk, unit masuk tahap, produk ikutan), kg atau satuan bahan (bahan), lembar (pita), atau buah (kemasan beredar).
- L2.E3.INPUT_STASIUN [p,s]: unit masuk tahap per produk dalam setara botol (K-21); termasuk yang nanti menjadi susut dan produk ikutan.
- L2.E3.VOL_PROD [p]: botol baik keluar pembotolan (K-23); tidak termasuk produk ikutan dan pita rusak.
- L2.E3.UTIL_PENENTU: utilisasi tertinggi antartahap (K-22); tidak dibatasi 1.
- L2.E3.JAM_ORANG_P [p]: jam orang produk, jumlah ketiga tahap (K-22).
- L2.E3.VOL_IKUTAN [b]: unit produk ikutan terbentuk, semua produk (K-23a); tidak termasuk stok awal.
- L2.E3.KREDIT_IKUTAN [p]: nilai NRV produk ikutan asal produk itu (K-23a); bukan pendapatan produk ikutan.
- L2.E3.PAKAI_M [m]: pemakaian per bahan, semua produk, **sesudah** selisih pakai (K-24).
- L2.E3.HARGA_BAHAN [m]: harga beli per satuan sesudah kurs, bea dan angkut, dan skenario (K-25); bukan harga rata-rata.
- L2.E3.BELI_RP [m]: nilai pembelian bahan tanpa PPN (K-26).
- L2.E3.SALDO_BAHAN [m]: saldo Rp persediaan bahan akhir bulan (K-27).
- L2.E3.ENERGI [p]: energi proses produk, semua tahap dan jenis, sesudah indeks inflasi (K-28); tidak termasuk pool listrik pabrik.
- L2.E3.UPAH_VARIABEL: upah harian tahap JAM (pembotolan) sesudah indeks upah (K-33); **tidak** termasuk gaji bulanan, THR, bonus, BPJS, dan biaya shift tambahan.
- L2.E3.UPAH_PRODUK [p]: seluruh biaya SDM LANGSUNG yang dialokasi ke produk (K-33); termasuk gaji bulanan, upah harian, THR, bonus, dan BPJS kelompok LANGSUNG.
- L2.E3.OVH_GERAK [p]: jumlah ketiga bagian mengikuti kegiatan yang dibebankan ke produk menurut jam mesin (K-29a); tidak termasuk bagian dasar pool.
- L2.E3.FAKTOR_SERAP: min(1; utilisasi penentu ÷ kapasitas normal) (K-31).
- L2.E3.IDLE: beban kapasitas menganggur (K-31).
- L2.E3.OVH_PRODUK [p]: alokasi sepuluh pool (variabel + tetap terserap) + bagian mengikuti kegiatan (K-32); tidak termasuk energi proses, upah langsung, kapasitas menganggur, cukai, dan kemasan beredar.
- L2.E3.BIAYA_PROD [p]: biaya produksi bulan itu sesudah dikurangi kredit produk ikutan (K-34); tidak termasuk WIP awal dan cukai.
- L2.E3.SALDO_WIP [p]: saldo Rp barang dalam proses akhir bulan (K-34).
- L2.E3.HPP_UNIT [p]: biaya rata-rata per botol barang jadi tanpa cukai (K-35).
- L2.E3.HPP [p]: beban pokok produk terjual tanpa cukai (K-35); tidak termasuk afkir, kapasitas menganggur, produk ikutan, NRV, dan kemasan.
- L2.E3.SALDO_JADI [p]: saldo Rp barang jadi akhir bulan tanpa cukai melekat (K-35).
- L2.E3.PDPT_NETO [p,c]: pendapatan neto sesudah potongan, klaim, dan retur (K-14); tanpa PPN, tidak termasuk produk ikutan.
- L2.E3.PITA_TEBUS_UNIT [p]: lembar pita ditebus bulan itu, termasuk untuk pita rusak dan stok (K-18c); nol untuk bir.
- L2.E3.PITA_SALDO [p]: saldo Rp persediaan pita akhir bulan (K-18c); belum melekat pada botol.
- L2.E3.RATA_JADI_PUNGUT [p]: cukai melekat rata-rata per botol barang jadi (K-18a); tidak termasuk cukai lunas saat keluar.
- L2.E3.BEBAN_CUKAI_JUAL [p]: cukai melekat atas botol terjual (K-18a); tidak termasuk cukai lunas saat keluar dan cukai barang musnah.
- L2.E3.BEBAN_CUKAI_KELUAR [p]: cukai lunas saat keluar atas botol terjual (K-18a); hanya bir di masukan ini.
- L2.E3.BEBAN_CUKAI_HAPUS [p]: cukai melekat atas botol afkir dikurangi bagian refund (K-18a); bagian refund tidak termasuk.
- L2.E3.CUKAI_JADI_SALDO [p]: saldo Rp cukai melekat pada barang jadi akhir bulan (K-18a); tidak termasuk pita yang belum terpakai.
- L2.E3.UTANG_CUKAI [p]: saldo utang cukai akhir bulan (K-18b); tidak termasuk pajak rokok (nol).
- L2.E3.BEBAN_JAMINAN_CUKAI: biaya jaminan bank atas penundaan cukai bulan itu (K-18b); beban keuangan, bukan beban pokok.
- L2.E3.CAD_NRV [p]: saldo cadangan penurunan nilai barang jadi akhir bulan (K-19), angka positif.
- L2.E3.KEM_PENY [q]: penyusutan kemasan beredar per putaran (K-19a); tidak termasuk penghapusan kemasan hilang.
- L2.E3.KEM_HAPUS_RP [q]: penghapusan nilai buku kemasan hilang (K-19a); tidak termasuk penyusutan.
- L2.E3.SALDO_KEMASAN [q]: nilai tercatat neto kemasan beredar akhir bulan (K-19a).
- L2.E3.SALDO_JAMINAN [q]: liabilitas uang jaminan kemasan akhir bulan (K-19a).
- L3.PRD65.CUKAI_BOTOL [p]: tarif cukai per botol = tarif per liter × isi liter (K-18).
- L3.PRD65.HARI_BDP_TOTAL [p]: hari proses + hari pematangan + hari siap botol (K-34).
- L3.PRD65.KEMASAN_KELUAR [q]: kemasan keluar bersama penjualan semua produk (K-19a), unit.

---

## P. Anggota dimensi, atribut, dan pembagi

**(a) Dimensi, anggota, dan atribut yang dipakai masukan.** Lingkup `E3` di `anggota.csv` (nama dicocokkan tanpa beda huruf besar; tulis persis):
- produk `p`: `bir dan malt` (botol 0,62 l), `anggur` (0,75 l), `spirit dan minuman campuran` (0,7 l). Satuan produk botol.
- kanal `c`: `distributor berizin`, `pengecer berizin`. Kanal ini juga kanal lapis umum (piutang, DSO, cadangan kerugian, porsi kena PPN, komisi, ongkos kirim, listing).
- tahap `s`, **berurutan dari hulu**: `fermentasi dan distilasi`, `pematangan`, `pembotolan dan pita`. Urutan menentukan alur unit (K-21) dan tahap pertama (input produksi). Atribut `L2.E3.BASIS_UPAH` per tahap (ditulis di kolom atribut `anggota.csv` dan juga di `isian.csv` dengan nilai sama): fermentasi dan distilasi `BULANAN`, pematangan `BULANAN`, pembotolan dan pita `JAM` (K-33). Nama tahap pertama dan ketiga dirujuk langsung oleh lapis khusus (rendemen, produk ikutan).
- bahan `m`: `molase dan gula`, `malt dan biji-bijian`, `buah dan anggur`, `ragi dan bahan pembantu`, `tutup dan label`. Kelima nama dirujuk langsung oleh lapis khusus (kebutuhan per unit dan peta persediaan).
- produk ikutan `b`: `ampas dan ragi bekas`, `karbon dioksida`; keduanya dirujuk langsung oleh lapis khusus.
- energi `j`: `uap proses`, `listrik proses`; keduanya dirujuk langsung oleh lapis khusus.
- kemasan beredar `q`: `botol beredar`, `krat`, `keg`.
- pool `g`, **sepuluh dan berurutan** seperti tabel K-29: `SDM tidak langsung`, `staf pabrik`, `penyusutan pabrik`, `listrik pabrik`, `air dan utilitas`, `pemeliharaan mesin`, `pemeliharaan bangunan`, `rumah tangga pabrik`, `mutu dan sanitasi`, `asuransi pabrik`. Porsi variabel pool (K-30) dibaca menurut nama ini.

Lingkup `L1`:
- kelompok SDM `k`: `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` (nama wajib persis);
- tujuan `u`: `PABRIK`, `JUAL`, `UMUM` (wajib persis);
- departemen `d`: `keuangan dan umum` (satu departemen; beban umum dasar diisi di sini);
- aset `a` dengan atribut `L1.11.TUJUAN`: `tangki fermentasi dan distilasi` (PABRIK), `lini pembotolan baru` (PABRIK; aset baru dari belanja modal Januari dan Februari, siap pakai Februari), `truk distribusi` (JUAL; dilepas Maret), `peralatan kantor` (UMUM). Tujuan juga diisi di `isian.csv`;
- sewa `l` dengan atribut `L1.12.TUJUAN_SEWA`: `gudang barang jadi sewaan` (PABRIK; mulai Februari; penyusutan hak gunanya masuk pool 3);
- fasilitas `f` dengan atribut `L1.12.JENIS`: `kredit investasi` (BERJANGKA), `rekening koran` (REVOLVER).

Dimensi lain (peta GL `n`) tidak punya anggota; blok yang memakainya netral.
Daftar dimensi (tidak diisi nilai, anggotanya dari `anggota.csv` di atas): L2.E3.PRODUK, L2.E3.KANAL, L2.E3.STASIUN, L2.E3.BAHAN, L2.E3.IKUTAN, L2.E3.JENIS_ENERGI, L2.E3.POOL, L2.E3.KEMASAN, dan dimensi lapis khusus yang mengisinya L3.PRD65.PRODUK, L3.PRD65.KANAL, L3.PRD65.STASIUN, L3.PRD65.BAHAN, L3.PRD65.IKUTAN, L3.PRD65.ENERGI, L3.PRD65.KEMASAN.

Isian teks di `isian.csv` (bukan angka): status bulan `BP` (L1.1.STATUS), basis upah per tahap (di atas), tujuan aset dan sewa, jenis fasilitas, dan bulan (`2020-01` dan seterusnya) untuk tanggal register, bulan siap pakai, bulan lepas, dan bulan mulai sewa.

**(b) Pembagi yang bisa nol pada masukan ini dan perlakuannya.**
- **Nilai pita rata-rata bir: pembagi nol dan hasilnya nol** (K-18c). Bir seluruhnya lunas saat keluar, stok pita awal nol, dan pita ditebus nol, jadi (stok pita awal + ditebus) = 0 di ketiga bulan; nilai rata-rata, nilai pita terpakai, saldo pita, dan cukai melekat bir semuanya nol. Cukai melekat rata-rata bir: pembaginya (stok jadi awal + produksi) tidak nol, pembilangnya nol, jadi nol.
- Harga rata-rata bahan, nilai rata-rata produk ikutan, biaya rata-rata barang jadi, cukai melekat rata-rata, dan nilai pita rata-rata anggur dan spirit: nol bila (stok awal + masuk bulan itu) nol (K-27, K-23b, K-35, K-18a, K-18c). Pada masukan ini pembagi itu tidak nol, kecuali pita bir di atas.
- Nilai buku kemasan per unit: nol bila (kemasan dimiliki awal + dibeli) nol (K-19a). Tidak terjadi; pembelian keg nol di Januari dan Februari, tetapi keg dimiliki awal positif. Penyusutan kemasan: nol bila putaran kosong; tidak terjadi.
- Kebutuhan bahan per unit: nol bila yield cairan nol (K-24). Harga bahan: nol bila (1 − persen bea dan angkut) nol (K-25). Tidak terjadi.
- Utilisasi tahap: nol bila jam tersedia tahap nol (K-22). Tidak terjadi.
- Alokasi pool dan bagian mengikuti kegiatan: bila jumlah basis atas semua produk nol, alokasi nol dan pool itu masuk beban kapasitas menganggur (K-31, K-32). Tidak terjadi: jam orang, jam mesin, luas, dan volume produksi ketiga produk positif.
- **Tanpa penjaga** (nol akan membuat mesin galat, bukan nol): utilisasi kapasitas normal (K-31), jumlah jam orang semua produk (K-33), hasil kali rendemen hilir (K-21; rendemen tahap yang diisi nol), dan hari kalender. Pada masukan ini semuanya positif.
- Pos memo per botol (harga neto, biaya, laba kotor, cairan, kemasan, konversi, penyusutan kemasan per botol terjual) dan porsi WIP bernilai nol bila pembaginya nol; tidak terjadi. Bagian variabel beban pokok per produk dibagi volume produksi tanpa penjaga (memo saja).
- Bulan terakhir (Maret 2027) memakai nilai bulan itu sendiri untuk "bulan berikut" (K-03): target stok barang jadi, bahan, produk ikutan, dan pita.
