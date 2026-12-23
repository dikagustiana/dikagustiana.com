# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-73 (platform digital terpadu: marketplace berbasis komisi, langganan, dan iklan)

Paket: lapis 1 umum, dua engine dalam satu entitas, dan lapis khusus OPS-73.
- **E12 (marketplace):** platform perantara dengan peran agen atau prinsipal, dana titipan, dompet, dan poin.
- **E10 (langganan dan iklan):** pelanggan berulang, saldo prabayar, iklan berjenjang, kapitalisasi pengembangan perangkat lunak, dan pool pusat data.
Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, dan BP-SKEMA §1–§3.

Dokumen ini menjelaskan cara templat **dimaksudkan** menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03. Kebijakan yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya; untuk nomor bertanda itu, jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus kedua engine dan OPS-73, dengan subjudul per engine dan aliran antar-engine di E.3 (K-240 sampai K-243). Kata "kanal" di lapis umum berarti salah satu dari tiga kanal paket (K-240).

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, dan persen ditulis sebagai pecahan. Satuan volume:
- E12: transaksi selesai;
- E10: pelanggan (pemakaian dalam satuan tayang);
- jam untuk jam layanan, jam tenaga, dan jam server.

Pelanggan, transaksi, dan jam boleh pecahan. Tidak ada pembulatan di langkah antara: hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Nilai transaksi, biaya layanan, harga paket, tarif iklan, dan tarif biaya adalah harga **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03 Nilai bulan berikut di bulan terakhir.** Beberapa target stok memakai arus bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral).

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur. Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan (mis. Minggu).
Input: L1.1.HARI_LIBUR.

**K-06† Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians beban pokok E10 (K-236) dan semua pembanding aktual bernilai nol pada bulan BP. E12 tidak punya varians.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah yang diisi di Januari sudah berlaku penuh di Januari. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), dasar pool tunai dan tarif pool E12 (K-32, K-32a), dasar pool tunai dan tarif pool E10 (K-231, K-232), dan biaya per tiket dukungan E10 (K-229).
- Diindeks upah: gaji pokok + tunjangan (K-51) dan tarif jam tenaga lepas harian (K-52).
- Tidak diindeks (nilai nominal bulan itu):
  - E12: nilai transaksi, biaya layanan per transaksi, dan semua persen E12;
  - E10: harga paket, tarif jenjang, **harga biaya per pemakaian** (K-229), komisi per pelanggan, dan biaya pasokan per satuan;
  - beban penjualan khusus E12 dan provisi kontrak merugi;
  - ongkos kirim, listing, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke:
- SKEN_VOL: transaksi E12 (K-11), pelanggan baru E10 (K-211), dan lisensi baru E10;
- SKEN_HARGA: nilai transaksi E12 (K-11), harga paket dan tagihan pemakaian E10 (K-212, K-213), dan harga lisensi;
- SKEN_BAHAN: biaya per pemakaian E10 (K-229), harga perangkat E10 (K-228), serta tarif net blok dan biaya tur E12;
- SKEN_ENERGI: pool pusat data E10, bagian dasar dan bagian mengikuti kegiatan (K-231, K-232);
- SKEN_UPAH: dasar upah bulanan dan upah harian (K-51, K-52).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Satu-satunya harga valas engine adalah harga beli perangkat E10 dalam USD, dikonversi dengan kurs bulan itu (K-228, tidak hidup). Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada skenario dasar seluruhnya kosong.
Input: L1.1.KURS, L2.E10.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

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

---

## F. Beban penjualan

**K-40† Pengiriman.** "Unit terjual" per kanal (K-240) dikalikan ongkos kirim per unit kanal itu:
- kanal E12: transaksi;
- kanal E10: pelanggan ditagih.

Tidak diindeks. Pengiriman kena PPN masukan dan masuk utang lain-lain. Di masukan ini isiannya kosong.
Input: L1.8.KIRIM_UNIT.

**K-41† Komisi.** Pendapatan neto kanal sebelum eliminasi internal (K-16, K-216, K-242) × persen komisi kanal itu. Ini komisi yang **dibayar** kepada penjual atau agensi iklan. Komisi ini berbeda dari:
- komisi yang **diterima** E12 (pendapatan, K-12);
- komisi perolehan pelanggan E10 yang dikapitalisasi (K-223).

Komisi ini dibayar tunai di bulan yang sama, tanpa PPN masukan dan tanpa utang.
Input: L1.8.KOMISI_PCT.

**K-42 Promosi.** Dasar promosi × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.PROMOSI_DASAR.

**K-43 Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Beban penjualan terdiri atas:
- pengiriman (K-40), komisi (K-41), promosi, dan listing;
- biaya SDM kelompok JUAL dan penyusutan aset tetap dan aset hak guna bertujuan JUAL;
- beban kerugian piutang (K-90);
- beban penjualan engine (K-243): beban promo E12 (K-15a), beban penjualan khusus E12 (K-18), amortisasi biaya memperoleh kontrak E10, dan komisi perpanjangan E10 (K-223).

Yang kena PPN masukan dan masuk utang lain-lain dari beban penjualan engine hanya beban penjualan khusus E12 dan komisi perpanjangan E10. Tidak ada biaya retur.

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

**K-50† Kelompok dan jumlah orang.** Lima kelompok:
- LANGSUNG: tenaga teknologi dan layanan langsung, dipikul kedua engine (K-241);
- TIDAK_LANGSUNG: supervisor dan administrasi operasi;
- STAF_PABRIK: staf layanan dan infrastruktur;
- JUAL;
- UMUM.

Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di OPS-73). Jumlah orang LANGSUNG × porsi biaya bersama E12 ikut menentukan jam tersedia E12 (K-30). Tenaga lepas harian tidak dihitung per orang; biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah tenaga lepas harian.** Hanya untuk kelompok LANGSUNG, dan hanya berasal dari E12. E10 tidak punya upah harian atau borongan.

Upah harian = jumlah tenaga lepas harian E12 × jam kerja per orang per hari × hari kerja (K-05) × tarif jam harian × indeks upah × (1 + skenario upah).

Upah ini tidak bergantung pada transaksi. Ia masuk biaya SDM LANGSUNG, lalu dibagi ke kedua engine (K-241).
Input: L2.E12.HC_HARIAN, L2.E12.JAM_KERJA_ORANG, L1.9.TARIF_JAM_HARIAN.

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok. Pada bulan pembayaran THR (nomor bulan kalender 1–12), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54 Bonus.** Sama dengan THR, memakai faktor bonus dan bulan bonus.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55 BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas. Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur. Iuran bagian karyawan dan potongan PPh 21 tidak dimodelkan terpisah. Iuran atas pekerja harian dan borongan tidak dihitung (lingkup model).
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian (K-52, hanya LANGSUNG) bulan itu) × hari gaji belum dibayar ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum (tidak dialokasi ke pabrik) dan bersifat nonkas. Pembayaran pesangon mengurangi liabilitas dan kas. Pengukuran kembali (positif = liabilitas naik) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian (K-52, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tiga kelompok pertama dibagi ke kedua engine menurut porsi biaya bersama (K-241). Tujuannya:
- LANGSUNG: bagian E12 ke upah layanan per kanal (K-31); bagian E10 ke tenaga teknologi (K-229b), yaitu kapitalisasi, beban penelitian dan pengembangan, dan pool 1 E10;
- TIDAK_LANGSUNG: ke pool 1 E12 dan pool 2 E10;
- STAF_PABRIK: ke pool 2 E12 dan pool 3 E10;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60 Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil dari register aset (saldo per 31 Des 2026). Nilai ini sama dengan saldo pembuka neraca untuk aset itu.
Input: L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61 Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis. Aset dalam penyelesaian tidak disusutkan. Penyusutan per tujuan:
- PABRIK (server, perangkat jaringan, dan ruang pusat data): dibagi ke pool 3 E12 dan pool 4 E10 menurut porsi biaya bersama (K-241), lalu ke beban pokok lewat overhead atau beban kapasitas menganggur. Tidak ada bagian yang masuk persediaan;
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

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka biaya dibayar di muka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ masa manfaat yang diisi, atau ÷ sisa masa saldo awal bila sisa masa itu diisi. Cicilan berhenti saat saldo pembuka habis.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead tunai engine) bulan itu × hari akrual ÷ hari kalender.

**Overhead tunai engine** terdiri atas:
- E12: pool 4 sampai 9, bagian dasar dan bagian mengikuti kegiatan (K-32, K-32a);
- E10: pool 5 sampai 8, bagian dasar dan bagian mengikuti kegiatan (K-231, K-232), ditambah biaya per pemakaian dan biaya dukungan pelanggan (K-229).

Yang **tidak** masuk dasar akrual: biaya pasokan, biaya pembayaran, kompensasi, penipuan, beban promo, beban penjualan khusus, komisi perpanjangan, dan provisi kontrak merugi. Akrual tanpa PPN. Lihat juga K-92: hari akrual dan hari utang lain-lain adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
Input: L1.12.HARI_AKRUAL.

**K-67 Provisi umum.** Beban provisi disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian provisi mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian.
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68† Derivatif dan kas dibatasi lain.** Tidak dipakai di skenario dasar. Kas dibatasi lain di sini terpisah dari kas dibatasi rekening penampung E12 (K-24), yang dipakai.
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

**K-80† PPN keluaran.** Terutang pada bulan transaksi, tagihan, atau penerimaan kas prabayar. Dasar per kanal:
- kanal E12 berperan AGEN: (komisi neto + biaya layanan, K-12, K-14) × (1 − porsi penjualan internal kanal itu);
- kanal E12 berperan PRINSIPAL: nilai ditagih (K-20) × (1 − porsi penjualan internal);
- kanal E10: jumlah atas paket dari (tagihan terbit + kas diterima di muka) × (1 − porsi penjualan internal E10) (K-222).

Dasar ini **tidak** sama dengan pendapatan neto:
- di E12 dasar tidak dikurangi pengurang pendapatan (K-15a) dan tidak memuat poin kedaluwarsa;
- di E10 dasar paket prabayar adalah kas diterima, bukan pendapatan diakui, dan pendapatan kedaluwarsa tidak dikenai PPN.

PPN keluaran = jumlah atas kanal dari (dasar × porsi kena PPN kanal itu) × tarif PPN. Pungutan pihak ketiga, dana titipan, dompet, dan hasil pelepasan aset tidak dikenai PPN keluaran.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar terdiri atas:
- pembelian engine bersih: pembelian engine (biaya pasokan E10, K-229a, + pembelian perangkat E10, K-228) − penjualan internal (K-242). Di masukan ini pembelian engine bersih nol;
- dasar pembelian non-bahan;
- belanja modal register aset (K-61);
- dasar PPN masukan engine: pembelian blok, biaya tur, dan pihak ketiga E12 (K-29c), ditambah perangkat dipasang E10 (K-228). Semuanya nol di masukan ini.

Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead tunai engine (K-66) + pengiriman (K-40) + promosi + listing + beban penjualan khusus E12 (K-18) + komisi perpanjangan E10 (K-223). PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan. Satu porsi berlaku untuk semua jenis pembelian.

Tidak masuk dasar PPN masukan:
- gaji, upah, BPJS, dan komisi lapis umum;
- beban promo E12; amortisasi dan kapitalisasi komisi E10; biaya pengembangan yang dikapitalisasi;
- biaya pembayaran, kompensasi, dan penipuan (K-29a); provisi kontrak merugi;
- biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, penyusutan, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96).

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Jadi beban bulanan bisa negatif bila laba kumulatif turun. Koreksi fiskal positif menambah penghasilan kena pajak. Rugi fiskal awal adalah angka tetap untuk setahun.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86 PPh final.** Tidak ada penghasilan final di OPS-73 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = tagihan termasuk PPN kanal itu bulan itu × hari piutang (DSO) ÷ hari kalender. Tagihan termasuk PPN per kanal **bukan** pendapatan neto:
- kanal E12: tagihan kredit (K-20) × (1 − porsi penjualan internal) + PPN di dalam tagihan kredit (K-20). Tagihan kredit memuat NTB penuh dan biaya layanan, sesudah refund, tetapi PPN **tidak** dihitung dari tagihan penuh itu: hanya bagian kredit dari PPN atas komisi neto dan biaya layanan yang ikut menjadi piutang;
- kanal E10: jumlah tagihan terbit atas paket (K-222) × (1 − porsi penjualan internal E10) × (1 + porsi kena PPN × tarif PPN). Paket prabayar tidak menimbulkan piutang; kanal iklan menimbulkan piutang atas tagihan terbit.

**Saldo pembuka piutang.** Saldo piutang dan cadangan pembuka 31 Des 2026 di kanal kredit E12 (`komisi transaksi platform`) masih disusun menurut cara lama, yaitu PPN dihitung dari seluruh tagihan kredit, dan dipakai **apa adanya**; jangan dihitung ulang. Akibatnya perubahan piutang Januari, arus kas operasi dan kas Januari, serta beban kerugian piutang Januari memuat penyesuaian sekali atas perbedaan cara itu. Februari dan Maret tidak memuat penyesuaian lagi. Kanal E10 tidak kena.

Cadangan kerugian kanal = saldo piutang kanal × persen cadangan. Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (disajikan di beban penjualan; negatif berarti pemulihan). Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91† Utang usaha bahan.** Saldo = pembelian engine bersih (K-81: pembelian engine − penjualan internal) bulan itu × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender. Di masukan ini pembelian engine bersih nol, jadi utang ini nol walaupun hari utang bahan diisi.
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal tidak menimbulkan utang. Beban promo E12 dan amortisasi komisi E10 tidak masuk dasar ini.
Input: L1.14.DPO_LAIN.

**K-93† Uang muka.** Uang muka pelanggan lapis umum (per kanal) dan uang muka pemasok lapis umum diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Keduanya **menambah**, bukan menggantikan, saldo prabayar E10 (K-220) dan uang muka pembeli E12 (K-26). Di masukan ini keduanya kosong.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Persediaan = saldo blok E12 (K-28a) + saldo perangkat E10 (K-228). Keduanya nol di masukan ini. Tidak ada bahan, barang dalam proses, barang jadi, atau penyisihan penurunan nilai.

**K-95† Aset modal kerja.** (Piutang dana talangan tidak dipakai di OPS-73; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Aset modal kerja = piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine + piutang talangan (nol) + uang muka pemasok lapis umum + biaya dibayar di muka + PPh final dibayar di muka (nol).

**Aset operasi lain engine** (K-243):
- E12: piutang refund (K-21), deposit, dan kasbon (nol);
- E10: pendapatan belum ditagih (K-221), aset kontrak bundel (nol), dan aset biaya memperoleh kontrak (K-223).

**Kas dibatasi (K-24), PPN lebih bayar, dan PPh badan lebih bayar tidak masuk pos ini.** PPN dan PPh lebih bayar tetap di liabilitas modal kerja sebagai angka negatif (K-96).

**K-96† Liabilitas modal kerja.** Liabilitas modal kerja = utang usaha bahan (K-91) + utang lain-lain + uang muka pelanggan lapis umum + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi umum + liabilitas operasi lain engine.

**Liabilitas operasi lain engine** (K-243):
- E12: dana titipan (K-22), utang kepada mitra (K-23), utang pungutan (K-27a), liabilitas poin (K-15), saldo dompet (K-27), serta utang biaya langsung, uang muka pembeli (K-26, hanya bagian yang tidak dijual kredit), dan dana jamaah (ketiganya nol);
- E10: saldo prabayar (K-220), provisi kontrak merugi (K-229d), serta aktivasi ditangguhkan, utang pungutan regulator, dan provisi garansi (nol).

Saldo PPN atau PPh yang lebih bayar masuk sebagai angka negatif dan mengurangi pos ini.

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-242: jumlah pendapatan neto kedua engine − penjualan internal)
- − Beban pokok penjualan (K-242: beban pokok E12 + beban pokok E10 − penjualan internal)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset register (K-63) + input lain-lain − beban provisi umum − **beban penelitian dan pengembangan E10** (K-229b)
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman + bunga sewa − pendapatan bunga − laba selisih kurs
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap register + penyusutan aset hak guna + amortisasi perangkat lunak E10 (K-229c) + penyusutan perangkat dipasang E10 (nol). Jumlah ini adalah **seluruh** penyusutan yang terjadi bulan itu, termasuk yang dibebankan lewat pool dan beban kapasitas menganggur. EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset terdiri atas:
  - kas dan aset modal kerja (K-95);
  - nilai buku aset tetap register, aset dalam penyelesaian, dan aset hak guna;
  - aset tetap engine: perangkat lunak dalam pengembangan + perangkat lunak siap pakai (K-229c) + perangkat dipasang (nol);
  - kas dibatasi rekening penampung E12 (K-24);
  - saldo pajak tangguhan neto (**bertanda**, K-85; saldo negatif mengurangi jumlah aset);
  - kas dibatasi lain dan nilai wajar derivatif (nol, K-68).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset
  - − kenaikan aset modal kerja (K-95, termasuk piutang neto, piutang refund, pendapatan belum ditagih, aset biaya memperoleh kontrak, dan biaya dibayar di muka)
  - − kenaikan kas dibatasi rekening penampung (K-24)
  - \+ kenaikan liabilitas modal kerja (K-96)
  - \+ penyesuaian pengukuran kembali imbalan kerja (pos nonkas yang ikut mengubah liabilitas imbalan kerja)
  - − laba selisih kurs nonkas
  - − perubahan nilai wajar derivatif di laba rugi + kas derivatif

  Karena itu pos-pos berikut berada di arus kas operasi:
  - bunga pinjaman, bunga sewa, dan pajak;
  - PPN atas pembelian, termasuk PPN atas belanja modal;
  - dana pengguna dan mitra (dana titipan, dompet, pungutan);
  - kas prabayar E10;
  - komisi perolehan pelanggan yang dikapitalisasi;
  - pemakaian provisi kontrak merugi;
  - pembayaran biaya dibayar di muka.
- **Investasi** = hasil pelepasan aset tetap register − belanja modal register (tanpa PPN) − biaya pengembangan yang dikapitalisasi E10 (K-229b) − perangkat dipasang E10 (nol).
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

## O. Engine dan lapis khusus OPS-73 yang tidak memengaruhi laporan

Pos analisis berikut adalah memo atau subtotal ulang. Pos ini tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo di engine marketplace (E12):**
- NTB menurut peran, NTB prinsipal yang tidak dijual kredit (dasar K-26; nol), pendapatan neto menurut peran, dan rasionya terhadap NTB. Peran tanpa NTB menghasilkan rasio nol.
- Rasio pendapatan neto terhadap NTB per kanal.
- Laba kotor dan laba kotor per transaksi per kanal.
- Bagian variabel beban pokok, upah variabel, dan overhead variabel per kanal.
- Kebutuhan staf layanan; penerimaan tunai; penyelesaian kepada mitra seluruhnya.
- Cek kapasitas jam layanan, cek kuota blok, dan cek mutasi blok.
- Cek struktur kas dibatasi lawan dana titipan dan piutang refund; cek alokasi habis.

**Memo di engine langganan (E10):**
- ARR, yaitu pendapatan berulang tahunan = pelanggan akhir × harga paket setelah skenario × 12.
- ARR awal bulan = pelanggan akhir bulan lalu × harga paket bulan lalu × 12. Untuk Januari, harga paket bulan lalu dibaca dari saldo awal harga paket.
- ARR hilang karena berhenti = pelanggan berhenti × harga paket bulan lalu × 12.
- Ekspansi ARR = (pelanggan bulan lalu − berhenti) × (harga paket bulan itu − harga paket bulan lalu) × 12.
- Retensi pendapatan neto per paket = (ARR awal − ARR hilang + ekspansi) ÷ ARR awal. Bila ARR awal nol, nilainya nol; ini terjadi di paket pengguna gratis.
- Laba kotor langsung per pelanggan; bagian variabel beban pokok dan overhead variabel per paket.
- Utilisasi dan segmen penentu (K-230); volume tertagih total.
- Susut jaringan dan persennya (K-229a). Pos ini tidak bermakna di paket ini karena volume voucher dan volume tayang berbeda satuan.
- Kebutuhan orang tenaga teknologi (K-229b).
- Cek kapasitas segmen; cek kapitalisasi tidak melebihi biaya SDM; cek alokasi habis; cek mutasi perangkat.

**Memo di lapis khusus:**
- Pendapatan komisi; take rate terhadap NTB; pendapatan langganan dan pendapatan iklan; pendapatan iklan per tayang.
- Insentif sebagai pengurang pendapatan; pengguna aktif dan retensi bulanan.
- Saldo prabayar, dompet, utang kepada mitra, dana pengguna dan mitra, dan kas dibatasi.
- Biaya hosting dan biaya per pengguna aktif; biaya verifikasi, moderasi, dukungan, pembayaran, dan penipuan.
- Provisi lapis umum.
- Beban pemasaran engine dan biaya akuisisi per pengguna baru. Dasarnya beban penjualan kedua engine saja, tanpa promosi lapis umum.
- Saldo perangkat lunak, amortisasi, dan beban penelitian.
- Utang pajak (pungutan + saldo PPN).
- Beban pokok kedua engine **sebelum** eliminasi internal.
- Pendapatan neto seluruh jalur, ARPU, dan laba kotor per pengguna. Baris L3 ini hanya menjumlah pendapatan neto E12 dan **tidak** sama dengan pendapatan bersih laporan (K-243).
- Memo di luar laba kotor.
- Cek porsi biaya bersama (= porsi E12 + porsi E10 − 1) dan cek kepemilikan kanal (pendapatan kanal milik engine lain). Keduanya bernilai nol di masukan ini.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai:
- E12: NTB menurut sistem, setoran menurut rekening koran, saldo rekening penampung, konfirmasi pemasok, nota komisi, uang muka, piutang refund, persediaan blok, dan deposit menurut buku besar, serta unit terbit dan unit disetel.
- E10: pelanggan dan pendapatan menurut sistem billing; saldo diterima di muka, persediaan perangkat, amortisasi, dan aset komisi menurut buku besar; susut menurut meter; beban pokok menurut buku besar dan kartu biaya.
- Lapis khusus: tagihan penyedia cloud dan perangkat lunak dalam pengembangan menurut buku besar.

Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L2.E12.GTV_SISTEM_AKTUAL, L2.E12.SETOR_BANK_TITIPAN_AKTUAL, L2.E12.SETOR_BANK_OPERASI_AKTUAL, L2.E12.SALDO_PENAMPUNG_AKTUAL, L2.E12.KONFIRMASI_PEMASOK_AKTUAL, L2.E12.KOMISI_NOTA_AKTUAL, L2.E12.UM_GL_AKTUAL, L2.E12.PIUT_REFUND_GL_AKTUAL, L2.E12.STOK_BLOK_GL_AKTUAL, L2.E12.DEPOSIT_KONFIRMASI_AKTUAL, L2.E12.TIKET_TERBIT_AKTUAL, L2.E12.TIKET_SETEL_AKTUAL, L3.OPS73.PEL_BILLING_E10 (mengisi L2.E10.PEL_BILLING; jangan mengisi L2.E10.PEL_BILLING), L2.E10.PDPT_BILLING, L2.E10.SALDO_MUKA_GL, L2.E10.PERSEDIAAN_GL, L2.E10.AMORT_GL, L2.E10.ASET_KOMISI_GL, L2.E10.SUSUT_METER, L3.OPS73.TAGIHAN_CLOUD, L3.OPS73.PL_DEV_GL.

**Akun TB untuk biaya SDM dan tenaga teknologi E10.** TB mencatat biaya SDM **menurut sifat**. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif.

| Akun TB | Isi | Engine |
|---|---|---|
| GAJI_POKOK, UPAH_HARIAN, THR, BONUS, BPJS_* | biaya SDM lima kelompok, penuh; tidak dikurangi bagian yang dikapitalisasi atau menjadi beban riset (K-58) | umum |
| K14_BEBAN_RD | beban penelitian dan pengembangan (K-229b butir 4) | E10 |
| KAPITALISASI_BIAYA | pengurang beban: jumlah biaya yang dikapitalisasi ke perangkat lunak dalam pengembangan, semua fase (K-229b butir 3); **kredit**; tidak termasuk komisi perolehan pelanggan yang dikapitalisasi (K-223) | E10 saja; E12 tidak mengapitalisasi biaya |
| IDLE | beban kapasitas menganggur (K-34, K-234) | E12 + E10 |

- KAPITALISASI_BIAYA adalah lawan dari penambahan K14_ASET_PL_DEV. Akun ini hanya menyangkut penyajian TB: laba rugi, neraca, dan arus kas laporan tidak berubah karenanya. Rilis dan amortisasi (K-229c) tidak mengubah akun ini.
- K14_BEBAN_RD dan IDLE mencatat sekali lagi biaya yang sudah ada di akun sifatnya (SDM, penyusutan, overhead). Karena itu kontrolnya: jumlah semua akun laba rugi TB **tanpa** K14_BEBAN_RD dan IDLE = − laba bersih kumulatif. Jumlah semua akun neraca TB = nol.

---

## P. Anggota dimensi, atribut, dan pembagi

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`). Lingkup `E12` dan `E10` mengisi dimensi engine itu; isinya menggantikan daftar di catatan baris DIMENSI lapis khusus (L3.OPS73.KANAL_E12, L3.OPS73.KANAL_E10, L3.OPS73.PERAN_PENDAPATAN, L3.OPS73.POOL_E12, L3.OPS73.PAKET_E10, L3.OPS73.JENJANG_E10, L3.OPS73.SEGMEN_E10, L3.OPS73.JENIS_BIAYA_E10, L3.OPS73.FASE_E10, L3.OPS73.POOL_E10).

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kanal `c` | L1 | `komisi transaksi platform`, `langganan konsumen`, `iklan tayang` (urutan ini) | kanal lapis umum (K-240) |
| kanal `c` | E12 | `komisi transaksi platform` | kanal marketplace (K-10) |
| kanal `c` | E10 | `langganan konsumen`, `iklan tayang` | kanal langganan dan iklan (K-210) |
| peran `w` | E12 | `AGEN`, `PRINSIPAL` | jenis peran; dirujuk rumus, nama wajib persis |
| komponen `m` | E12 | `komponen biaya langsung tidak dipakai` | biaya tur tidak hidup (K-29) |
| pool `g` | E12 | `upah tidak langsung`, `gaji staf layanan`, `penyusutan ruang dan peralatan layanan`, `sistem reservasi dan distribusi`, `pusat layanan pelanggan`, `biaya tetap gerbang pembayaran dan bank`, `pemeliharaan platform dan konten`, `asuransi dan jaminan usaha perjalanan`, `utilitas dan perawatan ruang layanan` | sembilan pool K-32, **berurutan** |
| paket `o` | E10 | `langganan konsumen bulanan`, `langganan konsumen tahunan prabayar`, `pengguna gratis dengan iklan` | K-210 |
| jenjang `t` | E10 | `jenjang tayang dasar`, `jenjang tayang volume` | urut dari volume rendah ke tinggi (K-213) |
| segmen `w` | E10 | `kapasitas komputasi dan penyimpanan` | K-230 |
| jenis biaya `y` | E10 | `hosting dan cloud`, `verifikasi akun`, `moderasi dan keamanan konten` | K-229 |
| fase `h` | E10 | `riset`, `pengembangan`, `pemeliharaan` | K-229b |
| perangkat `v` | E10 | `perangkat pelanggan tidak dipakai` | blok perangkat tidak hidup (K-228) |
| pool `g` | E10 | `biaya SDM operasi layanan`, `upah tidak langsung`, `gaji staf layanan`, `penyusutan fasilitas layanan`, `pusat data dan kolokasi`, `keamanan siber dan kepatuhan`, `pemeliharaan platform dan jaringan`, `asuransi layanan dan tanggung gugat` | delapan pool K-231, **berurutan** |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | lima aset; atribut `L1.11.TUJUAN` = PABRIK untuk server, perangkat keamanan, dan klaster server baru, JUAL untuk kendaraan, UMUM untuk peralatan kantor | K-60 sampai K-63 |
| sewa `l` | L1 | `ruang pusat data sewa`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E12.KANAL, L2.E12.JENIS_PERAN, L2.E12.KOMPONEN, L2.E12.POOL, L2.E10.PAKET, L2.E10.KANAL, L2.E10.JENJANG, L2.E10.PERANGKAT, L2.E10.SEGMEN, L2.E10.JENIS_BIAYA, L2.E10.FASE, L2.E10.POOL (diisi lewat `anggota.csv` lingkup engine); L3.OPS73.KANAL_E12, L3.OPS73.KANAL_E10, L3.OPS73.PERAN_PENDAPATAN, L3.OPS73.POOL_E12, L3.OPS73.PAKET_E10, L3.OPS73.JENJANG_E10, L3.OPS73.SEGMEN_E10, L3.OPS73.JENIS_BIAYA_E10, L3.OPS73.FASE_E10, L3.OPS73.POOL_E10 (catatannya diganti `anggota.csv`).

Hal yang berlaku untuk tabel di atas:
- Dimensi `w` dipakai dua engine dengan arti berbeda: peran di E12, segmen kapasitas di E10. Lingkupnya memisahkan keduanya.
- Porsi variabel pool diisi menurut nama pool. Nama yang sama ("upah tidak langsung", "gaji staf layanan") di kedua engine adalah pool yang berbeda.
- Atribut teks per kanal E12 ditulis di `isian.csv` lewat id lapis khusus, bukan di `anggota.csv`: `L3.OPS73.PERAN_E12` = `AGEN` dan `L3.OPS73.PELANGGAN_KONTRAK_E12` = `MERCHANT`, indeks `c=komisi transaksi platform`, periode `*`.
- Isian berdimensi `o,c` hanya bermakna pada pasangan paket dan kanal yang sesuai (K-210). Pasangan lain bernilai nol.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol). Pada masukan ini pembagi berikut bernilai nol:
- harga rata-rata blok E12 dan harga rata-rata perangkat E10 (stok dan pembelian nol, K-28a, K-228): hasilnya nol;
- retensi pendapatan neto paket pengguna gratis (ARR awal nol) dan rasio pendapatan neto terhadap NTB untuk peran PRINSIPAL (NTB nol): memo, hasilnya nol.

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan). Pada masukan ini semuanya tidak nol, dan perhitungan tangan memakainya apa adanya:
- E10:
  - umur pelanggan di **setiap** paket (K-215, K-223), termasuk paket tanpa aset komisi;
  - umur manfaat perangkat lunak (K-229c);
  - jam operasi + jumlah jam fase (K-229b);
  - utilisasi kapasitas normal E10 (K-234);
  - umur perangkat dipasang, diisi 1 sebagai pengganjal walaupun nilai buku nol (K-228);
  - harga jual berdiri sendiri perangkat + layanan berulang, diisi 1 + kosong (K-215).
- E12:
  - jumlah jam layanan semua kanal E12 (K-31);
  - utilisasi kapasitas normal E12 (K-34).
- Lapis umum: hari kalender (dari `periode.csv`).

Pembagi lain dijaga di registry: alokasi pool bila jumlah basis nol (K-35, K-235), utilisasi segmen bila kapasitas kosong (K-230), utilisasi layanan E12 bila jam tersedia nol, dan rasio memo.
