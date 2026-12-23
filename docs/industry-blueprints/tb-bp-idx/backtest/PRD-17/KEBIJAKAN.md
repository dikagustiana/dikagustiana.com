# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-17 (pabrik kemasan plastik: ember dan tutup, botol dan jeriken, kantong film cetak)

Paket: lapis 1 umum, engine E2 (manufaktur berbasis resep dan stasiun: rute produk, reject per stasiun, shift tambahan, pool overhead dengan tarif kegiatan), lapis khusus PRD-17 (harga landed, resep dari berat BOM, jam mesin dari siklus dan cavity, harga jual terikat harga resin, setup).
Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ditetapkan; dokumen ini menjelaskan cara menghitung dari masukan itu.

Dokumen ini menjelaskan cara templat **dimaksudkan** menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03; kebijakan yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, dan untuk yang bertanda itu jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus engine E2 dan PRD-17. "Unit" berarti pcs; "jam" berarti jam mesin atau jam orang menurut konteks.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan, satuan produk adalah pcs (ember, tutup, botol, jeriken, kantong dihitung per buah); bahan memakai satuannya sendiri (resin, masterbatch, tinta, dan perekat dalam kg; film laminasi dalam m²). Unit produk, unit bahan, dan jam boleh pecahan. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga jual, harga pesanan bahan, ongkos angkut, harga afal, dan tarif jasa adalah harga **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03 Nilai bulan berikut di bulan terakhir.** Beberapa target stok memakai arus bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral).

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur. Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan (mis. Minggu).
Input: L1.1.HARI_LIBUR.

**K-06 Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians produksi dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah yang diisi di Januari sudah berlaku penuh di Januari. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), semua pool overhead pabrik tunai dasar (K-29), tarif pool mengikuti kegiatan (K-29a), dan harga energi proses (K-28).
- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian, tarif borongan (K-52), dan biaya per shift tambahan (K-22a).
- Tidak diindeks (nilai nominal bulan itu): premi konversi dan harga jual (K-10a), harga pesanan bahan dan ongkos angkut (K-26), harga bersih afal (K-15), ongkos kirim per unit, listing, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume jual (SKEN_VOL); harga jual daftar (SKEN_HARGA); harga bahan (SKEN_BAHAN), yang lewat K-10a juga menaikkan harga daftar sebesar porsi diteruskan; harga energi proses dan pool listrik pabrik, baik bagian dasar maupun bagian mengikuti kegiatan (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, tarif borongan, dan biaya per shift tambahan (SKEN_UPAH).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09 Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD dikonversi dengan kurs bulan itu. Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada skenario dasar seluruhnya kosong.
Input: L1.1.KURS, L2.E2.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

## B. Penjualan dan pendapatan

**K-10 Pengakuan pendapatan.** Pendapatan diakui pada bulan barang dikirim ke pelanggan (kendali beralih saat penyerahan). Tidak ada pendapatan diterima di muka, konsinyasi, atau kontrak menurut progres. Volume jual per produk × kanal = input volume × (1 + skenario volume). Pendapatan kotor = volume jual × harga daftar setelah skenario (K-10a).
Input: L2.E2.VOL_JUAL.

**K-10a Harga daftar terikat harga resin.** Harga daftar per produk **tidak diisi langsung**. Harga daftar produk bulan itu = premi konversi produk + porsi perubahan harga resin yang diteruskan × harga resin bulan itu × resep resin per pcs produk itu.
- Resep resin per pcs (kg) = berat per pcs menurut BOM (gram) × porsi resin dalam resep produk itu ÷ 1.000 (K-24). Angka ini dipakai apa adanya: tanpa selisih pemakaian, tanpa porsi regrind, dan tanpa faktor reject.
- **Hanya resin** yang masuk harga. Masterbatch, tinta cetak, film laminasi, dan perekat tidak menambah harga daftar, juga untuk kantong.
- Harga resin yang dipakai adalah harga beli bulan itu (harga landed resin × (1 + skenario bahan), K-26), **bukan** harga rata-rata persediaan (K-27). Karena itu harga jual naik di Februari dan turun sedikit di Maret mengikuti harga pesanan resin.
- Harga daftar yang sama berlaku di ketiga kanal; perbedaan antarkanal hanya lewat potongan, klaim, dan retur.
- Harga setelah skenario = harga daftar × (1 + skenario harga).

Input: L3.PRD17.HARGA_KONVERSI, L3.PRD17.PASS_THROUGH, L3.PRD17.GRAM_PCS, L3.PRD17.PORSI_CAMPURAN (hasilnya mengisi L2.E2.HARGA untuk semua kanal; jangan mengisi L2.E2.HARGA).

**K-11 Potongan dagang.** Persen dari pendapatan kotor, sama untuk semua produk di satu kanal, dipotong di faktur. Mengurangi pendapatan dan dasar PPN.
Input: L3.PRD17.DISKON_KANAL (mengisi L2.E2.DISKON_PCT; jangan mengisi L2.E2.DISKON_PCT).

**K-12 Klaim pelanggan.** Persen dari pendapatan kotor, per produk × kanal. Mengurangi pendapatan dan dasar PPN pada bulan penjualan. Di paket ini hanya botol dan kantong di kanal pabrik pengguna kemasan yang berklaim.
Input: L2.E2.KLAIM_PCT.

**K-13 Retur penjualan.** Retur = persen retur produk × kanal × (pendapatan kotor − potongan dagang), diakui pada bulan penjualan, mengurangi pendapatan dan dasar PPN bulan itu. Barang retur **tidak** kembali ke persediaan; beban pokok tetap dihitung dari volume yang dikirim. Tidak ada biaya tarik atau musnah retur di paket ini (beban penjualan khusus engine kosong).
Input: L3.PRD17.RETUR_KANAL (mengisi L2.E2.RETUR_PCT; jangan mengisi L2.E2.RETUR_PCT), L2.E2.BEBAN_JUAL_LAIN (kosong).

**K-14 Pendapatan neto.** Per produk × kanal = kotor − potongan − klaim − retur. Inilah dasar piutang (K-90), PPN keluaran (K-80), dan komisi (K-41).

**K-15 Penjualan afal dan reject.** Unit reject total produk bulan itu = input produksi (K-21a) − volume produksi (K-23); ini jumlah reject di semua stasiun yang dilewati. Sebagian (porsi afal terjual) dijual dengan harga bersih afal per unit:
penjualan afal produk = unit reject total × porsi afal terjual × harga bersih afal.
Hasilnya diakui sebagai pendapatan "produk sampingan" pada bulan yang sama, dianggap tunai (tanpa piutang), dan dikenai PPN keluaran penuh pada tarif umum. Biaya reject tidak dipisah: seluruh biaya produksi dibebankan ke unit bagus (K-35). Harga afal tidak diindeks dan tidak terkena skenario harga. Regrind (K-25) tidak mengurangi unit reject yang dijual.
Input: L3.PRD17.AFAL_JUAL_PCT (mengisi L2.E2.GRADE2_PCT), L3.PRD17.NRV_AFAL (mengisi L2.E2.NRV_GRADE2).

**K-16 Pendapatan total.** Pendapatan bersih di laporan = jumlah pendapatan neto semua produk dan kanal + penjualan afal semua produk. Tidak ada kanal internal (eliminasi nol).
Input: L2.E2.PORSI_INTERNAL (kosong).

**K-17 Blok engine yang tidak dipakai paket ini.** Semua input blok berikut kosong, sehingga blok netral (tidak menghasilkan angka). Bila diisi, maknanya:
- liabilitas rabat dan retur terutang (hari rabat terutang, hari retur terutang) dengan tagihan bruto pasangannya, dan aset hak pengembalian barang (porsi barang retur dipulihkan pada biaya pokok): kosong;
- garansi produk (persen pendapatan neto, nilai per unit terjual, porsi saldo provisi dipakai per bulan) ke beban pokok dan provisi garansi: kosong;
- royalti (persen pendapatan neto, royalti minimum per bulan, hari bayar): kosong;
- PPnBM (tarif, hari setor) dengan utang dan piutang PPnBM: kosong;
- cukai, pita, pajak rokok, dan jaminan penundaannya; PPN hasil tembakau atas harga eceran: kosong;
- cadangan penurunan nilai barang jadi ke nilai bersih terealisasi per unit, dan cadangan usang bahan dan barang jadi (persen saldo): kosong;
- kapitalisasi biaya pengembangan dari pool SDM pabrik (porsi dikapitalisasi, masa amortisasi, sisa masa saldo awal): kosong, jadi pool 1 dan 2 seluruhnya tetap di overhead (K-29);
- penghapusan barang jadi (persen stok awal dihapus) (K-23) dan tarif borongan khusus per produk (K-33): kosong;
- harga bahan dalam USD (K-26): kosong.

Input: L2.E2.HARI_LIAB_DISKON, L2.E2.HARI_LIAB_RETUR, L2.E2.HAK_KEMBALI_PCT, L2.E2.GARANSI_PCT, L2.E2.GARANSI_UNIT, L2.E2.GARANSI_PAKAI_PCT, L2.E2.ROYALTI_PCT, L2.E2.ROYALTI_MIN, L2.E2.HARI_BAYAR_ROYALTI, L2.E2.PPNBM_TARIF, L2.E2.HARI_SETOR_PPNBM, L2.E2.PUNGUT_TARIF, L2.E2.PUNGUT_PAJAK_PCT, L2.E2.PUNGUT_PORSI_KELUAR, L2.E2.PUNGUT_RUSAK_PCT, L2.E2.PUNGUT_DIO_PITA, L2.E2.PUNGUT_TUNDA_PCT, L2.E2.PUNGUT_HARI_TUNDA, L2.E2.PUNGUT_JAMINAN_PCT, L2.E2.PUNGUT_REFUND_PCT, L2.E2.PPN_HT_HJE, L2.E2.PPN_HT_TARIF, L2.E2.CAD_NRV_UNIT, L2.E2.USANG_BAHAN_PCT, L2.E2.USANG_JADI_PCT, L2.E2.PORSI_KAPITAL, L2.E2.MASA_AMORT_PENGEMBANGAN, L2.E2.SISA_MASA_PENGEMBANGAN_AWAL.

---

## C. Kapasitas, rute, dan rencana produksi

**K-20 Jam tersedia (shift dasar).** Jam kerja kotor stasiun = hari kerja × jumlah shift × jam efektif per shift × jumlah lini. Persen henti stasiun = henti lain + (jam per setup × jumlah setup per bulan) ÷ jam kerja kotor; bila jam kerja kotor nol, bagian setup nol. Jam tersedia = jam kerja kotor × (1 − persen henti). Karena hari kerja berbeda tiap bulan, persen henti stasiun yang punya setup juga berbeda tiap bulan.
Kapasitas nominal per jam, operator per lini, dan jumlah pekerja harian hanya dipakai pembanding kapasitas dan cek jumlah orang (memo, tidak memengaruhi laporan).
Input: L3.PRD17.LINI_L3 (mengisi L2.E2.LINI), L3.PRD17.SHIFT_L3 (mengisi L2.E2.SHIFT), L3.PRD17.JAM_SHIFT_L3 (mengisi L2.E2.JAM_SHIFT), L3.PRD17.HENTI_LAIN_PCT, L3.PRD17.SETUP_JAM, L3.PRD17.SETUP_KALI (ketiganya mengisi L2.E2.HENTI_PCT; jangan mengisi L2.E2.LINI, L2.E2.SHIFT, L2.E2.JAM_SHIFT, L2.E2.HENTI_PCT). Memo: L3.PRD17.KAP_JAM_L3 (mengisi L2.E2.KAP_JAM), L3.PRD17.ORANG_LINI (mengisi L2.E2.ORANG_PER_LINI), L2.E2.HC_HARIAN.

**K-21 Urutan stasiun dan rute produk.** Enam stasiun, berurutan dari hulu ke hilir menurut daftar anggota (bagian P): pencampuran, molding, ekstrusi film, cetak dan laminasi, potong dan kantong, uji dan kemas. Satu daftar berlaku untuk semua produk. Sel produk × stasiun yang ditandai "tidak lewat" (nilai `YA`) berarti produk itu tidak melewati stasiun itu. Di paket ini ember dan tutup serta botol dan jeriken tidak lewat ekstrusi film, cetak dan laminasi, dan potong dan kantong; kantong film cetak tidak lewat molding. Semua produk lewat pencampuran dan uji dan kemas.
Input: L2.E2.TIDAK_LEWAT.

**K-21a Alur unit antarstasiun dan reject.** Persen reject suatu stasiun adalah persen dari unit yang **masuk** stasiun itu. Untuk produk p:
- Faktor hilir stasiun s = hasil kali (1 − reject) atas stasiun **yang dilewati** p, dari s sampai stasiun terakhir dalam daftar. Reject stasiun yang tidak dilewati diabaikan (faktor 1).
- Unit masuk stasiun s = volume produksi (K-23) ÷ faktor hilir s, bila p melewati s; nol bila tidak.
- Unit keluar stasiun = unit masuk × (1 − reject stasiun). Unit keluar stasiun terakhir yang dilewati = volume produksi.
- **Input produksi** produk = volume produksi ÷ faktor hilir stasiun pertama dalam daftar (pencampuran) = volume produksi ÷ hasil kali (1 − reject) semua stasiun yang dilewati. Di paket ini pencampuran tanpa reject, jadi input produksi sama dengan unit masuk pencampuran dan unit masuk stasiun berikut yang dilewati.
- Unit boleh pecahan; tidak ada pembulatan.

Input: L3.PRD17.REJECT_STASIUN (mengisi L2.E2.REJECT_PCT; jangan mengisi L2.E2.REJECT_PCT).

**K-22 Jam mesin, jam orang, utilisasi.** Jam mesin per unit **masuk** produk × stasiun ditentukan oleh golongan stasiun (atribut golongan, bagian P):
- di stasiun **molding**: waktu siklus produk (jam per siklus) ÷ cavity aktif produk; nol bila cavity aktif kosong (kantong). Aturan ini berlaku untuk molding apa pun golongannya, dan menang atas jam mesin lain bila molding diberi golongan LAIN;
- di stasiun bergolongan **LAIN**: jam mesin per unit masuk yang diisi untuk produk × stasiun itu (dari log mesin);
- di stasiun lain (bergolongan SIKLUS selain molding): nol.

Jam mesin stasiun = jumlah atas produk dari unit **masuk** stasiun × jam mesin per unit masuk. Jam orang dihitung dengan cara yang sama memakai jam orang per unit masuk. Utilisasi stasiun = jam mesin ÷ jam tersedia **shift dasar** (K-20), nol bila jam tersedia nol; nilainya boleh di atas 1. Utilisasi penentu = utilisasi tertinggi di antara stasiun (titik sempit; di paket ini molding). Jam mesin dan jam orang **per produk** = jumlah atas semua stasiun.
Input: L3.PRD17.WAKTU_SIKLUS, L3.PRD17.CAVITY_AKTIF, L3.PRD17.JAM_MESIN_LAIN, L3.PRD17.GRUP_STASIUN (ketiganya mengisi L2.E2.JAM_MESIN_UNIT), L3.PRD17.JAM_ORANG_STD (mengisi L2.E2.JAM_ORANG_UNIT); jangan mengisi kedua baris engine itu.

**K-22a Shift tambahan.** Stasiun boleh punya shift cadangan; di paket ini hanya molding (satu shift cadangan).
- Jam mesin satu shift = hari kerja × jam efektif per shift × jumlah lini × (1 − persen henti).
- Kekurangan jam = max(0; jam mesin dibutuhkan − jam tersedia shift dasar).
- Shift tambahan yang dibuka = min(shift cadangan; kekurangan jam ÷ jam mesin satu shift, **dibulatkan ke atas ke bilangan bulat**). Bila shift cadangan kosong atau jam satu shift nol, tidak ada shift dibuka.
- Biaya shift tambahan stasiun = shift dibuka × biaya per shift per bulan × indeks upah × (1 + skenario upah). Biaya ini melompat saat shift dibuka; tidak bergantung pada berapa jam yang benar-benar kurang.
- Biaya ini adalah upah kelompok LANGSUNG: ditambahkan ke upah harian dan borongan **di lapis umum** (K-52), ikut dasar utang gaji (K-56), tidak menambah dasar BPJS, dan dibebankan ke produk menurut K-33 butir 2. Biaya ini **tidak** termasuk upah harian dan borongan engine (K-33 butir 1).
- Shift tambahan **tidak** mengubah utilisasi (K-22) dan faktor serap (K-31). Jam tersedia termasuk shift tambahan hanya dipakai cek kapasitas.

Input: L2.E2.SHIFT_CADANGAN, L2.E2.BIAYA_SHIFT_DASAR.

**K-23 Rencana barang jadi.** Target stok akhir barang jadi (pcs) = volume jual produk bulan berikut (semua kanal, K-03) × hari stok barang jadi ÷ hari kalender **bulan itu**. Unit dihapus = stok barang jadi awal bulan × persen penghapusan (kosong di paket ini, jadi nol). Volume produksi (unit bagus) = volume jual + target stok akhir + unit dihapus − stok awal, minimal nol. Stok akhir = stok awal + produksi − jual − dihapus.
Input: L3.PRD17.HARI_FG (mengisi L2.E2.DIO_JADI), L2.E2.PENGHAPUSAN_PCT (kosong).
Saldo awal: L2.E2.STOK_JADI_UNIT.

---

## D. Bahan dan energi

**K-24 Resep per unit.** Angka resep per produk × bahan diisi dari lapis khusus:
- bahan berkelompok CAMPURAN (atribut kelompok bahan: resin dan masterbatch): berat per pcs menurut BOM (gram) × porsi bahan itu dalam resep produk ÷ 1.000, dalam kg per pcs. Porsi campuran yang diisi untuk bahan berkelompok lain diabaikan;
- tinta cetak: tinta per pcs (kg);
- perekat: perekat per pcs (kg);
- film laminasi: film laminasi per pcs (m²).

Bahan tanpa angka untuk suatu produk bernilai nol; di paket ini tinta, perekat, dan film laminasi hanya diisi untuk kantong. Resep ini dipakai untuk pemakaian (K-25); resep resin juga dipakai untuk harga jual (K-10a).
Input: L3.PRD17.GRAM_PCS, L3.PRD17.PORSI_CAMPURAN, L3.PRD17.KELOMPOK_BAHAN, L3.PRD17.TINTA_PCS, L3.PRD17.PEREKAT_PCS, L3.PRD17.FILM_LAMINASI_PCS (semuanya mengisi L2.E2.RESEP; jangan mengisi L2.E2.RESEP).

**K-25 Pemakaian bahan menurut basis pakai.** Tiap bahan punya basis pakai:
- **MASUK** (bahan yang ikut massa masuk proses): input produksi (K-21a) × resep × (1 − porsi regrind produk). Porsi regrind mengurangi **semua** bahan berbasis MASUK, jadi resin dan masterbatch sama-sama berkurang;
- **PROSES** (bahan yang dipakai di stasiun tertentu): jumlah unit **keluar** dari stasiun bertanda titik pakai × resep. Di paket ini satu-satunya stasiun titik pakai adalah cetak dan laminasi;
- **BAGUS** (bahan yang mengikuti unit bagus): volume produksi × resep. Tidak dipakai di paket ini.

Basis lain atau kosong diperlakukan seperti MASUK. Pemakaian rencana produk × bahan = pemakaian menurut basis × (1 + selisih pemakaian bahan itu). Pemakaian per bahan = jumlah atas produk.
Di paket ini: resin dan masterbatch berbasis MASUK; tinta cetak, film laminasi, dan perekat berbasis PROSES.
Input: L2.E2.BASIS_PAKAI, L2.E2.STASIUN_PROSES, L3.PRD17.REGRIND_PCT (mengisi L2.E2.REWORK_PCT), L3.PRD17.SELISIH_PAKAI_STD (mengisi L2.E2.SELISIH_PAKAI); jangan mengisi L2.E2.REWORK_PCT dan L2.E2.SELISIH_PAKAI.

**K-26 Harga landed dan pembelian bahan.**
- Harga landed per satuan **diterima** = (harga pesanan beli × (1 − porsi lot ditolak atau dipotong) + ongkos angkut masuk per satuan) ÷ (1 − susut terima). Bila susut terima = 100%, harga landed nol. Porsi lot dan susut yang kosong bernilai nol. Harga pesanan dan ongkos angkut tidak diindeks inflasi.
- Harga bahan = (harga landed + harga USD × kurs) × (1 + skenario bahan). Harga tanpa PPN.
- Target stok akhir bahan (satuan) = pemakaian bahan bulan berikut (K-03) × hari stok bahan ÷ hari kalender bulan itu.
- Pembelian (satuan) = pemakaian + target stok akhir − stok awal, minimal nol. Pembelian (Rp) = pembelian satuan × harga bahan.

Input: L3.PRD17.HARGA_PO, L3.PRD17.POTONGAN_LOT, L3.PRD17.ONGKOS_ANGKUT, L3.PRD17.SUSUT_TERIMA (hasilnya mengisi L2.E2.HARGA_LOKAL; jangan mengisi L2.E2.HARGA_LOKAL), L2.E2.HARGA_USD (kosong), L1.1.KURS, L3.PRD17.HARI_STOK (mengisi L2.E2.DIO_BAHAN; jangan mengisi L2.E2.DIO_BAHAN).

**K-27 Metode biaya bahan: rata-rata tertimbang bulanan.** Harga rata-rata bulan itu = (saldo Rp awal + pembelian Rp) ÷ (stok satuan awal + pembelian satuan); bila pembaginya nol, harga rata-rata nol. Pemakaian Rp = pemakaian satuan × harga rata-rata. Saldo akhir Rp = saldo awal + pembelian − pemakaian. Biaya bahan per produk = pemakaian produk itu × harga rata-rata bahan.
Saldo awal: L2.E2.STOK_UNIT, L2.E2.SALDO_BAHAN.

**K-28 Energi proses.** Dibebankan langsung ke produk sebagai biaya variabel, tidak lewat pool: unit **keluar** stasiun × pemakaian energi per unit keluar × harga energi × indeks inflasi × (1 + skenario energi), dijumlah atas stasiun dan jenis energi (listrik, gas). Energi di stasiun yang tidak dilewati produk nol karena unit keluarnya nol.
Input: L3.PRD17.ENERGI_STD (mengisi L2.E2.ENERGI_UNIT), L3.PRD17.HARGA_ENERGI_L3 (mengisi L2.E2.HARGA_ENERGI); jangan mengisi kedua baris engine itu.

---

## E. Upah langsung, overhead pabrik, dan biaya produk

**K-29 Pool overhead pabrik.** Sepuluh pool, berurutan, dengan sifat dan basis alokasi:

| No | Pool | Isi | Sifat | Basis alokasi |
|---|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) × porsi biaya bersama | SEMI | jam orang |
| 2 | Staf pabrik | Biaya SDM kelompok STAF_PABRIK × porsi biaya bersama | TETAP | jam orang |
| 3 | Penyusutan pabrik | (Penyusutan aset tetap + penyusutan aset hak guna) bertujuan PABRIK × porsi biaya bersama | TETAP | jam mesin |
| 4 | Listrik pabrik | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | jam mesin |
| 5 | Air dan utilitas | Bagian dasar: dasar × indeks inflasi | SEMI | jam mesin |
| 6 | Pemeliharaan mesin | Bagian dasar: dasar × indeks inflasi | SEMI | jam mesin |
| 7 | Pemeliharaan bangunan | Dasar × indeks inflasi | TETAP | luas per produk |
| 8 | Rumah tangga pabrik | Dasar × indeks inflasi | TETAP | jam orang |
| 9 | Mutu dan sanitasi | Dasar × indeks inflasi | TETAP | volume produksi (unit bagus) |
| 10 | Asuransi pabrik | Dasar × indeks inflasi | TETAP | jam mesin |

Porsi biaya bersama engine = 1 (100%) karena paket hanya berisi satu engine. Pool 1 dan 2 tidak dikapitalisasi (K-17). Pool 3 memuat penyusutan mesin injeksi dan tiup, cetakan dan silinder cetak, mesin ekstrusi baru (mulai Februari), dan aset hak guna gudang barang jadi yang bertujuan PABRIK (mulai Februari, K-64).
Input: L2.E2.POOL_LISTRIK_DASAR, L2.E2.POOL_AIR_DASAR, L2.E2.POOL_PEML_MESIN_DASAR, L2.E2.POOL_PEML_BANG_DASAR, L2.E2.POOL_RT_PABRIK_DASAR, L2.E2.POOL_MUTU_DASAR, L2.E2.POOL_ASURANSI_PABRIK_DASAR, L2.E2.LUAS_PRODUK, L2.E2.PORSI_BERSAMA (= 1).

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 masing-masing punya tarif per jam mesin, pada harga awal. Bagian mengikuti kegiatan pool itu = tarif × jumlah jam mesin semua produk bulan itu (K-22) × indeks inflasi, dan untuk listrik juga × (1 + skenario energi). Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk overhead pabrik tunai (K-38), dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke produk menurut porsi jam mesin produk terhadap jumlah jam mesin semua produk, seluruhnya variabel, tanpa faktor serap (nol bila jumlah jam mesin nol). Ia menambah overhead per produk (K-34).

Input: L2.E2.POOL_LISTRIK_TARIF, L2.E2.POOL_AIR_TARIF, L2.E2.POOL_PEML_MESIN_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (untuk pool 4–6: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap; di paket ini porsi variabel hanya diisi untuk listrik pabrik, air dan utilitas, dan pemeliharaan mesin, sehingga pool 1 (bersifat SEMI) pun seluruhnya tetap.
Input: L3.PRD17.POOL_VAR_L3 (mengisi L2.E2.POOL_VAR_PCT; jangan mengisi L2.E2.POOL_VAR_PCT).

**K-31 Kapasitas normal dan beban kapasitas menganggur (PSAK 202).** Faktor serap = min(1; utilisasi penentu (K-22) ÷ utilisasi kapasitas normal). Bagian tetap yang diserap ke produk = bagian tetap × faktor serap. Bagian tetap yang tidak terserap langsung dibebankan sebagai "Beban kapasitas menganggur" di beban pokok penjualan bulan itu, tidak masuk persediaan. Bila utilisasi di atas normal, overhead tetap tidak diserap lebih dari 100%. Bila jumlah basis alokasi suatu pool semua produk nol, seluruh bagian variabel dan bagian tetap terserap pool itu juga masuk beban kapasitas menganggur (tidak terjadi di paket ini).
Input: L3.PRD17.UTIL_NORMAL (mengisi L2.E2.KAP_NORMAL; jangan mengisi L2.E2.KAP_NORMAL).

**K-32 Urutan dan cara alokasi overhead.**
1. Kumpulkan sepuluh pool (K-29; untuk pool 4–6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke produk menurut porsi basis produk itu terhadap jumlah basis semua produk: jam orang per produk, jam mesin per produk (K-22), luas per produk, atau volume produksi (unit bagus, K-23).
5. Tambahkan bagian mengikuti kegiatan per produk (K-29a).

Tidak ada alokasi bertahap antarpool. Energi proses dan upah langsung tidak masuk pool.

**K-33 Upah langsung per produk.** Biaya SDM kelompok LANGSUNG (K-58) × porsi biaya bersama dibebankan ke produk dalam tiga bagian, tanpa faktor serap:
1. **Upah harian dan borongan engine, ditelusuri langsung.** Upah variabel produk = (jam orang produk di stasiun berbasis JAM × tarif jam harian + unit **keluar** produk di stasiun berbasis BORONG × tarif borongan stasiun itu) × indeks upah × (1 + skenario upah). Bila tarif borongan khusus produk di stasiun itu diisi, tarif khusus itulah yang dipakai untuk produk itu (kosong di paket ini). Stasiun berbasis BULANAN tidak menimbulkan upah variabel. Di paket ini **tidak ada** stasiun berbasis JAM (tarif jam harian tidak terpakai); stasiun berbasis BORONG adalah potong dan kantong (hanya dilewati kantong) dan uji dan kemas (dilewati semua produk). Jumlah bagian 1 semua produk adalah "upah harian dan borongan engine"; **biaya shift tambahan tidak termasuk di sini**.
2. **Biaya shift tambahan (K-22a).** Biaya shift stasiun dibagi ke produk menurut porsi jam mesin produk **di stasiun itu** (unit masuk × jam mesin per unit masuk) terhadap jam mesin stasiun itu; nol bila jam mesin stasiun nol. Di paket ini hanya molding, sehingga biaya shift terbagi ke ember dan botol; kantong tidak menanggungnya.
3. **Sisa** = biaya SDM LANGSUNG × porsi biaya bersama − (upah harian dan borongan engine + biaya shift tambahan semua stasiun). Sisa ini adalah gaji bulanan, THR, bonus, dan BPJS kelompok LANGSUNG. Sisa dibagi menurut porsi jam orang produk (semua stasiun) terhadap jumlah jam orang semua produk.

Upah langsung produk = bagian 1 + bagian 2 + bagian 3. Jumlah atas produk sama dengan biaya SDM LANGSUNG × porsi biaya bersama. Upah staf pabrik dan pekerja tidak langsung masuk pool, bukan upah langsung.
Input: L3.PRD17.BASIS_UPAH_L3 (mengisi L2.E2.BASIS_UPAH), L3.PRD17.TARIF_BORONG_L3 (mengisi L2.E2.TARIF_BORONG), L2.E2.TARIF_BORONG_PRODUK (kosong), L1.9.TARIF_JAM_HARIAN; jangan mengisi L2.E2.BASIS_UPAH dan L2.E2.TARIF_BORONG.

**K-34 Biaya produksi dan barang dalam proses.** Biaya produksi produk bulan itu = biaya bahan (K-27) + upah langsung (K-33) + energi proses (K-28) + overhead per produk (alokasi pool + bagian mengikuti kegiatan, K-32). Upah langsung, energi proses, dan overhead per produk bersama-sama disebut **biaya konversi** (dipakai untuk akun TB `BIAYA_DISERAP`, O.3). Saldo akhir barang dalam proses (Rp) = biaya produksi bulan itu × hari barang dalam proses produk ÷ hari kalender bulan itu. WIP tidak dilacak dalam unit. Biaya selesai (pindah ke barang jadi) = biaya produksi + WIP awal − WIP akhir − varians produksi produk (nol pada bulan BP, K-36).
Input: L3.PRD17.HARI_BDP (mengisi L2.E2.HARI_WIP; jangan mengisi L2.E2.HARI_WIP).
Saldo awal: L2.E2.SALDO_WIP.

**K-35 Barang jadi: rata-rata tertimbang bulanan.** Biaya per unit = (saldo barang jadi awal Rp + biaya selesai) ÷ (stok barang jadi awal unit + volume produksi); nol bila pembaginya nol. Beban pokok produk = volume jual (dikirim, semua kanal) × biaya per unit. Afkir = unit dihapus × biaya per unit, dibebankan ke "Beban pokok – afkir dan kedaluwarsa" (nol di paket ini). Saldo akhir = saldo awal + biaya selesai − beban pokok − afkir.
Saldo awal: L2.E2.SALDO_JADI.

**K-36 Varians produksi.** Pada bulan BP varians nol. Varians hanya timbul di bulan aktual sebagai selisih biaya produksi menurut GL terhadap kartu biaya, lalu dibagi ke produk menurut porsi biaya produksi.
Input: L2.E2.COGM_GL, L2.E2.COGM_KARTU, L2.E2.PAKAI_GL (kosong pada bulan BP).

**K-37 Beban pokok penjualan di laporan.** Jumlah beban pokok semua produk (K-35) + beban kapasitas menganggur (K-31) + afkir (nol) + varians (nol) + pos blok yang tidak dipakai (nol, K-17: cukai, penurunan nilai, garansi, amortisasi pengembangan, royalti, hak pengembalian, usang).

**K-38 Angka engine yang dipakai lapis umum.**
- Upah harian dan borongan kelompok LANGSUNG di lapis umum (K-52) = upah harian dan borongan engine (K-33 bagian 1) + biaya shift semua stasiun (K-22a). Penjumlahan ini terjadi di antarmuka ke lapis umum, bukan di baris engine.
- Overhead pabrik tunai = jumlah biaya pool 4–10 (bagian dasar + bagian mengikuti kegiatan) + energi proses semua produk. Angka ini masuk akrual (K-66) dan dasar pembelian non-bahan (K-81, K-92).
- Pembelian bahan (Rp) semua bahan masuk PPN masukan (K-81) dan utang usaha bahan (K-91).
- Persediaan (K-94) = saldo bahan + barang dalam proses + barang jadi.
- Engine tidak punya aset operasi lain, liabilitas operasi lain, aset tetap sendiri, beban keuangan, pendapatan investasi, PPh final, atau koreksi fiskal di paket ini: semuanya nol.

---

## F. Beban penjualan

**K-40 Pengiriman.** Volume jual (unit dikirim, semua produk, sebelum retur) per kanal × ongkos kirim per unit kanal itu. Tidak diindeks. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.KIRIM_UNIT.

**K-41 Komisi.** Pendapatan neto kanal × persen komisi kanal itu. Dibayar tunai di bulan yang sama, tanpa PPN masukan dan tanpa utang.
Input: L1.8.KOMISI_PCT.

**K-42 Promosi.** Dasar promosi × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.PROMOSI_DASAR.

**K-43 Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Pengiriman + komisi + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL + beban kerugian piutang (K-90) + beban penjualan khusus engine per kanal (K-13; kosong di paket ini). Tidak ada biaya tarik dan musnah retur. Beban penjualan khusus engine, bila diisi, kena PPN masukan dan masuk utang lain-lain.

---

## G. Beban umum dan administrasi

**K-45† Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi: sewa kantor jangka pendek, listrik dan air kantor, telepon dan internet, ATK, perjalanan, jasa profesional, perizinan, asuransi non-pabrik, TI, pemeliharaan kantor dan kendaraan, representasi, sumbangan, administrasi bank, dan lain-lain. Semuanya kena PPN masukan, masuk akrual, dan masuk utang lain-lain (K-92).
- Biaya SDM kelompok UMUM.
- Penyusutan aset tetap dan aset hak guna bertujuan UMUM.
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-65).
- Alokasi biaya bersama dari entitas lain = biaya bersama × porsi entitas. Alokasi ini dibayar tunai di bulan yang sama dan tidak kena PPN.

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PERJALANAN_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.TI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.BANK_DASAR, L1.10.LAIN_UMUM_DASAR (semuanya per departemen), L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

---

## H. Sumber daya manusia

**K-50 Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG, TIDAK_LANGSUNG, STAF_PABRIK, JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di PRD-17). Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = (jam orang di stasiun berbasis JAM × tarif jam harian + unit keluar stasiun berbasis BORONG × tarif borongan stasiun itu, atau tarif khusus produk bila diisi) × indeks upah × (1 + skenario upah), **ditambah biaya shift tambahan semua stasiun (K-22a)**. Bagian sebelum "ditambah" adalah upah harian dan borongan engine (K-33 butir 1, pos rinci tanpa biaya shift); biaya shift baru ditambahkan di sini, di lapis umum (K-38). Jam orang dan unit keluar dijumlah atas semua produk (K-22, K-21a). Di paket ini tidak ada stasiun berbasis JAM. Stasiun berbasis BULANAN tidak menimbulkan upah harian; pekerjanya dibayar lewat gaji bulanan kelompok LANGSUNG. Pembebanan ke produk di K-33.
Input: L2.E2.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN, L2.E2.TARIF_BORONG, L2.E2.TARIF_BORONG_PRODUK (ketiga baris engine diisi lapis khusus atau kosong, lihat K-33).

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok. Pada bulan pembayaran THR (nomor bulan kalender 1–12), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54 Bonus.** Sama dengan THR, memakai faktor bonus dan bulan bonus.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55 BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas. Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur. Iuran bagian karyawan dan potongan PPh 21 tidak dimodelkan terpisah. Iuran atas pekerja harian dan borongan tidak dihitung (lingkup model).
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan borongan bulan itu, termasuk biaya shift tambahan, hanya LANGSUNG) × hari gaji belum dibayar ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum (tidak dialokasi ke pabrik) dan bersifat nonkas. Pembayaran pesangon mengurangi liabilitas dan kas. Pengukuran kembali (positif = liabilitas naik) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian/borongan (K-52, termasuk biaya shift tambahan, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
- LANGSUNG ke biaya produk (K-33);
- TIDAK_LANGSUNG ke pool 1;
- STAF_PABRIK ke pool 2;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60 Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil dari register aset (saldo per 31 Des 2026). Nilai ini sama dengan saldo pembuka neraca untuk aset itu.
Input: L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61 Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62 Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis. Aset dalam penyelesaian tidak disusutkan. Penyusutan per tujuan:
- PABRIK ke pool penyusutan pabrik (lalu ke persediaan, beban pokok, atau kapasitas menganggur);
- JUAL ke beban penjualan;
- UMUM ke beban umum.

Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63 Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Nilai kini dihitung dari pembayaran sewa yang diisi; di paket ini pembayaran sama setiap bulan sejak bulan mulai, dan sebelum bulan mulai tidak ada pembayaran.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka. Aset hak guna awal sama besar.
- Pada bulan mulai: aset hak guna dan liabilitas bertambah sebesar nilai itu, pembayaran pertama langsung mengurangi liabilitas, dan bunga bulan itu nol.
- Bulan berikutnya: bunga = saldo liabilitas akhir bulan lalu × tarif ÷ 12; liabilitas akhir = awal + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa, dengan tujuan yang sama seperti K-62. Sewa gudang barang jadi bertujuan PABRIK, jadi penyusutannya masuk pool 3 (K-29).
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka biaya dibayar di muka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ masa manfaat yang diisi, atau ÷ sisa masa saldo awal bila sisa masa itu diisi (kosong di paket ini); cicilan berhenti saat saldo pembuka habis. Cicilan saldo pembuka dan cicilan pembayaran baru dijumlahkan.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead pabrik tunai (K-38: pool 4–10, bagian dasar dan bagian mengikuti kegiatan, + energi proses)) bulan itu × hari akrual ÷ hari kalender. Akrual tanpa PPN. Lihat juga K-92: hari akrual dan hari utang lain-lain adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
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

**K-80† PPN keluaran.** Terutang pada bulan penjualan. Dasar = jumlah atas kanal dari (pendapatan neto kanal, semua produk, setelah potongan, klaim, retur) × porsi kena PPN kanal itu, ditambah penjualan afal (K-15, seluruhnya kena PPN). PPN keluaran = dasar × tarif PPN.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bahan (K-26) + dasar pembelian non-bahan + belanja modal. Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead pabrik tunai (K-38: pool 4–10, bagian dasar dan bagian mengikuti kegiatan) + energi proses + pengiriman + promosi + listing + beban penjualan khusus engine (kosong). PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan. Satu porsi berlaku untuk semua jenis pembelian.

Tidak masuk dasar PPN masukan: gaji, upah, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96).

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Jadi beban bulanan bisa negatif bila laba kumulatif turun. Koreksi fiskal positif menambah penghasilan kena pajak. Rugi fiskal awal adalah angka tetap untuk setahun.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96); tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86 PPh final.** Tidak ada penghasilan final di PRD-17 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = pendapatan neto kanal bulan itu × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Pendapatan neto kanal adalah jumlah semua produk. Piutang termasuk PPN; penjualan afal tidak menimbulkan piutang. Cadangan kerugian kanal = saldo piutang kanal × persen cadangan. Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (disajikan di beban penjualan). Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91 Utang usaha bahan.** Saldo = pembelian bahan bulan itu × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92 Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.

**K-93 Uang muka.** Uang muka pelanggan (per kanal) dan uang muka pemasok diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Uang muka pelanggan tidak dikenai PPN dalam model.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94 Persediaan di neraca.** Persediaan = saldo bahan + barang dalam proses + barang jadi (semua produk), dikurangi cadangan penurunan nilai (nol).

**K-95† Aset modal kerja.** (Piutang dana talangan tidak dipakai di PRD-17; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (nol, K-17) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol). **PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96).

**K-96† Liabilitas modal kerja.** Utang usaha bahan + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain engine (nol, K-17). Saldo PPN atau PPh yang lebih bayar masuk sebagai angka negatif dan mengurangi pos ini.

---

## N. Laporan

**K-100 Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-16)
- − Beban pokok penjualan (K-37)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset, input lain-lain, dikurangi beban provisi
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman + bunga sewa − pendapatan bunga − laba selisih kurs
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101 Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap + penyusutan aset hak guna + amortisasi aset lain engine (nol), yaitu **seluruh** penyusutan yang terjadi bulan itu, termasuk bagian yang masih melekat di persediaan. EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap + aset dalam penyelesaian + aset hak guna + saldo pajak tangguhan neto (**bertanda**, K-85; saldo negatif mengurangi jumlah aset) + kas dibatasi lain dan nilai wajar derivatif (nol, K-68).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset
  - − kenaikan aset modal kerja (K-95, termasuk persediaan, piutang neto, dan biaya dibayar di muka)
  - \+ kenaikan liabilitas modal kerja (K-96, termasuk perubahan saldo PPN dan utang PPh bertanda)
  - \+ penyesuaian pengukuran kembali imbalan kerja (pos nonkas yang ikut mengubah liabilitas imbalan kerja)
  - − laba selisih kurs nonkas
  - − perubahan nilai wajar derivatif di laba rugi + kas derivatif

  Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal), dan pembayaran biaya dibayar di muka berada di operasi.
- **Investasi** = hasil pelepasan aset tetap − belanja modal (tanpa PPN).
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

## O. Pos memo, pos rinci, dan isi akun TB

### O.1 Pos engine dan lapis khusus PRD-17 yang tidak memengaruhi laporan
Pos berikut adalah memo, analisis, atau cek, dan tidak masuk KUNCI kecuali yang tercantum di `POS-RINCI.csv`:
- di engine: kapasitas per bulan (dengan dan tanpa shift tambahan), cek kapasitas unit, mesin, dan jam orang, kebutuhan operator per stasiun, stasiun penentu, unit terjual per produk, harga bersih per unit, laba kotor dan margin per unit, bagian variabel beban pokok dan overhead variabel per produk, cek alokasi habis, cek upah langsung habis terbagi, cek mutasi bahan dan barang jadi (saldo Rp = unit × harga rata-rata), dan cek pemakaian lawan buku besar;
- di lapis khusus: utilisasi per stasiun dan utilisasi molding, selisih pemakaian bahan dalam rupiah, analisis per pcs (harga bersih, beban pokok, bahan, upah, energi, overhead, barang dalam proses, margin, penyusutan pabrik per unit menurut jam mesin, biaya tunai per unit), biaya kapasitas menganggur dan persediaan total (jumlah ulang), harga bersih per kg setara, volume jual dalam kg, bahan per kg hasil baik, tinta, perekat, dan masterbatch per kg, overhead per jam mesin, biaya roll film per kg, berat film dari ketebalan × densitas resin × luas film dan cek berat BOM kantong lawan berat itu, nilai perolehan cetakan per produk menurut model (porsi cetakan × harga perolehan aset bertanda cetakan) dan penyusutan cetakan per pcs (nilai itu ÷ (umur shot × cavity aktif)). Untuk kantong cavity aktif kosong, sehingga penyusutan cetakan per pcs kantong nol (pembagi nol dijaga). Semua memo ini tidak mengalir ke laporan;
- lapis umum: analisis kontribusi (biaya variabel, biaya tetap, rasio kontribusi, titik impas, DOL, margin keamanan) dan cek jumlah orang (jumlah orang LANGSUNG + pekerja harian lawan kebutuhan operator).

Input yang hanya menggerakkan memo di atas: L3.PRD17.TEBAL_FILM, L3.PRD17.DENSITAS_RESIN, L3.PRD17.LUAS_FILM_PCS, L3.PRD17.UMUR_SHOT, L3.PRD17.PORSI_CETAKAN, L3.PRD17.KELAS_CETAKAN (atribut aset; hanya `cetakan dan silinder cetak` bertanda CETAKAN). Berat per pcs (L3.PRD17.GRAM_PCS) dipakai resep dan harga (K-24, K-10a) dan juga memo per kg.

Pembanding aktual (surat jalan, diterima, pemakaian bahan, berat aktual per pcs, nilai perolehan dan penyusutan cetakan menurut register, mutasi barang jadi menurut GL, input, hasil baik, dan reject fisik, penjualan bruto menurut GL, overhead menurut kelompok akun GL, kWh meter dan kWh tagihan) kosong pada bulan BP, dan cek yang merujuknya tidak dinilai. Nilai perolehan cetakan per produk adalah cermin register aset (sudah termasuk di aset tetap lapis umum) dan tidak punya saldo pembuka terpisah.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L3.PRD17.SJ_AKTUAL, L3.PRD17.TERIMA_AKTUAL, L3.PRD17.PAKAI_AKTUAL, L3.PRD17.GRAM_AKTUAL, L3.PRD17.NILAI_CETAKAN, L3.PRD17.PENY_CETAKAN_REGISTER, L3.PRD17.GL_MUTASI_JADI, L3.PRD17.INPUT_FISIK, L3.PRD17.BAIK_FISIK, L3.PRD17.REJECT_FISIK, L3.PRD17.PDPT_GL, L3.PRD17.KELOMPOK_GL, L3.PRD17.KWH_METER, L3.PRD17.KWH_TAGIHAN, L2.E2.GARANSI_PAKAI_GL.

### O.2 Definisi pos rinci (`POS-RINCI.csv`)
Satu kalimat per pos: apa yang termasuk dan apa yang tidak. Semua pos per bulan; pos Rp dalam rupiah penuh.

| Pos | Isi |
|---|---|
| L2.E2.INPUT_STASIUN | Unit masuk produk × stasiun menurut K-21a, termasuk unit yang nanti di-reject di stasiun itu dan sesudahnya; nol di stasiun yang tidak dilewati. |
| L2.E2.OUTPUT_STASIUN | Unit masuk × (1 − reject stasiun itu); tidak dikurangi reject stasiun hilir; nol di stasiun yang tidak dilewati. |
| L2.E2.INPUT_UNIT | Input produksi produk (K-21a) = unit masuk stasiun pertama dalam daftar; termasuk semua unit reject, tidak dikurangi regrind. |
| L2.E2.VOL_PROD | Volume produksi unit bagus (K-23); tidak termasuk reject. |
| L2.E2.STOK_JADI_UNIT | Stok barang jadi akhir bulan dalam pcs (K-23); bukan target stok, melainkan hasil mutasi. |
| L3.PRD17.HENTI_TOTAL | Persen henti stasiun = henti lain + bagian setup (K-20), sebagai pecahan; tidak termasuk jam shift tambahan. |
| L2.E2.JAM_TERSEDIA | Jam mesin tersedia shift dasar per stasiun (K-20); **tidak** termasuk jam shift tambahan. |
| L2.E2.JAM_MESIN | Jam mesin dibutuhkan per stasiun = Σ produk unit masuk × jam mesin per unit masuk (K-22). |
| L2.E2.JAM_MESIN_P | Jam mesin per produk dijumlah atas semua stasiun (K-22); basis pool 3–6 dan 10 serta bagian mengikuti kegiatan. |
| L2.E2.JAM_ORANG_P | Jam orang per produk dijumlah atas semua stasiun (K-22), termasuk stasiun berbasis BULANAN dan BORONG; basis pool 1, 2, 8 dan sisa upah langsung. |
| L2.E2.UTIL_PENENTU | Utilisasi tertinggi di antara stasiun terhadap jam tersedia shift dasar (pecahan, boleh > 1); tidak memakai jam shift tambahan. |
| L2.E2.FAKTOR_SERAP | min(1; utilisasi penentu ÷ utilisasi normal) (K-31). |
| L2.E2.SHIFT_AKTIF | Jumlah shift tambahan dibuka per stasiun, bilangan bulat setelah pembulatan ke atas dan batas cadangan (K-22a). |
| L2.E2.BIAYA_SHIFT | Biaya shift tambahan per stasiun setelah indeks upah dan skenario upah (K-22a). |
| L2.E2.SHIFT_PRODUK | Bagian biaya shift tambahan semua stasiun yang dibebankan ke produk menurut jam mesin produk di stasiun itu (K-33 butir 2); tidak termasuk upah borongan. |
| L3.PRD17.HARGA_JUAL_RESIN | Harga daftar per pcs sebelum skenario harga (K-10a): premi konversi + porsi diteruskan × harga resin × resep resin; tanpa bahan selain resin. |
| L2.E2.PDPT_KOTOR | Volume jual × harga setelah skenario per produk × kanal (K-10); sebelum potongan, klaim, dan retur; tanpa afal. |
| L2.E2.PDPT_NETO | Kotor − potongan − klaim − retur per produk × kanal (K-14); tanpa penjualan afal dan tanpa PPN. |
| L2.E2.PDPT_GRADE2 | Penjualan afal per produk (K-15) = unit reject total × porsi afal terjual × harga bersih afal; tidak termasuk pendapatan neto produk. |
| L3.PRD17.RESEP_CAMPURAN | Resep resin dan masterbatch dalam kg per pcs (K-24) = gram per pcs × porsi ÷ 1.000; nol untuk bahan bukan CAMPURAN; sebelum regrind dan selisih pemakaian. |
| L3.PRD17.HARGA_LANDED | Harga landed per satuan diterima (K-26) sebelum skenario bahan dan tanpa unsur USD. |
| L2.E2.PAKAI | Pemakaian rencana produk × bahan dalam satuan bahan (K-25), termasuk selisih pemakaian dan sudah dikurangi regrind untuk bahan MASUK. |
| L2.E2.PAKAI_M | Pemakaian per bahan = Σ produk pemakaian rencana. |
| L2.E2.BELI_RP | Pembelian bahan dalam Rp tanpa PPN (K-26) = pembelian satuan × harga bahan. |
| L2.E2.HARGA_RATA | Harga rata-rata tertimbang bulanan per satuan bahan (K-27). |
| L2.E2.SALDO_BAHAN | Saldo persediaan bahan akhir dalam Rp (K-27). |
| L2.E2.UPAH_VARIABEL | Upah harian dan borongan **engine** (K-33 butir 1) setelah indeks upah dan skenario; **tidak** termasuk biaya shift tambahan (yang baru ditambahkan di lapis umum, K-38) dan tidak termasuk gaji bulanan. |
| L2.E2.UPAH_VAR_PRODUK | Bagian upah harian dan borongan engine per produk (K-33 butir 1); tanpa biaya shift dan tanpa sisa upah. |
| L2.E2.UPAH_PRODUK | Upah langsung per produk = butir 1 + butir 2 (biaya shift) + butir 3 (sisa) K-33. |
| L2.E2.ENERGI | Energi proses per produk (K-28), dijumlah atas stasiun dan jenis energi; tidak termasuk pool listrik pabrik. |
| L2.E2.POOL_LISTRIK_GERAK | Bagian listrik pabrik yang mengikuti kegiatan (K-29a) = tarif × jumlah jam mesin semua produk × indeks inflasi × skenario energi; tanpa bagian dasar. |
| L2.E2.POOL_NILAI | Nilai sepuluh pool sebagai dasar pemisahan variabel/tetap (K-29, K-32 langkah 1); pool 4–6 **hanya bagian dasar**, tanpa bagian mengikuti kegiatan. |
| L2.E2.IDLE | Beban kapasitas menganggur (K-31): bagian tetap tidak terserap ditambah pool tanpa basis (nol di paket ini). |
| L2.E2.OVH_GERAK | Bagian mengikuti kegiatan pool 4–6 yang dibebankan ke produk menurut porsi jam mesin (K-29a). |
| L2.E2.OVH_PRODUK | Overhead per produk = alokasi sepuluh pool (variabel + tetap terserap) + bagian mengikuti kegiatan (K-32); tanpa energi proses, upah, dan beban menganggur. |
| L2.E2.BIAYA_PROD | Biaya produksi bulan itu per produk = bahan + upah langsung + energi + overhead (K-34); sebelum mutasi WIP. |
| L2.E2.SALDO_WIP | Saldo akhir barang dalam proses per produk dalam Rp (K-34). |
| L2.E2.HPP_UNIT | Biaya rata-rata per pcs barang jadi bulan itu (K-35). |
| L2.E2.HPP | Beban pokok per produk = volume jual × biaya per unit (K-35); tanpa beban menganggur. |
| L2.E2.SALDO_JADI | Saldo akhir barang jadi per produk dalam Rp (K-35). |

### O.3 Isi akun TB (`AKUN-TB.csv`)
Tanda: debit positif, kredit negatif. Akun laba rugi tidak punya saldo pembuka, sehingga saldo akun laba rugi bulan t = **jumlah sejak Januari sampai bulan t** (kumulatif, belum ditutup). Akun beban dan akun pengurang pendapatan (potongan, klaim, retur) positif; akun pendapatan dan akun pengurang beban negatif.

Biaya pabrik dicatat penuh **menurut sifatnya** di akun gaji, upah, BPJS, penyusutan, overhead, dan energi. Bagian yang bulan itu dibebankan ke produk dikeluarkan lagi dari beban lewat akun pengurang `BIAYA_DISERAP`, karena menjadi persediaan; ia baru menjadi beban lewat HPP saat barangnya terjual. Jadi biaya konversi **tidak** tercatat dua kali. Yang masih tercatat ulang hanya beban kapasitas menganggur: biayanya sudah ada di akun menurut sifat dan muncul sekali lagi di IDLE, akun reklasifikasi yang belum punya akun lawan.

Akun laba rugi yang terisi di masukan ini (semua engine E2 = satu-satunya engine; tidak ada eliminasi):

| Akun | Isi bulanan yang dijumlah sejak Januari |
|---|---|
| PENJUALAN | − pendapatan kotor semua produk dan kanal (K-10). |
| POTONGAN | + potongan dagang (K-11). |
| KLAIM | + klaim pelanggan (K-12). |
| RETUR | + retur penjualan (K-13). |
| PDPT_SAMPINGAN | − penjualan afal semua produk (K-15). |
| HPP | + beban pokok semua produk (K-35), tanpa beban menganggur. |
| IDLE | + beban kapasitas menganggur (K-31). |
| BIAYA_DISERAP | − (pengurang beban, saldo kredit) biaya konversi pabrik yang bulan itu dibebankan ke produk dan masuk barang dalam proses, dijumlah atas semua produk = upah langsung per produk (K-33, seluruhnya, termasuk biaya shift tambahan) + energi proses (K-28) + overhead per produk (K-32: alokasi pool variabel dan tetap terserap + bagian mengikuti kegiatan K-29a). **Tidak** termasuk biaya bahan, beban kapasitas menganggur, dan perubahan barang dalam proses. Menurut **produksi** bulan itu, bukan penjualan. |
| ENERGI | + energi proses semua produk (K-28), seluruhnya, termasuk bagian yang masih di persediaan. |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | + biaya pool 4, 5, 6 masing-masing = bagian dasar + bagian mengikuti kegiatan (K-29, K-29a). |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | + biaya pool 7, 8, 9, 10 (dasar × indeks inflasi). |
| GAJI_POKOK | + gaji bulanan (gaji pokok, tunjangan, lembur) lima kelompok (K-51). |
| UPAH_HARIAN | + upah harian dan borongan kelompok LANGSUNG di lapis umum (K-52) = upah harian dan borongan engine + biaya shift tambahan. |
| THR, BONUS | + beban THR dan bonus lima kelompok (K-53, K-54). |
| BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | + iuran BPJS bagian perusahaan per program, lima kelompok (K-55). |
| IMBALAN | + beban imbalan kerja (K-57). |
| KIRIM, KOMISI, PROMOSI, LISTING | + beban pengiriman, komisi, promosi, listing (K-40 sampai K-43). |
| CKPN_BEBAN | + beban kerugian piutang (K-90); negatif bila cadangan turun. |
| GA_SEWA_KANTOR, GA_ATK, GA_PROFESIONAL | + beban umum tunai pos itu (K-45); pos beban umum lain nol. |
| PENY | + penyusutan semua aset tetap, semua tujuan (K-62), termasuk aset pabrik yang masuk pool 3. |
| PENY_ROU | + penyusutan aset hak guna (K-64). |
| AMORT_PREPAID | + amortisasi biaya dibayar di muka (K-65). |
| BUNGA_BANK, BUNGA_SEWA | + bunga pinjaman (berjangka dan revolver) dan bunga sewa (K-70, K-71, K-64). |
| PDPT_BUNGA | − pendapatan bunga (K-100). |
| LAIN_LAIN | − input pendapatan lain-lain (positif = pendapatan) (K-100). |
| LABA_JUAL_ASET | − laba pelepasan aset (K-63); positif bila rugi. |
| PAJAK_KINI | + beban pajak kini (K-83). |

Akun laba rugi lain (PROVISI_BEBAN, PAJAK_TANGGUHAN, PPH_FINAL, SELISIH_KURS, DERIVATIF_LR, JASA_MANAJEMEN, JUAL_KHUSUS, VARIANS, AFKIR, BEBAN_NRV, KAPITALISASI_BIAYA, semua K18_, K20_, dan K3_ beban, serta GA_ selain tiga di atas) bernilai nol. KAPITALISASI_BIAYA nol: gaji pabrik yang dikapitalisasi menjadi aset pengembangan; porsi kapitalisasi kosong (K-17). Biaya konversi yang masuk persediaan bukan di akun ini, melainkan di BIAYA_DISERAP.

Akun neraca: saldo akhir bulan (bukan kumulatif arus), dengan tanda alami: KAS, PIUTANG (piutang bruto termasuk PPN), CKPN (− cadangan), PREPAID, PERS_BAHAN, PERS_WIP, PERS_JADI, ASET_TETAP (harga perolehan semua aset), AKUM (− akumulasi penyusutan), ADP, ROU (nilai aset hak guna setelah penyusutan), UTANG_USAHA, UTANG_LAIN, AKRUAL, UTANG_THR, UTANG_GAJI, UTANG_BPJS, UTANG_BONUS, LIAB_IMBALAN, UTANG_BANK (berjangka + revolver), LIAB_SEWA, MODAL, SALDO_LABA (termasuk laba berjalan) masing-masing = saldo pos itu di K-60 sampai K-96 (liabilitas dan ekuitas negatif). Pajak disajikan **bruto**: PPN_MASUK = + PPN masukan kumulatif sejak Januari; UTANG_PPN = − (saldo PPN bertanda K-82 + PPN masukan kumulatif); PPH25 = + angsuran PPh 25 kumulatif sejak Januari; UTANG_PPH = − (utang PPh bertanda K-84 + PPh 25 kumulatif).

**Hubungan kontrol TB**, berlaku setiap akhir bulan:
- Jumlah semua akun neraca = nol (SALDO_LABA sudah memuat laba berjalan).
- Jumlah semua akun laba rugi = −(laba bersih kumulatif sejak Januari) + saldo akun IDLE. Tanpa akun IDLE, jumlahnya tepat minus laba bersih kumulatif. IDLE satu-satunya akun reklasifikasi yang terisi di paket ini.
- Besar BIAYA_DISERAP (tanpa tanda) = biaya SDM kelompok LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK (K-58) + penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64) + ketujuh akun OVH_ + ENERGI − IDLE, semuanya kumulatif.
- HPP = biaya bahan yang dipakai (K-27) + besar BIAYA_DISERAP − kenaikan saldo barang dalam proses dan barang jadi sejak saldo pembuka, semuanya kumulatif. Karena itu BIAYA_DISERAP tidak sama dengan bagian konversi di beban pokok; selisihnya adalah perubahan persediaan.

---

## P. Anggota dimensi, isian teks, dan pembagi

**(a) Dimensi, anggota, dan atribut yang dipakai masukan.** Daftar resmi ada di `masukan/anggota.csv`; urutan baris di sana adalah urutan anggota.

Lingkup `E2` (daftar ini mengisi L2.E2.PRODUK, L2.E2.KANAL, L2.E2.STASIUN, L2.E2.BAHAN, L2.E2.JENIS_ENERGI, L2.E2.POOL dan menggantikan daftar di L3.PRD17.PRODUK, L3.PRD17.KANAL, L3.PRD17.STASIUN, L3.PRD17.BAHAN, L3.PRD17.JENIS_ENERGI):
- produk `p` (satuan pcs): `ember dan tutup` (cetak injeksi), `botol dan jeriken` (cetak tiup), `kantong film cetak` (ekstrusi, cetak dan laminasi, potong);
- kanal `c`: `distributor dan grosir`, `pabrik pengguna kemasan`, `ritel modern`. Kanal `daring` dari catatan registry **tidak** dipakai (tidak ada di `anggota.csv`). Kanal dipakai bersama lapis umum (piutang, cadangan, porsi kena PPN, komisi, pengiriman, listing); ketiganya berporsi kena PPN 1;
- stasiun `s`, **berurutan dari hulu** (urutan ini menentukan faktor hilir dan input produksi, K-21a): `pencampuran`, `molding`, `ekstrusi film`, `cetak dan laminasi`, `potong dan kantong`, `uji dan kemas`. Dua atribut: golongan stasiun `L3.PRD17.GRUP_STASIUN` (K-22) = `SIKLUS` untuk molding, `LAIN` untuk lima stasiun lain; basis upah `L3.PRD17.BASIS_UPAH_L3` (K-33) = `BULANAN` untuk pencampuran, molding, ekstrusi film, dan cetak dan laminasi; `BORONG` untuk potong dan kantong serta uji dan kemas. Nilai yang sama juga ditulis di `isian.csv`. Nama `molding` dirujuk langsung oleh rumus lapis khusus dan wajib persis;
- bahan `m`: `resin`, `masterbatch`, `tinta cetak`, `film laminasi`, `perekat`. Atribut `L3.PRD17.KELOMPOK_BAHAN` = `CAMPURAN` untuk resin dan masterbatch, `PENOLONG` untuk tinta cetak dan perekat, `LAMINASI` untuk film laminasi (hanya CAMPURAN yang berarti bagi hitungan, K-24). Nama `resin`, `masterbatch`, `tinta cetak`, `film laminasi`, dan `perekat` dirujuk langsung oleh rumus lapis khusus dan wajib persis. Satuan: resin, masterbatch, tinta, perekat dalam kg; film laminasi dalam m²;
- energi `j`: `listrik`, `gas`;
- pool `g`, **berurutan** seperti tabel K-29: `SDM tidak langsung`, `staf pabrik`, `penyusutan pabrik`, `listrik pabrik`, `air dan utilitas`, `pemeliharaan mesin`, `pemeliharaan bangunan`, `rumah tangga pabrik`, `mutu dan sanitasi`, `asuransi pabrik`. Porsi variabel pool (K-30) diisi menurut nama ini.

Lingkup `L1`:
- kelompok SDM `k`: `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` (wajib persis);
- tujuan `u`: `PABRIK`, `JUAL`, `UMUM` (wajib persis);
- departemen `d`: `keuangan dan umum`;
- aset `a` dengan atribut tujuan (`L1.11.TUJUAN`): `mesin injeksi dan tiup` (PABRIK), `cetakan dan silinder cetak` (PABRIK; juga bertanda `L3.PRD17.KELAS_CETAKAN` = CETAKAN, hanya untuk memo O.1), `mesin ekstrusi baru` (PABRIK; aset baru, siap pakai Februari), `kendaraan distribusi` (JUAL; dilepas Maret), `peralatan kantor` (UMUM);
- sewa `l`: `gudang barang jadi`, tujuan PABRIK (`L1.12.TUJUAN_SEWA`), mulai Februari;
- fasilitas `f` dengan atribut jenis (`L1.12.JENIS`): `kredit investasi` (BERJANGKA), `rekening koran` (REVOLVER).

Isian teks di `isian.csv` (bukan angka): status bulan `BP` (L1.1.STATUS); penanda rute `YA` (L2.E2.TIDAK_LEWAT, tujuh sel produk × stasiun, K-21); basis pakai `MASUK` dan `PROSES` (L2.E2.BASIS_PAKAI, K-25); titik pakai `YA` (L2.E2.STASIUN_PROSES, hanya `cetak dan laminasi`); golongan stasiun, basis upah, dan kelompok bahan seperti di atas.

**(b) Pembagi yang bisa nol dan perlakuannya.** Pada masukan ini satu-satunya pembagi yang bernilai nol adalah **cavity aktif kantong** (kosong): jam mesin per pcs kantong di molding nol (K-22; kantong memang tidak lewat molding), dan penyusutan cetakan per pcs kantong (memo O.1) nol. Pembagi lain tidak nol. Perlakuan bila nol:
- cavity aktif (K-22): jam mesin molding produk itu nol; umur shot × cavity aktif (memo O.1): penyusutan cetakan per pcs nol;
- 1 − susut terima (K-26): harga landed nol;
- jam kerja kotor stasiun (K-20): bagian setup dari persen henti nol;
- jam tersedia shift dasar (K-22): utilisasi nol; jam satu shift (K-22a): tidak ada shift dibuka;
- stok satuan awal + pembelian bahan (K-27): harga rata-rata nol;
- stok barang jadi awal + produksi (K-35): biaya per unit nol;
- jumlah basis pool semua produk (K-31, K-32): pool itu tidak dialokasi dan seluruh bagian variabel dan tetap terserapnya masuk beban kapasitas menganggur;
- jumlah jam mesin semua produk (K-29a): bagian mengikuti kegiatan tidak dialokasi ke produk; jam mesin stasiun (K-33 butir 2): biaya shift stasiun itu tidak dialokasi;
- **tanpa penjaga** (mesin memberi galat, bukan nol): utilisasi kapasitas normal (K-31), jumlah jam orang semua produk (K-33 butir 3), dan hasil kali (1 − reject) di stasiun yang dilewati (K-21a; reject 100%). Ketiganya tidak nol di masukan ini.
