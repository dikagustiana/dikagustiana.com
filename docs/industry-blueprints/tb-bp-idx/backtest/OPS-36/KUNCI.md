# KUNCI OPS-36: skenario rekaan distributor perangkat TI dua tingkat (REKAAN)

Semua angka di berkas ini REKAAN. Dihitung tangan (skrip aritmetika penyusun kunci, pecahan penuh) dari `KEBIJAKAN.md` OPS-36 dan `masukan/` apa adanya, tanpa melihat rumus registry atau hasil mesin. Pembulatan hanya pada angka yang ditulis; `kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` enam desimal. Koma adalah desimal, titik pemisah ribuan.

## 1. Cerita bisnis

Sebuah distributor rekaan mengimpor perangkat TI dalam USD dari dua prinsipal (**prinsipal perangkat** dan **prinsipal jaringan**), menyimpannya di satu gudang pusat, lalu menjualnya ke **reseller**, **proyek special bid**, dan **system integrator**. Empat produk: laptop dan desktop, server dan penyimpanan, komponen, perangkat jaringan. Sebagian pesanan tertahan karena batas kredit pelanggan. Prinsipal memberi rebate menurut pencapaian target sell-in, dana pengembangan pasar, backend special bid, dan perlindungan harga; sebagian klaim ditolak.

Januari ramai dan target sell-in terlampaui. Februari puncak penjualan: aktivitas ambil dan kemas menjadi penentu, prinsipal menurunkan harga laptop dan desktop, dan rekening koran ditarik sampai kas tepat di batas minimum. Maret sepi: utilisasi turun di bawah kapasitas normal sehingga timbul beban kapasitas menganggur, stok menyusut, dan kas yang lepas melunasi rekening koran.

## 2. Angka masukan

Dibaca dari `masukan/isian.csv` (tidak diubah). Isian per bulan ditulis Jan / Feb / Mar; `semua` berarti satu angka untuk ketiga bulan.

### Lapis khusus OPS-36
| Input | Untuk | Nilai | Id |
|---|---|---|---|
| Harga daftar per kanal | laptop dan desktop, reseller | 9.600.000 / 9.300.000 / 9.300.000 | `L3.OPS36.HARGA_DAFTAR` |
| Harga daftar per kanal | laptop dan desktop, proyek special bid | 9.200.000 / 8.900.000 / 8.900.000 | `L3.OPS36.HARGA_DAFTAR` |
| Harga daftar per kanal | laptop dan desktop, system integrator | 9.500.000 / 9.200.000 / 9.200.000 | `L3.OPS36.HARGA_DAFTAR` |
| Harga daftar per kanal | server dan penyimpanan, reseller | 126.000.000 (semua) | `L3.OPS36.HARGA_DAFTAR` |
| Harga daftar per kanal | server dan penyimpanan, proyek special bid | 122.000.000 (semua) | `L3.OPS36.HARGA_DAFTAR` |
| Harga daftar per kanal | server dan penyimpanan, system integrator | 124.000.000 (semua) | `L3.OPS36.HARGA_DAFTAR` |
| Harga daftar per kanal | komponen, reseller | 660.000 (semua) | `L3.OPS36.HARGA_DAFTAR` |
| Harga daftar per kanal | komponen, system integrator | 650.000 (semua) | `L3.OPS36.HARGA_DAFTAR` |
| Harga daftar per kanal | perangkat jaringan, reseller | 2.750.000 (semua) | `L3.OPS36.HARGA_DAFTAR` |
| Harga daftar per kanal | perangkat jaringan, proyek special bid | 2.650.000 (semua) | `L3.OPS36.HARGA_DAFTAR` |
| Harga daftar per kanal | perangkat jaringan, system integrator | 2.700.000 (semua) | `L3.OPS36.HARGA_DAFTAR` |
| Diskon pelanggan per kanal | laptop dan desktop, reseller | 0,03 (semua) | `L3.OPS36.DISKON_PELANGGAN` |
| Diskon pelanggan per kanal | laptop dan desktop, proyek special bid | 0,01 (semua) | `L3.OPS36.DISKON_PELANGGAN` |
| Diskon pelanggan per kanal | laptop dan desktop, system integrator | 0,04 (semua) | `L3.OPS36.DISKON_PELANGGAN` |
| Diskon pelanggan per kanal | server dan penyimpanan, reseller | 0,02 (semua) | `L3.OPS36.DISKON_PELANGGAN` |
| Diskon pelanggan per kanal | server dan penyimpanan, proyek special bid | 0,01 (semua) | `L3.OPS36.DISKON_PELANGGAN` |
| Diskon pelanggan per kanal | server dan penyimpanan, system integrator | 0,03 (semua) | `L3.OPS36.DISKON_PELANGGAN` |
| Diskon pelanggan per kanal | komponen, reseller | 0,02 (semua) | `L3.OPS36.DISKON_PELANGGAN` |
| Diskon pelanggan per kanal | komponen, system integrator | 0,03 (semua) | `L3.OPS36.DISKON_PELANGGAN` |
| Diskon pelanggan per kanal | perangkat jaringan, reseller | 0,03 (semua) | `L3.OPS36.DISKON_PELANGGAN` |
| Diskon pelanggan per kanal | perangkat jaringan, proyek special bid | 0,01 (semua) | `L3.OPS36.DISKON_PELANGGAN` |
| Diskon pelanggan per kanal | perangkat jaringan, system integrator | 0,03 (semua) | `L3.OPS36.DISKON_PELANGGAN` |
| Porsi pesanan ditahan | reseller | 0,03 (semua) | `L3.OPS36.PORSI_TAHAN_KREDIT` |
| Porsi pesanan ditahan | proyek special bid | 0,01 (semua) | `L3.OPS36.PORSI_TAHAN_KREDIT` |
| Porsi pesanan ditahan | system integrator | 0,02 (semua) | `L3.OPS36.PORSI_TAHAN_KREDIT` |
| Pemenuhan dari stok | laptop dan desktop | 0,97 (semua) | `L3.OPS36.PEMENUHAN_STOK` |
| Pemenuhan dari stok | server dan penyimpanan | 0,95 (semua) | `L3.OPS36.PEMENUHAN_STOK` |
| Pemenuhan dari stok | komponen | 0,98 (semua) | `L3.OPS36.PEMENUHAN_STOK` |
| Pemenuhan dari stok | perangkat jaringan | 0,96 (semua) | `L3.OPS36.PEMENUHAN_STOK` |
| Tingkat retur RMA | laptop dan desktop, reseller | 0,01 (semua) | `L3.OPS36.RMA_PCT` |
| Tingkat retur RMA | laptop dan desktop, proyek special bid | 0,005 (semua) | `L3.OPS36.RMA_PCT` |
| Tingkat retur RMA | laptop dan desktop, system integrator | 0,008 (semua) | `L3.OPS36.RMA_PCT` |
| Tingkat retur RMA | server dan penyimpanan, reseller | 0,004 (semua) | `L3.OPS36.RMA_PCT` |
| Tingkat retur RMA | server dan penyimpanan, proyek special bid | 0,002 (semua) | `L3.OPS36.RMA_PCT` |
| Tingkat retur RMA | server dan penyimpanan, system integrator | 0,003 (semua) | `L3.OPS36.RMA_PCT` |
| Tingkat retur RMA | komponen, reseller | 0,015 (semua) | `L3.OPS36.RMA_PCT` |
| Tingkat retur RMA | komponen, system integrator | 0,01 (semua) | `L3.OPS36.RMA_PCT` |
| Tingkat retur RMA | perangkat jaringan, reseller | 0,01 (semua) | `L3.OPS36.RMA_PCT` |
| Tingkat retur RMA | perangkat jaringan, proyek special bid | 0,005 (semua) | `L3.OPS36.RMA_PCT` |
| Tingkat retur RMA | perangkat jaringan, system integrator | 0,008 (semua) | `L3.OPS36.RMA_PCT` |
| Porsi retur RMA yang layak jual kembali | laptop dan desktop | 0,5 (semua) | `L3.OPS36.LAYAK_RMA_PCT` |
| Biaya garansi di luar penggantian prinsipal | laptop dan desktop | 0,002 (semua) | `L3.OPS36.GARANSI_PCT_SERVIS` |
| Porsi barang rusak yang diklaim | laptop dan desktop | 0,9 (semua) | `L3.OPS36.KLAIM_RUSAK_DITERIMA` |
| Porsi retur RMA yang layak jual kembali | server dan penyimpanan | 0,6 (semua) | `L3.OPS36.LAYAK_RMA_PCT` |
| Biaya garansi di luar penggantian prinsipal | server dan penyimpanan | 0,003 (semua) | `L3.OPS36.GARANSI_PCT_SERVIS` |
| Porsi barang rusak yang diklaim | server dan penyimpanan | 1 (semua) | `L3.OPS36.KLAIM_RUSAK_DITERIMA` |
| Porsi retur RMA yang layak jual kembali | komponen | 0,4 (semua) | `L3.OPS36.LAYAK_RMA_PCT` |
| Biaya garansi di luar penggantian prinsipal | komponen | 0,001 (semua) | `L3.OPS36.GARANSI_PCT_SERVIS` |
| Porsi barang rusak yang diklaim | komponen | 0,8 (semua) | `L3.OPS36.KLAIM_RUSAK_DITERIMA` |
| Porsi retur RMA yang layak jual kembali | perangkat jaringan | 0,5 (semua) | `L3.OPS36.LAYAK_RMA_PCT` |
| Biaya garansi di luar penggantian prinsipal | perangkat jaringan | 0,002 (semua) | `L3.OPS36.GARANSI_PCT_SERVIS` |
| Porsi barang rusak yang diklaim | perangkat jaringan | 0,9 (semua) | `L3.OPS36.KLAIM_RUSAK_DITERIMA` |
| Titik antar per rute | reseller | 8 (semua) | `L3.OPS36.DROP_RUTE` |
| Porsi pengiriman armada sendiri | reseller | 0,7 (semua) | `L3.OPS36.PORSI_ARMADA_SENDIRI` |
| Jarak per rute | reseller | 80 (semua) | `L3.OPS36.KM_RUTE` |
| BBM per km | reseller | 0,12 (semua) | `L3.OPS36.BBM_KM` |
| Jam awak per trip | reseller | 8 (semua) | `L3.OPS36.JAM_TRIP` |
| Tol, parkir, dan retribusi per trip | reseller | 75.000 (semua) | `L3.OPS36.TOL_PER_TRIP` |
| Titik antar per rute | proyek special bid | 2 (semua) | `L3.OPS36.DROP_RUTE` |
| Porsi pengiriman armada sendiri | proyek special bid | 1 (semua) | `L3.OPS36.PORSI_ARMADA_SENDIRI` |
| Jarak per rute | proyek special bid | 60 (semua) | `L3.OPS36.KM_RUTE` |
| BBM per km | proyek special bid | 0,13 (semua) | `L3.OPS36.BBM_KM` |
| Jam awak per trip | proyek special bid | 6 (semua) | `L3.OPS36.JAM_TRIP` |
| Tol, parkir, dan retribusi per trip | proyek special bid | 50.000 (semua) | `L3.OPS36.TOL_PER_TRIP` |
| Titik antar per rute | system integrator | 5 (semua) | `L3.OPS36.DROP_RUTE` |
| Porsi pengiriman armada sendiri | system integrator | 0,8 (semua) | `L3.OPS36.PORSI_ARMADA_SENDIRI` |
| Jarak per rute | system integrator | 70 (semua) | `L3.OPS36.KM_RUTE` |
| BBM per km | system integrator | 0,12 (semua) | `L3.OPS36.BBM_KM` |
| Jam awak per trip | system integrator | 7 (semua) | `L3.OPS36.JAM_TRIP` |
| Tol, parkir, dan retribusi per trip | system integrator | 60.000 (semua) | `L3.OPS36.TOL_PER_TRIP` |
| Harga beli per unit dalam USD | laptop dan desktop | 520 / 502 / 502 | `L3.OPS36.HARGA_USD_PO` |
| Harga beli per unit dalam USD | server dan penyimpanan | 7.000 (semua) | `L3.OPS36.HARGA_USD_PO` |
| Harga beli per unit dalam USD | komponen | 35 (semua) | `L3.OPS36.HARGA_USD_PO` |
| Harga beli per unit dalam USD | perangkat jaringan | 150 (semua) | `L3.OPS36.HARGA_USD_PO` |
| Kurs acuan di PO | - | 16.000 (semua) | `L3.OPS36.KURS_ACUAN_PO` |
| Bea masuk dan pungutan impor | laptop dan desktop | 0,02 (semua) | `L3.OPS36.BEA_IMPOR_PCT` |
| Angkut impor per unit | laptop dan desktop | 60.000 (semua) | `L3.OPS36.ANGKUT_IMPOR_UNIT` |
| Bea masuk dan pungutan impor | server dan penyimpanan | 0,01 (semua) | `L3.OPS36.BEA_IMPOR_PCT` |
| Angkut impor per unit | server dan penyimpanan | 800.000 (semua) | `L3.OPS36.ANGKUT_IMPOR_UNIT` |
| Bea masuk dan pungutan impor | komponen | 0,05 (semua) | `L3.OPS36.BEA_IMPOR_PCT` |
| Angkut impor per unit | komponen | 5.000 (semua) | `L3.OPS36.ANGKUT_IMPOR_UNIT` |
| Bea masuk dan pungutan impor | perangkat jaringan | 0,025 (semua) | `L3.OPS36.BEA_IMPOR_PCT` |
| Angkut impor per unit | perangkat jaringan | 15.000 (semua) | `L3.OPS36.ANGKUT_IMPOR_UNIT` |
| Waktu tunggu pesanan | laptop dan desktop | 30 (semua) | `L3.OPS36.LEAD_TIME_PRINSIPAL` |
| Siklus pesan per produk | laptop dan desktop | 14 (semua) | `L3.OPS36.SIKLUS_PESAN_SKU` |
| Hari stok pengaman dasar | laptop dan desktop | 10 (semua) | `L3.OPS36.HARI_PENGAMAN_DASAR` |
| Waktu tunggu pesanan | server dan penyimpanan | 45 (semua) | `L3.OPS36.LEAD_TIME_PRINSIPAL` |
| Siklus pesan per produk | server dan penyimpanan | 14 (semua) | `L3.OPS36.SIKLUS_PESAN_SKU` |
| Hari stok pengaman dasar | server dan penyimpanan | 14 (semua) | `L3.OPS36.HARI_PENGAMAN_DASAR` |
| Waktu tunggu pesanan | komponen | 30 (semua) | `L3.OPS36.LEAD_TIME_PRINSIPAL` |
| Siklus pesan per produk | komponen | 14 (semua) | `L3.OPS36.SIKLUS_PESAN_SKU` |
| Hari stok pengaman dasar | komponen | 10 (semua) | `L3.OPS36.HARI_PENGAMAN_DASAR` |
| Waktu tunggu pesanan | perangkat jaringan | 35 (semua) | `L3.OPS36.LEAD_TIME_PRINSIPAL` |
| Siklus pesan per produk | perangkat jaringan | 14 (semua) | `L3.OPS36.SIKLUS_PESAN_SKU` |
| Hari stok pengaman dasar | perangkat jaringan | 10 (semua) | `L3.OPS36.HARI_PENGAMAN_DASAR` |
| Hari stok tambahan untuk mengejar target | perangkat jaringan | 0 / 7 / 0 | `L3.OPS36.HARI_STOK_TAMBAH` |
| Unit rusak saat terima | laptop dan desktop | 0,002 (semua) | `L3.OPS36.RUSAK_TERIMA_PCT` |
| Unit kurang saat terima | laptop dan desktop | 0,001 (semua) | `L3.OPS36.KURANG_TERIMA_PCT` |
| Selisih opname terhadap stok | laptop dan desktop | 0,0005 (semua) | `L3.OPS36.SELISIH_OPNAME_PCT` |
| Unit rusak saat terima | server dan penyimpanan | 0,001 (semua) | `L3.OPS36.RUSAK_TERIMA_PCT` |
| Unit kurang saat terima | server dan penyimpanan | 0,0005 (semua) | `L3.OPS36.KURANG_TERIMA_PCT` |
| Selisih opname terhadap stok | server dan penyimpanan | 0,0002 (semua) | `L3.OPS36.SELISIH_OPNAME_PCT` |
| Unit rusak saat terima | komponen | 0,003 (semua) | `L3.OPS36.RUSAK_TERIMA_PCT` |
| Unit kurang saat terima | komponen | 0,002 (semua) | `L3.OPS36.KURANG_TERIMA_PCT` |
| Selisih opname terhadap stok | komponen | 0,002 (semua) | `L3.OPS36.SELISIH_OPNAME_PCT` |
| Unit rusak saat terima | perangkat jaringan | 0,002 (semua) | `L3.OPS36.RUSAK_TERIMA_PCT` |
| Unit kurang saat terima | perangkat jaringan | 0,001 (semua) | `L3.OPS36.KURANG_TERIMA_PCT` |
| Selisih opname terhadap stok | perangkat jaringan | 0,001 (semua) | `L3.OPS36.SELISIH_OPNAME_PCT` |
| Porsi nilai stok melewati batas umur | laptop dan desktop | 0,08 (semua) | `L3.OPS36.PORSI_UMUR_LAMA` |
| Selisih biaya terhadap nilai realisasi bersih | laptop dan desktop | 0,15 (semua) | `L3.OPS36.NRV_POTONGAN` |
| Porsi nilai stok melewati batas umur | server dan penyimpanan | 0,1 (semua) | `L3.OPS36.PORSI_UMUR_LAMA` |
| Selisih biaya terhadap nilai realisasi bersih | server dan penyimpanan | 0,2 (semua) | `L3.OPS36.NRV_POTONGAN` |
| Porsi nilai stok melewati batas umur | komponen | 0,15 (semua) | `L3.OPS36.PORSI_UMUR_LAMA` |
| Selisih biaya terhadap nilai realisasi bersih | komponen | 0,3 (semua) | `L3.OPS36.NRV_POTONGAN` |
| Porsi nilai stok melewati batas umur | perangkat jaringan | 0,08 (semua) | `L3.OPS36.PORSI_UMUR_LAMA` |
| Selisih biaya terhadap nilai realisasi bersih | perangkat jaringan | 0,15 (semua) | `L3.OPS36.NRV_POTONGAN` |
| Selisih harga lama dan baru per unit | laptop dan desktop | 0 / 290.000 / 0 | `L3.OPS36.SELISIH_HARGA_PRINSIPAL` |
| Porsi stok yang berhak price protection | laptop dan desktop | 0,8 (semua) | `L3.OPS36.PORSI_BERHAK_PP` |
| Selisih harga lama dan baru per unit | komponen | 0 / 0 / 20.000 | `L3.OPS36.SELISIH_HARGA_PRINSIPAL` |
| Porsi stok yang berhak price protection | komponen | 1 (semua) | `L3.OPS36.PORSI_BERHAK_PP` |
| Target sell-in menurut program prinsipal | prinsipal perangkat | 6.000 (semua) | `L3.OPS36.TARGET_SELLIN` |
| Tarif rebate atas pencapaian target | prinsipal perangkat | 0,02 (semua) | `L3.OPS36.TARIF_REBATE_TARGET` |
| Porsi klaim ditolak prinsipal | prinsipal perangkat | 0,02 (semua) | `L3.OPS36.KLAIM_DITOLAK_PCT` |
| Hari tagih klaim prinsipal | prinsipal perangkat | 45 (semua) | `L3.OPS36.HARI_TAGIH` |
| Target sell-in menurut program prinsipal | prinsipal jaringan | 4.200 (semua) | `L3.OPS36.TARGET_SELLIN` |
| Tarif rebate atas pencapaian target | prinsipal jaringan | 0,025 (semua) | `L3.OPS36.TARIF_REBATE_TARGET` |
| Porsi klaim ditolak prinsipal | prinsipal jaringan | 0,04 (semua) | `L3.OPS36.KLAIM_DITOLAK_PCT` |
| Hari tagih klaim prinsipal | prinsipal jaringan | 60 (semua) | `L3.OPS36.HARI_TAGIH` |
| Dana pemasaran (MDF) per unit terjual | laptop dan desktop | 40.000 (semua) | `L3.OPS36.MDF_UNIT` |
| Backend special bid per unit terjual di kanal special bid | laptop dan desktop | 60.000 (semua) | `L3.OPS36.BACKEND_BID_UNIT` |
| Dana pemasaran (MDF) per unit terjual | server dan penyimpanan | 500.000 (semua) | `L3.OPS36.MDF_UNIT` |
| Backend special bid per unit terjual di kanal special bid | server dan penyimpanan | 1.500.000 (semua) | `L3.OPS36.BACKEND_BID_UNIT` |
| Dana pemasaran (MDF) per unit terjual | komponen | 3.000 (semua) | `L3.OPS36.MDF_UNIT` |
| Dana pemasaran (MDF) per unit terjual | perangkat jaringan | 15.000 (semua) | `L3.OPS36.MDF_UNIT` |
| Backend special bid per unit terjual di kanal special bid | perangkat jaringan | 20.000 (semua) | `L3.OPS36.BACKEND_BID_UNIT` |

### Engine E1
| Input | Untuk | Nilai | Id |
|---|---|---|---|
| Permintaan atau pesanan pelanggan | laptop dan desktop, reseller | 950 / 980 / 780 | `L2.E1.VOL_PESAN` |
| Permintaan atau pesanan pelanggan | laptop dan desktop, proyek special bid | 350 / 330 / 280 | `L2.E1.VOL_PESAN` |
| Permintaan atau pesanan pelanggan | laptop dan desktop, system integrator | 250 / 260 / 200 | `L2.E1.VOL_PESAN` |
| Permintaan atau pesanan pelanggan | server dan penyimpanan, reseller | 15 / 16 / 12 | `L2.E1.VOL_PESAN` |
| Permintaan atau pesanan pelanggan | server dan penyimpanan, proyek special bid | 25 / 24 / 20 | `L2.E1.VOL_PESAN` |
| Permintaan atau pesanan pelanggan | server dan penyimpanan, system integrator | 22 / 23 / 18 | `L2.E1.VOL_PESAN` |
| Permintaan atau pesanan pelanggan | komponen, reseller | 6.200 / 6.400 / 5.000 | `L2.E1.VOL_PESAN` |
| Permintaan atau pesanan pelanggan | komponen, system integrator | 1.800 / 1.850 / 1.450 | `L2.E1.VOL_PESAN` |
| Permintaan atau pesanan pelanggan | perangkat jaringan, reseller | 700 / 720 / 560 | `L2.E1.VOL_PESAN` |
| Permintaan atau pesanan pelanggan | perangkat jaringan, proyek special bid | 200 / 210 / 170 | `L2.E1.VOL_PESAN` |
| Permintaan atau pesanan pelanggan | perangkat jaringan, system integrator | 320 / 330 / 260 | `L2.E1.VOL_PESAN` |
| Promo dan rafaksi ditanggung peritel | laptop dan desktop, reseller | 0,005 (semua) | `L2.E1.PROMO_PCT` |
| Biaya saluran dan metode bayar | reseller | 0,003 (semua) | `L2.E1.KOMISI_SALURAN_PCT` |
| Biaya saluran dan metode bayar | proyek special bid | 0,005 (semua) | `L2.E1.KOMISI_SALURAN_PCT` |
| Biaya saluran dan metode bayar | system integrator | 0,004 (semua) | `L2.E1.KOMISI_SALURAN_PCT` |
| Unit per titik antar | reseller | 20 (semua) | `L2.E1.UKURAN_DROP` |
| Kapasitas muatan per trip | reseller | 300 (semua) | `L2.E1.KAP_MUAT` |
| Unit per titik antar | proyek special bid | 30 (semua) | `L2.E1.UKURAN_DROP` |
| Kapasitas muatan per trip | proyek special bid | 200 (semua) | `L2.E1.KAP_MUAT` |
| Unit per titik antar | system integrator | 15 (semua) | `L2.E1.UKURAN_DROP` |
| Kapasitas muatan per trip | system integrator | 150 (semua) | `L2.E1.KAP_MUAT` |
| Perawatan dan ban per km | reseller | 850 (semua) | `L2.E1.PERAWATAN_KM` |
| Perawatan dan ban per km | proyek special bid | 900 (semua) | `L2.E1.PERAWATAN_KM` |
| Perawatan dan ban per km | system integrator | 850 (semua) | `L2.E1.PERAWATAN_KM` |
| Tarif jasa angkut per unit | reseller | 25.000 (semua) | `L2.E1.TARIF_ANGKUT` |
| Tarif jasa angkut per unit | system integrator | 30.000 (semua) | `L2.E1.TARIF_ANGKUT` |
| Harga BBM | - | 10.000 (semua) | `L2.E1.HARGA_BBM` |
| Shift per hari | terima | 1 (semua) | `L2.E1.SHIFT` |
| Jam efektif per shift | terima | 8 (semua) | `L2.E1.JAM_SHIFT` |
| Jumlah lini atau titik kerja per aktivitas | terima | 1 (semua) | `L2.E1.LINI` |
| Kapasitas per jam per lini | terima | 60 (semua) | `L2.E1.KAP_JAM` |
| Operator per lini per shift | terima | 3 (semua) | `L2.E1.ORANG_PER_LINI` |
| Basis upah aktivitas | terima | BORONG (semua) | `L2.E1.BASIS_UPAH` |
| Waktu henti dan antrean | terima | 0,05 (semua) | `L2.E1.HENTI_PCT` |
| Shift per hari | simpan | 1 (semua) | `L2.E1.SHIFT` |
| Jam efektif per shift | simpan | 8 (semua) | `L2.E1.JAM_SHIFT` |
| Jumlah lini atau titik kerja per aktivitas | simpan | 1 (semua) | `L2.E1.LINI` |
| Kapasitas per jam per lini | simpan | 80 (semua) | `L2.E1.KAP_JAM` |
| Operator per lini per shift | simpan | 2 (semua) | `L2.E1.ORANG_PER_LINI` |
| Basis upah aktivitas | simpan | BULANAN (semua) | `L2.E1.BASIS_UPAH` |
| Shift per hari | ambil dan kemas | 1 (semua) | `L2.E1.SHIFT` |
| Jam efektif per shift | ambil dan kemas | 8 (semua) | `L2.E1.JAM_SHIFT` |
| Jumlah lini atau titik kerja per aktivitas | ambil dan kemas | 1 (semua) | `L2.E1.LINI` |
| Kapasitas per jam per lini | ambil dan kemas | 60 (semua) | `L2.E1.KAP_JAM` |
| Operator per lini per shift | ambil dan kemas | 4 (semua) | `L2.E1.ORANG_PER_LINI` |
| Basis upah aktivitas | ambil dan kemas | JAM (semua) | `L2.E1.BASIS_UPAH` |
| Waktu henti dan antrean | ambil dan kemas | 0,05 (semua) | `L2.E1.HENTI_PCT` |
| Shift per hari | muat dan kirim | 1 (semua) | `L2.E1.SHIFT` |
| Jam efektif per shift | muat dan kirim | 8 (semua) | `L2.E1.JAM_SHIFT` |
| Jumlah lini atau titik kerja per aktivitas | muat dan kirim | 1 (semua) | `L2.E1.LINI` |
| Kapasitas per jam per lini | muat dan kirim | 65 (semua) | `L2.E1.KAP_JAM` |
| Operator per lini per shift | muat dan kirim | 4 (semua) | `L2.E1.ORANG_PER_LINI` |
| Basis upah aktivitas | muat dan kirim | BULANAN (semua) | `L2.E1.BASIS_UPAH` |
| Waktu henti dan antrean | muat dan kirim | 0,05 (semua) | `L2.E1.HENTI_PCT` |
| Shift per hari | retur | 1 (semua) | `L2.E1.SHIFT` |
| Jam efektif per shift | retur | 8 (semua) | `L2.E1.JAM_SHIFT` |
| Jumlah lini atau titik kerja per aktivitas | retur | 1 (semua) | `L2.E1.LINI` |
| Kapasitas per jam per lini | retur | 6 (semua) | `L2.E1.KAP_JAM` |
| Operator per lini per shift | retur | 1 (semua) | `L2.E1.ORANG_PER_LINI` |
| Basis upah aktivitas | retur | JAM (semua) | `L2.E1.BASIS_UPAH` |
| Porsi arus masuk yang melewati aktivitas | terima | 1 (semua) | `L2.E1.BOBOT_MASUK` |
| Porsi arus masuk yang melewati aktivitas | simpan | 1 (semua) | `L2.E1.BOBOT_MASUK` |
| Porsi arus keluar yang melewati aktivitas | ambil dan kemas | 1 (semua) | `L2.E1.BOBOT_KELUAR` |
| Porsi arus keluar yang melewati aktivitas | muat dan kirim | 1 (semua) | `L2.E1.BOBOT_KELUAR` |
| Porsi arus retur yang melewati aktivitas | retur | 1 (semua) | `L2.E1.BOBOT_RETUR` |
| Porsi arus retur yang melewati aktivitas | simpan | 0,5 (semua) | `L2.E1.BOBOT_RETUR` |
| Tarif borongan per unit ditangani | terima | 500 (semua) | `L2.E1.TARIF_BORONG` |
| Jam alat angkut dan peralatan per unit | laptop dan desktop, terima | 0,01 (semua) | `L2.E1.JAM_MESIN_UNIT` |
| Jam alat angkut dan peralatan per unit | server dan penyimpanan, terima | 0,1 (semua) | `L2.E1.JAM_MESIN_UNIT` |
| Jam alat angkut dan peralatan per unit | komponen, terima | 0,001 (semua) | `L2.E1.JAM_MESIN_UNIT` |
| Jam alat angkut dan peralatan per unit | perangkat jaringan, terima | 0,003 (semua) | `L2.E1.JAM_MESIN_UNIT` |
| Jam alat angkut dan peralatan per unit | laptop dan desktop, simpan | 0,005 (semua) | `L2.E1.JAM_MESIN_UNIT` |
| Jam alat angkut dan peralatan per unit | server dan penyimpanan, simpan | 0,05 (semua) | `L2.E1.JAM_MESIN_UNIT` |
| Jam alat angkut dan peralatan per unit | komponen, simpan | 0,0005 (semua) | `L2.E1.JAM_MESIN_UNIT` |
| Jam alat angkut dan peralatan per unit | perangkat jaringan, simpan | 0,002 (semua) | `L2.E1.JAM_MESIN_UNIT` |
| Jam alat angkut dan peralatan per unit | laptop dan desktop, ambil dan kemas | 0,01 (semua) | `L2.E1.JAM_MESIN_UNIT` |
| Jam alat angkut dan peralatan per unit | server dan penyimpanan, ambil dan kemas | 0,1 (semua) | `L2.E1.JAM_MESIN_UNIT` |
| Jam alat angkut dan peralatan per unit | komponen, ambil dan kemas | 0,001 (semua) | `L2.E1.JAM_MESIN_UNIT` |
| Jam alat angkut dan peralatan per unit | perangkat jaringan, ambil dan kemas | 0,003 (semua) | `L2.E1.JAM_MESIN_UNIT` |
| Jam alat angkut dan peralatan per unit | laptop dan desktop, muat dan kirim | 0,008 (semua) | `L2.E1.JAM_MESIN_UNIT` |
| Jam alat angkut dan peralatan per unit | server dan penyimpanan, muat dan kirim | 0,08 (semua) | `L2.E1.JAM_MESIN_UNIT` |
| Jam alat angkut dan peralatan per unit | komponen, muat dan kirim | 0,001 (semua) | `L2.E1.JAM_MESIN_UNIT` |
| Jam alat angkut dan peralatan per unit | perangkat jaringan, muat dan kirim | 0,002 (semua) | `L2.E1.JAM_MESIN_UNIT` |
| Jam orang per unit ditangani | laptop dan desktop, terima | 0,03 (semua) | `L2.E1.JAM_ORANG_UNIT` |
| Jam orang per unit ditangani | server dan penyimpanan, terima | 0,3 (semua) | `L2.E1.JAM_ORANG_UNIT` |
| Jam orang per unit ditangani | komponen, terima | 0,008 (semua) | `L2.E1.JAM_ORANG_UNIT` |
| Jam orang per unit ditangani | perangkat jaringan, terima | 0,015 (semua) | `L2.E1.JAM_ORANG_UNIT` |
| Jam orang per unit ditangani | laptop dan desktop, simpan | 0,01 (semua) | `L2.E1.JAM_ORANG_UNIT` |
| Jam orang per unit ditangani | server dan penyimpanan, simpan | 0,1 (semua) | `L2.E1.JAM_ORANG_UNIT` |
| Jam orang per unit ditangani | komponen, simpan | 0,002 (semua) | `L2.E1.JAM_ORANG_UNIT` |
| Jam orang per unit ditangani | perangkat jaringan, simpan | 0,005 (semua) | `L2.E1.JAM_ORANG_UNIT` |
| Jam orang per unit ditangani | laptop dan desktop, ambil dan kemas | 0,05 (semua) | `L2.E1.JAM_ORANG_UNIT` |
| Jam orang per unit ditangani | server dan penyimpanan, ambil dan kemas | 0,5 (semua) | `L2.E1.JAM_ORANG_UNIT` |
| Jam orang per unit ditangani | komponen, ambil dan kemas | 0,012 (semua) | `L2.E1.JAM_ORANG_UNIT` |
| Jam orang per unit ditangani | perangkat jaringan, ambil dan kemas | 0,03 (semua) | `L2.E1.JAM_ORANG_UNIT` |
| Jam orang per unit ditangani | laptop dan desktop, retur | 0,3 (semua) | `L2.E1.JAM_ORANG_UNIT` |
| Jam orang per unit ditangani | server dan penyimpanan, retur | 1,5 (semua) | `L2.E1.JAM_ORANG_UNIT` |
| Jam orang per unit ditangani | komponen, retur | 0,05 (semua) | `L2.E1.JAM_ORANG_UNIT` |
| Jam orang per unit ditangani | perangkat jaringan, retur | 0,15 (semua) | `L2.E1.JAM_ORANG_UNIT` |
| Ruang simpan per unit | laptop dan desktop | 0,03 (semua) | `L2.E1.RUANG_UNIT` |
| Ruang simpan per unit | server dan penyimpanan | 0,5 (semua) | `L2.E1.RUANG_UNIT` |
| Ruang simpan per unit | komponen | 0,002 (semua) | `L2.E1.RUANG_UNIT` |
| Ruang simpan per unit | perangkat jaringan | 0,01 (semua) | `L2.E1.RUANG_UNIT` |
| Kapasitas ruang simpan | - | 300 (semua) | `L2.E1.KAP_RUANG` |
| Pekerja harian dan borongan | - | 6 (semua) | `L2.E1.HC_HARIAN` |
| Utilisasi kapasitas normal | - | 0,85 (semua) | `L2.E1.KAP_NORMAL` |
| Persediaan dihapus karena rusak atau kedaluwarsa | komponen | 0,001 (semua) | `L2.E1.HAPUS_PCT` |
| Porsi pembelian produk dari prinsipal | laptop dan desktop, prinsipal perangkat | 1 (semua) | `L2.E1.PORSI_PRINSIPAL` |
| Porsi pembelian produk dari prinsipal | server dan penyimpanan, prinsipal perangkat | 1 (semua) | `L2.E1.PORSI_PRINSIPAL` |
| Porsi pembelian produk dari prinsipal | komponen, prinsipal perangkat | 0,6 (semua) | `L2.E1.PORSI_PRINSIPAL` |
| Porsi pembelian produk dari prinsipal | komponen, prinsipal jaringan | 0,4 (semua) | `L2.E1.PORSI_PRINSIPAL` |
| Porsi pembelian produk dari prinsipal | perangkat jaringan, prinsipal jaringan | 1 (semua) | `L2.E1.PORSI_PRINSIPAL` |
| Uang muka kepada prinsipal atau penangkar | prinsipal jaringan | 1.000.000.000 (semua) | `L2.E1.UM_PRINSIPAL` |
| Porsi persediaan dibiayai pemberi pinjaman | laptop dan desktop | 0,6 (semua) | `L2.E1.PORSI_DIBIAYAI` |
| Porsi persediaan dibiayai pemberi pinjaman | server dan penyimpanan | 0,6 (semua) | `L2.E1.PORSI_DIBIAYAI` |
| Suku bunga tahunan pembiayaan persediaan | - | 0,09 (semua) | `L2.E1.BUNGA_STOK_PCT` |
| Luas area per produk | laptop dan desktop | 1.000 (semua) | `L2.E1.LUAS_PRODUK` |
| Luas area per produk | server dan penyimpanan | 500 (semua) | `L2.E1.LUAS_PRODUK` |
| Luas area per produk | komponen | 300 (semua) | `L2.E1.LUAS_PRODUK` |
| Luas area per produk | perangkat jaringan | 200 (semua) | `L2.E1.LUAS_PRODUK` |
| Porsi biaya bersama yang dipikul engine ini | - | 1 (semua) | `L2.E1.PORSI_BERSAMA` |
| Listrik gudang dan toko, dasar harga awal | - | 60.000.000 (semua) | `L2.E1.POOL_LISTRIK_DASAR` |
| Air dan utilitas gudang, dasar harga awal | - | 8.000.000 (semua) | `L2.E1.POOL_AIR_DASAR` |
| Pemeliharaan alat angkut dan rak, dasar harga awal | - | 20.000.000 (semua) | `L2.E1.POOL_PEML_ALAT_DASAR` |
| Pemeliharaan bangunan gudang dan toko, dasar harga awal | - | 15.000.000 (semua) | `L2.E1.POOL_PEML_BANG_DASAR` |
| Keamanan dan kebersihan, dasar harga awal | - | 30.000.000 (semua) | `L2.E1.POOL_KEAMANAN_DASAR` |
| Pengendalian mutu, tanggal kedaluwarsa, dan opname, dasar harga awal | - | 10.000.000 (semua) | `L2.E1.POOL_MUTU_DASAR` |
| Asuransi persediaan dan gudang, dasar harga awal | - | 45.000.000 (semua) | `L2.E1.POOL_ASURANSI_STOK_DASAR` |
| Listrik gudang dan toko, tarif per satuan basis | - | 20.000 (semua) | `L2.E1.POOL_LISTRIK_TARIF` |
| Air dan utilitas gudang, tarif per satuan basis | - | 3.000 (semua) | `L2.E1.POOL_AIR_TARIF` |
| Pemeliharaan alat angkut dan rak, tarif per satuan basis | - | 15.000 (semua) | `L2.E1.POOL_PEML_ALAT_TARIF` |
| Porsi variabel pool | SDM tidak langsung | 0,2 (semua) | `L2.E1.POOL_VAR_PCT` |
| Porsi variabel pool | listrik | 0,3 (semua) | `L2.E1.POOL_VAR_PCT` |
| Porsi variabel pool | air dan utilitas | 0,5 (semua) | `L2.E1.POOL_VAR_PCT` |
| Porsi variabel pool | pemeliharaan alat | 0,4 (semua) | `L2.E1.POOL_VAR_PCT` |

### Lapis umum
| Input | Untuk | Nilai | Id |
|---|---|---|---|
| Status periode | - | BP (semua) | `L1.1.STATUS` |
| Hari libur dan hari tidak bekerja | - | 5 / 4 / 5 | `L1.1.HARI_LIBUR` |
| Inflasi bulanan | - | 0,004 / 0,006 / 0,005 | `L1.1.INFLASI` |
| Kenaikan upah minimum | - | 0,05 / 0 / 0 | `L1.1.NAIK_UPAH` |
| Tarif upah harian per jam | - | 18.000 (semua) | `L1.9.TARIF_JAM_HARIAN` |
| Gaji pokok per orang | LANGSUNG | 4.000.000 (semua) | `L1.9.GAJI_POKOK` |
| Tunjangan tetap per orang | LANGSUNG | 500.000 (semua) | `L1.9.TUNJANGAN` |
| Lembur terhadap gaji | LANGSUNG | 0,1 (semua) | `L1.9.LEMBUR_PCT` |
| THR dalam kelipatan gaji | LANGSUNG | 1 (semua) | `L1.9.FAKTOR_THR` |
| Bonus dalam kelipatan gaji | LANGSUNG | 1 (semua) | `L1.9.FAKTOR_BONUS` |
| Gaji pokok per orang | TIDAK_LANGSUNG | 4.200.000 (semua) | `L1.9.GAJI_POKOK` |
| Tunjangan tetap per orang | TIDAK_LANGSUNG | 300.000 (semua) | `L1.9.TUNJANGAN` |
| Lembur terhadap gaji | TIDAK_LANGSUNG | 0,05 (semua) | `L1.9.LEMBUR_PCT` |
| THR dalam kelipatan gaji | TIDAK_LANGSUNG | 1 (semua) | `L1.9.FAKTOR_THR` |
| Bonus dalam kelipatan gaji | TIDAK_LANGSUNG | 1 (semua) | `L1.9.FAKTOR_BONUS` |
| Gaji pokok per orang | STAF_PABRIK | 7.000.000 (semua) | `L1.9.GAJI_POKOK` |
| Tunjangan tetap per orang | STAF_PABRIK | 1.000.000 (semua) | `L1.9.TUNJANGAN` |
| THR dalam kelipatan gaji | STAF_PABRIK | 1 (semua) | `L1.9.FAKTOR_THR` |
| Bonus dalam kelipatan gaji | STAF_PABRIK | 1 (semua) | `L1.9.FAKTOR_BONUS` |
| Gaji pokok per orang | JUAL | 4.500.000 (semua) | `L1.9.GAJI_POKOK` |
| Tunjangan tetap per orang | JUAL | 500.000 (semua) | `L1.9.TUNJANGAN` |
| THR dalam kelipatan gaji | JUAL | 1 (semua) | `L1.9.FAKTOR_THR` |
| Bonus dalam kelipatan gaji | JUAL | 1 (semua) | `L1.9.FAKTOR_BONUS` |
| Gaji pokok per orang | UMUM | 8.000.000 (semua) | `L1.9.GAJI_POKOK` |
| Tunjangan tetap per orang | UMUM | 2.000.000 (semua) | `L1.9.TUNJANGAN` |
| THR dalam kelipatan gaji | UMUM | 1 (semua) | `L1.9.FAKTOR_THR` |
| Bonus dalam kelipatan gaji | UMUM | 1 (semua) | `L1.9.FAKTOR_BONUS` |
| Bulan pembayaran THR | - | 3 (semua) | `L1.9.BULAN_THR` |
| Bulan pembayaran bonus | - | 12 (semua) | `L1.9.BULAN_BONUS` |
| Tarif BPJS Kesehatan porsi pemberi kerja | - | 0,04 (semua) | `L1.9.TARIF_KES` |
| Batas atas dasar iuran BPJS Kesehatan | - | 12.000.000 (semua) | `L1.9.BATAS_KES` |
| Tarif BPJS TK JHT porsi pemberi kerja | - | 0,037 (semua) | `L1.9.TARIF_JHT` |
| Tarif BPJS TK JKK porsi pemberi kerja | - | 0,0024 (semua) | `L1.9.TARIF_JKK` |
| Tarif BPJS TK JKM porsi pemberi kerja | - | 0,003 (semua) | `L1.9.TARIF_JKM` |
| Tarif BPJS TK JP porsi pemberi kerja | - | 0,02 (semua) | `L1.9.TARIF_JP` |
| Batas atas dasar iuran BPJS TK JP | - | 10.000.000 (semua) | `L1.9.BATAS_JP` |
| Hari gaji dan upah belum dibayar pada akhir bulan | - | 5 (semua) | `L1.9.HARI_BAYAR_GAJI` |
| Hari iuran BPJS belum disetor pada akhir bulan | - | 10 (semua) | `L1.9.HARI_BAYAR_BPJS` |
| Hari beban belum ditagih | - | 5 (semua) | `L1.12.HARI_AKRUAL` |
| Beban imbalan pascakerja | - | 4.000.000 / 4.000.000 / 4.000.000 | `L1.9.IMBALAN_KERJA` |
| Pembayaran pesangon | - | 0 / 6.000.000 / 0 | `L1.9.BAYAR_PESANGON` |
| Kerugian (keuntungan) pengukuran kembali imbalan kerja | - | 0 / 0 / 6.000.000 | `L1.9.UKUR_ULANG` |
| Telepon dan internet, dasar harga awal | keuangan dan umum | 2.000.000 (semua) | `L1.10.KOMUNIKASI_DASAR` |
| Alat tulis dan cetakan, dasar harga awal | keuangan dan umum | 1.500.000 (semua) | `L1.10.ATK_DASAR` |
| Hari utang opex | - | 20 (semua) | `L1.14.DPO_LAIN` |
| Tujuan beban penyusutan | rak dan alat angkut gudang | PABRIK (semua) | `L1.11.TUJUAN` |
| Umur manfaat | rak dan alat angkut gudang | 120 (semua) | `L1.11.UMUR` |
| Tanggal perolehan aset lama | rak dan alat angkut gudang | 2022-01 (semua) | `L1.11.TGL` |
| Harga perolehan saldo awal | rak dan alat angkut gudang | 720.000.000 (semua) | `L1.11.HARGA_AWAL` |
| Akumulasi penyusutan saldo awal | rak dan alat angkut gudang | 360.000.000 (semua) | `L1.11.AKUM_AWAL` |
| Tujuan beban penyusutan | rak gudang tambahan | PABRIK (semua) | `L1.11.TUJUAN` |
| Umur manfaat | rak gudang tambahan | 60 (semua) | `L1.11.UMUR` |
| Nilai sisa | rak gudang tambahan | 30.000.000 (semua) | `L1.11.NILAI_SISA` |
| Tujuan beban penyusutan | kendaraan operasional lama | JUAL (semua) | `L1.11.TUJUAN` |
| Umur manfaat | kendaraan operasional lama | 96 (semua) | `L1.11.UMUR` |
| Nilai sisa | kendaraan operasional lama | 48.000.000 (semua) | `L1.11.NILAI_SISA` |
| Tanggal perolehan aset lama | kendaraan operasional lama | 2023-01 (semua) | `L1.11.TGL` |
| Harga perolehan saldo awal | kendaraan operasional lama | 240.000.000 (semua) | `L1.11.HARGA_AWAL` |
| Akumulasi penyusutan saldo awal | kendaraan operasional lama | 96.000.000 (semua) | `L1.11.AKUM_AWAL` |
| Tujuan beban penyusutan | peralatan kantor | UMUM (semua) | `L1.11.TUJUAN` |
| Umur manfaat | peralatan kantor | 36 (semua) | `L1.11.UMUR` |
| Tanggal perolehan aset lama | peralatan kantor | 2025-07 (semua) | `L1.11.TGL` |
| Harga perolehan saldo awal | peralatan kantor | 36.000.000 (semua) | `L1.11.HARGA_AWAL` |
| Akumulasi penyusutan saldo awal | peralatan kantor | 18.000.000 (semua) | `L1.11.AKUM_AWAL` |
| Bulan siap pakai | rak gudang tambahan | 2027-02 (semua) | `L1.11.BULAN_SIAP` |
| Bulan pelepasan | kendaraan operasional lama | 2027-03 (semua) | `L1.11.BULAN_LEPAS` |
| Hasil pelepasan | kendaraan operasional lama | 0 / 0 / 150.000.000 | `L1.11.HASIL_JUAL` |
| Tujuan beban sewa | kantor cabang penjualan | JUAL (semua) | `L1.12.TUJUAN_SEWA` |
| Bulan mulai sewa | kantor cabang penjualan | 2027-02 (semua) | `L1.12.MULAI_SEWA` |
| Masa sewa | kantor cabang penjualan | 24 (semua) | `L1.12.MASA_SEWA` |
| Suku bunga inkremental tahunan | kantor cabang penjualan | 0,12 (semua) | `L1.12.DISKONTO` |
| Pembayaran di muka | - | 12.000.000 / 0 / 0 | `L1.12.PREPAID_BAYAR` |
| Masa manfaat pembayaran di muka | - | 12 (semua) | `L1.12.MASA_MANFAAT` |
| Pembentukan provisi | - | 2.000.000 / 2.000.000 / 2.000.000 | `L1.12.PROVISI_BEBAN` |
| Pemakaian provisi | - | 0 / 0 / 3.000.000 | `L1.12.PROVISI_PAKAI` |
| Jenis fasilitas | kredit investasi | BERJANGKA (semua) | `L1.12.JENIS` |
| Jenis fasilitas | rekening koran | REVOLVER (semua) | `L1.12.JENIS` |
| Suku bunga tahunan | kredit investasi | 0,12 (semua) | `L1.12.BUNGA_PCT` |
| Suku bunga tahunan | rekening koran | 0,15 (semua) | `L1.12.BUNGA_PCT` |
| Tarif PPN | - | 0,11 (semua) | `L1.13.TARIF_PPN` |
| Tarif PPh badan | - | 0,22 (semua) | `L1.13.TARIF_PPH` |
| Pendapatan bunga | - | 300.000 / 300.000 / 300.000 | `L1.15.PDPT_BUNGA` |
| Pendapatan (beban) lain-lain lainnya | - | 0 / 1.000.000 / 0 | `L1.15.LAIN_LAIN` |
| Karyawan bulanan yang diisi langsung | LANGSUNG | 24 (semua) | `L1.9.HC_DASAR` |
| Karyawan bulanan yang diisi langsung | TIDAK_LANGSUNG | 5 (semua) | `L1.9.HC_DASAR` |
| Karyawan bulanan yang diisi langsung | STAF_PABRIK | 6 (semua) | `L1.9.HC_DASAR` |
| Karyawan bulanan yang diisi langsung | JUAL | 28 (semua) | `L1.9.HC_DASAR` |
| Karyawan bulanan yang diisi langsung | UMUM | 16 (semua) | `L1.9.HC_DASAR` |
| Kurs Rp per USD | - | 16.000 / 16.250 / 16.150 | `L1.1.KURS` |
| Pembayaran capex | rak gudang tambahan | 400.000.000 / 300.000.000 / 0 | `L1.11.CAPEX` |
| Pembayaran sewa | kantor cabang penjualan | 0 / 25.000.000 / 25.000.000 | `L1.12.BAYAR_SEWA` |
| Angsuran pokok | kredit investasi | 25.000.000 / 25.000.000 / 25.000.000 | `L1.12.ANGSURAN` |
| Plafon fasilitas | rekening koran | 15.000.000.000 (semua) | `L1.12.PLAFON` |
| Sewa kantor jangka pendek, dasar harga awal | keuangan dan umum | 45.000.000 (semua) | `L1.10.SEWA_KANTOR_DASAR` |
| Jasa profesional, dasar harga awal | keuangan dan umum | 30.000.000 (semua) | `L1.10.PROFESIONAL_DASAR` |
| Langganan perangkat lunak dan TI, dasar harga awal | keuangan dan umum | 25.000.000 (semua) | `L1.10.TI_DASAR` |
| Angsuran PPh 25 | - | 150.000.000 / 150.000.000 / 150.000.000 | `L1.13.PPH25` |
| Koreksi fiskal | - | 8.000.000 / 8.000.000 / 8.000.000 | `L1.13.KOREKSI` |
| Aset (liabilitas) pajak tangguhan neto | - | 40.000.000 / 45.000.000 / 42.000.000 | `L1.13.PAJAK_TANGGUHAN_SALDO` |
| Dividen dibayar | - | 0 / 0 / 1.000.000.000 | `L1.13.DIVIDEN` |
| Promosi dan iklan, dasar harga awal | - | 150.000.000 (semua) | `L1.8.PROMOSI_DASAR` |
| Biaya pajang dan listing | reseller | 40.000.000 / 40.000.000 / 40.000.000 | `L1.8.LISTING` |
| Hari utang pemasok bahan | - | 30 (semua) | `L1.14.DPO_BAHAN` |
| Saldo kas minimum | - | 3.000.000.000 (semua) | `L1.12.KAS_MIN` |
| Porsi pembelian dengan PPN dapat dikreditkan | - | 0,95 (semua) | `L1.13.PORSI_PPN_MASUKAN` |
| Hari piutang | reseller | 30 (semua) | `L1.14.DSO` |
| Hari piutang | proyek special bid | 50 (semua) | `L1.14.DSO` |
| Hari piutang | system integrator | 40 (semua) | `L1.14.DSO` |
| Tingkat kerugian kredit | reseller | 0,004 (semua) | `L1.14.CKPN_PCT` |
| Tingkat kerugian kredit | proyek special bid | 0,002 (semua) | `L1.14.CKPN_PCT` |
| Tingkat kerugian kredit | system integrator | 0,003 (semua) | `L1.14.CKPN_PCT` |
| Uang muka pelanggan | proyek special bid | 500.000.000 / 600.000.000 / 400.000.000 | `L1.14.UM_PELANGGAN` |
| Uang muka pemasok | - | 50.000.000 / 60.000.000 / 40.000.000 | `L1.14.UM_PEMASOK` |
| Porsi penjualan kena PPN | reseller | 1 (semua) | `L1.13.PORSI_KENA_PPN` |
| Porsi penjualan kena PPN | proyek special bid | 1 (semua) | `L1.13.PORSI_KENA_PPN` |
| Porsi penjualan kena PPN | system integrator | 1 (semua) | `L1.13.PORSI_KENA_PPN` |

### Saldo pembuka 31 Des 2026
| Akun | Nilai (debit positif, kredit negatif) |
|---|---|
| KAS | 6.000.000.000 |
| PIUTANG | 36.500.000.000 |
| CKPN | -105.000.000 |
| PERS_DAGANG | 51.199.000.000 |
| PENYISIHAN_PERS | -1.006.137.500 |
| PIUTANG_PRINSIPAL | 1.320.000.000 |
| UM_PRINSIPAL | 1.000.000.000 |
| UTANG_PEMBIAYAAN | -22.649.100.000 |
| UTANG_USAHA | -28.000.000.000 |
| UM_JUAL | -450.000.000 |
| MODAL | -20.000.000.000 |
| UTANG_GAJI | -110.300.000 |
| UTANG_BPJS | -19.650.000 |
| UTANG_THR | -490.125.000 |
| ASET_TETAP | 996.000.000 |
| AKUM | -474.000.000 |
| UTANG_BANK | -1.500.000.000 |
| PREPAID | 30.000.000 |
| AKRUAL | -150.000.000 |
| PROVISI | -20.000.000 |
| UTANG_LAIN | -600.000.000 |
| UM_BELI | 10.000.000 |
| LIAB_IMBALAN | -400.000.000 |
| UTANG_PPN | -1.800.000.000 |
| ASET_PAJAK_TANGGUHAN | 10.000.000 |
| SALDO_LABA | -19.290.687.500 |
| **Jumlah** | 0 |

| Produk | Stok unit | Saldo Rp | Penyisihan |
|---|---|---|---|
| laptop dan desktop | 2.550 | 21.802.500.000 | 261.630.000 |
| server dan penyimpanan | 140 | 15.946.000.000 | 318.920.000 |
| komponen | 13.500 | 8.005.500.000 | 360.247.500 |
| perangkat jaringan | 2.200 | 5.445.000.000 | 65.340.000 |

Aset pembuka 95.479.862.500 = liabilitas 56.189.175.000 + ekuitas 39.290.687.500. Aset modal kerja pembuka 88.947.862.500; liabilitas modal kerja pembuka 54.689.175.000.

## 3. Hitungan Januari 2027 (31 hari, hari kerja 26, indeks inflasi 1,004, indeks upah 1,05, kurs 16.000)

### 3.1 Penjualan (K-10 sampai K-14)
| Produk | Kanal | Volume = dipesan × pemenuhan stok × (1 − ditahan) | Pendapatan kotor | Potongan | Promo (dari kotor − potongan) | Retur (dari kotor − potongan − promo) | Pendapatan neto | Unit retur |
|---|---|---|---|---|---|---|---|---|
| laptop dan desktop | reseller | 950 × 0,97 × (1 − 0,03) = **893,8550** | × 9.600.000 = **8.581.008.000,00** | × 0,03 = 257.430.240,00 | × 0,005 = 41.617.888,80 | × 0,01 = 82.819.598,71 | **8.199.140.272,49** | 8,9385 |
| laptop dan desktop | proyek special bid | 350 × 0,97 × (1 − 0,01) = **336,1050** | × 9.200.000 = **3.092.166.000,00** | × 0,01 = 30.921.660,00 | × 0 = 0,00 | × 0,005 = 15.306.221,70 | **3.045.938.118,30** | 1,6805 |
| laptop dan desktop | system integrator | 250 × 0,97 × (1 − 0,02) = **237,6500** | × 9.500.000 = **2.257.675.000,00** | × 0,04 = 90.307.000,00 | × 0 = 0,00 | × 0,008 = 17.338.944,00 | **2.150.029.056,00** | 1,9012 |
| server dan penyimpanan | reseller | 15 × 0,95 × (1 − 0,03) = **13,8225** | × 126.000.000 = **1.741.635.000,00** | × 0,02 = 34.832.700,00 | × 0 = 0,00 | × 0,004 = 6.827.209,20 | **1.699.975.090,80** | 0,0553 |
| server dan penyimpanan | proyek special bid | 25 × 0,95 × (1 − 0,01) = **23,5125** | × 122.000.000 = **2.868.525.000,00** | × 0,01 = 28.685.250,00 | × 0 = 0,00 | × 0,002 = 5.679.679,50 | **2.834.160.070,50** | 0,0470 |
| server dan penyimpanan | system integrator | 22 × 0,95 × (1 − 0,02) = **20,4820** | × 124.000.000 = **2.539.768.000,00** | × 0,03 = 76.193.040,00 | × 0 = 0,00 | × 0,003 = 7.390.724,88 | **2.456.184.235,12** | 0,0614 |
| komponen | reseller | 6.200 × 0,98 × (1 − 0,03) = **5.893,7200** | × 660.000 = **3.889.855.200,00** | × 0,02 = 77.797.104,00 | × 0 = 0,00 | × 0,015 = 57.180.871,44 | **3.754.877.224,56** | 88,4058 |
| komponen | proyek special bid | tidak dijual | 0 | 0 | 0 | 0 | 0 | 0 |
| komponen | system integrator | 1.800 × 0,98 × (1 − 0,02) = **1.728,7200** | × 650.000 = **1.123.668.000,00** | × 0,03 = 33.710.040,00 | × 0 = 0,00 | × 0,01 = 10.899.579,60 | **1.079.058.380,40** | 17,2872 |
| perangkat jaringan | reseller | 700 × 0,96 × (1 − 0,03) = **651,8400** | × 2.750.000 = **1.792.560.000,00** | × 0,03 = 53.776.800,00 | × 0 = 0,00 | × 0,01 = 17.387.832,00 | **1.721.395.368,00** | 6,5184 |
| perangkat jaringan | proyek special bid | 200 × 0,96 × (1 − 0,01) = **190,0800** | × 2.650.000 = **503.712.000,00** | × 0,01 = 5.037.120,00 | × 0 = 0,00 | × 0,005 = 2.493.374,40 | **496.181.505,60** | 0,9504 |
| perangkat jaringan | system integrator | 320 × 0,96 × (1 − 0,02) = **301,0560** | × 2.700.000 = **812.851.200,00** | × 0,03 = 24.385.536,00 | × 0 = 0,00 | × 0,008 = 6.307.725,31 | **782.157.938,69** | 2,4084 |

- Unit terjual per produk: laptop dan desktop **1.467,6100** (retur 12,5203); server dan penyimpanan **57,8170** (retur 0,1638); komponen **7.622,4400** (retur 105,6930); perangkat jaringan **1.142,9760** (retur 9,8772).
- Pendapatan neto per kanal: reseller **15.375.387.955,85**; proyek special bid **6.376.279.694,40**; system integrator **6.467.429.610,21**. Pendapatan bersih (K-16) = **28.219.097.260,46**.

### 3.2 Pengiriman, biaya saluran, garansi, jam awak (K-15 sampai K-15c)
| Kanal | Titik antar | Trip dari titik antar | Trip dari muatan | Trip (terbesar) | Km | BBM | Perawatan | Tol | Jasa angkut | Biaya pengiriman |
|---|---|---|---|---|---|---|---|---|---|---|
| reseller | 7.453,2375 ÷ 20 = 372,6619 | × 0,7 ÷ 8 = 32,6079 | 7.453,2375 × 0,7 ÷ 300 = 17,3909 | **32,6079** | × 80 = 2.608,6331 | × 0,12 × 10.000 × 1,004 = 3.142.881,19 | km × 850 × 1,004 = 2.226.207,51 | trip × 75.000 = 2.445.593,55 | unit × 0,3 × 25.000 = 55.899.281,25 | **63.713.963,50** |
| proyek special bid | 549,6975 ÷ 30 = 18,3233 | × 1 ÷ 2 = 9,1616 | 549,6975 × 1 ÷ 200 = 2,7485 | **9,1616** | × 60 = 549,6975 | × 0,13 × 10.000 × 1,004 = 717.465,18 | km × 900 × 1,004 = 496.706,66 | trip × 50.000 = 458.081,25 | unit × 0 × 0 = 0,00 | **1.672.253,09** |
| system integrator | 2.287,9080 ÷ 15 = 152,5272 | × 0,8 ÷ 5 = 24,4044 | 2.287,9080 × 0,8 ÷ 150 = 12,2022 | **24,4044** | × 70 = 1.708,3046 | × 0,12 × 10.000 × 1,004 = 2.058.165,43 | km × 850 × 1,004 = 1.457.867,18 | trip × 60.000 = 1.464.261,12 | unit × 0,2 × 30.000 = 13.727.448,00 | **18.707.741,73** |

- Biaya saluran: reseller 15.375.387.955,85 × 0,003 = **46.126.163,87**; proyek special bid 6.376.279.694,40 × 0,005 = **31.881.398,47**; system integrator 6.467.429.610,21 × 0,004 = **25.869.718,44**.
- Garansi: laptop dan desktop 13.395.107.446,79 × 0,002 = **26.790.214,89**; server dan penyimpanan 6.990.319.396,42 × 0,003 = **20.970.958,19**; komponen 4.833.935.604,96 × 0,001 = **4.833.935,60**; perangkat jaringan 2.999.734.812,29 × 0,002 = **5.999.469,62**.
- Jam awak per unit = (32,6079 × 8 + 9,1616 × 6 + 24,4044 × 7) ÷ 10.290,8430 unit ditangani `muat dan kirim` = **0,04729093** (K-15b; unit terkirim 10.290,8430).
- Beban penjualan engine = pengiriman 84.093.958,32 + saluran 103.877.280,78 + garansi 58.594.578,31 + khusus 0 = **246.565.817,41**.

### 3.3 Rencana pembelian dan stok unit (K-24, K-25)
- **laptop dan desktop**: stok lalu 2.550,0000; susut × 0,0005 = 1,2750; dihapus × 0 = 0,0000; retur layak 12,5203 × 0,5 = 6,2601, rusak 6,2601. Hari = 30 + 14 + (10 + 0) = 54; target = 1.486,1370 × 54 ÷ 31 = **2.588,7548**. Kebutuhan layak = 1.467,6100 − 6,2601 + 0,0000 + 1,2750 + 2.588,7548 − 2.550,0000 = 1.501,3796; dibeli = ÷ 0,997 = **1.505,8973** (diklaim saat terima 4,5177). Stok akhir **2.588,7548**.
- **server dan penyimpanan**: stok lalu 140,0000; susut × 0,0002 = 0,0280; dihapus × 0 = 0,0000; retur layak 0,1638 × 0,6 = 0,0983, rusak 0,0655. Hari = 45 + 14 + (14 + 0) = 73; target = 58,7290 × 73 ÷ 31 = **138,2973**. Kebutuhan layak = 57,8170 − 0,0983 + 0,0000 + 0,0280 + 138,2973 − 140,0000 = 56,0441; dibeli = ÷ 0,9985 = **56,1283** (diklaim saat terima 0,0842). Stok akhir **138,2973**.
- **komponen**: stok lalu 13.500,0000; susut × 0,002 = 27,0000; dihapus × 0,001 = 13,5000; retur layak 105,6930 × 0,4 = 42,2772, rusak 63,4158. Hari = 30 + 14 + (10 + 0) = 54; target = 7.860,5800 × 54 ÷ 31 = **13.692,6232**. Kebutuhan layak = 7.622,4400 − 42,2772 + 13,5000 + 27,0000 + 13.692,6232 − 13.500,0000 = 7.813,2860; dibeli = ÷ 0,995 = **7.852,5488** (diklaim saat terima 39,2627). Stok akhir **13.692,6232**.
- **perangkat jaringan**: stok lalu 2.200,0000; susut × 0,001 = 2,2000; dihapus × 0 = 0,0000; retur layak 9,8772 × 0,5 = 4,9386, rusak 4,9386. Hari = 35 + 14 + (10 + 0) = 59; target = 1.180,5120 × 59 ÷ 31 = **2.246,7809**. Kebutuhan layak = 1.142,9760 − 4,9386 + 0,0000 + 2,2000 + 2.246,7809 − 2.200,0000 = 1.187,0183; dibeli = ÷ 0,997 = **1.190,5900** (diklaim saat terima 3,5718). Stok akhir **2.246,7809**.

### 3.4 Target sell-in dan persen rabat (K-27)
- **prinsipal perangkat**: (1.505,8973 × 1 + 56,1283 × 1 + 7.852,5488 × 0,6 + 1.190,5900 × 0) ÷ 6.000 = **1,045592**; persen rabat = × 0,02 = **0,02091185**.
- **prinsipal jaringan**: (1.505,8973 × 0 + 56,1283 × 0 + 7.852,5488 × 0,4 + 1.190,5900 × 1) ÷ 4.200 = **1,031336**; persen rabat = × 0,025 = **0,02578339**.

### 3.5 Harga perolehan dan rata-rata tertimbang (K-26 sampai K-28b)
- **laptop dan desktop**: harga perolehan = 520 × 16.000 × (1 + 0,02) + 60.000 = **8.546.400,00**; nilai pembelian = × 1.505,8973 = **12.870.000.929,83**; rabat = × 0,02091185 = 269.135.522,46; klaim saat terima = 38.610.002,79; kompensasi = 2.550,0000 × 0 = 0,00. Biaya rata-rata = (21.802.500.000,00 + 12.870.000.929,83 − 38.610.002,79 − 269.135.522,46 − 0,00) ÷ (2.550,0000 + 1.501,3796) = **8.482.235,309013**. Beban pokok = (1.467,6100 − 12,5203) × rata-rata = **12.342.413.443,18**; rusak dari retur 53.099.959,34; susut 10.814.850,02; penghapusan 0,00. Saldo akhir **21.958.427.152,04**. Penyisihan = × 0,08 × 0,15 = **263.501.125,82** (lalu 261.630.000,00). Insentif = 1.467,6100 × MDF 40.000 + unit special bid 336,1050 × backend 60.000 = **78.870.700,00** (rata-rata 53.740,9121 per unit); klaim barang rusak = × 0,9 = 47.789.963,41.
- **server dan penyimpanan**: harga perolehan = 7.000 × 16.000 × (1 + 0,01) + 800.000 = **113.920.000,00**; nilai pembelian = × 56,1283 = **6.394.131.193,31**; rabat = × 0,02091185 = 133.713.109,17; klaim saat terima = 9.591.196,79; kompensasi = 140,0000 × 0 = 0,00. Biaya rata-rata = (15.946.000.000,00 + 6.394.131.193,31 − 9.591.196,79 − 133.713.109,17 − 0,00) ÷ (140,0000 + 56,0441) = **113.223.661,100426**. Beban pokok = (57,8170 − 0,1638) × rata-rata = **6.527.710.793,88**; rusak dari retur 7.416.647,99; susut 3.170.262,51; penghapusan 0,00. Saldo akhir **15.658.529.182,97**. Penyisihan = × 0,1 × 0,2 = **313.170.583,66** (lalu 318.920.000,00). Insentif = 57,8170 × MDF 500.000 + unit special bid 23,5125 × backend 1.500.000 = **64.177.250,00** (rata-rata 1.110.006,5725 per unit); klaim barang rusak = × 1 = 7.416.647,99.
- **komponen**: harga perolehan = 35 × 16.000 × (1 + 0,05) + 5.000 = **593.000,00**; nilai pembelian = × 7.852,5488 = **4.656.561.420,41**; rabat = × 0,02286047 = 106.451.163,03; klaim saat terima = 23.282.807,10; kompensasi = 13.500,0000 × 0 = 0,00. Biaya rata-rata = (8.005.500.000,00 + 4.656.561.420,41 − 23.282.807,10 − 106.451.163,03 − 0,00) ÷ (13.500,0000 + 7.813,2860) = **588.005,408227**. Beban pokok = (7.622,4400 − 105,6930) × rata-rata = **4.419.887.888,28**; rusak dari retur 37.288.833,37; susut 15.876.146,02; penghapusan 7.938.073,01. Saldo akhir **8.051.336.509,59**. Penyisihan = × 0,15 × 0,3 = **362.310.142,93** (lalu 360.247.500,00). Insentif = 7.622,4400 × MDF 3.000 + unit special bid 0,0000 × backend 0 = **22.867.320,00** (rata-rata 3.000,0000 per unit); klaim barang rusak = × 0,8 = 29.831.066,69.
- **perangkat jaringan**: harga perolehan = 150 × 16.000 × (1 + 0,025) + 15.000 = **2.475.000,00**; nilai pembelian = × 1.190,5900 = **2.946.710.372,20**; rabat = × 0,02578339 = 75.976.183,40; klaim saat terima = 8.840.131,12; kompensasi = 2.200,0000 × 0 = 0,00. Biaya rata-rata = (5.445.000.000,00 + 2.946.710.372,20 − 8.840.131,12 − 75.976.183,40 − 0,00) ÷ (2.200,0000 + 1.187,0183) = **2.452.568,416485**. Beban pokok = (1.142,9760 − 9,8772) × rata-rata = **2.779.002.211,91**; rusak dari retur 12.112.313,24; susut 5.395.650,52; penghapusan 0,00. Saldo akhir **5.510.383.882,01**. Penyisihan = × 0,08 × 0,15 = **66.124.606,58** (lalu 65.340.000,00). Insentif = 1.142,9760 × MDF 15.000 + unit special bid 190,0800 × backend 20.000 = **20.946.240,00** (rata-rata 18.326,0541 per unit); klaim barang rusak = × 0,9 = 10.901.081,92.
- Beban penurunan nilai = 1.005.106.459,00 − 1.006.137.500,00 = **-1.031.041,00**.

### 3.6 Piutang prinsipal dan pembiayaan persediaan (K-28c, K-28d)
- **prinsipal perangkat**: bagian klaim, insentif, dan kompensasi 292.044.477,25 + rabat 22.058.068.975,38 × 0,02091185 = 461.275.018,59; terhitung **753.319.495,84**; ditolak × 0,02 = 15.066.389,92; piutang = sisanya × 45 ÷ 31 = **1.071.657.734,40** (lalu 900.000.000,00); uang muka 0.
- **prinsipal jaringan**: bagian klaim, insentif, dan kompensasi 71.079.930,55 + rabat 4.809.334.940,36 × 0,02578339 = 124.000.959,47; terhitung **195.080.890,03**; ditolak × 0,04 = 7.803.235,60; piutang = sisanya × 60 ÷ 31 = **362.472.879,54** (lalu 420.000.000,00); uang muka 1.000.000.000.
- Pembiayaan = 21.958.427.152,04 × 0,6 + 15.658.529.182,97 × 0,6 + 8.051.336.509,59 × 0 + 5.510.383.882,01 × 0 = **22.570.173.801,00**; bunga = 22.649.100.000,00 × 0,09 ÷ 12 = **169.868.250,00**.

### 3.7 Kapasitas (K-20 sampai K-23, K-31)
| Unit ditangani | terima | simpan | ambil dan kemas | muat dan kirim | retur |
|---|---|---|---|---|---|
| laptop dan desktop | 1.505,8973 | 1.512,1575 | 1.467,6100 | 1.467,6100 | 12,5203 |
| server dan penyimpanan | 56,1283 | 56,2101 | 57,8170 | 57,8170 | 0,1638 |
| komponen | 7.852,5488 | 7.905,3953 | 7.622,4400 | 7.622,4400 | 105,6930 |
| perangkat jaringan | 1.190,5900 | 1.195,5287 | 1.142,9760 | 1.142,9760 | 9,8772 |
| Jumlah | 10.605,1644 | 10.669,2915 | 10.290,8430 | 10.290,8430 | 128,2543 |

| Aktivitas | Jam tersedia | Kapasitas unit | Jam orang tersedia | Jam alat | Jam orang | Rasio jam alat | Rasio unit | Rasio jam orang | Utilisasi |
|---|---|---|---|---|---|---|---|---|---|
| terima | 197,60 | 11.856,00 | 624,00 | 32,0961 | 142,6946 | 0,162430 | 0,894498 | 0,228677 | **0,894498** |
| simpan | 208,00 | 16.640,00 | 416,00 | 16,7150 | 42,5310 | 0,080361 | 0,641183 | 0,102238 | **0,641183** |
| ambil dan kemas | 197,60 | 11.856,00 | 832,00 | 31,5092 | 228,0476 | 0,159459 | 0,867986 | 0,274096 | **0,867986** |
| muat dan kirim | 197,60 | 12.844,00 | 832,00 | 26,2746 | 486,6635 | 0,132969 | 0,801218 | 0,584932 | **0,801218** |
| retur | 208,00 | 1.248,00 | 208,00 | 0,0000 | 10,7680 | 0,000000 | 0,102768 | 0,051769 | **0,102768** |

Utilisasi penentu 0,894498; ruang 196,6644 ÷ 300 = 0,655548; faktor serap = min(1; 0,894498 ÷ 0,85) = **1,000000**. Jam alat per produk: laptop dan desktop 49,0367; server dan penyimpanan 18,8304; komponen 27,0501; perangkat jaringan 11,6777. Jam orang per produk: laptop dan desktop 206,8397; server dan penyimpanan 54,3479; komponen 535,8574; perangkat jaringan 113,6598.

### 3.8 SDM (K-50 sampai K-58)
| Kelompok | Orang | Dasar upah | Gaji | Harian dan borongan | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR | Utang bonus |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 24 | 4.725.000 | 124.740.000,00 | 10.081.324,66 | 9.450.000,00 | 9.450.000,00 | 11.612.160,00 | 165.333.484,66 | 21.745.374,95 | 3.745.858,06 | 90.450.000,00 | 9.450.000,00 |
| TIDAK_LANGSUNG | 5 | 4.725.000 | 24.806.250,00 | 0,00 | 1.968.750,00 | 1.968.750,00 | 2.419.200,00 | 31.162.950,00 | 4.001.008,06 | 780.387,10 | 18.843.750,00 | 1.968.750,00 |
| STAF_PABRIK | 6 | 8.400.000 | 50.400.000,00 | 0,00 | 4.200.000,00 | 4.200.000,00 | 5.160.960,00 | 63.960.960,00 | 8.129.032,26 | 1.664.825,81 | 40.200.000,00 | 4.200.000,00 |
| JUAL | 28 | 5.250.000 | 147.000.000,00 | 0,00 | 12.250.000,00 | 12.250.000,00 | 15.052.800,00 | 186.552.800,00 | 23.709.677,42 | 4.855.741,94 | 248.500.000,00 | 12.250.000,00 |
| UMUM | 16 | 10.500.000 | 168.000.000,00 | 0,00 | 14.000.000,00 | 14.000.000,00 | 17.043.200,00 | 213.043.200,00 | 27.096.774,19 | 5.497.806,45 | 134.000.000,00 | 14.000.000,00 |

- Upah harian = (228,0476 + 10,7680) × 18.000 × 1,05 = 4.513.613,35; borongan = 10.605,1644 × 500 × 1,05 = 5.567.711,31. THR dibayar 0,00.

### 3.9 Aset tetap, sewa, biaya dibayar di muka (K-60 sampai K-65)
| Aset | Tujuan | Belanja modal | Dipindah dari AdP | Penyusutan | Laba pelepasan | Harga akhir | Akumulasi akhir | AdP akhir |
|---|---|---|---|---|---|---|---|---|
| rak dan alat angkut gudang | PABRIK | 0,00 | 0,00 | 6.000.000,00 | 0,00 | 720.000.000,00 | 366.000.000,00 | 0,00 |
| rak gudang tambahan | PABRIK | 400.000.000,00 | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 | 400.000.000,00 |
| kendaraan operasional lama | JUAL | 0,00 | 0,00 | 2.000.000,00 | 0,00 | 240.000.000,00 | 98.000.000,00 | 0,00 |
| peralatan kantor | UMUM | 0,00 | 0,00 | 1.000.000,00 | 0,00 | 36.000.000,00 | 19.000.000,00 | 0,00 |

- Sewa: liabilitas 0,00 + nilai kini 0,00 + bunga 0,00 − bayar 0,00 = **0,00**; penyusutan hak guna 0,00; aset hak guna **0,00**.
- Biaya dibayar di muka: 30.000.000,00 + 12.000.000,00 − 3.500.000,00 = **38.500.000,00**.

### 3.10 Pool, alokasi, upah layan (K-29 sampai K-34)
| Pool | Bagian dasar | Mengikuti kegiatan | Variabel | Tetap | Tetap terserap | Menganggur | Basis | Alokasi laptop dan desktop | Alokasi server dan penyimpanan | Alokasi komponen | Alokasi perangkat jaringan |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 31.162.950,00 | 0,00 | 6.232.590,00 | 24.930.360,00 | 24.930.360,00 | 0,00 | jam orang | 7.077.745,08 | 1.859.702,05 | 18.336.236,31 | 3.889.266,55 |
| staf gudang dan toko | 63.960.960,00 | 0,00 | 0,00 | 63.960.960,00 | 63.960.960,00 | 0,00 | jam orang | 14.526.845,83 | 3.816.979,08 | 37.634.539,65 | 7.982.595,44 |
| penyusutan | 6.000.000,00 | 0,00 | 0,00 | 6.000.000,00 | 6.000.000,00 | 0,00 | jam alat | 2.760.172,00 | 1.059.922,05 | 1.522.593,07 | 657.312,88 |
| listrik | 60.240.000,00 | 2.140.426,94 | 18.072.000,00 | 42.168.000,00 | 42.168.000,00 | 0,00 | jam alat | 27.712.126,85 | 10.641.617,42 | 15.286.834,42 | 6.599.421,32 |
| air dan utilitas | 8.032.000,00 | 321.064,04 | 4.016.000,00 | 4.016.000,00 | 4.016.000,00 | 0,00 | jam alat | 3.694.950,25 | 1.418.882,32 | 2.038.244,59 | 879.922,84 |
| pemeliharaan alat | 20.080.000,00 | 1.605.320,21 | 8.032.000,00 | 12.048.000,00 | 12.048.000,00 | 0,00 | jam alat | 9.237.375,62 | 3.547.205,81 | 5.095.611,47 | 2.199.807,11 |
| pemeliharaan bangunan | 15.060.000,00 | 0,00 | 0,00 | 15.060.000,00 | 15.060.000,00 | 0,00 | luas | 7.530.000,00 | 3.765.000,00 | 2.259.000,00 | 1.506.000,00 |
| keamanan dan kebersihan | 30.120.000,00 | 0,00 | 0,00 | 30.120.000,00 | 30.120.000,00 | 0,00 | luas | 15.060.000,00 | 7.530.000,00 | 4.518.000,00 | 3.012.000,00 |
| mutu dan opname | 10.040.000,00 | 0,00 | 0,00 | 10.040.000,00 | 10.040.000,00 | 0,00 | unit terjual | 1.431.836,48 | 56.407,69 | 7.436.640,28 | 1.115.115,55 |
| asuransi persediaan | 45.180.000,00 | 0,00 | 0,00 | 45.180.000,00 | 45.180.000,00 | 0,00 | luas | 22.590.000,00 | 11.295.000,00 | 6.777.000,00 | 4.518.000,00 |

- **laptop dan desktop**: biaya gudang = 111.621.052,09 + 1.870.849,73 = **113.491.901,82**; upah layan = 165.333.484,66 × 206,8397 ÷ 910,7047 = **37.550.625,29**; jumlah **151.042.527,11**.
- **server dan penyimpanan**: biaya gudang = 44.990.716,43 + 718.417,15 = **45.709.133,57**; upah layan = 165.333.484,66 × 54,3479 ÷ 910,7047 = **9.866.556,92**; jumlah **55.575.690,49**.
- **komponen**: biaya gudang = 100.904.699,79 + 1.032.016,42 = **101.936.716,21**; upah layan = 165.333.484,66 × 535,8574 ÷ 910,7047 = **97.281.991,77**; jumlah **199.218.707,98**.
- **perangkat jaringan**: biaya gudang = 32.359.441,69 + 445.527,90 = **32.804.969,58**; upah layan = 165.333.484,66 × 113,6598 ÷ 910,7047 = **20.634.310,69**; jumlah **53.439.280,27**.
- Beban kapasitas menganggur = **0,00**.

### 3.11 Laba rugi (K-37, K-44, K-45, K-100, K-83)
- **Beban pokok** = 26.069.014.337,25 + layan 459.276.205,86 + menganggur 0,00 + rusak 109.917.753,94 + susut 35.256.909,07 + penghapusan 7.938.073,01 + penurunan nilai -1.031.041,00 + klaim ditolak 22.869.625,52 − insentif 186.861.510,00 − klaim rusak 95.938.760,01 = **26.420.441.593,63**. Laba kotor **1.798.655.666,83**.
- **Beban penjualan** = promosi 150.600.000,00 + listing 40.000.000,00 + SDM JUAL 186.552.800,00 + penyusutan JUAL 2.000.000,00 + kerugian piutang 11.684.849,87 + engine 246.565.817,41 = **637.403.467,28**.
- **Beban umum** = tunai 103.914.000,00 + SDM UMUM 213.043.200,00 + penyusutan 1.000.000,00 + imbalan kerja 4.000.000,00 + amortisasi 3.500.000,00 = **325.457.200,00**.
- **Lain-lain** = 0,00 + 0,00 − provisi 2.000.000,00 = **-2.000.000,00**. **Laba usaha = 833.794.999,55**; penyusutan 9.000.000,00; EBITDA 842.794.999,55.
- **Beban keuangan** = kredit investasi 15.000.000,00 + rekening koran 0,00 + sewa 0,00 + pembiayaan persediaan 169.868.250,00 − pendapatan bunga 300.000,00 = **184.568.250,00**. Laba sebelum pajak **649.226.749,55**.
- **Pajak**: penghasilan kena pajak kumulatif 657.226.749,55; PPh berjalan 144.589.884,90; beban kini **144.589.884,90**; tangguhan 10.000.000,00 − 40.000.000,00 = -30.000.000,00. **Laba bersih = 534.636.864,65**; OCI 0,00.

### 3.12 PPN, modal kerja, neraca (K-80 sampai K-102)
- PPN keluaran = 28.219.097.260,46 × 0,11 = **3.104.100.698,65**. Dasar non-bahan = umum 103.914.000,00 + pool tunai 192.818.811,19 + promosi 150.600.000,00 + listing 40.000.000,00 + engine 246.565.817,41 = **733.898.628,61**. PPN masukan = (26.867.403.915,74 + 733.898.628,61 + 400.000.000,00) × 0,11 × 0,95 = **2.926.136.115,88**. Saldo = 1.800.000.000,00 + keluaran − masukan − setoran 1.800.000.000,00 = **177.964.582,77**.
- Utang PPh = 0,00 + 144.589.884,90 − 150.000.000,00 = **-5.410.115,10**.
- Piutang: reseller 15.375.387.955,85 × 1,11 × 30 ÷ 31 = **16.516.142.546,12**, cadangan 66.064.570,18; proyek special bid 6.376.279.694,40 × 1,11 × 50 ÷ 31 = **11.415.597.517,39**, cadangan 22.831.195,03; system integrator 6.467.429.610,21 × 1,11 × 40 ÷ 31 = **9.263.028.215,91**, cadangan 27.789.084,65.
- Utang usaha = 26.867.403.915,74 × 1,1045 × 30 ÷ 31 = **28.717.788.024,13**; utang lain-lain = dasar non-bahan × 1,1045 × 20 ÷ 31 = **522.961.958,25**; akrual = (umum + pool tunai) × 5 ÷ 31 = **47.860.130,84**.
- Aset modal kerja = piutang 37.194.768.279,42 − cadangan 116.684.849,87 + persediaan (51.178.676.726,61 − 1.005.106.459,00) + piutang prinsipal 1.434.130.613,94 + uang muka prinsipal 1.000.000.000,00 + uang muka pemasok 50.000.000,00 + dibayar di muka 38.500.000,00 = **89.774.284.311,11**.
- Liabilitas modal kerja = utang usaha + lain-lain + uang muka pelanggan 500.000.000,00 + akrual + THR 531.993.750,00 + gaji 84.681.866,88 + BPJS 16.544.619,35 + bonus 41.868.750,00 + imbalan kerja 404.000.000,00 + PPh + PPN + provisi 22.000.000,00 + pembiayaan 22.570.173.801,00 = **53.632.427.368,13**.
- **Aset** = kas 4.205.467.421,66 + modal kerja + aset tetap (996.000.000,00 − 483.000.000,00) + AdP 400.000.000,00 + hak guna 0,00 + pajak tangguhan 40.000.000,00 = **94.932.751.732,77**. **Liabilitas** = modal kerja + pinjaman 1.475.000.000,00 + rekening koran 0,00 + sewa 0,00 = **55.107.427.368,13**. **Ekuitas** = 20.000.000.000,00 + 19.825.324.364,65 + 0,00 = **39.825.324.364,65**.

### 3.13 Arus kas (K-103, K-71)
- **Operasi** = 534.636.864,65 + penyusutan 9.000.000,00 + pajak tangguhan -30.000.000,00 − laba pelepasan 0,00 − (89.774.284.311,11 − 88.947.862.500,00) + (53.632.427.368,13 − 54.689.175.000,00) − pengukuran kembali 0,00 = **-1.369.532.578,34**.
- **Investasi** = 0,00 − 400.000.000,00 = **-400.000.000,00**. **Pendanaan sebelum revolver** = − angsuran 25.000.000,00 − pokok sewa 0,00 − dividen 0,00 = **-25.000.000,00**.
- Kas sebelum revolver 4.205.467.421,66 lawan kas minimum 3.000.000.000: revolver 0,00. Pendanaan **-25.000.000,00**. **Kas akhir** = 6.000.000.000,00 + -1.794.532.578,34 = **4.205.467.421,66**.

## 4. Hitungan Februari 2027 (28 hari, hari kerja 24, indeks inflasi 1,010024, indeks upah 1,05, kurs 16.250)

### 4.1 Penjualan (K-10 sampai K-14)
| Produk | Kanal | Volume = dipesan × pemenuhan stok × (1 − ditahan) | Pendapatan kotor | Potongan | Promo (dari kotor − potongan) | Retur (dari kotor − potongan − promo) | Pendapatan neto | Unit retur |
|---|---|---|---|---|---|---|---|---|
| laptop dan desktop | reseller | 980 × 0,97 × (1 − 0,03) = **922,0820** | × 9.300.000 = **8.575.362.600,00** | × 0,03 = 257.260.878,00 | × 0,005 = 41.590.508,61 | × 0,01 = 82.765.112,13 | **8.193.746.101,26** | 9,2208 |
| laptop dan desktop | proyek special bid | 330 × 0,97 × (1 − 0,01) = **316,8990** | × 8.900.000 = **2.820.401.100,00** | × 0,01 = 28.204.011,00 | × 0 = 0,00 | × 0,005 = 13.960.985,45 | **2.778.236.103,55** | 1,5845 |
| laptop dan desktop | system integrator | 260 × 0,97 × (1 − 0,02) = **247,1560** | × 9.200.000 = **2.273.835.200,00** | × 0,04 = 90.953.408,00 | × 0 = 0,00 | × 0,008 = 17.463.054,34 | **2.165.418.737,66** | 1,9772 |
| server dan penyimpanan | reseller | 16 × 0,95 × (1 − 0,03) = **14,7440** | × 126.000.000 = **1.857.744.000,00** | × 0,02 = 37.154.880,00 | × 0 = 0,00 | × 0,004 = 7.282.356,48 | **1.813.306.763,52** | 0,0590 |
| server dan penyimpanan | proyek special bid | 24 × 0,95 × (1 − 0,01) = **22,5720** | × 122.000.000 = **2.753.784.000,00** | × 0,01 = 27.537.840,00 | × 0 = 0,00 | × 0,002 = 5.452.492,32 | **2.720.793.667,68** | 0,0451 |
| server dan penyimpanan | system integrator | 23 × 0,95 × (1 − 0,02) = **21,4130** | × 124.000.000 = **2.655.212.000,00** | × 0,03 = 79.656.360,00 | × 0 = 0,00 | × 0,003 = 7.726.666,92 | **2.567.828.973,08** | 0,0642 |
| komponen | reseller | 6.400 × 0,98 × (1 − 0,03) = **6.083,8400** | × 660.000 = **4.015.334.400,00** | × 0,02 = 80.306.688,00 | × 0 = 0,00 | × 0,015 = 59.025.415,68 | **3.876.002.296,32** | 91,2576 |
| komponen | proyek special bid | tidak dijual | 0 | 0 | 0 | 0 | 0 | 0 |
| komponen | system integrator | 1.850 × 0,98 × (1 − 0,02) = **1.776,7400** | × 650.000 = **1.154.881.000,00** | × 0,03 = 34.646.430,00 | × 0 = 0,00 | × 0,01 = 11.202.345,70 | **1.109.032.224,30** | 17,7674 |
| perangkat jaringan | reseller | 720 × 0,96 × (1 − 0,03) = **670,4640** | × 2.750.000 = **1.843.776.000,00** | × 0,03 = 55.313.280,00 | × 0 = 0,00 | × 0,01 = 17.884.627,20 | **1.770.578.092,80** | 6,7046 |
| perangkat jaringan | proyek special bid | 210 × 0,96 × (1 − 0,01) = **199,5840** | × 2.650.000 = **528.897.600,00** | × 0,01 = 5.288.976,00 | × 0 = 0,00 | × 0,005 = 2.618.043,12 | **520.990.580,88** | 0,9979 |
| perangkat jaringan | system integrator | 330 × 0,96 × (1 − 0,02) = **310,4640** | × 2.700.000 = **838.252.800,00** | × 0,03 = 25.147.584,00 | × 0 = 0,00 | × 0,008 = 6.504.841,73 | **806.600.374,27** | 2,4837 |

- Unit terjual per produk: laptop dan desktop **1.486,1370** (retur 12,7826); server dan penyimpanan **58,7290** (retur 0,1684); komponen **7.860,5800** (retur 109,0250); perangkat jaringan **1.180,5120** (retur 10,1863).
- Pendapatan neto per kanal: reseller **15.653.633.253,90**; proyek special bid **6.020.020.352,11**; system integrator **6.648.880.309,32**. Pendapatan bersih (K-16) = **28.322.533.915,33**.

### 4.2 Pengiriman, biaya saluran, garansi, jam awak (K-15 sampai K-15c)
| Kanal | Titik antar | Trip dari titik antar | Trip dari muatan | Trip (terbesar) | Km | BBM | Perawatan | Tol | Jasa angkut | Biaya pengiriman |
|---|---|---|---|---|---|---|---|---|---|---|
| reseller | 7.691,1300 ÷ 20 = 384,5565 | × 0,7 ÷ 8 = 33,6487 | 7.691,1300 × 0,7 ÷ 300 = 17,9460 | **33,6487** | × 80 = 2.691,8955 | × 0,12 × 10.000 × 1,010024 = 3.262.654,87 | km × 850 × 1,010024 = 2.311.047,20 | trip × 75.000 = 2.523.652,03 | unit × 0,3 × 25.000 = 57.683.475,00 | **65.780.829,11** |
| proyek special bid | 539,0550 ÷ 30 = 17,9685 | × 1 ÷ 2 = 8,9842 | 539,0550 × 1 ÷ 200 = 2,6953 | **8,9842** | × 60 = 539,0550 | × 0,13 × 10.000 × 1,010024 = 707.796,03 | km × 900 × 1,010024 = 490.012,64 | trip × 50.000 = 449.212,50 | unit × 0 × 0 = 0,00 | **1.647.021,17** |
| system integrator | 2.355,7730 ÷ 15 = 157,0515 | × 0,8 ÷ 5 = 25,1282 | 2.355,7730 × 0,8 ÷ 150 = 12,5641 | **25,1282** | × 70 = 1.758,9772 | × 0,12 × 10.000 × 1,010024 = 2.131.930,99 | km × 850 × 1,010024 = 1.510.117,79 | trip × 60.000 = 1.507.694,72 | unit × 0,2 × 30.000 = 14.134.638,00 | **19.284.381,50** |

- Biaya saluran: reseller 15.653.633.253,90 × 0,003 = **46.960.899,76**; proyek special bid 6.020.020.352,11 × 0,005 = **30.100.101,76**; system integrator 6.648.880.309,32 × 0,004 = **26.595.521,24**.
- Garansi: laptop dan desktop 13.137.400.942,48 × 0,002 = **26.274.801,88**; server dan penyimpanan 7.101.929.404,28 × 0,003 = **21.305.788,21**; komponen 4.985.034.520,62 × 0,001 = **4.985.034,52**; perangkat jaringan 3.098.169.047,95 × 0,002 = **6.196.338,10**.
- Jam awak per unit = (33,6487 × 8 + 8,9842 × 6 + 25,1282 × 7) ÷ 10.585,9580 unit ditangani `muat dan kirim` = **0,04713723** (K-15b; unit terkirim 10.585,9580).
- Beban penjualan engine = pengiriman 86.712.231,78 + saluran 103.656.522,76 + garansi 58.761.962,71 + khusus 0 = **249.130.717,25**.

### 4.3 Rencana pembelian dan stok unit (K-24, K-25)
- **laptop dan desktop**: stok lalu 2.588,7548; susut × 0,0005 = 1,2944; dihapus × 0 = 0,0000; retur layak 12,7826 × 0,5 = 6,3913, rusak 6,3913. Hari = 30 + 14 + (10 + 0) = 54; target = 1.192,9060 × 54 ÷ 28 = **2.300,6044**. Kebutuhan layak = 1.486,1370 − 6,3913 + 0,0000 + 1,2944 + 2.300,6044 − 2.588,7548 = 1.192,8898; dibeli = ÷ 0,997 = **1.196,4792** (diklaim saat terima 3,5894). Stok akhir **2.300,6044**.
- **server dan penyimpanan**: stok lalu 138,2973; susut × 0,0002 = 0,0277; dihapus × 0 = 0,0000; retur layak 0,1684 × 0,6 = 0,1010, rusak 0,0673. Hari = 45 + 14 + (14 + 0) = 73; target = 46,6260 × 73 ÷ 28 = **121,5606**. Kebutuhan layak = 58,7290 − 0,1010 + 0,0000 + 0,0277 + 121,5606 − 138,2973 = 41,9190; dibeli = ÷ 0,9985 = **41,9819** (diklaim saat terima 0,0630). Stok akhir **121,5606**.
- **komponen**: stok lalu 13.692,6232; susut × 0,002 = 27,3852; dihapus × 0,001 = 13,6926; retur layak 109,0250 × 0,4 = 43,6100, rusak 65,4150. Hari = 30 + 14 + (10 + 0) = 54; target = 6.145,5800 × 54 ÷ 28 = **11.852,1900**. Kebutuhan layak = 7.860,5800 − 43,6100 + 13,6926 + 27,3852 + 11.852,1900 − 13.692,6232 = 6.017,6146; dibeli = ÷ 0,995 = **6.047,8539** (diklaim saat terima 30,2393). Stok akhir **11.852,1900**.
- **perangkat jaringan**: stok lalu 2.246,7809; susut × 0,001 = 2,2468; dihapus × 0 = 0,0000; retur layak 10,1863 × 0,5 = 5,0931, rusak 5,0931. Hari = 35 + 14 + (10 + 7) = 66; target = 927,6480 × 66 ÷ 28 = **2.186,5989**. Kebutuhan layak = 1.180,5120 − 5,0931 + 0,0000 + 2,2468 + 2.186,5989 − 2.246,7809 = 1.117,4836; dibeli = ÷ 0,997 = **1.120,8461** (diklaim saat terima 3,3625). Stok akhir **2.186,5989**.

### 4.4 Target sell-in dan persen rabat (K-27)
- **prinsipal perangkat**: (1.196,4792 × 1 + 41,9819 × 1 + 6.047,8539 × 0,6 + 1.120,8461 × 0) ÷ 6.000 = **0,811196**; persen rabat = × 0,02 = **0,01622391**.
- **prinsipal jaringan**: (1.196,4792 × 0 + 41,9819 × 0 + 6.047,8539 × 0,4 + 1.120,8461 × 1) ÷ 4.200 = **0,842854**; persen rabat = × 0,025 = **0,02107136**.

### 4.5 Harga perolehan dan rata-rata tertimbang (K-26 sampai K-28b)
- **laptop dan desktop**: harga perolehan = 502 × 16.250 × (1 + 0,02) + 60.000 = **8.380.650,00**; nilai pembelian = × 1.196,4792 = **10.027.273.305,47**; rabat = × 0,01622391 = 162.681.595,47; klaim saat terima = 30.081.819,92; kompensasi = 2.588,7548 × 232.000 = 600.591.107,61. Biaya rata-rata = (21.958.427.152,04 + 10.027.273.305,47 − 30.081.819,92 − 162.681.595,47 − 600.591.107,61) ÷ (2.588,7548 + 1.192,8898) = **8.248.354,844771**. Beban pokok = (1.486,1370 − 12,7826) × rata-rata = **12.152.750.208,49**; rusak dari retur 52.717.557,72; susut 10.676.483,99; penghapusan 0,00. Saldo akhir **18.976.201.684,31**. Penyisihan = × 0,08 × 0,15 = **227.714.420,21** (lalu 263.501.125,82). Insentif = 1.486,1370 × MDF 40.000 + unit special bid 316,8990 × backend 60.000 = **78.459.420,00** (rata-rata 52.794,2040 per unit); klaim barang rusak = × 0,9 = 47.445.801,95.
- **server dan penyimpanan**: harga perolehan = 7.000 × 16.250 × (1 + 0,01) + 800.000 = **115.687.500,00**; nilai pembelian = × 41,9819 = **4.856.785.365,25**; rabat = × 0,01622391 = 78.796.056,31; klaim saat terima = 7.285.178,05; kompensasi = 138,2973 × 0 = 0,00. Biaya rata-rata = (15.658.529.182,97 + 4.856.785.365,25 − 7.285.178,05 − 78.796.056,31 − 0,00) ÷ (138,2973 + 41,9190) = **113.359.528,502183**. Beban pokok = (58,7290 − 0,1684) × rata-rata = **6.638.406.652,55**; rusak dari retur 7.634.038,74; susut 3.135.463,86; penghapusan 0,00. Saldo akhir **13.780.057.158,71**. Penyisihan = × 0,1 × 0,2 = **275.601.143,17** (lalu 313.170.583,66). Insentif = 58,7290 × MDF 500.000 + unit special bid 22,5720 × backend 1.500.000 = **63.222.500,00** (rata-rata 1.076.512,4555 per unit); klaim barang rusak = × 1 = 7.634.038,74.
- **komponen**: harga perolehan = 35 × 16.250 × (1 + 0,05) + 5.000 = **602.187,50**; nilai pembelian = × 6.047,8539 = **3.641.942.028,50**; rabat = × 0,01816289 = 66.148.189,16; klaim saat terima = 18.209.710,14; kompensasi = 13.692,6232 × 0 = 0,00. Biaya rata-rata = (8.051.336.509,59 + 3.641.942.028,50 − 18.209.710,14 − 66.148.189,16 − 0,00) ÷ (13.692,6232 + 6.017,6146) = **588.979,225697**. Beban pokok = (7.860,5800 − 109,0250) × rata-rata = **4.565.504.861,85**; rusak dari retur 38.528.076,05; susut 16.129.341,25; penghapusan 8.064.670,63. Saldo akhir **6.980.693.689,02**. Penyisihan = × 0,15 × 0,3 = **314.131.216,01** (lalu 362.310.142,93). Insentif = 7.860,5800 × MDF 3.000 + unit special bid 0,0000 × backend 0 = **23.581.740,00** (rata-rata 3.000,0000 per unit); klaim barang rusak = × 0,8 = 30.822.460,84.
- **perangkat jaringan**: harga perolehan = 150 × 16.250 × (1 + 0,025) + 15.000 = **2.513.437,50**; nilai pembelian = × 1.120,8461 = **2.817.176.713,05**; rabat = × 0,02107136 = 59.361.731,67; klaim saat terima = 8.451.530,14; kompensasi = 2.246,7809 × 0 = 0,00. Biaya rata-rata = (5.510.383.882,01 + 2.817.176.713,05 − 8.451.530,14 − 59.361.731,67 − 0,00) ÷ (2.246,7809 + 1.117,4836) = **2.455.142,075848**. Beban pokok = (1.180,5120 − 10,1863) × rata-rata = **2.873.315.937,26**; rusak dari retur 12.504.372,49; susut 5.516.166,33; penghapusan 0,00. Saldo akhir **5.368.410.857,17**. Penyisihan = × 0,08 × 0,15 = **64.420.930,29** (lalu 66.124.606,58). Insentif = 1.180,5120 × MDF 15.000 + unit special bid 199,5840 × backend 20.000 = **21.699.360,00** (rata-rata 18.381,3125 per unit); klaim barang rusak = × 0,9 = 11.253.935,24.
- Beban penurunan nilai = 881.867.709,68 − 1.005.106.459,00 = **-123.238.749,32**.

### 4.6 Piutang prinsipal dan pembiayaan persediaan (K-28c, K-28d)
- **prinsipal perangkat**: bagian klaim, insentif, dan kompensasi 878.288.212,86 + rabat 17.069.223.887,82 × 0,01622391 = 276.929.579,05; terhitung **1.155.217.791,91**; ditolak × 0,02 = 23.104.355,84; piutang = sisanya × 45 ÷ 28 = **1.819.468.022,26** (lalu 1.071.657.734,40); uang muka 0.
- **prinsipal jaringan**: bagian klaim, insentif, dan kompensasi 70.450.389,77 + rabat 4.273.953.524,45 × 0,02107136 = 90.057.993,56; terhitung **160.508.383,33**; ditolak × 0,04 = 6.420.335,33; piutang = sisanya × 60 ÷ 28 = **330.188.674,29** (lalu 362.472.879,54); uang muka 1.000.000.000.
- Pembiayaan = 18.976.201.684,31 × 0,6 + 13.780.057.158,71 × 0,6 + 6.980.693.689,02 × 0 + 5.368.410.857,17 × 0 = **19.653.755.305,81**; bunga = 22.570.173.801,00 × 0,09 ÷ 12 = **169.276.303,51**.

### 4.7 Kapasitas (K-20 sampai K-23, K-31)
| Unit ditangani | terima | simpan | ambil dan kemas | muat dan kirim | retur |
|---|---|---|---|---|---|
| laptop dan desktop | 1.196,4792 | 1.202,8705 | 1.486,1370 | 1.486,1370 | 12,7826 |
| server dan penyimpanan | 41,9819 | 42,0661 | 58,7290 | 58,7290 | 0,1684 |
| komponen | 6.047,8539 | 6.102,3664 | 7.860,5800 | 7.860,5800 | 109,0250 |
| perangkat jaringan | 1.120,8461 | 1.125,9393 | 1.180,5120 | 1.180,5120 | 10,1863 |
| Jumlah | 8.407,1612 | 8.473,2423 | 10.585,9580 | 10.585,9580 | 132,1622 |

| Aktivitas | Jam tersedia | Kapasitas unit | Jam orang tersedia | Jam alat | Jam orang | Rasio jam alat | Rasio unit | Rasio jam orang | Utilisasi |
|---|---|---|---|---|---|---|---|---|---|
| terima | 182,40 | 10.944,00 | 576,00 | 25,5734 | 113,6845 | 0,140205 | 0,768198 | 0,197369 | **0,768198** |
| simpan | 192,00 | 15.360,00 | 384,00 | 13,4207 | 34,0697 | 0,069900 | 0,551643 | 0,088723 | **0,551643** |
| ambil dan kemas | 182,40 | 10.944,00 | 768,00 | 32,1364 | 233,4137 | 0,176186 | 0,967284 | 0,303924 | **0,967284** |
| muat dan kirim | 182,40 | 11.856,00 | 768,00 | 26,8090 | 498,9928 | 0,146979 | 0,892878 | 0,649730 | **0,892878** |
| retur | 192,00 | 1.152,00 | 192,00 | 0,0000 | 11,0665 | 0,000000 | 0,114724 | 0,057638 | **0,114724** |

Utilisasi penentu 0,967284; ruang 175,3688 ÷ 300 = 0,584563; faktor serap = min(1; 0,967284 ÷ 0,85) = **1,000000**. Jam alat per produk: laptop dan desktop 44,7296; server dan penyimpanan 16,8727; komponen 24,8202; perangkat jaringan 11,5170. Jam orang per produk: laptop dan desktop 196,1171; server dan penyimpanan 49,1866; komponen 530,8918; perangkat jaringan 115,0318.

### 4.8 SDM (K-50 sampai K-58)
| Kelompok | Orang | Dasar upah | Gaji | Harian dan borongan | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR | Utang bonus |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 24 | 4.725.000 | 124.740.000,00 | 9.034.434,80 | 9.450.000,00 | 9.450.000,00 | 11.612.160,00 | 164.286.594,80 | 23.888.291,93 | 4.147.200,00 | 99.900.000,00 | 18.900.000,00 |
| TIDAK_LANGSUNG | 5 | 4.725.000 | 24.806.250,00 | 0,00 | 1.968.750,00 | 1.968.750,00 | 2.419.200,00 | 31.162.950,00 | 4.429.687,50 | 864.000,00 | 20.812.500,00 | 3.937.500,00 |
| STAF_PABRIK | 6 | 8.400.000 | 50.400.000,00 | 0,00 | 4.200.000,00 | 4.200.000,00 | 5.160.960,00 | 63.960.960,00 | 9.000.000,00 | 1.843.200,00 | 44.400.000,00 | 8.400.000,00 |
| JUAL | 28 | 5.250.000 | 147.000.000,00 | 0,00 | 12.250.000,00 | 12.250.000,00 | 15.052.800,00 | 186.552.800,00 | 26.250.000,00 | 5.376.000,00 | 260.750.000,00 | 24.500.000,00 |
| UMUM | 16 | 10.500.000 | 168.000.000,00 | 0,00 | 14.000.000,00 | 14.000.000,00 | 17.043.200,00 | 213.043.200,00 | 30.000.000,00 | 6.086.857,14 | 148.000.000,00 | 28.000.000,00 |

- Upah harian = (233,4137 + 11,0665) × 18.000 × 1,05 = 4.620.675,18; borongan = 8.407,1612 × 500 × 1,05 = 4.413.759,62. THR dibayar 0,00.

### 4.9 Aset tetap, sewa, biaya dibayar di muka (K-60 sampai K-65)
| Aset | Tujuan | Belanja modal | Dipindah dari AdP | Penyusutan | Laba pelepasan | Harga akhir | Akumulasi akhir | AdP akhir |
|---|---|---|---|---|---|---|---|---|
| rak dan alat angkut gudang | PABRIK | 0,00 | 0,00 | 6.000.000,00 | 0,00 | 720.000.000,00 | 372.000.000,00 | 0,00 |
| rak gudang tambahan | PABRIK | 300.000.000,00 | 700.000.000,00 | 11.166.666,67 | 0,00 | 700.000.000,00 | 11.166.666,67 | 0,00 |
| kendaraan operasional lama | JUAL | 0,00 | 0,00 | 2.000.000,00 | 0,00 | 240.000.000,00 | 100.000.000,00 | 0,00 |
| peralatan kantor | UMUM | 0,00 | 0,00 | 1.000.000,00 | 0,00 | 36.000.000,00 | 20.000.000,00 | 0,00 |

- Sewa: liabilitas 0,00 + nilai kini 536.395.528,26 + bunga 0,00 − bayar 25.000.000,00 = **511.395.528,26**; penyusutan hak guna 22.349.813,68; aset hak guna **514.045.714,58**.
- Biaya dibayar di muka: 38.500.000,00 + 0,00 − 3.500.000,00 = **35.000.000,00**.

### 4.10 Pool, alokasi, upah layan (K-29 sampai K-34)
| Pool | Bagian dasar | Mengikuti kegiatan | Variabel | Tetap | Tetap terserap | Menganggur | Basis | Alokasi laptop dan desktop | Alokasi server dan penyimpanan | Alokasi komponen | Alokasi perangkat jaringan |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 31.162.950,00 | 0,00 | 6.232.590,00 | 24.930.360,00 | 24.930.360,00 | 0,00 | jam orang | 6.857.496,25 | 1.719.873,66 | 18.563.340,77 | 4.022.239,32 |
| staf gudang dan toko | 63.960.960,00 | 0,00 | 0,00 | 63.960.960,00 | 63.960.960,00 | 0,00 | jam orang | 14.074.792,13 | 3.529.985,78 | 38.100.664,30 | 8.255.517,80 |
| penyusutan | 17.166.666,67 | 0,00 | 0,00 | 17.166.666,67 | 17.166.666,67 | 0,00 | jam alat | 7.840.128,64 | 2.957.421,07 | 4.350.441,18 | 2.018.675,78 |
| listrik | 60.601.440,00 | 1.978.424,99 | 18.180.432,00 | 42.421.008,00 | 42.421.008,00 | 0,00 | jam alat | 27.677.072,92 | 10.440.231,59 | 15.357.844,66 | 7.126.290,83 |
| air dan utilitas | 8.080.192,00 | 296.763,75 | 4.040.096,00 | 4.040.096,00 | 4.040.096,00 | 0,00 | jam alat | 3.690.276,39 | 1.392.030,88 | 2.047.712,62 | 950.172,11 |
| pemeliharaan alat | 20.200.480,00 | 1.483.818,74 | 8.080.192,00 | 12.120.288,00 | 12.120.288,00 | 0,00 | jam alat | 9.225.690,97 | 3.480.077,20 | 5.119.281,55 | 2.375.430,28 |
| pemeliharaan bangunan | 15.150.360,00 | 0,00 | 0,00 | 15.150.360,00 | 15.150.360,00 | 0,00 | luas | 7.575.180,00 | 3.787.590,00 | 2.272.554,00 | 1.515.036,00 |
| keamanan dan kebersihan | 30.300.720,00 | 0,00 | 0,00 | 30.300.720,00 | 30.300.720,00 | 0,00 | luas | 15.150.360,00 | 7.575.180,00 | 4.545.108,00 | 3.030.072,00 |
| mutu dan opname | 10.100.240,00 | 0,00 | 0,00 | 10.100.240,00 | 10.100.240,00 | 0,00 | unit terjual | 1.417.948,23 | 56.034,32 | 7.499.911,16 | 1.126.346,29 |
| asuransi persediaan | 45.451.080,00 | 0,00 | 0,00 | 45.451.080,00 | 45.451.080,00 | 0,00 | luas | 22.725.540,00 | 11.362.770,00 | 6.817.662,00 | 4.545.108,00 |

- **laptop dan desktop**: biaya gudang = 116.234.485,52 + 1.716.763,23 = **117.951.248,76**; upah layan = 164.286.594,80 × 196,1171 ÷ 891,2272 = **36.151.734,92**; jumlah **154.102.983,68**.
- **server dan penyimpanan**: biaya gudang = 46.301.194,50 + 647.590,36 = **46.948.784,87**; upah layan = 164.286.594,80 × 49,1866 ÷ 891,2272 = **9.066.926,82**; jumlah **56.015.711,68**.
- **komponen**: biaya gudang = 104.674.520,24 + 952.621,80 = **105.627.142,04**; upah layan = 164.286.594,80 × 530,8918 ÷ 891,2272 = **97.863.265,29**; jumlah **203.490.407,34**.
- **perangkat jaringan**: biaya gudang = 34.964.888,40 + 442.032,08 = **35.406.920,48**; upah layan = 164.286.594,80 × 115,0318 ÷ 891,2272 = **21.204.667,77**; jumlah **56.611.588,25**.
- Beban kapasitas menganggur = **0,00**.

### 4.11 Laba rugi (K-37, K-44, K-45, K-100, K-83)
- **Beban pokok** = 26.229.977.660,15 + layan 470.220.690,94 + menganggur 0,00 + rusak 111.384.045,01 + susut 35.457.455,43 + penghapusan 8.064.670,63 + penurunan nilai -123.238.749,32 + klaim ditolak 29.524.691,17 − insentif 186.963.020,00 − klaim rusak 97.156.236,78 = **26.477.271.207,23**. Laba kotor **1.845.262.708,10**.
- **Beban penjualan** = promosi 151.503.600,00 + listing 40.000.000,00 + SDM JUAL 186.552.800,00 + penyusutan JUAL 24.349.813,68 + kerugian piutang 13.276.473,91 + engine 249.130.717,25 = **664.813.404,84**.
- **Beban umum** = tunai 104.537.484,00 + SDM UMUM 213.043.200,00 + penyusutan 1.000.000,00 + imbalan kerja 4.000.000,00 + amortisasi 3.500.000,00 = **326.080.684,00**.
- **Lain-lain** = 0,00 + 1.000.000,00 − provisi 2.000.000,00 = **-1.000.000,00**. **Laba usaha = 853.368.619,26**; penyusutan 42.516.480,34; EBITDA 895.885.099,61.
- **Beban keuangan** = kredit investasi 14.750.000,00 + rekening koran 0,00 + sewa 0,00 + pembiayaan persediaan 169.276.303,51 − pendapatan bunga 300.000,00 = **183.726.303,51**. Laba sebelum pajak **669.642.315,76**.
- **Pajak**: penghasilan kena pajak kumulatif 1.334.869.065,30; PPh berjalan 293.671.194,37; beban kini **149.081.309,47**; tangguhan 40.000.000,00 − 45.000.000,00 = -5.000.000,00. **Laba bersih = 525.561.006,29**; OCI 0,00.

### 4.12 PPN, modal kerja, neraca (K-80 sampai K-102)
- PPN keluaran = 28.322.533.915,33 × 0,11 = **3.115.478.730,69**. Dasar non-bahan = umum 104.537.484,00 + pool tunai 193.643.519,48 + promosi 151.503.600,00 + listing 40.000.000,00 + engine 249.130.717,25 = **738.815.320,73**. PPN masukan = (21.343.177.412,27 + 738.815.320,73 + 300.000.000,00) × 0,11 × 0,95 = **2.338.918.240,60**. Saldo = 177.964.582,77 + keluaran − masukan − setoran 177.964.582,77 = **776.560.490,09**.
- Utang PPh = -5.410.115,10 + 149.081.309,47 − 150.000.000,00 = **-6.328.805,63**.
- Piutang: reseller 15.653.633.253,90 × 1,11 × 30 ÷ 28 = **18.616.642.405,53**, cadangan 74.466.569,62; proyek special bid 6.020.020.352,11 × 1,11 × 50 ÷ 28 = **11.932.540.340,80**, cadangan 23.865.080,68; system integrator 6.648.880.309,32 × 1,11 × 40 ÷ 28 = **10.543.224.490,49**, cadangan 31.629.673,47.
- Utang usaha = 21.343.177.412,27 × 1,1045 × 30 ÷ 28 = **25.257.363.698,41**; utang lain-lain = dasar non-bahan × 1,1045 × 20 ÷ 28 = **582.872.515,53**; akrual = (umum + pool tunai) × 5 ÷ 28 = **53.246.607,76**.
- Aset modal kerja = piutang 41.092.407.236,81 − cadangan 129.961.323,78 + persediaan (45.105.363.389,21 − 881.867.709,68) + piutang prinsipal 2.149.656.696,54 + uang muka prinsipal 1.000.000.000,00 + uang muka pemasok 60.000.000,00 + dibayar di muka 35.000.000,00 = **88.430.598.289,11**.
- Liabilitas modal kerja = utang usaha + lain-lain + uang muka pelanggan 600.000.000,00 + akrual + THR 573.862.500,00 + gaji 93.567.979,43 + BPJS 18.317.257,14 + bonus 83.737.500,00 + imbalan kerja 402.000.000,00 + PPh + PPN + provisi 24.000.000,00 + pembiayaan 19.653.755.305,81 = **48.112.955.048,55**.
- **Aset** = kas 3.000.000.000,00 + modal kerja + aset tetap (1.696.000.000,00 − 503.166.666,67) + AdP 0,00 + hak guna 514.045.714,58 + pajak tangguhan 45.000.000,00 = **93.182.477.337,02**. **Liabilitas** = modal kerja + pinjaman 1.450.000.000,00 + rekening koran 2.757.241.389,29 + sewa 511.395.528,26 = **52.831.591.966,09**. **Ekuitas** = 20.000.000.000,00 + 20.350.885.370,94 + 0,00 = **40.350.885.370,94**.

### 4.13 Arus kas (K-103, K-71)
- **Operasi** = 525.561.006,29 + penyusutan 42.516.480,34 + pajak tangguhan -5.000.000,00 − laba pelepasan 0,00 − (88.430.598.289,11 − 89.774.284.311,11) + (48.112.955.048,55 − 53.632.427.368,13) − pengukuran kembali 0,00 = **-3.612.708.810,95**.
- **Investasi** = 0,00 − 300.000.000,00 = **-300.000.000,00**. **Pendanaan sebelum revolver** = − angsuran 25.000.000,00 − pokok sewa 25.000.000,00 − dividen 0,00 = **-50.000.000,00**.
- Kas sebelum revolver 242.758.610,71 lawan kas minimum 3.000.000.000: revolver 2.757.241.389,29. Pendanaan **2.707.241.389,29**. **Kas akhir** = 4.205.467.421,66 + -1.205.467.421,66 = **3.000.000.000,00**.

## 5. Hitungan Maret 2027 (31 hari, hari kerja 26, indeks inflasi 1,01507412, indeks upah 1,05, kurs 16.150)

### 5.1 Penjualan (K-10 sampai K-14)
| Produk | Kanal | Volume = dipesan × pemenuhan stok × (1 − ditahan) | Pendapatan kotor | Potongan | Promo (dari kotor − potongan) | Retur (dari kotor − potongan − promo) | Pendapatan neto | Unit retur |
|---|---|---|---|---|---|---|---|---|
| laptop dan desktop | reseller | 780 × 0,97 × (1 − 0,03) = **733,9020** | × 9.300.000 = **6.825.288.600,00** | × 0,03 = 204.758.658,00 | × 0,005 = 33.102.649,71 | × 0,01 = 65.874.272,92 | **6.521.553.019,37** | 7,3390 |
| laptop dan desktop | proyek special bid | 280 × 0,97 × (1 − 0,01) = **268,8840** | × 8.900.000 = **2.393.067.600,00** | × 0,01 = 23.930.676,00 | × 0 = 0,00 | × 0,005 = 11.845.684,62 | **2.357.291.239,38** | 1,3444 |
| laptop dan desktop | system integrator | 200 × 0,97 × (1 − 0,02) = **190,1200** | × 9.200.000 = **1.749.104.000,00** | × 0,04 = 69.964.160,00 | × 0 = 0,00 | × 0,008 = 13.433.118,72 | **1.665.706.721,28** | 1,5210 |
| server dan penyimpanan | reseller | 12 × 0,95 × (1 − 0,03) = **11,0580** | × 126.000.000 = **1.393.308.000,00** | × 0,02 = 27.866.160,00 | × 0 = 0,00 | × 0,004 = 5.461.767,36 | **1.359.980.072,64** | 0,0442 |
| server dan penyimpanan | proyek special bid | 20 × 0,95 × (1 − 0,01) = **18,8100** | × 122.000.000 = **2.294.820.000,00** | × 0,01 = 22.948.200,00 | × 0 = 0,00 | × 0,002 = 4.543.743,60 | **2.267.328.056,40** | 0,0376 |
| server dan penyimpanan | system integrator | 18 × 0,95 × (1 − 0,02) = **16,7580** | × 124.000.000 = **2.077.992.000,00** | × 0,03 = 62.339.760,00 | × 0 = 0,00 | × 0,003 = 6.046.956,72 | **2.009.605.283,28** | 0,0503 |
| komponen | reseller | 5.000 × 0,98 × (1 − 0,03) = **4.753,0000** | × 660.000 = **3.136.980.000,00** | × 0,02 = 62.739.600,00 | × 0 = 0,00 | × 0,015 = 46.113.606,00 | **3.028.126.794,00** | 71,2950 |
| komponen | proyek special bid | tidak dijual | 0 | 0 | 0 | 0 | 0 | 0 |
| komponen | system integrator | 1.450 × 0,98 × (1 − 0,02) = **1.392,5800** | × 650.000 = **905.177.000,00** | × 0,03 = 27.155.310,00 | × 0 = 0,00 | × 0,01 = 8.780.216,90 | **869.241.473,10** | 13,9258 |
| perangkat jaringan | reseller | 560 × 0,96 × (1 − 0,03) = **521,4720** | × 2.750.000 = **1.434.048.000,00** | × 0,03 = 43.021.440,00 | × 0 = 0,00 | × 0,01 = 13.910.265,60 | **1.377.116.294,40** | 5,2147 |
| perangkat jaringan | proyek special bid | 170 × 0,96 × (1 − 0,01) = **161,5680** | × 2.650.000 = **428.155.200,00** | × 0,01 = 4.281.552,00 | × 0 = 0,00 | × 0,005 = 2.119.368,24 | **421.754.279,76** | 0,8078 |
| perangkat jaringan | system integrator | 260 × 0,96 × (1 − 0,02) = **244,6080** | × 2.700.000 = **660.441.600,00** | × 0,03 = 19.813.248,00 | × 0 = 0,00 | × 0,008 = 5.125.026,82 | **635.503.325,18** | 1,9569 |

- Unit terjual per produk: laptop dan desktop **1.192,9060** (retur 10,2044); server dan penyimpanan **46,6260** (retur 0,1321); komponen **6.145,5800** (retur 85,2208); perangkat jaringan **927,6480** (retur 7,9794).
- Pendapatan neto per kanal: reseller **12.286.776.180,41**; proyek special bid **5.046.373.575,54**; system integrator **5.180.056.802,84**. Pendapatan bersih (K-16) = **22.513.206.558,79**.

### 5.2 Pengiriman, biaya saluran, garansi, jam awak (K-15 sampai K-15c)
| Kanal | Titik antar | Trip dari titik antar | Trip dari muatan | Trip (terbesar) | Km | BBM | Perawatan | Tol | Jasa angkut | Biaya pengiriman |
|---|---|---|---|---|---|---|---|---|---|---|
| reseller | 6.019,4320 ÷ 20 = 300,9716 | × 0,7 ÷ 8 = 26,3350 | 6.019,4320 × 0,7 ÷ 300 = 14,0453 | **26,3350** | × 80 = 2.106,8012 | × 0,12 × 10.000 × 1,01507412 = 2.566.271,25 | km × 850 × 1,01507412 = 1.817.775,47 | trip × 75.000 = 1.975.126,12 | unit × 0,3 × 25.000 = 45.145.740,00 | **51.504.912,84** |
| proyek special bid | 449,2620 ÷ 30 = 14,9754 | × 1 ÷ 2 = 7,4877 | 449,2620 × 1 ÷ 200 = 2,2463 | **7,4877** | × 60 = 449,2620 | × 0,13 × 10.000 × 1,01507412 = 592.844,50 | km × 900 × 1,01507412 = 410.430,81 | trip × 50.000 = 374.385,00 | unit × 0 × 0 = 0,00 | **1.377.660,30** |
| system integrator | 1.844,0660 ÷ 15 = 122,9377 | × 0,8 ÷ 5 = 19,6700 | 1.844,0660 × 0,8 ÷ 150 = 9,8350 | **19,6700** | × 70 = 1.376,9026 | × 0,12 × 10.000 × 1,01507412 = 1.677.189,85 | km × 850 × 1,01507412 = 1.188.009,48 | trip × 60.000 = 1.180.202,24 | unit × 0,2 × 30.000 = 11.064.396,00 | **15.109.797,57** |

- Biaya saluran: reseller 12.286.776.180,41 × 0,003 = **36.860.328,54**; proyek special bid 5.046.373.575,54 × 0,005 = **25.231.867,88**; system integrator 5.180.056.802,84 × 0,004 = **20.720.227,21**.
- Garansi: laptop dan desktop 10.544.550.980,03 × 0,002 = **21.089.101,96**; server dan penyimpanan 5.636.913.412,32 × 0,003 = **16.910.740,24**; komponen 3.897.368.267,10 × 0,001 = **3.897.368,27**; perangkat jaringan 2.434.373.899,34 × 0,002 = **4.868.747,80**.
- Jam awak per unit = (26,3350 × 8 + 7,4877 × 6 + 19,6700 × 7) ÷ 8.312,7600 unit ditangani `muat dan kirim` = **0,04731239** (K-15b; unit terkirim 8.312,7600).
- Beban penjualan engine = pengiriman 67.992.370,71 + saluran 82.812.423,63 + garansi 46.765.958,26 + khusus 0 = **197.570.752,61**.

### 5.3 Rencana pembelian dan stok unit (K-24, K-25)
- **laptop dan desktop**: stok lalu 2.300,6044; susut × 0,0005 = 1,1503; dihapus × 0 = 0,0000; retur layak 10,2044 × 0,5 = 5,1022, rusak 5,1022. Hari = 30 + 14 + (10 + 0) = 54; target = 1.192,9060 × 54 ÷ 31 = **2.077,9653**. Kebutuhan layak = 1.192,9060 − 5,1022 + 0,0000 + 1,1503 + 2.077,9653 − 2.300,6044 = 966,3150; dibeli = ÷ 0,997 = **969,2226** (diklaim saat terima 2,9077). Stok akhir **2.077,9653**.
- **server dan penyimpanan**: stok lalu 121,5606; susut × 0,0002 = 0,0243; dihapus × 0 = 0,0000; retur layak 0,1321 × 0,6 = 0,0793, rusak 0,0529. Hari = 45 + 14 + (14 + 0) = 73; target = 46,6260 × 73 ÷ 31 = **109,7967**. Kebutuhan layak = 46,6260 − 0,0793 + 0,0000 + 0,0243 + 109,7967 − 121,5606 = 34,8071; dibeli = ÷ 0,9985 = **34,8594** (diklaim saat terima 0,0523). Stok akhir **109,7967**.
- **komponen**: stok lalu 11.852,1900; susut × 0,002 = 23,7044; dihapus × 0,001 = 11,8522; retur layak 85,2208 × 0,4 = 34,0883, rusak 51,1325. Hari = 30 + 14 + (10 + 0) = 54; target = 6.145,5800 × 54 ÷ 31 = **10.705,2039**. Kebutuhan layak = 6.145,5800 − 34,0883 + 11,8522 + 23,7044 + 10.705,2039 − 11.852,1900 = 5.000,0621; dibeli = ÷ 0,995 = **5.025,1881** (diklaim saat terima 25,1259). Stok akhir **10.705,2039**.
- **perangkat jaringan**: stok lalu 2.186,5989; susut × 0,001 = 2,1866; dihapus × 0 = 0,0000; retur layak 7,9794 × 0,5 = 3,9897, rusak 3,9897. Hari = 35 + 14 + (10 + 0) = 59; target = 927,6480 × 59 ÷ 31 = **1.765,5236**. Kebutuhan layak = 927,6480 − 3,9897 + 0,0000 + 2,1866 + 1.765,5236 − 2.186,5989 = 504,7696; dibeli = ÷ 0,997 = **506,2885** (diklaim saat terima 1,5189). Stok akhir **1.765,5236**.

### 5.4 Target sell-in dan persen rabat (K-27)
- **prinsipal perangkat**: (969,2226 × 1 + 34,8594 × 1 + 5.025,1881 × 0,6 + 506,2885 × 0) ÷ 6.000 = **0,669866**; persen rabat = × 0,02 = **0,01339732**.
- **prinsipal jaringan**: (969,2226 × 0 + 34,8594 × 0 + 5.025,1881 × 0,4 + 506,2885 × 1) ÷ 4.200 = **0,599134**; persen rabat = × 0,025 = **0,01497836**.

### 5.5 Harga perolehan dan rata-rata tertimbang (K-26 sampai K-28b)
- **laptop dan desktop**: harga perolehan = 502 × 16.150 × (1 + 0,02) + 60.000 = **8.329.446,00**; nilai pembelian = × 969,2226 = **8.073.087.574,06**; rabat = × 0,01339732 = 108.157.706,97; klaim saat terima = 24.219.262,72; kompensasi = 2.300,6044 × 0 = 0,00. Biaya rata-rata = (18.976.201.684,31 + 8.073.087.574,06 − 24.219.262,72 − 108.157.706,97 − 0,00) ÷ (2.300,6044 + 966,3150) = **8.239.233,679953**. Beban pokok = (1.192,9060 − 10,2044) × rata-rata = **9.744.554.856,05**; rusak dari retur 42.038.218,08; susut 9.477.608,75; penghapusan 0,00. Saldo akhir **17.120.841.605,80**. Penyisihan = × 0,08 × 0,15 = **205.450.099,27** (lalu 227.714.420,21). Insentif = 1.192,9060 × MDF 40.000 + unit special bid 268,8840 × backend 60.000 = **63.849.280,00** (rata-rata 53.524,1503 per unit); klaim barang rusak = × 0,9 = 37.834.396,27.
- **server dan penyimpanan**: harga perolehan = 7.000 × 16.150 × (1 + 0,01) + 800.000 = **114.980.500,00**; nilai pembelian = × 34,8594 = **4.008.150.372,16**; rabat = × 0,01339732 = 53.698.457,93; klaim saat terima = 6.012.225,56; kompensasi = 121,5606 × 0 = 0,00. Biaya rata-rata = (13.780.057.158,71 + 4.008.150.372,16 − 6.012.225,56 − 53.698.457,93 − 0,00) ÷ (121,5606 + 34,8071) = **113.376.941,712957**. Beban pokok = (46,6260 − 0,1321) × rata-rata = **5.271.333.242,51**; rusak dari retur 5.992.016,72; susut 2.756.434,78; penghapusan 0,00. Saldo akhir **12.448.415.153,37**. Penyisihan = × 0,1 × 0,2 = **248.968.303,07** (lalu 275.601.143,17). Insentif = 46,6260 × MDF 500.000 + unit special bid 18,8100 × backend 1.500.000 = **51.528.000,00** (rata-rata 1.105.134,4743 per unit); klaim barang rusak = × 1 = 5.992.016,72.
- **komponen**: harga perolehan = 35 × 16.150 × (1 + 0,05) + 5.000 = **598.512,50**; nilai pembelian = × 5.025,1881 = **3.007.637.869,52**; rabat = × 0,01402973 = 42.196.353,09; klaim saat terima = 15.038.189,35; kompensasi = 11.852,1900 × 20.000 = 237.043.800,00. Biaya rata-rata = (6.980.693.689,02 + 3.007.637.869,52 − 15.038.189,35 − 42.196.353,09 − 237.043.800,00) ÷ (11.852,1900 + 5.000,0621) = **575.237,846344**. Beban pokok = (6.145,5800 − 85,2208) × rata-rata = **3.486.147.974,28**; rusak dari retur 29.413.337,67; susut 13.635.656,50; penghapusan 6.817.828,25. Saldo akhir **6.158.038.419,40**. Penyisihan = × 0,15 × 0,3 = **277.111.728,87** (lalu 314.131.216,01). Insentif = 6.145,5800 × MDF 3.000 + unit special bid 0,0000 × backend 0 = **18.436.740,00** (rata-rata 3.000,0000 per unit); klaim barang rusak = × 0,8 = 23.530.670,14.
- **perangkat jaringan**: harga perolehan = 150 × 16.150 × (1 + 0,025) + 15.000 = **2.498.062,50**; nilai pembelian = × 506,2885 = **1.264.740.336,37**; rabat = × 0,01497836 = 18.943.730,44; klaim saat terima = 3.794.221,01; kompensasi = 2.186,5989 × 0 = 0,00. Biaya rata-rata = (5.368.410.857,17 + 1.264.740.336,37 − 3.794.221,01 − 18.943.730,44 − 0,00) ÷ (2.186,5989 + 504,7696) = **2.456.153,158768**. Beban pokok = (927,6480 − 7,9794) × rata-rata = **2.258.846.877,96**; rusak dari retur 9.799.343,73; susut 5.370.621,69; penghapusan 0,00. Saldo akhir **4.336.396.398,71**. Penyisihan = × 0,08 × 0,15 = **52.036.756,78** (lalu 64.420.930,29). Insentif = 927,6480 × MDF 15.000 + unit special bid 161,5680 × backend 20.000 = **17.146.080,00** (rata-rata 18.483,3903 per unit); klaim barang rusak = × 0,9 = 8.819.409,36.
- Beban penurunan nilai = 783.566.887,99 − 881.867.709,68 = **-98.300.821,68**.

### 5.6 Piutang prinsipal dan pembiayaan persediaan (K-28c, K-28d)
- **prinsipal perangkat**: bagian klaim, insentif, dan kompensasi 365.864.820,97 + rabat 13.885.820.667,94 × 0,01339732 = 186.032.730,23; terhitung **551.897.551,20**; ditolak × 0,02 = 11.037.951,02; piutang = sisanya × 45 ÷ 31 = **785.118.774,45** (lalu 1.819.468.022,26); uang muka 0.
- **prinsipal jaringan**: bagian klaim, insentif, dan kompensasi 147.379.470,16 + rabat 2.467.795.484,18 × 0,01497836 = 36.963.518,19; terhitung **184.342.988,35**; ditolak × 0,04 = 7.373.719,53; piutang = sisanya × 60 ÷ 31 = **342.521.165,45** (lalu 330.188.674,29); uang muka 1.000.000.000.
- Pembiayaan = 17.120.841.605,80 × 0,6 + 12.448.415.153,37 × 0,6 + 6.158.038.419,40 × 0 + 4.336.396.398,71 × 0 = **17.741.554.055,50**; bunga = 19.653.755.305,81 × 0,09 ÷ 12 = **147.403.164,79**.

### 5.7 Kapasitas (K-20 sampai K-23, K-31)
| Unit ditangani | terima | simpan | ambil dan kemas | muat dan kirim | retur |
|---|---|---|---|---|---|
| laptop dan desktop | 969,2226 | 974,3248 | 1.192,9060 | 1.192,9060 | 10,2044 |
| server dan penyimpanan | 34,8594 | 34,9255 | 46,6260 | 46,6260 | 0,1321 |
| komponen | 5.025,1881 | 5.067,7985 | 6.145,5800 | 6.145,5800 | 85,2208 |
| perangkat jaringan | 506,2885 | 510,2782 | 927,6480 | 927,6480 | 7,9794 |
| Jumlah | 6.535,5586 | 6.587,3270 | 8.312,7600 | 8.312,7600 | 103,5367 |

| Aktivitas | Jam tersedia | Kapasitas unit | Jam orang tersedia | Jam alat | Jam orang | Rasio jam alat | Rasio unit | Rasio jam orang | Utilisasi |
|---|---|---|---|---|---|---|---|---|---|
| terima | 197,60 | 11.856,00 | 624,00 | 19,7222 | 87,3303 | 0,099809 | 0,551245 | 0,139952 | **0,551245** |
| simpan | 208,00 | 16.640,00 | 416,00 | 10,1724 | 25,9228 | 0,048906 | 0,395873 | 0,062314 | **0,395873** |
| ambil dan kemas | 197,60 | 11.856,00 | 832,00 | 25,5202 | 184,5347 | 0,129151 | 0,701144 | 0,221797 | **0,701144** |
| muat dan kirim | 197,60 | 12.844,00 | 832,00 | 21,2742 | 393,2966 | 0,107663 | 0,647210 | 0,472712 | **0,647210** |
| retur | 208,00 | 1.248,00 | 208,00 | 0,0000 | 8,7175 | 0,000000 | 0,082962 | 0,041911 | **0,082962** |

Utilisasi penentu 0,701144; ruang 156,3030 ÷ 300 = 0,521010; faktor serap = min(1; 0,701144 ÷ 0,85) = **0,824875**. Jam alat per produk: laptop dan desktop 36,0362; server dan penyimpanan 13,6249; komponen 19,8502; perangkat jaringan 7,1777. Jam orang per produk: laptop dan desktop 157,9658; server dan penyimpanan 39,6675; komponen 419,1072; perangkat jaringan 83,0613.

### 5.8 SDM (K-50 sampai K-58)
| Kelompok | Orang | Dasar upah | Gaji | Harian dan borongan | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR | Utang bonus |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 24 | 4.725.000 | 124.740.000,00 | 7.083.634,13 | 9.450.000,00 | 9.450.000,00 | 11.612.160,00 | 162.335.794,13 | 21.261.876,47 | 3.745.858,06 | 0,00 | 28.350.000,00 |
| TIDAK_LANGSUNG | 5 | 4.725.000 | 24.806.250,00 | 0,00 | 1.968.750,00 | 1.968.750,00 | 2.419.200,00 | 31.162.950,00 | 4.001.008,06 | 780.387,10 | 0,00 | 5.906.250,00 |
| STAF_PABRIK | 6 | 8.400.000 | 50.400.000,00 | 0,00 | 4.200.000,00 | 4.200.000,00 | 5.160.960,00 | 63.960.960,00 | 8.129.032,26 | 1.664.825,81 | 0,00 | 12.600.000,00 |
| JUAL | 28 | 5.250.000 | 147.000.000,00 | 0,00 | 12.250.000,00 | 12.250.000,00 | 15.052.800,00 | 186.552.800,00 | 23.709.677,42 | 4.855.741,94 | 0,00 | 36.750.000,00 |
| UMUM | 16 | 10.500.000 | 168.000.000,00 | 0,00 | 14.000.000,00 | 14.000.000,00 | 17.043.200,00 | 213.043.200,00 | 27.096.774,19 | 5.497.806,45 | 0,00 | 42.000.000,00 |

- Upah harian = (184,5347 + 8,7175) × 18.000 × 1,05 = 3.652.465,87; borongan = 6.535,5586 × 500 × 1,05 = 3.431.168,26. THR dibayar 615.731.250,00.

### 5.9 Aset tetap, sewa, biaya dibayar di muka (K-60 sampai K-65)
| Aset | Tujuan | Belanja modal | Dipindah dari AdP | Penyusutan | Laba pelepasan | Harga akhir | Akumulasi akhir | AdP akhir |
|---|---|---|---|---|---|---|---|---|
| rak dan alat angkut gudang | PABRIK | 0,00 | 0,00 | 6.000.000,00 | 0,00 | 720.000.000,00 | 378.000.000,00 | 0,00 |
| rak gudang tambahan | PABRIK | 0,00 | 0,00 | 11.166.666,67 | 0,00 | 700.000.000,00 | 22.333.333,33 | 0,00 |
| kendaraan operasional lama | JUAL | 0,00 | 0,00 | 0,00 | 10.000.000,00 | 0,00 | 0,00 | 0,00 |
| peralatan kantor | UMUM | 0,00 | 0,00 | 1.000.000,00 | 0,00 | 36.000.000,00 | 21.000.000,00 | 0,00 |

- Sewa: liabilitas 511.395.528,26 + nilai kini 0,00 + bunga 5.113.955,28 − bayar 25.000.000,00 = **491.509.483,54**; penyusutan hak guna 22.349.813,68; aset hak guna **491.695.900,90**.
- Biaya dibayar di muka: 35.000.000,00 + 0,00 − 3.500.000,00 = **31.500.000,00**.

### 5.10 Pool, alokasi, upah layan (K-29 sampai K-34)
| Pool | Bagian dasar | Mengikuti kegiatan | Variabel | Tetap | Tetap terserap | Menganggur | Basis | Alokasi laptop dan desktop | Alokasi server dan penyimpanan | Alokasi komponen | Alokasi perangkat jaringan |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 31.162.950,00 | 0,00 | 6.232.590,00 | 24.930.360,00 | 20.564.429,96 | 4.365.930,04 | jam orang | 6.048.872,71 | 1.518.961,19 | 16.048.577,36 | 3.180.608,70 |
| staf gudang dan toko | 63.960.960,00 | 0,00 | 0,00 | 63.960.960,00 | 52.759.794,98 | 11.201.165,02 | jam orang | 11.909.431,88 | 2.990.634,08 | 31.597.530,34 | 6.262.198,67 |
| penyusutan | 17.166.666,67 | 0,00 | 0,00 | 17.166.666,67 | 14.160.353,66 | 3.006.313,01 | jam alat | 6.653.953,19 | 2.515.789,63 | 3.665.280,15 | 1.325.330,69 |
| listrik | 60.904.447,20 | 1.556.899,57 | 18.271.334,16 | 42.633.113,04 | 35.166.987,85 | 7.466.125,19 | jam alat | 25.110.678,86 | 9.494.083,23 | 13.832.028,89 | 5.001.531,02 |
| air dan utilitas | 8.120.592,96 | 233.534,93 | 4.060.296,48 | 4.060.296,48 | 3.349.236,94 | 711.059,54 | jam alat | 3.481.741,33 | 1.316.409,73 | 1.917.891,06 | 693.491,30 |
| pemeliharaan alat | 20.301.482,40 | 1.167.674,67 | 8.120.592,96 | 12.180.889,44 | 10.047.710,81 | 2.133.178,63 | jam alat | 8.537.289,80 | 3.227.859,37 | 4.702.701,98 | 1.700.452,63 |
| pemeliharaan bangunan | 15.226.111,80 | 0,00 | 0,00 | 15.226.111,80 | 12.559.638,52 | 2.666.473,28 | luas | 6.279.819,26 | 3.139.909,63 | 1.883.945,78 | 1.255.963,85 |
| keamanan dan kebersihan | 30.452.223,60 | 0,00 | 0,00 | 30.452.223,60 | 25.119.277,04 | 5.332.946,56 | luas | 12.559.638,52 | 6.279.819,26 | 3.767.891,56 | 2.511.927,70 |
| mutu dan opname | 10.150.741,20 | 0,00 | 0,00 | 10.150.741,20 | 8.373.092,35 | 1.777.648,85 | unit terjual | 1.201.563,87 | 46.964,40 | 6.190.183,39 | 934.380,68 |
| asuransi persediaan | 45.678.335,40 | 0,00 | 0,00 | 45.678.335,40 | 37.678.915,55 | 7.999.419,85 | luas | 18.839.457,78 | 9.419.728,89 | 5.651.837,33 | 3.767.891,56 |

- **laptop dan desktop**: biaya gudang = 100.622.447,20 + 1.390.016,13 = **102.012.463,33**; upah layan = 162.335.794,13 × 157,9658 ÷ 699,8019 = **36.643.946,08**; jumlah **138.656.409,41**.
- **server dan penyimpanan**: biaya gudang = 39.950.159,41 + 525.550,46 = **40.475.709,87**; upah layan = 162.335.794,13 × 39,6675 ÷ 699,8019 = **9.201.835,58**; jumlah **49.677.545,45**.
- **komponen**: biaya gudang = 89.257.867,84 + 765.679,95 = **90.023.547,79**; upah layan = 162.335.794,13 × 419,1072 ÷ 699,8019 = **97.221.950,61**; jumlah **187.245.498,40**.
- **perangkat jaringan**: biaya gudang = 26.633.776,79 + 276.862,64 = **26.910.639,43**; upah layan = 162.335.794,13 × 83,0613 ÷ 699,8019 = **19.268.061,87**; jumlah **46.178.701,31**.
- Beban kapasitas menganggur = **46.660.259,98**.

### 5.11 Laba rugi (K-37, K-44, K-45, K-100, K-83)
- **Beban pokok** = 20.760.882.950,80 + layan 421.758.154,56 + menganggur 46.660.259,98 + rusak 87.242.916,21 + susut 31.240.321,72 + penghapusan 6.817.828,25 + penurunan nilai -98.300.821,68 + klaim ditolak 18.411.670,56 − insentif 150.960.100,00 − klaim rusak 76.176.492,49 = **21.047.576.687,90**. Laba kotor **1.465.629.870,89**.
- **Beban penjualan** = promosi 152.261.118,00 + listing 40.000.000,00 + SDM JUAL 186.552.800,00 + penyusutan JUAL 22.349.813,68 + kerugian piutang -36.841.013,44 + engine 197.570.752,61 = **561.893.470,84**.
- **Beban umum** = tunai 105.060.171,42 + SDM UMUM 213.043.200,00 + penyusutan 1.000.000,00 + imbalan kerja 4.000.000,00 + amortisasi 3.500.000,00 = **326.603.371,42**.
- **Lain-lain** = 10.000.000,00 + 0,00 − provisi 2.000.000,00 = **8.000.000,00**. **Laba usaha = 585.133.028,63**; penyusutan 40.516.480,34; EBITDA 625.649.508,98.
- **Beban keuangan** = kredit investasi 14.500.000,00 + rekening koran 34.465.517,37 + sewa 5.113.955,28 + pembiayaan persediaan 147.403.164,79 − pendapatan bunga 300.000,00 = **201.182.637,44**. Laba sebelum pajak **383.950.391,19**.
- **Pajak**: penghasilan kena pajak kumulatif 1.726.819.456,49; PPh berjalan 379.900.280,43; beban kini **86.229.086,06**; tangguhan 45.000.000,00 − 42.000.000,00 = 3.000.000,00. **Laba bersih = 294.721.305,13**; OCI -6.000.000,00.

### 5.12 PPN, modal kerja, neraca (K-80 sampai K-102)
- PPN keluaran = 22.513.206.558,79 × 0,11 = **2.476.452.721,47**. Dasar non-bahan = umum 105.060.171,42 + pool tunai 193.792.043,74 + promosi 152.261.118,00 + listing 40.000.000,00 + engine 197.570.752,61 = **688.684.085,76**. PPN masukan = (16.353.616.152,12 + 688.684.085,76 + 0,00) × 0,11 × 0,95 = **1.780.920.374,86**. Saldo = 776.560.490,09 + keluaran − masukan − setoran 776.560.490,09 = **695.532.346,61**.
- Utang PPh = -6.328.805,63 + 86.229.086,06 − 150.000.000,00 = **-70.099.719,57**.
- Piutang: reseller 12.286.776.180,41 × 1,11 × 30 ÷ 31 = **13.198.375.703,47**, cadangan 52.793.502,81; proyek special bid 5.046.373.575,54 × 1,11 × 50 ÷ 31 = **9.034.636.562,66**, cadangan 18.069.273,13; system integrator 5.180.056.802,84 × 1,11 × 40 ÷ 31 = **7.419.178.130,52**, cadangan 22.257.534,39.
- Utang usaha = 16.353.616.152,12 × 1,1045 × 30 ÷ 31 = **17.479.905.522,59**; utang lain-lain = dasar non-bahan × 1,1045 × 20 ÷ 31 = **490.742.950,15**; akrual = (umum + pool tunai) × 5 ÷ 31 = **48.201.970,19**.
- Aset modal kerja = piutang 29.652.190.396,65 − cadangan 93.120.310,33 + persediaan (40.063.691.577,29 − 783.566.887,99) + piutang prinsipal 1.127.639.939,90 + uang muka prinsipal 1.000.000.000,00 + uang muka pemasok 40.000.000,00 + dibayar di muka 31.500.000,00 = **71.038.334.715,52**.
- Liabilitas modal kerja = utang usaha + lain-lain + uang muka pelanggan 400.000.000,00 + akrual + THR 0,00 + gaji 84.198.368,41 + BPJS 16.544.619,35 + bonus 125.606.250,00 + imbalan kerja 412.000.000,00 + PPh + PPN + provisi 23.000.000,00 + pembiayaan 17.741.554.055,50 = **37.447.186.363,23**.
- **Aset** = kas 6.396.605.239,74 + modal kerja + aset tetap (1.456.000.000,00 − 421.333.333,33) + AdP 0,00 + hak guna 491.695.900,90 + pajak tangguhan 42.000.000,00 = **79.003.302.522,83**. **Liabilitas** = modal kerja + pinjaman 1.425.000.000,00 + rekening koran 0,00 + sewa 491.509.483,54 = **39.363.695.846,77**. **Ekuitas** = 20.000.000.000,00 + 19.645.606.676,06 + -6.000.000,00 = **39.639.606.676,06**.

### 5.13 Arus kas (K-103, K-71)
- **Operasi** = 294.721.305,13 + penyusutan 40.516.480,34 + pajak tangguhan 3.000.000,00 − laba pelepasan 10.000.000,00 − (71.038.334.715,52 − 88.430.598.289,11) + (37.447.186.363,23 − 48.112.955.048,55) − pengukuran kembali 6.000.000,00 = **7.048.732.673,75**.
- **Investasi** = 150.000.000,00 − 0,00 = **150.000.000,00**. **Pendanaan sebelum revolver** = − angsuran 25.000.000,00 − pokok sewa 19.886.044,72 − dividen 1.000.000.000,00 = **-1.044.886.044,72**.
- Kas sebelum revolver 9.153.846.629,03 lawan kas minimum 3.000.000.000: revolver -2.757.241.389,29. Pendanaan **-3.802.127.434,00**. **Kas akhir** = 3.000.000.000,00 + 3.396.605.239,74 = **6.396.605.239,74**.

## 6. Pemeriksaan sendiri

| Bulan | Aset | Liabilitas + ekuitas | Kas akhir | Kas menurut metode langsung | Pool dasar | Teralokasi + menganggur |
|---|---|---|---|---|---|---|
| Januari | 94.932.751.732,77 | 94.932.751.732,77 | 4.205.467.421,66 | 4.205.467.421,66 | 289.875.910,00 | 289.875.910,00 |
| Februari | 93.182.477.337,02 | 93.182.477.337,02 | 3.000.000.000,00 | 3.000.000.000,00 | 302.175.088,67 | 302.175.088,67 |
| Maret | 79.003.302.522,83 | 79.003.302.522,83 | 6.396.605.239,74 | 6.396.605.239,74 | 303.124.511,23 | 303.124.511,23 |

151 identitas diuji dengan pecahan penuh, semuanya bernilai nol: `tb_awal` lawan `saldo_awal` per akun, neraca, mutasi utang PPh, PPN, pinjaman, saldo laba, dan piutang prinsipal, jam awak lawan trip × jam per trip, insentif per kanal, kas tidak langsung lawan kas langsung, mutasi unit dan saldo Rp per produk, stok akhir sama dengan target, rabat per produk lawan per prinsipal, komponen klaim, pool, dan upah langsung. Akun neraca di baris `AKUN:` berjumlah nol tiap bulan, dan akun laba rugi menurut sifat (tanpa `IDLE`) sama dengan laba bersih kumulatif; keduanya diuji di `tulis.py`.
