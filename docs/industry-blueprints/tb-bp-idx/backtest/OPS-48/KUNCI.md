# KUNCI OPS-48: skenario rekaan hotel (REKAAN)

Disusun dari `KEBIJAKAN.md` OPS-48 dan `masukan/` yang sudah ditetapkan, dengan pola lapis umum hitung tangan OPS-40. Tidak ada registry, mesin, atau keluaran mesin yang dibaca. Hitungan memakai pecahan penuh (K-01); angka di sini ditampilkan sampai 2 desimal, `kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` 6 desimal. Skrip: `/home/claude/skenario_ops48/kunci/hitung.py`, `tulis.py`, `kunci_md.py`. Tafsiran ada di `CATATAN-PENYUSUN.md`.

## 1. Cerita bisnis

Sebuah hotel rekaan menjual 120 kamar per malam dan 4 ruang pertemuan per sesi (2 sesi per hari) lewat tiga kanal: langsung, OTA (komisi 15%), dan korporat. Tamu juga membeli makanan di restoran, paket banquet, serta minibar dan laundry. Sebagian kamar out of order tiap bulan. Tamu langsung dan korporat membayar sebagian di muka, semua kanal menaruh deposit jaminan, dan no-show ditagih dari deposit itu. Harga kamar dan ruang ditambah pajak daerah 10% dan service charge 5%, yang disetor bulan berikutnya.

Februari sepi: okupansi total di bawah okupansi normal 70%, jadi timbul beban kapasitas menganggur. Maret penuh: permintaan kamar 3.900 malam melebihi kapasitas 3.689, dipenuhi pro rata. Upah naik 4% mulai Februari. Kendaraan antar jemput disewa mulai Februari, renovasi kamar siap Maret, kendaraan operasional dilepas rugi di Maret, THR dibayar Maret, dan dividen Rp2 miliar di Maret membuat rekening koran ditarik lagi.

## 2. Angka masukan

### Kalender dan indeks (K-05, K-07)

| Bulan | Hari kalender | Inflasi | Indeks inflasi | Kenaikan upah | Indeks upah |
|---|---|---|---|---|---|
| 2027-01 | 31 | 0,4% | 1,004 | 0% | 1 |
| 2027-02 | 28 | 0,3% | 1,007012 | 4% | 1,04 |
| 2027-03 | 31 | 0,5% | 1,01204706 | 0% | 1,04 |

### Semua isian (`masukan/isian.csv`, apa adanya)

| Input | Arti | Untuk | Nilai |
|---|---|---|---|
| L1.1.STATUS | Status periode | - | BP |
| L1.1.HARI_LIBUR | Hari libur dan hari tidak bekerja | - | 01: 6; 02: 5; 03: 5 |
| L1.1.INFLASI | Inflasi bulanan | - | 01: 0,004; 02: 0,003; 03: 0,005 |
| L1.1.NAIK_UPAH | Kenaikan upah minimum | - | 02: 0,04 |
| L1.9.LEMBUR_PCT | Lembur terhadap gaji | k=LANGSUNG | 0,1 |
| L1.9.FAKTOR_THR | THR dalam kelipatan gaji | k=LANGSUNG | 1 |
| L1.9.FAKTOR_BONUS | Bonus dalam kelipatan gaji | k=LANGSUNG | 1 |
| L1.9.LEMBUR_PCT | Lembur terhadap gaji | k=TIDAK_LANGSUNG | 0,05 |
| L1.9.FAKTOR_THR | THR dalam kelipatan gaji | k=TIDAK_LANGSUNG | 1 |
| L1.9.FAKTOR_BONUS | Bonus dalam kelipatan gaji | k=TIDAK_LANGSUNG | 1 |
| L1.9.FAKTOR_THR | THR dalam kelipatan gaji | k=STAF_PABRIK | 1 |
| L1.9.FAKTOR_BONUS | Bonus dalam kelipatan gaji | k=STAF_PABRIK | 1 |
| L1.9.FAKTOR_THR | THR dalam kelipatan gaji | k=JUAL | 1 |
| L1.9.FAKTOR_BONUS | Bonus dalam kelipatan gaji | k=JUAL | 1 |
| L1.9.FAKTOR_THR | THR dalam kelipatan gaji | k=UMUM | 1 |
| L1.9.FAKTOR_BONUS | Bonus dalam kelipatan gaji | k=UMUM | 2 |
| L1.9.BULAN_THR | Bulan pembayaran THR | - | 3 |
| L1.9.BULAN_BONUS | Bulan pembayaran bonus | - | 12 |
| L1.9.TARIF_KES | Tarif BPJS Kesehatan porsi pemberi kerja | - | 0,04 |
| L1.9.BATAS_KES | Batas atas dasar iuran BPJS Kesehatan | - | 12.000.000 |
| L1.9.TARIF_JHT | Tarif BPJS TK JHT porsi pemberi kerja | - | 0,037 |
| L1.9.TARIF_JKK | Tarif BPJS TK JKK porsi pemberi kerja | - | 0,0054 |
| L1.9.TARIF_JKM | Tarif BPJS TK JKM porsi pemberi kerja | - | 0,003 |
| L1.9.TARIF_JP | Tarif BPJS TK JP porsi pemberi kerja | - | 0,02 |
| L1.9.BATAS_JP | Batas atas dasar iuran BPJS TK JP | - | 10.000.000 |
| L1.9.HARI_BAYAR_GAJI | Hari gaji dan upah belum dibayar pada akhir bulan | - | 4 |
| L1.9.HARI_BAYAR_BPJS | Hari iuran BPJS belum disetor pada akhir bulan | - | 12 |
| L1.12.HARI_AKRUAL | Hari beban belum ditagih | - | 6 |
| L1.9.BAYAR_PESANGON | Pembayaran pesangon | - | 02: 6.000.000 |
| L1.9.UKUR_ULANG | Kerugian (keuntungan) pengukuran kembali imbalan kerja | - | 03: 5.000.000 |
| L1.18.PORSI_ENTITAS | Porsi entitas ini | - | 0,25 |
| L1.12.TUJUAN_SEWA | Tujuan beban sewa | l=kendaraan antar jemput sewa | PABRIK |
| L1.12.MULAI_SEWA | Bulan mulai sewa | l=kendaraan antar jemput sewa | 2027-02 |
| L1.12.MASA_SEWA | Masa sewa | l=kendaraan antar jemput sewa | 24 |
| L1.12.DISKONTO | Suku bunga inkremental tahunan | l=kendaraan antar jemput sewa | 0,12 |
| L1.12.MASA_MANFAAT | Masa manfaat pembayaran di muka | - | 12 |
| L1.13.TARIF_PPN | Tarif PPN | - | 0,11 |
| L1.13.TARIF_PPH | Tarif PPh badan | - | 0,22 |
| L1.9.HC_DASAR | Karyawan bulanan yang diisi langsung | k=LANGSUNG | 18 |
| L1.9.GAJI_POKOK | Gaji pokok per orang | k=LANGSUNG | 4.800.000 |
| L1.9.TUNJANGAN | Tunjangan tetap per orang | k=LANGSUNG | 500.000 |
| L1.9.HC_DASAR | Karyawan bulanan yang diisi langsung | k=TIDAK_LANGSUNG | 20 |
| L1.9.GAJI_POKOK | Gaji pokok per orang | k=TIDAK_LANGSUNG | 4.500.000 |
| L1.9.TUNJANGAN | Tunjangan tetap per orang | k=TIDAK_LANGSUNG | 400.000 |
| L1.9.HC_DASAR | Karyawan bulanan yang diisi langsung | k=STAF_PABRIK | 6 |
| L1.9.GAJI_POKOK | Gaji pokok per orang | k=STAF_PABRIK | 10.000.000 |
| L1.9.TUNJANGAN | Tunjangan tetap per orang | k=STAF_PABRIK | 1.500.000 |
| L1.9.HC_DASAR | Karyawan bulanan yang diisi langsung | k=JUAL | 5 |
| L1.9.GAJI_POKOK | Gaji pokok per orang | k=JUAL | 7.000.000 |
| L1.9.TUNJANGAN | Tunjangan tetap per orang | k=JUAL | 1.500.000 |
| L1.9.HC_DASAR | Karyawan bulanan yang diisi langsung | k=UMUM | 8 |
| L1.9.GAJI_POKOK | Gaji pokok per orang | k=UMUM | 10.000.000 |
| L1.9.TUNJANGAN | Tunjangan tetap per orang | k=UMUM | 2.500.000 |
| L1.9.TARIF_JAM_HARIAN | Tarif upah harian per jam | - | 25.000 |
| L1.9.IMBALAN_KERJA | Beban imbalan pascakerja | - | 01: 12.000.000; 02: 12.000.000; 03: 12.000.000 |
| L1.10.UTIL_KANTOR_DASAR | Listrik dan air kantor, dasar harga awal | d=keuangan dan umum | 6.000.000 |
| L1.10.PROFESIONAL_DASAR | Jasa profesional, dasar harga awal | d=keuangan dan umum | 30.000.000 |
| L1.10.ATK_DASAR | Alat tulis dan cetakan, dasar harga awal | d=keuangan dan umum | 4.000.000 |
| L1.10.TI_DASAR | Langganan perangkat lunak dan TI, dasar harga awal | d=keuangan dan umum | 15.000.000 |
| L1.10.KOMUNIKASI_DASAR | Telepon dan internet, dasar harga awal | d=keuangan dan umum | 5.000.000 |
| L1.10.PERJALANAN_DASAR | Perjalanan dinas, dasar harga awal | d=keuangan dan umum | 5.000.000 |
| L1.10.IZIN_DASAR | Perizinan dan retribusi, dasar harga awal | d=keuangan dan umum | 6.000.000 |
| L1.18.BIAYA_BERSAMA | Biaya bersama grup | - | 01: 60.000.000; 02: 60.000.000; 03: 60.000.000 |
| L1.12.PROVISI_BEBAN | Pembentukan provisi | - | 01: 20.000.000 |
| L1.12.PROVISI_PAKAI | Pemakaian provisi | - | 03: 8.000.000 |
| L1.15.LAIN_LAIN | Pendapatan (beban) lain-lain lainnya | - | 02: 3.000.000 |
| L1.15.PDPT_BUNGA | Pendapatan bunga | - | 01: 1.500.000; 02: 1.500.000; 03: 1.500.000 |
| L1.8.KOMISI_PCT | Komisi penjualan | c=kanal OTA | 0,15 |
| L1.8.PROMOSI_DASAR | Promosi dan iklan, dasar harga awal | - | 40.000.000 |
| L1.8.LISTING | Biaya pajang dan listing | c=kanal OTA | 02: 15.000.000 |
| L1.14.CKPN_PCT | Tingkat kerugian kredit | c=kanal langsung | 0,005 |
| L1.14.DSO | Hari piutang | c=kanal langsung | 2 |
| L1.13.PORSI_KENA_PPN | Porsi penjualan kena PPN | c=kanal langsung | 0 |
| L1.14.CKPN_PCT | Tingkat kerugian kredit | c=kanal OTA | 0,01 |
| L1.14.DSO | Hari piutang | c=kanal OTA | 30 |
| L1.13.PORSI_KENA_PPN | Porsi penjualan kena PPN | c=kanal OTA | 0 |
| L1.14.CKPN_PCT | Tingkat kerugian kredit | c=kanal korporat | 0,02 |
| L1.14.DSO | Hari piutang | c=kanal korporat | 45 |
| L1.13.PORSI_KENA_PPN | Porsi penjualan kena PPN | c=kanal korporat | 0 |
| L1.13.PORSI_PPN_MASUKAN | Porsi pembelian dengan PPN dapat dikreditkan | - | 0 |
| L1.14.DPO_BAHAN | Hari utang pemasok bahan | - | 30 |
| L1.14.DPO_LAIN | Hari utang opex | - | 25 |
| L1.11.TUJUAN | Tujuan beban penyusutan | a=bangunan hotel | PABRIK |
| L1.11.UMUR | Umur manfaat | a=bangunan hotel | 360 |
| L1.11.TGL | Tanggal perolehan aset lama | a=bangunan hotel | 2018-01 |
| L1.11.HARGA_AWAL | Harga perolehan saldo awal | a=bangunan hotel | 72.000.000.000 |
| L1.11.AKUM_AWAL | Akumulasi penyusutan saldo awal | a=bangunan hotel | 21.600.000.000 |
| L1.11.TUJUAN | Tujuan beban penyusutan | a=mesin dan instalasi gedung | PABRIK |
| L1.11.UMUR | Umur manfaat | a=mesin dan instalasi gedung | 180 |
| L1.11.NILAI_SISA | Nilai sisa | a=mesin dan instalasi gedung | 1.500.000.000 |
| L1.11.TGL | Tanggal perolehan aset lama | a=mesin dan instalasi gedung | 2018-01 |
| L1.11.HARGA_AWAL | Harga perolehan saldo awal | a=mesin dan instalasi gedung | 15.000.000.000 |
| L1.11.AKUM_AWAL | Akumulasi penyusutan saldo awal | a=mesin dan instalasi gedung | 7.020.000.000 |
| L1.11.TUJUAN | Tujuan beban penyusutan | a=renovasi kamar | PABRIK |
| L1.11.UMUR | Umur manfaat | a=renovasi kamar | 96 |
| L1.11.TUJUAN | Tujuan beban penyusutan | a=kendaraan operasional | JUAL |
| L1.11.UMUR | Umur manfaat | a=kendaraan operasional | 96 |
| L1.11.NILAI_SISA | Nilai sisa | a=kendaraan operasional | 60.000.000 |
| L1.11.TGL | Tanggal perolehan aset lama | a=kendaraan operasional | 2023-01 |
| L1.11.HARGA_AWAL | Harga perolehan saldo awal | a=kendaraan operasional | 420.000.000 |
| L1.11.AKUM_AWAL | Akumulasi penyusutan saldo awal | a=kendaraan operasional | 180.000.000 |
| L1.11.TUJUAN | Tujuan beban penyusutan | a=peralatan kantor | UMUM |
| L1.11.UMUR | Umur manfaat | a=peralatan kantor | 48 |
| L1.11.TGL | Tanggal perolehan aset lama | a=peralatan kantor | 2024-07 |
| L1.11.HARGA_AWAL | Harga perolehan saldo awal | a=peralatan kantor | 360.000.000 |
| L1.11.AKUM_AWAL | Akumulasi penyusutan saldo awal | a=peralatan kantor | 225.000.000 |
| L1.11.CAPEX | Pembayaran capex | a=renovasi kamar | 01: 900.000.000; 02: 600.000.000 |
| L1.11.BULAN_SIAP | Bulan siap pakai | a=renovasi kamar | 2027-03 |
| L1.11.BULAN_LEPAS | Bulan pelepasan | a=kendaraan operasional | 2027-03 |
| L1.11.HASIL_JUAL | Hasil pelepasan | a=kendaraan operasional | 03: 230.000.000 |
| L1.12.PREPAID_BAYAR | Pembayaran di muka | - | 01: 180.000.000 |
| L1.12.BAYAR_SEWA | Pembayaran sewa | l=kendaraan antar jemput sewa | 02: 18.000.000; 03: 18.000.000 |
| L1.12.JENIS | Jenis fasilitas | f=kredit investasi | BERJANGKA |
| L1.12.BUNGA_PCT | Suku bunga tahunan | f=kredit investasi | 0,105 |
| L1.12.JENIS | Jenis fasilitas | f=rekening koran | REVOLVER |
| L1.12.BUNGA_PCT | Suku bunga tahunan | f=rekening koran | 0,125 |
| L1.12.ANGSURAN | Angsuran pokok | f=kredit investasi | 01: 350.000.000; 02: 350.000.000; 03: 350.000.000 |
| L1.12.PLAFON | Plafon fasilitas | f=rekening koran | 3.000.000.000 |
| L1.12.KAS_MIN | Saldo kas minimum | - | 1.500.000.000 |
| L1.13.PPH25 | Angsuran PPh 25 | - | 01: 180.000.000; 02: 180.000.000; 03: 180.000.000 |
| L1.13.KOREKSI | Koreksi fiskal | - | 01: 8.000.000; 02: 8.000.000; 03: 8.000.000 |
| L1.13.PAJAK_TANGGUHAN_SALDO | Aset (liabilitas) pajak tangguhan neto | - | 01: 12.000.000; 02: 13.000.000; 03: 12.500.000 |
| L1.13.BAYAR_PPH29 | Pelunasan PPh 29 | - | 03: 150.000.000 |
| L1.13.DIVIDEN | Dividen dibayar | - | 03: 2.000.000.000 |
| L2.E5.HARI_TUTUP | Hari tidak buka dalam bulan | t=ruang pertemuan | 02: 3 |
| L2.E5.BASIS_UPAH | Basis upah per tipe | t=kamar hotel | JAM |
| L2.E5.BASIS_UPAH | Basis upah per tipe | t=ruang pertemuan | BULANAN |
| L2.E5.LUAS_UNIT | Luas per unit | t=kamar hotel | 32 |
| L2.E5.LUAS_UNIT | Luas per unit | t=ruang pertemuan | 150 |
| L2.E5.JAM_ALAT_UNIT | Jam alat per unit-waktu terjual | t=kamar hotel | 10 |
| L2.E5.JAM_ALAT_UNIT | Jam alat per unit-waktu terjual | t=ruang pertemuan | 6 |
| L2.E5.JAM_ORANG_HARI | Jam kerja per orang per hari kerja | - | 8 |
| L2.E5.HC_HARIAN | Pekerja harian dan borongan | - | 6 |
| L2.E5.DIO_BAHAN | Hari stok bahan | m=amenities dan linen | 30 |
| L2.E5.DIO_BAHAN | Hari stok bahan | m=bahan makanan dan minuman | 7 |
| L2.E5.DIO_BAHAN | Hari stok bahan | m=suku cadang perbaikan | 60 |
| L2.E5.ENERGI_UNIT_Q | Energi per satuan layanan | q=restoran, j=gas | 0,15 |
| L2.E5.ENERGI_UNIT_Q | Energi per satuan layanan | q=banquet, j=gas | 0,1 |
| L2.E5.HARI_BELUM_TAGIH | Hari layanan selesai belum bernota | c=kanal OTA | 2 |
| L2.E5.HARI_BELUM_TAGIH | Hari layanan selesai belum bernota | c=kanal korporat | 3 |
| L2.E5.BEBAN_JUAL_LAIN | Beban penjualan khusus | c=kanal korporat | 01: 8.000.000; 02: 8.000.000; 03: 10.000.000 |
| L2.E5.PORSI_BERSAMA | Porsi biaya bersama yang dipikul engine ini | - | 1 |
| L2.E5.POOL_LISTRIK_DASAR | Listrik dan energi fasilitas, dasar harga awal | - | 60.000.000 |
| L2.E5.POOL_AIR_DASAR | Air dan utilitas fasilitas, dasar harga awal | - | 15.000.000 |
| L2.E5.POOL_PEML_ALAT_DASAR | Pemeliharaan peralatan, dasar harga awal | - | 25.000.000 |
| L2.E5.POOL_PEML_BANG_DASAR | Pemeliharaan bangunan dan area, dasar harga awal | - | 30.000.000 |
| L2.E5.POOL_KEBERSIHAN_DASAR | Kebersihan dan keamanan, dasar harga awal | - | 35.000.000 |
| L2.E5.POOL_MUTU_DASAR | Keselamatan dan mutu layanan, dasar harga awal | - | 8.000.000 |
| L2.E5.POOL_ASURANSI_DASAR | Asuransi operasi, dasar harga awal | - | 20.000.000 |
| L2.E5.POOL_LISTRIK_TARIF | Listrik dan energi fasilitas, tarif per satuan basis | - | 1.500 |
| L2.E5.POOL_AIR_TARIF | Air dan utilitas fasilitas, tarif per satuan basis | - | 1.000 |
| L2.E5.POOL_PEML_ALAT_TARIF | Pemeliharaan peralatan, tarif per satuan basis | - | 400 |
| L2.E5.POOL_VAR_PCT | Porsi variabel pool | g=SDM tidak langsung | 0,2 |
| L2.E5.POOL_VAR_PCT | Porsi variabel pool | g=listrik fasilitas | 0,5 |
| L2.E5.POOL_VAR_PCT | Porsi variabel pool | g=air dan utilitas | 0,4 |
| L2.E5.POOL_VAR_PCT | Porsi variabel pool | g=pemeliharaan peralatan | 0,3 |
| L2.E5.OKUPANSI_NORMAL | Okupansi normal | - | 0,7 |
| L3.OPS48.KAMAR_FISIK | Kamar fisik atau ruang pertemuan terpasang | t=kamar hotel | 120 |
| L3.OPS48.KAMAR_FISIK | Kamar fisik atau ruang pertemuan terpasang | t=ruang pertemuan | 4 |
| L3.OPS48.HARI_OOO | Hari out of order menurut perintah kerja | t=kamar hotel | 01: 62; 02: 112; 03: 31 |
| L3.OPS48.PUTARAN_JUAL | Malam atau sesi dijual per hari | t=kamar hotel | 1 |
| L3.OPS48.PUTARAN_JUAL | Malam atau sesi dijual per hari | t=ruang pertemuan | 2 |
| L3.OPS48.MALAM_DIMINTA | Malam atau sesi diminta | t=kamar hotel, c=kanal langsung | 01: 900; 02: 620; 03: 1.150 |
| L3.OPS48.MALAM_DIMINTA | Malam atau sesi diminta | t=kamar hotel, c=kanal OTA | 01: 1.300; 02: 950; 03: 1.750 |
| L3.OPS48.MALAM_DIMINTA | Malam atau sesi diminta | t=kamar hotel, c=kanal korporat | 01: 650; 02: 480; 03: 1.000 |
| L3.OPS48.MALAM_DIMINTA | Malam atau sesi diminta | t=ruang pertemuan, c=kanal langsung | 01: 40; 02: 25; 03: 50 |
| L3.OPS48.MALAM_DIMINTA | Malam atau sesi diminta | t=ruang pertemuan, c=kanal korporat | 01: 110; 02: 70; 03: 150 |
| L3.OPS48.TARIF_BAR | Tarif per unit-waktu per kanal | t=kamar hotel, c=kanal langsung | 850.000 |
| L3.OPS48.TARIF_BAR | Tarif per unit-waktu per kanal | t=kamar hotel, c=kanal OTA | 780.000 |
| L3.OPS48.TARIF_BAR | Tarif per unit-waktu per kanal | t=kamar hotel, c=kanal korporat | 700.000 |
| L3.OPS48.TARIF_BAR | Tarif per unit-waktu per kanal | t=ruang pertemuan, c=kanal langsung | 3.500.000 |
| L3.OPS48.TARIF_BAR | Tarif per unit-waktu per kanal | t=ruang pertemuan, c=kanal korporat | 3.000.000 |
| L3.OPS48.DISKON_POSTING | Porsi tarif posting di bawah rate sheet | t=kamar hotel, c=kanal langsung | 0,02 |
| L3.OPS48.DISKON_POSTING | Porsi tarif posting di bawah rate sheet | t=kamar hotel, c=kanal OTA | 0,01 |
| L3.OPS48.DISKON_POSTING | Porsi tarif posting di bawah rate sheet | t=kamar hotel, c=kanal korporat | 0,03 |
| L3.OPS48.DISKON_POSTING | Porsi tarif posting di bawah rate sheet | t=ruang pertemuan, c=kanal korporat | 0,05 |
| L3.OPS48.NOSHOW_PCT | Porsi malam no-show atau batal terlambat | c=kanal langsung | 0,03 |
| L3.OPS48.NOSHOW_TAGIH_PCT | Porsi no-show yang ditagih | c=kanal langsung | 0,5 |
| L3.OPS48.PORSI_JAMINAN | Porsi tagihan kamar yang dijamin deposit | c=kanal langsung | 0,2 |
| L3.OPS48.PORSI_MUKA | Porsi tagihan dibayar di muka | c=kanal langsung | 0,15 |
| L3.OPS48.MASA_UANG_MUKA | Bulan dari uang muka sampai tamu menginap | c=kanal langsung | 2 |
| L3.OPS48.NOSHOW_PCT | Porsi malam no-show atau batal terlambat | c=kanal OTA | 0,05 |
| L3.OPS48.NOSHOW_TAGIH_PCT | Porsi no-show yang ditagih | c=kanal OTA | 1 |
| L3.OPS48.PORSI_JAMINAN | Porsi tagihan kamar yang dijamin deposit | c=kanal OTA | 0,1 |
| L3.OPS48.NOSHOW_PCT | Porsi malam no-show atau batal terlambat | c=kanal korporat | 0,02 |
| L3.OPS48.NOSHOW_TAGIH_PCT | Porsi no-show yang ditagih | c=kanal korporat | 0,3 |
| L3.OPS48.PORSI_JAMINAN | Porsi tagihan kamar yang dijamin deposit | c=kanal korporat | 0,1 |
| L3.OPS48.PORSI_MUKA | Porsi tagihan dibayar di muka | c=kanal korporat | 0,1 |
| L3.OPS48.MASA_UANG_MUKA | Bulan dari uang muka sampai tamu menginap | c=kanal korporat | 3 |
| L3.OPS48.TARIF_PB1 | Tarif pajak daerah atas jasa hotel | - | 0,1 |
| L3.OPS48.TARIF_SC | Tarif service charge | - | 0,05 |
| L3.OPS48.KAMAR_PER_ATTENDANT | Kamar per attendant per shift | t=kamar hotel | 14 |
| L3.OPS48.KAMAR_PER_ATTENDANT | Kamar per attendant per shift | t=ruang pertemuan | 4 |
| L3.OPS48.JAM_SHIFT | Jam kerja per shift | - | 8 |
| L3.OPS48.AMENITI_KAMAR | Amenities dan linen per kamar terjual | - | 1 |
| L3.OPS48.HARGA_AMENITI | Harga amenities dan linen | - | 01: 35.000; 02: 35.000; 03: 36.500 |
| L3.OPS48.MINIBAR_PER_KAMAR | Transaksi minibar dan laundry per kamar terjual | - | 0,3 |
| L3.OPS48.TARIF_MINIBAR | Tarif rata-rata minibar dan laundry | c=kanal langsung | 60.000 |
| L3.OPS48.AVERAGE_CHECK | Average check restoran | c=kanal langsung | 125.000 |
| L3.OPS48.TARIF_MINIBAR | Tarif rata-rata minibar dan laundry | c=kanal OTA | 60.000 |
| L3.OPS48.AVERAGE_CHECK | Average check restoran | c=kanal OTA | 125.000 |
| L3.OPS48.TARIF_MINIBAR | Tarif rata-rata minibar dan laundry | c=kanal korporat | 60.000 |
| L3.OPS48.AVERAGE_CHECK | Average check restoran | c=kanal korporat | 115.000 |
| L3.OPS48.COVER_PER_KAMAR | Cover restoran per kamar terjual | - | 0,8 |
| L3.OPS48.PAX_PER_SESI | Pax banquet per sesi terjual | - | 25 |
| L3.OPS48.HARGA_PER_PAX | Harga banquet per pax | c=kanal langsung | 185.000 |
| L3.OPS48.HARGA_PER_PAX | Harga banquet per pax | c=kanal korporat | 175.000 |
| L3.OPS48.RESEP_COVER | Bahan makanan dan minuman per cover | - | 0,5 |
| L3.OPS48.RESEP_PAX | Bahan makanan dan minuman per pax banquet | - | 0,6 |
| L3.OPS48.HARGA_BAHAN_FNB | Harga bahan makanan dan minuman | - | 01: 80.000; 02: 82.000; 03: 82.000 |
| L3.OPS48.LISTRIK_KAMAR | Listrik per kamar terjual | - | 25 |
| L3.OPS48.AIR_KAMAR | Air per kamar terjual | - | 0,6 |
| L3.OPS48.GAS_KAMAR | Gas per kamar terjual | - | 0,3 |
| L3.OPS48.HARGA_LISTRIK | Tarif listrik | - | 1.450 |
| L3.OPS48.HARGA_AIR | Tarif air | - | 12.000 |
| L3.OPS48.HARGA_GAS | Harga gas | - | 18.000 |
| L3.OPS48.SUKU_CADANG_KAMAR | Suku cadang per kamar terjual | - | 0,02 |
| L3.OPS48.HARGA_SUKU_CADANG | Harga suku cadang | - | 150.000 |

### Saldo pembuka 31 Des 2026 (yang tidak nol)

| Pos | Untuk | Nilai |
|---|---|---|
| L1.15.KAS | - | 2.500.000.000 |
| L1.14.PIUTANG | c=kanal langsung | 60.000.000 |
| L1.14.CKPN_SALDO | c=kanal langsung | 300.000 |
| L1.14.PIUTANG | c=kanal OTA | 950.000.000 |
| L1.14.CKPN_SALDO | c=kanal OTA | 9.500.000 |
| L1.14.PIUTANG | c=kanal korporat | 1.100.000.000 |
| L1.14.CKPN_SALDO | c=kanal korporat | 22.000.000 |
| L2.E5.STOK_UNIT | m=amenities dan linen | 3.000 |
| L2.E5.SALDO_BAHAN | m=amenities dan linen | 105.000.000 |
| L2.E5.STOK_UNIT | m=bahan makanan dan minuman | 450 |
| L2.E5.SALDO_BAHAN | m=bahan makanan dan minuman | 36.000.000 |
| L2.E5.STOK_UNIT | m=suku cadang perbaikan | 120 |
| L2.E5.SALDO_BAHAN | m=suku cadang perbaikan | 18.000.000 |
| L2.E5.SALDO_MUKA | c=kanal langsung | 70.000.000 |
| L2.E5.SALDO_DEPOSIT | c=kanal langsung | 40.000.000 |
| L2.E5.SALDO_PUNGUT | c=kanal langsung | 120.000.000 |
| L2.E5.ASET_KONTRAK | c=kanal OTA | 50.000.000 |
| L2.E5.SALDO_DEPOSIT | c=kanal OTA | 20.000.000 |
| L2.E5.SALDO_PUNGUT | c=kanal OTA | 160.000.000 |
| L2.E5.ASET_KONTRAK | c=kanal korporat | 65.000.000 |
| L2.E5.SALDO_MUKA | c=kanal korporat | 110.000.000 |
| L2.E5.SALDO_DEPOSIT | c=kanal korporat | 30.000.000 |
| L2.E5.SALDO_PUNGUT | c=kanal korporat | 110.000.000 |
| L1.11.HARGA | a=bangunan hotel | 72.000.000.000 |
| L1.11.AKUM | a=bangunan hotel | 21.600.000.000 |
| L1.11.HARGA | a=mesin dan instalasi gedung | 15.000.000.000 |
| L1.11.AKUM | a=mesin dan instalasi gedung | 7.020.000.000 |
| L1.11.HARGA | a=kendaraan operasional | 420.000.000 |
| L1.11.AKUM | a=kendaraan operasional | 180.000.000 |
| L1.11.HARGA | a=peralatan kantor | 360.000.000 |
| L1.11.AKUM | a=peralatan kantor | 225.000.000 |
| L1.12.PINJAMAN | f=kredit investasi | 25.000.000.000 |
| L1.12.PINJAMAN | f=rekening koran | 500.000.000 |
| L1.12.PREPAID_SALDO | - | 30.000.000 |
| L1.12.AKRUAL | - | 150.000.000 |
| L1.12.PROVISI | - | 40.000.000 |
| L1.14.UTANG_BAHAN | - | 160.000.000 |
| L1.14.UTANG_LAIN | - | 450.000.000 |
| L1.9.UTANG_GAJI | k=LANGSUNG | 12.309.677 |
| L1.9.UTANG_BPJS | k=LANGSUNG | 4.062.194 |
| L1.9.UTANG_THR | k=LANGSUNG | 71.550.000 |
| L1.9.UTANG_GAJI | k=TIDAK_LANGSUNG | 12.645.161 |
| L1.9.UTANG_BPJS | k=TIDAK_LANGSUNG | 4.172.903 |
| L1.9.UTANG_THR | k=TIDAK_LANGSUNG | 73.500.000 |
| L1.9.UTANG_GAJI | k=STAF_PABRIK | 8.903.226 |
| L1.9.UTANG_BPJS | k=STAF_PABRIK | 2.938.065 |
| L1.9.UTANG_THR | k=STAF_PABRIK | 51.750.000 |
| L1.9.UTANG_GAJI | k=JUAL | 5.483.871 |
| L1.9.UTANG_BPJS | k=JUAL | 1.809.677 |
| L1.9.UTANG_THR | k=JUAL | 31.875.000 |
| L1.9.UTANG_GAJI | k=UMUM | 12.903.226 |
| L1.9.UTANG_BPJS | k=UMUM | 4.258.065 |
| L1.9.UTANG_THR | k=UMUM | 75.000.000 |
| L1.9.LIAB_IMBALAN | - | 900.000.000 |
| L1.13.UTANG_PPH | - | 200.000.000 |
| L1.13.PAJAK_TANGGUHAN_SALDO | - | 11.000.000 |
| L1.13.MODAL | - | 30.000.000.000 |
| L1.13.SALDO_LABA | - | 5.215.038.935 |

Aset 63.648.200.000 = liabilitas 28.433.161.065 + ekuitas 35.215.038.935. Aset modal kerja 2.382.200.000; liabilitas modal kerja 2.933.161.065.

Sewa (K-64): nilai kini 24 pembayaran 18 juta di muka, 1% per bulan = 386.204.780,34; penyusutan aset hak guna = 386.204.780,34 ÷ 24 = 16.091.865,85 per bulan.

## 3. Langkah hitung per bulan

### 2027-01

**Kapasitas dan volume (K-20 sampai K-23a)**

- kamar hotel: tidak tersedia 62 ÷ 31 = 2; tersedia 120 − 2 = 118; kapasitas 118 × 31 hari × 1 = 3.658; diminta 2.850; terjual 2.850 (okupansi 77,9114%); jam orang 2.850 × 0,571429 = 1.628,57; jam alat 2.850 × 10 = 28.500.
- ruang pertemuan: tidak tersedia 0 ÷ 31 = 0; tersedia 4 − 0 = 4; kapasitas 4 × 31 hari × 2 = 248; diminta 150; terjual 150 (okupansi 60,4839%); jam orang 150 × 2 = 300; jam alat 150 × 6 = 900.
- Okupansi total 3.000 ÷ 3.906 = 76,8049%; faktor serap min(1; 0,768049 ÷ 0,7) = 1.

**Pendapatan kamar dan ruang (K-10 sampai K-14, K-21)**

| Tipe | Kanal | Diminta | Terjual | Ditolak | Tarif | Kotor | Potongan | Neto |
|---|---|---|---|---|---|---|---|---|
| kamar hotel | kanal langsung | 900 | 900 | 0 | 850.000 | 765.000.000 | 2% = 15.300.000 | 749.700.000 |
| kamar hotel | kanal OTA | 1.300 | 1.300 | 0 | 780.000 | 1.014.000.000 | 1% = 10.140.000 | 1.003.860.000 |
| kamar hotel | kanal korporat | 650 | 650 | 0 | 700.000 | 455.000.000 | 3% = 13.650.000 | 441.350.000 |
| ruang pertemuan | kanal langsung | 40 | 40 | 0 | 3.500.000 | 140.000.000 | 0% = 0 | 140.000.000 |
| ruang pertemuan | kanal OTA | 0 | 0 | 0 | 0 | 0 | 0% = 0 | 0 |
| ruang pertemuan | kanal korporat | 110 | 110 | 0 | 3.000.000 | 330.000.000 | 5% = 16.500.000 | 313.500.000 |

**Layanan (K-15, K-23)**

| Lini | Kanal | Dasar × intensitas | Volume | Tarif | Pendapatan |
|---|---|---|---|---|---|
| restoran | kanal langsung | 900 × 0,8 | 720 | 125.000 | 90.000.000 |
| restoran | kanal OTA | 1.300 × 0,8 | 1.040 | 125.000 | 130.000.000 |
| restoran | kanal korporat | 650 × 0,8 | 520 | 115.000 | 59.800.000 |
| banquet | kanal langsung | 40 × 25 | 1.000 | 185.000 | 185.000.000 |
| banquet | kanal OTA | 0 × 25 | 0 | 0 | 0 |
| banquet | kanal korporat | 110 × 25 | 2.750 | 175.000 | 481.250.000 |
| minibar dan laundry | kanal langsung | 900 × 0,3 | 270 | 60.000 | 16.200.000 |
| minibar dan laundry | kanal OTA | 1.300 × 0,3 | 390 | 60.000 | 23.400.000 |
| minibar dan laundry | kanal korporat | 650 × 0,3 | 195 | 60.000 | 11.700.000 |

**Per kanal: pendapatan neto, uang muka, deposit, pungutan, aset kontrak, piutang (K-16 sampai K-19b, K-41, K-90)**

| Pos | kanal langsung | kanal OTA | kanal korporat |
|---|---|---|---|
| Pendapatan neto kapasitas | 889.700.000 | 1.003.860.000 | 754.850.000 |
| Pendapatan neto kanal | 1.180.900.000 | 1.157.260.000 | 1.307.600.000 |
| Uang muka diterima | 15% × 905.000.000 = 135.750.000 | 0% × 1.014.000.000 = 0 | 10% × 785.000.000 = 78.500.000 |
| Uang muka diperhitungkan | 67.875.000 = 67.875.000 | 0 | 26.166.666,67 = 26.166.666,67 |
| Saldo uang muka | 70.000.000 + 135.750.000 − 67.875.000 = 137.875.000 | 0 + 0 − 0 = 0 | 110.000.000 + 78.500.000 − 26.166.666,67 = 162.333.333,33 |
| Deposit diterima | 153.000.000 | 101.400.000 | 45.500.000 |
| No-show ditagih | 3% × 50% × 765.000.000 = 11.475.000 | 5% × 100% × 1.014.000.000 = 50.700.000 | 2% × 30% × 455.000.000 = 2.730.000 |
| Deposit dikembalikan | 141.525.000 | 50.700.000 | 42.770.000 |
| Saldo deposit | 40.000.000 | 20.000.000 | 30.000.000 |
| Pungutan = saldo utangnya | 15% × 889.700.000 = 133.455.000 | 15% × 1.003.860.000 = 150.579.000 | 15% × 754.850.000 = 113.227.500 |
| Pungutan disetor | 120.000.000 | 160.000.000 | 110.000.000 |
| Aset kontrak | 889.700.000 × 0 ÷ 31 = 0 | 1.003.860.000 × 2 ÷ 31 = 64.765.161,29 | 754.850.000 × 3 ÷ 31 = 73.050.000 |
| Komisi | 0 | 173.589.000 | 0 |
| Piutang | 1.113.025.000 × 2 ÷ 31 = 71.808.064,52 | 1.157.260.000 × 30 ÷ 31 = 1.119.929.032,26 | 1.281.433.333,33 × 45 ÷ 31 = 1.860.145.161,29 |
| Cadangan kerugian | 0,5% = 359.040,32 | 1% = 11.199.290,32 | 2% = 37.202.903,23 |

Pendapatan bersih = 1.180.900.000 + 1.157.260.000 + 1.307.600.000 = **3.645.760.000**.

**Bahan (K-24, K-26, K-27)**

| Bahan | Stok awal | Pakai | Target stok | Beli | Harga | Beli Rp | Harga rata-rata | Pakai Rp | Stok akhir | Saldo Rp |
|---|---|---|---|---|---|---|---|---|---|---|
| amenities dan linen | 3.000 | 2.850 | 2.050 × 30 ÷ 31 = 1.983,87 | 1.833,87 | 35.000 | 64.185.483,87 | (105.000.000 + 64.185.483,87) ÷ (3.000 + 1.833,87) = 35.000 | 99.750.000 | 1.983,87 | 69.435.483,87 |
| bahan makanan dan minuman | 450 | 3.390 | 2.245 × 7 ÷ 31 = 506,94 | 3.446,94 | 80.000 | 275.754.838,71 | (36.000.000 + 275.754.838,71) ÷ (450 + 3.446,94) = 80.000 | 271.200.000 | 506,94 | 40.554.838,71 |
| suku cadang perbaikan | 120 | 57 | 41 × 60 ÷ 31 = 79,35 | 16,35 | 150.000 | 2.453.225,81 | (18.000.000 + 2.453.225,81) ÷ (120 + 16,35) = 150.000 | 8.550.000 | 79,35 | 11.903.225,81 |

**SDM (K-50 sampai K-58)**

| Kelompok | Orang | Dasar upah | Gaji + lembur | Upah harian | THR | Bonus | BPJS (Kes; JHT; JKK; JKM; JP) | Biaya SDM | Utang gaji | Utang BPJS | Utang THR | Utang bonus |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 18 | 5.300.000 | 104.940.000 | 40.714.285,71 | 7.950.000 | 7.950.000 | 3.816.000; 3.529.800; 515.160; 286.200; 1.908.000 = 10.055.160 | 171.609.445,71 | 18.794.101,38 | 3.892.320 | 79.500.000 | 7.950.000 |
| TIDAK_LANGSUNG | 20 | 4.900.000 | 102.900.000 | 0 | 8.166.666,67 | 8.166.666,67 | 3.920.000; 3.626.000; 529.200; 294.000; 1.960.000 = 10.329.200 | 129.562.533,33 | 13.277.419,35 | 3.998.400 | 81.666.666,67 | 8.166.666,67 |
| STAF_PABRIK | 6 | 11.500.000 | 69.000.000 | 0 | 5.750.000 | 5.750.000 | 2.760.000; 2.553.000; 372.600; 207.000; 1.200.000 = 7.092.600 | 87.592.600 | 8.903.225,81 | 2.745.522,58 | 57.500.000 | 5.750.000 |
| JUAL | 5 | 8.500.000 | 42.500.000 | 0 | 3.541.666,67 | 3.541.666,67 | 1.700.000; 1.572.500; 229.500; 127.500; 850.000 = 4.479.500 | 54.062.833,33 | 5.483.870,97 | 1.734.000 | 35.416.666,67 | 3.541.666,67 |
| UMUM | 8 | 12.500.000 | 100.000.000 | 0 | 8.333.333,33 | 16.666.666,67 | 3.840.000; 3.700.000; 540.000; 300.000; 1.600.000 = 9.980.000 | 134.980.000 | 12.903.225,81 | 3.863.225,81 | 83.333.333,33 | 16.666.666,67 |

Upah harian = 1.628,57 jam × 25.000 × 1 = 40.714.285,71.

**Energi, pool, dan overhead (K-28 sampai K-32)**

- Energi per kamar = 25 × 1.450 + 0,6 × 12.000 + 0,3 × 18.000 = 48.850; energi kamar = 2.850 × 48.850 × 1,004 = 139.779.390.
- Gas restoran = 2.280 × 0,15 × 18.000 × 1,004 = 6.180.624.
- Gas banquet = 3.750 × 0,1 × 18.000 × 1,004 = 6.777.000.
- listrik fasilitas, bagian mengikuti kegiatan = 1.500 × 29.400 × 1,004 = 44.276.400.
- air dan utilitas, bagian mengikuti kegiatan = 1.000 × 3.000 × 1,004 = 3.012.000.
- pemeliharaan peralatan, bagian mengikuti kegiatan = 400 × 29.400 × 1,004 = 11.807.040.

| Pool (bagian dasar) | Nilai | Variabel | Tetap | Tetap menganggur | Ke kamar hotel | Ke ruang pertemuan |
|---|---|---|---|---|---|---|
| SDM tidak langsung | 129.562.533,33 | 25.912.506,67 | 103.650.026,67 | 0 | 109.408.361,48 | 20.154.171,85 |
| staf operasi | 87.592.600 | 0 | 87.592.600 | 0 | 73.967.084,44 | 13.625.515,56 |
| penyusutan aset operasi | 275.000.000 | 0 | 275.000.000 | 0 | 266.581.632,65 | 8.418.367,35 |
| listrik fasilitas | 60.240.000 | 30.120.000 | 30.120.000 | 0 | 58.395.918,37 | 1.844.081,63 |
| air dan utilitas | 15.060.000 | 6.024.000 | 9.036.000 | 0 | 14.307.000 | 753.000 |
| pemeliharaan peralatan | 25.100.000 | 7.530.000 | 17.570.000 | 0 | 24.331.632,65 | 768.367,35 |
| pemeliharaan bangunan | 30.120.000 | 0 | 30.120.000 | 0 | 25.990.201,1 | 4.129.798,9 |
| kebersihan dan keamanan | 35.140.000 | 0 | 35.140.000 | 0 | 30.321.901,28 | 4.818.098,72 |
| keselamatan dan mutu | 8.032.000 | 0 | 8.032.000 | 0 | 7.630.400 | 401.600 |
| asuransi operasi | 20.080.000 | 0 | 20.080.000 | 0 | 19.465.306,12 | 614.693,88 |
| Jumlah | 685.927.133,33 | 69.586.506,67 | 616.340.626,67 | 0 | 630.399.438,1 | 55.527.695,23 |

**Beban pokok (K-33 sampai K-37)**

- kamar hotel: bahan 108.300.000 + upah langsung 144.914.643,05 + energi 139.779.390 + overhead (630.399.438,1 + 57.228.000 = 687.627.438,1) = 1.080.621.471,15.
- ruang pertemuan: bahan 0 + upah langsung 26.694.802,67 + energi 0 + overhead (55.527.695,23 + 1.867.440 = 57.395.135,23) = 84.089.937,9.
- restoran: bahan 91.200.000 + gas 6.180.624 = 97.380.624.
- banquet: bahan 180.000.000 + gas 6.777.000 = 186.777.000.
- minibar dan laundry: bahan 0 + gas 0 = 0.
- Beban pokok penjualan = 1.080.621.471,15 + 84.089.937,9 + 97.380.624 + 186.777.000 + 0 + menganggur 0 = **1.448.869.033,05**.
- Biaya operasi tunai engine (K-38) = pool 4 sampai 10 dasar 193.772.000 + bagian mengikuti kegiatan 59.095.440 + energi langsung 152.737.014 = 405.604.454.
- Memo: tarif bersih = (2.194.910.000 − 173.589.000) ÷ 2.850 = 709.235,44; biaya operasi per kamar tersedia = (1.448.869.033,05 + 173.589.000) ÷ 3.658 = 443.536,91.

**Aset tetap, sewa, dibayar di muka (K-60 sampai K-65)**

| Aset | Harga awal | Akumulasi awal | Belanja modal | Penyusutan | Harga akhir | Akumulasi akhir | AdP akhir | Laba (rugi) lepas |
|---|---|---|---|---|---|---|---|---|
| bangunan hotel | 72.000.000.000 | 21.600.000.000 | 0 | 200.000.000 | 72.000.000.000 | 21.800.000.000 | 0 | 0 |
| mesin dan instalasi gedung | 15.000.000.000 | 7.020.000.000 | 0 | 75.000.000 | 15.000.000.000 | 7.095.000.000 | 0 | 0 |
| renovasi kamar | 0 | 0 | 900.000.000 | 0 | 0 | 0 | 900.000.000 | 0 |
| kendaraan operasional | 420.000.000 | 180.000.000 | 0 | 3.750.000 | 420.000.000 | 183.750.000 | 0 | 0 |
| peralatan kantor | 360.000.000 | 225.000.000 | 0 | 7.500.000 | 360.000.000 | 232.500.000 | 0 | 0 |

- Liabilitas sewa = 0 + 0 + bunga 0 − 0 = 0; aset hak guna = 0 + 0 − 0 = 0.
- Dibayar di muka = 30.000.000 + 180.000.000 − (2.500.000 + 15.000.000) = 192.500.000.

**Laba rugi (K-40 sampai K-45, K-83 sampai K-87, K-100)**

- Beban penjualan = komisi 173.589.000 + promosi 40.160.000 + listing 0 + SDM 54.062.833,33 + penyusutan 3.750.000 + kerugian piutang (48.761.233,87 − 31.800.000 = 16.961.233,87) + khusus 8.000.000 = **296.523.067,2**.
- Beban umum = tunai 71.000.000 × 1,004 = 71.284.000 + SDM 134.980.000 + penyusutan 7.500.000 + imbalan kerja 12.000.000 + amortisasi 17.500.000 + biaya bersama 15.000.000 = **258.264.000**.
- Lain-lain = pelepasan 0 + no-show 64.905.000 + lain 0 − provisi 20.000.000 = **44.905.000**.
- Laba kotor = 3.645.760.000 − 1.448.869.033,05 = 2.196.890.966,95; laba usaha = 2.196.890.966,95 − 296.523.067,2 − 258.264.000 + (44.905.000) = **1.687.008.899,75**.
- Penyusutan total = 286.250.000 + 0 = 286.250.000; EBITDA = 1.973.258.899,75.
- Beban keuangan = 25.000.000.000 × 10,5% ÷ 12 = 218.750.000 + 500.000.000 × 12,5% ÷ 12 = 5.208.333,33 + bunga sewa 0 − pendapatan bunga 1.500.000 = **222.458.333,33**.
- Laba sebelum pajak = 1.687.008.899,75 − 222.458.333,33 = **1.464.550.566,41**.
- PPh tahun berjalan = 22% × (1.464.550.566,41 + 8.000.000) = 323.961.124,61; pajak kini = 323.961.124,61 − 0 = 323.961.124,61; pajak tangguhan = 11.000.000 − 12.000.000 = -1.000.000.
- Laba bersih = 1.464.550.566,41 − 323.961.124,61 − (-1.000.000) = **1.141.589.441,8**; penghasilan komprehensif lain 0; laba komprehensif 1.141.589.441,8.

**Modal kerja (K-56, K-66, K-81 sampai K-96)**

- Pembelian bahan 342.393.548,39; utang usaha = 342.393.548,39 × 30 ÷ 31 = 331.348.595,21.
- Dasar pembelian non-bahan = 71.284.000 + 405.604.454 + 40.160.000 + 0 + 8.000.000 = 525.048.454; utang lain-lain = × 25 ÷ 31 = 423.426.172,58.
- Akrual = (71.284.000 + 405.604.454) × 6 ÷ 31 = 92.300.991,1.
- Imbalan kerja = 900.000.000 + 12.000.000 − 0 + 0 = 912.000.000; provisi = 40.000.000 + 20.000.000 − 0 = 60.000.000.
- Utang PPh = 200.000.000 + 323.961.124,61 − 180.000.000 − 0 = 343.961.124,61. PPN keluaran, masukan, setoran, dan saldo = 0.
- Aset modal kerja = piutang 3.051.882.258,06 − cadangan 48.761.233,87 + persediaan 121.893.548,39 + aset kontrak 137.815.161,29 + dibayar di muka 192.500.000 = **3.455.329.733,87**.
- Liabilitas modal kerja = utang usaha 331.348.595,21 + lain-lain 423.426.172,58 + akrual 92.300.991,1 + THR 337.416.666,67 + gaji 59.361.843,32 + BPJS 16.233.468,39 + bonus 42.075.000 + imbalan 912.000.000 + PPh 343.961.124,61 + provisi 60.000.000 + uang muka 300.208.333,33 + deposit 90.000.000 + pungutan 397.261.500 = **3.405.593.695,21**.

**Arus kas (K-71, K-103)**

- Operasi = 1.141.589.441,8 + 286.250.000 + (-1.000.000) − (0) − (3.455.329.733,87 − 2.382.200.000) + (3.405.593.695,21 − 2.933.161.065) − 0 = **826.142.338,14**.
- Investasi = 0 − 900.000.000 = **-900.000.000**.
- Pendanaan sebelum rekening koran = −350.000.000 − 0 − 0 = **-350.000.000**.
- Kas sebelum rekening koran = 2.500.000.000 + (826.142.338,14) + (-900.000.000) + (-350.000.000) = 2.076.142.338,14; kas minimum 1.500.000.000; penarikan (pelunasan) -500.000.000; saldo rekening koran 0.
- Pendanaan -850.000.000; arus kas bersih -923.857.661,86; kas akhir **1.576.142.338,14** (metode langsung: 1.576.142.338,14).

**Neraca (K-102)**

- Aset = kas 1.576.142.338,14 + modal kerja 3.455.329.733,87 + aset tetap (87.780.000.000 − 29.311.250.000) + AdP 900.000.000 + hak guna 0 + pajak tangguhan 12.000.000 = **64.412.222.072,01**.
- Liabilitas = modal kerja 3.405.593.695,21 + pinjaman 24.650.000.000 + sewa 0 = **28.055.593.695,21**.
- Ekuitas = modal 30.000.000.000 + saldo laba (5.215.038.935 + 1.141.589.441,8 − 0 = 6.356.628.376,8) + OCI 0 = **36.356.628.376,8**. Selisih 0.

### 2027-02

**Kapasitas dan volume (K-20 sampai K-23a)**

- kamar hotel: tidak tersedia 112 ÷ 28 = 4; tersedia 120 − 4 = 116; kapasitas 116 × 28 hari × 1 = 3.248; diminta 2.050; terjual 2.050 (okupansi 63,1158%); jam orang 2.050 × 0,571429 = 1.171,43; jam alat 2.050 × 10 = 20.500.
- ruang pertemuan: tidak tersedia 0 ÷ 28 = 0; tersedia 4 − 0 = 4; kapasitas 4 × 25 hari × 2 = 200; diminta 95; terjual 95 (okupansi 47,5%); jam orang 95 × 2 = 190; jam alat 95 × 6 = 570.
- Okupansi total 2.145 ÷ 3.448 = 62,21%; faktor serap min(1; 0,6221 ÷ 0,7) = 0,888714.

**Pendapatan kamar dan ruang (K-10 sampai K-14, K-21)**

| Tipe | Kanal | Diminta | Terjual | Ditolak | Tarif | Kotor | Potongan | Neto |
|---|---|---|---|---|---|---|---|---|
| kamar hotel | kanal langsung | 620 | 620 | 0 | 850.000 | 527.000.000 | 2% = 10.540.000 | 516.460.000 |
| kamar hotel | kanal OTA | 950 | 950 | 0 | 780.000 | 741.000.000 | 1% = 7.410.000 | 733.590.000 |
| kamar hotel | kanal korporat | 480 | 480 | 0 | 700.000 | 336.000.000 | 3% = 10.080.000 | 325.920.000 |
| ruang pertemuan | kanal langsung | 25 | 25 | 0 | 3.500.000 | 87.500.000 | 0% = 0 | 87.500.000 |
| ruang pertemuan | kanal OTA | 0 | 0 | 0 | 0 | 0 | 0% = 0 | 0 |
| ruang pertemuan | kanal korporat | 70 | 70 | 0 | 3.000.000 | 210.000.000 | 5% = 10.500.000 | 199.500.000 |

**Layanan (K-15, K-23)**

| Lini | Kanal | Dasar × intensitas | Volume | Tarif | Pendapatan |
|---|---|---|---|---|---|
| restoran | kanal langsung | 620 × 0,8 | 496 | 125.000 | 62.000.000 |
| restoran | kanal OTA | 950 × 0,8 | 760 | 125.000 | 95.000.000 |
| restoran | kanal korporat | 480 × 0,8 | 384 | 115.000 | 44.160.000 |
| banquet | kanal langsung | 25 × 25 | 625 | 185.000 | 115.625.000 |
| banquet | kanal OTA | 0 × 25 | 0 | 0 | 0 |
| banquet | kanal korporat | 70 × 25 | 1.750 | 175.000 | 306.250.000 |
| minibar dan laundry | kanal langsung | 620 × 0,3 | 186 | 60.000 | 11.160.000 |
| minibar dan laundry | kanal OTA | 950 × 0,3 | 285 | 60.000 | 17.100.000 |
| minibar dan laundry | kanal korporat | 480 × 0,3 | 144 | 60.000 | 8.640.000 |

**Per kanal: pendapatan neto, uang muka, deposit, pungutan, aset kontrak, piutang (K-16 sampai K-19b, K-41, K-90)**

| Pos | kanal langsung | kanal OTA | kanal korporat |
|---|---|---|---|
| Pendapatan neto kapasitas | 603.960.000 | 733.590.000 | 525.420.000 |
| Pendapatan neto kanal | 792.745.000 | 845.690.000 | 884.470.000 |
| Uang muka diterima | 15% × 614.500.000 = 92.175.000 | 0% × 741.000.000 = 0 | 10% × 546.000.000 = 54.600.000 |
| Uang muka diperhitungkan | 67.875.000 + 46.087.500 = 113.962.500 | 0 | 26.166.666,67 + 18.200.000 = 44.366.666,67 |
| Saldo uang muka | 137.875.000 + 92.175.000 − 113.962.500 = 116.087.500 | 0 + 0 − 0 = 0 | 162.333.333,33 + 54.600.000 − 44.366.666,67 = 172.566.666,67 |
| Deposit diterima | 105.400.000 | 74.100.000 | 33.600.000 |
| No-show ditagih | 3% × 50% × 527.000.000 = 7.905.000 | 5% × 100% × 741.000.000 = 37.050.000 | 2% × 30% × 336.000.000 = 2.016.000 |
| Deposit dikembalikan | 97.495.000 | 37.050.000 | 31.584.000 |
| Saldo deposit | 40.000.000 | 20.000.000 | 30.000.000 |
| Pungutan = saldo utangnya | 15% × 603.960.000 = 90.594.000 | 15% × 733.590.000 = 110.038.500 | 15% × 525.420.000 = 78.813.000 |
| Pungutan disetor | 133.455.000 | 150.579.000 | 113.227.500 |
| Aset kontrak | 603.960.000 × 0 ÷ 28 = 0 | 733.590.000 × 2 ÷ 28 = 52.399.285,71 | 525.420.000 × 3 ÷ 28 = 56.295.000 |
| Komisi | 0 | 126.853.500 | 0 |
| Piutang | 678.782.500 × 2 ÷ 28 = 48.484.464,29 | 845.690.000 × 30 ÷ 28 = 906.096.428,57 | 840.103.333,33 × 45 ÷ 28 = 1.350.166.071,43 |
| Cadangan kerugian | 0,5% = 242.422,32 | 1% = 9.060.964,29 | 2% = 27.003.321,43 |

Pendapatan bersih = 792.745.000 + 845.690.000 + 884.470.000 = **2.522.905.000**.

**Bahan (K-24, K-26, K-27)**

| Bahan | Stok awal | Pakai | Target stok | Beli | Harga | Beli Rp | Harga rata-rata | Pakai Rp | Stok akhir | Saldo Rp |
|---|---|---|---|---|---|---|---|---|---|---|
| amenities dan linen | 1.983,87 | 2.050 | 3.689 × 30 ÷ 28 = 3.952,5 | 4.018,63 | 35.000 | 140.652.016,13 | (69.435.483,87 + 140.652.016,13) ÷ (1.983,87 + 4.018,63) = 35.000 | 71.750.000 | 3.952,5 | 138.337.500 |
| bahan makanan dan minuman | 506,94 | 2.245 | 4.475,6 × 7 ÷ 28 = 1.118,9 | 2.856,96 | 82.000 | 234.271.090,32 | (40.554.838,71 + 234.271.090,32) ÷ (506,94 + 2.856,96) = 81.698,6025 | 183.413.362,67 | 1.118,9 | 91.412.566,36 |
| suku cadang perbaikan | 79,35 | 41 | 73,78 × 60 ÷ 28 = 158,1 | 119,75 | 150.000 | 17.961.774,19 | (11.903.225,81 + 17.961.774,19) ÷ (79,35 + 119,75) = 150.000 | 6.150.000 | 158,1 | 23.715.000 |

**SDM (K-50 sampai K-58)**

| Kelompok | Orang | Dasar upah | Gaji + lembur | Upah harian | THR | Bonus | BPJS (Kes; JHT; JKK; JKM; JP) | Biaya SDM | Utang gaji | Utang BPJS | Utang THR | Utang bonus |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 18 | 5.512.000 | 109.137.600 | 30.457.142,86 | 8.268.000 | 8.268.000 | 3.968.640; 3.670.992; 535.766,4; 297.648; 1.984.320 = 10.457.366,4 | 166.588.109,26 | 19.942.106,12 | 4.481.728,46 | 87.768.000 | 16.218.000 |
| TIDAK_LANGSUNG | 20 | 5.096.000 | 107.016.000 | 0 | 8.493.333,33 | 8.493.333,33 | 4.076.800; 3.771.040; 550.368; 305.760; 2.038.400 = 10.742.368 | 134.745.034,67 | 15.288.000 | 4.603.872 | 90.160.000 | 16.660.000 |
| STAF_PABRIK | 6 | 11.960.000 | 71.760.000 | 0 | 5.980.000 | 5.980.000 | 2.870.400; 2.655.120; 387.504; 215.280; 1.200.000 = 7.328.304 | 91.048.304 | 10.251.428,57 | 3.140.701,71 | 63.480.000 | 11.730.000 |
| JUAL | 5 | 8.840.000 | 44.200.000 | 0 | 3.683.333,33 | 3.683.333,33 | 1.768.000; 1.635.400; 238.680; 132.600; 884.000 = 4.658.680 | 56.225.346,67 | 6.314.285,71 | 1.996.577,14 | 39.100.000 | 7.225.000 |
| UMUM | 8 | 13.000.000 | 104.000.000 | 0 | 8.666.666,67 | 17.333.333,33 | 3.840.000; 3.848.000; 561.600; 312.000; 1.600.000 = 10.161.600 | 140.161.600 | 14.857.142,86 | 4.354.971,43 | 92.000.000 | 34.000.000 |

Upah harian = 1.171,43 jam × 25.000 × 1,04 = 30.457.142,86.

**Energi, pool, dan overhead (K-28 sampai K-32)**

- Energi per kamar = 25 × 1.450 + 0,6 × 12.000 + 0,3 × 18.000 = 48.850; energi kamar = 2.050 × 48.850 × 1,007012 = 100.844.699,21.
- Gas restoran = 1.640 × 0,15 × 18.000 × 1,007012 = 4.459.049,14.
- Gas banquet = 2.375 × 0,1 × 18.000 × 1,007012 = 4.304.976,3.
- listrik fasilitas, bagian mengikuti kegiatan = 1.500 × 21.070 × 1,007012 = 31.826.614,26.
- air dan utilitas, bagian mengikuti kegiatan = 1.000 × 2.145 × 1,007012 = 2.160.040,74.
- pemeliharaan peralatan, bagian mengikuti kegiatan = 400 × 21.070 × 1,007012 = 8.487.097,14.

| Pool (bagian dasar) | Nilai | Variabel | Tetap | Tetap menganggur | Ke kamar hotel | Ke ruang pertemuan |
|---|---|---|---|---|---|---|
| SDM tidak langsung | 134.745.034,67 | 26.949.006,93 | 107.796.027,73 | 11.996.193,67 | 105.618.100,33 | 17.130.740,66 |
| staf operasi | 91.048.304 | 0 | 91.048.304 | 10.132.405,72 | 69.623.333,25 | 11.292.565,03 |
| penyusutan aset operasi | 291.091.865,85 | 0 | 291.091.865,85 | 32.394.462,7 | 251.698.944,69 | 6.998.458,46 |
| listrik fasilitas | 60.420.720 | 30.210.360 | 30.210.360 | 3.361.991,5 | 55.515.136,88 | 1.543.591,61 |
| air dan utilitas | 15.105.180 | 6.042.072 | 9.063.108 | 1.008.597,45 | 13.472.258,38 | 624.324,17 |
| pemeliharaan peralatan | 25.175.300 | 7.552.590 | 17.622.710 | 1.961.161,71 | 22.586.133,6 | 628.004,69 |
| pemeliharaan bangunan | 30.210.360 | 0 | 30.210.360 | 3.361.991,5 | 23.112.510,17 | 3.735.858,32 |
| kebersihan dan keamanan | 35.245.420 | 0 | 35.245.420 | 3.922.323,42 | 26.964.595,2 | 4.358.501,38 |
| keselamatan dan mutu | 8.056.096 | 0 | 8.056.096 | 896.531,07 | 6.842.474,64 | 317.090,29 |
| asuransi operasi | 20.140.240 | 0 | 20.140.240 | 2.241.327,67 | 17.414.698,75 | 484.213,58 |
| Jumlah | 711.238.520,51 | 70.754.028,93 | 640.484.491,58 | 71.276.986,43 | 592.848.185,9 | 47.113.348,19 |

**Beban pokok (K-33 sampai K-37)**

- kamar hotel: bahan 77.900.000 + upah langsung 143.339.191,6 + energi 100.844.699,21 + overhead (592.848.185,9 + 41.287.492 = 634.135.677,9) = 956.219.568,7.
- ruang pertemuan: bahan 0 + upah langsung 23.248.917,66 + energi 0 + overhead (47.113.348,19 + 1.186.260,14 = 48.299.608,33) = 71.548.525,99.
- restoran: bahan 66.992.854,07 + gas 4.459.049,14 = 71.451.903,21.
- banquet: bahan 116.420.508,6 + gas 4.304.976,3 = 120.725.484,9.
- minibar dan laundry: bahan 0 + gas 0 = 0.
- Beban pokok penjualan = 956.219.568,7 + 71.548.525,99 + 71.451.903,21 + 120.725.484,9 + 0 + menganggur 71.276.986,43 = **1.291.222.469,22**.
- Biaya operasi tunai engine (K-38) = pool 4 sampai 10 dasar 194.353.316 + bagian mengikuti kegiatan 42.473.752,14 + energi langsung 109.608.724,65 = 346.435.792,78.
- Memo: tarif bersih = (1.575.970.000 − 126.853.500) ÷ 2.050 = 706.886,1; biaya operasi per kamar tersedia = (1.291.222.469,22 + 126.853.500) ÷ 3.248 = 436.599,74.

**Aset tetap, sewa, dibayar di muka (K-60 sampai K-65)**

| Aset | Harga awal | Akumulasi awal | Belanja modal | Penyusutan | Harga akhir | Akumulasi akhir | AdP akhir | Laba (rugi) lepas |
|---|---|---|---|---|---|---|---|---|
| bangunan hotel | 72.000.000.000 | 21.800.000.000 | 0 | 200.000.000 | 72.000.000.000 | 22.000.000.000 | 0 | 0 |
| mesin dan instalasi gedung | 15.000.000.000 | 7.095.000.000 | 0 | 75.000.000 | 15.000.000.000 | 7.170.000.000 | 0 | 0 |
| renovasi kamar | 0 | 0 | 600.000.000 | 0 | 0 | 0 | 1.500.000.000 | 0 |
| kendaraan operasional | 420.000.000 | 183.750.000 | 0 | 3.750.000 | 420.000.000 | 187.500.000 | 0 | 0 |
| peralatan kantor | 360.000.000 | 232.500.000 | 0 | 7.500.000 | 360.000.000 | 240.000.000 | 0 | 0 |

- Liabilitas sewa = 0 + 386.204.780,34 + bunga 0 − 18.000.000 = 368.204.780,34; aset hak guna = 0 + 386.204.780,34 − 16.091.865,85 = 370.112.914,5.
- Dibayar di muka = 192.500.000 + 0 − (2.500.000 + 15.000.000) = 175.000.000.

**Laba rugi (K-40 sampai K-45, K-83 sampai K-87, K-100)**

- Beban penjualan = komisi 126.853.500 + promosi 40.280.480 + listing 15.000.000 + SDM 56.225.346,67 + penyusutan 3.750.000 + kerugian piutang (36.306.708,04 − 48.761.233,87 = -12.454.525,84) + khusus 8.000.000 = **237.654.800,83**.
- Beban umum = tunai 71.000.000 × 1,007012 = 71.497.852 + SDM 140.161.600 + penyusutan 7.500.000 + imbalan kerja 12.000.000 + amortisasi 17.500.000 + biaya bersama 15.000.000 = **263.659.452**.
- Lain-lain = pelepasan 0 + no-show 46.971.000 + lain 3.000.000 − provisi 0 = **49.971.000**.
- Laba kotor = 2.522.905.000 − 1.291.222.469,22 = 1.231.682.530,78; laba usaha = 1.231.682.530,78 − 237.654.800,83 − 263.659.452 + (49.971.000) = **780.339.277,95**.
- Penyusutan total = 286.250.000 + 16.091.865,85 = 302.341.865,85; EBITDA = 1.082.681.143,8.
- Beban keuangan = 24.650.000.000 × 10,5% ÷ 12 = 215.687.500 + 0 × 12,5% ÷ 12 = 0 + bunga sewa 0 − pendapatan bunga 1.500.000 = **214.187.500**.
- Laba sebelum pajak = 780.339.277,95 − 214.187.500 = **566.151.777,95**.
- PPh tahun berjalan = 22% × (2.030.702.344,36 + 16.000.000) = 450.274.515,76; pajak kini = 450.274.515,76 − 323.961.124,61 = 126.313.391,15; pajak tangguhan = 12.000.000 − 13.000.000 = -1.000.000.
- Laba bersih = 566.151.777,95 − 126.313.391,15 − (-1.000.000) = **440.838.386,8**; penghasilan komprehensif lain 0; laba komprehensif 440.838.386,8.

**Modal kerja (K-56, K-66, K-81 sampai K-96)**

- Pembelian bahan 392.884.880,65; utang usaha = 392.884.880,65 × 30 ÷ 28 = 420.948.086,41.
- Dasar pembelian non-bahan = 71.497.852 + 346.435.792,78 + 40.280.480 + 15.000.000 + 8.000.000 = 481.214.124,78; utang lain-lain = × 25 ÷ 28 = 429.655.468,56.
- Akrual = (71.497.852 + 346.435.792,78) × 6 ÷ 28 = 89.557.209,6.
- Imbalan kerja = 912.000.000 + 12.000.000 − 6.000.000 + 0 = 918.000.000; provisi = 60.000.000 + 0 − 0 = 60.000.000.
- Utang PPh = 343.961.124,61 + 126.313.391,15 − 180.000.000 − 0 = 290.274.515,76. PPN keluaran, masukan, setoran, dan saldo = 0.
- Aset modal kerja = piutang 2.304.746.964,29 − cadangan 36.306.708,04 + persediaan 253.465.066,36 + aset kontrak 108.694.285,71 + dibayar di muka 175.000.000 = **2.805.599.608,33**.
- Liabilitas modal kerja = utang usaha 420.948.086,41 + lain-lain 429.655.468,56 + akrual 89.557.209,6 + THR 372.508.000 + gaji 66.652.963,27 + BPJS 18.577.850,74 + bonus 85.833.000 + imbalan 918.000.000 + PPh 290.274.515,76 + provisi 60.000.000 + uang muka 288.654.166,67 + deposit 90.000.000 + pungutan 279.445.500 = **3.410.106.760,99**.

**Arus kas (K-71, K-103)**

- Operasi = 440.838.386,8 + 302.341.865,85 + (-1.000.000) − (0) − (2.805.599.608,33 − 3.455.329.733,87) + (3.410.106.760,99 − 3.405.593.695,21) − 0 = **1.396.423.443,97**.
- Investasi = 0 − 600.000.000 = **-600.000.000**.
- Pendanaan sebelum rekening koran = −350.000.000 − 18.000.000 − 0 = **-368.000.000**.
- Kas sebelum rekening koran = 1.576.142.338,14 + (1.396.423.443,97) + (-600.000.000) + (-368.000.000) = 2.004.565.782,11; kas minimum 1.500.000.000; penarikan (pelunasan) 0; saldo rekening koran 0.
- Pendanaan -368.000.000; arus kas bersih 428.423.443,97; kas akhir **2.004.565.782,11** (metode langsung: 2.004.565.782,11).

**Neraca (K-102)**

- Aset = kas 2.004.565.782,11 + modal kerja 2.805.599.608,33 + aset tetap (87.780.000.000 − 29.597.500.000) + AdP 1.500.000.000 + hak guna 370.112.914,5 + pajak tangguhan 13.000.000 = **64.875.778.304,94**.
- Liabilitas = modal kerja 3.410.106.760,99 + pinjaman 24.300.000.000 + sewa 368.204.780,34 = **28.078.311.541,34**.
- Ekuitas = modal 30.000.000.000 + saldo laba (6.356.628.376,8 + 440.838.386,8 − 0 = 6.797.466.763,6) + OCI 0 = **36.797.466.763,6**. Selisih 0.

### 2027-03

**Kapasitas dan volume (K-20 sampai K-23a)**

- kamar hotel: tidak tersedia 31 ÷ 31 = 1; tersedia 120 − 1 = 119; kapasitas 119 × 31 hari × 1 = 3.689; diminta 3.900; terjual 3.689 (okupansi 100%); jam orang 3.689 × 0,571429 = 2.108; jam alat 3.689 × 10 = 36.890.
- ruang pertemuan: tidak tersedia 0 ÷ 31 = 0; tersedia 4 − 0 = 4; kapasitas 4 × 31 hari × 2 = 248; diminta 200; terjual 200 (okupansi 80,6452%); jam orang 200 × 2 = 400; jam alat 200 × 6 = 1.200.
- Okupansi total 3.889 ÷ 3.937 = 98,7808%; faktor serap min(1; 0,987808 ÷ 0,7) = 1.

**Pendapatan kamar dan ruang (K-10 sampai K-14, K-21)**

| Tipe | Kanal | Diminta | Terjual | Ditolak | Tarif | Kotor | Potongan | Neto |
|---|---|---|---|---|---|---|---|---|
| kamar hotel | kanal langsung | 1.150 | 1.087,782051 | 62,217949 | 850.000 | 924.614.743,59 | 2% = 18.492.294,87 | 906.122.448,72 |
| kamar hotel | kanal OTA | 1.750 | 1.655,320513 | 94,679487 | 780.000 | 1.291.150.000 | 1% = 12.911.500 | 1.278.238.500 |
| kamar hotel | kanal korporat | 1.000 | 945,897436 | 54,102564 | 700.000 | 662.128.205,13 | 3% = 19.863.846,15 | 642.264.358,97 |
| ruang pertemuan | kanal langsung | 50 | 50 | 0 | 3.500.000 | 175.000.000 | 0% = 0 | 175.000.000 |
| ruang pertemuan | kanal OTA | 0 | 0 | 0 | 0 | 0 | 0% = 0 | 0 |
| ruang pertemuan | kanal korporat | 150 | 150 | 0 | 3.000.000 | 450.000.000 | 5% = 22.500.000 | 427.500.000 |

**Layanan (K-15, K-23)**

| Lini | Kanal | Dasar × intensitas | Volume | Tarif | Pendapatan |
|---|---|---|---|---|---|
| restoran | kanal langsung | 1.087,782051 × 0,8 | 870,225641 | 125.000 | 108.778.205,13 |
| restoran | kanal OTA | 1.655,320513 × 0,8 | 1.324,25641 | 125.000 | 165.532.051,28 |
| restoran | kanal korporat | 945,897436 × 0,8 | 756,717949 | 115.000 | 87.022.564,1 |
| banquet | kanal langsung | 50 × 25 | 1.250 | 185.000 | 231.250.000 |
| banquet | kanal OTA | 0 × 25 | 0 | 0 | 0 |
| banquet | kanal korporat | 150 × 25 | 3.750 | 175.000 | 656.250.000 |
| minibar dan laundry | kanal langsung | 1.087,782051 × 0,3 | 326,334615 | 60.000 | 19.580.076,92 |
| minibar dan laundry | kanal OTA | 1.655,320513 × 0,3 | 496,596154 | 60.000 | 29.795.769,23 |
| minibar dan laundry | kanal korporat | 945,897436 × 0,3 | 283,769231 | 60.000 | 17.026.153,85 |

**Per kanal: pendapatan neto, uang muka, deposit, pungutan, aset kontrak, piutang (K-16 sampai K-19b, K-41, K-90)**

| Pos | kanal langsung | kanal OTA | kanal korporat |
|---|---|---|---|
| Pendapatan neto kapasitas | 1.081.122.448,72 | 1.278.238.500 | 1.069.764.358,97 |
| Pendapatan neto kanal | 1.440.730.730,77 | 1.473.566.320,51 | 1.830.063.076,92 |
| Uang muka diterima | 15% × 1.099.614.743,59 = 164.942.211,54 | 0% × 1.291.150.000 = 0 | 10% × 1.112.128.205,13 = 111.212.820,51 |
| Uang muka diperhitungkan | 46.087.500 + 82.471.105,77 = 128.558.605,77 | 0 | 26.166.666,67 + 18.200.000 + 37.070.940,17 = 81.437.606,84 |
| Saldo uang muka | 116.087.500 + 164.942.211,54 − 128.558.605,77 = 152.471.105,77 | 0 + 0 − 0 = 0 | 172.566.666,67 + 111.212.820,51 − 81.437.606,84 = 202.341.880,34 |
| Deposit diterima | 184.922.948,72 | 129.115.000 | 66.212.820,51 |
| No-show ditagih | 3% × 50% × 924.614.743,59 = 13.869.221,15 | 5% × 100% × 1.291.150.000 = 64.557.500 | 2% × 30% × 662.128.205,13 = 3.972.769,23 |
| Deposit dikembalikan | 171.053.727,56 | 64.557.500 | 62.240.051,28 |
| Saldo deposit | 40.000.000 | 20.000.000 | 30.000.000 |
| Pungutan = saldo utangnya | 15% × 1.081.122.448,72 = 162.168.367,31 | 15% × 1.278.238.500 = 191.735.775 | 15% × 1.069.764.358,97 = 160.464.653,85 |
| Pungutan disetor | 90.594.000 | 110.038.500 | 78.813.000 |
| Aset kontrak | 1.081.122.448,72 × 0 ÷ 31 = 0 | 1.278.238.500 × 2 ÷ 31 = 82.467.000 | 1.069.764.358,97 × 3 ÷ 31 = 103.525.583,13 |
| Komisi | 0 | 221.034.948,08 | 0 |
| Piutang | 1.312.172.125 × 2 ÷ 31 = 84.656.266,13 | 1.473.566.320,51 × 30 ÷ 31 = 1.426.031.923,08 | 1.748.625.470,09 × 45 ÷ 31 = 2.538.327.295,29 |
| Cadangan kerugian | 0,5% = 423.281,33 | 1% = 14.260.319,23 | 2% = 50.766.545,91 |

Pendapatan bersih = 1.440.730.730,77 + 1.473.566.320,51 + 1.830.063.076,92 = **4.744.360.128,21**.

**Bahan (K-24, K-26, K-27)**

| Bahan | Stok awal | Pakai | Target stok | Beli | Harga | Beli Rp | Harga rata-rata | Pakai Rp | Stok akhir | Saldo Rp |
|---|---|---|---|---|---|---|---|---|---|---|
| amenities dan linen | 3.952,5 | 3.689 | 3.689 × 30 ÷ 31 = 3.570 | 3.306,5 | 36.500 | 120.687.250 | (138.337.500 + 120.687.250) ÷ (3.952,5 + 3.306,5) = 35.683,2553 | 131.635.528,69 | 3.570 | 127.389.221,31 |
| bahan makanan dan minuman | 1.118,9 | 4.475,6 | 4.475,6 × 7 ÷ 31 = 1.010,62 | 4.367,32 | 82.000 | 358.120.187,1 | (91.412.566,36 + 358.120.187,1) ÷ (1.118,9 + 4.367,32) = 81.938,5308 | 366.724.088,35 | 1.010,62 | 82.808.665,11 |
| suku cadang perbaikan | 158,1 | 73,78 | 73,78 × 60 ÷ 31 = 142,8 | 58,48 | 150.000 | 8.772.000 | (23.715.000 + 8.772.000) ÷ (158,1 + 58,48) = 150.000 | 11.067.000 | 142,8 | 21.420.000 |

**SDM (K-50 sampai K-58)**

| Kelompok | Orang | Dasar upah | Gaji + lembur | Upah harian | THR | Bonus | BPJS (Kes; JHT; JKK; JKM; JP) | Biaya SDM | Utang gaji | Utang BPJS | Utang THR | Utang bonus |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 18 | 5.512.000 | 109.137.600 | 54.808.000 | 8.268.000 | 8.268.000 | 3.968.640; 3.670.992; 535.766,4; 297.648; 1.984.320 = 10.457.366,4 | 190.938.966,4 | 21.154.270,97 | 4.048.012,8 | 0 | 24.486.000 |
| TIDAK_LANGSUNG | 20 | 5.096.000 | 107.016.000 | 0 | 8.493.333,33 | 8.493.333,33 | 4.076.800; 3.771.040; 550.368; 305.760; 2.038.400 = 10.742.368 | 134.745.034,67 | 13.808.516,13 | 4.158.336 | 0 | 25.153.333,33 |
| STAF_PABRIK | 6 | 11.960.000 | 71.760.000 | 0 | 5.980.000 | 5.980.000 | 2.870.400; 2.655.120; 387.504; 215.280; 1.200.000 = 7.328.304 | 91.048.304 | 9.259.354,84 | 2.836.762,84 | 0 | 17.710.000 |
| JUAL | 5 | 8.840.000 | 44.200.000 | 0 | 3.683.333,33 | 3.683.333,33 | 1.768.000; 1.635.400; 238.680; 132.600; 884.000 = 4.658.680 | 56.225.346,67 | 5.703.225,81 | 1.803.360 | 0 | 10.908.333,33 |
| UMUM | 8 | 13.000.000 | 104.000.000 | 0 | 8.666.666,67 | 17.333.333,33 | 3.840.000; 3.848.000; 561.600; 312.000; 1.600.000 = 10.161.600 | 140.161.600 | 13.419.354,84 | 3.933.522,58 | 0 | 51.333.333,33 |

Upah harian = 2.108 jam × 25.000 × 1,04 = 54.808.000.

**Energi, pool, dan overhead (K-28 sampai K-32)**

- Energi per kamar = 25 × 1.450 + 0,6 × 12.000 + 0,3 × 18.000 = 48.850; energi kamar = 3.689 × 48.850 × 1,01204706 = 182.378.622,37.
- Gas restoran = 2.951,2 × 0,15 × 18.000 × 1,01204706 = 8.064.233,87.
- Gas banquet = 5.000 × 0,1 × 18.000 × 1,01204706 = 9.108.423,54.
- listrik fasilitas, bagian mengikuti kegiatan = 1.500 × 38.090 × 1,01204706 = 57.823.308,77.
- air dan utilitas, bagian mengikuti kegiatan = 1.000 × 3.889 × 1,01204706 = 3.935.851,02.
- pemeliharaan peralatan, bagian mengikuti kegiatan = 400 × 38.090 × 1,01204706 = 15.419.549,01.

| Pool (bagian dasar) | Nilai | Variabel | Tetap | Tetap menganggur | Ke kamar hotel | Ke ruang pertemuan |
|---|---|---|---|---|---|---|
| SDM tidak langsung | 134.745.034,67 | 26.949.006,93 | 107.796.027,73 | 0 | 113.254.598,52 | 21.490.436,15 |
| staf operasi | 91.048.304 | 0 | 91.048.304 | 0 | 76.527.043,39 | 14.521.260,61 |
| penyusutan aset operasi | 306.716.865,85 | 0 | 306.716.865,85 | 0 | 297.053.955,92 | 9.662.909,92 |
| listrik fasilitas | 60.722.823,6 | 30.361.411,8 | 30.361.411,8 | 0 | 58.809.791,61 | 1.913.031,99 |
| air dan utilitas | 15.180.705,9 | 6.072.282,36 | 9.108.423,54 | 0 | 14.400.006,19 | 780.699,71 |
| pemeliharaan peralatan | 25.301.176,5 | 7.590.352,95 | 17.710.823,55 | 0 | 24.504.079,84 | 797.096,66 |
| pemeliharaan bangunan | 30.361.411,8 | 0 | 30.361.411,8 | 0 | 26.228.733,24 | 4.132.678,56 |
| kebersihan dan keamanan | 35.421.647,1 | 0 | 35.421.647,1 | 0 | 30.600.188,78 | 4.821.458,32 |
| keselamatan dan mutu | 8.096.376,48 | 0 | 8.096.376,48 | 0 | 7.680.003,3 | 416.373,18 |
| asuransi operasi | 20.240.941,2 | 0 | 20.240.941,2 | 0 | 19.603.263,87 | 637.677,33 |
| Jumlah | 727.835.287,09 | 70.973.054,04 | 656.862.233,05 | 0 | 668.661.664,67 | 59.173.622,42 |

**Beban pokok (K-33 sampai K-37)**

- kamar hotel: bahan 142.702.528,69 + upah langsung 160.486.180,69 + energi 182.378.622,37 + overhead (668.661.664,67 + 74.668.832,09 = 743.330.496,76) = 1.228.897.828,51.
- ruang pertemuan: bahan 0 + upah langsung 30.452.785,71 + energi 0 + overhead (59.173.622,42 + 2.509.876,71 = 61.683.499,13) = 92.136.284,84.
- restoran: bahan 120.908.496,02 + gas 8.064.233,87 = 128.972.729,88.
- banquet: bahan 245.815.592,33 + gas 9.108.423,54 = 254.924.015,87.
- minibar dan laundry: bahan 0 + gas 0 = 0.
- Beban pokok penjualan = 1.228.897.828,51 + 92.136.284,84 + 128.972.729,88 + 254.924.015,87 + 0 + menganggur 0 = **1.704.930.859,11**.
- Biaya operasi tunai engine (K-38) = pool 4 sampai 10 dasar 195.325.082,58 + bagian mengikuti kegiatan 77.178.708,8 + energi langsung 199.551.279,78 = 472.055.071,15.
- Memo: tarif bersih = (2.826.625.307,69 − 221.034.948,08) ÷ 3.689 = 706.313,46; biaya operasi per kamar tersedia = (1.704.930.859,11 + 221.034.948,08) ÷ 3.689 = 522.083,44.

**Aset tetap, sewa, dibayar di muka (K-60 sampai K-65)**

| Aset | Harga awal | Akumulasi awal | Belanja modal | Penyusutan | Harga akhir | Akumulasi akhir | AdP akhir | Laba (rugi) lepas |
|---|---|---|---|---|---|---|---|---|
| bangunan hotel | 72.000.000.000 | 22.000.000.000 | 0 | 200.000.000 | 72.000.000.000 | 22.200.000.000 | 0 | 0 |
| mesin dan instalasi gedung | 15.000.000.000 | 7.170.000.000 | 0 | 75.000.000 | 15.000.000.000 | 7.245.000.000 | 0 | 0 |
| renovasi kamar | 0 | 0 | 0 | 15.625.000 | 1.500.000.000 | 15.625.000 | 0 | 0 |
| kendaraan operasional | 420.000.000 | 187.500.000 | 0 | 0 | 0 | 0 | 0 | -2.500.000 |
| peralatan kantor | 360.000.000 | 240.000.000 | 0 | 7.500.000 | 360.000.000 | 247.500.000 | 0 | 0 |

- Liabilitas sewa = 368.204.780,34 + 0 + bunga 3.682.047,8 − 18.000.000 = 353.886.828,15; aset hak guna = 370.112.914,5 + 0 − 16.091.865,85 = 354.021.048,65.
- Dibayar di muka = 175.000.000 + 0 − (2.500.000 + 15.000.000) = 157.500.000.

**Laba rugi (K-40 sampai K-45, K-83 sampai K-87, K-100)**

- Beban penjualan = komisi 221.034.948,08 + promosi 40.481.882,4 + listing 0 + SDM 56.225.346,67 + penyusutan 0 + kerugian piutang (65.450.146,47 − 36.306.708,04 = 29.143.438,43) + khusus 10.000.000 = **356.885.615,57**.
- Beban umum = tunai 71.000.000 × 1,01204706 = 71.855.341,26 + SDM 140.161.600 + penyusutan 7.500.000 + imbalan kerja 12.000.000 + amortisasi 17.500.000 + biaya bersama 15.000.000 = **264.016.941,26**.
- Lain-lain = pelepasan -2.500.000 + no-show 82.399.490,38 + lain 0 − provisi 0 = **79.899.490,38**.
- Laba kotor = 4.744.360.128,21 − 1.704.930.859,11 = 3.039.429.269,1; laba usaha = 3.039.429.269,1 − 356.885.615,57 − 264.016.941,26 + (79.899.490,38) = **2.498.426.202,65**.
- Penyusutan total = 298.125.000 + 16.091.865,85 = 314.216.865,85; EBITDA = 2.812.643.068,5.
- Beban keuangan = 24.300.000.000 × 10,5% ÷ 12 = 212.625.000 + 0 × 12,5% ÷ 12 = 0 + bunga sewa 3.682.047,8 − pendapatan bunga 1.500.000 = **214.807.047,8**.
- Laba sebelum pajak = 2.498.426.202,65 − 214.807.047,8 = **2.283.619.154,85**.
- PPh tahun berjalan = 22% × (4.314.321.499,21 + 24.000.000) = 954.430.729,83; pajak kini = 954.430.729,83 − 450.274.515,76 = 504.156.214,07; pajak tangguhan = 13.000.000 − 12.500.000 = 500.000.
- Laba bersih = 2.283.619.154,85 − 504.156.214,07 − (500.000) = **1.778.962.940,78**; penghasilan komprehensif lain -5.000.000; laba komprehensif 1.773.962.940,78.

**Modal kerja (K-56, K-66, K-81 sampai K-96)**

- Pembelian bahan 487.579.437,1; utang usaha = 487.579.437,1 × 30 ÷ 31 = 471.851.068,16.
- Dasar pembelian non-bahan = 71.855.341,26 + 472.055.071,15 + 40.481.882,4 + 0 + 10.000.000 = 594.392.294,81; utang lain-lain = × 25 ÷ 31 = 479.348.624,85.
- Akrual = (71.855.341,26 + 472.055.071,15) × 6 ÷ 31 = 105.272.983,05.
- Imbalan kerja = 918.000.000 + 12.000.000 − 0 + 5.000.000 = 935.000.000; provisi = 60.000.000 + 0 − 8.000.000 = 52.000.000.
- Utang PPh = 290.274.515,76 + 504.156.214,07 − 180.000.000 − 150.000.000 = 464.430.729,83. PPN keluaran, masukan, setoran, dan saldo = 0.
- Aset modal kerja = piutang 4.049.015.484,49 − cadangan 65.450.146,47 + persediaan 231.617.886,42 + aset kontrak 185.992.583,13 + dibayar di muka 157.500.000 = **4.558.675.807,57**.
- Liabilitas modal kerja = utang usaha 471.851.068,16 + lain-lain 479.348.624,85 + akrual 105.272.983,05 + THR 0 + gaji 63.344.722,58 + BPJS 16.779.994,22 + bonus 129.591.000 + imbalan 935.000.000 + PPh 464.430.729,83 + provisi 52.000.000 + uang muka 354.812.986,11 + deposit 90.000.000 + pungutan 514.368.796,15 = **3.676.800.904,95**.

**Arus kas (K-71, K-103)**

- Operasi = 1.778.962.940,78 + 314.216.865,85 + (500.000) − (-2.500.000) − (4.558.675.807,57 − 2.805.599.608,33) + (3.676.800.904,95 − 3.410.106.760,99) − 5.000.000 = **604.797.751,34**.
- Investasi = 230.000.000 − 0 = **230.000.000**.
- Pendanaan sebelum rekening koran = −350.000.000 − 14.317.952,2 − 2.000.000.000 = **-2.364.317.952,2**.
- Kas sebelum rekening koran = 2.004.565.782,11 + (604.797.751,34) + (230.000.000) + (-2.364.317.952,2) = 475.045.581,25; kas minimum 1.500.000.000; penarikan (pelunasan) 1.024.954.418,75; saldo rekening koran 1.024.954.418,75.
- Pendanaan -1.339.363.533,45; arus kas bersih -504.565.782,11; kas akhir **1.500.000.000** (metode langsung: 1.500.000.000).

**Neraca (K-102)**

- Aset = kas 1.500.000.000 + modal kerja 4.558.675.807,57 + aset tetap (88.860.000.000 − 29.708.125.000) + AdP 0 + hak guna 354.021.048,65 + pajak tangguhan 12.500.000 = **65.577.071.856,22**.
- Liabilitas = modal kerja 3.676.800.904,95 + pinjaman 24.974.954.418,75 + sewa 353.886.828,15 = **29.005.642.151,84**.
- Ekuitas = modal 30.000.000.000 + saldo laba (6.797.466.763,6 + 1.778.962.940,78 − 2.000.000.000 = 6.576.429.704,38) + OCI -5.000.000 = **36.571.429.704,38**. Selisih 0.

## 4. Pemeriksaan sendiri

55 butir, 0 yang tidak nol (pecahan eksak): neraca, kas tidak langsung lawan langsung, pool lawan alokasi dan menganggur, upah, bahan, beban pokok menurut sifat, permintaan, uang muka, deposit, pungutan. Jumlah akun neraca TB juga nol tiap bulan, dan jumlah akun laba rugi TB = −laba bersih kumulatif + saldo `IDLE`.

## 5. Akun `HPP` di TB (O.2, revisi 11)

Hanya nilai bahan yang dipakai (K-24, K-27), kumulatif sejak Januari; bukan beban pokok penjualan di laporan (K-37).

| Bulan | Kamar (amenities, linen, suku cadang) | Restoran dan banquet (makanan dan minuman) | Dipakai bulan ini | Saldo `HPP` | Kontrol: stok pembuka + pembelian kumulatif − `PERS_BAHAN` |
|---|---|---|---|---|---|
| 2027-01 | 108.300.000 | 271.200.000 | 379.500.000 | 379.500.000 | 159.000.000 + 342.393.548,39 − 121.893.548,39 = 379.500.000 |
| 2027-02 | 77.900.000 | 183.413.362,67 | 261.313.362,67 | 640.813.362,67 | 159.000.000 + 735.278.429,03 − 253.465.066,36 = 640.813.362,67 |
| 2027-03 | 142.702.528,69 | 366.724.088,35 | 509.426.617,04 | 1.150.239.979,71 | 159.000.000 + 1.222.857.866,13 − 231.617.886,42 = 1.150.239.979,71 |

