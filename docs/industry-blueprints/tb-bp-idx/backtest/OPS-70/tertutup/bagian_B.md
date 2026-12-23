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

Input: {1:VOL_PESAN,PEMENUHAN,HARGA}.

**K-202 Potongan dan promo.** Per produk × kanal:
- Potongan (diskon dan markdown) = pendapatan kotor × persen diskon.
- Promo (voucher dan subsidi ongkir ditanggung platform) = (pendapatan kotor − potongan) × persen promo.

Keduanya mengurangi pendapatan, dasar piutang, dan dasar PPN.
Input: {1:DISKON_PCT,PROMO_PCT}.

**K-203 Retur penjualan.**
- Nilai retur per produk × kanal = (pendapatan kotor − potongan − promo) × persen retur, diakui pada bulan penjualan. Mengurangi pendapatan, dasar piutang, dan dasar PPN.
- Unit retur per produk = jumlah atas kanal dari (volume jual kanal × persen retur kanal).
- Unit retur layak jual = unit retur × porsi layak jual kembali; unit ini **kembali ke stok** (K-215). Unit retur rusak = unit retur − unit retur layak; nilainya dibebankan (K-218).

Input: {1:RETUR_PCT,LAYAK_PCT}.

**K-204 Pendapatan neto ritel.** Per produk × kanal = pendapatan kotor − potongan − promo − retur. Pendapatan neto per kanal (jumlah atas produk) adalah dasar piutang (K-90), dasar PPN keluaran (K-80), dasar biaya saluran (K-206), dan dasar komisi lapis umum (K-41).

**K-205 Jasa pemenuhan untuk penjual (jasa pendukung).** Satu lini jasa `v`:
- Pendapatan jasa = volume jasa × tarif per unit jasa × (1 + skenario harga). Tidak diindeks.
- Beban pokok jasa = volume jasa × biaya langsung per unit jasa × **indeks inflasi**.

Pendapatan jasa masuk pendapatan bersih (K-243) dan dikenai PPN keluaran penuh (K-80). Ia dianggap diterima **tunai** bulan itu: tidak menimbulkan piutang, komisi, atau biaya saluran. Beban pokok jasa masuk beban pokok (K-237) dan dibayar tunai: tanpa PPN masukan, utang, atau akrual.
Input: {1:VOL_JASA,TARIF_JASA,BIAYA_JASA_UNIT}.

**K-206 Biaya saluran, garansi, dan beban penjualan khusus E1.**
- Biaya saluran per kanal (gerbang pembayaran) = pendapatan neto kanal (K-204) × persen biaya saluran.
- Beban garansi per produk = pendapatan neto produk itu (jumlah kedua kanal) × persen garansi. Di masukan hanya `elektronik dan rumah tangga`. Tidak ada saldo provisi garansi.
- Beban penjualan khusus = nominal per kanal per bulan, tidak diindeks. Di masukan hanya `penjualan langsung siaran langsung dan homeshop`.

Ketiganya disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tetapi tidak masuk akrual (K-66).
Input: {1:KOMISI_SALURAN_PCT,GARANSI_PCT,BEBAN_JUAL_LAIN}.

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
Input: {1:UKURAN_DROP,PORSI_SENDIRI,DROP_TRIP,KAP_MUAT,KM_TRIP,LITER_KM,HARGA_BBM,PERAWATAN_KM,TOL_TRIP,TARIF_ANGKUT}.

**K-208 Blok E1 yang tidak hidup.** Porsi penjualan ke engine lain, biaya proses yang dikapitalisasi, dan susut penanganan sebelum masuk stok kosong di masukan ini, sehingga nilainya nol.
Input (kosong): {1:PORSI_INTERNAL,BIAYA_PROSES_UNIT,SUSUT_PROSES_PCT}.

### B.2 Engine marketplace (E12)

Satuan jual E12 disebut **unit terjual**: pesanan selesai di kedua kanal marketplace, satuan tayang di kanal iklan penjual. NTB berarti nilai transaksi bruto (K-11). "Hanya kanal AGEN" berarti nol di kanal PRINSIPAL walaupun isiannya diisi, dan sebaliknya.

**K-10 Peran dan pelanggan menurut kontrak.** Per kanal:
- Peran AGEN: pendapatan hanya komisi, insentif volume dari pemasok, dan biaya layanan (K-12). Nilai transaksi bukan pendapatan; uang pembeli menjadi dana titipan (K-22).
- Peran PRINSIPAL: pendapatan bruto penjualan (K-13), dan biaya langsungnya ditanggung sendiri (K-29).
- Pelanggan PENGGUNA: promo dan poin kepada pembeli boleh mengurangi pendapatan, insentif kepada penjual tidak.
- Pelanggan MERCHANT: insentif kepada penjual boleh mengurangi pendapatan, promo dan poin kepada pembeli tidak (K-15a). Ketiga kanal di masukan ini MERCHANT.

Peran dan pelanggan tetap sepanjang horizon.
Input: {2:PERAN,PELANGGAN_KONTRAK}.

**K-11 Unit terjual dan nilai transaksi bruto.** Per kanal:
- Unit terjual setelah skenario = unit terjual × (1 + skenario volume). Tidak dibatasi kapasitas dan tidak dikurangi pembatalan.
- Nilai transaksi per unit setelah skenario = nilai per unit × (1 + skenario harga); nilai pesanan rata-rata di marketplace, tarif per satuan tayang di iklan. Tidak diindeks.
- NTB = unit terjual × nilai transaksi per unit. NTB adalah ukuran skala, bukan pendapatan.
- NTB agen = NTB di kanal AGEN, nol di kanal lain. NTB prinsipal = NTB di kanal PRINSIPAL, nol di kanal lain. Begitu juga unit terjual agen dan unit terjual prinsipal.

Input: {2:VOL_JUAL,HARGA}.

**K-12 Pendapatan peran agen.** Hanya kanal AGEN, per kanal:
- Komisi = NTB agen × tingkat komisi. Dasarnya NTB **sebelum** refund.
- Insentif volume dari pemasok = NTB agen × persen insentif volume (kosong).
- Biaya layanan = unit terjual agen × biaya layanan per pesanan. Tidak diindeks, tidak terkena skenario harga, dan tidak dikurangi saat pesanan dibatalkan.

Komisi neto = komisi + insentif volume − komisi batal (K-14). Angka ini dipakai di K-22, K-23, dan K-80.
Input: {2:TAKE_RATE,INSENTIF_PCT,LAYANAN_UNIT}.

**K-13 Pendapatan peran prinsipal (iklan penjual).** Hanya kanal PRINSIPAL: penjualan bruto = NTB prinsipal, sebelum refund, promo, dan insentif. Diakui pada bulan iklan ditayangkan; saldo iklan prabayar (K-26) tidak menunda atau menambah pengakuan.

**K-14 Pembatalan dan refund.** Per kanal:
- Nilai refund = NTB × tingkat pembatalan (semua kanal).
- Refund agen = nilai refund di kanal AGEN. Refund agen **tidak** mengurangi pendapatan. Yang mengurangi pendapatan hanya komisi batal = refund agen × tingkat komisi × porsi komisi yang dibalik.
- Refund prinsipal = nilai refund di kanal PRINSIPAL. Seluruhnya mengurangi pendapatan.

Refund agen mengalir lewat piutang refund dan dana titipan (K-21, K-22), dan mengurangi nilai ditagih (K-20) serta utang kepada penjual (K-23).
Input: {2:REFUND_PCT,PORSI_KOMISI_BALIK}.

**K-15 Poin loyalitas.** Per kanal:
- Poin diterbitkan = NTB × persen poin diterbitkan.
- Poin ditebus = saldo liabilitas poin **akhir bulan lalu** × persen ditebus.
- Poin kedaluwarsa = saldo liabilitas poin akhir bulan lalu × persen kedaluwarsa.
- Liabilitas poin akhir = saldo bulan lalu + poin diterbitkan − poin ditebus − poin kedaluwarsa.
- Pendapatan poin kedaluwarsa = poin kedaluwarsa bulan itu, masuk pendapatan kanal itu (K-15a butir 5).

Poin ditebus mengurangi liabilitas melawan kas, tanpa lewat laba rugi dan tanpa PPN. Kanal iklan tidak menerbitkan poin.
Input: {2:POIN_PCT,TEBUS_POIN_PCT,HANGUS_POIN_PCT}.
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
Input: {2:PROMO_PCT,INSENTIF_MITRA_PCT}.

**K-16 Pendapatan neto E12.** Pendapatan neto per kanal = pendapatan sebelum imbalan − pengurang pendapatan (K-15a butir 5 dan 6). Angka ini adalah dasar komisi lapis umum (K-41) dan dasar penjualan internal (K-242). Ia **bukan** dasar piutang (K-90, memakai tagihan kredit K-20) dan **bukan** dasar PPN keluaran (K-80).

**K-17 Kuota blok.** Kuota maksimum kanal iklan hanya dipakai untuk cek (memo): ia tidak membatasi unit atau pendapatan.
Input: {2:KUOTA_MAKS}.

**K-18 Beban penjualan khusus E12.** Nominal per kanal per bulan, tidak diindeks. Di masukan hanya `marketplace barang konsumen`. Disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tidak masuk akrual.
Input: {2:BEBAN_JUAL_LAIN}.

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
Input: {2:PORSI_KREDIT}, L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-21 Refund dibayar dan piutang refund.** Hanya kanal AGEN, per kanal:
- Refund dibayar kepada pembeli = refund agen (K-14) × (1 − porsi kredit).
- Saldo piutang refund dari penjual = refund dibayar bulan itu × hari menunggu kredit refund ÷ hari kalender. Dihitung ulang tiap bulan.
- Refund dikonfirmasi = piutang refund akhir bulan lalu + refund dibayar bulan itu − piutang refund akhir bulan itu.

Piutang refund adalah aset operasi lain engine (K-95).
Input: {2:HARI_REFUND}.
Saldo awal: L2.E12.PIUT_REFUND per kanal.

**K-22 Dana titipan (dana penjual belum dicairkan).** Hanya kanal AGEN, per kanal, berurutan:
1. Dana pembeli diterima = NTB agen × (1 − porsi kredit).
2. Komisi dipotong dari dana titipan = komisi neto (K-12) × (1 − porsi kredit).
3. Target saldo akhir = (dana diterima − komisi dipotong) × hari dana tertahan ÷ hari kalender.
4. Pencairan ke penjual = saldo dana titipan akhir bulan lalu + dana diterima − refund dikonfirmasi (K-21) − komisi dipotong − target saldo akhir, **minimal nol**.
5. Saldo dana titipan akhir = saldo bulan lalu + dana diterima − pencairan − refund dikonfirmasi − komisi dipotong. Bila pencairan tidak terpotong batas nol, saldo akhir sama dengan target butir 3.

Biaya layanan tidak masuk dana titipan. Dana titipan adalah liabilitas operasi lain engine (K-96).
Input: {2:HARI_TITIP}.
Saldo awal: L2.E12.DANA_TITIPAN per kanal.

**K-23 Utang kepada penjual atas penjualan kredit.** Hanya kanal AGEN, per kanal:
- Kewajiban baru = (NTB agen − refund agen − komisi neto) × porsi kredit.
- Pembayaran dari kas operasi = utang akhir bulan lalu + kewajiban baru − kewajiban baru × hari utang ÷ hari kalender, **minimal nol**.
- Saldo akhir = saldo bulan lalu + kewajiban baru − pembayaran. Bila tidak terpotong batas nol, saldo akhir = kewajiban baru × hari utang ÷ hari kalender.

Liabilitas operasi lain engine (K-96).
Input: {2:HARI_UTANG_PEMASOK}.
Saldo awal: L2.E12.UTANG_PEMASOK per kanal.

**K-24 Kas dibatasi di rekening penampung.** Per kanal:
- Saldo akhir = saldo akhir bulan lalu + porsi penampung × (dana diterima − pencairan ke penjual − komisi dipotong (K-22) − refund dibayar (K-21) + setoran dana titipan jangka panjang − pemakaiannya (K-25)).
- Porsi penampung = 1 di kedua kanal marketplace dan kosong di kanal iklan.
- Yang mengurangi kas dibatasi adalah refund **dibayar**, bukan refund dikonfirmasi.

Kas dibatasi adalah aset tersendiri di jumlah aset (K-102): bukan kas dan setara kas, dan bukan aset modal kerja. Kenaikannya mengurangi arus kas operasi (K-103). Saldo dompet (K-27) tidak masuk di sini.
Input: {2:PORSI_PENAMPUNG}.
Saldo awal: L2.E12.KAS_DIBATASI_E per kanal.

**K-25 Dana titipan jangka panjang (tidak hidup).** Dana dipakai = yang lebih kecil antara (saldo bulan lalu + setoran) dan (NTB prinsipal × porsi harga dibayar dari dana itu); saldo akhir = saldo bulan lalu + setoran − dipakai. Seluruhnya nol.
Input (kosong): {2:SETORAN_JAMAAH,PORSI_JAMAAH}.
Saldo awal: L2.E12.DANA_JAMAAH (nol).

**K-26 Saldo iklan prabayar penjual.** Hanya kanal PRINSIPAL, dan hanya bagian yang **tidak dijual kredit**; bagian kredit ditagih kemudian dan menjadi piutang (K-20, K-90). Dua langkah:
1. NTB prinsipal yang tidak dijual kredit, bulan itu = NTB prinsipal (K-11, sebelum refund, promo, dan insentif) × (1 − porsi kredit kanal bulan itu). Kanal AGEN nol.
2. Saldo akhir bulan = angka langkah 1 untuk **bulan berikut** (K-03; di Maret angka Maret sendiri) × hari cakupan saldo ÷ hari kalender **bulan itu**.

Januari: 850 juta × (1 − 30%) = 595 juta; 595 juta × 15 ÷ 31 = 287.903.225,81. Dihitung ulang tiap bulan, tanpa PPN, dan **tidak** dikurangi porsi penjualan internal.

**Saldo pembuka** (480 juta) masih disusun menurut cara lama, yaitu atas seluruh NTB prinsipal tanpa dikurangi porsi kredit. Pakai apa adanya; jangan dikoreksi. Penurunan saldo di Januari, dari saldo pembuka ke saldo langkah 2, seluruhnya mengurangi arus kas operasi dan kas Januari. Jadi kas Januari memuat penyesuaian **sekali** akibat perbedaan cara itu, bukan hanya gerak usaha bulan itu. Arahnya berlawanan dengan penyesuaian piutang pembuka di K-90. Februari dan Maret tidak memuat penyesuaian. Laba tidak terpengaruh.

Liabilitas operasi lain engine (K-96); berbeda dari uang muka pelanggan lapis umum (K-93).
Input: {2:HARI_MUKA}, {2:PORSI_KREDIT}.
Saldo awal: L2.E12.UM_PELANGGAN per kanal.

**K-27 Saldo dompet pembeli.** Per kanal = NTB × porsi transaksi dibayar lewat dompet × hari saldo mengendap ÷ hari kalender. Dihitung ulang tiap bulan. Liabilitas operasi lain engine (K-96).
Input: {2:DOMPET_PCT,HARI_DOMPET}.
Saldo awal: L2.E12.LIAB_DOMPET per kanal.

**K-27a Pajak dipungut dari penjual.** Per kanal:
- Pungutan dipungut = NTB × persen pungutan. Bukan pendapatan dan tanpa PPN.
- Setoran = utang pungutan akhir bulan lalu + pungutan dipungut − pungutan dipungut × hari ditahan ÷ hari kalender, **minimal nol**.
- Utang pungutan akhir = saldo bulan lalu + pungutan dipungut − setoran.

Liabilitas operasi lain engine (K-96).
Input: {2:PUNGUTAN_PCT,HARI_SETOR_PUNGUTAN}.
Saldo awal: L2.E12.UTANG_PUNGUTAN per kanal.

### C.2 Engine ritel (E1): kapasitas dan kegiatan gudang

**K-210 Jam tersedia dan kapasitas aktivitas.** Per aktivitas `s`:
- Jam lini tersedia = hari kerja (K-05) × shift per hari × jam efektif per shift × jumlah lini × (1 − persen henti).
- Kapasitas unit per bulan = jam lini tersedia × kapasitas unit per jam per lini.

Input: {1:SHIFT,JAM_SHIFT,LINI,HENTI_PCT,KAP_JAM}.

**K-211 Unit yang ditangani.** Per produk × aktivitas = unit dibeli bulan itu (K-215, **sebelum** dikurangi selisih terima) × porsi arus masuk aktivitas + unit terjual produk (sebelum retur) × porsi arus keluar + unit retur produk (layak dan rusak) × porsi arus retur. Porsi yang kosong berarti aktivitas itu tidak menangani arus tersebut.
Input: {1:BOBOT_MASUK,BOBOT_KELUAR,BOBOT_RETUR}.

**K-212 Jam alat, jam orang, dan utilisasi.**
- Jam alat per aktivitas = jumlah atas produk dari (unit ditangani × jam alat per unit). Jam orang per aktivitas dihitung sama dengan jam orang per unit.
- Jam alat per produk dan jam orang per produk = jumlah yang sama atas semua aktivitas.
- Kebutuhan operator aktivitas = operator per lini × jumlah lini × shift. Jam orang tersedia = kebutuhan operator × jam efektif per shift × hari kerja (tanpa faktor henti).
- Utilisasi aktivitas = yang **terbesar** dari tiga rasio: jam alat ÷ jam lini tersedia; jumlah unit ditangani ÷ kapasitas unit; jam orang ÷ jam orang tersedia. Boleh di atas 1.
- Utilisasi penentu = utilisasi tertinggi di antara kelima aktivitas.

Jumlah pekerja harian E1 hanya dipakai cek kecukupan operator (memo); ia **tidak** menentukan upah (K-52).
Input: {1:JAM_MESIN_UNIT,JAM_ORANG_UNIT,ORANG_PER_LINI,HC_HARIAN}.

**K-213 Ruang simpan.** Ruang terpakai per produk = stok **akhir** bulan itu dalam unit (K-215) × ruang per unit. Utilisasi ruang = jumlah ruang terpakai ÷ kapasitas ruang simpan.
Input: {1:RUANG_UNIT,KAP_RUANG}.

---
