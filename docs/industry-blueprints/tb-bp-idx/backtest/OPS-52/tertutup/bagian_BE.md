## B. Orang-bulan, tarif kontrak, pendapatan, dan tenaga

Satuan "layanan" engine di paket ini adalah **orang-bulan ditempatkan**. Hitungan volume dan pendapatan per lini penempatan (`p`) dan jenis klien (`c`); hitungan jam per peran (`r`); jam alat per peralatan (`s`); perlengkapan per bahan (`m`, hanya seragam dan perlengkapan). Orang, orang-bulan, set, dan jam boleh pecahan; tidak ada pembulatan di langkah mana pun.

**K-10 Tenaga langsung per peran dan jam tersedia.** Per peran:
- Hari hadir per orang = hari kerja bulan itu (K-05) − hari tidak hadir per orang peran itu (tenaga tetap 1,5 hari; tenaga pengganti 0).
- Orang bulanan peran = jumlah orang kelompok LANGSUNG (K-50) × porsi peran. Porsi tenaga tetap 1 dan tenaga pengganti 0, jadi seluruh 484, 484, dan 492 orang adalah tenaga tetap.
- Orang tenaga pengganti **dihitung, bukan diisi** = jam dibutuhkan tenaga pengganti (K-21 butir 1) ÷ (jam kerja per orang per hari × hari hadir per orang tenaga pengganti). Januari 8.537,75 ÷ (8 × 26) = 41,05 orang. Tenaga tetap tidak punya pekerja harian (nol).
- Jam tersedia reguler = (orang bulanan peran + orang pengganti peran itu) × jam kerja per orang per hari × hari hadir per orang. Januari tenaga tetap: 484 × 8 × 24,5 = 94.864 jam.
- Jam kapasitas = jam tersedia reguler + jam lembur dibayar peran itu (hanya tenaga tetap: 1.500, 1.300, 1.700 jam). Jam lembur di sini **hanya menambah kapasitas**; biaya lembur dihitung lewat persen lembur di K-51 dan tidak bergantung pada jam ini.
- Jam pekerja harian = orang tenaga pengganti × jam kerja per orang per hari × hari hadir per orang. Angka ini dasar upah harian (K-52).

Karena orang pengganti diturunkan dari kebutuhannya, jam tersedia dan jam pekerja harian tenaga pengganti selalu sama dengan jam dibutuhkannya. Kapasitas tenaga tetap memakai 8 jam per hari dan hari hadir, **bukan** jam per shift dan shift per bulan lini di K-20.
Input: L2.E8.PORSI_PERAN, L2.E8.JAM_SHIFT, L2.E8.HARI_ABSEN, L3.OPS52.JAM_LEMBUR_DIBAYAR (mengisi L2.E8.JAM_LEMBUR), L1.1.HARI_LIBUR. Orang pengganti mengisi L2.E8.HC_HARIAN_R; jangan mengisi L2.E8.HC_HARIAN_R dan L2.E8.JAM_LEMBUR.

**K-11 Peralatan.** Per peralatan: jam alat tersedia = jumlah unit × jam operasi per unit per hari × hari kerja bulan itu × (1 − porsi waktu henti). Jam alat tersedia **tidak membatasi volume dan tidak menimbulkan biaya**; ia hanya dipakai utilisasi alat dan cek kapasitas (memo). Jam alat yang dibutuhkan per lini dihitung di K-22 dan menjadi dasar alokasi pool.
Input: L2.E8.UNIT_ALAT, L2.E8.JAM_OPERASI_ALAT, L2.E8.HENTI_ALAT_PCT.

**K-11a Shift tambahan.** Engine E8 **tidak punya** blok shift: tidak ada shift cadangan, biaya shift, atau pembulatan ke atas. Jam per shift dan shift per bulan di K-20 hanya mengubah orang-bulan menjadi jam. Jam dibutuhkan yang melebihi kapasitas tidak dibatasi dan tidak menimbulkan biaya tambahan; ia hanya memunculkan cek kapasitas (memo).

**K-12 Orang-bulan ditempatkan.** Per lini penempatan × jenis klien, berurutan:
1. Tingkat terisi = 1 − posisi kosong dalam orang-hari ÷ (posisi kontrak × hari **kalender** bulan itu). Bila posisi kontrak nol, tingkat terisi 1 (tidak terjadi di masukan ini: 24 kombinasi semuanya terisi).
2. Orang-bulan ditempatkan = posisi kontrak × tingkat terisi (sama dengan posisi kontrak − orang-hari kosong ÷ hari kalender). Contoh satpam × klien manufaktur Januari: 60 − 20 ÷ 31 = 59,3548.
3. Volume dilayani dan ditagih = orang-bulan ditempatkan − yang ditolak karena kapasitas (kosong di masukan ini, jadi nol).
4. Volume setelah skenario = volume dilayani dan ditagih × (1 + skenario volume). Inilah "unit terjual" lapis umum (per jenis klien: jumlah atas lini).
5. Orang-bulan tanpa tagihan (satpam cadangan) diisi langsung dan tidak terkena skenario volume: 2 orang-bulan per bulan, hanya satpam × klien manufaktur.

Per lini penempatan (jumlah atas jenis klien):
- unit ditagih = jumlah volume setelah skenario (butir 4);
- unit tanpa tagihan = jumlah butir 5;
- **unit dikerjakan** = unit ditagih + unit tanpa tagihan. Satpam Januari: 152,5806 + 2 = 154,5806.

Pendapatan memakai unit ditagih; jam orang, jam alat, dan seragam memakai unit dikerjakan. Volume **tidak** dibatasi jumlah tenaga tetap atau jam kapasitas, dan jumlah tenaga tetap tidak mengikuti posisi kontrak: posisi promotor yang turun di Februari tidak mengurangi gaji, hanya menaikkan beban tenaga menganggur (K-33).
Input: L3.OPS52.POS_KONTRAK, L3.OPS52.POSISI_KOSONG_HARI (hasilnya mengisi L2.E8.PERMINTAAN; jangan mengisi L2.E8.PERMINTAAN), L2.E8.TOLAK_UNIT (kosong), L2.E8.VOL_TAK_TAGIH.

**K-13 Tarif kontrak dan pendapatan kotor.** Pendapatan diakui pada bulan orang ditempatkan. Per lini penempatan × jenis klien:
- Indeks tarif jenis klien = hasil kali (1 + kenaikan tarif menurut klausul eskalasi) dari Januari 2027 sampai dan **termasuk** bulan itu. Eskalasi 6% berlaku Januari untuk klien manufaktur dan klien jasa keuangan, Februari untuk klien perkantoran, Maret untuk klien ritel; sesudah berlaku ia tetap dipakai bulan-bulan berikutnya. Indeks: manufaktur dan jasa keuangan 1,06 di ketiga bulan; perkantoran 1; 1,06; 1,06; ritel 1; 1; 1,06.
- Tarif per orang-bulan = biaya per orang per bulan menurut kontrak × (1 + markup biaya layanan) × indeks tarif jenis klien. Contoh satpam × klien manufaktur: 7.100.000 × 1,14 × 1,06 = 8.579.640.
- Tarif setelah skenario = tarif per orang-bulan × (1 + skenario harga).
- Pendapatan kotor = volume setelah skenario (K-12 butir 4) × tarif setelah skenario.

"Biaya per orang per bulan" di sini adalah angka penawaran di kontrak, **bukan** biaya sebenarnya; ia tidak dibandingkan dengan gaji dan tidak masuk beban pokok. Tarif tidak diindeks inflasi dan tidak diindeks upah. Potongan karena posisi kosong sudah terjadi lewat orang-bulan (K-12), bukan lewat tarif.
Input: L3.OPS52.BIAYA_ORANG, L3.OPS52.MARKUP_FEE, L3.OPS52.ESKALASI_TARIF (hasilnya mengisi L2.E8.HARGA; jangan mengisi L2.E8.HARGA).

**K-14 Potongan SLA dan diskon kontrak.** Per lini penempatan × jenis klien:
- Diskon kontrak = pendapatan kotor × persen diskon kontrak. Kosong di masukan ini, jadi nol.
- Potongan SLA = (pendapatan kotor − diskon kontrak) × persen potongan SLA. Di masukan berisi: satpam × klien jasa keuangan (2%, 2%, 1%), petugas kebersihan × klien perkantoran (1,5%, 2,5%, 1,5%), tenaga administrasi × klien jasa keuangan (1% tiap bulan), dan promotor penjualan × klien ritel (hanya Februari, 3%).

Keduanya mengurangi pendapatan.
Input: L3.OPS52.POTONGAN_SLA_PCT (mengisi L2.E8.POTONGAN_SLA_PCT; jangan mengisi L2.E8.POTONGAN_SLA_PCT), L2.E8.DISKON_PCT (kosong).

**K-15 Penagihan ulang biaya perjalanan.** Bila diisi, pendapatan ini = biaya perjalanan dinas lini × porsi yang ditagih ulang × (unit ditagih ÷ unit dikerjakan lini, K-12), jadi perjalanan untuk orang-bulan tanpa tagihan tidak ditagih ulang. Biaya perjalanan kosong di masukan ini (K-26), jadi nol.
Input: L2.E8.TAGIH_DINAS_PCT (kosong).

**K-16 Pendapatan neto dan pendapatan bersih di laporan.** Pendapatan neto per lini penempatan × jenis klien = pendapatan kotor − diskon kontrak − potongan SLA. Pendapatan neto per jenis klien (jumlah atas lini) adalah dasar komisi lapis umum (K-41), dasar aset kontrak, dan dasar pengakuan dari uang muka (K-19). Pendapatan bersih di laporan = jumlah pendapatan neto semua lini dan jenis klien (4.074.797.497,07 di Januari) + penagihan ulang biaya perjalanan (nol). **Lembur tertagih tidak menghasilkan pendapatan** di model ini: jam lembur tertagih hanya memo.
Input: L3.OPS52.JAM_LEMBUR_TERTAGIH (memo saja).

**K-17 Blok dan isian yang tidak dipakai.** Semuanya netral bila kosong: porsi penjualan ke engine lain, harga bahan dalam valuta asing.
Input (semuanya kosong): L2.E8.PORSI_INTERNAL, L2.E8.HARGA_USD.

**K-18 Beban penjualan khusus engine.** Nominal rupiah per jenis klien per bulan (di masukan: biaya tender klien jasa keuangan 6 juta di Februari), diisi langsung dan tidak diindeks. Disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tetapi tidak masuk akrual (K-66).
Input: L2.E8.BEBAN_JUAL_LAIN.

**K-19 Aset kontrak, uang muka kontrak, dan dasar tagihan.** Per jenis klien, berurutan:
1. **Aset kontrak (pekerjaan selesai belum ditagih)**, saldo akhir bulan = pendapatan neto jenis klien itu bulan itu (K-16) × hari pekerjaan selesai belum ditagih (5, 3, 5, 3 hari) ÷ hari kalender. Saldo dihitung ulang tiap bulan.
2. **Uang muka kontrak diterima** diisi per bulan (di masukan: klien ritel 120 juta di Maret). Nominal itu di luar PPN, diterima tunai pada bulan diisi, dan menambah liabilitas kontrak sebesar nominalnya. PPN keluarannya terutang pada bulan **diterima** (K-80).
3. **Pendapatan diakui dari uang muka** bulan itu = yang **lebih kecil** antara (saldo liabilitas kontrak akhir bulan lalu + uang muka kontrak diterima bulan itu) dan pendapatan neto jenis klien itu bulan itu. Di Maret klien ritel: min(0 + 120 juta; 851.033.993,55) = 120 juta, jadi uang muka itu habis diakui pada bulan diterimanya.
4. **Liabilitas kontrak (pendapatan diterima di muka)**, saldo akhir = saldo akhir bulan lalu + uang muka kontrak diterima − pendapatan diakui dari uang muka. Di masukan ini nol di akhir setiap bulan, termasuk Maret.
5. **Dasar tagihan** bulan itu = pendapatan neto jenis klien − (aset kontrak akhir bulan itu − aset kontrak akhir bulan lalu) − pendapatan diakui dari uang muka. Bila aset kontrak turun, dasar tagihan lebih besar. Angka ini tidak dibatasi nol (di masukan ini selalu positif).

Pengakuan dari uang muka **bukan tambahan pendapatan**; ia hanya memindahkan bagian pendapatan yang sudah dibayar keluar dari dasar tagihan. Dasar tagihan, bukan pendapatan neto, yang menjadi dasar piutang usaha (K-90). Dasar PPN keluaran = dasar tagihan + uang muka kontrak diterima bulan itu (K-80). Akibatnya uang muka kena PPN sekali, yaitu saat diterima; pendapatan yang kemudian diakui darinya tidak kena PPN lagi dan tidak menimbulkan piutang. **Saldo pembuka uang muka kontrak dianggap sudah dipungut PPN-nya sebelum horizon**, jadi tidak ada PPN atasnya, baik di Januari maupun saat diakui (di masukan ini saldo pembuka itu nol).
Contoh klien ritel Maret: 851.033.993,55 − (137.263.547,35 − 118.840.401,28) − 120.000.000 = 712.610.847,48.
Aset kontrak semua jenis klien masuk "aset operasi lain engine" (K-95); liabilitas kontrak semua jenis klien masuk "liabilitas operasi lain engine" (K-96).
Input: L2.E8.HARI_BELUM_TAGIH, L2.E8.UM_KONTRAK_TERIMA.
Saldo awal: L2.E8.ASET_BELUM_TAGIH dan L2.E8.PDPT_MUKA (nol) per jenis klien.

---

## C. Jam kerja dan biaya langsung penempatan

Semua biaya di bagian ini seluruhnya menjadi beban pokok bulan itu (K-37).

**K-20 Jam per orang-bulan.** Per lini penempatan:
- Jam kerja per orang-bulan = jam kerja per shift × shift per orang per bulan. Contoh Januari: satpam 8 × 26 = 208; pengemudi 9 × 25 = 225; tenaga administrasi 8 × 22 = 176.
- Jam tenaga tetap per orang-bulan = jam kerja per orang-bulan × (1 − porsi jam diisi tenaga pengganti).
- Jam tenaga pengganti per orang-bulan = jam kerja per orang-bulan × porsi jam diisi tenaga pengganti.

Jumlah keduanya selalu sama dengan jam kerja per orang-bulan. Porsi pengganti sudah **termasuk** di dalam jam itu, bukan tambahan. Porsi pekerjaan ulang, porsi mutu, dan porsi tunggu kosong di masukan ini (nol); bila diisi, ketiganya dijumlah dan menambah jam kedua peran.
Input: L3.OPS52.JAM_PER_SHIFT, L3.OPS52.SHIFT_PER_BULAN, L3.OPS52.PORSI_PENGGANTI (hasilnya mengisi L2.E8.JAM_UNIT; jangan mengisi L2.E8.JAM_UNIT), L2.E8.ULANG_PCT, L2.E8.QC_PCT, L2.E8.TUNGGU_PCT (ketiganya kosong).

**K-21 Jam dibutuhkan per peran, utilisasi, dan porsi kapasitas terserap.**
1. **Jam dibutuhkan** peran = jumlah atas lini dari unit dikerjakan lini (K-12, termasuk satpam cadangan tanpa tagihan) × jam peran itu per orang-bulan (K-20). Bagian dari unit ditagih adalah jam tertagih; bagian dari unit tanpa tagihan adalah jam pekerjaan tanpa tagihan (tenaga tetap 382,72 jam dan tenaga pengganti 33,28 jam di Januari). Jam pekerjaan ulang, mutu, dan tunggu nol. Permintaan lembur tidak ditambahkan.
2. Utilisasi total peran = jam dibutuhkan peran ÷ jam tersedia **reguler** peran (K-10, tanpa jam lembur). Tenaga pengganti selalu tepat 1; tenaga tetap 0,9961; 0,9642; 0,9953.
3. **Utilisasi peran penentu** = utilisasi total yang **terbesar** di antara kedua peran; di masukan ini selalu 1 (tenaga pengganti).
4. **Porsi kapasitas orang terserap** = min(1; jumlah jam dibutuhkan kedua peran ÷ jumlah jam **kapasitas** kedua peran (K-10, termasuk jam lembur)). Hasilnya 0,982172; 0,954033; 0,979830.

Jadi ada dua ukuran yang berbeda: utilisasi peran penentu dipakai faktor serap overhead tetap (K-31); porsi kapasitas terserap dipakai pembebanan upah langsung (K-33). Jam menganggur per peran dan utilisasi tertagih hanya memo.

**K-22 Jam orang dan jam alat per lini penempatan (dasar alokasi).** Per lini penempatan:
- Jam orang lini = unit dikerjakan × jam kerja per orang-bulan (kedua peran).
- Jam alat lini = unit dikerjakan × jumlah jam peralatan per orang-bulan ditempatkan **kedua** peralatan. Per orang-bulan: satpam 180 + 4 = 184 jam, pengemudi 20, tenaga produksi dan gudang 8, petugas kebersihan 2; tenaga administrasi dan promotor penjualan nol.

Jumlah jam orang semua lini sama dengan jumlah jam dibutuhkan kedua peran (K-21). Dua lini tanpa jam alat tidak menerima pool berbasis jam alat, termasuk pool penyusutan.
Input: L3.OPS52.JAM_ALAT_PENEMPATAN (mengisi L2.E8.JAM_ALAT_UNIT; jangan mengisi L2.E8.JAM_ALAT_UNIT).

**K-23 Tenaga baru diterima dan pemakaian seragam.** Per lini penempatan:
- Tenaga baru diterima = tenaga keluar atau ditarik + penambahan tenaga untuk kontrak baru (satpam Maret: 5 + 10 = 15).
- Seragam per orang-bulan = tenaga baru diterima × set seragam per orang baru ÷ unit **dikerjakan** lini (K-12). Pembaginya memuat unit tanpa tagihan.
- Pemakaian seragam lini = unit dikerjakan lini × seragam per orang-bulan × (1 + selisih pemakaian 2%). Karena pembagi dan pengalinya sama, hasilnya = tenaga baru diterima × set per orang baru × 1,02; tidak bergantung pada volume. Contoh satpam Januari: 4 × 3 × 1,02 = 12,24 set.
- Pemakaian per bahan = jumlah atas semua lini (47,94; 46,92; 90,78 set).

Tenaga yang sudah bekerja tidak mendapat seragam pengganti.
Input: L3.OPS52.KELUAR_ORANG, L3.OPS52.PENAMBAHAN_ORANG, L3.OPS52.SET_SERAGAM_ORANG (hasilnya mengisi L2.E8.RESEP; jangan mengisi L2.E8.RESEP), L2.E8.SELISIH_PAKAI.

**K-24 Harga, rencana pembelian, dan stok seragam (satuan set).**
- Harga beli setelah skenario = harga beli rupiah × (1 + skenario bahan). Harga tanpa PPN dan **tidak diindeks inflasi** (350.000; 350.000; 365.000).
- Target stok akhir = pemakaian **bulan berikut** (K-03; untuk Maret pemakaian Maret sendiri) × hari stok (60) ÷ hari kalender **bulan itu**. Contoh Januari: 46,92 × 60 ÷ 31 = 90,8129 set.
- Jumlah dibeli = pemakaian + target stok akhir − stok akhir bulan lalu, **minimal nol**.
- Stok akhir = stok akhir bulan lalu + jumlah dibeli − pemakaian.
- Nilai pembelian = jumlah dibeli × harga beli setelah skenario.

Nilai pembelian ini adalah "pembelian bahan" lapis umum: dasar PPN masukan (K-81) dan utang usaha (K-91).
Input: L2.E8.HARGA_LOKAL, L2.E8.DIO_BAHAN.
Saldo awal: stok seragam 120 set (L2.E8.STOK_UNIT di `saldo_awal.csv`).

**K-25 Persediaan seragam: rata-rata tertimbang bulanan, dan biaya seragam per lini.**
- Harga rata-rata = (saldo Rp akhir bulan lalu + nilai pembelian) ÷ (stok akhir bulan lalu + jumlah dibeli).
- Nilai seragam dipakai = pemakaian (K-23) × harga rata-rata.
- Saldo akhir Rp = saldo akhir bulan lalu + nilai pembelian − nilai seragam dipakai.

Biaya seragam per lini penempatan = pemakaian seragam lini (K-23, termasuk selisih pemakaian) × harga rata-rata. Seragam dibebankan penuh saat dipakai; tidak ditangguhkan selama masa kontrak.
Saldo awal: saldo Rp seragam 41.400.000 (L2.E8.SALDO_BAHAN) dan stok (L2.E8.STOK_UNIT).

**K-26 Biaya perjalanan dinas dan uang muka dinas.** Tidak dipakai di masukan ini; biaya, uang muka dinas, dan saldo awalnya nol. Kendaraan antar-jemput dan patroli dibebankan lewat pool (K-29), bukan di sini.
Input (kosong): L2.E8.DINAS_UNIT, L2.E8.TARIF_DINAS, L2.E8.HARI_UM_DINAS.
Saldo awal: L2.E8.UM_DINAS (nol).

**K-27 Biaya rekrutmen (biaya langsung lain) dan subkontraktor.** Per lini penempatan:
- Biaya rekrutmen per orang diterima = kandidat diproses × biaya per kandidat ÷ tenaga baru diterima (K-23).
- Biaya rekrutmen = tenaga baru diterima × biaya rekrutmen per orang diterima, jadi sama dengan kandidat diproses × biaya per kandidat selama ada tenaga baru diterima. Bila tidak ada tenaga baru diterima, biayanya **nol** walau ada kandidat diproses (tidak terjadi di masukan ini). Contoh satpam Januari: 30 × 150.000 = 4.500.000.

Biaya rekrutmen inilah "biaya langsung lain" engine; ia tidak diindeks inflasi, masuk overhead tunai engine (K-66), dan dibebankan penuh pada bulan terjadinya (tidak ditangguhkan). Biaya subkontraktor kosong (nol).
Input: L3.OPS52.KANDIDAT_DIPROSES, L3.OPS52.BIAYA_PER_KANDIDAT (hasilnya mengisi L2.E8.BIAYA_LAIN; jangan mengisi L2.E8.BIAYA_LAIN), L2.E8.SUBKON_UNIT (kosong).

---

## D. Aset pengembangan yang dikelola engine

**K-28 Biaya pengembangan sistem absensi dan penggajian dikapitalisasi.** Sebagian biaya SDM tidak langsung dan staf penyelia dikapitalisasi sebagai aset pengembangan (PSAK 238).
- Dikapitalisasi bulan itu = (biaya SDM kelompok TIDAK_LANGSUNG + biaya SDM kelompok STAF_PABRIK, K-58) × porsi biaya bersama engine (= 1) × porsi dikapitalisasi (10%, 10%, 0%). Jumlah ini **dikeluarkan** dari pool 1 dan pool 2 (K-29).
- Amortisasi: tiap jumlah yang dikapitalisasi diamortisasi garis lurus sebesar jumlah itu ÷ masa amortisasi (36 bulan), **mulai bulan kapitalisasi itu sendiri**, selama masa amortisasinya. Amortisasi bulan itu = jumlah cicilan semua kapitalisasi sejak Januari 2027 yang masanya masih berjalan (405.494,98; 810.989,96; 810.989,96). Bila masa amortisasi dikosongkan, amortisasi atas kapitalisasi ini nol.
- **Saldo pembuka** aset pengembangan 31 Des 2026 (60 juta) hanya diamortisasi bila isian sisa masa saldo pembuka diisi: cicilan tetap = saldo pembuka ÷ sisa masa (nilai Januari), mulai Januari, berhenti saat saldo pembuka habis, dan ditambahkan ke amortisasi bulan itu. Di masukan ini sisa masa itu **kosong**, jadi saldo pembuka **tidak diamortisasi** dan hanya dibawa terus. Kosong tidak berarti memakai masa amortisasi 36 bulan.
- Saldo akhir = saldo akhir bulan lalu + dikapitalisasi − amortisasi.

Penyajian:
- Neraca: saldo aset pengembangan = "aset tetap kelolaan engine", bagian dari jumlah aset (K-102), di luar modal kerja.
- Arus kas: jumlah yang dikapitalisasi disajikan sebagai pengeluaran arus kas investasi (K-103). Gajinya sendiri dibayar seperti biaya SDM lain (K-56).
- TB: jumlah yang dikapitalisasi dicatat sebagai pengurang beban di akun KAPITALISASI_BIAYA (O.2), karena akun gaji tetap memuat gaji penuh.
- PPN: kapitalisasi ini kapitalisasi biaya dalam, **tidak** masuk dasar PPN masukan dan tidak menimbulkan utang.
- Laba rugi: amortisasi masuk beban pokok penjualan **langsung** (K-37), tidak dibagi ke lini penempatan, tidak lewat pool, dan tidak terkena faktor serap; ia termasuk penyusutan total (K-101).

Input: L2.E8.PORSI_KAPITAL, L2.E8.MASA_AMORT_PENGEMBANGAN, L2.E8.SISA_MASA_PENGEMBANGAN (kosong).
Saldo awal: L2.E8.SALDO_PENGEMBANGAN.

---

## E. Upah langsung, pool biaya layanan, dan beban pokok

**K-29 Pool biaya layanan.** Sepuluh pool, dengan sifat dan basis alokasi. "Tujuan PABRIK" dan kelompok SDM "pabrik" pada lapis umum di paket ini berarti operasi penempatan.

| No | Pool | Isi | Sifat | Basis alokasi |
|---|---|---|---|---|
| 1 | Upah tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) × (1 − porsi dikapitalisasi, K-28) | SEMI | jam orang lini |
| 2 | Gaji staf penyelia | Biaya SDM kelompok STAF_PABRIK × (1 − porsi dikapitalisasi) | TETAP | jam orang lini |
| 3 | Penyusutan peralatan layanan | **Seluruh** penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64), termasuk kendaraan dan kantor cabang sewa | TETAP | jam alat lini |
| 4 | Pemeliharaan dan kalibrasi peralatan | Bagian dasar: dasar × indeks inflasi | SEMI | jam alat lini |
| 5 | Kendaraan operasional | Bagian dasar: dasar × indeks inflasi | SEMI | jam orang lini |
| 6 | Akreditasi dan lisensi layanan | Dasar × indeks inflasi | TETAP | unit dikerjakan lini |
| 7 | Utilitas operasi | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | jam alat lini |
| 8 | Asuransi operasi dan tanggung gugat | Dasar × indeks inflasi | TETAP | jam orang lini |
| 9 | Pelatihan dan sertifikasi personel | Dasar × indeks inflasi | TETAP | jam orang lini |
| 10 | Pemeliharaan fasilitas operasi | Dasar × indeks inflasi | TETAP | luas area lini |

Jam orang lini dan jam alat lini ada di K-22; unit dikerjakan lini di K-12; luas area per lini diisi langsung. Pool 1, 2, dan 3 dikalikan porsi biaya bersama engine, yang = 1 karena paket hanya berisi satu engine (kosong berarti nol, bukan 1). Porsi dikapitalisasi hanya mengurangi pool 1 dan 2, tidak pool 3.
Input: L2.E8.POOL_PEML_ALAT_DASAR, L2.E8.POOL_KENDARAAN_DASAR, L2.E8.POOL_LISENSI_DASAR, L2.E8.POOL_UTIL_OPS_DASAR, L2.E8.POOL_ASURANSI_OPS_DASAR, L2.E8.POOL_PELATIHAN_DASAR, L2.E8.POOL_PEML_FASILITAS_DASAR, L2.E8.LUAS_JASA, L2.E8.PORSI_BERSAMA (= 1).

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 7 punya tarif per jam di atas bagian dasarnya, pada harga Desember 2026:
- pool 4 (pemeliharaan dan kalibrasi peralatan): tarif 500 per **jam alat**; bagian mengikuti kegiatan = tarif × jumlah jam alat semua lini bulan itu (K-22) × indeks inflasi;
- pool 5 (kendaraan operasional): tarif 150 per **jam orang**; bagian mengikuti kegiatan = tarif × jumlah jam orang semua lini bulan itu (K-22) × indeks inflasi. Jam orang di sini jam semua lini dan kedua peran, bukan jam kendaraan;
- pool 7 (utilitas operasi): tarif 300, 300, 320 per **jam alat**; bagian mengikuti kegiatan = tarif × jumlah jam alat semua lini × indeks inflasi × (1 + skenario energi).

Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk pool tunai (pool 4–10), dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke lini penempatan menurut porsi basis pool asalnya (jam alat lini terhadap jumlah jam alat untuk pool 4 dan 7; jam orang lini terhadap jumlah jam orang untuk pool 5), tanpa faktor serap. Ia menambah overhead per lini (K-32 butir 5).

Input: L2.E8.POOL_PEML_ALAT_TARIF, L2.E8.POOL_KENDARAAN_TARIF, L2.E8.POOL_UTIL_OPS_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (untuk pool 4, 5, dan 7: bagian dasar saja) × porsi variabel pool itu (pool 1: 20%, pool 4: 40%, pool 5 dan 7: 50%). Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap.
Input: L2.E8.POOL_VAR_PCT.

**K-31 Faktor serap dan beban kapasitas menganggur.**
- Faktor serap = min(1; utilisasi peran penentu (K-21) ÷ utilisasi kapasitas normal (0,90)).
- Bagian tetap yang diserap = bagian tetap tiap pool × faktor serap. Bagian tetap yang tidak terserap dibebankan sebagai "Beban kapasitas menganggur" di beban pokok penjualan bulan itu, tidak dibagi ke lini. Bagian variabel selalu terserap penuh.

Di masukan ini utilisasi peran penentu selalu 1, jadi faktor serap **1** dan beban kapasitas menganggur **nol** di ketiga bulan. Kapasitas menganggur di paket ini hanya tampak sebagai beban tenaga menganggur (K-33).
Input: L2.E8.KAP_NORMAL.

**K-32 Urutan dan cara alokasi pool.**
1. Kumpulkan sepuluh pool (K-29; untuk pool 4, 5, dan 7 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke lini penempatan menurut porsi basis lini itu terhadap jumlah basis semua lini (jam orang, jam alat, unit dikerjakan, atau luas area; lihat tabel K-29).
5. Tambahkan bagian mengikuti kegiatan per lini (K-29a). Hasilnya **overhead per lini penempatan**.

Tidak ada alokasi bertahap antarpool. Bila jumlah basis suatu pool nol, (variabel + tetap terserap) pool itu masuk beban kapasitas menganggur (tidak terjadi di masukan ini).

**K-33 Upah langsung per lini dan beban tenaga menganggur.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan termasuk lembur, upah harian tenaga pengganti, THR, BPJS; bonus nol) × porsi biaya bersama (= 1) dipecah dua:
- Upah langsung terserap = biaya itu × porsi kapasitas orang terserap (K-21). Dibagi ke lini penempatan menurut porsi jam orang lini (K-22) terhadap jumlah jam orang semua lini.
- **Beban tenaga menganggur** = biaya itu × (1 − porsi kapasitas orang terserap). Dibebankan langsung ke beban pokok penjualan bulan itu, tidak dibagi ke lini.

Upah harian tenaga pengganti ikut dikalikan porsi terserap, walau jamnya sendiri terpakai penuh. Satu tarif rata-rata per jam berlaku untuk semua lini dan kedua peran. Upah langsung tidak terkena faktor serap overhead (K-31).

**K-36 Varians biaya layanan.** Pada bulan BP varians nol.
Input: L2.E8.BIAYA_GL, L2.E8.BIAYA_KARTU (kosong pada bulan BP).

**K-37 Beban pokok penjualan di laporan.** Beban pokok per lini penempatan = biaya seragam (K-25)
- \+ upah langsung per lini (K-33)
- \+ biaya perjalanan dinas (nol, K-26)
- \+ biaya subkontraktor (nol) dan biaya rekrutmen (K-27)
- \+ overhead per lini (K-32).

Beban pokok penjualan di laporan = jumlah beban pokok semua lini + beban kapasitas menganggur (nol, K-31) + beban tenaga menganggur (K-33) + amortisasi aset pengembangan (K-28) + varians (nol, K-36). Jasa tidak bersediaan: seluruh biaya layanan dibebankan pada bulan terjadinya; yang tersisa di neraca hanya persediaan seragam (K-25) dan aset pengembangan (K-28). Sebagai kontrol: jumlah overhead semua lini + beban kapasitas menganggur = jumlah nilai sepuluh pool + bagian mengikuti kegiatan; jumlah upah langsung semua lini + beban tenaga menganggur = biaya SDM kelompok LANGSUNG.

---
