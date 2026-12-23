## B. Kanal, volume, dan pendapatan

Paket ini memakai dua engine dalam satu entitas:
- **Engine grosir dan menara (E5)**, penjualan kapasitas: dua tipe unit jual, `jalur sewa dan hak guna` (dijual ke kanal `grosir dan korporasi kapasitas`) dan `slot menara dan serat` (dijual ke kanal `penyewa menara dan serat`). Engine ini juga memegang hak frekuensi dan pungutan regulator atas pendapatan grosir, suku cadang situs, sewa garis lurus, insentif penyewa, dan properti investasi. Nomor kebijakannya K-10 sampai K-38.
- **Engine pelanggan (E10)**, pelanggan berulang: empat paket, `paket seluler prabayar` di kanal `penjualan prabayar lewat distributor`, `paket seluler pascabayar` di kanal `langganan pascabayar`, `paket fixed broadband` di kanal `layanan fixed broadband`, dan `mitra interkoneksi dan roaming` di kanal `interkoneksi dan roaming`. Nomor kebijakannya K-210 sampai K-237.

Aliran antar keduanya (penjualan internal, biaya bersama, eliminasi, dan lingkup kanal) ada di K-240 sampai K-243. Lapis umum memakai keenam kanal sekaligus (K-240). Kalimat "per kanal" di bagian engine hanya berlaku untuk kanal yang diisi untuk engine itu; kanal yang dipakai engine lain bernilai nol di engine ini karena isiannya kosong.

### B.1 Engine grosir dan menara (E5)

Satuan jual E5 adalah **unit-bulan**: satu jalur sewa atau satu slot menara yang disewakan selama satu bulan. Kedua tipe memakai satuan ini karena putarannya ditetapkan lapis khusus sehingga kapasitas sebulan sama dengan unit tersedia (K-20).

Semua hitungan pendapatan per tipe × kanal `(t, c)`. Di masukan ini jalur sewa hanya dijual ke kanal grosir dan korporasi kapasitas, dan slot menara hanya ke kanal penyewa menara dan serat. Pasangan lain tidak punya permintaan dan bernilai nol.

**K-10 Pendapatan kotor kapasitas.** Per tipe × kanal:
- Tarif setelah skenario = tarif per unit-bulan × (1 + skenario harga). Tarif diisi langsung dan tidak diindeks:
  - jalur sewa dan hak guna: tarif sewa kapasitas per unit-bulan;
  - slot menara dan serat: tarif sewa per slot-bulan, **sebelum** potongan penyewa jangkar (K-11) dan **tanpa** selisih sewa garis lurus (K-17a).
- Pendapatan kotor = unit-bulan **ditagih** (K-22) × tarif setelah skenario.

Pendapatan diakui pada bulan kapasitas dipakai atau ditagih minimum, bukan saat kas diterima.
Input: L3.OPS76.TARIF_KAPASITAS (mengisi L2.E5.TARIF untuk jalur sewa × grosir), L3.OPS76.TARIF_SEWA_MENARA (mengisi L2.E5.TARIF untuk slot menara × penyewa menara). Jangan mengisi L2.E5.TARIF.

**K-11 Potongan (penyewa jangkar).** Potongan = pendapatan kotor × persen potongan, per tipe × kanal, dipotong di faktur. Potongan mengurangi pendapatan dan dasar PPN. Di masukan ini potongan hanya diisi untuk slot menara × penyewa menara.
Input: L3.OPS76.DISKON_PCT_E5 (mengisi L2.E5.DISKON_PCT; jangan mengisi L2.E5.DISKON_PCT).

**K-12 Klaim pelanggan (gangguan layanan).** Klaim = (pendapatan kotor − potongan) × persen klaim, per tipe × kanal. Jadi dasarnya pendapatan **setelah** potongan. Klaim mengurangi pendapatan dan dasar PPN pada bulan itu. Di masukan ini klaim hanya diisi untuk slot menara × penyewa menara.
Input: L3.OPS76.KLAIM_PCT_E5 (mengisi L2.E5.KLAIM_PCT; jangan mengisi L2.E5.KLAIM_PCT).

**K-13 Retur dan beban penjualan khusus E5.** Tidak ada retur. Beban penjualan khusus diisi sebagai rupiah per kanal per bulan (kedua kanal E5) dan tidak diindeks. Pos ini disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tetapi tidak masuk akrual (K-66).
Input: L3.OPS76.BEBAN_JUAL_LAIN_E5 (mengisi L2.E5.BEBAN_JUAL_LAIN; jangan mengisi L2.E5.BEBAN_JUAL_LAIN).

**K-14 Pendapatan neto per tipe × kanal.** Pendapatan neto = pendapatan kotor − potongan − klaim.

**K-15 Layanan tambahan (tidak hidup).** Satu-satunya anggota layanan adalah `layanan tambahan tidak dipakai`. Intensitas, tarif layanan, dan tarif borongan layanan kosong, jadi volume dan pendapatan layanan nol.
Input: L2.E5.INTENSITAS, L2.E5.TARIF_LAYANAN (kosong).

**K-16 Pendapatan neto E5 per kanal.** Pendapatan neto kanal = jumlah pendapatan neto semua tipe di kanal itu (K-14) + pendapatan layanan (nol, K-15) − amortisasi insentif kontrak kanal itu (K-17b). Angka ini, **sebelum** eliminasi internal, dipakai sebagai:
- pendapatan E5 per kanal di lapis umum;
- dasar komisi lapis umum (K-41);
- dasar pungutan regulator atas pendapatan grosir (K-25b);
- dasar penjualan internal (K-242).

Dasar piutang (K-90) dan dasar PPN keluaran (K-80) berangkat dari angka ini lalu disesuaikan dengan pembayaran di muka (K-18), selisih sewa garis lurus (K-17a), dan porsi penjualan internal (K-242). E5 tidak punya penjualan produk sampingan.

**K-17 Blok E5 yang tidak hidup di masukan ini.** Semuanya netral (input kosong, tidak menghasilkan angka):
- layanan tambahan (K-15), bahan dan energi per satuan layanan, dan tarif borongan layanan;
- upah harian berbasis jam (tidak ada tipe berbasis `JAM`, K-33);
- bagian blok konsesi yang tidak dipakai (K-25c);
- pustaka konten (K-28a).

Blok E5 yang **hidup** di masukan ini dan sering dikira netral: pungutan atas nama pihak ketiga (K-17d), sewa garis lurus (K-17a), insentif kontrak (K-17b), properti investasi (K-17c), bahan (K-24 sampai K-27), dan upah borongan (K-33).

**K-17a Sewa garis lurus.** Per kanal: selisih sewa garis lurus bulan itu = jumlah atas tipe dari (unit-bulan **ditagih** × selisih tarif per unit-bulan tipe × kanal) × (1 + skenario harga). Selisih positif berarti pendapatan diakui (K-10) **lebih besar** dari yang ditagih.
- Selisih **tidak** mengubah pendapatan; pendapatan tetap dari tarif diakui (K-10).
- Selisih mengurangi dasar tagihan (K-90) dan dasar PPN keluaran (K-80) kanal itu.
- Aset sewa garis lurus per kanal akhir = saldo bulan lalu + selisih bulan itu. Tidak ada pelepasan di model ini. Saldonya adalah aset operasi lain engine (K-95).

Di masukan ini selisih tarif hanya diisi untuk slot menara × penyewa menara.
Input: L3.OPS76.TARIF_SELISIH_E5 (mengisi L2.E5.TARIF_SELISIH; jangan mengisi L2.E5.TARIF_SELISIH).
Saldo awal: L2.E5.SALDO_SEWA_GL per kanal.

**K-17b Insentif penyewa.** Insentif yang dibayar kepada penyewa dicatat sebagai aset "insentif kontrak ditangguhkan" per kanal, lalu diamortisasi garis lurus selama masanya, **mulai bulan pembayaran**:
- amortisasi bulan itu = jumlah (pembayaran ÷ masanya) atas semua pembayaran sejak Januari 2027 yang masanya masih berjalan; masa dibaca pada bulan pembayaran;
- amortisasi mengurangi pendapatan neto kanal (K-16), dan karena itu juga dasar komisi, dasar pungutan regulator, dasar tagihan, dan dasar PPN keluaran;
- saldo insentif akhir = saldo bulan lalu + dibayar − amortisasi. **Saldo pembuka tidak diamortisasi** oleh aturan ini; ia terbawa tetap.

Pembayaran insentif tunai bulan itu (arus kas operasi lewat kenaikan aset operasi lain, K-95), tanpa PPN masukan dan tanpa utang. Di masukan ini insentif hanya dibayar di kanal penyewa menara.
Input: L3.OPS76.INSENTIF_BAYAR_E5 (mengisi L2.E5.INSENTIF_BAYAR), L3.OPS76.MASA_INSENTIF_E5 (mengisi L2.E5.MASA_INSENTIF). Jangan mengisi kedua baris L2 itu.
Saldo awal: L2.E5.SALDO_INSENTIF per kanal.

**K-17c Properti investasi.** Perolehan properti investasi (menara baru yang disewakan) bulan itu menambah saldo properti investasi pada harga perolehan. Saldo **tidak disusutkan** dan tidak dinilai ulang di model ini. Perolehan dibayar tunai bulan itu: tampil di arus kas **investasi** (K-103), masuk dasar PPN masukan (K-81), dan tidak menimbulkan utang. Saldo disajikan di jumlah aset sebagai aset tetap engine (K-102).
Input: L3.OPS76.CAPEX_PROPERTI_E5 (mengisi L2.E5.CAPEX_PROPERTI; jangan mengisi L2.E5.CAPEX_PROPERTI).
Saldo awal: L2.E5.SALDO_PROPERTI.

**K-17d Pungutan atas nama pihak ketiga.** Per kanal: pungutan bulan itu = jumlah atas tipe dari (pendapatan kotor − potongan) × persen pungutan kanal itu. Dasarnya **sebelum** klaim dan sebelum amortisasi insentif.
- Setoran bulan itu = saldo pungutan akhir **bulan lalu** (seluruhnya disetor bulan berikutnya).
- Saldo pungutan akhir = saldo bulan lalu + pungutan − setoran, jadi sama dengan pungutan bulan itu.

Pungutan **bukan** pendapatan dan **bukan** beban. Ia tidak menambah dasar piutang, dasar PPN keluaran, atau dasar PPN masukan. Saldonya adalah liabilitas operasi lain engine (K-96); kenaikannya menambah dan penurunannya mengurangi arus kas operasi. Di masukan ini persen pungutan hanya diisi untuk kanal penyewa menara.
Input: L3.OPS76.PUNGUT_PCT_E5 (mengisi L2.E5.PUNGUT_PCT; jangan mengisi L2.E5.PUNGUT_PCT).
Saldo awal: L2.E5.SALDO_PUNGUT per kanal.

**K-18 Pembayaran diterima di muka (hak guna kapasitas dibayar di muka).** Kebijakannya:
- Pembayaran dicatat sebagai liabilitas "pendapatan diterima di muka" per kanal pada bulan diterima. Kasnya masuk bulan itu.
- Pembayaran ini **tidak menambah pendapatan**. Pendapatan tetap diakui dari pemakaian (K-10 sampai K-16).
- Setiap penerimaan dibagi rata selama masa (bulan) yang berlaku pada bulan penerimaan itu, **mulai bulan penerimaan itu sendiri**. Bagian bulan itu = jumlah (penerimaan ÷ masanya) atas semua penerimaan sejak Januari 2027 yang masanya masih berjalan. Penerimaan bulan j bermasa n ikut dihitung pada bulan j, j+1, sampai j+n−1. Penerimaan yang diisi 0 tidak menambah apa pun. Hasilnya disebut **pembayaran di muka yang diperhitungkan** bulan itu.
- Saldo pendapatan diterima di muka = saldo bulan lalu + penerimaan − yang diperhitungkan. **Saldo pembuka tidak ikut diperhitungkan** oleh aturan ini; ia tetap tercatat sebesar saldo pembukanya sepanjang horizon.
- Yang diperhitungkan bulan itu mengurangi dasar tagihan kanal (K-90), karena bagian pendapatan itu sudah dibayar. Ia juga mengurangi dasar PPN keluaran, sedangkan penerimaan bulan itu menambah dasar PPN keluaran (K-80): PPN terutang saat uang muka diterima.
- Saldonya adalah liabilitas operasi lain engine (K-96).

Masa wajib diisi (lebih dari nol) pada bulan ada penerimaan. Yang diperhitungkan tidak dibatasi pendapatan neto kanal (hanya diperiksa, memo). Di masukan ini penerimaan hanya ada di kanal grosir dan korporasi kapasitas.
Input: L3.OPS76.TERIMA_MUKA_E5 (mengisi L2.E5.TERIMA_MUKA), L3.OPS76.MASA_MUKA_E5 (mengisi L2.E5.MASA_MUKA). Jangan mengisi L2.E5.TERIMA_MUKA dan L2.E5.MASA_MUKA.
Saldo awal: L2.E5.SALDO_MUKA per kanal.

**K-19 Uang jaminan pelanggan.** Saldo uang jaminan per kanal = saldo bulan lalu + diterima − dikembalikan − dipotong. Semua mutasi tunai pada bulan itu. Jumlah yang dipotong (hangus) diakui sebagai pendapatan (beban) lain-lain pada bulan itu (K-100), tanpa PPN. Saldonya adalah liabilitas operasi lain engine (K-96).
Input: L3.OPS76.DEPOSIT_TERIMA_E5 (mengisi L2.E5.DEPOSIT_TERIMA), L3.OPS76.DEPOSIT_KEMBALI_E5 (mengisi L2.E5.DEPOSIT_KEMBALI), L3.OPS76.DEPOSIT_POTONG_E5 (mengisi L2.E5.DEPOSIT_POTONG). Jangan mengisi ketiga baris L2 itu.
Saldo awal: L2.E5.SALDO_DEPOSIT per kanal.

**K-19a Aset kontrak (pendapatan belum ditagih).** Saldo per kanal = jumlah pendapatan neto semua tipe kanal itu bulan itu (K-14; tanpa layanan dan **tanpa** dikurangi amortisasi insentif) × hari layanan selesai belum bernota ÷ hari kalender bulan itu. Saldo dihitung ulang setiap bulan, tanpa PPN, dan **tidak mengurangi** piutang usaha (K-90). Saldonya adalah aset operasi lain engine (K-95).
Input: L3.OPS76.HARI_BELUM_TAGIH_E5 (mengisi L2.E5.HARI_BELUM_TAGIH; jangan mengisi L2.E5.HARI_BELUM_TAGIH).
Saldo awal: L2.E5.ASET_KONTRAK per kanal.

### B.2 Engine pelanggan (E10)

Objek biaya E10 adalah **paket** (plan) `o`; setiap pendapatan dihitung per pasangan paket dan kanal `(o, c)`. Ada empat paket, masing-masing di satu kanal:
- `paket seluler prabayar` di kanal `penjualan prabayar lewat distributor`;
- `paket seluler pascabayar` di kanal `langganan pascabayar`;
- `paket fixed broadband` di kanal `layanan fixed broadband`;
- `mitra interkoneksi dan roaming` di kanal `interkoneksi dan roaming`. Di paket ini "pelanggan" adalah **mitra** operator lain.

Pasangan paket dan kanal lain tidak diisi dan bernilai nol. Satuan volume E10 adalah **pelanggan** (mitra untuk paket interkoneksi). Pemakaian memakai satuannya sendiri: GB data di atas kuota untuk paket seluler, menit masuk untuk mitra interkoneksi. Pelanggan boleh pecahan. Tidak ada angka E10 yang diindeks inflasi kecuali biaya dukungan (K-229) dan pool (K-231, K-232).

**K-210 Mode tagih per paket.** Mode tagih ditentukan oleh porsi prabayar paket:
- porsi prabayar 1: paket **prabayar**; seluruh pendapatan berulangnya diakui dari saldo diterima di muka (K-220) dan tidak menimbulkan tagihan;
- porsi prabayar kosong: paket **pascabayar**; pendapatan berulangnya ditagih sesudah dipakai (K-221);
- porsi di antara 0 dan 1: pendapatan berulang dibagi menurut porsi itu. Bagian prabayar mengikuti K-220, bagian pascabayar mengikuti K-221.

Di masukan ini: paket seluler prabayar berporsi 1; paket fixed broadband berporsi di antara 0 dan 1; paket seluler pascabayar dan mitra interkoneksi tanpa porsi (pascabayar penuh). Pendapatan berulang (K-216) memuat pendapatan paket tetap **dan** pendapatan pemakaian (K-213), sesudah diskon, kredit SLA, dan realisasi bundel; seluruhnya dibagi menurut porsi ini. Pendapatan perangkat, aktivasi, dan kedaluwarsa (K-215, K-220) bukan pendapatan berulang dan tidak dibagi.
Input: L3.OPS76.PORSI_PRABAYAR_E10 (mengisi L2.E10.PORSI_PRABAYAR; jangan mengisi L2.E10.PORSI_PRABAYAR).

**K-211 Pelanggan.** Per paket dan kanal, berurutan:
1. Pelanggan baru setelah skenario = pelanggan baru × (1 + skenario volume).
2. Pelanggan berhenti = pelanggan akhir bulan lalu × tingkat berhenti paket itu. Tingkat berhenti hanya dikenakan pada pelanggan awal, tidak pada pelanggan baru bulan itu.
3. Pelanggan akhir = pelanggan akhir bulan lalu + pelanggan baru setelah skenario − pelanggan berhenti.
4. Pelanggan ditagih bulan itu = pelanggan akhir bulan lalu − pelanggan berhenti + pelanggan baru setelah skenario × porsi bulan pelanggan baru ditagih.
5. Pelanggan ditagih per paket = jumlah butir 4 atas kanal.

Pelanggan ditagih (butir 4) adalah dasar pendapatan tetap, pemakaian, kredit SLA, biaya per pemakaian, biaya dukungan, beban kapasitas, dan pool. Pelanggan akhir (butir 3) dipakai untuk saldo bulan berikutnya, dan pelanggan akhir **bulan lalu** menjadi dasar komisi perpanjangan (K-223). Pelanggan baru setelah skenario (butir 1) adalah dasar perangkat bundel, aktivasi, komisi dikapitalisasi, dan kebutuhan perangkat (K-215, K-223, K-228). Pelanggan berhenti dihitung penuh pada bulan itu. Mitra interkoneksi tidak bertambah dan tidak berhenti di masukan ini.
Input: L3.OPS76.PEL_BARU_E10 (mengisi L2.E10.PEL_BARU), L3.OPS76.CHURN_PCT_E10 (mengisi L2.E10.CHURN_PCT), L3.OPS76.PORSI_AKTIF_BARU_E10 (mengisi L2.E10.PORSI_AKTIF_BARU). Jangan mengisi ketiga baris L2 itu.
Saldo awal: L2.E10.PEL_AKHIR per paket dan kanal.

**K-212 Pendapatan paket tetap.**
- Harga paket setelah skenario = harga paket per pelanggan per bulan (ARPU) × (1 + skenario harga). Tidak diindeks. Untuk mitra interkoneksi, harga paket adalah biaya port per mitra per bulan.
- Pendapatan paket tetap = pelanggan ditagih (K-211 butir 4) × harga paket setelah skenario.

Input: L3.OPS76.ARPU_E10 (mengisi L2.E10.ARPU; jangan mengisi L2.E10.ARPU).
Saldo awal: L2.E10.ARPU_BP (harga paket Desember 2026; hanya dipakai pos memo ARR, bagian O).

**K-213 Pendapatan pemakaian berjenjang.** Per paket dan kanal:
1. Untuk setiap jenjang `t`, satuan di jenjang itu = pemakaian per pelanggan, dibatasi batas atas jenjang, dikurangi batas bawah jenjang; bila hasilnya negatif dipakai nol. Batas atas yang **kosong** berarti tanpa batas, jadi pemakaian per pelanggan dipakai penuh. Batas bawah kosong berarti nol.
2. Tagihan pemakaian per pelanggan = jumlah atas jenjang dari (satuan di jenjang × tarif jenjang), lalu × (1 + skenario harga). Tidak diindeks. Jenjang yang tarifnya kosong menyumbang nol.
3. Pendapatan pemakaian = pelanggan ditagih × tagihan pemakaian per pelanggan.
4. Volume tertagih = pelanggan ditagih × pemakaian per pelanggan (pos memo; tidak dibatasi jenjang).

Ada dua jenjang, `jenjang dasar` dan `jenjang tambahan`. Isi di masukan ini:
- paket seluler prabayar dan pascabayar: jenjang dasar dibatasi kuota paket dan tidak bertarif (sudah termasuk harga paket); jenjang tambahan mulai dari kuota itu, tanpa batas atas, bertarif per GB. Jadi tagihan per pelanggan = (pemakaian − kuota, paling kecil 0) × tarif tambahan;
- mitra interkoneksi: jenjang dasar bertarif per menit sampai batas atasnya, jenjang tambahan bertarif lebih rendah mulai dari batas itu tanpa batas atas;
- paket fixed broadband: tanpa pemakaian, jadi pendapatan pemakaian nol.

Input: L3.OPS76.VOL_PEL_E10 (mengisi L2.E10.VOL_PEL), L3.OPS76.BATAS_BAWAH_E10 (mengisi L2.E10.BATAS_BAWAH), L3.OPS76.BATAS_ATAS_E10 (mengisi L2.E10.BATAS_ATAS), L3.OPS76.TARIF_JENJANG_E10 (mengisi L2.E10.TARIF_JENJANG). Jangan mengisi keempat baris L2 itu.

**K-214 Diskon dan kredit SLA.** Per paket dan kanal:
- Diskon dan promo = (pendapatan paket tetap + pendapatan pemakaian) × persen diskon. Pendapatan perangkat dan aktivasi tidak didiskon. Untuk paket prabayar, "diskon" ini adalah **marjin distributor** yang dipotong dari nilai jual pulsa.
- Kredit SLA = menit henti di atas target × tarif kredit per menit per pelanggan × pelanggan ditagih. Menit henti di atas target = menit henti layanan paket itu − menit target SLA; bila negatif dipakai nol.

Keduanya mengurangi pendapatan (K-216) dan pendapatan berulang. Keduanya bukan beban dan tidak menimbulkan kas tersendiri. Di masukan ini kredit SLA hanya timbul di paket fixed broadband pada Februari.
Input: L3.OPS76.DISKON_PCT_E10 (mengisi L2.E10.DISKON_PCT; jangan mengisi L2.E10.DISKON_PCT), L2.E10.MENIT_HENTI, L2.E10.MENIT_TARGET, L2.E10.TARIF_KREDIT.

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

Perangkat ditagih dan aktivasi ditagih masuk tagihan terbit lewat K-222 (perubahan saldo aset bundel dan saldo aktivasi). Isi di masukan ini:
- paket seluler pascabayar: perangkat genggam bundel untuk sebagian pelanggan baru, seluruhnya dijual lewat bundel, dan biaya aktivasi;
- paket fixed broadband: satu modem per pelanggan baru, sebagian kecil dijual lewat bundel dan sisanya dipasang dan tetap dimiliki (K-228), dan biaya aktivasi;
- paket seluler prabayar dan mitra interkoneksi: tanpa perangkat dan tanpa aktivasi.

Harga jual berdiri sendiri perangkat + layanan berulang adalah **pembagi** dan tidak nol untuk setiap paket dan jenis perangkat di masukan ini (bagian P). Umur pelanggan juga pembagi (K-223).
Input: L3.OPS76.PERANGKAT_BARU_E10 (mengisi L2.E10.PERANGKAT_BARU), L3.OPS76.PORSI_DIJUAL_E10 (mengisi L2.E10.PORSI_DIJUAL), L3.OPS76.BAYAR_PERANGKAT_E10 (mengisi L2.E10.BAYAR_PERANGKAT), L3.OPS76.SSP_PERANGKAT_E10 (mengisi L2.E10.SSP_PERANGKAT), L3.OPS76.SSP_BERULANG_E10 (mengisi L2.E10.SSP_BERULANG), L3.OPS76.KOMITMEN_KONTRAK_E10 (mengisi L2.E10.KOMITMEN_KONTRAK), L3.OPS76.BIAYA_AKTIVASI_E10 (mengisi L2.E10.BIAYA_AKTIVASI). Jangan mengisi ketujuh baris L2 itu.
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

Pendapatan neto E10 per kanal = jumlah pendapatan neto atas paket di kanal itu. Angka ini adalah pendapatan E10 per kanal di lapis umum dan dasar komisi lapis umum (K-41). Ia **bukan** dasar piutang atau dasar PPN (K-222). Pendapatan kotor adalah dasar pungutan regulator E10 (K-224). E10 tidak punya pendapatan sampingan dan, di masukan ini, tidak menjual ke engine lain (porsi penjualan internal E10 kosong, K-242).

---

## C. Kapasitas, tagihan, dan kewajiban

Semua saldo yang dihitung ulang dari hari memakai hari kalender **bulan itu** (K-05).

### C.1 Engine grosir dan menara (E5)

**K-20 Kapasitas per tipe unit.**
- Unit tersedia = unit fisik tersedia − unit tidak dapat dijual.
- Hari jual tipe = hari kalender − hari tidak buka tipe itu.
- Kapasitas bulan itu (unit-bulan) = unit tersedia × hari jual × putaran per unit per hari.
- Luas tersedia tipe = unit tersedia × luas per unit. Angka ini hanya basis alokasi pool (K-32).

Isi per tipe di paket ini:
- Unit fisik jalur sewa = kapasitas jalur sewa dan hak guna terpasang (diisi).
- Unit fisik slot menara **ditetapkan lapis khusus** = jumlah situs menara dan serat × slot tersedia per situs.
- Putaran kedua tipe **ditetapkan lapis khusus** = 1 ÷ hari jual tipe itu (nol bila hari jual nol). Akibatnya kapasitas = unit tersedia, tidak bergantung pada hari tidak buka. Hari tidak buka hanya mengubah hari jual.

Input: L3.OPS76.KAPASITAS_TERPASANG (mengisi L2.E5.UNIT_FISIK untuk jalur sewa), L3.OPS76.SITUS_MENARA, L3.OPS76.SLOT_PER_SITUS, L3.OPS76.UNIT_TUTUP_E5 (mengisi L2.E5.UNIT_TUTUP), L3.OPS76.HARI_TUTUP_E5 (mengisi L2.E5.HARI_TUTUP), L3.OPS76.LUAS_UNIT_E5 (mengisi L2.E5.LUAS_UNIT). Jangan mengisi L2.E5.UNIT_FISIK, L2.E5.PUTARAN, L2.E5.UNIT_TUTUP, L2.E5.HARI_TUTUP, dan L2.E5.LUAS_UNIT.

**K-21 Permintaan, terjual, ditolak, okupansi.** Permintaan per tipe × kanal = unit-bulan diminta bulan itu × (1 + skenario volume).
- Jalur sewa × grosir: permintaan = kapasitas yang dipesan pelanggan grosir dan korporasi (diisi).
- Slot menara × penyewa menara: permintaan **ditetapkan lapis khusus** = jumlah situs menara × penyewa per situs.

Kemudian:
- Bila jumlah permintaan semua kanal untuk suatu tipe tidak melebihi kapasitas tipe itu, terjual = permintaan.
- Bila melebihi, permintaan dipenuhi **pro rata**: terjual per kanal = permintaan kanal × kapasitas tipe ÷ jumlah permintaan tipe. Tidak dibulatkan. Tipe tanpa permintaan: terjual nol.
- Ditolak = permintaan − terjual (memo).
- Okupansi tipe = jumlah terjual tipe ÷ kapasitas tipe (memo).
- **Okupansi total** = jumlah terjual semua tipe ÷ jumlah kapasitas semua tipe. Unit-bulan kedua tipe dijumlah lurus.

Yang dipakai di sini adalah **terjual**, bukan ditagih.
Input: L3.OPS76.KAPASITAS_DIPESAN (mengisi L2.E5.PERMINTAAN untuk jalur sewa × grosir), L3.OPS76.PENYEWA_PER_SITUS. Jangan mengisi L2.E5.PERMINTAAN.

**K-22 Minimum ditagih dan unit ditagih.** Unit-bulan ditagih per tipe × kanal = yang lebih besar antara terjual dan minimum kontrak (unit-bulan). Hanya pendapatan kotor (K-10) dan selisih sewa garis lurus (K-17a) yang memakai unit ditagih. Jam orang, jam alat, bahan, energi, upah borongan, okupansi, pool, dan unit terjual untuk lapis umum memakai unit **terjual**. Di masukan ini minimum kontrak hanya diisi untuk jalur sewa × grosir. Jumlah ditagih suatu tipe seharusnya tidak melebihi kapasitasnya (hanya diperiksa, memo).
Input: L3.OPS76.MIN_TAGIH_E5 (mengisi L2.E5.MIN_TAGIH; jangan mengisi L2.E5.MIN_TAGIH).

**K-22a Shift tambahan.** Engine E5 tidak punya blok shift. Tidak ada biaya berjenjang karena shift.

**K-23 Volume layanan.** Volume layanan per lini × kanal = jumlah atas tipe dari (terjual × intensitas). Di masukan ini intensitas kosong (K-15), jadi volume layanan nol.

**K-23a Jam orang dan jam alat.** Jam orang tipe = jumlah terjual tipe × jam orang per unit-bulan. Jam alat tipe = jumlah terjual tipe × jam alat per unit-bulan. Keduanya basis alokasi (K-32, K-33). Kebutuhan operator (jam orang semua tipe ÷ (jam kerja per orang per hari × hari kerja)), jam orang tersedia ((orang LANGSUNG + pekerja harian dan borongan) × jam kerja per orang per hari × hari kerja), dan ceknya hanya pembanding kapasitas (memo). Jumlah pekerja harian dan borongan tidak menimbulkan biaya; biaya borongan mengikuti K-33.
Input: L3.OPS76.JAM_ORANG_UNIT_E5 (mengisi L2.E5.JAM_ORANG_UNIT), L3.OPS76.JAM_ALAT_UNIT_E5 (mengisi L2.E5.JAM_ALAT_UNIT), L3.OPS76.JAM_ORANG_HARI_E5 (mengisi L2.E5.JAM_ORANG_HARI), L3.OPS76.HC_HARIAN_E5 (mengisi L2.E5.HC_HARIAN). Jangan mengisi keempat baris L2 itu.

**K-25 Hak penggunaan frekuensi (model aset takberwujud).** Dimensi perjanjian `o` E5 berisi dua anggota: `hak penggunaan frekuensi` dan `pungutan regulator pendapatan grosir`. Per perjanjian:
1. Penambahan hak bulan itu = kewajiban pembayaran tetap yang diakui sebagai bagian hak bulan itu + bagian pendapatan konstruksi yang tidak dijamin (nol, K-25c) + bunga pinjaman dikapitalisasi (nol, K-25c).
2. Amortisasi = (saldo hak akhir bulan lalu + penambahan bulan itu) × faktor amortisasi. Faktor amortisasi = porsi garis lurus × (1 ÷ sisa bulan masa termasuk bulan itu) + (1 − porsi garis lurus) × yang lebih kecil antara 1 dan (lalu lintas bulan itu ÷ sisa lalu lintas). Bagian garis lurus nol bila sisa bulan **kosong**; bagian lalu lintas nol bila sisa lalu lintas **kosong**.
3. Saldo hak akhir = saldo bulan lalu + penambahan − amortisasi.

Isi di paket ini:
- Hak frekuensi: porsi garis lurus **ditetapkan lapis khusus** = 1, dan sisa bulan diisi lewat sisa masa hak frekuensi (berkurang satu tiap bulan). Jadi amortisasi = (saldo bulan lalu + penambahan bulan itu) ÷ sisa masa hak bulan itu. Penambahan Januari ikut diamortisasi sejak Januari.
- Pungutan regulator: tidak punya saldo hak dan sisa bulan kosong, jadi amortisasinya nol.
- "Lalu lintas bulan itu" = jumlah unit terjual semua tipe × porsi pendapatan yang dikaitkan ke perjanjian itu (K-25b). Angka ini memo, karena bagian lalu lintas nol di semua perjanjian (sisa lalu lintas kosong).

Penyajian:
- Amortisasi hak masuk beban pokok E5 (K-37) dan penyusutan total (K-101).
- Saldo hak adalah **aset tetap engine** di jumlah aset (K-102), bukan aset modal kerja dan bukan register aset lapis umum.
- Penambahan hak adalah **belanja aset tetap engine** di arus kas investasi (K-103), walaupun kewajibannya belum dibayar. Lawannya, kenaikan liabilitas konsesi (K-25a), menambah arus kas operasi. Penambahan hak tidak dikenai PPN masukan.
- Model akuntansi konsesi (teks `ASET_TAKBERWUJUD`) hanya dipakai cek memo.

Input: L3.OPS76.MODE_KONSESI_E5 (mengisi L2.E5.MODE_KONSESI), L3.OPS76.KEWAJIBAN_KONSESI_E5 (mengisi L2.E5.KEWAJIBAN_KONSESI), L3.OPS76.SISA_MASA_HAK (mengisi L2.E5.SISA_BULAN untuk hak frekuensi), L3.OPS76.SISA_BULAN_E5 (mengisi L2.E5.SISA_BULAN untuk perjanjian lain; kosong). Jangan mengisi L2.E5.MODE_KONSESI, L2.E5.KEWAJIBAN_KONSESI, L2.E5.SISA_BULAN, L2.E5.PORSI_GARIS_LURUS, dan L2.E5.PORSI_LALIN. Bila sisa masa hak dan sisa bulan lapis khusus sama-sama diisi untuk hak frekuensi, sisa masa hak yang dipakai.
Saldo awal: L2.E5.SALDO_HAK per perjanjian.

**K-25a Liabilitas konsesi dan akresi.** Per perjanjian:
- Akresi = saldo liabilitas konsesi akhir **bulan lalu** × tingkat akresi tahunan ÷ 12. Kewajiban yang diakui bulan itu belum berakresi pada bulan itu.
- Saldo liabilitas akhir = saldo bulan lalu + kewajiban baru (K-25 butir 1) + akresi − pembayaran tetap bulan itu.

Akresi adalah **beban keuangan** (K-100: beban keuangan bersih), bukan beban pokok. Pembayaran tetap dibayar tunai bulan itu, tanpa PPN. Liabilitas konsesi adalah liabilitas operasi lain engine (K-96), sehingga kewajiban baru menambah dan pembayaran mengurangi arus kas operasi lewat perubahan liabilitas modal kerja (K-103). Di masukan ini liabilitas pembuka nol, kewajiban diakui Januari, dan pembayaran Maret tidak sama dengan saldo Maret sebelum bayar (selisihnya akresi Februari dan Maret yang tetap terutang).
Input: L3.OPS76.TARIF_AKRESI_LIAB_E5 (mengisi L2.E5.TARIF_AKRESI_LIAB), L3.OPS76.BAYAR_KONSESI_E5 (mengisi L2.E5.BAYAR_KONSESI). Jangan mengisi L2.E5.TARIF_AKRESI_LIAB dan L2.E5.BAYAR_KONSESI.
Saldo awal: L2.E5.SALDO_LIAB_KONS per perjanjian.

**K-25b Pungutan regulator atas pendapatan grosir (bagi hasil).** Per perjanjian:
- Bagi hasil = jumlah pendapatan neto E5 **semua kanal** (K-16, sebelum eliminasi internal dan sesudah amortisasi insentif) × porsi pendapatan yang dikaitkan ke perjanjian itu × persen bagi hasil. Porsi pendapatan yang dikaitkan **ditetapkan lapis khusus** = 1 untuk kedua perjanjian. Dasarnya mencakup jalur sewa dan slot menara, termasuk bagian jalur sewa yang dipakai sendiri oleh jaringan ritel (K-242).
- Setoran bulan itu = saldo utang bagi hasil akhir **bulan lalu** (seluruhnya disetor bulan berikutnya).
- Saldo utang bagi hasil akhir = saldo bulan lalu + bagi hasil − setoran, jadi sama dengan bagi hasil bulan itu.

Bagi hasil masuk beban pokok E5 (K-37). Ia tidak masuk dasar PPN masukan, utang lain-lain, atau akrual. Utang bagi hasil adalah liabilitas operasi lain engine (K-96). Di masukan ini persen hanya diisi untuk pungutan regulator; hak frekuensi tanpa persen, jadi bagi hasilnya nol. Pungutan ini **berbeda** dari pungutan regulator E10 (K-224) dan dari pungutan atas nama pihak ketiga (K-17d).
Input: L3.OPS76.PCT_BAGI_E5 (mengisi L2.E5.PCT_BAGI; jangan mengisi L2.E5.PCT_BAGI).
Saldo awal: L2.E5.SALDO_UTANG_BAGI per perjanjian.

**K-25c Bagian blok konsesi yang tidak hidup.** Bernilai nol karena isiannya kosong:
- pendapatan dan beban konstruksi, utang kontraktor, dan porsi yang dijamin pemberi konsesi;
- bunga pinjaman dikapitalisasi ke hak (tingkat kapitalisasi kosong);
- piutang konsesi (model aset keuangan), bunga efektif, dan pembayaran ketersediaan;
- provisi pemeliharaan besar dan akresinya;
- kompensasi dan subsidi, denda pelayanan, dan biaya layanan pembayaran;
- amortisasi menurut lalu lintas (sisa lalu lintas kosong).

Aturan dua pos di atas, untuk kelengkapan (nol di masukan ini):
- saldo utang kontraktor akhir bulan = yang lebih kecil antara (a) saldo akhir bulan lalu + biaya konstruksi bulan itu termasuk PPN, dan (b) biaya konstruksi bulan itu termasuk PPN × hari bayar kontraktor ÷ hari kalender. "Termasuk PPN" berarti × (1 + tarif PPN × porsi PPN masukan);
- bunga pinjaman yang dikapitalisasi mengurangi beban keuangan dan menambah hak; di TB pengurangnya dicatat di akun `KAPITALISASI_BUNGA` (bagian O.3).

Input (semuanya kosong): L2.E5.PORSI_DIJAMIN, L2.E5.BIAYA_KONSTRUKSI, L2.E5.MARGIN_KONSTRUKSI, L2.E5.PORSI_KANAL_KONSTR, L2.E5.HARI_BAYAR_KONTRAKTOR, L2.E5.TARIF_KAPITAL, L2.E5.SISA_LALIN, L2.E5.TARIF_EFEKTIF, L2.E5.TERIMA_KETERSEDIAAN, L2.E5.ESTIMASI_PEML, L2.E5.SIKLUS_BULAN, L2.E5.DISKONTO_PROVISI, L2.E5.PAKAI_PROVISI, L2.E5.KLAIM_KOMPENSASI, L2.E5.PORSI_KANAL_KOMP, L2.E5.TERIMA_KOMPENSASI, L2.E5.HARI_PELANGGARAN, L2.E5.DENDA_HARI, L2.E5.PCT_BIAYA_BAYAR.
Saldo awal: L2.E5.UTANG_KONTRAKTOR, L2.E5.SALDO_PIUT_KONS, L2.E5.SALDO_PROVISI, L2.E5.SALDO_PIUT_KOMP (nol atau tidak diisi).

### C.2 Engine pelanggan (E10)

**K-220 Saldo prabayar (pendapatan diterima di muka).** Per paket dan kanal, dihitung berurutan:
1. Pendapatan diakui dari saldo prabayar = pendapatan berulang (K-216) × porsi prabayar (K-210).
2. Pendapatan saldo prabayar kedaluwarsa = saldo prabayar akhir bulan lalu × porsi kedaluwarsa. Pendapatan ini masuk pendapatan kotor (K-216).
3. Saldo prabayar yang dijaga (target) = butir 1 × hari cakupan saldo prabayar ÷ hari kalender.
4. Kas diterima di muka = target − saldo prabayar akhir bulan lalu + butir 1 + butir 2. Bila hasilnya negatif, kas diterima nol.
5. Saldo prabayar akhir = saldo bulan lalu + kas diterima − butir 1 − butir 2. Bila kas diterima tidak terpotong batas nol, saldo akhir sama dengan target butir 3.

Saldo prabayar adalah liabilitas operasi lain engine (K-96). Kas diterima di muka adalah dasar PPN keluaran (K-222), tetapi tidak menimbulkan piutang. Di masukan ini porsi kedaluwarsa hanya diisi untuk paket seluler prabayar (pulsa kedaluwarsa); paket fixed broadband punya saldo prabayar tanpa kedaluwarsa.
Input: L3.OPS76.HARI_MUKA_E10 (mengisi L2.E10.HARI_MUKA), L3.OPS76.PORSI_KEDALUWARSA_E10 (mengisi L2.E10.PORSI_KEDALUWARSA). Jangan mengisi L2.E10.HARI_MUKA dan L2.E10.PORSI_KEDALUWARSA.
Saldo awal: L2.E10.SALDO_MUKA per paket dan kanal.

**K-221 Pendapatan pascabayar dan pendapatan belum ditagih.** Per paket dan kanal:
- Pendapatan pascabayar = pendapatan berulang × (1 − porsi prabayar) + kompensasi tarif (K-215a).
- Saldo pendapatan belum ditagih = pendapatan pascabayar bulan itu × hari pemakaian belum ditagih ÷ hari kalender. Dihitung ulang setiap bulan. Paket tanpa hari belum ditagih bersaldo nol.

Saldo ini adalah aset operasi lain engine (aset kontrak, K-95).
Input: L3.OPS76.HARI_BELUM_TAGIH_E10 (mengisi L2.E10.HARI_BELUM_TAGIH; jangan mengisi L2.E10.HARI_BELUM_TAGIH).
Saldo awal: L2.E10.ASET_BELUM_TAGIH per paket dan kanal.

**K-222 Tagihan terbit, dasar piutang, dan dasar PPN E10.** Per paket dan kanal, tagihan terbit dihitung sebagai:
- pendapatan neto (K-216)
- − pendapatan diakui dari saldo prabayar (K-220 butir 1)
- − pendapatan kedaluwarsa (K-220 butir 2)
- − kenaikan saldo pendapatan belum ditagih (K-221: saldo akhir − saldo akhir bulan lalu)
- \+ kenaikan saldo aktivasi ditangguhkan (K-215)
- − kenaikan aset kontrak bundel (K-215).

Penurunan saldo masuk dengan tanda sebaliknya. Hasilnya sama dengan: pendapatan berulang × (1 − porsi prabayar) + kompensasi tarif − kenaikan saldo pendapatan belum ditagih + aktivasi ditagih + perangkat ditagih (K-215). Jadi pendapatan perangkat hasil alokasi dan pendapatan aktivasi yang diakui tidak ditagih langsung; yang ditagih adalah harga perangkat dan biaya aktivasi. Untuk paket seluler prabayar tagihan terbit nol.

Per kanal E10:
- Dasar piutang = jumlah tagihan terbit atas paket × (1 − porsi penjualan internal E10 kanal itu).
- Dasar PPN keluaran = jumlah atas paket dari (tagihan terbit + kas diterima di muka, K-220 butir 4) × (1 − porsi penjualan internal E10 kanal itu).

Pendapatan kedaluwarsa tidak dikenai PPN lagi, karena kas prabayar sudah dikenai PPN saat diterima.

**K-223 Biaya memperoleh kontrak dan komisi perpanjangan.** Per paket dan kanal:
- Komisi dikapitalisasi = pelanggan baru setelah skenario (K-211) × komisi inkremental per pelanggan baru. Dibayar tunai bulan itu, tanpa PPN, dan tidak lewat laba rugi.
- Amortisasi = saldo aset biaya memperoleh kontrak akhir bulan lalu ÷ umur pelanggan rata-rata paket itu (bulan). Komisi yang dikapitalisasi bulan itu baru diamortisasi mulai bulan berikutnya.
- Saldo aset akhir = saldo bulan lalu + komisi dikapitalisasi − amortisasi. Saldo ini adalah aset operasi lain engine (K-95).
- Komisi perpanjangan = pelanggan akhir **bulan lalu** × porsi pelanggan memasuki perpanjangan × komisi perpanjangan per pelanggan. Dibebankan langsung.

Amortisasi dan komisi perpanjangan masuk beban penjualan (K-44). Komisi perpanjangan masuk dasar PPN masukan dan utang lain-lain (K-81, K-92), sedangkan amortisasi tidak. Keduanya tidak masuk akrual. Umur pelanggan juga dipakai realisasi bundel dan pendapatan aktivasi (K-215). Di masukan ini komisi perpanjangan hanya diisi untuk paket seluler pascabayar.
Input: L3.OPS76.KOMISI_UNIT_E10 (mengisi L2.E10.KOMISI_UNIT), L3.OPS76.UMUR_PELANGGAN_E10 (mengisi L2.E10.UMUR_PELANGGAN), L2.E10.PORSI_PERPANJANG, L2.E10.KOMISI_PERP_UNIT. Jangan mengisi L2.E10.KOMISI_UNIT dan L2.E10.UMUR_PELANGGAN.
Saldo awal: L2.E10.ASET_KOMISI per paket dan kanal.

**K-224 Pungutan regulator E10.**
- Pungutan per paket dan kanal = pendapatan kotor (K-216) × persen pungutan kanal itu. Pungutan masuk beban pokok paket (K-237).
- Saldo utang pungutan = jumlah pungutan semua paket dan kanal bulan itu × hari belum disetor ÷ hari kalender. Dihitung ulang setiap bulan; saldo pembuka hanya dipakai sebagai saldo bulan lalu untuk arus kas.

Saldo utang pungutan adalah liabilitas operasi lain engine (K-96). Pungutan tidak masuk dasar PPN masukan, utang lain-lain, atau akrual. Di masukan ini persen pungutan diisi untuk keempat kanal E10.
Input: L3.OPS76.PUNGUTAN_PCT_E10 (mengisi L2.E10.PUNGUTAN_PCT), L3.OPS76.HARI_BAYAR_PUNGUTAN_E10 (mengisi L2.E10.HARI_BAYAR_PUNGUTAN). Jangan mengisi kedua baris L2 itu.
Saldo awal: L2.E10.SALDO_PUNGUTAN.

---

## D. Persediaan, aset engine, dan biaya langsung

### D.1 Engine grosir dan menara (E5)

**K-24 Pemakaian bahan (suku cadang situs).** Pemakaian per bahan (satuan) = jumlah atas tipe dari (unit-bulan **terjual** tipe × pemakaian bahan per unit-bulan) + jumlah atas lini dari (volume layanan × pemakaian per satuan layanan; nol). Satu-satunya bahan adalah `suku cadang situs`, dipakai kedua tipe.
Input: L3.OPS76.RESEP_UNIT_E5 (mengisi L2.E5.RESEP_UNIT; jangan mengisi L2.E5.RESEP_UNIT), L2.E5.RESEP_LAYANAN (kosong).

**K-26 Pembelian bahan.**
- Harga beli = (harga rupiah + harga USD × kurs bulan itu) × (1 + skenario bahan). Tidak diindeks.
- Target stok akhir = pemakaian **bulan berikut** (K-03) × hari stok ÷ hari kalender bulan itu.
- Pembelian (satuan) = pemakaian + target − stok akhir bulan lalu; bila negatif, nol.
- Nilai pembelian = pembelian satuan × harga beli.
- Stok akhir (satuan) = stok bulan lalu + pembelian − pemakaian.

Nilai pembelian adalah "pembelian engine" untuk PPN masukan dan utang usaha bahan (K-81, K-91).
Input: L3.OPS76.HARGA_LOKAL_E5 (mengisi L2.E5.HARGA_LOKAL), L3.OPS76.HARGA_USD_E5 (mengisi L2.E5.HARGA_USD), L3.OPS76.DIO_BAHAN_E5 (mengisi L2.E5.DIO_BAHAN). Jangan mengisi ketiga baris L2 itu.
Saldo awal: L2.E5.STOK_UNIT, L2.E5.SALDO_BAHAN per bahan.

**K-27 Harga rata-rata bahan.** Harga rata-rata tertimbang bulan itu = (saldo Rp bulan lalu + nilai pembelian) ÷ (stok satuan bulan lalu + pembelian satuan). Bila penyebutnya nol, harga rata-rata **nol** (pembagi dijaga). Biaya bahan per tipe = pemakaian tipe itu × harga rata-rata. Saldo bahan akhir (Rp) = saldo bulan lalu + nilai pembelian − pemakaian satuan × harga rata-rata. Saldo ini adalah persediaan (K-94).

**K-28 Energi langsung.** Dibebankan langsung sebagai biaya variabel, tidak lewat pool. Per tipe = jumlah atas jenis energi dari (jumlah terjual tipe × pemakaian energi per unit-bulan × harga energi) × indeks inflasi × (1 + skenario energi). Jalur per satuan layanan nol. Jenis energi: `listrik situs menara` (kedua tipe) dan `bahan bakar genset` (hanya slot menara).

Energi langsung masuk beban pokok tipe (K-34) dan overhead tunai E5: akrual (K-66), dasar PPN masukan (K-81), dan utang lain-lain (K-92).
Input: L3.OPS76.ENERGI_UNIT_E5 (mengisi L2.E5.ENERGI_UNIT), L3.OPS76.HARGA_ENERGI_E5 (mengisi L2.E5.HARGA_ENERGI), L2.E5.ENERGI_UNIT_Q (kosong). Jangan mengisi L2.E5.ENERGI_UNIT dan L2.E5.HARGA_ENERGI.

**K-28a Pustaka konten (tidak hidup).** Satu-satunya anggota judul adalah `judul tidak dipakai` dan semua isiannya kosong, jadi kapitalisasi, amortisasi, penurunan nilai, dan saldo konten nol. Aturannya (untuk kelengkapan): amortisasi = (saldo bulan lalu + kapitalisasi) × yang lebih kecil antara 1 dan (penayangan ÷ sisa penayangan), nol bila sisa penayangan kosong; penurunan nilai hanya pada bulan nilai terpulihkan diisi.
Input: L2.E5.KAP_KONTEN, L2.E5.TAYANG, L2.E5.SISA_TAYANG, L2.E5.NILAI_PULIH (kosong).

### D.2 Engine pelanggan (E10)

**K-228 Perangkat pelanggan.** Per jenis perangkat `v` (`perangkat genggam bundel`, `modem dan router pelanggan`):
1. Kebutuhan perangkat = jumlah atas paket dari (pelanggan baru setelah skenario semua kanal paket itu × perangkat per pelanggan baru).
2. Perangkat dijual lewat bundel = kebutuhan × porsi dijual. Perangkat dipasang dan tetap dimiliki penyedia = kebutuhan × (1 − porsi dijual).
3. Harga beli setelah kurs dan skenario = (harga rupiah + harga USD × kurs bulan itu) × (1 + skenario bahan). Tidak diindeks.
4. Target stok akhir = perangkat dijual **bulan berikut** × hari stok ÷ hari kalender bulan itu. Untuk Maret dipakai perangkat dijual Maret (K-03).
5. Pembelian unit = perangkat dijual + target − stok akhir bulan lalu. Bila hasilnya negatif, pembelian nol. Nilai pembelian = pembelian unit × harga beli.
6. Harga rata-rata tertimbang = (saldo Rp akhir bulan lalu + nilai pembelian) ÷ (stok akhir bulan lalu + pembelian unit). Bila penyebutnya nol, harga rata-rata nol.
7. Beban pokok perangkat bundel = perangkat dijual × harga rata-rata.
8. Stok akhir = stok bulan lalu + pembelian − dijual. Saldo Rp akhir = saldo bulan lalu + nilai pembelian − beban pokok perangkat.

Perangkat dipasang (di masukan ini hanya modem):
- Pengadaan perangkat dipasang = perangkat dipasang × biaya perolehan per unit × (1 + skenario bahan). Ini aset tetap engine yang dibayar tunai bulan itu, keluar di arus kas investasi (K-103), dan masuk dasar PPN masukan engine (K-81) tanpa utang. Perangkat dipasang **tidak** dibeli lewat persediaan (butir 5 hanya untuk perangkat dijual).
- Penyusutan perangkat dipasang = nilai buku akhir **bulan lalu** ÷ sisa umur rata-rata (bulan). Pengadaan bulan itu baru disusutkan mulai bulan berikutnya. Sisa umur tidak nol di masukan ini (bagian P).
- Nilai buku akhir = nilai buku bulan lalu + pengadaan − penyusutan.

Penyajian:
- Saldo Rp perangkat adalah persediaan (K-94). Nilai pembelian adalah "pembelian engine" untuk PPN masukan dan utang usaha bahan (K-81, K-91).
- Beban pokok perangkat dan penyusutan perangkat dipasang masuk beban pokok E10 (K-237). Penyusutan perangkat juga masuk penyusutan total (K-101).
- Nilai buku perangkat dipasang adalah aset tetap engine (K-102).

Input: L3.OPS76.HARGA_LOKAL_E10 (mengisi L2.E10.HARGA_LOKAL), L3.OPS76.HARGA_USD_E10 (mengisi L2.E10.HARGA_USD), L3.OPS76.DIO_PERANGKAT_E10 (mengisi L2.E10.DIO_PERANGKAT), L3.OPS76.HARGA_PASANG_E10 (mengisi L2.E10.HARGA_PASANG), L3.OPS76.UMUR_PERANGKAT_E10 (mengisi L2.E10.UMUR_PERANGKAT). Jangan mengisi kelima baris L2 itu. Perangkat per pelanggan baru dan porsi dijual: K-215.
Saldo awal: L2.E10.STOK_UNIT, L2.E10.SALDO_PERANGKAT, L2.E10.ASET_PERANGKAT per jenis perangkat.

**K-229 Biaya per pemakaian dan dukungan pelanggan.** Per paket dan jenis biaya `y`:
- Biaya per pemakaian = pelanggan ditagih per paket (K-211 butir 5) × pemakaian per pelanggan jenis biaya itu × harga per satuan jenis itu × (1 + skenario bahan). **Tidak diindeks inflasi.** Biaya per pemakaian paket = jumlah atas jenis biaya.

Empat jenis biaya di paket ini, dengan pemakaian per pelanggan:
- `interkoneksi menit keluar` (harga per menit): untuk paket seluler prabayar dan pascabayar diisi langsung di engine (menit keluar per pelanggan); untuk mitra interkoneksi **ditetapkan lapis khusus** = menit keluar per mitra. Paket fixed broadband tanpa menit keluar.
- `hak penggunaan frekuensi` (harga per satuan lebar pita per bulan): **ditetapkan lapis khusus** = lebar pita dipakai × porsi pita paket itu ÷ pelanggan ditagih paket itu.
- `sewa situs pihak lain` (sewa per situs per bulan): **ditetapkan lapis khusus** = situs milik pihak lain yang disewa × porsi situs paket itu ÷ pelanggan ditagih paket itu.
- `listrik situs` (harga per kWh): **ditetapkan lapis khusus** = pemakaian listrik seluruh situs × porsi situs paket itu ÷ pelanggan ditagih paket itu.

Untuk tiga jenis terakhir, bila pelanggan ditagih paket nol, pemakaiannya nol. Akibatnya biaya per pemakaian paket = jumlah total × porsi paket × harga × (1 + skenario bahan), tidak bergantung pada jumlah pelanggan. Porsi yang tidak diisi berarti nol: di masukan ini porsi pita hanya untuk kedua paket seluler, dan porsi situs untuk ketiga paket ritel (tidak untuk mitra).

Biaya dukungan pelanggan = pelanggan ditagih per paket × tiket per pelanggan × biaya per tiket × indeks inflasi.

Keduanya masuk beban pokok paket (K-237) dan overhead tunai engine: akrual (K-66), dasar PPN masukan (K-81), dan utang lain-lain (K-92).
Input: L3.OPS76.MENIT_KELUAR_MITRA, L3.OPS76.LEBAR_PITA, L3.OPS76.PORSI_PITA, L3.OPS76.SITUS_DISEWA, L3.OPS76.KWH_SITUS, L3.OPS76.PORSI_SITUS, L2.E10.PAKAI_BIAYA (hanya menit keluar paket seluler; sel lain diisi lapis khusus), L3.OPS76.HARGA_BIAYA_E10 (mengisi L2.E10.HARGA_BIAYA; jangan mengisi L2.E10.HARGA_BIAYA), L2.E10.TIKET_PER_PEL, L2.E10.BIAYA_TIKET.

**K-229a Biaya pasokan dari engine lain.** Biaya pasokan = volume terdistribusi dari engine pasokan × biaya pasokan per satuan. Nilainya tidak diindeks dan tidak terkena skenario.
- Di paket ini volume terdistribusi adalah **jalur sewa yang dipakai jaringan ritel sebagai backhaul** (unit-bulan), dan biaya per satuan adalah tarif per unit-bulan.
- Biaya pasokan masuk beban pokok E10 (K-237) dan "pembelian engine" (K-81, K-91), lalu dieliminasi di lapis umum (K-242).
- Susut jaringan = volume terdistribusi − volume tertagih (K-213). Ini pos memo yang tidak bermakna di paket ini, karena kedua volume memakai satuan berbeda (bagian O).

Input: L2.E10.VOL_DISTRIBUSI, L2.E10.BIAYA_PASOKAN_UNIT.

**K-229b Tenaga teknologi: biaya per jam, kapitalisasi, dan beban riset.**
1. Biaya SDM tenaga jaringan dan layanan E10 = biaya SDM kelompok LANGSUNG seluruhnya (K-58, **termasuk** upah borongan E5, K-52) × porsi biaya bersama E10 (K-241).
2. Biaya per jam = butir 1 ÷ (jam tenaga operasi layanan + jumlah jam tenaga teknologi semua fase). Pembagi ini tidak nol di masukan ini.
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
  - Beban garansi per paket = (pendapatan lisensi + pendapatan perangkat, K-215, K-215a) × tingkat klaim garansi paket itu. Dasarnya pendapatan perangkat hasil alokasi, bukan perangkat ditagih. Beban ini masuk beban pokok paket (K-237). Di masukan ini tingkat klaim hanya diisi untuk paket seluler pascabayar.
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

### E.1 Engine grosir dan menara (E5)

**K-29 Pool overhead situs.** Sepuluh pool, dengan sifat dan basis alokasi ke tipe unit. Nama pool mengikuti anggota `g` lingkup E5 (bagian P), **berurutan**:

| No | Pool | Isi | Sifat | Basis alokasi |
|---|---|---|---|---|
| 1 | Upah tidak langsung situs | Biaya SDM kelompok TIDAK_LANGSUNG × porsi biaya bersama E5 | SEMI | jam orang |
| 2 | Gaji staf situs | Biaya SDM kelompok STAF_PABRIK × porsi biaya bersama E5 | TETAP | jam orang |
| 3 | Penyusutan menara dan serat | (Penyusutan aset tetap + penyusutan aset hak guna bertujuan PABRIK, K-62, K-64) × porsi biaya bersama E5 | TETAP | jam alat |
| 4 | Listrik situs | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | jam alat |
| 5 | Air situs | Bagian dasar: dasar × indeks inflasi | SEMI | unit terjual |
| 6 | Pemeliharaan alat situs | Bagian dasar: dasar × indeks inflasi | SEMI | jam alat |
| 7 | Pemeliharaan bangunan situs | Dasar × indeks inflasi | TETAP | luas tersedia |
| 8 | Kebersihan dan keamanan situs | Dasar × indeks inflasi | TETAP | luas tersedia |
| 9 | Mutu dan keselamatan situs | Dasar × indeks inflasi | TETAP | unit terjual |
| 10 | Asuransi situs | Dasar × indeks inflasi | TETAP | jam alat |

Basis per tipe:
- jam orang dan jam alat (K-23a);
- unit terjual tipe (K-21);
- luas tersedia tipe (K-20).

Pool 4 sampai 10 adalah **pool tunai E5**. Jumlahnya (bagian dasar ditambah bagian mengikuti kegiatan, K-29a), ditambah energi langsung (K-28), menjadi overhead tunai E5 (K-66, K-81, K-92). Porsi biaya bersama E5: K-241.
Input: L3.OPS76.POOL_LISTRIK_DASAR_E5 (mengisi L2.E5.POOL_LISTRIK_DASAR), L3.OPS76.POOL_AIR_DASAR_E5 (mengisi L2.E5.POOL_AIR_DASAR), L3.OPS76.POOL_PEML_ALAT_DASAR_E5 (mengisi L2.E5.POOL_PEML_ALAT_DASAR), L3.OPS76.POOL_PEML_BANG_DASAR_E5 (mengisi L2.E5.POOL_PEML_BANG_DASAR), L3.OPS76.POOL_KEBERSIHAN_DASAR_E5 (mengisi L2.E5.POOL_KEBERSIHAN_DASAR), L3.OPS76.POOL_MUTU_DASAR_E5 (mengisi L2.E5.POOL_MUTU_DASAR), L3.OPS76.POOL_ASURANSI_DASAR_E5 (mengisi L2.E5.POOL_ASURANSI_DASAR). Jangan mengisi ketujuh baris L2 itu.

**K-29a Bagian pool E5 yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 punya tarif per satuan basis pada harga Desember 2026. Basisnya **berbeda antarpool**:
- pool 4 (listrik situs): bagian mengikuti kegiatan = tarif per jam alat × jumlah jam alat semua tipe × indeks inflasi × (1 + skenario energi);
- pool 5 (air situs): tarif per unit terjual × jumlah unit terjual semua tipe × indeks inflasi;
- pool 6 (pemeliharaan alat situs): tarif per jam alat × jumlah jam alat semua tipe × indeks inflasi.

Ketentuannya:
- Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan, dan jumlah inilah yang dibayar (overhead tunai E5).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke tipe tanpa faktor serap: pool 4 dan 6 menurut porsi jam alat tipe, pool 5 menurut porsi unit terjual tipe. Bila jumlah basisnya nol, bagian itu nol.

Input: L2.E5.POOL_LISTRIK_TARIF, L2.E5.POOL_AIR_TARIF, L2.E5.POOL_PEML_ALAT_TARIF.

**K-30 Pemisahan variabel dan tetap E5.** Bagian variabel pool = nilai pool (pool 4 sampai 6: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap. Porsi variabel diisi per nama pool (di masukan ini untuk pool 1, 4, 5, dan 6).
Input: L3.OPS76.POOL_VAR_PCT_E5 (mengisi L2.E5.POOL_VAR_PCT; jangan mengisi L2.E5.POOL_VAR_PCT).

**K-31 Okupansi normal dan beban kapasitas menganggur E5.**
- Faktor serap = yang lebih kecil antara 1 dan (okupansi total (K-21) ÷ okupansi normal).
- Bagian tetap yang diserap = bagian tetap tiap pool × faktor serap.
- Bagian tetap yang tidak terserap = jumlah bagian tetap semua pool − jumlah yang diserap. Bagian ini menjadi beban kapasitas menganggur E5 di beban pokok bulan itu, tidak dibebankan ke tipe.

Okupansi normal tidak nol di masukan ini (bagian P). Di masukan ini okupansi total di bawah normal hanya pada Februari.
Input: L3.OPS76.OKUPANSI_NORMAL_E5 (mengisi L2.E5.OKUPANSI_NORMAL; jangan mengisi L2.E5.OKUPANSI_NORMAL).

**K-32 Alokasi pool E5 ke tipe unit.**
1. Kumpulkan sepuluh pool (K-29; pool 4 sampai 6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30), lalu hitung faktor serap (K-31).
3. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke tipe menurut porsi basis tipe itu terhadap jumlah basis semua tipe. Bila jumlah basis suatu pool nol, (variabel + tetap terserap) pool itu tidak dialokasikan dan ditambahkan ke beban kapasitas menganggur.
4. Tambahkan bagian mengikuti kegiatan per tipe (K-29a). Hasilnya adalah **overhead per tipe**.

Tidak ada alokasi bertahap antarpool. Bahan, energi langsung, dan upah langsung tidak masuk pool. Kontrol: jumlah overhead semua tipe + beban kapasitas menganggur = jumlah nilai sepuluh pool (bagian dasar) + bagian mengikuti kegiatan.

**K-33 Upah langsung dan upah borongan E5.**
- **Upah langsung per tipe** = biaya SDM kelompok LANGSUNG seluruhnya (K-58) × porsi biaya bersama E5, dialokasikan ke tipe menurut porsi jam orang tipe terhadap jumlah jam orang semua tipe. Upah ini tidak terkena faktor serap. Jumlah jam orang semua tipe tidak nol di masukan ini (bagian P).
- **Upah borongan** timbul menurut atribut basis upah tipe:
  - tipe berbasis `BULANAN` (jalur sewa): tidak ada upah harian; pekerjanya dibayar lewat gaji bulanan kelompok LANGSUNG;
  - tipe berbasis `BORONG` (slot menara): unit-bulan **terjual** tipe × tarif borongan tipe itu;
  - tipe berbasis `JAM` (tidak ada di masukan ini): jam orang tipe × tarif jam harian;
  - ditambah volume layanan × tarif borongan layanan (nol).
  
  Jumlahnya × indeks upah × (1 + skenario upah) adalah **upah harian dan borongan** lapis umum (K-52).

Upah borongan **tidak** dibebankan langsung ke slot menara. Ia masuk biaya SDM kelompok LANGSUNG (K-58) dan karena itu ikut dibagi ke kedua engine menurut porsi biaya bersama (K-241): bagian E5 masuk upah langsung per tipe di atas (menurut jam orang, jadi sebagian juga jatuh ke jalur sewa), bagian E10 masuk pool 1 E10 (K-229b). Tarif borongan tidak diindeks inflasi (hanya indeks upah).
Input: L3.OPS76.BASIS_UPAH_E5 (mengisi L2.E5.BASIS_UPAH), L3.OPS76.TARIF_BORONG_E5 (mengisi L2.E5.TARIF_BORONG), L2.E5.TARIF_BORONG_Q (kosong). Jangan mengisi L2.E5.BASIS_UPAH dan L2.E5.TARIF_BORONG. Basis upah juga ditulis sebagai atribut anggota tipe (bagian P), dengan isi yang sama.

**K-34 Beban pokok per tipe dan per layanan.**
- Per tipe = biaya bahan tipe (K-27) + upah langsung tipe (K-33) + energi langsung tipe (K-28) + overhead tipe (K-32).
- Per lini layanan = biaya bahan layanan + energi langsung layanan (keduanya nol).

Tidak ada barang dalam proses atau barang jadi: seluruh biaya operasi bulan itu menjadi beban pokok bulan itu.

**K-36 Varians biaya operasi E5.** Varians hanya dihitung di bulan berstatus AKTUAL. Di bulan BP nilainya nol.
Input: L2.E5.BIAYA_OPS_GL, L2.E5.PAKAI_GL, L2.E5.PDPT_GL (pembanding aktual; kosong).

**K-37 Beban pokok E5.** Beban pokok E5 = jumlah beban pokok semua tipe (K-34)
- \+ jumlah beban pokok semua lini layanan (nol)
- \+ beban kapasitas menganggur E5 (K-31)
- \+ varians (nol)
- \+ amortisasi hak frekuensi (K-25)
- \+ pungutan regulator atas pendapatan grosir (K-25b)
- \+ pos blok konsesi dan konten yang tidak hidup (nol, K-25c, K-28a).

Akresi liabilitas konsesi **tidak** masuk beban pokok (K-25a). Insentif dan selisih sewa garis lurus bukan beban pokok (K-17a, K-17b). Beban pokok di laporan dibentuk di K-242.

**K-38 Padanan istilah lapis umum untuk E5.** Di bagian F sampai N:
- "overhead tunai E5" berarti pool 4 sampai 10 di K-29 termasuk bagian mengikuti kegiatan (K-29a), ditambah energi langsung (K-28);
- "pembelian bahan E5" berarti nilai pembelian suku cadang K-26;
- kelompok STAF_PABRIK dan tujuan PABRIK berarti staf dan aset jaringan yang dipakai bersama kedua engine (K-241).

### E.2 Engine pelanggan (E10)

**K-230 Kapasitas segmen dan utilisasi penentu.** Per segmen kapasitas `w`:
- Beban segmen = jumlah atas paket dari (pelanggan ditagih per paket × beban kapasitas per pelanggan paket × porsi beban paket di segmen itu).
- Utilisasi segmen = beban segmen ÷ kapasitas segmen bulan itu. Bila kapasitas kosong, utilisasi nol.
- Utilisasi penentu = utilisasi segmen **tertinggi**. Segmen penentu adalah segmen dengan utilisasi itu (memo).
- Cek kapasitas (memo) = kapasitas − beban, bila negatif.

Di masukan ini ada dua segmen: `jaringan akses seluler` (paket seluler prabayar, pascabayar, dan mitra interkoneksi; beban kapasitas mitra kosong, jadi nol) dan `jaringan akses tetap` (paket fixed broadband). Kapasitas akses tetap dinaikkan pada Maret, sehingga segmen penentu bisa berganti antarbulan; utilisasi penentu selalu yang tertinggi pada bulan itu.
Input: L3.OPS76.MUATAN_PEL_E10 (mengisi L2.E10.MUATAN_PEL), L3.OPS76.PORSI_SEGMEN_E10 (mengisi L2.E10.PORSI_SEGMEN), L3.OPS76.KAP_JARINGAN_E10 (mengisi L2.E10.KAP_JARINGAN). Jangan mengisi ketiga baris L2 itu.

**K-231 Pool biaya layanan E10.** Delapan pool, dengan sifat dan basis alokasi ke paket. Nama pool mengikuti anggota `g` lingkup E10 (bagian P), **berurutan**:

| No | Pool | Isi | Sifat | Basis alokasi |
|---|---|---|---|---|
| 1 | Biaya SDM operasi jaringan | Biaya SDM operasi layanan (K-229b butir 6) | SEMI | jam tenaga layanan |
| 2 | Upah tidak langsung jaringan | Biaya SDM kelompok TIDAK_LANGSUNG × porsi biaya bersama E10 | SEMI | jam tenaga layanan |
| 3 | Gaji staf jaringan | Biaya SDM kelompok STAF_PABRIK × porsi biaya bersama E10 | TETAP | jam tenaga layanan |
| 4 | Penyusutan fasilitas jaringan | (Penyusutan aset tetap + penyusutan aset hak guna bertujuan PABRIK) × porsi biaya bersama E10 | TETAP | jam server |
| 5 | Pusat data dan kolokasi | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | jam server |
| 6 | Keamanan jaringan | Dasar × indeks inflasi | TETAP | jam tenaga layanan |
| 7 | Pemeliharaan jaringan dan platform | Bagian dasar: dasar × indeks inflasi | SEMI | pelanggan ditagih |
| 8 | Asuransi jaringan | Dasar × indeks inflasi | TETAP | jam server |

Basis per paket:
- jam tenaga layanan per paket (diisi);
- jam server per paket (diisi);
- pelanggan ditagih per paket (K-211 butir 5; mitra interkoneksi dihitung sebagai pelanggan).

Luas fasilitas per paket diisi tetapi tidak dipakai pool mana pun. Pool 5 sampai 8 adalah **pool tunai E10**. Jumlahnya (bagian dasar ditambah bagian mengikuti kegiatan, K-232), ditambah biaya per pemakaian dan biaya dukungan (K-229), menjadi overhead tunai E10 (K-66, K-81, K-92).
Input: L3.OPS76.POOL_PUSAT_DATA_DASAR_E10 (mengisi L2.E10.POOL_PUSAT_DATA_DASAR), L3.OPS76.POOL_KEAMANAN_DASAR_E10 (mengisi L2.E10.POOL_KEAMANAN_DASAR), L3.OPS76.POOL_PEML_PLATFORM_DASAR_E10 (mengisi L2.E10.POOL_PEML_PLATFORM_DASAR), L3.OPS76.POOL_ASURANSI_DASAR_E10 (mengisi L2.E10.POOL_ASURANSI_DASAR), L3.OPS76.JAM_ORANG_PLAN_E10 (mengisi L2.E10.JAM_ORANG_PLAN), L3.OPS76.JAM_MESIN_PLAN_E10 (mengisi L2.E10.JAM_MESIN_PLAN), L3.OPS76.LUAS_PLAN_E10 (mengisi L2.E10.LUAS_PLAN). Jangan mengisi ketujuh baris L2 itu. Porsi biaya bersama E10: K-241.

**K-232 Bagian pool E10 yang mengikuti kegiatan (tarif pool).** Pool 5 dan 7 punya tarif pada harga Desember 2026:
- pool 5 (pusat data dan kolokasi), bagian mengikuti kegiatan = tarif per jam server × jumlah jam server semua paket × indeks inflasi × (1 + skenario energi);
- pool 7 (pemeliharaan jaringan dan platform), bagian mengikuti kegiatan = tarif per pelanggan × jumlah pelanggan ditagih semua paket × indeks inflasi.

Ketentuannya:
- Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan, dan jumlah inilah yang dibayar.
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap, faktor serap, dan alokasi (K-233 sampai K-235).
- Bagian mengikuti kegiatan dibebankan **langsung** ke paket tanpa faktor serap: pool 5 menurut porsi jam server paket, pool 7 menurut porsi pelanggan ditagih paket. Bila jumlah basisnya nol, bagian itu nol.

Input: L2.E10.POOL_PUSAT_DATA_TARIF, L2.E10.POOL_PEML_PLATFORM_TARIF.

**K-233 Pemisahan variabel dan tetap E10.** Bagian variabel pool = nilai pool (pool 5 dan 7: bagian dasar saja) × porsi variabel pool itu, dan sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap, **termasuk pool 1** (biaya SDM operasi jaringan) di masukan ini walaupun sifatnya SEMI. Di masukan ini porsi variabel diisi untuk pool 2, 5, dan 7.
Input: L3.OPS76.POOL_VAR_PCT_E10 (mengisi L2.E10.POOL_VAR_PCT; jangan mengisi L2.E10.POOL_VAR_PCT).

**K-234 Faktor serap dan beban kapasitas menganggur E10.**
- Faktor serap = yang lebih kecil antara 1 dan (utilisasi penentu (K-230) ÷ utilisasi kapasitas normal).
- Bagian tetap yang diserap = bagian tetap tiap pool × faktor serap.
- Bagian tetap yang tidak terserap (jumlah bagian tetap − jumlah yang diserap) menjadi beban kapasitas menganggur E10 di beban pokok bulan itu, tidak dibebankan ke paket.

Faktor serap E10 berbeda dari faktor serap E5. Dasarnya utilisasi kapasitas segmen (pelanggan × beban kapasitas), bukan okupansi unit grosir.
Input: L3.OPS76.KAP_NORMAL_E10 (mengisi L2.E10.KAP_NORMAL; jangan mengisi L2.E10.KAP_NORMAL; tidak nol di masukan ini).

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

**K-240 Lingkup kanal.** Lapis umum memakai keenam kanal, dengan urutan `penjualan prabayar lewat distributor`, `langganan pascabayar`, `layanan fixed broadband`, `interkoneksi dan roaming`, `grosir dan korporasi kapasitas`, `penyewa menara dan serat`. Kanal-kanal ini menjadi dasar piutang, cadangan kerugian, DSO, porsi kena PPN, komisi lapis umum, pengiriman, listing, dan uang muka pelanggan lapis umum.
- Keenam kanal terdaftar juga di kedua engine, tetapi isian engine membuat E10 hanya berpendapatan di empat kanal pertama, dan E5 hanya di kanal grosir dan penyewa menara.
- Angka per kanal yang dibaca lapis umum (pendapatan neto, dasar piutang, dasar PPN, unit terjual untuk pengiriman) = angka E5 kanal itu + angka E10 kanal itu.
- "Unit terjual" per kanal untuk pengiriman: unit-bulan terjual E5 (K-21) atau pelanggan ditagih E10 (K-211 butir 4).
- Cek kepemilikan kanal (pendapatan E10 di kanal E5 dan sebaliknya) adalah memo dan bernilai nol di masukan ini.

**K-241 Biaya bersama lapis umum.** Biaya berikut dibagi ke kedua engine dengan porsi biaya bersama E5 dan porsi biaya bersama E10 (jumlahnya harus 1):
- biaya SDM kelompok LANGSUNG (termasuk upah borongan E5, K-52), TIDAK_LANGSUNG, dan STAF_PABRIK (K-58);
- penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64).

Bagian masing-masing engine:
- E5: LANGSUNG ke upah langsung per tipe (K-33); TIDAK_LANGSUNG, STAF_PABRIK, dan penyusutan PABRIK ke pool 1, 2, dan 3 (K-29).
- E10: LANGSUNG ke tenaga teknologi (K-229b), di masukan ini seluruhnya ke pool 1; TIDAK_LANGSUNG ke pool 2; STAF_PABRIK ke pool 3; penyusutan PABRIK ke pool 4 (K-231).

Lapis umum tidak membebankan biaya bersama ini di tempat lain. Bila jumlah kedua porsi bukan 1, sebagian biaya hilang dari laba rugi atau terhitung dua kali, dan cek biaya bersama (memo) tidak nol.
Input: L3.OPS76.PORSI_BERSAMA_E5 (mengisi L2.E5.PORSI_BERSAMA), L3.OPS76.PORSI_BERSAMA_E10 (mengisi L2.E10.PORSI_BERSAMA). Jangan mengisi kedua baris L2 itu.

**K-242 Penjualan internal dan eliminasi.** Sebagian jalur sewa yang ditagih E5 di kanal grosir dan korporasi kapasitas dipakai jaringan ritel E10 sebagai backhaul.
- Penjualan internal = jumlah atas kanal dari (pendapatan neto E5 kanal itu (K-16) × porsi penjualan internal E5 kanal itu) + jumlah yang sama untuk E10 (porsi E10 kosong). Di masukan ini porsi internal hanya diisi untuk kanal grosir dan korporasi kapasitas. Karena dasarnya pendapatan neto, bagian internal ikut memuat tagihan minimum kontrak (K-22).
- Di sisi E10, pasokan itu dicatat sebagai biaya pasokan (K-229a). Di masukan ini biaya pasokan dibuat **sama persis** dengan penjualan internal setiap bulan.

Eliminasi di lapis umum (sekali):
- Pendapatan bersih = jumlah pendapatan neto semua kanal kedua engine − penjualan internal.
- Beban pokok = beban pokok E5 + beban pokok E10 − penjualan internal.
- Dasar piutang dan dasar PPN keluaran setiap kanal dikalikan (1 − porsi penjualan internal kanal itu) di engine pemiliknya (K-80, K-90, K-222).
- Pembelian engine untuk PPN masukan dan utang usaha bahan = pembelian bahan E5 (K-26) + pembelian perangkat E10 (K-228) + biaya pasokan E10 − penjualan internal (K-81, K-91).

Karena biaya pasokan sama dengan penjualan internal, pembelian engine bersih sama dengan pembelian bahan E5 + pembelian perangkat E10. Bila keduanya tidak sama, selisihnya ikut menjadi pembelian bersih (bisa negatif) yang dikenai PPN masukan dan utang usaha bahan.

Yang **tidak** dieliminasi:
- komisi lapis umum (K-41) memakai pendapatan neto kanal sebelum eliminasi;
- pungutan regulator atas pendapatan grosir (K-25b) memakai pendapatan neto E5 sebelum eliminasi;
- aset kontrak E5 (K-19a) dan pos memo lapis khusus memakai pendapatan sebelum eliminasi.

Input: L2.E5.PORSI_INTERNAL, L2.E10.PORSI_INTERNAL (E10 kosong).

**K-243 Penjumlahan ekspor kedua engine ke lapis umum.** Setiap angka yang dibaca lapis umum dari engine adalah jumlah angka E5 dan E10:

| Angka di lapis umum | E5 | E10 |
|---|---|---|
| Pendapatan neto per kanal | K-16 | K-216 |
| Dasar piutang per kanal | (pendapatan neto − pembayaran di muka diperhitungkan − selisih sewa garis lurus) × (1 − porsi internal) | tagihan terbit × (1 − porsi internal) |
| Dasar PPN keluaran per kanal | (pendapatan neto − pembayaran di muka diperhitungkan − selisih sewa garis lurus + pembayaran di muka diterima) × (1 − porsi internal) | (tagihan terbit + kas prabayar diterima) × (1 − porsi internal) |
| Unit terjual per kanal | unit-bulan terjual | pelanggan ditagih |
| Beban pokok | K-37 | K-237 |
| Beban penjualan engine (K-44) | beban penjualan khusus | amortisasi komisi + komisi perpanjangan |
| Bagian beban penjualan engine tanpa PPN dan utang | nol | amortisasi komisi |
| Overhead tunai (K-66, K-81, K-92) | pool 4–10 termasuk bagian mengikuti kegiatan + energi langsung | pool 5–8 termasuk bagian mengikuti kegiatan + biaya per pemakaian + biaya dukungan |
| Pembelian (K-81, K-91) | bahan (K-26) | pembelian perangkat + biaya pasokan |
| Dasar PPN masukan engine (tanpa utang) | perolehan properti investasi (K-17c) | pengadaan perangkat dipasang (K-228) |
| Persediaan (K-94) | saldo bahan | saldo perangkat |
| Aset operasi lain (K-95) | aset kontrak (K-19a) + insentif ditangguhkan (K-17b) + aset sewa garis lurus (K-17a) | pendapatan belum ditagih + aset kontrak bundel + aset biaya memperoleh kontrak |
| Liabilitas operasi lain (K-96) | pendapatan diterima di muka + uang jaminan + pungutan pihak ketiga + utang pungutan regulator grosir + liabilitas konsesi | saldo prabayar + aktivasi ditangguhkan + utang pungutan regulator + provisi garansi + provisi kontrak merugi |
| Aset tetap engine (K-102) | properti investasi + saldo hak frekuensi | perangkat lunak dalam pengembangan + siap pakai + nilai buku perangkat dipasang |
| Belanja aset tetap engine (K-103) | perolehan properti investasi + penambahan hak (K-25) | biaya dikapitalisasi (nol) + pengadaan perangkat dipasang |
| Penyusutan engine (K-101) | amortisasi hak frekuensi | amortisasi perangkat lunak + penyusutan perangkat dipasang |
| Beban keuangan engine (K-100) | akresi liabilitas konsesi | nol |
| Pendapatan (beban) lain-lain engine (K-100) | uang jaminan dipotong (K-19) | − beban penelitian dan pengembangan (nol) |
| Upah harian dan borongan (K-52) | upah borongan slot menara (K-33) | nol |
| Biaya bersama yang diserap (memo) | porsi E5 × biaya bersama | porsi E10 × biaya bersama |

Pos ekspor lain (pendapatan sampingan, investasi, PPh final, koreksi fiskal, bunga dikapitalisasi, kas dibatasi, pelepasan aset engine) nol di kedua engine.
