# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-26 (percetakan offset: kemasan karton lipat, label dan stiker, cetak komersial dan buku)

Paket: lapis 1 umum, engine E2 (manufaktur berbasis resep dan stasiun: rute produk, reject per stasiun, shift tambahan, pool overhead dengan tarif kegiatan), lapis khusus PRD-26 (up per lembar plano, plate per job, tinta per lembar, waste make-ready dan jalan, cetak ulang, jam make-ready, harga job dengan revisi ditagih, setup).
Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ditetapkan; dokumen ini menjelaskan cara menghitung dari masukan itu.

Dokumen ini menjelaskan cara templat **dimaksudkan** menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03; kebijakan yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, dan untuk yang bertanda itu jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus engine E2 dan PRD-26. "Unit" berarti pcs hasil cetak (pcs setara untuk unit yang masih di proses); "jam" berarti jam mesin atau jam orang menurut konteks.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan, satuan produk adalah pcs hasil cetak; bahan memakai satuannya sendiri (lembar plano, lembar plate, kg tinta, m² film, satuan lem dan karton kemas, jasa per pcs). Unit produk, unit bahan, dan jam boleh pecahan. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga job, tarif revisi, harga bahan, harga afal, dan tarif jasa adalah harga **tanpa PPN**.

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
- Tidak diindeks (nilai nominal bulan itu): harga job dan tarif revisi (K-10a), harga bahan (K-26), harga bersih afal (K-15), ongkos kirim per unit, listing, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume jual (SKEN_VOL); harga jual daftar (SKEN_HARGA); harga bahan (SKEN_BAHAN), yang **tidak** mengubah harga job; harga energi proses dan pool listrik pabrik, baik bagian dasar maupun bagian mengikuti kegiatan (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, tarif borongan, dan biaya per shift tambahan (SKEN_UPAH).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09 Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD dikonversi dengan kurs bulan itu. Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada skenario dasar seluruhnya kosong.
Input: L1.1.KURS, L2.E2.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

## B. Penjualan dan pendapatan

**K-10 Pengakuan pendapatan.** Pendapatan diakui pada bulan job dikirim ke pelanggan (kendali beralih saat penyerahan hasil cetak). Tidak ada pendapatan diterima di muka, konsinyasi, atau kontrak menurut progres. Volume jual per produk × kanal (pcs) = input volume × (1 + skenario volume). Pendapatan kotor = volume jual × harga daftar setelah skenario (K-10a).
Input: L2.E2.VOL_JUAL.

**K-10a Harga job per pcs termasuk revisi ditagih.** Harga daftar per produk **tidak diisi langsung** di engine. Harga daftar produk = harga job per pcs + (revisi desain yang **ditagih** per job × tarif per revisi ÷ pcs rata-rata per job). Bila pcs per job kosong atau nol, bagian revisi bernilai nol.
- Yang dipakai hanya revisi yang **ditagih**. Jumlah revisi yang terjadi (L3.PRD26.REVISI_KALI) tidak menambah harga, tidak menambah biaya, dan tidak masuk laporan mana pun; ia hanya dipakai cek memo (bagian O). Revisi yang tidak ditagih ditanggung percetakan tanpa biaya tersendiri di model.
- Harga daftar yang sama berlaku di keempat kanal; perbedaan antarkanal hanya lewat potongan, klaim, dan retur.
- Harga job, tarif revisi, dan pcs per job tidak diindeks inflasi dan sama di ketiga bulan. Harga setelah skenario = harga daftar × (1 + skenario harga).

Input: L3.PRD26.HARGA_PCS, L3.PRD26.REVISI_DITAGIH, L3.PRD26.TARIF_REVISI, L3.PRD26.PCS_PER_JOB (hasilnya mengisi L2.E2.HARGA untuk semua kanal; jangan mengisi L2.E2.HARGA). Pcs per job juga dipakai untuk plate (K-24) dan jam make-ready (K-22).

**K-11 Potongan dagang.** Persen dari pendapatan kotor, sama untuk semua produk di satu kanal, dipotong di faktur. Mengurangi pendapatan dan dasar PPN.
Input: L3.PRD26.DISKON_KANAL (mengisi L2.E2.DISKON_PCT untuk semua produk; jangan mengisi L2.E2.DISKON_PCT).

**K-12 Klaim pelanggan.** Persen dari pendapatan kotor, per produk × kanal, diisi langsung di engine (pasangan yang tidak diisi nol). Mengurangi pendapatan dan dasar PPN pada bulan penjualan.
Input: L2.E2.KLAIM_PCT.

**K-13 Retur penjualan.** Retur = persen retur produk × kanal × (pendapatan kotor − potongan dagang), diakui pada bulan penjualan, mengurangi pendapatan dan dasar PPN bulan itu. Retur dihitung **sesudah** potongan tetapi **tanpa** mengurangkan klaim. Barang retur **tidak** kembali ke persediaan; beban pokok tetap dihitung dari volume yang dikirim. Tidak ada biaya tarik atau musnah retur di paket ini (beban penjualan khusus engine kosong).
Input: L3.PRD26.RETUR_KANAL (mengisi L2.E2.RETUR_PCT; jangan mengisi L2.E2.RETUR_PCT), L2.E2.BEBAN_JUAL_LAIN (kosong).

**K-14 Pendapatan neto.** Per produk × kanal = kotor − potongan − klaim − retur. Inilah dasar piutang (K-90), PPN keluaran (K-80), dan komisi (K-41).

**K-15 Penjualan afal (sisa kertas dan hasil cetak rusak).** Unit rusak total produk bulan itu = input produksi (K-21a) − volume produksi (K-23), dalam pcs setara; ini jumlah semua waste dan reject di kelima stasiun (make-ready, jalan, potong, finishing, cetak ulang). Sebagian (porsi afal terjual) dijual dengan harga bersih afal per pcs setara:
penjualan afal produk = unit rusak total × porsi afal terjual × harga bersih afal.
Dasarnya volume **produksi** (unit bagus), bukan volume jual. Hasilnya diakui sebagai pendapatan "produk sampingan" pada bulan yang sama, dianggap tunai (tanpa piutang), dan dikenai PPN keluaran penuh pada tarif umum. Biaya waste tidak dipisah: seluruh biaya produksi dibebankan ke unit bagus (K-35). Harga afal tidak diindeks dan tidak terkena skenario harga.
Input: L3.PRD26.AFAL_JUAL_PCT (mengisi L2.E2.GRADE2_PCT), L3.PRD26.NRV_AFAL (mengisi L2.E2.NRV_GRADE2); jangan mengisi kedua baris engine itu.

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
- penanda rute "tidak lewat" (K-21) dan harga bahan dalam USD (K-26): kosong.

Input: L2.E2.HARI_LIAB_DISKON, L2.E2.HARI_LIAB_RETUR, L2.E2.HAK_KEMBALI_PCT, L2.E2.GARANSI_PCT, L2.E2.GARANSI_UNIT, L2.E2.GARANSI_PAKAI_PCT, L2.E2.ROYALTI_PCT, L2.E2.ROYALTI_MIN, L2.E2.HARI_BAYAR_ROYALTI, L2.E2.PPNBM_TARIF, L2.E2.HARI_SETOR_PPNBM, L2.E2.PUNGUT_TARIF, L2.E2.PUNGUT_PAJAK_PCT, L2.E2.PUNGUT_PORSI_KELUAR, L2.E2.PUNGUT_RUSAK_PCT, L2.E2.PUNGUT_DIO_PITA, L2.E2.PUNGUT_TUNDA_PCT, L2.E2.PUNGUT_HARI_TUNDA, L2.E2.PUNGUT_JAMINAN_PCT, L2.E2.PUNGUT_REFUND_PCT, L2.E2.PPN_HT_HJE, L2.E2.PPN_HT_TARIF, L2.E2.CAD_NRV_UNIT, L2.E2.USANG_BAHAN_PCT, L2.E2.USANG_JADI_PCT, L2.E2.PORSI_KAPITAL, L2.E2.MASA_AMORT_PENGEMBANGAN, L2.E2.SISA_MASA_PENGEMBANGAN_AWAL.

---

## C. Kapasitas, rute, dan rencana produksi

**K-20 Jam tersedia (shift dasar).** Jam kerja kotor stasiun = hari kerja × jumlah shift × jam efektif per shift × jumlah lini. Persen henti stasiun = waktu henti lain + (jam per setup × jumlah setup per bulan) ÷ jam kerja kotor; bila jam kerja kotor nol, bagian setup nol. Stasiun tanpa input setup (pra-cetak dan plate, uji dan kemas) hanya memakai waktu henti lain. Jam tersedia = jam kerja kotor × (1 − persen henti).
Kapasitas nominal per jam, operator per lini, dan jumlah pekerja harian hanya dipakai pembanding kapasitas dan cek jumlah orang (memo, tidak memengaruhi laporan).
Input: L3.PRD26.LINI_L3 (mengisi L2.E2.LINI), L3.PRD26.SHIFT_L3 (mengisi L2.E2.SHIFT), L3.PRD26.JAM_SHIFT_L3 (mengisi L2.E2.JAM_SHIFT), L3.PRD26.HENTI_LAIN_PCT, L3.PRD26.SETUP_JAM, L3.PRD26.SETUP_KALI (ketiganya mengisi L2.E2.HENTI_PCT; jangan mengisi L2.E2.LINI, L2.E2.SHIFT, L2.E2.JAM_SHIFT, L2.E2.HENTI_PCT). Memo: L3.PRD26.KAP_JAM_L3 (mengisi L2.E2.KAP_JAM), L3.PRD26.ORANG_LINI (mengisi L2.E2.ORANG_PER_LINI), L2.E2.HC_HARIAN.

**K-21 Urutan stasiun, golongan stasiun, dan rute.** Lima stasiun, berurutan dari hulu ke hilir menurut daftar anggota (bagian P): pra-cetak dan plate, potong plano, cetak, finishing, uji dan kemas. Satu daftar berlaku untuk semua produk, dan di paket ini **semua produk melewati kelima stasiun** (penanda "tidak lewat" kosong; bila sel produk × stasiun diberi `YA`, produk itu tidak melewati stasiun itu: reject stasiun itu diabaikan dan unit masuk serta keluarnya nol).
Setiap stasiun punya golongan (atribut L3.PRD26.GRUP_STASIUN): `CETAK` untuk cetak; `QC` untuk uji dan kemas; `LAIN` untuk pra-cetak dan plate, potong plano, dan finishing. Reject dan jam mesin per unit stasiun bergolongan LAIN diambil dari isian per produk × stasiun; stasiun `cetak` dan `uji dan kemas` mengambilnya dari baris lapis khusus yang menyebut nama stasiun itu langsung (K-21a, K-22). Golongan CETAK dan QC berarti stasiun itu tidak memakai isian golongan LAIN.
Input: L2.E2.TIDAK_LEWAT (kosong), L3.PRD26.GRUP_STASIUN.

**K-21a Reject per stasiun dan alur unit antarstasiun.** Persen reject per produk × stasiun:
- stasiun **cetak**: waste make-ready + waste saat jalan. Kedua persen **dijumlahkan** (bukan dikalikan);
- stasiun **uji dan kemas**: porsi job yang dicetak ulang;
- stasiun bergolongan **LAIN** (pra-cetak dan plate, potong plano, finishing): waste potong dan finishing yang diisi per produk × stasiun. Pra-cetak tidak diisi, jadi rejectnya nol. Isian waste potong dan finishing untuk stasiun yang tidak bergolongan LAIN diabaikan.

Persen reject suatu stasiun adalah persen dari unit yang **masuk** stasiun itu. Untuk produk p:
- Faktor hilir stasiun s = hasil kali (1 − reject) atas stasiun dari s sampai stasiun terakhir dalam daftar (stasiun yang tidak dilewati, bila ada, berfaktor 1).
- Unit masuk stasiun s = volume produksi (K-23) ÷ faktor hilir s.
- Unit keluar stasiun = unit masuk × (1 − reject stasiun). Unit keluar stasiun terakhir = volume produksi.
- **Input produksi** produk = volume produksi ÷ hasil kali (1 − reject) kelima stasiun = unit masuk stasiun pertama (pra-cetak dan plate).
- Unit dalam pcs setara dan boleh pecahan; tidak ada pembulatan.

Input: L3.PRD26.WASTE_MAKE_READY, L3.PRD26.WASTE_JALAN, L3.PRD26.CETAK_ULANG_PCT, L3.PRD26.REJECT_LAIN (semuanya mengisi L2.E2.REJECT_PCT; jangan mengisi L2.E2.REJECT_PCT).

**K-22 Jam mesin, jam orang, utilisasi.** Jam mesin per unit **masuk** per produk × stasiun:
- stasiun **cetak**: lembar plano per pcs (K-24: 1 ÷ up) ÷ lembar per jam mesin cetak, ditambah jam make-ready per job ÷ pcs per job. Tiap bagian nol bila pembaginya kosong atau nol.
- stasiun bergolongan **LAIN**: jam mesin per unit masuk yang diisi per produk × stasiun;
- stasiun **uji dan kemas** (golongan QC): tidak ada sumber jam mesin, jadi nol. Isian jam mesin stasiun lain untuk stasiun yang tidak bergolongan LAIN diabaikan.

Jam orang per unit masuk diisi per produk × stasiun untuk kelima stasiun.
Jam mesin stasiun = jumlah atas produk dari unit **masuk** stasiun × jam mesin per unit masuk. Jam orang dihitung dengan cara yang sama memakai jam orang per unit masuk. Utilisasi stasiun = jam mesin ÷ jam tersedia **shift dasar** (K-20), nol bila jam tersedia nol; nilainya boleh di atas 1. Utilisasi uji dan kemas selalu nol karena jam mesinnya nol. Utilisasi penentu = utilisasi tertinggi di antara stasiun (titik sempit). Jam mesin dan jam orang **per produk** = jumlah atas semua stasiun.
Input: L3.PRD26.LEMBAR_PER_JAM, L3.PRD26.JAM_MR_JOB, L3.PRD26.UP, L3.PRD26.PCS_PER_JOB, L3.PRD26.JAM_MESIN_LAIN (semuanya mengisi L2.E2.JAM_MESIN_UNIT), L3.PRD26.JAM_ORANG_STD (mengisi L2.E2.JAM_ORANG_UNIT); jangan mengisi kedua baris engine itu.

**K-22a Shift tambahan.** Stasiun boleh punya shift cadangan; di paket ini hanya stasiun cetak (satu shift cadangan).
- Jam mesin satu shift = hari kerja × jam efektif per shift × jumlah lini × (1 − persen henti). Persen henti yang dipakai sama dengan K-20 (bagian setupnya dihitung dari jam kerja kotor shift dasar).
- Kekurangan jam = max(0; jam mesin dibutuhkan − jam tersedia shift dasar).
- Shift tambahan yang dibuka = min(shift cadangan; kekurangan jam ÷ jam mesin satu shift, **dibulatkan ke atas ke bilangan bulat**). Bila shift cadangan kosong atau jam satu shift nol, tidak ada shift dibuka. Kekurangan nol berarti nol shift.
- Biaya shift tambahan stasiun = shift dibuka × biaya per shift per bulan × indeks upah × (1 + skenario upah). Biaya ini melompat saat shift dibuka; tidak bergantung pada berapa jam yang benar-benar kurang.
- Biaya ini **bukan** bagian baris engine "upah harian dan borongan" (K-33 butir 1). Ia ditambahkan di angka yang diserahkan engine ke lapis umum (K-38), sehingga di lapis umum menjadi bagian upah harian dan borongan kelompok LANGSUNG (K-52), ikut dasar utang gaji (K-56), dan tidak menambah dasar BPJS. Ke produk dibebankan menurut K-33 butir 2.
- Shift tambahan **tidak** mengubah utilisasi (K-22) dan faktor serap (K-31). Jam tersedia termasuk shift tambahan hanya dipakai cek kapasitas dan cek jam orang.

Input: L2.E2.SHIFT_CADANGAN, L2.E2.BIAYA_SHIFT_DASAR.

**K-23 Rencana barang jadi.** Target stok akhir barang jadi (pcs) = volume jual produk bulan berikut (semua kanal, K-03) × hari stok barang jadi ÷ hari kalender **bulan itu**. Unit dihapus = stok barang jadi awal bulan × persen penghapusan (kosong di paket ini, jadi nol). Volume produksi (unit bagus) = volume jual + target stok akhir + unit dihapus − stok awal, minimal nol. Stok akhir = stok awal + produksi − jual − dihapus.
Input: L3.PRD26.HARI_FG (mengisi L2.E2.DIO_JADI), L2.E2.PENGHAPUSAN_PCT (kosong).
Saldo awal: L2.E2.STOK_JADI_UNIT.

---

## D. Bahan dan energi

**K-24 Resep per pcs.** Angka resep per produk × bahan diisi dari lapis khusus:
- kertas dan karton (lembar plano per pcs) = 1 ÷ up (pcs per lembar plano); nol bila up kosong. Up 0,5 berarti dua lembar per pcs;
- plate (plate per pcs) = (plate per job + plate ulang per job) ÷ pcs rata-rata per job; nol bila pcs per job kosong;
- tinta (kg per pcs) = tinta per lembar cetak ÷ up; nol bila up kosong;
- film dan varnish, lem dan bahan finishing, jasa subkon, karton kemas: angka per pcs yang diisi langsung.

Bahan tanpa angka untuk suatu produk bernilai nol (di paket ini: lem untuk label dan stiker; jasa subkon untuk kemasan karton lipat dan label dan stiker). Jasa luar (jilid) diperlakukan sebagai bahan, lewat persediaan bahan (K-26).
Input: L3.PRD26.UP, L3.PRD26.PLATE_PER_JOB, L3.PRD26.PLATE_ULANG, L3.PRD26.PCS_PER_JOB, L3.PRD26.TINTA_LEMBAR, L3.PRD26.FILM_PCS, L3.PRD26.LEM_PCS, L3.PRD26.SUBKON_PCS, L3.PRD26.KARTON_PCS (semuanya mengisi L2.E2.RESEP; jangan mengisi L2.E2.RESEP).

**K-25 Pemakaian bahan menurut basis pakai.** Tiap bahan punya basis pakai:
- **MASUK** (bahan yang ikut massa masuk proses): input produksi (K-21a) × resep × (1 − porsi waste kertas dipakai ulang produk). Pemakaian ulang mengurangi bahan baru hanya di basis ini;
- **PROSES** (bahan yang dipakai di stasiun titik pakai): jumlah unit **keluar** stasiun bertanda titik pakai × resep. Di paket ini satu-satunya titik pakai adalah stasiun cetak, jadi tinta **dan** film dan varnish dihitung dari unit keluar cetak (sesudah waste make-ready dan jalan), walaupun film dipasang di finishing;
- **BAGUS** (bahan yang mengikuti unit bagus): volume produksi × resep.

Basis lain atau kosong diperlakukan seperti MASUK. Pemakaian rencana produk × bahan = pemakaian menurut basis × (1 + selisih pemakaian bahan itu); faktor selisih berlaku di ketiga basis. Pemakaian per bahan = jumlah atas produk.
Di paket ini: kertas dan karton berbasis MASUK; tinta, film dan varnish berbasis PROSES; plate, lem dan bahan finishing, jasa subkon, dan karton kemas berbasis BAGUS. Porsi pakai ulang hanya diisi untuk kemasan karton lipat dan cetak komersial dan buku; selisih pemakaian tidak diisi untuk jasa subkon.
Input: L2.E2.BASIS_PAKAI, L2.E2.STASIUN_PROSES, L3.PRD26.REWORK_L3 (mengisi L2.E2.REWORK_PCT), L3.PRD26.SELISIH_PAKAI_STD (mengisi L2.E2.SELISIH_PAKAI); jangan mengisi L2.E2.REWORK_PCT dan L2.E2.SELISIH_PAKAI.

**K-26 Harga dan pembelian bahan.**
- Harga bahan per satuan diisi langsung dari faktur pemasok (harga kertas dan karton berbeda tiap bulan; bahan lain sama tiap bulan), tanpa PPN, dan tidak diindeks inflasi.
- Harga bahan = (harga per satuan + harga USD × kurs) × (1 + skenario bahan).
- Target stok akhir bahan (satuan) = pemakaian bahan bulan berikut (K-03) × hari stok bahan ÷ hari kalender bulan itu.
- Pembelian (satuan) = pemakaian + target stok akhir − stok awal, minimal nol. Pembelian (Rp) = pembelian satuan × harga bahan.
- Jasa subkon tidak punya hari stok dan saldo awalnya nol, sehingga pembeliannya sama dengan pemakaiannya. Jasa subkon ikut utang usaha bahan (K-91) dan PPN masukan (K-81) seperti bahan lain.

Input: L3.PRD26.HARGA_BAHAN_L3 (mengisi L2.E2.HARGA_LOKAL; jangan mengisi L2.E2.HARGA_LOKAL), L2.E2.HARGA_USD (kosong), L1.1.KURS, L3.PRD26.HARI_STOK (mengisi L2.E2.DIO_BAHAN; jangan mengisi L2.E2.DIO_BAHAN).

**K-27 Metode biaya bahan: rata-rata tertimbang bulanan.** Harga rata-rata bulan itu = (saldo Rp awal + pembelian Rp) ÷ (stok satuan awal + pembelian satuan); bila pembaginya nol, harga rata-rata nol. Pemakaian Rp = pemakaian satuan × harga rata-rata. Saldo akhir Rp = saldo awal + pembelian − pemakaian. Biaya bahan per produk = pemakaian produk itu × harga rata-rata bahan.
Saldo awal: L2.E2.STOK_UNIT, L2.E2.SALDO_BAHAN.

**K-28 Energi proses.** Dibebankan langsung ke produk sebagai biaya variabel, tidak lewat pool: unit **keluar** stasiun × pemakaian energi per unit keluar × harga energi × indeks inflasi × (1 + skenario energi), dijumlah atas stasiun dan jenis energi (listrik, gas). Gas hanya diisi di stasiun cetak.
Input: L3.PRD26.ENERGI_STD (mengisi L2.E2.ENERGI_UNIT), L3.PRD26.HARGA_ENERGI_L3 (mengisi L2.E2.HARGA_ENERGI); jangan mengisi kedua baris engine itu.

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

Porsi biaya bersama engine = 1 (100%) karena paket hanya berisi satu engine. Pool 1 dan 2 tidak dikapitalisasi (K-17). Pool 3 memuat penyusutan aset hak guna gudang kertas yang bertujuan PABRIK (K-64), mulai Februari, dan penyusutan mesin pons baru mulai bulan siap pakainya (K-62).
Input: L2.E2.POOL_LISTRIK_DASAR, L2.E2.POOL_AIR_DASAR, L2.E2.POOL_PEML_MESIN_DASAR, L2.E2.POOL_PEML_BANG_DASAR, L2.E2.POOL_RT_PABRIK_DASAR, L2.E2.POOL_MUTU_DASAR, L2.E2.POOL_ASURANSI_PABRIK_DASAR, L2.E2.LUAS_PRODUK, L2.E2.PORSI_BERSAMA (= 1).

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 masing-masing punya tarif per jam mesin, pada harga awal. Bagian mengikuti kegiatan pool itu = tarif × jumlah jam mesin semua produk bulan itu (K-22) × indeks inflasi, dan untuk listrik juga × (1 + skenario energi). Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk overhead pabrik tunai (K-38), dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke produk menurut porsi jam mesin produk terhadap jumlah jam mesin semua produk, seluruhnya variabel, tanpa faktor serap (nol bila jumlah jam mesin nol). Ia menambah overhead per produk (K-34).

Input: L2.E2.POOL_LISTRIK_TARIF, L2.E2.POOL_AIR_TARIF, L2.E2.POOL_PEML_MESIN_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (untuk pool 4–6: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap; di paket ini porsi variabel hanya diisi untuk listrik pabrik, air dan utilitas, dan pemeliharaan mesin, sehingga pool 1 (bersifat SEMI) pun seluruhnya tetap.
Input: L3.PRD26.POOL_VAR_L3 (mengisi L2.E2.POOL_VAR_PCT; jangan mengisi L2.E2.POOL_VAR_PCT).

**K-31 Kapasitas normal dan beban kapasitas menganggur (PSAK 202).** Faktor serap = min(1; utilisasi penentu (K-22) ÷ utilisasi kapasitas normal). Bagian tetap yang diserap ke produk = bagian tetap × faktor serap. Bagian tetap yang tidak terserap langsung dibebankan sebagai "Beban kapasitas menganggur" di beban pokok penjualan bulan itu, tidak masuk persediaan. Bila utilisasi di atas normal, overhead tetap tidak diserap lebih dari 100%. Bila jumlah basis alokasi suatu pool semua produk nol, seluruh bagian variabel dan bagian tetap terserap pool itu juga masuk beban kapasitas menganggur (tidak terjadi di paket ini).
Input: L3.PRD26.UTIL_NORMAL (mengisi L2.E2.KAP_NORMAL; jangan mengisi L2.E2.KAP_NORMAL).

**K-32 Urutan dan cara alokasi overhead.**
1. Kumpulkan sepuluh pool (K-29; untuk pool 4–6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke produk menurut porsi basis produk itu terhadap jumlah basis semua produk: jam orang per produk, jam mesin per produk (K-22), luas per produk, atau volume produksi (unit bagus, K-23).
5. Tambahkan bagian mengikuti kegiatan per produk (K-29a).

Tidak ada alokasi bertahap antarpool. Energi proses dan upah langsung tidak masuk pool.

**K-33 Upah langsung per produk.** Biaya SDM kelompok LANGSUNG (K-58) × porsi biaya bersama dibebankan ke produk dalam tiga bagian, tanpa faktor serap:
1. **Upah harian dan borongan, ditelusuri langsung.** Upah variabel produk = (jam orang produk di stasiun berbasis JAM × tarif jam harian + unit **keluar** produk di stasiun berbasis BORONG × tarif borongan stasiun itu) × indeks upah × (1 + skenario upah). Bila tarif borongan khusus produk di stasiun itu diisi, tarif khusus itulah yang dipakai untuk produk itu (kosong di paket ini). Stasiun berbasis BULANAN tidak menimbulkan upah variabel. Bagian ini **tidak** memuat biaya shift tambahan.
2. **Biaya shift tambahan (K-22a).** Biaya shift stasiun dibagi ke produk menurut porsi jam mesin produk **di stasiun itu** (unit masuk × jam mesin per unit masuk) terhadap jam mesin stasiun itu; nol bila jam mesin stasiun nol.
3. **Sisa** = biaya SDM LANGSUNG × porsi biaya bersama − (upah harian dan borongan semua produk + biaya shift semua stasiun). Sisa ini adalah gaji bulanan, THR, bonus, dan BPJS kelompok LANGSUNG. Sisa dibagi menurut porsi jam orang produk (semua stasiun) terhadap jumlah jam orang semua produk.

Upah langsung produk = bagian 1 + bagian 2 + bagian 3. Jumlah atas produk sama dengan biaya SDM LANGSUNG × porsi biaya bersama. Upah staf pabrik dan pekerja tidak langsung masuk pool, bukan upah langsung.
Di paket ini basis upah: BULANAN untuk pra-cetak dan plate serta cetak; JAM untuk potong plano serta uji dan kemas; BORONG untuk finishing.
Input: L3.PRD26.BASIS_UPAH_L3 (mengisi L2.E2.BASIS_UPAH), L3.PRD26.TARIF_BORONG_L3 (mengisi L2.E2.TARIF_BORONG), L2.E2.TARIF_BORONG_PRODUK (kosong), L1.9.TARIF_JAM_HARIAN; jangan mengisi L2.E2.BASIS_UPAH dan L2.E2.TARIF_BORONG.

**K-34 Biaya produksi dan barang dalam proses.** Biaya produksi produk bulan itu = biaya bahan (K-27) + upah langsung (K-33) + energi proses (K-28) + overhead per produk (alokasi pool + bagian mengikuti kegiatan, K-32). Tiga komponen selain bahan (upah langsung, energi proses, overhead per produk) bersama-sama disebut **biaya konversi**; jumlahnya untuk semua produk juga menjadi isi akun TB BIAYA_DISERAP (O.3). Saldo akhir barang dalam proses (Rp) = biaya produksi bulan itu × hari barang dalam proses produk ÷ hari kalender bulan itu. WIP tidak dilacak dalam unit. Biaya selesai (pindah ke barang jadi) = biaya produksi + WIP awal − WIP akhir − varians produksi produk (nol pada bulan BP, K-36).
Input: L3.PRD26.HARI_BDP (mengisi L2.E2.HARI_WIP; jangan mengisi L2.E2.HARI_WIP).
Saldo awal: L2.E2.SALDO_WIP.

**K-35 Barang jadi: rata-rata tertimbang bulanan.** Biaya per unit = (saldo barang jadi awal Rp + biaya selesai) ÷ (stok barang jadi awal unit + volume produksi); nol bila pembaginya nol. Beban pokok produk = volume jual (dikirim, semua kanal) × biaya per unit. Afkir = unit dihapus × biaya per unit, dibebankan ke "Beban pokok – afkir dan kedaluwarsa" (nol di paket ini). Saldo akhir = saldo awal + biaya selesai − beban pokok − afkir.
Saldo awal: L2.E2.SALDO_JADI.

**K-36 Varians produksi.** Pada bulan BP varians nol. Varians hanya timbul di bulan aktual sebagai selisih biaya produksi menurut GL terhadap kartu biaya, lalu dibagi ke produk menurut porsi biaya produksi.
Input: L2.E2.COGM_GL, L2.E2.COGM_KARTU, L2.E2.PAKAI_GL (kosong pada bulan BP).

**K-37 Beban pokok penjualan di laporan.** Jumlah beban pokok semua produk (K-35) + beban kapasitas menganggur (K-31) + afkir (nol) + varians (nol) + pos blok yang tidak dipakai (nol, K-17: cukai, penurunan nilai, garansi, amortisasi pengembangan, royalti, hak pengembalian, usang).

**K-38 Angka engine yang dipakai lapis umum.**
- Upah harian dan borongan kelompok LANGSUNG yang diserahkan ke lapis umum (K-52) = upah variabel semua produk (K-33 bagian 1) **+** biaya shift semua stasiun (K-22a). Baris engine "upah harian dan borongan" sendiri hanya memuat bagian pertama.
- Overhead pabrik tunai = jumlah biaya pool 4–10 (bagian dasar + bagian mengikuti kegiatan) + energi proses semua produk. Angka ini masuk akrual (K-66) dan dasar pembelian non-bahan (K-81, K-92).
- Pembelian bahan (Rp) semua bahan, termasuk jasa subkon, masuk PPN masukan (K-81) dan utang usaha bahan (K-91).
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

**K-50 Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG, TIDAK_LANGSUNG, STAF_PABRIK, JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di PRD-26). Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = (jam orang di stasiun berbasis JAM × tarif jam harian + unit keluar stasiun berbasis BORONG × tarif borongan stasiun itu, atau tarif khusus produk bila diisi) × indeks upah × (1 + skenario upah), **ditambah biaya shift tambahan semua stasiun (K-22a)**. Jam orang dan unit keluar dijumlah atas semua produk (K-22, K-21a). Stasiun berbasis BULANAN tidak menimbulkan upah harian; pekerjanya dibayar lewat gaji bulanan kelompok LANGSUNG. Pembebanan ke produk di K-33.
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
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa, dengan tujuan yang sama seperti K-62. Sewa gudang kertas bertujuan PABRIK, jadi penyusutannya masuk pool 3 (K-29).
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

**K-80† PPN keluaran.** Terutang pada bulan penjualan. Dasar = jumlah atas kanal dari (pendapatan neto kanal, semua produk, setelah potongan, klaim, retur) × porsi kena PPN kanal itu, ditambah penjualan afal (K-15, seluruhnya kena PPN). PPN keluaran = dasar × tarif PPN. Di paket ini keempat kanal berporsi 1.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bahan (K-26, termasuk jasa subkon) + dasar pembelian non-bahan + belanja modal. Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead pabrik tunai (K-38: pool 4–10, bagian dasar dan bagian mengikuti kegiatan) + energi proses + pengiriman + promosi + listing + beban penjualan khusus engine (kosong). PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan. Satu porsi berlaku untuk semua jenis pembelian.

Tidak masuk dasar PPN masukan: gaji, upah, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96).

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Jadi beban bulanan bisa negatif bila laba kumulatif turun. Koreksi fiskal positif menambah penghasilan kena pajak. Rugi fiskal awal adalah angka tetap untuk setahun.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96); tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86 PPh final.** Tidak ada penghasilan final di PRD-26 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = pendapatan neto kanal bulan itu × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Pendapatan neto kanal adalah jumlah semua produk. Piutang termasuk PPN sebesar porsi kena PPN kanal; penjualan afal tidak menimbulkan piutang. Cadangan kerugian kanal = saldo piutang kanal × persen cadangan. Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (disajikan di beban penjualan). Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91† Utang usaha bahan.** Saldo = pembelian bahan bulan itu (semua bahan, termasuk jasa subkon) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92 Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.

**K-93 Uang muka.** Uang muka pelanggan (per kanal) dan uang muka pemasok diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Uang muka pelanggan tidak dikenai PPN dalam model.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94 Persediaan di neraca.** Persediaan = saldo bahan + barang dalam proses + barang jadi (semua produk), dikurangi cadangan penurunan nilai (nol).

**K-95† Aset modal kerja.** (Piutang dana talangan tidak dipakai di PRD-26; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (nol, K-17) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol). **PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96).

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

## O. Pos memo, definisi pos rinci, dan isi akun TB laba rugi

**O.1 Pos yang tidak memengaruhi laporan.** Pos berikut adalah memo, analisis, atau cek, dan tidak masuk KUNCI kecuali yang tercantum di `POS-RINCI.csv`:
- di engine: kapasitas per bulan (dengan dan tanpa shift tambahan), cek kapasitas unit, mesin, dan jam orang, kebutuhan operator per stasiun, stasiun penentu, unit terjual per produk, harga bersih per unit, laba kotor dan margin per unit, bagian variabel beban pokok dan overhead variabel per produk, cek alokasi habis, cek upah langsung habis terbagi, cek mutasi bahan dan barang jadi (saldo Rp = unit × harga rata-rata), dan cek pemakaian lawan buku besar;
- di lapis khusus: utilisasi per stasiun dan utilisasi mesin cetak, selisih pemakaian bahan dalam rupiah, analisis per pcs (harga bersih, harga job, beban pokok, bahan, kertas, plate dan tinta, finishing, upah, energi, overhead, barang dalam proses, margin, penyusutan pabrik per pcs menurut jam mesin, biaya tunai per pcs), jam mesin per pcs hasil baik, waste kertas total (1 − volume produksi ÷ input produksi), biaya kapasitas menganggur dan persediaan total (jumlah ulang), pcs terjual, dan cek revisi (revisi terjadi − revisi ditagih per job; tidak nol bila ada revisi yang tidak ditagih, dan tidak memengaruhi laporan);
- lapis umum: analisis kontribusi (biaya variabel, biaya tetap, rasio kontribusi, titik impas, DOL, margin keamanan) dan cek jumlah orang (jumlah orang LANGSUNG + pekerja harian lawan kebutuhan operator).

Pembanding aktual (pemakaian bahan aktual, biaya job dikirim, lembar keluar gudang, lembar setara pcs lolos, lembar waste, lembar sisa kembali ke gudang, jam mesin terbebankan dan menganggur, mutasi barang jadi menurut GL, input, hasil baik, dan reject fisik, penjualan bruto menurut GL, kelompok akun GL untuk overhead pabrik) kosong pada bulan BP, dan cek yang merujuknya tidak dinilai.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (memo): L3.PRD26.REVISI_KALI. Input (kosong pada bulan BP): L3.PRD26.PAKAI_AKTUAL, L3.PRD26.BIAYA_JOB_DIKIRIM, L3.PRD26.LEMBAR_KELUAR, L3.PRD26.LEMBAR_LOLOS, L3.PRD26.LEMBAR_WASTE, L3.PRD26.LEMBAR_SISA, L3.PRD26.JAM_TERBEBANKAN, L3.PRD26.JAM_MENGANGGUR, L3.PRD26.GL_MUTASI_JADI, L3.PRD26.INPUT_FISIK, L3.PRD26.BAIK_FISIK, L3.PRD26.REJECT_FISIK, L3.PRD26.PDPT_GL, L3.PRD26.KELOMPOK_GL, L2.E2.GARANSI_PAKAI_GL.

**O.2 Definisi pos rinci (`POS-RINCI.csv`).** Satu kalimat per pos: apa yang termasuk dan apa yang tidak. Nilai per bulan; pos berdimensi ditulis per anggota.

| Pos | Definisi |
|---|---|
| L3.PRD26.HARGA_JOB | Harga daftar per pcs per produk × kanal menurut K-10a (harga job + revisi ditagih ÷ pcs per job), sebelum skenario harga, potongan, klaim, dan retur; sama di semua kanal dan semua bulan. |
| L3.PRD26.PLATE_PCS | Resep plate per pcs (K-24): (plate per job + plate ulang) ÷ pcs per job; tanpa selisih pemakaian dan tanpa faktor reject. |
| L3.PRD26.JAM_MESIN_CETAK | Jam mesin cetak per unit masuk cetak (K-22 golongan CETAK): bagian jalan (lembar per pcs ÷ lembar per jam) + bagian make-ready (jam make-ready ÷ pcs per job); tidak memuat jam stasiun lain. |
| L3.PRD26.HENTI_TOTAL | Persen henti stasiun (K-20): waktu henti lain + jam setup × kali setup ÷ jam kerja kotor shift dasar; tidak memuat shift tambahan. |
| L2.E2.INPUT_STASIUN | Unit masuk tiap stasiun per produk (K-21a), sebelum reject stasiun itu. |
| L2.E2.OUTPUT_STASIUN | Unit keluar tiap stasiun per produk = unit masuk × (1 − reject stasiun itu); unit keluar uji dan kemas = volume produksi. |
| L2.E2.INPUT_UNIT | Input produksi per produk = unit masuk stasiun pertama (K-21a), termasuk semua unit yang nantinya menjadi waste atau cetak ulang. |
| L2.E2.VOL_PROD | Volume produksi unit bagus (K-23); tidak termasuk waste dan reject. |
| L2.E2.STOK_JADI_UNIT | Stok barang jadi akhir bulan dalam pcs (K-23). |
| L2.E2.JAM_TERSEDIA | Jam mesin tersedia stasiun pada shift dasar sesudah henti dan setup (K-20); **tidak** termasuk jam shift tambahan. |
| L2.E2.JAM_MESIN | Jam mesin dibutuhkan stasiun = jumlah atas produk unit masuk × jam mesin per unit masuk (K-22); uji dan kemas nol. |
| L2.E2.JAM_MESIN_P | Jam mesin per produk dijumlah atas kelima stasiun (K-22); basis pool jam mesin dan tarif kegiatan. |
| L2.E2.JAM_ORANG_P | Jam orang per produk dijumlah atas kelima stasiun, termasuk stasiun berbasis BULANAN (K-22); basis pool jam orang dan sisa upah langsung. |
| L2.E2.UTIL_PENENTU | Utilisasi tertinggi di antara stasiun terhadap jam tersedia shift dasar (K-22); tidak dikoreksi shift tambahan. |
| L2.E2.FAKTOR_SERAP | min(1; utilisasi penentu ÷ kapasitas normal) (K-31). |
| L2.E2.SHIFT_AKTIF | Jumlah shift tambahan yang dibuka per stasiun, bilangan bulat (K-22a). |
| L2.E2.BIAYA_SHIFT | Biaya shift tambahan per stasiun (K-22a), sudah diindeks upah. |
| L2.E2.SHIFT_PRODUK | Bagian biaya shift tambahan yang dibebankan ke produk menurut jam mesin di stasiun yang membuka shift (K-33 butir 2). |
| L2.E2.PDPT_KOTOR | Volume jual × harga setelah skenario (K-10), sebelum potongan, klaim, dan retur. |
| L2.E2.PDPT_NETO | Pendapatan kotor − potongan − klaim − retur (K-14); **tidak** termasuk penjualan afal. |
| L2.E2.PDPT_GRADE2 | Penjualan afal per produk (K-15), dari unit rusak total (input produksi − volume produksi). |
| L2.E2.PAKAI | Pemakaian bahan per produk × bahan dalam satuan bahan, menurut basis pakai dan sudah × (1 + selisih pemakaian) (K-25). |
| L2.E2.PAKAI_M | Pemakaian per bahan dijumlah atas produk (K-25). |
| L2.E2.BELI_RP | Pembelian bahan dalam rupiah tanpa PPN (K-26), termasuk jasa subkon. |
| L2.E2.HARGA_RATA | Harga rata-rata tertimbang bahan bulan itu (K-27). |
| L2.E2.SALDO_BAHAN | Saldo persediaan bahan akhir bulan dalam rupiah (K-27). |
| L2.E2.UPAH_VARIABEL | Upah harian dan borongan semua produk menurut K-33 butir 1 saja (jam × tarif jam harian di stasiun JAM + unit keluar × tarif borongan di stasiun BORONG, diindeks upah); **tidak** termasuk biaya shift tambahan, yang baru ditambahkan di angka antarmuka ke lapis umum (K-38). |
| L2.E2.UPAH_VAR_PRODUK | Bagian K-33 butir 1 per produk; tanpa shift dan tanpa sisa gaji bulanan. |
| L2.E2.UPAH_PRODUK | Upah langsung per produk = butir 1 + butir 2 + butir 3 K-33; jumlahnya sama dengan biaya SDM LANGSUNG. |
| L2.E2.ENERGI | Energi proses per produk (K-28); tidak termasuk pool listrik pabrik. |
| L2.E2.POOL_LISTRIK_GERAK | Bagian listrik pabrik yang mengikuti jam mesin (K-29a); tidak termasuk bagian dasar. |
| L2.E2.POOL_NILAI | Nilai tiap pool yang masuk pemisahan variabel/tetap dan alokasi (K-29); untuk pool 4–6 **hanya bagian dasar**, tanpa bagian mengikuti kegiatan. |
| L2.E2.IDLE | Beban kapasitas menganggur (K-31): bagian tetap pool yang tidak terserap. |
| L2.E2.OVH_GERAK | Bagian mengikuti kegiatan ketiga pool yang dibebankan ke produk menurut jam mesin (K-29a). |
| L2.E2.OVH_PRODUK | Overhead per produk = alokasi sepuluh pool (variabel + tetap terserap) + bagian mengikuti kegiatan (K-32); tidak termasuk energi proses dan upah langsung. |
| L2.E2.BIAYA_PROD | Biaya produksi per produk bulan itu = bahan + upah langsung + energi + overhead (K-34), sebelum perubahan WIP. |
| L2.E2.SALDO_WIP | Saldo barang dalam proses akhir bulan (K-34). |
| L2.E2.HPP_UNIT | Biaya rata-rata per pcs barang jadi bulan itu (K-35). |
| L2.E2.HPP | Beban pokok per produk = volume jual × biaya per pcs (K-35); **tidak** termasuk beban kapasitas menganggur. |
| L2.E2.SALDO_JADI | Saldo barang jadi akhir bulan dalam rupiah (K-35). |

**O.3 Isi akun TB laba rugi.** Akun laba rugi di `tb_akhir.csv` = jumlah arus sejak Januari 2027 (kumulatif dalam horizon; tidak ada penutupan karena horizon dalam satu tahun buku), debit positif dan kredit negatif. Akun biaya pabrik dicatat **menurut sifat** (gaji, penyusutan, overhead, energi). Akun BIAYA_DISERAP adalah lawan dari pencatatan menurut sifat itu: biaya pabrik yang dibebankan ke produk (biaya konversi, K-34) dikurangkan lagi dari beban, lalu masuk beban pokok (akun HPP) saat barangnya keluar dari persediaan. Jadi biaya pabrik **tidak** terhitung dua kali di TB. Nilai BIAYA_DISERAP bulan itu juga sama dengan seluruh biaya pabrik menurut sifat (biaya SDM kelompok LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK, penyusutan bertujuan PABRIK, pool 4–10 termasuk bagian mengikuti kegiatan, dan energi proses) dikurangi beban kapasitas menganggur. Dan setiap bulan: biaya bahan yang dipakai + biaya konversi = beban pokok produk + kenaikan saldo barang dalam proses + kenaikan saldo barang jadi (saldo rupiah).

Hubungan kontrol di setiap akhir bulan:
- jumlah semua akun **neraca** di TB sama dengan nol. Saldo laba di TB sudah memuat laba tahun berjalan, jadi akun laba rugi tidak dijumlahkan bersama akun neraca;
- jumlah semua akun **laba rugi** di TB = minus laba bersih kumulatif sejak Januari (K-100) **+ saldo akun IDLE**. IDLE satu-satunya akun reklasifikasi yang masih tanpa akun lawan di paket ini: beban kapasitas menganggur sudah tercatat menurut sifat di akun gaji, penyusutan, dan overhead, lalu tercatat sekali lagi di IDLE.

Laporan tetap dihitung dari kebijakan K-100, bukan dari TB. Semua akun di bawah berasal dari satu engine (E2) dan lapis umum; tidak ada eliminasi.

| Akun | Isi (arus per bulan, dijumlah sejak Januari) |
|---|---|
| PENJUALAN | − pendapatan kotor semua produk dan kanal (K-10), sebelum potongan, klaim, dan retur. |
| POTONGAN | + potongan dagang semua produk dan kanal (K-11). |
| KLAIM | + klaim pelanggan (K-12). |
| RETUR | + retur penjualan (K-13). |
| PDPT_SAMPINGAN | − penjualan afal semua produk (K-15). |
| HPP | + beban pokok penjualan semua produk (K-35) saja. |
| IDLE | + beban kapasitas menganggur (K-31). |
| BIAYA_DISERAP | − biaya konversi yang diserap ke persediaan bulan itu, semua produk: jumlah upah langsung per produk (K-33, ketiga bagian) + energi proses per produk (K-28) + overhead per produk (K-32, alokasi pool + bagian mengikuti kegiatan). **Tidak** termasuk biaya bahan dan **tidak** termasuk beban kapasitas menganggur (K-31). Mengikuti produksi bulan itu, bukan penjualan. Pengurang beban: kredit, ditulis negatif. |
| KAPITALISASI_BIAYA | Nol: tidak ada biaya SDM pabrik yang dikapitalisasi (K-17). |
| ENERGI | + energi proses semua produk (K-28), seluruhnya; bagian yang diserap ke persediaan dikurangkan lewat BIAYA_DISERAP, bukan di akun ini. |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | + jumlah biaya pool itu (bagian dasar + bagian mengikuti kegiatan, K-29a). |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | + biaya pool itu (dasar × indeks inflasi, K-29). |
| GAJI_POKOK | + gaji bulanan termasuk lembur kelima kelompok (K-51), termasuk kelompok pabrik. |
| UPAH_HARIAN | + upah harian dan borongan kelompok LANGSUNG **termasuk** biaya shift tambahan (K-52, K-38). |
| THR, BONUS | + akrual THR dan bonus kelima kelompok (K-53, K-54), bukan pembayarannya. |
| BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | + iuran perusahaan per program, kelima kelompok (K-55). |
| IMBALAN | + beban imbalan kerja (K-57). |
| KIRIM, KOMISI, PROMOSI, LISTING | + pos beban penjualan masing-masing (K-40 s.d. K-43). |
| CKPN_BEBAN | + beban kerugian piutang (K-90); negatif bila cadangan turun. |
| GA_* (14 akun) | + beban umum tunai per pos (K-45); di paket ini hanya sewa kantor, ATK, dan jasa profesional yang tidak nol. |
| AMORT_PREPAID | + amortisasi biaya dibayar di muka (K-65). |
| PENY | + penyusutan aset tetap semua tujuan (K-62), termasuk PABRIK. |
| PENY_ROU | + penyusutan aset hak guna (K-64), termasuk PABRIK. |
| BUNGA_BANK | + bunga pinjaman berjangka dan rekening koran (K-70, K-71). |
| BUNGA_SEWA | + bunga sewa (K-64). |
| PDPT_BUNGA | − pendapatan bunga (K-100). |
| LABA_JUAL_ASET | − laba pelepasan aset (K-63); positif bila rugi. |
| LAIN_LAIN | − pendapatan (beban) lain-lain yang diisi (K-100). |
| PAJAK_KINI | + beban pajak kini (K-83). |
| PAJAK_TANGGUHAN | + beban (manfaat) pajak tangguhan (K-85); nol di paket ini. |
| AFKIR, VARIANS, JUAL_KHUSUS, PROVISI_BEBAN, PPH_FINAL, JASA_MANAJEMEN, SELISIH_KURS, DERIVATIF_LR, BEBAN_NRV, akun berawalan K18_, K20_, dan K3_ yang berjenis beban | Nol di paket ini (blok kosong, K-17 dan bagian F–N). |

---

## P. Anggota dimensi, isian teks, dan pembagi

**(a) Dimensi, anggota, dan atribut yang dipakai masukan.** Daftar resmi ada di `masukan/anggota.csv`; urutan baris di sana adalah urutan anggota.

Lingkup `E2` (daftar ini mengisi L2.E2.PRODUK, L2.E2.KANAL, L2.E2.STASIUN, L2.E2.BAHAN, L2.E2.JENIS_ENERGI, L2.E2.POOL dan menggantikan daftar di L3.PRD26.PRODUK, L3.PRD26.KANAL, L3.PRD26.STASIUN, L3.PRD26.BAHAN, L3.PRD26.JENIS_ENERGI):
- produk `p` (satuan pcs hasil cetak): `kemasan karton lipat` (6 up per lembar plano), `label dan stiker` (40 up), `cetak komersial dan buku` (up 0,5: dua lembar plano per pcs; jilid lewat jasa subkon);
- kanal `c`: `pelanggan merek dan korporasi`, `penerbit dan agen`, `instansi dan lembaga`, `daring`. Semua kanal kena PPN keluaran penuh (porsi 1). Kanal dipakai bersama lapis umum (piutang, cadangan, porsi kena PPN, komisi, pengiriman, listing);
- stasiun `s`, **berurutan dari hulu** (urutan ini menentukan faktor hilir dan input produksi, K-21a): `pra-cetak dan plate`, `potong plano`, `cetak`, `finishing`, `uji dan kemas`. Dua atribut per stasiun, ditulis di kolom atribut `anggota.csv` dan juga di `isian.csv` dengan nilai yang sama:
  - golongan `L3.PRD26.GRUP_STASIUN` (K-21, K-21a, K-22): `LAIN` untuk pra-cetak dan plate, potong plano, finishing; `CETAK` untuk cetak; `QC` untuk uji dan kemas;
  - basis upah `L3.PRD26.BASIS_UPAH_L3` (K-33): `BULANAN` untuk pra-cetak dan plate serta cetak; `JAM` untuk potong plano serta uji dan kemas; `BORONG` untuk finishing;
- bahan `m`: `kertas dan karton` (lembar plano), `plate` (lembar plate), `tinta` (kg), `film dan varnish` (m²), `lem dan bahan finishing` (satuan), `jasa subkon` (jasa per pcs), `karton kemas` (satuan). Nama `kertas dan karton`, `plate`, `tinta`, `film dan varnish`, `lem dan bahan finishing`, `jasa subkon`, `karton kemas`, serta nama stasiun `cetak` dan `uji dan kemas`, dirujuk langsung oleh lapis khusus dan wajib persis; nama yang berbeda membuat angka resep atau reject itu tidak masuk engine (nol);
- energi `j`: `listrik`, `gas`;
- pool `g`, **berurutan** seperti tabel K-29: `SDM tidak langsung`, `staf pabrik`, `penyusutan pabrik`, `listrik pabrik`, `air dan utilitas`, `pemeliharaan mesin`, `pemeliharaan bangunan`, `rumah tangga pabrik`, `mutu dan sanitasi`, `asuransi pabrik`. Porsi variabel pool (K-30) diisi menurut nama ini.

Lingkup `L1`:
- kelompok SDM `k`: `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` (wajib persis);
- tujuan `u`: `PABRIK`, `JUAL`, `UMUM` (wajib persis);
- departemen `d`: `keuangan dan umum`;
- aset `a` dengan atribut tujuan (`L1.11.TUJUAN`): `mesin cetak offset dan CTP` (PABRIK), `mesin potong dan finishing` (PABRIK), `mesin pons otomatis baru` (PABRIK; aset baru, belanja Januari dan Februari, siap pakai Februari), `kendaraan distribusi` (JUAL; dilepas Maret), `peralatan kantor` (UMUM);
- sewa `l`: `gudang kertas`, tujuan PABRIK (`L1.12.TUJUAN_SEWA`), mulai Februari;
- fasilitas `f` dengan atribut jenis (`L1.12.JENIS`): `kredit investasi` (BERJANGKA), `rekening koran` (REVOLVER).

Isian teks di `isian.csv` (bukan angka): status bulan `BP` (L1.1.STATUS); basis pakai `MASUK`, `PROSES`, `BAGUS` (L2.E2.BASIS_PAKAI, K-25); titik pakai `YA` (L2.E2.STASIUN_PROSES, hanya `cetak`); golongan stasiun dan basis upah seperti di atas. Penanda rute (L2.E2.TIDAK_LEWAT) tidak diisi.

**(b) Pembagi yang bisa nol dan perlakuannya.** Pada masukan ini tidak ada pembagi yang bernilai nol. Perlakuan bila nol:
- up (K-24, K-22): lembar per pcs, tinta per pcs, dan bagian jalan jam mesin cetak nol;
- pcs per job (K-10a, K-24, K-22): bagian revisi di harga, plate per pcs, dan bagian make-ready jam mesin cetak nol;
- lembar per jam mesin cetak (K-22): bagian jalan jam mesin cetak nol;
- jam kerja kotor stasiun (K-20): bagian setup dari persen henti nol;
- jam tersedia shift dasar (K-22): utilisasi nol; jam satu shift (K-22a): tidak ada shift dibuka;
- stok satuan awal + pembelian bahan (K-27): harga rata-rata nol. Jasa subkon tidak punya stok awal, tetapi pembeliannya selalu positif selama ada produksi cetak komersial dan buku;
- stok barang jadi awal + produksi (K-35): biaya per unit nol;
- jumlah basis pool semua produk (K-31, K-32): pool itu tidak dialokasi dan seluruh bagian variabel dan tetap terserapnya masuk beban kapasitas menganggur;
- jumlah jam mesin semua produk (K-29a): bagian mengikuti kegiatan tidak dialokasi ke produk; jam mesin stasiun (K-33 butir 2): biaya shift stasiun itu tidak dialokasi;
- **tanpa penjaga** (mesin memberi galat, bukan nol): utilisasi kapasitas normal (K-31), jumlah jam orang semua produk (K-33 butir 3), dan hasil kali (1 − reject) kelima stasiun (K-21a; reject 100%). Ketiganya tidak nol di masukan ini.
