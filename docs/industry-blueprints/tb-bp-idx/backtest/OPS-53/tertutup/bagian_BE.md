## B. Tenaga, volume layanan, dan pendapatan

Hitungan volume dan pendapatan per lingkup (`p`) dan lokasi (`c`); hitungan jam per peran (`r`); jam alat per peralatan (`s`); material per bahan (`m`). Orang, m², order, satuan material, dan jam boleh pecahan; tidak ada pembulatan di langkah mana pun.

**K-10 Tenaga langsung per peran dan jam tersedia.** Per peran:
- Orang bulanan peran = jumlah orang kelompok LANGSUNG (K-50; 150 orang) × porsi peran (0,56; 0,19; 0,14; 0,11). Hasilnya 84; 28,5; 21; 16,5 orang dan dipakai apa adanya.
- Pekerja harian peran diisi langsung (orang): 5 di petugas kebersihan, 2 di petugas keamanan, kosong di dua peran lain.
- Hari hadir per orang = hari kerja bulan itu (K-05) − hari tidak hadir per orang peran itu (1,5 hari; teknisi mekanikal elektrikal 1 hari).
- Jam tersedia reguler = (orang bulanan peran + pekerja harian peran) × jam kerja per orang per hari (8; petugas keamanan 12) × hari hadir per orang. Januari petugas kebersihan: 89 × 8 × 24,5 = 17.444 jam.
- Jam kapasitas = jam tersedia reguler + jam lembur peran itu. Jam lembur di sini **hanya menambah kapasitas**; biaya lembur dihitung lewat persen lembur di K-51 dan tidak bergantung pada jam ini.
- Jam pekerja harian = pekerja harian peran × jam kerja per orang per hari × hari hadir per orang. Angka ini dasar upah harian (K-52).

Input: L2.E8.PORSI_PERAN, L2.E8.HC_HARIAN_R, L2.E8.JAM_SHIFT, L2.E8.HARI_ABSEN, L3.OPS53.JAM_LEMBUR_LOKASI (mengisi L2.E8.JAM_LEMBUR; jangan mengisi L2.E8.JAM_LEMBUR), L1.1.HARI_LIBUR.

**K-11 Peralatan.** Per peralatan: jam alat tersedia = jumlah unit × jam operasi per unit per hari × hari kerja bulan itu × (1 − porsi waktu henti). Jam alat tersedia **tidak membatasi volume dan tidak menimbulkan biaya**; ia hanya dipakai utilisasi alat dan cek kapasitas (memo). Jam alat yang dibutuhkan per lingkup dihitung di K-22 dan menjadi dasar alokasi pool.
Input: L2.E8.UNIT_ALAT, L2.E8.JAM_OPERASI_ALAT, L2.E8.HENTI_ALAT_PCT.

**K-11a Shift tambahan.** Engine E8 **tidak punya** blok shift: tidak ada shift cadangan, biaya shift, atau pembulatan ke atas. Jam operasi lokasi 16 atau 24 jam di K-20 hanya memperbesar jam orang per m². Jam dibutuhkan yang melebihi kapasitas tidak dibatasi dan tidak menimbulkan biaya tambahan; ia hanya memunculkan cek kapasitas (memo).

**K-12 Volume layanan.** Per lingkup × lokasi, berurutan:
1. Volume layanan = luas area dilayani (m²) + order pekerjaan tambahan masuk. Luas hanya diisi untuk kelima lingkup kontrak dan order hanya untuk pekerjaan tambahan, jadi pada tiap sel hanya satu yang berisi. Luas adalah luas sebulan; ia **tidak** dikali hari, kunjungan, atau jam operasi.
2. Volume dilayani dan ditagih = volume layanan − yang ditolak karena kapasitas. Di masukan hanya pekerjaan tambahan Maret yang ditolak: 4 order di gedung perkantoran dan 6 order di kawasan komersial.
3. Volume setelah skenario = volume dilayani dan ditagih × (1 + skenario volume). Inilah "unit terjual" lapis umum (per lokasi: jumlah atas lingkup, m² dan order dijumlah lurus).
4. Order tambahan selesai tanpa tagihan diisi langsung dan tidak terkena skenario volume. Order ini **di luar** volume butir 1 sampai 3, bukan bagian darinya.

Per lingkup (jumlah atas lokasi):
- unit ditagih = jumlah volume setelah skenario (butir 3);
- unit tanpa tagihan = jumlah butir 4;
- **unit dikerjakan** = unit ditagih + unit tanpa tagihan. Pekerjaan tambahan: Januari 75 + 3 = 78; Februari 48 + 1 = 49; Maret (102 − 10) + 5 = 97 order.

Pendapatan memakai unit ditagih; jam orang, jam alat, material, dinas, dan subkontraktor memakai unit dikerjakan. Volume tidak dibatasi kapasitas orang atau alat. Jumlah orang tidak mengikuti luas: luas yang turun di Februari tidak mengurangi gaji, hanya menaikkan beban tenaga menganggur (K-33).
Input: L3.OPS53.LUAS_DILAYANI, L3.OPS53.ORDER_TAMBAHAN (hasilnya mengisi L2.E8.PERMINTAAN; jangan mengisi L2.E8.PERMINTAAN), L2.E8.TOLAK_UNIT (diisi langsung), L3.OPS53.ORDER_TAK_TAGIH (mengisi L2.E8.VOL_TAK_TAGIH; jangan mengisi L2.E8.VOL_TAK_TAGIH).

**K-13 Tarif dan pendapatan kotor.** Pendapatan diakui pada bulan layanan diberikan. Per lingkup × lokasi:
- Tarif per satuan lingkup = biaya dasar per satuan × (1 + markup). Contoh kebersihan × gedung perkantoran: 8.600 × 1,30 = 11.180 per m² per bulan; pekerjaan tambahan × kawasan komersial: 1.365.000 × 1,40 = 1.911.000 per order.
- Tarif setelah skenario = tarif × (1 + skenario harga).
- Pendapatan kotor = volume setelah skenario (K-12 butir 3) × tarif setelah skenario.

"Biaya dasar per satuan" di sini adalah angka perhitungan nilai kontrak, **bukan** biaya sebenarnya; ia tidak dibandingkan dengan beban pokok dan tidak masuk beban pokok. Tarif tidak diindeks inflasi atau upah.
Input: L3.OPS53.BIAYA_DASAR_UNIT, L3.OPS53.MARKUP_KONTRAK (hasilnya mengisi L2.E8.HARGA; jangan mengisi L2.E8.HARGA).

**K-14 Potongan KPI dan diskon kontrak.** Per lingkup × lokasi:
- Diskon kontrak = pendapatan kotor × persen diskon kontrak. Kosong di masukan ini, jadi nol.
- Nilai potongan KPI = jam pos kosong × potongan per jam pos kosong, dalam rupiah.
- Persen potongan KPI = nilai potongan KPI ÷ (pendapatan kotor − diskon kontrak). Bila pembaginya nol, persennya nol.
- Potongan KPI yang dibukukan ("potongan SLA" engine) = (pendapatan kotor − diskon kontrak) × persen itu. Hasilnya **sama dengan nilai potongan KPI dalam rupiah**, selama pendapatannya tidak nol; persen hanya perantara.

Potongan KPI mengurangi pendapatan. Di masukan berisi: keamanan × pabrik (24, 36, 12 jam × 150.000 = 3,6; 5,4; 1,8 juta), kebersihan × kawasan komersial (16, 0, 20 jam × 100.000 = 1,6; 0; 2 juta), dan keamanan × gedung perkantoran (hanya Maret, 12 jam × 175.000 = 2,1 juta). Jam pos kosong **hanya** menimbulkan potongan ini: ia tidak mengurangi luas dilayani, jam dibutuhkan (K-21), jam tersedia, atau gaji.
Input: L3.OPS53.JAM_POS_KOSONG, L3.OPS53.POTONGAN_PER_JAM (hasilnya mengisi L2.E8.POTONGAN_SLA_PCT; jangan mengisi L2.E8.POTONGAN_SLA_PCT), L2.E8.DISKON_PCT (kosong).

**K-15 Pendapatan penagihan ulang biaya dinas.** Per lingkup = biaya dinas lingkup itu (K-26, sudah diindeks) × porsi biaya dinas yang ditagihkan ulang (hanya pekerjaan tambahan, 50%) × (unit ditagih ÷ unit dikerjakan lingkup itu, K-12). Jadi hanya biaya dinas atas order yang **ditagih** yang ditagihkan ulang; biaya dinas order tanpa tagihan tetap menjadi beban (K-26) tetapi tidak ditagihkan. Januari: 4.698.720 × 50% × 75 ÷ 78 = 2.259.000. Bila unit dikerjakan nol, hasilnya nol. Diakui pada bulan yang sama dan dianggap **diterima tunai** bulan itu: tidak menimbulkan piutang dan tidak ikut aset kontrak. Seluruhnya kena PPN keluaran (K-80). Bukan dasar komisi (K-41) dan tidak mengurangi biaya dinas di beban pokok.
Input: L2.E8.TAGIH_DINAS_PCT (diisi langsung).

**K-16 Pendapatan neto dan pendapatan bersih di laporan.** Pendapatan neto per lingkup × lokasi = pendapatan kotor − diskon kontrak − potongan KPI. Pendapatan neto per lokasi (jumlah atas lingkup) adalah dasar aset kontrak dan dasar pengakuan dari uang muka (K-19). Pendapatan bersih di laporan = jumlah pendapatan neto semua lingkup dan lokasi (2.347.328.500 di Januari) + jumlah pendapatan penagihan ulang biaya dinas (K-15; 2.259.000 di Januari).

**K-17 Blok dan isian yang tidak dipakai.** Semuanya netral bila kosong: porsi penjualan ke engine lain, harga bahan dalam valuta asing.
Input (semuanya kosong): L2.E8.PORSI_INTERNAL, L2.E8.HARGA_USD.

**K-18 Beban penjualan khusus engine.** Nominal rupiah per lokasi per bulan (di masukan: beban tender pabrik 6 juta di Februari dan kawasan komersial 8 juta di Maret), diisi langsung dan tidak diindeks. Disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tetapi tidak masuk akrual (K-66).
Input: L2.E8.BEBAN_JUAL_LAIN.

**K-19 Aset kontrak, uang muka kontrak, dan dasar tagihan.** Per lokasi, berurutan:
1. **Aset kontrak (pekerjaan selesai belum ditagih)**, saldo akhir bulan = pendapatan neto lokasi itu bulan itu (K-16) × hari pekerjaan selesai belum ditagih (10, 12, 8 hari) ÷ hari kalender. Saldo dihitung ulang tiap bulan.
2. **Uang muka kontrak diterima** diisi per bulan (di masukan: kawasan komersial 300 juta di Januari, pabrik 150 juta di Maret). Uang itu diterima tunai pada bulan diisi dan menambah liabilitas kontrak sebesar nominalnya. Isiannya **tanpa PPN**; PPN-nya terutang pada bulan diterima (butir 6) dan ditagih di atas nominal itu.
3. **Pendapatan diakui dari uang muka** bulan itu = yang **lebih kecil** antara (saldo liabilitas kontrak akhir bulan lalu + uang muka kontrak diterima bulan itu) dan pendapatan neto lokasi itu bulan itu. Saldo pembuka ikut diakui dengan aturan yang sama. Januari: pabrik 100 juta (saldo pembuka), kawasan komersial 50 + 300 = 350 juta; Maret: pabrik 150 juta; selain itu nol.
4. **Liabilitas kontrak (pendapatan diterima di muka)**, saldo akhir = saldo akhir bulan lalu + uang muka kontrak diterima − pendapatan diakui dari uang muka. Di masukan ini nol di akhir setiap bulan, karena seluruh uang muka selalu habis diakui.
5. **Dasar tagihan** bulan itu = pendapatan neto lokasi − (aset kontrak akhir bulan itu − aset kontrak akhir bulan lalu) − pendapatan diakui dari uang muka. Bila aset kontrak turun, dasar tagihan lebih besar. Angka ini tidak dibatasi nol (di masukan ini selalu positif).
6. **Dasar PPN keluaran** bulan itu = dasar tagihan (butir 5) + uang muka kontrak diterima bulan itu (butir 2). Belum dikalikan porsi kena PPN (K-80). Berbeda dari dasar tagihan hanya di kawasan komersial Januari (+300 juta) dan pabrik Maret (+150 juta).

Pengakuan dari uang muka **bukan tambahan pendapatan**; ia hanya memindahkan bagian pendapatan yang sudah dibayar keluar dari dasar tagihan. Dasar tagihan, bukan pendapatan neto dan bukan dasar PPN, yang menjadi dasar piutang usaha (K-90); uang muka tidak menimbulkan piutang karena diterima tunai. PPN atas uang muka dipungut sekali, saat uangnya diterima; pendapatan yang kemudian diakui darinya sudah keluar dari dasar tagihan, jadi tidak kena PPN lagi.

**Saldo pembuka uang muka kontrak** (100 juta pabrik, 50 juta kawasan komersial) dianggap **sudah dipungut PPN-nya sebelum horizon**: ia tidak masuk dasar PPN keluaran di bulan mana pun, juga tidak saat diakui sebagai pendapatan di Januari.

Contoh kawasan komersial Januari: 810.648.500 − (209.199.612,90 − 180.000.000) − 350.000.000 = 431.448.887,10; dasar PPN keluarannya 431.448.887,10 + 300.000.000 = 731.448.887,10.
Aset kontrak semua lokasi masuk "aset operasi lain engine" (K-95); liabilitas kontrak semua lokasi masuk "liabilitas operasi lain engine" (K-96). Uang muka kontrak di sini terpisah dari uang muka pelanggan lapis umum (K-93).
Input: L2.E8.HARI_BELUM_TAGIH, L2.E8.UM_KONTRAK_TERIMA.
Saldo awal: L2.E8.ASET_BELUM_TAGIH dan L2.E8.PDPT_MUKA per lokasi.

---

## C. Jam kerja dan biaya langsung layanan

Semua biaya di bagian ini memakai **unit dikerjakan** per lingkup (K-12), dan seluruhnya menjadi beban pokok bulan itu (K-37).

**K-20 Jam orang per satuan lingkup dan porsi jam tidak tertagih.** Per lingkup × peran, jumlah dua bagian:
- Bagian kontrak = jam operasi lokasi per hari × hari **kerja** bulan itu (K-05) ÷ produktivitas m² per orang per shift. Bila produktivitas kosong atau nol, bagian ini nol.
- Bagian order = jam per order tambahan (diisi hanya untuk pekerjaan tambahan: teknisi 6 jam, petugas kebersihan 4 jam).

Pasangan yang berisi dan nilainya di Januari dan Maret (26 hari kerja), lalu Februari (24 hari kerja):

| Lingkup × peran | Hitungan | Jan, Mar | Feb |
|---|---|---|---|
| kebersihan × petugas kebersihan | 8 × hari kerja ÷ 1.250 | 0,1664 | 0,1536 |
| keamanan × petugas keamanan | 24 × hari kerja ÷ 12.000 | 0,052 | 0,048 |
| mekanikal elektrikal × teknisi mekanikal elektrikal | 16 × hari kerja ÷ 12.000 | 0,0346667 (416 ÷ 12.000) | 0,032 |
| taman × petugas taman dan pest control | 8 × hari kerja ÷ 2.000 | 0,104 | 0,096 |
| pest control × petugas taman dan pest control | 8 × hari kerja ÷ 40.000 | 0,0052 | 0,0048 |
| pekerjaan tambahan × teknisi; × petugas kebersihan | diisi | 6; 4 | 6; 4 |

Pos keamanan yang buka 24 jam juga dihitung dengan hari **kerja**, bukan hari kalender. Jam operasi yang dipakai adalah jam operasi lokasi, bukan jam kerja per orang per hari di K-10.

Porsi jam tambahan yang tidak tertagih diisi langsung per lingkup: porsi pekerjaan ulang (kebersihan 2%, taman 1%, pekerjaan tambahan 5%), porsi mutu dan penyeliaan (kebersihan dan mekanikal elektrikal 3%; keamanan, taman, dan pest control 2%), porsi tunggu dan perjalanan (pekerjaan tambahan 8%). Ketiganya dijumlah lurus dan dikenakan pada jam semua peran lingkup itu.
Input: L3.OPS53.JAM_OPERASI_LOKASI, L3.OPS53.PRODUKTIVITAS_M2, L3.OPS53.JAM_TEKNISI_ORDER (hasilnya mengisi L2.E8.JAM_UNIT; jangan mengisi L2.E8.JAM_UNIT), L2.E8.ULANG_PCT, L2.E8.QC_PCT, L2.E8.TUNGGU_PCT.

**K-21 Jam dibutuhkan per peran, utilisasi, dan porsi kapasitas terserap.** Per peran, dijumlahkan atas lingkup:
- Jam tertagih = unit ditagih lingkup × jam orang per satuan (lingkup × peran).
- Jam pekerjaan tanpa tagihan = unit tanpa tagihan lingkup × jam orang per satuan.
- Jam pekerjaan ulang = unit dikerjakan lingkup × jam orang per satuan × porsi pekerjaan ulang lingkup.
- Jam mutu dan jam tunggu dihitung dengan cara yang sama memakai porsinya masing-masing.
- **Jam dibutuhkan** peran = jumlah kelima angka di atas. Januari petugas kebersihan: 95.000 × 0,1664 × 1,05 + 78 × 4 × 1,13 = 16.950,96 jam.

Lalu:
- Utilisasi total peran = jam dibutuhkan peran ÷ jam tersedia **reguler** peran (K-10, tanpa jam lembur).
- **Utilisasi peran penentu** = utilisasi total yang **terbesar** di antara keempat peran: 0,983884 di Januari dan Maret (petugas taman dan pest control) dan 0,819218 di Februari (petugas kebersihan).
- **Porsi kapasitas orang terserap** = min(1; jumlah jam dibutuhkan semua peran ÷ jumlah jam **kapasitas** semua peran (K-10, termasuk jam lembur)). Hasilnya 0,921809; 0,782489; 0,917163.

Jadi ada dua ukuran yang berbeda: utilisasi peran penentu (per peran, penyebut tanpa lembur) dipakai faktor serap overhead tetap (K-31); porsi kapasitas terserap (semua peran digabung, penyebut dengan lembur) dipakai pembebanan upah langsung (K-33). Jam menganggur per peran dan utilisasi tertagih hanya memo.

**K-22 Jam orang dan jam alat per lingkup (dasar alokasi).** Per lingkup:
- Jam orang lingkup = unit dikerjakan × jumlah jam orang per satuan keempat peran (K-20) × (1 + porsi pekerjaan ulang + porsi mutu + porsi tunggu). Pekerjaan tambahan Januari: 78 × 10 × 1,13 = 881,4 jam.
- Jam alat lingkup = unit dikerjakan × jumlah jam peralatan per satuan ketiga peralatan × (1 + porsi pekerjaan ulang). Porsi mutu dan porsi tunggu **tidak** menambah jam alat. Pekerjaan tambahan Januari: 78 × (2 + 3 + 1,5) × 1,05 = 532,35 jam.

Jumlah jam orang semua lingkup sama dengan jumlah jam dibutuhkan semua peran (K-21).
Input: L3.OPS53.JAM_ALAT_LINGKUP (mengisi L2.E8.JAM_ALAT_UNIT; jangan mengisi L2.E8.JAM_ALAT_UNIT).

**K-23 Pemakaian material.** Pemakaian rencana per lingkup × material = unit dikerjakan lingkup × material per satuan lingkup × (1 + porsi pekerjaan ulang lingkup) × (1 + selisih pemakaian material itu: bahan kimia kebersihan 3%, material dan suku cadang 2%). Porsi mutu dan tunggu tidak menambah material. Contoh kebersihan × bahan kimia Januari: 95.000 × 0,012 × 1,02 × 1,03 = 1.197,684. Pemakaian per material = jumlah atas semua lingkup.
Input: L3.OPS53.MATERIAL_UNIT (mengisi L2.E8.RESEP; jangan mengisi L2.E8.RESEP), L2.E8.SELISIH_PAKAI (diisi langsung).

**K-24 Harga, rencana pembelian, dan stok material (satuan).** Per material:
- Harga beli setelah skenario = harga beli rupiah × (1 + skenario bahan). Harga tanpa PPN dan **tidak diindeks inflasi**.
- Target stok akhir = pemakaian material itu **bulan berikut** (K-03; untuk Maret pemakaian Maret sendiri) × hari stok (20; 45) ÷ hari kalender **bulan itu**. Contoh bahan kimia Januari: 1.361,763 × 20 ÷ 31 = 878,5568.
- Jumlah dibeli = pemakaian + target stok akhir − stok akhir bulan lalu, **minimal nol**.
- Stok akhir = stok akhir bulan lalu + jumlah dibeli − pemakaian.
- Nilai pembelian = jumlah dibeli × harga beli setelah skenario.

Jumlah nilai pembelian kedua material adalah "pembelian bahan" lapis umum: dasar PPN masukan (K-81) dan utang usaha (K-91).
Input: L2.E8.HARGA_LOKAL, L2.E8.DIO_BAHAN.
Saldo awal: stok per material (L2.E8.STOK_UNIT di `saldo_awal.csv`).

**K-25 Persediaan material: rata-rata tertimbang bulanan, dan biaya material per lingkup.** Per material:
- Harga rata-rata = (saldo Rp akhir bulan lalu + nilai pembelian) ÷ (stok akhir bulan lalu + jumlah dibeli).
- Nilai material dipakai = pemakaian per material (K-23) × harga rata-rata.
- Saldo akhir Rp = saldo akhir bulan lalu + nilai pembelian − nilai material dipakai.

Biaya material per lingkup × material = pemakaian rencana lingkup × material (K-23) × harga rata-rata material itu. Bagian selisih pemakaian dan pekerjaan ulang sudah ada di pemakaian, jadi tidak ada beban penyusutan stok tersendiri.
Saldo awal: saldo Rp per material (L2.E8.SALDO_BAHAN) dan stok per material (L2.E8.STOK_UNIT).

**K-26 Biaya dinas dan uang muka dinas.**
- Biaya dinas per lingkup = unit dikerjakan lingkup × satuan perjalanan per satuan lingkup × biaya per satuan perjalanan × indeks inflasi. Hanya pekerjaan tambahan yang berisi: 1 perjalanan per order × 60.000. Januari 78 × 60.000 × 1,004 = 4.698.720.
- Saldo uang muka dinas = jumlah biaya dinas semua lingkup bulan itu × hari uang muka dinas belum dipertanggungjawabkan (5) ÷ hari kalender. Saldo dihitung ulang tiap bulan, tanpa PPN, dan masuk "aset operasi lain engine" (K-95).

Biaya dinas seluruhnya masuk beban pokok lingkup (bruto; bagian yang ditagihkan ulang diakui sebagai pendapatan, K-15).
Input: L2.E8.DINAS_UNIT, L2.E8.TARIF_DINAS, L2.E8.HARI_UM_DINAS.
Saldo awal: L2.E8.UM_DINAS.

**K-27 Subkontraktor dan biaya langsung lain.**
- Biaya subkontraktor per lingkup = unit dikerjakan lingkup × biaya subkontraktor per satuan × indeks inflasi (di masukan: pest control 400 per m², mekanikal elektrikal 300 per m²). Biaya ini di samping jam orang lingkup itu, bukan penggantinya.
- Biaya langsung lain per lingkup diisi nominal per bulan dan tidak diindeks (di masukan: mekanikal elektrikal 15 juta di Februari, keamanan 9 juta di Maret).

Input: L3.OPS53.BIAYA_SUBKON_UNIT (mengisi L2.E8.SUBKON_UNIT; jangan mengisi L2.E8.SUBKON_UNIT), L2.E8.BIAYA_LAIN.

---

## D. Aset pengembangan yang dikelola engine

**K-28 Biaya pengembangan prosedur kerja dikapitalisasi.** Sebagian biaya SDM tidak langsung dan staf penyelia dikapitalisasi sebagai aset pengembangan (PSAK 238).
- Dikapitalisasi bulan itu = (biaya SDM kelompok TIDAK_LANGSUNG + biaya SDM kelompok STAF_PABRIK, K-58) × porsi biaya bersama engine (= 1) × porsi dikapitalisasi (5%, 5%, 8%). Jumlah ini **dikeluarkan** dari pool 1 dan pool 2 (K-29).
- Amortisasi **kapitalisasi baru**: tiap jumlah yang dikapitalisasi diamortisasi garis lurus sebesar jumlah itu ÷ masa amortisasi (36 bulan), **mulai bulan kapitalisasi itu sendiri**, selama masa amortisasinya. Bagian ini bulan itu = jumlah cicilan semua kapitalisasi sejak Januari 2027 yang masanya masih berjalan (202.747,49; 405.494,98; 729.890,96). Bila masa amortisasi dikosongkan, bagian ini nol.
- Amortisasi **saldo pembuka** aset pengembangan 31 Des 2026 (60 juta) = saldo pembuka ÷ sisa masa amortisasi saldo pembuka, cicilan tetap mulai Januari 2027, berhenti saat saldo pembuka habis. Isian sisa masa itu **kosong** di masukan ini, dan kosong berarti saldo pembuka **tidak diamortisasi** (bukan memakai masa amortisasi 36 bulan). Jadi bagian ini nol dan 60 juta itu dibawa terus.
- Amortisasi bulan itu = jumlah kedua bagian.
- Saldo akhir = saldo akhir bulan lalu + dikapitalisasi − amortisasi.

Penyajian:
- Neraca: saldo aset pengembangan = "aset tetap kelolaan engine", bagian dari jumlah aset (K-102), di luar modal kerja.
- Arus kas: jumlah yang dikapitalisasi disajikan sebagai pengeluaran arus kas investasi (K-103). Gajinya sendiri dibayar seperti biaya SDM lain (K-56).
- PPN: kapitalisasi ini kapitalisasi biaya dalam, **tidak** masuk dasar PPN masukan dan tidak menimbulkan utang.
- Laba rugi: amortisasi masuk beban pokok penjualan **langsung** (K-37), tidak dibagi ke lingkup, tidak lewat pool, dan tidak terkena faktor serap; ia termasuk penyusutan total (K-101).

Input: L2.E8.PORSI_KAPITAL, L2.E8.MASA_AMORT_PENGEMBANGAN, L2.E8.SISA_MASA_PENGEMBANGAN (kosong).
Saldo awal: L2.E8.SALDO_PENGEMBANGAN.

---

## E. Upah langsung, pool biaya layanan, dan beban pokok

**K-29 Pool biaya layanan.** Sepuluh pool, dengan sifat dan basis alokasi. "Tujuan PABRIK" dan kelompok SDM "pabrik" pada lapis umum di paket ini berarti operasi layanan di lokasi; jangan dikacaukan dengan `lokasi pabrik`, yang adalah nama satu lokasi pelanggan.

| No | Pool | Isi | Sifat | Basis alokasi |
|---|---|---|---|---|
| 1 | Upah tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) × (1 − porsi dikapitalisasi, K-28) | SEMI | jam orang lingkup |
| 2 | Gaji staf penyelia | Biaya SDM kelompok STAF_PABRIK × (1 − porsi dikapitalisasi) | TETAP | jam orang lingkup |
| 3 | Penyusutan peralatan layanan | **Seluruh** penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64), termasuk kendaraan operasi dan gudang sewa | TETAP | jam alat lingkup |
| 4 | Pemeliharaan dan kalibrasi peralatan | Bagian dasar: dasar × indeks inflasi | SEMI | jam alat lingkup |
| 5 | Kendaraan operasional | Bagian dasar: dasar × indeks inflasi | SEMI | jam orang lingkup |
| 6 | Akreditasi dan lisensi layanan | Dasar × indeks inflasi | TETAP | unit dikerjakan lingkup |
| 7 | Utilitas operasi | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | jam alat lingkup |
| 8 | Asuransi operasi dan tanggung gugat | Dasar × indeks inflasi | TETAP | jam orang lingkup |
| 9 | Pelatihan dan sertifikasi personel | Dasar × indeks inflasi | TETAP | jam orang lingkup |
| 10 | Pemeliharaan fasilitas operasi | Dasar × indeks inflasi | TETAP | luas area lingkup |

Jam orang lingkup dan jam alat lingkup ada di K-22; unit dikerjakan lingkup di K-12. Basis pool 6 menjumlah m² dan order apa adanya, jadi pekerjaan tambahan hanya menerima 78 ÷ 460.078 bagian di Januari. **Luas area lingkup** di pool 10 adalah luas ruang fasilitas sendiri yang diisi langsung (120, 40, 90, 60, 30, 50 m²), **bukan** luas dilayani di K-12. Pool 1, 2, dan 3 dikalikan porsi biaya bersama engine, yang = 1 karena paket hanya berisi satu engine (kosong berarti nol, bukan 1). Porsi dikapitalisasi hanya mengurangi pool 1 dan 2, tidak pool 3.
Input: L2.E8.POOL_PEML_ALAT_DASAR, L2.E8.POOL_KENDARAAN_DASAR, L2.E8.POOL_LISENSI_DASAR, L2.E8.POOL_UTIL_OPS_DASAR, L2.E8.POOL_ASURANSI_OPS_DASAR, L2.E8.POOL_PELATIHAN_DASAR, L2.E8.POOL_PEML_FASILITAS_DASAR, L2.E8.LUAS_JASA, L2.E8.PORSI_BERSAMA (= 1).

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 7 punya tarif per jam di atas bagian dasarnya, pada harga Desember 2026:
- pool 4 (pemeliharaan dan kalibrasi peralatan): tarif 15.000 per **jam alat**; bagian mengikuti kegiatan = tarif × jumlah jam alat semua lingkup bulan itu (K-22) × indeks inflasi;
- pool 5 (kendaraan operasional): tarif 600 per **jam orang**; bagian mengikuti kegiatan = tarif × jumlah jam orang semua lingkup bulan itu (K-22) × indeks inflasi. Jam orang di sini jam keempat peran, bukan jam kendaraan;
- pool 7 (utilitas operasi): tarif 9.000, 9.000, 9.500 per **jam alat**; bagian mengikuti kegiatan = tarif × jumlah jam alat semua lingkup × indeks inflasi × (1 + skenario energi).

Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk pool tunai (pool 4–10), dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke lingkup menurut porsi basis pool asalnya (jam alat lingkup terhadap jumlah jam alat untuk pool 4 dan 7; jam orang lingkup terhadap jumlah jam orang untuk pool 5), tanpa faktor serap. Ia menambah overhead per lingkup (K-32 butir 5).

Input: L2.E8.POOL_PEML_ALAT_TARIF, L2.E8.POOL_KENDARAAN_TARIF, L2.E8.POOL_UTIL_OPS_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (untuk pool 4, 5, dan 7: bagian dasar saja) × porsi variabel pool itu (pool 1: 20%, pool 4: 40%, pool 5 dan 7: 50%). Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap.
Input: L2.E8.POOL_VAR_PCT.

**K-31 Faktor serap dan beban kapasitas menganggur.**
- Faktor serap = min(1; utilisasi peran penentu (K-21) ÷ utilisasi kapasitas normal (0,90)).
- Bagian tetap yang diserap = bagian tetap tiap pool × faktor serap. Bagian tetap yang tidak terserap (jumlah bagian tetap semua pool − jumlah yang diserap) dibebankan sebagai "Beban kapasitas menganggur" di beban pokok penjualan bulan itu, tidak dibagi ke lingkup. Bagian variabel selalu terserap penuh.

Di masukan ini faktor serap 1 di Januari dan Maret, dan 0,910243 di Februari (beban kapasitas menganggur 25.444.421,59).
Input: L2.E8.KAP_NORMAL.

**K-32 Urutan dan cara alokasi pool.**
1. Kumpulkan sepuluh pool (K-29; untuk pool 4, 5, dan 7 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke lingkup menurut porsi basis lingkup itu terhadap jumlah basis semua lingkup (jam orang, jam alat, unit dikerjakan, atau luas area; lihat tabel K-29).
5. Tambahkan bagian mengikuti kegiatan per lingkup (K-29a). Hasilnya **overhead per lingkup**.

Tidak ada alokasi bertahap antarpool. Bila jumlah basis suatu pool nol, (variabel + tetap terserap) pool itu masuk beban kapasitas menganggur (tidak terjadi di masukan ini).

**K-33 Upah langsung per lingkup dan beban tenaga menganggur.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan termasuk lembur, upah harian, THR, bonus, BPJS) × porsi biaya bersama (= 1) dipecah dua:
- Upah langsung terserap = biaya itu × porsi kapasitas orang terserap (K-21). Dibagi ke lingkup menurut porsi jam orang lingkup (K-22) terhadap jumlah jam orang semua lingkup.
- **Beban tenaga menganggur** = biaya itu × (1 − porsi kapasitas orang terserap). Dibebankan langsung ke beban pokok penjualan bulan itu, tidak dibagi ke lingkup.

Satu tarif rata-rata per jam berlaku untuk keempat peran: tidak ada upah per peran. Upah langsung tidak terkena faktor serap overhead (K-31). Upah harian sendiri dihitung di K-52.

**K-36 Varians biaya layanan.** Pada bulan BP varians nol.
Input: L2.E8.BIAYA_GL, L2.E8.BIAYA_KARTU (kosong pada bulan BP).

**K-37 Beban pokok penjualan di laporan.** Beban pokok per lingkup = jumlah biaya material kedua bahan (K-25)
- \+ upah langsung per lingkup (K-33)
- \+ biaya dinas (K-26, bruto)
- \+ biaya subkontraktor dan biaya langsung lain (K-27)
- \+ overhead per lingkup (K-32).

Beban pokok penjualan di laporan = jumlah beban pokok semua lingkup + beban kapasitas menganggur (K-31) + beban tenaga menganggur (K-33) + amortisasi aset pengembangan (K-28) + varians (nol, K-36). Jasa tidak bersediaan: seluruh biaya layanan dibebankan pada bulan terjadinya; yang tersisa di neraca hanya persediaan material (K-25) dan aset pengembangan (K-28). Sebagai kontrol: jumlah overhead semua lingkup + beban kapasitas menganggur = jumlah nilai sepuluh pool + bagian mengikuti kegiatan; jumlah upah langsung semua lingkup + beban tenaga menganggur = biaya SDM kelompok LANGSUNG.

**K-38 Pembagian jam dan biaya ke lokasi (rincian, tidak memengaruhi laporan).** Per lokasi, untuk tiap lingkup dibagi menurut porsi volume setelah skenario lingkup × lokasi terhadap unit **ditagih** lingkup itu (K-12), lalu dijumlah atas lingkup:
- Jam orang rencana per lokasi = jumlah atas lingkup dari jam orang lingkup (K-22) × porsi itu.
- Biaya langsung per lokasi = jumlah atas lingkup dari beban pokok lingkup (K-37, sudah memuat overhead dan biaya order tanpa tagihan) × porsi itu.
- Margin per lokasi = pendapatan neto lokasi (K-16) − biaya langsung lokasi.

Order tanpa tagihan **tidak** ikut porsi: biayanya tersebar ke semua lokasi menurut order ditagih. Beban kapasitas menganggur, beban tenaga menganggur, amortisasi pengembangan, dan pendapatan penagihan ulang biaya dinas tidak dibagi ke lokasi, jadi jumlah margin lokasi berbeda dari laba kotor laporan.

---
