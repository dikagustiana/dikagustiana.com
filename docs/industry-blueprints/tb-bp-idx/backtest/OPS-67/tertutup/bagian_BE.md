## B. Kanal, peran, volume, dan pendapatan

Satuan jual engine adalah **unit terjual**: tiket, kamar-malam, peserta tur, atau dokumen, dihitung pada saat terbit atau berangkat. Semua hitungan per kanal `c`. Setiap kanal punya satu **peran** (AGEN atau PRINSIPAL) dan satu **pelanggan menurut kontrak** (PENGGUNA atau MERCHANT). Kalimat "hanya kanal AGEN" berarti nilainya nol di kanal berperan PRINSIPAL walau isiannya diisi, dan sebaliknya. Singkatan NTB berarti nilai transaksi bruto (K-11).

**K-10 Peran dan pelanggan menurut kontrak.** Per kanal:
- Peran AGEN: pendapatan hanya komisi, insentif volume dari pemasok, dan biaya layanan (K-12). Nilai transaksi bukan pendapatan; uang pelanggan yang dibayar tunai menjadi dana titipan (K-22).
- Peran PRINSIPAL: pendapatan bruto penjualan paket (K-13); blok kuota dibeli dan dibebankan (K-28, K-28a), dan biaya tur ditanggung (K-29).
- Pelanggan PENGGUNA: promo dan poin kepada pengguna akhir boleh mengurangi pendapatan, insentif kepada mitra tidak. Pelanggan MERCHANT: sebaliknya (K-15a).

Nilai teks wajib ditulis persis `AGEN`, `PRINSIPAL`, `PENGGUNA`, atau `MERCHANT` (cara menulisnya di bagian P). Peran dan pelanggan menurut kontrak tetap sepanjang horizon.
Input: L3.OPS67.PERAN_KANAL (mengisi L2.E12.PERAN), L3.OPS67.PELANGGAN_KONTRAK_KANAL (mengisi L2.E12.PELANGGAN_KONTRAK). Jangan mengisi L2.E12.PERAN dan L2.E12.PELANGGAN_KONTRAK.

**K-11 Unit terjual dan nilai transaksi bruto.** Per kanal:
- Unit terjual = unit pesanan terkonfirmasi × (1 + skenario volume). Inilah "unit terjual" lapis umum (K-40). Unit terjual sama untuk kedua peran, tidak dibatasi kuota atau kapasitas, dan tidak dikurangi pembatalan.
- Nilai transaksi per unit setelah skenario = nilai transaksi per unit × (1 + skenario harga). Nilai per unit adalah harga yang dibayar pelanggan sebelum promo, tanpa PPN, tanpa pungutan pihak ketiga, dan tanpa biaya layanan. Tidak diindeks.
- NTB = unit terjual × nilai transaksi per unit setelah skenario. NTB adalah ukuran skala, bukan pendapatan.
- NTB agen = NTB di kanal AGEN (nol di kanal PRINSIPAL). NTB prinsipal = NTB di kanal PRINSIPAL (nol di kanal AGEN). Begitu juga unit terjual agen dan unit terjual prinsipal.

Input: L3.OPS67.VOL_PESANAN (mengisi L2.E12.VOL_JUAL), L3.OPS67.HARGA_JUAL_UNIT (mengisi L2.E12.HARGA). Jangan mengisi L2.E12.VOL_JUAL dan L2.E12.HARGA.

**K-12 Pendapatan peran agen.** Hanya kanal AGEN, per kanal:
- Komisi = NTB agen × tingkat komisi.
- Insentif volume dari pemasok = NTB agen × persen insentif volume.
- Biaya layanan dan perubahan = unit terjual agen × biaya layanan per unit. Tidak diindeks dan tidak terkena skenario harga.

Dasar komisi dan insentif adalah NTB **sebelum** refund. Komisi neto = komisi + insentif volume − komisi batal (K-14); angka ini dipakai di K-22, K-23, dan K-80.
Input: L3.OPS67.TAKE_RATE_KONTRAK (mengisi L2.E12.TAKE_RATE), L3.OPS67.INSENTIF_VOLUME_PCT (mengisi L2.E12.INSENTIF_PCT), L3.OPS67.BIAYA_LAYANAN_UNIT (mengisi L2.E12.LAYANAN_UNIT). Jangan mengisi L2.E12.TAKE_RATE, L2.E12.INSENTIF_PCT, dan L2.E12.LAYANAN_UNIT.

**K-13 Pendapatan peran prinsipal.** Hanya kanal PRINSIPAL: penjualan paket = NTB prinsipal, bruto (sebelum refund, promo, dan poin). Diakui pada bulan unit terjual (berangkat atau menginap). Uang muka pelanggan (K-26) dan dana jamaah (K-25) tidak menunda pengakuan.

**K-14 Pembatalan dan refund.** Per kanal:
- Nilai refund = NTB × tingkat pembatalan (semua kanal).
- Refund agen = nilai refund di kanal AGEN. Refund agen **tidak** mengurangi pendapatan. Yang mengurangi pendapatan hanya komisi batal = refund agen × tingkat komisi × porsi komisi yang dibalik pemasok. Insentif volume tidak dibalik. Refund agen mengalir lewat piutang refund dan dana titipan (K-21, K-22) dan mengurangi nilai ditagih (K-20) serta kewajiban kepada pemasok (K-23).
- Refund paket prinsipal = nilai refund di kanal PRINSIPAL. Seluruhnya mengurangi pendapatan.
- Unit yang dibatalkan kembali ke blok (K-28).

Input: L3.OPS67.TINGKAT_BATAL (mengisi L2.E12.REFUND_PCT), L3.OPS67.PORSI_KOMISI_DIBALIK (mengisi L2.E12.PORSI_KOMISI_BALIK). Jangan mengisi L2.E12.REFUND_PCT dan L2.E12.PORSI_KOMISI_BALIK.

**K-15 Poin loyalitas.** Per kanal, semua peran:
- Poin diterbitkan = NTB × persen poin diterbitkan.
- Poin ditebus = saldo liabilitas poin **akhir bulan lalu** × persen ditebus.
- Poin kedaluwarsa = saldo liabilitas poin akhir bulan lalu × persen kedaluwarsa.
- Liabilitas poin akhir = saldo bulan lalu + poin diterbitkan − poin ditebus − poin kedaluwarsa.
- Pendapatan poin kedaluwarsa = poin kedaluwarsa bulan itu, masuk pendapatan kanal itu (K-15a butir 5).

Poin ditebus mengurangi liabilitas melawan kas, tanpa lewat laba rugi dan tanpa PPN. Poin diterbitkan adalah imbalan kepada pengguna akhir: lawannya pengurang pendapatan atau beban promo menurut K-15a. Liabilitas poin adalah liabilitas operasi lain engine (K-96).
Input: L3.OPS67.POIN_TERBIT_PCT (mengisi L2.E12.POIN_PCT), L3.OPS67.TEBUS_POIN_L3 (mengisi L2.E12.TEBUS_POIN_PCT), L3.OPS67.HANGUS_POIN_L3 (mengisi L2.E12.HANGUS_POIN_PCT). Jangan mengisi L2.E12.POIN_PCT, L2.E12.TEBUS_POIN_PCT, dan L2.E12.HANGUS_POIN_PCT.
Saldo awal: L2.E12.LIAB_POIN per kanal.

**K-15a Promo, insentif mitra, pengurang pendapatan, dan beban promo.** Per kanal, semua peran, berurutan:
1. Promo kepada pengguna akhir = NTB × persen promo.
2. Insentif kepada merchant atau mitra = NTB × persen insentif mitra.
3. Imbalan kepada pengguna akhir = promo (butir 1) + poin diterbitkan (K-15).
4. Imbalan kepada pelanggan menurut kontrak: di kanal PENGGUNA = imbalan kepada pengguna akhir (butir 3); di kanal MERCHANT = insentif mitra (butir 2).
5. Pendapatan sebelum imbalan = komisi + insentif volume + biaya layanan (K-12) + penjualan paket (K-13) + pendapatan poin kedaluwarsa (K-15) − komisi batal − refund paket prinsipal (K-14).
6. Pengurang pendapatan = yang **lebih kecil** antara imbalan kepada pelanggan menurut kontrak (butir 4) dan pendapatan sebelum imbalan (butir 5; bila butir 5 negatif, dipakai nol). Jadi pengurang tidak pernah membuat pendapatan kanal negatif.
7. Beban promo = imbalan kepada pengguna akhir (butir 3) + insentif mitra (butir 2) − pengurang pendapatan (butir 6). Isinya imbalan kepada pihak yang bukan pelanggan menurut kontrak, ditambah kelebihan imbalan di atas pendapatan kanal.

Beban promo disajikan di beban penjualan (K-44). Ia **tidak** masuk dasar PPN masukan, utang lain-lain, atau akrual (K-81, K-92, K-66). Promo dan insentif mitra dibayar dari kas operasi bulan itu, tidak lewat dana titipan; poin diterbitkan tidak dibayar tunai tetapi menambah liabilitas poin (K-15).
Input: L3.OPS67.PROMO_PENGGUNA_PCT (mengisi L2.E12.PROMO_PCT), L3.OPS67.INSENTIF_MITRA_L3 (mengisi L2.E12.INSENTIF_MITRA_PCT). Jangan mengisi L2.E12.PROMO_PCT dan L2.E12.INSENTIF_MITRA_PCT.

**K-16 Pendapatan neto dan pendapatan bersih.** Pendapatan neto per kanal = pendapatan sebelum imbalan − pengurang pendapatan (K-15a butir 5 dan 6). Pendapatan bersih di laporan = jumlah pendapatan neto semua kanal. Pendapatan neto per kanal adalah dasar komisi lapis umum (K-41), tetapi **bukan** dasar piutang (K-90, memakai tagihan kredit K-20) dan **bukan** dasar PPN keluaran (K-80). Tidak ada pendapatan sampingan dan tidak ada penjualan internal (K-17).

**K-17 Blok dan isian yang tidak memengaruhi laporan.**
- Porsi penjualan ke engine lain dalam paket: kosong (netral).
- Kuota blok maksimum menurut kontrak: hanya cek pembelian blok terhadap kuota (memo, bagian O). Pembelian blok tidak dibatasi kuota.

Input: L2.E12.PORSI_INTERNAL (kosong), L3.OPS67.KUOTA_BLOK (mengisi L2.E12.KUOTA_MAKS; jangan mengisi L2.E12.KUOTA_MAKS).

**K-18 Beban penjualan khusus engine.** Nominal rupiah per kanal per bulan, diisi langsung dan tidak diindeks. Disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tetapi tidak masuk akrual (K-66). Bersama beban promo (K-15a) ia membentuk beban penjualan engine; hanya bagian nominal ini yang ber-PPN dan menimbulkan utang.
Input: L2.E12.BEBAN_JUAL_LAIN.

---

## C. Dana pelanggan, tagihan, dan kewajiban kepada pemasok

Bagian ini tidak mengubah laba; ia membentuk saldo neraca engine. "Porsi kredit" adalah bagian nilai yang ditagihkan kepada pelanggan korporat berkredit; sisanya (1 − porsi kredit) dibayar pelanggan pada saat pemesanan. Semua saldo yang dihitung ulang dari hari memakai hari kalender **bulan itu** (K-05).

**K-20 Nilai ditagih, tagihan kredit, dan penerimaan tunai.** Per kanal:
- Nilai ditagih = NTB − nilai refund (K-14) + biaya layanan (K-12).
- Tagihan kredit = nilai ditagih × porsi kredit, tanpa PPN.
- PPN di dalam tagihan kredit = dasar PPN keluaran kanal itu (K-80) × porsi kredit × porsi kena PPN kanal itu × tarif PPN. Di kanal AGEN dasar PPN itu hanya komisi neto + biaya layanan, jadi bagian pemasok di dalam NTB tidak menambah PPN.
- Tagihan kredit + PPN di dalam tagihan kredit adalah nilai yang menjadi dasar piutang usaha lapis umum (K-90).
- Penerimaan tunai dari pelanggan = (NTB + biaya layanan) × (1 − porsi kredit). Penerimaan ini **tidak** dikurangi refund dan hanya dipakai sebagai dasar biaya pembayaran (K-29a).

Input: L3.OPS67.PORSI_KREDIT_KORPORAT (mengisi L2.E12.PORSI_KREDIT; jangan mengisi L2.E12.PORSI_KREDIT).

**K-21 Refund dibayar dan piutang refund.** Hanya kanal AGEN, per kanal:
- Refund dibayar kepada pelanggan = refund agen (K-14) × (1 − porsi kredit). Refund atas bagian kredit berupa nota kredit dan sudah mengurangi nilai ditagih (K-20).
- Saldo piutang refund dari pemasok = refund dibayar bulan itu × hari menunggu kredit refund ÷ hari kalender. Dihitung ulang tiap bulan.
- Refund dikonfirmasi pemasok = piutang refund akhir bulan lalu + refund dibayar bulan itu − piutang refund akhir bulan itu.

Piutang refund adalah aset operasi lain engine (K-95).
Input: L3.OPS67.HARI_REFUND_PEMASOK (mengisi L2.E12.HARI_REFUND; jangan mengisi L2.E12.HARI_REFUND).
Saldo awal: L2.E12.PIUT_REFUND per kanal.

**K-22 Dana titipan pelanggan.** Hanya kanal AGEN, per kanal, berurutan:
1. Dana pelanggan diterima = NTB agen × (1 − porsi kredit).
2. Komisi dipotong dari dana titipan = komisi neto (K-12) × (1 − porsi kredit).
3. Target saldo akhir = (dana diterima − komisi dipotong) × hari dana titipan tertahan ÷ hari kalender.
4. Setoran ke pemasok = saldo dana titipan akhir bulan lalu + dana diterima − refund dikonfirmasi (K-21) − komisi dipotong − target saldo akhir, **minimal nol**.
5. Saldo dana titipan akhir = saldo bulan lalu + dana diterima − setoran ke pemasok − refund dikonfirmasi − komisi dipotong. Bila setoran tidak terpotong batas nol, saldo akhir sama dengan target butir 3.

Biaya layanan tidak masuk dana titipan. Dana titipan adalah liabilitas operasi lain engine (K-96).
Input: L3.OPS67.HARI_TITIP_L3 (mengisi L2.E12.HARI_TITIP; jangan mengisi L2.E12.HARI_TITIP).
Saldo awal: L2.E12.DANA_TITIPAN per kanal.

**K-23 Utang pemasok atas penjualan kredit.** Hanya kanal AGEN, per kanal:
- Kewajiban baru = (NTB agen − refund agen − komisi neto) × porsi kredit.
- Setoran dari kas operasi = utang akhir bulan lalu + kewajiban baru − kewajiban baru × hari utang pemasok ÷ hari kalender, **minimal nol**.
- Saldo utang pemasok akhir = saldo bulan lalu + kewajiban baru − setoran. Bila setoran tidak terpotong batas nol, saldo akhir = kewajiban baru × hari utang pemasok ÷ hari kalender.

Liabilitas operasi lain engine (K-96).
Input: L3.OPS67.HARI_UTANG_PEMASOK_L3 (mengisi L2.E12.HARI_UTANG_PEMASOK; jangan mengisi L2.E12.HARI_UTANG_PEMASOK).
Saldo awal: L2.E12.UTANG_PEMASOK per kanal.

**K-24 Kas dibatasi di rekening penampung.** Per kanal:
- Saldo akhir = saldo akhir bulan lalu + porsi penampung × (dana diterima − setoran ke pemasok − komisi dipotong (K-22) − refund dibayar (K-21) + setoran jamaah − dana jamaah dipakai (K-25)).
- Porsi penampung = 1 bila kanal memakai rekening penampung; kosong bila tidak (dana mengambang tetap kas biasa).
- Perhatikan: yang mengurangi kas dibatasi adalah refund **dibayar**, bukan refund dikonfirmasi; komisi dipotong dipindah ke rekening operasi.

Penyajian: kas dibatasi adalah aset tersendiri di jumlah aset (K-102), bukan kas dan setara kas, dan bukan aset modal kerja. Kenaikannya mengurangi arus kas operasi (K-103).
Input: L3.OPS67.PORSI_PENAMPUNG_L3 (mengisi L2.E12.PORSI_PENAMPUNG; jangan mengisi L2.E12.PORSI_PENAMPUNG).
Saldo awal: L2.E12.KAS_DIBATASI_E per kanal.

**K-25 Dana jamaah ibadah.** Per kanal:
- Setoran tabungan jamaah: nominal per bulan, diisi langsung.
- Dana jamaah dipakai = yang **lebih kecil** antara (saldo dana jamaah akhir bulan lalu + setoran bulan itu) dan (NTB prinsipal × porsi harga paket dibayar dari dana jamaah).
- Saldo dana jamaah akhir = saldo bulan lalu + setoran − dana dipakai.

Dana jamaah adalah liabilitas operasi lain engine (K-96). Pemakaiannya tidak mengubah pendapatan (pendapatan tetap K-13).
Input: L2.E12.SETORAN_JAMAAH, L3.OPS67.PORSI_JAMAAH_L3 (mengisi L2.E12.PORSI_JAMAAH; jangan mengisi L2.E12.PORSI_JAMAAH).
Saldo awal: L2.E12.DANA_JAMAAH per kanal.

**K-26 Uang muka pelanggan atas keberangkatan berikutnya.** Dasarnya hanya bagian NTB prinsipal yang **tidak dijual kredit** = NTB prinsipal × (1 − porsi kredit kanal itu, K-20); bagian kredit baru ditagih lewat piutang (K-90), jadi tidak menimbulkan uang muka. Per kanal = dasar itu untuk **bulan berikut** (NTB dan porsi kredit bulan berikut) × hari pelanggan membayar sebelum berangkat ÷ hari kalender **bulan itu**. Di Maret dipakai dasar Maret (K-03). Di masukan ini porsi kredit kedua kanal PRINSIPAL kosong, jadi dasarnya sama dengan seluruh NTB prinsipal. Dihitung ulang tiap bulan; nol di kanal AGEN; tanpa PPN. Liabilitas operasi lain engine (K-96); berbeda dari uang muka pelanggan lapis umum (K-93).
Input: L3.OPS67.HARI_MUKA_BAYAR (mengisi L2.E12.HARI_MUKA; jangan mengisi L2.E12.HARI_MUKA).
Saldo awal: L2.E12.UM_PELANGGAN per kanal.

**K-27 Saldo dompet pelanggan.** Per kanal = NTB × porsi transaksi dibayar lewat dompet × hari saldo mengendap ÷ hari kalender. Dihitung ulang tiap bulan. Liabilitas operasi lain engine (K-96); tidak masuk kas dibatasi.
Input: L3.OPS67.DOMPET_PCT_L3 (mengisi L2.E12.DOMPET_PCT), L3.OPS67.HARI_DOMPET_L3 (mengisi L2.E12.HARI_DOMPET). Jangan mengisi L2.E12.DOMPET_PCT dan L2.E12.HARI_DOMPET.
Saldo awal: L2.E12.LIAB_DOMPET per kanal.

**K-27a Pungutan pihak ketiga dan pajak tiket.** Per kanal:
- Pungutan dipungut = NTB × persen pungutan. Dipungut di luar NTB atas nama pihak lain; bukan pendapatan dan tanpa PPN.
- Setoran pungutan = utang pungutan akhir bulan lalu + pungutan dipungut − pungutan dipungut × hari ditahan ÷ hari kalender, **minimal nol**.
- Utang pungutan akhir = saldo bulan lalu + pungutan dipungut − setoran.

Liabilitas operasi lain engine (K-96).
Input: L3.OPS67.PUNGUTAN_TIKET_PCT (mengisi L2.E12.PUNGUTAN_PCT), L3.OPS67.HARI_SETOR_PUNGUTAN_L3 (mengisi L2.E12.HARI_SETOR_PUNGUTAN). Jangan mengisi L2.E12.PUNGUTAN_PCT dan L2.E12.HARI_SETOR_PUNGUTAN.
Saldo awal: L2.E12.UTANG_PUNGUTAN per kanal.

---

## D. Persediaan blok kuota dan biaya langsung

**K-28 Unit blok kuota.** Per kanal, berurutan:
1. Unit blok dipakai = unit terjual prinsipal (K-11) × (1 − tingkat pembatalan). Di kanal AGEN nol.
2. Unit hangus = stok blok akhir bulan lalu × porsi hangus.
3. Target stok akhir = unit dipakai **bulan berikut** (K-03) × hari stok blok ÷ hari kalender **bulan itu**.
4. Pembelian blok (unit) = unit dipakai + unit hangus + target stok akhir − stok akhir bulan lalu, **minimal nol**.
5. Stok blok akhir = stok bulan lalu + pembelian − unit dipakai − unit hangus.

Hitungan ini berlaku di **semua** kanal, termasuk kanal AGEN: stok blok kanal AGEN tidak pernah terpakai, tetapi tetap bisa hangus.
Input: L3.OPS67.HANGUS_BLOK_PCT (mengisi L2.E12.HANGUS_PCT), L3.OPS67.HARI_STOK_BLOK_L3 (mengisi L2.E12.HARI_STOK_BLOK). Jangan mengisi L2.E12.HANGUS_PCT dan L2.E12.HARI_STOK_BLOK.
Saldo awal: stok blok per kanal (L2.E12.STOK_UNIT).

**K-28a Nilai blok: rata-rata tertimbang bulanan.** Per kanal:
- Harga beli setelah skenario = tarif net blok × (1 + skenario bahan). Tanpa PPN dan tidak diindeks.
- Nilai pembelian blok = pembelian blok (unit, K-28) × harga beli setelah skenario.
- Harga rata-rata = (saldo Rp blok akhir bulan lalu + nilai pembelian) ÷ (stok akhir bulan lalu + pembelian unit). Pembagi ini wajib tidak nol di **setiap** kanal (bagian P).
- Beban pokok blok terjual = unit dipakai × harga rata-rata.
- Kerugian blok hangus = unit hangus × harga rata-rata. Masuk beban pokok (K-37).
- Saldo Rp blok akhir = saldo bulan lalu + nilai pembelian − beban pokok blok terjual − kerugian blok hangus.

Nilai pembelian blok adalah dasar PPN masukan engine dan dasar utang biaya langsung (K-29c), bukan "pembelian bahan" lapis umum (K-91).
Input: L3.OPS67.HARGA_BELI_NET (mengisi L2.E12.HARGA_BELI; jangan mengisi L2.E12.HARGA_BELI).
Saldo awal: saldo Rp blok per kanal (L2.E12.SALDO_BLOK) dan stok blok (L2.E12.STOK_UNIT), dua-duanya diisi.

**K-28b Deposit kepada pemasok.** Per kanal:
- Deposit dibayar: nominal per bulan, dibayar tunai, tanpa PPN.
- Deposit dipakai = yang **lebih kecil** antara (saldo deposit akhir bulan lalu + deposit dibayar bulan itu) dan (nilai pembelian blok × porsi pembelian dilunasi deposit).
- Saldo deposit akhir = saldo bulan lalu + dibayar − dipakai.

Deposit adalah aset operasi lain engine (K-95). Deposit dipakai mengurangi dasar utang biaya langsung (K-29c), tetapi tidak mengurangi dasar PPN masukan.
Input: L2.E12.DEPOSIT_BAYAR, L3.OPS67.PORSI_DEPOSIT_BLOK (mengisi L2.E12.PORSI_DEPOSIT; jangan mengisi L2.E12.PORSI_DEPOSIT).
Saldo awal: L2.E12.DEPOSIT per kanal.

**K-29 Biaya tur dan biaya pihak ketiga.** Per kanal:
- Biaya tur dan akomodasi = (jumlah biaya per unit semua komponen) × unit blok dipakai (K-28 butir 1) × indeks inflasi × (1 + skenario bahan). Karena memakai unit blok dipakai, biaya tur nol di kanal AGEN walau biaya per unitnya diisi.
- Biaya pihak ketiga (visa, asuransi, dokumen) = unit terjual (K-11, **kedua** peran, sebelum pembatalan) × biaya per unit × indeks inflasi. Tidak terkena skenario bahan.

Keduanya masuk beban pokok (K-37), dasar PPN masukan engine, dan dasar utang biaya langsung (K-29c).
Input: L3.OPS67.BIAYA_TUR_KOMPONEN (mengisi L2.E12.BIAYA_UNIT), L3.OPS67.PIHAK3_PER_UNIT (mengisi L2.E12.PIHAK3_UNIT). Jangan mengisi L2.E12.BIAYA_UNIT dan L2.E12.PIHAK3_UNIT.

**K-29a Biaya pembayaran, kompensasi, selisih tarif, dan kerugian penipuan.** Per kanal, tidak diindeks:
- Biaya kartu dan gerbang pembayaran = penerimaan tunai dari pelanggan (K-20) × persen biaya kartu.
- Kompensasi keluhan = NTB × persen kompensasi.
- Selisih tarif pemasok = NTB agen × persen selisih (hanya kanal AGEN).
- Kerugian penipuan dan chargeback = NTB × persen kerugian.

Keempatnya masuk beban pokok (K-37) dan dibayar tunai bulan itu: tanpa PPN masukan, tanpa utang, dan tanpa akrual.
Input: L3.OPS67.BIAYA_KARTU_PCT (mengisi L2.E12.KARTU_PCT), L3.OPS67.KOMP_KELUHAN_PCT (mengisi L2.E12.KOMP_PCT), L3.OPS67.SELISIH_TARIF_L3 (mengisi L2.E12.SELISIH_PCT), L3.OPS67.FRAUD_PCT_L3 (mengisi L2.E12.FRAUD_PCT). Jangan mengisi L2.E12.KARTU_PCT, L2.E12.KOMP_PCT, L2.E12.SELISIH_PCT, dan L2.E12.FRAUD_PCT.

**K-29b Uang muka operasional pemandu (kasbon).** Saldo per kanal = biaya tur bulan itu (K-29) × hari kasbon belum dipertanggungjawabkan ÷ hari kalender. Dihitung ulang tiap bulan, tanpa PPN. Aset operasi lain engine (K-95).
Input: L3.OPS67.HARI_KASBON_L3 (mengisi L2.E12.HARI_KASBON; jangan mengisi L2.E12.HARI_KASBON).
Saldo awal: L2.E12.UM_PEMANDU per kanal.

**K-29c Utang biaya langsung dan dasar PPN masukan engine.**
- Saldo utang pemasok blok dan biaya langsung per kanal = (nilai pembelian blok − deposit dipakai + biaya tur + biaya pihak ketiga) × (1 + tarif PPN × porsi PPN masukan) × hari utang biaya ÷ hari kalender. Dihitung ulang tiap bulan; termasuk PPN. Liabilitas operasi lain engine (K-96).
- Dasar PPN masukan engine = jumlah semua kanal dari (nilai pembelian blok + biaya tur + biaya pihak ketiga). Deposit dipakai tidak mengurangi dasar ini (K-81).

Pembelian ini tidak masuk utang usaha lapis umum (K-91), utang lain-lain (K-92), atau akrual (K-66).
Input: L3.OPS67.HARI_UTANG_BIAYA_L3 (mengisi L2.E12.HARI_UTANG_BIAYA; jangan mengisi L2.E12.HARI_UTANG_BIAYA).
Saldo awal: L2.E12.UTANG_BIAYA per kanal.

---

## E. Layanan staf, pool biaya layanan, dan beban pokok

**K-30 Jam layanan, kapasitas, dan utilisasi.**
- Jam layanan per kanal = unit terjual (K-11) × jam staf per unit untuk penawaran dan pemesanan.
- Jam tersedia = (jumlah orang kelompok LANGSUNG (K-50) × porsi biaya bersama + pemandu dan tenaga lepas harian) × jam kerja per orang per hari × hari kerja (K-05).
- Utilisasi layanan = jumlah jam layanan semua kanal ÷ jam tersedia. Nilainya boleh di atas 1.
- Kebutuhan staf layanan (memo dan cek kecukupan) = jumlah jam layanan ÷ (jam kerja per orang per hari × hari kerja).

Input: L3.OPS67.JAM_LAYANAN_PENAWARAN (mengisi L2.E12.JAM_LAYANAN_UNIT), L2.E12.JAM_KERJA_ORANG, L3.OPS67.PEMANDU_HARIAN (mengisi L2.E12.HC_HARIAN), L2.E12.PORSI_BERSAMA (= 1). Jangan mengisi L2.E12.JAM_LAYANAN_UNIT dan L2.E12.HC_HARIAN.

**K-30a Shift tambahan.** Engine E12 **tidak punya** blok shift: tidak ada shift cadangan, biaya shift, atau pembulatan ke atas. Kapasitas hanya dari jam tersedia (K-30). Jam layanan yang melebihi kapasitas tidak dibatasi dan tidak menimbulkan biaya; ia hanya memunculkan cek kapasitas (memo).

**K-31 Upah layanan per kanal.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan, upah harian pemandu (K-52), THR, bonus, dan BPJS) × porsi biaya bersama (= 1) dialokasikan ke kanal menurut porsi jam layanan kanal itu (K-30) terhadap jumlah jam layanan semua kanal. Tidak terkena faktor serap. Upah pemandu harian ikut dialokasikan menurut jam layanan, bukan menurut biaya tur.

**K-32 Pool biaya layanan.** Sembilan pool, dengan sifat dan basis alokasi. "Tujuan PABRIK" dan kelompok SDM "pabrik" pada lapis umum di paket ini berarti ruang dan staf layanan perjalanan.

| No | Pool | Isi | Sifat | Basis alokasi |
|---|---|---|---|---|
| 1 | Upah tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG × porsi biaya bersama | SEMI | jam layanan |
| 2 | Gaji staf layanan | Biaya SDM kelompok STAF_PABRIK × porsi biaya bersama | TETAP | jam layanan |
| 3 | Penyusutan ruang dan peralatan layanan | (Penyusutan aset tetap + penyusutan aset hak guna bertujuan PABRIK, K-62, K-64) × porsi biaya bersama | TETAP | luas ruang |
| 4 | Sistem reservasi dan distribusi | Bagian dasar: dasar × indeks inflasi | SEMI | unit terjual |
| 5 | Pusat layanan pelanggan | Bagian dasar: dasar × indeks inflasi | SEMI | jam layanan |
| 6 | Biaya tetap gerbang pembayaran dan bank | Dasar × indeks inflasi | TETAP | unit terjual |
| 7 | Pemeliharaan platform dan konten | Dasar × indeks inflasi | TETAP | jam sistem |
| 8 | Asuransi dan jaminan usaha perjalanan | Dasar × indeks inflasi | TETAP | unit terjual |
| 9 | Utilitas dan perawatan ruang layanan | Dasar × indeks inflasi | TETAP | luas ruang |

Basis per kanal: jam layanan (K-30); unit terjual (K-11); jam sistem = unit terjual × jam pemrosesan sistem per unit; luas ruang layanan diisi per kanal. Porsi biaya bersama **wajib 1** (kosong berarti nol, bukan 1). Pool 4 sampai 9 adalah **pool tunai engine**: jumlahnya (bagian dasar ditambah bagian mengikuti kegiatan, K-32a) masuk akrual (K-66), dasar PPN masukan (K-81), dan utang lain-lain (K-92). Tidak ada pool yang terkena skenario energi.
Input: L2.E12.POOL_SISTEM_DASAR, L2.E12.POOL_PUSAT_LAYANAN_DASAR, L2.E12.POOL_GATEWAY_DASAR, L2.E12.POOL_PLATFORM_DASAR, L2.E12.POOL_JAMINAN_DASAR, L2.E12.POOL_RUANG_DASAR, L2.E12.JAM_SISTEM_UNIT, L2.E12.LUAS_KANAL.

**K-32a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4 dan 5 boleh punya tarif pada harga Desember 2026:
- Sistem reservasi, bagian mengikuti kegiatan = tarif per unit × jumlah unit terjual semua kanal × indeks inflasi.
- Pusat layanan pelanggan, bagian mengikuti kegiatan = tarif per jam × jumlah jam layanan semua kanal × indeks inflasi.
- Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar (pool tunai, K-32).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-33), faktor serap (K-34), dan alokasi (K-35).
- Bagian mengikuti kegiatan dibebankan **langsung** ke kanal, tanpa faktor serap: bagian sistem reservasi menurut porsi unit terjual kanal, bagian pusat layanan menurut porsi jam layanan kanal. Bila jumlah basisnya nol, bagian itu nol. Ia menambah overhead per kanal (K-35 butir 5).

Input: L2.E12.POOL_SISTEM_TARIF, L2.E12.POOL_PUSAT_LAYANAN_TARIF.

**K-33 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (untuk pool 4 dan 5: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap.
Input: L2.E12.POOL_VAR_PCT.

**K-34 Faktor serap dan beban kapasitas menganggur.**
- Faktor serap = yang lebih kecil antara 1 dan (utilisasi layanan, K-30 ÷ utilisasi kapasitas normal).
- Bagian tetap yang diserap = bagian tetap tiap pool × faktor serap. Bagian tetap yang tidak terserap (jumlah bagian tetap semua pool − jumlah yang diserap) dibebankan sebagai "Beban kapasitas menganggur" di beban pokok penjualan bulan itu, tidak dibebankan ke kanal.

Input: L2.E12.KAP_NORMAL (wajib tidak nol).

**K-35 Urutan dan cara alokasi pool.**
1. Kumpulkan sembilan pool (K-32; untuk pool 4 dan 5 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-33).
3. Hitung faktor serap dan beban kapasitas menganggur (K-34).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke kanal menurut porsi basis kanal itu terhadap jumlah basis semua kanal (lihat tabel K-32).
5. Tambahkan bagian mengikuti kegiatan per kanal (K-32a). Hasilnya **overhead per kanal**.

Tidak ada alokasi bertahap antarpool. Jumlah basis semua kanal untuk **setiap** basis (jam layanan, unit terjual, jam sistem, luas ruang) wajib tidak nol, juga bila nilai pool yang memakainya nol.

**K-36 Varians beban pokok.** Engine ini tidak punya baris varians atau pembanding beban pokok menurut buku besar; varians nol.

**K-37 Beban pokok penjualan di laporan.** Biaya langsung per kanal = beban pokok blok terjual + kerugian blok hangus (K-28a)
- \+ biaya tur dan akomodasi + biaya pihak ketiga (K-29)
- \+ biaya pembayaran + kompensasi keluhan + selisih tarif pemasok + kerugian penipuan (K-29a)
- \+ upah layanan per kanal (K-31)
- \+ overhead per kanal (K-35).

Beban pokok penjualan di laporan = jumlah biaya langsung semua kanal + beban kapasitas menganggur (K-34). Kanal AGEN juga memikul biaya pihak ketiga, biaya pembayaran, kompensasi, selisih tarif, penipuan, upah, dan overhead. Seluruh biaya layanan dibebankan pada bulan terjadinya; yang tersisa di neraca hanya persediaan blok (K-28a). Sebagai kontrol: jumlah overhead semua kanal + beban kapasitas menganggur = jumlah nilai sembilan pool (bagian dasar) + bagian mengikuti kegiatan.

---

