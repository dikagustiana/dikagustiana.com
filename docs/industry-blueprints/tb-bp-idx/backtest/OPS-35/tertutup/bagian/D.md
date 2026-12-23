## D. Pembelian, pemasok, dan persediaan

Dimensi `r` (prinsipal) di paket ini berisi dua **pemasok**: `pemasok impor` dan `pemasok lokal`. Kata "prinsipal" di registry dan di pos rincian berarti pemasok.

**K-24 Susut dan penghapusan (unit).** Unit susut (selisih opname) = stok unit **akhir bulan lalu** × persen selisih opname (bearing dan perkakas 0,1%, valve dan kabel 0,1%, bahan kimia 0,2%, alat safety dan suku cadang 0,2%). Unit dihapus (rusak atau usang di gudang) = stok unit akhir bulan lalu × persen penghapusan (diisi langsung di engine: bahan kimia 0,2%, alat safety dan suku cadang 0,1%; dua produk lain kosong).
Input: L3.OPS35.SELISIH_OPNAME_PCT (mengisi L2.E1.SUSUT_PCT; jangan mengisi L2.E1.SUSUT_PCT), L2.E1.HAPUS_PCT (diisi langsung).

**K-25 Rencana pembelian dan stok unit.**
- Hari pengaman **tidak diisi langsung** = hari pengaman dasar (10, 14, 7, 7) + hari stok tambahan untuk mengejar target (hanya valve dan kabel di Februari: 10 hari, untuk proyek; selain itu kosong).
- Target stok akhir (unit) = unit terjual produk **bulan berikut** (K-03) × (hari waktu tunggu + hari siklus pesan + hari pengaman) ÷ hari kalender **bulan itu**. Waktu tunggu: 30, 45, 21, 14 hari; siklus pesan: 30, 30, 14, 21 hari (urutan produk: bearing dan perkakas, valve dan kabel, bahan kimia, alat safety dan suku cadang). Hari waktu tunggu, siklus, dan pengaman memakai isian bulan itu. Contoh bearing dan perkakas Januari: 7.893,19 unit terjual Februari × (30 + 30 + 10) ÷ 31 = 17.823,33 unit.
- Kebutuhan unit layak = unit terjual − unit retur layak + unit dihapus + unit susut + target stok akhir − stok akhir bulan lalu, **minimal nol** (di masukan ini selalu positif, jadi stok akhir sama dengan target).
- Persen selisih terima **tidak diisi langsung** = persen rusak saat terima + persen kurang saat terima (bearing dan perkakas 0,2% + 0,2%; valve dan kabel 0,3% + 0,1%; bahan kimia 0,4% + 0,3%; alat safety dan suku cadang 0,2% + 0,2%).
- Faktor terima = 1 − persen selisih terima (tidak ada susut proses, K-17).
- Unit dibeli = kebutuhan unit layak ÷ faktor terima. Tidak dibulatkan.
- Unit layak masuk stok = unit dibeli × faktor terima (sama dengan kebutuhan unit layak). Unit diklaim saat terima = unit dibeli × persen selisih terima.
- Stok akhir (unit) = stok akhir bulan lalu + unit layak masuk stok − unit terjual + unit retur layak − unit susut − unit dihapus.

Input: L3.OPS35.LEAD_TIME_PRINSIPAL (mengisi L2.E1.LEAD_TIME), L3.OPS35.SIKLUS_PESAN_SKU (mengisi L2.E1.SIKLUS_PESAN), L3.OPS35.HARI_PENGAMAN_DASAR, L3.OPS35.HARI_STOK_TAMBAH (jumlahnya mengisi L2.E1.PENGAMAN), L3.OPS35.RUSAK_TERIMA_PCT, L3.OPS35.KURANG_TERIMA_PCT (jumlahnya mengisi L2.E1.SELISIH_TERIMA_PCT). Jangan mengisi L2.E1.LEAD_TIME, L2.E1.SIKLUS_PESAN, L2.E1.PENGAMAN, dan L2.E1.SELISIH_TERIMA_PCT.
Saldo awal: stok unit per produk (L2.E1.STOK_UNIT di `saldo_awal.csv`: 19.000, 4.000, 54.000, 11.000 unit).

**K-26 Harga perolehan dan nilai pembelian (pembelian dalam USD).**
- Semua produk ditagih dalam USD, baik oleh pemasok impor maupun pemasok lokal. Harga beli dalam USD per unit dan persen bea masuk dan pungutan impor adalah isian yang **sama** dengan yang dipakai landed cost penawaran (K-10): satu isian lapis khusus mengisi keduanya.
- Harga barang per unit = harga USD × **kurs aktual bulan itu** (lapis umum: 16.000, 16.350, 16.200) × (1 + bea masuk dan pungutan). Bea dihitung per produk, tidak dibedakan menurut pemasok.
- Harga beli per unit = harga barang × (1 + skenario bahan) + freight dan asuransi per unit + biaya PPJK dan dokumen per unit. Freight dan PPJK tidak dikalikan kurs, skenario bahan, atau indeks inflasi. Contoh bearing dan perkakas Februari: 12 × 16.350 × 1,05 = 206.010; + 6.000 + 2.500 = 214.510. Di Januari kurs aktual sama dengan kurs penawaran, jadi harga beli sama dengan landed cost penawaran K-10.
- **Selisih kurs dikapitalisasi**: kenaikan kurs aktual di atas kurs penawaran masuk harga beli, jadi masuk persediaan (K-28) dan baru menjadi beban pokok saat barang terjual. Tidak ada laba atau rugi selisih kurs tersendiri di laba rugi (K-09, K-100); hitungan "laba rugi kurs" lapis khusus hanya memo (O.3).
- Nilai pembelian per produk = unit dibeli × harga beli. Dasarnya unit **dibeli** (termasuk yang nanti diklaim), bruto sebelum rabat dan klaim.

Nilai pembelian menambah persediaan (K-28) dan adalah "pembelian barang dagang" yang dipakai PPN masukan (K-81) dan utang usaha (K-91); freight, PPJK, dan bea ikut di dalamnya.
Input: L3.OPS35.HARGA_USD_PEMASOK (mengisi L2.E1.HARGA_USD), L3.OPS35.BEA_PUNGUTAN_PCT (mengisi L2.E1.BEA_PCT), L3.OPS35.FREIGHT_UNIT (mengisi L2.E1.ONGKOS_MASUK), L3.OPS35.PPJK_UNIT (mengisi L2.E1.BIAYA_MASUK_UNIT), L1.1.KURS. Jangan mengisi L2.E1.HARGA_USD, L2.E1.BEA_PCT, L2.E1.ONGKOS_MASUK, dan L2.E1.BIAYA_MASUK_UNIT.

**K-27 Pengurang nilai persediaan dari pemasok.** Tiga pos, per produk, semuanya mengurangi nilai persediaan pada bulan itu:
- Persen rabat per pemasok diisi langsung di lapis khusus (pemasok impor 1,5%, pemasok lokal 1%).
- Rabat pembelian per produk = nilai pembelian produk (K-26) × jumlah atas pemasok dari (porsi pembelian produk itu dari pemasok × persen rabat pemasok itu). Contoh bearing dan perkakas: 0,8 × 1,5% + 0,2 × 1% = 1,4%.
- Klaim saat terima = unit diklaim saat terima (K-25) × harga beli per unit (K-26) **di luar biaya proses sendiri**. Biaya proses sendiri per unit tidak ditagihkan ke pemasok, jadi dikeluarkan lebih dulu dari harga beli. Di paket ini biaya proses sendiri kosong (nol, K-17), jadi dasarnya harga beli penuh, termasuk bea, freight, PPJK, dan selisih kurs.
- Kompensasi penurunan harga = stok unit akhir **bulan lalu** × kompensasi per unit stok. Di masukan ini hanya alat safety dan suku cadang di Maret (8.000 per unit).

Porsi pembelian per produk: bearing dan perkakas 80% pemasok impor dan 20% pemasok lokal; valve dan kabel 100% pemasok impor; bahan kimia 50% dan 50%; alat safety dan suku cadang 100% pemasok lokal.
Input: L2.E1.PORSI_PRINSIPAL, L2.E1.PP_UNIT (keduanya diisi langsung), L3.OPS35.RABAT_PRINSIPAL_PCT (mengisi L2.E1.RABAT_BELI_PCT; jangan mengisi L2.E1.RABAT_BELI_PCT).

**K-28 Persediaan: rata-rata tertimbang bulanan.** Per produk:
- Biaya rata-rata per unit = (saldo Rp akhir bulan lalu + nilai pembelian − klaim saat terima − rabat − kompensasi) ÷ (stok unit akhir bulan lalu + unit layak masuk stok).
- Beban pokok barang terjual = (unit terjual − unit retur, seluruh retur) × biaya rata-rata.
- Beban barang rusak dari retur = unit retur rusak × biaya rata-rata.
- Beban susut dan selisih persediaan = unit susut × biaya rata-rata.
- Penghapusan persediaan = unit dihapus × biaya rata-rata.
- Saldo akhir Rp = saldo akhir bulan lalu + nilai pembelian − klaim saat terima − rabat − kompensasi − beban pokok barang terjual − beban barang rusak dari retur − beban susut − penghapusan. Hasilnya sama dengan stok unit akhir × biaya rata-rata.

Biaya gudang dan layan (K-34) **tidak** dikapitalisasi ke persediaan. Saldo awal: saldo Rp per produk (L2.E1.SALDO_DAGANG) dan stok unit per produk (L2.E1.STOK_UNIT).

**K-28a Penyisihan penurunan nilai persediaan.**
- Porsi stok berisiko **tidak diisi langsung** = porsi nilai stok yang melewati batas umur (6%, 10%, 5%, 12%; tanpa batas atas).
- Saldo penyisihan per produk = saldo persediaan Rp akhir bulan itu (K-28) × porsi stok berisiko × persen selisih biaya terhadap nilai realisasi bersih (25%, 30%, 40%, 35%).
- Beban penurunan nilai bulan itu = jumlah saldo penyisihan semua produk akhir bulan itu − jumlah saldo penyisihan akhir bulan lalu (boleh negatif = pemulihan; di masukan ini negatif di ketiga bulan karena saldo persediaan turun). Beban ini masuk beban pokok penjualan (K-37) dan nonkas. Persediaan di neraca disajikan setelah dikurangi penyisihan (K-94).

Input: L3.OPS35.PORSI_UMUR_LAMA (mengisi L2.E1.USANG_PCT), L3.OPS35.NRV_POTONGAN (mengisi L2.E1.NRV_POTONG_PCT). Jangan mengisi L2.E1.USANG_PCT dan L2.E1.NRV_POTONG_PCT.
Saldo awal: L2.E1.PENYISIHAN_SALDO per produk.

**K-28b Insentif dan klaim barang rusak (pengurang beban pokok).**
- Insentif pemasok = unit terjual produk (K-10, **sebelum** retur) × insentif per unit terjual (diisi langsung di engine: bearing dan perkakas 3.000, valve dan kabel 12.000; dua produk lain kosong).
- Klaim barang rusak = beban barang rusak dari retur (K-28) × porsi barang rusak yang dapat diklaim ke pemasok (diisi langsung di engine: 70%, 80%, 30%, 50%).

Keduanya mengurangi beban pokok penjualan (K-37) bulan itu; keduanya tidak mengurangi nilai persediaan.
Input: L2.E1.INSENTIF_UNIT, L2.E1.KLAIM_RUSAK_PCT (keduanya diisi langsung).

**K-28c Klaim terhitung per pemasok, klaim ditolak, piutang pemasok, dan uang muka pemasok.**
- Klaim terhitung per pemasok = jumlah atas produk dari [(klaim saat terima + klaim barang rusak + insentif + kompensasi) produk itu × porsi pembelian produk itu dari pemasok] + [jumlah atas produk dari (nilai pembelian × porsi pembelian dari pemasok)] × persen rabat pemasok itu. Jadi bagian rabat dihitung dengan persen rabat pemasok sendiri, sedangkan pos lain dibagi menurut porsi pembelian.
- Klaim ditolak = klaim terhitung × persen klaim ditolak pemasok itu (diisi langsung di engine: pemasok impor 3%, pemasok lokal 5%). Jumlah klaim ditolak semua pemasok **menambah** beban pokok penjualan (K-37). Rabat, klaim, dan insentif yang sudah dicatat tidak dikoreksi.
- Saldo piutang klaim pemasok = (klaim terhitung − klaim ditolak) × hari tagih klaim ÷ hari kalender (diisi langsung di engine: pemasok impor 60 hari, pemasok lokal 30 hari). Saldo ini dihitung ulang setiap bulan; perubahannya dari bulan lalu adalah arus kas operasi.
- Uang muka atau LC kepada pemasok **tidak diisi langsung di engine**; lapis khusus mengisinya sebagai **saldo akhir bulan** (pemasok impor 900, 1.300, 700 juta; pemasok lokal 100 juta setiap bulan). Perubahannya arus kas operasi. Uang muka ini **berbeda** dari uang muka pemasok lapis umum (K-93).

Piutang pemasok dan uang muka pemasok engine adalah "aset operasi lain engine" (K-95).
Input: L2.E1.TOLAK_PCT, L2.E1.HARI_TAGIH_KLAIM (keduanya diisi langsung), L3.OPS35.UANG_MUKA_PEMASOK (mengisi L2.E1.UM_PRINSIPAL; jangan mengisi L2.E1.UM_PRINSIPAL).
Saldo awal: L2.E1.PIUTANG_PRINSIPAL per pemasok (pemasok impor 180 juta, pemasok lokal 40 juta); L2.E1.UM_PRINSIPAL per pemasok (800 juta dan 100 juta).

**K-28d Pembiayaan persediaan (pinjaman modal kerja stok).** Saldo pinjaman modal kerja stok = jumlah atas produk dari (saldo persediaan Rp akhir bulan itu, K-28, **sebelum** penyisihan × porsi stok dibiayai). Porsi dibiayai hanya bearing dan perkakas (40%) dan valve dan kabel (50%); dua produk lain kosong. Bunga = saldo pinjaman **akhir bulan lalu** × suku bunga tahunan (10,5%) ÷ 12 (Januari: 3.152.744.800 × 10,5% ÷ 12 = 27.586.517). Bunga dibayar tunai bulan itu dan disajikan di beban keuangan (K-100). Saldo pinjaman ini adalah liabilitas operasi lain engine (K-96): perubahannya arus kas **operasi**, bukan pendanaan, dan ia **bukan** fasilitas pinjaman lapis umum (K-70, K-71).
Input: L3.OPS35.PORSI_STOK_DIBIAYAI (mengisi L2.E1.PORSI_DIBIAYAI), L3.OPS35.BUNGA_MODAL_KERJA (mengisi L2.E1.BUNGA_STOK_PCT). Jangan mengisi L2.E1.PORSI_DIBIAYAI dan L2.E1.BUNGA_STOK_PCT.
Saldo awal: L2.E1.SALDO_PEMBIAYAAN (3.152.744.800).

---

