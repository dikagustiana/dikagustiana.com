# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-69 (penyiaran dan TV berbayar terpadu: stasiun iklan dan lisensi, platform TV berbayar dan streaming)

Paket: lapis 1 umum, dua engine dalam satu entitas, dan lapis khusus OPS-69.
- **E5 (stasiun):** penjualan kapasitas per satuan waktu (detik slot iklan dan paket lisensi), hak frekuensi dengan liabilitas konsesi, royalti dan bagi hasil, serta pustaka konten.
- **E10 (platform):** pelanggan berulang TV berbayar dan streaming, prabayar sebagian, perangkat bundel, aktivasi, pungutan regulator, perangkat dipasang, sewa transponder, dan pool platform.
Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, dan BP-SKEMA §1–§3.

Dokumen ini menjelaskan cara templat **dimaksudkan** menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03. Kebijakan yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya; untuk nomor bertanda itu, jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus kedua engine dan OPS-69, dengan subjudul per engine dan aliran antar-engine di E.3 (K-240 sampai K-243). Kata "kanal" di lapis umum berarti salah satu dari empat kanal paket (K-240).

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, dan persen ditulis sebagai pecahan. Satuan volume:
- E5: unit-waktu, yaitu detik tayang iklan dan paket lisensi per bulan (K-10);
- E10: pelanggan (pemakaian dalam satuan film pay-per-view), perangkat, dan transponder;
- jam untuk jam orang, jam alat, jam tenaga layanan, dan jam server.

Unit-waktu, pelanggan, perangkat, dan jam boleh pecahan. Tidak ada pembulatan di langkah antara: hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Tarif, harga paket, harga perangkat, dan tarif biaya adalah harga **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03 Nilai bulan berikut di bulan terakhir.** Beberapa target stok memakai arus bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral).

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur. Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan (mis. Minggu).
Input: L1.1.HARI_LIBUR.

**K-06† Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians biaya operasi E5 (K-36), varians beban pokok E10 (K-236), dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah yang diisi di Januari sudah berlaku penuh di Januari. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), dasar pool tunai dan tarif pool E5 (K-29, K-29a), energi langsung E5 (K-28), dasar pool tunai dan tarif pool E10 (K-231, K-232), dan biaya per tiket dukungan E10 (K-229).
- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian, dan tarif borongan E5 (K-52; tidak hidup).
- Tidak diindeks (nilai nominal bulan itu):
  - E5: tarif per detik dan per paket, persen potongan dan klaim, beban penjualan khusus, kewajiban dan pembayaran konsesi, persen bagi hasil, kapitalisasi konten, dan harga bahan;
  - E10: harga paket, tarif jenjang, harga dan biaya perangkat, **sewa transponder** (K-229), komisi per pelanggan, biaya aktivasi, dan biaya pasokan per satuan;
  - provisi kontrak merugi, ongkos kirim, listing, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke:
- SKEN_VOL: permintaan E5 (K-21), pelanggan baru E10 (K-211), dan lisensi baru E10;
- SKEN_HARGA: tarif E5 (K-10) dan tarif layanan E5, harga paket dan tagihan pemakaian E10 (K-212, K-213), dan harga lisensi E10;
- SKEN_BAHAN: harga bahan E5 (K-26), harga beli perangkat dan pengadaan perangkat dipasang E10 (K-228), dan biaya per pemakaian E10 (K-229);
- SKEN_ENERGI: energi langsung E5 (K-28), pool listrik pemancar E5 bagian dasar dan bagian mengikuti kegiatan (K-29, K-29a), dan pool pusat data E10 bagian dasar dan bagian mengikuti kegiatan (K-231, K-232);
- SKEN_UPAH: dasar upah bulanan dan upah harian (K-51, K-52).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Harga beli perangkat E10 dalam USD (hidup, K-228) dan harga bahan E5 dalam USD (kosong) dikonversi dengan kurs bulan itu. Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada skenario dasar seluruhnya kosong.
Input: L1.1.KURS, L2.E5.HARGA_USD, L3.OPS69.HARGA_USD_E10, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

## B. Kanal, volume, dan pendapatan

Paket ini memakai dua engine dalam satu entitas:
- **Engine stasiun (E5)**, penjualan kapasitas siaran: dua tipe unit jual, `detik slot iklan` dan `paket lisensi dan hak siar`, dijual ke kanal `agensi iklan dan sponsor` dan `mitra lisensi dan distributor hak`. Engine ini juga memegang hak frekuensi, royalti dan bagi hasil, serta pustaka konten. Nomor kebijakannya K-10 sampai K-38.
- **Engine platform (E10)**, pelanggan berulang: dua paket, `paket TV berbayar` di kanal `langganan TV berbayar` dan `paket layanan streaming` di kanal `langganan layanan streaming`. Nomor kebijakannya K-210 sampai K-237.

Aliran antar keduanya (penjualan internal, biaya bersama, eliminasi, dan lingkup kanal) ada di K-240 sampai K-243. Lapis umum memakai keempat kanal sekaligus (K-240). Kalimat "per kanal" di bagian engine hanya berlaku untuk kanal yang diisi untuk engine itu; kanal yang dipakai engine lain bernilai nol di engine ini karena isiannya kosong.

### B.1 Engine stasiun (E5)

Satuan jual E5 adalah **unit-waktu** per tipe unit:
- `detik slot iklan`: satu detik tayang iklan; kapasitas dihitung per hari jual;
- `paket lisensi dan hak siar`: satu paket per bulan (paket-bulan).

Semua hitungan pendapatan per tipe × kanal `(t, c)`. Di masukan ini detik iklan hanya dijual ke kanal agensi, dan paket lisensi hanya ke kanal mitra lisensi. Pasangan lain tidak punya permintaan dan bernilai nol.

**K-10 Pendapatan kotor kapasitas.** Per tipe × kanal:
- Tarif setelah skenario = tarif per unit-waktu × (1 + skenario harga). Tarif diisi langsung dan tidak diindeks:
  - detik iklan: tarif neto per detik (sudah sesudah tarif dasar, tetapi **sebelum** potongan agensi K-11);
  - paket lisensi: harga kontrak per paket-bulan.
- Pendapatan kotor = unit-waktu **ditagih** (K-22) × tarif setelah skenario.

Pendapatan diakui pada bulan kapasitas dipakai atau ditagih minimum, bukan saat kas diterima.
Input: L3.OPS69.TARIF_DETIK (mengisi L2.E5.TARIF untuk detik iklan × agensi), L3.OPS69.TARIF_PAKET (mengisi L2.E5.TARIF untuk paket lisensi × mitra lisensi). Jangan mengisi L2.E5.TARIF.

**K-11 Potongan (komisi agensi dan diskon volume).** Potongan = pendapatan kotor × persen potongan, per tipe × kanal, dipotong di faktur. Potongan mengurangi pendapatan dan dasar PPN. Di masukan ini potongan hanya diisi untuk detik iklan × agensi.
Input: L3.OPS69.DISKON_PCT_E5 (mengisi L2.E5.DISKON_PCT; jangan mengisi L2.E5.DISKON_PCT).

**K-12 Klaim pelanggan (spot tidak tayang sesuai order).** Klaim = (pendapatan kotor − potongan) × persen klaim, per tipe × kanal. Jadi dasarnya pendapatan **setelah** potongan. Klaim mengurangi pendapatan dan dasar PPN pada bulan itu.
Input: L3.OPS69.KLAIM_PCT_E5 (mengisi L2.E5.KLAIM_PCT; jangan mengisi L2.E5.KLAIM_PCT).

**K-13 Retur dan beban penjualan khusus E5.** Tidak ada retur. Beban penjualan khusus diisi sebagai rupiah per kanal per bulan dan tidak diindeks. Pos ini disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tetapi tidak masuk akrual (K-66).
Input: L2.E5.BEBAN_JUAL_LAIN.

**K-14 Pendapatan neto per tipe × kanal.** Pendapatan neto = pendapatan kotor − potongan − klaim.

**K-15 Layanan tambahan (tidak hidup).** Satu-satunya anggota layanan adalah `layanan tambahan tidak dipakai`. Intensitas, tarif layanan, dan tarif borongan layanan kosong, jadi volume dan pendapatan layanan nol.
Input: L2.E5.INTENSITAS, L2.E5.TARIF_LAYANAN (kosong).

**K-16 Pendapatan neto E5 per kanal.** Pendapatan neto kanal = jumlah pendapatan neto semua tipe di kanal itu (K-14) + pendapatan layanan (nol, K-15) − amortisasi insentif kontrak (nol, K-17). Angka ini, **sebelum** eliminasi internal, dipakai sebagai:
- pendapatan E5 per kanal di lapis umum;
- dasar komisi lapis umum (K-41);
- dasar royalti dan bagi hasil (K-25b);
- dasar penjualan internal (K-242).

Dasar piutang (K-90) dan dasar PPN keluaran (K-80) berangkat dari angka ini lalu disesuaikan dengan pembayaran di muka (K-18) dan porsi penjualan internal (K-242). E5 tidak punya penjualan produk sampingan.

**K-17 Blok E5 yang tidak hidup di masukan ini.** Semuanya netral (input kosong, tidak menghasilkan angka):
- pungutan atas nama pihak ketiga;
- pendapatan sewa garis lurus di atas tagihan;
- insentif kontrak yang ditangguhkan;
- properti investasi yang dikelola engine;
- bahan habis pakai (K-24 sampai K-27), upah harian dan borongan (K-33), dan energi per satuan layanan;
- bagian blok konsesi yang tidak dipakai (K-25c).

Input (semuanya kosong): L2.E5.PUNGUT_PCT, L2.E5.TARIF_SELISIH, L2.E5.INSENTIF_BAYAR, L2.E5.MASA_INSENTIF, L2.E5.CAPEX_PROPERTI.

**K-18 Pembayaran diterima di muka (iklan dibayar di depan).** Kebijakannya:
- Pembayaran dicatat sebagai liabilitas "pendapatan diterima di muka" per kanal pada bulan diterima. Kasnya masuk bulan itu.
- Pembayaran ini **tidak menambah pendapatan**. Pendapatan tetap diakui dari pemakaian (K-10 sampai K-16).
- Setiap penerimaan dibagi rata selama masa (bulan) yang berlaku pada bulan penerimaan itu, **mulai bulan penerimaan itu sendiri**. Bagian bulan itu = jumlah (penerimaan ÷ masanya) atas semua penerimaan sejak Januari 2027 yang masanya masih berjalan. Penerimaan bulan j bermasa n ikut dihitung pada bulan j, j+1, sampai j+n−1. Hasilnya disebut **pembayaran di muka yang diperhitungkan** bulan itu.
- Saldo pendapatan diterima di muka = saldo bulan lalu + penerimaan − yang diperhitungkan. **Saldo pembuka tidak ikut diperhitungkan** oleh aturan ini; ia tetap tercatat sebesar saldo pembukanya sepanjang horizon.
- Yang diperhitungkan bulan itu mengurangi dasar tagihan kanal (K-90), karena bagian pendapatan itu sudah dibayar. Ia juga mengurangi dasar PPN keluaran, sedangkan penerimaan bulan itu menambah dasar PPN keluaran (K-80): PPN terutang saat uang muka diterima.
- Saldonya adalah liabilitas operasi lain engine (K-96).

Masa wajib diisi (lebih dari nol) pada bulan ada penerimaan. Yang diperhitungkan tidak dibatasi pendapatan neto kanal (hanya diperiksa, memo).
Input: L3.OPS69.TERIMA_MUKA_E5 (mengisi L2.E5.TERIMA_MUKA), L3.OPS69.MASA_MUKA_E5 (mengisi L2.E5.MASA_MUKA). Jangan mengisi L2.E5.TERIMA_MUKA dan L2.E5.MASA_MUKA.
Saldo awal: L2.E5.SALDO_MUKA per kanal.

**K-19 Uang jaminan pelanggan.** Saldo uang jaminan per kanal = saldo bulan lalu + diterima − dikembalikan − dipotong. Semua mutasi tunai pada bulan itu. Jumlah yang dipotong (hangus) diakui sebagai pendapatan (beban) lain-lain pada bulan itu (K-100), tanpa PPN. Saldonya adalah liabilitas operasi lain engine (K-96).
Input: L3.OPS69.DEPOSIT_TERIMA_E5 (mengisi L2.E5.DEPOSIT_TERIMA), L3.OPS69.DEPOSIT_KEMBALI_E5 (mengisi L2.E5.DEPOSIT_KEMBALI), L3.OPS69.DEPOSIT_POTONG_E5 (mengisi L2.E5.DEPOSIT_POTONG). Jangan mengisi ketiga baris L2 itu.
Saldo awal: L2.E5.SALDO_DEPOSIT per kanal.

**K-19a Aset kontrak (pendapatan belum ditagih).** Saldo per kanal = jumlah pendapatan neto semua tipe kanal itu bulan itu (K-14; tanpa layanan dan tanpa amortisasi insentif) × hari layanan selesai belum bernota ÷ hari kalender bulan itu. Saldo dihitung ulang setiap bulan, tanpa PPN, dan **tidak mengurangi** piutang usaha (K-90). Saldonya adalah aset operasi lain engine (K-95).
Input: L3.OPS69.HARI_BELUM_TAGIH_E5 (mengisi L2.E5.HARI_BELUM_TAGIH; jangan mengisi L2.E5.HARI_BELUM_TAGIH).
Saldo awal: L2.E5.ASET_KONTRAK per kanal.

### B.2 Engine platform (E10)

Objek biaya E10 adalah **paket** (plan) `o`; setiap pendapatan dihitung per pasangan paket dan kanal `(o, c)`. Ada dua paket:
- `paket TV berbayar` di kanal `langganan TV berbayar`;
- `paket layanan streaming` di kanal `langganan layanan streaming`.

Pasangan paket dan kanal lain tidak diisi dan bernilai nol. Satuan volume E10 adalah **pelanggan**, kecuali pemakaian (film pay-per-view) yang memakai satuan pemakaian. Pelanggan boleh pecahan. Tidak ada angka E10 yang diindeks inflasi kecuali biaya dukungan (K-229) dan pool (K-231, K-232).

**K-210 Mode tagih per paket.** Mode tagih ditentukan oleh porsi prabayar paket:
- porsi prabayar 1: paket **prabayar**; seluruh pendapatan berulangnya diakui dari saldo diterima di muka (K-220) dan tidak menimbulkan tagihan;
- porsi prabayar kosong: paket **pascabayar**; pendapatan berulangnya ditagih sesudah dipakai (K-221);
- porsi di antara 0 dan 1: pendapatan berulang dibagi menurut porsi itu. Bagian prabayar mengikuti K-220, bagian pascabayar mengikuti K-221.

Di masukan ini kedua paket berporsi di antara 0 dan 1 (TV berbayar sebagian kecil prabayar, streaming sebagian besar prabayar). Pendapatan berulang (K-216) memuat pendapatan paket tetap **dan** pendapatan pemakaian (K-213), sesudah diskon, kredit SLA, dan realisasi bundel; seluruhnya dibagi menurut porsi ini. Pendapatan perangkat, aktivasi, dan kedaluwarsa (K-215, K-220) bukan pendapatan berulang dan tidak dibagi.
Input: L3.OPS69.PORSI_PRABAYAR_E10 (mengisi L2.E10.PORSI_PRABAYAR; jangan mengisi L2.E10.PORSI_PRABAYAR).

**K-211 Pelanggan.** Per paket dan kanal, berurutan:
1. Pelanggan baru setelah skenario = pelanggan baru × (1 + skenario volume).
2. Pelanggan berhenti = pelanggan akhir bulan lalu × tingkat berhenti paket itu. Tingkat berhenti hanya dikenakan pada pelanggan awal, tidak pada pelanggan baru bulan itu.
3. Pelanggan akhir = pelanggan akhir bulan lalu + pelanggan baru setelah skenario − pelanggan berhenti.
4. Pelanggan ditagih bulan itu = pelanggan akhir bulan lalu − pelanggan berhenti + pelanggan baru setelah skenario × porsi bulan pelanggan baru ditagih.
5. Pelanggan ditagih per paket = jumlah butir 4 atas kanal.

Pelanggan ditagih (butir 4) adalah dasar pendapatan tetap, pemakaian, kredit SLA, biaya dukungan, beban kapasitas, dan pool. Pelanggan akhir (butir 3) dipakai untuk saldo bulan berikutnya, dan pelanggan akhir **bulan lalu** menjadi dasar komisi perpanjangan (K-223). Pelanggan baru setelah skenario (butir 1) adalah dasar perangkat bundel, aktivasi, komisi dikapitalisasi, dan kebutuhan perangkat (K-215, K-223, K-228). Pelanggan berhenti dihitung penuh pada bulan itu.
Input: L3.OPS69.PEL_BARU_E10 (mengisi L2.E10.PEL_BARU), L3.OPS69.CHURN_PCT_E10 (mengisi L2.E10.CHURN_PCT), L3.OPS69.PORSI_AKTIF_BARU_E10 (mengisi L2.E10.PORSI_AKTIF_BARU). Jangan mengisi ketiga baris L2 itu.
Saldo awal: L2.E10.PEL_AKHIR per paket dan kanal.

**K-212 Pendapatan paket tetap.**
- Harga paket setelah skenario = harga paket per pelanggan per bulan (ARPU) × (1 + skenario harga). Tidak diindeks.
- Pendapatan paket tetap = pelanggan ditagih (K-211 butir 4) × harga paket setelah skenario.

Input: L3.OPS69.ARPU_E10 (mengisi L2.E10.ARPU; jangan mengisi L2.E10.ARPU).
Saldo awal: L2.E10.ARPU_BP (harga paket Desember 2026; hanya dipakai pos memo ARR, bagian O).

**K-213 Pendapatan pemakaian berjenjang (film pay-per-view).** Per paket dan kanal:
1. Untuk setiap jenjang `t`, satuan di jenjang itu = pemakaian per pelanggan, dibatasi batas atas jenjang, dikurangi batas bawah jenjang; bila hasilnya negatif dipakai nol. Batas atas yang **kosong** berarti tanpa batas, jadi pemakaian per pelanggan dipakai penuh. Batas bawah kosong berarti nol.
2. Tagihan pemakaian per pelanggan = jumlah atas jenjang dari (satuan di jenjang × tarif jenjang), lalu × (1 + skenario harga). Tidak diindeks.
3. Pendapatan pemakaian = pelanggan ditagih × tagihan pemakaian per pelanggan.
4. Volume tertagih = pelanggan ditagih × pemakaian per pelanggan (pos memo; tidak dibatasi jenjang).

Di masukan ini hanya ada satu jenjang (`jenjang dasar`) tanpa batas, dan pemakaian hanya diisi untuk paket TV berbayar (film pay-per-view per pelanggan per bulan). Jadi tagihan pemakaian per pelanggan = pemakaian per pelanggan × tarif jenjang.
Input: L2.E10.VOL_PEL, L2.E10.BATAS_BAWAH, L2.E10.BATAS_ATAS, L2.E10.TARIF_JENJANG (batas bawah dan batas atas kosong).

**K-214 Diskon dan kredit SLA.** Per paket dan kanal:
- Diskon dan promo = (pendapatan paket tetap + pendapatan pemakaian) × persen diskon. Pendapatan perangkat dan aktivasi tidak didiskon.
- Kredit SLA = menit henti di atas target × tarif kredit per menit per pelanggan × pelanggan ditagih. Menit henti di atas target = menit henti layanan paket itu − menit target SLA; bila negatif dipakai nol.

Keduanya mengurangi pendapatan (K-216) dan pendapatan berulang. Keduanya bukan beban dan tidak menimbulkan kas tersendiri.
Input: L3.OPS69.DISKON_PCT_E10 (mengisi L2.E10.DISKON_PCT; jangan mengisi L2.E10.DISKON_PCT), L2.E10.MENIT_HENTI, L2.E10.MENIT_TARGET, L2.E10.TARIF_KREDIT.

**K-215 Perangkat bundel dan aktivasi.** Per paket dan kanal, dengan jenis perangkat `v`:
- **Perangkat bundel (alokasi harga transaksi).**
  - Harga perangkat hasil alokasi per paket dan jenis = (harga perangkat ditagih + imbalan layanan berulang selama masa komitmen) × harga jual berdiri sendiri perangkat ÷ (harga jual berdiri sendiri perangkat + harga jual berdiri sendiri layanan berulang paket itu).
  - Perangkat bundel diserahkan = pelanggan baru setelah skenario × perangkat per pelanggan baru × porsi perangkat dijual lewat bundel.
  - Pendapatan perangkat = jumlah atas jenis dari (perangkat bundel diserahkan × harga perangkat hasil alokasi). Diakui pada bulan penyerahan.
  - Perangkat ditagih = jumlah atas jenis dari (perangkat bundel diserahkan × harga perangkat ditagih).
  - Realisasi aset kontrak bundel = aset kontrak bundel akhir **bulan lalu** ÷ umur pelanggan paket itu. Realisasi mengurangi pendapatan berulang (K-216).
  - Aset kontrak bundel akhir = saldo bulan lalu + pendapatan perangkat − perangkat ditagih − realisasi. Saldo negatif berarti liabilitas kontrak (di masukan ini positif). Saldonya adalah aset operasi lain engine (K-95).
- **Aktivasi.**
  - Biaya aktivasi ditagih = pelanggan baru setelah skenario × biaya aktivasi per pelanggan baru.
  - Pendapatan aktivasi = saldo aktivasi ditangguhkan akhir **bulan lalu** ÷ umur pelanggan paket itu. Aktivasi yang ditagih bulan itu baru diakui mulai bulan berikutnya.
  - Saldo aktivasi akhir = saldo bulan lalu + aktivasi ditagih − pendapatan aktivasi. Saldonya adalah liabilitas operasi lain engine (K-96).

Perangkat ditagih dan aktivasi ditagih masuk tagihan terbit lewat K-222 (perubahan saldo aset bundel dan saldo aktivasi). Di masukan ini perangkat bundel dan aktivasi hanya ada di paket TV berbayar. Harga jual berdiri sendiri perangkat + layanan berulang adalah **pembagi** dan wajib tidak nol untuk setiap paket dan jenis perangkat (bagian P). Umur pelanggan juga pembagi (K-223).
Input: L3.OPS69.PERANGKAT_BARU_E10 (mengisi L2.E10.PERANGKAT_BARU), L3.OPS69.PORSI_DIJUAL_E10 (mengisi L2.E10.PORSI_DIJUAL), L3.OPS69.BAYAR_PERANGKAT_E10 (mengisi L2.E10.BAYAR_PERANGKAT), L3.OPS69.SSP_PERANGKAT_E10 (mengisi L2.E10.SSP_PERANGKAT), L3.OPS69.SSP_BERULANG_E10 (mengisi L2.E10.SSP_BERULANG), L3.OPS69.KOMITMEN_KONTRAK_E10 (mengisi L2.E10.KOMITMEN_KONTRAK), L3.OPS69.BIAYA_AKTIVASI_E10 (mengisi L2.E10.BIAYA_AKTIVASI). Jangan mengisi ketujuh baris L2 itu.
Saldo awal: L2.E10.ASET_BUNDEL, L2.E10.SALDO_AKTIVASI per paket dan kanal.

**K-215a Blok pendapatan E10 yang tidak hidup.** Bernilai nol karena isiannya kosong. Aturannya dicatat untuk kelengkapan:
- **Kompensasi tarif** = volume tertagih × kompensasi per satuan. Masuk pendapatan pascabayar (K-221).
- **Lisensi perpetual dan pemeliharaan.**
  - Pendapatan lisensi = lisensi baru × (1 + skenario volume) × harga lisensi × (1 + skenario harga).
  - Lisensi terpasang akhir = lisensi terpasang akhir bulan lalu + lisensi diserahkan.
  - Pendapatan pemeliharaan = lisensi terpasang akhir bulan lalu × harga lisensi setelah skenario × tarif pemeliharaan tahunan ÷ 12.

Input: L2.E10.KOMPENSASI_UNIT, L2.E10.LIS_BARU, L2.E10.HARGA_LISENSI, L2.E10.PORSI_PEMELIHARAAN (kosong).
Saldo awal: L2.E10.LIS_TERPASANG (nol).

**K-216 Pendapatan berulang, kotor, dan neto E10.** Per paket dan kanal:
- Pendapatan berulang = pendapatan paket tetap + pendapatan pemakaian − diskon − kredit SLA − realisasi aset kontrak bundel.
- Pendapatan kotor = pendapatan paket tetap + pendapatan pemakaian + kompensasi tarif + lisensi + pemeliharaan + **pendapatan perangkat** + **pendapatan aktivasi** + **pendapatan saldo prabayar kedaluwarsa** (K-220).
- Pendapatan neto = pendapatan kotor − diskon − kredit SLA − realisasi aset kontrak bundel.

Pendapatan neto E10 per kanal = jumlah pendapatan neto atas paket di kanal itu. Angka ini adalah pendapatan E10 per kanal di lapis umum dan dasar komisi lapis umum (K-41). Ia **bukan** dasar piutang atau dasar PPN (K-222). Pendapatan kotor adalah dasar pungutan regulator (K-224). E10 tidak punya pendapatan sampingan dan, di masukan ini, tidak menjual ke engine lain (porsi penjualan internal E10 kosong, K-242).

---

## C. Kapasitas, tagihan, dan kewajiban

Semua saldo yang dihitung ulang dari hari memakai hari kalender **bulan itu** (K-05).

### C.1 Engine stasiun (E5)

**K-20 Kapasitas per tipe unit.**
- Unit tersedia = unit fisik tersedia − unit tidak dapat dijual.
- Hari jual tipe = hari kalender − hari tidak buka tipe itu.
- Kapasitas bulan itu (unit-waktu) = unit tersedia × hari jual × putaran per unit per hari.
- Luas tersedia tipe = unit tersedia × luas per unit. Angka ini hanya basis alokasi pool (K-32).

Isi per tipe di paket ini:
- detik iklan: unit fisik = detik slot iklan tersedia per hari; putaran per hari diisi (1). Kapasitas = detik tersedia per hari × hari jual.
- paket lisensi: unit fisik = jumlah paket lisensi tersedia; putaran **ditetapkan lapis khusus** = 1 ÷ hari jual tipe itu (nol bila hari jual nol). Akibatnya kapasitas = paket tersedia, tidak bergantung pada hari.

Input: L3.OPS69.DETIK_IKLAN_TERSEDIA (mengisi L2.E5.UNIT_FISIK untuk detik iklan), L3.OPS69.PAKET_LISENSI_TERSEDIA (mengisi L2.E5.UNIT_FISIK untuk paket lisensi), L3.OPS69.PUTARAN_IKLAN (mengisi L2.E5.PUTARAN untuk detik iklan), L3.OPS69.UNIT_TUTUP_E5 (mengisi L2.E5.UNIT_TUTUP), L3.OPS69.HARI_TUTUP_E5 (mengisi L2.E5.HARI_TUTUP), L3.OPS69.LUAS_UNIT_E5 (mengisi L2.E5.LUAS_UNIT). Jangan mengisi L2.E5.UNIT_FISIK, L2.E5.PUTARAN, L2.E5.UNIT_TUTUP, L2.E5.HARI_TUTUP, dan L2.E5.LUAS_UNIT.

**K-21 Permintaan, terjual, ditolak, okupansi.** Permintaan per tipe × kanal = unit-waktu diminta bulan itu × (1 + skenario volume). Untuk detik iklan, permintaan adalah jumlah detik tayang yang dipesan agensi **dalam sebulan**; untuk paket lisensi, jumlah paket yang dipesan mitra.
- Bila jumlah permintaan semua kanal untuk suatu tipe tidak melebihi kapasitas tipe itu, terjual = permintaan.
- Bila melebihi, permintaan dipenuhi **pro rata**: terjual per kanal = permintaan kanal × kapasitas tipe ÷ jumlah permintaan tipe. Tidak dibulatkan. Tipe tanpa permintaan: terjual nol.
- Ditolak = permintaan − terjual (memo).
- Okupansi tipe = jumlah terjual tipe ÷ kapasitas tipe (memo).
- **Okupansi total** = jumlah terjual semua tipe ÷ jumlah kapasitas semua tipe. Unit-waktu kedua tipe **dijumlah lurus** walaupun satuannya berbeda (detik dan paket); karena paket sangat sedikit, okupansi total praktis sama dengan okupansi detik iklan.

Yang dipakai di sini adalah **terjual**, bukan ditagih.
Input: L3.OPS69.DETIK_DIPESAN (mengisi L2.E5.PERMINTAAN untuk detik iklan × agensi), L3.OPS69.PAKET_DIPESAN (mengisi L2.E5.PERMINTAAN untuk paket lisensi × mitra lisensi). Jangan mengisi L2.E5.PERMINTAAN.

**K-22 Minimum ditagih dan unit ditagih.** Unit-waktu ditagih per tipe × kanal = yang lebih besar antara terjual dan minimum kontrak (unit-waktu). Hanya pendapatan kotor (K-10) yang memakai unit ditagih. Jam orang, jam alat, energi, okupansi, pool, dan unit terjual untuk lapis umum memakai unit **terjual**. Di masukan ini minimum kontrak hanya diisi untuk paket lisensi × mitra lisensi. Jumlah ditagih suatu tipe seharusnya tidak melebihi kapasitasnya (hanya diperiksa, memo).
Input: L3.OPS69.MIN_TAGIH_E5 (mengisi L2.E5.MIN_TAGIH; jangan mengisi L2.E5.MIN_TAGIH).

**K-22a Shift tambahan.** Engine E5 tidak punya blok shift. Tidak ada biaya berjenjang karena shift.

**K-23 Volume layanan.** Volume layanan per lini × kanal = jumlah atas tipe dari (terjual × intensitas). Di masukan ini intensitas kosong (K-15), jadi volume layanan nol.

**K-23a Jam orang dan jam alat.** Jam orang tipe = jumlah terjual tipe × jam orang per unit-waktu. Jam alat tipe = jumlah terjual tipe × jam alat per unit-waktu. Keduanya diisi langsung di engine. Kebutuhan operator (jam orang semua tipe ÷ (jam kerja per orang per hari × hari kerja)) dan jam orang tersedia hanya pembanding kapasitas (memo).
Input: L2.E5.JAM_ORANG_UNIT, L2.E5.JAM_ALAT_UNIT, L2.E5.JAM_ORANG_HARI, L2.E5.HC_HARIAN (kosong).

**K-25 Hak penggunaan frekuensi (model aset takberwujud).** Dimensi perjanjian `o` E5 berisi tiga anggota: `hak penggunaan frekuensi siaran`, `royalti hak cipta musik`, dan `bagi hasil pemilik hak lisensi`. Per perjanjian:
1. Penambahan hak bulan itu = kewajiban pembayaran tetap yang diakui sebagai bagian hak bulan itu + bagian pendapatan konstruksi yang tidak dijamin (nol, K-25c) + bunga pinjaman dikapitalisasi (nol, K-25c).
2. Amortisasi = (saldo hak akhir bulan lalu + penambahan bulan itu) × faktor amortisasi. Faktor amortisasi = porsi garis lurus × (1 ÷ sisa bulan masa termasuk bulan itu) + (1 − porsi garis lurus) × yang lebih kecil antara 1 dan (lalu lintas bulan itu ÷ sisa lalu lintas). Bagian garis lurus nol bila sisa bulan **kosong**; bagian lalu lintas nol bila sisa lalu lintas **kosong**.
3. Saldo hak akhir = saldo bulan lalu + penambahan − amortisasi.

Isi di paket ini:
- Hak frekuensi: porsi garis lurus **ditetapkan lapis khusus** = 1, dan sisa bulan diisi lewat sisa masa izin frekuensi. Jadi amortisasi = (saldo bulan lalu + penambahan bulan itu) ÷ sisa masa izin bulan itu. Penambahan Januari ikut diamortisasi sejak Januari.
- Royalti dan bagi hasil: tidak punya saldo hak dan sisa bulan kosong, jadi amortisasinya nol.
- "Lalu lintas bulan itu" = jumlah unit terjual semua tipe × porsi pendapatan yang dikaitkan ke perjanjian itu (K-25b). Angka ini memo, karena bagian lalu lintas nol di semua perjanjian.

Penyajian:
- Amortisasi hak masuk beban pokok E5 (K-37) dan penyusutan total (K-101).
- Saldo hak adalah **aset tetap engine** di jumlah aset (K-102), bukan aset modal kerja dan bukan register aset lapis umum.
- Penambahan hak adalah **belanja aset tetap engine** di arus kas investasi (K-103), walaupun kewajibannya belum dibayar. Lawannya, kenaikan liabilitas konsesi (K-25a), menambah arus kas operasi. Penambahan hak tidak dikenai PPN masukan.
- Model akuntansi konsesi (teks `ASET_TAKBERWUJUD`) hanya dipakai cek memo.

Input: L3.OPS69.MODE_KONSESI_E5 (mengisi L2.E5.MODE_KONSESI), L3.OPS69.KEWAJIBAN_KONSESI_E5 (mengisi L2.E5.KEWAJIBAN_KONSESI), L3.OPS69.SISA_MASA_HAK (mengisi L2.E5.SISA_BULAN untuk hak frekuensi), L3.OPS69.SISA_BULAN_E5 (mengisi L2.E5.SISA_BULAN untuk perjanjian lain; kosong). Jangan mengisi L2.E5.MODE_KONSESI, L2.E5.KEWAJIBAN_KONSESI, L2.E5.SISA_BULAN, L2.E5.PORSI_GARIS_LURUS, dan L2.E5.PORSI_LALIN. Bila sisa masa izin dan sisa bulan lapis khusus sama-sama diisi untuk hak frekuensi, sisa masa izin yang dipakai.
Saldo awal: L2.E5.SALDO_HAK per perjanjian.

**K-25a Liabilitas konsesi dan akresi.** Per perjanjian:
- Akresi = saldo liabilitas konsesi akhir **bulan lalu** × tingkat akresi tahunan ÷ 12. Kewajiban yang diakui bulan itu belum berakresi pada bulan itu.
- Saldo liabilitas akhir = saldo bulan lalu + kewajiban baru (K-25 butir 1) + akresi − pembayaran tetap bulan itu.

Akresi adalah **beban keuangan** (K-100: beban keuangan bersih), bukan beban pokok. Pembayaran tetap dibayar tunai bulan itu, tanpa PPN. Liabilitas konsesi adalah liabilitas operasi lain engine (K-96), sehingga kewajiban baru menambah dan pembayaran mengurangi arus kas operasi lewat perubahan liabilitas modal kerja (K-103).
Input: L3.OPS69.TARIF_AKRESI_LIAB_E5 (mengisi L2.E5.TARIF_AKRESI_LIAB), L3.OPS69.BAYAR_KONSESI_E5 (mengisi L2.E5.BAYAR_KONSESI). Jangan mengisi L2.E5.TARIF_AKRESI_LIAB dan L2.E5.BAYAR_KONSESI.
Saldo awal: L2.E5.SALDO_LIAB_KONS per perjanjian.

**K-25b Royalti dan bagi hasil.** Per perjanjian:
- Bagi hasil = jumlah pendapatan neto E5 **semua kanal** (K-16, sebelum eliminasi internal) × porsi pendapatan yang dikaitkan ke perjanjian itu × persen bagi hasil. Porsi pendapatan yang dikaitkan **ditetapkan lapis khusus** = 1 untuk ketiga perjanjian. Dasarnya mencakup pendapatan iklan neto dan pendapatan lisensi, termasuk bagian lisensi yang dijual ke platform (K-242).
- Setoran bulan itu = saldo utang bagi hasil akhir **bulan lalu** (seluruhnya disetor bulan berikutnya).
- Saldo utang bagi hasil akhir = saldo bulan lalu + bagi hasil − setoran, jadi sama dengan bagi hasil bulan itu.

Bagi hasil masuk beban pokok E5 (K-37). Ia tidak masuk dasar PPN masukan, utang lain-lain, atau akrual. Utang bagi hasil adalah liabilitas operasi lain engine (K-96). Di masukan ini persen diisi untuk royalti musik dan bagi hasil pemilik hak lisensi; hak frekuensi tanpa persen, jadi bagi hasilnya nol.
Input: L3.OPS69.PCT_BAGI_E5 (mengisi L2.E5.PCT_BAGI; jangan mengisi L2.E5.PCT_BAGI).
Saldo awal: L2.E5.SALDO_UTANG_BAGI per perjanjian.

**K-25c Bagian blok konsesi yang tidak hidup.** Bernilai nol karena isiannya kosong:
- pendapatan dan beban konstruksi, utang kontraktor, dan porsi yang dijamin pemberi konsesi. Bila hidup, tagihan kontraktor bulan itu = biaya konstruksi × (1 + tarif PPN × porsi PPN masukan), dan utang kontraktor akhir bulan = yang **lebih kecil** antara (a) utang akhir bulan lalu + tagihan bulan itu dan (b) tagihan bulan itu × hari bayar kontraktor ÷ hari kalender. Jadi utang tidak pernah melebihi yang benar-benar pernah ditagih, dan pembayaran ke kontraktor tidak pernah negatif;
- bunga pinjaman dikapitalisasi ke hak (tingkat kapitalisasi kosong). Bila hidup, di TB akun `BUNGA_BANK` tetap memuat bunga penuh dan bagian yang dikapitalisasi dicatat di akun `KAPITALISASI_BUNGA` sebagai pengurang beban (kredit), lawan dari penambahan hak (bagian O.3);
- piutang konsesi (model aset keuangan), bunga efektif, dan pembayaran ketersediaan;
- provisi pemeliharaan besar dan akresinya;
- kompensasi dan subsidi, denda pelayanan, dan biaya layanan pembayaran;
- amortisasi menurut lalu lintas (sisa lalu lintas kosong).

Input (semuanya kosong): L2.E5.PORSI_DIJAMIN, L2.E5.BIAYA_KONSTRUKSI, L2.E5.MARGIN_KONSTRUKSI, L2.E5.PORSI_KANAL_KONSTR, L2.E5.HARI_BAYAR_KONTRAKTOR, L2.E5.TARIF_KAPITAL, L2.E5.SISA_LALIN, L2.E5.TARIF_EFEKTIF, L2.E5.TERIMA_KETERSEDIAAN, L2.E5.ESTIMASI_PEML, L2.E5.SIKLUS_BULAN, L2.E5.DISKONTO_PROVISI, L2.E5.PAKAI_PROVISI, L2.E5.KLAIM_KOMPENSASI, L2.E5.PORSI_KANAL_KOMP, L2.E5.TERIMA_KOMPENSASI, L2.E5.HARI_PELANGGARAN, L2.E5.DENDA_HARI, L2.E5.PCT_BIAYA_BAYAR.
Saldo awal: L2.E5.UTANG_KONTRAKTOR, L2.E5.SALDO_PIUT_KONS, L2.E5.SALDO_PROVISI, L2.E5.SALDO_PIUT_KOMP, L2.E5.SALDO_PUNGUT, L2.E5.SALDO_SEWA_GL, L2.E5.SALDO_INSENTIF, L2.E5.SALDO_PROPERTI (nol).

### C.2 Engine platform (E10)

**K-220 Saldo prabayar (pendapatan diterima di muka).** Per paket dan kanal, dihitung berurutan:
1. Pendapatan diakui dari saldo prabayar = pendapatan berulang (K-216) × porsi prabayar (K-210).
2. Pendapatan saldo prabayar kedaluwarsa = saldo prabayar akhir bulan lalu × porsi kedaluwarsa. Pendapatan ini masuk pendapatan kotor (K-216).
3. Saldo prabayar yang dijaga (target) = butir 1 × hari cakupan saldo prabayar ÷ hari kalender.
4. Kas diterima di muka = target − saldo prabayar akhir bulan lalu + butir 1 + butir 2. Bila hasilnya negatif, kas diterima nol.
5. Saldo prabayar akhir = saldo bulan lalu + kas diterima − butir 1 − butir 2. Bila kas diterima tidak terpotong batas nol, saldo akhir sama dengan target butir 3.

Saldo prabayar adalah liabilitas operasi lain engine (K-96). Kas diterima di muka adalah dasar PPN keluaran (K-222), tetapi tidak menimbulkan piutang.
Input: L3.OPS69.HARI_MUKA_E10 (mengisi L2.E10.HARI_MUKA), L3.OPS69.PORSI_KEDALUWARSA_E10 (mengisi L2.E10.PORSI_KEDALUWARSA). Jangan mengisi L2.E10.HARI_MUKA dan L2.E10.PORSI_KEDALUWARSA.
Saldo awal: L2.E10.SALDO_MUKA per paket dan kanal.

**K-221 Pendapatan pascabayar dan pendapatan belum ditagih.** Per paket dan kanal:
- Pendapatan pascabayar = pendapatan berulang × (1 − porsi prabayar) + kompensasi tarif (K-215a).
- Saldo pendapatan belum ditagih = pendapatan pascabayar bulan itu × hari pemakaian belum ditagih ÷ hari kalender. Dihitung ulang setiap bulan. Paket tanpa hari belum ditagih bersaldo nol.

Saldo ini adalah aset operasi lain engine (aset kontrak, K-95).
Input: L3.OPS69.HARI_BELUM_TAGIH_E10 (mengisi L2.E10.HARI_BELUM_TAGIH; jangan mengisi L2.E10.HARI_BELUM_TAGIH).
Saldo awal: L2.E10.ASET_BELUM_TAGIH per paket dan kanal.

**K-222 Tagihan terbit, dasar piutang, dan dasar PPN E10.** Per paket dan kanal, tagihan terbit dihitung sebagai:
- pendapatan neto (K-216)
- − pendapatan diakui dari saldo prabayar (K-220 butir 1)
- − pendapatan kedaluwarsa (K-220 butir 2)
- − kenaikan saldo pendapatan belum ditagih (K-221: saldo akhir − saldo akhir bulan lalu)
- \+ kenaikan saldo aktivasi ditangguhkan (K-215)
- − kenaikan aset kontrak bundel (K-215).

Penurunan saldo masuk dengan tanda sebaliknya. Hasilnya sama dengan: pendapatan berulang × (1 − porsi prabayar) + kompensasi tarif − kenaikan saldo pendapatan belum ditagih + aktivasi ditagih + perangkat ditagih (K-215). Jadi pendapatan perangkat hasil alokasi dan pendapatan aktivasi yang diakui tidak ditagih langsung; yang ditagih adalah harga perangkat dan biaya aktivasi.

Per kanal E10:
- Dasar piutang = jumlah tagihan terbit atas paket × (1 − porsi penjualan internal E10 kanal itu).
- Dasar PPN keluaran = jumlah atas paket dari (tagihan terbit + kas diterima di muka, K-220 butir 4) × (1 − porsi penjualan internal E10 kanal itu).

Pendapatan kedaluwarsa tidak dikenai PPN lagi, karena kas prabayar sudah dikenai PPN saat diterima.

**K-223 Biaya memperoleh kontrak dan komisi perpanjangan.** Per paket dan kanal:
- Komisi dikapitalisasi = pelanggan baru setelah skenario (K-211) × komisi inkremental per pelanggan baru. Dibayar tunai bulan itu, tanpa PPN, dan tidak lewat laba rugi.
- Amortisasi = saldo aset biaya memperoleh kontrak akhir bulan lalu ÷ umur pelanggan rata-rata paket itu (bulan). Komisi yang dikapitalisasi bulan itu baru diamortisasi mulai bulan berikutnya.
- Saldo aset akhir = saldo bulan lalu + komisi dikapitalisasi − amortisasi. Saldo ini adalah aset operasi lain engine (K-95).
- Komisi perpanjangan = pelanggan akhir **bulan lalu** × porsi pelanggan memasuki perpanjangan × komisi perpanjangan per pelanggan. Dibebankan langsung.

Amortisasi dan komisi perpanjangan masuk beban penjualan (K-44). Komisi perpanjangan masuk dasar PPN masukan dan utang lain-lain (K-81, K-92), sedangkan amortisasi tidak. Keduanya tidak masuk akrual. Umur pelanggan juga dipakai realisasi bundel dan pendapatan aktivasi (K-215).
Input: L3.OPS69.KOMISI_UNIT_E10 (mengisi L2.E10.KOMISI_UNIT), L3.OPS69.UMUR_PELANGGAN_E10 (mengisi L2.E10.UMUR_PELANGGAN), L2.E10.PORSI_PERPANJANG, L2.E10.KOMISI_PERP_UNIT. Jangan mengisi L2.E10.KOMISI_UNIT dan L2.E10.UMUR_PELANGGAN.
Saldo awal: L2.E10.ASET_KOMISI per paket dan kanal.

**K-224 Pungutan regulator.**
- Pungutan per paket dan kanal = pendapatan kotor (K-216) × persen pungutan kanal itu. Pungutan masuk beban pokok paket (K-237).
- Saldo utang pungutan = jumlah pungutan semua paket dan kanal bulan itu × hari belum disetor ÷ hari kalender. Dihitung ulang setiap bulan; saldo pembuka hanya dipakai sebagai saldo bulan lalu untuk arus kas.

Saldo utang pungutan adalah liabilitas operasi lain engine (K-96). Pungutan tidak masuk dasar PPN masukan, utang lain-lain, atau akrual. Di masukan ini persen pungutan hanya diisi untuk kanal TV berbayar.
Input: L2.E10.PUNGUTAN_PCT, L2.E10.HARI_BAYAR_PUNGUTAN.
Saldo awal: L2.E10.SALDO_PUNGUTAN.

---

## D. Persediaan, aset engine, dan biaya langsung

### D.1 Engine stasiun (E5)

**K-24 Pemakaian bahan (tidak hidup).** Pemakaian per bahan = jumlah atas tipe dari (terjual tipe × pemakaian bahan per unit-waktu) + jumlah atas lini dari (volume layanan × pemakaian per satuan layanan). Satu-satunya anggota bahan adalah `perlengkapan siaran tidak dipakai`, dan semua isiannya kosong, jadi pemakaian nol. Bila hidup, biaya bahan (pemakaian × harga rata-rata) dicatat di TB di akun `HPP` (bagian O.3).
Input: L2.E5.RESEP_UNIT, L2.E5.RESEP_LAYANAN (kosong).

**K-26 Pembelian bahan (tidak hidup).** Target stok akhir = pemakaian bulan berikut (K-03) × hari stok ÷ hari kalender bulan itu. Pembelian (satuan) = pemakaian + target − stok awal, minimal nol. Harga bahan = (harga rupiah + harga USD × kurs) × (1 + skenario bahan). Di masukan ini semuanya nol.
Input: L2.E5.DIO_BAHAN, L2.E5.HARGA_LOKAL, L2.E5.HARGA_USD (kosong).
Saldo awal: L2.E5.STOK_UNIT, L2.E5.SALDO_BAHAN (nol).

**K-27 Harga rata-rata bahan.** Harga rata-rata = (saldo Rp awal + pembelian Rp) ÷ (stok awal + pembelian satuan). Bila penyebutnya nol, harga rata-rata **nol** (pembagi dijaga). Di masukan ini stok dan pembelian nol, jadi harga rata-rata, biaya bahan, dan saldo persediaan bahan E5 nol.

**K-28 Energi langsung.** Dibebankan langsung sebagai biaya variabel, tidak lewat pool. Per tipe = jumlah terjual tipe × pemakaian energi per unit-waktu × harga energi × indeks inflasi × (1 + skenario energi), dijumlah atas jenis energi. Jalur per satuan layanan nol. Di masukan ini listrik pemancar hanya dipakai per detik iklan.

Energi langsung masuk beban pokok tipe (K-34) dan overhead tunai E5: akrual (K-66), dasar PPN masukan (K-81), dan utang lain-lain (K-92).
Input: L2.E5.ENERGI_UNIT, L2.E5.HARGA_ENERGI, L2.E5.ENERGI_UNIT_Q (kosong).

**K-28a Pustaka konten (program dan film).** Per judul `w` (`judul produksi sendiri`, `judul lisensi pihak ketiga`), dihitung berurutan:
1. Biaya langsung dikapitalisasi bulan itu (input) menambah nilai tercatat judul.
2. Amortisasi = (saldo konten akhir bulan lalu + kapitalisasi bulan itu) × yang lebih kecil antara 1 dan (penayangan bulan itu ÷ sisa penayangan proyeksi termasuk bulan itu). Bila sisa penayangan **kosong (tidak diisi)** pada bulan itu, amortisasi nol: judul dianggap masih dalam proses.
3. Penurunan nilai (K-28b).
4. Saldo konten akhir = saldo bulan lalu + kapitalisasi − amortisasi − penurunan nilai.

Penyajian:
- Amortisasi masuk beban pokok E5 (K-37). Amortisasi konten **bukan** bagian penyusutan total (K-101), jadi ia mengurangi EBITDA.
- Saldo konten adalah **aset operasi lain engine** (aset modal kerja, K-95), bukan aset tetap.
- Kapitalisasi dibayar tunai bulan itu. Ia keluar di **arus kas operasi** lewat kenaikan aset modal kerja (K-103), masuk dasar PPN masukan engine (K-81), dan tidak menimbulkan utang atau akrual.

Input: L3.OPS69.KAP_KONTEN_E5 (mengisi L2.E5.KAP_KONTEN), L3.OPS69.TAYANG_E5 (mengisi L2.E5.TAYANG), L3.OPS69.SISA_TAYANG_E5 (mengisi L2.E5.SISA_TAYANG). Jangan mengisi ketiga baris L2 itu.
Saldo awal: L2.E5.SALDO_KONTEN per judul.

**K-28b Penurunan nilai konten.** Per judul, hanya pada bulan nilai terpulihkan **diisi**:
- penurunan nilai = yang lebih besar antara 0 dan (saldo konten akhir bulan lalu + kapitalisasi − amortisasi bulan itu − nilai terpulihkan).

Pada bulan nilai terpulihkan kosong, penurunan nilai nol. Nilai terpulihkan yang diisi **0** bukan kosong: judul itu diturunkan sampai nol. Penurunan nilai masuk beban pokok E5 (K-37), tanpa kas dan tanpa PPN. Di masukan ini nilai terpulihkan hanya diisi untuk judul lisensi pihak ketiga pada Maret.
Input: L3.OPS69.NILAI_PULIH_E5 (mengisi L2.E5.NILAI_PULIH; jangan mengisi L2.E5.NILAI_PULIH).

### D.2 Engine platform (E10)

**K-228 Perangkat penerima dan dekoder.** Per jenis perangkat `v`:
1. Kebutuhan perangkat = jumlah atas paket dari (pelanggan baru setelah skenario semua kanal paket itu × perangkat per pelanggan baru).
2. Perangkat dijual lewat bundel = kebutuhan × porsi dijual. Perangkat dipasang dan tetap dimiliki penyedia = kebutuhan × (1 − porsi dijual).
3. Harga beli setelah kurs dan skenario = (harga rupiah + harga USD × kurs bulan itu) × (1 + skenario bahan). Tidak diindeks.
4. Target stok akhir = perangkat dijual **bulan berikut** × hari stok ÷ hari kalender bulan itu. Untuk Maret dipakai perangkat dijual Maret (K-03).
5. Pembelian unit = perangkat dijual + target − stok akhir bulan lalu. Bila hasilnya negatif, pembelian nol. Nilai pembelian = pembelian unit × harga beli.
6. Harga rata-rata tertimbang = (saldo Rp akhir bulan lalu + nilai pembelian) ÷ (stok akhir bulan lalu + pembelian unit). Bila penyebutnya nol, harga rata-rata nol.
7. Beban pokok perangkat bundel = perangkat dijual × harga rata-rata.
8. Stok akhir = stok bulan lalu + pembelian − dijual. Saldo Rp akhir = saldo bulan lalu + nilai pembelian − beban pokok perangkat.

Perangkat dipasang:
- Pengadaan perangkat dipasang = perangkat dipasang × biaya perolehan per unit × (1 + skenario bahan). Ini aset tetap engine yang dibayar tunai bulan itu, keluar di arus kas investasi (K-103), dan masuk dasar PPN masukan engine (K-81) tanpa utang.
- Penyusutan perangkat dipasang = nilai buku akhir **bulan lalu** ÷ sisa umur rata-rata (bulan). Pengadaan bulan itu baru disusutkan mulai bulan berikutnya. Sisa umur wajib tidak nol (bagian P).
- Nilai buku akhir = nilai buku bulan lalu + pengadaan − penyusutan.

Penyajian:
- Saldo Rp perangkat adalah persediaan (K-94). Nilai pembelian adalah "pembelian engine" untuk PPN masukan dan utang usaha bahan (K-81, K-91).
- Beban pokok perangkat dan penyusutan perangkat dipasang masuk beban pokok E10 (K-237). Penyusutan perangkat juga masuk penyusutan total (K-101).
- Nilai buku perangkat dipasang adalah aset tetap engine (K-102).

Input: L3.OPS69.HARGA_LOKAL_E10 (mengisi L2.E10.HARGA_LOKAL), L3.OPS69.HARGA_USD_E10 (mengisi L2.E10.HARGA_USD), L3.OPS69.DIO_PERANGKAT_E10 (mengisi L2.E10.DIO_PERANGKAT), L3.OPS69.HARGA_PASANG_E10 (mengisi L2.E10.HARGA_PASANG), L3.OPS69.UMUR_PERANGKAT_E10 (mengisi L2.E10.UMUR_PERANGKAT). Jangan mengisi kelima baris L2 itu. Perangkat per pelanggan baru dan porsi dijual: K-215.
Saldo awal: L2.E10.STOK_UNIT, L2.E10.SALDO_PERANGKAT, L2.E10.ASET_PERANGKAT per jenis perangkat.

**K-229 Biaya per pemakaian (sewa transponder dan menara) dan dukungan pelanggan.** Per paket:
- Biaya per pemakaian = pelanggan ditagih per paket (K-211 butir 5) × pemakaian per pelanggan jenis biaya itu × harga per satuan jenis itu × (1 + skenario bahan), dijumlah atas jenis biaya. **Tidak diindeks inflasi.**
- Di paket ini satu-satunya jenis biaya adalah `sewa transponder dan menara`, harga per satuan adalah sewa per transponder per bulan, dan pemakaian per pelanggan **ditetapkan lapis khusus** = transponder disewa × porsi transponder paket itu ÷ pelanggan ditagih paket itu (nol bila pelanggan ditagih nol). Akibatnya biaya per pemakaian paket = transponder disewa × porsi paket × sewa per transponder × (1 + skenario bahan), tidak bergantung pada jumlah pelanggan.
- Biaya dukungan pelanggan = pelanggan ditagih per paket × tiket per pelanggan × biaya per tiket × indeks inflasi.

Keduanya masuk beban pokok paket (K-237) dan overhead tunai engine: akrual (K-66), dasar PPN masukan (K-81), dan utang lain-lain (K-92).
Input: L3.OPS69.TRANSPONDER_DISEWA, L3.OPS69.PORSI_TRANSPONDER, L3.OPS69.HARGA_BIAYA_E10 (mengisi L2.E10.HARGA_BIAYA; jangan mengisi L2.E10.HARGA_BIAYA dan L2.E10.PAKAI_BIAYA), L2.E10.TIKET_PER_PEL, L2.E10.BIAYA_TIKET.

**K-229a Biaya pasokan dari engine lain.** Biaya pasokan = volume terdistribusi dari engine pasokan × biaya pasokan per satuan. Nilainya tidak diindeks dan tidak terkena skenario.
- Di paket ini volume terdistribusi adalah **paket lisensi dan hak siar yang dipasok stasiun** untuk layanan streaming, dan biaya per satuan adalah harga per paket.
- Biaya pasokan masuk beban pokok E10 (K-237) dan "pembelian engine" (K-81, K-91), lalu dieliminasi di lapis umum (K-242).
- Susut jaringan = volume terdistribusi − volume tertagih (K-213). Ini pos memo yang tidak bermakna di paket ini, karena kedua volume memakai satuan berbeda (bagian O).

Input: L2.E10.VOL_DISTRIBUSI, L2.E10.BIAYA_PASOKAN_UNIT.

**K-229b Tenaga teknologi: biaya per jam, kapitalisasi, dan beban riset.**
1. Biaya SDM tenaga teknologi dan layanan E10 = biaya SDM kelompok LANGSUNG seluruhnya (K-58) × porsi biaya bersama E10 (K-241).
2. Biaya per jam = butir 1 ÷ (jam tenaga operasi layanan + jumlah jam tenaga teknologi semua fase). Pembagi ini wajib tidak nol.
3. Per fase `h`: biaya dikapitalisasi = jam fase × biaya per jam × porsi kapitalisasi fase itu.
4. Per fase `h`: beban penelitian dan pengembangan = jam fase × biaya per jam × (1 − porsi kapitalisasi).
5. Pengurang biaya SDM karena dikapitalisasi = jumlah biaya dikapitalisasi (butir 3) semua fase.
6. Biaya SDM operasi layanan = butir 1 − pengurang butir 5 − jumlah beban penelitian dan pengembangan. Jumlah ini menjadi pool 1 E10 (K-231).

Di masukan ini satu-satunya fase adalah `fase teknologi tidak dipakai` tanpa jam, jadi kapitalisasi, pengurangnya, dan beban riset nol, dan **seluruh** butir 1 menjadi pool 1. Bila hidup:
- biaya dikapitalisasi menambah perangkat lunak dalam pengembangan (K-229c) dan keluar di arus kas investasi (K-103), tanpa PPN;
- di TB, akun gaji lapis umum tetap memuat biaya SDM penuh, dan pengurang butir 5 dicatat di akun `KAPITALISASI_BIAYA` sebagai pengurang beban (kredit), lawan dari penambahan aset (bagian O.3);
- beban penelitian dan pengembangan disajikan di pendapatan (beban) lain-lain (K-100).

Jam produktif per orang hanya dipakai pos memo kebutuhan orang: (jam operasi + jam fase) ÷ jam produktif.
Input: L2.E10.JAM_OPERASI, L2.E10.JAM_PRODUKTIF, L2.E10.JAM_FASE, L2.E10.PORSI_KAPITAL (dua yang terakhir kosong).

**K-229c Perangkat lunak dalam pengembangan, rilis, dan amortisasi.**
- Rilis ke siap pakai = (saldo perangkat lunak dalam pengembangan akhir bulan lalu + biaya dikapitalisasi bulan itu) × porsi rilis bulan itu. Di masukan ini porsi rilis kosong dan saldo dalam pengembangan nol.
- Saldo perangkat lunak dalam pengembangan akhir = saldo bulan lalu + dikapitalisasi − rilis.
- Amortisasi = saldo perangkat lunak siap pakai **akhir bulan lalu** ÷ umur manfaat (bulan). Jadi amortisasi Januari sampai Maret dihitung dari saldo yang terus turun, bukan dari harga perolehan.
- Saldo perangkat lunak siap pakai akhir = saldo bulan lalu + rilis − amortisasi.

Penyajian:
- Amortisasi masuk beban pokok E10 (K-237) dan penyusutan total (K-101).
- Kedua saldo adalah aset tetap engine di jumlah aset (K-102), bukan register aset lapis umum.

Input: L2.E10.PORSI_RILIS (kosong), L2.E10.UMUR_MANFAAT.
Saldo awal: L2.E10.ASET_PL_DEV, L2.E10.ASET_PL_SIAP.

**K-229d Garansi dan provisi kontrak merugi.**
- **Garansi.**
  - Beban garansi per paket = (pendapatan lisensi + pendapatan perangkat, K-215, K-215a) × tingkat klaim garansi paket itu. Dasarnya pendapatan perangkat hasil alokasi, bukan perangkat ditagih. Beban ini masuk beban pokok paket (K-237).
  - Klaim diselesaikan = saldo provisi garansi akhir **bulan lalu** × porsi diselesaikan. Klaim dibayar tunai (lewat penurunan liabilitas).
  - Saldo provisi garansi akhir = saldo bulan lalu + jumlah beban garansi semua paket − klaim diselesaikan.
- **Provisi kontrak merugi.**
  - Penambahan provisi diisi dalam rupiah pada bulan kontrak diketahui merugi. Seluruhnya langsung masuk beban pokok E10 (K-237).
  - Pemakaian provisi diisi dalam rupiah dan mengurangi saldo serta kas operasi.
  - Saldo provisi akhir = saldo bulan lalu + penambahan − pemakaian.

Kedua saldo adalah liabilitas operasi lain engine (K-96), bukan provisi umum lapis umum (K-67). Beban garansi dan penambahan provisi tidak lewat PPN, utang, atau akrual.
Input: L2.E10.GARANSI_PCT, L2.E10.PORSI_SELESAI_GARANSI, L2.E10.BEBAN_RUGI_KONTRAK, L2.E10.PAKAI_RUGI_KONTRAK.
Saldo awal: L2.E10.SALDO_GARANSI, L2.E10.PROVISI_RUGI.

---

## E. Pool biaya dan beban pokok

### E.1 Engine stasiun (E5)

**K-29 Pool overhead siaran.** Sepuluh pool, dengan sifat dan basis alokasi ke tipe unit. Nama pool mengikuti anggota `g` lingkup E5 (bagian P), **berurutan**:

| No | Pool | Isi | Sifat | Basis alokasi |
|---|---|---|---|---|
| 1 | Upah tidak langsung siaran | Biaya SDM kelompok TIDAK_LANGSUNG × porsi biaya bersama E5 | SEMI | jam orang |
| 2 | Gaji staf siaran | Biaya SDM kelompok STAF_PABRIK × porsi biaya bersama E5 | TETAP | jam orang |
| 3 | Penyusutan peralatan siaran | (Penyusutan aset tetap + penyusutan aset hak guna bertujuan PABRIK, K-62, K-64) × porsi biaya bersama E5 | TETAP | jam alat |
| 4 | Listrik pemancar | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | jam alat |
| 5 | Air fasilitas siaran | Bagian dasar: dasar × indeks inflasi | SEMI | unit terjual |
| 6 | Pemeliharaan peralatan siaran | Bagian dasar: dasar × indeks inflasi | SEMI | jam alat |
| 7 | Pemeliharaan bangunan studio | Dasar × indeks inflasi | TETAP | luas tersedia |
| 8 | Kebersihan dan keamanan studio | Dasar × indeks inflasi | TETAP | luas tersedia |
| 9 | Kepatuhan dan mutu siaran | Dasar × indeks inflasi | TETAP | unit terjual |
| 10 | Asuransi siaran | Dasar × indeks inflasi | TETAP | jam alat |

Basis per tipe:
- jam orang dan jam alat (K-23a);
- unit terjual tipe (K-21), dalam satuannya sendiri (detik atau paket), dijumlah lurus antartipe;
- luas tersedia tipe (K-20).

Pool 4 sampai 10 adalah **pool tunai E5**. Jumlahnya (bagian dasar ditambah bagian mengikuti kegiatan, K-29a), ditambah energi langsung (K-28), menjadi overhead tunai E5 (K-66, K-81, K-92). Porsi biaya bersama E5: K-241.
Input: L3.OPS69.POOL_LISTRIK_DASAR_E5 (mengisi L2.E5.POOL_LISTRIK_DASAR), L3.OPS69.POOL_AIR_DASAR_E5 (mengisi L2.E5.POOL_AIR_DASAR), L3.OPS69.POOL_PEML_ALAT_DASAR_E5 (mengisi L2.E5.POOL_PEML_ALAT_DASAR), L3.OPS69.POOL_PEML_BANG_DASAR_E5 (mengisi L2.E5.POOL_PEML_BANG_DASAR), L3.OPS69.POOL_KEBERSIHAN_DASAR_E5 (mengisi L2.E5.POOL_KEBERSIHAN_DASAR), L3.OPS69.POOL_MUTU_DASAR_E5 (mengisi L2.E5.POOL_MUTU_DASAR), L3.OPS69.POOL_ASURANSI_DASAR_E5 (mengisi L2.E5.POOL_ASURANSI_DASAR). Jangan mengisi ketujuh baris L2 itu.

**K-29a Bagian pool E5 yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 punya tarif per satuan basis pada harga Desember 2026. Basisnya **berbeda antarpool**:
- pool 4 (listrik pemancar): bagian mengikuti kegiatan = tarif per jam alat × jumlah jam alat semua tipe × indeks inflasi × (1 + skenario energi);
- pool 5 (air fasilitas siaran): tarif per unit terjual × jumlah unit terjual semua tipe × indeks inflasi;
- pool 6 (pemeliharaan peralatan siaran): tarif per jam alat × jumlah jam alat semua tipe × indeks inflasi.

Ketentuannya:
- Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan, dan jumlah inilah yang dibayar (overhead tunai E5).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke tipe tanpa faktor serap: pool 4 dan 6 menurut porsi jam alat tipe, pool 5 menurut porsi unit terjual tipe. Bila jumlah basisnya nol, bagian itu nol.

Input: L2.E5.POOL_LISTRIK_TARIF, L2.E5.POOL_AIR_TARIF, L2.E5.POOL_PEML_ALAT_TARIF.

**K-30 Pemisahan variabel dan tetap E5.** Bagian variabel pool = nilai pool (pool 4 sampai 6: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap. Porsi variabel diisi per nama pool.
Input: L3.OPS69.POOL_VAR_PCT_E5 (mengisi L2.E5.POOL_VAR_PCT; jangan mengisi L2.E5.POOL_VAR_PCT).

**K-31 Okupansi normal dan beban kapasitas menganggur E5.**
- Faktor serap = yang lebih kecil antara 1 dan (okupansi total (K-21) ÷ okupansi normal).
- Bagian tetap yang diserap = bagian tetap tiap pool × faktor serap.
- Bagian tetap yang tidak terserap = jumlah bagian tetap semua pool − jumlah yang diserap. Bagian ini menjadi beban kapasitas menganggur E5 di beban pokok bulan itu, tidak dibebankan ke tipe.

Okupansi normal wajib tidak nol (bagian P).
Input: L3.OPS69.OKUPANSI_NORMAL_E5 (mengisi L2.E5.OKUPANSI_NORMAL; jangan mengisi L2.E5.OKUPANSI_NORMAL).

**K-32 Alokasi pool E5 ke tipe unit.**
1. Kumpulkan sepuluh pool (K-29; pool 4 sampai 6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30), lalu hitung faktor serap (K-31).
3. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke tipe menurut porsi basis tipe itu terhadap jumlah basis semua tipe. Bila jumlah basis suatu pool nol, (variabel + tetap terserap) pool itu tidak dialokasikan dan ditambahkan ke beban kapasitas menganggur.
4. Tambahkan bagian mengikuti kegiatan per tipe (K-29a). Hasilnya adalah **overhead per tipe**.

Tidak ada alokasi bertahap antarpool. Energi langsung dan upah langsung tidak masuk pool. Kontrol: jumlah overhead semua tipe + beban kapasitas menganggur = jumlah nilai sepuluh pool (bagian dasar) + bagian mengikuti kegiatan.

**K-33 Upah langsung E5.** Biaya SDM kelompok LANGSUNG seluruhnya (K-58) × porsi biaya bersama E5 dialokasikan ke tipe menurut porsi jam orang tipe terhadap jumlah jam orang semua tipe. Upah ini tidak terkena faktor serap. Jumlah jam orang semua tipe wajib tidak nol (bagian P).

Kedua tipe berbasis upah `BULANAN` (atribut anggota), jadi E5 tidak menimbulkan upah harian atau borongan (K-52). Upah harian E5 hanya timbul untuk tipe berbasis `JAM` (jam orang × tarif jam harian) atau `BORONG` (terjual × tarif borongan), ditambah volume layanan × tarif borongan layanan, semuanya × indeks upah × (1 + skenario upah).
Input: L2.E5.BASIS_UPAH, L2.E5.TARIF_BORONG, L2.E5.TARIF_BORONG_Q (dua yang terakhir kosong).

**K-34 Beban pokok per tipe dan per layanan.**
- Per tipe = biaya bahan tipe (nol, K-27) + upah langsung tipe (K-33) + energi langsung tipe (K-28) + overhead tipe (K-32).
- Per lini layanan = biaya bahan layanan + energi langsung layanan (keduanya nol).

Tidak ada barang dalam proses atau barang jadi: seluruh biaya operasi siaran bulan itu menjadi beban pokok bulan itu.

**K-36 Varians biaya operasi E5.** Varians hanya dihitung di bulan berstatus AKTUAL. Di bulan BP nilainya nol.
Input: L2.E5.BIAYA_OPS_GL, L2.E5.PAKAI_GL, L2.E5.PDPT_GL (pembanding aktual; kosong).

**K-37 Beban pokok E5.** Beban pokok E5 = jumlah beban pokok semua tipe (K-34)
- \+ jumlah beban pokok semua lini layanan (nol)
- \+ beban kapasitas menganggur E5 (K-31)
- \+ varians (nol)
- \+ amortisasi hak frekuensi (K-25)
- \+ royalti dan bagi hasil (K-25b)
- \+ amortisasi dan penurunan nilai konten (K-28a, K-28b)
- \+ pos blok konsesi yang tidak hidup (nol, K-25c).

Akresi liabilitas konsesi **tidak** masuk beban pokok (K-25a). Beban pokok di laporan dibentuk di K-242.

**K-38 Padanan istilah lapis umum untuk E5.** Di bagian F sampai N:
- "overhead tunai E5" berarti pool 4 sampai 10 di K-29 termasuk bagian mengikuti kegiatan (K-29a), ditambah energi langsung (K-28);
- "pembelian bahan E5" berarti pembelian bahan K-26 (nol);
- kelompok STAF_PABRIK dan tujuan PABRIK berarti staf dan aset operasi siaran dan platform yang dipakai bersama kedua engine (K-241).

### E.2 Engine platform (E10)

**K-230 Kapasitas segmen dan utilisasi penentu.** Per segmen kapasitas `w`:
- Beban segmen = jumlah atas paket dari (pelanggan ditagih per paket × beban kapasitas per pelanggan paket × porsi beban paket di segmen itu).
- Utilisasi segmen = beban segmen ÷ kapasitas segmen bulan itu. Bila kapasitas kosong, utilisasi nol.
- Utilisasi penentu = utilisasi segmen **tertinggi**. Segmen penentu adalah segmen dengan utilisasi itu (memo).
- Cek kapasitas (memo) = kapasitas − beban, bila negatif.

Di masukan ini hanya ada satu segmen (`platform siaran dan streaming`).
Input: L2.E10.MUATAN_PEL, L2.E10.PORSI_SEGMEN, L2.E10.KAP_JARINGAN.

**K-231 Pool biaya layanan E10.** Delapan pool, dengan sifat dan basis alokasi ke paket. Nama pool mengikuti anggota `g` lingkup E10 (bagian P), **berurutan**:

| No | Pool | Isi | Sifat | Basis alokasi |
|---|---|---|---|---|
| 1 | Biaya SDM operasi platform | Biaya SDM operasi layanan (K-229b butir 6) | SEMI | jam tenaga layanan |
| 2 | Upah tidak langsung platform | Biaya SDM kelompok TIDAK_LANGSUNG × porsi biaya bersama E10 | SEMI | jam tenaga layanan |
| 3 | Gaji staf platform | Biaya SDM kelompok STAF_PABRIK × porsi biaya bersama E10 | TETAP | jam tenaga layanan |
| 4 | Penyusutan fasilitas platform | (Penyusutan aset tetap + penyusutan aset hak guna bertujuan PABRIK) × porsi biaya bersama E10 | TETAP | jam server |
| 5 | Pusat data dan distribusi digital | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | jam server |
| 6 | Keamanan siber | Dasar × indeks inflasi | TETAP | jam tenaga layanan |
| 7 | Pemeliharaan platform | Bagian dasar: dasar × indeks inflasi | SEMI | pelanggan ditagih |
| 8 | Asuransi platform | Dasar × indeks inflasi | TETAP | jam server |

Basis per paket:
- jam tenaga layanan per paket (diisi);
- jam server per paket (diisi);
- pelanggan ditagih per paket (K-211 butir 5).

Luas fasilitas per paket diisi tetapi tidak dipakai pool mana pun. Pool 5 sampai 8 adalah **pool tunai E10**. Jumlahnya (bagian dasar ditambah bagian mengikuti kegiatan, K-232), ditambah biaya per pemakaian dan biaya dukungan (K-229), menjadi overhead tunai E10 (K-66, K-81, K-92).
Input: L3.OPS69.POOL_PUSAT_DATA_DASAR_E10 (mengisi L2.E10.POOL_PUSAT_DATA_DASAR), L3.OPS69.POOL_KEAMANAN_DASAR_E10 (mengisi L2.E10.POOL_KEAMANAN_DASAR), L3.OPS69.POOL_PEML_PLATFORM_DASAR_E10 (mengisi L2.E10.POOL_PEML_PLATFORM_DASAR), L3.OPS69.POOL_ASURANSI_DASAR_E10 (mengisi L2.E10.POOL_ASURANSI_DASAR), L3.OPS69.JAM_ORANG_PLAN_E10 (mengisi L2.E10.JAM_ORANG_PLAN), L3.OPS69.JAM_MESIN_PLAN_E10 (mengisi L2.E10.JAM_MESIN_PLAN), L3.OPS69.LUAS_PLAN_E10 (mengisi L2.E10.LUAS_PLAN). Jangan mengisi ketujuh baris L2 itu. Porsi biaya bersama E10: K-241.

**K-232 Bagian pool E10 yang mengikuti kegiatan (tarif pool).** Pool 5 dan 7 punya tarif pada harga Desember 2026:
- pool 5 (pusat data), bagian mengikuti kegiatan = tarif per jam server × jumlah jam server semua paket × indeks inflasi × (1 + skenario energi);
- pool 7 (pemeliharaan platform), bagian mengikuti kegiatan = tarif per pelanggan × jumlah pelanggan ditagih semua paket × indeks inflasi.

Ketentuannya:
- Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan, dan jumlah inilah yang dibayar.
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap, faktor serap, dan alokasi (K-233 sampai K-235).
- Bagian mengikuti kegiatan dibebankan **langsung** ke paket tanpa faktor serap: pool 5 menurut porsi jam server paket, pool 7 menurut porsi pelanggan ditagih paket. Bila jumlah basisnya nol, bagian itu nol.

Input: L2.E10.POOL_PUSAT_DATA_TARIF, L2.E10.POOL_PEML_PLATFORM_TARIF.

**K-233 Pemisahan variabel dan tetap E10.** Bagian variabel pool = nilai pool (pool 5 dan 7: bagian dasar saja) × porsi variabel pool itu, dan sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap, **termasuk pool 1** (biaya SDM operasi platform) di masukan ini walaupun sifatnya SEMI.
Input: L3.OPS69.POOL_VAR_PCT_E10 (mengisi L2.E10.POOL_VAR_PCT; jangan mengisi L2.E10.POOL_VAR_PCT).

**K-234 Faktor serap dan beban kapasitas menganggur E10.**
- Faktor serap = yang lebih kecil antara 1 dan (utilisasi penentu (K-230) ÷ utilisasi kapasitas normal).
- Bagian tetap yang diserap = bagian tetap tiap pool × faktor serap.
- Bagian tetap yang tidak terserap (jumlah bagian tetap − jumlah yang diserap) menjadi beban kapasitas menganggur E10 di beban pokok bulan itu, tidak dibebankan ke paket.

Faktor serap E10 berbeda dari faktor serap E5. Dasarnya utilisasi kapasitas segmen (pelanggan × beban kapasitas), bukan okupansi slot siaran.
Input: L3.OPS69.KAP_NORMAL_E10 (mengisi L2.E10.KAP_NORMAL; jangan mengisi L2.E10.KAP_NORMAL; wajib tidak nol).

**K-235 Alokasi pool E10 ke paket.**
1. Kumpulkan delapan pool (K-231; pool 5 dan 7 bagian dasar saja).
2. Pecah tiap pool (K-233), lalu hitung faktor serap (K-234).
3. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke paket menurut porsi basis paket itu terhadap jumlah basis semua paket. Bila jumlah basis suatu pool nol, (variabel + tetap terserap) pool itu ditambahkan ke beban kapasitas menganggur.
4. Tambahkan bagian mengikuti kegiatan per paket (K-232). Hasilnya adalah **overhead per paket**.

Kontrol: jumlah overhead semua paket + beban kapasitas menganggur = jumlah nilai delapan pool (bagian dasar) + bagian mengikuti kegiatan.

**K-236 Varians beban pokok E10.** Varians = beban pokok menurut buku besar − jumlah beban pokok menurut kartu biaya per paket, **hanya** di bulan berstatus AKTUAL. Di bulan BP nilainya nol.
Input: L2.E10.BIAYA_GL, L2.E10.BIAYA_KARTU (pembanding aktual; kosong).

**K-237 Beban pokok E10.**
- Beban pokok langsung per paket = biaya per pemakaian + biaya dukungan (K-229) + overhead per paket (K-235) + pungutan regulator paket itu (K-224) + beban garansi paket itu (K-229d).
- Beban pokok E10 = jumlah beban pokok langsung semua paket
  - \+ beban pokok perangkat bundel (K-228)
  - \+ biaya pasokan (K-229a)
  - \+ amortisasi perangkat lunak (K-229c)
  - \+ penyusutan perangkat dipasang (K-228)
  - \+ beban kapasitas menganggur E10 (K-234)
  - \+ varians (K-236)
  - \+ penambahan provisi kontrak merugi (K-229d).

Beban penelitian dan pengembangan, amortisasi komisi, dan komisi perpanjangan **tidak** masuk beban pokok (K-229b, K-223). Beban pokok di laporan dibentuk di K-242.

### E.3 Aliran antar-engine dan lingkup

**K-240 Lingkup kanal.** Lapis umum memakai keempat kanal, dengan urutan `agensi iklan dan sponsor`, `mitra lisensi dan distributor hak`, `langganan TV berbayar`, `langganan layanan streaming`. Kanal-kanal ini menjadi dasar piutang, cadangan kerugian, DSO, porsi kena PPN, komisi lapis umum, pengiriman, listing, dan uang muka pelanggan lapis umum.
- Keempat kanal terdaftar juga di kedua engine, tetapi isian engine membuat E5 hanya berpendapatan di kanal agensi dan mitra lisensi, dan E10 hanya di kanal TV berbayar dan streaming.
- Angka per kanal yang dibaca lapis umum (pendapatan neto, dasar piutang, dasar PPN, unit terjual untuk pengiriman) = angka E5 kanal itu + angka E10 kanal itu.
- "Unit terjual" per kanal untuk pengiriman: unit-waktu terjual E5 (K-21) atau pelanggan ditagih E10 (K-211 butir 4).
- Cek kepemilikan kanal (pendapatan E10 di kanal E5 dan sebaliknya) adalah memo dan bernilai nol di masukan ini.

**K-241 Biaya bersama lapis umum.** Biaya berikut dibagi ke kedua engine dengan porsi biaya bersama E5 dan porsi biaya bersama E10 (jumlahnya harus 1):
- biaya SDM kelompok LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK (K-58);
- penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64).

Bagian masing-masing engine:
- E5: LANGSUNG ke upah langsung per tipe (K-33); TIDAK_LANGSUNG, STAF_PABRIK, dan penyusutan PABRIK ke pool 1, 2, dan 3 (K-29).
- E10: LANGSUNG ke tenaga teknologi (K-229b), di masukan ini seluruhnya ke pool 1; TIDAK_LANGSUNG ke pool 2; STAF_PABRIK ke pool 3; penyusutan PABRIK ke pool 4 (K-231).

Lapis umum tidak membebankan biaya bersama ini di tempat lain. Bila jumlah kedua porsi bukan 1, sebagian biaya hilang dari laba rugi atau terhitung dua kali, dan cek biaya bersama (memo) tidak nol.
Input: L3.OPS69.PORSI_BERSAMA_E5 (mengisi L2.E5.PORSI_BERSAMA), L3.OPS69.PORSI_BERSAMA_E10 (mengisi L2.E10.PORSI_BERSAMA). Jangan mengisi kedua baris L2 itu.

**K-242 Penjualan internal dan eliminasi.** Sebagian paket lisensi yang ditagih stasiun di kanal mitra lisensi dipasok ke platform streaming.
- Penjualan internal = jumlah atas kanal dari (pendapatan neto E5 kanal itu (K-16) × porsi penjualan internal E5 kanal itu) + jumlah yang sama untuk E10 (porsi E10 kosong). Di masukan ini porsi internal hanya diisi untuk kanal mitra lisensi.
- Di sisi E10, pasokan itu dicatat sebagai biaya pasokan (K-229a). Di masukan ini biaya pasokan dibuat **sama persis** dengan penjualan internal setiap bulan.

Eliminasi di lapis umum (sekali):
- Pendapatan bersih = jumlah pendapatan neto semua kanal kedua engine − penjualan internal.
- Beban pokok = beban pokok E5 + beban pokok E10 − penjualan internal.
- Dasar piutang dan dasar PPN keluaran setiap kanal dikalikan (1 − porsi penjualan internal kanal itu) di engine pemiliknya (K-80, K-90, K-222).
- Pembelian engine untuk PPN masukan dan utang usaha bahan = pembelian bahan E5 (nol) + pembelian perangkat E10 (K-228) + biaya pasokan E10 − penjualan internal (K-81, K-91).

Karena biaya pasokan sama dengan penjualan internal, pembelian engine bersih sama dengan pembelian perangkat E10. Bila keduanya tidak sama, selisihnya ikut menjadi pembelian bersih (bisa negatif) yang dikenai PPN masukan dan utang usaha bahan.

Yang **tidak** dieliminasi:
- komisi lapis umum (K-41) memakai pendapatan neto kanal sebelum eliminasi;
- royalti dan bagi hasil (K-25b) memakai pendapatan neto E5 sebelum eliminasi;
- aset kontrak E5 (K-19a) dan pos memo lapis khusus memakai pendapatan sebelum eliminasi.

Input: L2.E5.PORSI_INTERNAL, L2.E10.PORSI_INTERNAL (E10 kosong).

**K-243 Penjumlahan ekspor kedua engine ke lapis umum.** Setiap angka yang dibaca lapis umum dari engine adalah jumlah angka E5 dan E10:

| Angka di lapis umum | E5 | E10 |
|---|---|---|
| Pendapatan neto per kanal | K-16 | K-216 |
| Dasar piutang per kanal | (pendapatan neto − pembayaran di muka diperhitungkan) × (1 − porsi internal) | tagihan terbit × (1 − porsi internal) |
| Dasar PPN keluaran per kanal | dasar piutang + pembayaran di muka diterima × (1 − porsi internal) | (tagihan terbit + kas prabayar diterima) × (1 − porsi internal) |
| Unit terjual per kanal | unit-waktu terjual | pelanggan ditagih |
| Beban pokok | K-37 | K-237 |
| Beban penjualan engine (K-44) | beban penjualan khusus | amortisasi komisi + komisi perpanjangan |
| Bagian beban penjualan engine tanpa PPN dan utang | nol | amortisasi komisi |
| Overhead tunai (K-66, K-81, K-92) | pool 4–10 termasuk bagian mengikuti kegiatan + energi langsung | pool 5–8 termasuk bagian mengikuti kegiatan + biaya per pemakaian + biaya dukungan |
| Pembelian (K-81, K-91) | bahan (nol) | pembelian perangkat + biaya pasokan |
| Dasar PPN masukan engine (tanpa utang) | kapitalisasi konten (K-28a) | pengadaan perangkat dipasang (K-228) |
| Persediaan (K-94) | bahan (nol) | saldo perangkat |
| Aset operasi lain (K-95) | aset kontrak (K-19a) + saldo konten (K-28a) | pendapatan belum ditagih + aset kontrak bundel + aset biaya memperoleh kontrak |
| Liabilitas operasi lain (K-96) | pendapatan diterima di muka + uang jaminan + utang bagi hasil + liabilitas konsesi | saldo prabayar + aktivasi ditangguhkan + utang pungutan regulator + provisi garansi + provisi kontrak merugi |
| Aset tetap engine (K-102) | saldo hak frekuensi | perangkat lunak dalam pengembangan + siap pakai + nilai buku perangkat dipasang |
| Belanja aset tetap engine (K-103) | penambahan hak (K-25) | biaya dikapitalisasi (nol) + pengadaan perangkat dipasang |
| Penyusutan engine (K-101) | amortisasi hak frekuensi | amortisasi perangkat lunak + penyusutan perangkat dipasang |
| Beban keuangan engine (K-100) | akresi liabilitas konsesi | nol |
| Pendapatan (beban) lain-lain engine (K-100) | uang jaminan dipotong (K-19) | − beban penelitian dan pengembangan (nol) |
| Upah harian dan pekerja harian (K-52) | nol (basis upah BULANAN) | nol |
| Biaya bersama yang diserap (memo) | porsi E5 × biaya bersama | porsi E10 × biaya bersama |

Pos ekspor lain (pendapatan sampingan, investasi, PPh final, koreksi fiskal, bunga dikapitalisasi, kas dibatasi, pelepasan aset engine) nol di kedua engine.

---

## F. Beban penjualan

**K-40† Pengiriman.** "Unit terjual" per kanal (K-240) dikalikan ongkos kirim per unit kanal itu:
- kanal E5: unit-waktu terjual (bukan ditagih);
- kanal E10: pelanggan ditagih.

Tidak diindeks. Pengiriman kena PPN masukan dan masuk utang lain-lain. Di masukan ini isiannya kosong.
Input: L1.8.KIRIM_UNIT.

**K-41† Komisi.** Pendapatan neto kanal sebelum eliminasi internal (K-16, K-216, K-242) × persen komisi kanal itu. Komisi ini berbeda dari:
- komisi agensi iklan E5, yang dipotong di faktur sebagai potongan (K-11);
- komisi perolehan pelanggan E10 yang dikapitalisasi dan komisi perpanjangan (K-223).

Di masukan ini persen komisi kosong di keempat kanal. Komisi ini dibayar tunai di bulan yang sama, tanpa PPN masukan dan tanpa utang.
Input: L1.8.KOMISI_PCT.

**K-42 Promosi.** Dasar promosi × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.PROMOSI_DASAR.

**K-43 Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Beban penjualan terdiri atas:
- pengiriman (K-40), komisi (K-41), promosi, dan listing;
- biaya SDM kelompok JUAL dan penyusutan aset tetap dan aset hak guna bertujuan JUAL;
- beban kerugian piutang (K-90);
- beban penjualan engine (K-243): beban penjualan khusus E5 (K-13), amortisasi biaya memperoleh kontrak E10, dan komisi perpanjangan E10 (K-223).

Dari beban penjualan engine, yang kena PPN masukan dan masuk utang lain-lain hanya beban penjualan khusus E5 dan komisi perpanjangan E10. Tidak ada biaya retur.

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
- LANGSUNG: kru siaran dan tenaga teknologi platform, dipikul kedua engine (K-241);
- TIDAK_LANGSUNG: supervisor dan administrasi operasi;
- STAF_PABRIK: staf teknik siaran dan infrastruktur platform;
- JUAL;
- UMUM.

Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di OPS-69). Jumlah orang LANGSUNG juga dipakai pos memo jam orang tersedia E5 (K-23a). Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG, dan hanya berasal dari E5 (E10 tidak punya upah harian). Jumlahnya = (jam orang tipe berbasis JAM (K-23a) × tarif jam harian + unit terjual tipe berbasis BORONG × tarif borongan tipe itu + volume layanan tiap lini × tarif borongan per satuan layanan) × indeks upah × (1 + skenario upah). Tipe berbasis BULANAN tidak menimbulkan upah harian; pekerjanya dibayar lewat gaji bulanan kelompok LANGSUNG.

Di masukan ini kedua tipe E5 berbasis BULANAN dan tarif borongan kosong, jadi upah harian **nol**.
Input: L2.E5.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN, L2.E5.TARIF_BORONG, L2.E5.TARIF_BORONG_Q.

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok. Pada bulan pembayaran THR (nomor bulan kalender 1–12), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54 Bonus.** Sama dengan THR, memakai faktor bonus dan bulan bonus.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55 BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas. Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur. Iuran bagian karyawan dan potongan PPh 21 tidak dimodelkan terpisah. Iuran atas pekerja harian dan borongan tidak dihitung (lingkup model).
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan borongan (K-52, hanya LANGSUNG; nol di masukan ini) bulan itu) × hari gaji belum dibayar ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum (tidak dialokasi ke pabrik) dan bersifat nonkas. Pembayaran pesangon mengurangi liabilitas dan kas. Pengukuran kembali (positif = liabilitas naik) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian/borongan (K-52) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tiga kelompok pertama dibagi ke kedua engine menurut porsi biaya bersama (K-241). Tujuannya:
- LANGSUNG: bagian E5 ke upah langsung per tipe (K-33); bagian E10 ke tenaga teknologi (K-229b), di masukan ini seluruhnya ke pool 1 E10;
- TIDAK_LANGSUNG: ke pool 1 E5 dan pool 2 E10;
- STAF_PABRIK: ke pool 2 E5 dan pool 3 E10;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60 Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil dari register aset (saldo per 31 Des 2026). Nilai ini sama dengan saldo pembuka neraca untuk aset itu.
Input: L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61 Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis. Aset dalam penyelesaian tidak disusutkan. Penyusutan per tujuan:
- PABRIK (menara dan pemancar, peralatan studio, peralatan siaran): dibagi ke pool 3 E5 dan pool 4 E10 menurut porsi biaya bersama (K-241), lalu ke beban pokok lewat overhead atau beban kapasitas menganggur. Tidak ada bagian yang masuk persediaan;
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
- E5: pool 4 sampai 10, bagian dasar dan bagian mengikuti kegiatan (K-29, K-29a), ditambah energi langsung (K-28);
- E10: pool 5 sampai 8, bagian dasar dan bagian mengikuti kegiatan (K-231, K-232), ditambah biaya per pemakaian (sewa transponder) dan biaya dukungan pelanggan (K-229).

Yang **tidak** masuk dasar akrual: beban penjualan khusus E5, royalti dan bagi hasil, kapitalisasi konten, biaya pasokan, pembelian perangkat, pungutan regulator, beban garansi, komisi perpanjangan, dan provisi kontrak merugi. Akrual tanpa PPN. Lihat juga K-92: hari akrual dan hari utang lain-lain adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
Input: L1.12.HARI_AKRUAL.

**K-67 Provisi umum.** Beban provisi disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian provisi mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian.
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68 Derivatif dan kas dibatasi.** Tidak dipakai di skenario dasar.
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

**K-80† PPN keluaran.** Terutang pada bulan jasa diserahkan, tagihan terbit, atau kas di muka diterima. Dasar per kanal:
- kanal E5: (pendapatan neto kanal (K-16) − pembayaran di muka yang diperhitungkan bulan itu + pembayaran di muka yang diterima bulan itu (K-18)) × (1 − porsi penjualan internal kanal itu);
- kanal E10: jumlah atas paket dari (tagihan terbit + kas prabayar diterima) × (1 − porsi penjualan internal E10) (K-222).

Dasar ini **tidak** sama dengan pendapatan neto: bagian penjualan internal tidak dikenai PPN, di E5 uang muka dikenai PPN saat diterima, dan di E10 dasar paket prabayar adalah kas diterima, bukan pendapatan diakui (pendapatan kedaluwarsa tidak dikenai PPN lagi).

PPN keluaran = jumlah atas kanal dari (dasar × porsi kena PPN kanal itu) × tarif PPN. Uang jaminan (termasuk yang dipotong), konsesi, dan hasil pelepasan aset tidak dikenai PPN keluaran.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar terdiri atas:
- pembelian engine bersih = pembelian bahan E5 (nol, K-26) + pembelian perangkat E10 (K-228) + biaya pasokan E10 (K-229a) − penjualan internal (K-242). Di masukan ini sama dengan pembelian perangkat E10;
- dasar pembelian non-bahan;
- belanja modal register aset (K-61);
- dasar PPN masukan engine (tanpa utang): kapitalisasi konten E5 (K-28a) + pengadaan perangkat dipasang E10 (K-228).

Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead tunai engine (K-66) + pengiriman (K-40) + promosi + listing + beban penjualan khusus E5 (K-13) + komisi perpanjangan E10 (K-223). PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan. Satu porsi berlaku untuk semua jenis pembelian.

Tidak masuk dasar PPN masukan:
- gaji, upah, BPJS, dan komisi lapis umum;
- amortisasi dan kapitalisasi komisi E10, pungutan regulator, beban garansi, dan provisi kontrak merugi;
- royalti dan bagi hasil, penambahan hak frekuensi, pembayaran dan akresi liabilitas konsesi;
- biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, penyusutan dan amortisasi, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96).

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Jadi beban bulanan bisa negatif bila laba kumulatif turun. Koreksi fiskal positif menambah penghasilan kena pajak. Rugi fiskal awal adalah angka tetap untuk setahun.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86 PPh final.** Tidak ada penghasilan final di OPS-69 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = dasar tagihan engine kanal itu bulan itu × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Dasar tagihan per kanal **bukan** pendapatan neto:
- kanal E5: (pendapatan neto kanal (K-16) − pembayaran di muka yang diperhitungkan bulan itu (K-18)) × (1 − porsi penjualan internal kanal itu). Aset kontrak (K-19a) tidak mengurangi dasar ini;
- kanal E10: jumlah tagihan terbit atas paket (K-222) × (1 − porsi penjualan internal E10). Bagian prabayar tidak menimbulkan piutang. Cadangan kerugian kanal = saldo piutang kanal × persen cadangan. Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (disajikan di beban penjualan). Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91† Utang usaha bahan.** Saldo = pembelian engine bersih (K-81: pembelian bahan E5 + pembelian perangkat E10 + biaya pasokan E10 − penjualan internal) bulan itu × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender. Di masukan ini pembelian engine bersih sama dengan pembelian perangkat E10.
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal tidak menimbulkan utang. Kapitalisasi konten E5, pengadaan perangkat dipasang E10, dan amortisasi komisi E10 tidak masuk dasar ini.
Input: L1.14.DPO_LAIN.

**K-93† Uang muka.** Uang muka pelanggan lapis umum (per kanal) dan uang muka pemasok lapis umum diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Keduanya **menambah**, bukan menggantikan, pendapatan diterima di muka E5 (K-18) dan saldo prabayar E10 (K-220). Di masukan ini keduanya kosong.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Persediaan = saldo bahan E5 (nol, K-27) + saldo perangkat E10 (K-228). Tidak ada barang dalam proses, barang jadi, atau penyisihan penurunan nilai. Pustaka konten bukan persediaan (K-95).

**K-95† Aset modal kerja.** (Piutang dana talangan tidak dipakai di OPS-69; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Aset modal kerja = piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine + piutang talangan (nol) + uang muka pemasok lapis umum + biaya dibayar di muka + PPh final dibayar di muka (nol).

**Aset operasi lain engine** (K-243):
- E5: aset kontrak (K-19a) dan **saldo pustaka konten** (K-28a);
- E10: pendapatan belum ditagih (K-221), aset kontrak bundel (K-215), dan aset biaya memperoleh kontrak (K-223).

Saldo hak frekuensi E5 dan aset tetap E10 **tidak** masuk pos ini (K-102). PPN dan PPh badan lebih bayar juga tidak masuk; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96).

**K-96† Liabilitas modal kerja.** Liabilitas modal kerja = utang usaha bahan (K-91) + utang lain-lain + uang muka pelanggan lapis umum + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi umum + liabilitas operasi lain engine.

**Liabilitas operasi lain engine** (K-243):
- E5: pendapatan diterima di muka (K-18), uang jaminan pelanggan (K-19), utang bagi hasil (K-25b), dan liabilitas konsesi (K-25a);
- E10: saldo prabayar (K-220), aktivasi ditangguhkan (K-215), utang pungutan regulator (K-224), provisi garansi, dan provisi kontrak merugi (K-229d).

Saldo PPN atau PPh yang lebih bayar masuk sebagai angka negatif dan mengurangi pos ini.

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-242: jumlah pendapatan neto kedua engine − penjualan internal)
- − Beban pokok penjualan (K-242: beban pokok E5 + beban pokok E10 − penjualan internal)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset register (K-63) + input lain-lain + uang jaminan E5 yang dipotong (K-19) − beban provisi umum − beban penelitian dan pengembangan E10 (nol, K-229b)
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman + bunga sewa + **akresi liabilitas konsesi E5** (K-25a) − pendapatan bunga − laba selisih kurs
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap register + penyusutan aset hak guna + amortisasi hak frekuensi E5 (K-25) + amortisasi perangkat lunak E10 (K-229c) + penyusutan perangkat dipasang E10 (K-228). Jumlah ini adalah **seluruh** penyusutan yang terjadi bulan itu, termasuk yang dibebankan lewat pool dan beban kapasitas menganggur. Amortisasi dan penurunan nilai pustaka konten (K-28a, K-28b) **bukan** bagian penyusutan total. EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset terdiri atas:
  - kas dan aset modal kerja (K-95);
  - nilai buku aset tetap register, aset dalam penyelesaian, dan aset hak guna;
  - aset tetap engine: saldo hak frekuensi E5 (K-25) + perangkat lunak dalam pengembangan dan siap pakai E10 (K-229c) + nilai buku perangkat dipasang E10 (K-228);
  - saldo pajak tangguhan neto (**bertanda**, K-85; saldo negatif mengurangi jumlah aset);
  - kas dibatasi lain dan nilai wajar derivatif (nol, K-68).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa. Liabilitas konsesi E5 berada di liabilitas modal kerja (K-96), bukan di pinjaman. Liabilitas pajak tangguhan tidak disajikan tersendiri.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset
  - − kenaikan aset modal kerja (K-95, termasuk persediaan perangkat, piutang neto, aset kontrak, saldo pustaka konten, aset bundel, aset komisi, dan biaya dibayar di muka)
  - \+ kenaikan liabilitas modal kerja (K-96)
  - \+ penyesuaian pengukuran kembali imbalan kerja (pos nonkas yang ikut mengubah liabilitas imbalan kerja)
  - − laba selisih kurs nonkas
  - − perubahan nilai wajar derivatif di laba rugi + kas derivatif

  Karena itu pos-pos berikut berada di arus kas operasi:
  - bunga pinjaman, bunga sewa, dan pajak;
  - PPN atas pembelian, termasuk PPN atas belanja modal, kapitalisasi konten, dan perangkat dipasang;
  - **kapitalisasi konten E5** (kenaikan saldo konten) dan komisi perolehan pelanggan yang dikapitalisasi;
  - uang muka, uang jaminan, dan kas prabayar pelanggan;
  - kewajiban konsesi baru (menambah) dan pembayaran konsesi (mengurangi) lewat liabilitas konsesi (K-25a);
  - klaim garansi, pemakaian provisi kontrak merugi, dan pembayaran biaya dibayar di muka.
- **Investasi** = hasil pelepasan aset tetap register − belanja modal register (tanpa PPN) − penambahan hak frekuensi E5 (K-25, termasuk kewajiban konsesi yang belum dibayar) − biaya pengembangan yang dikapitalisasi E10 (nol) − pengadaan perangkat dipasang E10 (K-228).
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

## O. Pos rincian, akun TB laba rugi, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L2.E5.KAP_BULAN | Kapasitas per tipe unit (K-20): unit tersedia × hari jual × putaran; untuk paket lisensi sama dengan paket tersedia. **Tidak** dibatasi permintaan dan **tidak** dikurangi minimum kontrak. |
| L2.E5.TAGIH | Unit-waktu ditagih per tipe × kanal (K-22): yang lebih besar antara terjual dan minimum kontrak. **Tidak** dipakai untuk jam, energi, pool, okupansi, atau unit terjual lapis umum (semuanya memakai terjual). |
| L2.E5.PDPT_NETO | Pendapatan neto per tipe × kanal (K-14): kotor − potongan − klaim, **termasuk** bagian lisensi yang dipasok ke platform. **Tidak** dikurangi eliminasi internal, pembayaran di muka yang diperhitungkan, atau royalti. |
| L2.E5.DIAKUI_MUKA | Pembayaran di muka yang diperhitungkan per kanal (K-18): jumlah cicilan penerimaan sejak Januari 2027 yang masanya masih berjalan, termasuk penerimaan bulan itu. **Tidak** termasuk cicilan atas saldo pembuka dan **tidak** dibatasi pendapatan kanal. |
| L2.E5.SALDO_MUKA | Pendapatan diterima di muka E5 per kanal (K-18): saldo bulan lalu + penerimaan − yang diperhitungkan; saldo pembuka tetap terbawa. **Tidak** termasuk uang jaminan atau saldo prabayar E10. |
| L2.E5.ASET_KONTRAK | Aset kontrak E5 per kanal (K-19a): pendapatan neto semua tipe kanal itu × hari belum bernota ÷ hari kalender, tanpa PPN. **Tidak** mengurangi piutang dan **tidak** termasuk pendapatan belum ditagih E10. |
| L2.E5.OKUPANSI_TOTAL | Jumlah terjual semua tipe ÷ jumlah kapasitas semua tipe (K-21), detik dan paket dijumlah lurus. Memakai terjual, **bukan** ditagih. |
| L2.E5.FAKTOR_SERAP | Faktor serap biaya tetap E5 (K-31): okupansi total ÷ okupansi normal, paling besar 1. **Tidak** terkait faktor serap E10. |
| L2.E5.IDLE | Beban kapasitas menganggur E5 (K-31, K-32): bagian tetap pool E5 yang tidak terserap ditambah pool tanpa basis. **Tidak** termasuk beban menganggur E10. |
| L2.E5.OVH_T | Overhead per tipe E5 (K-32): alokasi (variabel + tetap terserap) sepuluh pool + bagian mengikuti kegiatan pool 4–6. **Tidak** termasuk upah langsung, energi langsung, atau beban menganggur. |
| L2.E5.HPP_T | Beban pokok per tipe E5 (K-34): bahan (nol) + upah langsung + energi langsung + overhead tipe. **Tidak** termasuk amortisasi hak, royalti dan bagi hasil, konten, atau beban menganggur. |
| L2.E5.AMORT_HAK | Amortisasi hak per perjanjian (K-25): untuk hak frekuensi (saldo bulan lalu + penambahan bulan itu) ÷ sisa masa izin; nol untuk royalti dan bagi hasil. **Tidak** termasuk akresi liabilitas atau amortisasi konten. |
| L2.E5.SALDO_HAK | Saldo hak per perjanjian (K-25): saldo bulan lalu + penambahan (kewajiban konsesi) − amortisasi. **Tidak** dikurangi pembayaran konsesi (pembayaran mengurangi liabilitas, K-25a). |
| L2.E5.SALDO_LIAB_KONS | Liabilitas konsesi per perjanjian (K-25a): saldo bulan lalu + kewajiban baru + akresi − pembayaran tetap. **Tidak** termasuk utang bagi hasil. |
| L2.E5.BAGI_HASIL | Royalti atau bagi hasil per perjanjian (K-25b): pendapatan neto E5 semua kanal **sebelum** eliminasi × porsi dikaitkan (1) × persen. **Tidak** termasuk pendapatan E10; nol untuk hak frekuensi. |
| L2.E5.AMORT_KONTEN | Amortisasi konten per judul (K-28a): (saldo bulan lalu + kapitalisasi bulan itu) × min(1; penayangan ÷ sisa penayangan); nol bila sisa penayangan kosong. **Tidak** termasuk penurunan nilai. |
| L2.E5.PENURUNAN_KONTEN | Penurunan nilai konten per judul (K-28b), hanya pada bulan nilai terpulihkan diisi: yang lebih besar antara 0 dan (saldo sesudah amortisasi − nilai terpulihkan). **Tidak** termasuk amortisasi bulan itu. |
| L2.E5.SALDO_KONTEN | Saldo pustaka konten per judul (K-28a): saldo bulan lalu + kapitalisasi − amortisasi − penurunan nilai. **Tidak** termasuk hak frekuensi. |
| L2.E5.IF_PDPT_INTERNAL | Penjualan internal E5 (K-242): jumlah atas kanal dari pendapatan neto E5 × porsi internal kanal itu. **Tidak** termasuk porsi internal E10 dan **bukan** biaya pasokan E10 (walaupun di masukan ini nilainya sama). |
| L2.E10.PEL_TAGIH | Pelanggan ditagih per paket × kanal (K-211 butir 4): pelanggan akhir bulan lalu − berhenti + pelanggan baru × porsi bulan ditagih. **Bukan** pelanggan akhir. |
| L2.E10.PDPT_PERANGKAT | Pendapatan perangkat bundel (K-215): perangkat bundel diserahkan × harga perangkat hasil alokasi. **Bukan** perangkat ditagih dan **tidak** termasuk perangkat dipasang. |
| L2.E10.ASET_BUNDEL | Aset kontrak bundel (K-215): saldo bulan lalu + pendapatan perangkat − perangkat ditagih − realisasi (saldo bulan lalu ÷ umur pelanggan). **Tidak** termasuk aset komisi atau pendapatan belum ditagih. |
| L2.E10.SALDO_AKTIVASI | Aktivasi ditangguhkan (K-215): saldo bulan lalu + aktivasi ditagih − pendapatan aktivasi (saldo bulan lalu ÷ umur pelanggan). **Tidak** termasuk saldo prabayar. |
| L2.E10.TERIMA_MUKA | Kas prabayar diterima (K-220 butir 4): target − saldo bulan lalu + diakui + kedaluwarsa, paling kecil 0. **Bukan** pendapatan diakui. |
| L2.E10.SALDO_MUKA | Saldo prabayar E10 per paket × kanal (K-220 butir 5). **Tidak** termasuk pendapatan diterima di muka E5. |
| L2.E10.ASET_BELUM_TAGIH | Pendapatan belum ditagih (K-221): pendapatan pascabayar × hari belum ditagih ÷ hari kalender. **Tidak** termasuk aset kontrak bundel. |
| L2.E10.PDPT_NETO | Pendapatan neto E10 (K-216): kotor (paket tetap, pemakaian, perangkat, aktivasi, kedaluwarsa) − diskon − kredit SLA − realisasi bundel. **Tidak** dikurangi pungutan regulator atau eliminasi. |
| L2.E10.TAGIH | Tagihan terbit (K-222). **Tidak** termasuk kas prabayar diterima (yang hanya masuk dasar PPN). |
| L2.E10.ASET_KOMISI | Aset biaya memperoleh kontrak (K-223): saldo bulan lalu + komisi dikapitalisasi − amortisasi. **Tidak** termasuk komisi perpanjangan. |
| L2.E10.PUNGUTAN | Pungutan regulator per paket × kanal (K-224): pendapatan kotor × persen pungutan kanal. **Bukan** saldo utang pungutan. |
| L2.E10.HPP_PERANGKAT | Beban pokok perangkat bundel (K-228 butir 7): perangkat dijual × harga rata-rata. **Tidak** termasuk penyusutan perangkat dipasang atau beban garansi. |
| L2.E10.SALDO_PERANGKAT | Persediaan perangkat akhir bulan (K-228 butir 8). **Tidak** termasuk nilai buku perangkat dipasang. |
| L2.E10.ASET_PERANGKAT | Nilai buku perangkat dipasang (K-228). **Tidak** termasuk persediaan perangkat. |
| L2.E10.BIAYA_PAKAI_O | Sewa transponder per paket (K-229): transponder disewa × porsi paket × sewa per transponder. **Tidak** termasuk biaya dukungan dan **tidak** bergantung pada jumlah pelanggan. |
| L2.E10.SALDO_GARANSI | Provisi garansi (K-229d): saldo bulan lalu + beban garansi − klaim diselesaikan. **Tidak** termasuk provisi kontrak merugi. |
| L2.E10.FAKTOR_SERAP | Faktor serap overhead tetap E10 (K-234): utilisasi penentu ÷ utilisasi normal, paling besar 1. **Tidak** terkait faktor serap E5. |
| L2.E10.IDLE | Beban kapasitas menganggur E10 (K-234, K-235). **Tidak** termasuk beban menganggur E5 atau provisi kontrak merugi. |
| L2.E10.OVH_PLAN | Overhead per paket (K-235): alokasi delapan pool + bagian mengikuti kegiatan pool 5 dan 7. **Tidak** termasuk sewa transponder, dukungan, pungutan, atau garansi. |
| L2.E10.HPP_O | Beban pokok langsung per paket (K-237): sewa transponder + dukungan + overhead + pungutan + garansi. **Tidak** termasuk perangkat bundel, biaya pasokan, amortisasi perangkat lunak, penyusutan perangkat, beban menganggur, atau provisi kontrak merugi. |

### O.2 Pos memo

Pos analisis berikut adalah memo atau subtotal ulang dan tidak masuk KUNCI.

**Memo di engine stasiun (E5):**
- Okupansi per tipe, unit ditolak dan porsi ditolak, tarif neto per unit terjual, pendapatan per unit tersedia, margin per tipe, biaya per unit tersedia dan terjual (semua rasio bernilai nol bila penyebutnya nol).
- Bagian variabel beban pokok dan upah variabel per tipe.
- Kebutuhan operator dan jam orang tersedia (K-23a).
- Lalu lintas periode per perjanjian (K-25), penanda akhir masa konsesi, dan penambahan hak (sebagai langkah K-25).
- Semua cek engine: kapasitas, pembayaran di muka tidak melebihi pendapatan, uang jaminan tidak negatif, mutasi bahan, alokasi habis, hak dan liabilitas konsesi habis di akhir masa, nilai tercatat hak dan konten tidak negatif, model konsesi, kanal konstruksi dan kompensasi, serta bunga dikapitalisasi.

**Memo di engine platform (E10):**
- ARR = pelanggan akhir × harga paket setelah skenario × 12.
- ARR awal bulan = pelanggan akhir bulan lalu × harga paket bulan lalu × 12. Untuk Januari, harga paket bulan lalu dibaca dari saldo awal harga paket.
- ARR hilang karena berhenti = pelanggan berhenti × harga paket bulan lalu × 12.
- Ekspansi ARR = (pelanggan bulan lalu − berhenti) × (harga paket bulan itu − harga paket bulan lalu) × 12.
- Retensi pendapatan neto per paket = (ARR awal − ARR hilang + ekspansi) ÷ ARR awal; nol bila ARR awal nol.
- Laba kotor langsung per pelanggan; bagian variabel beban pokok dan overhead variabel per paket.
- Utilisasi dan segmen penentu (K-230); volume tertagih total.
- Susut jaringan dan persennya (K-229a). Pos ini tidak bermakna di paket ini karena volume paket lisensi dan volume film pay-per-view berbeda satuan.
- Kebutuhan orang tenaga teknologi (K-229b).
- Cek kapasitas segmen, cek kapitalisasi tidak melebihi biaya SDM, cek alokasi habis, dan cek mutasi perangkat.

**Memo di lapis khusus OPS-69:**
- Pendapatan neto kedua engine, beban pokok kedua engine, dan laba kotor. Ketiganya dihitung **sebelum** eliminasi internal (K-242), jadi berbeda dari pendapatan bersih dan beban pokok laporan; laba kotornya sama.
- Beban akuisisi pelanggan di luar beban pokok (beban penjualan engine E10) dan biaya akuisisi per pelanggan baru (komisi dikapitalisasi ÷ pelanggan baru; nol bila pelanggan baru nol).
- Porsi detik iklan terjual terhadap tersedia; porsi permintaan iklan ditolak (berlabel "tayang sesuai order", K-21); tingkat berhenti per paket.
- Biaya konten baru, porsi nilai tercatat konten yang diamortisasi bulan itu, dan biaya transmisi per jam siar (beban transmisi ÷ jam siar; nol bila jam siar nol).
- Baris penyajian FSLI:
  - pendapatan iklan, potongan agensi, pendapatan langganan, dan pendapatan lisensi (sebelum eliminasi);
  - piutang agensi, piutang pelanggan, dan piutang lisensi (salinan piutang lapis umum per kanal);
  - pendapatan diterima di muka iklan, langganan, dan lisensi;
  - aset konten dalam proses (judul dengan sisa penayangan kosong) dan siap tayang;
  - uang muka hak siar (salinan uang muka pemasok lapis umum), utang usaha hak siar dan utang pajak lain (keduanya salinan utang lain-lain lapis umum);
  - amortisasi dan penurunan nilai konten, royalti dan bagi hasil, utang royalti, dan beban hak frekuensi;
  - beban transmisi (biaya sewa transponder E10 + pool listrik, pemeliharaan peralatan, dan pemeliharaan bangunan E5) dan penyusutan peralatan siaran (pool penyusutan kedua engine + penyusutan perangkat dipasang);
  - provisi denda dan sengketa (salinan provisi umum lapis umum).
- Cek porsi biaya bersama (= porsi E5 + porsi E10 − 1) dan cek kepemilikan kanal. Keduanya bernilai nol di masukan ini.

Jam siar menurut rencana hanya dipakai memo biaya transmisi per jam.
Input: L3.OPS69.JAM_SIAR.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai:
- E5: pendapatan kapasitas, pemakaian bahan, dan beban pokok operasi menurut buku besar (K-36).
- E10: pelanggan dan pendapatan menurut sistem billing; saldo diterima di muka, persediaan perangkat, amortisasi, dan aset komisi menurut buku besar; susut menurut meter; beban pokok menurut buku besar dan kartu biaya (K-236).
- Lapis khusus: pendapatan iklan menurut faktur, detik tayang menurut pemantauan, pendapatan langganan menurut billing dan bank, aset konten menurut kontrak, royalti menurut tagihan, beban transmisi menurut tagihan penyedia, dan jam siar menurut log.

Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L2.E10.PEL_BILLING, L2.E10.PDPT_BILLING, L2.E10.SALDO_MUKA_GL, L2.E10.PERSEDIAAN_GL, L2.E10.AMORT_GL, L2.E10.ASET_KOMISI_GL, L2.E10.SUSUT_METER, L3.OPS69.PDPT_IKLAN_FAKTUR, L3.OPS69.DETIK_PEMANTAUAN, L3.OPS69.PDPT_LANGGANAN_BANK, L3.OPS69.ASET_KONTEN_KONTRAK, L3.OPS69.ROYALTI_TAGIHAN, L3.OPS69.TRANSMISI_TAGIHAN, L3.OPS69.JAM_SIAR_LOG.
Saldo awal: L2.E10.SALDO_MUKA_GL, L2.E10.PERSEDIAAN_GL, L2.E10.ASET_KOMISI_GL, L3.OPS69.ASET_KONTEN_KONTRAK (kosong; tidak dipakai).

### O.3 Akun TB laba rugi

Bila kunci memuat baris `AKUN:<kunci akun>`, isi akun laba rugi mengikuti aturan berikut:
- Saldo akun laba rugi di TB adalah jumlah **kumulatif tahun berjalan** (Januari sampai bulan itu), bukan angka bulan itu. Pendapatan bertanda negatif (kredit). Beban serta akun potongan dan klaim bertanda positif (debit), kecuali `KAPITALISASI_BIAYA` dan `KAPITALISASI_BUNGA`, akun pengurang beban yang bertanda negatif (kredit).
- TB tidak memuat eliminasi internal (K-242). Bagian lisensi yang dijual ke platform tetap ada di akun penjualan E5, dan biaya pasokannya tetap ada di akun pasokan E10.
- Biaya dibukukan menurut sifatnya. Tidak ada akun beban pokok total: akun `HPP` hanya memuat pemakaian bahan E5. Biaya SDM dan penyusutan yang masuk pool atau upah langsung tetap berada di akun gaji dan penyusutan lapis umum. Beban kapasitas menganggur dicatat di akunnya sendiri, **di samping** akun sifat biayanya. Akun `IDLE` itu belum punya akun lawan, jadi jumlah semua akun laba rugi TB **tanpa** `IDLE` = − laba bersih kumulatif. `K14_BEBAN_RD` bersifat sama bila fase riset hidup; di masukan ini nol.
- Jumlah semua akun neraca TB = nol.

Isi akun (yang tidak disebut bernilai nol di masukan ini):

| Akun | Isi |
|---|---|
| `PENJUALAN` | pendapatan kotor kapasitas E5 kedua tipe (K-10), sebelum potongan, klaim, dan eliminasi |
| `POTONGAN` | potongan E5 (K-11); amortisasi insentif E5 (nol) |
| `KLAIM` | klaim E5 (K-12) |
| `K14_PDPT_LANGGANAN` | pendapatan paket tetap E10 (K-212) |
| `K14_PDPT_PEMAKAIAN` | pendapatan pemakaian E10 (K-213) |
| `K14_PDPT_PERANGKAT` | pendapatan perangkat bundel E10 (K-215) |
| `K14_PDPT_AKTIVASI` | pendapatan aktivasi E10 (K-215) |
| `K14_PDPT_KEDALUWARSA` | pendapatan saldo prabayar kedaluwarsa E10 (K-220) |
| `K14_POT_DISKON`, `K14_POT_SLA`, `K14_POT_BUNDEL` | diskon, kredit SLA, dan realisasi aset kontrak bundel E10 (K-214, K-215) |
| `ENERGI` | energi langsung E5 (K-28) |
| `K5_OPS_LISTRIK`, `K5_OPS_AIR`, `K5_OPS_PEML_ALAT` | pool 4, 5, 6 E5: bagian dasar + bagian mengikuti kegiatan (K-29, K-29a) |
| `K5_OPS_PEML_BANG`, `K5_OPS_KEBERSIHAN`, `K5_OPS_MUTU`, `K5_OPS_ASURANSI` | pool 7 sampai 10 E5 |
| `K17_BEBAN_AMORT_HAK` | amortisasi hak frekuensi (K-25) |
| `K17_BEBAN_BAGI_HASIL` | royalti musik + bagi hasil pemilik hak (K-25b) |
| `K17_BEBAN_AKRESI_LIAB` | akresi liabilitas konsesi (K-25a) |
| `K17_BEBAN_AMORT_KONTEN`, `K17_BEBAN_TURUN_KONTEN` | amortisasi dan penurunan nilai konten (K-28a, K-28b) |
| `K14_HPP_PEMAKAIAN` | biaya sewa transponder E10 (K-229) |
| `K14_HPP_DUKUNGAN` | biaya dukungan pelanggan E10 (K-229) |
| `K14_HPP_PASOKAN` | biaya pasokan E10 (K-229a), sebelum eliminasi |
| `K14_HPP_PERANGKAT`, `K14_PENY_PERANGKAT` | beban pokok perangkat bundel dan penyusutan perangkat dipasang (K-228) |
| `K14_AMORT_PL` | amortisasi perangkat lunak (K-229c) |
| `K14_HPP_PUNGUTAN`, `K14_BEBAN_GARANSI`, `K14_HPP_RUGI` | pungutan regulator, beban garansi, dan penambahan provisi kontrak merugi (K-224, K-229d) |
| `K14_OVH_PUSAT_DATA`, `K14_OVH_PEML_PLATFORM` | pool 5 dan 7 E10: bagian dasar + bagian mengikuti kegiatan (K-231, K-232) |
| `K14_OVH_KEAMANAN`, `K14_OVH_ASURANSI` | pool 6 dan 8 E10 |
| `K14_KOMISI_AMORT`, `K14_KOMISI_PERP` | amortisasi biaya memperoleh kontrak dan komisi perpanjangan E10 (K-223) |
| `IDLE` | beban kapasitas menganggur E5 (K-31) + E10 (K-234) |
| `JUAL_KHUSUS` | beban penjualan khusus E5 (K-13) |
| `KAPITALISASI_BIAYA` | pengurang beban: biaya pengembangan yang dikapitalisasi ke perangkat lunak dalam pengembangan, semua fase (K-229b butir 5); bertanda negatif (kredit), kumulatif sejak Januari, tanpa saldo pembuka. **Tidak** termasuk komisi yang dikapitalisasi (K-223) atau kapitalisasi konten E5 (K-28a). Nol di masukan ini |
| `HPP` | pemakaian bahan E5 = pemakaian × harga rata-rata, untuk semua tipe (per unit-waktu) dan semua lini layanan (K-24); debit, kumulatif sejak Januari. **Tidak** termasuk upah, energi, atau overhead E5, yang tetap di akun menurut sifat, dan tidak termasuk beban pokok E10. Nol di masukan ini |
| `KAPITALISASI_BUNGA` | pengurang beban bunga: bunga pinjaman yang dikapitalisasi ke hak konsesi, semua perjanjian (K-25c); bertanda negatif (kredit), kumulatif sejak Januari, tanpa saldo pembuka. Nol di masukan ini |
| `GAJI_POKOK`, `THR`, `BONUS`, `BPJS_KES`, `BPJS_JHT`, `BPJS_JKK`, `BPJS_JKM`, `BPJS_JP` | komponen biaya SDM kelima kelompok (K-51, K-53 sampai K-55), termasuk bagian yang dipikul engine |
| `IMBALAN` | beban imbalan kerja (K-57) |
| `PROMOSI` | promosi (K-42) |
| `CKPN_BEBAN` | beban kerugian piutang (K-90) |
| `GA_...` (14 akun) | beban umum tunai per pos (K-45) |
| `JASA_MANAJEMEN` | alokasi biaya bersama dari entitas lain (K-45) |
| `AMORT_PREPAID` | amortisasi biaya dibayar di muka (K-65) |
| `PENY` | penyusutan semua aset tetap register, semua tujuan (K-62) |
| `PENY_ROU` | penyusutan aset hak guna (K-64) |
| `BUNGA_BANK`, `BUNGA_SEWA`, `PDPT_BUNGA` | bunga pinjaman, bunga sewa, dan pendapatan bunga (K-64, K-70, K-100); `BUNGA_BANK` bruto, sebelum dikurangi bunga yang dikapitalisasi |
| `LABA_JUAL_ASET` | laba (rugi) pelepasan aset register (K-63) |
| `LAIN_LAIN` | input lain-lain lapis umum + uang jaminan E5 dipotong (K-19, K-100) |
| `PROVISI_BEBAN` | beban provisi umum (K-67) |
| `PAJAK_KINI`, `PAJAK_TANGGUHAN` | beban pajak kini dan pajak tangguhan (K-83, K-85) |

Akun berikut bernilai nol di masukan ini: `KIRIM`, `KOMISI`, `LISTING`, `UPAH_HARIAN`, `VARIANS`, `HPP`, `PPH_FINAL`, `SELISIH_KURS`, `DERIVATIF_LR`, `K5_PDPT_LAYANAN`, `K14_PDPT_KOMPENSASI`, `K14_PDPT_LISENSI`, `K14_PDPT_PEMELIHARAAN`, `K14_BEBAN_RD`, `KAPITALISASI_BIAYA`, `KAPITALISASI_BUNGA`, `K14_HPP_KARTU`, akun konsesi lain berawalan `K17_`, dan `K22_HPP_TRANSMISI` (hanya diisi pembanding aktual).

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`). Lingkup `E5` dan `E10` mengisi dimensi engine itu; isinya menggantikan daftar di catatan baris DIMENSI lapis khusus.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kanal `c` | L1, E5, E10 | `agensi iklan dan sponsor`, `mitra lisensi dan distributor hak`, `langganan TV berbayar`, `langganan layanan streaming` (urutan ini) | kanal lapis umum dan kedua engine (K-240) |
| tipe unit `t` | E5 | `detik slot iklan`, `paket lisensi dan hak siar`; keduanya beratribut `L2.E5.BASIS_UPAH=BULANAN` | K-10, K-20, K-33 |
| layanan `q` | E5 | `layanan tambahan tidak dipakai` | blok tidak hidup (K-15) |
| bahan `m` | E5 | `perlengkapan siaran tidak dipakai` | blok tidak hidup (K-24) |
| energi `j` | E5 | `listrik pemancar` | K-28 |
| perjanjian `o` | E5 | `hak penggunaan frekuensi siaran`, `royalti hak cipta musik`, `bagi hasil pemilik hak lisensi`; nama hak frekuensi, royalti, dan bagi hasil dirujuk lapis khusus, wajib persis | K-25 sampai K-25b |
| judul `w` | E5 | `judul produksi sendiri`, `judul lisensi pihak ketiga` | K-28a |
| pool `g` | E5 | `upah tidak langsung siaran`, `gaji staf siaran`, `penyusutan peralatan siaran`, `listrik pemancar`, `air fasilitas siaran`, `pemeliharaan peralatan siaran`, `pemeliharaan bangunan studio`, `kebersihan dan keamanan studio`, `kepatuhan dan mutu siaran`, `asuransi siaran` | sepuluh pool K-29, **berurutan** |
| paket `o` | E10 | `paket TV berbayar`, `paket layanan streaming` | K-210 |
| jenjang `t` | E10 | `jenjang dasar` | K-213 |
| perangkat `v` | E10 | `perangkat penerima dan dekoder` | K-215, K-228 |
| segmen `w` | E10 | `platform siaran dan streaming` | K-230 |
| jenis biaya `y` | E10 | `sewa transponder dan menara` (dirujuk lapis khusus, wajib persis) | K-229 |
| fase `h` | E10 | `fase teknologi tidak dipakai` | K-229b |
| pool `g` | E10 | `biaya SDM operasi platform`, `upah tidak langsung platform`, `gaji staf platform`, `penyusutan fasilitas platform`, `pusat data dan distribusi digital`, `keamanan siber`, `pemeliharaan platform`, `asuransi platform` | delapan pool K-231, **berurutan** |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | lima aset; atribut `L1.11.TUJUAN` = PABRIK untuk menara dan pemancar, peralatan studio dan master control, dan peralatan siaran baru; JUAL untuk kendaraan operasional; UMUM untuk peralatan kantor | K-60 sampai K-63 |
| sewa `l` | L1 | `gedung studio sewa`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E5.UNIT_TIPE, L2.E5.KANAL, L2.E5.LAYANAN, L2.E5.BAHAN, L2.E5.JENIS_ENERGI, L2.E5.POOL, L2.E5.KONSESI, L2.E5.JUDUL, L2.E10.PAKET, L2.E10.KANAL, L2.E10.JENJANG, L2.E10.PERANGKAT, L2.E10.SEGMEN, L2.E10.JENIS_BIAYA, L2.E10.FASE, L2.E10.POOL (diisi lewat `anggota.csv` lingkup engine); L3.OPS69.UNIT_TIPE_E5, L3.OPS69.KANAL_E5, L3.OPS69.LAYANAN_E5, L3.OPS69.BAHAN_E5, L3.OPS69.ENERGI_E5, L3.OPS69.KONSESI_E5, L3.OPS69.JUDUL_E5, L3.OPS69.POOL_E5, L3.OPS69.PAKET_E10, L3.OPS69.KANAL_E10, L3.OPS69.JENJANG_E10, L3.OPS69.PERANGKAT_E10, L3.OPS69.SEGMEN_E10, L3.OPS69.JENIS_BIAYA_E10, L3.OPS69.FASE_E10, L3.OPS69.POOL_E10 (catatannya diganti `anggota.csv`).

Hal yang berlaku untuk tabel di atas:
- Huruf `o`, `t`, `w`, dan `g` dipakai kedua engine dengan arti berbeda (perjanjian lawan paket, tipe unit lawan jenjang, judul lawan segmen, pool siaran lawan pool platform). Lingkup anggota memisahkannya.
- Porsi variabel pool diisi menurut nama pool. Nama pool dengan kata serupa ("upah tidak langsung ...") di kedua engine adalah pool yang berbeda.
- Model konsesi ditulis di `isian.csv` lewat `L3.OPS69.MODE_KONSESI_E5` = `ASET_TAKBERWUJUD` untuk hak frekuensi, periode `*`.
- Isian berdimensi `o,c` E10 hanya bermakna pada pasangan paket dan kanal yang sesuai (B.2). Isian berdimensi `t,c` E5 hanya bermakna pada detik iklan × agensi dan paket lisensi × mitra lisensi.
- Isian yang diuji **kosong** oleh rumus (sisa penayangan dan nilai terpulihkan konten, K-28a, K-28b; sisa bulan dan sisa lalu lintas konsesi, K-25; batas atas jenjang, K-213) harus dibiarkan tidak diisi pada bulan yang tidak berlaku. Mengisinya dengan 0 mengubah hitungan.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol). Pada masukan ini pembagi berikut bernilai nol:
- harga rata-rata bahan E5 (stok dan pembelian bahan nol, K-27): hasilnya nol, jadi persediaan dan biaya bahan E5 nol;
- putaran paket lisensi bila hari jualnya nol (tidak terjadi);
- pemakaian transponder per pelanggan bila pelanggan ditagih paket nol (tidak terjadi);
- rasio memo E5 dan E10 dengan penyebut nol (mis. retensi pendapatan neto, margin per tipe, biaya transmisi per jam).

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan). Pada masukan ini semuanya tidak nol, dan perhitungan tangan memakainya apa adanya:
- E5:
  - okupansi normal (K-31);
  - jumlah jam orang semua tipe (K-33);
  - masa pembayaran di muka pada bulan ada penerimaan (K-18);
  - sisa masa izin frekuensi (K-25, bila diisi) dan sisa penayangan judul (K-28a, bila diisi).
- E10:
  - umur pelanggan di **setiap** paket (K-215, K-223);
  - harga jual berdiri sendiri perangkat + layanan berulang untuk setiap paket dan jenis perangkat (K-215);
  - sisa umur perangkat dipasang (K-228);
  - umur manfaat perangkat lunak (K-229c);
  - jam operasi + jumlah jam fase (K-229b);
  - utilisasi kapasitas normal E10 (K-234).
- Lapis umum: hari kalender (dari `periode.csv`).

Pembagi lain dijaga di registry: terjual pro rata dan okupansi bila permintaan atau kapasitas nol (K-21), alokasi pool bila jumlah basis nol (K-32, K-235), bagian pool mengikuti kegiatan bila jumlah basis nol (K-29a, K-232), utilisasi segmen bila kapasitas kosong (K-230), harga rata-rata perangkat bila stok dan pembelian nol (K-228), dan rasio memo.
