# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-11 (penggilingan padi dan gandum: beras sosoh kemasan dan tepung terigu kemasan)

Paket: lapis 1 umum, engine E3 (konversi rendemen: bahan masuk, rendemen per tahap, produk ikutan), lapis khusus PRD-11 (gabah dan gandum dengan refraksi, susut pengeringan, lima tahap giling, lima produk ikutan, kemasan sak per kg, pengering sebagai tahap penentu dengan shift tambahan).
Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, dan BP-SKEMA §1–§3.

Dokumen ini menjelaskan cara templat **dimaksudkan** menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03 dan PRD-01; kebijakan yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, dan untuk yang bertanda itu jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus engine E3 dan PRD-11. Masukan (`masukan/`) sudah ditetapkan; kebijakan ini menerangkan cara menghitung dari masukan itu.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan produk, produk ikutan, gabah, dan gandum adalah **kg**; kemasan dihitung per sak (lembar); listrik dalam kWh; bahan bakar pengering dalam satuan bahan bakar. Harga dan tarif per satuan berarti per kg (atau per sak, per kWh, per satuan bahan bakar, per jam). Unit dan jam boleh pecahan. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga jual, harga bahan, dan tarif jasa adalah harga **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03 Nilai bulan berikut di bulan terakhir.** Beberapa target stok memakai arus bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral).

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur. Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan (mis. Minggu).
Input: L1.1.HARI_LIBUR.

**K-06 Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians produksi dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah yang diisi di Januari sudah berlaku penuh di Januari. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), semua pool overhead pabrik tunai dasar dan tarif pool (K-29, K-29a), dan harga energi proses (K-28).
- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian, tarif borongan (K-52), dan biaya per shift tambahan (K-22a).
- Tidak diindeks (nilai nominal bulan itu): harga jual, harga bahan (harga gabah, gandum, dan kemasan, serta persen refraksi), harga jual produk ikutan, ongkos kirim per kg, listing, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume jual (SKEN_VOL); harga jual daftar dan harga jual produk ikutan (SKEN_HARGA); harga bahan sesudah refraksi (SKEN_BAHAN); harga energi proses dan pool listrik pabrik, baik bagian dasar maupun bagian bertarif (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, tarif borongan, dan biaya per shift tambahan (SKEN_UPAH).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09 Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD dikonversi dengan kurs bulan itu (di PRD-11 kosong). Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada skenario dasar seluruhnya kosong.
Input: L1.1.KURS, L2.E3.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

## B. Penjualan dan pendapatan (engine E3)

**K-10 Pengakuan pendapatan.** Pendapatan diakui pada bulan beras atau tepung dikirim ke pelanggan. Tidak ada pendapatan diterima di muka, konsinyasi, atau kontrak menurut progres. Volume jual per produk × kanal (kg) = input volume × (1 + skenario volume). Pendapatan kotor = volume jual × harga daftar × (1 + skenario harga). Harga daftar per produk × kanal diisi langsung di engine (Rp per kg, tanpa PPN, tidak diindeks). Pasangan produk × kanal yang volumenya kosong tidak menghasilkan pendapatan.
Input: L2.E3.VOL_JUAL, L2.E3.HARGA.

**K-11 Potongan dagang.** Persen dari pendapatan kotor, per produk × kanal, dipotong di faktur. Mengurangi pendapatan dan dasar PPN.
Input: L2.E3.DISKON_PCT.

**K-12 Klaim pelanggan.** Persen dari pendapatan kotor (bukan dari pendapatan sesudah potongan). Mengurangi pendapatan dan dasar PPN pada bulan penjualan. Di masukan ini hanya kanal ritel modern yang punya klaim.
Input: L2.E3.KLAIM_PCT.

**K-13 Retur.** Retur = persen retur × (pendapatan kotor − potongan dagang), diakui pada bulan penjualan, mengurangi pendapatan dan dasar PPN. Barang retur dianggap rusak dan **tidak** kembali ke persediaan; beban pokok tetap dihitung dari volume yang dikirim. Tidak ada biaya penanganan retur di paket ini.
Input: L2.E3.RETUR_PCT. L2.E3.BEBAN_JUAL_LAIN kosong.

**K-14 Pendapatan neto.** Per produk × kanal = kotor − potongan − klaim − retur. Pendapatan neto per kanal (jumlah atas kedua produk) adalah dasar piutang, PPN keluaran, dan komisi.

**K-15 Penjualan produk ikutan.** Lima produk ikutan (sekam, menir, dedak, beras patah, bran dan pollard) terbentuk di proses (K-23a) dan dijual dari persediaannya (K-23b). Pendapatannya = kg produk ikutan terjual × harga jual produk ikutan bulan itu × (1 + skenario harga), disajikan sebagai bagian pendapatan bersih ("penjualan produk sampingan"), dianggap tunai (tanpa piutang), dan dikenai PPN keluaran penuh pada tarif umum (tanpa porsi kena PPN kanal). Harga menir, dedak, dan beras patah berubah di Maret; harga sekam dan bran dan pollard tetap.
Beban olah dan jual produk ikutan = pendapatan produk ikutan × persen biaya olah dan jual jenis itu. Beban ini disajikan di beban penjualan (K-44), kena PPN masukan, dan masuk utang lain-lain.
Input: L3.PRD11.HARGA_IKUTAN_L3 (per jenis dan per bulan; mengisi L2.E3.HARGA_IKUTAN, jangan mengisi L2.E3.HARGA_IKUTAN), L3.PRD11.BIAYA_OLAH_IKUTAN (per jenis; mengisi L2.E3.BIAYA_IKUTAN_PCT, jangan mengisi L2.E3.BIAYA_IKUTAN_PCT).

**K-16 Pendapatan total.** Pendapatan bersih di laporan = jumlah pendapatan neto semua produk dan kanal + penjualan produk ikutan. Tidak ada kanal internal (porsi penjualan internal kosong), jadi tidak ada eliminasi.
Input: L2.E3.PORSI_INTERNAL (kosong).

**K-17 Blok engine yang tidak dipakai bisnis ini.** Kontrak menurut progres, royalti dan iuran, cukai dan pita, pajak rokok, PPN berbasis harga eceran, cadangan penurunan nilai barang jadi, kemasan beredar dan jaminannya, aset tetap dan provisi yang dikelola engine, hak ambil-atau-bayar bahan, harga bahan dalam USD, tarif borongan per produk, bahan kembali ke proses (rework), selisih pemakaian bahan, dan tanda "produk tidak melalui tahap": semuanya netral karena inputnya kosong. Bila tanda "tidak melalui tahap" diisi YA untuk suatu produk dan tahap, produk itu tidak masuk tahap tersebut (kg masuk, jam, energi, dan produk ikutan tahap itu nol) dan rendemennya di tahap itu dianggap 1. Di paket ini kedua produk melewati kelima tahap (tepung juga lewat pembersihan dan tempering).
Input: L2.E3.NILAI_KONTRAK, L2.E3.PCT_SELESAI, L2.E3.BEBAN_ROYALTI, L2.E3.HARI_BAYAR_ROYALTI, L2.E3.PUNGUT_TARIF, L2.E3.PUNGUT_PAJAK_PCT, L2.E3.PUNGUT_PORSI_KELUAR, L2.E3.PUNGUT_RUSAK_PCT, L2.E3.PUNGUT_DIO_PITA, L2.E3.PUNGUT_TUNDA_PCT, L2.E3.PUNGUT_HARI_TUNDA, L2.E3.PUNGUT_JAMINAN_PCT, L2.E3.PUNGUT_REFUND_PCT, L2.E3.PPN_HT_HJE, L2.E3.PPN_HT_TARIF, L2.E3.CAD_NRV_UNIT, L2.E3.KEMASAN, L2.E3.KEM_HARGA, L2.E3.KEM_BELI, L2.E3.KEM_KELUAR, L2.E3.KEM_KEMBALI_PCT, L2.E3.KEM_HILANG_PCT, L2.E3.KEM_PUTARAN, L2.E3.KEM_JAMINAN_UNIT, L2.E3.CAPEX_ASET_LAIN, L2.E3.DEPLESI_ASET_LAIN, L2.E3.BEBAN_PROVISI, L2.E3.AKRESI_LAIN, L2.E3.REALISASI_PROVISI, L2.E3.BAYAR_HAK_BAHAN, L2.E3.PAKAI_HAK_BAHAN, L2.E3.HANGUS_HAK_BAHAN, L2.E3.HARGA_USD, L2.E3.TARIF_BORONG_PRODUK, L2.E3.REWORK_PCT, L2.E3.SELISIH_PAKAI, L2.E3.TIDAK_LEWAT.
Saldo awal (nol): L2.E3.SALDO_ASET_LAIN, L2.E3.SALDO_PROVISI_LAIN, L2.E3.SALDO_UTANG_ROYALTI, L2.E3.SALDO_ASET_KONTRAK, L2.E3.SALDO_LIAB_KONTRAK, L2.E3.PITA_STOK_UNIT, L2.E3.PITA_SALDO, L2.E3.CUKAI_JADI_SALDO, L2.E3.UTANG_CUKAI, L2.E3.UTANG_PAJAK_ROKOK, L2.E3.CAD_NRV, L2.E3.KEM_PASAR, L2.E3.KEM_MILIK, L2.E3.SALDO_KEMASAN, L2.E3.SALDO_JAMINAN, L2.E3.SALDO_HAK_BAHAN.

---

## C. Kapasitas, rendemen, dan rencana produksi

**K-20 Jam tersedia (shift dasar).** Jam tersedia per tahap = hari kerja (K-05) × jumlah shift × jam per shift × jumlah lini × (1 − persen henti tahap itu).
Input: L2.E3.SHIFT, L2.E3.JAM_SHIFT, L2.E3.LINI, L3.PRD11.HENTI_TAHAP (mengisi L2.E3.HENTI_PCT; jangan mengisi L2.E3.HENTI_PCT).
Input yang hanya dipakai pembanding kapasitas dan cek jumlah orang (tidak memengaruhi laporan): kapasitas input per jam per lini (kg per jam, diisi di engine untuk kelima tahap), orang per lini, dan jumlah pekerja harian: L2.E3.KAP_JAM, L2.E3.ORANG_PER_LINI, L2.E3.HC_HARIAN.

**K-21 Alur massa antartahap dan rendemen.** Lima tahap berurutan dari hulu ke hilir: pembersihan dan pengeringan, pecah kulit atau tempering, penyosohan atau penggilingan roller, sortasi dan grading, pengemasan. Rendemen suatu tahap = kg keluar bagus ÷ kg masuk tahap itu. Kg keluar tahap = kg masuk × rendemen tahap. Kg keluar tahap terakhir = volume produksi (kg barang jadi, K-23). Karena itu kg masuk tahap s = volume produksi ÷ hasil kali rendemen semua tahap dari s sampai tahap terakhir (termasuk s). Kg masuk tahap pertama (pembersihan dan pengeringan) disebut **input produksi** (gabah atau gandum masuk lini).
Rendemen per produk per tahap, semuanya per kg masuk tahap itu:
- pembersihan dan pengeringan: 1 − susut pengeringan (untuk tepung: susut pembersihan gandum);
- pecah kulit atau tempering: diisi langsung (tepung = 1);
- penyosohan atau penggilingan roller: rendemen giling, diisi langsung;
- sortasi dan grading: porsi beras kepala (untuk tepung: porsi tepung grade utama), diisi langsung;
- pengemasan: (1 − reject kemas) ÷ (1 + kelebihan berat isi terhadap label).

Rendemen **tidak** dikurangi porsi produk ikutan: porsi produk ikutan (K-23a) adalah angka terpisah, dan selisih 1 − rendemen − jumlah porsi produk ikutan tahap itu adalah susut tak terpakai (hanya memo). Rendemen yang tidak diisi dianggap 1.
Input: L3.PRD11.SUSUT_KERING (Maret naik untuk beras), L3.PRD11.REND_PECAH, L3.PRD11.REND_GILING, L3.PRD11.PORSI_KEPALA, L3.PRD11.REJECT_KEMAS, L3.PRD11.SELISIH_ISI (semuanya, langsung atau lewat rendemen tahap, mengisi L2.E3.REND_PCT; jangan mengisi L2.E3.REND_PCT).
Rendemen pengeringan dan rendemen kemas tercantum sebagai pos rinci L3.PRD11.REND_KERING dan L3.PRD11.REND_KEMAS.

**K-22 Jam mesin, jam orang, utilisasi.** Jam mesin per tahap = jumlah atas produk dari kg **masuk** tahap × jam mesin per kg masuk. Jam orang dihitung dengan cara yang sama memakai jam orang per kg masuk. Utilisasi tahap = jam mesin ÷ jam tersedia **shift dasar** (K-20); nilainya boleh di atas 1; tahap dengan jam tersedia nol berutilisasi nol. Utilisasi penentu = utilisasi tertinggi di antara kelima tahap (di masukan ini tahap pembersihan dan pengeringan di ketiga bulan; di Maret di atas 1). Jam mesin dan jam orang **per produk** = jumlah atas kelima tahap.
Input: L3.PRD11.JAM_KERING (pengeringan; beras berubah di Maret), L3.PRD11.JAM_PECAH, L3.PRD11.JAM_GILING, L3.PRD11.JAM_SORTASI (masing-masing mengisi L2.E3.JAM_MESIN_UNIT tahapnya), L2.E3.JAM_MESIN_UNIT (diisi langsung hanya untuk pengemasan), L3.PRD11.JAM_ORANG_TAHAP (semua tahap; mengisi L2.E3.JAM_ORANG_UNIT; jangan mengisi L2.E3.JAM_ORANG_UNIT).

**K-22a Shift tambahan.** Tiap tahap boleh punya shift cadangan (di paket ini hanya tahap pembersihan dan pengeringan: satu shift). Jam mesin per shift = hari kerja × jam per shift × jumlah lini × (1 − persen henti), yaitu jam satu shift. Kekurangan jam = max(0; jam mesin dibutuhkan − jam tersedia shift dasar). Shift tambahan yang dibuka = min(shift cadangan; kekurangan jam ÷ jam mesin per shift, **dibulatkan ke atas ke bilangan bulat**). Bila shift cadangan kosong, tidak ada shift yang dibuka. Jam tersedia termasuk shift tambahan = jam tersedia shift dasar + shift dibuka × jam mesin per shift (hanya untuk cek kapasitas).
Biaya shift tambahan tahap = shift dibuka × biaya per shift per bulan × indeks upah × (1 + skenario upah). Biaya ini bukan per kg: ia melompat saat shift dibuka. Biaya ini **tidak** termasuk upah harian dan borongan engine (K-33); ia baru ditambahkan pada upah harian dan borongan kelompok LANGSUNG di lapis umum (K-52), ikut dasar utang gaji (K-56), tidak menambah dasar BPJS, dan ikut dialokasikan ke produk bersama seluruh biaya SDM langsung (K-33). Shift tambahan **tidak** mengubah utilisasi (K-22) dan faktor serap (K-31).
Pada masukan ini jam mesin pengeringan di Januari dan Februari di bawah jam tersedia shift dasar (tidak ada shift dibuka); di Maret jam mesin pengeringan melebihi jam tersedia shift dasar, sehingga **satu** shift tambahan dibuka di tahap itu dan biaya shiftnya timbul di Maret saja.
Input: L2.E3.SHIFT_CADANGAN, L2.E3.BIAYA_SHIFT_DASAR.

**K-23 Rencana barang jadi.** Target stok akhir barang jadi (kg) = volume jual produk bulan berikut (semua kanal, K-03) × hari stok barang jadi ÷ hari kalender **bulan itu**. Kg dihapus (susut opname) = stok barang jadi awal bulan × persen susut opname. Volume produksi = volume jual + target stok akhir + kg dihapus − stok awal, minimal nol. Stok akhir = stok awal + produksi − jual − dihapus.
Input: L3.PRD11.HARI_STOK_JADI (mengisi L2.E3.DIO_JADI), L3.PRD11.SUSUT_OPNAME (mengisi L2.E3.PENGHAPUSAN_PCT). Jangan mengisi L2.E3.DIO_JADI dan L2.E3.PENGHAPUSAN_PCT.
Saldo awal: L2.E3.STOK_JADI_UNIT.

**K-23a Produk ikutan terbentuk dan kreditnya.** Produk ikutan terbentuk = kg masuk tahap asalnya × porsi produk ikutan per kg masuk tahap itu:
- sekam: tahap pecah kulit atau tempering (hanya beras);
- menir dan dedak: tahap penyosohan atau penggilingan roller (hanya beras);
- bran dan pollard: tahap penyosohan atau penggilingan roller (hanya tepung);
- beras patah: tahap sortasi dan grading (hanya beras).

Porsi yang tidak diisi untuk suatu produk bernilai nol. Jumlah per jenis = jumlah atas produk.
Nilai realisasi neto (NRV) per kg produk ikutan = harga jual produk ikutan bulan itu × (1 + skenario harga) × (1 − persen biaya olah dan jual jenis itu).
Produk ikutan dinilai pada NRV saat terbentuk: nilai masuk persediaan produk ikutan = kg terbentuk × NRV. Jumlah yang sama **mengurangi** biaya produksi produk utama asalnya (kredit produk ikutan per produk = jumlah atas jenis dari kg terbentuk asal produk itu × NRV jenis itu).
Input: L3.PRD11.KOEF_SEKAM, L3.PRD11.KOEF_MENIR, L3.PRD11.KOEF_DEDAK, L3.PRD11.KOEF_BRAN, L3.PRD11.KOEF_PATAH (masing-masing mengisi L2.E3.KOEF_IKUTAN jenis dan tahapnya; jangan mengisi L2.E3.KOEF_IKUTAN), L3.PRD11.HARGA_IKUTAN_L3, L3.PRD11.BIAYA_OLAH_IKUTAN.

**K-23b Persediaan dan penjualan produk ikutan.** Per jenis: target stok akhir (kg) = kg terbentuk bulan berikut (K-03) × hari stok produk ikutan jenis itu ÷ hari kalender bulan itu. Kg terjual = max(0; stok awal + kg terbentuk − target stok akhir). Stok akhir = stok awal + terbentuk − terjual.
Metode rata-rata tertimbang bulanan per jenis: nilai rata-rata per kg = (saldo Rp awal + nilai masuk bulan itu) ÷ (stok awal + kg terbentuk); nol bila pembaginya nol. Beban pokok produk ikutan = kg terjual × nilai rata-rata. Saldo akhir Rp = saldo awal + nilai masuk − beban pokok produk ikutan. Beban pokok produk ikutan masuk beban pokok penjualan (K-37). Pendapatannya di K-15 memakai harga jual penuh, bukan NRV.
Input: L2.E3.DIO_IKUTAN.
Saldo awal: L2.E3.STOK_IKUTAN_UNIT, L2.E3.SALDO_IKUTAN.

---

## D. Bahan dan energi

**K-24 Pemakaian bahan.** Dua jalur, dijumlahkan per produk × bahan:
- bahan pokok: input produksi (kg masuk pembersihan dan pengeringan, K-21) × kg bahan per kg masuk tahap pertama. Beras hanya memakai gabah dan tepung hanya memakai gandum (sel produk × bahan lain kosong, jadi nol). Di masukan ini kedua angka = 1, jadi pemakaian gabah = input produksi beras dan pemakaian gandum = input produksi tepung;
- kemasan (sak): volume produksi (kg barang jadi) × sak per kg barang jadi. Sak per kg = (1 + persen sak rusak dan terbuang) ÷ isi bersih per sak (5 kg untuk beras, 25 kg untuk tepung); nol bila isi per sak nol. Pos rinci L3.PRD11.KEMASAN_KG.

Pemakaian per bahan = jumlah atas produk. Satuan: kg untuk gabah dan gandum, sak (lembar) untuk kemasan. Rework dan selisih pemakaian kosong (K-17), jadi tidak mengubah pemakaian.
Input: L3.PRD11.RESEP_GABAH, L3.PRD11.RESEP_GANDUM (mengisi L2.E3.RESEP_MASUK pasangan masing-masing), L3.PRD11.ISI_SAK, L3.PRD11.SAK_RUSAK (lewat sak per kg mengisi L2.E3.RESEP_KELUAR untuk kemasan). Jangan mengisi L2.E3.RESEP_MASUK dan L2.E3.RESEP_KELUAR.

**K-25 Harga gabah, gandum, dan kemasan.** Harga bahan per satuan (tanpa PPN, tidak diindeks):
- gabah: harga per kg bayar ÷ (1 − refraksi gabah) × (1 + skenario bahan). Refraksi dan harga gabah berubah per bulan (Maret: harga turun, refraksi naik);
- gandum: harga per kg bayar ÷ (1 − refraksi gandum) × (1 + skenario bahan);
- kemasan: harga per sak × (1 + skenario bahan); tanpa refraksi.

Bila (1 − refraksi) nol, harga nol. Kg pemakaian, pembelian, dan stok bahan adalah kg **bersih** sesudah refraksi; refraksi tidak dicatat sebagai pemakaian. Bahan bakar pengering bukan bagian harga gabah; ia energi proses (K-28).
Input: L3.PRD11.HARGA_GABAH, L3.PRD11.HARGA_GANDUM, L3.PRD11.HARGA_KARUNG (mengisi L2.E3.HARGA_LOKAL bahan masing-masing), L3.PRD11.REFRAKSI_GABAH, L3.PRD11.REFRAKSI_GANDUM (mengisi L2.E3.REFAKSI_PCT bahan masing-masing). Jangan mengisi L2.E3.HARGA_LOKAL dan L2.E3.REFAKSI_PCT. L2.E3.HARGA_USD kosong (K-17); L1.1.KURS tidak dipakai.
Harga gabah dan gandum bersih juga tercantum sebagai memo lapis khusus; nilainya sama dengan harga bahan di atas.

**K-26 Pembelian bahan.** Target stok akhir bahan = pemakaian bahan bulan berikut (K-03) × hari stok bahan ÷ hari kalender bulan itu. Pembelian (satuan) = pemakaian + target stok akhir − stok awal, minimal nol. Pembelian (Rp) = pembelian satuan × harga bahan bulan itu (K-25). Hari stok gabah naik di Maret (stok panen).
Input: L2.E3.DIO_BAHAN (diisi langsung per bahan dan per bulan).

**K-27 Metode biaya bahan: rata-rata tertimbang bulanan.** Harga rata-rata bulan itu = (saldo Rp awal + pembelian Rp) ÷ (stok satuan awal + pembelian satuan); nol bila pembaginya nol. Pemakaian Rp = pemakaian satuan × harga rata-rata. Saldo akhir Rp = saldo awal + pembelian − pemakaian. Biaya bahan per produk = pemakaian produk itu × harga rata-rata bahan.
Saldo awal: L2.E3.STOK_UNIT, L2.E3.SALDO_BAHAN.

**K-28 Energi proses.** Dibebankan langsung ke produk sebagai biaya variabel, tidak lewat pool: kg **masuk** tahap × pemakaian energi per kg masuk × harga energi × indeks inflasi × (1 + skenario energi), dijumlah atas tahap dan jenis energi. Di paket ini:
- listrik di kelima tahap untuk kedua produk; listrik tahap penyosohan atau penggilingan roller dari lapis khusus, tahap lain diisi langsung di engine;
- bahan bakar pengering di tahap pembersihan dan pengeringan, hanya beras (tepung kosong, jadi nol).

Input: L3.PRD11.LISTRIK_GILING (mengisi L2.E3.ENERGI_UNIT listrik tahap roller), L3.PRD11.BBM_KERING (mengisi L2.E3.ENERGI_UNIT bahan bakar pengering tahap pengeringan), L2.E3.ENERGI_UNIT (sel listrik tahap pengeringan, pecah kulit, sortasi, dan pengemasan), L3.PRD11.HARGA_ENERGI_L3 (mengisi L2.E3.HARGA_ENERGI; jangan mengisi L2.E3.HARGA_ENERGI).

---

## E. Upah langsung dan overhead pabrik

**K-29 Pool overhead pabrik.** Sepuluh pool, dengan sifat dan basis alokasi:

| No | Pool | Isi | Sifat | Basis alokasi |
|---|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) | SEMI | jam orang |
| 2 | Staf pabrik | Biaya SDM kelompok STAF_PABRIK | TETAP | jam orang |
| 3 | Penyusutan pabrik | Penyusutan aset tetap dan aset hak guna bertujuan PABRIK | TETAP | jam mesin |
| 4 | Listrik pabrik | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | jam mesin |
| 5 | Air dan utilitas | Bagian dasar: dasar × indeks inflasi | SEMI | jam mesin |
| 6 | Pemeliharaan mesin | Bagian dasar: dasar × indeks inflasi | SEMI | jam mesin |
| 7 | Pemeliharaan bangunan | Dasar × indeks inflasi | TETAP | luas per produk |
| 8 | Rumah tangga pabrik | Dasar × indeks inflasi | TETAP | jam orang |
| 9 | Mutu, laboratorium, sanitasi | Dasar × indeks inflasi | TETAP | volume produksi (kg jadi) |
| 10 | Asuransi pabrik | Dasar × indeks inflasi | TETAP | jam mesin |

Pool 1–3 dikalikan porsi biaya bersama engine; porsi itu 1 karena paket hanya berisi satu engine. Jam orang, jam mesin, dan volume produksi per produk menurut K-22 dan K-23. Penyusutan pabrik memuat lini penggilingan, pengering gabah baru (mulai Februari), dan aset hak guna gudang gabah (mulai Februari).
Input: L2.E3.POOL_LISTRIK_DASAR, L2.E3.POOL_AIR_DASAR, L2.E3.POOL_PEML_MESIN_DASAR, L2.E3.POOL_PEML_BANG_DASAR, L2.E3.POOL_RT_PABRIK_DASAR, L2.E3.POOL_MUTU_DASAR, L2.E3.POOL_ASURANSI_PABRIK_DASAR, L2.E3.LUAS_PRODUK, L2.E3.PORSI_BERSAMA (= 1).

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 punya tarif per jam mesin, pada harga awal; ketiganya diisi di paket ini. Bagian mengikuti kegiatan pool itu = tarif × jumlah jam mesin semua produk dan semua tahap bulan itu (K-22) × indeks inflasi, dan untuk listrik juga × (1 + skenario energi). Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk overhead pabrik tunai, dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke produk menurut porsi jam mesin produk terhadap jumlah jam mesin semua produk, seluruhnya variabel, tanpa faktor serap. Ia menambah overhead per produk (K-34).

Input: L2.E3.POOL_LISTRIK_TARIF, L2.E3.POOL_AIR_TARIF, L2.E3.POOL_PEML_MESIN_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (untuk pool 4–6: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap. Di paket ini porsi variabel diisi untuk SDM tidak langsung, listrik pabrik, air dan utilitas, pemeliharaan mesin, dan mutu dan sanitasi.
Input: L2.E3.POOL_VAR_PCT.

**K-31 Kapasitas normal dan beban kapasitas menganggur (PSAK 202).** Faktor serap = min(1; utilisasi penentu ÷ utilisasi kapasitas normal). Utilisasi penentu memakai jam tersedia **shift dasar** (K-22), walaupun shift tambahan dibuka. Bagian tetap yang diserap ke produk = bagian tetap × faktor serap. Bagian tetap yang tidak terserap langsung dibebankan sebagai "Beban kapasitas menganggur" di beban pokok penjualan bulan itu, tidak masuk persediaan. Selain itu, bila jumlah basis alokasi suatu pool atas semua produk bernilai nol, bagian variabel dan bagian tetap terserap pool itu juga masuk beban kapasitas menganggur (di masukan ini tidak terjadi). Di masukan ini faktor serap di bawah 1 hanya di Januari; Februari dan Maret faktor serap = 1 dan beban kapasitas menganggur nol.
Input: L3.PRD11.KAP_NORMAL_L3 (mengisi L2.E3.KAP_NORMAL; jangan mengisi L2.E3.KAP_NORMAL).

**K-32 Urutan dan cara alokasi overhead.**
1. Kumpulkan sepuluh pool (K-29; untuk pool 4–6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke produk menurut porsi basis produk itu terhadap jumlah basis semua produk (jam orang per produk, jam mesin per produk, luas per produk, atau kg jadi per produk).
5. Tambahkan bagian mengikuti kegiatan per produk (K-29a).

Tidak ada alokasi bertahap antarpool. Energi proses dan upah langsung tidak masuk pool.

**K-33 Upah langsung.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan, upah harian dan borongan termasuk biaya shift tambahan, THR, bonus, BPJS) × porsi biaya bersama dialokasikan ke produk menurut porsi jam orang produk (semua tahap) terhadap jumlah jam orang semua produk. Tidak ada penelusuran langsung per tahap, dan tidak terkena faktor serap.
Upah harian dan borongan **engine** (pos rinci L2.E3.UPAH_VARIABEL) = (jam orang di tahap berbasis JAM × tarif jam harian + kg **keluar** tahap berbasis BORONG × tarif borongan tahap itu) × indeks upah × (1 + skenario upah). Pos ini **tidak** memuat biaya shift tambahan; biaya shift baru ditambahkan di lapis umum (K-52). Basis upah tiap tahap: pembersihan dan pengeringan JAM, pecah kulit atau tempering BULANAN, penyosohan atau penggilingan roller BULANAN, sortasi dan grading JAM, pengemasan BORONG (kg keluar pengemasan = volume produksi).
Input: L2.E3.BASIS_UPAH, L2.E3.TARIF_BORONG, L1.9.TARIF_JAM_HARIAN, L3.PRD11.JAM_ORANG_TAHAP.

**K-34 Biaya produksi dan barang dalam proses.** Biaya produksi produk bulan itu = biaya bahan (K-27) + upah langsung (K-33) + energi proses (K-28) + overhead per produk (alokasi pool + bagian mengikuti kegiatan) − kredit produk ikutan (K-23a). Upah langsung, energi proses, dan overhead per produk bersama-sama disebut **biaya konversi** (dipakai untuk akun TB BIAYA_DISERAP, bagian O). Saldo akhir barang dalam proses (Rp) = biaya produksi bulan itu × hari WIP produk ÷ hari kalender bulan itu. WIP tidak dilacak dalam kg. Biaya selesai = biaya produksi + WIP awal − WIP akhir (− varians, nol pada bulan BP).
Input: L2.E3.HARI_WIP.
Saldo awal: L2.E3.SALDO_WIP.

**K-35 Barang jadi: rata-rata tertimbang bulanan.** Biaya per kg = (saldo barang jadi awal Rp + biaya selesai) ÷ (stok barang jadi awal + volume produksi); nol bila pembaginya nol. Beban pokok produk = volume jual (dikirim, semua kanal) × biaya per kg. Susut opname = kg dihapus × biaya per kg, dibebankan ke "Beban pokok – afkir dan kedaluwarsa". Saldo akhir = saldo awal + biaya selesai − beban pokok − susut opname.
Saldo awal: L2.E3.SALDO_JADI.

**K-36 Varians produksi.** Pada bulan BP varians nol.
Input: L2.E3.COGM_GL, L2.E3.COGM_KARTU, L2.E3.PAKAI_GL, L2.E3.SUSUT_UKUR (kosong pada bulan BP).

**K-37 Beban pokok penjualan di laporan.** Jumlah beban pokok kedua produk + beban kapasitas menganggur + susut opname barang jadi + beban pokok produk ikutan terjual (K-23b) + varians (nol) + pos blok yang tidak dipakai (nol, K-17).

**K-38 Lingkup engine.** Paket hanya berisi engine E3, jadi tidak ada penjualan internal, eliminasi, atau pembagian biaya bersama antar-engine: porsi biaya bersama = 1 dan porsi penjualan internal kosong. Kanal `c` engine dipakai bersama oleh lapis umum (piutang, porsi kena PPN, cadangan kerugian, komisi, pengiriman, listing).

---

## F. Beban penjualan

**K-40† Pengiriman.** Volume jual (kg dikirim per kanal, semua produk, sesudah skenario volume, sebelum retur) × ongkos kirim per kg kanal itu. Tidak diindeks. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.KIRIM_UNIT.

**K-41 Komisi.** Pendapatan neto kanal × persen komisi kanal itu. Dibayar tunai di bulan yang sama, tanpa PPN masukan dan tanpa utang.
Input: L1.8.KOMISI_PCT.

**K-42 Promosi.** Dasar promosi × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.PROMOSI_DASAR.

**K-43 Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Pengiriman + komisi + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL + beban kerugian piutang (K-90) + beban olah dan jual produk ikutan (K-15) + beban penjualan khusus engine (kosong). Beban olah dan jual produk ikutan kena PPN masukan dan masuk utang lain-lain. Tidak ada biaya retur.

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

**K-50 Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG, TIDAK_LANGSUNG, STAF_PABRIK, JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di PRD-11). Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52. Kebutuhan operator per tahap dan jumlah pekerja harian hanya dipakai cek jumlah orang.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = (jam orang di tahap berbasis JAM (K-22) × tarif jam harian + kg **keluar** tahap berbasis BORONG × tarif borongan tahap itu) × indeks upah × (1 + skenario upah), yaitu upah harian dan borongan engine (K-33), **ditambah biaya shift tambahan (K-22a)**. Di paket ini tahap JAM adalah pembersihan dan pengeringan serta sortasi dan grading, dan tahap BORONG adalah pengemasan (kg keluar pengemasan = volume produksi). Biaya shift tambahan timbul di Maret. Tarif borongan per produk kosong; bila diisi, selisihnya terhadap tarif tahap ditambahkan per kg keluar produk itu. Tahap berbasis BULANAN tidak menimbulkan upah harian; pekerjanya dibayar lewat gaji bulanan kelompok LANGSUNG.
Input: L2.E3.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN, L2.E3.TARIF_BORONG, L2.E3.TARIF_BORONG_PRODUK (kosong).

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

**K-58 Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian/borongan + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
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

**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka. Aset hak guna awal sama besar.
- Pada bulan mulai: aset hak guna dan liabilitas bertambah sebesar nilai itu, pembayaran pertama langsung mengurangi liabilitas, dan bunga bulan itu nol.
- Bulan berikutnya: bunga = saldo liabilitas akhir bulan lalu × tarif ÷ 12; liabilitas akhir = awal + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa, dengan tujuan yang sama seperti K-62.
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Nilai kini dihitung ulang setiap bulan dari pembayaran sewa yang diisi bulan itu; karena itu pembayaran sewa diisi sama setiap bulan sejak bulan mulai, dan penyusutan hak guna bulan itu = nilai kini tersebut ÷ masa sewa (mulai bulan mulai sewa). Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka biaya dibayar di muka diamortisasi garis lurus mulai Januari: cicilan bulanan = saldo pembuka ÷ masa manfaat yang diisi, atau ÷ sisa masa saldo awal bila sisa masa itu diisi (di sini kosong); cicilan tidak melebihi sisa saldo pembuka yang belum diamortisasi, sehingga berhenti saat saldo pembuka habis.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead pabrik tunai pool 4–10, termasuk bagian mengikuti kegiatan pool 4–6 (K-29a), + energi proses) bulan itu × hari akrual ÷ hari kalender. Pembelian bahan tidak masuk dasar akrual. Akrual tanpa PPN. Lihat juga K-92: hari akrual dan hari utang lain-lain adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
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

**K-80† PPN keluaran.** Terutang pada bulan penjualan. Dasar = pendapatan neto per kanal (setelah potongan, klaim, retur) × porsi kena PPN kanal itu, ditambah penjualan produk ikutan (K-15, seluruhnya kena PPN). Porsi kena PPN diisi per kanal saja dan berlaku untuk kedua produk di kanal itu; di masukan ini porsinya di bawah 1 di ketiga kanal. PPN keluaran = dasar × tarif PPN.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bahan (K-26) + dasar pembelian non-bahan + belanja modal. Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead pabrik tunai (pool 4–10) + energi proses + pengiriman + promosi + listing + beban olah dan jual produk ikutan (K-15). Overhead pabrik tunai mencakup bagian dasar dan bagian bertarif pool 4–6 (K-29a). PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan. Satu porsi berlaku untuk semua jenis pembelian.

Tidak masuk dasar PPN masukan: gaji, upah, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96); saldo lebih bayar tidak dipindah ke aset. Di masukan ini saldo PPN akhir Februari lebih bayar (negatif), sehingga setoran Maret nol dan saldo itu dikompensasikan di Maret.

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Jadi beban bulanan bisa negatif bila laba kumulatif turun. Koreksi fiskal positif menambah penghasilan kena pajak. Rugi fiskal awal adalah angka tetap untuk setahun.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96); tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi; tidak ada liabilitas pajak tangguhan tersendiri.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86 PPh final.** Tidak ada penghasilan final di PRD-11 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = pendapatan neto kanal bulan itu (K-14) × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Piutang termasuk PPN; penjualan produk ikutan tidak menimbulkan piutang. Cadangan kerugian kanal = saldo piutang kanal × persen cadangan. Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (disajikan di beban penjualan). Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91 Utang usaha bahan.** Saldo = pembelian bahan bulan itu × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92 Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.

**K-93 Uang muka.** Uang muka pelanggan (per kanal) dan uang muka pemasok diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Uang muka pelanggan tidak dikenai PPN dalam model.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Persediaan = saldo bahan (K-27) + barang dalam proses (K-34) + barang jadi (K-35, semua produk) + persediaan produk ikutan (K-23b), dikurangi cadangan penurunan nilai (nol).

**K-95† Aset modal kerja.** (Piutang dana talangan tidak dipakai di PRD-11; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (nol) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol). **PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96).

**K-96† Liabilitas modal kerja.** Utang usaha bahan + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain engine (nol). Saldo PPN atau PPh yang lebih bayar masuk sebagai angka negatif dan mengurangi pos ini.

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
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap + aset dalam penyelesaian + aset hak guna + saldo pajak tangguhan neto (**bertanda**, K-85; saldo negatif mengurangi jumlah aset) + aset tetap, investasi, dan kas dibatasi yang dikelola engine (nol) + kas dibatasi lain dan nilai wajar derivatif (nol, K-68).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset
  - − kenaikan aset modal kerja (K-95, termasuk persediaan bahan, WIP, barang jadi, dan produk ikutan, piutang neto, dan biaya dibayar di muka)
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

## O. Pos memo, isi akun TB laba rugi, dan definisi pos rinci

### O.1 Engine dan lapis khusus PRD-11 yang tidak memengaruhi laporan
Pos berikut adalah memo, analisis, atau cek, dan tidak masuk KUNCI kecuali yang tercantum di `POS-RINCI.csv`:
- di engine: susut tak terpakai per tahap, kapasitas input per bulan (shift dasar dan termasuk shift tambahan), kebutuhan operator (termasuk operator shift tambahan) dan jam orang tersedia, tahap penentu (nama), harga bersih per kg, margin per kg dan margin kotor per produk, bagian variabel beban pokok (HPP variabel), upah variabel dan overhead variabel per produk, jam mesin per shift dan kekurangan jam, jam tersedia termasuk shift tambahan, dan semua cek (rendemen, kapasitas mesin, kapasitas input, jam orang, kredit produk ikutan, mutasi bahan, mutasi barang jadi, mutasi produk ikutan, alokasi habis, neraca massa);
- di lapis 1: analisis biaya variabel dan tetap (kontribusi, titik impas, tingkat leverage operasi, batas aman) dan cek jumlah orang;
- di lapis khusus:
  - harga gabah dan gandum bersih per kg (sama dengan harga bahan K-25);
  - biaya per kg gabah kering giling: (biaya bahan gabah produk itu + **seluruh** energi proses produk itu, semua tahap) ÷ kg keluar tahap pembersihan dan pengeringan; nol bila kg keluar itu nol. Untuk tepung bagian bahannya nol karena tepung tidak memakai gabah;
  - spread giling: harga jual bersih per kg − (jumlah atas bahan dari kg bahan per kg masuk tahap pertama × harga bahan) ÷ rendemen tahap penyosohan atau penggilingan roller saja (nol bila rendemen itu nol);
  - biaya beras atau tepung per kg = biaya produksi ÷ volume produksi;
  - harga jual, biaya, margin, bahan, upah, dan kredit produk ikutan per kg barang jadi; rendemen kumulatif = volume produksi ÷ input produksi; utilisasi tahap penentu (sama dengan engine);
  - modal kerja persediaan jadi = hari stok jadi × biaya per kg × volume jual ÷ hari kalender (memo; bukan saldo barang jadi di neraca);
  - loss tak terjelaskan terhadap gabah kering (memakai data aktual; nol di bulan BP);
  - peta FSLI (persediaan bahan, utang usaha, energi, BDP, produk samping, barang jadi, upah langsung dan kemasan, susut persediaan, pendapatan usaha, overhead). Peta FSLI hanya menjumlah ulang pos engine dan lapis umum; FSLI energi dan FSLI overhead sama-sama memuat jumlah energi proses, jadi keduanya tidak boleh dijumlahkan.

Pembanding aktual (bahan diterima dan dibayar sesudah refraksi, stok silo, gabah basah masuk pengering, gabah kering giling, beras atau tepung dihasilkan, menir, dedak, sekam, loss, gandum masuk, air tempering, tepung, bran, beras kepala, beras patah, reject sortasi, sak terisi, opname barang jadi) kosong pada bulan BP, dan cek yang merujuknya tidak dinilai. Cek biaya transfer (biaya produksi lawan kartu biaya) juga merujuk data aktual.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L3.PRD11.TERIMA_AKTUAL, L3.PRD11.DIBAYAR_AKTUAL, L3.PRD11.STOK_SILO_AKTUAL, L3.PRD11.BASAH_AKTUAL, L3.PRD11.GKG_AKTUAL, L3.PRD11.BERAS_AKTUAL, L3.PRD11.MENIR_AKTUAL, L3.PRD11.DEDAK_AKTUAL, L3.PRD11.SEKAM_AKTUAL, L3.PRD11.LOSS_AKTUAL, L3.PRD11.GANDUM_AKTUAL, L3.PRD11.AIR_AKTUAL, L3.PRD11.TEPUNG_AKTUAL, L3.PRD11.BRAN_AKTUAL, L3.PRD11.LOSS_GANDUM_AKTUAL, L3.PRD11.KEPALA_AKTUAL, L3.PRD11.PATAH_AKTUAL, L3.PRD11.REJECT_SORTASI_AKTUAL, L3.PRD11.SAK_AKTUAL, L3.PRD11.OPNAME_AKTUAL.

### O.2 Isi akun TB laba rugi
Saldo akun laba rugi di `tb_akhir.csv` (kunci `AKUN:<akun>`) = jumlah **kumulatif sejak Januari 2027** sampai bulan itu dari arus bulanan di bawah (tidak ada saldo pembuka akun laba rugi). Tanda: debit positif, kredit negatif. Akun beban dan akun pengurang pendapatan (potongan, klaim, retur) bersaldo debit; akun pendapatan bersaldo kredit (angka negatif). Akun laba rugi dicatat **menurut sifat biaya sebelum dikapitalisasi**: biaya yang sebagian masuk persediaan (gaji, upah, BPJS, penyusutan, overhead, energi) dicatat penuh di akunnya; bagian yang dibebankan ke produk dikeluarkan lagi lewat akun BIAYA_DISERAP, lalu kembali menjadi beban lewat akun HPP dan AFKIR saat barang terjual atau susut. Jadi biaya pabrik tidak tercatat dua kali, dan jumlah akun laba rugi TB sama dengan laba laporan kecuali sebesar akun IDLE (lihat hubungan kontrol di bawah tabel).

| Akun | Arus bulanan yang dijumlah |
|---|---|
| PENJUALAN | − pendapatan kotor semua produk dan kanal (K-10) |
| POTONGAN | potongan dagang (K-11) |
| KLAIM | klaim pelanggan (K-12) |
| RETUR | retur (K-13) |
| PDPT_SAMPINGAN | − penjualan produk ikutan, harga penuh (K-15) |
| BIAYA_DISERAP | − biaya konversi kedua produk (K-34); definisi lengkap di bawah tabel |
| HPP | beban pokok kedua produk (K-35), berisi bahan dan biaya konversi yang ikut terjual sesudah dikurangi kredit produk ikutan; tanpa kapasitas menganggur, susut opname, dan produk ikutan |
| AFKIR | susut opname barang jadi (K-35) |
| IDLE | beban kapasitas menganggur (K-31); akun reklasifikasi, biayanya sudah tercatat di akun menurut sifat dan belum punya akun lawan |
| K3_BEBAN_HAK_BAHAN | beban hak ambil-atau-bayar bahan (nol, blok kosong, K-17); akun neracanya K3_HAK_BAHAN juga nol |
| VARIANS | varians produksi (nol di BP) |
| HPP_IKUTAN | beban pokok produk ikutan terjual (K-23b) |
| ENERGI | energi proses semua produk dan tahap (K-28), penuh sebelum kapitalisasi |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | pool 4, 5, 6: bagian dasar **+** bagian mengikuti kegiatan (K-29, K-29a), penuh |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | pool 7–10 (K-29), penuh |
| GAJI_POKOK | gaji bulanan termasuk lembur, semua kelompok (K-51) |
| UPAH_HARIAN | upah harian dan borongan LANGSUNG **termasuk** biaya shift tambahan (K-52) |
| THR, BONUS | akrual THR dan bonus semua kelompok (K-53, K-54), bukan pembayarannya |
| BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | iuran perusahaan per program, semua kelompok (K-55) |
| IMBALAN | beban imbalan kerja (K-57) |
| PENY | penyusutan aset tetap semua tujuan (K-62) |
| PENY_ROU | penyusutan aset hak guna semua tujuan (K-64) |
| KIRIM, KOMISI, PROMOSI, LISTING | K-40, K-41, K-42, K-43 |
| CKPN_BEBAN | beban kerugian piutang (K-90) |
| JUAL_KHUSUS | beban olah dan jual produk ikutan (K-15) + beban penjualan khusus engine (kosong) |
| GA_SEWA_KANTOR, GA_ATK, GA_PROFESIONAL (dan GA_ lain, nol) | beban umum tunai per pos (K-45) |
| AMORT_PREPAID | amortisasi biaya dibayar di muka (K-65) |
| JASA_MANAJEMEN | alokasi biaya bersama (nol) |
| LABA_JUAL_ASET | − laba pelepasan aset tetap (K-63); rugi tampil positif |
| LAIN_LAIN | − pendapatan (beban) lain-lain input (K-100) |
| PROVISI_BEBAN | beban provisi (nol) |
| PDPT_BUNGA | − pendapatan bunga |
| BUNGA_BANK | bunga pinjaman berjangka dan revolver (K-70) |
| BUNGA_SEWA | bunga sewa (K-64) |
| SELISIH_KURS, DERIVATIF_LR, PPH_FINAL, PAJAK_TANGGUHAN | nol di masukan ini |
| PAJAK_KINI | beban pajak kini bulanan (K-83) |

**BIAYA_DISERAP** (pengurang beban, bersaldo kredit, ditulis **negatif**) = − jumlah atas semua produk dari biaya konversi bulan itu, dijumlah sejak Januari. Biaya konversi produk = upah langsung per produk (K-33) + energi proses per produk (K-28) + overhead per produk, yaitu alokasi pool ditambah bagian mengikuti kegiatan (K-32, K-29a). **Tidak termasuk** biaya bahan, kredit produk ikutan, beban kapasitas menganggur, dan saldo barang dalam proses awal atau akhir. Dasarnya produksi bulan itu, bukan penjualan. Pemeriksaan silang: besarnya sama dengan biaya SDM LANGSUNG + jumlah biaya sepuluh pool (bagian dasar dan bagian mengikuti kegiatan) + energi proses − beban kapasitas menganggur. Selisihnya terhadap biaya konversi di dalam HPP dan AFKIR adalah perubahan persediaan barang dalam proses dan barang jadi.

**Hubungan kontrol TB.** (1) Jumlah semua akun neraca = 0; akun SALDO_LABA sudah memuat laba bersih berjalan. (2) Jumlah semua akun laba rugi = − laba bersih kumulatif sejak Januari + saldo akun IDLE. IDLE adalah satu-satunya akun reklasifikasi tanpa lawan di paket ini.

### O.3 Definisi pos rinci (`POS-RINCI.csv`)
Satuan "unit" di registry berarti kg (produk, produk ikutan, gabah, gandum) atau sak (kemasan).
- L2.E3.INPUT_STASIUN [p,s]: kg masuk tahap per produk (K-21); termasuk bahan yang nanti menjadi susut dan produk ikutan; tidak termasuk refraksi pembelian.
- L2.E3.VOL_PROD [p]: kg barang jadi keluar pengemasan (K-23); tidak termasuk produk ikutan.
- L2.E3.JAM_MESIN [s]: jam mesin dibutuhkan per tahap, semua produk (K-22); tidak dibatasi jam tersedia.
- L2.E3.JAM_TERSEDIA [s]: jam tersedia shift **dasar** (K-20); tidak termasuk shift tambahan.
- L2.E3.UTIL_PENENTU: utilisasi tertinggi antartahap terhadap shift dasar (K-22); tidak dibatasi 1.
- L2.E3.SHIFT_AKTIF [s]: jumlah shift tambahan dibuka, bilangan bulat (K-22a).
- L2.E3.BIAYA_SHIFT [s]: biaya shift tambahan tahap sesudah indeks upah (K-22a); tidak termasuk upah harian, borongan, atau gaji.
- L2.E3.JAM_MESIN_P [p]: jam mesin produk, jumlah kelima tahap (K-22).
- L2.E3.JAM_ORANG_P [p]: jam orang produk, jumlah kelima tahap (K-22); tidak termasuk jam operator shift tambahan.
- L2.E3.VOL_IKUTAN [b]: kg produk ikutan terbentuk, semua produk (K-23a); tidak termasuk stok awal.
- L2.E3.KREDIT_IKUTAN [p]: nilai NRV produk ikutan asal produk itu (K-23a); bukan pendapatan produk ikutan.
- L2.E3.VOL_JUAL_IKUTAN [b]: kg produk ikutan terjual (K-23b).
- L2.E3.PDPT_IKUTAN [b]: penjualan produk ikutan pada harga penuh (K-15); tidak dikurangi biaya olah dan jual, tanpa PPN.
- L2.E3.HPP_IKUTAN [b]: beban pokok produk ikutan terjual pada nilai rata-rata (K-23b); tidak termasuk biaya olah dan jual.
- L2.E3.SALDO_IKUTAN [b]: saldo Rp persediaan produk ikutan akhir bulan (K-23b).
- L2.E3.PAKAI_M [m]: pemakaian per bahan, semua produk (K-24): kg untuk gabah dan gandum, sak untuk kemasan; termasuk sak rusak.
- L2.E3.HARGA_BAHAN [m]: harga beli per satuan bersih sesudah refraksi dan skenario (K-25); bukan harga rata-rata.
- L2.E3.BELI_RP [m]: nilai pembelian bahan tanpa PPN (K-26).
- L2.E3.HARGA_RATA [m]: harga rata-rata tertimbang bulan itu (K-27).
- L2.E3.SALDO_BAHAN [m]: saldo Rp persediaan bahan akhir bulan (K-27).
- L2.E3.ENERGI [p]: energi proses produk, semua tahap dan jenis, sesudah indeks inflasi (K-28); tidak termasuk pool listrik pabrik.
- L2.E3.UPAH_VARIABEL: upah harian (tahap JAM) dan borongan (tahap BORONG) engine sesudah indeks upah (K-33); **tidak** termasuk biaya shift tambahan dan gaji bulanan.
- L2.E3.UPAH_PRODUK [p]: seluruh biaya SDM LANGSUNG yang dialokasi ke produk (K-33); termasuk gaji bulanan, upah harian dan borongan, biaya shift tambahan, THR, bonus, dan BPJS kelompok LANGSUNG.
- L2.E3.POOL_LISTRIK_GERAK, L2.E3.POOL_AIR_GERAK, L2.E3.POOL_PEML_MESIN_GERAK: bagian mengikuti kegiatan pool 4, 5, 6 (K-29a); tidak termasuk bagian dasar.
- L2.E3.OVH_GERAK [p]: jumlah ketiga bagian mengikuti kegiatan yang dibebankan ke produk menurut jam mesin (K-29a).
- L2.E3.FAKTOR_SERAP: min(1; utilisasi penentu ÷ kapasitas normal) (K-31).
- L2.E3.IDLE: beban kapasitas menganggur (K-31).
- L2.E3.OVH_PRODUK [p]: alokasi sepuluh pool (variabel + tetap terserap) + bagian mengikuti kegiatan (K-32); tidak termasuk energi proses, upah langsung, dan kapasitas menganggur.
- L2.E3.BIAYA_PROD [p]: biaya produksi bulan itu sesudah dikurangi kredit produk ikutan (K-34); tidak termasuk WIP awal.
- L2.E3.SALDO_WIP [p]: saldo Rp barang dalam proses akhir bulan (K-34).
- L2.E3.HPP_UNIT [p]: biaya rata-rata per kg barang jadi (K-35).
- L2.E3.HPP [p]: beban pokok produk terjual (K-35); tidak termasuk susut opname, kapasitas menganggur, dan produk ikutan.
- L2.E3.AFKIR [p]: susut opname barang jadi dalam Rp (K-35).
- L2.E3.SALDO_JADI [p]: saldo Rp barang jadi akhir bulan (K-35).
- L2.E3.PDPT_NETO [p,c]: pendapatan neto sesudah potongan, klaim, dan retur (K-14); tanpa PPN, tidak termasuk produk ikutan.
- L3.PRD11.REND_KERING [p]: rendemen tahap pembersihan dan pengeringan = 1 − susut pengeringan (K-21).
- L3.PRD11.KEMASAN_KG [p]: sak per kg barang jadi termasuk sak rusak (K-24).
- L3.PRD11.REND_KEMAS [p]: rendemen tahap pengemasan sesudah reject dan kelebihan isi (K-21).

---

## P. Anggota dimensi, atribut, dan pembagi

**(a) Dimensi, anggota, dan atribut yang dipakai masukan.** Lingkup `E3` di `anggota.csv` (nama dicocokkan tanpa beda huruf besar; tulis persis):
- produk `p`: `beras sosoh kemasan` (sak 5 kg), `tepung terigu kemasan` (sak 25 kg). Satuan produk kg. Kedua nama dirujuk langsung oleh lapis khusus (kg bahan per kg masuk).
- kanal `c`: `distributor dan grosir`, `industri pengguna`, `ritel modern`. Kanal ini juga kanal lapis umum (piutang, DSO, cadangan kerugian, porsi kena PPN, komisi, ongkos kirim, listing).
- tahap `s`, **berurutan dari hulu**: `pembersihan dan pengeringan`, `pecah kulit atau tempering`, `penyosohan atau penggilingan roller`, `sortasi dan grading`, `pengemasan`. Urutan menentukan alur massa (K-21) dan tahap pertama (input produksi). Atribut `L2.E3.BASIS_UPAH` per tahap (ditulis di kolom atribut `anggota.csv` dan juga di `isian.csv` dengan nilai sama): pembersihan dan pengeringan `JAM`, pecah kulit atau tempering `BULANAN`, penyosohan atau penggilingan roller `BULANAN`, sortasi dan grading `JAM`, pengemasan `BORONG` (K-33, K-52). Kelima nama dirujuk langsung oleh lapis khusus.
- bahan `m`: `gabah`, `gandum` (kg), `kemasan` (sak, satu anggota untuk kedua ukuran sak). Ketiga nama dirujuk langsung oleh lapis khusus.
- produk ikutan `b`: `menir`, `dedak`, `sekam`, `beras patah`, `bran dan pollard` (kg); kelima nama dirujuk langsung oleh lapis khusus.
- energi `j`: `listrik` (kWh), `bahan bakar pengering` (satuan bahan bakar); keduanya dirujuk langsung oleh lapis khusus.
- pool `g`, **sepuluh dan berurutan** seperti tabel K-29: `SDM tidak langsung`, `staf pabrik`, `penyusutan pabrik`, `listrik pabrik`, `air dan utilitas`, `pemeliharaan mesin`, `pemeliharaan bangunan`, `rumah tangga pabrik`, `mutu dan sanitasi`, `asuransi pabrik`. Porsi variabel pool (K-30) dibaca menurut nama ini.

Lingkup `L1`:
- kelompok SDM `k`: `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` (nama wajib persis);
- tujuan `u`: `PABRIK`, `JUAL`, `UMUM` (wajib persis);
- departemen `d`: `keuangan dan umum` (satu departemen; beban umum dasar diisi di sini);
- aset `a` dengan atribut `L1.11.TUJUAN`: `lini penggilingan` (PABRIK), `pengering gabah baru` (PABRIK; aset baru dari belanja modal Januari dan Februari, siap pakai Februari), `truk distribusi` (JUAL; dilepas Maret), `peralatan kantor` (UMUM). Tujuan juga diisi di `isian.csv`;
- sewa `l` dengan atribut `L1.12.TUJUAN_SEWA`: `gudang gabah sewaan` (PABRIK; mulai Februari; penyusutan hak gunanya masuk pool 3);
- fasilitas `f` dengan atribut `L1.12.JENIS`: `kredit investasi` (BERJANGKA), `rekening koran` (REVOLVER).

Dimensi lain (kemasan beredar `q`, peta GL `n`) tidak punya anggota; blok yang memakainya netral.
Daftar dimensi (tidak diisi nilai, anggotanya dari `anggota.csv` di atas): L2.E3.PRODUK, L2.E3.KANAL, L2.E3.STASIUN, L2.E3.BAHAN, L2.E3.IKUTAN, L2.E3.JENIS_ENERGI, L2.E3.POOL, dan dimensi lapis khusus yang mengisinya L3.PRD11.PRODUK, L3.PRD11.KANAL, L3.PRD11.STASIUN, L3.PRD11.BAHAN, L3.PRD11.IKUTAN, L3.PRD11.JENIS_ENERGI.

Isian teks di `isian.csv` (bukan angka): status bulan `BP` (L1.1.STATUS), basis upah per tahap (di atas), tujuan aset dan sewa, jenis fasilitas, dan bulan (`2021-06` dan seterusnya) untuk tanggal register, bulan siap pakai, bulan lepas, dan bulan mulai sewa.

**(b) Pembagi yang bisa nol pada masukan ini dan perlakuannya.**
- Harga rata-rata bahan, nilai rata-rata produk ikutan, dan biaya rata-rata barang jadi: nol bila (stok awal + masuk bulan itu) nol (K-27, K-23b, K-35). Pada masukan ini pembagi itu tidak nol untuk semua bahan, jenis produk ikutan, produk, dan bulan (setiap jenis produk ikutan punya stok awal).
- Harga gabah dan gandum: nol bila (1 − refraksi) nol (K-25). Sak per kg: nol bila isi per sak nol (K-24). Rendemen kemas: nol bila (1 + kelebihan isi) nol (K-21). Tidak terjadi.
- Utilisasi tahap: nol bila jam tersedia tahap nol (K-22). Shift tambahan: nol bila jam per shift nol (K-22a). Tidak terjadi.
- Alokasi pool dan bagian mengikuti kegiatan: bila jumlah basis atas semua produk nol, alokasi nol dan pool itu masuk beban kapasitas menganggur (K-31, K-32). Tidak terjadi: jam orang, jam mesin, luas, dan volume produksi kedua produk positif.
- **Tanpa penjaga** (nol akan membuat mesin galat, bukan nol): utilisasi kapasitas normal (K-31), jumlah jam orang semua produk (K-33), hasil kali rendemen hilir (K-21; rendemen tahap yang diisi nol), dan hari kalender. Pada masukan ini semuanya positif.
- Pos memo per kg (harga bersih, margin, biaya, bahan, upah, kredit per kg, rendemen kumulatif, biaya gabah kering giling, spread giling) bernilai nol bila pembaginya nol; tidak terjadi. Bagian variabel beban pokok per produk dibagi volume produksi tanpa penjaga (memo saja).
- Bulan terakhir (Maret 2027) memakai nilai bulan itu sendiri untuk "bulan berikut" (K-03): target stok barang jadi, bahan, dan produk ikutan.
