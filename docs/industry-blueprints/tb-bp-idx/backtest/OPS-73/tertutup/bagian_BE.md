## B. Kanal, volume, dan pendapatan

Paket ini memakai dua engine dalam satu entitas:
- **Engine marketplace (E12)**, platform perantara: memiliki satu kanal, `komisi transaksi platform`. Nomor kebijakannya K-10 sampai K-37.
- **Engine langganan (E10)**, langganan dan iklan: memiliki dua kanal, `langganan konsumen` dan `iklan tayang`. Nomor kebijakannya K-210 sampai K-237.

Aliran antar keduanya (penjualan internal, biaya bersama, eliminasi, dan lingkup kanal) ada di K-240 sampai K-243. Lapis umum memakai ketiga kanal sekaligus (K-240). Kalimat "per kanal" di bagian engine hanya berlaku untuk kanal milik engine itu; kanal milik engine lain bernilai nol di engine ini walaupun isiannya diisi.

### B.1 Engine marketplace (E12)

Satuan jual E12 adalah **transaksi selesai** (pesanan). Semua hitungan per kanal `c`. Setiap kanal punya satu **peran** (AGEN atau PRINSIPAL) dan satu **pelanggan menurut kontrak** (PENGGUNA atau MERCHANT). Kalimat "hanya kanal AGEN" berarti nilainya nol di kanal berperan PRINSIPAL walaupun isiannya diisi, dan sebaliknya. NTB berarti nilai transaksi bruto (K-11). Di masukan ini satu-satunya kanal E12 berperan AGEN dengan pelanggan menurut kontrak MERCHANT. Aturan untuk kanal PRINSIPAL dan PENGGUNA tetap ditulis supaya kebijakan lengkap.

**K-10 Peran dan pelanggan menurut kontrak.** Per kanal:
- Peran AGEN: pendapatan hanya komisi, insentif volume dari pemasok, dan biaya layanan (K-12). Nilai transaksi bukan pendapatan; uang pelanggan yang dibayar tunai menjadi dana titipan (K-22).
- Peran PRINSIPAL: pendapatan bruto penjualan (K-13); blok kuota dibeli dan dibebankan (K-28, K-28a), dan biaya tur ditanggung (K-29).
- Pelanggan PENGGUNA: promo dan poin kepada pengguna akhir boleh mengurangi pendapatan, insentif kepada mitra tidak.
- Pelanggan MERCHANT: insentif kepada mitra boleh mengurangi pendapatan, promo dan poin kepada pengguna tidak (K-15a).

Nilai teks ditulis persis `AGEN`, `PRINSIPAL`, `PENGGUNA`, atau `MERCHANT` (bagian P). Peran dan pelanggan menurut kontrak tetap sepanjang horizon.
Input: L3.OPS73.PERAN_E12 (mengisi L2.E12.PERAN), L3.OPS73.PELANGGAN_KONTRAK_E12 (mengisi L2.E12.PELANGGAN_KONTRAK). Jangan mengisi L2.E12.PERAN dan L2.E12.PELANGGAN_KONTRAK.

**K-11 Transaksi dan nilai transaksi bruto.** Per kanal:
- Transaksi (unit terjual) = transaksi selesai × (1 + skenario volume). Jumlah ini sama untuk kedua peran, tidak dibatasi kapasitas, dan tidak dikurangi pembatalan.
- Nilai transaksi per unit setelah skenario = nilai transaksi rata-rata per transaksi × (1 + skenario harga). Nilai ini adalah harga yang dibayar pembeli sebelum promo, tanpa PPN, tanpa pungutan pihak ketiga, dan tanpa biaya layanan. Tidak diindeks.
- NTB = transaksi × nilai transaksi per unit setelah skenario. NTB adalah ukuran skala, bukan pendapatan.
- NTB agen = NTB di kanal AGEN (nol di kanal PRINSIPAL), dan NTB prinsipal = NTB di kanal PRINSIPAL. Aturan yang sama berlaku untuk transaksi agen dan transaksi prinsipal.

Input: L3.OPS73.VOL_JUAL_E12 (mengisi L2.E12.VOL_JUAL), L3.OPS73.HARGA_E12 (mengisi L2.E12.HARGA). Jangan mengisi L2.E12.VOL_JUAL dan L2.E12.HARGA.

**K-12 Pendapatan peran agen.** Hanya kanal AGEN, per kanal:
- Komisi (take rate) = NTB agen × tingkat komisi.
- Insentif volume dari pemasok = NTB agen × persen insentif volume (kosong di masukan ini).
- Biaya layanan = transaksi agen × biaya layanan per transaksi. Tidak diindeks dan tidak terkena skenario harga.

Dasar komisi dan insentif adalah NTB **sebelum** refund. Komisi neto = komisi + insentif volume − komisi batal (K-14). Angka ini dipakai di K-22, K-23, dan K-80.
Input: L3.OPS73.TAKE_RATE_E12 (mengisi L2.E12.TAKE_RATE; jangan mengisi L2.E12.TAKE_RATE), L2.E12.INSENTIF_PCT, L2.E12.LAYANAN_UNIT.

**K-13 Pendapatan peran prinsipal.** Hanya kanal PRINSIPAL: penjualan bruto = NTB prinsipal (sebelum refund, promo, dan poin), diakui pada bulan transaksi. Di masukan ini tidak ada kanal PRINSIPAL, jadi nilainya nol.

**K-14 Pembatalan dan refund.** Per kanal:
- Nilai refund = NTB × tingkat pembatalan (semua kanal).
- Refund agen = nilai refund di kanal AGEN. Refund agen **tidak** mengurangi pendapatan secara langsung.
- Yang mengurangi pendapatan agen hanya komisi batal = refund agen × tingkat komisi × porsi komisi yang dibalik. Insentif volume tidak dibalik.
- Refund agen mengalir lewat piutang refund dan dana titipan (K-21, K-22), serta mengurangi nilai ditagih (K-20) dan kewajiban kepada pemasok (K-23).
- Refund prinsipal = nilai refund di kanal PRINSIPAL; seluruhnya mengurangi pendapatan.
- Transaksi yang dibatalkan kembali ke blok (K-28).

Input: L3.OPS73.REFUND_PCT_E12 (mengisi L2.E12.REFUND_PCT), L3.OPS73.PORSI_KOMISI_BALIK_E12 (mengisi L2.E12.PORSI_KOMISI_BALIK). Jangan mengisi L2.E12.REFUND_PCT dan L2.E12.PORSI_KOMISI_BALIK.

**K-15 Poin loyalitas.** Per kanal, semua peran:
- Poin diterbitkan = NTB × persen poin diterbitkan.
- Poin ditebus = saldo liabilitas poin **akhir bulan lalu** × persen ditebus.
- Poin kedaluwarsa = saldo liabilitas poin akhir bulan lalu × persen kedaluwarsa.
- Liabilitas poin akhir = saldo bulan lalu + poin diterbitkan − poin ditebus − poin kedaluwarsa.
- Pendapatan poin kedaluwarsa = poin kedaluwarsa bulan itu, masuk pendapatan kanal itu (K-15a butir 5).

Poin ditebus mengurangi liabilitas melawan kas, tanpa lewat laba rugi dan tanpa PPN. Poin diterbitkan adalah imbalan kepada pengguna akhir; lawannya pengurang pendapatan atau beban promo menurut K-15a. Liabilitas poin adalah liabilitas operasi lain engine (K-96).
Input: L2.E12.POIN_PCT, L2.E12.TEBUS_POIN_PCT, L2.E12.HANGUS_POIN_PCT.
Saldo awal: L2.E12.LIAB_POIN per kanal.

**K-15a Promo, insentif mitra, pengurang pendapatan, dan beban promo.** Per kanal, semua peran, dihitung berurutan:
1. Promo kepada pengguna akhir (voucher pembeli) = NTB × persen promo.
2. Insentif kepada merchant atau mitra = NTB × persen insentif mitra.
3. Imbalan kepada pengguna akhir = promo (butir 1) + poin diterbitkan (K-15).
4. Imbalan kepada pelanggan menurut kontrak: di kanal PENGGUNA = butir 3; di kanal MERCHANT = butir 2.
5. Pendapatan sebelum imbalan = komisi + insentif volume + biaya layanan (K-12) + penjualan prinsipal (K-13) + pendapatan poin kedaluwarsa (K-15) − komisi batal − refund prinsipal (K-14).
6. Pengurang pendapatan = yang **lebih kecil** antara butir 4 dan butir 5. Bila butir 5 negatif, butir 5 dianggap nol, sehingga pengurang tidak pernah membuat pendapatan kanal negatif.
7. Beban promo = butir 3 + butir 2 − butir 6. Isinya imbalan kepada pihak yang bukan pelanggan menurut kontrak, ditambah kelebihan imbalan di atas pendapatan kanal. Di kanal MERCHANT dengan batas tidak mengikat, beban promo = promo + poin diterbitkan.

Beban promo disajikan di beban penjualan (K-44). Ia **tidak** masuk dasar PPN masukan, utang lain-lain, atau akrual (K-81, K-92, K-66). Promo dan insentif mitra dibayar dari kas operasi bulan itu. Poin diterbitkan tidak dibayar tunai; ia menambah liabilitas poin (K-15).
Input: L3.OPS73.PROMO_PCT_E12 (mengisi L2.E12.PROMO_PCT), L3.OPS73.INSENTIF_MITRA_PCT_E12 (mengisi L2.E12.INSENTIF_MITRA_PCT). Jangan mengisi L2.E12.PROMO_PCT dan L2.E12.INSENTIF_MITRA_PCT.

**K-16 Pendapatan neto E12.** Pendapatan neto per kanal = pendapatan sebelum imbalan − pengurang pendapatan (K-15a butir 5 dan 6). Pendapatan neto per kanal E12 dipakai sebagai dasar komisi lapis umum (K-41) dan dasar penjualan internal (K-242). Ia **bukan** dasar piutang (K-90, memakai tagihan kredit K-20) dan **bukan** dasar PPN keluaran (K-80). Pendapatan bersih di laporan dibentuk di K-243. E12 tidak punya pendapatan sampingan.

**K-17 Blok E12 yang tidak memengaruhi laporan.** Kuota blok maksimum menurut kontrak hanya dipakai untuk cek pembelian blok terhadap kuota (memo). Porsi penjualan ke engine lain **hidup** di paket ini (K-242).
Input: L2.E12.KUOTA_MAKS (kosong).

**K-18 Beban penjualan khusus E12.** Nilai rupiah per kanal per bulan, diisi langsung dan tidak diindeks. Disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tetapi tidak masuk akrual (K-66). Bersama beban promo (K-15a), pos ini membentuk beban penjualan E12; dari keduanya hanya pos ini yang ber-PPN dan menimbulkan utang.
Input: L2.E12.BEBAN_JUAL_LAIN.

### B.2 Engine langganan (E10)

Objek biaya E10 adalah **paket** (plan) `o`; setiap pendapatan dihitung per pasangan paket dan kanal `(o, c)`. Ada tiga paket:
- `langganan konsumen bulanan` dan `langganan konsumen tahunan prabayar` di kanal `langganan konsumen`;
- `pengguna gratis dengan iklan` di kanal `iklan tayang`.

Pasangan paket dan kanal yang tidak diisi bernilai nol. Satuan volume E10 adalah **pelanggan**, kecuali pemakaian (tayang iklan) yang memakai satuan pemakaian. Pelanggan boleh pecahan. Tidak ada angka E10 yang diindeks inflasi kecuali biaya dukungan (K-229) dan pool (K-231, K-232).

**K-210 Mode tagih per paket.** Mode tagih ditentukan oleh porsi prabayar paket:
- Porsi prabayar 1: paket **prabayar**. Seluruh pendapatan berulangnya diakui dari saldo diterima di muka (K-220) dan tidak menimbulkan tagihan atau piutang.
- Porsi prabayar kosong: paket **pascabayar**. Pendapatan berulangnya ditagih sesudah dipakai (K-221).
- Porsi di antara 0 dan 1: pendapatan dibagi menurut porsi itu.

Di masukan ini kedua paket langganan berporsi 1 dan paket pengguna gratis kosong. Pendapatan pemakaian (K-213) dan pendapatan tetap (K-212) bisa ada di paket mana pun.
Input: L3.OPS73.PORSI_PRABAYAR_E10 (mengisi L2.E10.PORSI_PRABAYAR; jangan mengisi L2.E10.PORSI_PRABAYAR).

**K-211 Pelanggan.** Per paket dan kanal, berurutan:
1. Pelanggan baru setelah skenario = pelanggan baru × (1 + skenario volume).
2. Pelanggan berhenti = pelanggan akhir bulan lalu × tingkat berhenti paket itu. Tingkat berhenti hanya dikenakan pada pelanggan awal, tidak pada pelanggan baru bulan itu.
3. Pelanggan akhir = pelanggan akhir bulan lalu + pelanggan baru setelah skenario − pelanggan berhenti.
4. Pelanggan ditagih bulan itu = pelanggan akhir bulan lalu − pelanggan berhenti + pelanggan baru setelah skenario × porsi bulan pelanggan baru ditagih.
5. Pelanggan ditagih per paket = jumlah butir 4 atas kanal.

Pelanggan ditagih (butir 4) adalah dasar pendapatan tetap, pemakaian, kredit SLA, biaya per pemakaian, dukungan, dan pool. Pelanggan akhir (butir 3) dipakai untuk saldo bulan berikutnya dan sebagai dasar komisi perpanjangan (K-223). Pelanggan berhenti dihitung penuh pada bulan itu.
Input: L3.OPS73.PEL_BARU_E10 (mengisi L2.E10.PEL_BARU), L3.OPS73.CHURN_PCT_E10 (mengisi L2.E10.CHURN_PCT), L3.OPS73.PORSI_AKTIF_BARU_E10 (mengisi L2.E10.PORSI_AKTIF_BARU). Jangan mengisi ketiga baris L2 itu.
Saldo awal: L2.E10.PEL_AKHIR per paket dan kanal.

**K-212 Pendapatan paket tetap.**
- Harga paket setelah skenario = harga paket per pelanggan per bulan × (1 + skenario harga). Tidak diindeks.
- Pendapatan paket tetap = pelanggan ditagih (K-211 butir 4) × harga paket setelah skenario.

Paket pengguna gratis tidak punya harga paket.
Input: L3.OPS73.ARPU_E10 (mengisi L2.E10.ARPU; jangan mengisi L2.E10.ARPU).
Saldo awal: L2.E10.ARPU_BP (harga paket Desember 2026; hanya dipakai pos memo ARR, bagian O).

**K-213 Pendapatan pemakaian berjenjang (iklan per tayang).** Per paket dan kanal:
1. Untuk setiap jenjang `t`, satuan di jenjang itu = pemakaian per pelanggan, dibatasi batas atas jenjang, dikurangi batas bawah jenjang; bila hasilnya negatif dipakai nol. Batas atas yang kosong berarti tanpa batas, jadi pada jenjang itu dipakai pemakaian per pelanggan penuh.
2. Tagihan pemakaian per pelanggan = jumlah atas jenjang dari (satuan di jenjang × tarif jenjang), lalu × (1 + skenario harga). Tidak diindeks.
3. Pendapatan pemakaian = pelanggan ditagih × tagihan pemakaian per pelanggan.
4. Volume tertagih = pelanggan ditagih × pemakaian per pelanggan. Ini pos memo; volume tertagih tidak dibatasi jenjang.

Contoh: pemakaian 150, jenjang dasar 0–100 bertarif 12, dan jenjang volume mulai 100 tanpa batas bertarif 8. Tagihan per pelanggan = 12 × 100 + 8 × 50 = 1.600.
Input: L3.OPS73.VOL_PEL_E10 (mengisi L2.E10.VOL_PEL), L3.OPS73.BATAS_BAWAH_E10 (mengisi L2.E10.BATAS_BAWAH), L3.OPS73.BATAS_ATAS_E10 (mengisi L2.E10.BATAS_ATAS), L3.OPS73.TARIF_JENJANG_E10 (mengisi L2.E10.TARIF_JENJANG). Jangan mengisi keempat baris L2 itu.

**K-214 Diskon dan kredit SLA.** Per paket dan kanal:
- Diskon dan promo (termasuk diskon agensi iklan) = (pendapatan paket tetap + pendapatan pemakaian) × persen diskon.
- Kredit SLA = menit henti di atas target × tarif kredit per menit per pelanggan × pelanggan ditagih. Menit henti di atas target = menit henti layanan paket itu − menit target SLA; bila negatif dipakai nol.

Keduanya mengurangi pendapatan (K-216) dan pendapatan berulang. Keduanya bukan beban dan tidak menimbulkan kas tersendiri.
Input: L3.OPS73.DISKON_PCT_E10 (mengisi L2.E10.DISKON_PCT), L3.OPS73.MENIT_HENTI_E10 (mengisi L2.E10.MENIT_HENTI), L3.OPS73.MENIT_TARGET_E10 (mengisi L2.E10.MENIT_TARGET), L3.OPS73.TARIF_KREDIT_E10 (mengisi L2.E10.TARIF_KREDIT). Jangan mengisi keempat baris L2 itu.

**K-215 Blok pendapatan E10 yang tidak hidup di masukan ini.** Blok-blok berikut bernilai nol karena isiannya kosong. Aturannya dicatat untuk kelengkapan:
- **Kompensasi tarif** = volume tertagih × kompensasi per satuan. Masuk pendapatan pascabayar (K-221).
- **Lisensi.**
  - Lisensi diserahkan setelah skenario = lisensi baru × (1 + skenario volume).
  - Pendapatan lisensi = lisensi diserahkan setelah skenario × harga lisensi × (1 + skenario harga).
  - Lisensi terpasang akhir = lisensi terpasang akhir bulan lalu + lisensi diserahkan.
  - Pendapatan pemeliharaan = lisensi terpasang akhir bulan lalu × harga lisensi setelah skenario × tarif pemeliharaan tahunan ÷ 12.
- **Perangkat bundel.**
  - Harga perangkat hasil alokasi = (harga perangkat ditagih + imbalan layanan berulang selama komitmen) × harga jual berdiri sendiri perangkat ÷ (harga jual berdiri sendiri perangkat + harga jual berdiri sendiri layanan berulang).
  - Perangkat bundel diserahkan = pelanggan baru setelah skenario × perangkat per pelanggan baru × porsi perangkat dijual.
  - Pendapatan perangkat = perangkat bundel diserahkan × harga perangkat hasil alokasi, dijumlah atas jenis perangkat.
  - Perangkat ditagih = perangkat bundel diserahkan × harga perangkat ditagih, dijumlah atas jenis perangkat.
  - Realisasi aset kontrak bundel = aset kontrak bundel akhir bulan lalu ÷ umur pelanggan. Realisasi ini mengurangi pendapatan berulang.
  - Aset kontrak bundel akhir = saldo bulan lalu + pendapatan perangkat − perangkat ditagih − realisasi. Saldo negatif berarti liabilitas kontrak.
- **Aktivasi.**
  - Biaya aktivasi ditagih = pelanggan baru setelah skenario × biaya aktivasi.
  - Pendapatan aktivasi = saldo aktivasi ditangguhkan akhir bulan lalu ÷ umur pelanggan.
  - Saldo aktivasi akhir = saldo bulan lalu + aktivasi ditagih − pendapatan aktivasi.

Umur pelanggan (K-223) dan harga jual berdiri sendiri perangkat ditambah layanan berulang adalah **pembagi** dalam aturan di atas. Pembagi itu wajib tidak nol di setiap paket walaupun bloknya kosong (bagian P).
Input: L2.E10.KOMPENSASI_UNIT, L2.E10.LIS_BARU, L2.E10.HARGA_LISENSI, L2.E10.PORSI_PEMELIHARAAN, L2.E10.PERANGKAT_BARU, L2.E10.PORSI_DIJUAL, L2.E10.BAYAR_PERANGKAT, L2.E10.SSP_PERANGKAT, L2.E10.SSP_BERULANG, L2.E10.KOMITMEN_KONTRAK, L2.E10.BIAYA_AKTIVASI (semuanya kosong, kecuali harga jual berdiri sendiri perangkat yang diisi 1 sebagai pengganjal pembagi).
Saldo awal: L2.E10.LIS_TERPASANG, L2.E10.ASET_BUNDEL, L2.E10.SALDO_AKTIVASI (nol).

**K-216 Pendapatan berulang, kotor, dan neto E10.** Per paket dan kanal:
- Pendapatan berulang = pendapatan paket tetap + pendapatan pemakaian − diskon − kredit SLA − realisasi aset kontrak bundel.
- Pendapatan kotor = pendapatan paket tetap + pendapatan pemakaian + kompensasi tarif + lisensi + pemeliharaan + perangkat + aktivasi + **pendapatan saldo prabayar kedaluwarsa** (K-220).
- Pendapatan neto = pendapatan kotor − diskon − kredit SLA − realisasi aset kontrak bundel.

Pendapatan neto E10 per kanal = jumlah pendapatan neto atas paket di kanal itu. Pendapatan neto per kanal ini dipakai sebagai dasar komisi lapis umum (K-41). Ia **bukan** dasar piutang atau dasar PPN (K-222). E10 tidak punya pendapatan sampingan dan, di masukan ini, tidak menjual ke engine lain (porsi penjualan internal E10 kosong, K-242).

---

## C. Dana pelanggan, tagihan, dan kewajiban

Bagian ini tidak mengubah laba kecuali disebut; ia membentuk saldo neraca engine. Semua saldo yang dihitung ulang dari hari memakai hari kalender **bulan itu** (K-05).

### C.1 Engine marketplace (E12)

"Porsi kredit" adalah bagian nilai yang ditagihkan kepada pembeli korporat berkredit. Sisanya (1 − porsi kredit) dibayar pembeli pada saat transaksi.

**K-20 Nilai ditagih, tagihan kredit, dan penerimaan tunai.** Per kanal:
- Nilai ditagih = NTB − nilai refund (K-14) + biaya layanan (K-12).
- Tagihan kredit = nilai ditagih × porsi kredit, tanpa PPN dan sebelum eliminasi internal (K-242).
- PPN di dalam tagihan kredit = dasar PPN keluaran kanal itu (K-80, **sudah** sesudah eliminasi internal) × porsi kredit × porsi kena PPN kanal itu × tarif PPN. Di kanal AGEN dasar PPN itu hanya komisi neto + biaya layanan, jadi bagian mitra di dalam NTB tidak menambah PPN.
- Tagihan kredit sesudah eliminasi internal + PPN di dalam tagihan kredit adalah nilai yang menjadi dasar piutang (K-90).
- Penerimaan tunai dari pembeli = (NTB + biaya layanan) × (1 − porsi kredit). Penerimaan ini **tidak** dikurangi refund, dan hanya dipakai sebagai dasar biaya pembayaran (K-29a).

Input: L2.E12.PORSI_KREDIT.

**K-21 Refund dibayar dan piutang refund.** Hanya kanal AGEN, per kanal:
- Refund dibayar kepada pembeli = refund agen (K-14) × (1 − porsi kredit).
- Saldo piutang refund dari pemasok = refund dibayar bulan itu × hari menunggu kredit refund ÷ hari kalender. Dihitung ulang setiap bulan.
- Refund dikonfirmasi pemasok = piutang refund akhir bulan lalu + refund dibayar bulan itu − piutang refund akhir bulan itu.

Piutang refund adalah aset operasi lain engine (K-95).
Input: L2.E12.HARI_REFUND.
Saldo awal: L2.E12.PIUT_REFUND per kanal.

**K-22 Dana titipan (dana mitra belum dicairkan).** Hanya kanal AGEN, per kanal, dihitung berurutan:
1. Dana pembeli diterima = NTB agen × (1 − porsi kredit).
2. Komisi dipotong dari dana titipan = komisi neto (K-12) × (1 − porsi kredit).
3. Target saldo akhir = (dana diterima − komisi dipotong) × hari dana titipan tertahan ÷ hari kalender.
4. Setoran ke mitra = saldo dana titipan akhir bulan lalu + dana diterima − refund dikonfirmasi (K-21) − komisi dipotong − target saldo akhir. Bila hasilnya negatif, setoran nol.
5. Saldo dana titipan akhir = saldo bulan lalu + dana diterima − setoran − refund dikonfirmasi − komisi dipotong. Bila setoran tidak terpotong batas nol, saldo akhir sama dengan target butir 3.

Biaya layanan tidak masuk dana titipan. Dana titipan adalah liabilitas operasi lain engine (K-96).
Input: L3.OPS73.HARI_TITIP_E12 (mengisi L2.E12.HARI_TITIP; jangan mengisi L2.E12.HARI_TITIP).
Saldo awal: L2.E12.DANA_TITIPAN per kanal.

**K-23 Utang kepada mitra atas penjualan kredit.** Hanya kanal AGEN, per kanal:
- Kewajiban baru = (NTB agen − refund agen − komisi neto) × porsi kredit.
- Setoran dari kas operasi = utang akhir bulan lalu + kewajiban baru − kewajiban baru × hari utang pemasok ÷ hari kalender. Bila hasilnya negatif, setoran nol.
- Saldo utang akhir = saldo bulan lalu + kewajiban baru − setoran. Bila setoran tidak terpotong batas nol, saldo akhir = kewajiban baru × hari utang pemasok ÷ hari kalender.

Utang ini adalah liabilitas operasi lain engine (K-96).
Input: L3.OPS73.HARI_UTANG_PEMASOK_E12 (mengisi L2.E12.HARI_UTANG_PEMASOK; jangan mengisi L2.E12.HARI_UTANG_PEMASOK).
Saldo awal: L2.E12.UTANG_PEMASOK per kanal.

**K-24 Kas dibatasi di rekening penampung.** Per kanal:
- Saldo akhir = saldo akhir bulan lalu + porsi penampung × (dana diterima − setoran ke mitra − komisi dipotong (K-22) − refund dibayar (K-21) + setoran dana jamaah − dana jamaah dipakai (K-25)).
- Porsi penampung = 1 bila kanal memakai rekening terpisah, dan kosong bila tidak.
- Yang mengurangi kas dibatasi adalah refund **dibayar**, bukan refund dikonfirmasi. Komisi dipotong dipindah ke rekening operasi.

Kas dibatasi adalah aset tersendiri di jumlah aset (K-102). Ia bukan kas dan setara kas, dan bukan aset modal kerja. Kenaikannya mengurangi arus kas operasi (K-103).
Input: L3.OPS73.PORSI_PENAMPUNG_E12 (mengisi L2.E12.PORSI_PENAMPUNG; jangan mengisi L2.E12.PORSI_PENAMPUNG).
Saldo awal: L2.E12.KAS_DIBATASI_E per kanal.

**K-25 Dana jamaah (tidak hidup).** Per kanal:
- Dana jamaah dipakai = yang lebih kecil antara (saldo akhir bulan lalu + setoran bulan itu) dan (NTB prinsipal × porsi harga dibayar dari dana jamaah).
- Saldo akhir = saldo bulan lalu + setoran − dana dipakai.

Di masukan ini seluruhnya nol.
Input: L2.E12.SETORAN_JAMAAH, L2.E12.PORSI_JAMAAH (kosong).
Saldo awal: L2.E12.DANA_JAMAAH (nol).

**K-26 Uang muka pembeli atas transaksi bulan berikut (tidak hidup).** Dasarnya hanya bagian NTB prinsipal yang **tidak dijual kredit** = NTB prinsipal × (1 − porsi kredit kanal itu, K-20); bagian kredit baru ditagih lewat piutang (K-90), jadi tidak menimbulkan uang muka. Per kanal = dasar itu untuk **bulan berikut** (NTB dan porsi kredit bulan berikut) × hari membayar di muka ÷ hari kalender bulan itu. Untuk Maret dipakai dasar Maret (K-03). Di masukan ini nilainya nol: satu-satunya kanal E12 berperan AGEN, jadi NTB prinsipalnya nol, dan hari kosong. Porsi kredit yang diisi di kanal itu tidak berpengaruh di sini.
Input: L2.E12.HARI_MUKA (kosong).
Saldo awal: L2.E12.UM_PELANGGAN (nol).

**K-27 Saldo dompet pengguna.** Per kanal = NTB × porsi transaksi dibayar lewat dompet × hari saldo mengendap ÷ hari kalender. Dihitung ulang setiap bulan. Saldo dompet adalah liabilitas operasi lain engine (K-96) dan tidak masuk kas dibatasi.
Input: L3.OPS73.DOMPET_PCT_E12 (mengisi L2.E12.DOMPET_PCT), L3.OPS73.HARI_DOMPET_E12 (mengisi L2.E12.HARI_DOMPET). Jangan mengisi L2.E12.DOMPET_PCT dan L2.E12.HARI_DOMPET.
Saldo awal: L2.E12.LIAB_DOMPET per kanal.

**K-27a Pungutan pihak ketiga (pajak dipotong dari mitra).** Per kanal:
- Pungutan dipungut = NTB × persen pungutan. Pungutan ini bukan pendapatan dan tanpa PPN.
- Setoran pungutan = utang pungutan akhir bulan lalu + pungutan dipungut − pungutan dipungut × hari ditahan ÷ hari kalender. Bila hasilnya negatif, setoran nol.
- Utang pungutan akhir = saldo bulan lalu + pungutan dipungut − setoran.

Utang pungutan adalah liabilitas operasi lain engine (K-96).
Input: L3.OPS73.PUNGUTAN_PCT_E12 (mengisi L2.E12.PUNGUTAN_PCT), L3.OPS73.HARI_SETOR_PUNGUTAN_E12 (mengisi L2.E12.HARI_SETOR_PUNGUTAN). Jangan mengisi L2.E12.PUNGUTAN_PCT dan L2.E12.HARI_SETOR_PUNGUTAN.
Saldo awal: L2.E12.UTANG_PUNGUTAN per kanal.

### C.2 Engine langganan (E10)

**K-220 Saldo prabayar (pendapatan diterima di muka).** Per paket dan kanal, dihitung berurutan:
1. Pendapatan diakui dari saldo prabayar = pendapatan berulang (K-216) × porsi prabayar (K-210).
2. Pendapatan saldo prabayar kedaluwarsa = saldo prabayar akhir bulan lalu × porsi kedaluwarsa. Pendapatan ini masuk pendapatan kotor (K-216).
3. Saldo prabayar yang dijaga (target) = butir 1 × hari cakupan saldo prabayar ÷ hari kalender.
4. Kas diterima di muka = target − saldo prabayar akhir bulan lalu + butir 1 + butir 2. Bila hasilnya negatif, kas diterima nol.
5. Saldo prabayar akhir = saldo bulan lalu + kas diterima − butir 1 − butir 2. Bila kas diterima tidak terpotong batas nol, saldo akhir sama dengan target butir 3.

Saldo prabayar adalah liabilitas operasi lain engine (K-96). Kas diterima di muka adalah dasar PPN keluaran (K-222), tetapi tidak menimbulkan piutang.
Input: L3.OPS73.HARI_MUKA_E10 (mengisi L2.E10.HARI_MUKA), L3.OPS73.PORSI_KEDALUWARSA_E10 (mengisi L2.E10.PORSI_KEDALUWARSA). Jangan mengisi L2.E10.HARI_MUKA dan L2.E10.PORSI_KEDALUWARSA.
Saldo awal: L2.E10.SALDO_MUKA per paket dan kanal.

**K-221 Pendapatan pascabayar dan pendapatan belum ditagih.** Per paket dan kanal:
- Pendapatan pascabayar = pendapatan berulang × (1 − porsi prabayar) + kompensasi tarif (K-215).
- Saldo pendapatan belum ditagih = pendapatan pascabayar bulan itu × hari pemakaian belum ditagih ÷ hari kalender. Dihitung ulang setiap bulan.

Saldo ini adalah aset operasi lain engine (aset kontrak, K-95).
Input: L3.OPS73.HARI_BELUM_TAGIH_E10 (mengisi L2.E10.HARI_BELUM_TAGIH; jangan mengisi L2.E10.HARI_BELUM_TAGIH).
Saldo awal: L2.E10.ASET_BELUM_TAGIH per paket dan kanal.

**K-222 Tagihan terbit, dasar piutang, dan dasar PPN E10.** Per paket dan kanal, tagihan terbit dihitung sebagai:
- pendapatan neto (K-216)
- − pendapatan diakui dari saldo prabayar (K-220 butir 1)
- − pendapatan kedaluwarsa (K-220 butir 2)
- − kenaikan saldo pendapatan belum ditagih (K-221: saldo akhir − saldo akhir bulan lalu)
- \+ kenaikan saldo aktivasi ditangguhkan (K-215)
- − kenaikan aset kontrak bundel (K-215).

Penurunan saldo masuk dengan tanda sebaliknya. Paket prabayar penuh tanpa blok tidak hidup menghasilkan tagihan terbit nol.

Per kanal E10:
- Dasar piutang = jumlah tagihan terbit atas paket × (1 − porsi penjualan internal E10 kanal itu).
- Dasar PPN keluaran = jumlah atas paket dari (tagihan terbit + kas diterima di muka, K-220 butir 4) × (1 − porsi penjualan internal E10 kanal itu).

Pendapatan kedaluwarsa tidak dikenai PPN lagi. Kas prabayar sudah dikenai PPN saat diterima.

**K-223 Biaya memperoleh kontrak dan komisi perpanjangan.** Per paket dan kanal:
- Komisi dikapitalisasi = pelanggan baru setelah skenario (K-211) × komisi inkremental per pelanggan baru. Dibayar tunai bulan itu, tanpa PPN, dan tidak lewat laba rugi.
- Amortisasi = saldo aset biaya memperoleh kontrak akhir bulan lalu ÷ umur pelanggan rata-rata paket itu (bulan). Komisi yang dikapitalisasi bulan itu baru diamortisasi mulai bulan berikutnya.
- Saldo aset akhir = saldo bulan lalu + komisi dikapitalisasi − amortisasi. Saldo ini adalah aset operasi lain engine (K-95).
- Komisi perpanjangan = pelanggan akhir **bulan lalu** × porsi pelanggan memasuki perpanjangan × komisi perpanjangan per pelanggan. Dibebankan langsung.

Amortisasi dan komisi perpanjangan masuk beban penjualan (K-44). Komisi perpanjangan masuk dasar PPN masukan dan utang lain-lain (K-81, K-92), sedangkan amortisasi tidak. Keduanya tidak masuk akrual. Umur pelanggan juga dipakai blok bundel dan aktivasi (K-215).
Input: L2.E10.KOMISI_UNIT, L3.OPS73.UMUR_PELANGGAN_E10 (mengisi L2.E10.UMUR_PELANGGAN; jangan mengisi L2.E10.UMUR_PELANGGAN), L2.E10.PORSI_PERPANJANG, L2.E10.KOMISI_PERP_UNIT.
Saldo awal: L2.E10.ASET_KOMISI per paket dan kanal.

**K-224 Pungutan regulator (tidak hidup).** Rumus blok ini:
- Pungutan per paket dan kanal = pendapatan kotor × persen pungutan kanal. Pungutan masuk beban pokok paket (K-237).
- Saldo utang pungutan = jumlah pungutan bulan itu × hari belum disetor ÷ hari kalender. Saldo ini adalah liabilitas operasi lain engine.

Di masukan ini isiannya kosong, jadi nilainya nol.
Input: L2.E10.PUNGUTAN_PCT, L2.E10.HARI_BAYAR_PUNGUTAN (kosong).
Saldo awal: L2.E10.SALDO_PUNGUTAN (nol).

---

## D. Persediaan, aset engine, dan biaya langsung

### D.1 Engine marketplace (E12)

**K-28 Unit blok kuota (tidak hidup).** Per kanal, dihitung berurutan:
1. Unit blok dipakai = transaksi prinsipal × (1 − tingkat pembatalan).
2. Unit hangus = stok akhir bulan lalu × porsi hangus.
3. Target stok = unit dipakai **bulan berikut** × hari stok ÷ hari kalender bulan itu.
4. Pembelian unit = unit dipakai + unit hangus + target − stok bulan lalu. Bila hasilnya negatif, pembelian nol.
5. Stok akhir = stok bulan lalu + pembelian − unit dipakai − unit hangus.

Di masukan ini tidak ada kanal PRINSIPAL dan stok pembuka nol, jadi semua angka blok nol.
Input: L2.E12.HANGUS_PCT, L2.E12.HARI_STOK_BLOK (kosong).
Saldo awal: L2.E12.STOK_UNIT (nol).

**K-28a Nilai blok (tidak hidup).**
- Harga beli setelah skenario = tarif net × (1 + skenario bahan).
- Nilai pembelian = pembelian unit × harga beli setelah skenario.
- Harga rata-rata = (saldo Rp bulan lalu + nilai pembelian) ÷ (stok bulan lalu + pembelian unit). Bila penyebutnya nol, harga rata-rata nol.
- Beban pokok blok = unit dipakai × harga rata-rata.
- Kerugian blok hangus = unit hangus × harga rata-rata.
- Saldo Rp akhir = saldo Rp bulan lalu + nilai pembelian − beban pokok blok − kerugian blok hangus.

Saldo Rp blok adalah persediaan (K-94). Di masukan ini semua angka ini nol.
Input: L2.E12.HARGA_BELI (kosong).
Saldo awal: L2.E12.SALDO_BLOK (nol).

**K-28b Deposit kepada pemasok (tidak hidup).**
- Deposit dipakai = yang lebih kecil antara (saldo akhir bulan lalu + deposit dibayar) dan (nilai pembelian blok × porsi dilunasi deposit).
- Saldo akhir = saldo bulan lalu + dibayar − dipakai.

Deposit adalah aset operasi lain engine. Di masukan ini nilainya nol.
Input: L2.E12.DEPOSIT_BAYAR, L2.E12.PORSI_DEPOSIT (kosong).
Saldo awal: L2.E12.DEPOSIT (nol).

**K-29 Biaya tur dan biaya pihak ketiga (tidak hidup).**
- Biaya tur = jumlah biaya per unit atas komponen × unit blok dipakai × indeks inflasi × (1 + skenario bahan).
- Biaya pihak ketiga = transaksi (kedua peran) × biaya per transaksi × indeks inflasi.

Keduanya nol di masukan ini. Dimensi komponen `m` diisi satu anggota yang tidak dipakai (bagian P).
Input: L2.E12.BIAYA_UNIT, L2.E12.PIHAK3_UNIT (kosong).

**K-29a Biaya pembayaran, kompensasi, selisih tarif, dan kerugian penipuan.** Per kanal, tidak diindeks:
- Biaya kartu dan gerbang pembayaran = penerimaan tunai dari pembeli (K-20) × persen biaya kartu.
- Kompensasi keluhan = NTB × persen kompensasi.
- Selisih tarif pemasok = NTB agen × persen selisih (kosong di masukan ini).
- Kerugian penipuan dan tolak bayar = NTB × persen kerugian.

Keempatnya masuk beban pokok (K-37) dan dibayar tunai bulan itu: tanpa PPN masukan, tanpa utang, dan tanpa akrual.
Input: L3.OPS73.KARTU_PCT_E12 (mengisi L2.E12.KARTU_PCT), L3.OPS73.FRAUD_PCT_E12 (mengisi L2.E12.FRAUD_PCT), L2.E12.KOMP_PCT, L2.E12.SELISIH_PCT. Jangan mengisi L2.E12.KARTU_PCT dan L2.E12.FRAUD_PCT.

**K-29b Kasbon operasional (tidak hidup).** Saldo per kanal = biaya tur (K-29) × hari kasbon ÷ hari kalender. Di masukan ini nilainya nol.
Input: L2.E12.HARI_KASBON (kosong).
Saldo awal: L2.E12.UM_PEMANDU (nol).

**K-29c Utang biaya langsung dan dasar PPN masukan E12 (bernilai nol).**
- Utang biaya langsung per kanal = (nilai pembelian blok − deposit dipakai + biaya tur + biaya pihak ketiga) × (1 + tarif PPN × porsi PPN masukan) × hari utang biaya ÷ hari kalender.
- Dasar PPN masukan E12 = jumlah atas kanal dari (nilai pembelian blok + biaya tur + biaya pihak ketiga).

Keduanya nol di masukan ini.
Input: L2.E12.HARI_UTANG_BIAYA (kosong).
Saldo awal: L2.E12.UTANG_BIAYA (nol).

### D.2 Engine langganan (E10)

**K-228 Perangkat pelanggan (tidak hidup).** Rumus blok ini, per jenis perangkat `v`:
- Kebutuhan perangkat = jumlah atas paket dan kanal dari pelanggan baru setelah skenario × perangkat per pelanggan baru. Sebagian dijual lewat bundel (× porsi dijual), sisanya dipasang dan dimiliki penyedia.
- Harga beli setelah kurs dan skenario = (harga rupiah + harga USD × kurs) × (1 + skenario bahan).
- Target stok = perangkat dijual **bulan berikut** × hari stok ÷ hari kalender.
- Pembelian unit = perangkat dijual + target − stok bulan lalu. Bila hasilnya negatif, pembelian nol.
- Harga rata-rata tertimbang = (saldo Rp bulan lalu + nilai beli) ÷ (stok bulan lalu + pembelian unit). Bila penyebutnya nol, harga rata-rata nol.
- Beban pokok perangkat = perangkat dijual × harga rata-rata.
- Perangkat dipasang = unit dipasang × biaya perolehan per unit × (1 + skenario bahan). Ini aset tetap engine yang dibeli tunai dan masuk dasar PPN masukan engine.
- Penyusutan perangkat dipasang = nilai buku akhir bulan lalu ÷ sisa umur rata-rata (bulan). Pembagi ini wajib tidak nol walaupun nilai bukunya nol (bagian P).

Di masukan ini satu-satunya anggota perangkat tidak dipakai dan semua isiannya kosong (kecuali pengganjal umur 1 dan harga jual berdiri sendiri 1), jadi semua angka perangkat nol.
Input: L2.E10.HARGA_LOKAL, L2.E10.HARGA_USD, L2.E10.DIO_PERANGKAT, L2.E10.HARGA_PASANG, L2.E10.UMUR_PERANGKAT.
Saldo awal: L2.E10.STOK_UNIT, L2.E10.SALDO_PERANGKAT, L2.E10.ASET_PERANGKAT (nol).

**K-229 Biaya per pemakaian dan dukungan pelanggan.** Per paket:
- Biaya per pemakaian (hosting dan cloud, verifikasi akun, moderasi konten) = pelanggan ditagih per paket (K-211 butir 5) × pemakaian per pelanggan jenis biaya itu × harga per satuan jenis itu × (1 + skenario bahan), dijumlah atas jenis biaya. **Tidak diindeks inflasi.**
- Biaya dukungan pelanggan = pelanggan ditagih per paket × tiket per pelanggan × biaya per tiket × indeks inflasi.

Keduanya masuk beban pokok paket (K-237), overhead tunai engine (akrual K-66, dasar PPN masukan K-81, dan utang lain-lain K-92).
Input: L3.OPS73.PAKAI_BIAYA_E10 (mengisi L2.E10.PAKAI_BIAYA), L3.OPS73.HARGA_BIAYA_E10 (mengisi L2.E10.HARGA_BIAYA), L3.OPS73.TIKET_PER_PEL_E10 (mengisi L2.E10.TIKET_PER_PEL), L3.OPS73.BIAYA_TIKET_E10 (mengisi L2.E10.BIAYA_TIKET). Jangan mengisi keempat baris L2 itu.

**K-229a Biaya pasokan dari engine lain.** Biaya pasokan = volume terdistribusi dari engine pasokan × biaya pasokan per satuan. Nilainya tidak diindeks dan tidak terkena skenario.
- Di paket ini volume terdistribusi adalah **voucher langganan yang dijual lewat checkout marketplace**, dan biaya per satuan adalah komisi per voucher.
- Biaya pasokan masuk beban pokok E10 (K-237) dan "pembelian" engine (K-81, K-91), lalu dieliminasi di lapis umum (K-242).
- Susut jaringan = volume terdistribusi − volume tertagih (K-213). Ini pos memo yang tidak bermakna di paket ini, karena kedua volume memakai satuan berbeda (bagian O).

Input: L2.E10.VOL_DISTRIBUSI, L2.E10.BIAYA_PASOKAN_UNIT.

**K-229b Tenaga teknologi: biaya per jam, kapitalisasi, dan beban riset.**
1. Biaya SDM tenaga teknologi dan layanan E10 = biaya SDM kelompok LANGSUNG seluruhnya (K-58, termasuk upah harian E12, K-52) × porsi biaya bersama E10 (K-241).
2. Biaya per jam = butir 1 ÷ (jam tenaga operasi layanan + jumlah jam tenaga teknologi semua fase). Pembagi ini wajib tidak nol.
3. Per fase `h`: biaya dikapitalisasi = jam fase × biaya per jam × porsi kapitalisasi fase itu.
4. Per fase `h`: beban penelitian dan pengembangan = jam fase × biaya per jam × (1 − porsi kapitalisasi). Fase dengan porsi kosong (riset dan pemeliharaan) seluruhnya menjadi beban penelitian dan pengembangan.
5. Biaya SDM operasi layanan = butir 1 − jumlah dikapitalisasi − jumlah beban penelitian dan pengembangan, yaitu jam operasi × biaya per jam. Jumlah ini menjadi pool 1 E10 (K-231).

Penyajian:
- Biaya dikapitalisasi menambah perangkat lunak dalam pengembangan (K-229c) dan keluar di **arus kas investasi** (K-103), tanpa PPN.
- Di TB, akun gaji tetap memuat biaya SDM penuh. Jumlah yang dikapitalisasi dicatat sekali lagi di akun `KAPITALISASI_BIAYA` sebagai pengurang beban (kredit), berlawanan dengan penambahan aset (bagian O).
- Beban penelitian dan pengembangan disajikan di **pendapatan (beban) lain-lain** (K-100), bukan di beban pokok, beban penjualan, atau beban umum.
- Jam produktif per orang hanya dipakai pos memo kebutuhan orang: (jam operasi + jam fase) ÷ jam produktif.

Input: L3.OPS73.JAM_FASE_E10 (mengisi L2.E10.JAM_FASE), L3.OPS73.JAM_OPERASI_E10 (mengisi L2.E10.JAM_OPERASI), L3.OPS73.JAM_PRODUKTIF_E10 (mengisi L2.E10.JAM_PRODUKTIF), L3.OPS73.PORSI_KAPITAL_E10 (mengisi L2.E10.PORSI_KAPITAL). Jangan mengisi keempat baris L2 itu.

**K-229c Perangkat lunak dalam pengembangan, rilis, dan amortisasi.**
- Rilis ke siap pakai = (saldo perangkat lunak dalam pengembangan akhir bulan lalu + biaya dikapitalisasi bulan itu) × porsi rilis bulan itu.
- Saldo perangkat lunak dalam pengembangan akhir = saldo bulan lalu + dikapitalisasi − rilis.
- Amortisasi = saldo perangkat lunak siap pakai **akhir bulan lalu** ÷ umur manfaat (bulan). Karena itu nilai yang dirilis bulan itu baru diamortisasi mulai bulan berikutnya.
- Saldo perangkat lunak siap pakai akhir = saldo bulan lalu + rilis − amortisasi.

Penyajian:
- Amortisasi masuk beban pokok E10 (K-237) dan penyusutan total (K-101).
- Kedua saldo adalah aset tetap engine di jumlah aset (K-102), bukan register aset lapis umum.

Input: L3.OPS73.PORSI_RILIS_E10 (mengisi L2.E10.PORSI_RILIS), L3.OPS73.UMUR_MANFAAT_E10 (mengisi L2.E10.UMUR_MANFAAT). Jangan mengisi L2.E10.PORSI_RILIS dan L2.E10.UMUR_MANFAAT.
Saldo awal: L2.E10.ASET_PL_DEV, L2.E10.ASET_PL_SIAP.

**K-229d Garansi (tidak hidup) dan provisi kontrak merugi.**
- **Garansi.**
  - Beban garansi per paket = (pendapatan lisensi + pendapatan perangkat) × tingkat klaim. Beban ini masuk beban pokok paket.
  - Klaim diselesaikan = saldo provisi garansi akhir bulan lalu × porsi diselesaikan.
  - Saldo provisi garansi akhir = saldo bulan lalu + beban − klaim. Di masukan ini nilainya nol.
- **Provisi kontrak merugi.**
  - Penambahan provisi diisi dalam rupiah pada bulan kontrak diketahui merugi. Seluruhnya langsung masuk beban pokok E10 (K-237).
  - Pemakaian provisi diisi dalam rupiah dan mengurangi saldo serta kas operasi.
  - Saldo provisi akhir = saldo bulan lalu + penambahan − pemakaian. Saldo ini adalah liabilitas operasi lain engine (K-96), bukan provisi umum lapis umum (K-67).
  - Penambahan provisi tidak lewat PPN, utang, atau akrual.

Input: L2.E10.GARANSI_PCT, L2.E10.PORSI_SELESAI_GARANSI, L2.E10.BEBAN_RUGI_KONTRAK, L2.E10.PAKAI_RUGI_KONTRAK.
Saldo awal: L2.E10.SALDO_GARANSI, L2.E10.PROVISI_RUGI.

---

## E. Layanan, pool biaya, dan beban pokok

### E.1 Engine marketplace (E12)

**K-30 Jam layanan, kapasitas, dan utilisasi.**
- Jam layanan per kanal = transaksi (K-11) × jam layanan per transaksi.
- Jam tersedia = (jumlah orang kelompok LANGSUNG (K-50) × porsi biaya bersama E12 + tenaga lepas harian) × jam kerja per orang per hari × hari kerja (K-05).
- Utilisasi layanan = jumlah jam layanan semua kanal ÷ jam tersedia. Nilainya boleh di atas 1.
- Kebutuhan staf layanan (memo) = jumlah jam layanan ÷ (jam kerja per orang per hari × hari kerja).

Input: L3.OPS73.JAM_LAYANAN_UNIT_E12 (mengisi L2.E12.JAM_LAYANAN_UNIT; jangan mengisi L2.E12.JAM_LAYANAN_UNIT), L2.E12.JAM_KERJA_ORANG, L2.E12.HC_HARIAN, L3.OPS73.PORSI_BERSAMA_E12 (mengisi L2.E12.PORSI_BERSAMA; jangan mengisi L2.E12.PORSI_BERSAMA).

**K-30a Shift tambahan.** Kedua engine **tidak punya** blok shift. Tidak ada shift cadangan, biaya shift, atau pembulatan ke atas. Jam layanan yang melebihi kapasitas tidak dibatasi dan tidak menimbulkan biaya.

**K-31 Upah layanan per kanal E12.** Biaya SDM kelompok LANGSUNG seluruhnya (K-58: gaji bulanan, upah harian (K-52), THR, bonus, dan BPJS) × porsi biaya bersama E12 dialokasikan ke kanal E12 menurut porsi jam layanan kanal itu terhadap jumlah jam layanan semua kanal E12. Upah ini tidak terkena faktor serap. Jumlah jam layanan wajib tidak nol (bagian P).

**K-32 Pool biaya layanan E12.** Sembilan pool, dengan sifat dan basis alokasi. Nama pool mengikuti anggota `g` di bagian P; beberapa nama warisan engine perantara umum (mis. "reservasi", "usaha perjalanan") dan di paket ini berarti layanan marketplace.

| No | Pool | Isi | Sifat | Basis alokasi |
|---|---|---|---|---|
| 1 | Upah tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG × porsi biaya bersama E12 | SEMI | jam layanan |
| 2 | Gaji staf layanan | Biaya SDM kelompok STAF_PABRIK × porsi biaya bersama E12 | TETAP | jam layanan |
| 3 | Penyusutan ruang dan peralatan layanan | (Penyusutan aset tetap + penyusutan aset hak guna bertujuan PABRIK, K-62, K-64) × porsi biaya bersama E12 | TETAP | luas ruang |
| 4 | Sistem reservasi dan distribusi | Bagian dasar: dasar × indeks inflasi | SEMI | transaksi |
| 5 | Pusat layanan pelanggan | Bagian dasar: dasar × indeks inflasi | SEMI | jam layanan |
| 6 | Biaya tetap gerbang pembayaran dan bank | Dasar × indeks inflasi | TETAP | transaksi |
| 7 | Pemeliharaan platform dan konten | Dasar × indeks inflasi | TETAP | jam sistem |
| 8 | Asuransi dan jaminan usaha perjalanan | Dasar × indeks inflasi | TETAP | transaksi |
| 9 | Utilitas dan perawatan ruang layanan | Dasar × indeks inflasi | TETAP | luas ruang |

Basis per kanal:
- jam layanan (K-30);
- transaksi (K-11);
- jam sistem = transaksi × jam pemrosesan sistem per transaksi;
- luas ruang layanan, diisi per kanal.

Pool 4 sampai 9 adalah **pool tunai E12**. Jumlahnya (bagian dasar ditambah bagian mengikuti kegiatan, K-32a) masuk overhead tunai engine (K-66, K-81, K-92). Tidak ada pool E12 yang terkena skenario energi.
Input: L2.E12.POOL_SISTEM_DASAR, L2.E12.POOL_PUSAT_LAYANAN_DASAR, L2.E12.POOL_GATEWAY_DASAR, L2.E12.POOL_PLATFORM_DASAR, L2.E12.POOL_JAMINAN_DASAR, L2.E12.POOL_RUANG_DASAR, L2.E12.JAM_SISTEM_UNIT, L2.E12.LUAS_KANAL.

**K-32a Bagian pool E12 yang mengikuti kegiatan (tarif pool).** Pool 4 dan 5 punya tarif pada harga Desember 2026:
- Pool 4 (sistem reservasi dan distribusi), bagian mengikuti kegiatan = tarif per transaksi × jumlah transaksi semua kanal × indeks inflasi.
- Pool 5 (pusat layanan pelanggan), bagian mengikuti kegiatan = tarif per jam × jumlah jam layanan semua kanal × indeks inflasi.
- Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan, dan jumlah inilah yang dibayar.
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-33), faktor serap (K-34), dan alokasi (K-35).
- Bagian mengikuti kegiatan dibebankan **langsung** ke kanal tanpa faktor serap. Bagian pool 4 dibagi menurut porsi transaksi kanal, dan bagian pool 5 menurut porsi jam layanan kanal. Bila jumlah basisnya nol, bagian itu nol.

Input: L2.E12.POOL_SISTEM_TARIF, L2.E12.POOL_PUSAT_LAYANAN_TARIF.

**K-33 Pemisahan variabel dan tetap E12.** Bagian variabel pool = nilai pool (pool 4 dan 5: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap.
Input: L2.E12.POOL_VAR_PCT.

**K-34 Faktor serap dan beban kapasitas menganggur E12.**
- Faktor serap = yang lebih kecil antara 1 dan (utilisasi layanan (K-30) ÷ utilisasi kapasitas normal).
- Bagian tetap yang diserap = bagian tetap tiap pool × faktor serap.
- Bagian tetap yang tidak terserap = jumlah bagian tetap semua pool − jumlah yang diserap. Bagian ini menjadi beban kapasitas menganggur E12 di beban pokok bulan itu, tidak dibebankan ke kanal.

Input: L2.E12.KAP_NORMAL (wajib tidak nol).

**K-35 Alokasi pool E12.**
1. Kumpulkan sembilan pool (K-32; untuk pool 4 dan 5 bagian dasar saja).
2. Pecah tiap pool menjadi bagian variabel dan tetap (K-33), lalu hitung faktor serap (K-34).
3. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke kanal menurut porsi basis kanal itu terhadap jumlah basis semua kanal (tabel K-32). Bila jumlah basis suatu pool nol, (variabel + tetap terserap) pool itu tidak dialokasikan dan ditambahkan ke beban kapasitas menganggur.
4. Tambahkan bagian mengikuti kegiatan per kanal (K-32a). Hasilnya adalah **overhead per kanal**.

Tidak ada alokasi bertahap antarpool. Kontrol: jumlah overhead semua kanal + beban kapasitas menganggur = jumlah nilai sembilan pool (bagian dasar) + bagian mengikuti kegiatan.

**K-36 Varians beban pokok E12.** E12 tidak punya baris varians; varians nol.

**K-37 Beban pokok E12.** Biaya langsung per kanal = beban pokok blok + kerugian blok hangus (K-28a) + biaya tur + biaya pihak ketiga (K-29) + biaya pembayaran + kompensasi + selisih tarif + kerugian penipuan (K-29a) + upah layanan per kanal (K-31) + overhead per kanal (K-35). Beban pokok E12 = jumlah biaya langsung semua kanal + beban kapasitas menganggur E12 (K-34). Beban pokok di laporan dibentuk di K-243.

### E.2 Engine langganan (E10)

**K-230 Kapasitas segmen dan utilisasi penentu.** Per segmen kapasitas `w`:
- Beban segmen = jumlah atas paket dari (pelanggan ditagih per paket × beban kapasitas per pelanggan paket × porsi beban paket di segmen itu).
- Utilisasi segmen = beban segmen ÷ kapasitas segmen bulan itu. Bila kapasitas kosong, utilisasi nol.
- Utilisasi penentu = utilisasi segmen **tertinggi**. Segmen penentu adalah segmen dengan utilisasi itu (memo).
- Cek kapasitas (memo) = kapasitas − beban, bila negatif.

Input: L3.OPS73.MUATAN_PEL_E10 (mengisi L2.E10.MUATAN_PEL), L3.OPS73.PORSI_SEGMEN_E10 (mengisi L2.E10.PORSI_SEGMEN), L3.OPS73.KAP_JARINGAN_E10 (mengisi L2.E10.KAP_JARINGAN). Jangan mengisi ketiga baris L2 itu.

**K-231 Pool biaya layanan E10.** Delapan pool, dengan sifat dan basis alokasi ke paket:

| No | Pool | Isi | Sifat | Basis alokasi |
|---|---|---|---|---|
| 1 | Biaya SDM operasi layanan | Jam operasi × biaya per jam (K-229b butir 5) | SEMI | jam tenaga layanan |
| 2 | Upah tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG × porsi biaya bersama E10 | SEMI | jam tenaga layanan |
| 3 | Gaji staf layanan | Biaya SDM kelompok STAF_PABRIK × porsi biaya bersama E10 | TETAP | jam tenaga layanan |
| 4 | Penyusutan fasilitas layanan | (Penyusutan aset tetap + penyusutan aset hak guna bertujuan PABRIK) × porsi biaya bersama E10 | TETAP | jam server |
| 5 | Pusat data dan kolokasi | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | jam server |
| 6 | Keamanan siber dan kepatuhan | Dasar × indeks inflasi | TETAP | jam tenaga layanan |
| 7 | Pemeliharaan platform dan jaringan | Bagian dasar: dasar × indeks inflasi | SEMI | pelanggan ditagih |
| 8 | Asuransi layanan dan tanggung gugat | Dasar × indeks inflasi | TETAP | jam server |

Basis per paket:
- jam tenaga layanan per paket (diisi);
- jam server per paket (diisi);
- pelanggan ditagih per paket (K-211 butir 5).

Luas fasilitas per paket diisi tetapi tidak dipakai pool mana pun. Pool 5 sampai 8 adalah **pool tunai E10**. Jumlahnya (bagian dasar ditambah bagian mengikuti kegiatan, K-232), ditambah biaya per pemakaian dan biaya dukungan (K-229), menjadi overhead tunai E10 (K-66, K-81, K-92).
Input: L3.OPS73.POOL_PUSAT_DATA_DASAR_E10 (mengisi L2.E10.POOL_PUSAT_DATA_DASAR), L3.OPS73.POOL_KEAMANAN_DASAR_E10 (mengisi L2.E10.POOL_KEAMANAN_DASAR), L3.OPS73.POOL_PEML_PLATFORM_DASAR_E10 (mengisi L2.E10.POOL_PEML_PLATFORM_DASAR), L3.OPS73.POOL_ASURANSI_DASAR_E10 (mengisi L2.E10.POOL_ASURANSI_DASAR), L3.OPS73.JAM_ORANG_PLAN_E10 (mengisi L2.E10.JAM_ORANG_PLAN), L3.OPS73.JAM_MESIN_PLAN_E10 (mengisi L2.E10.JAM_MESIN_PLAN), L3.OPS73.LUAS_PLAN_E10 (mengisi L2.E10.LUAS_PLAN). Jangan mengisi ketujuh baris L2 itu. Porsi biaya bersama E10: K-241.

**K-232 Bagian pool E10 yang mengikuti kegiatan (tarif pool).** Pool 5 dan 7 punya tarif pada harga Desember 2026:
- Pool 5 (pusat data), bagian mengikuti kegiatan = tarif per jam server × jumlah jam server semua paket × indeks inflasi × (1 + skenario energi).
- Pool 7 (pemeliharaan platform), bagian mengikuti kegiatan = tarif per pelanggan × jumlah pelanggan ditagih semua paket × indeks inflasi.
- Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan, dan jumlah inilah yang dibayar.
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap, faktor serap, dan alokasi (K-233 sampai K-235).
- Bagian mengikuti kegiatan dibebankan **langsung** ke paket tanpa faktor serap. Bagian pool 5 dibagi menurut porsi jam server paket, dan bagian pool 7 menurut porsi pelanggan ditagih paket. Bila jumlah basisnya nol, bagian itu nol.

Input: L2.E10.POOL_PUSAT_DATA_TARIF, L2.E10.POOL_PEML_PLATFORM_TARIF.

**K-233 Pemisahan variabel dan tetap E10.** Bagian variabel pool = nilai pool (pool 5 dan 7: bagian dasar saja) × porsi variabel pool itu, dan sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap, **termasuk pool 1** (biaya SDM operasi layanan) di masukan ini walaupun sifatnya SEMI.
Input: L3.OPS73.POOL_VAR_PCT_E10 (mengisi L2.E10.POOL_VAR_PCT; jangan mengisi L2.E10.POOL_VAR_PCT).

**K-234 Faktor serap dan beban kapasitas menganggur E10.**
- Faktor serap = yang lebih kecil antara 1 dan (utilisasi penentu (K-230) ÷ utilisasi kapasitas normal).
- Bagian tetap yang diserap = bagian tetap tiap pool × faktor serap.
- Bagian tetap yang tidak terserap (jumlah bagian tetap − jumlah yang diserap) menjadi beban kapasitas menganggur E10 di beban pokok bulan itu, tidak dibebankan ke paket.

Faktor serap E10 berbeda dari faktor serap E12. Dasarnya adalah utilisasi kapasitas segmen (pelanggan), bukan jam layanan.
Input: L3.OPS73.KAP_NORMAL_E10 (mengisi L2.E10.KAP_NORMAL; jangan mengisi L2.E10.KAP_NORMAL; wajib tidak nol).

**K-235 Alokasi pool E10 ke paket.**
1. Kumpulkan delapan pool (K-231; untuk pool 5 dan 7 bagian dasar saja).
2. Pecah tiap pool (K-233), lalu hitung faktor serap (K-234).
3. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke paket menurut porsi basis paket itu terhadap jumlah basis semua paket. Bila jumlah basis suatu pool nol, (variabel + tetap terserap) pool itu ditambahkan ke beban kapasitas menganggur.
4. Tambahkan bagian mengikuti kegiatan per paket (K-232). Hasilnya adalah **overhead per paket**.

Kontrol: jumlah overhead semua paket + beban kapasitas menganggur = jumlah nilai delapan pool (bagian dasar) + bagian mengikuti kegiatan.

**K-236 Varians beban pokok E10.** Varians = beban pokok menurut buku besar − jumlah beban pokok menurut kartu biaya per paket, **hanya** di bulan berstatus AKTUAL. Di bulan BP nilainya nol.
Input: L2.E10.BIAYA_GL, L2.E10.BIAYA_KARTU (pembanding aktual; kosong).

**K-237 Beban pokok E10.**
- Beban pokok langsung per paket = biaya per pemakaian + biaya dukungan (K-229) + overhead per paket (K-235) + pungutan regulator (K-224) + beban garansi (K-229d).
- Beban pokok E10 = jumlah beban pokok langsung semua paket
  - \+ beban pokok perangkat bundel (K-228)
  - \+ biaya pasokan (K-229a)
  - \+ amortisasi perangkat lunak (K-229c)
  - \+ penyusutan perangkat dipasang (K-228)
  - \+ beban kapasitas menganggur E10 (K-234)
  - \+ varians (K-236)
  - \+ penambahan provisi kontrak merugi (K-229d).

Beban penelitian dan pengembangan dan amortisasi komisi **tidak** masuk beban pokok (K-229b, K-223). Beban pokok di laporan dibentuk di K-243.

### E.3 Aliran antar-engine dan lingkup

**K-240 Lingkup kanal.** Lapis umum memakai ketiga kanal, dengan urutan `komisi transaksi platform`, `langganan konsumen`, `iklan tayang`. Kanal-kanal ini menjadi dasar piutang, cadangan kerugian, DSO, porsi kena PPN, komisi lapis umum, pengiriman, listing, dan uang muka pelanggan lapis umum.
- Setiap engine hanya menghitung kanal miliknya: E12 hanya `komisi transaksi platform`, E10 hanya `langganan konsumen` dan `iklan tayang`.
- Angka per kanal yang dibaca lapis umum (pendapatan neto, dasar piutang, dasar PPN, transaksi atau pelanggan ditagih untuk pengiriman) = angka E12 kanal itu + angka E10 kanal itu. Engine yang tidak memiliki kanal itu menyumbang nol.
- PPN di dalam piutang mengikuti engine pemilik kanal (K-90): di kanal E12 hanya PPN atas komisi neto dan biaya layanan bagian kredit (K-20); di kanal E10 PPN atas seluruh tagihan terbit.
- Pengiriman per kanal memakai transaksi E12 (K-11) atau pelanggan ditagih E10 (K-211 butir 4) sebagai "unit terjual".

**K-241 Biaya bersama lapis umum.** Biaya berikut dibagi ke kedua engine dengan porsi biaya bersama E12 dan porsi biaya bersama E10 (masukan: 0,45 dan 0,55; jumlahnya harus 1):
- biaya SDM kelompok LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK (K-58);
- penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64).

Bagian masing-masing engine:
- E12: LANGSUNG ke upah layanan per kanal (K-31); TIDAK_LANGSUNG, STAF_PABRIK, dan penyusutan PABRIK ke pool 1, 2, dan 3 (K-32).
- E10: LANGSUNG ke tenaga teknologi (K-229b), lalu ke kapitalisasi, beban penelitian dan pengembangan, dan pool 1; TIDAK_LANGSUNG ke pool 2; STAF_PABRIK ke pool 3; penyusutan PABRIK ke pool 4 (K-231).

Hal yang perlu diperhatikan:
- Biaya SDM LANGSUNG memuat upah harian yang berasal dari E12 (K-52), jadi 55% upah itu ikut dipikul E10.
- Jumlah orang LANGSUNG × porsi E12 juga menentukan jam tersedia E12 (K-30).
- Lapis umum tidak membebankan biaya bersama ini di tempat lain. Bila jumlah kedua porsi bukan 1, sebagian biaya hilang dari laba rugi atau terhitung dua kali, dan cek biaya bersama (memo) tidak nol.

Input: L3.OPS73.PORSI_BERSAMA_E12 (mengisi L2.E12.PORSI_BERSAMA), L3.OPS73.PORSI_BERSAMA_E10 (mengisi L2.E10.PORSI_BERSAMA). Jangan mengisi L2.E10.PORSI_BERSAMA.

**K-242 Penjualan internal dan eliminasi.** Voucher langganan dijual lewat checkout marketplace. Sebagian pendapatan neto kanal komisi E12 adalah komisi atas voucher itu.
- Penjualan internal = jumlah atas kanal dari (pendapatan neto kanal E12 × porsi penjualan internal kanal itu) + jumlah yang sama untuk E10. Porsi E10 kosong di masukan ini.
- Di sisi E10, komisi voucher itu dicatat sebagai biaya pasokan (K-229a). Di masukan ini biaya pasokan dibuat **sama persis** dengan penjualan internal setiap bulan.

Eliminasi di lapis umum (sekali):
- Pendapatan bersih = jumlah pendapatan neto semua kanal kedua engine − penjualan internal.
- Beban pokok = beban pokok E12 + beban pokok E10 − penjualan internal.
- Dasar piutang dan dasar PPN keluaran setiap kanal dikalikan (1 − porsi penjualan internal kanal itu) di engine pemiliknya (K-20, K-80, K-222). PPN di dalam tagihan kredit E12 (K-20) dihitung dari dasar PPN yang sudah dieliminasi, jadi tidak dikalikan faktor ini sekali lagi.
- Pembelian engine untuk PPN masukan dan utang usaha = biaya pasokan E10 + pembelian perangkat E10 + pembelian E12 (nol) − penjualan internal (K-81, K-91).

Karena biaya pasokan sama dengan penjualan internal, pembelian bersih ini nol, sehingga tidak ada PPN masukan dan utang usaha atas pasokan internal. Bila keduanya tidak sama, selisihnya menjadi pembelian bersih (bisa negatif) yang dikenai PPN masukan dan utang usaha bahan. Komisi lapis umum (K-41) memakai pendapatan neto kanal **sebelum** eliminasi.
Input: L2.E12.PORSI_INTERNAL, L2.E10.PORSI_INTERNAL.

**K-243 Penjumlahan ekspor kedua engine ke lapis umum.** Setiap angka yang dibaca lapis umum dari engine adalah jumlah angka E12 dan E10:

| Angka di lapis umum | E12 | E10 |
|---|---|---|
| Pendapatan neto per kanal | K-16 | K-216 |
| Beban pokok | K-37 | K-237 |
| Beban penjualan engine (K-44) | beban promo + beban penjualan khusus | amortisasi komisi + komisi perpanjangan |
| Bagian beban penjualan engine tanpa PPN dan utang | beban promo | amortisasi komisi |
| Overhead tunai (K-66, K-81, K-92) | pool 4–9 termasuk bagian mengikuti kegiatan | pool 5–8 termasuk bagian mengikuti kegiatan + biaya per pemakaian + biaya dukungan |
| Pembelian (K-81, K-91) | nol | biaya pasokan + pembelian perangkat |
| Dasar PPN masukan engine | pembelian blok + biaya tur + pihak ketiga | perangkat dipasang |
| Persediaan (K-94) | saldo blok | saldo perangkat |
| Aset operasi lain (K-95) | deposit + piutang refund + kasbon | pendapatan belum ditagih + aset kontrak bundel + aset biaya memperoleh kontrak |
| Liabilitas operasi lain (K-96) | dana titipan + utang kepada mitra + utang biaya langsung + uang muka pembeli + dana jamaah + utang pungutan + liabilitas poin + saldo dompet | saldo prabayar + aktivasi ditangguhkan + utang pungutan regulator + provisi garansi + provisi kontrak merugi |
| Kas dibatasi (K-102) | rekening penampung (K-24) | nol |
| Aset tetap engine (K-102) | nol | perangkat lunak dalam pengembangan + siap pakai + perangkat dipasang |
| Belanja aset tetap engine (K-103) | nol | biaya dikapitalisasi + perangkat dipasang |
| Penyusutan engine (K-101) | nol | amortisasi perangkat lunak + penyusutan perangkat |
| Pendapatan (beban) lain-lain engine (K-100) | nol | − beban penelitian dan pengembangan |
| Upah harian dan pekerja harian (K-52) | upah harian; tenaga lepas harian | nol |

Pos ekspor lain (pendapatan sampingan, beban keuangan, investasi, PPh final, koreksi fiskal, bunga dikapitalisasi, pelepasan aset engine) nol di kedua engine.

