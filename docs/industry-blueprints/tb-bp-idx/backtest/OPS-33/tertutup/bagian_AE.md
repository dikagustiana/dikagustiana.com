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

{{K-02}}

{{K-03}}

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

