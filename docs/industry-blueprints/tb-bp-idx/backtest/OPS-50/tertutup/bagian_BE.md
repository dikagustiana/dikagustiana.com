## B. Tenaga, volume parameter uji, dan pendapatan

Satuan "layanan" engine di paket ini adalah **parameter uji** (satu jenis pengukuran atas satu sampel). Hitungan volume dan pendapatan per lini jasa (`p`) dan jenis pelanggan (`c`); hitungan jam per peran (`r`); hitungan jam instrumen per instrumen (`s`); bahan per bahan (`m`). Orang, sampel, parameter, dan jam boleh pecahan; tidak ada pembulatan di langkah mana pun.

**K-10 Tenaga langsung per peran dan jam tersedia.** Per peran:
- Orang bulanan peran = jumlah orang kelompok LANGSUNG (K-50; 47 orang) × porsi peran (0,70; 0,18; 0,12). Hasilnya pecahan (32,9; 8,46; 5,64 orang) dan dipakai apa adanya.
- Pekerja harian peran diisi langsung (orang): 2 di analis laboratorium, 2 di petugas sampling, kosong di penyelia mutu.
- Hari hadir per orang = hari kerja bulan itu (K-05) − hari tidak hadir per orang peran itu.
- Jam tersedia reguler = (orang bulanan peran + pekerja harian peran) × jam kerja per orang per hari × hari hadir per orang.
- Jam kapasitas = jam tersedia reguler + jam lembur terencana peran itu. Jam lembur di sini **hanya menambah kapasitas**; biaya lembur dihitung lewat persen lembur di K-51 dan tidak bergantung pada jam ini.
- Jam pekerja harian = pekerja harian peran × jam kerja per orang per hari × hari hadir per orang. Angka ini dasar upah harian (K-52).

Input: L2.E8.PORSI_PERAN, L2.E8.HC_HARIAN_R, L2.E8.JAM_SHIFT, L2.E8.HARI_ABSEN, L2.E8.JAM_LEMBUR, L1.1.HARI_LIBUR.

**K-11 Instrumen.** Per instrumen:
- Jam operasi kotor = jumlah unit × jam operasi per unit per hari × hari kerja bulan itu.
- Porsi waktu henti dan kalibrasi = (jam kalibrasi + jam henti bulan itu) ÷ jam operasi kotor. Kedua jam itu adalah jumlah jam sebulan untuk seluruh unit instrumen itu, bukan per unit.
- Jam instrumen tersedia = jam operasi kotor × (1 − porsi waktu henti dan kalibrasi).

Jam instrumen tersedia **tidak membatasi volume dan tidak menimbulkan biaya**; ia hanya dipakai utilisasi instrumen dan cek kapasitas (memo). Jam instrumen yang dibutuhkan per lini jasa dihitung di K-22 dan menjadi dasar alokasi pool.
Input: L2.E8.UNIT_ALAT, L2.E8.JAM_OPERASI_ALAT, L3.OPS50.JAM_KALIBRASI, L3.OPS50.JAM_HENTI (hasilnya mengisi L2.E8.HENTI_ALAT_PCT; jangan mengisi L2.E8.HENTI_ALAT_PCT).

**K-11a Shift tambahan.** Engine E8 **tidak punya** blok shift: tidak ada shift dasar, shift cadangan, biaya shift, atau pembulatan ke atas. Kapasitas orang hanya dari jam kapasitas (K-10). Jam dibutuhkan yang melebihi kapasitas tidak dibatasi dan tidak menimbulkan biaya tambahan; ia hanya memunculkan cek kapasitas (memo).

**K-12 Volume parameter uji.** Volume dihitung dari sampel. Per lini jasa × jenis pelanggan, berurutan:
1. Sampel masuk antrean uji = sampel dikirim pelanggan × (1 − tingkat tolak sampel lini itu). Yang ditolak di sini adalah sampel yang tidak layak saat diterima.
2. Volume uji (permintaan) = sampel masuk antrean uji × parameter per sampel lini itu.
3. Volume dilayani dan ditagih = volume uji − yang ditolak karena kapasitas. Isian "order ditolak karena kapasitas" **bersatuan parameter**, bukan order dan bukan sampel; ia dikurangkan langsung, tanpa dikali parameter per sampel dan tanpa dikurangi tolak sampel.
4. Volume setelah skenario = volume dilayani dan ditagih × (1 + skenario volume). Inilah "unit terjual" lapis umum (per jenis pelanggan: jumlah atas lini).
5. Volume dikerjakan tanpa tagihan diisi langsung dalam parameter dan tidak terkena skenario volume.

Per lini jasa (jumlah atas jenis pelanggan):
- unit ditagih = jumlah volume setelah skenario (butir 4);
- unit tanpa tagihan = jumlah volume dikerjakan tanpa tagihan (butir 5; di masukan hanya uji air dan lingkungan × kontrak korporasi);
- **unit dikerjakan** = unit ditagih + unit tanpa tagihan.

Pendapatan memakai unit ditagih; jam, bahan, perjalanan sampling, dan subkontraktor memakai unit dikerjakan. Volume tidak dibatasi kapasitas orang atau instrumen. Contoh Januari, uji air dan lingkungan: (250 + 125 + 170) sampel × 0,97 × 8 = 4.229,2 parameter ditagih, + 40 tanpa tagihan = 4.269,2 dikerjakan.
Input: L3.OPS50.SAMPEL_MASUK, L3.OPS50.TOLAK_SAMPEL_PCT, L3.OPS50.PARAM_PER_SAMPEL, L3.OPS50.ORDER_TOLAK (hasilnya mengisi L2.E8.PERMINTAAN dan L2.E8.TOLAK_UNIT; jangan mengisi keduanya), L2.E8.VOL_TAK_TAGIH.

**K-13 Harga dan pendapatan kotor.** Pendapatan diakui pada bulan parameter dikerjakan. Per lini jasa × jenis pelanggan:
- Harga setelah skenario = harga per parameter × (1 + skenario harga).
- Pendapatan kotor = volume setelah skenario (K-12 butir 4) × harga setelah skenario.

Harga tidak diindeks inflasi. Kombinasi lini × pelanggan yang tidak punya sampel dan harga bernilai nol.
Input: L3.OPS50.HARGA_PARAMETER (mengisi L2.E8.HARGA; jangan mengisi L2.E8.HARGA).

**K-14 Diskon kontrak dan potongan SLA.** Per lini jasa × jenis pelanggan:
- Diskon kontrak = pendapatan kotor × persen diskon kontrak.
- Potongan SLA dan KPI = (pendapatan kotor − diskon kontrak) × persen potongan SLA. Potongan ini dihitung **setelah** diskon kontrak. Di masukan hanya dua sel yang berisi: uji air dan lingkungan × instansi pemerintah (2%) dan pemeriksaan klinik rujukan × klinik mitra (1%).

Keduanya mengurangi pendapatan.
Input: L3.OPS50.DISKON_KONTRAK (mengisi L2.E8.DISKON_PCT; jangan mengisi L2.E8.DISKON_PCT), L2.E8.POTONGAN_SLA_PCT (diisi langsung).

**K-15 Pendapatan penagihan ulang biaya perjalanan.** Per lini jasa = biaya perjalanan sampling lini itu (K-26, sudah diindeks) × porsi biaya perjalanan yang ditagihkan ulang (uji air dan lingkungan 50%, kalibrasi alat 30%, lini lain nol) × (unit ditagih ÷ unit dikerjakan lini itu, K-12). Jadi hanya perjalanan untuk parameter yang **ditagih** yang ditagihkan ulang; perjalanan untuk pekerjaan tanpa tagihan tidak. Bila unit dikerjakan nol, pos ini nol. Di masukan ini faktor itu di bawah 1 hanya untuk uji air dan lingkungan (Januari 4.229,2 ÷ 4.269,2).
Diakui pada bulan yang sama dan dianggap **diterima tunai** bulan itu: tidak menimbulkan piutang dan tidak ikut aset kontrak. Seluruhnya kena PPN keluaran (K-80). Bukan dasar komisi (K-41) dan tidak mengurangi biaya perjalanan sampling di beban pokok, yang tetap memuat perjalanan pekerjaan tanpa tagihan.
Input: L2.E8.TAGIH_DINAS_PCT (diisi langsung).

**K-16 Pendapatan neto dan pendapatan bersih di laporan.** Pendapatan neto per lini jasa × jenis pelanggan = pendapatan kotor − diskon kontrak − potongan SLA. Pendapatan neto per jenis pelanggan (jumlah atas lini) adalah dasar komisi lapis umum (K-41), dasar aset kontrak, dan dasar pengakuan dari uang muka (K-19). Pendapatan bersih di laporan = jumlah pendapatan neto semua lini dan jenis pelanggan + jumlah pendapatan penagihan ulang biaya perjalanan semua lini (K-15). Tidak ada penjualan internal (K-17).

**K-17 Blok dan isian yang tidak dipakai.** Semuanya netral bila kosong:
- porsi penjualan ke engine lain (jenis pelanggan internal);
- harga bahan dalam valuta asing.

Input (semuanya kosong): L2.E8.PORSI_INTERNAL, L2.E8.HARGA_USD.

**K-18 Beban penjualan khusus engine.** Nominal rupiah per jenis pelanggan per bulan (di masukan: biaya tender instansi pemerintah, 5 juta di Januari dan 7 juta di Maret), diisi langsung dan tidak diindeks. Disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tetapi tidak masuk akrual (K-66).
Input: L2.E8.BEBAN_JUAL_LAIN.

**K-19 Aset kontrak, uang muka kontrak, dan dasar tagihan.** Per jenis pelanggan, berurutan:
1. **Aset kontrak (pekerjaan selesai belum ditagih)**, saldo akhir bulan = pendapatan neto jenis pelanggan itu bulan itu (K-16) × hari pekerjaan selesai belum ditagih ÷ hari kalender. Saldo dihitung ulang tiap bulan.
2. **Uang muka kontrak diterima** diisi per bulan (nominal). Uang itu diterima tunai pada bulan diisi dan menambah liabilitas kontrak sebesar nominalnya. Isiannya **tanpa PPN**; PPN-nya terutang pada bulan diterima (butir 6) dan ditagih di atas nominal itu.
3. **Pendapatan diakui dari uang muka** bulan itu = yang **lebih kecil** antara (saldo liabilitas kontrak akhir bulan lalu + uang muka kontrak diterima bulan itu) dan pendapatan neto jenis pelanggan itu bulan itu. Saldo pembuka ikut diakui dengan aturan yang sama.
4. **Liabilitas kontrak (pendapatan diterima di muka)**, saldo akhir = saldo akhir bulan lalu + uang muka kontrak diterima − pendapatan diakui dari uang muka.
5. **Dasar tagihan** bulan itu = pendapatan neto jenis pelanggan − (aset kontrak akhir bulan itu − aset kontrak akhir bulan lalu) − pendapatan diakui dari uang muka. Bila aset kontrak turun, dasar tagihan lebih besar. Angka ini tidak dibatasi nol (di masukan ini selalu positif).
6. **Dasar PPN keluaran** bulan itu = dasar tagihan (butir 5) + uang muka kontrak diterima bulan itu (butir 2). Angka ini belum dikali porsi kena PPN (K-80).

Pengakuan dari uang muka **bukan tambahan pendapatan**; ia hanya memindahkan bagian pendapatan yang sudah dibayar keluar dari dasar tagihan. Dasar piutang usaha (K-90) adalah dasar tagihan (butir 5), **tanpa** uang muka diterima, karena uang muka masuk tunai. Dasar PPN keluaran adalah butir 6. PPN atas uang muka dipungut sekali, saat uangnya diterima; saat uang muka itu diakui sebagai pendapatan tidak ada PPN lagi, karena bagian itu sudah dikurangkan dari dasar tagihan.
**Saldo pembuka uang muka kontrak** (120 juta kontrak korporasi, 80 juta instansi pemerintah) dianggap **sudah dipungut PPN-nya sebelum horizon**: ia tidak masuk dasar PPN keluaran di bulan mana pun, juga tidak saat diakui sebagai pendapatan.
Contoh instansi pemerintah: Januari saldo 80 juta + diterima 250 juta = 330 juta, lebih besar daripada pendapatan neto 260.473.334,80, jadi diakui 260.473.334,80 dan sisa 69.526.665,20; Februari sisa itu habis diakui. Kontrak korporasi: saldo pembuka 120 juta habis diakui di Januari, dan 150 juta yang diterima Februari habis diakui di Februari.
Aset kontrak semua jenis pelanggan masuk "aset operasi lain engine" (K-95); liabilitas kontrak semua jenis pelanggan masuk "liabilitas operasi lain engine" (K-96). Uang muka kontrak di sini terpisah dari uang muka pelanggan lapis umum (K-93).
Input: L2.E8.HARI_BELUM_TAGIH, L2.E8.UM_KONTRAK_TERIMA.
Saldo awal: L2.E8.ASET_BELUM_TAGIH dan L2.E8.PDPT_MUKA per jenis pelanggan.

---

## C. Jam kerja dan biaya langsung layanan

Semua biaya di bagian ini memakai **unit dikerjakan** per lini jasa (K-12), dan seluruhnya menjadi beban pokok bulan itu (K-37).

**K-20 Jam orang per parameter dan porsi jam tidak tertagih.** Jam orang per parameter, per lini jasa × peran:
- analis laboratorium = jam preparasi per sampel ÷ parameter per sampel + jam analis saat run per parameter;
- petugas sampling = jam sampling per order ÷ (sampel per order × parameter per sampel);
- penyelia mutu = jam verifikasi per parameter.

Porsi jam tambahan yang tidak tertagih, per lini jasa:
- Porsi pekerjaan ulang = tingkat ulang batch + tingkat hasil diulang saat verifikasi (dijumlah lurus, bukan dikalikan).
- Porsi QC = sampel QC per batch ÷ sampel per batch. Pembaginya sampel pelanggan saja, tidak ditambah sampel QC.
- Porsi tunggu diisi langsung (di masukan hanya kalibrasi alat, 5%).

Ketiga porsi itu dikenakan pada **seluruh** jam orang per parameter dari **ketiga** peran, termasuk jam petugas sampling dan jam verifikasi, bukan hanya jam analis.
Input: L3.OPS50.JAM_PREP_SAMPEL, L3.OPS50.JAM_RUN_ANALIS, L3.OPS50.JAM_SAMPLING_ORDER, L3.OPS50.SAMPEL_PER_ORDER, L3.OPS50.PARAM_PER_SAMPEL, L3.OPS50.JAM_VERIF_PARAM (hasilnya mengisi L2.E8.JAM_UNIT), L3.OPS50.ULANG_BATCH, L3.OPS50.ULANG_HASIL (mengisi L2.E8.ULANG_PCT), L3.OPS50.SAMPEL_QC_BATCH, L3.OPS50.SAMPEL_BATCH (mengisi L2.E8.QC_PCT), L2.E8.TUNGGU_PCT (diisi langsung). Jangan mengisi L2.E8.JAM_UNIT, L2.E8.ULANG_PCT, dan L2.E8.QC_PCT.

**K-21 Jam dibutuhkan per peran, utilisasi, dan porsi kapasitas terserap.** Per peran, dijumlahkan atas lini jasa:
- Jam tertagih = unit ditagih lini × jam orang per parameter (lini × peran).
- Jam pekerjaan tanpa tagihan = unit tanpa tagihan lini × jam orang per parameter.
- Jam pekerjaan ulang = unit dikerjakan lini × jam orang per parameter × porsi pekerjaan ulang lini.
- Jam QC = unit dikerjakan lini × jam orang per parameter × porsi QC lini.
- Jam tunggu = unit dikerjakan lini × jam orang per parameter × porsi tunggu lini.
- **Jam dibutuhkan** peran = jumlah kelima angka di atas.

Lalu:
- Utilisasi total peran = jam dibutuhkan peran ÷ jam tersedia **reguler** peran (K-10, tanpa jam lembur). Nilainya boleh di atas 1 (analis laboratorium di Maret 1,0285).
- **Utilisasi peran penentu** = utilisasi total yang **terbesar** di antara semua peran (di masukan ini selalu analis laboratorium).
- **Porsi kapasitas orang terserap** = min(1; jumlah jam dibutuhkan semua peran ÷ jumlah jam **kapasitas** semua peran (K-10, termasuk jam lembur)).

Jadi ada dua ukuran yang sengaja berbeda: utilisasi peran penentu (per peran, penyebut tanpa lembur) dipakai faktor serap overhead tetap (K-31); porsi kapasitas terserap (semua peran digabung, penyebut dengan lembur) dipakai pembebanan upah langsung (K-33). Jam menganggur per peran dan utilisasi tertagih hanya memo.

**K-22 Jam orang dan jam instrumen per lini jasa (dasar alokasi).** Per lini jasa:
- Jam orang lini = unit dikerjakan × jumlah jam orang per parameter ketiga peran (K-20) × (1 + porsi pekerjaan ulang + porsi QC + porsi tunggu).
- Jam instrumen lini = unit dikerjakan × jumlah jam instrumen run per parameter semua instrumen × (1 + porsi pekerjaan ulang). Porsi QC dan porsi tunggu **tidak** menambah jam instrumen.

Jumlah jam orang semua lini sama dengan jumlah jam dibutuhkan semua peran (K-21). Kalibrasi alat tidak punya jam instrumen, jadi jam instrumennya nol dan ia tidak menerima pool berbasis jam instrumen.
Input: L3.OPS50.JAM_RUN_PARAM (mengisi L2.E8.JAM_ALAT_UNIT; jangan mengisi L2.E8.JAM_ALAT_UNIT).

**K-23 Pemakaian bahan.** Kebutuhan bahan per parameter, per lini jasa:
- reagen kimia = reagen per sampel ÷ parameter per sampel;
- standar acuan = standar acuan per parameter;
- gas instrumen = injeksi per parameter × gas per injeksi;
- kolom dan filter = injeksi per parameter × pemakaian kolom per injeksi.

Lalu:
- Pemakaian rencana per lini jasa × bahan = unit dikerjakan lini × kebutuhan per parameter × (1 + porsi pekerjaan ulang lini) × (1 + persen kedaluwarsa atau rusak bahan itu). Porsi QC tidak menambah bahan.
- Pemakaian per bahan = jumlah pemakaian rencana atas semua lini jasa.

Uji mikrobiologi dan kalibrasi alat tidak punya injeksi, jadi tidak memakai gas dan kolom.
Input: L3.OPS50.REAGEN_PER_SAMPEL, L3.OPS50.STANDAR_PER_PARAM, L3.OPS50.INJEKSI_PER_PARAM, L3.OPS50.GAS_PER_INJEKSI, L3.OPS50.KOLOM_PER_INJEKSI (hasilnya mengisi L2.E8.RESEP), L3.OPS50.KEDALUWARSA_REAGEN (mengisi L2.E8.SELISIH_PAKAI). Jangan mengisi L2.E8.RESEP dan L2.E8.SELISIH_PAKAI.

**K-24 Harga, rencana pembelian, dan stok bahan (satuan).** Per bahan:
- Harga beli setelah skenario = harga beli rupiah × (1 + skenario bahan). Harga tanpa PPN dan **tidak diindeks inflasi**.
- Target stok akhir = pemakaian bahan itu **bulan berikut** (K-03; untuk Maret pemakaian Maret sendiri) × hari stok ÷ hari kalender **bulan itu**.
- Jumlah dibeli = pemakaian + target stok akhir − stok akhir bulan lalu, **minimal nol**.
- Stok akhir = stok akhir bulan lalu + jumlah dibeli − pemakaian.
- Nilai pembelian = jumlah dibeli × harga beli setelah skenario.

Jumlah nilai pembelian keempat bahan adalah "pembelian bahan" lapis umum: dasar PPN masukan (K-81) dan utang usaha (K-91).
Input: L2.E8.HARGA_LOKAL, L2.E8.DIO_BAHAN.
Saldo awal: stok per bahan (L2.E8.STOK_UNIT di `saldo_awal.csv`).

**K-25 Persediaan bahan: rata-rata tertimbang bulanan, dan biaya bahan per lini.** Per bahan:
- Harga rata-rata = (saldo Rp akhir bulan lalu + nilai pembelian) ÷ (stok akhir bulan lalu + jumlah dibeli).
- Nilai bahan dipakai = pemakaian per bahan (K-23) × harga rata-rata.
- Saldo akhir Rp = saldo akhir bulan lalu + nilai pembelian − nilai bahan dipakai.

Biaya bahan per lini jasa × bahan = pemakaian rencana lini × bahan (K-23) × harga rata-rata bahan itu. Bagian kedaluwarsa dan pekerjaan ulang sudah ada di pemakaian, jadi tidak ada beban penyusutan stok tersendiri.
Saldo awal: saldo Rp per bahan (L2.E8.SALDO_BAHAN) dan stok per bahan (L2.E8.STOK_UNIT).

**K-26 Biaya perjalanan sampling dan uang muka dinas.**
- Jarak per parameter (km) = jarak perjalanan per order ÷ (sampel per order × parameter per sampel).
- Biaya perjalanan sampling per lini jasa = unit dikerjakan lini × jarak per parameter × biaya per km × indeks inflasi.
- Saldo uang muka dinas = jumlah biaya perjalanan sampling semua lini bulan itu × hari uang muka dinas belum dipertanggungjawabkan (5) ÷ hari kalender. Saldo dihitung ulang tiap bulan, tanpa PPN, dan masuk "aset operasi lain engine" (K-95).

Biaya perjalanan sampling seluruhnya masuk beban pokok lini (bruto; bagian yang ditagihkan ulang diakui sebagai pendapatan, K-15). Upah petugas sampling tidak ada di sini; ia ada di upah langsung (K-33).
Input: L3.OPS50.KM_PER_ORDER, L3.OPS50.SAMPEL_PER_ORDER (hasilnya mengisi L2.E8.DINAS_UNIT), L3.OPS50.BIAYA_KM (mengisi L2.E8.TARIF_DINAS), L2.E8.HARI_UM_DINAS. Jangan mengisi L2.E8.DINAS_UNIT dan L2.E8.TARIF_DINAS.
Saldo awal: L2.E8.UM_DINAS.

**K-27 Subkontraktor dan biaya langsung lain.**
- Biaya subkontraktor per lini jasa = unit dikerjakan lini × biaya subkontraktor per parameter × indeks inflasi (di masukan: uji pangan dan pakan, dan pemeriksaan klinik rujukan).
- Biaya langsung lain per lini jasa diisi nominal per bulan dan tidak diindeks (di masukan: uji profisiensi kalibrasi alat 12 juta di Februari, uji air dan lingkungan 15 juta di Maret).

Input: L2.E8.SUBKON_UNIT, L2.E8.BIAYA_LAIN.

---

## D. Aset pengembangan yang dikelola engine

**K-28 Biaya pengembangan metode uji dikapitalisasi.** Sebagian biaya SDM tidak langsung dan staf penyelia dikapitalisasi sebagai aset pengembangan (PSAK 238).
- Dikapitalisasi bulan itu = (biaya SDM kelompok TIDAK_LANGSUNG + biaya SDM kelompok STAF_PABRIK, K-58) × porsi biaya bersama engine (= 1) × porsi dikapitalisasi (15%, 20%, 10%). Jumlah ini **dikeluarkan** dari pool 1 dan pool 2 (K-29).
- Amortisasi kapitalisasi baru: tiap jumlah yang dikapitalisasi diamortisasi garis lurus sebesar jumlah itu ÷ masa amortisasi (36 bulan), **mulai bulan kapitalisasi itu sendiri**, selama masa amortisasinya. Bagian ini = jumlah cicilan semua kapitalisasi sejak Januari 2027 yang masanya masih berjalan. Bila masa amortisasi dikosongkan, bagian ini nol.
- Amortisasi **saldo pembuka** aset pengembangan 31 Des 2026 (150 juta): saldo pembuka ÷ sisa masa amortisasi saldo pembuka, cicilan tetap mulai Januari 2027, berhenti saat saldo pembuka habis. Isian sisa masa itu **kosong** di masukan ini, dan kosong berarti saldo pembuka **tidak diamortisasi** (bukan memakai masa amortisasi 36 bulan). Jadi bagian ini nol dan 150 juta itu dibawa terus.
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

**K-29 Pool biaya layanan.** Sepuluh pool, dengan sifat dan basis alokasi. "Tujuan PABRIK" dan kelompok SDM "pabrik" pada lapis umum di paket ini berarti operasi laboratorium.

| No | Pool | Isi | Sifat | Basis alokasi |
|---|---|---|---|---|
| 1 | Upah tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) × (1 − porsi dikapitalisasi, K-28) | SEMI | jam orang lini |
| 2 | Gaji staf penyelia | Biaya SDM kelompok STAF_PABRIK × (1 − porsi dikapitalisasi) | TETAP | jam orang lini |
| 3 | Penyusutan peralatan layanan | **Seluruh** penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64), termasuk kendaraan operasi dan gedung sewa | TETAP | jam instrumen lini |
| 4 | Pemeliharaan dan kalibrasi peralatan | Bagian dasar: dasar × indeks inflasi | SEMI | jam instrumen lini |
| 5 | Kendaraan operasional | Bagian dasar: dasar × indeks inflasi | SEMI | jam orang lini |
| 6 | Akreditasi dan lisensi layanan | Dasar × indeks inflasi | TETAP | unit dikerjakan lini |
| 7 | Utilitas operasi | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | jam instrumen lini |
| 8 | Asuransi operasi dan tanggung gugat | Dasar × indeks inflasi | TETAP | jam orang lini |
| 9 | Pelatihan dan sertifikasi personel | Dasar × indeks inflasi | TETAP | jam orang lini |
| 10 | Pemeliharaan fasilitas operasi | Dasar × indeks inflasi | TETAP | luas area lini |

Jam orang lini dan jam instrumen lini ada di K-22; unit dikerjakan lini di K-12; luas area per lini jasa diisi langsung. Pool 1, 2, dan 3 dikalikan porsi biaya bersama engine, yang = 1 karena paket hanya berisi satu engine (kosong berarti nol, bukan 1). Porsi dikapitalisasi hanya mengurangi pool 1 dan 2, tidak pool 3.
Input: L2.E8.POOL_PEML_ALAT_DASAR, L2.E8.POOL_KENDARAAN_DASAR, L2.E8.POOL_LISENSI_DASAR, L2.E8.POOL_UTIL_OPS_DASAR, L2.E8.POOL_ASURANSI_OPS_DASAR, L2.E8.POOL_PELATIHAN_DASAR, L2.E8.POOL_PEML_FASILITAS_DASAR, L2.E8.LUAS_JASA, L2.E8.PORSI_BERSAMA (= 1).

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 7 punya tarif per jam di atas bagian dasarnya, pada harga Desember 2026:
- pool 4 (pemeliharaan dan kalibrasi peralatan): tarif per **jam instrumen**; bagian mengikuti kegiatan = tarif × jumlah jam instrumen semua lini bulan itu (K-22) × indeks inflasi;
- pool 5 (kendaraan operasional): tarif per **jam orang**; bagian mengikuti kegiatan = tarif × jumlah jam orang semua lini bulan itu (K-22) × indeks inflasi. Jam orang di sini jam ketiga peran, bukan hanya petugas sampling;
- pool 7 (utilitas operasi): tarif per **jam instrumen**; bagian mengikuti kegiatan = tarif × jumlah jam instrumen semua lini × indeks inflasi × (1 + skenario energi).

Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk pool tunai (pool 4–10), dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke lini jasa menurut porsi basis pool asalnya (jam instrumen lini terhadap jumlah jam instrumen untuk pool 4 dan 7; jam orang lini terhadap jumlah jam orang untuk pool 5), tanpa faktor serap. Ia menambah overhead per lini (K-32 butir 5).

Input: L2.E8.POOL_PEML_ALAT_TARIF, L2.E8.POOL_KENDARAAN_TARIF, L2.E8.POOL_UTIL_OPS_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (untuk pool 4, 5, dan 7: bagian dasar saja) × porsi variabel pool itu (pool 1: 20%, pool 4: 40%, pool 5 dan 7: 50%). Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap.
Input: L2.E8.POOL_VAR_PCT.

**K-31 Faktor serap dan beban kapasitas menganggur.**
- Faktor serap = min(1; utilisasi peran penentu (K-21) ÷ utilisasi kapasitas normal (0,85)).
- Bagian tetap yang diserap = bagian tetap tiap pool × faktor serap. Bagian tetap yang tidak terserap (jumlah bagian tetap semua pool − jumlah yang diserap) dibebankan sebagai "Beban kapasitas menganggur" di beban pokok penjualan bulan itu, tidak dibagi ke lini jasa. Bagian variabel selalu terserap penuh.

Di masukan ini faktor serap 1 di Januari dan Maret, dan 0,9465 di Februari.
Input: L2.E8.KAP_NORMAL.

**K-32 Urutan dan cara alokasi pool.**
1. Kumpulkan sepuluh pool (K-29; untuk pool 4, 5, dan 7 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke lini jasa menurut porsi basis lini itu terhadap jumlah basis semua lini (jam orang, jam instrumen, unit dikerjakan, atau luas area; lihat tabel K-29).
5. Tambahkan bagian mengikuti kegiatan per lini (K-29a). Hasilnya **overhead per lini jasa**.

Tidak ada alokasi bertahap antarpool. Bila jumlah basis suatu pool nol, (variabel + tetap terserap) pool itu masuk beban kapasitas menganggur (tidak terjadi di masukan ini).

**K-33 Upah langsung per lini dan beban tenaga menganggur.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan termasuk lembur, upah harian, THR, bonus, BPJS) × porsi biaya bersama (= 1) dipecah dua:
- Upah langsung terserap = biaya itu × porsi kapasitas orang terserap (K-21). Dibagi ke lini jasa menurut porsi jam orang lini (K-22) terhadap jumlah jam orang semua lini.
- **Beban tenaga menganggur** = biaya itu × (1 − porsi kapasitas orang terserap). Dibebankan langsung ke beban pokok penjualan bulan itu, tidak dibagi ke lini jasa.

Satu tarif rata-rata berlaku untuk ketiga peran: tidak ada upah per peran. Upah langsung tidak terkena faktor serap overhead (K-31). Upah harian sendiri dihitung di K-52.

**K-36 Varians biaya layanan.** Pada bulan BP varians nol.
Input: L2.E8.BIAYA_GL, L2.E8.BIAYA_KARTU (kosong pada bulan BP).

**K-37 Beban pokok penjualan di laporan.** Beban pokok per lini jasa = jumlah biaya bahan semua bahan (K-25)
- \+ upah langsung per lini (K-33)
- \+ biaya perjalanan sampling (K-26, bruto)
- \+ biaya subkontraktor dan biaya langsung lain (K-27)
- \+ overhead per lini jasa (K-32).

Beban pokok penjualan di laporan = jumlah beban pokok semua lini jasa + beban kapasitas menganggur (K-31) + beban tenaga menganggur (K-33) + amortisasi aset pengembangan (K-28) + varians (nol, K-36). Jasa tidak bersediaan: seluruh biaya layanan dibebankan pada bulan terjadinya; yang tersisa di neraca hanya persediaan bahan (K-25) dan aset pengembangan (K-28). Sebagai kontrol: jumlah overhead semua lini + beban kapasitas menganggur = jumlah nilai sepuluh pool + bagian mengikuti kegiatan; jumlah upah langsung semua lini + beban tenaga menganggur = biaya SDM kelompok LANGSUNG.

---

