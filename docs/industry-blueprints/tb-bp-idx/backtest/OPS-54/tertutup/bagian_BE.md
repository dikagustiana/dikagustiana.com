## B. Tenaga, volume hari-inspektur, dan pendapatan

Satuan "layanan" engine di paket ini adalah **hari-inspektur** (satu inspektur bertugas satu hari untuk satu penugasan). Hitungan volume dan pendapatan per lini jasa (`p`) dan jenis penugasan (`c`); hitungan jam per peran (`r`); hitungan alat per peralatan uji (`s`). Orang, hari-inspektur, dan jam boleh pecahan; tidak ada pembulatan di langkah mana pun.

**K-10 Tenaga langsung per peran dan jam tersedia.** Per peran:
- Orang bulanan peran = jumlah orang kelompok LANGSUNG (K-50) × porsi peran. Porsi semua peran seharusnya berjumlah 1; bila tidak, hitungan tetap memakai porsi apa adanya (hanya memunculkan cek, memo).
- Pekerja harian dan pengganti peran diisi langsung (orang).
- Hari hadir per orang = hari kerja bulan itu (K-05) − hari tidak hadir per orang peran itu.
- Jam tersedia reguler = (orang bulanan peran + pekerja harian peran) × jam kerja per orang per hari × hari hadir per orang.
- Jam kapasitas = jam tersedia reguler + jam lembur terencana peran itu. Jam lembur di sini **hanya menambah kapasitas**; biaya lembur dihitung lewat persen lembur di K-51 dan tidak bergantung pada jam ini.
- Jam pekerja harian = pekerja harian peran × jam kerja per orang per hari × hari hadir per orang. Angka ini dasar upah harian (K-52).

Jam tersedia reguler setiap peran adalah **pembagi** di K-21 dan wajib tidak nol.
Input: L2.E8.PORSI_PERAN, L2.E8.HC_HARIAN_R, L2.E8.JAM_SHIFT, L2.E8.HARI_ABSEN, L2.E8.JAM_LEMBUR, L1.1.HARI_LIBUR.

**K-11 Peralatan uji.** Per peralatan: jam alat tersedia = jumlah unit × jam operasi per unit per hari × hari kerja bulan itu × (1 − porsi waktu henti). Jam alat tersedia **tidak membatasi volume dan tidak menimbulkan biaya**; ia hanya dipakai utilisasi alat dan cek kapasitas alat (memo). Jam alat yang dibutuhkan per lini jasa dihitung di K-22 dan menjadi dasar alokasi pool.
Input: L2.E8.UNIT_ALAT, L2.E8.JAM_OPERASI_ALAT, L2.E8.HENTI_ALAT_PCT.

**K-11a Shift tambahan.** Engine E8 **tidak punya** blok shift: tidak ada shift dasar, shift cadangan, biaya shift, atau pembulatan ke atas. Kapasitas orang hanya dari jam kapasitas (K-10). Jam dibutuhkan yang melebihi kapasitas tidak dibatasi dan tidak menimbulkan biaya tambahan; ia hanya memunculkan cek kapasitas (memo).

**K-12 Volume hari-inspektur.** Volume **tidak diisi langsung**; ia dihitung dari penugasan. Per lini jasa × jenis penugasan:
1. Permintaan (hari-inspektur) = penugasan diterima × hari-inspektur per penugasan lini itu. "Penugasan diterima" adalah **seluruh** permintaan yang masuk, termasuk yang kemudian ditolak.
2. Hari-inspektur ditolak = penugasan ditolak karena inspektur tidak tersedia × hari-inspektur per penugasan lini itu.
3. Volume dilayani dan ditagih = permintaan − hari-inspektur ditolak.
4. Volume setelah skenario = volume dilayani dan ditagih × (1 + skenario volume). Inilah "unit terjual" lapis umum (per jenis penugasan: jumlah atas lini).
5. Volume dikerjakan tanpa tagihan diisi langsung **dalam hari-inspektur** (bukan dalam penugasan) dan tidak terkena skenario volume.

Per lini jasa (jumlah atas jenis penugasan):
- unit ditagih = jumlah volume setelah skenario (butir 4);
- unit tanpa tagihan = jumlah volume dikerjakan tanpa tagihan (butir 5);
- **unit dikerjakan** = unit ditagih + unit tanpa tagihan.

Pendapatan memakai unit ditagih; jam, bahan, perjalanan dinas, dan subkontraktor memakai unit dikerjakan. Volume tidak dibatasi kapasitas orang atau alat.
Input: L3.OPS54.PENUGASAN, L3.OPS54.HARI_PER_PENUGASAN, L3.OPS54.PENUGASAN_TOLAK (hasilnya mengisi L2.E8.PERMINTAAN dan L2.E8.TOLAK_UNIT; jangan mengisi keduanya), L2.E8.VOL_TAK_TAGIH.

**K-13 Tarif dan pendapatan kotor.** Pendapatan diakui pada bulan hari-inspektur dikerjakan. Per lini jasa × jenis penugasan:
- Harga per hari-inspektur = tarif per hari-inspektur + jam tunggu tertagih per hari (per lini) × tarif tunggu per jam (per lini × jenis penugasan).
- Harga setelah skenario = harga per hari-inspektur × (1 + skenario harga). Skenario mengenai seluruh harga, termasuk bagian tunggu tertagih.
- Pendapatan kotor = volume setelah skenario (K-12 butir 4) × harga setelah skenario.

Input: L3.OPS54.TARIF_HARI, L3.OPS54.JAM_TUNGGU_TAGIH, L3.OPS54.TARIF_TUNGGU_JAM (hasilnya mengisi L2.E8.HARGA; jangan mengisi L2.E8.HARGA).

**K-14 Diskon kontrak dan potongan keterlambatan laporan.** Per lini jasa × jenis penugasan:
- Diskon kontrak = pendapatan kotor × persen diskon kontrak.
- Potongan keterlambatan laporan (potongan SLA) = (pendapatan kotor − diskon kontrak) × persen potongan. Potongan ini dihitung **setelah** diskon kontrak.

Keduanya mengurangi pendapatan.
Input: L2.E8.DISKON_PCT, L3.OPS54.POTONGAN_SLA_L3 (mengisi L2.E8.POTONGAN_SLA_PCT; jangan mengisi L2.E8.POTONGAN_SLA_PCT).

**K-15 Pendapatan penagihan ulang biaya perjalanan.** Per lini jasa = biaya perjalanan dinas lini itu (K-26, sudah diindeks) × porsi biaya dinas yang ditagihkan × (unit ditagih ÷ unit dikerjakan lini itu, K-12). Jadi hanya perjalanan untuk hari-inspektur yang **ditagih** yang ditagihkan ulang; perjalanan untuk pekerjaan tanpa tagihan tetap menjadi beban (K-26) tetapi tidak ditagihkan. Bila unit dikerjakan nol, pos ini nol. Di masukan ini faktor itu di bawah 1 hanya untuk `pengujian tanpa rusak`, satu-satunya lini yang punya pekerjaan tanpa tagihan. Diakui pada bulan yang sama dan dianggap **diterima tunai** bulan itu: tidak menimbulkan piutang dan tidak ikut aset kontrak. Seluruhnya kena PPN keluaran (K-80). Bukan dasar komisi (K-41) dan tidak mengurangi biaya perjalanan dinas di beban pokok.
Input: L3.OPS54.DINAS_TAGIH_PCT (mengisi L2.E8.TAGIH_DINAS_PCT; jangan mengisi L2.E8.TAGIH_DINAS_PCT).

**K-16 Pendapatan neto dan pendapatan bersih di laporan.** Pendapatan neto per lini jasa × jenis penugasan = pendapatan kotor − diskon kontrak − potongan keterlambatan laporan. Pendapatan neto per jenis penugasan (jumlah atas lini) adalah dasar komisi lapis umum (K-41), dasar aset kontrak, dan dasar pengakuan dari uang muka (K-19). Pendapatan bersih di laporan = jumlah pendapatan neto semua lini dan jenis penugasan + jumlah pendapatan penagihan ulang biaya perjalanan semua lini (K-15). Tidak ada penjualan internal (K-17).

**K-17 Blok dan isian yang tidak dipakai.** Semuanya netral bila kosong:
- porsi penjualan ke engine lain (jenis penugasan internal);
- harga bahan dalam valuta asing.

Input (semuanya kosong): L2.E8.PORSI_INTERNAL, L2.E8.HARGA_USD.

**K-18 Beban penjualan khusus engine.** Nominal rupiah per jenis penugasan per bulan (mis. biaya tender atau jasa perantara), diisi langsung dan tidak diindeks. Disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tetapi tidak masuk akrual (K-66).
Input: L2.E8.BEBAN_JUAL_LAIN.

**K-19 Aset kontrak, uang muka kontrak, dan dasar tagihan.** Per jenis penugasan, berurutan:
1. **Aset kontrak (pekerjaan selesai belum ditagih)**, saldo akhir bulan = pendapatan neto jenis penugasan itu bulan itu (K-16) × hari pekerjaan selesai belum ditagih ÷ hari kalender. Saldo dihitung ulang tiap bulan.
2. **Uang muka kontrak diterima** diisi per bulan (nominal). Uang itu diterima tunai pada bulan diisi dan menambah liabilitas kontrak sebesar nominalnya (tanpa PPN). PPN keluaran atasnya terutang pada bulan yang sama (butir 6).
3. **Pendapatan diakui dari uang muka** bulan itu = yang **lebih kecil** antara (saldo liabilitas kontrak akhir bulan lalu + uang muka kontrak diterima bulan itu) dan pendapatan neto jenis penugasan itu bulan itu.
4. **Liabilitas kontrak (pendapatan diterima di muka)**, saldo akhir = saldo akhir bulan lalu + uang muka kontrak diterima − pendapatan diakui dari uang muka.
5. **Dasar tagihan** bulan itu = pendapatan neto jenis penugasan − (aset kontrak akhir bulan itu − aset kontrak akhir bulan lalu) − pendapatan diakui dari uang muka. Angka ini boleh negatif dan tidak dibatasi nol.
6. **Dasar PPN keluaran** bulan itu = dasar tagihan (butir 5) + uang muka kontrak diterima bulan itu (butir 2). Porsi kena PPN baru dikalikan di K-80.

Dasar piutang usaha (K-90) adalah dasar tagihan saja (butir 5), tanpa uang muka diterima; dasar PPN keluaran (K-80) adalah butir 6. Keduanya bukan pendapatan neto. Pendapatan yang diakui dari uang muka tidak menimbulkan piutang dan tidak kena PPN lagi saat diakui, karena PPN-nya sudah terutang saat uangnya diterima. **Saldo pembuka uang muka kontrak (31 Des 2026) dianggap sudah dipungut PPN-nya sebelum horizon**: ia tidak pernah masuk dasar PPN keluaran, baik di Januari maupun saat diakui sebagai pendapatan. Aset kontrak semua jenis penugasan masuk "aset operasi lain engine" (K-95); liabilitas kontrak semua jenis penugasan masuk "liabilitas operasi lain engine" (K-96). Uang muka kontrak di sini terpisah dari uang muka pelanggan lapis umum (K-93); jangan mencatat uang yang sama di dua tempat.
Input: L2.E8.HARI_BELUM_TAGIH, L2.E8.UM_KONTRAK_TERIMA.
Saldo awal: L2.E8.ASET_BELUM_TAGIH dan L2.E8.PDPT_MUKA per jenis penugasan (dua-duanya wajib diisi selaras neraca pembuka; yang tidak ada diisi nol).

---

## C. Jam kerja dan biaya langsung layanan

Semua biaya di bagian ini memakai **unit dikerjakan** per lini jasa (K-12), dan seluruhnya menjadi beban pokok bulan itu (K-37).

**K-20 Jam orang per hari-inspektur dan porsi jam tidak tertagih.**
- Jam orang per hari-inspektur, per lini jasa × peran = jam lapangan per hari-inspektur + (jam penyusunan laporan per penugasan + jam review laporan per penugasan) ÷ hari-inspektur per penugasan lini itu.
- Porsi revisi per lini jasa = jam revisi per laporan ÷ (jumlah jam penyusunan semua peran + jumlah jam review semua peran, lini itu).
- Porsi tunggu dan perjalanan tidak tertagih per lini jasa = porsi hari perjalanan + porsi jam tunggu tidak tertagih.
- Porsi mutu dan penyeliaan tidak tertagih per lini jasa diisi langsung.

Ketiga porsi itu dikenakan pada **seluruh** jam orang per hari-inspektur (jam lapangan + bagian penyusunan dan review), bukan hanya pada jam penyusunan dan review. Hari-inspektur per penugasan dan jumlah jam penyusunan + review per lini adalah pembagi dan wajib tidak nol di setiap lini jasa.
Input: L3.OPS54.JAM_LAPANGAN_HARI, L3.OPS54.JAM_PENYUSUNAN, L3.OPS54.JAM_REVIEW, L3.OPS54.HARI_PER_PENUGASAN (hasilnya mengisi L2.E8.JAM_UNIT), L3.OPS54.JAM_REVISI (hasilnya mengisi L2.E8.ULANG_PCT), L3.OPS54.PORSI_PERJALANAN, L3.OPS54.TUNGGU_TAK_TAGIH_PCT (hasilnya mengisi L2.E8.TUNGGU_PCT), L2.E8.QC_PCT. Jangan mengisi L2.E8.JAM_UNIT, L2.E8.ULANG_PCT, dan L2.E8.TUNGGU_PCT.

**K-21 Jam dibutuhkan per peran, utilisasi, dan porsi kapasitas terserap.** Per peran, dijumlahkan atas lini jasa:
- Jam tertagih = unit ditagih lini × jam orang per hari-inspektur (lini × peran).
- Jam pekerjaan tanpa tagihan = unit tanpa tagihan lini × jam orang per hari-inspektur.
- Jam revisi = unit dikerjakan lini × jam orang per hari-inspektur × porsi revisi lini.
- Jam mutu dan penyeliaan = unit dikerjakan lini × jam orang per hari-inspektur × porsi mutu lini.
- Jam tunggu dan perjalanan = unit dikerjakan lini × jam orang per hari-inspektur × porsi tunggu dan perjalanan lini.
- **Jam dibutuhkan** peran = jumlah kelima angka di atas.

Lalu:
- Utilisasi total peran = jam dibutuhkan peran ÷ jam tersedia **reguler** peran (K-10, tanpa jam lembur). Nilainya boleh di atas 1.
- **Utilisasi peran penentu** = utilisasi total yang **terbesar** di antara semua peran.
- **Porsi kapasitas orang terserap** = min(1; jumlah jam dibutuhkan semua peran ÷ jumlah jam **kapasitas** semua peran (K-10, termasuk jam lembur)).

Jadi ada dua ukuran yang sengaja berbeda: utilisasi peran penentu (per peran, penyebut tanpa lembur) dipakai faktor serap overhead tetap (K-31); porsi kapasitas terserap (semua peran digabung, penyebut dengan lembur) dipakai pembebanan upah langsung (K-33). Jam menganggur per peran dan utilisasi tertagih hanya memo.

**K-22 Jam orang dan jam alat per lini jasa (dasar alokasi).** Per lini jasa:
- Jam orang lini = unit dikerjakan × jumlah jam orang per hari-inspektur semua peran (K-20) × (1 + porsi revisi + porsi mutu + porsi tunggu dan perjalanan).
- Jam alat lini = unit dikerjakan × jumlah jam peralatan uji per hari-inspektur semua alat × (1 + porsi revisi). Porsi mutu dan porsi tunggu tidak menambah jam alat.

Jumlah jam orang semua lini sama dengan jumlah jam dibutuhkan semua peran (K-21).
Input: L3.OPS54.HARI_ALAT (mengisi L2.E8.JAM_ALAT_UNIT; jangan mengisi L2.E8.JAM_ALAT_UNIT).

**K-23 Pemakaian bahan habis pakai.**
- Pemakaian rencana per lini jasa × bahan = unit dikerjakan lini × bahan per hari-inspektur × (1 + porsi revisi lini) × (1 + persen selisih pemakaian dan kedaluwarsa bahan itu).
- Pemakaian per bahan = jumlah pemakaian rencana atas semua lini jasa.

Input: L3.OPS54.BAHAN_HARI (mengisi L2.E8.RESEP; jangan mengisi L2.E8.RESEP), L2.E8.SELISIH_PAKAI.

**K-24 Harga, rencana pembelian, dan stok bahan (satuan).** Per bahan:
- Harga beli setelah skenario = harga beli rupiah × (1 + skenario bahan). Harga tanpa PPN dan **tidak diindeks inflasi**.
- Target stok akhir = pemakaian bahan itu **bulan berikut** (K-03) × hari stok ÷ hari kalender **bulan itu**.
- Jumlah dibeli = pemakaian + target stok akhir − stok akhir bulan lalu, **minimal nol**.
- Stok akhir = stok akhir bulan lalu + jumlah dibeli − pemakaian.
- Nilai pembelian = jumlah dibeli × harga beli setelah skenario.

Jumlah nilai pembelian semua bahan adalah "pembelian bahan" lapis umum: dasar PPN masukan (K-81) dan utang usaha (K-91).
Input: L2.E8.HARGA_LOKAL, L2.E8.DIO_BAHAN.
Saldo awal: stok per bahan (L2.E8.STOK_UNIT di `saldo_awal.csv`).

**K-25 Persediaan bahan: rata-rata tertimbang bulanan, dan biaya bahan per lini.** Per bahan:
- Harga rata-rata = (saldo Rp akhir bulan lalu + nilai pembelian) ÷ (stok akhir bulan lalu + jumlah dibeli). Pembagi ini wajib tidak nol.
- Nilai bahan dipakai = pemakaian per bahan (K-23) × harga rata-rata.
- Saldo akhir Rp = saldo akhir bulan lalu + nilai pembelian − nilai bahan dipakai.

Biaya bahan per lini jasa × bahan = pemakaian rencana lini × bahan (K-23) × harga rata-rata bahan itu.
Saldo awal: saldo Rp per bahan (L2.E8.SALDO_BAHAN) dan stok per bahan (L2.E8.STOK_UNIT), dua-duanya diisi.

**K-26 Biaya perjalanan dinas dan uang muka dinas.**
- Biaya perjalanan dinas per lini jasa = unit dikerjakan lini × satuan dinas per hari-inspektur × biaya perjalanan dinas per satuan × indeks inflasi.
- Saldo uang muka dinas = jumlah biaya perjalanan dinas semua lini bulan itu × hari uang muka dinas belum dipertanggungjawabkan ÷ hari kalender. Saldo dihitung ulang tiap bulan, tanpa PPN, dan masuk "aset operasi lain engine" (K-95).

Biaya perjalanan dinas seluruhnya masuk beban pokok lini (bruto; bagian yang ditagihkan ulang diakui sebagai pendapatan, K-15).
Input: L3.OPS54.DINAS_PER_HARI (mengisi L2.E8.DINAS_UNIT), L3.OPS54.BIAYA_DINAS_HARI (mengisi L2.E8.TARIF_DINAS), L2.E8.HARI_UM_DINAS. Jangan mengisi L2.E8.DINAS_UNIT dan L2.E8.TARIF_DINAS.
Saldo awal: L2.E8.UM_DINAS (wajib diisi selaras neraca pembuka).

**K-27 Subkontraktor dan biaya langsung lain.**
- Biaya subkontraktor per lini jasa = unit dikerjakan lini × biaya subkontraktor per hari-inspektur × indeks inflasi.
- Biaya langsung lain per lini jasa diisi nominal per bulan dan tidak diindeks.

Input: L2.E8.SUBKON_UNIT, L2.E8.BIAYA_LAIN.

---

## D. Aset pengembangan yang dikelola engine

**K-28 Biaya pengembangan dikapitalisasi.** Sebagian biaya SDM tidak langsung dan staf penyelia boleh dikapitalisasi sebagai aset pengembangan (PSAK 238).
- Dikapitalisasi bulan itu = (biaya SDM kelompok TIDAK_LANGSUNG + biaya SDM kelompok STAF_PABRIK, K-58) × porsi biaya bersama engine (= 1) × porsi dikapitalisasi. Jumlah ini **dikeluarkan** dari pool 1 dan pool 2 (K-29).
- Amortisasi kapitalisasi baru: tiap jumlah yang dikapitalisasi diamortisasi garis lurus sebesar jumlah itu ÷ masa amortisasi (bulan), **mulai bulan kapitalisasi itu sendiri**, selama masa amortisasinya. Bagian ini = jumlah cicilan semua kapitalisasi sejak Januari 2027 yang masanya masih berjalan. Bila masa amortisasi dikosongkan, bagian ini nol. Masa amortisasi diisi angka yang sama untuk semua bulan dan lebih dari nol.
- Amortisasi **saldo pembuka** aset pengembangan 31 Des 2026: saldo pembuka ÷ sisa masa amortisasi saldo pembuka (bulan) yang diisi untuk Januari 2027, cicilan tetap mulai Januari 2027, berhenti saat saldo pembuka habis. Isian sisa masa itu **kosong** di masukan ini, dan kosong berarti saldo pembuka **tidak diamortisasi** (bukan memakai masa amortisasi kapitalisasi baru). Jadi bagian ini nol dan saldo pembuka dibawa terus.
- Amortisasi bulan itu = amortisasi kapitalisasi baru + amortisasi saldo pembuka.
- Saldo akhir = saldo akhir bulan lalu + dikapitalisasi − amortisasi.

Penyajian:
- Neraca: saldo aset pengembangan = "aset tetap kelolaan engine", bagian dari jumlah aset (K-102), di luar modal kerja.
- Arus kas: jumlah yang dikapitalisasi disajikan sebagai pengeluaran arus kas investasi (K-103). Gajinya sendiri dibayar seperti biaya SDM lain (K-56).
- PPN: kapitalisasi ini kapitalisasi biaya dalam, **tidak** masuk dasar PPN masukan dan tidak menimbulkan utang.
- Laba rugi: amortisasi masuk beban pokok penjualan **langsung** (K-37), tidak dibagi ke lini jasa, tidak lewat pool, dan tidak terkena faktor serap; ia termasuk penyusutan total (K-101).

Input: L2.E8.PORSI_KAPITAL, L2.E8.MASA_AMORT_PENGEMBANGAN, L2.E8.SISA_MASA_PENGEMBANGAN (kosong).
Saldo awal: L2.E8.SALDO_PENGEMBANGAN.

---

## E. Upah langsung, pool biaya layanan, dan beban pokok

**K-29 Pool biaya layanan.** Sepuluh pool, dengan sifat dan basis alokasi. "Tujuan PABRIK" dan kelompok SDM "pabrik" pada lapis umum di paket ini berarti operasi layanan (peralatan uji, laboratorium, dan penyelia lapangan).

| No | Pool | Isi | Sifat | Basis alokasi |
|---|---|---|---|---|
| 1 | Upah tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) × (1 − porsi dikapitalisasi, K-28) | SEMI | jam orang lini |
| 2 | Gaji staf penyelia | Biaya SDM kelompok STAF_PABRIK × (1 − porsi dikapitalisasi) | TETAP | jam orang lini |
| 3 | Penyusutan peralatan layanan | Penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64) | TETAP | jam alat lini |
| 4 | Pemeliharaan dan kalibrasi peralatan | Bagian dasar: dasar × indeks inflasi | SEMI | jam alat lini |
| 5 | Kendaraan operasional | Bagian dasar: dasar × indeks inflasi | SEMI | jam orang lini |
| 6 | Akreditasi dan lisensi layanan | Dasar × indeks inflasi | TETAP | unit dikerjakan lini |
| 7 | Utilitas operasi | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | jam alat lini |
| 8 | Asuransi operasi dan tanggung gugat | Dasar × indeks inflasi | TETAP | jam orang lini |
| 9 | Pelatihan dan sertifikasi personel | Dasar × indeks inflasi | TETAP | jam orang lini |
| 10 | Pemeliharaan fasilitas operasi | Dasar × indeks inflasi | TETAP | luas area lini |

Jam orang lini dan jam alat lini ada di K-22; unit dikerjakan lini di K-12; luas area per lini jasa diisi langsung. Pool 1, 2, dan 3 dikalikan porsi biaya bersama engine, yang = 100% karena paket hanya berisi satu engine; isian ini **wajib 1** (kosong berarti nol, bukan 1). Porsi dikapitalisasi hanya mengurangi pool 1 dan 2, tidak pool 3.
Input: L2.E8.POOL_PEML_ALAT_DASAR, L2.E8.POOL_KENDARAAN_DASAR, L2.E8.POOL_LISENSI_DASAR, L2.E8.POOL_UTIL_OPS_DASAR, L2.E8.POOL_ASURANSI_OPS_DASAR, L2.E8.POOL_PELATIHAN_DASAR, L2.E8.POOL_PEML_FASILITAS_DASAR, L2.E8.LUAS_JASA, L2.E8.PORSI_BERSAMA (= 1).

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 7 boleh punya tarif per jam, pada harga Desember 2026:
- pool 4 (pemeliharaan dan kalibrasi peralatan): tarif per **jam alat**; bagian mengikuti kegiatan = tarif × jumlah jam alat semua lini bulan itu (K-22) × indeks inflasi;
- pool 5 (kendaraan operasional): tarif per **jam orang**; bagian mengikuti kegiatan = tarif × jumlah jam orang semua lini bulan itu (K-22) × indeks inflasi;
- pool 7 (utilitas operasi): tarif per **jam alat**; bagian mengikuti kegiatan = tarif × jumlah jam alat semua lini × indeks inflasi × (1 + skenario energi).

Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk pool tunai (pool 4–10), dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke lini jasa menurut porsi basis pool asalnya (jam alat lini terhadap jumlah jam alat untuk pool 4 dan 7; jam orang lini terhadap jumlah jam orang untuk pool 5), tanpa faktor serap. Bila jumlah basisnya nol, bagian itu nol. Ia menambah overhead per lini (K-32 butir 5).

Input: L2.E8.POOL_PEML_ALAT_TARIF, L2.E8.POOL_KENDARAAN_TARIF, L2.E8.POOL_UTIL_OPS_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (untuk pool 4, 5, dan 7: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap.
Input: L2.E8.POOL_VAR_PCT.

**K-31 Faktor serap dan beban kapasitas menganggur.**
- Faktor serap = min(1; utilisasi peran penentu (K-21) ÷ utilisasi kapasitas normal).
- Bagian tetap yang diserap = bagian tetap tiap pool × faktor serap. Bagian tetap yang tidak terserap (jumlah bagian tetap semua pool − jumlah yang diserap) dibebankan sebagai "Beban kapasitas menganggur" di beban pokok penjualan bulan itu, tidak dibagi ke lini jasa.

Input: L2.E8.KAP_NORMAL (wajib tidak nol).

**K-32 Urutan dan cara alokasi pool.**
1. Kumpulkan sepuluh pool (K-29; untuk pool 4, 5, dan 7 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke lini jasa menurut porsi basis lini itu terhadap jumlah basis semua lini (jam orang, jam alat, unit dikerjakan, atau luas area; lihat tabel K-29).
5. Tambahkan bagian mengikuti kegiatan per lini (K-29a). Hasilnya **overhead per lini jasa**.

Tidak ada alokasi bertahap antarpool. Jumlah jam orang, jumlah jam alat, jumlah unit dikerjakan, dan jumlah luas area semua lini **keempatnya** wajib tidak nol, juga bila nilai pool yang memakainya nol.

**K-33 Upah langsung per lini dan beban tenaga menganggur.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan termasuk lembur, upah harian, THR, bonus, BPJS) × porsi biaya bersama (= 1) dipecah dua:
- Upah langsung terserap = biaya itu × porsi kapasitas orang terserap (K-21). Dibagi ke lini jasa menurut porsi jam orang lini (K-22) terhadap jumlah jam orang semua lini.
- **Beban tenaga menganggur** = biaya itu × (1 − porsi kapasitas orang terserap). Dibebankan langsung ke beban pokok penjualan bulan itu, tidak dibagi ke lini jasa.

Upah langsung tidak terkena faktor serap overhead (K-31). Upah harian sendiri dihitung di K-52.

**K-36 Varians biaya layanan.** Pada bulan BP varians nol.
Input: L2.E8.BIAYA_GL, L2.E8.BIAYA_KARTU (kosong pada bulan BP).

**K-37 Beban pokok penjualan di laporan.** Beban pokok per lini jasa = jumlah biaya bahan semua bahan (K-25)
- \+ upah langsung per lini (K-33)
- \+ biaya perjalanan dinas (K-26, bruto)
- \+ biaya subkontraktor dan biaya langsung lain (K-27)
- \+ overhead per lini jasa (K-32).

Beban pokok penjualan di laporan = jumlah beban pokok semua lini jasa + beban kapasitas menganggur (K-31) + beban tenaga menganggur (K-33) + amortisasi aset pengembangan (K-28) + varians (nol, K-36). Jasa tidak bersediaan: seluruh biaya layanan dibebankan pada bulan terjadinya; yang tersisa di neraca hanya persediaan bahan habis pakai (K-25) dan aset pengembangan (K-28). Sebagai kontrol: jumlah overhead semua lini + beban kapasitas menganggur = jumlah nilai sepuluh pool + bagian mengikuti kegiatan; jumlah upah langsung semua lini + beban tenaga menganggur = biaya SDM kelompok LANGSUNG.

---
