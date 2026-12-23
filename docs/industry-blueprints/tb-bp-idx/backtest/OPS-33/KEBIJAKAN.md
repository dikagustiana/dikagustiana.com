# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-33 (restoran satu outlet dengan gudang bahan, dapur sentral, dan ruang makan)

Paket: lapis 1 umum, tiga engine dalam satu entitas, dan lapis khusus OPS-33.
- **Gudang bahan (E1, perdagangan dan distribusi):** membeli, menyimpan, dan mengeluarkan tiga kelompok bahan (kg) ke dapur. Tidak menjual ke luar.
- **Dapur (E2, resep dan stasiun):** tiga kelompok menu (porsi), tiga stasiun, lima bahan resep, tiga saluran penjualan.
- **Ruang makan (E5, kapasitas per satuan waktu):** dua zona kursi yang melayani tamu dine-in (cover), dengan biaya layanan per cover.
- **Aliran antar-engine:** cover ruang makan menjadi porsi dine-in dapur; pembelian tiga bahan dapur menjadi kiriman gudang pada biaya rata-rata gudang, lalu dieliminasi; biaya SDM operasi dan penyusutan bertujuan PABRIK dibagi 10% gudang, 60% dapur, 30% ruang makan.

Pembaca: penyusun KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ada dan tidak boleh diubah; dokumen ini menjelaskan cara menghitung dari masukan itu.

Dokumen ini menjelaskan cara templat menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N adalah kebijakan lapis umum; yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, jadi jangan menyalin hitungan paket lain untuk nomor itu tanpa membaca ulang. Bagian B sampai E ditulis per engine: gudang memakai nomor K-10 sampai K-38, dapur K-110 sampai K-138, ruang makan K-210 sampai K-238, dan aliran antar-engine K-240 sampai K-248 (E.4). **Urutan hitung ada di K-248; bacalah lebih dulu**, karena volume gudang baru diketahui sesudah pembelian dapur, dan harga bahan dapur baru diketahui sesudah biaya gudang.

Istilah tetap: **bahan gudang** = produk engine gudang (`daging dan ayam beku`, `sayur dan buah segar`, `bahan kering dan bumbu`); **bahan dapur** = bahan resep engine dapur (`protein`, `sayur dan buah`, `bahan kering dan bumbu`, `susu dan minuman dasar`, `kemasan`); **porsi** = satu porsi menu; **cover** = satu tamu dine-in yang duduk; **zona** = `area duduk utama`, `teras dan area luar`.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Bahan gudang dan bahan dapur dalam satuan stoknya (kg untuk tiga bahan dari gudang; satuan beli untuk susu dan minuman dasar, dan kemasan), menu dalam porsi, ruang makan dalam cover, energi dalam satuan energinya. Kiriman gudang ke dapur memakai kg yang sama di kedua sisi, tanpa konversi. Tidak ada pembulatan di langkah mana pun: porsi, cover, kg, dan jam boleh pecahan. Hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Semua harga dan tarif adalah nilai **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03 Nilai bulan berikut di bulan terakhir.** Beberapa target stok memakai arus bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Pengecualian: batas upah BPJS yang kosong berarti tanpa batas (K-55), dan sisa masa saldo pembuka biaya dibayar di muka yang kosong berarti sama dengan masa manfaat (K-65). Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral). Isian berperiode menimpa isian `*` untuk bulan itu saja.

**K-05† Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur (di masukan 5, 4, 5, jadi 26, 24, 26). Hari kerja dipakai kapasitas gudang (K-20) dan dapur (K-120). Ruang makan **tidak** memakai hari kerja; kapasitasnya dari hari kalender dikurangi hari tutup zona (K-220). Semua saldo berbasis hari dan target stok memakai hari kalender.
Input: L1.1.HARI_LIBUR, L1.1.PERIODE.

**K-06† Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians gudang (K-36), dapur (K-136), ruang makan (K-236), dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya (inflasi 0,4%, 0,6%, 0,5%; kenaikan upah 5% di Januari). Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi indeks inflasi 1,004; 1,010024; 1,01507412 dan indeks upah 1,05 di ketiga bulan. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: beban umum dasar (K-45), promosi dasar (K-42), pool 4 sampai 10 ketiga engine (K-29, K-129, K-229), energi proses dapur (K-128), dan energi langsung ruang makan (K-228).
- Diindeks upah: gaji pokok + tunjangan (K-51), dan tarif jam harian (K-52, tidak terpakai).
- Tidak diindeks (nilai nominal bulan itu): harga menu, biaya layanan per cover, harga beli bahan gudang, harga beli bahan dapur dari luar, harga perlengkapan meja, listing, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong (di masukan ini kosong, jadi semua faktor = 1). Bila diisi, faktor (1 + persen skenario) berlaku begini:
- SKEN_VOL: permintaan cover (K-210), porsi take-away dan delivery (K-110). Porsi dine-in dan kiriman gudang mengikuti cover dan pembelian dapur yang sudah memuat skenario, jadi masing-masing dibagi faktor ini lebih dulu lalu dikalikan lagi; hasilnya tidak ganda;
- SKEN_HARGA: harga menu (K-111) dan biaya layanan per cover (K-211). Harga transfer gudang dibagi faktor ini lalu dikalikan lagi, jadi tidak berubah;
- SKEN_BAHAN: harga beli bahan gudang (K-26), bahan dapur dari luar (K-126), dan perlengkapan meja (K-226). Harga bahan dapur dari gudang tidak dikalikan dua kali (K-242);
- SKEN_ENERGI: energi proses dapur, energi langsung ruang makan, dan pool listrik ketiga engine;
- SKEN_UPAH: dasar upah bulanan (K-51).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Kurs, harga USD ketiga engine, dan semua porsi valas kosong; tidak ada selisih kurs dan tidak ada revaluasi.
Input (kosong): L1.1.KURS, L2.E1.HARGA_USD, L2.E2.HARGA_USD, L2.E5.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

## B. Volume dan pendapatan

### B.1 Engine gudang bahan (E1)

**K-10 Volume kiriman gudang.** Satu-satunya kanal gudang adalah `dapur outlet`. Per bahan gudang:
- kiriman diminta = jumlah **pembelian** (bukan pemakaian) bulan itu, dalam satuan (K-126), atas bahan dapur yang produk asalnya bahan gudang itu (peta di K-241). Pesanan dasar dibagi (1 + skenario volume); bila faktor itu nol, pesanan nol;
- kiriman terpenuhi = kiriman diminta × tingkat pemenuhan dapur (100% untuk ketiga bahan) × (1 + skenario volume).

Hasilnya, disebut **unit terjual gudang**, sama dengan pembelian dapur: daging dan ayam beku 2.882,59 / 2.549,56 / 3.068,44 kg; sayur dan buah segar 1.892,08 / 1.674,07 / 2.046,65 kg; bahan kering dan bumbu 1.375,04 / 1.194,79 / 1.396,58 kg. Pemenuhan di bawah 100% hanya mengurangi kiriman gudang; pembelian dapur tidak ikut turun.
Input: L3.OPS33.PEMENUHAN_DAPUR (mengisi L2.E1.PEMENUHAN), L2.E1.VOL_PESAN (diisi hasil hitungan; jangan diisi).

**K-10a Pendapatan internal gudang.** Pendapatan per bahan = unit terjual gudang × **biaya rata-rata per kg gudang bulan yang sama** (K-28). Tidak ada laba. Harga dasarnya dibagi (1 + skenario harga) lalu dikalikan lagi. Pendapatan kotor = pendapatan neto, karena diskon, promo, retur, dan biaya saluran gudang kosong. Seluruh pendapatan gudang adalah penjualan internal (porsi internal kanal `dapur outlet` = 1): 322.090.962; 287.837.991; 349.636.695. Dasar piutang dan dasar PPN keluaran gudang = pendapatan × (1 − 1) = nol. Eliminasinya di K-243.
Input: L3.OPS33.PORSI_TRANSFER_DAPUR (mengisi L2.E1.PORSI_INTERNAL), L2.E1.HARGA (diisi hasil hitungan; jangan diisi). Kosong: L2.E1.DISKON_PCT, L2.E1.PROMO_PCT, L2.E1.RETUR_PCT, L2.E1.LAYAK_PCT, L2.E1.KOMISI_SALURAN_PCT.

**K-17 Blok gudang yang tidak dipakai.** Semuanya netral karena kosong: jasa pendukung (dimensi lini jasa tanpa anggota); beban penjualan khusus gudang; garansi; pengiriman armada dan jasa angkut; bea, ongkos masuk, biaya masuk, dan biaya proses; susut proses; rabat, kompensasi penurunan harga, insentif, klaim barang rusak, klaim ditolak, hari tagih klaim, dan uang muka prinsipal; penyisihan penurunan nilai; pembiayaan persediaan. Beban penjualan engine gudang nol, aset dan liabilitas operasi lain gudang nol, beban keuangan gudang nol.
Input (semuanya kosong): L2.E1.VOL_JASA, L2.E1.TARIF_JASA, L2.E1.BIAYA_JASA_UNIT, L2.E1.BEBAN_JUAL_LAIN, L2.E1.GARANSI_PCT, L2.E1.UKURAN_DROP, L2.E1.PORSI_SENDIRI, L2.E1.DROP_TRIP, L2.E1.KM_TRIP, L2.E1.LITER_KM, L2.E1.HARGA_BBM, L2.E1.PERAWATAN_KM, L2.E1.TOL_TRIP, L2.E1.TARIF_ANGKUT, L2.E1.KAP_MUAT, L2.E1.BEA_PCT, L2.E1.ONGKOS_MASUK, L2.E1.BIAYA_MASUK_UNIT, L2.E1.BIAYA_PROSES_UNIT, L2.E1.SUSUT_PROSES_PCT, L2.E1.RABAT_BELI_PCT, L2.E1.PP_UNIT, L2.E1.INSENTIF_UNIT, L2.E1.KLAIM_RUSAK_PCT, L2.E1.TOLAK_PCT, L2.E1.HARI_TAGIH_KLAIM, L2.E1.UM_PRINSIPAL, L2.E1.USANG_PCT, L2.E1.NRV_POTONG_PCT, L2.E1.PORSI_DIBIAYAI, L2.E1.BUNGA_STOK_PCT.
Saldo awal (nol): L2.E1.PENYISIHAN_SALDO, L2.E1.SALDO_PEMBIAYAAN, L2.E1.PIUTANG_PRINSIPAL.

### B.2 Engine dapur (E2)

**K-110 Volume jual per menu dan saluran.** Semuanya dalam porsi, per bulan:
- `dine-in` = jumlah cover **terlayani** kedua zona (K-221) × porsi per cover menu itu (makanan utama 0,9; minuman 1,1; camilan dan dessert 0,4);
- `take-away` = transaksi take-away (2.400 / 2.100 / 2.600) × porsi per transaksi (1,2; 0,8; 0,3) × (1 + skenario volume);
- `delivery online` = transaksi delivery (3.000 / 2.700 / 3.300) × porsi per transaksi (1,5; 1; 0,4) × (1 + skenario volume).

Untuk dine-in, cover sudah memuat skenario volume; porsi dasarnya dibagi faktor itu lalu dikalikan lagi. Volume jual per menu = jumlah ketiga saluran (Januari: 17.460; 17.240; 6.400 porsi). Volume ini **sebelum** void; porsi yang di-void tetap diproduksi dan tetap memakan bahan.
Input: L3.OPS33.PORSI_PER_COVER, L3.OPS33.TRANSAKSI_TAKE_AWAY, L3.OPS33.PORSI_TX_TA, L3.OPS33.TRANSAKSI_DELIVERY, L3.OPS33.PORSI_TX_DLV. L2.E2.VOL_JUAL diisi hasil hitungan ini; jangan diisi.

**K-111 Pendapatan kotor.** Volume jual × harga menu per menu dan saluran × (1 + skenario harga). Harga: dine-in dan take-away 45.000 (makanan utama), 20.000 (minuman), 25.000 (camilan dan dessert); delivery online 50.000, 23.000, 28.000. Harga delivery adalah harga bruto di aplikasi, sebelum komisi (K-118). Tidak diindeks.
Input: L3.OPS33.HARGA_MENU (mengisi L2.E2.HARGA; jangan mengisi L2.E2.HARGA).

**K-112 Diskon dan promo.** Potongan = pendapatan kotor × persen diskon. Di masukan ini hanya delivery online, 10% untuk ketiga menu.
Input: L3.OPS33.DISKON_PROMO_PCT (mengisi L2.E2.DISKON_PCT; jangan mengisi L2.E2.DISKON_PCT).

**K-113 Void.** Void dicatat sebagai retur: (pendapatan kotor − potongan) × persen void. Di masukan ini hanya dine-in, 0,5% untuk ketiga menu. Klaim pelanggan kosong (nol).
Input: L3.OPS33.VOID_PCT (mengisi L2.E2.RETUR_PCT; jangan mengisi L2.E2.RETUR_PCT), L2.E2.KLAIM_PCT (kosong).

**K-114 Pendapatan neto dapur.** Per menu dan saluran = kotor − potongan − klaim (nol) − retur (void). Per saluran = jumlah ketiga menu. Seluruhnya penjualan ke luar; porsi internal dapur kosong. Dasar piutang dan dasar PPN keluaran dapur per saluran = pendapatan neto saluran itu. Komisi platform **tidak** mengurangi pendapatan neto.
Input (kosong): L2.E2.PORSI_INTERNAL.

**K-117 Blok dapur yang tidak dipakai.** Semuanya netral karena kosong: produk KW; liabilitas rabat dan retur, aset hak pengembalian; garansi; royalti; PPnBM; cukai, pita, pajak rokok; PPN atas harga jual eceran; cadangan penurunan nilai dan cadangan usang; kapitalisasi pengembangan dari pool SDM dapur (akun pengurang beban KAPITALISASI_BIAYA nol); penanda tidak lewat stasiun; basis pakai bahan dan stasiun titik pakai; porsi proses ulang; tarif borongan. Beban keuangan, aset tetap engine, aset dan liabilitas operasi lain dapur nol.
Input (semuanya kosong): L2.E2.GRADE2_PCT, L2.E2.NRV_GRADE2, L2.E2.HARI_LIAB_DISKON, L2.E2.HARI_LIAB_RETUR, L2.E2.HAK_KEMBALI_PCT, L2.E2.GARANSI_PCT, L2.E2.GARANSI_UNIT, L2.E2.GARANSI_PAKAI_PCT, L2.E2.ROYALTI_PCT, L2.E2.ROYALTI_MIN, L2.E2.HARI_BAYAR_ROYALTI, L2.E2.PPNBM_TARIF, L2.E2.HARI_SETOR_PPNBM, L2.E2.PUNGUT_TARIF, L2.E2.PUNGUT_PAJAK_PCT, L2.E2.PUNGUT_PORSI_KELUAR, L2.E2.PUNGUT_RUSAK_PCT, L2.E2.PUNGUT_DIO_PITA, L2.E2.PUNGUT_TUNDA_PCT, L2.E2.PUNGUT_HARI_TUNDA, L2.E2.PUNGUT_JAMINAN_PCT, L2.E2.PUNGUT_REFUND_PCT, L2.E2.PPN_HT_HJE, L2.E2.PPN_HT_TARIF, L2.E2.CAD_NRV_UNIT, L2.E2.USANG_BAHAN_PCT, L2.E2.USANG_JADI_PCT, L2.E2.PORSI_KAPITAL, L2.E2.MASA_AMORT_PENGEMBANGAN, L2.E2.SISA_MASA_PENGEMBANGAN_AWAL, L2.E2.TIDAK_LEWAT, L2.E2.BASIS_PAKAI, L2.E2.STASIUN_PROSES, L2.E2.REWORK_PCT, L2.E2.TARIF_BORONG, L2.E2.TARIF_BORONG_PRODUK.

**K-118 Komisi platform delivery (beban penjualan engine dapur).** Komisi = pendapatan neto saluran `delivery online` ketiga menu (K-114, **sesudah** diskon promo 10%) × 20%: 58.968.000; 53.071.200; 64.864.800. Disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tidak masuk akrual (K-66). Komisi lapis umum untuk saluran itu kosong (K-41), jadi tidak ganda.
Input: L3.OPS33.KOMISI_PLATFORM_PCT (hasilnya mengisi L2.E2.BEBAN_JUAL_LAIN saluran delivery online; jangan mengisi L2.E2.BEBAN_JUAL_LAIN).

### B.3 Engine ruang makan (E5)

**K-210 Permintaan cover.** Per zona = transaksi dine-in (area duduk utama 3.600 / 3.150 / 3.900; teras 1.100 / 1.000 / 1.300) × cover per transaksi (2,5; 2) × (1 + skenario volume). Satu-satunya kanal ruang makan adalah `dine-in`.
Input: L3.OPS33.TRANSAKSI_DINE_IN, L3.OPS33.COVER_PER_TX (hasilnya mengisi L2.E5.PERMINTAAN; jangan mengisi L2.E5.PERMINTAAN).

**K-211 Pendapatan biaya layanan.** Per zona = cover terlayani (K-221) × biaya layanan per cover (area duduk utama 5.000; teras 3.000) × (1 + skenario harga). Tidak ada diskon, klaim, minimum tagihan, atau pungutan, jadi pendapatan neto = pendapatan kotor: 51.600.000; 45.375.000; 56.550.000 untuk kedua zona. Ditambahkan ke kanal `dine-in` lapis umum, sebagai dasar piutang dan PPN bersama pendapatan menu dine-in (K-240). Pendapatan menu bukan milik ruang makan.
Input: L3.OPS33.BIAYA_LAYANAN_COVER (mengisi L2.E5.TARIF; jangan mengisi L2.E5.TARIF). Kosong: L2.E5.DISKON_PCT, L2.E5.KLAIM_PCT, L2.E5.MIN_TAGIH, L2.E5.PORSI_INTERNAL.

**K-217 Blok ruang makan yang tidak dipakai.** Semuanya netral karena kosong: layanan tambahan (dimensi tanpa anggota); penerimaan di muka dan uang jaminan; pungutan; aset kontrak; sewa garis lurus; insentif kontrak; properti investasi; beban penjualan khusus; tarif borongan; seluruh blok konsesi dan konten tayang (dimensi tanpa anggota). Bila konsesi dipakai, saldo utang kontraktor = tagihan konstruksi bulan itu termasuk PPN yang dapat dikreditkan × hari bayar kontraktor ÷ hari kalender, paling banyak saldo bulan lalu + tagihan bulan itu; bunga yang dikapitalisasi ke aset konsesi masuk akun pengurang beban KAPITALISASI_BUNGA. Keduanya nol di sini.
Input (semuanya kosong): L2.E5.INTENSITAS, L2.E5.TARIF_LAYANAN, L2.E5.RESEP_LAYANAN, L2.E5.ENERGI_UNIT_Q, L2.E5.TERIMA_MUKA, L2.E5.MASA_MUKA, L2.E5.DEPOSIT_TERIMA, L2.E5.DEPOSIT_KEMBALI, L2.E5.DEPOSIT_POTONG, L2.E5.PUNGUT_PCT, L2.E5.HARI_BELUM_TAGIH, L2.E5.TARIF_SELISIH, L2.E5.INSENTIF_BAYAR, L2.E5.MASA_INSENTIF, L2.E5.CAPEX_PROPERTI, L2.E5.BEBAN_JUAL_LAIN, L2.E5.TARIF_BORONG, L2.E5.TARIF_BORONG_Q, L2.E5.MODE_KONSESI, L2.E5.PORSI_DIJAMIN, L2.E5.BIAYA_KONSTRUKSI, L2.E5.MARGIN_KONSTRUKSI, L2.E5.PORSI_KANAL_KONSTR, L2.E5.HARI_BAYAR_KONTRAKTOR, L2.E5.TARIF_KAPITAL, L2.E5.KEWAJIBAN_KONSESI, L2.E5.PORSI_LALIN, L2.E5.SISA_LALIN, L2.E5.SISA_BULAN, L2.E5.PORSI_GARIS_LURUS, L2.E5.TARIF_EFEKTIF, L2.E5.TERIMA_KETERSEDIAAN, L2.E5.PCT_BAGI, L2.E5.TARIF_AKRESI_LIAB, L2.E5.BAYAR_KONSESI, L2.E5.ESTIMASI_PEML, L2.E5.SIKLUS_BULAN, L2.E5.DISKONTO_PROVISI, L2.E5.PAKAI_PROVISI, L2.E5.KLAIM_KOMPENSASI, L2.E5.PORSI_KANAL_KOMP, L2.E5.TERIMA_KOMPENSASI, L2.E5.HARI_PELANGGARAN, L2.E5.DENDA_HARI, L2.E5.PCT_BIAYA_BAYAR, L2.E5.KAP_KONTEN, L2.E5.TAYANG, L2.E5.SISA_TAYANG, L2.E5.NILAI_PULIH.

---

## C. Kapasitas dan kegiatan

### C.1 Engine gudang bahan (E1)

**K-20 Jam tersedia dan kapasitas aktivitas.** Per aktivitas: jam tersedia = hari kerja × shift per hari × jam efektif per shift × jumlah lini × (1 − persen henti, kosong). Ketiga aktivitas 1 shift, 8 jam, 1 lini: 208, 192, 208 jam. Kapasitas unit per bulan = jam tersedia × kapasitas per jam (terima dan periksa 150; simpan dan opname 400; keluarkan ke dapur 200 kg).
Input: L2.E1.SHIFT, L2.E1.JAM_SHIFT, L2.E1.LINI, L2.E1.KAP_JAM, L2.E1.HENTI_PCT (kosong).

**K-21 Unit ditangani.** Per bahan × aktivitas = unit **dibeli** (K-25, termasuk yang ditolak saat terima) × bobot masuk + unit terjual gudang (K-10) × bobot keluar. `terima dan periksa`: bobot masuk 1. `simpan dan opname`: masuk 0,5 dan keluar 0,5. `keluarkan ke dapur`: keluar 1. Arus retur tidak ada.
Input: L2.E1.BOBOT_MASUK, L2.E1.BOBOT_KELUAR, L2.E1.BOBOT_RETUR (kosong).

**K-22 Jam alat, jam orang, dan utilisasi.**
- Jam alat dan jam orang per aktivitas = jumlah atas bahan dari unit ditangani × jam per unit. Jam per unit sama untuk ketiga bahan: jam alat 0,002 / 0,001 / 0,002 dan jam orang 0,004 / 0,002 / 0,003 (terima / simpan / keluarkan). Per bahan = jumlah yang sama atas ketiga aktivitas.
- Jam orang tersedia per aktivitas = orang per lini per shift (2 / 1 / 2) × lini × shift × jam per shift × hari kerja.
- Utilisasi aktivitas = yang **terbesar** dari: jam alat ÷ jam tersedia; jumlah unit ditangani ÷ kapasitas unit; jam orang ÷ jam orang tersedia. Utilisasi penentu = tertinggi di antara aktivitas (di masukan ini `terima dan periksa`, lewat rasio unit: sekitar 0,2038; 0,2079; 0,2053).

Input: L2.E1.JAM_MESIN_UNIT, L2.E1.JAM_ORANG_UNIT, L2.E1.ORANG_PER_LINI, L2.E1.HC_HARIAN (kosong; memo).

**K-22a Shift tambahan gudang.** Engine gudang tidak punya blok shift tambahan.

**K-23 Ruang simpan.** Utilisasi ruang = jumlah atas bahan dari stok **akhir** bulan (kg, K-25) × ruang per kg (0,004; 0,006; 0,003) ÷ kapasitas ruang 60. Sekitar 0,0999; 0,1324; 0,1196, selalu di bawah utilisasi penentu.
Input: L2.E1.RUANG_UNIT, L2.E1.KAP_RUANG.

### C.2 Engine dapur (E2)

Tiga stasiun berurutan: `persiapan dapur sentral`, `masak dapur outlet`, `rakit dan kemas`. Ketiga menu melewati semua stasiun.

**K-120 Jam tersedia.** Per stasiun = hari kerja × shift per hari × jam efektif per shift × jumlah lini × (1 − persen henti). Persiapan 2 lini, masak 4 lini, rakit 2 lini; semuanya 2 shift × 8 jam; henti 5% untuk persiapan dan masak, rakit kosong. Hasil: 790,4 / 729,6 / 790,4; 1.580,8 / 1.459,2 / 1.580,8; 832 / 768 / 832 jam. Kapasitas per jam dan kru per lini hanya untuk cek (memo).
Input: L3.OPS33.LINI_STASIUN (mengisi L2.E2.LINI), L3.OPS33.SHIFT_DAPUR (mengisi L2.E2.SHIFT), L3.OPS33.JAM_SHIFT_DAPUR (mengisi L2.E2.JAM_SHIFT), L3.OPS33.HENTI_STASIUN (mengisi L2.E2.HENTI_PCT). Memo: L3.OPS33.KAP_PREP_JAM (mengisi L2.E2.KAP_JAM), L3.OPS33.KRU_PER_LINI (mengisi L2.E2.ORANG_PER_LINI), L2.E2.HC_HARIAN (kosong). Jangan mengisi baris engine yang disebut.

**K-121 Susut persiapan dan alur porsi.** Susut hanya terjadi di `persiapan dapur sentral` (makanan utama 5%, camilan dan dessert 2%, minuman kosong), sebagai persen dari porsi **masuk** stasiun itu.
- Porsi masuk persiapan (= **input produksi**) = volume produksi (K-123) ÷ (1 − susut). Januari: 18.378,95; 17.240; 6.530,61.
- Porsi keluar persiapan = porsi masuk × (1 − susut) = volume produksi.
- Di masak dan rakit, porsi masuk = porsi keluar = volume produksi.

Input: L3.OPS33.LOSS_PREP_PCT (mengisi L2.E2.REJECT_PCT stasiun persiapan; stasiun lain kosong. Jangan mengisi L2.E2.REJECT_PCT).

**K-122 Jam alat, jam kru, utilisasi.** Jam per stasiun = jumlah atas menu dari porsi **masuk** stasiun × jam per porsi. Per menu = jumlah atas stasiun.
- Jam alat per porsi (persiapan / masak / rakit): makanan utama 0,01 / 0,03 / kosong; minuman kosong / 0,01 / kosong; camilan dan dessert 0,01 / 0,02 / kosong.
- Jam kru per porsi: makanan utama 0,04 / 0,08 / 0,02; minuman 0,01 / 0,03 / 0,01; camilan dan dessert 0,03 / 0,04 / 0,02.

Utilisasi stasiun = jam **alat** ÷ jam tersedia (jam kru tidak ikut). Utilisasi penentu = tertinggi: `masak dapur outlet`, sekitar 0,5214; 0,4998; 0,5731. Rakit bernilai nol.
Input: L2.E2.JAM_MESIN_UNIT, L3.OPS33.JAM_KRU_PORSI (mengisi L2.E2.JAM_ORANG_UNIT; jangan mengisi L2.E2.JAM_ORANG_UNIT).

**K-122a Shift tambahan dapur.** Engine dapur punya blok shift tambahan, tetapi shift cadangan dan biaya per shift kosong di ketiga stasiun: tidak ada shift dibuka dan biaya shift nol.
Input (kosong): L2.E2.SHIFT_CADANGAN, L2.E2.BIAYA_SHIFT_DASAR.

**K-123 Rencana produksi.** Hari stok menu jadi dan persen penghapusan kosong dan stok awal menu jadi nol, jadi volume produksi (porsi bagus) per menu = volume jual bulan itu (K-110). Tidak ada stok menu jadi.
Input (kosong): L2.E2.DIO_JADI, L2.E2.PENGHAPUSAN_PCT.
Saldo awal (nol): L2.E2.STOK_JADI_UNIT.

### C.3 Engine ruang makan (E5)

**K-220 Kapasitas kursi.** Per zona:
- kursi tersedia = kursi (100; 40) − kursi tidak dapat dipakai (teras 10 di Februari);
- hari jual = hari kalender − hari tutup (1 hari di Maret, kedua zona);
- putaran kursi per hari = jam buka per hari ÷ jam duduk per cover (12 ÷ 1,5 = 8; 10 ÷ 1,25 = 8);
- kapasitas cover = kursi tersedia × hari jual × putaran: area duduk utama 24.800 / 22.400 / 24.000; teras 9.920 / 6.720 / 9.600;
- luas tersedia = kursi tersedia × luas per kursi (1,4; 1,6), tidak bergantung hari.

Input: L3.OPS33.KURSI (mengisi L2.E5.UNIT_FISIK), L3.OPS33.KURSI_TUTUP (mengisi L2.E5.UNIT_TUTUP), L3.OPS33.HARI_TUTUP_OUTLET (mengisi L2.E5.HARI_TUTUP), L3.OPS33.JAM_BUKA, L3.OPS33.JAM_DUDUK (hasil baginya mengisi L2.E5.PUTARAN), L2.E5.LUAS_UNIT. Jangan mengisi L2.E5.UNIT_FISIK, L2.E5.UNIT_TUTUP, L2.E5.HARI_TUTUP, dan L2.E5.PUTARAN.

**K-221 Cover terlayani dan okupansi.** Cover terlayani per zona = yang lebih kecil antara permintaan (K-210) dan kapasitas zona (K-220). Kelebihan permintaan suatu zona ditolak dan tidak pindah ke zona lain. Di masukan ini permintaan selalu di bawah kapasitas: 9.000 / 7.875 / 9.750 dan 2.200 / 2.000 / 2.600. Okupansi total = jumlah cover kedua zona ÷ jumlah kapasitas kedua zona (sekitar 0,3226; 0,3391; 0,3676).

**K-222 Jam pramusaji dan jam alat.** Per zona = cover terlayani × jam per cover: jam orang 0,1 dan 0,08; jam alat 0,05 dan 0,03. Kebutuhan staf (jam orang ÷ (8 jam × hari kerja)) hanya memo. Engine ruang makan tidak punya blok shift tambahan.
Input: L2.E5.JAM_ORANG_UNIT, L2.E5.JAM_ALAT_UNIT; memo: L2.E5.JAM_ORANG_HARI, L2.E5.HC_HARIAN (kosong).

---

## D. Bahan, persediaan, dan energi

### D.1 Engine gudang bahan (E1)

**K-24 Waste dan bahan dibuang (unit).** Unit susut = stok akhir **bulan lalu** × persen waste dan selisih opname (1%; 5%; 0,5%). Unit dibuang karena lewat umur = stok akhir bulan lalu × persen dibuang (hanya sayur dan buah segar, 2%).
Input: L3.OPS33.WASTE_PCT (mengisi L2.E1.SUSUT_PCT), L3.OPS33.HAPUS_UMUR_PCT (mengisi L2.E1.HAPUS_PCT). Jangan mengisi kedua baris engine itu.

**K-25 Rencana pembelian dan stok gudang.** Per bahan gudang:
- target stok akhir = unit terjual gudang **bulan berikut** (K-10, K-03) × (waktu tunggu + siklus pesan + par level) ÷ hari kalender **bulan itu**. Hari: daging 3 + 4 + 2 = 9; sayur 1 + 2 + 1 = 4; bahan kering 5 + 7 + 3 = 15;
- kebutuhan layak = unit terjual + unit dibuang + unit susut + target stok akhir − stok akhir bulan lalu, minimal nol;
- unit dibeli = kebutuhan layak ÷ (1 − persen ditolak saat terima; 0,5%; 2%; kosong);
- unit layak masuk stok = unit dibeli × (1 − persen ditolak) = kebutuhan layak;
- stok akhir = stok bulan lalu + unit layak − unit terjual − unit susut − unit dibuang (= target stok akhir selama kebutuhan positif, seperti di masukan ini).

Input: L3.OPS33.LEAD_TIME_BAHAN (mengisi L2.E1.LEAD_TIME), L3.OPS33.SIKLUS_PESAN_BAHAN (mengisi L2.E1.SIKLUS_PESAN), L3.OPS33.HARI_PAR_LEVEL (mengisi L2.E1.PENGAMAN), L3.OPS33.TOLAK_TERIMA_PCT (mengisi L2.E1.SELISIH_TERIMA_PCT). Jangan mengisi keempat baris engine itu.
Saldo awal: L2.E1.STOK_UNIT (380; 120; 900 kg).

**K-26 Harga beli dan nilai pembelian.** Harga per kg = harga beli bulan itu × (1 + skenario bahan): daging 85.000 / 85.000 / 88.000; sayur 18.000 / 20.000 / 18.000; bahan kering 32.000. Nilai pembelian = unit **dibeli** × harga (termasuk kg yang ditolak). Nilai inilah yang masuk PPN masukan (K-81) dan utang usaha (K-91).
Input: L3.OPS33.HARGA_BELI_KG (mengisi L2.E1.HARGA_LOKAL; jangan mengisi L2.E1.HARGA_LOKAL).

**K-27 Klaim bahan ditolak.** Klaim saat terima = unit dibeli × persen ditolak × harga per kg **tanpa** biaya proses sendiri, karena biaya itu tidak ditagihkan ke pemasok. Di masukan ini biaya proses kosong (K-17), jadi klaim memakai harga per kg K-26 apa adanya. Klaim mengurangi nilai persediaan bulan itu, tetapi **tidak** mengurangi dasar PPN masukan dan utang usaha. Hari tagih klaim kosong, jadi tidak ada piutang klaim; klaim dianggap diterima tunai bulan itu lewat arus kas operasi. Porsi pembelian per pemasok hanya membagi klaim ke pemasok (memo).
Input: L3.OPS33.PORSI_PEMASOK (mengisi L2.E1.PORSI_PRINSIPAL; jangan mengisi L2.E1.PORSI_PRINSIPAL).

**K-28 Persediaan gudang: rata-rata tertimbang bulanan.** Per bahan:
- biaya rata-rata per kg = (saldo Rp bulan lalu + nilai pembelian − klaim saat terima) ÷ (stok bulan lalu + unit layak);
- beban pokok bahan terkirim = unit terjual × biaya rata-rata (sama persis dengan pendapatan internal, K-10a);
- beban susut = unit susut × biaya rata-rata; beban bahan dibuang = unit dibuang × biaya rata-rata;
- saldo akhir Rp = saldo bulan lalu + pembelian − klaim − beban pokok − beban susut − beban dibuang.

Contoh daging Januari: 84.895,2182 per kg. Biaya gudang dan layan (K-34) tidak masuk persediaan dan tidak masuk harga transfer.
Saldo awal: L2.E1.SALDO_DAGANG (31.920.000; 2.100.000; 27.900.000).

### D.2 Engine dapur (E2)

**K-124 Resep.** Pemakaian per porsi **masuk persiapan** (input produksi, K-121), dalam satuan stok:
- makanan utama: protein 0,15; sayur dan buah 0,08; bahan kering dan bumbu 0,03; kemasan 0,5;
- minuman: susu dan minuman dasar 0,12; bahan kering dan bumbu 0,02; kemasan 0,4;
- camilan dan dessert: sayur dan buah 0,05; bahan kering dan bumbu 0,06; susu dan minuman dasar 0,03; kemasan 0,5.

Resep tidak dibedakan per saluran; kemasan juga terpakai untuk porsi dine-in.
Input: L3.OPS33.GRAMASI (mengisi L2.E2.RESEP; jangan mengisi L2.E2.RESEP).

**K-125 Pemakaian bahan dapur.** Per menu × bahan = input produksi × resep × (1 + porsi berlebih bahan itu: protein 2%, sayur dan buah 4%, lainnya kosong). Per bahan = jumlah atas menu. **Semua** bahan, termasuk kemasan, mengikuti input produksi, jadi ikut naik karena susut persiapan.
Input: L3.OPS33.OVERPORSI_PCT (mengisi L2.E2.SELISIH_PAKAI; jangan mengisi L2.E2.SELISIH_PAKAI).

**K-126 Pembelian bahan dapur.** Per bahan:
- target stok akhir = pemakaian bulan berikut (K-03) × hari stok (protein 2; sayur dan buah 1; bahan kering dan bumbu 4; susu dan minuman dasar 3; kemasan 10) ÷ hari kalender bulan itu;
- pembelian (satuan) = pemakaian + target stok akhir − stok awal, minimal nol; stok akhir = stok awal + pembelian − pemakaian;
- harga: protein, sayur dan buah, bahan kering dan bumbu (asal `INTERNAL`) = biaya rata-rata gudang bulan itu (K-242); susu dan minuman dasar 22.000 / 22.000 / 23.000 dan kemasan 1.500 (asal `BELI`) = harga beli × (1 + skenario bahan);
- pembelian (Rp) = pembelian satuan × harga.

Input: L2.E2.DIO_BAHAN, L2.E2.HARGA_LOKAL (diisi hanya untuk susu dan minuman dasar, dan kemasan), L3.OPS33.ASAL_BAHAN.
Saldo awal: L2.E2.STOK_UNIT (90; 30; 60; 110; 9.000).

**K-127 Biaya bahan dapur: rata-rata tertimbang bulanan.** Harga rata-rata = (saldo Rp awal + pembelian Rp) ÷ (stok awal + pembelian satuan). Pemakaian Rp = pemakaian × harga rata-rata. Saldo akhir Rp = saldo awal + pembelian − pemakaian Rp. Biaya bahan menu = jumlah atas bahan dari pemakaian menu itu × harga rata-rata.
Saldo awal: L2.E2.SALDO_BAHAN.

**K-128 Energi proses dapur.** Per menu = jumlah atas stasiun dan jenis energi dari porsi **keluar** stasiun × energi per porsi × harga energi, lalu × indeks inflasi × (1 + skenario energi). Harga: gas dapur 19.000; listrik dapur 1.500 per satuan. Energi per porsi: masak: gas 0,06 (makanan utama) dan 0,03 (camilan dan dessert), listrik 0,1 / 0,05 / 0,08; persiapan: listrik 0,03 (makanan utama) dan 0,02 (camilan dan dessert). Dibebankan langsung ke menu, tidak lewat pool.
Input: L3.OPS33.ENERGI_PORSI (mengisi L2.E2.ENERGI_UNIT), L3.OPS33.HARGA_ENERGI_DAPUR (mengisi L2.E2.HARGA_ENERGI). Jangan mengisi kedua baris engine itu.

### D.3 Engine ruang makan (E5)

**K-224 Pemakaian perlengkapan meja.** Cover terlayani kedua zona × 0,5 satuan per cover: 5.600; 4.937,5; 6.175.
Input: L3.OPS33.PAKAI_PERLENGKAPAN (mengisi L2.E5.RESEP_UNIT; jangan mengisi L2.E5.RESEP_UNIT).

**K-226 Pembelian dan biaya perlengkapan meja.** Target stok akhir = pemakaian bulan berikut (K-03) × 10 hari ÷ hari kalender bulan itu. Pembelian = pemakaian + target − stok awal, minimal nol; harga 1.200 × (1 + skenario bahan), dibeli dari luar. Biaya memakai rata-rata tertimbang bulanan seperti K-127 (di masukan ini selalu 1.200). Pemakaian Rp menjadi biaya bahan zona menurut cover zona itu; di TB masuk akun HPP (O.2).
Input: L2.E5.DIO_BAHAN, L3.OPS33.HARGA_PERLENGKAPAN (mengisi L2.E5.HARGA_LOKAL; jangan mengisi L2.E5.HARGA_LOKAL).
Saldo awal: L2.E5.STOK_UNIT (2.200), L2.E5.SALDO_BAHAN (2.640.000).

**K-228 Energi langsung ruang makan.** Per zona = cover terlayani × listrik per cover (0,15; 0,05) × 1.500 × indeks inflasi × (1 + skenario energi). Tidak lewat pool.
Input: L2.E5.ENERGI_UNIT, L2.E5.HARGA_ENERGI.

---

## E. Upah langsung, pool biaya, beban pokok, dan aliran antar-engine

Cara menghitung pool sama di ketiga engine. Tiap engine punya sepuluh pool sendiri, faktor serap sendiri, dan basis alokasi sendiri; tidak ada alokasi antar-engine selain porsi biaya bersama (K-245).

### E.1 Engine gudang bahan (E1)

**K-29 Pool biaya gudang.** Sepuluh pool berurutan:

| No | Pool | Isi | Basis alokasi ke bahan |
|---|---|---|---|
| 1 | SDM tidak langsung | biaya SDM TIDAK_LANGSUNG (K-58) × 0,1 | jam orang |
| 2 | staf gudang | biaya SDM STAF_PABRIK × 0,1 | jam orang |
| 3 | penyusutan gudang | (penyusutan aset tetap + aset hak guna) bertujuan PABRIK × 0,1 | jam alat |
| 4 | listrik | 6 juta × indeks inflasi × (1 + skenario energi) | jam alat |
| 5 | air dan utilitas | 0,5 juta × indeks inflasi | jam alat |
| 6 | pemeliharaan alat | 1,5 juta × indeks inflasi | jam alat |
| 7 | pemeliharaan bangunan | 0,7 juta × indeks inflasi | luas per bahan (30; 15; 25) |
| 8 | keamanan dan kebersihan | 1 juta × indeks inflasi | luas per bahan |
| 9 | mutu dan opname | 0,8 juta × indeks inflasi | unit terjual gudang (K-10) |
| 10 | asuransi persediaan | 0,6 juta × indeks inflasi | luas per bahan |

Input: L3.OPS33.LISTRIK_RUANG_DINGIN (mengisi L2.E1.POOL_LISTRIK_DASAR), L2.E1.POOL_AIR_DASAR, L3.OPS33.PEML_PENDINGIN (mengisi L2.E1.POOL_PEML_ALAT_DASAR), L2.E1.POOL_PEML_BANG_DASAR, L3.OPS33.KEAMANAN_GUDANG (mengisi L2.E1.POOL_KEAMANAN_DASAR), L3.OPS33.MUTU_OPNAME (mengisi L2.E1.POOL_MUTU_DASAR), L3.OPS33.ASURANSI_STOK (mengisi L2.E1.POOL_ASURANSI_STOK_DASAR), L2.E1.LUAS_PRODUK. Jangan mengisi baris engine yang diisi lapis khusus.

**K-29a Tarif pool mengikuti kegiatan.** Engine punya tarif per jam alat untuk pool 4, 5, dan 6, tetapi kosong di masukan ini: bagian mengikuti kegiatan nol. Bila diisi, bagian itu ikut dibayar dan dibebankan langsung menurut jam alat, tanpa faktor serap.
Input (kosong): L2.E1.POOL_LISTRIK_TARIF, L2.E1.POOL_AIR_TARIF, L2.E1.POOL_PEML_ALAT_TARIF.

**K-30 Variabel dan tetap.** Bagian variabel pool = nilai pool × porsi variabel: hanya listrik, 30%. Pool lain seluruhnya tetap.
Input: L2.E1.POOL_VAR_PCT.

**K-31 Faktor serap dan beban kapasitas menganggur gudang.** Faktor serap = min(1; yang lebih tinggi antara utilisasi penentu aktivitas K-22 dan utilisasi ruang K-23, ÷ utilisasi normal 0,25): sekitar 0,8151; 0,8315; 0,8213. Bagian tetap yang diserap = bagian tetap × faktor serap. Sisanya beban kapasitas menganggur gudang: 3.662.888; 3.376.520; 3.970.643. Pool yang jumlah basisnya nol juga masuk beban ini (tidak terjadi).
Input: L3.OPS33.UTIL_NORMAL_GUDANG (mengisi L2.E1.KAP_NORMAL; jangan mengisi L2.E1.KAP_NORMAL).

**K-32 Alokasi pool gudang.** (Variabel + tetap terserap) tiap pool dialokasikan langsung ke bahan menurut porsi basis bahan itu terhadap jumlah basis ketiga bahan. Jumlahnya **biaya gudang per bahan**. Tidak ada alokasi bertahap.

**K-33 Upah langsung gudang.** Seluruh biaya SDM kelompok LANGSUNG (K-58) × 0,1, dibagi ke bahan menurut porsi jam orang bahan (K-22). Tanpa faktor serap. Ketiga aktivitas berbasis `BULANAN`, jadi tidak ada upah harian atau borongan gudang (nol).
Input: L2.E1.BASIS_UPAH (atribut anggota aktivitas), L2.E1.TARIF_BORONG (kosong).

**K-34 Biaya layan gudang.** Per bahan = upah langsung (K-33) + biaya gudang (K-32). Seluruhnya beban pokok bulan itu.

**K-36 Varians gudang.** Nol di bulan BP.
Input (kosong): L2.E1.GL_LISTRIK, L2.E1.GL_AIR, L2.E1.GL_PEML_ALAT, L2.E1.GL_PEML_BANG, L2.E1.GL_KEAMANAN, L2.E1.GL_MUTU, L2.E1.GL_ASURANSI_STOK.

**K-37 Beban pokok gudang.** Beban pokok bahan terkirim + beban susut + beban bahan dibuang (K-28) + biaya layan ketiga bahan (K-34) + beban kapasitas menganggur (K-31): 379.651.935; 346.037.179; 410.365.388. Angka ini **sebelum** eliminasi (K-243).

**K-38 Biaya tunai gudang.** Pool 4 sampai 10 penuh (sebelum faktor serap). Masuk akrual (K-66), dasar pembelian non-bahan (K-81), dan utang lain-lain (K-92).

### E.2 Engine dapur (E2)

**K-129 Pool overhead dapur.** Sepuluh pool berurutan:

| No | Pool | Isi | Basis alokasi ke menu |
|---|---|---|---|
| 1 | SDM tidak langsung | biaya SDM TIDAK_LANGSUNG × 0,6 | jam kru |
| 2 | staf dapur | biaya SDM STAF_PABRIK × 0,6 | jam kru |
| 3 | penyusutan dapur | (penyusutan aset tetap + aset hak guna) bertujuan PABRIK × 0,6 | jam alat |
| 4 | listrik dapur | 7 juta × indeks inflasi × (1 + skenario energi) | jam alat |
| 5 | air dan utilitas | 4 juta × indeks inflasi | jam alat |
| 6 | pemeliharaan alat dapur | 3,5 juta × indeks inflasi | jam alat |
| 7 | pemeliharaan bangunan | 2 juta × indeks inflasi | luas per menu (1,2; 0,4; 0,8) |
| 8 | rumah tangga dapur | 1,5 juta × indeks inflasi | jam kru |
| 9 | mutu dan higiene | 2,5 juta × indeks inflasi | volume produksi (porsi bagus) |
| 10 | asuransi dapur | 1 juta × indeks inflasi | jam alat |

Input: L2.E2.POOL_LISTRIK_DASAR, L3.OPS33.AIR_DAPUR (mengisi L2.E2.POOL_AIR_DASAR), L3.OPS33.PEML_ALAT_DAPUR (mengisi L2.E2.POOL_PEML_MESIN_DASAR), L2.E2.POOL_PEML_BANG_DASAR, L2.E2.POOL_RT_PABRIK_DASAR, L3.OPS33.MUTU_HIGIENE (mengisi L2.E2.POOL_MUTU_DASAR), L2.E2.POOL_ASURANSI_PABRIK_DASAR, L2.E2.LUAS_PRODUK. Jangan mengisi baris engine yang diisi lapis khusus.

**K-129a Tarif pool mengikuti kegiatan.** Sama dengan K-29a; kosong, jadi nol.
Input (kosong): L2.E2.POOL_LISTRIK_TARIF, L2.E2.POOL_AIR_TARIF, L2.E2.POOL_PEML_MESIN_TARIF.

**K-130 Variabel dan tetap.** Porsi variabel: listrik dapur 50%, air dan utilitas 40%, pemeliharaan alat dapur 30%; lainnya seluruhnya tetap.
Input: L2.E2.POOL_VAR_PCT.

**K-131 Faktor serap dan beban kapasitas menganggur dapur.** Faktor serap = min(1; utilisasi penentu dapur K-122 ÷ 0,6): sekitar 0,8690; 0,8330; 0,9552. Beban kapasitas menganggur dapur = bagian tetap yang tidak terserap: 10.253.128; 13.246.370; 4.132.247.
Input: L3.OPS33.UTIL_NORMAL_DAPUR (mengisi L2.E2.KAP_NORMAL; jangan mengisi L2.E2.KAP_NORMAL).

**K-132 Alokasi pool dapur.** Seperti K-32, memakai basis di tabel K-129. Hasilnya **overhead per menu**.

**K-133 Upah langsung dapur.** Biaya SDM LANGSUNG × 0,6. Upah harian, borongan, dan biaya shift dapur semuanya nol (ketiga stasiun `BULANAN`, shift tidak dipakai), jadi seluruhnya dibagi ke menu menurut porsi jam kru menu (K-122). Tanpa faktor serap.
Input: L2.E2.BASIS_UPAH (atribut anggota stasiun).

**K-134 Biaya produksi.** Per menu = biaya bahan (K-127) + upah langsung (K-133) + energi proses (K-128) + overhead (K-132). Tiga komponen terakhir (upah langsung, energi proses, overhead) bersama-sama disebut **biaya konversi dapur**; jumlah inilah yang dikredit di akun BIAYA_DISERAP (O.2). Hari bahan persiapan tersimpan kosong, jadi tidak ada barang dalam proses; biaya selesai = biaya produksi.
Input (kosong): L3.OPS33.HARI_WIP_PREP (mengisi L2.E2.HARI_WIP; jangan mengisi L2.E2.HARI_WIP).
Saldo awal (nol): L2.E2.SALDO_WIP.

**K-135 Biaya per porsi dan beban pokok menu.** Biaya per porsi = biaya produksi ÷ volume produksi (stok awal menu jadi nol). Beban pokok menu = volume jual × biaya per porsi = biaya produksi bulan itu. Saldo menu jadi nol.
Saldo awal (nol): L2.E2.SALDO_JADI.

**K-136 Varians dapur.** Nol di bulan BP.
Input (kosong): L2.E2.COGM_GL, L2.E2.COGM_KARTU.

**K-137 Beban pokok dapur.** Beban pokok ketiga menu (K-135) + beban kapasitas menganggur dapur (K-131): 717.381.897; 673.790.769; 783.897.900. Di dalamnya, bahan dari gudang dinilai pada harga transfer. Komisi platform ada di beban penjualan.

**K-138 Biaya tunai dapur.** Pool 4 sampai 10 penuh + energi proses ketiga menu.

### E.3 Engine ruang makan (E5)

**K-229 Pool overhead ruang makan.** Sepuluh pool berurutan:

| No | Pool | Isi | Basis alokasi ke zona |
|---|---|---|---|
| 1 | SDM tidak langsung | biaya SDM TIDAK_LANGSUNG × 0,3 | jam orang |
| 2 | staf ruang makan | biaya SDM STAF_PABRIK × 0,3 | jam orang |
| 3 | penyusutan ruang makan | (penyusutan aset tetap + aset hak guna) bertujuan PABRIK × 0,3 | jam alat |
| 4 | listrik ruang makan | 9 juta × indeks inflasi × (1 + skenario energi) | jam alat |
| 5 | air dan utilitas | 2,5 juta × indeks inflasi | **cover terlayani** |
| 6 | pemeliharaan peralatan | 1,5 juta × indeks inflasi | jam alat |
| 7 | pemeliharaan bangunan | 3 juta × indeks inflasi | luas tersedia (K-220) |
| 8 | kebersihan dan keamanan | 4 juta × indeks inflasi | luas tersedia |
| 9 | keselamatan dan mutu | 1 juta × indeks inflasi | cover terlayani |
| 10 | asuransi ruang makan | 1,2 juta × indeks inflasi | jam alat |

Input: L3.OPS33.LISTRIK_RUANG_MAKAN (mengisi L2.E5.POOL_LISTRIK_DASAR), L3.OPS33.AIR_RUANG_MAKAN (mengisi L2.E5.POOL_AIR_DASAR), L2.E5.POOL_PEML_ALAT_DASAR, L3.OPS33.PEML_RUANG_MAKAN (mengisi L2.E5.POOL_PEML_BANG_DASAR), L3.OPS33.KEBERSIHAN_RUANG (mengisi L2.E5.POOL_KEBERSIHAN_DASAR), L2.E5.POOL_MUTU_DASAR, L2.E5.POOL_ASURANSI_DASAR. Jangan mengisi baris engine yang diisi lapis khusus.

**K-229a Tarif pool mengikuti kegiatan.** Kosong, jadi nol.
Input (kosong): L2.E5.POOL_LISTRIK_TARIF, L2.E5.POOL_AIR_TARIF, L2.E5.POOL_PEML_ALAT_TARIF.

**K-230 Variabel dan tetap.** Porsi variabel: listrik ruang makan 40%, air dan utilitas 30%; lainnya seluruhnya tetap.
Input: L2.E5.POOL_VAR_PCT.

**K-231 Faktor serap dan beban kapasitas menganggur ruang makan.** Faktor serap = min(1; okupansi **total** K-221 ÷ okupansi normal 0,35): sekitar 0,9217; 0,9689; tepat 1 di Maret. Beban kapasitas menganggur ruang makan: 3.865.393; 1.553.528; nol.
Input: L3.OPS33.OKUPANSI_NORMAL_KURSI (mengisi L2.E5.OKUPANSI_NORMAL; jangan mengisi L2.E5.OKUPANSI_NORMAL).

**K-232 Alokasi pool ruang makan.** Seperti K-32, memakai basis di tabel K-229. Hasilnya overhead per zona.

**K-233 Upah langsung ruang makan.** Biaya SDM LANGSUNG × 0,3, dibagi ke zona menurut porsi jam orang (K-222). Kedua zona `BULANAN`, jadi tidak ada upah harian.
Input: L2.E5.BASIS_UPAH (atribut anggota zona).

**K-234 Beban pokok per zona.** Biaya perlengkapan meja (K-226) + upah langsung (K-233) + energi langsung (K-228) + overhead (K-232).

**K-236 Varians ruang makan.** Nol di bulan BP.
Input (kosong): L2.E5.BIAYA_OPS_GL.

**K-237 Beban pokok ruang makan.** Beban pokok kedua zona + beban kapasitas menganggur ruang makan: 168.610.794; 168.191.907; 176.694.485.

**K-238 Biaya tunai ruang makan.** Pool 4 sampai 10 penuh + energi langsung kedua zona.

### E.4 Aliran antar-engine dan lingkup

**K-240 Kanal lapis umum.** Lapis umum memakai empat kanal: `dine-in`, `take-away`, `delivery online`, `dapur outlet`. `dine-in` = pendapatan menu dine-in dapur (K-114) **+** biaya layanan ruang makan (K-211). `take-away` dan `delivery online` hanya dari dapur. `dapur outlet` hanya dari gudang dan seluruhnya internal.

**K-241 Peta bahan dapur ke bahan gudang.** Tiap bahan dapur punya asal dan, bila asalnya `INTERNAL`, satu bahan gudang:

| Bahan dapur | Asal | Bahan gudang asal |
|---|---|---|
| protein | INTERNAL | daging dan ayam beku |
| sayur dan buah | INTERNAL | sayur dan buah segar |
| bahan kering dan bumbu | INTERNAL | bahan kering dan bumbu |
| susu dan minuman dasar | BELI | tidak ada |
| kemasan | BELI | tidak ada |

Kiriman gudang per bahan gudang = jumlah pembelian dapur (satuan, K-126) atas bahan dapur yang bahan gudang asalnya bahan itu. Bahan `BELI` tidak lewat gudang.
Input: L3.OPS33.PRODUK_ASAL, L3.OPS33.ASAL_BAHAN.

**K-242 Harga transfer.** Harga bahan dapur asal `INTERNAL` = biaya rata-rata per kg gudang bahan asalnya **bulan yang sama** (K-28), sesudah skenario bahan gudang. Harga dasarnya dibagi (1 + skenario bahan) lalu dikalikan lagi, jadi skenario tidak ganda. Karena harga jual gudang (K-10a) memakai biaya yang sama, nilai pembelian dapur dari gudang = pendapatan internal gudang. Biaya layan gudang, waste, dan kapasitas menganggur gudang tidak masuk harga transfer; ketiganya langsung ke beban pokok laporan.

**K-243 Penjualan internal dan eliminasi.** Penjualan internal = seluruh pendapatan gudang (K-10a). Dieliminasi **sekali**, di lapis umum:
- pendapatan bersih = jumlah pendapatan neto semua kanal ketiga engine − penjualan internal, sehingga pendapatan gudang hilang;
- beban pokok = beban pokok gudang (K-37) + dapur (K-137) + ruang makan (K-237) − penjualan internal. Pengurangan ini menghapus beban pokok bahan terkirim gudang; biaya bahannya tinggal sekali, di dapur, saat dipakai;
- pembelian bersih untuk PPN masukan dan utang usaha = pembelian gudang + pembelian dapur (kelima bahan) + pembelian ruang makan − penjualan internal, yaitu hanya pembelian dari luar;
- piutang dan PPN keluaran kanal internal sudah nol di gudang.

Tidak ada laba antar-engine yang belum terealisasi: bahan dari gudang yang masih menjadi stok dapur bernilai biaya rata-rata gudang. Saldo persediaan tidak dikoreksi.

**K-244 Cover menjadi porsi.** Porsi dine-in dapur memakai cover **terlayani** kedua zona (K-221), bukan permintaan. Bila kursi penuh, porsi dine-in ikut terbatas. Ruang makan tidak menagih dapur; tidak ada harga transfer untuk aliran ini.

**K-245 Biaya bersama lapis umum.** Biaya SDM kelompok LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK (K-58) serta penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64) dihitung sekali di lapis umum, lalu dibagi dengan porsi tetap gudang 10%, dapur 60%, ruang makan 30% (berjumlah 1). Porsi yang sama berlaku untuk semua jenis biaya itu, tanpa penelusuran: penyusutan oven pun 10% dipikul gudang. Penyusutan sewa outlet kedua (Maret) ikut dibagi, walaupun outlet itu belum punya pendapatan.
Input: L3.OPS33.PORSI_BERSAMA_GUDANG (mengisi L2.E1.PORSI_BERSAMA), L3.OPS33.PORSI_BERSAMA_DAPUR (mengisi L2.E2.PORSI_BERSAMA), L3.OPS33.PORSI_BERSAMA_RUANG_MAKAN (mengisi L2.E5.PORSI_BERSAMA). Jangan mengisi ketiga baris engine itu.

**K-246 Penjumlahan ketiga engine di lapis umum.**

| Angka lapis umum | Gudang (E1) | Dapur (E2) | Ruang makan (E5) |
|---|---|---|---|
| Pendapatan neto per kanal | K-10a (`dapur outlet`) | K-114 | K-211 (`dine-in`) |
| Dasar piutang dan dasar PPN keluaran | nol | K-114 | K-211 |
| Penjualan internal | K-10a | nol | nol |
| Beban pokok sebelum eliminasi | K-37 | K-137 | K-237 |
| Pembelian | K-26 | K-126, kelima bahan | K-226 |
| Persediaan | K-28 | K-127 | K-226 |
| Biaya tunai engine | K-38 | K-138 | K-238 |
| Beban penjualan engine | nol | komisi platform K-118 | nol |
| Upah harian dan borongan | nol | nol | nol |
| Aset dan liabilitas operasi lain, pendapatan lain, beban keuangan, aset kelolaan engine | nol | nol | nol |

**K-247 Satuan aliran dan lingkup dimensi.** Gudang bersatuan kg, dapur porsi, ruang makan cover. Yang mengalir: kg bahan dari gudang ke dapur (satuan sama), dan cover ke dapur yang diubah menjadi porsi lewat porsi per cover. Volume ketiga engine **tidak pernah dijumlah** untuk pos laporan. Tidak ada pos serah-terima tersendiri di laporan; dua cek memo (nilai transfer; kg keluar gudang lawan kg masuk dapur) bernilai nol di masukan ini. Huruf dimensi yang sama berarti hal yang berbeda di tiap engine: `p` bahan gudang di E1 dan menu di E2; `s` aktivitas di E1 dan stasiun di E2; `m` bahan resep di E2 dan perlengkapan meja di E5; `j` energi dapur di E2 dan listrik ruang makan di E5; `g` sepuluh pool sendiri di tiap engine. Nama `bahan kering dan bumbu` ada di E1 dan E2, tetapi keduanya stok yang berbeda (gudang dan dapur).

**K-248 Urutan hitung tiap bulan.** Untuk kuantitas, hitung ketiga bulan dulu karena target stok memakai bulan berikutnya:
1. cover: K-210, K-220, K-221 (ketiga bulan);
2. porsi, input produksi, jam dapur, pemakaian dan pembelian **satuan** bahan dapur: K-110, K-121 sampai K-126 (ketiga bulan);
3. kiriman gudang, stok, dan pembelian gudang; lalu biaya rata-rata gudang: K-10, K-24 sampai K-28;
4. harga dan rupiah bahan dapur: K-242, K-126, K-127;
5. biaya SDM (K-51 sampai K-58), penyusutan dan sewa (K-62, K-64);
6. pool, upah langsung, dan beban pokok tiap engine: E.1, E.2, E.3;
7. pendapatan (K-10a, K-111 sampai K-118, K-211), eliminasi (K-243), lalu lapis umum F sampai N.

---

## F. Beban penjualan

**K-40† Pengiriman lapis umum.** Volume per kanal × ongkos kirim per unit kanal itu. Ongkosnya kosong di keempat kanal, jadi **nol**.
Input: L1.8.KIRIM_UNIT (kosong).

**K-41† Komisi lapis umum.** Pendapatan neto kanal sebelum eliminasi × persen komisi kanal. Kosong di keempat kanal, jadi **nol**; komisi platform delivery dihitung di engine dapur (K-118).
Input: L1.8.KOMISI_PCT (kosong).

**K-42 Promosi.** Dasar promosi (30 juta) × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain, tidak masuk akrual.
Input: L1.8.PROMOSI_DASAR.

**K-43† Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan, tidak diindeks. Di masukan ini hanya `delivery online`, 6 juta di Februari. Kena PPN masukan dan masuk utang lain-lain, tidak masuk akrual.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Pengiriman lapis umum (nol) + komisi lapis umum (nol) + promosi + listing + biaya SDM kelompok JUAL + penyusutan bertujuan JUAL (kendaraan belanja dan antar, Januari dan Februari) + beban kerugian piutang (K-90) + beban penjualan engine (hanya komisi platform, K-118).

---

## G. Beban umum dan administrasi

**K-45† Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi. Di masukan ini satu departemen dan tujuh pos diisi: sewa kantor 45 juta, jasa profesional 9 juta, ATK 1,2 juta, listrik dan air kantor 2,5 juta, telepon dan internet 1,8 juta, TI 3,5 juta, administrasi bank 0,9 juta (jumlah dasar 63,9 juta). Tujuh pos lain kosong. Semuanya kena PPN masukan, masuk akrual, dan masuk utang lain-lain (K-92).
- Biaya SDM kelompok UMUM.
- Penyusutan aset tetap dan aset hak guna bertujuan UMUM (peralatan kantor dan kasir).
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-65).
- Alokasi biaya bersama dari entitas lain (kosong, nol).

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.TI_DASAR, L1.10.BANK_DASAR.
Input (kosong): L1.10.PERJALANAN_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.LAIN_UMUM_DASAR, L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

---

## H. Sumber daya manusia

**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (58 orang: kru dapur, pramusaji, dan petugas gudang bergaji bulanan), TIDAK_LANGSUNG (6), STAF_PABRIK (4, staf operasi), JUAL (3), UMUM (5). Tiga kelompok pertama dipikul ketiga engine (K-245). Jumlah orang bulanan = jumlah dasar + jumlah khusus (kosong). Jam orang di engine tidak mengubah jumlah orang.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS (kosong).

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian dan borongan.** Nol. Semua aktivitas gudang, stasiun dapur, dan zona ruang makan berbasis `BULANAN`, dan shift tambahan tidak dipakai; tarif jam harian 22.000 terisi tetapi tidak terpakai.
Input: L1.9.TARIF_JAM_HARIAN.

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok. Pada bulan pembayaran THR (nomor bulan kalender 1–12), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54 Bonus.** Sama dengan THR, memakai faktor bonus dan bulan bonus.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55† BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas; di masukan ini batas hanya untuk Kesehatan (12 juta) dan JP (10 juta). Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur. Dasar upah UMUM (10,5 juta) melewati batas JP.
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = gaji bulanan (K-51; upah harian nol) × 5 hari gaji belum dibayar ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × 10 hari belum disetor ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum (tidak dialokasi ke pabrik) dan bersifat nonkas. Pembayaran pesangon mengurangi liabilitas dan kas. Pengukuran kembali (positif = liabilitas naik) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian (nol) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Di masukan ini sama di ketiga bulan: LANGSUNG 353.280.088; TIDAK_LANGSUNG 36.777.552; STAF_PABRIK 42.640.640; JUAL 27.982.920; UMUM 66.576.000. Tujuannya:
- LANGSUNG: upah langsung gudang 10% (K-33), dapur 60% (K-133), ruang makan 30% (K-233);
- TIDAK_LANGSUNG: pool 1 ketiga engine; STAF_PABRIK: pool 2 ketiga engine, porsi yang sama;
- JUAL ke beban penjualan; UMUM ke beban umum.

---

## I. Aset tetap

**K-60 Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil dari register aset (saldo per 31 Des 2026). Nilai ini sama dengan saldo pembuka neraca untuk aset itu.
Input: L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61† Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan. Di masukan ini oven kombinasi baru dibelanjakan **dan** siap pakai di Februari (180 juta), jadi saldo AdP selalu nol.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.
Saldo awal (nol): L1.11.ADP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register), dan berhenti setelah umur habis. Aset dalam penyelesaian tidak disusutkan. Penyusutan per tujuan:
- PABRIK (peralatan dapur sentral, renovasi dan interior outlet, ruang dingin dan rak gudang, dan oven kombinasi baru mulai Februari): dibagi ke pool 3 ketiga engine (K-245);
- JUAL (kendaraan belanja dan antar, sampai Februari) ke beban penjualan;
- UMUM (peralatan kantor dan kasir) ke beban umum.

Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63 Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

Di masukan ini kendaraan belanja dan antar dilepas Maret dengan hasil 150 juta; nilai buku akhir Februari 156.875.000, jadi rugi 6.875.000.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Di masukan ini hanya sewa ruko outlet kedua, mulai Maret, 25 juta per bulan untuk 36 bulan, diskonto 11% setahun.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka. Aset hak guna awal sama besar.
- Pada bulan mulai: aset hak guna dan liabilitas bertambah sebesar nilai itu, pembayaran pertama langsung mengurangi liabilitas, dan bunga bulan itu nol.
- Bulan berikutnya: bunga = saldo liabilitas akhir bulan lalu × tarif ÷ 12; liabilitas akhir = awal + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa. Tujuannya PABRIK, jadi masuk pool 3 ketiga engine (K-245).
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi. Di Maret porsi pokok = seluruh 25 juta.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan. Akhir Maret: aset hak guna 749.215.566 dan liabilitas sewa 745.621.725.
Input: L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran. Saldo pembuka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ sisa masa saldo awal bila diisi, atau ÷ masa manfaat bila kosong, dan berhenti saat saldo pembuka habis. Di masukan ini saldo pembuka 3 juta ÷ 12 = 250.000 dan pembayaran Januari 18 juta ÷ 12 = 1.500.000, jadi amortisasi 1.750.000 setiap bulan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL (kosong).

**K-66† Akrual beban.** Akrual = (beban umum tunai K-45 + biaya tunai ketiga engine: K-38, K-138, K-238) bulan itu × 5 hari akrual ÷ hari kalender. **Tidak** masuk: pembelian bahan, komisi platform, promosi, listing, dan gaji. Akrual tanpa PPN. Hari akrual dan hari utang lain-lain (K-92) adalah dua periode berurutan.
Input: L1.12.HARI_AKRUAL.

**K-67 Provisi umum.** Kosong di masukan ini (nol). Bila diisi, beban provisi mengurangi pendapatan (beban) lain-lain, nonkas; pemakaian mengurangi saldo dan kas.
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68 Derivatif dan kas dibatasi.** Tidak dipakai di masukan ini.
Input: L1.12.DERIVATIF_NW, L1.12.DERIVATIF_KAS, L1.12.PORSI_LINDUNG, L1.12.KAS_DIBATASI_LAIN.

---

## K. Pendanaan

**K-70 Pinjaman berjangka.** Pencairan menambah dan angsuran pokok (sesuai jadwal) mengurangi saldo pinjaman. Bunga bulan itu = saldo pinjaman **akhir bulan lalu** × suku bunga tahunan ÷ 12. Pencairan atau penarikan bulan itu belum berbunga. Bunga dibayar tunai bulan itu (tanpa utang bunga) dan disajikan di arus kas operasi; pencairan dan angsuran di pendanaan.
Input: L1.12.FASILITAS, L1.12.JENIS (= BERJANGKA), L1.12.CAIR, L1.12.ANGSURAN, L1.12.BUNGA_PCT.

**K-71 Rekening koran (revolver) dan kas minimum.** Ada satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver (+ efek kurs atas kas). Bila kas itu di bawah kas minimum, revolver ditarik sebesar kekurangannya, paling banyak sampai sisa plafon (plafon − saldo revolver akhir bulan lalu). Bila kas itu di atas kas minimum, kelebihannya dipakai melunasi revolver, paling banyak sebesar saldo revolver akhir bulan lalu. Bunga revolver mengikuti K-70 (dari saldo akhir bulan lalu). Penarikan dan pelunasan revolver masuk arus kas pendanaan.
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

Di masukan ini saldo pembuka revolver nol dan kas sebelum revolver selalu di atas kas minimum 250 juta, jadi revolver tidak bergerak dan tidak berbunga.

**K-72 Ekuitas.** Setoran modal menambah modal disetor dan kas (pendanaan). Dividen mengurangi saldo laba dan dibayar tunai di bulan yang sama (pendanaan), tanpa utang dividen. Saldo laba akhir = awal + laba bersih − dividen. Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu.
Input: L1.13.SETOR_MODAL, L1.13.DIVIDEN.

---

## L. Pajak

**K-80† PPN keluaran.** Terutang pada bulan penjualan. Dasar per kanal = pendapatan neto kanal (K-240) × (1 − porsi internal) × porsi kena PPN kanal itu: 1 untuk `dine-in`, `take-away`, dan `delivery online`; `dapur outlet` kosong dan dasarnya sudah nol. PPN keluaran = dasar × tarif PPN. Biaya layanan ruang makan ikut dasar; komisi platform tidak mengurangi dasar.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bersih (K-243: pembelian ketiga engine − penjualan internal) + dasar pembelian non-bahan + belanja modal (K-61).
- Pembelian gudang dihitung atas kg dibeli termasuk yang ditolak, tanpa dikurangi klaim (K-27).
- Dasar pembelian non-bahan = beban umum tunai (K-45) + biaya tunai ketiga engine (K-38, K-138, K-238) + pengiriman lapis umum (nol) + promosi + listing + komisi platform (K-118).

PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan (0,9). Satu porsi berlaku untuk semua jenis pembelian. Tidak masuk dasar: gaji, BPJS, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, penyusutan, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96).

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Jadi beban bulanan bisa negatif bila laba kumulatif turun. Koreksi fiskal positif menambah penghasilan kena pajak. Rugi fiskal awal adalah angka tetap untuk setahun.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer (5; 4,5; 4 juta). Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas (nol; 0,5; 0,5 juta). Saldo **bertanda** masuk jumlah aset (K-102): positif menambah, negatif mengurangi.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86 PPh final.** Tidak ada penghasilan final di OPS-33 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = dasar piutang kanal bulan itu (K-240, K-246) × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO: dine-in 2, take-away 1, delivery online 7) ÷ hari kalender. Kanal `dapur outlet` nol. Piutang delivery dihitung atas pendapatan neto **sebelum** komisi platform. Cadangan kerugian kanal = saldo piutang × persen cadangan (hanya delivery online, 0,5%). Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (disajikan di beban penjualan; boleh negatif). Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91† Utang usaha (bahan).** Saldo = pembelian bersih bulan itu (K-243) × (1 + tarif PPN × porsi PPN masukan) × 14 hari utang bahan ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81, termasuk komisi platform) × (1 + tarif PPN × porsi PPN masukan) × 30 hari utang lain ÷ hari kalender. Belanja modal tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.

**K-93 Uang muka.** Uang muka pelanggan dan uang muka pemasok kosong (nol). Bila diisi, nilainya adalah saldo akhir bulan dan perubahannya arus kas operasi.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Persediaan = saldo bahan gudang (K-28) + saldo bahan dapur (K-127) + saldo perlengkapan meja (K-226). Barang dalam proses, menu jadi, dan semua penyisihan nol. Tidak ada koreksi laba antar-engine (K-243).

**K-95† Aset modal kerja.** Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (nol) + piutang talangan (nol) + uang muka pemasok (nol) + biaya dibayar di muka + PPh final dibayar di muka (nol). Saldo PPN atau PPh badan yang lebih bayar **tidak** masuk sini (tetap bertanda di K-96).
Input: L1.14.TALANGAN, L1.14.HARI_TAGIH_TALANGAN (keduanya kosong).

**K-96† Liabilitas modal kerja.** Utang usaha + utang lain-lain + uang muka pelanggan (nol) + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi (nol) + liabilitas operasi lain engine (nol).

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-243) = pendapatan neto dapur + biaya layanan ruang makan: 1.340.380.000; 1.185.838.812,5; 1.473.272.125
- − Beban pokok penjualan (K-243) = K-37 + K-137 + K-237 − penjualan internal
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba (rugi) pelepasan aset (Maret) + input lain-lain (Februari 1,5 juta) − beban provisi (nol)
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman + bunga sewa (nol sampai Maret) − pendapatan bunga (0,3 juta per bulan) − laba selisih kurs (nol)
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain (nol; pengukuran kembali imbalan kerja kosong)
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101 Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap + penyusutan aset hak guna, yaitu **seluruh** penyusutan yang terjadi bulan itu (termasuk yang masuk pool ketiga engine). EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap + aset dalam penyelesaian + aset hak guna + saldo pajak tangguhan neto (**bertanda**, K-85).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain (nol).

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset (rugi menambah)
  - − kenaikan aset modal kerja (K-95)
  - \+ kenaikan liabilitas modal kerja (K-96)
  - − pengukuran kembali imbalan kerja, laba selisih kurs, dan pos derivatif (semuanya nol)

  Karena itu bunga, pajak, PPN atas pembelian (termasuk atas belanja modal), pembayaran THR, dan pembayaran biaya dibayar di muka berada di operasi.
- **Investasi** = hasil pelepasan aset tetap − belanja modal (tanpa PPN).
- **Pendanaan sebelum revolver** = pencairan pinjaman − angsuran − porsi pokok sewa + setoran modal (nol) − dividen.
- **Pendanaan** = pendanaan sebelum revolver + penarikan (pelunasan) revolver (nol).
- **Arus kas bersih** = operasi + investasi + pendanaan. **Kas akhir** = kas awal + arus kas bersih.

**K-104 Pos memo.**
- PPh badan tahun berjalan = angka kumulatif di K-83.
- Dasar pembelian non-bahan kena PPN = angka di K-81.
- Saldo PPN dan utang PPh = saldo bertanda di K-82 dan K-84.
- OCI pengukuran kembali dan OCI lindung nilai nol.

---

## O. Pos rincian, akun TB, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan (bukan kumulatif) menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.OPS33.VOL_DINE_IN | Porsi dine-in per menu (K-110) = cover **terlayani** kedua zona × porsi per cover ÷ (1 + skenario volume); **tidak** termasuk take-away dan delivery, dan **tidak** dikurangi void. |
| L3.OPS33.KIRIM_KE_DAPUR | Kiriman diminta per bahan gudang (K-10) = **pembelian** (bukan pemakaian) dapur atas bahan yang asalnya bahan itu ÷ (1 + skenario volume); **tidak** termasuk bahan asal `BELI` dan belum dikali tingkat pemenuhan. |
| L3.OPS33.HARGA_JUAL_TRANSFER | Harga transfer per kg gudang (K-10a) = biaya rata-rata gudang bulan itu ÷ (1 + skenario harga); **tidak** termasuk biaya layan gudang, waste, dan laba. |
| L3.OPS33.KOMISI_PLATFORM | Komisi platform (K-118) = pendapatan neto delivery ketiga menu **sesudah** diskon × 20%; **tidak** termasuk listing dan PPN. |
| L2.E1.STOK_TARGET | Target stok akhir gudang per bahan (K-25) = unit terjual gudang bulan **berikut** × (tunggu + siklus + par level) ÷ hari kalender bulan itu; Maret memakai kiriman Maret. |
| L2.E1.BELI_UNIT | Kg dibeli gudang per bahan (K-25) = kebutuhan layak ÷ (1 − persen ditolak); **termasuk** kg yang ditolak saat terima. |
| L2.E1.UTILISASI | Utilisasi per aktivitas gudang (K-22) = yang terbesar dari rasio jam alat, rasio unit, dan rasio jam orang; **tidak** memuat utilisasi ruang. |
| L2.E1.HPP_UNIT | Biaya rata-rata per kg gudang (K-28) = (saldo lalu + pembelian − klaim ditolak) ÷ (stok lalu + kg layak); **tidak** termasuk biaya layan gudang. |
| L2.E1.STOK_UNIT | Stok akhir gudang per bahan, kg (K-25); **tidak** termasuk stok bahan yang sudah di dapur. |
| L2.E1.SUSUT_RP | Beban waste dan selisih opname per bahan (K-28) = stok **bulan lalu** × persen waste × biaya rata-rata; **tidak** termasuk bahan dibuang karena umur dan bahan ditolak saat terima. |
| L2.E1.AFKIR | Beban bahan dibuang karena lewat umur per bahan (K-28); hanya sayur dan buah segar; **tidak** termasuk waste. |
| L2.E1.SALDO_DAGANG | Saldo persediaan gudang Rp akhir per bahan (K-28); **tidak** termasuk bahan dapur dan perlengkapan meja. |
| L2.E1.IF_PDPT_INTERNAL | Penjualan internal gudang (K-243) = jumlah unit terjual × biaya rata-rata ketiga bahan; **angka yang dieliminasi**, bukan pendapatan laporan. |
| L2.E1.IDLE | Beban kapasitas menganggur gudang (K-31); **tidak** termasuk dapur dan ruang makan. |
| L2.E1.OVH_PRODUK | Biaya gudang per bahan (K-32) = alokasi sepuluh pool (variabel + tetap terserap); **tidak** termasuk upah langsung dan beban menganggur. |
| L2.E1.UPAH_PRODUK | Upah langsung gudang per bahan (K-33) = biaya SDM LANGSUNG × 0,1 × porsi jam orang bahan; **termasuk** lembur, THR, bonus, BPJS. |
| L2.E2.INPUT_STASIUN | Porsi masuk per menu dan stasiun (K-121); di persiapan = produksi ÷ (1 − susut), di masak dan rakit = produksi. |
| L2.E2.UTIL_PENENTU | Utilisasi tertinggi stasiun dapur (K-122), dari jam **alat**; **tidak** memakai jam kru. |
| L2.E2.PAKAI_M | Pemakaian per bahan dapur, satuan (K-125) = input produksi × resep × (1 + porsi berlebih), jumlah ketiga menu; **bukan** kiriman gudang. |
| L2.E2.BELI_RP | Nilai pembelian per bahan dapur (K-126); bahan `INTERNAL` pada harga transfer, bahan `BELI` pada harga beli; **sebelum** eliminasi, tanpa PPN. |
| L2.E2.HARGA_RATA | Harga rata-rata tertimbang per bahan dapur (K-127); **tidak** sama dengan harga transfer bulan itu karena memuat stok awal dapur. |
| L2.E2.SALDO_BAHAN | Saldo bahan dapur Rp akhir per bahan (K-127); **tidak** termasuk stok gudang. |
| L2.E2.PDPT_NETO | Pendapatan neto per menu dan saluran (K-114) = kotor − diskon − void; **tidak** dikurangi komisi platform dan **tidak** termasuk biaya layanan. |
| L2.E2.UPAH_PRODUK | Upah langsung dapur per menu (K-133) = biaya SDM LANGSUNG × 0,6 × porsi jam kru menu. |
| L2.E2.ENERGI | Energi proses per menu (K-128), dari porsi **keluar** stasiun, diindeks inflasi; **tidak** termasuk pool listrik dapur. |
| L2.E2.OVH_PRODUK | Overhead per menu (K-132) = alokasi sepuluh pool (variabel + tetap terserap); **tidak** termasuk energi proses, upah langsung, dan beban menganggur. |
| L2.E2.IDLE | Beban kapasitas menganggur dapur (K-131); **tidak** termasuk gudang dan ruang makan. |
| L2.E2.HPP_UNIT | Biaya per porsi per menu (K-135) = biaya produksi ÷ volume produksi; **tidak** termasuk beban menganggur, komisi, dan biaya ruang makan. |
| L2.E5.KAP_BULAN | Kapasitas cover per zona (K-220) = kursi tersedia × hari jual × putaran; hari jual dari hari **kalender**. |
| L2.E5.TERJUAL | Cover terlayani per zona (K-221) = min(permintaan; kapasitas), termasuk skenario volume; **bukan** jumlah transaksi. |
| L2.E5.OKUPANSI_TOTAL | Cover kedua zona ÷ kapasitas kedua zona (K-221); **bukan** rata-rata okupansi zona. |
| L2.E5.FAKTOR_SERAP | Faktor serap ruang makan (K-231) = min(1; okupansi total ÷ 0,35). |
| L2.E5.PDPT_NETO | Biaya layanan per zona (K-211) = cover terlayani × biaya layanan per cover; **tidak** termasuk pendapatan menu dine-in. |
| L2.E5.BELI_RP | Pembelian perlengkapan meja (K-226); **tidak** termasuk bahan dapur dan kemasan. |
| L2.E5.ENERGI_T | Energi langsung per zona (K-228), diindeks inflasi; **tidak** termasuk pool listrik ruang makan. |
| L2.E5.UPAH_T | Upah langsung per zona (K-233) = biaya SDM LANGSUNG × 0,3 × porsi jam orang zona; **bukan** menurut jam alat atau luas. |
| L2.E5.OVH_T | Overhead per zona (K-232) = alokasi sepuluh pool (variabel + tetap terserap); **tidak** termasuk energi langsung dan beban menganggur. |
| L2.E5.IDLE | Beban kapasitas menganggur ruang makan (K-231); nol di Maret. |
| L2.E5.HPP_T | Beban pokok per zona (K-234) = perlengkapan + upah + energi + overhead; **tidak** termasuk beban menganggur dan bahan makanan. |

### O.2 Isi akun TB

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. Akun neraca = saldo akhir bulan (aset debit positif, liabilitas dan ekuitas kredit negatif); jumlah semua akun neraca = 0. TB dicatat **menurut sifat** dan **sebelum** eliminasi: penjualan internal gudang ada di PENJ_DAGANG dan beban pokok bahan terkirim ada di HPP; tidak ada akun eliminasi yang terisi. Biaya SDM, penyusutan, pool, dan energi dicatat penuh di akun sifatnya. Bagian yang dibebankan ke menu dapur ikut lagi di dalam beban pokok menu di HPP, tetapi dikeluarkan lewat kredit di akun BIAYA_DISERAP, jadi tidak terhitung dua kali. Upah, energi, dan overhead gudang dan ruang makan hanya ada di akun sifatnya, tanpa akun lawan.

**Hubungan kontrol TB**, tiap akhir bulan: (1) jumlah semua akun neraca = 0; (2) jumlah semua akun laba rugi = − laba bersih kumulatif sejak Januari (K-100) + saldo akun IDLE. IDLE satu-satunya akun reklasifikasi tanpa lawan di paket ini: isinya overhead tetap yang sudah tercatat di akun SDM, penyusutan, dan pool. Tanpa akun IDLE, jumlah akun laba rugi tepat sama dengan − laba bersih kumulatif.

| Akun | Engine | Isi (arus bulanan yang dijumlah) |
|---|---|---|
| PENJ_DAGANG | gudang | pendapatan internal gudang (K-10a), sebelum eliminasi; kredit |
| PENJUALAN | dapur + ruang makan | pendapatan **kotor** menu semua saluran (K-111) + biaya layanan (K-211); kredit |
| POTONGAN, RETUR | dapur | diskon dan promo (K-112); void (K-113); debit |
| HPP | gudang + dapur + ruang makan | beban pokok bahan terkirim (K-28) + beban pokok ketiga menu (K-135) + pemakaian perlengkapan meja kedua zona dalam Rp (K-226), sebelum eliminasi; debit. **Tanpa** biaya layan gudang, beban menganggur, dan upah, energi, serta overhead ruang makan |
| BIAYA_DISERAP | dapur | pengurang beban, **kredit (ditulis negatif)**: − jumlah ketiga menu dari upah langsung dapur (K-133) + energi proses dapur (K-128) + overhead per menu (K-132), yaitu biaya konversi K-134. **Tanpa** biaya bahan, beban kapasitas menganggur (K-131), komisi platform, dan biaya gudang atau ruang makan. Nilainya menurut produksi bulan itu; karena menu tidak bersaldo akhir, sama dengan bagian konversi di beban pokok menu |
| SUSUT_SELISIH, AFKIR | gudang | beban waste; beban bahan dibuang (K-28) |
| IDLE | gudang + dapur + ruang makan | jumlah K-31, K-131, K-231; debit; reklasifikasi tanpa akun lawan |
| ENERGI | dapur + ruang makan | energi proses (K-128) + energi langsung (K-228) |
| GDG_LISTRIK, GDG_AIR, GDG_PEML_ALAT, GDG_PEML_BANG, GDG_KEAMANAN, GDG_MUTU, GDG_ASURANSI | gudang | pool 4 sampai 10 (K-29), penuh sebelum faktor serap |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN, OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | dapur | pool 4 sampai 10 (K-129), penuh |
| K5_OPS_LISTRIK, K5_OPS_AIR, K5_OPS_PEML_ALAT, K5_OPS_PEML_BANG, K5_OPS_KEBERSIHAN, K5_OPS_MUTU, K5_OPS_ASURANSI | ruang makan | pool 4 sampai 10 (K-229), penuh |
| JUAL_KHUSUS | dapur | komisi platform (K-118) |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | umum | kelima kelompok, sebelum dibagi ke engine (K-51 sampai K-55); beban akrual, bukan pembayarannya |
| IMBALAN | umum | K-57 |
| PROMOSI, LISTING, CKPN_BEBAN | umum | K-42, K-43, beban kerugian piutang K-90 |
| GA_SEWA_KANTOR, GA_UTIL_KANTOR, GA_KOMUNIKASI, GA_ATK, GA_PROFESIONAL, GA_TI, GA_BANK | umum | tujuh beban umum tunai yang diisi (K-45); tujuh akun GA lain nol |
| AMORT_PREPAID | umum | K-65 |
| PENY, PENY_ROU | umum | penyusutan register dan aset hak guna, semua tujuan, sebelum dibagi ke engine (K-62, K-64) |
| BUNGA_BANK, BUNGA_SEWA, PDPT_BUNGA | umum | K-70; nol sampai Maret; pendapatan bunga (kredit) |
| LAIN_LAIN, LABA_JUAL_ASET | umum | input lain-lain (kredit, Februari); rugi pelepasan (debit, Maret) |
| PAJAK_KINI, PAJAK_TANGGUHAN | umum | K-83, K-85 |
| PPN_MASUK, PPH25 | umum | akun aset tanpa saldo sendiri: jumlah PPN masukan (K-81) dan jumlah PPh 25 dibayar sejak Januari; debit |
| UTANG_PPN | umum | − (saldo PPN bertanda K-82 + saldo akun PPN_MASUK) |
| UTANG_PPH | umum | − (utang PPh bertanda K-84 + saldo akun PPH25) |
| PERS_DAGANG | gudang | saldo bahan gudang (K-28) |
| PERS_BAHAN | dapur + ruang makan | saldo bahan dapur (K-127) + perlengkapan meja (K-226) |
| akun neraca lain yang berisi | umum | saldo pos itu: KAS, PIUTANG (bruto), CKPN (kredit), PREPAID, ASET_TETAP, AKUM (kredit), ROU, ASET_PAJAK_TANGGUHAN, UTANG_USAHA, UTANG_LAIN, AKRUAL, UTANG_GAJI, UTANG_BPJS, UTANG_THR, UTANG_BONUS, LIAB_IMBALAN, UTANG_BANK, LIAB_SEWA, MODAL, SALDO_LABA (sudah memuat laba berjalan dan dividen) |
| semua akun lain | semua | nol di ketiga bulan, termasuk UPAH_HARIAN, KIRIM, KOMISI, KLAIM, PERS_WIP, PERS_JADI, ADP, KAPITALISASI_BIAYA (kapitalisasi pengembangan, K-117), KAPITALISASI_BUNGA (bunga konsesi, K-217), dan akun blok yang tidak dipakai (K-17, K-117, K-217) |

Upah langsung per bahan, per menu, dan per zona, serta biaya layan gudang tidak punya akun laba rugi sendiri; untuk menu, jumlahnya ikut di BIAYA_DISERAP. Klaim bahan ditolak (K-27) mengurangi akun PERS_DAGANG.

### O.3 Pos memo yang tidak memengaruhi laporan

Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo engine:** kapasitas dan cek kapasitas ketiga engine; kebutuhan operator; titik pesan ulang; hari stok; harga neto, margin, dan kontribusi per unit; bagian variabel beban pokok; okupansi per zona; pendapatan dan biaya per kursi-putaran; cek alokasi, cek mutasi, dan cek upah.

**Memo lapis khusus** (per bulan):
- Yield persiapan = 1 − susut persiapan. Biaya per kg hasil persiapan = biaya produksi menu ÷ porsi keluar persiapan (dalam porsi, bukan kg).
- Pendapatan usaha semua saluran = pendapatan bersih K-100. Transaksi total = transaksi dine-in kedua zona + take-away + delivery. Rata-rata nilai transaksi = keduanya dibagi.
- Biaya resep per porsi = jumlah atas kelima bahan dari resep × harga bahan bulan itu (K-126), tanpa porsi berlebih dan susut. Food cost teoretis = volume jual × biaya resep per porsi.
- Food cost aktual = beban pokok bahan terkirim + waste + bahan dibuang di **gudang** (K-28). Angka ini mengikuti kiriman, bukan pemakaian dapur, dan **tidak** memuat susu dan minuman dasar dan kemasan; jangan memakainya sebagai beban pokok laporan.
- Prime cost = (food cost aktual + biaya SDM LANGSUNG) ÷ pendapatan usaha. Beban sewa outlet = penyusutan bertujuan JUAL saja, jadi tidak memuat sewa ruko outlet kedua. Kontribusi outlet = pendapatan − bagian variabel − beban sewa itu.
- Pendapatan per kursi tersedia = (pendapatan neto menu dine-in + biaya layanan) ÷ kapasitas cover kedua zona. Perputaran kursi per zona = cover ÷ kursi tersedia. Tamu pergi = nol.
- Cek nilai transfer dan cek kg keluar masuk = nol.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai (nilainya tidak nol; abaikan): stok fisik, cover menurut POS, pemakaian menurut opname, tutup harian POS, hasil persiapan diterima outlet, pemakaian dan pendapatan menurut buku besar.
Input (kosong pada bulan BP): L3.OPS33.STOK_FISIK, L3.OPS33.COVER_POS, L3.OPS33.PAKAI_OPNAME_RP, L3.OPS33.TUTUP_HARIAN_POS, L3.OPS33.KG_TERIMA_OUTLET, L2.E1.STOK_AKTUAL_GL, L2.E2.PAKAI_GL, L2.E2.GARANSI_PAKAI_GL, L2.E5.PAKAI_GL, L2.E5.PDPT_GL.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota dan menggantikan daftar di catatan baris DIMENSI lapis khusus).

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kanal `c` | L1 | `dine-in`, `take-away`, `delivery online`, `dapur outlet` | K-240 |
| bahan gudang `p` | E1 | `daging dan ayam beku`, `sayur dan buah segar`, `bahan kering dan bumbu` | kg, K-10 |
| kanal `c` | E1 | `dapur outlet` | seluruhnya internal, K-243 |
| pemasok `r` | E1 | `pemasok bahan segar`, `pemasok bahan kering` | hanya memo, K-27 |
| aktivitas `s` | E1 | `terima dan periksa`, `simpan dan opname`, `keluarkan ke dapur`; atribut `L2.E1.BASIS_UPAH=BULANAN` | K-20 sampai K-22 |
| pool `g` | E1 | `SDM tidak langsung`, `staf gudang`, `penyusutan gudang`, `listrik`, `air dan utilitas`, `pemeliharaan alat`, `pemeliharaan bangunan`, `keamanan dan kebersihan`, `mutu dan opname`, `asuransi persediaan` | **sepuluh, berurutan** seperti tabel K-29 |
| menu `p` | E2 | `menu makanan utama`, `menu minuman`, `camilan dan dessert` | porsi, K-110 |
| saluran `c` | E2 | `dine-in`, `take-away`, `delivery online` | K-110 |
| stasiun `s` | E2 | `persiapan dapur sentral`, `masak dapur outlet`, `rakit dan kemas` (**berurutan** hulu ke hilir); atribut `L2.E2.BASIS_UPAH=BULANAN` | K-120 sampai K-122 |
| bahan dapur `m` | E2 | `protein`, `sayur dan buah`, `bahan kering dan bumbu` (`L3.OPS33.ASAL_BAHAN=INTERNAL`), `susu dan minuman dasar`, `kemasan` (`L3.OPS33.ASAL_BAHAN=BELI`) | K-124 sampai K-127, K-241 |
| energi `j` | E2 | `gas dapur`, `listrik dapur` | K-128 |
| pool `g` | E2 | `SDM tidak langsung`, `staf dapur`, `penyusutan dapur`, `listrik dapur`, `air dan utilitas`, `pemeliharaan alat dapur`, `pemeliharaan bangunan`, `rumah tangga dapur`, `mutu dan higiene`, `asuransi dapur` | **sepuluh, berurutan** seperti tabel K-129 |
| zona `t` | E5 | `area duduk utama`, `teras dan area luar`; atribut `L2.E5.BASIS_UPAH=BULANAN` | K-210, K-220 |
| kanal `c` | E5 | `dine-in` | K-210 |
| bahan `m` | E5 | `perlengkapan meja dan kebersihan` | K-224, K-226 |
| energi `j` | E5 | `listrik ruang makan` | K-228 |
| pool `g` | E5 | `SDM tidak langsung`, `staf ruang makan`, `penyusutan ruang makan`, `listrik ruang makan`, `air dan utilitas`, `pemeliharaan peralatan`, `pemeliharaan bangunan`, `kebersihan dan keamanan`, `keselamatan dan mutu`, `asuransi ruang makan` | **sepuluh, berurutan** seperti tabel K-229 |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | nama wajib persis; PABRIK berarti operasi ketiga engine |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | `peralatan dapur sentral`, `renovasi dan interior outlet`, `ruang dingin dan rak gudang`, `oven kombinasi baru` (`PABRIK`); `kendaraan belanja dan antar` (`JUAL`); `peralatan kantor dan kasir` (`UMUM`); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `sewa ruko outlet kedua` (`L1.12.TUJUAN_SEWA=PABRIK`) | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Tanpa anggota: lini jasa gudang, layanan tambahan ruang makan, perjanjian konsesi, dan judul konten.

Input (daftar anggota engine, bukan angka): L2.E1.PRODUK, L2.E1.KANAL, L2.E1.PRINSIPAL, L2.E1.AKTIVITAS, L2.E1.LAYANAN, L2.E1.POOL, L2.E2.PRODUK, L2.E2.KANAL, L2.E2.STASIUN, L2.E2.BAHAN, L2.E2.JENIS_ENERGI, L2.E2.POOL, L2.E5.UNIT_TIPE, L2.E5.KANAL, L2.E5.LAYANAN, L2.E5.BAHAN, L2.E5.JENIS_ENERGI, L2.E5.POOL, L2.E5.KONSESI, L2.E5.JUDUL.
Input (daftar anggota lapis khusus): L3.OPS33.PRODUK, L3.OPS33.KANAL, L3.OPS33.STASIUN, L3.OPS33.BAHAN, L3.OPS33.ENERGI, L3.OPS33.UNIT_TIPE, L3.OPS33.KANAL_E5, L3.OPS33.BAHAN_E5, L3.OPS33.ENERGI_E5, L3.OPS33.PRODUK_E1, L3.OPS33.KANAL_E1, L3.OPS33.PRINSIPAL_E1, L3.OPS33.AKTIVITAS_E1.
Input (daftar anggota lapis umum): L1.9.KELOMPOK, L1.10.TUJUAN, L1.10.DEPT, L1.11.ASET, L1.12.SEWA, L1.12.FASILITAS. L1.16.MAP_GL dan L1.18.ENTITAS tidak punya anggota.

Nama yang dirujuk langsung oleh lapis khusus dan wajib persis: kanal `dapur outlet`, `dine-in`, `take-away`, `delivery online`; stasiun `persiapan dapur sentral`; `perlengkapan meja dan kebersihan`; nilai `INTERNAL` dan `BELI`; dan nama bahan gudang di peta K-241. Isian teks lain: status `BP`; tanggal perolehan, bulan siap, bulan lepas, dan mulai sewa (`YYYY-MM`).

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol); semuanya tidak nol di masukan ini: jam duduk per cover (K-220); permintaan cover zona (K-221) dan kapasitas (okupansi); (1 + skenario) di K-10, K-10a, K-110, K-242; jam tersedia tiap stasiun dapur (K-122; jam alat stasiun `rakit dan kemas` nol, tetapi itu pembilang); jam tersedia, kapasitas, dan jam orang tersedia tiap aktivitas gudang, kapasitas ruang (K-22, K-23); stok awal + pembelian tiap bahan (K-28, K-127, K-226); stok awal + produksi tiap menu (K-135); jumlah basis tiap pool ketiga engine (K-32, K-132, K-232).

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan); semuanya tidak nol di masukan ini: 1 − persen ditolak saat terima (K-25); 1 − susut persiapan (K-121); utilisasi normal gudang dan dapur, okupansi normal (K-31, K-131, K-231); jumlah jam orang gudang, dapur, dan ruang makan (K-33, K-133, K-233); jumlah biaya produksi dapur (pembagi varians, K-136); volume produksi tiap menu (memo bagian variabel); hari kalender; umur aset dan masa sewa (K-62, K-64).
