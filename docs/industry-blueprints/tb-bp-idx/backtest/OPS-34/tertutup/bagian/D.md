## D. Pembelian, prinsipal, dan persediaan

**K-24 Susut dan penghapusan (unit).** Unit susut (selisih opname) = stok unit **akhir bulan lalu** × persen selisih opname (suku cadang 0,3%; unit baru dan bekas kosong). Unit dihapus (rusak atau usang di gudang) = stok unit akhir bulan lalu × persen penghapusan (suku cadang 0,2%, diisi langsung di engine; unit baru dan bekas kosong).
Input: L3.OPS34.SELISIH_OPNAME_PCT (mengisi L2.E1.SUSUT_PCT; jangan mengisi L2.E1.SUSUT_PCT), L2.E1.HAPUS_PCT (diisi langsung).

**K-25 Rencana pembelian dan stok unit.**
- Hari pengaman **tidak diisi langsung** = hari pengaman dasar (unit baru 7, unit bekas 10, suku cadang 10) + hari stok tambahan untuk mengejar target (hanya unit baru: 0, 5, 0; produk lain kosong).
- Target stok akhir (unit) = unit terjual produk **bulan berikut** (K-03) × (hari waktu tunggu + hari siklus pesan + hari pengaman) ÷ hari kalender **bulan itu**. Waktu tunggu: unit baru 14, unit bekas 7, suku cadang 10 hari; siklus pesan 7 hari untuk ketiganya. Hari waktu tunggu, siklus, dan pengaman memakai isian bulan itu. Contoh unit baru Januari: 58,52 unit terjual Februari × (14 + 7 + 7 + 0) ÷ 31 = 52,86 unit.
- Kebutuhan unit layak = unit terjual − unit retur layak + unit dihapus + unit susut + target stok akhir − stok akhir bulan lalu, **minimal nol**.
- Persen selisih terima **tidak diisi langsung** = persen rusak saat terima + persen kurang saat terima (unit baru 0,2% + 0; suku cadang 0,3% + 0,2%; unit bekas kosong).
- Faktor terima = 1 − persen selisih terima (tidak ada susut proses, K-17a).
- Unit dibeli = kebutuhan unit layak ÷ faktor terima. Tidak dibulatkan (unit mobil boleh pecahan).
- Unit layak masuk stok = unit dibeli × faktor terima (sama dengan kebutuhan unit layak). Unit diklaim saat terima = unit dibeli × persen selisih terima.
- Stok akhir (unit) = stok akhir bulan lalu + unit layak masuk stok − unit terjual + unit retur layak − unit susut − unit dihapus.

Unit bekas "dibeli" dari tukar tambah dengan cara yang sama; tidak ada prinsipal untuk unit bekas (K-27).
Input: L3.OPS34.LEAD_TIME_PRINSIPAL (mengisi L2.E1.LEAD_TIME), L3.OPS34.SIKLUS_PESAN_SKU (mengisi L2.E1.SIKLUS_PESAN), L3.OPS34.HARI_PENGAMAN_DASAR, L3.OPS34.HARI_STOK_TAMBAH (jumlahnya mengisi L2.E1.PENGAMAN), L3.OPS34.RUSAK_TERIMA_PCT, L3.OPS34.KURANG_TERIMA_PCT (jumlahnya mengisi L2.E1.SELISIH_TERIMA_PCT). Jangan mengisi L2.E1.LEAD_TIME, L2.E1.SIKLUS_PESAN, L2.E1.PENGAMAN, dan L2.E1.SELISIH_TERIMA_PCT.
Saldo awal: stok unit per produk (L2.E1.STOK_UNIT di `saldo_awal.csv`: 55 unit baru, 13 unit bekas, 7.000 butir suku cadang).

**K-26 Harga perolehan dan nilai pembelian.**
- Harga perolehan dasar per unit = harga faktur prinsipal untuk unit baru (212 juta Januari, 215 juta Februari dan Maret), nilai appraisal tukar tambah untuk unit bekas (128 juta), dan harga beli suku cadang (72.000 per butir).
- Biaya masuk per unit **tidak diisi langsung** = jam pemeriksaan sebelum serah terima (PDI) × biaya teknisi per jam PDI + biaya rekondisi per unit + selisih BBN per unit. Selisih BBN = biaya BBN aktual − biaya BBN yang sudah termasuk harga jual (OTR); hanya selisih ini yang dikapitalisasi, BBN yang termasuk harga jual tidak menjadi biaya dan tidak menjadi pendapatan terpisah. Di masukan ini: unit baru 3 jam × 80.000 + 0 + (24,8 juta − 24,5 juta) = 540.000; unit bekas 2 jam × 80.000 + 4,5 juta + (3 juta − 3 juta) = 4.660.000; suku cadang nol.
- Harga beli per unit = harga perolehan dasar × (1 + skenario bahan) + ongkos masuk per unit (diisi langsung di engine: unit baru 1,2 juta, unit bekas 300.000, suku cadang 1.500) + biaya masuk per unit. Tidak diindeks inflasi. Contoh unit baru Januari: 212.000.000 + 1.200.000 + 540.000 = 213.740.000.
- Nilai pembelian per produk = unit dibeli × harga beli. Dasarnya unit **dibeli** (termasuk yang nanti diklaim), bruto sebelum rabat dan klaim. Biaya PDI, rekondisi, dan selisih BBN ikut dalam nilai pembelian ini.

Nilai pembelian menambah persediaan (K-28) dan adalah "pembelian barang dagang" yang dipakai PPN masukan (K-81) dan utang usaha (K-91); karena biaya masuk ada di dalamnya, PDI, rekondisi, dan selisih BBN juga ikut dasar PPN masukan dan utang usaha.
Input: L3.OPS34.HARGA_PEROLEHAN (mengisi L2.E1.HARGA_LOKAL), L3.OPS34.JAM_PDI, L3.OPS34.TARIF_PDI_JAM, L3.OPS34.REKONDISI_UNIT, L3.OPS34.BBN_AKTUAL_UNIT, L3.OPS34.BBN_DALAM_OTR_UNIT (hasilnya mengisi L2.E1.BIAYA_MASUK_UNIT), L2.E1.ONGKOS_MASUK (diisi langsung). Jangan mengisi L2.E1.HARGA_LOKAL dan L2.E1.BIAYA_MASUK_UNIT.

**K-27 Pengurang nilai persediaan dari prinsipal.** Tiga pos, per produk, semuanya mengurangi nilai persediaan pada bulan itu:
- Persen rabat per prinsipal **tidak diisi langsung** = pencapaian target beli prinsipal itu × tarif rabat atas pencapaian target. Di masukan ini: ATPM utama 1,05 × 1,5% = 1,575%; ATPM pendukung 0,9 × 1% = 0,9%.
- Rabat pembelian per produk = nilai pembelian produk (K-26) × jumlah atas prinsipal dari (porsi pembelian produk itu dari prinsipal × persen rabat prinsipal itu).
- Klaim saat terima = unit diklaim saat terima (K-25) × harga beli per unit (K-26) **di luar biaya proses sendiri**. Biaya proses sendiri per unit tidak ditagihkan ke prinsipal, jadi dikeluarkan lebih dulu dari harga beli. Di paket ini biaya proses sendiri kosong (nol, K-17a), jadi dasarnya harga beli penuh, termasuk ongkos masuk dan biaya masuk (PDI, rekondisi, selisih BBN).
- Kompensasi penurunan harga (price protection) = stok unit akhir **bulan lalu** × kompensasi per unit stok. Di masukan ini hanya unit baru di Februari (1,5 juta per unit), saat harga faktur prinsipal naik.

Porsi pembelian per produk: unit baru 100% ATPM utama; suku cadang 70% ATPM utama dan 30% ATPM pendukung; unit bekas tidak punya prinsipal (porsi kosong), jadi tidak ada rabat, kompensasi, atau bagian klaim untuk unit bekas.
Input: L2.E1.PORSI_PRINSIPAL, L2.E1.PP_UNIT (keduanya diisi langsung), L3.OPS34.CAPAI_TARGET, L3.OPS34.TARIF_RABAT_TARGET (hasilnya mengisi L2.E1.RABAT_BELI_PCT; jangan mengisi L2.E1.RABAT_BELI_PCT).

**K-28 Persediaan: rata-rata tertimbang bulanan.** Per produk:
- Biaya rata-rata per unit = (saldo Rp akhir bulan lalu + nilai pembelian − klaim saat terima − rabat − kompensasi) ÷ (stok unit akhir bulan lalu + unit layak masuk stok).
- Beban pokok barang terjual = (unit terjual − unit retur, seluruh retur) × biaya rata-rata.
- Beban barang rusak dari retur = unit retur rusak × biaya rata-rata.
- Beban susut dan selisih persediaan = unit susut × biaya rata-rata.
- Penghapusan persediaan = unit dihapus × biaya rata-rata.
- Saldo akhir Rp = saldo akhir bulan lalu + nilai pembelian − klaim saat terima − rabat − kompensasi − beban pokok barang terjual − beban barang rusak dari retur − beban susut − penghapusan. Hasilnya sama dengan stok unit akhir × biaya rata-rata.

Biaya gudang dan layan (K-34) **tidak** dikapitalisasi ke persediaan. Saldo awal: saldo Rp per produk (L2.E1.SALDO_DAGANG) dan stok unit per produk (L2.E1.STOK_UNIT).

**K-28a Penyisihan penurunan nilai persediaan.**
- Porsi stok berisiko **tidak diisi langsung** = porsi nilai stok yang melewati batas umur (unit baru 5%, unit bekas 15%, suku cadang 8%; tanpa batas atas).
- Saldo penyisihan per produk = saldo persediaan Rp akhir bulan itu (K-28) × porsi stok berisiko × persen selisih biaya terhadap nilai realisasi bersih (unit baru 5%, unit bekas 10%, suku cadang 30%).
- Beban penurunan nilai bulan itu = jumlah saldo penyisihan semua produk akhir bulan itu − jumlah saldo penyisihan akhir bulan lalu (boleh negatif = pemulihan; di masukan ini negatif di ketiga bulan karena stok turun). Beban ini masuk beban pokok penjualan (K-37) dan nonkas. Persediaan di neraca disajikan setelah dikurangi penyisihan (K-94).

Input: L3.OPS34.PORSI_UMUR_LAMA (mengisi L2.E1.USANG_PCT), L3.OPS34.NRV_POTONGAN (mengisi L2.E1.NRV_POTONG_PCT). Jangan mengisi L2.E1.USANG_PCT dan L2.E1.NRV_POTONG_PCT.
Saldo awal: L2.E1.PENYISIHAN_SALDO per produk.

**K-28b Insentif dan klaim barang rusak (pengurang beban pokok).**
- Insentif prinsipal = unit terjual produk (K-10, **sebelum** retur) × insentif per unit terjual. Di masukan ini hanya unit baru (2,5 juta per unit).
- Klaim barang rusak = beban barang rusak dari retur (K-28) × porsi barang rusak yang dapat diklaim ke prinsipal (suku cadang 50%, diisi langsung di engine).

Keduanya mengurangi beban pokok penjualan (K-37) bulan itu; keduanya tidak mengurangi nilai persediaan.
Input: L3.OPS34.INSENTIF_TARGET_UNIT (mengisi L2.E1.INSENTIF_UNIT; jangan mengisi L2.E1.INSENTIF_UNIT), L2.E1.KLAIM_RUSAK_PCT (diisi langsung).

**K-28c Klaim terhitung per prinsipal, klaim ditolak, piutang prinsipal, dan uang muka prinsipal.**
- Klaim terhitung per prinsipal = jumlah atas produk dari [(klaim saat terima + klaim barang rusak + insentif + kompensasi) produk itu × porsi pembelian produk itu dari prinsipal] + [jumlah atas produk dari (nilai pembelian × porsi pembelian dari prinsipal)] × persen rabat prinsipal itu. Jadi bagian rabat dihitung dengan persen rabat prinsipal sendiri, sedangkan pos lain dibagi menurut porsi pembelian. Jam garansi bengkel (K-17) **tidak** termasuk di sini.
- Klaim ditolak = klaim terhitung × persen klaim ditolak prinsipal itu (diisi langsung di engine: ATPM utama 2%, ATPM pendukung 5%). Jumlah klaim ditolak semua prinsipal **menambah** beban pokok penjualan (K-37). Rabat, klaim, dan insentif yang sudah dicatat tidak dikoreksi.
- Saldo piutang klaim prinsipal = (klaim terhitung − klaim ditolak) × hari tagih klaim ÷ hari kalender (ATPM utama 30 hari, ATPM pendukung 45 hari). Saldo ini dihitung ulang setiap bulan; perubahannya dari bulan lalu adalah arus kas operasi.
- Uang muka kepada prinsipal diisi langsung sebagai **saldo akhir bulan** (ATPM utama 500, 600, 400 juta; ATPM pendukung kosong = nol). Perubahannya arus kas operasi.

Piutang prinsipal dan uang muka prinsipal adalah "aset operasi lain engine" (K-95).
Input: L2.E1.TOLAK_PCT, L2.E1.UM_PRINSIPAL (keduanya diisi langsung), L3.OPS34.HARI_TAGIH (mengisi L2.E1.HARI_TAGIH_KLAIM; jangan mengisi L2.E1.HARI_TAGIH_KLAIM).
Saldo awal: L2.E1.PIUTANG_PRINSIPAL per prinsipal (ATPM utama 340 juta, ATPM pendukung 8 juta); L2.E1.UM_PRINSIPAL per prinsipal (500 juta dan nol).

**K-28d Pembiayaan persediaan (wholesale financing).** Saldo utang pembiayaan persediaan = jumlah atas produk dari (saldo persediaan Rp akhir bulan itu, K-28, **sebelum** penyisihan × porsi dibiayai). Porsi dibiayai hanya untuk unit baru (80%). Bunga = saldo utang pembiayaan **akhir bulan lalu** × suku bunga tahunan (9%) ÷ 12 (Januari: 9.152 juta × 9% ÷ 12 = 68,64 juta). Bunga dibayar tunai bulan itu dan disajikan di beban keuangan (K-100). Saldo utang pembiayaan adalah liabilitas operasi lain engine (K-96): perubahannya arus kas **operasi**, bukan pendanaan.
Input: L3.OPS34.PORSI_WHOLESALE (mengisi L2.E1.PORSI_DIBIAYAI), L3.OPS34.BUNGA_WHOLESALE (mengisi L2.E1.BUNGA_STOK_PCT). Jangan mengisi L2.E1.PORSI_DIBIAYAI dan L2.E1.BUNGA_STOK_PCT.
Saldo awal: L2.E1.SALDO_PEMBIAYAAN (9.152 juta).

---

