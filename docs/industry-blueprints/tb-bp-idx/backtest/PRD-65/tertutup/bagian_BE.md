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
