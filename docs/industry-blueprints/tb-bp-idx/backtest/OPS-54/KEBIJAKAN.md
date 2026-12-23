# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-54 (jasa inspeksi, survei, pengujian, dan sertifikasi berbasis hari-inspektur)

Paket: lapis 1 umum, engine E8 (jasa berbasis orang dan penugasan: peran, jam tertagih, lini jasa, dan biaya layanan per lini), lapis khusus OPS-54.
Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, dan BP-SKEMA §1–§3.

Dokumen ini menjelaskan cara templat **dimaksudkan** menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03; kebijakan yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, dan untuk yang bertanda itu jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus engine E8 dan OPS-54. Kata "kanal" di lapis umum berarti jenis penugasan; "unit terjual" berarti hari-inspektur ditagih.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan jual adalah hari-inspektur (satu inspektur bertugas satu hari); jumlah orang, hari-inspektur, dan jam boleh pecahan. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Tarif per hari-inspektur, tarif tunggu, harga bahan, dan tarif jasa adalah harga **tanpa PPN**.

**K-02† Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, aset kontrak, uang muka dinas, dan seterusnya). Pos yang dihitung ulang dari hari tidak punya saldo bulan lalu selain yang diisi di `saldo_awal.csv`; bila tidak diisi, saldo pembukanya dianggap nol.

**K-03 Nilai bulan berikut di bulan terakhir.** Beberapa target stok memakai arus bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral).

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur. Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan (mis. Minggu).
Input: L1.1.HARI_LIBUR.

**K-06 Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians biaya layanan dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah yang diisi di Januari sudah berlaku penuh di Januari. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), pool layanan tunai dasar dan tarif pool (K-29, K-29a), biaya perjalanan dinas (K-26), dan biaya subkontraktor (K-27).
- Diindeks upah: gaji pokok + tunjangan (K-51) dan tarif jam pekerja harian (K-52).
- Tidak diindeks (nilai nominal bulan itu): tarif per hari-inspektur, tarif tunggu per jam, harga bahan, biaya langsung lain, beban penjualan khusus engine, uang muka kontrak diterima, ongkos kirim per unit, listing, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume dilayani dan ditagih, tidak termasuk volume dikerjakan tanpa tagihan (SKEN_VOL, K-12); harga per hari-inspektur termasuk bagian tunggu tertagih (SKEN_HARGA, K-13); harga beli bahan (SKEN_BAHAN, K-24); utilitas operasi, bagian dasar dan bagian bertarif (SKEN_ENERGI, K-29, K-29a); dasar upah bulanan dan upah harian (SKEN_UPAH).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD dikonversi dengan kurs bulan itu; di OPS-54 tidak ada pembelian valas (K-17). Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada skenario dasar seluruhnya kosong.
Input: L1.1.KURS, L2.E8.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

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

## F. Beban penjualan

**K-40† Pengiriman.** Volume setelah skenario (hari-inspektur ditagih, K-12 butir 4) per jenis penugasan × ongkos kirim per hari-inspektur jenis penugasan itu (mis. pengiriman laporan dan sampel). Tidak diindeks. Kena PPN masukan dan masuk utang lain-lain. Boleh kosong.
Input: L1.8.KIRIM_UNIT.

**K-41† Komisi.** Pendapatan neto jenis penugasan (K-16, jumlah atas lini jasa; tidak termasuk penagihan ulang biaya perjalanan dan tidak dikurangi bagian yang belum ditagih) × persen komisi jenis penugasan itu. Dibayar tunai di bulan yang sama, tanpa PPN masukan dan tanpa utang.
Input: L1.8.KOMISI_PCT.

**K-42 Promosi.** Dasar promosi × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.PROMOSI_DASAR.

**K-43 Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Pengiriman (K-40) + komisi (K-41) + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL + beban kerugian piutang (K-90) + beban penjualan khusus engine (K-18, jumlah semua jenis penugasan). Beban penjualan khusus engine kena PPN masukan dan masuk utang lain-lain. Tidak ada biaya retur.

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

**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (inspektur lapangan, penyusun laporan, dan reviewer), TIDAK_LANGSUNG, STAF_PABRIK (staf penyelia dan laboratorium), JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di OPS-54). Jumlah orang kelompok LANGSUNG dibagi ke peran dengan porsi peran (K-10). Pekerja harian dan pengganti diisi per peran di K-10, tidak menambah jumlah orang kelompok LANGSUNG, dan biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian dan pengganti.** Hanya untuk kelompok LANGSUNG. Upah harian = jumlah jam pekerja harian semua peran (K-10) × tarif jam harian × indeks upah × (1 + skenario upah). Tarif jam harian satu angka untuk semua peran. Jam pekerja harian mengikuti hari hadir (K-10), bukan jam yang benar-benar dibutuhkan. Tenaga bulanan dibayar lewat gaji bulanan (K-51). Engine ini tidak punya upah borongan dan tidak punya biaya shift (K-11a).
Input: L2.E8.HC_HARIAN_R, L2.E8.JAM_SHIFT, L2.E8.HARI_ABSEN, L1.9.TARIF_JAM_HARIAN.

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok. Pada bulan pembayaran THR (nomor bulan kalender 1–12), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54 Bonus.** Sama dengan THR, memakai faktor bonus dan bulan bonus.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55 BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas. Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur. Iuran bagian karyawan dan potongan PPh 21 tidak dimodelkan terpisah. Iuran atas pekerja harian dan borongan tidak dihitung (lingkup model).
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian bulan itu) × hari gaji belum dibayar ÷ hari kalender, untuk kelima kelompok termasuk LANGSUNG. Inilah satu-satunya utang gaji; engine tidak mencatat utang gaji sendiri. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum (tidak dialokasi ke pabrik) dan bersifat nonkas. Pembayaran pesangon mengurangi liabilitas dan kas. Pengukuran kembali (positif = liabilitas naik) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian (K-52, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
- LANGSUNG ke upah langsung per lini jasa dan beban tenaga menganggur (K-33), keduanya beban pokok penjualan bulan itu;
- TIDAK_LANGSUNG ke pool 1 (K-29), kecuali bagian yang dikapitalisasi sebagai aset pengembangan (K-28);
- STAF_PABRIK ke pool 2 (K-29), kecuali bagian yang dikapitalisasi (K-28);
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60 Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil dari register aset (saldo per 31 Des 2026). Nilai ini sama dengan saldo pembuka neraca untuk aset itu.
Input: L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61 Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis. Aset dalam penyelesaian tidak disusutkan. Penyusutan per tujuan:
- PABRIK (peralatan uji, laboratorium, dan kendaraan operasi) ke pool penyusutan peralatan layanan (pool 3, K-29), lalu ke beban pokok lewat overhead per lini jasa atau beban kapasitas menganggur; tidak ada bagian yang masuk persediaan;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

Aset pengembangan kelolaan engine tidak dicatat di register ini (K-28). Jumlah unit peralatan uji di K-11 diisi tersendiri dan tidak dihitung dari register ini.
Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63 Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran.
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

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead tunai engine) bulan itu × hari akrual ÷ hari kalender. **Overhead tunai engine** = pool layanan tunai (pool 4–10, bagian dasar dan bagian bertarif, K-29a) + biaya perjalanan dinas (K-26) + biaya subkontraktor dan biaya langsung lain (K-27), semua lini jasa. Pembelian bahan, beban penjualan, biaya SDM, dan kapitalisasi aset pengembangan tidak masuk dasar akrual. Akrual tanpa PPN. Lihat juga K-92: hari akrual dan hari utang lain-lain adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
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

**K-80† PPN keluaran.** Terutang pada bulan penagihan, dan untuk uang muka kontrak pada bulan uang itu **diterima**. Dasar = **dasar PPN keluaran** per jenis penugasan (K-19 butir 6: dasar tagihan + uang muka kontrak diterima bulan itu; bukan pendapatan neto) × porsi kena PPN jenis penugasan itu, ditambah pendapatan penagihan ulang biaya perjalanan (K-15, seluruhnya kena PPN, tanpa porsi). PPN keluaran = dasar × tarif PPN. Dasar yang negatif menghasilkan PPN keluaran negatif untuk jenis penugasan itu. Pendapatan yang diakui dari uang muka dan saldo pembuka uang muka kontrak tidak dikenai PPN keluaran lagi (K-19).
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bahan + dasar pembelian non-bahan + belanja modal register aset (K-61). Pembelian bahan = jumlah nilai pembelian semua bahan (K-24). Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead tunai engine (K-66: pool 4–10, perjalanan dinas, subkontraktor, biaya langsung lain) + pengiriman (K-40) + promosi + listing + beban penjualan khusus engine (K-18). Kapitalisasi aset pengembangan (K-28) **tidak** masuk dasar. PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan. Satu porsi berlaku untuk semua jenis pembelian.

Tidak masuk dasar PPN masukan: gaji, upah, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, penyusutan dan amortisasi, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96).

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Jadi beban bulanan bisa negatif bila laba kumulatif turun. Koreksi fiskal positif menambah penghasilan kena pajak. Rugi fiskal awal adalah angka tetap untuk setahun.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96); tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86 PPh final.** Tidak ada penghasilan final di OPS-54 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per jenis penugasan = **dasar tagihan** jenis penugasan bulan itu (K-19 butir 5, bukan pendapatan neto) × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Piutang termasuk PPN dan tidak dikurangi komisi atau beban penjualan; penagihan ulang biaya perjalanan (K-15) tidak menimbulkan piutang. Dasar tagihan yang negatif menghasilkan saldo piutang (dan cadangan) negatif; tidak dibatasi nol. Cadangan kerugian kanal = saldo piutang kanal × persen cadangan. Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (disajikan di beban penjualan). Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91† Utang usaha bahan.** Saldo = pembelian bahan habis pakai bulan itu (K-24, K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal dan kapitalisasi aset pengembangan tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.

**K-93† Uang muka.** Uang muka pelanggan (per kanal) dan uang muka pemasok diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Uang muka pelanggan tidak dikenai PPN dalam model. Di OPS-54 uang muka pelanggan lapis umum dikosongkan; uang muka kontrak dicatat di engine (K-19).
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Persediaan = jumlah saldo persediaan bahan habis pakai (K-25). Tidak ada barang dalam proses, barang jadi, atau penyisihan penurunan nilai.

**K-95† Aset modal kerja.** (Piutang dana talangan tidak dipakai di OPS-54; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (aset kontrak semua jenis penugasan, K-19, dan uang muka dinas, K-26) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol). **PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96).

**K-96† Liabilitas modal kerja.** Utang usaha bahan (K-91) + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji (K-56) + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain engine (liabilitas kontrak semua jenis penugasan, K-19). Saldo PPN atau PPh yang lebih bayar masuk sebagai angka negatif dan mengurangi pos ini.

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-16)
- − Beban pokok penjualan (K-37)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset register (K-63) + input lain-lain − beban provisi; engine tidak menyumbang pos ini (penagihan ulang biaya perjalanan ada di pendapatan bersih, K-16)
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman + bunga sewa − pendapatan bunga − laba selisih kurs
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap register + penyusutan aset hak guna + amortisasi aset pengembangan kelolaan engine (K-28), yaitu **seluruh** penyusutan dan amortisasi yang terjadi bulan itu. EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap register + aset dalam penyelesaian + aset hak guna + aset pengembangan kelolaan engine (K-28) + saldo pajak tangguhan neto (**bertanda**, K-85; saldo negatif mengurangi jumlah aset) + kas dibatasi dan nilai wajar derivatif (nol, K-68).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba (rugi) pelepasan aset register (K-63)
  - − kenaikan aset modal kerja (K-95, termasuk persediaan, piutang neto, aset kontrak, uang muka dinas, dan biaya dibayar di muka)
  - \+ kenaikan liabilitas modal kerja (K-96, termasuk liabilitas kontrak)
  - \+ penyesuaian pengukuran kembali imbalan kerja (pos nonkas yang ikut mengubah liabilitas imbalan kerja)
  - − laba selisih kurs nonkas
  - − perubahan nilai wajar derivatif di laba rugi + kas derivatif

  Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal), uang muka kontrak diterima dan PPN atasnya, dan pembayaran biaya dibayar di muka berada di operasi. Biaya SDM yang dikapitalisasi tidak ada di laba bersih dan tidak ada di operasi; ia muncul di investasi.
- **Investasi** = hasil pelepasan aset tetap register − belanja modal register (tanpa PPN) − biaya pengembangan yang dikapitalisasi bulan itu (K-28).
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

## O. Engine dan lapis khusus OPS-54 yang tidak memengaruhi laporan
Analisis per hari-inspektur adalah memo atau subtotal ulang: nilai penugasan ditolak, utilisasi tertagih inspektur, perjalanan tidak tertagih, biaya alat dan bahan per hari-inspektur, biaya orang per hari-inspektur tertagih, margin per hari-inspektur, rasio biaya inspektur terhadap pendapatan, serta jumlah ulang pendapatan, beban inspektur, beban dinas, beban alat dan bahan, piutang, dan uang muka dinas. Begitu juga di engine: jam alat tersedia, utilisasi alat, dan cek kapasitas alat; jam menganggur per peran, utilisasi tertagih dan utilisasi total per peran, nama peran penentu, cek kapasitas jam orang, kebutuhan orang per peran, cek pembagian orang per peran; tarif bersih, biaya, upah, dan margin per hari-inspektur ditagih, markup atas biaya tenaga, rasio biaya karyawan; bagian variabel beban pokok; cek mutasi persediaan bahan dan cek alokasi. Pos-pos ini tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.
Pembanding aktual (jam tertagih menurut rekap tagihan, jam dibayar menurut absensi, jam tersedia menurut rekap HR, pendapatan, pemakaian bahan, biaya layanan, dan biaya SDM langsung menurut buku besar, upah per lini menurut kartu biaya, penugasan selesai, laporan terbit dan tertunda, uang muka dinas diberikan dan dipertanggungjawabkan) kosong pada bulan BP, dan cek yang merujuknya tidak dinilai.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L2.E8.JAM_TERTAGIH_AKTUAL, L2.E8.JAM_DIBAYAR_AKTUAL, L2.E8.PDPT_GL, L2.E8.PAKAI_GL, L2.E8.BIAYA_SDM_GL, L2.E8.UPAH_KARTU, L3.OPS54.JAM_TERSEDIA_AKTUAL, L3.OPS54.SELESAI_AKTUAL, L3.OPS54.TERBIT_AKTUAL, L3.OPS54.TERTUNDA_AKTUAL, L3.OPS54.UM_DIBERIKAN_AKTUAL, L3.OPS54.UM_PERTANGGUNGJAWAB_AKTUAL, dan pembanding biaya layanan di K-36.

**Definisi pos rincian yang terkait revisi 10** (`POS-RINCI.csv`; per bulan, bukan kumulatif):
- L2.E8.IF_DASAR_PPN: dasar PPN keluaran per jenis penugasan (K-19 butir 6) = dasar tagihan + uang muka kontrak diterima bulan itu; **sebelum** dikali porsi kena PPN dan **bukan** PPN-nya; **tidak** termasuk penagihan ulang biaya perjalanan dan saldo pembuka uang muka kontrak.
- L2.E8.TAGIHAN: dasar tagihan per jenis penugasan (K-19 butir 5), tanpa PPN; **tidak** termasuk uang muka kontrak diterima dan penagihan ulang biaya perjalanan.
- L2.E8.PDPT_TAGIH_DINAS: pendapatan penagihan ulang biaya perjalanan per lini (K-15), hanya atas hari-inspektur yang ditagih, tanpa PPN; **tidak** termasuk perjalanan pekerjaan tanpa tagihan.
- L2.E8.KAPITAL_PENGEMBANGAN: biaya SDM TIDAK_LANGSUNG dan STAF_PABRIK yang dikapitalisasi **bulan itu** (K-28); bukan saldo.
- L2.E8.POOL_SDM_TL: nilai pool 1 (K-29) **sesudah** dikurangi bagian yang dikapitalisasi.
- L2.E8.AMORT_PENGEMBANGAN: amortisasi bulan itu (K-28), kapitalisasi baru + saldo pembuka; bagian saldo pembuka nol karena sisa masanya kosong.

**Isi akun TB yang terkait revisi 10** (`AKUN-TB.csv`). Debit positif, kredit negatif. Akun laba rugi = jumlah arus Januari sampai bulan itu; akun neraca = saldo akhir bulan. TB dicatat menurut sifat: biaya SDM dan penyusutan dicatat di akun SDM dan penyusutan, bukan di akun beban pokok; beban kapasitas menganggur dan beban tenaga menganggur dicatat lagi di akunnya sendiri walau isinya sudah ada di akun sifat.

| Akun | Isi |
|---|---|
| K8_HPP | nilai bahan habis pakai yang **dipakai** saja: biaya bahan semua lini jasa (K-25); **tidak** memuat upah, perjalanan dinas, subkontraktor, overhead, dan unsur beban pokok lain; debit |
| KAPITALISASI_BIAYA | pengurang beban: biaya SDM TIDAK_LANGSUNG dan STAF_PABRIK yang dikapitalisasi (K-28); **kredit** |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | beban kelima kelompok (K-51, K-53 sampai K-55), **tanpa** dikurangi kapitalisasi (pengurangnya di KAPITALISASI_BIAYA); GAJI_POKOK memuat tunjangan dan lembur |
| K8_PDPT_ULANG | pendapatan penagihan ulang biaya perjalanan (K-15); kredit |
| K8_LIAB_MUKA | saldo liabilitas kontrak semua jenis penugasan (K-19 butir 4), tanpa PPN; kredit |
| UTANG_GAJI | utang gaji kelima kelompok, termasuk LANGSUNG (K-56); kredit. Tidak ada lagi akun utang gaji engine |
| UTANG_PPN dan PPN_MASUK | PPN_MASUK = jumlah PPN masukan sejak Januari (K-81), debit; UTANG_PPN = − (saldo PPN bertanda K-82 + saldo akun PPN_MASUK), jadi memuat PPN atas uang muka kontrak |
| K18_ASET_PENGEMBANGAN, K18_BEBAN_AMORT_PENGEMBANGAN | saldo aset pengembangan; amortisasinya (K-28); dua-duanya debit |
| SALDO_LABA | saldo laba akhir bulan (K-72), sudah memuat laba tahun berjalan dan dividen; kredit |

Dengan isi itu, jumlah semua akun laba rugi TB = −(laba bersih kumulatif) + saldo akun IDLE + saldo akun K8_BENCH. Laba rugi laporan dihitung dari K-100, bukan dari jumlah akun. Akun TB lain tidak berubah isinya.

---

## P. Anggota dimensi dan syarat skenario

**Anggota dimensi engine** (ditulis di `anggota.csv` dengan lingkup `E8`; daftar ini mengisi L2.E8.JASA, L2.E8.KANAL, L2.E8.PERAN, L2.E8.SUMBER_DAYA, L2.E8.BAHAN, L2.E8.POOL dan menggantikan daftar di L3.OPS54.JASA, L3.OPS54.KANAL, L3.OPS54.PERAN, L3.OPS54.ALAT_UJI, L3.OPS54.BAHAN):
- lini jasa `p`: `survei kargo`, `inspeksi teknis dan riksa uji keselamatan kerja`, `pengujian tanpa rusak`, `sertifikasi sistem`;
- jenis penugasan `c`: `kontrak kerangka`, `penugasan sekali jalan`;
- peran `r`: `inspektur lapangan`, `penyusun laporan dan reviewer`;
- peralatan uji `s`: `alat ultrasonik`, `kalibrator`, `alat ukur lapangan`;
- bahan `m`: `bahan habis pakai pengujian`;
- pool `g`, **wajib sepuluh dan berurutan** seperti tabel K-29: `upah tidak langsung`, `gaji staf penyelia`, `penyusutan peralatan layanan`, `pemeliharaan dan kalibrasi peralatan`, `kendaraan operasional`, `akreditasi dan lisensi layanan`, `utilitas operasi`, `asuransi operasi dan tanggung gugat`, `pelatihan dan sertifikasi personel`, `pemeliharaan fasilitas operasi`. Porsi variabel pool (K-30) diisi menurut nama ini.

Engine ini tidak punya atribut teks pada anggotanya; kolom atribut anggota engine dikosongkan. Sifat dan basis alokasi pool sudah tetap seperti tabel K-29 dan tidak diisi.

**Nama yang wajib persis** (dirujuk rumus engine dan lapis khusus):
- pool `g`: `penyusutan peralatan layanan` (lingkup `E8`; dirujuk pos memo);
- kelompok SDM `k` (lingkup `L1`): `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM`;
- tujuan `u` (lingkup `L1`): `PABRIK`, `JUAL`, `UMUM`.

Nama lini jasa, jenis penugasan, peran, peralatan, dan bahan tidak dirujuk rumus, tetapi pakai nama di atas supaya seragam. Dimensi lapis umum lain mengikuti pola `PRD-03/masukan/anggota.csv` (atribut tujuan aset, tujuan sewa, dan jenis fasilitas pinjaman tetap wajib). Jenis penugasan `c` dipakai bersama lapis umum (piutang, porsi kena PPN, uang muka pelanggan, komisi, pengiriman, listing).

**Pembagi yang wajib tidak nol** (bila nol, mesin memberi galat, bukan nol):
- hari-inspektur per penugasan di setiap lini jasa (K-20);
- jumlah jam penyusunan + jam review semua peran di setiap lini jasa (K-20), juga bila jam revisinya nol;
- jam tersedia reguler setiap peran (K-10, K-21): orang bulanan + pekerja harian, jam kerja per hari, dan (hari kerja − hari tidak hadir) semuanya lebih dari nol di setiap peran;
- jumlah jam kapasitas semua peran (K-21);
- utilisasi kapasitas normal (K-31);
- jumlah jam orang, jumlah jam alat, jumlah unit dikerjakan, dan jumlah luas area semua lini jasa (K-32, K-33);
- stok awal + jumlah dibeli tiap bahan (K-25);
- masa amortisasi aset pengembangan: diisi lebih dari nol atau dikosongkan, tidak diisi nol (K-28);
- dua pembagi dijaga, jadi tidak wajib diisi: unit dikerjakan per lini di K-15 (nol membuat penagihan ulang nol) dan sisa masa amortisasi saldo pembuka aset pengembangan di K-28 (kosong atau nol membuat amortisasi saldo pembuka nol);
- supaya pos memo tidak galat: setiap lini jasa punya unit ditagih lebih dari nol di setiap bulan, setiap peralatan punya jam alat tersedia lebih dari nol, dan jumlah orang kelompok LANGSUNG lebih dari nol.

**Syarat skenario** (supaya kunci menguji semua kebijakan di atas):
1. Tiga bulan, Januari sampai Maret 2027, semua berstatus BP. Empat lini jasa, dua jenis penugasan, dua peran, tiga peralatan uji, satu bahan, sepuluh pool. Hari libur (L1.1.HARI_LIBUR) tidak nol di setiap bulan.
2. Tenaga: porsi peran berjumlah 1 dan berbeda antarperan. Pekerja harian tidak nol di paling sedikit satu peran. Hari tidak hadir tidak nol dan berbeda antarperan. Jam lembur terencana tidak nol pada peran yang menjadi peran penentu (supaya jam kapasitas berbeda dari jam tersedia reguler di peran itu).
3. Volume: penugasan diterima tidak nol di setiap lini jasa dan di kedua jenis penugasan. Hari-inspektur per penugasan **berbeda** antarlini dan bukan 1 di paling sedikit dua lini. Penugasan ditolak tidak nol di paling sedikit satu sel. Volume dikerjakan tanpa tagihan tidak nol di paling sedikit satu sel, pada lini yang memakai bahan dan perjalanan dinas dan yang perjalanannya sebagian ditagihkan ulang (K-15).
4. Tarif: jam tunggu tertagih dan tarif tunggu per jam tidak nol di paling sedikit satu sel. Diskon kontrak dan potongan keterlambatan laporan tidak nol **di sel yang sama** (supaya urutan K-14 teruji).
5. Aset kontrak: hari pekerjaan selesai belum ditagih tidak nol di kedua jenis penugasan, saldo awalnya tidak nol, dan pendapatan neto berubah antarbulan (supaya kenaikan aset kontrak tidak nol dan berbeda dari saldonya).
6. Uang muka kontrak, di **satu** jenis penugasan: saldo awal liabilitas kontrak tidak nol; uang muka diterima di paling sedikit satu bulan; di paling sedikit satu bulan jumlah (saldo bulan lalu + diterima) **lebih besar** dari pendapatan neto bulan itu (pengakuan dibatasi pendapatan dan saldo tersisa), dan di paling sedikit satu bulan lain jumlah itu **lebih kecil** dari pendapatan neto (saldo habis diakui). Jenis penugasan yang lain tanpa uang muka. Porsi kena PPN jenis penugasan yang menerima uang muka tidak nol (supaya PPN saat uang muka diterima teruji). Uang muka pelanggan lapis umum (K-93) kosong.
7. Jam: jam lapangan diisi hanya untuk peran inspektur lapangan; jam penyusunan dan jam review dua-duanya tidak nol di setiap lini jasa; jam revisi tidak nol di paling sedikit dua lini, salah satunya lini yang memakai peralatan uji dan bahan; porsi hari perjalanan, porsi jam tunggu tidak tertagih, dan porsi mutu masing-masing tidak nol di paling sedikit satu lini.
8. Engine ini tidak punya shift tambahan (K-11a); tidak ada syarat shift.
9. Tarif pool: tarif pemeliharaan dan kalibrasi peralatan dan tarif kendaraan operasional diisi di semua bulan; tarif utilitas operasi diisi di paling sedikit satu bulan dan dikosongkan di paling sedikit satu bulan. Porsi variabel diisi untuk pool SEMI (1, 4, 5, 7) dan kosong untuk pool TETAP.
10. Basis alokasi berbeda polanya: jam peralatan uji per hari-inspektur tidak nol di paling sedikit dua lini jasa dan **nol di paling sedikit satu lini** (lini itu tidak menerima pool berbasis jam alat); luas area tidak nol di paling sedikit dua lini dan porsinya berbeda dari porsi jam orang. Jumlah unit, jam operasi, dan waktu henti alat diisi untuk ketiga peralatan.
11. Utilisasi: di paling sedikit satu bulan utilisasi peran penentu ÷ utilisasi kapasitas normal di bawah 1 (beban kapasitas menganggur tidak nol), dan di paling sedikit satu bulan jumlah jam dibutuhkan di bawah jumlah jam kapasitas (beban tenaga menganggur tidak nol). Kedua peran punya utilisasi total yang berbeda.
12. Bahan: bahan per hari-inspektur tidak nol di paling sedikit dua lini jasa; selisih pemakaian dan hari stok tidak nol. Harga beli bulan itu **berbeda** dari biaya per satuan saldo awal (atau harga berubah antarbulan), supaya harga rata-rata berbeda dari harga beli. Jumlah dibeli positif di setiap bulan.
13. Perjalanan dinas: satuan dinas dan biaya per satuan tidak nol di paling sedikit dua lini; porsi ditagihkan di antara 0 dan 1 di paling sedikit satu lini dan nol di paling sedikit satu lini lain; hari uang muka dinas dan saldo awal uang muka dinas tidak nol. Biaya subkontraktor tidak nol di paling sedikit satu lini; biaya langsung lain tidak nol di paling sedikit satu lini pada satu bulan.
14. Aset pengembangan: porsi dikapitalisasi tidak nol (di antara 0 dan 1) di semua bulan, masa amortisasi diisi, sisa masa amortisasi saldo pembuka dikosongkan, dan saldo awal aset pengembangan tidak nol (supaya teruji bahwa saldo pembuka tidak diamortisasi bila sisa masanya kosong). Jumlah orang kelompok TIDAK_LANGSUNG dan STAF_PABRIK tidak nol.
15. Utang gaji: hari gaji belum dibayar lapis umum (K-56) tidak nol dan saldo awal utang gaji kelima kelompok tidak nol. Engine tidak punya utang gaji sendiri.
16. Inflasi dan kenaikan upah tidak nol di paling sedikit satu bulan (K-07), supaya pos yang diindeks berbeda dari yang tidak.
17. Pajak: porsi kena PPN di bawah 1 di paling sedikit satu jenis penugasan (supaya teruji bahwa penagihan ulang biaya perjalanan kena PPN penuh). Komisi lapis umum (K-41) diisi di paling sedikit satu jenis penugasan.
18. Porsi biaya bersama engine = 1. Blok K-17 kosong. Pengiriman lapis umum (K-40) boleh diisi atau kosong; beban penjualan khusus engine (K-18) diisi di paling sedikit satu jenis penugasan.
19. Semua input skenario (L1.17) kosong.
