# KUNCI OPS-39: freight forwarder lima moda dengan gudang konsolidasi (REKAAN)

Semua angka REKAAN. Dihitung dengan skrip aritmetika penyusun (pecahan penuh) dari `KEBIJAKAN.md` OPS-39 dan `masukan/` apa adanya, tanpa melihat rumus registry atau hasil mesin. `kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` enam desimal. Koma adalah desimal, titik pemisah ribuan. Angka di langkah hitung ditampilkan terbulat; hitungannya tidak dibulatkan.

## 1. Cerita bisnis

Sebuah freight forwarder rekaan menjual jasa angkut lewat lima moda kepada pelanggan kontrak dan pelanggan spot. Empat moda sepenuhnya diangkut carrier; pickup lokal sebagian dilayani delapan unit milik sendiri dan sisanya vendor. Kargo laut LCL lewat gudang konsolidasi sendiri: diterima, disimpan, lalu dimuat. Barang itu milik pelanggan, jadi tidak ada penjualan atau persediaan barang. Ada tiga jasa pendukung: kepabeanan, agen tujuan, dan handling konsolidasi.

Februari sepi, sehingga kedua engine menanggung beban kapasitas menganggur. Pada bulan itu perusahaan juga membeli forklift, mulai menyewa perluasan gudang, menarik pinjaman, dan membayar bonus. Maret ramai: tarif beli laut FCL naik, THR dan dividen dibayar, dan kendaraan pemasaran dilepas. Karena hanya 10% pendapatan freight kena PPN sedangkan beban carrier membawa PPN masukan penuh, saldo PPN lebih bayar terus membesar.

## 2. Angka masukan dalam bahasa biasa

### 2.1 Kalender dan indeks (K-05, K-07)

| Bulan | Hari kalender | Hari kerja | Inflasi bulan itu | Indeks inflasi | Indeks upah |
|---|---|---|---|---|---|
| Januari | 31 | 26 | 0,4% | 1,004 | 1,05 |
| Februari | 28 | 24 | 0,6% | 1,010024 | 1,05 |
| Maret | 31 | 26 | 0,5% | 1,01507412 | 1,05 |

### 2.2 Freight per moda dan kanal (K-10 sampai K-15)

| Moda | Kanal | Shipment Jan / Feb / Mar | Berat aktual | Volume m3 | Kg per m3 | Kapasitas | Porsi carrier | Sell rate | Buy rate | Biaya tambahan | Potongan | Klaim |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| laut FCL | pelanggan kontrak | 60 / 46 / 66 | 18.000 | 55 | 0 | 26.000 | 100% | 2.000 | 1.720 / 1.720 / 1.800 | 450.000 | 2% | 0% |
| laut FCL | pelanggan spot | 24 / 17 / 28 | 16.500 | 52 | 0 | 26.000 | 100% | 2.300 | 1.800 / 1.800 / 1.900 | 650.000 | 0% | 0% |
| laut LCL konsolidasi | pelanggan kontrak | 140 / 100 / 155 | 1.800 | 4 | 1.000 | 5.000 | 100% | 520 | 380 | 150.000 | 0% | 0% |
| laut LCL konsolidasi | pelanggan spot | 90 / 62 / 100 | 1.500 | 3,2 | 1.000 | 5.000 | 100% | 600 | 380 | 200.000 | 0% | 0% |
| udara | pelanggan kontrak | 70 / 58 / 76 | 260 | 1,5 | 167 | 400 | 100% | 46.000 | 39.500 | 250.000 | 1% | 0% |
| udara | pelanggan spot | 40 / 30 / 45 | 180 | 1,6 | 167 | 400 | 100% | 52.000 | 41.000 | 300.000 | 0% | 0,3% |
| darat dan domestik | pelanggan kontrak | 110 / 88 / 118 | 3.200 | 12 | 250 | 8.000 | 100% | 1.250 | 1.020 | 0 | 0% | 0% |
| darat dan domestik | pelanggan spot | 50 / 38 / 56 | 2.600 | 14 | 250 | 8.000 | 100% | 1.400 | 1.060 | 100.000 | 0% | 0% |
| pickup dan trucking lokal | pelanggan kontrak | 260 / 205 / 280 | 2.000 | 8 | 200 | 2.500 | 35% | 650 | 560 | 0 | 0% | 0% |
| pickup dan trucking lokal | pelanggan spot | 120 / 92 / 135 | 1.600 | 9 | 200 | 2.500 | 50% | 750 | 580 | 0 | 0% | 0% |

Jam lewat hanya laut FCL spot: 1 jam × Rp 900.000 per shipment.

### 2.3 Semua baris masukan

Daftar lengkap isian, supaya setiap angka di langkah hitung bisa dilacak. Tanda * berarti semua bulan.

| Input | Arti | Untuk | Nilai |
|---|---|---|---|
| `L1.1.STATUS` | Status periode | - | *: BP |
| `L1.1.HARI_LIBUR` | Hari libur dan hari tidak bekerja | - | 01: 5; 02: 4; 03: 5 |
| `L1.1.INFLASI` | Inflasi bulanan | - | 01: 0,004; 02: 0,006; 03: 0,005 |
| `L1.1.NAIK_UPAH` | Kenaikan upah minimum | - | 01: 0,05 |
| `L1.9.LEMBUR_PCT` | Lembur terhadap gaji | k=LANGSUNG | *: 0,1 |
| `L1.9.FAKTOR_THR` | THR dalam kelipatan gaji | k=LANGSUNG | *: 1 |
| `L1.9.FAKTOR_BONUS` | Bonus dalam kelipatan gaji | k=LANGSUNG | *: 0,5 |
| `L1.9.LEMBUR_PCT` | Lembur terhadap gaji | k=TIDAK_LANGSUNG | *: 0,05 |
| `L1.9.FAKTOR_THR` | THR dalam kelipatan gaji | k=TIDAK_LANGSUNG | *: 1 |
| `L1.9.FAKTOR_BONUS` | Bonus dalam kelipatan gaji | k=TIDAK_LANGSUNG | *: 0,5 |
| `L1.9.FAKTOR_THR` | THR dalam kelipatan gaji | k=STAF_PABRIK | *: 1 |
| `L1.9.FAKTOR_BONUS` | Bonus dalam kelipatan gaji | k=STAF_PABRIK | *: 1 |
| `L1.9.FAKTOR_THR` | THR dalam kelipatan gaji | k=JUAL | *: 1 |
| `L1.9.FAKTOR_BONUS` | Bonus dalam kelipatan gaji | k=JUAL | *: 1 |
| `L1.9.FAKTOR_THR` | THR dalam kelipatan gaji | k=UMUM | *: 1 |
| `L1.9.FAKTOR_BONUS` | Bonus dalam kelipatan gaji | k=UMUM | *: 1 |
| `L1.9.BULAN_THR` | Bulan pembayaran THR | - | *: 3 |
| `L1.9.BULAN_BONUS` | Bulan pembayaran bonus | - | *: 2 |
| `L1.9.TARIF_KES` | Tarif BPJS Kesehatan porsi pemberi kerja | - | *: 0,04 |
| `L1.9.BATAS_KES` | Batas atas dasar iuran BPJS Kesehatan | - | *: 12.000.000 |
| `L1.9.TARIF_JHT` | Tarif BPJS TK JHT porsi pemberi kerja | - | *: 0,037 |
| `L1.9.TARIF_JKK` | Tarif BPJS TK JKK porsi pemberi kerja | - | *: 0,0054 |
| `L1.9.TARIF_JKM` | Tarif BPJS TK JKM porsi pemberi kerja | - | *: 0,003 |
| `L1.9.TARIF_JP` | Tarif BPJS TK JP porsi pemberi kerja | - | *: 0,02 |
| `L1.9.BATAS_JP` | Batas atas dasar iuran BPJS TK JP | - | *: 10.000.000 |
| `L1.9.HARI_BAYAR_GAJI` | Hari gaji dan upah belum dibayar pada akhir bulan | - | *: 5 |
| `L1.9.HARI_BAYAR_BPJS` | Hari iuran BPJS belum disetor pada akhir bulan | - | *: 10 |
| `L1.12.HARI_AKRUAL` | Hari beban belum ditagih | - | *: 5 |
| `L1.9.IMBALAN_KERJA` | Beban imbalan pascakerja | - | 01: 12.000.000; 02: 12.000.000; 03: 12.000.000 |
| `L1.9.BAYAR_PESANGON` | Pembayaran pesangon | - | 02: 30.000.000 |
| `L1.9.UKUR_ULANG` | Kerugian (keuntungan) pengukuran kembali imbalan kerja | - | 03: 15.000.000 |
| `L1.10.UTIL_KANTOR_DASAR` | Listrik dan air kantor, dasar harga awal | d=SDM dan umum | *: 6.000.000 |
| `L1.10.KOMUNIKASI_DASAR` | Telepon dan internet, dasar harga awal | d=SDM dan umum | *: 4.000.000 |
| `L1.10.ATK_DASAR` | Alat tulis dan cetakan, dasar harga awal | d=SDM dan umum | *: 2.500.000 |
| `L1.10.BANK_DASAR` | Biaya administrasi bank, dasar harga awal | d=keuangan | *: 1.500.000 |
| `L1.18.BIAYA_BERSAMA` | Biaya bersama grup | - | 01: 20.000.000; 02: 20.000.000; 03: 20.000.000 |
| `L1.18.PORSI_ENTITAS` | Porsi entitas ini | - | *: 0,25 |
| `L1.12.PREPAID_BAYAR` | Pembayaran di muka | - | 01: 24.000.000 |
| `L1.12.MASA_MANFAAT` | Masa manfaat pembayaran di muka | - | *: 12 |
| `L1.12.SISA_MASA_AWAL` | Sisa masa saldo pembuka biaya dibayar di muka | - | *: 2 |
| `L1.12.PROVISI_BEBAN` | Pembentukan provisi | - | 01: 3.000.000; 02: 40.000.000; 03: 3.000.000 |
| `L1.12.PROVISI_PAKAI` | Pemakaian provisi | - | 03: 5.000.000 |
| `L1.12.JENIS` | Jenis fasilitas | f=kredit investasi | *: BERJANGKA |
| `L1.12.JENIS` | Jenis fasilitas | f=rekening koran | *: REVOLVER |
| `L1.12.BUNGA_PCT` | Suku bunga tahunan | f=kredit investasi | *: 0,1 |
| `L1.12.BUNGA_PCT` | Suku bunga tahunan | f=rekening koran | *: 0,12 |
| `L1.13.TARIF_PPN` | Tarif PPN | - | *: 0,11 |
| `L1.13.PORSI_PPN_MASUKAN` | Porsi pembelian dengan PPN dapat dikreditkan | - | *: 0,9 |
| `L1.13.TARIF_PPH` | Tarif PPh badan | - | *: 0,22 |
| `L1.13.KOREKSI` | Koreksi fiskal | - | 01: 5.000.000; 02: 5.000.000; 03: 5.000.000 |
| `L1.15.PDPT_BUNGA` | Pendapatan bunga | - | 01: 1.500.000; 02: 1.500.000; 03: 1.500.000 |
| `L1.15.LAIN_LAIN` | Pendapatan (beban) lain-lain lainnya | - | 02: 2.000.000 |
| `L1.9.HC_DASAR` | Karyawan bulanan yang diisi langsung | k=LANGSUNG | *: 30 |
| `L1.9.GAJI_POKOK` | Gaji pokok per orang | k=LANGSUNG | *: 4.700.000 |
| `L1.9.TUNJANGAN` | Tunjangan tetap per orang | k=LANGSUNG | *: 600.000 |
| `L1.9.HC_DASAR` | Karyawan bulanan yang diisi langsung | k=TIDAK_LANGSUNG | *: 6 |
| `L1.9.GAJI_POKOK` | Gaji pokok per orang | k=TIDAK_LANGSUNG | *: 5.500.000 |
| `L1.9.TUNJANGAN` | Tunjangan tetap per orang | k=TIDAK_LANGSUNG | *: 700.000 |
| `L1.9.HC_DASAR` | Karyawan bulanan yang diisi langsung | k=STAF_PABRIK | *: 16 |
| `L1.9.GAJI_POKOK` | Gaji pokok per orang | k=STAF_PABRIK | *: 7.500.000 |
| `L1.9.TUNJANGAN` | Tunjangan tetap per orang | k=STAF_PABRIK | *: 1.000.000 |
| `L1.9.HC_DASAR` | Karyawan bulanan yang diisi langsung | k=JUAL | *: 10 |
| `L1.9.GAJI_POKOK` | Gaji pokok per orang | k=JUAL | *: 7.000.000 |
| `L1.9.TUNJANGAN` | Tunjangan tetap per orang | k=JUAL | *: 1.500.000 |
| `L1.9.HC_DASAR` | Karyawan bulanan yang diisi langsung | k=UMUM | *: 12 |
| `L1.9.GAJI_POKOK` | Gaji pokok per orang | k=UMUM | *: 9.000.000 |
| `L1.9.TUNJANGAN` | Tunjangan tetap per orang | k=UMUM | *: 2.000.000 |
| `L1.9.TARIF_JAM_HARIAN` | Tarif upah harian per jam | - | *: 25.000 |
| `L1.10.SEWA_KANTOR_DASAR` | Sewa kantor jangka pendek, dasar harga awal | d=keuangan | *: 35.000.000 |
| `L1.10.PROFESIONAL_DASAR` | Jasa profesional, dasar harga awal | d=keuangan | *: 25.000.000 |
| `L1.10.TI_DASAR` | Langganan perangkat lunak dan TI, dasar harga awal | d=keuangan | *: 18.000.000 |
| `L1.10.TI_DASAR` | Langganan perangkat lunak dan TI, dasar harga awal | d=SDM dan umum | *: 4.000.000 |
| `L1.8.KOMISI_PCT` | Komisi penjualan | c=pelanggan spot | *: 0,015 |
| `L1.8.PROMOSI_DASAR` | Promosi dan iklan, dasar harga awal | - | *: 25.000.000 |
| `L1.8.LISTING` | Biaya pajang dan listing | c=pelanggan kontrak | 03: 15.000.000 |
| `L1.14.CKPN_PCT` | Tingkat kerugian kredit | c=pelanggan kontrak | *: 0,01 |
| `L1.14.DSO` | Hari piutang | c=pelanggan kontrak | *: 45 |
| `L1.13.PORSI_KENA_PPN` | Porsi penjualan kena PPN | c=pelanggan kontrak | *: 0,1 |
| `L1.14.CKPN_PCT` | Tingkat kerugian kredit | c=pelanggan spot | *: 0,02 |
| `L1.14.DSO` | Hari piutang | c=pelanggan spot | *: 14 |
| `L1.13.PORSI_KENA_PPN` | Porsi penjualan kena PPN | c=pelanggan spot | *: 0,1 |
| `L1.14.DPO_BAHAN` | Hari utang pemasok bahan | - | *: 14 |
| `L1.14.DPO_LAIN` | Hari utang opex | - | *: 30 |
| `L1.14.UM_PELANGGAN` | Uang muka pelanggan | c=pelanggan spot | 01: 120.000.000; 02: 90.000.000; 03: 140.000.000 |
| `L1.14.UM_PEMASOK` | Uang muka pemasok | - | 01: 250.000.000; 02: 200.000.000; 03: 300.000.000 |
| `L1.11.TUJUAN` | Tujuan beban penyusutan | a=armada pickup | *: PABRIK |
| `L1.11.UMUR` | Umur manfaat | a=armada pickup | *: 96 |
| `L1.11.NILAI_SISA` | Nilai sisa | a=armada pickup | *: 560.000.000 |
| `L1.11.TGL` | Tanggal perolehan aset lama | a=armada pickup | *: 2024-01 |
| `L1.11.HARGA_AWAL` | Harga perolehan saldo awal | a=armada pickup | *: 2.800.000.000 |
| `L1.11.AKUM_AWAL` | Akumulasi penyusutan saldo awal | a=armada pickup | *: 875.000.000 |
| `L1.11.TUJUAN` | Tujuan beban penyusutan | a=bangunan gudang konsolidasi | *: PABRIK |
| `L1.11.UMUR` | Umur manfaat | a=bangunan gudang konsolidasi | *: 240 |
| `L1.11.TGL` | Tanggal perolehan aset lama | a=bangunan gudang konsolidasi | *: 2021-01 |
| `L1.11.HARGA_AWAL` | Harga perolehan saldo awal | a=bangunan gudang konsolidasi | *: 6.000.000.000 |
| `L1.11.AKUM_AWAL` | Akumulasi penyusutan saldo awal | a=bangunan gudang konsolidasi | *: 1.800.000.000 |
| `L1.11.TUJUAN` | Tujuan beban penyusutan | a=forklift dan rak gudang | *: PABRIK |
| `L1.11.UMUR` | Umur manfaat | a=forklift dan rak gudang | *: 96 |
| `L1.11.NILAI_SISA` | Nilai sisa | a=forklift dan rak gudang | *: 120.000.000 |
| `L1.11.TGL` | Tanggal perolehan aset lama | a=forklift dan rak gudang | *: 2023-07 |
| `L1.11.HARGA_AWAL` | Harga perolehan saldo awal | a=forklift dan rak gudang | *: 1.200.000.000 |
| `L1.11.AKUM_AWAL` | Akumulasi penyusutan saldo awal | a=forklift dan rak gudang | *: 506.250.000 |
| `L1.11.TUJUAN` | Tujuan beban penyusutan | a=forklift baru | *: PABRIK |
| `L1.11.UMUR` | Umur manfaat | a=forklift baru | *: 96 |
| `L1.11.NILAI_SISA` | Nilai sisa | a=forklift baru | *: 45.000.000 |
| `L1.11.TUJUAN` | Tujuan beban penyusutan | a=kendaraan pemasaran | *: JUAL |
| `L1.11.UMUR` | Umur manfaat | a=kendaraan pemasaran | *: 96 |
| `L1.11.NILAI_SISA` | Nilai sisa | a=kendaraan pemasaran | *: 48.000.000 |
| `L1.11.TGL` | Tanggal perolehan aset lama | a=kendaraan pemasaran | *: 2023-01 |
| `L1.11.HARGA_AWAL` | Harga perolehan saldo awal | a=kendaraan pemasaran | *: 240.000.000 |
| `L1.11.AKUM_AWAL` | Akumulasi penyusutan saldo awal | a=kendaraan pemasaran | *: 96.000.000 |
| `L1.11.TUJUAN` | Tujuan beban penyusutan | a=peralatan kantor dan sistem | *: UMUM |
| `L1.11.UMUR` | Umur manfaat | a=peralatan kantor dan sistem | *: 48 |
| `L1.11.TGL` | Tanggal perolehan aset lama | a=peralatan kantor dan sistem | *: 2025-01 |
| `L1.11.HARGA_AWAL` | Harga perolehan saldo awal | a=peralatan kantor dan sistem | *: 720.000.000 |
| `L1.11.AKUM_AWAL` | Akumulasi penyusutan saldo awal | a=peralatan kantor dan sistem | *: 360.000.000 |
| `L1.11.CAPEX` | Pembayaran capex | a=forklift baru | 02: 450.000.000 |
| `L1.11.BULAN_SIAP` | Bulan siap pakai | a=forklift baru | *: 2027-02 |
| `L1.11.BULAN_LEPAS` | Bulan pelepasan | a=kendaraan pemasaran | *: 2027-03 |
| `L1.11.HASIL_JUAL` | Hasil pelepasan | a=kendaraan pemasaran | 03: 150.000.000 |
| `L1.12.TUJUAN_SEWA` | Tujuan beban sewa | l=perluasan gudang konsolidasi | *: PABRIK |
| `L1.12.MULAI_SEWA` | Bulan mulai sewa | l=perluasan gudang konsolidasi | *: 2027-02 |
| `L1.12.MASA_SEWA` | Masa sewa | l=perluasan gudang konsolidasi | *: 36 |
| `L1.12.DISKONTO` | Suku bunga inkremental tahunan | l=perluasan gudang konsolidasi | *: 0,11 |
| `L1.12.BAYAR_SEWA` | Pembayaran sewa | l=perluasan gudang konsolidasi | 02: 40.000.000; 03: 40.000.000 |
| `L1.12.CAIR` | Pencairan pinjaman berjangka | f=kredit investasi | 02: 400.000.000 |
| `L1.12.ANGSURAN` | Angsuran pokok | f=kredit investasi | 01: 100.000.000; 02: 100.000.000; 03: 110.000.000 |
| `L1.12.PLAFON` | Plafon fasilitas | f=rekening koran | *: 3.000.000.000 |
| `L1.12.KAS_MIN` | Saldo kas minimum | - | *: 2.000.000.000 |
| `L1.13.RUGI_FISKAL_AWAL` | Rugi fiskal dapat dikompensasi | - | *: 0 |
| `L1.13.PPH25` | Angsuran PPh 25 | - | 01: 70.000.000; 02: 70.000.000; 03: 70.000.000 |
| `L1.13.PAJAK_TANGGUHAN_SALDO` | Aset (liabilitas) pajak tangguhan neto | - | 01: 14.000.000; 02: 12.000.000; 03: 10.000.000 |
| `L1.13.BAYAR_PPH29` | Pelunasan PPh 29 | - | 03: 45.000.000 |
| `L1.13.DIVIDEN` | Dividen dibayar | - | 03: 800.000.000 |
| `L2.E6.LAYANAN_HARI` | Layanan per unit-hari siap | v=pickup dan trucking lokal | *: 1,3 |
| `L2.E6.AWAK_UNIT` | Awak per unit siap | v=pickup dan trucking lokal | *: 1 |
| `L2.E6.HARI_LIBUR_JALAN` | Hari libur yang tetap beroperasi | v=pickup dan trucking lokal | *: 2 |
| `L2.E6.HARI_OFF` | Hari tidak siap per unit | v=pickup dan trucking lokal | 01: 1; 02: 1; 03: 1,5 |
| `L2.E6.HC_HARIAN` | Pekerja harian dan borongan | - | *: 2 |
| `L2.E6.JARAK_LAYANAN` | Aktivitas bermuatan per layanan | v=pickup dan trucking lokal, c=pelanggan kontrak | *: 45 |
| `L2.E6.JARAK_LAYANAN` | Aktivitas bermuatan per layanan | v=pickup dan trucking lokal, c=pelanggan spot | *: 55 |
| `L2.E6.KOSONG_PCT` | Porsi aktivitas tanpa muatan | v=pickup dan trucking lokal | *: 0,4 |
| `L2.E6.UJ_LAYANAN` | Uang jalan per layanan | v=pickup dan trucking lokal, c=pelanggan kontrak | *: 60.000 |
| `L2.E6.UJ_LAYANAN` | Uang jalan per layanan | v=pickup dan trucking lokal, c=pelanggan spot | *: 75.000 |
| `L2.E6.RUTE_LAYANAN` | Biaya rute per layanan | v=pickup dan trucking lokal, c=pelanggan spot | *: 25.000 |
| `L2.E6.HARI_KASBON` | Hari uang jalan belum dipertanggungjawabkan | - | *: 3 |
| `L2.E6.JAM_ORANG_LAYANAN` | Jam awak harian per layanan | v=pickup dan trucking lokal, c=pelanggan spot | *: 1 |
| `L2.E6.PREMI_LAYANAN` | Premi atau borongan awak per layanan | v=pickup dan trucking lokal, c=pelanggan kontrak | *: 15.000 |
| `L2.E6.PREMI_LAYANAN` | Premi atau borongan awak per layanan | v=pickup dan trucking lokal, c=pelanggan spot | *: 20.000 |
| `L2.E6.DISKON_PCT` | Potongan kontrak | v=laut FCL, c=pelanggan kontrak | *: 0,02 |
| `L2.E6.DISKON_PCT` | Potongan kontrak | v=udara, c=pelanggan kontrak | *: 0,01 |
| `L2.E6.KLAIM_PCT` | Klaim pelanggan atas muatan | v=udara, c=pelanggan spot | *: 0,003 |
| `L2.E6.JAM_LEWAT` | Jam melewati waktu bebas per layanan | v=laut FCL, c=pelanggan spot | *: 1 |
| `L2.E6.TARIF_JAM_LEWAT` | Tarif per jam melewati waktu bebas | v=laut FCL, c=pelanggan spot | *: 900.000 |
| `L2.E6.BEBAN_JUAL_LAIN` | Beban penjualan khusus | c=pelanggan spot | 01: 18.000.000; 02: 14.000.000; 03: 20.000.000 |
| `L2.E6.STANDAR` | Pemakaian standar per satuan aktivitas | v=pickup dan trucking lokal, m=solar | *: 0,12 |
| `L2.E6.STANDAR` | Pemakaian standar per satuan aktivitas | v=pickup dan trucking lokal, m=pelumas dan ban | *: 0,004 |
| `L2.E6.SELISIH_PAKAI` | Selisih pemakaian terhadap standar | m=solar | *: 0,02 |
| `L2.E6.HARGA_LOKAL` | Harga beli rupiah | m=solar | 01: 12.800; 02: 12.800; 03: 13.200 |
| `L2.E6.HARGA_LOKAL` | Harga beli rupiah | m=pelumas dan ban | *: 60.000 |
| `L2.E6.PORSI_ENERGI` | Porsi harga yang mengikuti harga energi | m=solar | *: 1 |
| `L2.E6.DIO_INPUT` | Hari stok input | m=solar | *: 4 |
| `L2.E6.DIO_INPUT` | Hari stok input | m=pelumas dan ban | *: 25 |
| `L2.E6.SERVIS_KM` | Servis dan suku cadang per satuan aktivitas | v=pickup dan trucking lokal | *: 250 |
| `L2.E6.SERVIS_BULAN_UNIT` | Servis tetap per unit per bulan | v=pickup dan trucking lokal | *: 400.000 |
| `L2.E6.DARURAT` | Biaya perbaikan darurat dan kerusakan | v=pickup dan trucking lokal | 02: 6.000.000 |
| `L2.E6.KLAIM_PULIH_PCT` | Porsi biaya kerusakan yang diklaim dan pulih | v=pickup dan trucking lokal | *: 0,5 |
| `L2.E6.HARI_KLAIM` | Hari proses klaim sampai diterima | - | *: 45 |
| `L2.E6.PREMI_UNIT_TAHUN` | Premi asuransi per unit per tahun | v=pickup dan trucking lokal | *: 7.200.000 |
| `L2.E6.POOL_IZIN_DASAR` | Izin, uji berkala, dan pajak kendaraan, dasar harga awal | - | *: 28.000.000 |
| `L2.E6.POOL_BENGKEL_DASAR` | Pemeliharaan pool dan bengkel, dasar harga awal | - | *: 9.000.000 |
| `L2.E6.POOL_TELEMATIKA_DASAR` | Telematika dan pelacakan, dasar harga awal | - | *: 22.000.000 |
| `L2.E6.POOL_UTILITAS_DASAR` | Utilitas pool, dasar harga awal | - | *: 14.000.000 |
| `L2.E6.POOL_RT_DASAR` | Rumah tangga pool, dasar harga awal | - | *: 9.000.000 |
| `L2.E6.POOL_BENGKEL_TARIF` | Pemeliharaan pool dan bengkel, tarif per satuan basis | - | *: 15.000 |
| `L2.E6.POOL_UTILITAS_TARIF` | Utilitas pool, tarif per satuan basis | - | 01: 4.000; 02: 4.000; 03: 4.500 |
| `L2.E6.POOL_VAR_PCT` | Porsi variabel pool | g=sdm tidak langsung | *: 0,2 |
| `L2.E6.POOL_VAR_PCT` | Porsi variabel pool | g=pemeliharaan armada | *: 0,4 |
| `L2.E6.POOL_VAR_PCT` | Porsi variabel pool | g=utilitas operasi | *: 0,5 |
| `L2.E6.KAP_NORMAL` | Utilisasi kapasitas normal | - | *: 0,8 |
| `L3.OPS39.PORSI_BERSAMA_FREIGHT` | Porsi biaya bersama operasi freight | - | *: 0,45 |
| `L3.OPS39.PEMENUHAN_KONSOL` | Porsi kargo konsolidasi yang ditangani | c=pelanggan kontrak | *: 0,95 |
| `L3.OPS39.PEMENUHAN_KONSOL` | Porsi kargo konsolidasi yang ditangani | c=pelanggan spot | *: 0,9 |
| `L3.OPS39.JAM_HANDLING` | Jam handling per unit konsolidasi per aktivitas | p=kargo konsolidasi, s=terima dan cek | *: 0,35 |
| `L3.OPS39.BOBOT_MASUK_GUDANG` | Porsi arus masuk per aktivitas | s=terima dan cek | *: 1 |
| `L3.OPS39.LINI_GUDANG` | Titik kerja per aktivitas | s=terima dan cek | *: 2 |
| `L3.OPS39.KAP_JAM_GUDANG` | Kapasitas per jam per titik kerja | s=terima dan cek | *: 2,6 |
| `L3.OPS39.JAM_SHIFT_GUDANG` | Jam efektif per shift | s=terima dan cek | *: 7 |
| `L3.OPS39.SHIFT_GUDANG` | Shift per hari | s=terima dan cek | *: 1 |
| `L3.OPS39.ORANG_PER_TITIK` | Operator per titik kerja | s=terima dan cek | *: 3 |
| `L3.OPS39.JAM_HANDLING` | Jam handling per unit konsolidasi per aktivitas | p=kargo konsolidasi, s=simpan dan konsolidasi | *: 0,2 |
| `L3.OPS39.BOBOT_MASUK_GUDANG` | Porsi arus masuk per aktivitas | s=simpan dan konsolidasi | *: 0,5 |
| `L3.OPS39.BOBOT_KELUAR_GUDANG` | Porsi arus keluar per aktivitas | s=simpan dan konsolidasi | *: 0,5 |
| `L3.OPS39.LINI_GUDANG` | Titik kerja per aktivitas | s=simpan dan konsolidasi | *: 2 |
| `L3.OPS39.KAP_JAM_GUDANG` | Kapasitas per jam per titik kerja | s=simpan dan konsolidasi | *: 4 |
| `L3.OPS39.JAM_SHIFT_GUDANG` | Jam efektif per shift | s=simpan dan konsolidasi | *: 7 |
| `L3.OPS39.SHIFT_GUDANG` | Shift per hari | s=simpan dan konsolidasi | *: 1 |
| `L3.OPS39.ORANG_PER_TITIK` | Operator per titik kerja | s=simpan dan konsolidasi | *: 3 |
| `L3.OPS39.JAM_HANDLING` | Jam handling per unit konsolidasi per aktivitas | p=kargo konsolidasi, s=stuffing dan muat | *: 0,45 |
| `L3.OPS39.BOBOT_KELUAR_GUDANG` | Porsi arus keluar per aktivitas | s=stuffing dan muat | *: 1 |
| `L3.OPS39.LINI_GUDANG` | Titik kerja per aktivitas | s=stuffing dan muat | *: 2 |
| `L3.OPS39.KAP_JAM_GUDANG` | Kapasitas per jam per titik kerja | s=stuffing dan muat | *: 2,9 |
| `L3.OPS39.JAM_SHIFT_GUDANG` | Jam efektif per shift | s=stuffing dan muat | *: 7 |
| `L3.OPS39.SHIFT_GUDANG` | Shift per hari | s=stuffing dan muat | *: 1 |
| `L3.OPS39.ORANG_PER_TITIK` | Operator per titik kerja | s=stuffing dan muat | *: 4 |
| `L3.OPS39.LISTRIK_GUDANG` | Listrik gudang konsolidasi | - | *: 16.000.000 |
| `L3.OPS39.PEML_GUDANG` | Pemeliharaan gudang | - | *: 7.000.000 |
| `L3.OPS39.KEAMANAN_GUDANG` | Keamanan dan kebersihan gudang | - | *: 12.000.000 |
| `L3.OPS39.ASURANSI_GUDANG` | Asuransi gudang dan kargo | - | *: 9.000.000 |
| `L3.OPS39.UTIL_NORMAL_GUDANG` | Utilisasi normal gudang | - | *: 0,8 |
| `L3.OPS39.PORSI_KEPABEANAN` | Porsi shipment yang memakai jasa kepabeanan | - | *: 0,55 |
| `L3.OPS39.PORSI_AGEN` | Porsi shipment yang memakai agen tujuan | - | *: 0,3 |
| `L3.OPS39.TARIF_JASA` | Tarif jasa pendukung | v=jasa kepabeanan dan dokumen | *: 1.500.000 |
| `L3.OPS39.BIAYA_JASA` | Biaya langsung jasa: behandle, pelabuhan, agen | v=jasa kepabeanan dan dokumen | *: 650.000 |
| `L3.OPS39.TARIF_JASA` | Tarif jasa pendukung | v=jasa agen tujuan | *: 1.100.000 |
| `L3.OPS39.BIAYA_JASA` | Biaya langsung jasa: behandle, pelabuhan, agen | v=jasa agen tujuan | *: 700.000 |
| `L3.OPS39.TARIF_JASA` | Tarif jasa pendukung | v=jasa handling konsolidasi | *: 160.000 |
| `L3.OPS39.BIAYA_JASA` | Biaya langsung jasa: behandle, pelabuhan, agen | v=jasa handling konsolidasi | *: 35.000 |
| `L3.OPS39.PORSI_BERSAMA_GUDANG_KONSOL` | Porsi biaya bersama gudang konsolidasi dan jasa | - | *: 0,55 |
| `L2.E1.HENTI_PCT` | Waktu henti dan antrean | s=terima dan cek | *: 0,05 |
| `L2.E1.HENTI_PCT` | Waktu henti dan antrean | s=stuffing dan muat | *: 0,08 |
| `L2.E1.JAM_MESIN_UNIT` | Jam alat angkut dan peralatan per unit | p=kargo konsolidasi, s=terima dan cek | *: 0,15 |
| `L2.E1.JAM_MESIN_UNIT` | Jam alat angkut dan peralatan per unit | p=kargo konsolidasi, s=simpan dan konsolidasi | *: 0,1 |
| `L2.E1.JAM_MESIN_UNIT` | Jam alat angkut dan peralatan per unit | p=kargo konsolidasi, s=stuffing dan muat | *: 0,2 |
| `L2.E1.HC_HARIAN` | Pekerja harian dan borongan | - | *: 3 |
| `L2.E1.TARIF_BORONG` | Tarif borongan per unit ditangani | s=stuffing dan muat | *: 9.000 |
| `L2.E1.RUANG_UNIT` | Ruang simpan per unit | p=kargo konsolidasi | *: 1,25 |
| `L2.E1.KAP_RUANG` | Kapasitas ruang simpan | - | *: 450 |
| `L2.E1.LUAS_PRODUK` | Luas area per produk | p=kargo konsolidasi | *: 1.800 |
| `L2.E1.SIKLUS_PESAN` | Siklus pemesanan | p=kargo konsolidasi | *: 4 |
| `L2.E1.SELISIH_TERIMA_PCT` | Barang kurang atau rusak saat terima | p=kargo konsolidasi | *: 0,002 |
| `L2.E1.POOL_AIR_DASAR` | Air dan utilitas gudang, dasar harga awal | - | *: 3.000.000 |
| `L2.E1.POOL_PEML_ALAT_DASAR` | Pemeliharaan alat angkut dan rak, dasar harga awal | - | *: 6.000.000 |
| `L2.E1.POOL_MUTU_DASAR` | Pengendalian mutu, tanggal kedaluwarsa, dan opname, dasar harga awal | - | *: 4.000.000 |
| `L2.E1.POOL_LISTRIK_TARIF` | Listrik gudang dan toko, tarif per satuan basis | - | *: 12.000 |
| `L2.E1.POOL_AIR_TARIF` | Air dan utilitas gudang, tarif per satuan basis | - | *: 1.500 |
| `L2.E1.POOL_PEML_ALAT_TARIF` | Pemeliharaan alat angkut dan rak, tarif per satuan basis | - | *: 9.000 |
| `L2.E1.POOL_VAR_PCT` | Porsi variabel pool | g=SDM tidak langsung | *: 0,2 |
| `L2.E1.POOL_VAR_PCT` | Porsi variabel pool | g=listrik | *: 0,5 |
| `L2.E1.POOL_VAR_PCT` | Porsi variabel pool | g=air dan utilitas | *: 0,5 |
| `L2.E1.POOL_VAR_PCT` | Porsi variabel pool | g=pemeliharaan alat | *: 0,4 |
| `L3.OPS39.TALANGAN_BULAN` | Bea dan pajak dibayar atas nama pelanggan per bulan | - | 01: 950.000.000; 02: 760.000.000; 03: 1.050.000.000 |
| `L3.OPS39.HARI_TAGIH_TALANGAN` | Hari tagih talangan | - | *: 18 |
| `L3.OPS39.PORSI_BELUM_TAGIH` | Porsi biaya carrier ditutup tanpa tagihan | - | *: 0,08 |

### 2.4 Neraca pembuka 31 Desember 2026

| Akun | Debit (kredit) |
|---|---|
| KAS | 4.200.000.000 |
| PIUTANG | 7.850.000.000 |
| CKPN | -88.000.000 |
| PIUTANG_TALANGAN | 560.000.000 |
| ARM_PERS_OPS | 19.800.000 |
| ARM_UM_OPS | 2.500.000 |
| ASET_TETAP | 10.960.000.000 |
| AKUM | -3.637.250.000 |
| UTANG_BANK | -2.500.000.000 |
| PREPAID | 6.000.000 |
| AKRUAL | -220.000.000 |
| PROVISI | -20.000.000 |
| UTANG_USAHA | -8.000.000 |
| UTANG_LAIN | -5.200.000.000 |
| UM_JUAL | -100.000.000 |
| UM_BELI | 220.000.000 |
| UTANG_GAJI | -70.864.516 |
| UTANG_BPJS | -23.385.291 |
| UTANG_THR | -411.900.000 |
| UTANG_BONUS | -137.300.000 |
| LIAB_IMBALAN | -380.000.000 |
| UTANG_PPN | -45.000.000 |
| UTANG_PPH | -50.000.000 |
| ASET_PAJAK_TANGGUHAN | 15.000.000 |
| MODAL | -8.000.000.000 |
| SALDO_LABA | -2.941.600.193 |

Jumlah 0. Aset 20.108.050.000 = liabilitas 9.166.449.807 + ekuitas 10.941.600.193. Aset modal kerja pembuka 8.570.300.000; liabilitas modal kerja pembuka 6.666.449.807.

## 3. Hitungan Januari 2027 (31 hari, 26 hari kerja, indeks inflasi 1,004, indeks upah 1,05)

### 3.1 Pendapatan freight (K-10 sampai K-16)

| Moda | Kanal | Berat ditagih = max(aktual; volumetrik) | Shipment × tarif per shipment = tarif dasar | Tambahan | Jam lewat | Potongan | Klaim | Neto |
|---|---|---|---|---|---|---|---|---|
| laut FCL | pelanggan kontrak | max(18.000; 0) = 18.000 | 60 × 36.000.000 = 2.160.000.000 | 27.000.000 | 0 | 43.200.000 | 0 | 2.143.800.000 |
| laut FCL | pelanggan spot | max(16.500; 0) = 16.500 | 24 × 37.950.000 = 910.800.000 | 15.600.000 | 21.600.000 | 0 | 0 | 948.000.000 |
| laut LCL konsolidasi | pelanggan kontrak | max(1.800; 4.000) = 4.000 | 140 × 2.080.000 = 291.200.000 | 21.000.000 | 0 | 0 | 0 | 312.200.000 |
| laut LCL konsolidasi | pelanggan spot | max(1.500; 3.200) = 3.200 | 90 × 1.920.000 = 172.800.000 | 18.000.000 | 0 | 0 | 0 | 190.800.000 |
| udara | pelanggan kontrak | max(260; 250,5) = 260 | 70 × 11.960.000 = 837.200.000 | 17.500.000 | 0 | 8.372.000 | 0 | 846.328.000 |
| udara | pelanggan spot | max(180; 267,2) = 267,2 | 40 × 13.894.400 = 555.776.000 | 12.000.000 | 0 | 0 | 1.667.328 | 566.108.672 |
| darat dan domestik | pelanggan kontrak | max(3.200; 3.000) = 3.200 | 110 × 4.000.000 = 440.000.000 | 0 | 0 | 0 | 0 | 440.000.000 |
| darat dan domestik | pelanggan spot | max(2.600; 3.500) = 3.500 | 50 × 4.900.000 = 245.000.000 | 5.000.000 | 0 | 0 | 0 | 250.000.000 |
| pickup dan trucking lokal | pelanggan kontrak | max(2.000; 1.600) = 2.000 | 260 × 1.300.000 = 338.000.000 | 0 | 0 | 0 | 0 | 338.000.000 |
| pickup dan trucking lokal | pelanggan spot | max(1.600; 1.800) = 1.800 | 120 × 1.350.000 = 162.000.000 | 0 | 0 | 0 | 0 | 162.000.000 |

Neto per kanal: kontrak 4.080.328.000; spot 2.116.908.672; jumlah **6.197.236.672**.

### 3.2 Beban carrier dan vendor (K-12, K-25)

| Moda | Kanal | Shipment vendor × buy rate per shipment | Sendiri |
|---|---|---|---|
| laut FCL | pelanggan kontrak | 60 × 30.960.000 = 1.857.600.000 | 0 |
| laut FCL | pelanggan spot | 24 × 29.700.000 = 712.800.000 | 0 |
| laut LCL konsolidasi | pelanggan kontrak | 140 × 1.520.000 = 212.800.000 | 0 |
| laut LCL konsolidasi | pelanggan spot | 90 × 1.216.000 = 109.440.000 | 0 |
| udara | pelanggan kontrak | 70 × 10.270.000 = 718.900.000 | 0 |
| udara | pelanggan spot | 40 × 10.955.200 = 438.208.000 | 0 |
| darat dan domestik | pelanggan kontrak | 110 × 3.264.000 = 359.040.000 | 0 |
| darat dan domestik | pelanggan spot | 50 × 3.710.000 = 185.500.000 | 0 |
| pickup dan trucking lokal | pelanggan kontrak | 91 × 1.120.000 = 101.920.000 | 169 |
| pickup dan trucking lokal | pelanggan spot | 60 × 1.044.000 = 62.640.000 | 60 |

Jumlah beban carrier dan vendor **4.758.848.000**.

### 3.3 Armada pickup (K-18 sampai K-24, K-26, K-27)

- Hari siap 27; unit-hari siap 8 × 27 = 216. Unit-hari terpakai 229 ÷ 1,3 = 176,1538. Utilisasi 0,8155; faktor serap min(1; 0,8155 ÷ 0,80) = 1.
- Km bermuatan 10.905 ÷ (1 − 0,4) = km total 18.175.
- solar: pakai 2.224,62; target 1.739,355 × 4 ÷ 31 = 224,4329; beli 2.224,62 + 224,4329 − 1.200 = 1.249,0529 × 12.800 = 15.987.877; rata-rata (15.000.000 + 15.987.877) ÷ (1.200 + 1.249,0529) = 12.653,0044; beban 28.148.127; saldo 2.839.751.
- pelumas dan ban: pakai 72,7; target 56,8417 × 25 ÷ 31 = 45,8401; beli 72,7 + 45,8401 − 80 = 38,5401 × 60.000 = 2.312.403; rata-rata (4.800.000 + 2.312.403) ÷ (80 + 38,5401) = 60.000; beban 4.362.000; saldo 2.750.403.
- Uang jalan 14.698.560; biaya rute 1.506.000; kasbon 14.698.560 × 3 ÷ 31 = 1.422.441. Uang jalan tidak berakrual, tidak berutang, dan tidak berPPN masukan.
- Servis (18.175 × 250 + 8 × 400.000) × 1,004 = 7.774.725. Perbaikan darurat 0; klaim pulih 0; piutang klaim = klaim bulan ini min(0; 0 × 45 ÷ 31) = 0 + sisa klaim bulan lalu min(0; 0 × 14 ÷ hari kalender) = 0; jumlah 0.

### 3.4 Gudang dan jasa (K-150, K-110, K-122, K-120, K-121, K-111, K-151)

- M3 konsolidasi: kontrak 560, spot 288. M3 keluar × 95% dan 90%: 532 + 259,2 = 791,2.
- Target isi 558,56 × 4 ÷ 31 = 72,0723; kebutuhan 791,2 + 72,0723 − 95 = 768,2723; diterima ÷ 0,998 = 769,8119; isi akhir 72,0723.

| Aktivitas | Jam tersedia | Kapasitas m3 | M3 ditangani | Jam alat | Jam orang | Jam orang tersedia | Rasio alat / m3 / orang | Utilisasi |
|---|---|---|---|---|---|---|---|---|
| terima dan cek | 345,8 | 899,08 | 769,8119 | 115,4718 | 269,4342 | 1.092 | 0,3339 / 0,8562 / 0,2467 | 0,8562 |
| simpan dan konsolidasi | 364 | 1.456 | 780,5059 | 78,0506 | 156,1012 | 1.092 | 0,2144 / 0,5361 / 0,1429 | 0,5361 |
| stuffing dan muat | 334,88 | 971,15 | 791,2 | 158,24 | 356,04 | 1.456 | 0,4725 / 0,8147 / 0,2445 | 0,8147 |

Utilisasi penentu 0,8562; ruang 72,0723 × 1,25 ÷ 450 = 0,2002; faktor serap 1. Jam alat 351,7624; jam orang 781,5753.

| Jasa | Volume × tarif = pendapatan | Volume × biaya × indeks = beban pokok |
|---|---|---|
| jasa kepabeanan dan dokumen | 233,2 × 1.500.000 = 349.800.000 | 233,2 × 650.000 × 1,004 = 152.186.320 |
| jasa agen tujuan | 175,2 × 1.100.000 = 192.720.000 | 175,2 × 700.000 × 1,004 = 123.130.560 |
| jasa handling konsolidasi | 791,2 × 160.000 = 126.592.000 | 791,2 × 35.000 × 1,004 = 27.802.768 |

Jumlah pendapatan jasa **669.112.000**; beban pokok jasa 303.119.648.

### 3.5 SDM (K-50 sampai K-58)

Upah harian E6: (60 jam × 25.000 + premi 3.735.000) × 1,05 = 5.496.750. Borongan E1: 791,2 × 9.000 × 1,05 = 7.476.840.

| Kelompok | Orang × dasar upah × (1 + lembur) | Upah harian | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR | Utang bonus |
|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 30 × 5.565.000 × 1,1 = 183.645.000 | 12.973.590 | 13.912.500 | 6.956.250 | 17.596.530 | 235.083.870 | 31.712.676 | 5.676.300 | 133.162.500 | 46.706.250 |
| TIDAK_LANGSUNG | 6 × 6.510.000 × 1,05 = 41.013.000 | 0 | 3.255.000 | 1.627.500 | 4.116.924 | 50.012.424 | 6.615.000 | 1.328.040 | 31.155.000 | 10.927.500 |
| STAF_PABRIK | 16 × 8.925.000 × 1 = 142.800.000 | 0 | 11.900.000 | 11.900.000 | 15.051.120 | 181.651.120 | 23.032.258 | 4.855.200 | 113.900.000 | 45.900.000 |
| JUAL | 10 × 8.925.000 × 1 = 89.250.000 | 0 | 7.437.500 | 7.437.500 | 9.406.950 | 113.531.950 | 14.395.161 | 3.034.500 | 71.187.500 | 28.687.500 |
| UMUM | 12 × 11.550.000 × 1 = 138.600.000 | 0 | 11.550.000 | 11.550.000 | 14.236.440 | 175.936.440 | 22.354.839 | 4.592.400 | 110.550.000 | 44.550.000 |

### 3.6 Aset tetap, sewa, biaya dibayar di muka (K-60 sampai K-65)

| Aset | Tujuan | Harga awal | Belanja | Penyusutan | Harga akhir | Akumulasi akhir | Laba pelepasan |
|---|---|---|---|---|---|---|---|
| armada pickup | PABRIK | 2.800.000.000 | 0 | 23.333.333 | 2.800.000.000 | 898.333.333 | 0 |
| bangunan gudang konsolidasi | PABRIK | 6.000.000.000 | 0 | 25.000.000 | 6.000.000.000 | 1.825.000.000 | 0 |
| forklift dan rak gudang | PABRIK | 1.200.000.000 | 0 | 11.250.000 | 1.200.000.000 | 517.500.000 | 0 |
| forklift baru | PABRIK | 0 | 0 | 0 | 0 | 0 | 0 |
| kendaraan pemasaran | JUAL | 240.000.000 | 0 | 2.000.000 | 240.000.000 | 98.000.000 | 0 |
| peralatan kantor dan sistem | UMUM | 720.000.000 | 0 | 15.000.000 | 720.000.000 | 375.000.000 | 0 |

- Sewa: tambah 0 (36 pembayaran 40.000.000 di muka, 11% ÷ 12 per bulan); bunga 0; bayar 0; pokok 0; liabilitas 0; penyusutan 0; aset hak guna 0.
- Dibayar di muka: 6.000.000 + 24.000.000 − (3.000.000 + 2.000.000) = 25.000.000.

### 3.7 Pool dan beban pokok (K-29 sampai K-37, K-129 sampai K-137, K-152)

Biaya bersama: LANGSUNG 235.083.870; TIDAK_LANGSUNG 50.012.424; STAF_PABRIK 181.651.120; penyusutan PABRIK 59.583.333; jumlah 526.330.747. E6 45%, E1 55%.

| Pool E6 | Bagian dasar | Variabel | Tetap | Tetap terserap | Bagian bertarif |
|---|---|---|---|---|---|
| sdm tidak langsung | 22.505.591 | 4.501.118 | 18.004.473 | 18.004.473 | 0 |
| staf operasi | 81.743.004 | 0 | 81.743.004 | 81.743.004 | 0 |
| penyusutan operasi | 26.812.500 | 0 | 26.812.500 | 26.812.500 | 0 |
| asuransi armada | 4.819.200 | 0 | 4.819.200 | 4.819.200 | 0 |
| izin dan lisensi | 28.112.000 | 0 | 28.112.000 | 28.112.000 | 0 |
| pemeliharaan armada | 9.036.000 | 3.614.400 | 5.421.600 | 5.421.600 | 3.252.960 |
| sistem pelacakan | 22.088.000 | 0 | 22.088.000 | 22.088.000 | 0 |
| utilitas operasi | 14.056.000 | 7.028.000 | 7.028.000 | 7.028.000 | 867.456 |
| rumah tangga operasi | 9.036.000 | 0 | 9.036.000 | 9.036.000 | 0 |
| **jumlah** | 218.208.295 | 15.143.518 | 203.064.777 | 203.064.777 | 4.120.416 |

Beban menganggur E6 = tetap − terserap = 0.

| Pool E1 | Bagian dasar | Variabel | Tetap | Tetap terserap | Bagian bertarif |
|---|---|---|---|---|---|
| SDM tidak langsung | 27.506.833 | 5.501.367 | 22.005.467 | 22.005.467 | 0 |
| staf gudang | 99.908.116 | 0 | 99.908.116 | 99.908.116 | 0 |
| penyusutan gudang | 32.770.833 | 0 | 32.770.833 | 32.770.833 | 0 |
| listrik | 16.064.000 | 8.032.000 | 8.032.000 | 8.032.000 | 4.238.033 |
| air dan utilitas | 3.012.000 | 1.506.000 | 1.506.000 | 1.506.000 | 529.754 |
| pemeliharaan alat | 6.024.000 | 2.409.600 | 3.614.400 | 3.614.400 | 3.178.525 |
| pemeliharaan bangunan | 7.028.000 | 0 | 7.028.000 | 7.028.000 | 0 |
| keamanan dan kebersihan | 12.048.000 | 0 | 12.048.000 | 12.048.000 | 0 |
| mutu dan opname | 4.016.000 | 0 | 4.016.000 | 4.016.000 | 0 |
| asuransi gudang dan kargo | 9.036.000 | 0 | 9.036.000 | 9.036.000 | 0 |
| **jumlah** | 217.413.783 | 17.448.967 | 199.964.816 | 199.964.816 | 7.946.312 |

Beban menganggur E1 = tetap − terserap = 0.

- Beban pokok pickup = upah pengemudi 105.787.742 + solar 28.148.127 + pelumas dan ban 4.362.000 + servis 7.774.725 + darurat 0 + uang jalan 14.698.560 + rute 1.506.000 + vendor 164.560.000 + overhead 222.328.711 = 549.165.864.
- Beban pokok E6 = carrier empat moda 4.594.288.000 + pickup 549.165.864 + menganggur 0 = **5.143.453.864**.
- Beban pokok E1 = upah gudang 129.296.129 + biaya gudang 225.360.095 + menganggur 0 + jasa 303.119.648 = **657.775.871**.
- Overhead tunai E6 = pool 4–9 91.267.616 + servis + rute + carrier + darurat = 4.859.396.341 (tanpa uang jalan, yang dibayar tunai lewat kasbon); E1 = pool 4–10 = 65.174.312.
- GP per kg: laut FCL 179,9172; laut LCL konsolidasi 109,1546; udara 4.402,8258; darat dan domestik 135,6903; pickup dan trucking lokal -34,0484.

### 3.8 Laba rugi (K-41 sampai K-45, K-100, K-83 sampai K-87)

- Pendapatan 6.197.236.672 + 669.112.000 = **6.866.348.672**; beban pokok 5.143.453.864 + 657.775.871 = 5.801.229.735; laba kotor 1.065.118.937.
- Beban penjualan = komisi 31.753.630 + promosi 25.100.000 + listing 0 + SDM 113.531.950 + penyusutan 2.000.000 + kerugian piutang -8.787.105 + khusus engine 18.000.000 = 181.598.475.
- Beban umum = tunai 96.000.000 × 1,004 = 96.384.000 + SDM 175.936.440 + penyusutan 15.000.000 + imbalan kerja 12.000.000 + amortisasi 5.000.000 + alokasi entitas 5.000.000 = 309.320.440.
- Lain-lain = pelepasan 0 + input 0 − provisi 3.000.000 + klaim pulih 0 = -3.000.000. Laba usaha **571.200.022**; penyusutan 76.583.333; EBITDA 647.783.356.
- Beban keuangan = 2.500.000.000 × 10% ÷ 12 = 20.833.333 + revolver 0 + bunga sewa 0 − pendapatan bunga 1.500.000 = 19.333.333. Laba sebelum pajak 551.866.689.
- Penghasilan kena pajak kumulatif 0 + 551.866.689 + 5.000.000 = 556.866.689; × 22% = 122.510.672; pajak kini 122.510.672 − 0 = 122.510.672; tangguhan 1.000.000. Laba bersih **428.356.017**; komprehensif 428.356.017.

### 3.9 PPN dan PPh (K-80 sampai K-84)

- Keluaran = (6.197.236.672 × 10% + 669.112.000) × 11% = 141.771.923.
- Dasar non-bahan = umum 96.384.000 + overhead tunai 4.924.570.653 + promosi 25.100.000 + listing 0 + khusus 18.000.000 = 5.064.054.653. Masukan = (18.300.280 + 5.064.054.653 + 0) × 11% × 90% = 503.153.138.
- Saldo PPN = 45.000.000 + 141.771.923 − 503.153.138 − setoran 45.000.000 = **-361.381.215**.
- Utang PPh = 50.000.000 + 122.510.672 − 70.000.000 − 0 = 102.510.672.

### 3.10 Modal kerja (K-90 sampai K-96)

- Piutang: pelanggan kontrak 4.080.328.000 × 1,011 × 45 ÷ 31 = 5.988.210.399, cadangan 59.882.104; pelanggan spot 2.116.908.672 × 1,011 × 14 ÷ 31 = 966.539.527, cadangan 19.330.791.
- Talangan 950.000.000 × 18 ÷ 31 = 551.612.903.
- Aset modal kerja = 6.954.749.926 − 79.212.895 + persediaan 5.590.154 + kasbon 1.422.441 + klaim 0 + talangan 551.612.903 + uang muka pemasok 250.000.000 + dibayar di muka 25.000.000 = **7.709.162.530**.
- Utang usaha 18.300.280 × 1,099 × 14 ÷ 31 = 9.082.842; utang lain 5.064.054.653 × 1,099 × 30 ÷ 31 = 5.385.867.158; akrual (96.384.000 + 4.924.570.653) × 5 ÷ 31 = 809.831.396.
- Imbalan kerja 380.000.000 + 12.000.000 − 0 + 0 = 392.000.000; provisi 20.000.000 + 3.000.000 − 0 = 23.000.000.
- Liabilitas modal kerja = 9.082.842 + 5.385.867.158 + uang muka 120.000.000 + 809.831.396 + THR 459.955.000 + gaji 98.109.934 + BPJS 19.486.440 + bonus 176.771.250 + 392.000.000 + PPh 102.510.672 + PPN -361.381.215 + 23.000.000 = **7.235.233.477**.

### 3.11 Arus kas (K-103, K-71)

- Operasi = 428.356.017 + 76.583.333 + 1.000.000 − 0 − (7.709.162.530 − 8.570.300.000) + (7.235.233.477 − 6.666.449.807) − 0 = **1.935.860.491**.
- Investasi = 0 − 0 = 0.
- Pendanaan = 0 − 100.000.000 − 0 − 0 = -100.000.000; revolver 0 (kas 6.035.860.491 di atas kas minimum).
- Kas akhir = 4.200.000.000 + 1.835.860.491 = **6.035.860.491**. Metode langsung: 4.200.000.000 + penerimaan 7.924.870.669 − pembayaran 6.089.010.178 = 6.035.860.491.

### 3.12 Neraca (K-102)

- Aset = kas 6.035.860.491 + modal kerja 7.709.162.530 + aset tetap (10.960.000.000 − 3.713.833.333) + hak guna 0 + pajak tangguhan 14.000.000 = **21.005.189.687**.
- Liabilitas = 7.235.233.477 + pinjaman 2.400.000.000 + sewa 0 = 9.635.233.477. Ekuitas = 8.000.000.000 + saldo laba (2.941.600.193 + 428.356.017 − 0) + OCI 0 = 11.369.956.210. Jumlah **21.005.189.687**.

## 4. Hitungan Februari 2027 (28 hari, 24 hari kerja, indeks inflasi 1,010024, indeks upah 1,05)

### 4.1 Pendapatan freight (K-10 sampai K-16)

| Moda | Kanal | Berat ditagih = max(aktual; volumetrik) | Shipment × tarif per shipment = tarif dasar | Tambahan | Jam lewat | Potongan | Klaim | Neto |
|---|---|---|---|---|---|---|---|---|
| laut FCL | pelanggan kontrak | max(18.000; 0) = 18.000 | 46 × 36.000.000 = 1.656.000.000 | 20.700.000 | 0 | 33.120.000 | 0 | 1.643.580.000 |
| laut FCL | pelanggan spot | max(16.500; 0) = 16.500 | 17 × 37.950.000 = 645.150.000 | 11.050.000 | 15.300.000 | 0 | 0 | 671.500.000 |
| laut LCL konsolidasi | pelanggan kontrak | max(1.800; 4.000) = 4.000 | 100 × 2.080.000 = 208.000.000 | 15.000.000 | 0 | 0 | 0 | 223.000.000 |
| laut LCL konsolidasi | pelanggan spot | max(1.500; 3.200) = 3.200 | 62 × 1.920.000 = 119.040.000 | 12.400.000 | 0 | 0 | 0 | 131.440.000 |
| udara | pelanggan kontrak | max(260; 250,5) = 260 | 58 × 11.960.000 = 693.680.000 | 14.500.000 | 0 | 6.936.800 | 0 | 701.243.200 |
| udara | pelanggan spot | max(180; 267,2) = 267,2 | 30 × 13.894.400 = 416.832.000 | 9.000.000 | 0 | 0 | 1.250.496 | 424.581.504 |
| darat dan domestik | pelanggan kontrak | max(3.200; 3.000) = 3.200 | 88 × 4.000.000 = 352.000.000 | 0 | 0 | 0 | 0 | 352.000.000 |
| darat dan domestik | pelanggan spot | max(2.600; 3.500) = 3.500 | 38 × 4.900.000 = 186.200.000 | 3.800.000 | 0 | 0 | 0 | 190.000.000 |
| pickup dan trucking lokal | pelanggan kontrak | max(2.000; 1.600) = 2.000 | 205 × 1.300.000 = 266.500.000 | 0 | 0 | 0 | 0 | 266.500.000 |
| pickup dan trucking lokal | pelanggan spot | max(1.600; 1.800) = 1.800 | 92 × 1.350.000 = 124.200.000 | 0 | 0 | 0 | 0 | 124.200.000 |

Neto per kanal: kontrak 3.186.323.200; spot 1.541.721.504; jumlah **4.728.044.704**.

### 4.2 Beban carrier dan vendor (K-12, K-25)

| Moda | Kanal | Shipment vendor × buy rate per shipment | Sendiri |
|---|---|---|---|
| laut FCL | pelanggan kontrak | 46 × 30.960.000 = 1.424.160.000 | 0 |
| laut FCL | pelanggan spot | 17 × 29.700.000 = 504.900.000 | 0 |
| laut LCL konsolidasi | pelanggan kontrak | 100 × 1.520.000 = 152.000.000 | 0 |
| laut LCL konsolidasi | pelanggan spot | 62 × 1.216.000 = 75.392.000 | 0 |
| udara | pelanggan kontrak | 58 × 10.270.000 = 595.660.000 | 0 |
| udara | pelanggan spot | 30 × 10.955.200 = 328.656.000 | 0 |
| darat dan domestik | pelanggan kontrak | 88 × 3.264.000 = 287.232.000 | 0 |
| darat dan domestik | pelanggan spot | 38 × 3.710.000 = 140.980.000 | 0 |
| pickup dan trucking lokal | pelanggan kontrak | 71,75 × 1.120.000 = 80.360.000 | 133,25 |
| pickup dan trucking lokal | pelanggan spot | 46 × 1.044.000 = 48.024.000 | 46 |

Jumlah beban carrier dan vendor **3.637.364.000**.

### 4.3 Armada pickup (K-18 sampai K-24, K-26, K-27)

- Hari siap 25; unit-hari siap 8 × 25 = 200. Unit-hari terpakai 179,25 ÷ 1,3 = 137,8846. Utilisasi 0,6894; faktor serap min(1; 0,6894 ÷ 0,80) = 0,8618.
- Km bermuatan 8.526,25 ÷ (1 − 0,4) = km total 14.210,4167.
- solar: pakai 1.739,355; target 2.428,11 × 4 ÷ 28 = 346,8729; beli 1.739,355 + 346,8729 − 224,4329 = 1.861,795 × 12.800 = 23.830.975; rata-rata (2.839.751 + 23.830.975) ÷ (224,4329 + 1.861,795) = 12.784,1865; beban 22.236.239; saldo 4.434.487.
- pelumas dan ban: pakai 56,8417; target 79,35 × 25 ÷ 28 = 70,8482; beli 56,8417 + 70,8482 − 45,8401 = 81,8498 × 60.000 = 4.910.990; rata-rata (2.750.403 + 4.910.990) ÷ (45,8401 + 81,8498) = 60.000; beban 3.410.500; saldo 4.250.893.
- Uang jalan 11.559.725; biaya rute 1.161.528; kasbon 11.559.725 × 3 ÷ 28 = 1.238.542. Uang jalan tidak berakrual, tidak berutang, dan tidak berPPN masukan.
- Servis (14.210,4167 × 250 + 8 × 400.000) × 1,010024 = 6.820.292. Perbaikan darurat 6.000.000; klaim pulih 3.000.000; piutang klaim = klaim bulan ini min(3.000.000; 3.000.000 × 45 ÷ 28) = 3.000.000 + sisa klaim bulan lalu min(0; 0 × 17 ÷ 31) = 0; jumlah 3.000.000.

### 4.4 Gudang dan jasa (K-150, K-110, K-122, K-120, K-121, K-111, K-151)

- M3 konsolidasi: kontrak 400, spot 198,4. M3 keluar × 95% dan 90%: 380 + 178,56 = 558,56.
- Target isi 877 × 4 ÷ 28 = 125,2857; kebutuhan 558,56 + 125,2857 − 72,0723 = 611,7735; diterima ÷ 0,998 = 612,9995; isi akhir 125,2857.

| Aktivitas | Jam tersedia | Kapasitas m3 | M3 ditangani | Jam alat | Jam orang | Jam orang tersedia | Rasio alat / m3 / orang | Utilisasi |
|---|---|---|---|---|---|---|---|---|
| terima dan cek | 319,2 | 829,92 | 612,9995 | 91,9499 | 214,5498 | 1.008 | 0,2881 / 0,7386 / 0,2128 | 0,7386 |
| simpan dan konsolidasi | 336 | 1.344 | 585,7797 | 58,578 | 117,1559 | 1.008 | 0,1743 / 0,4358 / 0,1162 | 0,4358 |
| stuffing dan muat | 309,12 | 896,45 | 558,56 | 111,712 | 251,352 | 1.344 | 0,3614 / 0,6231 / 0,187 | 0,6231 |

Utilisasi penentu 0,7386; ruang 125,2857 × 1,25 ÷ 450 = 0,348; faktor serap 0,9233. Jam alat 262,2399; jam orang 583,0578.

| Jasa | Volume × tarif = pendapatan | Volume × biaya × indeks = beban pokok |
|---|---|---|
| jasa kepabeanan dan dokumen | 172,15 × 1.500.000 = 258.225.000 | 172,15 × 650.000 × 1,010024 = 113.019.161 |
| jasa agen tujuan | 131,7 × 1.100.000 = 144.870.000 | 131,7 × 700.000 × 1,010024 = 93.114.113 |
| jasa handling konsolidasi | 558,56 × 160.000 = 89.369.600 | 558,56 × 35.000 × 1,010024 = 19.745.565 |

Jumlah pendapatan jasa **492.464.600**; beban pokok jasa 225.878.838.

### 4.5 SDM (K-50 sampai K-58)

Upah harian E6: (46 jam × 25.000 + premi 2.918.750) × 1,05 = 4.272.188. Borongan E1: 558,56 × 9.000 × 1,05 = 5.278.392.

| Kelompok | Orang × dasar upah × (1 + lembur) | Upah harian | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR | Utang bonus |
|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 30 × 5.565.000 × 1,1 = 183.645.000 | 9.550.580 | 13.912.500 | 6.956.250 | 17.596.530 | 231.660.860 | 34.499.211 | 6.284.475 | 147.075.000 | 0 |
| TIDAK_LANGSUNG | 6 × 6.510.000 × 1,05 = 41.013.000 | 0 | 3.255.000 | 1.627.500 | 4.116.924 | 50.012.424 | 7.323.750 | 1.470.330 | 34.410.000 | 0 |
| STAF_PABRIK | 16 × 8.925.000 × 1 = 142.800.000 | 0 | 11.900.000 | 11.900.000 | 15.051.120 | 181.651.120 | 25.500.000 | 5.375.400 | 125.800.000 | 0 |
| JUAL | 10 × 8.925.000 × 1 = 89.250.000 | 0 | 7.437.500 | 7.437.500 | 9.406.950 | 113.531.950 | 15.937.500 | 3.359.625 | 78.625.000 | 0 |
| UMUM | 12 × 11.550.000 × 1 = 138.600.000 | 0 | 11.550.000 | 11.550.000 | 14.236.440 | 175.936.440 | 24.750.000 | 5.084.443 | 122.100.000 | 0 |

### 4.6 Aset tetap, sewa, biaya dibayar di muka (K-60 sampai K-65)

| Aset | Tujuan | Harga awal | Belanja | Penyusutan | Harga akhir | Akumulasi akhir | Laba pelepasan |
|---|---|---|---|---|---|---|---|
| armada pickup | PABRIK | 2.800.000.000 | 0 | 23.333.333 | 2.800.000.000 | 921.666.667 | 0 |
| bangunan gudang konsolidasi | PABRIK | 6.000.000.000 | 0 | 25.000.000 | 6.000.000.000 | 1.850.000.000 | 0 |
| forklift dan rak gudang | PABRIK | 1.200.000.000 | 0 | 11.250.000 | 1.200.000.000 | 528.750.000 | 0 |
| forklift baru | PABRIK | 0 | 450.000.000 | 4.218.750 | 450.000.000 | 4.218.750 | 0 |
| kendaraan pemasaran | JUAL | 240.000.000 | 0 | 2.000.000 | 240.000.000 | 100.000.000 | 0 |
| peralatan kantor dan sistem | UMUM | 720.000.000 | 0 | 15.000.000 | 720.000.000 | 390.000.000 | 0 |

- Sewa: tambah 1.232.994.760 (36 pembayaran 40.000.000 di muka, 11% ÷ 12 per bulan); bunga 0; bayar 40.000.000; pokok 40.000.000; liabilitas 1.192.994.760; penyusutan 34.249.854; aset hak guna 1.198.744.906.
- Dibayar di muka: 25.000.000 + 0 − (3.000.000 + 2.000.000) = 20.000.000.

### 4.7 Pool dan beban pokok (K-29 sampai K-37, K-129 sampai K-137, K-152)

Biaya bersama: LANGSUNG 231.660.860; TIDAK_LANGSUNG 50.012.424; STAF_PABRIK 181.651.120; penyusutan PABRIK 98.051.938; jumlah 561.376.341. E6 45%, E1 55%.

| Pool E6 | Bagian dasar | Variabel | Tetap | Tetap terserap | Bagian bertarif |
|---|---|---|---|---|---|
| sdm tidak langsung | 22.505.591 | 4.501.118 | 18.004.473 | 15.515.874 | 0 |
| staf operasi | 81.743.004 | 0 | 81.743.004 | 70.444.392 | 0 |
| penyusutan operasi | 44.123.372 | 0 | 44.123.372 | 38.024.589 | 0 |
| asuransi armada | 4.848.115 | 0 | 4.848.115 | 4.178.003 | 0 |
| izin dan lisensi | 28.280.672 | 0 | 28.280.672 | 24.371.685 | 0 |
| pemeliharaan armada | 9.090.216 | 3.636.086 | 5.454.130 | 4.700.254 | 3.030.072 |
| sistem pelacakan | 22.220.528 | 0 | 22.220.528 | 19.149.181 | 0 |
| utilitas operasi | 14.140.336 | 7.070.168 | 7.070.168 | 6.092.921 | 808.019 |
| rumah tangga operasi | 9.090.216 | 0 | 9.090.216 | 7.833.756 | 0 |
| **jumlah** | 236.042.050 | 15.207.373 | 220.834.677 | 190.310.654 | 3.838.091 |

Beban menganggur E6 = tetap − terserap = 30.524.024.

| Pool E1 | Bagian dasar | Variabel | Tetap | Tetap terserap | Bagian bertarif |
|---|---|---|---|---|---|
| SDM tidak langsung | 27.506.833 | 5.501.367 | 22.005.467 | 20.317.228 | 0 |
| staf gudang | 99.908.116 | 0 | 99.908.116 | 92.243.259 | 0 |
| penyusutan gudang | 53.928.566 | 0 | 53.928.566 | 49.791.217 | 0 |
| listrik | 16.160.384 | 8.080.192 | 8.080.192 | 7.460.287 | 3.178.423 |
| air dan utilitas | 3.030.072 | 1.515.036 | 1.515.036 | 1.398.804 | 397.303 |
| pemeliharaan alat | 6.060.144 | 2.424.058 | 3.636.086 | 3.357.129 | 2.383.817 |
| pemeliharaan bangunan | 7.070.168 | 0 | 7.070.168 | 6.527.751 | 0 |
| keamanan dan kebersihan | 12.120.288 | 0 | 12.120.288 | 11.190.431 | 0 |
| mutu dan opname | 4.040.096 | 0 | 4.040.096 | 3.730.144 | 0 |
| asuransi gudang dan kargo | 9.090.216 | 0 | 9.090.216 | 8.392.823 | 0 |
| **jumlah** | 238.914.883 | 17.520.652 | 221.394.231 | 204.409.074 | 5.959.543 |

Beban menganggur E1 = tetap − terserap = 16.985.157.

- Beban pokok pickup = upah pengemudi 104.247.387 + solar 22.236.239 + pelumas dan ban 3.410.500 + servis 6.820.292 + darurat 6.000.000 + uang jalan 11.559.725 + rute 1.161.528 + vendor 128.384.000 + overhead 209.356.117 = 493.175.787.
- Beban pokok E6 = carrier empat moda 3.508.980.000 + pickup 493.175.787 + menganggur 30.524.024 = **4.032.679.811**.
- Beban pokok E1 = upah gudang 127.413.473 + biaya gudang 227.889.269 + menganggur 16.985.157 + jasa 225.878.838 = **598.166.737**.
- Overhead tunai E6 = pool 4–9 91.508.174 + servis + rute + carrier + darurat = 3.742.853.994 (tanpa uang jalan, yang dibayar tunai lewat kasbon); E1 = pool 4–10 = 63.530.911.
- GP per kg: laut FCL 177,6029; laut LCL konsolidasi 108,9232; udara 4.343,4591; darat dan domestik 134,788; pickup dan trucking lokal -90,799.

### 4.8 Laba rugi (K-41 sampai K-45, K-100, K-83 sampai K-87)

- Pendapatan 4.728.044.704 + 492.464.600 = **5.220.509.304**; beban pokok 4.032.679.811 + 598.166.737 = 4.630.846.548; laba kotor 589.662.756.
- Beban penjualan = komisi 23.125.823 + promosi 25.250.600 + listing 0 + SDM 113.531.950 + penyusutan 2.000.000 + kerugian piutang -11.854.028 + khusus engine 14.000.000 = 166.054.345.
- Beban umum = tunai 96.000.000 × 1,010024 = 96.962.304 + SDM 175.936.440 + penyusutan 15.000.000 + imbalan kerja 12.000.000 + amortisasi 5.000.000 + alokasi entitas 5.000.000 = 309.898.744.
- Lain-lain = pelepasan 0 + input 2.000.000 − provisi 40.000.000 + klaim pulih 3.000.000 = -35.000.000. Laba usaha **78.709.667**; penyusutan 115.051.938; EBITDA 193.761.605.
- Beban keuangan = 2.400.000.000 × 10% ÷ 12 = 20.000.000 + revolver 0 + bunga sewa 0 − pendapatan bunga 1.500.000 = 18.500.000. Laba sebelum pajak 60.209.667.
- Penghasilan kena pajak kumulatif 556.866.689 + 60.209.667 + 5.000.000 = 622.076.356; × 22% = 136.856.798; pajak kini 136.856.798 − 122.510.672 = 14.346.127; tangguhan 2.000.000. Laba bersih **43.863.540**; komprehensif 43.863.540.

### 4.9 PPN dan PPh (K-80 sampai K-84)

- Keluaran = (4.728.044.704 × 10% + 492.464.600) × 11% = 106.179.598.
- Dasar non-bahan = umum 96.962.304 + overhead tunai 3.806.384.905 + promosi 25.250.600 + listing 0 + khusus 14.000.000 = 3.942.597.809. Masukan = (28.741.965 + 3.942.597.809 + 450.000.000) × 11% × 90% = 437.712.638.
- Saldo PPN = -361.381.215 + 106.179.598 − 437.712.638 − setoran 0 = **-692.914.255**.
- Utang PPh = 102.510.672 + 14.346.127 − 70.000.000 − 0 = 46.856.798.

### 4.10 Modal kerja (K-90 sampai K-96)

- Piutang: pelanggan kontrak 3.186.323.200 × 1,011 × 45 ÷ 28 = 5.177.206.214, cadangan 51.772.062; pelanggan spot 1.541.721.504 × 1,011 × 14 ÷ 28 = 779.340.220, cadangan 15.586.804.
- Talangan 760.000.000 × 18 ÷ 28 = 488.571.429.
- Aset modal kerja = 5.956.546.434 − 67.358.867 + persediaan 8.685.380 + kasbon 1.238.542 + klaim 3.000.000 + talangan 488.571.429 + uang muka pemasok 200.000.000 + dibayar di muka 20.000.000 = **6.610.682.918**.
- Utang usaha 28.741.965 × 1,099 × 14 ÷ 28 = 15.793.710; utang lain 3.942.597.809 × 1,099 × 30 ÷ 28 = 4.642.408.921; akrual (96.962.304 + 3.806.384.905) × 5 ÷ 28 = 697.026.287.
- Imbalan kerja 392.000.000 + 12.000.000 − 30.000.000 + 0 = 374.000.000; provisi 23.000.000 + 40.000.000 − 0 = 63.000.000.
- Liabilitas modal kerja = 15.793.710 + 4.642.408.921 + uang muka 90.000.000 + 697.026.287 + THR 508.010.000 + gaji 108.010.461 + BPJS 21.574.273 + bonus 0 + 374.000.000 + PPh 46.856.798 + PPN -692.914.255 + 63.000.000 = **5.873.766.195**.

### 4.11 Arus kas (K-103, K-71)

- Operasi = 43.863.540 + 115.051.938 + 2.000.000 − 0 − (6.610.682.918 − 7.709.162.530) + (5.873.766.195 − 7.235.233.477) − 0 = **-102.072.193**.
- Investasi = 0 − 450.000.000 = -450.000.000.
- Pendanaan = 400.000.000 − 100.000.000 − 40.000.000 − 0 = 260.000.000; revolver 0 (kas 5.743.788.298 di atas kas minimum).
- Kas akhir = 6.035.860.491 + -292.072.193 = **5.743.788.298**. Metode langsung: 6.035.860.491 + penerimaan 6.698.392.394 − pembayaran 6.990.464.586 = 5.743.788.298.

### 4.12 Neraca (K-102)

- Aset = kas 5.743.788.298 + modal kerja 6.610.682.918 + aset tetap (11.410.000.000 − 3.794.635.417) + hak guna 1.198.744.906 + pajak tangguhan 12.000.000 = **21.180.580.706**.
- Liabilitas = 5.873.766.195 + pinjaman 2.700.000.000 + sewa 1.192.994.760 = 9.766.760.955. Ekuitas = 8.000.000.000 + saldo laba (3.369.956.210 + 43.863.540 − 0) + OCI 0 = 11.413.819.751. Jumlah **21.180.580.706**.

## 5. Hitungan Maret 2027 (31 hari, 26 hari kerja, indeks inflasi 1,01507412, indeks upah 1,05)

### 5.1 Pendapatan freight (K-10 sampai K-16)

| Moda | Kanal | Berat ditagih = max(aktual; volumetrik) | Shipment × tarif per shipment = tarif dasar | Tambahan | Jam lewat | Potongan | Klaim | Neto |
|---|---|---|---|---|---|---|---|---|
| laut FCL | pelanggan kontrak | max(18.000; 0) = 18.000 | 66 × 36.000.000 = 2.376.000.000 | 29.700.000 | 0 | 47.520.000 | 0 | 2.358.180.000 |
| laut FCL | pelanggan spot | max(16.500; 0) = 16.500 | 28 × 37.950.000 = 1.062.600.000 | 18.200.000 | 25.200.000 | 0 | 0 | 1.106.000.000 |
| laut LCL konsolidasi | pelanggan kontrak | max(1.800; 4.000) = 4.000 | 155 × 2.080.000 = 322.400.000 | 23.250.000 | 0 | 0 | 0 | 345.650.000 |
| laut LCL konsolidasi | pelanggan spot | max(1.500; 3.200) = 3.200 | 100 × 1.920.000 = 192.000.000 | 20.000.000 | 0 | 0 | 0 | 212.000.000 |
| udara | pelanggan kontrak | max(260; 250,5) = 260 | 76 × 11.960.000 = 908.960.000 | 19.000.000 | 0 | 9.089.600 | 0 | 918.870.400 |
| udara | pelanggan spot | max(180; 267,2) = 267,2 | 45 × 13.894.400 = 625.248.000 | 13.500.000 | 0 | 0 | 1.875.744 | 636.872.256 |
| darat dan domestik | pelanggan kontrak | max(3.200; 3.000) = 3.200 | 118 × 4.000.000 = 472.000.000 | 0 | 0 | 0 | 0 | 472.000.000 |
| darat dan domestik | pelanggan spot | max(2.600; 3.500) = 3.500 | 56 × 4.900.000 = 274.400.000 | 5.600.000 | 0 | 0 | 0 | 280.000.000 |
| pickup dan trucking lokal | pelanggan kontrak | max(2.000; 1.600) = 2.000 | 280 × 1.300.000 = 364.000.000 | 0 | 0 | 0 | 0 | 364.000.000 |
| pickup dan trucking lokal | pelanggan spot | max(1.600; 1.800) = 1.800 | 135 × 1.350.000 = 182.250.000 | 0 | 0 | 0 | 0 | 182.250.000 |

Neto per kanal: kontrak 4.458.700.400; spot 2.417.122.256; jumlah **6.875.822.656**.

### 5.2 Beban carrier dan vendor (K-12, K-25)

| Moda | Kanal | Shipment vendor × buy rate per shipment | Sendiri |
|---|---|---|---|
| laut FCL | pelanggan kontrak | 66 × 32.400.000 = 2.138.400.000 | 0 |
| laut FCL | pelanggan spot | 28 × 31.350.000 = 877.800.000 | 0 |
| laut LCL konsolidasi | pelanggan kontrak | 155 × 1.520.000 = 235.600.000 | 0 |
| laut LCL konsolidasi | pelanggan spot | 100 × 1.216.000 = 121.600.000 | 0 |
| udara | pelanggan kontrak | 76 × 10.270.000 = 780.520.000 | 0 |
| udara | pelanggan spot | 45 × 10.955.200 = 492.984.000 | 0 |
| darat dan domestik | pelanggan kontrak | 118 × 3.264.000 = 385.152.000 | 0 |
| darat dan domestik | pelanggan spot | 56 × 3.710.000 = 207.760.000 | 0 |
| pickup dan trucking lokal | pelanggan kontrak | 98 × 1.120.000 = 109.760.000 | 182 |
| pickup dan trucking lokal | pelanggan spot | 67,5 × 1.044.000 = 70.470.000 | 67,5 |

Jumlah beban carrier dan vendor **5.420.046.000**.

### 5.3 Armada pickup (K-18 sampai K-24, K-26, K-27)

- Hari siap 26,5; unit-hari siap 8 × 26,5 = 212. Unit-hari terpakai 249,5 ÷ 1,3 = 191,9231. Utilisasi 0,9053; faktor serap min(1; 0,9053 ÷ 0,80) = 1.
- Km bermuatan 11.902,5 ÷ (1 − 0,4) = km total 19.837,5.
- solar: pakai 2.428,11; target 2.428,11 × 4 ÷ 31 = 313,3045; beli 2.428,11 + 313,3045 − 346,8729 = 2.394,5417 × 13.200 = 31.607.950; rata-rata (4.434.487 + 31.607.950) ÷ (346,8729 + 2.394,5417) = 13.147,3869; beban 31.923.302; saldo 4.119.136.
- pelumas dan ban: pakai 79,35; target 79,35 × 25 ÷ 31 = 63,9919; beli 79,35 + 63,9919 − 70,8482 = 72,4937 × 60.000 = 4.349.623; rata-rata (4.250.893 + 4.349.623) ÷ (70,8482 + 72,4937) = 60.000; beban 4.761.000; saldo 3.839.516.
- Uang jalan 16.223.422; biaya rute 1.712.938; kasbon 16.223.422 × 3 ÷ 31 = 1.570.009. Uang jalan tidak berakrual, tidak berutang, dan tidak berPPN masukan.
- Servis (19.837,5 × 250 + 8 × 400.000) × 1,01507412 = 8.282.370. Perbaikan darurat 0; klaim pulih 0; piutang klaim = klaim bulan ini min(0; 0 × 45 ÷ 31) = 0 + sisa klaim bulan lalu min(3.000.000; 3.000.000 × 14 ÷ 28) = 1.500.000; jumlah 1.500.000.

### 5.4 Gudang dan jasa (K-150, K-110, K-122, K-120, K-121, K-111, K-151)

- M3 konsolidasi: kontrak 620, spot 320. M3 keluar × 95% dan 90%: 589 + 288 = 877.
- Target isi 877 × 4 ÷ 31 = 113,1613; kebutuhan 877 + 113,1613 − 125,2857 = 864,8756; diterima ÷ 0,998 = 866,6088; isi akhir 113,1613.

| Aktivitas | Jam tersedia | Kapasitas m3 | M3 ditangani | Jam alat | Jam orang | Jam orang tersedia | Rasio alat / m3 / orang | Utilisasi |
|---|---|---|---|---|---|---|---|---|
| terima dan cek | 345,8 | 899,08 | 866,6088 | 129,9913 | 303,3131 | 1.092 | 0,3759 / 0,9639 / 0,2778 | 0,9639 |
| simpan dan konsolidasi | 364 | 1.456 | 871,8044 | 87,1804 | 174,3609 | 1.092 | 0,2395 / 0,5988 / 0,1597 | 0,5988 |
| stuffing dan muat | 334,88 | 971,15 | 877 | 175,4 | 394,65 | 1.456 | 0,5238 / 0,9031 / 0,2711 | 0,9031 |

Utilisasi penentu 0,9639; ruang 113,1613 × 1,25 ÷ 450 = 0,3143; faktor serap 1. Jam alat 392,5718; jam orang 872,324.

| Jasa | Volume × tarif = pendapatan | Volume × biaya × indeks = beban pokok |
|---|---|---|
| jasa kepabeanan dan dokumen | 258,5 × 1.500.000 = 387.750.000 | 258,5 × 650.000 × 1,01507412 = 170.557.829 |
| jasa agen tujuan | 193,2 × 1.100.000 = 212.520.000 | 193,2 × 700.000 × 1,01507412 = 137.278.624 |
| jasa handling konsolidasi | 877 × 160.000 = 140.320.000 | 877 × 35.000 × 1,01507412 = 31.157.700 |

Jumlah pendapatan jasa **740.590.000**; beban pokok jasa 338.994.153.

### 5.5 SDM (K-50 sampai K-58)

Upah harian E6: (67,5 jam × 25.000 + premi 4.080.000) × 1,05 = 6.055.875. Borongan E1: 877 × 9.000 × 1,05 = 8.287.650.

| Kelompok | Orang × dasar upah × (1 + lembur) | Upah harian | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR | Utang bonus |
|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 30 × 5.565.000 × 1,1 = 183.645.000 | 14.343.525 | 13.912.500 | 6.956.250 | 17.596.530 | 236.453.805 | 31.933.633 | 5.676.300 | 0 | 6.956.250 |
| TIDAK_LANGSUNG | 6 × 6.510.000 × 1,05 = 41.013.000 | 0 | 3.255.000 | 1.627.500 | 4.116.924 | 50.012.424 | 6.615.000 | 1.328.040 | 0 | 1.627.500 |
| STAF_PABRIK | 16 × 8.925.000 × 1 = 142.800.000 | 0 | 11.900.000 | 11.900.000 | 15.051.120 | 181.651.120 | 23.032.258 | 4.855.200 | 0 | 11.900.000 |
| JUAL | 10 × 8.925.000 × 1 = 89.250.000 | 0 | 7.437.500 | 7.437.500 | 9.406.950 | 113.531.950 | 14.395.161 | 3.034.500 | 0 | 7.437.500 |
| UMUM | 12 × 11.550.000 × 1 = 138.600.000 | 0 | 11.550.000 | 11.550.000 | 14.236.440 | 175.936.440 | 22.354.839 | 4.592.400 | 0 | 11.550.000 |

### 5.6 Aset tetap, sewa, biaya dibayar di muka (K-60 sampai K-65)

| Aset | Tujuan | Harga awal | Belanja | Penyusutan | Harga akhir | Akumulasi akhir | Laba pelepasan |
|---|---|---|---|---|---|---|---|
| armada pickup | PABRIK | 2.800.000.000 | 0 | 23.333.333 | 2.800.000.000 | 945.000.000 | 0 |
| bangunan gudang konsolidasi | PABRIK | 6.000.000.000 | 0 | 25.000.000 | 6.000.000.000 | 1.875.000.000 | 0 |
| forklift dan rak gudang | PABRIK | 1.200.000.000 | 0 | 11.250.000 | 1.200.000.000 | 540.000.000 | 0 |
| forklift baru | PABRIK | 450.000.000 | 0 | 4.218.750 | 450.000.000 | 8.437.500 | 0 |
| kendaraan pemasaran | JUAL | 240.000.000 | 0 | 0 | 0 | 0 | 10.000.000 |
| peralatan kantor dan sistem | UMUM | 720.000.000 | 0 | 15.000.000 | 720.000.000 | 405.000.000 | 0 |

- Sewa: tambah 0 (36 pembayaran 40.000.000 di muka, 11% ÷ 12 per bulan); bunga 10.935.785; bayar 40.000.000; pokok 29.064.215; liabilitas 1.163.930.546; penyusutan 34.249.854; aset hak guna 1.164.495.051.
- Dibayar di muka: 20.000.000 + 0 − (0 + 2.000.000) = 18.000.000.

### 5.7 Pool dan beban pokok (K-29 sampai K-37, K-129 sampai K-137, K-152)

Biaya bersama: LANGSUNG 236.453.805; TIDAK_LANGSUNG 50.012.424; STAF_PABRIK 181.651.120; penyusutan PABRIK 98.051.938; jumlah 566.169.287. E6 45%, E1 55%.

| Pool E6 | Bagian dasar | Variabel | Tetap | Tetap terserap | Bagian bertarif |
|---|---|---|---|---|---|
| sdm tidak langsung | 22.505.591 | 4.501.118 | 18.004.473 | 18.004.473 | 0 |
| staf operasi | 81.743.004 | 0 | 81.743.004 | 81.743.004 | 0 |
| penyusutan operasi | 44.123.372 | 0 | 44.123.372 | 44.123.372 | 0 |
| asuransi armada | 4.872.356 | 0 | 4.872.356 | 4.872.356 | 0 |
| izin dan lisensi | 28.422.075 | 0 | 28.422.075 | 28.422.075 | 0 |
| pemeliharaan armada | 9.135.667 | 3.654.267 | 5.481.400 | 5.481.400 | 3.227.936 |
| sistem pelacakan | 22.331.631 | 0 | 22.331.631 | 22.331.631 | 0 |
| utilitas operasi | 14.211.038 | 7.105.519 | 7.105.519 | 7.105.519 | 968.381 |
| rumah tangga operasi | 9.135.667 | 0 | 9.135.667 | 9.135.667 | 0 |
| **jumlah** | 236.480.400 | 15.260.904 | 221.219.497 | 221.219.497 | 4.196.316 |

Beban menganggur E6 = tetap − terserap = 0.

| Pool E1 | Bagian dasar | Variabel | Tetap | Tetap terserap | Bagian bertarif |
|---|---|---|---|---|---|
| SDM tidak langsung | 27.506.833 | 5.501.367 | 22.005.467 | 22.005.467 | 0 |
| staf gudang | 99.908.116 | 0 | 99.908.116 | 99.908.116 | 0 |
| penyusutan gudang | 53.928.566 | 0 | 53.928.566 | 53.928.566 | 0 |
| listrik | 16.241.186 | 8.120.593 | 8.120.593 | 8.120.593 | 4.781.873 |
| air dan utilitas | 3.045.222 | 1.522.611 | 1.522.611 | 1.522.611 | 597.734 |
| pemeliharaan alat | 6.090.445 | 2.436.178 | 3.654.267 | 3.654.267 | 3.586.405 |
| pemeliharaan bangunan | 7.105.519 | 0 | 7.105.519 | 7.105.519 | 0 |
| keamanan dan kebersihan | 12.180.889 | 0 | 12.180.889 | 12.180.889 | 0 |
| mutu dan opname | 4.060.296 | 0 | 4.060.296 | 4.060.296 | 0 |
| asuransi gudang dan kargo | 9.135.667 | 0 | 9.135.667 | 9.135.667 | 0 |
| **jumlah** | 239.202.740 | 17.580.749 | 221.621.991 | 221.621.991 | 8.966.012 |

Beban menganggur E1 = tetap − terserap = 0.

- Beban pokok pickup = upah pengemudi 106.404.212 + solar 31.923.302 + pelumas dan ban 4.761.000 + servis 8.282.370 + darurat 0 + uang jalan 16.223.422 + rute 1.712.938 + vendor 180.230.000 + overhead 240.676.717 = 590.213.961.
- Beban pokok E6 = carrier empat moda 5.239.816.000 + pickup 590.213.961 + menganggur 0 = **5.830.029.961**.
- Beban pokok E1 = upah gudang 130.049.593 + biaya gudang 248.168.752 + menganggur 0 + jasa 338.994.153 = **717.212.498**.
- Overhead tunai E6 = pool 4–9 92.304.750 + servis + rute + carrier + darurat = 5.522.346.058 (tanpa uang jalan, yang dibayar tunai lewat kasbon); E1 = pool 4–10 = 66.825.237.
- GP per kg: laut FCL 138,1375; laut LCL konsolidasi 109,1776; udara 4.424,4136; darat dan domestik 136,4625; pickup dan trucking lokal -27,8782.

### 5.8 Laba rugi (K-41 sampai K-45, K-100, K-83 sampai K-87)

- Pendapatan 6.875.822.656 + 740.590.000 = **7.616.412.656**; beban pokok 5.830.029.961 + 717.212.498 = 6.547.242.459; laba kotor 1.069.170.197.
- Beban penjualan = komisi 36.256.834 + promosi 25.376.853 + listing 15.000.000 + SDM 113.531.950 + penyusutan 0 + kerugian piutang 20.148.382 + khusus engine 20.000.000 = 230.314.019.
- Beban umum = tunai 96.000.000 × 1,01507412 = 97.447.116 + SDM 175.936.440 + penyusutan 15.000.000 + imbalan kerja 12.000.000 + amortisasi 2.000.000 + alokasi entitas 5.000.000 = 307.383.556.
- Lain-lain = pelepasan 10.000.000 + input 0 − provisi 3.000.000 + klaim pulih 0 = 7.000.000. Laba usaha **538.472.623**; penyusutan 113.051.938; EBITDA 651.524.560.
- Beban keuangan = 2.700.000.000 × 10% ÷ 12 = 22.500.000 + revolver 0 + bunga sewa 10.935.785 − pendapatan bunga 1.500.000 = 31.935.785. Laba sebelum pajak 506.536.837.
- Penghasilan kena pajak kumulatif 622.076.356 + 506.536.837 + 5.000.000 = 1.133.613.194; × 22% = 249.394.903; pajak kini 249.394.903 − 136.856.798 = 112.538.104; tangguhan 2.000.000. Laba bersih **391.998.733**; komprehensif 376.998.733.

### 5.9 PPN dan PPh (K-80 sampai K-84)

- Keluaran = (6.875.822.656 × 10% + 740.590.000) × 11% = 157.098.949.
- Dasar non-bahan = umum 97.447.116 + overhead tunai 5.589.171.295 + promosi 25.376.853 + listing 15.000.000 + khusus 20.000.000 = 5.746.995.264. Masukan = (35.957.573 + 5.746.995.264 + 0) × 11% × 90% = 572.512.331.
- Saldo PPN = -692.914.255 + 157.098.949 − 572.512.331 − setoran 0 = **-1.108.327.637**.
- Utang PPh = 46.856.798 + 112.538.104 − 70.000.000 − 45.000.000 = 44.394.903.

### 5.10 Modal kerja (K-90 sampai K-96)

- Piutang: pelanggan kontrak 4.458.700.400 × 1,011 × 45 ÷ 31 = 6.543.502.410, cadangan 65.435.024; pelanggan spot 2.417.122.256 × 1,011 × 14 ÷ 31 = 1.103.611.239, cadangan 22.072.225.
- Talangan 1.050.000.000 × 18 ÷ 31 = 609.677.419.
- Aset modal kerja = 7.647.113.649 − 87.507.249 + persediaan 7.958.652 + kasbon 1.570.009 + klaim 1.500.000 + talangan 609.677.419 + uang muka pemasok 300.000.000 + dibayar di muka 18.000.000 = **8.498.312.480**.
- Utang usaha 35.957.573 × 1,099 × 14 ÷ 31 = 17.846.556; utang lain 5.746.995.264 × 1,099 × 30 ÷ 31 = 6.112.207.543; akrual (97.447.116 + 5.589.171.295) × 5 ÷ 31 = 917.196.518.
- Imbalan kerja 374.000.000 + 12.000.000 − 0 + 15.000.000 = 401.000.000; provisi 63.000.000 + 3.000.000 − 5.000.000 = 61.000.000.
- Liabilitas modal kerja = 17.846.556 + 6.112.207.543 + uang muka 140.000.000 + 917.196.518 + THR 0 + gaji 98.330.891 + BPJS 19.486.440 + bonus 39.471.250 + 401.000.000 + PPh 44.394.903 + PPN -1.108.327.637 + 61.000.000 = **6.742.606.464**.

### 5.11 Arus kas (K-103, K-71)

- Operasi = 391.998.733 + 113.051.938 + 2.000.000 − 10.000.000 − (8.498.312.480 − 6.610.682.918) + (6.742.606.464 − 5.873.766.195) − 15.000.000 = **-536.738.621**.
- Investasi = 150.000.000 − 0 = 150.000.000.
- Pendanaan = 0 − 110.000.000 − 29.064.215 − 800.000.000 = -939.064.215; revolver 0 (kas 4.417.985.462 di atas kas minimum).
- Kas akhir = 5.743.788.298 + -1.325.802.836 = **4.417.985.462**. Metode langsung: 5.743.788.298 + penerimaan 6.285.944.391 − pembayaran 7.611.747.227 = 4.417.985.462.

### 5.12 Neraca (K-102)

- Aset = kas 4.417.985.462 + modal kerja 8.498.312.480 + aset tetap (11.170.000.000 − 3.773.437.500) + hak guna 1.164.495.051 + pajak tangguhan 10.000.000 = **21.487.355.493**.
- Liabilitas = 6.742.606.464 + pinjaman 2.590.000.000 + sewa 1.163.930.546 = 10.496.537.009. Ekuitas = 8.000.000.000 + saldo laba (3.413.819.751 + 391.998.733 − 800.000.000) + OCI -15.000.000 = 10.990.818.484. Jumlah **21.487.355.493**.

## 6. Ringkasan (sama dengan `kunci.csv`)

| Pos atau akun | Januari | Februari | Maret |
|---|---|---|---|
| L1.13.PPH_YTD | 122.510.672 | 136.856.798 | 249.394.903 |
| L1.13.PPH | 122.510.672 | 14.346.127 | 112.538.104 |
| L1.13.PAJAK_TANGGUHAN | 1.000.000 | 2.000.000 | 2.000.000 |
| L1.13.UTANG_PPH | 102.510.672 | 46.856.798 | 44.394.903 |
| L1.13.PPH_FINAL | 0 | 0 | 0 |
| L1.13.SALDO_PPH_FINAL | 0 | 0 | 0 |
| L1.13.PPN_KELUARAN | 141.771.923 | 106.179.598 | 157.098.949 |
| L1.13.DASAR_BELI_LAIN | 5.064.054.653 | 3.942.597.809 | 5.746.995.264 |
| L1.13.PPN_MASUKAN | 503.153.138 | 437.712.638 | 572.512.331 |
| L1.13.SETOR_PPN | 45.000.000 | 0 | 0 |
| L1.13.SALDO_PPN | -361.381.215 | -692.914.255 | -1.108.327.637 |
| L1.13.OCI_UKUR_ULANG | 0 | 0 | -15.000.000 |
| L1.13.OCI_LINDUNG | 0 | 0 | 0 |
| L1.13.OCI | 0 | 0 | -15.000.000 |
| L1.13.AKUM_OCI | 0 | 0 | -15.000.000 |
| L1.13.MODAL | 8.000.000.000 | 8.000.000.000 | 8.000.000.000 |
| L1.13.SALDO_LABA | 3.369.956.210 | 3.413.819.751 | 3.005.818.484 |
| L1.15.PENDAPATAN | 6.866.348.672 | 5.220.509.304 | 7.616.412.656 |
| L1.15.HPP | 5.801.229.735 | 4.630.846.548 | 6.547.242.459 |
| L1.15.LABA_KOTOR | 1.065.118.937 | 589.662.756 | 1.069.170.197 |
| L1.15.BEBAN_JUAL | 181.598.475 | 166.054.345 | 230.314.019 |
| L1.15.BEBAN_UMUM | 309.320.440 | 309.898.744 | 307.383.556 |
| L1.15.LAIN | -3.000.000 | -35.000.000 | 7.000.000 |
| L1.15.EBIT | 571.200.022 | 78.709.667 | 538.472.623 |
| L1.15.PENY_TOTAL | 76.583.333 | 115.051.938 | 113.051.938 |
| L1.15.EBITDA | 647.783.356 | 193.761.605 | 651.524.560 |
| L1.15.KEUANGAN | 19.333.333 | 18.500.000 | 31.935.785 |
| L1.15.LSP | 551.866.689 | 60.209.667 | 506.536.837 |
| L1.15.LABA_BERSIH | 428.356.017 | 43.863.540 | 391.998.733 |
| L1.15.LABA_KOMPREHENSIF | 428.356.017 | 43.863.540 | 376.998.733 |
| L1.15.KAS | 6.035.860.491 | 5.743.788.298 | 4.417.985.462 |
| L1.15.MK_ASET | 7.709.162.530 | 6.610.682.918 | 8.498.312.480 |
| L1.15.MK_LIAB | 7.235.233.477 | 5.873.766.195 | 6.742.606.464 |
| L1.15.TOTAL_ASET | 21.005.189.687 | 21.180.580.706 | 21.487.355.493 |
| L1.15.TOTAL_LIAB | 9.635.233.477 | 9.766.760.955 | 10.496.537.009 |
| L1.15.EKUITAS | 11.369.956.210 | 11.413.819.751 | 10.990.818.484 |
| L1.15.AK_OPERASI | 1.935.860.491 | -102.072.193 | -536.738.621 |
| L1.15.AK_INVESTASI | 0 | -450.000.000 | 150.000.000 |
| L1.15.AK_PENDANAAN_DASAR | -100.000.000 | 260.000.000 | -939.064.215 |
| L1.15.AK_PENDANAAN | -100.000.000 | 260.000.000 | -939.064.215 |
| L1.15.ARUS_KAS_BERSIH | 1.835.860.491 | -292.072.193 | -1.325.802.836 |
| AKUN:KAS | 6.035.860.491 | 5.743.788.298 | 4.417.985.462 |
| AKUN:PIUTANG_TALANGAN | 551.612.903 | 488.571.429 | 609.677.419 |
| AKUN:PIUTANG | 6.954.749.926 | 5.956.546.434 | 7.647.113.649 |
| AKUN:CKPN | -79.212.895 | -67.358.867 | -87.507.249 |
| AKUN:UM_BELI | 250.000.000 | 200.000.000 | 300.000.000 |
| AKUN:PREPAID | 25.000.000 | 20.000.000 | 18.000.000 |
| AKUN:PPH25 | 70.000.000 | 140.000.000 | 210.000.000 |
| AKUN:PPN_MASUK | 503.153.138 | 940.865.776 | 1.513.378.107 |
| AKUN:ASET_TETAP | 10.960.000.000 | 11.410.000.000 | 11.170.000.000 |
| AKUN:AKUM | -3.713.833.333 | -3.794.635.417 | -3.773.437.500 |
| AKUN:ADP | 0 | 0 | 0 |
| AKUN:ROU | 0 | 1.198.744.906 | 1.164.495.051 |
| AKUN:UTANG_USAHA | -9.082.842 | -15.793.710 | -17.846.556 |
| AKUN:UTANG_LAIN | -5.385.867.158 | -4.642.408.921 | -6.112.207.543 |
| AKUN:UM_JUAL | -120.000.000 | -90.000.000 | -140.000.000 |
| AKUN:AKRUAL | -809.831.396 | -697.026.287 | -917.196.518 |
| AKUN:UTANG_THR | -459.955.000 | -508.010.000 | 0 |
| AKUN:UTANG_GAJI | -98.109.934 | -108.010.461 | -98.330.891 |
| AKUN:UTANG_BPJS | -19.486.440 | -21.574.273 | -19.486.440 |
| AKUN:ASET_PAJAK_TANGGUHAN | 14.000.000 | 12.000.000 | 10.000.000 |
| AKUN:UTANG_BONUS | -176.771.250 | 0 | -39.471.250 |
| AKUN:LIAB_IMBALAN | -392.000.000 | -374.000.000 | -401.000.000 |
| AKUN:UTANG_PPH | -172.510.672 | -186.856.798 | -254.394.903 |
| AKUN:UTANG_PPN | -141.771.923 | -247.951.521 | -405.050.470 |
| AKUN:UTANG_BANK | -2.400.000.000 | -2.700.000.000 | -2.590.000.000 |
| AKUN:LIAB_SEWA | 0 | -1.192.994.760 | -1.163.930.546 |
| AKUN:PROVISI | -23.000.000 | -63.000.000 | -61.000.000 |
| AKUN:MODAL | -8.000.000.000 | -8.000.000.000 | -8.000.000.000 |
| AKUN:AKUM_OCI | 0 | 0 | 15.000.000 |
| AKUN:SALDO_LABA | -3.369.956.210 | -3.413.819.751 | -3.005.818.484 |
| AKUN:ARM_PERS_OPS | 5.590.154 | 8.685.380 | 7.958.652 |
| AKUN:ARM_UM_OPS | 1.422.441 | 1.238.542 | 1.570.009 |
| AKUN:ARM_PIUTANG_KLAIM | 0 | 3.000.000 | 1.500.000 |
| AKUN:ARM_PDPT_DASAR | -6.112.776.000 | -10.780.378.000 | -17.560.236.000 |
| AKUN:ARM_PDPT_TAMBAHAN | -116.100.000 | -202.550.000 | -331.800.000 |
| AKUN:ARM_PDPT_LEWAT | -21.600.000 | -36.900.000 | -62.100.000 |
| AKUN:POTONGAN | 51.572.000 | 91.628.800 | 148.238.400 |
| AKUN:KLAIM | 1.667.328 | 2.917.824 | 4.793.568 |
| AKUN:ARM_PDPT_KLAIM | 0 | -3.000.000 | -3.000.000 |
| AKUN:PDPT_JASA | -669.112.000 | -1.161.576.600 | -1.902.166.600 |
| AKUN:HPP_JASA | 303.119.648 | 528.998.486 | 867.992.639 |
| AKUN:ARM_SEWA_VENDOR | 4.758.848.000 | 8.396.212.000 | 13.816.258.000 |
| AKUN:ARM_BBM | 28.148.127 | 50.384.365 | 82.307.667 |
| AKUN:ARM_BAHAN_AWAT | 4.362.000 | 7.772.500 | 12.533.500 |
| AKUN:ARM_SERVIS | 7.774.725 | 14.595.017 | 22.877.388 |
| AKUN:ARM_DARURAT | 0 | 6.000.000 | 6.000.000 |
| AKUN:ARM_UJ | 14.698.560 | 26.258.285 | 42.481.707 |
| AKUN:ARM_RUTE | 1.506.000 | 2.667.528 | 4.380.465 |
| AKUN:IDLE | 0 | 47.509.181 | 47.509.181 |
| AKUN:JUAL_KHUSUS | 18.000.000 | 32.000.000 | 52.000.000 |
| AKUN:GAJI_POKOK | 595.308.000 | 1.190.616.000 | 1.785.924.000 |
| AKUN:UPAH_HARIAN | 12.973.590 | 22.524.170 | 36.867.695 |
| AKUN:THR | 48.055.000 | 96.110.000 | 144.165.000 |
| AKUN:BONUS | 39.471.250 | 78.942.500 | 118.413.750 |
| AKUN:IMBALAN | 12.000.000 | 24.000.000 | 36.000.000 |
| AKUN:KOMISI | 31.753.630 | 54.879.453 | 91.136.286 |
| AKUN:PROMOSI | 25.100.000 | 50.350.600 | 75.727.453 |
| AKUN:LISTING | 0 | 0 | 15.000.000 |
| AKUN:CKPN_BEBAN | -8.787.105 | -20.641.133 | -492.751 |
| AKUN:JASA_MANAJEMEN | 5.000.000 | 10.000.000 | 15.000.000 |
| AKUN:AMORT_PREPAID | 5.000.000 | 10.000.000 | 12.000.000 |
| AKUN:PENY | 76.583.333 | 157.385.417 | 236.187.500 |
| AKUN:PENY_ROU | 0 | 34.249.854 | 68.499.709 |
| AKUN:BUNGA_BANK | 20.833.333 | 40.833.333 | 63.333.333 |
| AKUN:BUNGA_SEWA | 0 | 0 | 10.935.785 |
| AKUN:PDPT_BUNGA | -1.500.000 | -3.000.000 | -4.500.000 |
| AKUN:LAIN_LAIN | 0 | -2.000.000 | -2.000.000 |
| AKUN:LABA_JUAL_ASET | 0 | 0 | -10.000.000 |
| AKUN:PROVISI_BEBAN | 3.000.000 | 43.000.000 | 46.000.000 |
| AKUN:PAJAK_KINI | 122.510.672 | 136.856.798 | 249.394.903 |
| AKUN:PAJAK_TANGGUHAN | 1.000.000 | 3.000.000 | 5.000.000 |
| AKUN:BPJS_KES | 23.066.400 | 46.132.800 | 69.199.200 |
| AKUN:BPJS_JHT | 21.336.420 | 42.672.840 | 64.009.260 |
| AKUN:BPJS_JKK | 3.113.964 | 6.227.928 | 9.341.892 |
| AKUN:BPJS_JKM | 1.729.980 | 3.459.960 | 5.189.940 |
| AKUN:BPJS_JP | 11.161.200 | 22.322.400 | 33.483.600 |
| AKUN:GA_SEWA_KANTOR | 35.140.000 | 70.490.840 | 106.018.434 |
| AKUN:GA_UTIL_KANTOR | 6.024.000 | 12.084.144 | 18.174.589 |
| AKUN:GA_KOMUNIKASI | 4.016.000 | 8.056.096 | 12.116.392 |
| AKUN:GA_ATK | 2.510.000 | 5.035.060 | 7.572.745 |
| AKUN:GA_PERJALANAN | 0 | 0 | 0 |
| AKUN:GA_PROFESIONAL | 25.100.000 | 50.350.600 | 75.727.453 |
| AKUN:GA_IZIN | 0 | 0 | 0 |
| AKUN:GA_ASURANSI | 0 | 0 | 0 |
| AKUN:GA_TI | 22.088.000 | 44.308.528 | 66.640.159 |
| AKUN:GA_PEML_KANTOR | 0 | 0 | 0 |
| AKUN:GA_REPRESENTASI | 0 | 0 | 0 |
| AKUN:GA_SUMBANGAN | 0 | 0 | 0 |
| AKUN:GA_BANK | 1.506.000 | 3.021.036 | 4.543.647 |
| AKUN:GA_LAIN_UMUM | 0 | 0 | 0 |
| AKUN:OVH_ARM_ASURANSI | 4.819.200 | 9.667.315 | 14.539.671 |
| AKUN:OVH_ARM_IZIN | 28.112.000 | 56.392.672 | 84.814.747 |
| AKUN:OVH_ARM_BENGKEL | 12.288.960 | 24.409.248 | 36.772.851 |
| AKUN:OVH_ARM_TELEMATIKA | 22.088.000 | 44.308.528 | 66.640.159 |
| AKUN:OVH_ARM_UTILITAS | 14.923.456 | 29.871.811 | 45.051.230 |
| AKUN:OVH_ARM_RT | 9.036.000 | 18.126.216 | 27.261.883 |
| AKUN:GDG_LISTRIK | 20.302.033 | 39.640.840 | 60.663.899 |
| AKUN:GDG_AIR | 3.541.754 | 6.969.129 | 10.612.086 |
| AKUN:GDG_PEML_ALAT | 9.202.525 | 17.646.486 | 27.323.336 |
| AKUN:GDG_PEML_BANG | 7.028.000 | 14.098.168 | 21.203.687 |
| AKUN:GDG_KEAMANAN | 12.048.000 | 24.168.288 | 36.349.177 |
| AKUN:GDG_MUTU | 4.016.000 | 8.056.096 | 12.116.392 |
| AKUN:GDG_ASURANSI | 9.036.000 | 18.126.216 | 27.261.883 |
| AKUN:PENJ_DAGANG | 0 | 0 | 0 |
| AKUN:PROMO_RAFAKSI | 0 | 0 | 0 |
| AKUN:RETUR | 0 | 0 | 0 |
| AKUN:HPP | 0 | 0 | 0 |
| AKUN:RUSAK_RETUR | 0 | 0 | 0 |
| AKUN:SUSUT_SELISIH | 0 | 0 | 0 |
| AKUN:AFKIR | 0 | 0 | 0 |
| AKUN:BEBAN_NRV | 0 | 0 | 0 |
| AKUN:BEBAN_KLAIM_TOLAK | 0 | 0 | 0 |
| AKUN:PENGURANG_PRINSIPAL | 0 | 0 | 0 |
| AKUN:PERS_DAGANG | 0 | 0 | 0 |
| AKUN:PENYISIHAN_PERS | 0 | 0 | 0 |
| AKUN:PIUTANG_PRINSIPAL | 0 | 0 | 0 |
| AKUN:UM_PRINSIPAL | 0 | 0 | 0 |
| AKUN:UTANG_PEMBIAYAAN | 0 | 0 | 0 |
| AKUN:BEBAN_BUNGA_STOK | 0 | 0 | 0 |
| AKUN:KIRIM_BBM | 0 | 0 | 0 |
| AKUN:KIRIM_PERAWATAN | 0 | 0 | 0 |
| AKUN:KIRIM_TOL | 0 | 0 | 0 |
| AKUN:KIRIM_JASA | 0 | 0 | 0 |
| AKUN:BIAYA_SALURAN | 0 | 0 | 0 |
| AKUN:BEBAN_GARANSI | 0 | 0 | 0 |
| AKUN:VARIANS_GUDANG | 0 | 0 | 0 |
| AKUN:ARM_TANGANI | 0 | 0 | 0 |
| AKUN:ARM_INPUT_LAIN | 0 | 0 | 0 |
| AKUN:ARM_DOCKING | 0 | 0 | 0 |
| AKUN:ARM_ASET_UNIT | 0 | 0 | 0 |
| AKUN:ARM_AMORT_DOCKING | 0 | 0 | 0 |
| AKUN:ARM_PENY_UNIT | 0 | 0 | 0 |
| AKUN:VARIANS | 0 | 0 | 0 |
| AKUN:KIRIM | 0 | 0 | 0 |
| AKUN:PPH_FINAL | 0 | 0 | 0 |
| AKUN:UTANG_PPH_FINAL | 0 | 0 | 0 |
| AKUN:SELISIH_KURS | 0 | 0 | 0 |
| AKUN:DERIVATIF | 0 | 0 | 0 |
| AKUN:DERIVATIF_LR | 0 | 0 | 0 |
| AKUN:KAS_DIBATASI_LAIN | 0 | 0 | 0 |

## 7. Pemeriksaan identitas

Selisih dihitung pada presisi penuh; semuanya nol.

| Bulan | Pemeriksaan | Selisih |
|---|---|---|
| awal | tb_awal berjumlah nol | 0 |
| awal | aset - liab - ekuitas pembuka | 0 |
| 2027-01 | aset - liab - ekuitas | 0 |
| 2027-01 | kas - kas metode langsung | 0 |
| 2027-01 | kas awal + arus bersih - kas akhir | 0 |
| 2027-01 | mutasi satuan solar | 0 |
| 2027-01 | stok = target solar | 0 |
| 2027-01 | saldo Rp = stok x rata-rata solar | 0 |
| 2027-01 | mutasi satuan pelumas dan ban | 0 |
| 2027-01 | stok = target pelumas dan ban | 0 |
| 2027-01 | saldo Rp = stok x rata-rata pelumas dan ban | 0 |
| 2027-01 | isi gudang = target | 0 |
| 2027-01 | pool E6 - alokasi - menganggur | 0 |
| 2027-01 | tarif E6 - alokasi | 0 |
| 2027-01 | pool E1 - biaya gudang - menganggur | 0 |
| 2027-01 | biaya bersama - E6 - E1 | 0 |
| 2027-01 | shipment - vendor - sendiri | 0 |
| 2027-02 | aset - liab - ekuitas | 0 |
| 2027-02 | kas - kas metode langsung | 0 |
| 2027-02 | kas awal + arus bersih - kas akhir | 0 |
| 2027-02 | mutasi satuan solar | 0 |
| 2027-02 | stok = target solar | 0 |
| 2027-02 | saldo Rp = stok x rata-rata solar | 0 |
| 2027-02 | mutasi satuan pelumas dan ban | 0 |
| 2027-02 | stok = target pelumas dan ban | 0 |
| 2027-02 | saldo Rp = stok x rata-rata pelumas dan ban | 0 |
| 2027-02 | isi gudang = target | 0 |
| 2027-02 | pool E6 - alokasi - menganggur | 0 |
| 2027-02 | tarif E6 - alokasi | 0 |
| 2027-02 | pool E1 - biaya gudang - menganggur | 0 |
| 2027-02 | biaya bersama - E6 - E1 | 0 |
| 2027-02 | shipment - vendor - sendiri | 0 |
| 2027-03 | aset - liab - ekuitas | 0 |
| 2027-03 | kas - kas metode langsung | 0 |
| 2027-03 | kas awal + arus bersih - kas akhir | 0 |
| 2027-03 | mutasi satuan solar | 0 |
| 2027-03 | stok = target solar | 0 |
| 2027-03 | saldo Rp = stok x rata-rata solar | 0 |
| 2027-03 | mutasi satuan pelumas dan ban | 0 |
| 2027-03 | stok = target pelumas dan ban | 0 |
| 2027-03 | saldo Rp = stok x rata-rata pelumas dan ban | 0 |
| 2027-03 | isi gudang = target | 0 |
| 2027-03 | pool E6 - alokasi - menganggur | 0 |
| 2027-03 | tarif E6 - alokasi | 0 |
| 2027-03 | pool E1 - biaya gudang - menganggur | 0 |
| 2027-03 | biaya bersama - E6 - E1 | 0 |
| 2027-03 | shipment - vendor - sendiri | 0 |

Kontrol TB (bagian O.2) diperiksa di `tulis.py`: jumlah akun neraca nol, dan jumlah akun laba rugi tanpa IDLE sama dengan minus laba bersih kumulatif, tiap bulan.
