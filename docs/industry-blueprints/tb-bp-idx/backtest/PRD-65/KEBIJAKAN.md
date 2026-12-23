# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-65 (pabrik minuman beralkohol: bir dan malt, anggur, spirit dan minuman campuran)

Paket: lapis 1 umum, engine E3 (konversi rendemen: bahan masuk, rendemen per tahap, produk ikutan), lapis khusus PRD-65 (resep per liter dan yield, bahan impor dengan kurs, tiga stasiun dengan pematangan, cukai per liter dengan tebus pita atau lunas saat keluar, penundaan dan jaminan, refund barang musnah, cadangan NRV, kemasan beredar dengan uang jaminan).
Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, dan BP-SKEMA §1–§3.

Dokumen ini menjelaskan cara templat **dimaksudkan** menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03, PRD-01, dan PRD-11 (registry lapis umum dan engine E3 paket ini sama dengan PRD-11); kebijakan yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, dan untuk yang bertanda itu jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus engine E3 dan PRD-65. Masukan (`masukan/`) sudah ditetapkan; kebijakan ini menerangkan cara menghitung dari masukan itu.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan produk adalah **botol**; unit proses dan produk ikutan dinyatakan dalam setara botol jadi (K-21); bahan dalam kg (tutup dan label per buah); pita dalam lembar; kemasan beredar per buah (botol, krat, keg); energi per satuan energi. Harga dan tarif per satuan berarti per satuan itu. Unit dan jam boleh pecahan. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga jual, harga bahan, dan tarif jasa adalah harga **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03 Nilai bulan berikut di bulan terakhir.** Beberapa target stok memakai arus bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral).

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur. Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan (mis. Minggu).
Input: L1.1.HARI_LIBUR.

**K-06 Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians produksi dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah yang diisi di Januari sudah berlaku penuh di Januari. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), semua pool overhead pabrik tunai dasar dan tarif pool (K-29, K-29a), dan harga energi proses (K-28).
- Diindeks upah: gaji pokok + tunjangan (K-51) dan tarif jam pekerja harian (K-52). Tarif borongan dan biaya shift tambahan kosong.
- Tidak diindeks (nilai nominal bulan itu): harga jual per botol, harga bahan (lokal dan USD, persen bea dan angkut), kurs, tarif cukai per liter, NRV per botol, harga kemasan beredar dan uang jaminan, harga jual produk ikutan, ongkos kirim per botol, listing, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume jual (SKEN_VOL); harga jual per botol dan harga jual produk ikutan (SKEN_HARGA); harga bahan sesudah kurs dan bea (SKEN_BAHAN); harga energi proses dan pool listrik pabrik, baik bagian dasar maupun bagian bertarif (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, tarif borongan, dan biaya shift tambahan (SKEN_UPAH). Tarif cukai, NRV, dan kemasan beredar tidak kena skenario.
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD (malt dan biji-bijian, ragi dan bahan pembantu) dikonversi dengan kurs bulan itu (K-25); kurs diisi per bulan dan kurs pembuka 31 Des 2026 ada di saldo awal. Tidak ada selisih kurs atas utang bahan. Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada skenario dasar seluruhnya kosong.
Input: L1.1.KURS, L2.E3.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

## B. Penjualan, pendapatan, cukai, dan kemasan beredar (engine E3)

**K-10 Pengakuan pendapatan.** Pendapatan diakui pada bulan botol dikirim ke pembeli berizin (distributor atau pengecer). Tidak ada pendapatan diterima di muka, konsinyasi, atau kontrak menurut progres. Volume jual per produk × kanal (botol) = input volume × (1 + skenario volume). Pendapatan kotor = volume jual × harga distributor per botol × (1 + skenario harga). Harga per botol tanpa PPN dan **tanpa cukai terpisah** (cukai tidak dipungut di faktur sebagai pos tersendiri; ia biaya perusahaan, K-18), tidak diindeks. Harga anggur turun di Februari (program cuci gudang) dan kembali di Maret; harga bir dan spirit tetap. Pasangan produk × kanal yang volumenya kosong tidak menghasilkan pendapatan.
Input: L3.PRD65.VOL_BOTOL (mengisi L2.E3.VOL_JUAL; jangan mengisi L2.E3.VOL_JUAL), L3.PRD65.HARGA_BOTOL (mengisi L2.E3.HARGA; jangan mengisi L2.E3.HARGA).

**K-11 Potongan dagang.** Diskon volume dan promosi diisi **per kanal** dan berlaku sama untuk ketiga produk di kanal itu (distributor berizin 3%, pengecer berizin 1%). Potongan = pendapatan kotor × persen kanal, dipotong di faktur. Mengurangi pendapatan dan dasar PPN.
Input: L3.PRD65.DISKON_KANAL (mengisi L2.E3.DISKON_PCT untuk semua produk; jangan mengisi L2.E3.DISKON_PCT).

**K-12 Klaim pelanggan.** Tidak ada (persen klaim kosong untuk semua produk × kanal), jadi klaim nol.
Input: L2.E3.KLAIM_PCT (kosong).

**K-13 Retur.** Retur barang rusak atau mendekati kedaluwarsa = persen retur × (pendapatan kotor − potongan dagang), per produk × kanal, diakui pada bulan penjualan, mengurangi pendapatan dan dasar PPN. Persen retur kosong (nol) untuk anggur dan spirit di kanal distributor. Barang retur dianggap rusak dan **tidak** kembali ke persediaan; beban pokok dan cukai tetap dihitung dari volume yang dikirim. Tidak ada biaya penanganan retur.
Input: L3.PRD65.RETUR_BOTOL (mengisi L2.E3.RETUR_PCT; jangan mengisi L2.E3.RETUR_PCT). L2.E3.BEBAN_JUAL_LAIN kosong.

**K-14 Pendapatan neto.** Per produk × kanal = kotor − potongan − klaim − retur. Pendapatan neto per kanal (jumlah atas ketiga produk) adalah dasar piutang, PPN keluaran, dan komisi.

**K-15 Penjualan produk ikutan.** Dua produk ikutan (ampas dan ragi bekas; karbon dioksida) terbentuk di proses (K-23a) dan dijual dari persediaannya (K-23b). Pendapatannya = unit produk ikutan terjual × harga jual produk ikutan × (1 + skenario harga), disajikan sebagai bagian pendapatan bersih ("penjualan produk sampingan"), dianggap tunai (tanpa piutang), dan dikenai PPN keluaran penuh pada tarif umum (tanpa porsi kena PPN kanal). Harga produk ikutan dinyatakan **per setara botol** (satuan yang sama dengan unit masuk tahap, K-21), bukan per kg.
Beban olah dan jual produk ikutan = pendapatan produk ikutan × persen biaya olah dan jual jenis itu (10% untuk keduanya, diisi di engine). Beban ini disajikan di beban penjualan (K-44), kena PPN masukan, dan masuk utang lain-lain.
Input: L3.PRD65.HARGA_AMPAS, L3.PRD65.HARGA_CO2 (mengisi L2.E3.HARGA_IKUTAN jenis masing-masing; jangan mengisi L2.E3.HARGA_IKUTAN), L2.E3.BIAYA_IKUTAN_PCT (diisi langsung di engine).

**K-16 Pendapatan total.** Pendapatan bersih di laporan = jumlah pendapatan neto semua produk dan kanal + penjualan produk ikutan. Tidak ada kanal internal (porsi penjualan internal kosong), jadi tidak ada eliminasi.
Input: L2.E3.PORSI_INTERNAL (kosong).

**K-17 Blok engine yang tidak dipakai bisnis ini.** Kontrak menurut progres, royalti dan iuran, pajak rokok (persen pajak atas cukai kosong, jadi nilai pungutan per botol = tarif cukai per botol saja), PPN berbasis harga jual eceran, aset tetap dan provisi yang dikelola engine, shift tambahan (K-22a), tarif borongan (tidak ada tahap BORONG), tarif borongan per produk, bahan kembali ke proses (rework), hak ambil-atau-bayar bahan, dan tanda "produk tidak melalui tahap": semuanya netral karena inputnya kosong. Ketiga produk melewati ketiga tahap. Hak ambil-atau-bayar bahan (pembayaran kepada pemasok atas bahan yang belum diambil) juga kosong. Bila diisi: saldo hak = saldo bulan lalu + pembayaran − pemakaian − bagian yang hangus, dan disajikan sebagai aset operasi lain engine (K-95), bukan aset tetap; pemakaian dan bagian yang hangus masuk beban pokok (K-37), tetapi bukan penyusutan atau deplesi (K-101); pembayarannya arus kas operasi dan masuk dasar PPN masukan bulan itu (K-81) tanpa menimbulkan utang.
Input: L2.E3.NILAI_KONTRAK, L2.E3.PCT_SELESAI, L2.E3.BEBAN_ROYALTI, L2.E3.HARI_BAYAR_ROYALTI, L2.E3.PUNGUT_PAJAK_PCT, L2.E3.PPN_HT_HJE, L2.E3.PPN_HT_TARIF, L2.E3.CAPEX_ASET_LAIN, L2.E3.DEPLESI_ASET_LAIN, L2.E3.BEBAN_PROVISI, L2.E3.AKRESI_LAIN, L2.E3.REALISASI_PROVISI, L2.E3.TARIF_BORONG, L2.E3.TARIF_BORONG_PRODUK, L2.E3.REWORK_PCT, L2.E3.TIDAK_LEWAT, L2.E3.BAYAR_HAK_BAHAN, L2.E3.PAKAI_HAK_BAHAN, L2.E3.HANGUS_HAK_BAHAN.
Saldo awal (nol atau tidak diisi): L2.E3.SALDO_ASET_LAIN, L2.E3.SALDO_PROVISI_LAIN, L2.E3.SALDO_UTANG_ROYALTI, L2.E3.SALDO_ASET_KONTRAK, L2.E3.SALDO_LIAB_KONTRAK, L2.E3.UTANG_PAJAK_ROKOK, L2.E3.SALDO_HAK_BAHAN.

**K-18 Tarif cukai dan dua cara pelunasan.** Tarif cukai per botol (pos rinci L3.PRD65.CUKAI_BOTOL) = tarif cukai per liter golongan produk × isi liter per botol (bir 15.000 × 0,62; anggur 35.000 × 0,75; spirit 140.000 × 0,7). Angka ini juga nilai pungutan per botol, karena pajak rokok kosong. Tarif tidak diindeks dan tidak kena skenario.
Porsi lunas saat keluar pabrik menentukan cara pelunasan per produk:
- **lunas saat keluar** (porsi × botol): cukai timbul saat botol dijual dan langsung menjadi beban pokok bulan itu (K-18a); tidak lewat pita dan tidak melekat di persediaan;
- **lewat tebus pita** (1 − porsi): pita ditebus di muka menjadi persediaan pita (K-18c), dilekatkan pada botol saat produksi, dan baru menjadi beban saat botol dijual.

Di masukan ini bir 100% lunas saat keluar (porsi 1), sedangkan anggur dan spirit 100% lewat pita (porsi kosong = 0). Karena itu semua angka pita dan cukai melekat **bir** bernilai nol, dan seluruh cukai bir ada di beban cukai lunas-keluar.
Input: L3.PRD65.TARIF_LITER, L3.PRD65.ISI_LITER (lewat tarif per botol mengisi L2.E3.PUNGUT_TARIF; jangan mengisi L2.E3.PUNGUT_TARIF), L3.PRD65.PORSI_LUNAS_KELUAR (mengisi L2.E3.PUNGUT_PORSI_KELUAR; jangan mengisi L2.E3.PUNGUT_PORSI_KELUAR).

**K-18a Cukai melekat pada barang jadi dan beban cukai.** Per produk, metode rata-rata tertimbang bulanan yang **terpisah** dari biaya produksi (K-35):
- Nilai pita terpakai bulan itu (K-18c) ditambahkan ke saldo cukai melekat pada barang jadi.
- Cukai melekat rata-rata per botol = (saldo cukai melekat awal + nilai pita terpakai) ÷ (stok barang jadi awal + volume produksi), dalam botol; nol bila pembaginya nol.
- Beban cukai atas penjualan = volume jual (botol, semua kanal) × cukai melekat rata-rata.
- Beban cukai lunas saat keluar = volume jual × porsi lunas saat keluar × tarif per botol (K-18). Tidak memakai rata-rata.
- Botol dihapus (afkir, K-23) membawa cukai melekatnya: saldo cukai melekat berkurang sebesar botol dihapus × cukai melekat rata-rata, **tetapi** beban cukai barang musnah hanya bagian yang tidak dikembalikan = botol dihapus × cukai melekat rata-rata × (1 − porsi refund). Bagian refund tidak dibebankan dan tidak dicatat sebagai piutang; ia keluar dari persediaan sehingga, lewat perubahan aset modal kerja, menjadi arus kas masuk operasi bulan itu. Porsi refund 50% untuk bir dan anggur, kosong untuk spirit (spirit juga tanpa afkir). Bir tidak punya cukai melekat, jadi beban cukai barang musnah bir nol.
- Saldo cukai melekat akhir = awal + pita terpakai − beban cukai atas penjualan − botol dihapus × cukai melekat rata-rata.

Saldo cukai melekat adalah bagian **persediaan barang jadi** (K-94) dan tidak termasuk biaya produksi, biaya per botol (K-35), WIP, atau alokasi overhead. Ketiga beban cukai masuk beban pokok penjualan (K-37).
Input: L3.PRD65.REFUND_PCT (mengisi L2.E3.PUNGUT_REFUND_PCT; jangan mengisi L2.E3.PUNGUT_REFUND_PCT).
Saldo awal: L2.E3.CUKAI_JADI_SALDO (bir nol).

**K-18b Utang cukai, penundaan, dan biaya jaminan.** Cukai timbul bulan itu per produk = (pita ditebus bulan itu dalam lembar + volume jual × porsi lunas saat keluar) × tarif per botol. Pita rusak sudah termasuk di pita ditebus.
Sebagian cukai timbul ditunda dengan jaminan bank. Saldo utang cukai akhir bulan = cukai timbul bulan itu × porsi ditunda × hari penundaan ÷ hari kalender bulan itu (bir 100% selama 30 hari; anggur dan spirit 80% selama 60 hari). Saldo ini dihitung ulang setiap bulan dari arus bulan itu (bukan saldo awal ditambah mutasi). Sisanya dianggap dibayar tunai bulan itu: pembayaran cukai = cukai timbul − kenaikan utang cukai, dan tercermin di arus kas operasi lewat perubahan liabilitas modal kerja. Utang cukai tidak kena PPN.
Biaya jaminan penundaan bulan itu = jumlah saldo utang cukai **akhir** bulan itu (semua produk) × persen jaminan per tahun ÷ 12. Biaya ini dibayar tunai di bulan yang sama dan disajikan di beban keuangan (K-100), bukan di beban pokok.
Input: L3.PRD65.TUNDA_PCT, L3.PRD65.HARI_TUNDA, L3.PRD65.JAMINAN_PCT (mengisi L2.E3.PUNGUT_TUNDA_PCT, L2.E3.PUNGUT_HARI_TUNDA, L2.E3.PUNGUT_JAMINAN_PCT; jangan mengisi ketiganya).
Saldo awal: L2.E3.UTANG_CUKAI (hanya dipakai untuk perubahan saldo di arus kas Januari).

**K-18c Persediaan pita cukai.** Per produk, dalam lembar:
- Pita terpakai (lembar) = volume produksi (botol baik) × (1 + persen pita rusak) × (1 − porsi lunas saat keluar). Pita rusak ikut terpakai dan nilainya ikut melekat ke barang jadi (K-18a), bukan beban tersendiri.
- Target stok pita akhir = pita terpakai bulan berikut (K-03) × hari stok pita ÷ hari kalender **bulan itu**.
- Pita ditebus (lembar) = pita terpakai + target stok akhir − stok pita awal, minimal nol. Nilai tebus = lembar ditebus × tarif per botol (K-18).
- Nilai pita rata-rata per lembar = (saldo pita awal Rp + nilai tebus) ÷ (stok pita awal + lembar ditebus); nol bila pembaginya nol (inilah yang terjadi pada bir).
- Nilai pita terpakai = pita terpakai × nilai rata-rata. Saldo pita akhir Rp = awal + nilai tebus − nilai pita terpakai; stok lembar akhir = awal + ditebus − terpakai.

Tebus pita tidak kena PPN dan tidak menimbulkan utang usaha; kasnya mengikuti K-18b. Persediaan pita adalah bagian persediaan (K-94).
Input: L3.PRD65.PITA_RUSAK, L3.PRD65.HARI_PITA (mengisi L2.E3.PUNGUT_RUSAK_PCT dan L2.E3.PUNGUT_DIO_PITA; jangan mengisi keduanya; untuk bir keduanya kosong).
Saldo awal: L2.E3.PITA_STOK_UNIT, L2.E3.PITA_SALDO (bir nol).

**K-19 Cadangan penurunan nilai persediaan barang jadi (NRV).** Per produk, sesudah K-35 dan K-18a:
- Cadangan target akhir bulan = stok barang jadi akhir (botol) × max(0; biaya rata-rata per botol (K-35) + cukai melekat rata-rata per botol (K-18a) − nilai bersih terealisasi per botol). Bila NRV per botol kosong, cadangan nol.
- Beban penurunan nilai bulan itu = cadangan target − cadangan bulan lalu; boleh negatif (pembalikan). Beban ini masuk beban pokok penjualan (K-37). Saldo cadangan = cadangan target.
- Cadangan mengurangi persediaan di neraca (K-94); nonkas.

Pembanding biaya **tidak** memuat cukai lunas saat keluar (bir), hanya cukai melekat. Di masukan ini cadangan hanya timbul untuk anggur di Februari (NRV 40.000 di bawah biaya + cukai melekat) dan dibalik seluruhnya di Maret; bir dan spirit tanpa cadangan.
Input: L3.PRD65.NRV_BOTOL (mengisi L2.E3.CAD_NRV_UNIT; jangan mengisi L2.E3.CAD_NRV_UNIT).
Saldo awal: L2.E3.CAD_NRV (nol).

**K-19a Kemasan beredar (botol, krat, keg) dan uang jaminannya.** Kemasan beredar adalah aset milik perusahaan yang ikut keluar bersama penjualan dan sebagian kembali; bukan bahan. Per jenis kemasan, dalam unit:
- Kemasan keluar bulan itu (pos rinci L3.PRD65.KEMASAN_KELUAR) = jumlah volume jual **semua produk** (botol, semua kanal) × kemasan keluar per botol terjual jenis itu. Koefisien satu angka per jenis, tidak per produk.
- Kemasan kembali = kemasan di pasar **awal** bulan × porsi kembali; kemasan hilang atau pecah = kemasan di pasar awal × porsi hilang.
- Kemasan di pasar akhir = awal + keluar − kembali − hilang. Kemasan dimiliki akhir = awal + dibeli − hilang.
- Pembelian kemasan (Rp) = unit dibeli × harga perolehan per kemasan.
- Penyusutan per putaran = kemasan keluar × harga perolehan per kemasan ÷ jumlah putaran umur manfaat (nol bila putaran kosong). Harga yang dipakai adalah harga perolehan bulan itu, bukan nilai buku.
- Nilai buku per unit = (saldo nilai tercatat awal + pembelian Rp − penyusutan bulan itu) ÷ (kemasan dimiliki awal + unit dibeli); nol bila harga perolehan kosong atau pembaginya nol. Penghapusan kemasan hilang (Rp) = kemasan hilang × nilai buku per unit.
- Saldo nilai tercatat neto akhir = awal + pembelian Rp − penyusutan − penghapusan.
- Liabilitas jaminan akhir = awal + (keluar − kembali − hilang) × uang jaminan per kemasan. Jaminan hangus = kemasan hilang × uang jaminan per kemasan.

Perlakuan di laporan:
- penyusutan dan penghapusan kemasan masuk beban pokok penjualan (K-37) dan ikut penyusutan total (K-101);
- jaminan hangus adalah pendapatan lain-lain (K-100), nonkas (lawannya penurunan liabilitas jaminan);
- penerimaan dan pengembalian jaminan neto tercermin di arus kas operasi lewat perubahan liabilitas jaminan, yang termasuk liabilitas modal kerja (K-96);
- pembelian kemasan adalah belanja modal engine: dibayar tunai bulan itu di arus kas investasi (K-103), dikenai PPN masukan (K-81) tetapi **tidak** masuk utang lain-lain, akrual, atau utang usaha;
- nilai tercatat neto kemasan masuk jumlah aset (K-102), bukan persediaan.

Input: L3.PRD65.KEMASAN_PER_BOTOL (lewat kemasan keluar mengisi L2.E3.KEM_KELUAR; jangan mengisi L2.E3.KEM_KELUAR), L3.PRD65.HARGA_KEMASAN_BEREDAR, L3.PRD65.BELI_KEMASAN, L3.PRD65.KEMBALI_PCT, L3.PRD65.HILANG_PCT, L3.PRD65.PUTARAN, L3.PRD65.JAMINAN_UNIT (mengisi berturut-turut L2.E3.KEM_HARGA, L2.E3.KEM_BELI, L2.E3.KEM_KEMBALI_PCT, L2.E3.KEM_HILANG_PCT, L2.E3.KEM_PUTARAN, L2.E3.KEM_JAMINAN_UNIT; jangan mengisi yang di engine).
Saldo awal: L2.E3.KEM_PASAR, L2.E3.KEM_MILIK, L2.E3.SALDO_KEMASAN, L2.E3.SALDO_JAMINAN.

---

## C. Kapasitas, rendemen, dan rencana produksi

**K-20 Jam tersedia.** Jam tersedia per tahap = hari kerja (K-05) × shift per hari × jam efektif per shift × jumlah tangki, alat, atau lini × (1 − persen waktu henti tahap itu).
Input: L3.PRD65.SHIFT_ST, L3.PRD65.JAM_SHIFT_ST, L3.PRD65.LINI_ST, L3.PRD65.HENTI_ST (mengisi L2.E3.SHIFT, L2.E3.JAM_SHIFT, L2.E3.LINI, L2.E3.HENTI_PCT; jangan mengisi yang di engine).
Input yang hanya dipakai pembanding kapasitas dan cek jumlah orang (tidak memengaruhi laporan): kapasitas per jam per stasiun, orang per lini per shift, dan jumlah pekerja harian: L3.PRD65.KAP_JAM_ST (mengisi L2.E3.KAP_JAM), L3.PRD65.ORANG_STASIUN (mengisi L2.E3.ORANG_PER_LINI), L2.E3.HC_HARIAN (diisi di engine).

**K-21 Alur antartahap dan rendemen.** Tiga tahap berurutan dari hulu ke hilir: fermentasi dan distilasi, pematangan, pembotolan dan pita. Semua unit proses dinyatakan dalam **setara botol jadi**. Rendemen tahap = unit keluar bagus ÷ unit masuk tahap itu. Unit keluar tahap = unit masuk × rendemen. Unit keluar tahap terakhir = volume produksi (botol baik, K-23). Karena itu unit masuk tahap s = volume produksi ÷ hasil kali rendemen semua tahap dari s sampai tahap terakhir (termasuk s). Unit masuk tahap pertama disebut **input produksi**.
Rendemen per produk per tahap:
- fermentasi dan distilasi: yield stasiun, diisi langsung;
- pematangan: 1 − susut penguapan. Susut berlabel "per bulan pematangan", tetapi **tidak** dikalikan lama pematangan; satu angka per produk berlaku apa pun hari pematangannya;
- pembotolan dan pita: yield pembotolan, diisi langsung.

Rendemen tidak dikurangi porsi produk ikutan (K-23a); selisih 1 − rendemen − porsi produk ikutan tahap itu adalah susut tak terpakai (memo). Rendemen yang tidak diisi dianggap 1.
Input: L3.PRD65.REND_FERMENTASI, L3.PRD65.SUSUT_PENGUAPAN, L3.PRD65.YIELD_BOTOL (langsung atau lewat rendemen pematangan mengisi L2.E3.REND_PCT; jangan mengisi L2.E3.REND_PCT).

**K-22 Jam mesin, jam orang, utilisasi.** Jam mesin per tahap = jumlah atas produk dari unit **masuk** tahap × jam mesin per unit masuk (input berlabel "per botol" berarti per setara botol masuk tahap itu). Jam orang dihitung dengan cara yang sama memakai jam kru per unit masuk. Utilisasi tahap = jam mesin ÷ jam tersedia (K-20); tahap dengan jam tersedia nol berutilisasi nol; nilainya boleh di atas 1. Utilisasi penentu = utilisasi tertinggi di antara ketiga tahap; di masukan ini tahap pembotolan dan pita di ketiga bulan (Januari ±0,76, Februari ±0,999, Maret ±0,88). Jam mesin dan jam orang **per produk** = jumlah atas ketiga tahap.
Input: L3.PRD65.JAM_MESIN_BOTOL (mengisi L2.E3.JAM_MESIN_UNIT), L3.PRD65.JAM_ORANG_BOTOL (mengisi L2.E3.JAM_ORANG_UNIT). Jangan mengisi kedua sel engine.

**K-22a Shift tambahan.** Tidak ada shift cadangan di tahap mana pun, jadi tidak ada shift tambahan yang dibuka, biaya shift tambahan nol, dan jam tersedia termasuk shift tambahan sama dengan jam tersedia (K-20). (Bila shift cadangan diisi, jumlah shift dibuka = min(shift cadangan; kekurangan jam ÷ jam satu shift, dibulatkan ke atas), dan biayanya = shift dibuka × biaya per shift × indeks upah × (1 + skenario upah), ditambahkan di upah harian LANGSUNG lapis umum.)
Input: L2.E3.SHIFT_CADANGAN, L2.E3.BIAYA_SHIFT_DASAR (kosong).

**K-23 Rencana barang jadi.** Target stok akhir barang jadi (botol) = volume jual produk bulan berikut (semua kanal, K-03) × hari persediaan barang jadi ÷ hari kalender **bulan itu**. Botol dihapus (afkir dan kedaluwarsa) = stok barang jadi **awal** bulan × persen afkir per bulan (spirit kosong). Volume produksi = volume jual + target stok akhir + botol dihapus − stok awal, minimal nol. Stok akhir = stok awal + produksi − jual − dihapus. Stok bir pembuka besar (90.000 botol) membuat produksi Januari rendah.
Input: L3.PRD65.HARI_JADI (mengisi L2.E3.DIO_JADI), L3.PRD65.AFKIR_PCT (mengisi L2.E3.PENGHAPUSAN_PCT). Jangan mengisi kedua sel engine.
Saldo awal: L2.E3.STOK_JADI_UNIT.

**K-23a Produk ikutan terbentuk dan kreditnya.** Kedua produk ikutan terbentuk di tahap fermentasi dan distilasi: unit terbentuk = unit masuk fermentasi × porsi produk ikutan per unit masuk (ampas dan ragi bekas; karbon dioksida), untuk ketiga produk. Jumlah per jenis = jumlah atas produk.
Nilai realisasi neto (NRV) per unit produk ikutan = harga jual produk ikutan × (1 + skenario harga) × (1 − persen biaya olah dan jual jenis itu).
Produk ikutan dinilai pada NRV saat terbentuk: nilai masuk persediaan produk ikutan = unit terbentuk × NRV. Jumlah yang sama **mengurangi** biaya produksi produk asalnya (kredit produk ikutan per produk = jumlah atas jenis dari unit terbentuk asal produk itu × NRV jenis itu).
Input: L3.PRD65.KOEF_AMPAS, L3.PRD65.KOEF_CO2 (mengisi L2.E3.KOEF_IKUTAN jenis masing-masing di tahap fermentasi dan distilasi; jangan mengisi L2.E3.KOEF_IKUTAN), L3.PRD65.HARGA_AMPAS, L3.PRD65.HARGA_CO2, L2.E3.BIAYA_IKUTAN_PCT.

**K-23b Persediaan dan penjualan produk ikutan.** Per jenis: target stok akhir = unit terbentuk bulan berikut (K-03) × hari stok produk ikutan (5 hari, diisi di engine) ÷ hari kalender bulan itu. Unit terjual = max(0; stok awal + terbentuk − target stok akhir). Stok akhir = stok awal + terbentuk − terjual.
Metode rata-rata tertimbang bulanan per jenis: nilai rata-rata per unit = (saldo Rp awal + nilai masuk bulan itu) ÷ (stok awal + unit terbentuk); nol bila pembaginya nol. Beban pokok produk ikutan = unit terjual × nilai rata-rata. Saldo akhir Rp = saldo awal + nilai masuk − beban pokok produk ikutan. Beban pokok produk ikutan masuk beban pokok penjualan (K-37). Pendapatannya di K-15 memakai harga jual penuh, bukan NRV.
Input: L2.E3.DIO_IKUTAN.
Saldo awal: L2.E3.STOK_IKUTAN_UNIT, L2.E3.SALDO_IKUTAN.

---

## D. Bahan dan energi

**K-24 Pemakaian bahan.** Dua jalur per produk × bahan, lalu dikali selisih pakai:
- bahan masuk proses (molase dan gula, malt dan biji-bijian, buah dan anggur, ragi dan bahan pembantu): input produksi (unit masuk fermentasi, K-21) × kebutuhan bahan per unit. Untuk tiga bahan cair, kebutuhan per unit = isi liter per botol × porsi bahan itu dalam bahan ÷ yield cairan per kg bahan (nol bila yield nol). Porsi buah dan anggur = 1 − porsi molase − porsi malt (porsi kosong = 0; jadi bir dan spirit tanpa buah, anggur 95% buah). Ragi per unit diisi langsung;
- kemasan sekali pakai (tutup dan label): volume produksi (botol jadi) × tutup dan label per botol;
- pemakaian = (jalur pertama + jalur kedua) × (1 + selisih pakai bahan itu terhadap standar). Selisih diisi per bahan (molase 0,5%, malt 1%, buah 2%, tutup dan label 0,5%, ragi kosong) dan berlaku di bulan BP; bukan varians.

Pemakaian per bahan = jumlah atas produk. Rework kosong (K-17).
Input: L3.PRD65.ISI_LITER, L3.PRD65.YIELD_ALKOHOL, L3.PRD65.KOMPOSISI_MOLASE, L3.PRD65.KOMPOSISI_MALT (lewat kebutuhan per unit mengisi L2.E3.RESEP_MASUK tiga bahan cair), L3.PRD65.RAGI_BOTOL (mengisi L2.E3.RESEP_MASUK ragi), L3.PRD65.TUTUP_LABEL (mengisi L2.E3.RESEP_KELUAR tutup dan label), L3.PRD65.SELISIH_BAHAN (mengisi L2.E3.SELISIH_PAKAI). Jangan mengisi L2.E3.RESEP_MASUK, L2.E3.RESEP_KELUAR, dan L2.E3.SELISIH_PAKAI.

**K-25 Harga bahan lokal dan impor.** Harga bahan per satuan (tanpa PPN, tidak diindeks) = (harga lokal rupiah + harga impor dalam USD × kurs lapis umum bulan itu) ÷ (1 − persen bea masuk dan angkut) × (1 + skenario bahan); nol bila (1 − persen) nol.
- molase dan gula, buah dan anggur, tutup dan label: harga lokal, tanpa bea (tutup dan label naik di Maret);
- malt dan biji-bijian (bea dan angkut 10%), ragi dan bahan pembantu (12%): harga USD × kurs bulan itu.

Bea dan angkut dipakai sebagai **pembagi** (1 − persen), bukan pengali (1 + persen): 10% menjadi tambahan ±11,1%. Kurs berubah per bulan (16.200 / 16.350 / 16.100). Unit pembelian dan stok adalah unit bersih; bea tidak dicatat sebagai pemakaian. Tidak ada selisih kurs yang dibukukan atas bahan (hanya memo, O.1).
Input: L3.PRD65.HARGA_BAHAN_LOKAL (mengisi L2.E3.HARGA_LOKAL), L3.PRD65.HARGA_IMPOR (mengisi L2.E3.HARGA_USD), L3.PRD65.BEA_ANGKUT (mengisi L2.E3.REFAKSI_PCT), L1.1.KURS. Jangan mengisi ketiga sel engine.

**K-26 Pembelian bahan.** Target stok akhir bahan = pemakaian bahan bulan berikut (K-03) × hari persediaan bahan ÷ hari kalender bulan itu. Pembelian (satuan) = pemakaian + target stok akhir − stok awal, minimal nol. Pembelian (Rp) = pembelian satuan × harga bahan bulan itu (K-25).
Input: L3.PRD65.HARI_STOK_BAHAN (mengisi L2.E3.DIO_BAHAN; jangan mengisi L2.E3.DIO_BAHAN).

**K-27 Metode biaya bahan: rata-rata tertimbang bulanan.** Harga rata-rata bulan itu = (saldo Rp awal + pembelian Rp) ÷ (stok satuan awal + pembelian satuan); nol bila pembaginya nol. Pemakaian Rp = pemakaian satuan × harga rata-rata. Saldo akhir Rp = saldo awal + pembelian − pemakaian. Biaya bahan per produk = pemakaian produk itu × harga rata-rata bahan.
Saldo awal: L2.E3.STOK_UNIT, L2.E3.SALDO_BAHAN.

**K-28 Energi proses.** Dibebankan langsung ke produk sebagai biaya variabel, tidak lewat pool: unit **masuk** tahap × pemakaian energi per unit masuk × harga energi × indeks inflasi × (1 + skenario energi), dijumlah atas tahap dan jenis energi. Uap proses dipakai di fermentasi dan distilasi serta pembotolan dan pita (pematangan kosong); listrik proses di ketiga tahap. Harga uap tetap; harga listrik naik di Maret.
Input: L3.PRD65.ENERGI_BOTOL_UAP, L3.PRD65.ENERGI_BOTOL_LISTRIK (mengisi L2.E3.ENERGI_UNIT jenis masing-masing), L3.PRD65.HARGA_UAP, L3.PRD65.HARGA_LISTRIK (mengisi L2.E3.HARGA_ENERGI). Jangan mengisi kedua sel engine.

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
| 6 | Pemeliharaan mesin (tangki dan lini pembotolan) | Bagian dasar: dasar × indeks inflasi | SEMI | jam mesin |
| 7 | Pemeliharaan bangunan | Dasar × indeks inflasi | TETAP | luas per produk |
| 8 | Rumah tangga pabrik | Dasar × indeks inflasi | TETAP | jam orang |
| 9 | Mutu, laboratorium, sanitasi | Dasar × indeks inflasi | TETAP | volume produksi (botol) |
| 10 | Asuransi pabrik | Dasar × indeks inflasi | TETAP | jam mesin |

Pool 1–3 dikalikan porsi biaya bersama pabrik; porsi itu 1 karena paket hanya berisi satu engine. Jam orang, jam mesin, dan volume produksi per produk menurut K-22 dan K-23; luas per produk diisi di engine (bir 1.200, anggur 500, spirit 800). Penyusutan pabrik memuat tangki fermentasi dan distilasi, lini pembotolan baru (mulai Februari), dan aset hak guna gudang barang jadi (mulai Februari). Penyusutan kemasan beredar **tidak** masuk pool ini (K-19a).
Input: L2.E3.POOL_LISTRIK_DASAR, L2.E3.POOL_AIR_DASAR, L3.PRD65.PEML_TANGKI (mengisi L2.E3.POOL_PEML_MESIN_DASAR), L2.E3.POOL_PEML_BANG_DASAR, L2.E3.POOL_RT_PABRIK_DASAR, L3.PRD65.MUTU_PABRIK (mengisi L2.E3.POOL_MUTU_DASAR), L2.E3.POOL_ASURANSI_PABRIK_DASAR, L2.E3.LUAS_PRODUK, L3.PRD65.PORSI_BERSAMA_PABRIK (= 1; mengisi L2.E3.PORSI_BERSAMA). Jangan mengisi L2.E3.POOL_PEML_MESIN_DASAR, L2.E3.POOL_MUTU_DASAR, dan L2.E3.PORSI_BERSAMA.

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 punya tarif per jam mesin, pada harga awal; ketiganya diisi di paket ini (40.000, 15.000, 25.000). Bagian mengikuti kegiatan pool itu = tarif × jumlah jam mesin semua produk dan semua tahap bulan itu (K-22) × indeks inflasi, dan untuk listrik juga × (1 + skenario energi). Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk overhead pabrik tunai, dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke produk menurut porsi jam mesin produk terhadap jumlah jam mesin semua produk, seluruhnya variabel, tanpa faktor serap. Ia menambah overhead per produk (K-34).

Input: L2.E3.POOL_LISTRIK_TARIF, L2.E3.POOL_AIR_TARIF, L2.E3.POOL_PEML_MESIN_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (untuk pool 4–6: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap. Di paket ini porsi variabel diisi untuk SDM tidak langsung (20%), listrik pabrik (60%), air dan utilitas (50%), pemeliharaan mesin (40%), dan mutu dan sanitasi (30%).
Input: L2.E3.POOL_VAR_PCT.

**K-31 Kapasitas normal dan beban kapasitas menganggur (PSAK 202).** Faktor serap = min(1; utilisasi penentu ÷ utilisasi kapasitas normal 85%). Bagian tetap yang diserap ke produk = bagian tetap × faktor serap. Bagian tetap yang tidak terserap langsung dibebankan sebagai "Beban kapasitas menganggur" di beban pokok penjualan bulan itu, tidak masuk persediaan. Selain itu, bila jumlah basis alokasi suatu pool atas semua produk bernilai nol, bagian variabel dan bagian tetap terserap pool itu juga masuk beban kapasitas menganggur (di masukan ini tidak terjadi). Di masukan ini faktor serap di bawah 1 hanya di Januari (utilisasi pembotolan ±76%); Februari dan Maret faktor serap = 1 dan beban kapasitas menganggur nol.
Input: L3.PRD65.KAP_NORMAL_PABRIK (mengisi L2.E3.KAP_NORMAL; jangan mengisi L2.E3.KAP_NORMAL).

**K-32 Urutan dan cara alokasi overhead.**
1. Kumpulkan sepuluh pool (K-29; untuk pool 4–6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke produk menurut porsi basis produk itu terhadap jumlah basis semua produk (jam orang per produk, jam mesin per produk, luas per produk, atau botol produksi per produk).
5. Tambahkan bagian mengikuti kegiatan per produk (K-29a).

Tidak ada alokasi bertahap antarpool. Energi proses, upah langsung, cukai, dan kemasan beredar tidak masuk pool.

**K-33 Upah langsung.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan, upah harian, THR, bonus, BPJS) × porsi biaya bersama dialokasikan ke produk menurut porsi jam orang produk (semua tahap) terhadap jumlah jam orang semua produk. Tidak ada penelusuran langsung per tahap, dan tidak terkena faktor serap.
Upah harian **engine** (pos rinci L2.E3.UPAH_VARIABEL) = jam orang di tahap berbasis JAM × tarif jam harian × indeks upah × (1 + skenario upah). Basis upah tiap tahap: fermentasi dan distilasi BULANAN, pematangan BULANAN, pembotolan dan pita JAM. Tidak ada tahap BORONG, jadi tidak ada upah borongan. Tahap BULANAN tidak menimbulkan upah harian; pekerjanya dibayar lewat gaji bulanan kelompok LANGSUNG. Pos ini tidak memuat biaya shift tambahan (nol di paket ini, K-22a).
Input: L2.E3.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN, L3.PRD65.JAM_ORANG_BOTOL.

**K-34 Biaya produksi dan barang dalam proses.** Biaya produksi produk bulan itu = biaya bahan (K-27, kelima bahan) + upah langsung (K-33) + energi proses (K-28) + overhead per produk (alokasi pool + bagian mengikuti kegiatan) − kredit produk ikutan (K-23a). Cukai dan pita tidak termasuk. Jumlah upah langsung + energi proses + overhead per produk disebut **biaya konversi**; di TB jumlah itu juga dicatat di akun `BIAYA_DISERAP` (O.2). Pencatatan ini tidak mengubah biaya produksi.
Hari barang dalam proses per produk (pos rinci L3.PRD65.HARI_BDP_TOTAL) = hari proses fermentasi dan distilasi + hari pematangan target + hari cairan siap botol (bir 10 + 14 + 2; anggur 14 + 30 + 5; spirit 5 + 30 + 5). Saldo akhir barang dalam proses (Rp) = biaya produksi bulan itu × hari barang dalam proses ÷ hari kalender bulan itu. WIP tidak dilacak dalam unit dan dihitung ulang setiap bulan dari biaya produksi bulan itu. Biaya selesai = biaya produksi + WIP awal − WIP akhir (− varians, nol pada bulan BP).
Input: L3.PRD65.HARI_PROSES, L3.PRD65.HARI_MATANG, L3.PRD65.HARI_SIAP_BOTOL (lewat hari total mengisi L2.E3.HARI_WIP; jangan mengisi L2.E3.HARI_WIP).
Saldo awal: L2.E3.SALDO_WIP.

**K-35 Barang jadi: rata-rata tertimbang bulanan (tanpa cukai).** Biaya per botol = (saldo barang jadi awal Rp + biaya selesai) ÷ (stok barang jadi awal + volume produksi); nol bila pembaginya nol. Beban pokok produk = volume jual (dikirim, semua kanal) × biaya per botol. Afkir = botol dihapus × biaya per botol, dibebankan ke "Beban pokok – afkir dan kedaluwarsa". Saldo akhir = saldo awal + biaya selesai − beban pokok − afkir. Saldo ini **tidak** memuat cukai melekat; cukai melekat dicatat terpisah (K-18a) dan dijumlahkan ke persediaan barang jadi di neraca (K-94).
Saldo awal: L2.E3.SALDO_JADI.

**K-36 Varians produksi.** Pada bulan BP varians nol.
Input: L2.E3.COGM_GL, L2.E3.COGM_KARTU, L2.E3.PAKAI_GL, L2.E3.SUSUT_UKUR (kosong pada bulan BP).

**K-37 Beban pokok penjualan di laporan.** Jumlah dari:
- beban pokok ketiga produk (K-35);
- beban kapasitas menganggur (K-31);
- afkir barang jadi (K-35);
- beban pokok produk ikutan terjual (K-23b);
- beban cukai atas penjualan, beban cukai lunas saat keluar, dan beban cukai barang musnah (K-18a);
- beban penurunan nilai persediaan (K-19, bisa negatif);
- penyusutan dan penghapusan kemasan beredar (K-19a);
- varians (nol) dan pos blok yang tidak dipakai (nol, K-17).

**K-38 Lingkup engine.** Paket hanya berisi engine E3, jadi tidak ada penjualan internal, eliminasi, atau pembagian biaya bersama antar-engine: porsi biaya bersama = 1 dan porsi penjualan internal kosong. Kanal `c` engine dipakai bersama oleh lapis umum (piutang, porsi kena PPN, cadangan kerugian, komisi, pengiriman, listing).

---

## F. Beban penjualan

**K-40† Pengiriman.** Volume jual (botol dikirim per kanal, semua produk, sesudah skenario volume, sebelum retur) × ongkos kirim per botol kanal itu. Tidak diindeks. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.KIRIM_UNIT.

**K-41 Komisi.** Pendapatan neto kanal × persen komisi kanal itu. Dibayar tunai di bulan yang sama, tanpa PPN masukan dan tanpa utang.
Input: L1.8.KOMISI_PCT.

**K-42 Promosi.** Dasar promosi × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.PROMOSI_DASAR.

**K-43 Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Pengiriman + komisi + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL + beban kerugian piutang (K-90) + beban olah dan jual produk ikutan (K-15) + beban penjualan khusus engine (kosong). Beban olah dan jual produk ikutan kena PPN masukan dan masuk utang lain-lain. Tidak ada biaya retur. Penyusutan kemasan beredar **tidak** di sini (beban pokok, K-19a).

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

**K-50 Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG, TIDAK_LANGSUNG, STAF_PABRIK, JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di PRD-65). Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52. Kebutuhan operator per tahap dan jumlah pekerja harian hanya dipakai cek jumlah orang.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = (jam orang di tahap berbasis JAM (K-22) × tarif jam harian + unit **keluar** tahap berbasis BORONG × tarif borongan tahap itu) × indeks upah × (1 + skenario upah), yaitu upah harian engine (K-33), ditambah biaya shift tambahan (K-22a, nol di paket ini). Di paket ini satu-satunya tahap JAM adalah pembotolan dan pita; tidak ada tahap BORONG, jadi upah borongan nol. Tahap berbasis BULANAN (fermentasi dan distilasi, pematangan) tidak menimbulkan upah harian; pekerjanya dibayar lewat gaji bulanan kelompok LANGSUNG.
Input: L2.E3.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN, L2.E3.TARIF_BORONG (kosong).

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok. Pada bulan pembayaran THR (nomor bulan kalender 1–12), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54 Bonus.** Sama dengan THR, memakai faktor bonus dan bulan bonus.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55 BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas. Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur. Iuran bagian karyawan dan potongan PPh 21 tidak dimodelkan terpisah. Iuran atas pekerja harian dan borongan tidak dihitung (lingkup model).
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan borongan bulan itu, hanya LANGSUNG) × hari gaji belum dibayar ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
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

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead pabrik tunai pool 4–10, termasuk bagian mengikuti kegiatan pool 4–6 (K-29a), + energi proses) bulan itu × hari akrual ÷ hari kalender. Pembelian bahan, tebus pita, cukai, dan pembelian kemasan beredar tidak masuk dasar akrual. Akrual tanpa PPN. Lihat juga K-92: hari akrual dan hari utang lain-lain adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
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

**K-80† PPN keluaran.** Terutang pada bulan penjualan. Dasar = pendapatan neto per kanal (setelah potongan, klaim, retur) × porsi kena PPN kanal itu, ditambah penjualan produk ikutan (K-15, seluruhnya kena PPN). Porsi kena PPN = 1 di kedua kanal. Cukai tidak menambah dasar PPN (tidak ada PPN atas harga jual eceran, K-17). PPN keluaran = dasar × tarif PPN.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bahan (K-26) + dasar pembelian non-bahan + belanja modal aset tetap + **pembelian kemasan beredar (K-19a)**. Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead pabrik tunai (pool 4–10) + energi proses + pengiriman + promosi + listing + beban olah dan jual produk ikutan (K-15). Overhead pabrik tunai mencakup bagian dasar dan bagian bertarif pool 4–6 (K-29a). Tebus pita dan cukai tidak masuk dasar PPN masukan. PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan. Satu porsi berlaku untuk semua jenis pembelian.

Tidak masuk dasar PPN masukan: gaji, upah, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96); saldo lebih bayar tidak dipindah ke aset. Di masukan ini saldo PPN kurang bayar di ketiga bulan.

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Jadi beban bulanan bisa negatif bila laba kumulatif turun. Koreksi fiskal positif menambah penghasilan kena pajak. Rugi fiskal awal adalah angka tetap untuk setahun.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96); tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi; tidak ada liabilitas pajak tangguhan tersendiri. Di masukan ini saldo kosong (nol).
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86 PPh final.** Tidak ada penghasilan final di PRD-65 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = pendapatan neto kanal bulan itu (K-14) × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Piutang termasuk PPN; penjualan produk ikutan tidak menimbulkan piutang. Cadangan kerugian kanal = saldo piutang kanal × persen cadangan. Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (disajikan di beban penjualan). Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91 Utang usaha bahan.** Saldo = pembelian bahan bulan itu × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal, pembelian kemasan beredar, tebus pita, dan cukai tidak menimbulkan utang lain-lain.
Input: L1.14.DPO_LAIN.

**K-93 Uang muka.** Uang muka pelanggan (per kanal) dan uang muka pemasok diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Uang muka pelanggan tidak dikenai PPN dalam model.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Persediaan = saldo bahan (K-27) + barang dalam proses (K-34) + barang jadi tanpa cukai (K-35, semua produk) + persediaan produk ikutan (K-23b) + persediaan pita (K-18c) + cukai melekat pada barang jadi (K-18a) − cadangan penurunan nilai (K-19).

**K-95† Aset modal kerja.** (Piutang dana talangan tidak dipakai di PRD-65; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (aset kontrak dan hak ambil-atau-bayar bahan, K-17; nol) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol). **PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96). Kemasan beredar bukan aset modal kerja (K-102).

**K-96† Liabilitas modal kerja.** Utang usaha bahan + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain engine = **utang cukai (K-18b) + liabilitas jaminan kemasan (K-19a)**. Saldo PPN atau PPh yang lebih bayar masuk sebagai angka negatif dan mengurangi pos ini.

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-16)
- − Beban pokok penjualan (K-37)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset, input lain-lain, jaminan kemasan hangus (K-19a), dikurangi beban provisi
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman + bunga sewa + biaya jaminan penundaan cukai (K-18b) − pendapatan bunga − laba selisih kurs (nol)
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap + penyusutan aset hak guna + penyusutan dan penghapusan kemasan beredar (K-19a) + deplesi aset lain engine (nol), yaitu **seluruh** penyusutan yang terjadi bulan itu, termasuk bagian yang masih melekat di persediaan. EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap + aset dalam penyelesaian + aset hak guna + **nilai tercatat neto kemasan beredar (K-19a)** + saldo pajak tangguhan neto (**bertanda**, K-85) + aset tetap lain, investasi, dan kas dibatasi yang dikelola engine (nol) + kas dibatasi lain dan nilai wajar derivatif (nol, K-68).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset
  - − kenaikan aset modal kerja (K-95, termasuk persediaan bahan, WIP, barang jadi, cukai melekat, pita, dan produk ikutan dikurangi cadangan NRV, piutang neto, dan biaya dibayar di muka)
  - \+ kenaikan liabilitas modal kerja (K-96, termasuk utang cukai, liabilitas jaminan kemasan, dan perubahan saldo PPN dan utang PPh bertanda)
  - \+ penyesuaian pengukuran kembali imbalan kerja (pos nonkas yang ikut mengubah liabilitas imbalan kerja)
  - − laba selisih kurs nonkas
  - − perubahan nilai wajar derivatif di laba rugi + kas derivatif

  Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal), dan pembayaran biaya dibayar di muka berada di operasi.
- **Investasi** = hasil pelepasan aset tetap − belanja modal (tanpa PPN) − pembelian kemasan beredar (tanpa PPN, K-19a).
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

## O. Pos memo, isi akun TB, dan definisi pos rinci

### O.1 Engine dan lapis khusus PRD-65 yang tidak memengaruhi laporan
Pos berikut adalah memo, analisis, atau cek, dan tidak masuk KUNCI kecuali yang tercantum di `POS-RINCI.csv`:
- di engine: susut tak terpakai per tahap, kapasitas per bulan (dan termasuk shift tambahan, sama karena tanpa shift), kebutuhan operator dan jam orang tersedia, tahap penentu (nama: pembotolan dan pita), harga neto per botol, margin per botol dan margin kotor per produk (tanpa cukai), bagian variabel beban pokok (HPP variabel; memuat juga beban cukai atas penjualan dan lunas saat keluar dan penyusutan kemasan), upah variabel dan overhead variabel per produk, jam satu shift dan kekurangan jam, target stok pita, nilai pungutan per botol (= tarif per botol), kemasan kembali, kemasan hilang, kemasan dimiliki, nilai buku kemasan per unit, dan semua cek (rendemen, kapasitas, jam orang, kredit produk ikutan, mutasi bahan, barang jadi, produk ikutan, pita, cukai melekat, cadangan, kemasan, jaminan, alokasi habis, neraca massa);
- di lapis 1: analisis biaya variabel dan tetap (kontribusi, titik impas, tingkat leverage operasi, batas aman) dan cek jumlah orang;
- di lapis khusus (semua per produk kecuali disebut lain; nol bila pembaginya nol):
  - harga neto per botol = pendapatan neto produk (semua kanal) ÷ botol terjual;
  - biaya per botol termasuk cukai melekat = biaya per botol (K-35) + cukai melekat rata-rata (K-18a); **tidak** memuat cukai lunas saat keluar, jadi untuk bir sama dengan biaya tanpa cukai; laba kotor per botol = harga neto per botol − angka itu;
  - biaya cairan per botol = biaya bahan molase, malt, buah, dan ragi produk itu ÷ volume produksi; biaya kemasan sekali pakai per botol = biaya tutup dan label ÷ volume produksi; konversi per botol = (overhead per produk + upah langsung + energi proses) ÷ volume produksi;
  - penyusutan kemasan beredar per botol terjual (satu angka) = jumlah penyusutan per putaran semua jenis kemasan (tanpa penghapusan) ÷ jumlah botol terjual semua produk;
  - liabilitas jaminan kemasan (memo) = jumlah saldo jaminan semua jenis (sama dengan K-19a);
  - porsi WIP dalam proses = hari proses ÷ hari barang dalam proses; porsi WIP dalam pematangan = hari pematangan ÷ hari barang dalam proses;
  - kebutuhan bahan per unit (molase, malt, buah), porsi buah, rendemen pematangan, tarif cukai per botol, hari barang dalam proses, dan kemasan keluar: lihat K-24, K-21, K-18, K-34, K-19a;
  - selisih opname cairan (satu angka) = liter hasil opname (aktual; kosong di bulan BP) − jumlah atas produk dari volume produksi × isi liter per botol; di bulan BP bernilai minus liter buku;
  - peta FSLI (19 angka, satu angka per bulan): pendapatan penjualan (pendapatan neto semua produk dan kanal, tanpa produk ikutan); beban pokok bahan dan konversi (beban pokok produk K-35 saja); beban cukai dalam beban pokok (ketiga beban cukai); persediaan bahan baku (empat bahan cair dan ragi); persediaan kemasan dan botol (tutup dan label); WIP dalam proses, dalam pematangan, dan cairan siap botol (saldo WIP × porsi proses, × porsi pematangan, × (1 − kedua porsi)); persediaan barang jadi (saldo barang jadi + cukai melekat); persediaan pita; utang cukai; liabilitas diskon dan retur (arus potongan + retur bulan itu, bukan saldo); piutang usaha bruto; cadangan penurunan nilai; beban kerugian produksi abnormal (afkir + kapasitas menganggur + varians); selisih kurs bahan impor (jumlah atas bahan dari harga impor USD × unit dibeli × (kurs bulan itu − kurs pencatatan)); kemasan beredar neto; penyusutan dan penghapusan kemasan; liabilitas jaminan kemasan. Peta FSLI hanya menjumlah ulang pos engine dan lapis umum. Selisih kurs bahan impor **tidak** dibukukan ke laba rugi (selisih kurs lapis umum nol, K-09).

Kurs pencatatan bahan impor hanya dipakai memo selisih kurs di atas.
Input: L3.PRD65.KURS_CATAT.
Pembanding aktual (botol baik berpita, pita rusak, cukai dibayar, utang cukai buku besar, cukai menurut dokumen, liter di tangki, pendapatan buku besar, register kemasan, jaminan buku besar, selisih kurs buku besar, penyisihan buku besar) kosong pada bulan BP, dan cek yang merujuknya tidak dinilai.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L3.PRD65.BOTOL_BAIK_AKT, L3.PRD65.PITA_RUSAK_AKT, L3.PRD65.CUKAI_BAYAR_AKT, L3.PRD65.UTANG_CUKAI_GL, L3.PRD65.CUKAI_DOKUMEN_AKT, L3.PRD65.LITER_TANGKI_AKT, L3.PRD65.PDPT_GL, L3.PRD65.KEMASAN_REGISTER, L3.PRD65.JAMINAN_GL, L3.PRD65.KURS_GL, L3.PRD65.PENYISIHAN_GL.

### O.2 Isi akun TB laba rugi
Saldo akun laba rugi di `tb_akhir.csv` (kunci `AKUN:<akun>`) = jumlah **kumulatif sejak Januari 2027** sampai bulan itu dari arus bulanan di bawah (tidak ada saldo pembuka akun laba rugi). Tanda: debit positif, kredit negatif. Akun beban (kecuali pengurang beban `BIAYA_DISERAP`) dan akun pengurang pendapatan (potongan, klaim, retur) bersaldo debit; akun pendapatan bersaldo kredit (angka negatif). Biaya pabrik (gaji, upah, BPJS, penyusutan, overhead, energi) dicatat penuh **menurut sifat** di akunnya masing-masing. Bagian yang dibebankan ke produk dikeluarkan lagi lewat akun pengurang beban `BIAYA_DISERAP`, lalu kembali sebagai beban pokok di akun HPP, AFKIR, atau HPP_IKUTAN saat barang keluar dari persediaan. Jadi biaya pabrik yang diserap produk tidak tercatat dua kali; selisih antara `BIAYA_DISERAP` dan bagian konversi di beban pokok adalah perubahan persediaan. Paket berengine tunggal: semua akun diisi engine E3 dan lapis umum, tanpa eliminasi.

| Akun | Arus bulanan yang dijumlah |
|---|---|
| PENJUALAN | − pendapatan kotor semua produk dan kanal (K-10) |
| POTONGAN | potongan dagang (K-11) |
| KLAIM | klaim pelanggan (nol, K-12) |
| RETUR | retur (K-13) |
| PDPT_SAMPINGAN | − penjualan produk ikutan, harga penuh (K-15) |
| HPP | beban pokok ketiga produk (K-35), tanpa cukai, kapasitas menganggur, afkir, produk ikutan, NRV, dan kemasan |
| AFKIR | afkir barang jadi tanpa cukai (K-35) |
| IDLE | beban kapasitas menganggur (K-31) |
| VARIANS | varians produksi (nol di BP) |
| HPP_IKUTAN | beban pokok produk ikutan terjual (K-23b) |
| K18_BEBAN_CUKAI | beban cukai atas penjualan + beban cukai lunas saat keluar + beban cukai barang musnah (K-18a) |
| BEBAN_NRV | beban (pembalikan) penurunan nilai persediaan (K-19), bertanda; kumulatif Maret nol karena cadangan Februari dibalik |
| K18_BEBAN_PENY_KEMASAN | penyusutan kemasan beredar per putaran (K-19a) |
| K18_BEBAN_HAPUS_KEMASAN | penghapusan kemasan hilang (K-19a) |
| K18_PDPT_JAMINAN_HANGUS | − jaminan kemasan hangus (K-19a) |
| K18_BEBAN_JAMINAN_CUKAI | biaya jaminan penundaan cukai (K-18b) |
| BIAYA_DISERAP | − biaya konversi yang diserap ke persediaan = −(upah langsung (K-33) + energi proses (K-28) + overhead per produk (K-32: alokasi pool terserap + bagian mengikuti kegiatan)), jumlah semua produk. Pengurang beban: bersaldo kredit, ditulis negatif. Dihitung dari **produksi** bulan itu, bukan penjualan. **Tidak** termasuk biaya bahan, cukai dan pita, kemasan beredar, kapasitas menganggur (K-31), dan kredit produk ikutan; tidak dikurangi perubahan barang dalam proses |
| ENERGI | energi proses semua produk dan tahap (K-28), penuh sebelum kapitalisasi |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | pool 4, 5, 6: bagian dasar **+** bagian mengikuti kegiatan (K-29, K-29a), penuh |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | pool 7–10 (K-29), penuh |
| GAJI_POKOK | gaji bulanan termasuk lembur, semua kelompok (K-51) |
| UPAH_HARIAN | upah harian LANGSUNG (K-52); tanpa borongan dan tanpa shift tambahan (keduanya nol) |
| THR, BONUS | akrual THR dan bonus semua kelompok (K-53, K-54), bukan pembayarannya |
| BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | iuran perusahaan per program, semua kelompok (K-55) |
| IMBALAN | beban imbalan kerja (K-57) |
| PENY | penyusutan aset tetap semua tujuan (K-62); tanpa kemasan beredar |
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
| K3_ (deplesi, provisi engine, akresi, royalti, pendapatan progres) | nol (K-17) |

`K3_BEBAN_HAK_BAHAN` (beban pokok ambil-atau-bayar bahan) dan akun neraca `K3_HAK_BAHAN` (uang muka hak ambil-atau-bayar bahan) bernilai nol karena blok itu kosong di paket ini (K-17).

**Kontrol TB** (berlaku tiap bulan):
1. Jumlah semua akun neraca = nol.
2. Jumlah semua akun laba rugi, termasuk `PAJAK_KINI` = − laba bersih kumulatif sejak Januari + saldo akun `IDLE`.

`IDLE` adalah satu-satunya akun reklasifikasi yang bernilai di paket ini. Isinya overhead tetap yang tidak terserap (K-31), yang sudah tercatat di akun gaji, penyusutan, dan overhead, dan belum punya akun lawan. Karena itu hanya jumlah inilah yang tercatat dua kali di TB.

### O.2b Isi akun TB neraca
Akun neraca = saldo akhir bulan dengan tanda alami (aset positif; liabilitas, ekuitas, dan pengurang aset negatif). Isinya sama dengan pos neraca kebijakan, dengan rincian berikut:
- PERS_BAHAN = saldo kelima bahan termasuk tutup dan label (K-27); PERS_WIP (K-34); PERS_IKUTAN (K-23b);
- PERS_JADI = saldo barang jadi tanpa cukai (K-35) **+** saldo cukai melekat (K-18a), semua produk;
- K18_PERS_PITA = saldo pita (K-18c); PENYISIHAN_PERS = − saldo cadangan NRV (K-19);
- K18_KEMASAN_BEREDAR = nilai tercatat neto kemasan (K-19a); K18_JAMINAN_KEMASAN = − liabilitas jaminan; K18_UTANG_CUKAI = − jumlah utang cukai (K-18b); K18_UTANG_PAJAK_ROKOK nol;
- ASET_TETAP = harga perolehan aset tetap; AKUM = − akumulasi penyusutan; UTANG_BANK = − (pinjaman berjangka + revolver);
- pajak disajikan **bruto per akun**: PPN_MASUK = PPN masukan kumulatif sejak Januari; UTANG_PPN = − (saldo PPN K-82 + PPN masukan kumulatif sejak Januari); PPH25 = angsuran PPh 25 kumulatif sejak Januari; UTANG_PPH = − (utang PPh K-84 + PPh 25 kumulatif sejak Januari);
- SALDO_LABA = − saldo laba neraca akhir bulan (saldo awal + laba bersih kumulatif − dividen).

### O.3 Definisi pos rinci (`POS-RINCI.csv`)
Satuan "unit" di registry berarti setara botol (produk, unit masuk tahap, produk ikutan), kg atau satuan bahan (bahan), lembar (pita), atau buah (kemasan beredar).
- L2.E3.INPUT_STASIUN [p,s]: unit masuk tahap per produk dalam setara botol (K-21); termasuk yang nanti menjadi susut dan produk ikutan.
- L2.E3.VOL_PROD [p]: botol baik keluar pembotolan (K-23); tidak termasuk produk ikutan dan pita rusak.
- L2.E3.UTIL_PENENTU: utilisasi tertinggi antartahap (K-22); tidak dibatasi 1.
- L2.E3.JAM_ORANG_P [p]: jam orang produk, jumlah ketiga tahap (K-22).
- L2.E3.VOL_IKUTAN [b]: unit produk ikutan terbentuk, semua produk (K-23a); tidak termasuk stok awal.
- L2.E3.KREDIT_IKUTAN [p]: nilai NRV produk ikutan asal produk itu (K-23a); bukan pendapatan produk ikutan.
- L2.E3.PAKAI_M [m]: pemakaian per bahan, semua produk, **sesudah** selisih pakai (K-24).
- L2.E3.HARGA_BAHAN [m]: harga beli per satuan sesudah kurs, bea dan angkut, dan skenario (K-25); bukan harga rata-rata.
- L2.E3.BELI_RP [m]: nilai pembelian bahan tanpa PPN (K-26).
- L2.E3.SALDO_BAHAN [m]: saldo Rp persediaan bahan akhir bulan (K-27).
- L2.E3.ENERGI [p]: energi proses produk, semua tahap dan jenis, sesudah indeks inflasi (K-28); tidak termasuk pool listrik pabrik.
- L2.E3.UPAH_VARIABEL: upah harian tahap JAM (pembotolan) sesudah indeks upah (K-33); **tidak** termasuk gaji bulanan, THR, bonus, BPJS, dan biaya shift tambahan.
- L2.E3.UPAH_PRODUK [p]: seluruh biaya SDM LANGSUNG yang dialokasi ke produk (K-33); termasuk gaji bulanan, upah harian, THR, bonus, dan BPJS kelompok LANGSUNG.
- L2.E3.OVH_GERAK [p]: jumlah ketiga bagian mengikuti kegiatan yang dibebankan ke produk menurut jam mesin (K-29a); tidak termasuk bagian dasar pool.
- L2.E3.FAKTOR_SERAP: min(1; utilisasi penentu ÷ kapasitas normal) (K-31).
- L2.E3.IDLE: beban kapasitas menganggur (K-31).
- L2.E3.OVH_PRODUK [p]: alokasi sepuluh pool (variabel + tetap terserap) + bagian mengikuti kegiatan (K-32); tidak termasuk energi proses, upah langsung, kapasitas menganggur, cukai, dan kemasan beredar.
- L2.E3.BIAYA_PROD [p]: biaya produksi bulan itu sesudah dikurangi kredit produk ikutan (K-34); tidak termasuk WIP awal dan cukai.
- L2.E3.SALDO_WIP [p]: saldo Rp barang dalam proses akhir bulan (K-34).
- L2.E3.HPP_UNIT [p]: biaya rata-rata per botol barang jadi tanpa cukai (K-35).
- L2.E3.HPP [p]: beban pokok produk terjual tanpa cukai (K-35); tidak termasuk afkir, kapasitas menganggur, produk ikutan, NRV, dan kemasan.
- L2.E3.SALDO_JADI [p]: saldo Rp barang jadi akhir bulan tanpa cukai melekat (K-35).
- L2.E3.PDPT_NETO [p,c]: pendapatan neto sesudah potongan, klaim, dan retur (K-14); tanpa PPN, tidak termasuk produk ikutan.
- L2.E3.PITA_TEBUS_UNIT [p]: lembar pita ditebus bulan itu, termasuk untuk pita rusak dan stok (K-18c); nol untuk bir.
- L2.E3.PITA_SALDO [p]: saldo Rp persediaan pita akhir bulan (K-18c); belum melekat pada botol.
- L2.E3.RATA_JADI_PUNGUT [p]: cukai melekat rata-rata per botol barang jadi (K-18a); tidak termasuk cukai lunas saat keluar.
- L2.E3.BEBAN_CUKAI_JUAL [p]: cukai melekat atas botol terjual (K-18a); tidak termasuk cukai lunas saat keluar dan cukai barang musnah.
- L2.E3.BEBAN_CUKAI_KELUAR [p]: cukai lunas saat keluar atas botol terjual (K-18a); hanya bir di masukan ini.
- L2.E3.BEBAN_CUKAI_HAPUS [p]: cukai melekat atas botol afkir dikurangi bagian refund (K-18a); bagian refund tidak termasuk.
- L2.E3.CUKAI_JADI_SALDO [p]: saldo Rp cukai melekat pada barang jadi akhir bulan (K-18a); tidak termasuk pita yang belum terpakai.
- L2.E3.UTANG_CUKAI [p]: saldo utang cukai akhir bulan (K-18b); tidak termasuk pajak rokok (nol).
- L2.E3.BEBAN_JAMINAN_CUKAI: biaya jaminan bank atas penundaan cukai bulan itu (K-18b); beban keuangan, bukan beban pokok.
- L2.E3.CAD_NRV [p]: saldo cadangan penurunan nilai barang jadi akhir bulan (K-19), angka positif.
- L2.E3.KEM_PENY [q]: penyusutan kemasan beredar per putaran (K-19a); tidak termasuk penghapusan kemasan hilang.
- L2.E3.KEM_HAPUS_RP [q]: penghapusan nilai buku kemasan hilang (K-19a); tidak termasuk penyusutan.
- L2.E3.SALDO_KEMASAN [q]: nilai tercatat neto kemasan beredar akhir bulan (K-19a).
- L2.E3.SALDO_JAMINAN [q]: liabilitas uang jaminan kemasan akhir bulan (K-19a).
- L3.PRD65.CUKAI_BOTOL [p]: tarif cukai per botol = tarif per liter × isi liter (K-18).
- L3.PRD65.HARI_BDP_TOTAL [p]: hari proses + hari pematangan + hari siap botol (K-34).
- L3.PRD65.KEMASAN_KELUAR [q]: kemasan keluar bersama penjualan semua produk (K-19a), unit.

---

## P. Anggota dimensi, atribut, dan pembagi

**(a) Dimensi, anggota, dan atribut yang dipakai masukan.** Lingkup `E3` di `anggota.csv` (nama dicocokkan tanpa beda huruf besar; tulis persis):
- produk `p`: `bir dan malt` (botol 0,62 l), `anggur` (0,75 l), `spirit dan minuman campuran` (0,7 l). Satuan produk botol.
- kanal `c`: `distributor berizin`, `pengecer berizin`. Kanal ini juga kanal lapis umum (piutang, DSO, cadangan kerugian, porsi kena PPN, komisi, ongkos kirim, listing).
- tahap `s`, **berurutan dari hulu**: `fermentasi dan distilasi`, `pematangan`, `pembotolan dan pita`. Urutan menentukan alur unit (K-21) dan tahap pertama (input produksi). Atribut `L2.E3.BASIS_UPAH` per tahap (ditulis di kolom atribut `anggota.csv` dan juga di `isian.csv` dengan nilai sama): fermentasi dan distilasi `BULANAN`, pematangan `BULANAN`, pembotolan dan pita `JAM` (K-33). Nama tahap pertama dan ketiga dirujuk langsung oleh lapis khusus (rendemen, produk ikutan).
- bahan `m`: `molase dan gula`, `malt dan biji-bijian`, `buah dan anggur`, `ragi dan bahan pembantu`, `tutup dan label`. Kelima nama dirujuk langsung oleh lapis khusus (kebutuhan per unit dan peta persediaan).
- produk ikutan `b`: `ampas dan ragi bekas`, `karbon dioksida`; keduanya dirujuk langsung oleh lapis khusus.
- energi `j`: `uap proses`, `listrik proses`; keduanya dirujuk langsung oleh lapis khusus.
- kemasan beredar `q`: `botol beredar`, `krat`, `keg`.
- pool `g`, **sepuluh dan berurutan** seperti tabel K-29: `SDM tidak langsung`, `staf pabrik`, `penyusutan pabrik`, `listrik pabrik`, `air dan utilitas`, `pemeliharaan mesin`, `pemeliharaan bangunan`, `rumah tangga pabrik`, `mutu dan sanitasi`, `asuransi pabrik`. Porsi variabel pool (K-30) dibaca menurut nama ini.

Lingkup `L1`:
- kelompok SDM `k`: `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` (nama wajib persis);
- tujuan `u`: `PABRIK`, `JUAL`, `UMUM` (wajib persis);
- departemen `d`: `keuangan dan umum` (satu departemen; beban umum dasar diisi di sini);
- aset `a` dengan atribut `L1.11.TUJUAN`: `tangki fermentasi dan distilasi` (PABRIK), `lini pembotolan baru` (PABRIK; aset baru dari belanja modal Januari dan Februari, siap pakai Februari), `truk distribusi` (JUAL; dilepas Maret), `peralatan kantor` (UMUM). Tujuan juga diisi di `isian.csv`;
- sewa `l` dengan atribut `L1.12.TUJUAN_SEWA`: `gudang barang jadi sewaan` (PABRIK; mulai Februari; penyusutan hak gunanya masuk pool 3);
- fasilitas `f` dengan atribut `L1.12.JENIS`: `kredit investasi` (BERJANGKA), `rekening koran` (REVOLVER).

Dimensi lain (peta GL `n`) tidak punya anggota; blok yang memakainya netral.
Daftar dimensi (tidak diisi nilai, anggotanya dari `anggota.csv` di atas): L2.E3.PRODUK, L2.E3.KANAL, L2.E3.STASIUN, L2.E3.BAHAN, L2.E3.IKUTAN, L2.E3.JENIS_ENERGI, L2.E3.POOL, L2.E3.KEMASAN, dan dimensi lapis khusus yang mengisinya L3.PRD65.PRODUK, L3.PRD65.KANAL, L3.PRD65.STASIUN, L3.PRD65.BAHAN, L3.PRD65.IKUTAN, L3.PRD65.ENERGI, L3.PRD65.KEMASAN.

Isian teks di `isian.csv` (bukan angka): status bulan `BP` (L1.1.STATUS), basis upah per tahap (di atas), tujuan aset dan sewa, jenis fasilitas, dan bulan (`2020-01` dan seterusnya) untuk tanggal register, bulan siap pakai, bulan lepas, dan bulan mulai sewa.

**(b) Pembagi yang bisa nol pada masukan ini dan perlakuannya.**
- **Nilai pita rata-rata bir: pembagi nol dan hasilnya nol** (K-18c). Bir seluruhnya lunas saat keluar, stok pita awal nol, dan pita ditebus nol, jadi (stok pita awal + ditebus) = 0 di ketiga bulan; nilai rata-rata, nilai pita terpakai, saldo pita, dan cukai melekat bir semuanya nol. Cukai melekat rata-rata bir: pembaginya (stok jadi awal + produksi) tidak nol, pembilangnya nol, jadi nol.
- Harga rata-rata bahan, nilai rata-rata produk ikutan, biaya rata-rata barang jadi, cukai melekat rata-rata, dan nilai pita rata-rata anggur dan spirit: nol bila (stok awal + masuk bulan itu) nol (K-27, K-23b, K-35, K-18a, K-18c). Pada masukan ini pembagi itu tidak nol, kecuali pita bir di atas.
- Nilai buku kemasan per unit: nol bila (kemasan dimiliki awal + dibeli) nol (K-19a). Tidak terjadi; pembelian keg nol di Januari dan Februari, tetapi keg dimiliki awal positif. Penyusutan kemasan: nol bila putaran kosong; tidak terjadi.
- Kebutuhan bahan per unit: nol bila yield cairan nol (K-24). Harga bahan: nol bila (1 − persen bea dan angkut) nol (K-25). Tidak terjadi.
- Utilisasi tahap: nol bila jam tersedia tahap nol (K-22). Tidak terjadi.
- Alokasi pool dan bagian mengikuti kegiatan: bila jumlah basis atas semua produk nol, alokasi nol dan pool itu masuk beban kapasitas menganggur (K-31, K-32). Tidak terjadi: jam orang, jam mesin, luas, dan volume produksi ketiga produk positif.
- **Tanpa penjaga** (nol akan membuat mesin galat, bukan nol): utilisasi kapasitas normal (K-31), jumlah jam orang semua produk (K-33), hasil kali rendemen hilir (K-21; rendemen tahap yang diisi nol), dan hari kalender. Pada masukan ini semuanya positif.
- Pos memo per botol (harga neto, biaya, laba kotor, cairan, kemasan, konversi, penyusutan kemasan per botol terjual) dan porsi WIP bernilai nol bila pembaginya nol; tidak terjadi. Bagian variabel beban pokok per produk dibagi volume produksi tanpa penjaga (memo saja).
- Bulan terakhir (Maret 2027) memakai nilai bulan itu sendiri untuk "bulan berikut" (K-03): target stok barang jadi, bahan, produk ikutan, dan pita.
