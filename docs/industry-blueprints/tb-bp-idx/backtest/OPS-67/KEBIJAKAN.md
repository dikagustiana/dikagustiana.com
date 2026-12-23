# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-67 (agen dan biro perjalanan: tiket, hotel, paket tur grup, visa, perjalanan ibadah, dan korporat berkredit)

Paket: lapis 1 umum, engine E12 (agen perjalanan dan platform: peran agen atau prinsipal per kanal, dana titipan pelanggan, blok kuota, dan biaya layanan), lapis khusus OPS-67.
Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, dan BP-SKEMA §1–§3.

Dokumen ini menjelaskan cara templat **dimaksudkan** menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03; kebijakan yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, dan untuk yang bertanda itu jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus engine E12 dan OPS-67. Kata "kanal" di lapis umum berarti kanal atau lini jual engine (K-10); "unit terjual" berarti unit terjual engine (K-11).

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan jual adalah unit terjual (tiket, kamar-malam, peserta tur, atau dokumen); unit, stok blok, dan jam boleh pecahan. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Nilai transaksi per unit, biaya layanan per unit, tarif net blok, biaya tur, dan tarif jasa adalah harga **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03 Nilai bulan berikut di bulan terakhir.** Beberapa target stok memakai arus bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral).

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur. Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan (mis. Minggu).
Input: L1.1.HARI_LIBUR.

**K-06† Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Engine ini tidak punya varians beban pokok (K-36), dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah yang diisi di Januari sudah berlaku penuh di Januari. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), dasar pool tunai engine dan tarif pool (K-32, K-32a), biaya tur per unit, dan biaya pihak ketiga per unit (K-29).
- Diindeks upah: gaji pokok + tunjangan (K-51) dan tarif jam pemandu harian (K-52).
- Tidak diindeks (nilai nominal bulan itu): nilai transaksi per unit, biaya layanan per unit, tarif net blok, semua persen engine (komisi, insentif, promo, poin, pembatalan, biaya kartu, kompensasi, selisih tarif, penipuan, pungutan), setoran jamaah, deposit dibayar, beban penjualan khusus engine, ongkos kirim per unit, listing, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: unit terjual (SKEN_VOL, K-11); nilai transaksi per unit, dan lewat itu semua pos yang dihitung dari NTB (SKEN_HARGA, K-11); tarif net blok dan biaya tur, tetapi tidak biaya pihak ketiga (SKEN_BAHAN, K-28a, K-29); dasar upah bulanan dan upah pemandu harian (SKEN_UPAH, K-51, K-52). Skenario energi (SKEN_ENERGI) tidak dipakai di paket ini.
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Engine E12 tidak punya harga dalam valuta asing: nilai transaksi, tarif net blok, dan biaya tur diisi dalam rupiah. Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada skenario dasar seluruhnya kosong.
Input: L1.1.KURS, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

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


## F. Beban penjualan

**K-40† Pengiriman.** Unit terjual (K-11, sesudah skenario, sebelum pembatalan) per kanal × ongkos kirim per unit kanal itu (mis. kirim dokumen perjalanan). Tidak diindeks. Kena PPN masukan dan masuk utang lain-lain. Boleh kosong.
Input: L1.8.KIRIM_UNIT.

**K-41† Komisi.** Pendapatan neto kanal (K-16) × persen komisi kanal itu. Ini komisi yang **dibayar** kepada penjual atau sub-agen (beban penjualan), berbeda dari komisi yang **diterima** dari pemasok (pendapatan, K-12). Dibayar tunai di bulan yang sama, tanpa PPN masukan dan tanpa utang.
Input: L1.8.KOMISI_PCT.

**K-42 Promosi.** Dasar promosi × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.PROMOSI_DASAR.

**K-43 Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Pengiriman (K-40) + komisi (K-41) + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL + beban kerugian piutang (K-90) + beban promo engine (K-15a) + beban penjualan khusus engine (K-18), keduanya jumlah semua kanal. Beban penjualan khusus engine kena PPN masukan dan masuk utang lain-lain; beban promo engine tidak. Tidak ada biaya retur.

---

## G. Beban umum dan administrasi

**K-45† Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi: sewa kantor jangka pendek, listrik dan air kantor, telepon dan internet, ATK, perjalanan, jasa profesional, perizinan, asuransi non-pabrik, TI, pemeliharaan kantor dan kendaraan, representasi, sumbangan, administrasi bank, dan lain-lain. Semuanya kena PPN masukan, masuk akrual, dan masuk utang lain-lain (K-92).
- Biaya SDM kelompok UMUM.
- Penyusutan aset tetap dan aset hak guna bertujuan UMUM.
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-65).
- Alokasi biaya bersama dari entitas lain = biaya bersama × porsi entitas. Alokasi ini dibayar tunai di bulan yang sama dan tidak kena PPN.

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PERJALANAN_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.TI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.BANK_DASAR, L1.10.LAIN_UMUM_DASAR (semuanya per departemen), L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

---

## H. Sumber daya manusia

**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (staf reservasi dan konsultan perjalanan), TIDAK_LANGSUNG (supervisor dan administrasi operasi), STAF_PABRIK (staf layanan dan operasi tur), JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di OPS-67). Jumlah orang LANGSUNG juga menentukan jam tersedia (K-30). Pemandu dan tenaga lepas harian tidak dihitung per orang di lapis umum; biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah pemandu dan tenaga lepas harian.** Hanya untuk kelompok LANGSUNG. Upah harian = jumlah pemandu harian × jam kerja per orang per hari × hari kerja (K-05) × tarif jam harian × indeks upah × (1 + skenario upah). Upah ini **tidak** bergantung pada unit terjual atau biaya tur. Engine ini tidak punya basis upah per stasiun, tarif borongan, atau biaya shift (K-30a).
Input: L3.OPS67.PEMANDU_HARIAN (mengisi L2.E12.HC_HARIAN), L2.E12.JAM_KERJA_ORANG, L1.9.TARIF_JAM_HARIAN.

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok. Pada bulan pembayaran THR (nomor bulan kalender 1–12), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54 Bonus.** Sama dengan THR, memakai faktor bonus dan bulan bonus.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55 BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas. Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur. Iuran bagian karyawan dan potongan PPh 21 tidak dimodelkan terpisah. Iuran atas pekerja harian dan borongan tidak dihitung (lingkup model).
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah pemandu harian (K-52, hanya LANGSUNG) bulan itu) × hari gaji belum dibayar ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum (tidak dialokasi ke pabrik) dan bersifat nonkas. Pembayaran pesangon mengurangi liabilitas dan kas. Pengukuran kembali (positif = liabilitas naik) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah pemandu harian (K-52, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
- LANGSUNG ke upah layanan per kanal (K-31), lalu ke beban pokok penjualan bulan itu;
- TIDAK_LANGSUNG ke pool 1 (K-32);
- STAF_PABRIK ke pool 2 (K-32);
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60 Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil dari register aset (saldo per 31 Des 2026). Nilai ini sama dengan saldo pembuka neraca untuk aset itu.
Input: L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61 Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis. Aset dalam penyelesaian tidak disusutkan. Penyusutan per tujuan:
- PABRIK (ruang dan peralatan layanan) ke pool penyusutan ruang dan peralatan layanan (pool 3, K-32), lalu ke beban pokok lewat overhead per kanal atau beban kapasitas menganggur; tidak ada bagian yang masuk persediaan;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63 Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64 Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka. Aset hak guna awal sama besar.
- Pada bulan mulai: aset hak guna dan liabilitas bertambah sebesar nilai itu, pembayaran pertama langsung mengurangi liabilitas, dan bunga bulan itu nol.
- Bulan berikutnya: bunga = saldo liabilitas akhir bulan lalu × tarif ÷ 12; liabilitas akhir = awal + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa, dengan tujuan yang sama seperti K-62.
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka biaya dibayar di muka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ masa manfaat yang diisi, atau ÷ sisa masa saldo awal bila sisa masa itu diisi; cicilan berhenti saat saldo pembuka habis.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + pool tunai engine) bulan itu × hari akrual ÷ hari kalender. **Pool tunai engine** = pool 4 sampai 9 (K-32), bagian dasar dan bagian mengikuti kegiatan (K-32a). Pembelian blok, biaya tur, biaya pihak ketiga, biaya pembayaran, kompensasi, selisih tarif, penipuan, beban penjualan engine, dan promo tidak masuk dasar akrual. Akrual tanpa PPN. Lihat juga K-92: hari akrual dan hari utang lain-lain adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
Input: L1.12.HARI_AKRUAL.

**K-67 Provisi umum.** Beban provisi disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian provisi mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian.
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68† Derivatif dan kas dibatasi lain.** Tidak dipakai di skenario dasar. Kas dibatasi lain di sini terpisah dari kas dibatasi di rekening penampung engine (K-24), yang dipakai.
Input: L1.12.DERIVATIF_NW, L1.12.DERIVATIF_KAS, L1.12.PORSI_LINDUNG, L1.12.KAS_DIBATASI_LAIN.

---

## K. Pendanaan

**K-70 Pinjaman berjangka.** Pencairan menambah dan angsuran pokok (sesuai jadwal) mengurangi saldo pinjaman. Bunga bulan itu = saldo pinjaman **akhir bulan lalu** × suku bunga tahunan ÷ 12. Pencairan atau penarikan bulan itu belum berbunga. Bunga dibayar tunai bulan itu (tanpa utang bunga) dan disajikan di arus kas operasi; pencairan dan angsuran di pendanaan.
Input: L1.12.FASILITAS, L1.12.JENIS (= BERJANGKA), L1.12.CAIR, L1.12.ANGSURAN, L1.12.BUNGA_PCT.

**K-71 Rekening koran (revolver) dan kas minimum.** Ada satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver (+ efek kurs atas kas). Bila kas itu di bawah kas minimum, revolver ditarik sebesar kekurangannya, paling banyak sampai sisa plafon (plafon − saldo revolver akhir bulan lalu). Bila kas itu di atas kas minimum, kelebihannya dipakai melunasi revolver, paling banyak sebesar saldo revolver akhir bulan lalu. Bunga revolver mengikuti K-70 (dari saldo akhir bulan lalu). Penarikan dan pelunasan revolver masuk arus kas pendanaan.
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

**K-72 Ekuitas.** Setoran modal menambah modal disetor dan kas (pendanaan). Dividen mengurangi saldo laba dan dibayar tunai di bulan yang sama (pendanaan), tanpa utang dividen. Saldo laba akhir = awal + laba bersih − dividen. Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu.
Input: L1.13.SETOR_MODAL, L1.13.DIVIDEN.

---

## L. Pajak

**K-80† PPN keluaran.** Terutang pada bulan unit terjual. Dasar per kanal menurut peran:
- kanal AGEN: komisi neto (komisi + insentif volume − komisi batal, K-12, K-14) + biaya layanan (K-12);
- kanal PRINSIPAL: nilai ditagih (NTB − nilai refund, K-20).

Dasar **tidak** dikurangi pengurang pendapatan (promo dan poin, K-15a) dan tidak memuat pendapatan poin kedaluwarsa (K-15); jadi dasar PPN tidak sama dengan pendapatan neto. PPN keluaran = jumlah atas kanal dari (dasar × porsi kena PPN kanal itu) × tarif PPN. Pungutan pihak ketiga (K-27a), dana titipan, dan hasil pelepasan aset tidak dikenai PPN keluaran.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = dasar PPN masukan engine (nilai pembelian blok + biaya tur + biaya pihak ketiga, semua kanal, K-29c) + dasar pembelian non-bahan + belanja modal register aset (K-61). Pembelian bahan lapis umum nol di paket ini. Dasar pembelian non-bahan = 14 pos beban umum tunai + pool tunai engine (K-66) + pengiriman (K-40) + promosi + listing + beban penjualan khusus engine (K-18). PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan. Satu porsi berlaku untuk semua jenis pembelian.

Tidak masuk dasar PPN masukan: gaji, upah, BPJS, komisi, beban promo engine (K-15a), biaya pembayaran, kompensasi, selisih tarif, penipuan (K-29a), deposit, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, penyusutan, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96).

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Jadi beban bulanan bisa negatif bila laba kumulatif turun. Koreksi fiskal positif menambah penghasilan kena pajak. Rugi fiskal awal adalah angka tetap untuk setahun.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96); tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86 PPh final.** Tidak ada penghasilan final di OPS-67 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = (tagihan kredit kanal bulan itu + PPN di dalam tagihan kredit itu, keduanya K-20) × hari piutang (DSO) ÷ hari kalender. Dasarnya **bukan** pendapatan neto: di kanal AGEN tagihan kredit memuat NTB penuh (termasuk bagian pemasok) dan biaya layanan, sesudah refund. PPN di kanal AGEN **tidak** dihitung dari tagihan penuh itu: hanya bagian kredit dari PPN atas komisi neto dan biaya layanan yang ikut menjadi piutang. Kanal tanpa porsi kredit tidak menimbulkan piutang.

**Saldo pembuka piutang.** Saldo piutang dan cadangan pembuka 31 Des 2026 di kanal kredit (`korporat berkredit`) masih disusun menurut cara lama, yaitu PPN dihitung dari seluruh tagihan kredit, dan dipakai **apa adanya**; jangan dihitung ulang. Akibatnya perubahan piutang Januari, arus kas operasi dan kas Januari, serta beban kerugian piutang Januari memuat penyesuaian sekali atas perbedaan cara itu. Februari dan Maret tidak memuat penyesuaian lagi.

Cadangan kerugian kanal = saldo piutang kanal × persen cadangan. Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (disajikan di beban penjualan; negatif berarti pemulihan). Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91† Utang usaha bahan.** Saldo = pembelian bahan lapis umum bulan itu × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender. Di paket ini pembelian bahan lapis umum nol, jadi utang ini nol; utang kepada pemasok blok dan biaya langsung dihitung engine (K-29c).
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal tidak menimbulkan utang. Beban promo engine (K-15a) tidak masuk dasar ini.
Input: L1.14.DPO_LAIN.

**K-93† Uang muka.** Uang muka pelanggan lapis umum (per kanal) dan uang muka pemasok lapis umum diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Keduanya **menambah**, bukan menggantikan, uang muka pelanggan engine (K-26) dan deposit kepada pemasok (K-28b). Di OPS-67 keduanya dikosongkan.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Persediaan = jumlah saldo Rp blok kuota semua kanal (K-28a). Tidak ada bahan, barang dalam proses, barang jadi, atau penyisihan penurunan nilai.

**K-95† Aset modal kerja.** (Piutang dana talangan tidak dipakai di OPS-67; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Piutang usaha bruto − cadangan kerugian piutang + persediaan blok (K-94) + aset operasi lain engine (deposit kepada pemasok, K-28b; piutang refund, K-21; kasbon pemandu, K-29b) + piutang talangan (nol) + uang muka pemasok lapis umum + biaya dibayar di muka + PPh final dibayar di muka (nol). **Kas dibatasi (K-24), PPN lebih bayar, dan PPh badan lebih bayar tidak masuk pos ini**; PPN dan PPh lebih bayar tetap di liabilitas modal kerja sebagai angka negatif (K-96).

**K-96† Liabilitas modal kerja.** Utang usaha bahan (nol, K-91) + utang lain-lain + uang muka pelanggan lapis umum + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain engine. **Liabilitas operasi lain engine** = dana titipan (K-22) + utang pemasok atas penjualan kredit (K-23) + utang biaya langsung (K-29c) + uang muka pelanggan engine (K-26, hanya bagian yang tidak dijual kredit) + dana jamaah (K-25) + utang pungutan (K-27a) + liabilitas poin (K-15) + saldo dompet (K-27), semua kanal. Saldo PPN atau PPh yang lebih bayar masuk sebagai angka negatif dan mengurangi pos ini.

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-16)
- − Beban pokok penjualan (K-37)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset register (K-63) + input lain-lain − beban provisi. Engine tidak menambah pos lain-lain; pendapatan poin kedaluwarsa masuk pendapatan bersih (K-15, K-16)
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman + bunga sewa − pendapatan bunga − laba selisih kurs
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap register + penyusutan aset hak guna, yaitu **seluruh** penyusutan yang terjadi bulan itu, termasuk yang dibebankan lewat pool 3 dan beban kapasitas menganggur. Engine tidak punya aset tetap sendiri. EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap register + aset dalam penyelesaian + aset hak guna + kas dibatasi di rekening penampung (K-24, semua kanal) + saldo pajak tangguhan neto (**bertanda**, K-85; saldo negatif mengurangi jumlah aset) + kas dibatasi lain dan nilai wajar derivatif (nol, K-68).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset
  - − kenaikan aset modal kerja (K-95, termasuk persediaan blok, piutang neto, deposit, piutang refund, kasbon, dan biaya dibayar di muka)
  - − kenaikan kas dibatasi di rekening penampung (K-24)
  - \+ kenaikan liabilitas modal kerja (K-96)
  - \+ penyesuaian pengukuran kembali imbalan kerja (pos nonkas yang ikut mengubah liabilitas imbalan kerja)
  - − laba selisih kurs nonkas
  - − perubahan nilai wajar derivatif di laba rugi + kas derivatif

  Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal), dana pelanggan (dana titipan, dana jamaah, pungutan, dompet), deposit kepada pemasok, dan pembayaran biaya dibayar di muka berada di operasi.
- **Investasi** = hasil pelepasan aset tetap register − belanja modal register (tanpa PPN). Engine tidak punya arus investasi.
- **Pendanaan sebelum revolver** = pencairan pinjaman − angsuran − porsi pokok sewa + setoran modal − dividen.
- **Pendanaan** = pendanaan sebelum revolver + penarikan (pelunasan) revolver.
- **Arus kas bersih** = operasi + investasi + pendanaan.
- **Kas akhir** = kas awal + arus kas bersih (+ efek kurs atas kas, langsung ke kas).

**K-104 Pos memo.**
- PPh badan tahun berjalan = angka kumulatif di K-83.
- Dasar pembelian non-bahan kena PPN = angka di K-81.
- Saldo PPN = saldo bertanda di K-82 (positif kurang bayar, negatif lebih bayar).
- Utang PPh = saldo bertanda di K-84.

---

## O. Engine dan lapis khusus OPS-67 yang tidak memengaruhi laporan
Pos analisis berikut adalah memo atau subtotal ulang dan tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`:
- di engine: NTB menurut peran, NTB prinsipal yang tidak dijual kredit (dasar K-26), pendapatan neto menurut peran dan rasionya terhadap NTB, rasio pendapatan neto terhadap NTB per kanal, laba kotor dan laba kotor per unit per kanal, bagian variabel beban pokok, upah variabel dan overhead variabel per kanal, kebutuhan staf layanan, penerimaan tunai dan penyelesaian ke pemasok seluruhnya, nilai refund menurut peran, cek kapasitas jam layanan, cek kuota blok (K-17), cek mutasi blok (saldo Rp = stok × harga rata-rata), cek struktur kas dibatasi lawan dana titipan, piutang refund, dan dana jamaah, dan cek alokasi habis;
- di lapis khusus: nilai penjualan bruto per kanal, biaya tur per peserta, titik impas unit, rasio dan margin per kanal, dan jumlah ulang per pos (komisi dan insentif, paket, biaya layanan, komisi batal dan refund paket, pendapatan neto, uang muka, biaya langsung, biaya pembayaran, biaya tur, biaya pihak ketiga, blok hangus, kompensasi, selisih tarif, kas dibatasi, kewajiban pemasok, deposit, kasbon, piutang refund, piutang korporat, dana jamaah, pungutan, dan refund peran agen).

**Pos rinci `L2.E12.UM_PELANGGAN`** (K-26): saldo akhir bulan uang muka pelanggan engine per kanal, dari NTB prinsipal bulan berikut yang tidak dijual kredit. **Tidak** termasuk bagian yang dijual kredit, dana jamaah (K-25), dana titipan kanal AGEN (K-22), PPN, atau uang muka pelanggan lapis umum (K-93). Di TB saldo ini ada di akun `K16_UM_PELANGGAN` (kredit), bukan `UM_JUAL`.

**Kontrol TB.** Jumlah semua akun neraca = nol (debit positif, kredit negatif). Akun laba rugi bersifat kumulatif sejak Januari. Akun `IDLE` (beban kapasitas menganggur, K-34) mencatat sekali lagi biaya yang sudah ada di akun sifatnya dan belum punya akun lawan. Karena itu jumlah semua akun laba rugi **tanpa** `IDLE` = − laba bersih kumulatif.

Pembanding aktual (NTB menurut sistem reservasi, setoran menurut rekening koran penampung dan operasional, saldo rekening penampung, konfirmasi pemasok, nota komisi, uang muka, piutang refund, persediaan blok, dan deposit menurut buku besar, unit terbit dan unit disetel) kosong pada bulan BP, dan cek yang merujuknya tidak dinilai.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L2.E12.GTV_SISTEM_AKTUAL, L2.E12.SETOR_BANK_TITIPAN_AKTUAL, L2.E12.SETOR_BANK_OPERASI_AKTUAL, L2.E12.SALDO_PENAMPUNG_AKTUAL, L2.E12.KONFIRMASI_PEMASOK_AKTUAL, L2.E12.KOMISI_NOTA_AKTUAL, L2.E12.UM_GL_AKTUAL, L2.E12.PIUT_REFUND_GL_AKTUAL, L2.E12.STOK_BLOK_GL_AKTUAL, L2.E12.DEPOSIT_KONFIRMASI_AKTUAL, L3.OPS67.TIKET_TERBIT (mengisi L2.E12.TIKET_TERBIT_AKTUAL), L3.OPS67.TIKET_DISETEL (mengisi L2.E12.TIKET_SETEL_AKTUAL). Jangan mengisi L2.E12.TIKET_TERBIT_AKTUAL dan L2.E12.TIKET_SETEL_AKTUAL.

---

## P. Anggota dimensi dan syarat skenario

**Anggota dimensi engine** (ditulis di `anggota.csv` dengan lingkup `E12`; daftar ini mengisi L2.E12.KANAL, L2.E12.JENIS_PERAN, L2.E12.KOMPONEN, L2.E12.POOL dan menggantikan daftar di L3.OPS67.KANAL, L3.OPS67.PERAN, L3.OPS67.KOMPONEN, L3.OPS67.POOL):
- kanal `c`: `tiket pesawat`, `hotel dan akomodasi darat`, `paket tur grup`, `visa dan dokumen perjalanan`, `perjalanan ibadah`, `korporat berkredit`;
- peran `w`: `AGEN`, `PRINSIPAL` (urutan ini);
- komponen biaya tur `m`: `akomodasi dan hotel`, `transportasi darat`, `makan dan tiket masuk`, `pemandu dan tip`, `transfer dan perlengkapan`;
- pool `g`, **wajib sembilan dan berurutan** seperti tabel K-32: `upah tidak langsung`, `gaji staf layanan`, `penyusutan ruang dan peralatan layanan`, `sistem reservasi dan distribusi`, `pusat layanan pelanggan`, `biaya tetap gerbang pembayaran dan bank`, `pemeliharaan platform dan konten`, `asuransi dan jaminan usaha perjalanan`, `utilitas dan perawatan ruang layanan`. Porsi variabel pool (K-33) diisi menurut nama ini.

**Peran dan pelanggan menurut kontrak per kanal** ditulis di `isian.csv` (bukan di `anggota.csv`): id `L3.OPS67.PERAN_KANAL` dan `L3.OPS67.PELANGGAN_KONTRAK_KANAL`, indeks `c=<nama kanal>`, periode `*`, nilai teks persis. Isian ini wajib untuk keenam kanal:

| Kanal | Peran | Pelanggan menurut kontrak |
|---|---|---|
| tiket pesawat | AGEN | PENGGUNA |
| hotel dan akomodasi darat | AGEN | MERCHANT |
| paket tur grup | PRINSIPAL | PENGGUNA |
| visa dan dokumen perjalanan | AGEN | PENGGUNA |
| perjalanan ibadah | PRINSIPAL | PENGGUNA |
| korporat berkredit | AGEN | MERCHANT |

**Nama yang wajib persis** (dirujuk rumus engine):
- peran `w` (lingkup `E12`): `AGEN`, `PRINSIPAL`; nilai pelanggan menurut kontrak: `PENGGUNA`, `MERCHANT`;
- kelompok SDM `k` (lingkup `L1`): `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM`;
- tujuan `u` (lingkup `L1`): `PABRIK`, `JUAL`, `UMUM`.

Nama kanal dan komponen tidak dirujuk rumus, tetapi pakai nama di atas supaya seragam. Dimensi lapis umum lain mengikuti pola `PRD-03/masukan/anggota.csv`. Kanal `c` dipakai bersama lapis umum (piutang, porsi kena PPN, cadangan kerugian, uang muka pelanggan lapis umum, komisi, pengiriman, listing).

**Pembagi yang wajib tidak nol** (bila nol, mesin memberi galat, bukan nol):
- stok blok akhir bulan lalu + pembelian blok (unit) di **setiap kanal dan setiap bulan, termasuk kanal AGEN** (K-28a). Karena kanal AGEN tidak pernah membeli blok, setiap kanal AGEN wajib punya stok blok pembuka lebih dari nol (dengan saldo Rp-nya) dan porsi hangus di bawah 1;
- jam tersedia (K-30): jumlah orang LANGSUNG × porsi biaya bersama + pemandu harian, jam kerja per orang per hari, dan hari kerja, di setiap bulan;
- jumlah jam layanan semua kanal (K-31, K-35);
- jumlah unit terjual, jumlah jam sistem, dan jumlah luas ruang semua kanal (K-35), juga bila pool yang memakainya bernilai nol;
- utilisasi kapasitas normal (K-34);
- supaya pos memo tidak galat: NTB dan unit terjual setiap kanal tidak nol di setiap bulan, NTB setiap peran tidak nol, jumlah unit blok dipakai tidak nol, dan laba kotor semua kanal tidak nol.

**Syarat skenario** (supaya kunci menguji semua kebijakan di atas):
1. Tiga bulan, Januari sampai Maret 2027, semua berstatus BP. Enam kanal, dua peran, lima komponen, sembilan pool. Hari libur (L1.1.HARI_LIBUR) tidak nol di setiap bulan.
2. Peran dan pelanggan menurut kontrak seperti tabel di atas. Unit terjual dan nilai per unit tidak nol di setiap kanal dan bulan. NTB prinsipal **berubah** antarbulan di kedua kanal PRINSIPAL (supaya "bulan berikut" di K-26 dan K-28 teruji).
3. Pendapatan agen: tingkat komisi tidak nol di semua kanal AGEN; insentif volume tidak nol di paling sedikit satu kanal AGEN; biaya layanan per unit tidak nol di paling sedikit satu kanal AGEN. Tingkat pembatalan tidak nol di paling sedikit dua kanal AGEN (salah satunya `korporat berkredit`) dengan porsi komisi dibalik di antara 0 dan 1 (bukan 0, bukan 1).
4. Prinsipal: tingkat pembatalan tidak nol di kedua kanal PRINSIPAL.
5. Poin: persen poin diterbitkan, ditebus, dan kedaluwarsa tidak nol di paling sedikit satu kanal AGEN dan satu kanal PRINSIPAL, masing-masing dengan saldo awal liabilitas poin tidak nol.
6. Promo dan insentif mitra (K-15a): promo tidak nol di paling sedikit satu kanal PENGGUNA dan di kanal MERCHANT `hotel dan akomodasi darat`; insentif mitra tidak nol di kedua kanal MERCHANT dan di paling sedikit satu kanal PENGGUNA. Di paling sedikit satu kanal dan bulan, imbalan kepada pelanggan menurut kontrak **melebihi** pendapatan sebelum imbalan (batas K-15a butir 6 mengikat). Di `hotel dan akomodasi darat`, pendapatan sebelum imbalan **lebih besar** dari insentif mitra (batas tidak mengikat). Paling sedikit satu kanal PRINSIPAL punya pengurang pendapatan tidak nol.
7. Tagihan dan piutang: porsi kredit di antara 0 dan 1 di `korporat berkredit` dan kosong di kanal lain. Hari piutang (DSO) tidak nol di `korporat berkredit`; porsi kena PPN tidak nol di semua kanal; persen biaya kartu tidak nol di `korporat berkredit` dan paling sedikit satu kanal lain.
8. Dana titipan: hari dana titipan tertahan, hari menunggu kredit refund, dan hari utang pemasok tidak nol di semua kanal AGEN. Porsi penampung 1 di paling sedikit dua kanal AGEN yang punya pembatalan (salah satunya `korporat berkredit`) dan di `perjalanan ibadah`, dan kosong di paling sedikit satu kanal AGEN lain. Setoran ke pemasok (K-22, K-23, K-27a) positif setiap bulan (batas minimal nol tidak terpicu).
9. Dana jamaah di `perjalanan ibadah`: saldo awal, setoran, dan porsi harga dibayar dari dana jamaah tidak nol. Di paling sedikit satu bulan, setoran bulan itu **lebih kecil** dari NTB prinsipal × porsi dana jamaah, sedangkan saldo bulan lalu + setoran lebih besar dari angka itu.
10. Uang muka pelanggan: hari membayar sebelum berangkat tidak nol di kedua kanal PRINSIPAL. Dompet: porsi dan hari mengendap tidak nol di paling sedikit satu kanal. Pungutan: persen dan hari ditahan tidak nol di `tiket pesawat`.
11. Blok kanal PRINSIPAL: tarif net, hari stok blok, dan porsi hangus tidak nol; pembelian blok positif setiap bulan; tarif net **berbeda** dari biaya per unit saldo awal (supaya harga rata-rata berbeda dari harga beli). Unit blok dipakai berubah antarbulan. Kanal AGEN: stok blok pembuka lebih dari nol, porsi hangus tidak nol di paling sedikit satu kanal AGEN (di bawah 1). Kuota blok boleh diisi (memo).
12. Deposit: saldo awal deposit dan porsi pembelian dilunasi deposit (di antara 0 dan 1) tidak nol di paling sedikit satu kanal PRINSIPAL; deposit dibayar tidak nol di paling sedikit satu bulan.
13. Biaya langsung: biaya per unit tidak nol untuk paling sedikit tiga komponen di kedua kanal PRINSIPAL; biaya pihak ketiga per unit tidak nol di `visa dan dokumen perjalanan` (AGEN) dan `perjalanan ibadah`; persen kompensasi, selisih tarif (kanal AGEN), dan kerugian penipuan tidak nol di paling sedikit satu kanal masing-masing; hari kasbon dan hari utang biaya tidak nol di kedua kanal PRINSIPAL.
14. Staf: jumlah orang LANGSUNG, gaji, jam kerja per orang per hari, pemandu harian, dan tarif jam harian tidak nol. Jam staf per unit **berbeda** antarkanal, sehingga porsi jam layanan berbeda dari porsi unit terjual. Porsi biaya bersama = 1.
15. Pool: keenam dasar pool tunai tidak nol. Biaya SDM TIDAK_LANGSUNG dan STAF_PABRIK tidak nol; ada aset register bertujuan PABRIK (penyusutan ke pool 3). Jam pemrosesan sistem per unit berbeda antarkanal dan tidak sebanding dengan jam staf per unit; luas ruang diisi untuk paling sedikit dua kanal. Porsi variabel diisi untuk pool SEMI (1, 4, 5) dan kosong untuk pool TETAP.
16. Tarif pool: tarif sistem reservasi diisi di semua bulan; tarif pusat layanan diisi di paling sedikit satu bulan dan dikosongkan di paling sedikit satu bulan.
17. Faktor serap di bawah 1 di paling sedikit satu bulan, sehingga beban kapasitas menganggur tidak nol.
18. Engine ini tidak punya shift tambahan (K-30a); tidak ada syarat shift.
19. Inflasi dan kenaikan upah tidak nol di paling sedikit satu bulan (K-07).
20. Beban penjualan khusus engine (K-18) diisi di paling sedikit satu kanal. Porsi penjualan internal kosong (K-17). Uang muka pelanggan dan uang muka pemasok lapis umum (K-93) kosong. Pengiriman dan komisi lapis umum (K-40, K-41) boleh diisi atau kosong.
21. Semua input skenario (L1.17) kosong. Neraca pembuka seimbang, termasuk semua saldo engine di `POS-SALDO.csv` (blok, deposit, kasbon, piutang refund, kas dibatasi, dana titipan, utang pemasok, utang biaya, uang muka pelanggan engine, dana jamaah, pungutan, poin, dompet). Kas dibatasi pembuka per kanal = porsi penampung × (dana titipan − piutang refund + dana jamaah) pembuka, supaya cek struktur bernilai nol.
22. Saldo PPN dan utang PPh boleh menjadi lebih bayar (negatif); perlakuannya di K-82, K-84, K-95, dan K-96. Bila terjadi, tulis di KUNCI.md.
