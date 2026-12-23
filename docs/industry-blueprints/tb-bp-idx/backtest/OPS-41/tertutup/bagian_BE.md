## B. Armada, hari sewa, dan pendapatan

Satuan "layanan" engine di paket ini adalah **hari sewa** (satu unit tersewa satu hari). Semua hitungan per kelas unit (`v`) dan, bila disebut, per jenis sewa (`c`). Unit boleh pecahan; tidak ada pembulatan di langkah mana pun.

**K-10 Mutasi unit armada.** Per kelas unit:
- Unit tersedia bulan itu = unit armada **akhir bulan lalu**. Unit yang dibeli bulan itu baru beroperasi bulan berikutnya.
- Unit dibeli diisi per bulan.
- Umur sampai dilepas (bulan) = yang **lebih kecil** dari dua angka: umur unit saat dilepas, dan (km odometer saat dilepas ÷ km odometer per unit per bulan).
- Unit keluar armada bulan itu **tidak diisi langsung** = unit tersedia ÷ umur sampai dilepas. Hasilnya pecahan dan tidak dibulatkan.
- Unit armada akhir bulan = unit akhir bulan lalu + unit dibeli − unit keluar armada.

Unit keluar armada ini **hanya mengurangi jumlah unit** (dan lewat itu hari siap, hari sewa, awak, servis, asuransi). Ia tidak menimbulkan hasil penjualan, laba rugi pelepasan, atau pengurangan nilai buku. Akibat keuangan pelepasan hanya timbul lewat K-28b (unit kelolaan engine, diisi tersendiri) atau K-63 (aset lama di register aset).
Input: L3.OPS41.PEMBELIAN_UNIT (mengisi L2.E6.UNIT_BELI), L3.OPS41.UMUR_LEPAS, L3.OPS41.KM_LEPAS, L3.OPS41.KM_ODO_BULAN (hasilnya mengisi L2.E6.UNIT_LEPAS). Jangan mengisi L2.E6.UNIT_BELI dan L2.E6.UNIT_LEPAS.
Saldo awal: unit armada per kelas (L2.E6.UNIT_AKHIR di `saldo_awal.csv`).

**K-11 Hari siap, unit-hari siap, dan awak.** Per kelas unit:
- Hari siap per unit = hari kerja (K-05) + hari libur yang tetap disewakan − hari tidak siap karena servis.
- Unit-hari siap = unit tersedia (K-10) × hari siap per unit.
- Kebutuhan awak (sopir) = unit tersedia × sopir per unit. Orang-hari siap = kebutuhan awak × hari siap per unit.
- Layanan per unit-hari siap diisi per kelas (untuk sewa harian nilainya 1). Ia dipakai sebagai **pembagi** di K-31 dan wajib tidak nol.

Kebutuhan awak hanya dasar alokasi (K-32, K-33) dan cek kecukupan (memo); gaji sopir dihitung dari jumlah orang kelompok LANGSUNG (K-50, K-51), bukan dari kebutuhan awak.
Input: L3.OPS41.HARI_SERVIS (mengisi L2.E6.HARI_OFF), L3.OPS41.HARI_LIBUR_OPERASI (mengisi L2.E6.HARI_LIBUR_JALAN), L3.OPS41.SOPIR_PER_UNIT (mengisi L2.E6.AWAK_UNIT), L2.E6.LAYANAN_HARI, L1.1.HARI_LIBUR. Jangan mengisi L2.E6.HARI_OFF, L2.E6.HARI_LIBUR_JALAN, dan L2.E6.AWAK_UNIT.

**K-11a Shift tambahan.** Engine E6 **tidak punya** blok shift: tidak ada shift dasar, shift cadangan, biaya shift, atau pembulatan ke atas. Kapasitas hanya dari unit-hari siap (K-11). Hari sewa yang melebihi kapasitas tidak dibatasi dan tidak menimbulkan biaya; ia hanya memunculkan cek kapasitas (memo).

**K-12 Volume hari sewa.** Volume **tidak diisi langsung**; ia dihitung dari armada:
1. Unit yang dapat disewakan per kelas = unit tersedia (K-10) × (1 − porsi unit cadangan).
2. Unit tersewa per kelas × jenis sewa = unit yang dapat disewakan × porsi unit kelas itu yang dijual ke jenis sewa itu. Porsi atas semua jenis sewa boleh berjumlah kurang dari 1 (sisanya tidak tersewa).
3. Porsi hari tersewa dalam kontrak, per jenis sewa = 1 − hari menganggur antarsewa ÷ (durasi kontrak dalam bulan × hari kalender bulan itu).
4. Hari sewa per kelas × jenis sewa = unit tersewa × **hari kalender** bulan itu × porsi hari tersewa (butir 3).
5. Volume = hari sewa × (1 + skenario volume). Inilah "unit terjual" lapis umum (per jenis sewa: jumlah atas kelas).
6. Volume dilayani pihak ketiga = volume × porsi dilayani pihak ketiga. Volume armada sendiri = volume − volume pihak ketiga.

Volume memakai hari kalender, sedangkan hari siap (K-11) memakai hari kerja; keduanya sengaja tidak disamakan. Durasi kontrak adalah pembagi dan **wajib tidak nol di setiap jenis sewa**, juga bila hari menganggurnya nol.
Input: L3.OPS41.CADANGAN_PCT, L3.OPS41.PORSI_UNIT, L3.OPS41.DURASI_KONTRAK, L3.OPS41.HARI_JEDA (hasilnya mengisi L2.E6.VOL_LAYANAN; jangan mengisi L2.E6.VOL_LAYANAN), L2.E6.SUBKON_PCT.

**K-13 Tarif dan pendapatan tarif dasar.** Pendapatan diakui pada bulan hari sewa terjadi. Tidak ada pendapatan diterima di muka.
- Tarif per hari sewa, per kelas × jenis sewa: bila tarif sewa per hari **diisi**, pakai tarif itu; bila **kosong**, tarif per hari = tarif sewa per unit per bulan ÷ hari kalender bulan itu. Isi salah satu saja. Tarif harian yang diisi nol dianggap terisi (tarif nol), jadi sel yang memakai tarif bulanan harus benar-benar dikosongkan tarif hariannya.
- Tarif setelah skenario = tarif per hari × (1 + skenario harga).
- Pendapatan tarif dasar = volume (K-12 butir 5, **seluruh** volume termasuk yang dilayani pihak ketiga) × tarif setelah skenario.

Input: L3.OPS41.TARIF_HARI, L3.OPS41.TARIF_BULAN (hasilnya mengisi L2.E6.HARGA; jangan mengisi L2.E6.HARGA).

**K-14 Pendapatan tambahan dan waktu lewat.** Per kelas × jenis sewa:
- Pendapatan tambahan (penyesuaian BBM dan tambahan lain) = volume × tambahan tarif per hari sewa.
- Pendapatan waktu lewat dan denda = volume × jam melewati waktu bebas per hari sewa × tarif per jam lewat.

Keduanya memakai seluruh volume (K-12 butir 5), tidak diindeks, dan tidak terkena skenario harga.
Input: L2.E6.TAMBAHAN_UNIT, L2.E6.JAM_LEWAT, L2.E6.TARIF_JAM_LEWAT.

**K-15 Potongan kontrak dan klaim pelanggan.** Per kelas × jenis sewa:
- Potongan = pendapatan tarif dasar (K-13) × persen potongan kontrak.
- Klaim pelanggan = pendapatan tarif dasar (K-13) × persen klaim.

Dasar keduanya **hanya pendapatan tarif dasar**: klaim tidak dihitung setelah potongan, dan pendapatan tambahan serta waktu lewat tidak ikut dasar. Keduanya mengurangi pendapatan, dasar piutang, dan dasar PPN.
Input: L2.E6.DISKON_PCT, L2.E6.KLAIM_PCT.

**K-16 Pendapatan neto dan pendapatan total.** Pendapatan neto per kelas × jenis sewa = pendapatan tarif dasar + pendapatan tambahan + pendapatan waktu lewat − potongan − klaim pelanggan. Pendapatan neto per jenis sewa (jumlah atas kelas) adalah dasar piutang (K-90), dasar PPN keluaran (K-80), dan dasar komisi lapis umum (K-41). Pendapatan bersih di laporan = jumlah pendapatan neto semua kelas dan jenis sewa. Tidak ada pendapatan sampingan dan tidak ada penjualan internal (K-17).

**K-17 Blok dan isian yang tidak dipakai.** Semuanya netral bila kosong:
- jenis sewa internal antar-engine (porsi penjualan internal);
- harga input dalam valuta asing;
- luas area per kelas (tidak ada pool berbasis luas, jadi isian ini tidak mengubah angka apa pun);
- jumlah pekerja harian (hanya dipakai cek kecukupan awak, memo).

Input (semuanya kosong): L2.E6.PORSI_INTERNAL, L2.E6.HARGA_USD, L2.E6.LUAS_ARMADA, L2.E6.HC_HARIAN.

**K-18 Beban penjualan khusus engine.** Nominal rupiah per jenis sewa per bulan (komisi agen atau biaya pemesanan), diisi langsung dan tidak diindeks. Disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tetapi tidak masuk akrual (K-66).
Input: L2.E6.BEBAN_JUAL_LAIN.

---

## C. Biaya operasi armada

Semua biaya di bagian ini dihitung dari **volume armada sendiri** (K-12 butir 6), kecuali sewa pihak ketiga (K-25), dan seluruhnya menjadi beban pokok bulan itu (K-37).

**K-20 Jarak tempuh yang ditanggung.**
- Km ditanggung per hari sewa, per kelas × jenis sewa = km per hari sewa × porsi km yang biayanya ditanggung perusahaan (per jenis sewa).
- Km bermuatan per kelas = jumlah atas jenis sewa dari (volume armada sendiri × km ditanggung per hari sewa).
- Km total per kelas = km bermuatan ÷ (1 − porsi km kosong kelas itu). Porsi km kosong adalah porsi terhadap km **total**, dan wajib di bawah 1.

Input: L3.OPS41.KM_PER_HARI, L3.OPS41.PORSI_BBM_DITANGGUNG (hasilnya mengisi L2.E6.JARAK_LAYANAN; jangan mengisi L2.E6.JARAK_LAYANAN), L2.E6.KOSONG_PCT.

**K-21 Pemakaian input operasi (bahan bakar, ban, pelumas).**
- Pemakaian standar per kelas × input = km total kelas (K-20) × pemakaian standar per km.
- Pemakaian rencana per kelas × input = pemakaian standar × (1 + persen selisih pemakaian input itu).
- Pemakaian per input = jumlah pemakaian rencana atas semua kelas.

Pemakaian standar bahan bakar per km diisi per kelas di lapis khusus; untuk ban dan pelumas diisi langsung per kelas × input. Setiap input diberi kelompok: `BBM`, `PERAWATAN`, atau `LAIN` (ejaan wajib persis). Bahan bakar berkelompok BBM; ban dan pelumas berkelompok PERAWATAN.
Input: L3.OPS41.LITER_PER_KM (mengisi L2.E6.STANDAR untuk input bahan bakar), L2.E6.STANDAR (hanya untuk ban dan pelumas, dengan indeks kelas dan input; jangan diisi untuk bahan bakar), L2.E6.SELISIH_PAKAI, L3.OPS41.KELOMPOK_INPUT (mengisi L2.E6.JENIS_INPUT; jangan mengisi L2.E6.JENIS_INPUT; cara menulisnya di bagian P).

**K-22 Harga, rencana pembelian, dan stok input (satuan).** Per input:
- Harga beli setelah skenario = harga beli rupiah × (1 + skenario bahan × (1 − porsi harga mengikuti energi) + skenario energi × porsi harga mengikuti energi). Harga tanpa PPN dan **tidak diindeks inflasi**. Harga bahan bakar diisi di lapis khusus (satu angka per bulan); harga ban dan pelumas diisi langsung.
- Target stok akhir = pemakaian input itu **bulan berikut** (K-03) × hari stok ÷ hari kalender **bulan itu**.
- Jumlah dibeli = pemakaian + target stok akhir − stok akhir bulan lalu, **minimal nol**.
- Stok akhir = stok akhir bulan lalu + jumlah dibeli − pemakaian.
- Nilai pembelian = jumlah dibeli × harga beli setelah skenario.

Jumlah nilai pembelian semua input adalah "pembelian bahan" lapis umum: dasar PPN masukan (K-81) dan utang usaha (K-91).
Input: L3.OPS41.HARGA_BBM (mengisi L2.E6.HARGA_LOKAL untuk input bahan bakar), L2.E6.HARGA_LOKAL (hanya untuk ban dan pelumas), L2.E6.PORSI_ENERGI, L2.E6.DIO_INPUT.
Saldo awal: stok per input (L2.E6.STOK_UNIT di `saldo_awal.csv`).

**K-23 Persediaan input: rata-rata tertimbang bulanan, dan beban input per kelas.** Per input:
- Harga rata-rata = (saldo Rp akhir bulan lalu + nilai pembelian) ÷ (stok akhir bulan lalu + jumlah dibeli). Pembagi ini wajib tidak nol.
- Nilai input dipakai = pemakaian per input (K-21) × harga rata-rata.
- Saldo akhir Rp = saldo akhir bulan lalu + nilai pembelian − nilai input dipakai.

Beban per kelas:
- Biaya input per kelas × input = pemakaian rencana kelas × input (K-21) × harga rata-rata input itu.
- Beban BBM per kelas = jumlah biaya input yang berkelompok BBM.
- Beban ban dan pelumas per kelas = jumlah biaya input yang berkelompok PERAWATAN.
- Beban input operasi lain per kelas = jumlah biaya input yang berkelompok LAIN (nol bila tidak ada input berkelompok itu).

Saldo awal: saldo Rp per input (L2.E6.SALDO_BAHAN) dan stok per input (L2.E6.STOK_UNIT), dua-duanya diisi.

**K-24 Uang jalan, biaya rute, penanganan penumpang, dan kasbon.** Per kelas, dijumlahkan atas jenis sewa, masing-masing × indeks inflasi:
- Beban uang jalan dan tol = volume armada sendiri × tol dan uang jalan per hari sewa.
- Beban biaya rute = volume armada sendiri × biaya rute per hari sewa.
- Beban penanganan = volume armada sendiri × muatan efektif × biaya penanganan per penumpang. Muatan efektif per kelas × jenis sewa = yang **lebih kecil** antara penumpang rata-rata per hari sewa dan kursi per unit kelas itu.

Saldo uang muka operasional (kasbon sopir) = jumlah beban uang jalan dan tol semua kelas bulan itu × hari uang jalan belum dipertanggungjawabkan ÷ hari kalender. Saldo dihitung ulang tiap bulan, tanpa PPN.

Uang jalan dan tol **dibayar tunai lewat kasbon**, bukan ditagih pemasok. Bebannya tetap masuk beban pokok (K-37), tetapi **tidak berakrual** (K-66), **tidak menimbulkan utang lain-lain** (K-92), dan **tidak masuk dasar PPN masukan** (K-81). Satu-satunya pos neraca yang mengikutinya adalah saldo kasbon di atas. Biaya rute dan penanganan tetap diperlakukan sebagai tagihan pemasok: berakrual, berutang, dan masuk dasar PPN masukan.
Input: L3.OPS41.UJ_HARI (mengisi L2.E6.UJ_LAYANAN), L2.E6.RUTE_LAYANAN, L2.E6.TARIF_TANGANI, L3.OPS41.PENUMPANG_RATA (mengisi L2.E6.MUATAN_LAYANAN), L3.OPS41.KURSI_UNIT (mengisi L2.E6.KAP_MUATAN), L2.E6.HARI_KASBON. Jangan mengisi L2.E6.UJ_LAYANAN, L2.E6.MUATAN_LAYANAN, dan L2.E6.KAP_MUATAN.
Saldo awal: L2.E6.KASBON_SALDO.

**K-25 Sewa armada pihak ketiga.** Per kelas = jumlah atas jenis sewa dari (volume dilayani pihak ketiga, K-12 butir 6 × tarif pihak ketiga per hari sewa). Tidak diindeks.
Input: L2.E6.TARIF_VENDOR.

**K-26 Servis dan suku cadang.** Per kelas = (km total kelas, K-20 × servis per km + unit tersedia, K-10 × servis tetap per unit per bulan) × indeks inflasi.
Input: L2.E6.SERVIS_KM, L3.OPS41.SERVIS_UNIT_BULAN (mengisi L2.E6.SERVIS_BULAN_UNIT; jangan mengisi L2.E6.SERVIS_BULAN_UNIT).

**K-27 Kerusakan, klaim yang pulih, dan piutang klaim.**
- Biaya perbaikan kerusakan per kelas diisi nominal per bulan dan tidak diindeks. Seluruhnya masuk beban pokok kelas itu.
- Klaim asuransi dan penyewa yang pulih per kelas = biaya perbaikan kerusakan × porsi yang diklaim. Diakui sebagai **pendapatan lain-lain** (K-100) pada bulan yang sama, tanpa PPN; tidak mengurangi beban pokok.
- Saldo piutang klaim akhir bulan = bagian klaim bulan itu + bagian klaim bulan lalu, masing-masing dari jumlah klaim yang pulih semua kelas:
  - bagian klaim bulan itu = klaim yang pulih bulan itu × yang lebih kecil antara 1 dan (hari klaim sampai diterima ÷ hari kalender bulan itu);
  - bagian klaim bulan lalu = klaim yang pulih bulan lalu × yang lebih kecil antara 1 dan (kelebihan hari klaim di atas hari kalender bulan itu ÷ hari kalender **bulan lalu**). Bagian ini nol bila hari klaim tidak melebihi hari kalender bulan itu, dan selalu nol di Januari.
- Saldo dihitung ulang tiap bulan; selebihnya dianggap diterima tunai bulan itu. Saldo pembuka dianggap seluruhnya diterima tunai di Januari. Klaim yang lebih tua dari bulan lalu tidak pernah ikut saldo, berapa pun hari klaimnya.
- Di masukan ini hari klaim 20, di bawah hari kalender setiap bulan, sehingga saldo = klaim yang pulih bulan itu × 20 ÷ hari kalender dan bagian klaim bulan lalu nol.

Kasbon (K-24) dan piutang klaim adalah "aset operasi lain engine" (K-95).
Input: L3.OPS41.KERUSAKAN (mengisi L2.E6.DARURAT), L3.OPS41.KLAIM_PULIH_L3 (mengisi L2.E6.KLAIM_PULIH_PCT), L3.OPS41.HARI_KLAIM_L3 (mengisi L2.E6.HARI_KLAIM). Jangan mengisi L2.E6.DARURAT, L2.E6.KLAIM_PULIH_PCT, dan L2.E6.HARI_KLAIM.
Saldo awal: L2.E6.PIUTANG_KLAIM.

---

## D. Aset armada yang dikelola engine

Ada dua kelompok aset armada. Unit **lama** dicatat di register aset lapis umum dengan tujuan PABRIK (K-60 sampai K-63); penyusutannya masuk pool penyusutan armada (K-29). Unit **baru** yang dibeli lewat K-10 dan perawatan besar yang dikapitalisasi dicatat di bagian ini, per kelas unit, dan tidak boleh dicatat juga di register aset.

**K-28 Perawatan besar yang dikapitalisasi.** Per kelas unit:
- Pengeluaran perawatan besar diisi nominal per bulan, dibayar tunai bulan itu, dan dikapitalisasi.
- Amortisasi pengeluaran baru: tiap pengeluaran diamortisasi garis lurus sebesar pengeluaran ÷ interval manfaat (bulan), **mulai bulan pengeluaran itu sendiri**, selama interval manfaatnya. Amortisasi bulan itu = jumlah cicilan semua pengeluaran (sejak Januari 2027) yang intervalnya masih berjalan. Interval dibaca pada bulan pengeluaran dan wajib tidak nol bila ada pengeluaran.
- Amortisasi saldo pembuka: saldo pembuka 31 Des 2026 diamortisasi garis lurus sebesar saldo pembuka ÷ sisa umur manfaat saldo awal, setiap bulan mulai Januari, paling banyak sebesar sisa saldo pembuka yang belum diamortisasi. Bila sisa umur dikosongkan, saldo pembuka tidak diamortisasi.
- Amortisasi perawatan besar = amortisasi pengeluaran baru + amortisasi saldo pembuka.
- Saldo akhir = saldo akhir bulan lalu + pengeluaran − amortisasi.

Input: L2.E6.DOCKING_BAYAR, L2.E6.INTERVAL_DOCKING, L2.E6.DOCKING_SISA_UMUR.
Saldo awal: L2.E6.DOCKING_SALDO per kelas. Baris memo sisa saldo pembuka di `POS-SALDO.csv` (L2.E6.DOCKING_BUKA_ASAL, L2.E6.DOCKING_BUKA_AKHIR) **tidak diisi**.

**K-28a Unit armada baru: pembelian dan penyusutan.** Per kelas unit:
- Pengeluaran pembelian unit = unit dibeli (K-10) × harga beli per unit. Dibayar tunai bulan itu, tanpa utang.
- Unit kelolaan akhir bulan = unit kelolaan akhir bulan lalu + unit dibeli − unit kelolaan dilepas (K-28b).
- Penyusutan saldo pembuka = **dasar saldo pembuka** ÷ sisa umur manfaat saldo awal, setiap bulan mulai Januari. Dasar saldo pembuka mula-mula nilai buku 31 Des 2026. Pada setiap bulan pelepasan dasar itu dikalikan (1 − porsi unit dilepas bulan itu, K-28b) **sebelum** cicilan bulan itu dihitung, dan hasilnya dipakai terus di bulan-bulan berikutnya. Cicilannya **paling banyak** yang terkecil dari: (a) sisa saldo pembuka, yaitu sisa akhir bulan lalu × (1 − porsi unit dilepas bulan itu); sisa akhir bulan = angka itu − cicilan bulan itu, dan sisa mula-mula = nilai buku 31 Des 2026; dan (b) nilai buku akhir bulan lalu − nilai buku unit dilepas bulan itu (K-28b). Bila sisa umur dikosongkan, penyusutan ini nol.
- Penyusutan pembelian baru: tiap pengeluaran pembelian disusutkan garis lurus sebesar pengeluaran ÷ umur ekonomis (bulan), **mulai bulan pembelian itu sendiri** (walau unitnya baru beroperasi bulan berikutnya), selama umur ekonomisnya. Pada bulan pelepasan, harga perolehan pembelian yang ikut dilepas (K-28b) ÷ umur ekonomis **dikurangkan** dari jumlah cicilan, mulai bulan lepas itu sendiri dan selama umur ekonomis dihitung dari bulan lepas. Hasilnya **paling banyak** (nilai buku akhir bulan lalu + pengeluaran pembelian bulan itu − nilai buku unit dilepas − penyusutan saldo pembuka bulan itu) dan **paling sedikit nol**. Tanpa nilai sisa.
- Penyusutan unit baru = penyusutan saldo pembuka + penyusutan pembelian baru.
- Nilai buku akhir = nilai buku akhir bulan lalu + pengeluaran pembelian − penyusutan unit baru − nilai buku unit dilepas.

**Unit yang dilepas tidak disusutkan di bulan lepas** dan sesudahnya: kedua cicilan di atas sudah turun di bulan lepas itu sendiri. Penurunannya memakai porsi unit dilepas (K-28b), yaitu **rata-rata per kelas unit, bukan per unit tertentu**; bagian yang sama dikenakan ke saldo pembuka dan ke semua pembelian kelas itu, tanpa memilih unit pembuka atau unit pembelian mana yang dilepas. Unit yang dibeli di bulan lepas itu sendiri tidak ikut terkena.
Input: L3.OPS41.HARGA_BELI_UNIT (mengisi L2.E6.HARGA_UNIT), L3.OPS41.UMUR_EKONOMIS (mengisi L2.E6.UMUR_UNIT), L2.E6.UNIT_SISA_UMUR. Jangan mengisi L2.E6.HARGA_UNIT dan L2.E6.UMUR_UNIT.
Saldo awal: nilai buku per kelas (L2.E6.ASET_UNIT_SALDO) dan unit kelolaan per kelas (L2.E6.UNIT_KELOLA). Baris memo L2.E6.UNIT_BUKA_ASAL, L2.E6.UNIT_BUKA_AKHIR, dan L2.E6.BRUTO_BARU **tidak diisi**: dua yang pertama mulai dari nilai buku pembuka, yang ketiga (harga perolehan pembelian yang masih dimiliki, K-28b) mulai dari nol.

**K-28b Pelepasan unit kelolaan engine.** Per kelas unit:
- Unit kelolaan dilepas = yang **lebih kecil** antara unit kelolaan dilepas yang diisi dan unit kelolaan akhir bulan lalu. Isian ini berdiri sendiri: tidak dihitung dari, dan tidak mengubah, unit keluar armada di K-10.
- Porsi unit dilepas = unit kelolaan dilepas ÷ unit kelolaan akhir bulan lalu (nol bila unit kelolaan bulan lalu nol).
- Harga perolehan pembelian yang ikut dilepas = porsi unit dilepas × harga perolehan pembelian yang masih dimiliki akhir bulan lalu. Harga perolehan pembelian yang masih dimiliki akhir bulan = akhir bulan lalu + pengeluaran pembelian (K-28a) − yang ikut dilepas; mulai dari nol di 31 Des 2026, karena unit pembuka disusutkan lewat saldo pembuka. Dua angka ini hanya dipakai untuk menurunkan cicilan di K-28a.
- Nilai buku per unit = nilai buku akhir bulan lalu ÷ unit kelolaan akhir bulan lalu (nol bila unit kelolaan bulan lalu nol).
- Nilai buku unit dilepas = unit kelolaan dilepas × nilai buku per unit.
- Hasil kas pelepasan = unit kelolaan dilepas × harga jual unit saat dilepas.
- Laba (rugi) pelepasan = hasil kas pelepasan − nilai buku unit dilepas.

Pelepasan tidak dikenai PPN keluaran. Hasil kas diterima tunai bulan itu.
Input: L2.E6.UNIT_LEPAS_KELOLA, L3.OPS41.HARGA_JUAL_LEPAS (mengisi L2.E6.HASIL_LEPAS_UNIT; jangan mengisi L2.E6.HASIL_LEPAS_UNIT).

**K-28c Penyajian aset kelolaan engine.**
- Neraca: saldo perawatan besar (K-28) + nilai buku unit baru (K-28a) semua kelas = "aset tetap kelolaan engine", bagian dari jumlah aset (K-102), di luar modal kerja.
- Arus kas investasi (K-103): pengeluaran perawatan besar dan pengeluaran pembelian unit sebagai pengeluaran; hasil kas pelepasan (K-28b) sebagai penerimaan.
- PPN masukan (K-81): pengeluaran perawatan besar dan pembelian unit masuk dasar PPN masukan, tanpa utang.
- Laba rugi: amortisasi perawatan besar dan penyusutan unit baru masuk beban pokok kelasnya **langsung** (K-37), tidak lewat pool dan tidak terkena faktor serap; keduanya termasuk penyusutan total (K-101). Laba (rugi) pelepasan masuk pendapatan (beban) lain-lain (K-100) dan dikeluarkan dari arus kas operasi (K-103).

---

## E. Upah awak, pool biaya armada, dan beban pokok

**K-29 Pool biaya armada.** Sembilan pool, dengan sifat dan basis alokasi. "Tujuan PABRIK" dan kelompok SDM "pabrik" pada lapis umum di paket ini berarti armada, pool kendaraan, dan bengkel.

| No | Pool | Isi | Sifat | Basis alokasi |
|---|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) | SEMI | orang-hari siap |
| 2 | Staf armada | Biaya SDM kelompok STAF_PABRIK | TETAP | orang-hari siap |
| 3 | Penyusutan armada | Penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64) | TETAP | unit-hari siap |
| 4 | Asuransi armada | Jumlah atas kelas dari (unit tersedia × premi per unit per tahun) ÷ 12 × indeks inflasi | TETAP | unit-hari siap |
| 5 | Izin, uji berkala, dan pajak kendaraan | Dasar × indeks inflasi | TETAP | unit-hari siap |
| 6 | Pemeliharaan pool dan bengkel | Bagian dasar: dasar × indeks inflasi | SEMI | unit-hari siap |
| 7 | Telematika | Dasar × indeks inflasi | TETAP | unit-hari siap |
| 8 | Utilitas pool | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | unit-hari siap |
| 9 | Rumah tangga pool | Dasar × indeks inflasi | TETAP | orang-hari siap |

Unit-hari siap dan orang-hari siap per kelas ada di K-11. Pool 1, 2, dan 3 dikalikan porsi biaya bersama engine, yang = 100% karena paket hanya berisi satu engine; isian ini **wajib 1** (kosong berarti nol, bukan 1). Penyusutan unit baru dan amortisasi perawatan besar (bagian D) **tidak** masuk pool 3.
Input: L3.OPS41.PREMI_UNIT (mengisi L2.E6.PREMI_UNIT_TAHUN; jangan mengisi L2.E6.PREMI_UNIT_TAHUN), L2.E6.POOL_IZIN_DASAR, L2.E6.POOL_BENGKEL_DASAR, L2.E6.POOL_TELEMATIKA_DASAR, L2.E6.POOL_UTILITAS_DASAR, L2.E6.POOL_RT_DASAR, L2.E6.PORSI_BERSAMA (= 1).

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 6 dan 8 boleh punya tarif per **unit-hari siap**, pada harga Desember 2026. Bagian mengikuti kegiatan pool itu = tarif × jumlah unit-hari siap semua kelas bulan itu (K-11) × indeks inflasi, dan untuk utilitas pool juga × (1 + skenario energi). Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk pool armada tunai (pool 4–9), dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke kelas menurut porsi unit-hari siap kelas terhadap jumlah unit-hari siap semua kelas (kedua pool memakai basis yang sama), tanpa faktor serap. Bila jumlah unit-hari siap nol, bagian ini nol. Ia menambah overhead per kelas (K-32 butir 5).

Input: L2.E6.POOL_BENGKEL_TARIF, L2.E6.POOL_UTILITAS_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (untuk pool 6 dan 8: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap.
Input: L2.E6.POOL_VAR_PCT.

**K-31 Utilisasi armada, kapasitas normal, dan beban kapasitas menganggur.**
- Unit-hari terpakai per kelas = volume armada sendiri kelas itu (jumlah atas jenis sewa, K-12 butir 6) ÷ layanan per unit-hari siap (K-11).
- Utilisasi armada = jumlah unit-hari terpakai semua kelas ÷ jumlah unit-hari siap semua kelas. Nilainya boleh di atas 1.
- Faktor serap = min(1; utilisasi armada ÷ utilisasi kapasitas normal).
- Bagian tetap yang diserap = bagian tetap tiap pool × faktor serap. Bagian tetap yang tidak terserap (jumlah bagian tetap semua pool − jumlah yang diserap) dibebankan sebagai "Beban kapasitas menganggur" di beban pokok penjualan bulan itu.

Input: L2.E6.KAP_NORMAL (wajib tidak nol).

**K-32 Urutan dan cara alokasi pool.**
1. Kumpulkan sembilan pool (K-29; untuk pool 6 dan 8 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke kelas unit menurut porsi basis kelas itu terhadap jumlah basis semua kelas (orang-hari siap atau unit-hari siap; lihat tabel K-29).
5. Tambahkan bagian mengikuti kegiatan per kelas (K-29a). Hasilnya **overhead per kelas**.

Tidak ada alokasi bertahap antarpool. Jumlah orang-hari siap dan jumlah unit-hari siap semua kelas wajib tidak nol.

**K-33 Upah awak per kelas.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan, upah harian dan premi, THR, bonus, BPJS) × porsi biaya bersama (= 1) dialokasikan ke kelas menurut porsi kebutuhan awak kelas (K-11) terhadap jumlah kebutuhan awak semua kelas. Tidak terkena faktor serap. Jumlah kebutuhan awak semua kelas wajib tidak nol.
Upah harian dan premi awak sendiri dihitung di K-52.
Input: L2.E6.JAM_ORANG_LAYANAN, L2.E6.PREMI_LAYANAN, L1.9.TARIF_JAM_HARIAN.

**K-36 Varians beban pokok.** Pada bulan BP varians nol.
Input: L2.E6.HPP_GL (kosong pada bulan BP).

**K-37 Beban pokok penjualan di laporan.** Beban pokok per kelas = upah awak (K-33)
- \+ beban BBM, beban ban dan pelumas, dan beban input operasi lain (K-23)
- \+ servis dan suku cadang (K-26)
- \+ biaya perbaikan kerusakan (K-27, bruto; klaim yang pulih tidak dikurangkan)
- \+ uang jalan dan tol, biaya rute, dan penanganan (K-24)
- \+ sewa armada pihak ketiga (K-25)
- \+ amortisasi perawatan besar (K-28) dan penyusutan unit baru (K-28a)
- \+ overhead per kelas (K-32).

Beban pokok penjualan di laporan = jumlah beban pokok semua kelas + beban kapasitas menganggur (K-31) + varians (nol, K-36). Seluruh biaya armada dibebankan pada bulan terjadinya; yang tersisa di neraca hanya persediaan input (K-23). Sebagai kontrol: jumlah overhead semua kelas + beban kapasitas menganggur = jumlah nilai sembilan pool + bagian mengikuti kegiatan.

---
