# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-70 (platform belanja daring: ritel sendiri, marketplace, dan iklan penjual)

Paket: lapis 1 umum, dua engine dalam satu entitas, dan lapis khusus OPS-70.
- **E1 (ritel):** beli, simpan, layani, dan jual barang dagang sendiri lewat dua kanal penjualan langsung, ditambah jasa pemenuhan untuk penjual.
- **E12 (marketplace):** platform perantara dengan dua kanal berperan agen dan satu kanal iklan penjual berperan prinsipal.

Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, dan BP-SKEMA §1–§3.

Dokumen ini menjelaskan cara templat **dimaksudkan** menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test lain; nomor bertanda † **disesuaikan** untuk paket ini, jadi jangan menyalin hitungan paket lain. Bagian B sampai E khusus kedua engine: K-10 sampai K-37 untuk E12, K-201 sampai K-237 untuk E1, dan K-240 sampai K-243 (bagian E.3) untuk aliran antar-engine.

Cara membaca baris Input: tulisan "A (mengisi B)" berarti nilai diisi di baris lapis khusus A dan menjadi nilai baris engine B; jangan mengisi B. Baris engine yang ditulis sendirian diisi langsung. Tulisan "kosong" berarti tidak diisi di masukan ini.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan volume:
- E1: unit barang; unit jasa untuk jasa pemenuhan;
- E12: pesanan di kanal marketplace; satuan tayang di kanal iklan penjual;
- jam untuk jam alat, jam orang, dan jam layanan.

Unit, titik antar, trip, dan stok boleh pecahan. Tidak ada pembulatan di langkah antara: hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Semua harga jual, harga beli, nilai pesanan, dan tarif adalah harga **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03† Nilai bulan berikut di bulan terakhir.** Dua hitungan memakai arus bulan berikutnya: target stok ritel (K-215) dan saldo iklan prabayar (K-26); target stok blok (K-28) juga, tetapi bernilai nol di sini. Untuk Maret 2027, "bulan berikut" diganti nilai Maret sendiri.

**K-04† Kosong berarti nol.** Input yang tidak diisi bernilai nol. Pengecualian: batas upah BPJS yang kosong berarti tanpa batas (K-55), dan sisa masa saldo pembuka biaya dibayar di muka yang kosong berarti sama dengan masa manfaat (K-65). Blok yang seluruh inputnya kosong tidak menghasilkan angka (netral). Periode `*` berarti semua bulan.

**K-05† Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur. Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan (mis. Minggu).
Input: L1.1.HARI_LIBUR, L1.1.PERIODE.

**K-06† Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians biaya gudang E1 (K-236) dan semua pembanding aktual bernilai nol pada bulan BP. E12 tidak punya varians.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah yang diisi di Januari sudah berlaku penuh di Januari. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi:
  - lapis umum: beban umum dasar (K-45) dan promosi dasar (K-42);
  - E1: pool gudang tunai dan tarif pool (K-231, K-232), harga BBM dan perawatan armada per km (K-207), dan biaya langsung jasa pemenuhan (K-205);
  - E12: pool tunai dan tarif pool (K-32, K-32a), biaya penayangan iklan per komponen, dan biaya pihak ketiga per pesanan (K-29).
- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam harian, dan tarif borongan (K-52).
- Tidak diindeks (nilai nominal bulan itu):
  - E1: harga jual, harga beli rupiah dan USD, ongkos masuk, biaya penanganan masuk, biaya trip lain, tarif jasa angkut, tarif jasa pemenuhan, insentif dan kompensasi pemasok per unit, beban penjualan khusus;
  - E12: nilai pesanan, harga iklan, biaya layanan per pesanan, semua persen, beban penjualan khusus;
  - lapis umum: listing, sewa, angsuran, dan pos lain yang diisi per bulan.

Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Di masukan ini semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke:
- SKEN_VOL: volume jual E1 (K-201) dan unit terjual E12 (K-11); **tidak** mengenai volume jasa pemenuhan;
- SKEN_HARGA: harga jual E1, tarif jasa pemenuhan (K-205), dan nilai transaksi per unit E12;
- SKEN_BAHAN: harga beli barang E1 dari pemasok (rupiah dan USD termasuk bea, tidak termasuk ongkos masuk dan penanganan) dan biaya penayangan iklan E12 (K-29);
- SKEN_ENERGI: BBM armada dan pool listrik gudang E1 (bagian dasar dan bagian bertarif);
- SKEN_UPAH: dasar upah bulanan, tarif jam harian, dan tarif borongan.

Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Harga beli barang `elektronik dan rumah tangga` di E1 diisi dalam USD dan dikonversi dengan kurs **bulan itu** (K-216). Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas diisi; di masukan ini semuanya kosong, jadi selisih kurs nol walaupun kurs berubah.
Input: L1.1.KURS, L3.OPS70.HARGA_USD_E1 (mengisi L2.E1.HARGA_USD), L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

## B. Kanal, volume, dan pendapatan

Paket memakai dua engine dalam satu entitas dan lima kanal:

| Kanal | Pemilik | Peran |
|---|---|---|
| `penjualan langsung situs dan aplikasi` | E1 | penjualan barang sendiri |
| `penjualan langsung siaran langsung dan homeshop` | E1 | penjualan barang sendiri |
| `marketplace barang konsumen` | E12 | AGEN, pelanggan menurut kontrak MERCHANT |
| `marketplace elektronik dan rumah tangga` | E12 | AGEN, pelanggan menurut kontrak MERCHANT |
| `iklan penjual` | E12 | PRINSIPAL, pelanggan menurut kontrak MERCHANT |

Kalimat "per kanal" di bagian suatu engine hanya berlaku untuk kanal milik engine itu. Lapis umum memakai kelima kanal sekaligus (K-240).

### B.1 Engine ritel (E1)

**K-201 Volume jual dan pendapatan kotor.** Per produk `p` × kanal `c`; diakui pada bulan barang terjual.
- Volume jual = pesanan pelanggan × tingkat pemenuhan × (1 + skenario volume). Inilah "unit terjual" atau "unit terkirim", **sebelum** retur. Pesanan yang tidak terpenuhi hilang, tidak ditunda ke bulan berikut.
- Harga jual = harga daftar × (1 + skenario harga).
- Pendapatan kotor = volume jual × harga jual.
- Unit terjual per produk = jumlah volume jual atas kedua kanal. Unit terkirim per kanal = jumlah volume jual atas ketiga produk.

Input: L3.OPS70.VOL_PESAN_E1 (mengisi L2.E1.VOL_PESAN), L3.OPS70.PEMENUHAN_E1 (mengisi L2.E1.PEMENUHAN), L3.OPS70.HARGA_E1 (mengisi L2.E1.HARGA).

**K-202 Potongan dan promo.** Per produk × kanal:
- Potongan (diskon dan markdown) = pendapatan kotor × persen diskon.
- Promo (voucher dan subsidi ongkir ditanggung platform) = (pendapatan kotor − potongan) × persen promo.

Keduanya mengurangi pendapatan, dasar piutang, dan dasar PPN.
Input: L3.OPS70.DISKON_PCT_E1 (mengisi L2.E1.DISKON_PCT), L3.OPS70.PROMO_PCT_E1 (mengisi L2.E1.PROMO_PCT).

**K-203 Retur penjualan.**
- Nilai retur per produk × kanal = (pendapatan kotor − potongan − promo) × persen retur, diakui pada bulan penjualan. Mengurangi pendapatan, dasar piutang, dan dasar PPN.
- Unit retur per produk = jumlah atas kanal dari (volume jual kanal × persen retur kanal).
- Unit retur layak jual = unit retur × porsi layak jual kembali; unit ini **kembali ke stok** (K-215). Unit retur rusak = unit retur − unit retur layak; nilainya dibebankan (K-218).

Input: L3.OPS70.RETUR_PCT_E1 (mengisi L2.E1.RETUR_PCT), L3.OPS70.LAYAK_PCT_E1 (mengisi L2.E1.LAYAK_PCT).

**K-204 Pendapatan neto ritel.** Per produk × kanal = pendapatan kotor − potongan − promo − retur. Pendapatan neto per kanal (jumlah atas produk) adalah dasar piutang (K-90), dasar PPN keluaran (K-80), dasar biaya saluran (K-206), dan dasar komisi lapis umum (K-41).

**K-205 Jasa pemenuhan untuk penjual (jasa pendukung).** Satu lini jasa `v`:
- Pendapatan jasa = volume jasa × tarif per unit jasa × (1 + skenario harga). Tidak diindeks.
- Beban pokok jasa = volume jasa × biaya langsung per unit jasa × **indeks inflasi**.

Pendapatan jasa masuk pendapatan bersih (K-243) dan dikenai PPN keluaran penuh (K-80). Ia dianggap diterima **tunai** bulan itu: tidak menimbulkan piutang, komisi, atau biaya saluran. Beban pokok jasa masuk beban pokok (K-237) dan dibayar tunai: tanpa PPN masukan, utang, atau akrual.
Input: L2.E1.VOL_JASA, L2.E1.TARIF_JASA, L2.E1.BIAYA_JASA_UNIT.

**K-206 Biaya saluran, garansi, dan beban penjualan khusus E1.**
- Biaya saluran per kanal (gerbang pembayaran) = pendapatan neto kanal (K-204) × persen biaya saluran.
- Beban garansi per produk = pendapatan neto produk itu (jumlah kedua kanal) × persen garansi. Di masukan hanya `elektronik dan rumah tangga`. Tidak ada saldo provisi garansi.
- Beban penjualan khusus = nominal per kanal per bulan, tidak diindeks. Di masukan hanya `penjualan langsung siaran langsung dan homeshop`.

Ketiganya disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tetapi tidak masuk akrual (K-66).
Input: L3.OPS70.KOMISI_SALURAN_PCT_E1 (mengisi L2.E1.KOMISI_SALURAN_PCT), L2.E1.GARANSI_PCT, L2.E1.BEBAN_JUAL_LAIN.

**K-207 Biaya pengiriman E1.** Per kanal, tanpa pembulatan (trip boleh pecahan):
1. Titik antar = unit terkirim kanal ÷ unit per titik antar.
2. Trip armada sendiri = yang **lebih besar** dari dua hitungan: (titik antar × porsi armada sendiri ÷ titik antar per trip) dan (unit terkirim × porsi armada sendiri ÷ kapasitas muat per trip).
3. Jarak tempuh = trip × km per trip.
4. BBM = jarak tempuh × liter per km × harga BBM × indeks inflasi × (1 + skenario energi).
5. Perawatan armada = jarak tempuh × perawatan per km × indeks inflasi.
6. Biaya trip lain (tol, parkir, retribusi) = trip × biaya per trip. Tidak diindeks.
7. Jasa angkut kurir = unit terkirim × (1 − porsi armada sendiri) × tarif jasa angkut. Tarif dikalikan **per unit barang**, bukan per paket atau per titik antar. Tidak diindeks.
8. Biaya pengiriman kanal = BBM + perawatan + biaya trip lain + jasa angkut.

Kanal situs dan aplikasi tidak memakai armada sendiri (porsinya kosong), jadi trip, BBM, perawatan, dan biaya trip lainnya nol dan seluruh unitnya memakai kurir. Biaya pengiriman disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tidak masuk akrual.
Input: L3.OPS70.UKURAN_DROP_E1 (mengisi L2.E1.UKURAN_DROP), L3.OPS70.PORSI_SENDIRI_E1 (mengisi L2.E1.PORSI_SENDIRI), L3.OPS70.DROP_TRIP_E1 (mengisi L2.E1.DROP_TRIP), L3.OPS70.KAP_MUAT_E1 (mengisi L2.E1.KAP_MUAT), L3.OPS70.KM_TRIP_E1 (mengisi L2.E1.KM_TRIP), L3.OPS70.LITER_KM_E1 (mengisi L2.E1.LITER_KM), L3.OPS70.HARGA_BBM_E1 (mengisi L2.E1.HARGA_BBM), L3.OPS70.PERAWATAN_KM_E1 (mengisi L2.E1.PERAWATAN_KM), L3.OPS70.TOL_TRIP_E1 (mengisi L2.E1.TOL_TRIP), L3.OPS70.TARIF_ANGKUT_E1 (mengisi L2.E1.TARIF_ANGKUT).

**K-208 Blok E1 yang tidak hidup.** Porsi penjualan ke engine lain, biaya proses yang dikapitalisasi, dan susut penanganan sebelum masuk stok kosong di masukan ini, sehingga nilainya nol.
Input (kosong): L2.E1.PORSI_INTERNAL, L2.E1.BIAYA_PROSES_UNIT, L2.E1.SUSUT_PROSES_PCT.

### B.2 Engine marketplace (E12)

Satuan jual E12 disebut **unit terjual**: pesanan selesai di kedua kanal marketplace, satuan tayang di kanal iklan penjual. NTB berarti nilai transaksi bruto (K-11). "Hanya kanal AGEN" berarti nol di kanal PRINSIPAL walaupun isiannya diisi, dan sebaliknya.

**K-10 Peran dan pelanggan menurut kontrak.** Per kanal:
- Peran AGEN: pendapatan hanya komisi, insentif volume dari pemasok, dan biaya layanan (K-12). Nilai transaksi bukan pendapatan; uang pembeli menjadi dana titipan (K-22).
- Peran PRINSIPAL: pendapatan bruto penjualan (K-13), dan biaya langsungnya ditanggung sendiri (K-29).
- Pelanggan PENGGUNA: promo dan poin kepada pembeli boleh mengurangi pendapatan, insentif kepada penjual tidak.
- Pelanggan MERCHANT: insentif kepada penjual boleh mengurangi pendapatan, promo dan poin kepada pembeli tidak (K-15a). Ketiga kanal di masukan ini MERCHANT.

Peran dan pelanggan tetap sepanjang horizon.
Input: L3.OPS70.PERAN_E12 (mengisi L2.E12.PERAN), L3.OPS70.PELANGGAN_KONTRAK_E12 (mengisi L2.E12.PELANGGAN_KONTRAK).

**K-11 Unit terjual dan nilai transaksi bruto.** Per kanal:
- Unit terjual setelah skenario = unit terjual × (1 + skenario volume). Tidak dibatasi kapasitas dan tidak dikurangi pembatalan.
- Nilai transaksi per unit setelah skenario = nilai per unit × (1 + skenario harga); nilai pesanan rata-rata di marketplace, tarif per satuan tayang di iklan. Tidak diindeks.
- NTB = unit terjual × nilai transaksi per unit. NTB adalah ukuran skala, bukan pendapatan.
- NTB agen = NTB di kanal AGEN, nol di kanal lain. NTB prinsipal = NTB di kanal PRINSIPAL, nol di kanal lain. Begitu juga unit terjual agen dan unit terjual prinsipal.

Input: L3.OPS70.VOL_JUAL_E12 (mengisi L2.E12.VOL_JUAL), L3.OPS70.HARGA_E12 (mengisi L2.E12.HARGA).

**K-12 Pendapatan peran agen.** Hanya kanal AGEN, per kanal:
- Komisi = NTB agen × tingkat komisi. Dasarnya NTB **sebelum** refund.
- Insentif volume dari pemasok = NTB agen × persen insentif volume (kosong).
- Biaya layanan = unit terjual agen × biaya layanan per pesanan. Tidak diindeks, tidak terkena skenario harga, dan tidak dikurangi saat pesanan dibatalkan.

Komisi neto = komisi + insentif volume − komisi batal (K-14). Angka ini dipakai di K-22, K-23, dan K-80.
Input: L3.OPS70.TAKE_RATE_E12 (mengisi L2.E12.TAKE_RATE), L2.E12.INSENTIF_PCT, L3.OPS70.LAYANAN_UNIT_E12 (mengisi L2.E12.LAYANAN_UNIT).

**K-13 Pendapatan peran prinsipal (iklan penjual).** Hanya kanal PRINSIPAL: penjualan bruto = NTB prinsipal, sebelum refund, promo, dan insentif. Diakui pada bulan iklan ditayangkan; saldo iklan prabayar (K-26) tidak menunda atau menambah pengakuan.

**K-14 Pembatalan dan refund.** Per kanal:
- Nilai refund = NTB × tingkat pembatalan (semua kanal).
- Refund agen = nilai refund di kanal AGEN. Refund agen **tidak** mengurangi pendapatan. Yang mengurangi pendapatan hanya komisi batal = refund agen × tingkat komisi × porsi komisi yang dibalik.
- Refund prinsipal = nilai refund di kanal PRINSIPAL. Seluruhnya mengurangi pendapatan.

Refund agen mengalir lewat piutang refund dan dana titipan (K-21, K-22), dan mengurangi nilai ditagih (K-20) serta utang kepada penjual (K-23).
Input: L3.OPS70.REFUND_PCT_E12 (mengisi L2.E12.REFUND_PCT), L3.OPS70.PORSI_KOMISI_BALIK_E12 (mengisi L2.E12.PORSI_KOMISI_BALIK).

**K-15 Poin loyalitas.** Per kanal:
- Poin diterbitkan = NTB × persen poin diterbitkan.
- Poin ditebus = saldo liabilitas poin **akhir bulan lalu** × persen ditebus.
- Poin kedaluwarsa = saldo liabilitas poin akhir bulan lalu × persen kedaluwarsa.
- Liabilitas poin akhir = saldo bulan lalu + poin diterbitkan − poin ditebus − poin kedaluwarsa.
- Pendapatan poin kedaluwarsa = poin kedaluwarsa bulan itu, masuk pendapatan kanal itu (K-15a butir 5).

Poin ditebus mengurangi liabilitas melawan kas, tanpa lewat laba rugi dan tanpa PPN. Kanal iklan tidak menerbitkan poin.
Input: L3.OPS70.POIN_PCT_E12 (mengisi L2.E12.POIN_PCT), L3.OPS70.TEBUS_POIN_PCT_E12 (mengisi L2.E12.TEBUS_POIN_PCT), L3.OPS70.HANGUS_POIN_PCT_E12 (mengisi L2.E12.HANGUS_POIN_PCT).
Saldo awal: L2.E12.LIAB_POIN per kanal.

**K-15a Promo, insentif penjual, pengurang pendapatan, dan beban promo.** Per kanal, berurutan:
1. Promo kepada pembeli (voucher) = NTB × persen promo.
2. Insentif kepada penjual = NTB × persen insentif mitra.
3. Imbalan kepada pembeli = promo (butir 1) + poin diterbitkan (K-15).
4. Imbalan kepada pelanggan menurut kontrak = butir 3 di kanal PENGGUNA, butir 2 di kanal MERCHANT.
5. Pendapatan sebelum imbalan = komisi + insentif volume + biaya layanan (K-12) + penjualan prinsipal (K-13) + pendapatan poin kedaluwarsa (K-15) − komisi batal − refund prinsipal (K-14).
6. Pengurang pendapatan = yang **lebih kecil** antara butir 4 dan butir 5 (butir 5 negatif dianggap nol).
7. Beban promo = butir 3 + butir 2 − butir 6.

Di masukan ini semua kanal MERCHANT dan batas butir 6 tidak pernah mengikat, jadi pengurang pendapatan = insentif penjual, dan beban promo = voucher pembeli + poin diterbitkan. Beban promo disajikan di beban penjualan (K-44). Ia **tidak** masuk dasar PPN masukan, utang lain-lain, atau akrual. Voucher dan insentif dibayar tunai bulan itu; poin menambah liabilitas poin.
Input: L3.OPS70.PROMO_PCT_E12 (mengisi L2.E12.PROMO_PCT), L3.OPS70.INSENTIF_MITRA_PCT_E12 (mengisi L2.E12.INSENTIF_MITRA_PCT).

**K-16 Pendapatan neto E12.** Pendapatan neto per kanal = pendapatan sebelum imbalan − pengurang pendapatan (K-15a butir 5 dan 6). Angka ini adalah dasar komisi lapis umum (K-41) dan dasar penjualan internal (K-242). Ia **bukan** dasar piutang (K-90, memakai tagihan kredit K-20) dan **bukan** dasar PPN keluaran (K-80).

**K-17 Kuota blok.** Kuota maksimum kanal iklan hanya dipakai untuk cek (memo): ia tidak membatasi unit atau pendapatan.
Input: L2.E12.KUOTA_MAKS.

**K-18 Beban penjualan khusus E12.** Nominal per kanal per bulan, tidak diindeks. Di masukan hanya `marketplace barang konsumen`. Disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tidak masuk akrual.
Input: L2.E12.BEBAN_JUAL_LAIN.

---

## C. Dana pelanggan, tagihan, dan kapasitas

### C.1 Engine marketplace (E12): dana penjual, tagihan, dan kewajiban

Bagian ini tidak mengubah laba; ia membentuk saldo neraca. "Porsi kredit" di kanal marketplace adalah bagian pembayaran lunas yang masih dalam penyelesaian mitra pembayaran, dan di kanal iklan bagian yang ditagih kemudian. Sisanya (1 − porsi kredit) diterima tunai. Semua saldo yang dihitung dari hari memakai hari kalender **bulan itu**.

**K-20 Nilai ditagih, tagihan kredit, dan penerimaan tunai.** Per kanal, kedua peran:
- Nilai ditagih = NTB − nilai refund (K-14) + biaya layanan (K-12).
- Tagihan kredit = nilai ditagih × porsi kredit, tanpa PPN dan sebelum eliminasi internal (K-242). Di kanal AGEN isinya **nilai transaksi penuh**, bukan komisi.
- PPN di dalam tagihan kredit = dasar PPN keluaran kanal itu (K-80, sudah sesudah eliminasi internal) × porsi kredit × porsi kena PPN × tarif PPN. Di kanal AGEN dasarnya hanya komisi neto dan biaya layanan, bukan nilai transaksi.
- Penerimaan tunai dari pelanggan = (NTB + biaya layanan) × (1 − porsi kredit). Penerimaan ini **tidak** dikurangi refund dan hanya dipakai sebagai dasar biaya pembayaran (K-29a).

Tagihan kredit sesudah eliminasi internal ditambah PPN di dalam tagihan kredit adalah nilai yang menjadi dasar piutang (K-90).
Input: L3.OPS70.PORSI_KREDIT_E12 (mengisi L2.E12.PORSI_KREDIT), L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-21 Refund dibayar dan piutang refund.** Hanya kanal AGEN, per kanal:
- Refund dibayar kepada pembeli = refund agen (K-14) × (1 − porsi kredit).
- Saldo piutang refund dari penjual = refund dibayar bulan itu × hari menunggu kredit refund ÷ hari kalender. Dihitung ulang tiap bulan.
- Refund dikonfirmasi = piutang refund akhir bulan lalu + refund dibayar bulan itu − piutang refund akhir bulan itu.

Piutang refund adalah aset operasi lain engine (K-95).
Input: L3.OPS70.HARI_REFUND_E12 (mengisi L2.E12.HARI_REFUND).
Saldo awal: L2.E12.PIUT_REFUND per kanal.

**K-22 Dana titipan (dana penjual belum dicairkan).** Hanya kanal AGEN, per kanal, berurutan:
1. Dana pembeli diterima = NTB agen × (1 − porsi kredit).
2. Komisi dipotong dari dana titipan = komisi neto (K-12) × (1 − porsi kredit).
3. Target saldo akhir = (dana diterima − komisi dipotong) × hari dana tertahan ÷ hari kalender.
4. Pencairan ke penjual = saldo dana titipan akhir bulan lalu + dana diterima − refund dikonfirmasi (K-21) − komisi dipotong − target saldo akhir, **minimal nol**.
5. Saldo dana titipan akhir = saldo bulan lalu + dana diterima − pencairan − refund dikonfirmasi − komisi dipotong. Bila pencairan tidak terpotong batas nol, saldo akhir sama dengan target butir 3.

Biaya layanan tidak masuk dana titipan. Dana titipan adalah liabilitas operasi lain engine (K-96).
Input: L3.OPS70.HARI_TITIP_E12 (mengisi L2.E12.HARI_TITIP).
Saldo awal: L2.E12.DANA_TITIPAN per kanal.

**K-23 Utang kepada penjual atas penjualan kredit.** Hanya kanal AGEN, per kanal:
- Kewajiban baru = (NTB agen − refund agen − komisi neto) × porsi kredit.
- Pembayaran dari kas operasi = utang akhir bulan lalu + kewajiban baru − kewajiban baru × hari utang ÷ hari kalender, **minimal nol**.
- Saldo akhir = saldo bulan lalu + kewajiban baru − pembayaran. Bila tidak terpotong batas nol, saldo akhir = kewajiban baru × hari utang ÷ hari kalender.

Liabilitas operasi lain engine (K-96).
Input: L3.OPS70.HARI_UTANG_PEMASOK_E12 (mengisi L2.E12.HARI_UTANG_PEMASOK).
Saldo awal: L2.E12.UTANG_PEMASOK per kanal.

**K-24 Kas dibatasi di rekening penampung.** Per kanal:
- Saldo akhir = saldo akhir bulan lalu + porsi penampung × (dana diterima − pencairan ke penjual − komisi dipotong (K-22) − refund dibayar (K-21) + setoran dana titipan jangka panjang − pemakaiannya (K-25)).
- Porsi penampung = 1 di kedua kanal marketplace dan kosong di kanal iklan.
- Yang mengurangi kas dibatasi adalah refund **dibayar**, bukan refund dikonfirmasi.

Kas dibatasi adalah aset tersendiri di jumlah aset (K-102): bukan kas dan setara kas, dan bukan aset modal kerja. Kenaikannya mengurangi arus kas operasi (K-103). Saldo dompet (K-27) tidak masuk di sini.
Input: L3.OPS70.PORSI_PENAMPUNG_E12 (mengisi L2.E12.PORSI_PENAMPUNG).
Saldo awal: L2.E12.KAS_DIBATASI_E per kanal.

**K-25 Dana titipan jangka panjang (tidak hidup).** Dana dipakai = yang lebih kecil antara (saldo bulan lalu + setoran) dan (NTB prinsipal × porsi harga dibayar dari dana itu); saldo akhir = saldo bulan lalu + setoran − dipakai. Seluruhnya nol.
Input (kosong): L2.E12.SETORAN_JAMAAH, L2.E12.PORSI_JAMAAH.
Saldo awal: L2.E12.DANA_JAMAAH (nol).

**K-26 Saldo iklan prabayar penjual.** Hanya kanal PRINSIPAL, dan hanya bagian yang **tidak dijual kredit**; bagian kredit ditagih kemudian dan menjadi piutang (K-20, K-90). Dua langkah:
1. NTB prinsipal yang tidak dijual kredit, bulan itu = NTB prinsipal (K-11, sebelum refund, promo, dan insentif) × (1 − porsi kredit kanal bulan itu). Kanal AGEN nol.
2. Saldo akhir bulan = angka langkah 1 untuk **bulan berikut** (K-03; di Maret angka Maret sendiri) × hari cakupan saldo ÷ hari kalender **bulan itu**.

Januari: 850 juta × (1 − 30%) = 595 juta; 595 juta × 15 ÷ 31 = 287.903.225,81. Dihitung ulang tiap bulan, tanpa PPN, dan **tidak** dikurangi porsi penjualan internal.

**Saldo pembuka** (480 juta) masih disusun menurut cara lama, yaitu atas seluruh NTB prinsipal tanpa dikurangi porsi kredit. Pakai apa adanya; jangan dikoreksi. Penurunan saldo di Januari, dari saldo pembuka ke saldo langkah 2, seluruhnya mengurangi arus kas operasi dan kas Januari. Jadi kas Januari memuat penyesuaian **sekali** akibat perbedaan cara itu, bukan hanya gerak usaha bulan itu. Arahnya berlawanan dengan penyesuaian piutang pembuka di K-90. Februari dan Maret tidak memuat penyesuaian. Laba tidak terpengaruh.

Liabilitas operasi lain engine (K-96); berbeda dari uang muka pelanggan lapis umum (K-93).
Input: L3.OPS70.HARI_MUKA_E12 (mengisi L2.E12.HARI_MUKA), L3.OPS70.PORSI_KREDIT_E12 (mengisi L2.E12.PORSI_KREDIT).
Saldo awal: L2.E12.UM_PELANGGAN per kanal.

**K-27 Saldo dompet pembeli.** Per kanal = NTB × porsi transaksi dibayar lewat dompet × hari saldo mengendap ÷ hari kalender. Dihitung ulang tiap bulan. Liabilitas operasi lain engine (K-96).
Input: L3.OPS70.DOMPET_PCT_E12 (mengisi L2.E12.DOMPET_PCT), L3.OPS70.HARI_DOMPET_E12 (mengisi L2.E12.HARI_DOMPET).
Saldo awal: L2.E12.LIAB_DOMPET per kanal.

**K-27a Pajak dipungut dari penjual.** Per kanal:
- Pungutan dipungut = NTB × persen pungutan. Bukan pendapatan dan tanpa PPN.
- Setoran = utang pungutan akhir bulan lalu + pungutan dipungut − pungutan dipungut × hari ditahan ÷ hari kalender, **minimal nol**.
- Utang pungutan akhir = saldo bulan lalu + pungutan dipungut − setoran.

Liabilitas operasi lain engine (K-96).
Input: L3.OPS70.PUNGUTAN_PCT_E12 (mengisi L2.E12.PUNGUTAN_PCT), L3.OPS70.HARI_SETOR_PUNGUTAN_E12 (mengisi L2.E12.HARI_SETOR_PUNGUTAN).
Saldo awal: L2.E12.UTANG_PUNGUTAN per kanal.

### C.2 Engine ritel (E1): kapasitas dan kegiatan gudang

**K-210 Jam tersedia dan kapasitas aktivitas.** Per aktivitas `s`:
- Jam lini tersedia = hari kerja (K-05) × shift per hari × jam efektif per shift × jumlah lini × (1 − persen henti).
- Kapasitas unit per bulan = jam lini tersedia × kapasitas unit per jam per lini.

Input: L3.OPS70.SHIFT_E1 (mengisi L2.E1.SHIFT), L3.OPS70.JAM_SHIFT_E1 (mengisi L2.E1.JAM_SHIFT), L3.OPS70.LINI_E1 (mengisi L2.E1.LINI), L3.OPS70.HENTI_PCT_E1 (mengisi L2.E1.HENTI_PCT), L3.OPS70.KAP_JAM_E1 (mengisi L2.E1.KAP_JAM).

**K-211 Unit yang ditangani.** Per produk × aktivitas = unit dibeli bulan itu (K-215, **sebelum** dikurangi selisih terima) × porsi arus masuk aktivitas + unit terjual produk (sebelum retur) × porsi arus keluar + unit retur produk (layak dan rusak) × porsi arus retur. Porsi yang kosong berarti aktivitas itu tidak menangani arus tersebut.
Input: L3.OPS70.BOBOT_MASUK_E1 (mengisi L2.E1.BOBOT_MASUK), L3.OPS70.BOBOT_KELUAR_E1 (mengisi L2.E1.BOBOT_KELUAR), L3.OPS70.BOBOT_RETUR_E1 (mengisi L2.E1.BOBOT_RETUR).

**K-212 Jam alat, jam orang, dan utilisasi.**
- Jam alat per aktivitas = jumlah atas produk dari (unit ditangani × jam alat per unit). Jam orang per aktivitas dihitung sama dengan jam orang per unit.
- Jam alat per produk dan jam orang per produk = jumlah yang sama atas semua aktivitas.
- Kebutuhan operator aktivitas = operator per lini × jumlah lini × shift. Jam orang tersedia = kebutuhan operator × jam efektif per shift × hari kerja (tanpa faktor henti).
- Utilisasi aktivitas = yang **terbesar** dari tiga rasio: jam alat ÷ jam lini tersedia; jumlah unit ditangani ÷ kapasitas unit; jam orang ÷ jam orang tersedia. Boleh di atas 1.
- Utilisasi penentu = utilisasi tertinggi di antara kelima aktivitas.

Jumlah pekerja harian E1 hanya dipakai cek kecukupan operator (memo); ia **tidak** menentukan upah (K-52).
Input: L3.OPS70.JAM_MESIN_UNIT_E1 (mengisi L2.E1.JAM_MESIN_UNIT), L3.OPS70.JAM_ORANG_UNIT_E1 (mengisi L2.E1.JAM_ORANG_UNIT), L3.OPS70.ORANG_PER_LINI_E1 (mengisi L2.E1.ORANG_PER_LINI), L2.E1.HC_HARIAN.

**K-213 Ruang simpan.** Ruang terpakai per produk = stok **akhir** bulan itu dalam unit (K-215) × ruang per unit. Utilisasi ruang = jumlah ruang terpakai ÷ kapasitas ruang simpan.
Input: L3.OPS70.RUANG_UNIT_E1 (mengisi L2.E1.RUANG_UNIT), L3.OPS70.KAP_RUANG_E1 (mengisi L2.E1.KAP_RUANG).

---

## D. Persediaan dan biaya langsung

### D.1 Engine ritel (E1): pembelian dan persediaan barang dagang

**K-214 Susut dan penghapusan (unit).** Unit susut = stok unit **akhir bulan lalu** × persen susut dan selisih opname. Unit dihapus = stok unit akhir bulan lalu × persen penghapusan.
Input: L3.OPS70.SUSUT_PCT_E1 (mengisi L2.E1.SUSUT_PCT), L3.OPS70.HAPUS_PCT_E1 (mengisi L2.E1.HAPUS_PCT).

**K-215 Rencana pembelian dan stok unit.** Per produk, berurutan:
1. Target stok akhir = unit terjual produk **bulan berikut** (K-03) × (hari waktu tunggu + hari siklus pesan + hari pengaman) ÷ hari kalender **bulan itu**.
2. Kebutuhan unit layak = unit terjual − unit retur layak (K-203) + unit dihapus + unit susut + target stok akhir − stok akhir bulan lalu, **minimal nol**.
3. Faktor terima = 1 − persen kurang atau rusak saat terima.
4. Unit dibeli = kebutuhan unit layak ÷ faktor terima. Tidak dibulatkan.
5. Unit layak masuk stok = unit dibeli × faktor terima. Unit diklaim saat terima = unit dibeli × persen kurang atau rusak saat terima.
6. Stok akhir = stok bulan lalu + unit layak masuk stok − unit terjual + unit retur layak − unit susut − unit dihapus.

Input: L3.OPS70.LEAD_TIME_E1 (mengisi L2.E1.LEAD_TIME), L3.OPS70.SIKLUS_PESAN_E1 (mengisi L2.E1.SIKLUS_PESAN), L3.OPS70.PENGAMAN_E1 (mengisi L2.E1.PENGAMAN), L3.OPS70.SELISIH_TERIMA_PCT_E1 (mengisi L2.E1.SELISIH_TERIMA_PCT).
Saldo awal: L2.E1.STOK_UNIT per produk.

**K-216 Harga perolehan dan nilai pembelian.** Per produk:
- Harga perolehan per unit dibeli = [harga beli rupiah + harga beli USD × kurs bulan itu × (1 + persen bea masuk)] × (1 + skenario bahan) + ongkos angkut masuk + biaya penanganan masuk. Tidak ada suku yang diindeks inflasi, dan skenario bahan tidak mengenai ongkos masuk dan penanganan.
- Nilai pembelian = unit **dibeli** (bukan unit layak) × harga perolehan per unit.

`barang konsumen cepat laku` dan `fashion dan perlengkapan` dibeli dalam rupiah, `elektronik dan rumah tangga` dalam USD. Nilai pembelian **bruto** ini (sebelum rabat, klaim, dan kompensasi) dipakai PPN masukan (K-81) dan utang usaha (K-91).
Input: L3.OPS70.HARGA_LOKAL_E1 (mengisi L2.E1.HARGA_LOKAL), L3.OPS70.HARGA_USD_E1 (mengisi L2.E1.HARGA_USD), L3.OPS70.BEA_PCT_E1 (mengisi L2.E1.BEA_PCT), L3.OPS70.ONGKOS_MASUK_E1 (mengisi L2.E1.ONGKOS_MASUK), L3.OPS70.BIAYA_MASUK_UNIT_E1 (mengisi L2.E1.BIAYA_MASUK_UNIT), L1.1.KURS.

**K-217 Pengurang nilai persediaan dari pemasok.** Per produk, bulan itu juga:
- Rabat pembelian = nilai pembelian × jumlah atas pemasok dari (porsi pembelian dari pemasok × persen rabat pemasok).
- Klaim saat terima = unit diklaim saat terima (K-215) × harga perolehan per unit **tanpa** biaya proses sendiri. Biaya proses tidak ditagihkan ke pemasok; di masukan ini biaya proses kosong (K-208), jadi harganya sama dengan harga perolehan K-216.
- Kompensasi penurunan harga = stok unit **akhir bulan lalu** × kompensasi per unit stok. Di masukan hanya elektronik di Maret.

Input: L3.OPS70.PORSI_PRINSIPAL_E1 (mengisi L2.E1.PORSI_PRINSIPAL), L3.OPS70.RABAT_BELI_PCT_E1 (mengisi L2.E1.RABAT_BELI_PCT), L2.E1.PP_UNIT.

**K-218 Persediaan: rata-rata tertimbang bulanan.** Per produk:
- Biaya rata-rata per unit = (saldo Rp akhir bulan lalu + nilai pembelian − klaim saat terima − rabat − kompensasi penurunan harga) ÷ (stok unit akhir bulan lalu + unit layak masuk stok).
- Beban pokok barang terjual = (unit terjual − unit retur, **seluruh** retur) × biaya rata-rata.
- Beban barang rusak dari retur = unit retur rusak × biaya rata-rata.
- Beban susut = unit susut × biaya rata-rata. Penghapusan persediaan = unit dihapus × biaya rata-rata.
- Saldo akhir Rp = saldo bulan lalu + nilai pembelian − klaim saat terima − rabat − kompensasi − beban pokok barang terjual − beban barang rusak − beban susut − penghapusan.

Biaya gudang (K-230 sampai K-235) **tidak** dikapitalisasi ke persediaan.
Saldo awal: L2.E1.SALDO_DAGANG dan L2.E1.STOK_UNIT per produk.

**K-219 Penyisihan penurunan nilai persediaan.** Saldo penyisihan per produk = saldo persediaan Rp akhir bulan itu (K-218) × porsi nilai stok usang × persen selisih biaya terhadap nilai realisasi bersih. Beban penurunan nilai = jumlah saldo penyisihan akhir bulan itu − jumlah saldo akhir bulan lalu (negatif = pemulihan, terjadi di Januari dan Maret). Beban ini masuk beban pokok (K-237) dan nonkas.
Input: L3.OPS70.USANG_PCT_E1 (mengisi L2.E1.USANG_PCT), L3.OPS70.NRV_POTONG_PCT_E1 (mengisi L2.E1.NRV_POTONG_PCT).
Saldo awal: L2.E1.PENYISIHAN_SALDO per produk.

**K-220 Insentif pemasok dan klaim barang rusak.** Per produk:
- Insentif = unit terjual (sebelum retur) × insentif per unit. Tidak diindeks.
- Klaim barang rusak = beban barang rusak dari retur (K-218) × porsi yang dapat diklaim.

Keduanya mengurangi beban pokok (K-237), bukan persediaan.
Input: L2.E1.INSENTIF_UNIT, L3.OPS70.KLAIM_RUSAK_PCT_E1 (mengisi L2.E1.KLAIM_RUSAK_PCT).

**K-221 Klaim per pemasok, klaim ditolak, piutang pemasok, dan uang muka.** Per pemasok `r`:
- Klaim dan rabat terhitung = jumlah atas produk dari [(klaim saat terima + klaim barang rusak + insentif + kompensasi penurunan harga) × porsi pembelian produk dari pemasok itu] + [jumlah atas produk dari (nilai pembelian × porsi pembelian dari pemasok itu)] × persen rabat pemasok itu.
- Klaim ditolak = klaim terhitung × persen ditolak. Jumlahnya **menambah** beban pokok (K-237).
- Saldo piutang klaim dan rabat = (klaim terhitung − klaim ditolak) bulan itu × hari tagih ÷ hari kalender. Tanpa PPN; sisanya dianggap diterima tunai bulan itu.
- Uang muka kepada pemasok diisi sebagai **saldo akhir bulan**.

Piutang klaim dan uang muka pemasok adalah aset operasi lain engine (K-95).
Input: L3.OPS70.TOLAK_PCT_E1 (mengisi L2.E1.TOLAK_PCT), L3.OPS70.HARI_TAGIH_KLAIM_E1 (mengisi L2.E1.HARI_TAGIH_KLAIM), L3.OPS70.UM_PRINSIPAL_E1 (mengisi L2.E1.UM_PRINSIPAL).
Saldo awal: L2.E1.PIUTANG_PRINSIPAL dan L2.E1.UM_PRINSIPAL per pemasok.

**K-222 Pembiayaan persediaan.** Saldo utang pembiayaan = jumlah atas produk dari (saldo persediaan Rp akhir bulan itu, **sebelum** penyisihan × porsi dibiayai). Bunga bulan itu = saldo pembiayaan **akhir bulan lalu** × suku bunga tahunan ÷ 12, dibayar tunai. Saldo pembiayaan adalah liabilitas operasi lain engine (K-96), jadi perubahannya di arus kas operasi; bunganya masuk beban keuangan (K-100), bukan beban pokok.
Input: L2.E1.PORSI_DIBIAYAI, L2.E1.BUNGA_STOK_PCT.
Saldo awal: L2.E1.SALDO_PEMBIAYAAN.

### D.2 Engine marketplace (E12): blok kuota dan biaya langsung

**K-28 Unit blok kuota.** Per kanal, berurutan:
1. Unit dipakai = unit terjual prinsipal (K-11) × (1 − tingkat pembatalan). Di kanal iklan: satuan tayang yang benar-benar ditayangkan. Di kanal AGEN nol.
2. Unit hangus = stok bulan lalu × porsi hangus.
3. Target stok = unit dipakai bulan berikut × hari stok ÷ hari kalender.
4. Pembelian unit = unit dipakai + unit hangus + target − stok bulan lalu, minimal nol.
5. Stok akhir = stok bulan lalu + pembelian − unit dipakai − unit hangus.

Porsi hangus, hari stok, dan stok pembuka nol di masukan ini, jadi pembelian unit = unit dipakai dan stok selalu nol. Yang berpengaruh ke laporan hanya butir 1 (K-29).
Input (kosong): L2.E12.HANGUS_PCT, L2.E12.HARI_STOK_BLOK.
Saldo awal: L2.E12.STOK_UNIT (nol).

**K-28a Nilai blok dan deposit (bernilai nol).** Nilai pembelian blok = pembelian unit × harga beli blok. Harga belinya kosong, jadi nilai pembelian, harga rata-rata, beban pokok blok, kerugian blok hangus, saldo persediaan blok, dan deposit kepada pemasok semuanya nol. Biaya penayangan iklan dihitung lewat K-29, bukan di sini.
Input (kosong): L2.E12.HARGA_BELI, L2.E12.PORSI_DEPOSIT, L2.E12.DEPOSIT_BAYAR.
Saldo awal: L2.E12.SALDO_BLOK, L2.E12.DEPOSIT (nol).

**K-29 Biaya penayangan iklan dan biaya pihak ketiga.** Per kanal:
- Biaya penayangan iklan = (jumlah biaya per satuan tayang atas kedua komponen `m`) × unit dipakai (K-28 butir 1, jadi **sesudah** pembatalan 1%) × indeks inflasi × (1 + skenario bahan). Nol di kanal AGEN.
- Biaya pihak ketiga = unit terjual (K-11, sebelum pembatalan) × biaya per unit × indeks inflasi. Di masukan hanya `marketplace elektronik dan rumah tangga`.

Keduanya masuk beban pokok (K-37), dasar PPN masukan engine, dan dasar utang biaya langsung (K-29c).
Input: L2.E12.BIAYA_UNIT, L2.E12.PIHAK3_UNIT.

**K-29a Biaya pembayaran, kompensasi, selisih tarif, dan kerugian penipuan.** Per kanal, tidak diindeks:
- Biaya gerbang pembayaran = penerimaan tunai dari pelanggan (K-20) × persen biaya kartu.
- Kompensasi keluhan = NTB × persen kompensasi.
- Selisih tarif pemasok = NTB agen × persen selisih (kosong).
- Kerugian penipuan dan tolak bayar = NTB × persen kerugian.

Keempatnya masuk beban pokok (K-37) dan dibayar tunai bulan itu: tanpa PPN masukan, utang, dan akrual.
Input: L3.OPS70.KARTU_PCT_E12 (mengisi L2.E12.KARTU_PCT), L2.E12.KOMP_PCT, L2.E12.SELISIH_PCT, L3.OPS70.FRAUD_PCT_E12 (mengisi L2.E12.FRAUD_PCT).

**K-29b Kasbon operasional (tidak hidup).** Saldo = biaya penayangan × hari kasbon ÷ hari kalender; hari kasbon kosong, jadi nol.
Input (kosong): L2.E12.HARI_KASBON.
Saldo awal: L2.E12.UM_PEMANDU (nol).

**K-29c Utang biaya langsung dan dasar PPN masukan E12.**
- Saldo utang biaya langsung per kanal = (biaya penayangan + biaya pihak ketiga) bulan itu × (1 + tarif PPN × porsi PPN masukan) × hari utang biaya ÷ hari kalender. Dihitung ulang tiap bulan dan termasuk PPN. Liabilitas operasi lain engine (K-96).
- Dasar PPN masukan E12 = jumlah atas kanal dari (biaya penayangan + biaya pihak ketiga) (K-81).

Biaya ini tidak masuk utang usaha (K-91), utang lain-lain (K-92), atau akrual (K-66).
Input: L2.E12.HARI_UTANG_BIAYA, L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.
Saldo awal: L2.E12.UTANG_BIAYA per kanal.

---

## E. Upah langsung, pool biaya, dan beban pokok

### E.1 Engine ritel (E1)

**K-230 Upah layan langsung per produk.** Biaya SDM kelompok LANGSUNG seluruhnya (K-58: gaji bulanan, upah harian dan borongan kedua engine, THR, bonus, BPJS) × porsi biaya bersama E1 (K-241), dialokasikan ke produk menurut porsi jam orang produk (K-212) terhadap jumlah jam orang ketiga produk. Tidak terkena faktor serap.
Input: L3.OPS70.PORSI_BERSAMA_E1 (mengisi L2.E1.PORSI_BERSAMA).

**K-231 Pool biaya gudang E1.** Sepuluh pool. "Tujuan PABRIK" dan kelompok SDM "pabrik" pada lapis umum di paket ini berarti gudang pemenuhan, armada, dan sarana platform.

| No | Pool | Isi | Sifat | Basis alokasi ke produk |
|---|---|---|---|---|
| 1 | Upah tidak langsung | Biaya SDM TIDAK_LANGSUNG × porsi biaya bersama E1 | SEMI | jam orang |
| 2 | Gaji staf gudang | Biaya SDM STAF_PABRIK × porsi biaya bersama E1 | TETAP | jam orang |
| 3 | Penyusutan | (Penyusutan aset tetap + aset hak guna bertujuan PABRIK) × porsi biaya bersama E1 | TETAP | jam alat |
| 4 | Listrik | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | jam alat |
| 5 | Air dan utilitas | Bagian dasar: dasar × indeks inflasi | SEMI | jam alat |
| 6 | Pemeliharaan alat angkut dan rak | Bagian dasar: dasar × indeks inflasi | SEMI | jam alat |
| 7 | Pemeliharaan bangunan | Dasar × indeks inflasi | TETAP | luas per produk |
| 8 | Keamanan dan kebersihan | Dasar × indeks inflasi | TETAP | luas per produk |
| 9 | Pengendalian mutu, kedaluwarsa, dan opname | Dasar × indeks inflasi | TETAP | unit terjual per produk |
| 10 | Asuransi persediaan dan gudang | Dasar × indeks inflasi | TETAP | luas per produk |

Pool 4 sampai 10 (bagian dasar ditambah bagian mengikuti kegiatan, K-232) adalah **pool tunai E1**: jumlahnya masuk akrual (K-66), dasar PPN masukan (K-81), dan utang lain-lain (K-92). Pool tunai E1 seluruhnya milik E1 dan tidak dikalikan porsi biaya bersama.
Input: L3.OPS70.POOL_LISTRIK_DASAR_E1 (mengisi L2.E1.POOL_LISTRIK_DASAR), L3.OPS70.POOL_AIR_DASAR_E1 (mengisi L2.E1.POOL_AIR_DASAR), L3.OPS70.POOL_PEML_ALAT_DASAR_E1 (mengisi L2.E1.POOL_PEML_ALAT_DASAR), L3.OPS70.POOL_PEML_BANG_DASAR_E1 (mengisi L2.E1.POOL_PEML_BANG_DASAR), L3.OPS70.POOL_KEAMANAN_DASAR_E1 (mengisi L2.E1.POOL_KEAMANAN_DASAR), L3.OPS70.POOL_MUTU_DASAR_E1 (mengisi L2.E1.POOL_MUTU_DASAR), L3.OPS70.POOL_ASURANSI_STOK_DASAR_E1 (mengisi L2.E1.POOL_ASURANSI_STOK_DASAR), L2.E1.LUAS_PRODUK.

**K-232 Bagian pool E1 yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 punya tarif per **jam alat**, pada harga Desember 2026. Bagian mengikuti kegiatan tiap pool = tarif × jumlah jam alat ketiga produk (K-212) × indeks inflasi; untuk listrik juga × (1 + skenario energi).
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan, dan jumlah inilah yang dibayar.
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-233), faktor serap (K-234), dan alokasi (K-235).
- Bagian mengikuti kegiatan dibebankan **langsung** ke produk menurut porsi jam alat, tanpa faktor serap.

Input: L2.E1.POOL_LISTRIK_TARIF, L2.E1.POOL_AIR_TARIF, L2.E1.POOL_PEML_ALAT_TARIF.

**K-233 Pemisahan variabel dan tetap E1.** Bagian variabel pool = nilai pool (pool 4 sampai 6: bagian dasar saja) × porsi variabel. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap.
Input: L3.OPS70.POOL_VAR_PCT_E1 (mengisi L2.E1.POOL_VAR_PCT).

**K-234 Faktor serap dan beban kapasitas menganggur E1.** Utilisasi acuan = **yang lebih tinggi** antara utilisasi penentu (K-212) dan utilisasi ruang simpan (K-213). Faktor serap = yang lebih kecil antara 1 dan (utilisasi acuan ÷ utilisasi kapasitas normal). Bagian tetap yang diserap = bagian tetap tiap pool × faktor serap. Bagian tetap yang tidak terserap menjadi beban kapasitas menganggur E1 di beban pokok bulan itu. Di masukan ini hanya Februari yang di bawah normal.
Input: L3.OPS70.KAP_NORMAL_E1 (mengisi L2.E1.KAP_NORMAL).

**K-235 Alokasi pool E1 ke produk.**
1. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke produk menurut porsi basis produk (tabel K-231). Bila jumlah basis suatu pool nol, bagian itu ditambahkan ke beban kapasitas menganggur.
2. Tambahkan bagian mengikuti kegiatan per produk (K-232). Hasilnya **biaya gudang per produk**.
3. Biaya gudang dan layan per produk = upah layan langsung (K-230) + biaya gudang per produk.

Tidak ada alokasi bertahap antarpool. Seluruh biaya gudang dan layan menjadi beban pokok **bulan itu**. Kontrol: jumlah biaya gudang ketiga produk + beban kapasitas menganggur = jumlah nilai sepuluh pool (bagian dasar) + bagian mengikuti kegiatan.

**K-236 Varians biaya gudang E1.** Pada bulan BP varians nol.
Input (pembanding aktual, kosong): L2.E1.GL_LISTRIK, L2.E1.GL_AIR, L2.E1.GL_PEML_ALAT, L2.E1.GL_PEML_BANG, L2.E1.GL_KEAMANAN, L2.E1.GL_MUTU, L2.E1.GL_ASURANSI_STOK.

**K-237 Beban pokok E1.** Jumlah atas produk dari beban pokok barang terjual (K-218)
- \+ biaya gudang dan layan ketiga produk (K-235)
- \+ beban kapasitas menganggur E1 (K-234)
- \+ beban barang rusak dari retur + beban susut + penghapusan persediaan (K-218)
- \+ beban (pemulihan) penurunan nilai persediaan (K-219)
- \+ klaim dan rabat ditolak kedua pemasok (K-221)
- − insentif pemasok − klaim barang rusak (K-220)
- \+ beban pokok jasa pemenuhan (K-205) + varians (nol).

Rabat pembelian, klaim saat terima, dan kompensasi penurunan harga tidak muncul sendiri; pengaruhnya lewat biaya rata-rata. Biaya pengiriman, saluran, garansi, dan beban khusus ada di beban penjualan. Beban pokok di laporan dibentuk di K-243.

### E.2 Engine marketplace (E12)

**K-30 Jam layanan, kapasitas, dan utilisasi E12.**
- Jam layanan per kanal = unit terjual (K-11) × jam layanan per unit.
- Jam tersedia = (jumlah orang kelompok LANGSUNG (K-50) × porsi biaya bersama E12 + tenaga lepas harian E12) × jam kerja per orang per hari × hari kerja (K-05).
- Utilisasi layanan = jumlah jam layanan ketiga kanal ÷ jam tersedia. Boleh di atas 1.

Input: L3.OPS70.JAM_LAYANAN_UNIT_E12 (mengisi L2.E12.JAM_LAYANAN_UNIT), L2.E12.JAM_KERJA_ORANG, L2.E12.HC_HARIAN, L3.OPS70.PORSI_BERSAMA_E12 (mengisi L2.E12.PORSI_BERSAMA).

**K-30a Shift tambahan.** Kedua engine **tidak punya** blok shift tambahan: tidak ada shift cadangan, biaya shift, atau pembulatan ke atas. Kegiatan di atas kapasitas tidak dibatasi dan tidak menimbulkan biaya.

**K-31 Upah layanan per kanal E12.** Biaya SDM kelompok LANGSUNG seluruhnya (K-58) × porsi biaya bersama E12, dialokasikan ke kanal E12 menurut porsi jam layanan. Tidak terkena faktor serap.

**K-32 Pool biaya layanan E12.** Sembilan pool. Nama pool mengikuti anggota `g` di bagian P; beberapa nama warisan engine perantara umum ("reservasi", "usaha perjalanan") di sini berarti sarana marketplace.

| No | Pool | Isi | Sifat | Basis alokasi ke kanal |
|---|---|---|---|---|
| 1 | Upah tidak langsung | Biaya SDM TIDAK_LANGSUNG × porsi biaya bersama E12 | SEMI | jam layanan |
| 2 | Gaji staf layanan | Biaya SDM STAF_PABRIK × porsi biaya bersama E12 | TETAP | jam layanan |
| 3 | Penyusutan ruang dan peralatan layanan | (Penyusutan aset tetap + aset hak guna bertujuan PABRIK) × porsi biaya bersama E12 | TETAP | luas ruang |
| 4 | Sistem reservasi dan distribusi | Bagian dasar: dasar × indeks inflasi | SEMI | unit terjual |
| 5 | Pusat layanan pelanggan | Bagian dasar: dasar × indeks inflasi | SEMI | jam layanan |
| 6 | Biaya tetap gerbang pembayaran dan bank | Dasar × indeks inflasi | TETAP | unit terjual |
| 7 | Pemeliharaan platform dan konten | Dasar × indeks inflasi | TETAP | jam sistem |
| 8 | Asuransi dan jaminan usaha perjalanan | Dasar × indeks inflasi | TETAP | unit terjual |
| 9 | Utilitas dan perawatan ruang layanan | Dasar × indeks inflasi | TETAP | luas ruang |

Jam sistem per kanal = unit terjual × jam pemrosesan sistem per unit. Pesanan dan satuan tayang dijumlah begitu saja sebagai "unit terjual". Pool 4 sampai 9 (bagian dasar ditambah bagian mengikuti kegiatan, K-32a) adalah **pool tunai E12**: masuk akrual (K-66), dasar PPN masukan (K-81), dan utang lain-lain (K-92). Tidak ada pool E12 yang terkena skenario energi.
Input: L2.E12.POOL_SISTEM_DASAR, L2.E12.POOL_PUSAT_LAYANAN_DASAR, L2.E12.POOL_GATEWAY_DASAR, L2.E12.POOL_PLATFORM_DASAR, L2.E12.POOL_JAMINAN_DASAR, L2.E12.POOL_RUANG_DASAR, L2.E12.JAM_SISTEM_UNIT, L2.E12.LUAS_KANAL.

**K-32a Bagian pool E12 yang mengikuti kegiatan (tarif pool).** Pada harga Desember 2026:
- Pool 4: tarif per unit × jumlah unit terjual ketiga kanal × indeks inflasi. Dibebankan langsung ke kanal menurut porsi unit terjual.
- Pool 5: tarif per jam × jumlah jam layanan ketiga kanal × indeks inflasi. Dibebankan langsung ke kanal menurut porsi jam layanan.

Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. **Hanya bagian dasar** yang masuk K-33 sampai K-35; bagian mengikuti kegiatan tidak terkena faktor serap.
Input: L2.E12.POOL_SISTEM_TARIF, L2.E12.POOL_PUSAT_LAYANAN_TARIF.

**K-33 Pemisahan variabel dan tetap E12.** Bagian variabel pool = nilai pool (pool 4 dan 5: bagian dasar saja) × porsi variabel. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap.
Input: L2.E12.POOL_VAR_PCT.

**K-34 Faktor serap dan beban kapasitas menganggur E12.** Faktor serap = yang lebih kecil antara 1 dan (utilisasi layanan (K-30) ÷ utilisasi kapasitas normal E12). Bagian tetap yang tidak terserap menjadi beban kapasitas menganggur E12 di beban pokok bulan itu, tidak dibebankan ke kanal. Di masukan ini hanya Februari yang di bawah normal. Faktor serap E12 terpisah dari faktor serap E1.
Input: L2.E12.KAP_NORMAL.

**K-35 Alokasi pool E12 ke kanal.** Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke kanal menurut porsi basis kanal (tabel K-32); bila jumlah basis nol, bagian itu ditambahkan ke beban kapasitas menganggur. Tambahkan bagian mengikuti kegiatan per kanal (K-32a). Hasilnya **overhead per kanal**. Kontrol: jumlah overhead ketiga kanal + beban kapasitas menganggur = jumlah nilai sembilan pool (bagian dasar) + bagian mengikuti kegiatan.

**K-36 Varians beban pokok E12.** Tidak ada; nol.

**K-37 Beban pokok E12.** Biaya langsung per kanal = biaya penayangan + biaya pihak ketiga (K-29) + biaya pembayaran + kompensasi + selisih tarif + kerugian penipuan (K-29a) + upah layanan (K-31) + overhead (K-35) + beban pokok dan kerugian blok (nol). Beban pokok E12 = jumlah biaya langsung ketiga kanal + beban kapasitas menganggur E12 (K-34).

### E.3 Aliran antar-engine dan lingkup

**K-240 Lingkup kanal dan dimensi.** Lapis umum memakai kelima kanal, urut seperti tabel awal bagian B, untuk piutang, cadangan kerugian, DSO, porsi kena PPN, komisi, dan listing. Angka per kanal yang dibaca lapis umum = angka E1 kanal itu + angka E12 kanal itu; engine yang tidak memiliki kanal itu menyumbang nol. Produk, aktivitas, pemasok, dan lini jasa hanya ada di E1; peran dan komponen biaya hanya ada di E12; pool `g` ada di kedua engine dengan daftar yang berbeda.

**K-241 Biaya bersama lapis umum.** Biaya SDM kelompok LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK (K-58), serta penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64), dibagi 0,6 ke E1 dan 0,4 ke E12.
- E1: LANGSUNG ke upah layan per produk (K-230); TIDAK_LANGSUNG, STAF_PABRIK, dan penyusutan ke pool 1, 2, 3 (K-231).
- E12: LANGSUNG ke upah layanan per kanal (K-31); TIDAK_LANGSUNG, STAF_PABRIK, dan penyusutan ke pool 1, 2, 3 (K-32).

Upah harian dan borongan dari kegiatan E1 dan upah tenaga lepas E12 dijumlah dahulu menjadi satu upah harian kelompok LANGSUNG (K-52), baru dibagi 0,6 dan 0,4. Jadi 40% upah borongan gudang dipikul E12, dan 60% upah tenaga lepas E12 dipikul E1.
Input: L3.OPS70.PORSI_BERSAMA_E1 (mengisi L2.E1.PORSI_BERSAMA), L3.OPS70.PORSI_BERSAMA_E12 (mengisi L2.E12.PORSI_BERSAMA).

**K-242 Penjualan internal dan eliminasi.** Sebagian iklan (12%) dibeli ritel sendiri.
- Penjualan internal = pendapatan neto kanal iklan (K-16, **sesudah** insentif penjual) × porsi penjualan internal. Kanal lain dan E1 nol.
- Lapis umum mengeliminasi angka itu sekali dari **tiga** tempat: pendapatan bersih, beban pokok penjualan, dan pembelian barang dagang yang menjadi dasar PPN masukan dan utang usaha (K-243, K-81, K-91).
- Dasar piutang dan dasar PPN keluaran kanal iklan masing-masing dikalikan (1 − porsi internal) (K-80, K-90).
- **Tidak** dieliminasi: saldo iklan prabayar (K-26), biaya penayangan (K-29), dan komisi lapis umum kanal iklan (K-41).

E1 tidak mencatat beban iklan internal di pos mana pun; beban pokok gabungan tetap dikurangi penuh sebesar penjualan internal.
Input: L2.E12.PORSI_INTERNAL, L2.E1.PORSI_INTERNAL (kosong).

**K-243 Penjumlahan kedua engine ke lapis umum.**
- **Pendapatan bersih** = pendapatan neto kelima kanal (K-204, K-16) + pendapatan jasa pemenuhan (K-205) − penjualan internal (K-242).
- **Beban pokok penjualan** = beban pokok E1 (K-237) + beban pokok E12 (K-37) − penjualan internal.

| Angka di lapis umum | E1 | E12 |
|---|---|---|
| Beban penjualan engine (K-44) | pengiriman + saluran + garansi + beban khusus | beban promo + beban khusus |
| Bagiannya yang tanpa PPN dan tanpa utang | nol | beban promo |
| Overhead tunai (K-66, K-81, K-92) | pool 4–10 termasuk bagian mengikuti kegiatan | pool 4–9 termasuk bagian mengikuti kegiatan |
| Pembelian barang (K-81, K-91) | nilai pembelian bruto | nol |
| Dasar PPN masukan engine (K-81) | nol | biaya penayangan + biaya pihak ketiga |
| Persediaan (K-94) | saldo barang dagang − penyisihan | nol |
| Aset operasi lain (K-95) | piutang klaim pemasok + uang muka pemasok | piutang refund |
| Liabilitas operasi lain (K-96) | utang pembiayaan persediaan | dana titipan + utang kepada penjual + utang biaya langsung + saldo iklan prabayar + utang pungutan + liabilitas poin + saldo dompet |
| Kas dibatasi (K-102) | nol | rekening penampung (K-24) |
| Beban keuangan (K-100) | bunga pembiayaan persediaan | nol |
| Upah harian (K-52) | jam dan borongan gudang | tenaga lepas harian |

Pos ekspor lain (pendapatan lain-lain engine, aset tetap engine, investasi, PPh final, koreksi fiskal, bunga dikapitalisasi) nol di kedua engine.

---

## F. Beban penjualan

**K-40† Pengiriman lapis umum.** Unit terjual per kanal (kedua engine) × ongkos kirim per unit lapis umum. Ongkosnya kosong di masukan ini, jadi pos ini **nol**; pengiriman barang ritel ada di K-207.
Input: L1.8.KIRIM_UNIT (kosong).

**K-41† Komisi.** Pendapatan neto kanal (K-204 atau K-16) × persen komisi kanal itu, **sebelum** eliminasi penjualan internal. Di masukan: siaran langsung dan homeshop, dan iklan penjual. Ini komisi yang **dibayar**, berbeda dari komisi yang diterima E12 (K-12). Pendapatan jasa pemenuhan tidak kena komisi. Dibayar tunai bulan itu, tanpa PPN masukan, tanpa utang, dan tanpa akrual.
Input: L1.8.KOMISI_PCT.

**K-42† Promosi.** Dasar promosi × indeks inflasi. Masuk dasar PPN masukan (K-81) dan utang lain-lain, tidak masuk akrual.
Input: L1.8.PROMOSI_DASAR.

**K-43† Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan, tidak diindeks. Masuk dasar PPN masukan (K-81) dan utang lain-lain, tidak masuk akrual.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Jumlah dari:
- pengiriman lapis umum (nol), komisi, promosi, dan listing;
- biaya SDM kelompok JUAL dan penyusutan aset tetap dan aset hak guna bertujuan JUAL;
- beban kerugian piutang (K-90; boleh negatif);
- beban penjualan engine E1: biaya pengiriman (K-207), biaya saluran, garansi, dan beban khusus (K-206);
- beban penjualan engine E12: beban promo (K-15a) dan beban khusus (K-18).

---

## G. Beban umum dan administrasi

**K-45† Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi: sewa kantor jangka pendek, listrik dan air kantor, telepon dan internet, ATK, perjalanan, jasa profesional, perizinan, asuransi non-pabrik, TI, pemeliharaan kantor dan kendaraan, representasi, sumbangan, administrasi bank, dan lain-lain. Di masukan ini satu departemen dan sembilan pos diisi (jumlah dasar 298 juta). Semuanya masuk dasar PPN masukan, akrual, dan utang lain-lain.
- Biaya SDM kelompok UMUM.
- Penyusutan aset tetap dan aset hak guna bertujuan UMUM.
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-65).
- Alokasi biaya bersama dari entitas lain = biaya bersama × porsi entitas; kosong di masukan ini (nol).

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PERJALANAN_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.TI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.BANK_DASAR, L1.10.LAIN_UMUM_DASAR (semuanya per departemen), L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

---

## H. Sumber daya manusia

**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (petugas gudang dan layanan langsung, dipikul kedua engine), TIDAK_LANGSUNG, STAF_PABRIK (staf gudang dan layanan), JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus (kosong), tetap sepanjang horizon. Jumlah orang LANGSUNG × porsi biaya bersama E12 ikut menentukan jam tersedia E12 (K-30). Pekerja harian tidak dihitung per orang; biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS (kosong), L1.9.KELOMPOK.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG, **di atas** gaji bulanannya. Jumlah dari dua engine, semuanya × indeks upah × (1 + skenario upah):
- E1 = [jumlah jam orang (K-212) aktivitas berbasis upah JAM × tarif jam harian] + [jumlah atas aktivitas berbasis BORONG dari (unit ditangani semua produk (K-211) × tarif borongan)]. Aktivitas berbasis BULANAN tidak menimbulkan upah harian. Basis: `terima` BORONG; `ambil dan kemas` dan `retur` JAM; `simpan` dan `muat dan kirim` BULANAN.
- E12 = jumlah tenaga lepas harian × jam kerja per orang per hari × hari kerja (K-05) × tarif jam harian. Tidak bergantung pada pesanan.

Tarif jam harian satu angka untuk kedua engine. Kedua engine tanpa biaya shift tambahan (K-30a), jadi angka ini sudah angka akhir yang masuk biaya SDM.
Input: L3.OPS70.BASIS_UPAH_E1 (mengisi L2.E1.BASIS_UPAH), L3.OPS70.TARIF_BORONG_E1 (mengisi L2.E1.TARIF_BORONG), L2.E12.HC_HARIAN, L2.E12.JAM_KERJA_ORANG, L1.9.TARIF_JAM_HARIAN.

**K-53† THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok (dasar upah tanpa lembur). Pada bulan pembayaran THR (nomor bulan kalender 1–12; di masukan: 3), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54† Bonus.** Sama dengan THR, memakai faktor bonus dan bulan bonus (di masukan: 12). Bulan bonus berada di luar horizon, jadi bonus hanya diakru dan utangnya bertambah setiap bulan tanpa pembayaran.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55† BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas (JHT, JKK, JKM). Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur dan upah harian. Di masukan ini batas Kesehatan (12 juta) mengikat untuk UMUM, dan batas JP (10 juta) mengikat untuk STAF_PABRIK, JUAL, dan UMUM.
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan borongan bulan itu, hanya LANGSUNG) × hari gaji belum dibayar ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57† Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum dan bersifat nonkas. Pembayaran pesangon mengurangi liabilitas dan kas, tanpa beban. Pengukuran kembali (positif = liabilitas naik) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian dan borongan (hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
- LANGSUNG, TIDAK_LANGSUNG, STAF_PABRIK: dibagi ke kedua engine (K-241), lalu ke beban pokok bulan itu;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60† Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil apa adanya dari register aset (saldo per 31 Des 2026), sama dengan saldo pembuka neraca untuk aset itu.
Input: L1.11.ASET, L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61† Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian (AdP), dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu, **termasuk** belanja bulan itu, dipindah ke harga perolehan. Di masukan ini sistem sortir otomatis dibelanjakan Januari dan Februari dan siap pakai Februari.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register), dan berhenti setelah umur habis. Aset dalam penyelesaian tidak disusutkan. Nilai sisa kosong berarti nol. Penyusutan per tujuan:
- PABRIK (rak dan konveyor, server, van, sistem sortir) ke pool 3 kedua engine (K-231, K-32) menurut porsi biaya bersama;
- JUAL (kendaraan pemasaran) ke beban penjualan;
- UMUM (peralatan kantor) ke beban umum.

Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63† Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran. Di masukan ini kendaraan pemasaran dilepas Maret: 150 juta − (240 juta − 100 juta) = laba 10 juta.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Di masukan ini gudang pemenuhan tambahan (tujuan PABRIK) mulai Februari untuk 36 bulan.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran **bulan mulai** sepanjang masa sewa, dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka (pembayaran pertama tidak didiskonto). Aset hak guna awal sama besar.
- Bunga bulan itu = saldo liabilitas akhir bulan lalu × tarif ÷ 12 (di bulan mulai nol). Liabilitas akhir = awal + tambahan bulan mulai + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa; masuk pool 3 kedua engine.
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.SEWA, L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran. Saldo pembuka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ sisa masa saldo awal bila diisi, atau ÷ masa manfaat bila tidak, dan berhenti saat habis. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Di masukan ini sisa masa kosong: saldo pembuka 30 juta ÷ 12 = 2,5 juta, ditambah pembayaran Januari 240 juta ÷ 12 = 20 juta, jadi 22,5 juta per bulan.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL (kosong).

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai, 14 pos K-45 + pool tunai E1 (K-231) + pool tunai E12 (K-32)) bulan itu × hari akrual ÷ hari kalender. Pool tunai termasuk bagian mengikuti kegiatan. Akrual tanpa PPN.
Tidak masuk dasar akrual: pembelian barang, biaya penayangan dan pihak ketiga, biaya pembayaran, jasa pemenuhan, semua beban penjualan lapis umum dan engine, dan semua biaya SDM. Hari akrual dan hari utang lain-lain (K-92) adalah dua periode berurutan.
Input: L1.12.HARI_AKRUAL.

**K-67 Provisi umum.** Beban provisi disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian provisi mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian.
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68† Derivatif dan kas dibatasi lain.** Tidak dipakai di masukan ini. Kas dibatasi yang hidup adalah rekening penampung E12 (K-24).
Input: L1.12.DERIVATIF_NW, L1.12.DERIVATIF_KAS, L1.12.PORSI_LINDUNG, L1.12.KAS_DIBATASI_LAIN.

---

## K. Pendanaan

**K-70 Pinjaman berjangka.** Pencairan menambah dan angsuran pokok (sesuai jadwal) mengurangi saldo pinjaman. Bunga bulan itu = saldo pinjaman **akhir bulan lalu** × suku bunga tahunan ÷ 12. Pencairan atau penarikan bulan itu belum berbunga. Bunga dibayar tunai bulan itu (tanpa utang bunga) dan disajikan di arus kas operasi; pencairan dan angsuran di pendanaan.
Input: L1.12.FASILITAS, L1.12.JENIS (= BERJANGKA), L1.12.CAIR, L1.12.ANGSURAN, L1.12.BUNGA_PCT.

**K-71† Rekening koran (revolver) dan kas minimum.** Ada satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver. Bila kas itu di bawah kas minimum, revolver ditarik sebesar kekurangannya, paling banyak sampai sisa plafon. Bila di atas kas minimum, kelebihannya dipakai melunasi revolver, paling banyak sebesar saldo revolver akhir bulan lalu. Kas akhir = kas sebelum revolver + penarikan − pelunasan. Penarikan dan pelunasan masuk arus kas pendanaan. Bunga mengikuti K-70. Pada masukan ini saldo revolver nol dan kas selalu jauh di atas kas minimum, jadi revolver tetap nol. Kas dibatasi (K-24) tidak ikut diuji terhadap kas minimum.
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

**K-72† Ekuitas.** Setoran modal menambah modal disetor dan kas (pendanaan). Dividen mengurangi saldo laba dan dibayar tunai di bulan yang sama (pendanaan), tanpa utang dividen. Saldo laba akhir = awal + laba bersih − dividen. Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu.
Input: L1.13.SETOR_MODAL (kosong), L1.13.DIVIDEN.

---

## L. Pajak

**K-80† PPN keluaran.** PPN keluaran = [jumlah atas kanal dari (dasar kanal × porsi kena PPN kanal) + pendapatan jasa pemenuhan (K-205)] × tarif PPN. Dasar per kanal:
- kanal ritel: pendapatan neto kanal (K-204);
- kanal E12 berperan AGEN: komisi neto (K-12) + biaya layanan. **Tidak** dikurangi insentif penjual (pengurang pendapatan, K-15a), dan pendapatan poin kedaluwarsa tidak termasuk;
- kanal iklan (PRINSIPAL): nilai ditagih (K-20: NTB − refund) × (1 − porsi penjualan internal). **Tidak** dikurangi insentif penjual.

Dasar mencakup bagian tunai dan bagian kredit. Porsi kena PPN kelima kanal 1. Pendapatan jasa pemenuhan selalu kena penuh, tanpa porsi. Saldo iklan prabayar, dana titipan, dompet, dan pungutan tidak dikenai PPN.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan dan dasar pembelian non-bahan.** PPN masukan = (pembelian bersih barang dagang + dasar pembelian non-bahan + belanja modal (K-61) + dasar PPN masukan E12 (K-29c)) × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan.
- Pembelian bersih barang dagang = nilai pembelian bruto ketiga produk (K-216) **− penjualan internal** (K-242).
- Dasar pembelian non-bahan = 14 pos beban umum tunai (K-45) + pool tunai E1 dan E12 (K-231, K-32; termasuk bagian mengikuti kegiatan) + pengiriman lapis umum (nol) + promosi (K-42) + listing (K-43) + pengiriman, saluran, garansi, dan beban khusus E1 (K-206, K-207) + beban khusus E12 (K-18).

Tidak masuk dasar mana pun: gaji, upah harian, BPJS, komisi, beban promo E12, biaya pembayaran, kompensasi, dan penipuan E12, beban pokok jasa pemenuhan, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, dan pajak. PPN yang tidak dapat dikreditkan tidak ditambahkan ke beban mana pun.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo **bertanda** (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset.

**K-83† PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (kosong). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruhnya). Di masukan ini penghasilan kena pajak kumulatif Februari dan Maret negatif, jadi PPh tahun berjalannya nol: beban pajak kini Februari **negatif** sebesar PPh Januari, dan Maret nol.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL (kosong).

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 (kosong) dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo **bertanda** (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset; di masukan ini saldo Februari dan Maret negatif. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29 (kosong).

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo **bertanda** masuk jumlah aset (K-102): positif menambah, negatif mengurangi.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86 PPh final.** Tidak ada penghasilan final di OPS-70 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = tagihan termasuk PPN kanal bulan itu × hari piutang (DSO) ÷ hari kalender. Tagihan termasuk PPN:
- kanal ritel: pendapatan neto kanal (K-204) × (1 + porsi kena PPN × tarif PPN);
- kanal E12: tagihan kredit (K-20) × (1 − porsi penjualan internal, hanya iklan) + PPN di dalam tagihan kredit (K-20).

Di kanal AGEN, PPN **tidak** dikenakan pada nilai transaksi penuh: PPN di piutang hanya bagian kredit dari PPN atas komisi neto dan biaya layanan. Di kanal iklan hasilnya sama dengan tagihan kredit sesudah eliminasi × (1 + tarif PPN). Pendapatan jasa pemenuhan tidak menimbulkan piutang.

**Saldo pembuka.** Saldo piutang dan cadangan pembuka 31 Des 2026 di kanal kredit E12 masih disusun menurut cara lama (PPN dihitung dari nilai transaksi penuh) dan dipakai **apa adanya**; jangan dihitung ulang. Akibatnya perubahan piutang Januari, arus kas operasi dan kas Januari, serta beban kerugian piutang Januari memuat penyesuaian sekali atas perbedaan cara itu. Februari dan Maret tidak memuat penyesuaian lagi.

Saldo cadangan kerugian per kanal = saldo piutang × persen cadangan. Beban kerugian piutang bulan itu = jumlah saldo cadangan akhir bulan itu − jumlah saldo cadangan akhir bulan lalu (negatif = pemulihan, terjadi di Februari); disajikan di beban penjualan dan nonkas. Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.
Saldo awal: L1.14.PIUTANG dan L1.14.CKPN_SALDO per kanal.

**K-91† Utang usaha.** Saldo = pembelian bersih barang dagang bulan itu (K-81: pembelian bruto − penjualan internal) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain.** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Belanja modal dan biaya langsung E12 (K-29c) tidak masuk sini.
Input: L1.14.DPO_LAIN.

**K-93† Uang muka lapis umum.** Uang muka pemasok lapis umum diisi sebagai **saldo akhir bulan**, dan perubahannya masuk arus kas operasi. Ia terpisah dari uang muka pemasok E1 (K-221). Uang muka pelanggan lapis umum kosong (nol); yang hidup adalah saldo iklan prabayar (K-26).
Input: L1.14.UM_PEMASOK, L1.14.UM_PELANGGAN (kosong).

**K-94† Persediaan di neraca.** Persediaan = jumlah saldo Rp barang dagang ketiga produk (K-218) − jumlah saldo penyisihan (K-219). Persediaan blok E12 nol.

**K-95† Aset modal kerja.** Piutang usaha bruto kelima kanal − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (piutang klaim pemasok dan uang muka pemasok E1, K-221; piutang refund E12, K-21) + piutang talangan (nol) + uang muka pemasok lapis umum (K-93) + biaya dibayar di muka (K-65) + PPh final dibayar di muka (nol). Saldo PPN lebih bayar dan PPh badan lebih bayar **tidak** masuk sini (tetap bertanda di K-96). Kas dibatasi juga tidak masuk sini.
Input: L1.14.TALANGAN, L1.14.HARI_TAGIH_TALANGAN (keduanya kosong).

**K-96† Liabilitas modal kerja.** Utang usaha + utang lain-lain + uang muka pelanggan lapis umum (nol) + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo bertanda, K-84) + saldo PPN (saldo bertanda, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain engine:
- E1: utang pembiayaan persediaan (K-222);
- E12: dana titipan (K-22) + utang kepada penjual (K-23) + utang biaya langsung (K-29c) + saldo iklan prabayar atas bagian yang tidak dijual kredit (K-26) + utang pungutan (K-27a) + liabilitas poin (K-15) + saldo dompet (K-27).

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-243)
- − Beban pokok penjualan (K-243)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba (rugi) pelepasan aset tetap (K-63) + input lain-lain − beban provisi (K-67)
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman (berjangka dan revolver) + bunga sewa + bunga pembiayaan persediaan (K-222) − pendapatan bunga − laba selisih kurs (nol)
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain (= − pengukuran kembali imbalan kerja)
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap di register (semua tujuan) + penyusutan aset hak guna, termasuk bagian yang menjadi beban kapasitas menganggur. EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap + aset dalam penyelesaian + aset hak guna + saldo pajak tangguhan neto (bertanda, K-85) + **kas dibatasi** di rekening penampung (K-24).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset tetap (K-63)
  - − kenaikan aset modal kerja (K-95)
  - \+ kenaikan liabilitas modal kerja (K-96)
  - − pengukuran kembali imbalan kerja (pos nonkas yang menaikkan liabilitas imbalan kerja tanpa lewat laba)
  - − kenaikan kas dibatasi (K-24)

  Karena itu bunga, pajak, perubahan utang pembiayaan persediaan, dana titipan, dompet, poin, dan pembayaran biaya dibayar di muka berada di operasi.
- **Investasi** = hasil pelepasan aset tetap − belanja modal (tanpa PPN).
- **Pendanaan sebelum revolver** = pencairan pinjaman − angsuran − porsi pokok sewa + setoran modal − dividen. Di bulan mulai sewa bunga nol, jadi seluruh pembayaran adalah pokok.
- **Pendanaan** = pendanaan sebelum revolver + penarikan (pelunasan) revolver.
- **Arus kas bersih** = operasi + investasi + pendanaan.
- **Kas akhir** = kas awal + arus kas bersih.

**K-104† Pos memo.**
- PPh badan tahun berjalan = angka kumulatif di K-83.
- Dasar pembelian non-bahan kena PPN = angka di K-81 (tanpa pembelian barang dagang, belanja modal, dan dasar PPN masukan E12).
- Saldo PPN = saldo bertanda di K-82 (positif kurang bayar, negatif lebih bayar).
- Utang PPh = saldo bertanda di K-84.
- OCI pengukuran kembali = − pengukuran kembali imbalan kerja; OCI lindung nilai nol.

---

## O. Pos rincian, akun TB, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos dihitung per bulan (bukan kumulatif). Semua angka positif kecuali disebut. Pos berdimensi dihitung untuk setiap anggota engine itu; sel tanpa isian bernilai nol.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L2.E1.VOL_JUAL_BP | Unit terjual ritel per produk × kanal (K-201), sesudah tingkat pemenuhan; **sebelum** retur; pesanan tak terpenuhi **tidak** termasuk. |
| L2.E1.PDPT_KOTOR | Pendapatan kotor ritel per produk × kanal (K-201); **sebelum** potongan, promo, dan retur. |
| L2.E1.RETUR | Nilai retur per produk × kanal (K-203), dari pendapatan sesudah potongan dan promo; **bukan** biaya barang rusak. |
| L2.E1.PDPT_NETO | Pendapatan neto ritel per produk × kanal (K-204); **tidak** termasuk jasa pemenuhan dan **tidak** dikurangi biaya saluran. |
| L2.E1.BIAYA_KIRIM | Biaya pengiriman per kanal (K-207) = BBM + perawatan + biaya trip lain + kurir; **tidak** termasuk biaya saluran, beban khusus, dan gaji awak. |
| L2.E1.BELI_UNIT | Unit **dibeli** per produk (K-215 butir 4), termasuk yang diklaim saat terima; **bukan** unit layak masuk stok. |
| L2.E1.BELI_RP | Nilai pembelian **bruto** per produk (K-216); **sebelum** rabat, klaim, dan kompensasi; termasuk ongkos masuk, penanganan, dan bea; tanpa PPN. |
| L2.E1.HPP_UNIT | Biaya rata-rata tertimbang per unit (K-218), **sesudah** dikurangi klaim terima, rabat, dan kompensasi; **tidak** memuat biaya gudang. |
| L2.E1.HPP_BARANG | Beban pokok barang terjual per produk (K-218) = (terjual − seluruh retur) × biaya rata-rata; **tidak** termasuk barang rusak, susut, penghapusan, dan biaya gudang. |
| L2.E1.SALDO_DAGANG | **Saldo** persediaan Rp per produk (K-218), **sebelum** penyisihan. |
| L2.E1.PENYISIHAN_SALDO | **Saldo** penyisihan per produk (K-219), angka positif; **bukan** beban bulan itu. |
| L2.E1.KLAIM_TERHITUNG | Klaim, insentif, kompensasi, **dan** rabat terhitung per pemasok (K-221); **sebelum** dikurangi yang ditolak. |
| L2.E1.PIUTANG_PRINSIPAL | **Saldo** piutang klaim dan rabat per pemasok (K-221), **sesudah** dikurangi yang ditolak; tanpa PPN; tidak termasuk uang muka. |
| L2.E1.JAM_ORANG | Jam orang **dibutuhkan** per aktivitas (K-212), semua basis upah; **bukan** jam tersedia. |
| L2.E1.UTILISASI | Utilisasi per aktivitas (K-212), terbesar dari tiga rasio; pecahan; **bukan** faktor serap dan tidak memuat ruang simpan. |
| L2.E1.UPAH_VARIABEL | Upah harian dan borongan **E1 saja** (K-52 butir pertama), sesudah indeks upah; **tidak** termasuk tenaga lepas E12, gaji bulanan, THR, bonus, dan BPJS; engine tanpa biaya shift; **sebelum** dikalikan porsi biaya bersama. |
| L2.E1.FAKTOR_SERAP | Faktor serap E1 (K-234), paling besar 1. |
| L2.E1.IDLE | Beban kapasitas menganggur **E1 saja** (K-234); tidak termasuk bagian pool mengikuti kegiatan dan upah langsung. |
| L2.E1.OVH_PRODUK | Biaya gudang per produk (K-235 butir 2): alokasi sepuluh pool + bagian mengikuti kegiatan; **tidak** termasuk upah layan langsung dan beban menganggur. |
| L2.E1.BIAYA_LAYAN | Biaya gudang dan layan per produk (K-235 butir 3) = pos di atas + upah layan langsung; **tidak** termasuk beban menganggur. |
| L2.E12.GTV | NTB per kanal (K-11), kedua peran; sebelum refund dan promo; tidak termasuk biaya layanan. |
| L2.E12.KOMISI_BATAL | Komisi batal per kanal (K-14); **bukan** nilai refund; nol di kanal iklan. |
| L2.E12.PENGURANG_PROMO | Pengurang pendapatan per kanal (K-15a butir 6); di sini insentif penjual; **tidak** termasuk voucher pembeli dan poin. |
| L2.E12.BEBAN_PROMO | Beban promo per kanal (K-15a butir 7); di sini voucher pembeli + poin diterbitkan; **tidak** termasuk insentif penjual dan beban khusus E12. |
| L2.E12.PDPT_NETO | Pendapatan neto per kanal (K-16), **sebelum** eliminasi penjualan internal; termasuk poin kedaluwarsa. |
| L2.E12.TAGIH_KREDIT | Tagihan kredit per kanal (K-20); nilai transaksi penuh sesudah refund, termasuk biaya layanan; tanpa PPN; **sebelum** eliminasi internal; **bukan** saldo piutang. |
| L2.E12.IF_DASAR_PPN | Dasar PPN keluaran per kanal E12 (K-80), **sebelum** dikalikan tarif; iklan **sesudah** eliminasi internal; **tidak** dikurangi pengurang pendapatan. |
| L2.E12.LIAB_POIN | **Saldo** liabilitas poin per kanal (K-15). |
| L2.E12.DANA_TITIPAN | **Saldo** dana titipan per kanal (K-22), bagian tunai saja; tidak termasuk utang atas penjualan kredit. |
| L2.E12.UTANG_PEMASOK | **Saldo** utang kepada penjual atas penjualan kredit per kanal (K-23); tidak termasuk dana titipan. |
| L2.E12.KAS_DIBATASI_E | **Saldo** kas dibatasi per kanal (K-24); tidak termasuk dompet dan kas operasi. |
| L2.E12.UM_PELANGGAN | **Saldo** iklan prabayar (K-26), dari NTB prinsipal bulan **berikut** yang **tidak dijual kredit**; tanpa PPN; tidak dikurangi porsi internal. |
| L2.E12.BIAYA_TUR | Biaya penayangan iklan per kanal (K-29), kedua komponen, dari satuan tayang **sesudah** pembatalan, sesudah indeks inflasi; tidak termasuk biaya pihak ketiga. |
| L2.E12.UTANG_BIAYA | **Saldo** utang biaya langsung per kanal (K-29c), **termasuk** PPN. |
| L2.E12.UPAH_VARIABEL | Upah tenaga lepas harian **E12 saja** (K-52 butir kedua), sesudah indeks upah; **sebelum** dikalikan porsi biaya bersama. |
| L2.E12.FAKTOR_SERAP | Faktor serap E12 (K-34), paling besar 1. |
| L2.E12.IDLE | Beban kapasitas menganggur **E12 saja** (K-34). |
| L2.E12.OVH_KANAL | Overhead per kanal (K-35): alokasi sembilan pool + bagian mengikuti kegiatan; **tidak** termasuk upah layanan dan beban menganggur. |
| L2.E12.BIAYA_LANGSUNG | Biaya langsung per kanal (K-37), termasuk upah layanan dan overhead; **tidak** termasuk beban menganggur dan beban promo; **sebelum** eliminasi internal. |
| L2.IF.PDPT_INTERNAL | Penjualan internal (K-242), jumlah kedua engine; di sini hanya 12% pendapatan neto kanal iklan. |

### O.2 Isi akun TB

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. TB dicatat **menurut sifat** dan **sebelum eliminasi internal** (K-242): tidak ada akun eliminasi. Biaya SDM dan penyusutan dicatat penuh di akun SDM dan penyusutan, bukan di akun beban pokok, dan beban kapasitas menganggur dicatat lagi di akunnya sendiri. Karena itu akun per pos tidak selalu sama dengan baris laba rugi laporan, yang dihitung dari K-100.

Kontrol TB: jumlah semua akun neraca = 0, dan jumlah semua akun laba rugi **tanpa IDLE** = − laba bersih kumulatif. IDLE satu-satunya akun yang mencatat ulang biaya yang sudah ada di akun lain. Penjualan internal tidak mengganggu kontrol ini karena mengurangi pendapatan dan beban pokok sama besar.

| Akun | Isi (arus bulanan yang dijumlah) | Engine |
|---|---|---|
| PENJ_DAGANG | pendapatan kotor ritel (K-201); kredit | E1 |
| POTONGAN, PROMO_RAFAKSI, RETUR | potongan, promo (K-202), nilai retur (K-203); debit | E1 |
| PDPT_JASA, HPP_JASA | pendapatan (kredit) dan beban pokok jasa pemenuhan (K-205) | E1 |
| HPP | beban pokok barang terjual (K-218) saja | E1 |
| RUSAK_RETUR, SUSUT_SELISIH, AFKIR | barang rusak dari retur, susut, penghapusan (K-218) | E1 |
| BEBAN_NRV | beban (pemulihan) penurunan nilai (K-219) | E1 |
| PENGURANG_PRINSIPAL | insentif + klaim barang rusak (K-220); kredit | E1 |
| BEBAN_KLAIM_TOLAK | klaim dan rabat ditolak (K-221) | E1 |
| GDG_LISTRIK, GDG_AIR, GDG_PEML_ALAT | pool 4, 5, 6: bagian dasar + bagian mengikuti kegiatan (K-231, K-232) | E1 |
| GDG_PEML_BANG, GDG_KEAMANAN, GDG_MUTU, GDG_ASURANSI | pool 7, 8, 9, 10 (K-231) | E1 |
| BIAYA_SALURAN, BEBAN_GARANSI | K-206 | E1 |
| KIRIM_BBM, KIRIM_PERAWATAN, KIRIM_TOL, KIRIM_JASA | keempat komponen biaya pengiriman (K-207) | E1 |
| BEBAN_BUNGA_STOK | bunga pembiayaan persediaan (K-222) | E1 |
| K16_PDPT_KOMISI, K16_PDPT_LAYANAN, K16_PDPT_PAKET, K16_PDPT_POIN | komisi **sebelum** komisi batal, biaya layanan (K-12), penjualan iklan bruto (K-13), poin kedaluwarsa (K-15); kredit | E12 |
| K16_POT_KOMISI_BATAL, K16_POT_REFUND_PRINS, K16_POT_PROMO | komisi batal, refund iklan (K-14), pengurang pendapatan (K-15a); debit | E12 |
| K16_BEBAN_PROMO | beban promo (K-15a) | E12 |
| K16_HPP_TUR, K16_HPP_PIHAK3 | biaya penayangan, biaya pihak ketiga (K-29) | E12 |
| K16_HPP_PAYMENT, K16_HPP_KOMP, K16_HPP_FRAUD | biaya pembayaran, kompensasi, penipuan (K-29a) | E12 |
| K16_OVH_SISTEM, K16_OVH_PUSAT_LAYANAN | pool 4, 5: bagian dasar + bagian mengikuti kegiatan (K-32, K-32a) | E12 |
| K16_OVH_GATEWAY, K16_OVH_PLATFORM, K16_OVH_JAMINAN, K16_OVH_RUANG | pool 6, 7, 8, 9 (K-32) | E12 |
| IDLE | beban kapasitas menganggur E1 (K-234) **+** E12 (K-34) | E1 + E12 |
| JUAL_KHUSUS | beban penjualan khusus E1 (K-206) **+** E12 (K-18) | E1 + E12 |
| UPAH_HARIAN | upah harian dan borongan E1 **+** tenaga lepas E12 (K-52) | E1 + E12 |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | beban kelima kelompok (K-51, K-53 sampai K-55), bukan pembayarannya; GAJI_POKOK memuat gaji bulanan termasuk tunjangan dan lembur | umum |
| IMBALAN | beban imbalan kerja (K-57), tanpa pengukuran kembali | umum |
| CKPN_BEBAN | beban (pemulihan) kerugian piutang (K-90); saldo kumulatif Februari kredit | umum |
| KOMISI, PROMOSI, LISTING | K-41 (sebelum eliminasi), K-42, K-43 | umum |
| GA_SEWA_KANTOR, GA_UTIL_KANTOR, GA_KOMUNIKASI, GA_ATK, GA_PERJALANAN, GA_PROFESIONAL, GA_ASURANSI, GA_TI, GA_BANK | beban umum tunai yang diisi (K-45); lima akun GA lain nol | umum |
| AMORT_PREPAID | K-65 | umum |
| PENY, PENY_ROU | penyusutan aset tetap dan aset hak guna, semua tujuan (K-62, K-64) | umum |
| BUNGA_BANK, BUNGA_SEWA | bunga kedua fasilitas (K-70, K-71); bunga sewa (K-64) | umum |
| PDPT_BUNGA, LAIN_LAIN | input bulanan; kredit | umum |
| LABA_JUAL_ASET | laba (rugi) pelepasan aset tetap (K-63); laba = kredit | umum |
| PROVISI_BEBAN | K-67 | umum |
| PAJAK_KINI, PAJAK_TANGGUHAN | K-83, K-85 (manfaat = kredit) | umum |

Akun neraca (aset debit, liabilitas dan ekuitas kredit) berisi saldo akhir bulan:

| Akun | Isi |
|---|---|
| KAS, PIUTANG, CKPN | kas; piutang bruto kelima kanal; cadangan (kredit) (K-90) |
| PERS_DAGANG, PENYISIHAN_PERS | saldo barang dagang bruto (K-218); penyisihan (kredit, K-219) |
| PIUTANG_PRINSIPAL, UM_PRINSIPAL, UTANG_PEMBIAYAAN | K-221, K-221, K-222 |
| K16_PIUT_REFUND, K16_KAS_TITIPAN | piutang refund (K-21); kas dibatasi (K-24); debit |
| K16_DANA_TITIPAN, K16_UTANG_PEMASOK, K16_UTANG_BIAYA, K16_UM_PELANGGAN, K16_UTANG_PUNGUTAN, K16_LIAB_POIN, K16_LIAB_DOMPET | K-22, K-23, K-29c, K-26 (hanya bagian yang tidak dijual kredit), K-27a, K-15, K-27; kredit |
| PPN_MASUK | akun aset tanpa saldo sendiri: jumlah PPN masukan (K-81) sejak Januari; debit |
| UTANG_PPN | − (saldo PPN bertanda K-82 + saldo akun PPN_MASUK) |
| PPH25 | akun aset tanpa saldo sendiri: jumlah PPh 25 dibayar sejak Januari; debit |
| UTANG_PPH | − (utang PPh bertanda K-84 + saldo akun PPH25) |
| SALDO_LABA | − saldo laba akhir bulan (K-72); **sudah memuat** laba tahun berjalan dan dividen |
| PREPAID, ASET_TETAP, AKUM, ADP, ROU, UM_BELI, ASET_PAJAK_TANGGUHAN | K-65; harga perolehan; akumulasi (kredit); K-61; K-64; uang muka pemasok lapis umum (K-93); K-85 (bertanda) |
| UTANG_USAHA, UTANG_LAIN, AKRUAL, UTANG_GAJI, UTANG_BPJS, UTANG_THR, UTANG_BONUS, LIAB_IMBALAN, PROVISI, UTANG_BANK, LIAB_SEWA, MODAL, AKUM_OCI | saldo pos itu; UTANG_BANK = kedua fasilitas |

Akun lain di `AKUN-TB.csv` bernilai nol di masukan ini: KIRIM, JASA_MANAJEMEN, VARIANS_GUDANG, SELISIH_KURS, DERIVATIF, DERIVATIF_LR, PPH_FINAL, UTANG_PPH_FINAL, KAS_DIBATASI_LAIN, PIUTANG_TALANGAN, UM_JUAL, K16_PDPT_INSENTIF, K16_HPP_SELISIH, K16_HPP_BLOK, K16_HPP_HANGUS, K16_PERS_BLOK, K16_DEPOSIT_PEMASOK, K16_DANA_JAMAAH, K16_UM_PEMANDU, dan lima akun GA yang tidak diisi (GA_IZIN, GA_PEML_KANTOR, GA_REPRESENTASI, GA_SUMBANGAN, GA_LAIN_UMUM).

### O.3 Pos memo yang tidak memengaruhi laporan

Pos berikut adalah memo, rasio, cek, atau penjumlah ulang. Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.
- **Memo E1:** penjualan hilang, titik pesan ulang, komitmen pembelian, hari stok, harga bersih, margin dan kontribusi per unit, biaya kirim per unit, bagian variabel beban pokok, muatan per trip, kebutuhan operator, dan semua cek kapasitas, muatan, klaim, mutasi, dan alokasi.
- **Memo E12:** nilai transaksi dan pendapatan menurut peran dan rasionya, laba kotor per kanal dan per unit, bagian variabel beban pokok, kebutuhan staf, penyelesaian kepada penjual seluruhnya, dan semua cek kapasitas, kuota, struktur kas dibatasi, dan alokasi.
- **Memo lapis khusus:** penjumlah ulang pendapatan, voucher, retur, biaya, persediaan, saldo, dan rasio per pesanan. Beberapa baris yang menjumlah kanal kedua engine sekaligus (pendapatan neto total, voucher dan subsidi total, retur dan refund total, biaya pembayaran total, dan laba kotor per pesanan) hanya memuat kanal **salah satu** engine, jadi tidak sama dengan pos laporan; jangan dipakai sebagai kontrol. Beban pokok kedua engine di lapis khusus adalah angka **sebelum** eliminasi internal.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai. Peta GL (L1.16.POSISI, L1.16.AKTUAL_GL, L1.16.MAP_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L2.E1.STOK_AKTUAL_GL, L2.E12.GTV_SISTEM_AKTUAL, L2.E12.SETOR_BANK_TITIPAN_AKTUAL, L2.E12.SETOR_BANK_OPERASI_AKTUAL, L2.E12.SALDO_PENAMPUNG_AKTUAL, L2.E12.KONFIRMASI_PEMASOK_AKTUAL, L2.E12.KOMISI_NOTA_AKTUAL, L2.E12.UM_GL_AKTUAL, L2.E12.PIUT_REFUND_GL_AKTUAL, L2.E12.STOK_BLOK_GL_AKTUAL, L2.E12.DEPOSIT_KONFIRMASI_AKTUAL, L2.E12.TIKET_TERBIT_AKTUAL, L2.E12.TIKET_SETEL_AKTUAL, L3.OPS70.PIUTANG_MITRA_LAPORAN, L3.OPS70.TAGIHAN_KURIR.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota). Daftar per engine di sana menggantikan daftar di catatan baris DIMENSI lapis khusus.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kanal `c` | L1 | kelima kanal, urut seperti tabel awal bagian B | K-240 |
| kanal `c` | E1 | `penjualan langsung situs dan aplikasi`, `penjualan langsung siaran langsung dan homeshop` | kanal ritel |
| kanal `c` | E12 | `marketplace barang konsumen`, `marketplace elektronik dan rumah tangga`, `iklan penjual` | kanal marketplace |
| produk `p` | E1 | `barang konsumen cepat laku`, `elektronik dan rumah tangga`, `fashion dan perlengkapan` | K-201 |
| pemasok `r` | E1 | `pemasok utama`, `pemasok lokal` | K-217, K-221 |
| aktivitas `s` | E1 | `terima` (BORONG), `simpan` (BULANAN), `ambil dan kemas` (JAM), `muat dan kirim` (BULANAN), `retur` (JAM); atribut `L2.E1.BASIS_UPAH` | K-210 sampai K-212, K-52 |
| lini jasa `v` | E1 | `jasa pemenuhan untuk penjual` | K-205 |
| pool `g` | E1 | sepuluh pool, **berurutan** seperti tabel K-231 | K-231 |
| peran `w` | E12 | `AGEN`, `PRINSIPAL` | jenis peran |
| komponen `m` | E12 | `server dan penayangan iklan`, `data dan pengukuran iklan` | K-29 |
| pool `g` | E12 | sembilan pool, **berurutan** seperti tabel K-32 | K-32 |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | K-50 |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | K-62 |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | `rak dan konveyor gudang pemenuhan`, `server dan perangkat platform`, `van pengiriman`, `sistem sortir otomatis` (keempatnya PABRIK), `kendaraan pemasaran` (JUAL), `peralatan kantor` (UMUM); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `gudang pemenuhan tambahan`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Peran dan pelanggan menurut kontrak per kanal E12 ditulis di `isian.csv` (K-10), bukan sebagai atribut anggota. Nama pool yang sama di kedua engine ("upah tidak langsung") adalah pool yang berbeda dengan porsi variabel yang berbeda.
Input (daftar anggota, bukan angka): L2.E1.AKTIVITAS, L2.E1.PRODUK, L2.E1.KANAL, L2.E1.PRINSIPAL, L2.E1.LAYANAN, L2.E1.POOL, L2.E12.KANAL, L2.E12.JENIS_PERAN, L2.E12.KOMPONEN, L2.E12.POOL, L3.OPS70.KANAL_E1, L3.OPS70.KANAL_E12, L3.OPS70.PERAN_PENDAPATAN, L3.OPS70.POOL_E12, L3.OPS70.AKTIVITAS_E1, L3.OPS70.PRODUK_E1, L3.OPS70.PRINSIPAL_E1, L3.OPS70.POOL_E1, L1.10.DEPT, L1.10.TUJUAN, L1.18.ENTITAS.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol): unit per titik antar, titik antar per trip, dan kapasitas muat (K-207); jam tersedia, kapasitas unit, dan jam orang tersedia per aktivitas (K-212); kapasitas ruang (K-213); stok lalu + unit masuk (K-218); jam tersedia E12 (K-30); jumlah basis tiap pool (K-235, K-35) dan basis bagian mengikuti kegiatan; pembagi semua memo. Yang benar-benar nol pada masukan ini hanya stok + pembelian blok di kedua kanal marketplace (K-28a): harga rata-rata bloknya nol.

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat): utilisasi kapasitas normal kedua engine (K-234, K-34), faktor terima (K-215), jumlah jam orang ketiga produk (K-230), jumlah jam layanan ketiga kanal (K-31), hari kalender, umur aset, dan masa sewa. Pada masukan ini semuanya tidak nol.
