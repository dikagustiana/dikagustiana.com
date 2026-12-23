# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-41 (sewa kendaraan penumpang: kontrak korporat, sewa harian, sewa dengan sopir, dan shuttle karyawan)

Paket: lapis 1 umum, engine E6 (armada dan trip: unit armada, hari siap, layanan, dan biaya operasi per kelas unit), lapis khusus OPS-41.
Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, dan BP-SKEMA §1–§3.

Dokumen ini menjelaskan cara templat **dimaksudkan** menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03; kebijakan yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, dan untuk yang bertanda itu jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus engine E6 dan OPS-41. Kata "kanal" di lapis umum berarti jenis sewa; "unit terjual" berarti hari sewa.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan jual adalah hari sewa (satu unit tersewa satu hari); jumlah unit armada, hari sewa, dan km boleh pecahan. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Tarif sewa, harga input operasi, harga unit, dan tarif jasa adalah harga **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03 Nilai bulan berikut di bulan terakhir.** Beberapa target stok memakai arus bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral).

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur. Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan (mis. Minggu).
Input: L1.1.HARI_LIBUR.

**K-06 Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians beban pokok dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah yang diisi di Januari sudah berlaku penuh di Januari. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), pool armada tunai dasar dan tarif pool (K-29, K-29a), premi asuransi per unit (K-29), uang jalan, biaya rute, dan biaya penanganan (K-24), serta servis per km dan per unit (K-26).
- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian, dan premi awak per hari sewa (K-52).
- Tidak diindeks (nilai nominal bulan itu): tarif sewa, tambahan tarif, tarif jam lewat, harga bahan bakar, ban, dan pelumas, tarif pihak ketiga, biaya perbaikan kerusakan, beban penjualan khusus engine, harga beli dan harga jual lepas unit, pengeluaran perawatan besar, ongkos kirim per unit, listing, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume hari sewa (SKEN_VOL, K-12); tarif sewa dasar saja, tidak termasuk tambahan tarif dan waktu lewat (SKEN_HARGA, K-13); harga input operasi, yaitu bagian harga yang tidak mengikuti energi (SKEN_BAHAN) dan bagian yang mengikuti energi (SKEN_ENERGI), keduanya di K-22; utilitas pool, bagian dasar dan bagian bertarif (SKEN_ENERGI, K-29, K-29a); dasar upah bulanan, tarif jam harian, dan premi awak (SKEN_UPAH).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Harga input operasi dalam USD dikonversi dengan kurs bulan itu; di OPS-41 tidak ada pembelian valas (K-17). Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada skenario dasar seluruhnya kosong.
Input: L1.1.KURS, L2.E6.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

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

## F. Beban penjualan

**K-40† Pengiriman.** Volume (hari sewa, K-12 butir 5) per jenis sewa × ongkos kirim per hari sewa jenis sewa itu (mis. antar-jemput unit). Tidak diindeks. Kena PPN masukan dan masuk utang lain-lain. Boleh kosong.
Input: L1.8.KIRIM_UNIT.

**K-41 Komisi.** Pendapatan neto kanal (K-16) × persen komisi kanal itu. Dibayar tunai di bulan yang sama, tanpa PPN masukan dan tanpa utang.
Input: L1.8.KOMISI_PCT.

**K-42 Promosi.** Dasar promosi × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.PROMOSI_DASAR.

**K-43 Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Pengiriman (K-40) + komisi (K-41) + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL + beban kerugian piutang (K-90) + beban penjualan khusus engine (K-18, jumlah semua jenis sewa). Beban penjualan khusus engine kena PPN masukan dan masuk utang lain-lain. Tidak ada biaya retur.

---

## G. Beban umum dan administrasi

**K-45 Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi: sewa kantor jangka pendek, listrik dan air kantor, telepon dan internet, ATK, perjalanan, jasa profesional, perizinan, asuransi non-pabrik, TI, pemeliharaan kantor dan kendaraan, representasi, sumbangan, administrasi bank, dan lain-lain. Semuanya kena PPN masukan, masuk akrual, dan masuk utang lain-lain (K-92).
- Biaya SDM kelompok UMUM.
- Penyusutan aset tetap dan aset hak guna bertujuan UMUM.
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-65).
- Alokasi biaya bersama dari entitas lain = biaya bersama × porsi entitas. Alokasi ini dibayar tunai di bulan yang sama dan tidak kena PPN.

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PERJALANAN_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.TI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.BANK_DASAR, L1.10.LAIN_UMUM_DASAR (semuanya per departemen), L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

---

## H. Sumber daya manusia

**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (sopir dan awak), TIDAK_LANGSUNG, STAF_PABRIK (staf armada, pool, dan bengkel), JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di OPS-41). Jumlah sopir diisi sebagai jumlah orang kelompok LANGSUNG; kebutuhan awak (K-11) tidak mengubahnya. Pekerja harian tidak dihitung per orang; biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian dan premi awak.** Hanya untuk kelompok LANGSUNG. Jam awak harian total = jumlah atas kelas dan jenis sewa dari (volume armada sendiri, K-12 butir 6 × jam awak harian per hari sewa). Upah harian dan premi = (jam awak harian total × tarif jam harian + jumlah atas kelas dan jenis sewa dari (volume armada sendiri × premi awak per hari sewa)) × indeks upah × (1 + skenario upah). Tarif jam harian satu angka untuk semua kelas. Engine ini tidak punya basis upah per stasiun dan tidak punya biaya shift (K-11a).
Input: L2.E6.JAM_ORANG_LAYANAN, L1.9.TARIF_JAM_HARIAN, L2.E6.PREMI_LAYANAN.

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok. Pada bulan pembayaran THR (nomor bulan kalender 1–12), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54 Bonus.** Sama dengan THR, memakai faktor bonus dan bulan bonus.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55 BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas. Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur. Iuran bagian karyawan dan potongan PPh 21 tidak dimodelkan terpisah. Iuran atas pekerja harian dan borongan tidak dihitung (lingkup model).
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56 Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan borongan bulan itu) × hari gaji belum dibayar ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum (tidak dialokasi ke pabrik) dan bersifat nonkas. Pembayaran pesangon mengurangi liabilitas dan kas. Pengukuran kembali (positif = liabilitas naik) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian dan premi (K-52, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
- LANGSUNG ke upah awak per kelas (K-33), lalu ke beban pokok penjualan bulan itu;
- TIDAK_LANGSUNG ke pool 1 (K-29);
- STAF_PABRIK ke pool 2 (K-29);
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60 Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil dari register aset (saldo per 31 Des 2026). Nilai ini sama dengan saldo pembuka neraca untuk aset itu.
Input: L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61 Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis. Aset dalam penyelesaian tidak disusutkan. Penyusutan per tujuan:
- PABRIK (unit armada lama, pool kendaraan, dan bengkel) ke pool penyusutan armada (pool 3, K-29), lalu ke beban pokok lewat overhead per kelas atau beban kapasitas menganggur; tidak ada bagian yang masuk persediaan;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

Unit baru kelolaan engine dan perawatan besar tidak dicatat di register ini (K-28, K-28a).
Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63 Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran. Pelepasan di register ini tidak mengubah jumlah unit armada di K-10.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64 Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka. Aset hak guna awal sama besar.
- Pada bulan mulai: aset hak guna dan liabilitas bertambah sebesar nilai itu, pembayaran pertama langsung mengurangi liabilitas, dan bunga bulan itu nol.
- Bulan berikutnya: bunga = saldo liabilitas akhir bulan lalu × tarif ÷ 12; liabilitas akhir = awal + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa, dengan tujuan yang sama seperti K-62.
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka biaya dibayar di muka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ masa manfaat yang diisi, atau ÷ sisa masa saldo awal bila sisa masa itu diisi; cicilan berhenti saat saldo pembuka habis.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead tunai engine) bulan itu × hari akrual ÷ hari kalender. **Overhead tunai engine** = pool armada tunai (pool 4–9, bagian dasar dan bagian bertarif, K-29a) + servis dan suku cadang (K-26) + biaya rute dan penanganan (K-24) + sewa armada pihak ketiga (K-25) + biaya perbaikan kerusakan (K-27), semua kelas. **Uang jalan dan tol tidak termasuk**, karena dibayar tunai lewat kasbon (K-24). Pembelian input operasi, beban penjualan, dan pengeluaran aset kelolaan engine juga tidak masuk dasar akrual. Akrual tanpa PPN. Saldo pembuka akrual dipakai apa adanya dari masukan dan tidak dihitung ulang; bila saldo itu disusun dengan uang jalan di dalamnya, perubahan saldo Januari memuat penyesuaian sekali yang masuk arus kas operasi dan kas Januari. Hal yang sama berlaku untuk utang lain-lain (K-92). Lihat juga K-92: hari akrual dan hari utang lain-lain adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
Input: L1.12.HARI_AKRUAL.

**K-67 Provisi umum.** Beban provisi disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian provisi mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian.
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68 Derivatif dan kas dibatasi.** Tidak dipakai di skenario dasar.
Input: L1.12.DERIVATIF_NW, L1.12.DERIVATIF_KAS, L1.12.PORSI_LINDUNG, L1.12.KAS_DIBATASI_LAIN.

---

## K. Pendanaan

**K-70 Pinjaman berjangka.** Pencairan menambah dan angsuran pokok (sesuai jadwal) mengurangi saldo pinjaman. Bunga bulan itu = saldo pinjaman **akhir bulan lalu** × suku bunga tahunan ÷ 12. Pencairan atau penarikan bulan itu belum berbunga. Bunga dibayar tunai bulan itu (tanpa utang bunga) dan disajikan di arus kas operasi; pencairan dan angsuran di pendanaan.
Input: L1.12.FASILITAS, L1.12.JENIS (= BERJANGKA), L1.12.CAIR, L1.12.ANGSURAN, L1.12.BUNGA_PCT.

**K-71 Rekening koran (revolver) dan kas minimum.** Ada satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver (+ efek kurs atas kas). Bila kas itu di bawah kas minimum, revolver ditarik sebesar kekurangannya, paling banyak sampai sisa plafon (plafon − saldo revolver akhir bulan lalu). Bila kas itu di atas kas minimum, kelebihannya dipakai melunasi revolver, paling banyak sebesar saldo revolver akhir bulan lalu. Bunga revolver mengikuti K-70 (dari saldo akhir bulan lalu). Penarikan dan pelunasan revolver masuk arus kas pendanaan.
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

**K-72 Ekuitas.** Setoran modal menambah modal disetor dan kas (pendanaan). Dividen mengurangi saldo laba dan dibayar tunai di bulan yang sama (pendanaan), tanpa utang dividen. Saldo laba akhir = awal + laba bersih − dividen. Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu.
Input: L1.13.SETOR_MODAL, L1.13.DIVIDEN.

---

## L. Pajak

**K-80† PPN keluaran.** Terutang pada bulan hari sewa terjadi. Dasar = pendapatan neto per jenis sewa (K-16: setelah potongan dan klaim pelanggan) × porsi kena PPN jenis sewa itu. PPN keluaran = dasar × tarif PPN. Klaim asuransi dan penyewa yang pulih (K-27) dan hasil pelepasan unit (K-28b, K-63) tidak dikenai PPN keluaran.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian input operasi + dasar pembelian non-bahan + belanja modal register aset (K-61) + pengeluaran aset kelolaan engine (pengeluaran perawatan besar dan pembelian unit, K-28c). Pembelian input operasi = jumlah nilai pembelian semua input (K-22). Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead tunai engine (K-66, tanpa uang jalan dan tol) + pengiriman (K-40) + promosi + listing + beban penjualan khusus engine (K-18). PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan. Satu porsi berlaku untuk semua jenis pembelian.

Tidak masuk dasar PPN masukan: uang jalan dan tol (K-24), gaji, upah, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, penyusutan dan amortisasi, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96).

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Jadi beban bulanan bisa negatif bila laba kumulatif turun. Koreksi fiskal positif menambah penghasilan kena pajak. Rugi fiskal awal adalah angka tetap untuk setahun.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96); tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86 PPh final.** Tidak ada penghasilan final di OPS-41 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per jenis sewa = pendapatan neto jenis sewa bulan itu (K-16) × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Piutang termasuk PPN dan tidak dikurangi komisi atau beban penjualan. Cadangan kerugian kanal = saldo piutang kanal × persen cadangan. Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (disajikan di beban penjualan). Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91† Utang usaha (pembelian input operasi).** Saldo = pembelian input operasi bulan itu (K-22, K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal, pengeluaran aset kelolaan engine, serta uang jalan dan tol (K-24) tidak menimbulkan utang. Saldo pembuka utang lain-lain dipakai apa adanya dari masukan, sehingga kas Januari bisa memuat penyesuaian sekali (K-66).
Input: L1.14.DPO_LAIN.

**K-93 Uang muka.** Uang muka pelanggan (per kanal) dan uang muka pemasok diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Uang muka pelanggan tidak dikenai PPN dalam model.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Persediaan = jumlah saldo persediaan input operasi (bahan bakar, ban, pelumas; K-23). Tidak ada barang dalam proses, barang jadi, atau penyisihan penurunan nilai.

**K-95† Aset modal kerja.** (Piutang dana talangan tidak dipakai di OPS-41; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (kasbon sopir, K-24, dan saldo piutang klaim, K-27: klaim bulan itu ditambah klaim bulan lalu yang belum diterima) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol). **PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96).

**K-96† Liabilitas modal kerja.** Utang usaha (K-91) + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain engine (nol). Saldo PPN atau PPh yang lebih bayar masuk sebagai angka negatif dan mengurangi pos ini.

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-16)
- − Beban pokok penjualan (K-37)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset register (K-63) + input lain-lain − beban provisi + klaim asuransi dan penyewa yang pulih (K-27) + laba (rugi) pelepasan unit kelolaan engine (K-28b)
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman + bunga sewa − pendapatan bunga − laba selisih kurs
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap register + penyusutan aset hak guna + penyusutan aset kelolaan engine (amortisasi perawatan besar, K-28, + penyusutan unit baru, K-28a), yaitu **seluruh** penyusutan yang terjadi bulan itu. EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap register + aset dalam penyelesaian + aset hak guna + aset tetap kelolaan engine (K-28c) + saldo pajak tangguhan neto (**bertanda**, K-85; saldo negatif mengurangi jumlah aset) + kas dibatasi dan nilai wajar derivatif (nol, K-68).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba (rugi) pelepasan aset register (K-63) dan pelepasan unit kelolaan engine (K-28b)
  - − kenaikan aset modal kerja (K-95, termasuk persediaan, piutang neto, kasbon, piutang klaim, dan biaya dibayar di muka)
  - \+ kenaikan liabilitas modal kerja (K-96)
  - \+ penyesuaian pengukuran kembali imbalan kerja (pos nonkas yang ikut mengubah liabilitas imbalan kerja)
  - − laba selisih kurs nonkas
  - − perubahan nilai wajar derivatif di laba rugi + kas derivatif

  Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal dan atas pengeluaran aset kelolaan engine), klaim yang pulih, dan pembayaran biaya dibayar di muka berada di operasi.
- **Investasi** = hasil pelepasan aset tetap register + hasil kas pelepasan unit kelolaan engine (K-28b) − belanja modal register − pengeluaran perawatan besar (K-28) − pengeluaran pembelian unit (K-28a); semuanya tanpa PPN.
- **Pendanaan sebelum revolver** = pencairan pinjaman − angsuran − porsi pokok sewa + setoran modal − dividen.
- **Pendanaan** = pendanaan sebelum revolver + penarikan (pelunasan) revolver.
- **Arus kas bersih** = operasi + investasi + pendanaan.
- **Kas akhir** = kas awal + arus kas bersih (+ efek kurs atas kas, langsung ke kas).

**K-104 Pos memo.**
- PPh badan tahun berjalan = angka kumulatif di K-83.
- Dasar pembelian non-bahan kena PPN = angka di K-81.
- Saldo PPN = saldo bertanda di K-82 (positif kurang bayar, negatif lebih bayar).
- Utang PPh = saldo bertanda di K-84.

---

## O. Engine dan lapis khusus OPS-41 yang tidak memengaruhi laporan
Analisis per unit, per km, dan per unit-hari adalah memo atau subtotal ulang: okupansi kursi, operasi (sopir, BBM, tol) per km, premi per unit per bulan, servis dan asuransi per unit per bulan, penyusutan per unit per bulan, nilai buku dan laba pelepasan kendaraan (jumlah ulang register aset), biaya dan margin per unit-hari siap, utilisasi hari tersewa, unit-hari cadangan, dan unit-hari menganggur di luar cadangan. Begitu juga di engine: kapasitas layanan per bulan, unit lama yang dilepas lewat register, porsi unit kelolaan dilepas serta harga perolehan pembelian yang ikut dilepas, yang masih dimiliki, dan yang disusutkan (langkah antara K-28a dan K-28b), pendapatan bersih, beban pokok, dan margin per layanan, pendapatan dan beban pokok per unit-hari siap, utilisasi per kelas, unit-hari menganggur, unit-hari tidak siap, unit-hari libur tidak beroperasi, bagian variabel beban pokok, km kosong, cek kapasitas, cek mutasi persediaan input, cek pemakaian lawan beban, cek pelepasan unit kelolaan, cek hari klaim (hari klaim yang melampaui jumlah hari kalender bulan itu dan bulan lalu; nol di masukan ini), dan cek alokasi. Pos-pos ini tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.
Pembanding aktual (unit menurut register, pemakaian input dan beban pokok menurut buku besar, nilai buku unit baru menurut buku besar, unit-hari menurut log perjalanan dan sistem rental, unit berstatus tersewa) kosong pada bulan BP, dan cek yang merujuknya tidak dinilai.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L2.E6.UNIT_REGISTER, L2.E6.PAKAI_GL, L2.E6.ASET_UNIT_GL, L2.E6.HARI_JALAN_AKTUAL, L3.OPS41.HARI_SEWA_AKTUAL, L3.OPS41.UNIT_STATUS_SEWA, dan pembanding beban pokok di K-36.

**Pos rincian `L2.E6.PIUTANG_KLAIM`** (juga saldo akun TB `ARM_PIUTANG_KLAIM`, debit): **saldo** akhir bulan piutang klaim menurut K-27, semua kelas dijumlah, tanpa PPN; bagian klaim bulan itu ditambah bagian klaim bulan lalu. Bukan klaim yang pulih selama bulan itu, dan saldo pembuka tidak ikut terbawa.

**Hubungan kontrol TB.** Debit positif, kredit negatif. Akun laba rugi mulai dari nol dan bersifat kumulatif sejak Januari; akun neraca adalah saldo akhir bulan, dengan `SALDO_LABA` sudah memuat laba berjalan. Jumlah semua akun neraca nol di setiap bulan. Jumlah semua akun laba rugi = minus laba bersih kumulatif sejak Januari (K-100) **ditambah** saldo `IDLE` (beban kapasitas menganggur, K-31). `IDLE` satu-satunya akun reklasifikasi di paket ini: biayanya sudah tercatat di akun gaji, penyusutan, dan overhead, lalu dicatat sekali lagi tanpa akun lawan.

---

## P. Anggota dimensi dan syarat skenario

**Anggota dimensi engine** (ditulis di `anggota.csv` dengan lingkup `E6`; daftar ini mengisi L2.E6.ARMADA, L2.E6.KANAL, L2.E6.BAHAN_OPS, L2.E6.POOL dan menggantikan daftar di L3.OPS41.ARMADA, L3.OPS41.KANAL, L3.OPS41.BAHAN):
- kelas unit `v`: `mobil penumpang`, `minibus dan van`, `bus pariwisata`;
- jenis sewa `c`: `kontrak korporat`, `sewa harian`, `sewa dengan sopir`, `shuttle karyawan`;
- input operasi `m`: `bahan bakar`, `ban`, `pelumas`. Kelompok tiap input ditulis sebagai atribut anggota dengan kunci `L3.OPS41.KELOMPOK_INPUT`: `bahan bakar` bernilai `BBM`; `ban` dan `pelumas` bernilai `PERAWATAN` (kunci dan nilai wajib persis; jangan ditulis juga di `isian.csv`);
- pool `g`, **wajib sembilan dan berurutan** seperti tabel K-29: `sdm tidak langsung`, `staf armada`, `penyusutan armada`, `asuransi armada`, `izin dan uji berkala`, `pemeliharaan pool`, `telematika`, `utilitas pool`, `rumah tangga pool`. Porsi variabel pool (K-30) diisi menurut nama ini.

**Nama yang wajib persis** (dirujuk rumus engine dan lapis khusus):
- input operasi `m`: `bahan bakar` (lingkup `E6`; menerima standar pemakaian dan harga dari lapis khusus, K-21 dan K-22);
- pool `g`: `penyusutan armada` (lingkup `E6`; dirujuk pos memo);
- kelompok SDM `k` (lingkup `L1`): `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM`;
- tujuan `u` (lingkup `L1`): `PABRIK`, `JUAL`, `UMUM`.

Nama kelas unit dan jenis sewa tidak dirujuk rumus, tetapi pakai nama di atas supaya seragam. Dimensi lapis umum lain mengikuti pola `PRD-03/masukan/anggota.csv`. Jenis sewa `c` dipakai bersama lapis umum (piutang, porsi kena PPN, uang muka pelanggan, komisi, pengiriman, listing).

**Pembagi yang wajib tidak nol** (bila nol, mesin memberi galat, bukan nol):
- km odometer per unit per bulan, umur unit saat dilepas, dan km odometer saat dilepas di setiap kelas (K-10);
- durasi kontrak di setiap jenis sewa (K-12);
- layanan per unit-hari siap di setiap kelas (K-11, K-31);
- (1 − porsi km kosong) di setiap kelas (K-20);
- stok awal + jumlah dibeli tiap input (K-23);
- jumlah unit-hari siap, jumlah orang-hari siap, dan jumlah kebutuhan awak semua kelas (K-31, K-32, K-33); supaya pos memo per kelas tidak galat, setiap kelas punya unit tersedia, hari siap, sopir per unit, kursi per unit, hari sewa, dan km total lebih dari nol di setiap bulan;
- utilisasi kapasitas normal (K-31);
- interval manfaat perawatan besar di bulan ada pengeluaran, dan umur ekonomis di kelas dan bulan ada pembelian unit (K-28, K-28a); sisa umur manfaat saldo awal diisi lebih dari nol atau dikosongkan, tidak diisi nol.

**Syarat skenario** (supaya kunci menguji semua kebijakan di atas):
1. Tiga bulan, Januari sampai Maret 2027, semua berstatus BP. Tiga kelas unit, empat jenis sewa, tiga input operasi, sembilan pool. Hari libur (L1.1.HARI_LIBUR) tidak nol di setiap bulan.
2. Armada: saldo awal unit tidak nol di setiap kelas dan berbeda antarkelas. Pembelian unit di paling sedikit satu kelas pada Januari atau Februari (supaya unit baru ikut beroperasi dan tersusutkan dalam horizon). Di paling sedikit satu kelas umur sampai dilepas ditentukan umur, dan di paling sedikit satu kelas lain ditentukan km (dua angka di K-10 berbeda di setiap kelas).
3. Hari servis, hari libur yang tetap disewakan, dan porsi unit cadangan tidak nol di paling sedikit satu kelas. Sopir per unit **berbeda** antarkelas (supaya porsi orang-hari berbeda dari porsi unit-hari).
4. Volume: porsi unit ke jenis sewa berbeda antarkelas dan berjumlah di bawah 1 di paling sedikit satu kelas; durasi kontrak dan hari menganggur antarsewa tidak nol di paling sedikit dua jenis sewa. Porsi dilayani pihak ketiga di antara 0 dan 1 di paling sedikit satu sel, dengan tarif pihak ketiga tidak nol.
5. Tarif: paling sedikit satu sel memakai tarif bulanan (tarif harian kosong) dan satu sel memakai tarif harian. Tambahan tarif, jam lewat dan tarif jam lewat, potongan kontrak, dan klaim pelanggan tidak nol; potongan dan klaim tidak nol **di sel yang sama**; jam lewat tidak nol di sel yang sebagian dilayani pihak ketiga.
6. Km: porsi km ditanggung di antara 0 dan 1 di paling sedikit satu jenis sewa dan nol di paling banyak satu jenis sewa; porsi km kosong tidak nol.
7. Input operasi: standar pemakaian tidak nol untuk ketiga input; selisih pemakaian tidak nol untuk paling sedikit satu input; hari stok tidak nol. Harga beli bulan itu **berbeda** dari biaya per satuan saldo awal (atau harga berubah antarbulan), supaya harga rata-rata berbeda dari harga beli. Jumlah dibeli positif untuk setiap input di setiap bulan.
8. Engine ini tidak punya shift tambahan (K-11a); tidak ada syarat shift.
9. Tarif pool: tarif pemeliharaan pool dan bengkel diisi di semua bulan; tarif utilitas pool diisi di paling sedikit satu bulan dan dikosongkan di paling sedikit satu bulan. Porsi variabel diisi untuk pool SEMI (1, 6, 8) dan kosong untuk pool TETAP.
10. Faktor serap di bawah 1 di paling sedikit satu bulan, sehingga beban kapasitas menganggur tidak nol.
11. Upah awak: jam awak harian per hari sewa dan premi per hari sewa tidak nol di paling sedikit satu sel masing-masing; tarif jam harian tidak nol.
12. Uang jalan, biaya rute, biaya penanganan, servis per km, servis per unit per bulan, premi asuransi, dan hari kasbon tidak nol. Penumpang rata-rata **di atas** kursi per unit di paling sedikit satu sel dan di bawahnya di paling sedikit satu sel lain, keduanya dengan biaya penanganan tidak nol.
13. Kerusakan, porsi klaim yang pulih, dan hari klaim tidak nol di paling sedikit satu bulan.
14. Perawatan besar: saldo awal tidak nol dengan sisa umur diisi di paling sedikit satu kelas; pengeluaran baru dengan interval manfaat di paling sedikit satu kelas pada Januari atau Februari.
15. Unit baru kelolaan engine: saldo awal unit kelolaan dan nilai buku tidak nol dengan sisa umur diisi di paling sedikit satu kelas; unit kelolaan dilepas diisi di kelas itu pada paling sedikit satu bulan (lebih kecil dari unit kelolaan bulan lalu), dengan harga jual lepas berbeda dari nilai buku per unit. Kelas itu juga punya pembelian unit di bulan sebelum pelepasan, supaya penurunan cicilan saldo pembuka dan cicilan pembelian (K-28a) dua-duanya teruji. Di paling sedikit satu kelas **lain** yang unit kelolaan bulan lalunya nol, unit kelolaan dilepas tetap diisi dan harga jual lepasnya tidak nol (supaya batas di K-28b teruji; hasilnya nol unit dilepas dan nol laba).
16. Inflasi dan kenaikan upah tidak nol di paling sedikit satu bulan (K-07), supaya pos yang diindeks berbeda dari yang tidak.
17. Porsi biaya bersama engine = 1. Blok K-17 kosong. Pengiriman dan komisi lapis umum (K-40, K-41) boleh diisi atau kosong; beban penjualan khusus engine (K-18) diisi di paling sedikit satu jenis sewa.
18. Semua input skenario (L1.17) kosong. Neraca pembuka seimbang, termasuk persediaan input, kasbon, piutang klaim, saldo perawatan besar, dan nilai buku unit baru; saldo awal Rp persediaan dan stok input konsisten (biaya per satuan awal wajar). Unit lama di register aset (K-60) bertujuan PABRIK dan tidak mencakup unit kelolaan engine.
19. Saldo PPN dan utang PPh boleh menjadi lebih bayar (negatif), misalnya karena PPN masukan atas pembelian unit; perlakuannya di K-82, K-84, K-95, dan K-96. Bila terjadi, tulis di KUNCI.md.
