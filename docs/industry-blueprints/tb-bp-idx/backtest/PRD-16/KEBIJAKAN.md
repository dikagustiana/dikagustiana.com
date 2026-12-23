# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-16 (pabrik baja kecil: baja batang dan profil, lembaran slitting, baja struktur fabrikasi)

Paket: lapis 1 umum, engine E3 (konversi rendemen: bahan masuk, rendemen per tahap, produk ikutan), lapis khusus PRD-16 (harga jual dari harga acuan dan premi kanal, rute produk per tahap, scale loss dan gas furnace, rolling mill sebagai tahap penentu dengan shift tambahan, scrap dari tiga tahap, kontrak proyek menurut progres).
Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, dan BP-SKEMA §1–§3.

Dokumen ini menjelaskan cara templat **dimaksudkan** menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03 dan PRD-01; kebijakan yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, dan untuk yang bertanda itu jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus engine E3 dan PRD-16. Masukan (`masukan/`) sudah ditetapkan; kebijakan ini menerangkan cara menghitung dari masukan itu.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan produk, produk ikutan (scrap), dan semua bahan (billet, coil, plat dan profil, kawat las dan cat, kemasan dan pengikat) adalah **ton**; listrik dalam kWh; gas furnace dalam satuan gas sesuai harga gas. Harga dan tarif per satuan berarti per ton (atau per kWh, per satuan gas, per jam). Unit dan jam boleh pecahan. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga jual, harga bahan, dan tarif jasa adalah harga **tanpa PPN**.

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
- Tidak diindeks (nilai nominal bulan itu): harga jual, harga acuan dan premi harga jual, harga bahan (termasuk harga billet per bulan dan persen potongan lot), harga jual scrap, nilai kontrak, ongkos kirim per ton, listing, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume jual (SKEN_VOL); harga jual daftar dan harga jual produk ikutan (SKEN_HARGA); harga bahan sesudah potongan lot (SKEN_BAHAN); harga energi proses dan pool listrik pabrik, baik bagian dasar maupun bagian bertarif (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, tarif borongan, dan biaya per shift tambahan (SKEN_UPAH). Nilai kontrak dan persen kemajuan kontrak tidak dikalikan skenario apa pun, tetapi penagihan kontrak ikut skenario volume dan harga (K-15a).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09 Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD dikonversi dengan kurs bulan itu (di PRD-16 kosong). Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada skenario dasar seluruhnya kosong.
Input: L1.1.KURS, L2.E3.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

## B. Penjualan dan pendapatan (engine E3)

**K-10 Pengakuan pendapatan.** Pendapatan penjualan diakui pada bulan baja dikirim ke pelanggan, untuk kedua kanal. Volume jual per produk × kanal (ton) = input volume × (1 + skenario volume). Pendapatan kotor = volume jual × harga daftar (K-10a) × (1 + skenario harga). Pasangan produk × kanal yang volumenya kosong tidak menghasilkan pendapatan (di masukan ini baja struktur fabrikasi hanya dijual ke kanal proyek dan kontraktor). Kanal proyek dan kontraktor juga memakai pengakuan pendapatan kontrak menurut progres (K-15a). Pendapatan progres adalah **penyesuaian** atas pendapatan penjualan kanal itu: penjualan ke kanal proyek tetap dihitung per produk (untuk piutang, PPN, dan beban pokok), tetapi jumlah pendapatan kanal itu di laporan menjadi sama dengan kemajuan kontrak bulan itu.
Input: L2.E3.VOL_JUAL.

**K-10a Harga daftar dari harga acuan.** Harga daftar per produk × kanal (Rp per ton, tanpa PPN, tidak diindeks) dihitung di lapis khusus:
harga daftar = (harga acuan produk bulan itu + premi kanal) × (1 − porsi potongan pendek × potongan harga potongan pendek − (1 − porsi grade utama) × potongan harga grade kedua).
- Porsi dan potongan potongan pendek hanya diisi untuk baja batang dan lembaran; untuk baja struktur suku itu nol.
- Harga daftar terbentuk juga untuk pasangan produk × kanal yang volumenya kosong (memo saja, tidak menghasilkan pendapatan).
- Harga acuan baja batang dan lembaran berubah per bulan; baja struktur satu nilai untuk semua bulan.

Input: L3.PRD16.HARGA_ACUAN, L3.PRD16.PREMI_HARGA, L3.PRD16.PORSI_PENDEK, L3.PRD16.DISKON_PENDEK, L3.PRD16.PORSI_GRADE_A, L3.PRD16.DISKON_GRADE_B (bersama-sama mengisi L2.E3.HARGA; jangan mengisi L2.E3.HARGA).
Harga daftar tercantum sebagai pos rinci L3.PRD16.HARGA_DAFTAR.

**K-11 Potongan dagang.** Persen dari pendapatan kotor, per produk × kanal, dipotong di faktur. Mengurangi pendapatan dan dasar PPN.
Input: L2.E3.DISKON_PCT.

**K-12 Klaim pelanggan.** Persen dari pendapatan kotor (bukan dari pendapatan sesudah potongan). Mengurangi pendapatan dan dasar PPN pada bulan penjualan. Di masukan ini hanya kanal proyek dan kontraktor yang punya klaim.
Input: L2.E3.KLAIM_PCT.

**K-13 Retur.** Retur = persen retur × (pendapatan kotor − potongan dagang), diakui pada bulan penjualan, mengurangi pendapatan dan dasar PPN. Barang retur dianggap rusak dan **tidak** kembali ke persediaan; beban pokok tetap dihitung dari volume yang dikirim. Tidak ada biaya penanganan retur di paket ini. Di masukan ini hanya kanal distributor dan toko besi yang punya retur.
Input: L2.E3.RETUR_PCT. L2.E3.BEBAN_JUAL_LAIN kosong.

**K-14 Pendapatan neto penjualan.** Per produk × kanal = kotor − potongan − klaim − retur. Pendapatan neto penjualan per kanal (jumlah atas produk) adalah **dasar tagihan**: dasar piutang (K-90), dasar PPN keluaran (K-80), dan, untuk kanal kontrak, penagihan kontrak bulan itu (K-15a).

**K-15 Penjualan produk ikutan.** Produk ikutan (scrap mill dan afal: miss roll dan crop mill, sisa lebar dan ujung slitting, sisa potong fabrikasi) terbentuk di proses (K-23a) dan dijual dari persediaannya (K-23b). Pendapatannya = ton produk ikutan terjual × harga jual scrap bulan itu × (1 + skenario harga), disajikan sebagai bagian pendapatan bersih ("penjualan produk sampingan"), dianggap tunai (tanpa piutang), dan dikenai PPN keluaran penuh pada tarif umum (tanpa porsi kena PPN kanal).
Beban olah dan jual produk ikutan = pendapatan produk ikutan × persen biaya olah dan jual. Beban ini disajikan di beban penjualan (K-44), kena PPN masukan, dan masuk utang lain-lain.
Input: L3.PRD16.HARGA_IKUTAN_L3 (per bulan; mengisi L2.E3.HARGA_IKUTAN, jangan mengisi L2.E3.HARGA_IKUTAN), L3.PRD16.BIAYA_OLAH_IKUTAN (mengisi L2.E3.BIAYA_IKUTAN_PCT, jangan mengisi L2.E3.BIAYA_IKUTAN_PCT).

**K-15a Kontrak proyek menurut progres (kanal proyek dan kontraktor).** Kanal yang punya nilai kontrak (di paket ini hanya proyek dan kontraktor) memakai pengakuan menurut progres; kanal tanpa nilai kontrak tidak terkena blok ini.
1. **Penagihan kontrak bulan itu** = pendapatan neto penjualan **semua produk** kanal itu bulan itu (K-14). Jadi baja batang dan lembaran yang dikirim ke kanal proyek ikut dianggap tagihan kontrak, bukan hanya baja struktur. Tidak ada isian termin tersendiri.
2. **Pendapatan kontrak menurut progres** bulan itu = persen kemajuan kontrak **bulan itu** × nilai kontrak − penagihan kontrak bulan itu. Persen kemajuan adalah kemajuan yang terjadi dalam bulan itu, bukan kemajuan kumulatif. Nilai kontrak dan persen kemajuan tidak dikalikan skenario harga atau volume, sedangkan penagihan ikut skenario (lewat K-10). Pendapatan progres bisa negatif (penagihan di atas progres). Akibatnya pendapatan neto penjualan kanal itu + pendapatan progres = persen kemajuan bulan itu × nilai kontrak, berapa pun ton dan harga yang dikirim ke kanal itu.
3. **Posisi kontrak neto akhir** = saldo aset kontrak bulan lalu − saldo liabilitas kontrak bulan lalu + pendapatan progres bulan itu. Bila posisi itu positif, seluruhnya menjadi **aset kontrak** dan liabilitas kontrak nol; bila negatif, nilai mutlaknya menjadi **liabilitas kontrak** dan aset kontrak nol. Aset dan liabilitas kontrak tidak pernah muncul bersamaan pada satu kanal.
4. Pendapatan progres masuk pendapatan bersih (K-16) dan dasar komisi kanal itu (K-41), tetapi **tidak** masuk dasar piutang, cadangan kerugian piutang, atau PPN keluaran. Tidak ada biaya kontrak menurut progres: beban pokok tetap mengikuti ton yang dikirim (K-35). Pendapatan progres tidak menyentuh kas; pengaruh kasnya nol lewat perubahan aset kontrak (aset modal kerja, K-95) dan liabilitas kontrak (liabilitas modal kerja, K-96).

Input: L3.PRD16.NILAI_KONTRAK (mengisi L2.E3.NILAI_KONTRAK kanal proyek dan kontraktor), L3.PRD16.PCT_SELESAI (mengisi L2.E3.PCT_SELESAI kanal proyek dan kontraktor). Jangan mengisi L2.E3.NILAI_KONTRAK dan L2.E3.PCT_SELESAI.
Saldo awal: L2.E3.SALDO_ASET_KONTRAK, L2.E3.SALDO_LIAB_KONTRAK (per kanal; di masukan ini hanya liabilitas kontrak kanal proyek dan kontraktor yang tidak nol).

**K-16 Pendapatan total.** Pendapatan bersih di laporan = jumlah pendapatan neto penjualan semua produk dan kanal (K-14) + pendapatan kontrak menurut progres (K-15a, bertanda) + penjualan produk ikutan (K-15). Tidak ada kanal internal (porsi penjualan internal kosong), jadi tidak ada eliminasi.
Input: L2.E3.PORSI_INTERNAL (kosong).

**K-17 Blok engine yang tidak dipakai bisnis ini.** Royalti dan iuran, cukai dan pita, pajak rokok, PPN berbasis harga eceran, cadangan penurunan nilai barang jadi, kemasan beredar dan jaminannya, aset tetap dan provisi yang dikelola engine, harga bahan dalam USD, selisih pemakaian bahan, dan tarif borongan per produk: semuanya netral karena inputnya kosong. Blok hak ambil-atau-bayar bahan (uang muka hak, pemakaian, dan hak yang hangus) juga kosong.
Input: L2.E3.BEBAN_ROYALTI, L2.E3.HARI_BAYAR_ROYALTI, L2.E3.PUNGUT_TARIF, L2.E3.PUNGUT_PAJAK_PCT, L2.E3.PUNGUT_PORSI_KELUAR, L2.E3.PUNGUT_RUSAK_PCT, L2.E3.PUNGUT_DIO_PITA, L2.E3.PUNGUT_TUNDA_PCT, L2.E3.PUNGUT_HARI_TUNDA, L2.E3.PUNGUT_JAMINAN_PCT, L2.E3.PUNGUT_REFUND_PCT, L2.E3.PPN_HT_HJE, L2.E3.PPN_HT_TARIF, L2.E3.CAD_NRV_UNIT, L2.E3.KEMASAN, L2.E3.KEM_HARGA, L2.E3.KEM_BELI, L2.E3.KEM_KELUAR, L2.E3.KEM_KEMBALI_PCT, L2.E3.KEM_HILANG_PCT, L2.E3.KEM_PUTARAN, L2.E3.KEM_JAMINAN_UNIT, L2.E3.CAPEX_ASET_LAIN, L2.E3.DEPLESI_ASET_LAIN, L2.E3.BEBAN_PROVISI, L2.E3.AKRESI_LAIN, L2.E3.REALISASI_PROVISI, L2.E3.BAYAR_HAK_BAHAN, L2.E3.PAKAI_HAK_BAHAN, L2.E3.HANGUS_HAK_BAHAN, L2.E3.HARGA_USD, L2.E3.SELISIH_PAKAI, L2.E3.TARIF_BORONG_PRODUK.
Saldo awal (nol): L2.E3.SALDO_HAK_BAHAN, L2.E3.SALDO_ASET_LAIN, L2.E3.SALDO_PROVISI_LAIN, L2.E3.SALDO_UTANG_ROYALTI, L2.E3.PITA_STOK_UNIT, L2.E3.PITA_SALDO, L2.E3.CUKAI_JADI_SALDO, L2.E3.UTANG_CUKAI, L2.E3.UTANG_PAJAK_ROKOK, L2.E3.CAD_NRV, L2.E3.KEM_PASAR, L2.E3.KEM_MILIK, L2.E3.SALDO_KEMASAN, L2.E3.SALDO_JAMINAN.

---

## C. Kapasitas, rute, rendemen, dan rencana produksi

**K-20 Jam tersedia (shift dasar).** Jam tersedia per tahap = hari kerja (K-05) × jumlah shift × jam per shift × jumlah lini × (1 − persen henti tahap itu). Persen henti diisi per tahap di lapis khusus (rolling mill termasuk waktu ganti ukuran).
Input: L2.E3.SHIFT, L2.E3.JAM_SHIFT, L2.E3.LINI, L3.PRD16.HENTI_FURNACE, L3.PRD16.HENTI_MILL, L3.PRD16.HENTI_SLIT, L3.PRD16.HENTI_FAB (masing-masing mengisi L2.E3.HENTI_PCT tahapnya; jangan mengisi L2.E3.HENTI_PCT).
Input yang hanya dipakai pembanding kapasitas dan cek jumlah orang (tidak memengaruhi laporan): kapasitas input per jam per lini, orang per lini, dan jumlah pekerja harian: L2.E3.KAP_JAM, L2.E3.ORANG_PER_LINI, L2.E3.HC_HARIAN.

**K-20a Rute produk.** Empat tahap berurutan dari hulu ke hilir: pemanasan ulang billet, rolling mill, slitting dan shearing, fabrikasi struktur. Tiap produk hanya melalui sebagian tahap; tahap yang tidak dilalui ditandai "tidak melalui tahap" (YA):
- baja batang dan profil: pemanasan ulang billet → rolling mill (tidak melalui slitting dan fabrikasi);
- lembaran slitting: slitting dan shearing saja;
- baja struktur fabrikasi: fabrikasi struktur saja.

Di tahap yang tidak dilalui, produk itu **tidak punya** ton masuk, ton keluar, jam mesin, jam orang, energi, produk ikutan, maupun upah borongan, dan rendemennya di tahap itu dianggap 1 (tidak memengaruhi alur massa tahap lain).
Input: L2.E3.TIDAK_LEWAT.

**K-21 Alur massa antartahap dan rendemen.** Rendemen suatu tahap = ton keluar bagus ÷ ton masuk tahap itu. Ton keluar tahap = ton masuk × rendemen tahap. Ton keluar tahap terakhir yang dilalui = volume produksi (ton barang jadi, K-23). Karena itu ton masuk tahap s yang dilalui = volume produksi ÷ hasil kali rendemen efektif semua tahap dari s sampai tahap terakhir (termasuk s), dengan rendemen efektif 1 untuk tahap yang tidak dilalui dan untuk rendemen yang kosong. Ton masuk tahap pertama yang dilalui produk disebut **input produksi** (batang: ton billet masuk furnace; lembaran: ton coil masuk slitting; struktur: ton plat dan profil masuk fabrikasi).
Rendemen per tahap (hanya untuk produk yang melaluinya):
- pemanasan ulang billet: 1 − scale loss furnace;
- rolling mill: rendemen mill terhadap billet masuk mill;
- slitting dan shearing: rendemen coil menjadi lembaran;
- fabrikasi struktur: rendemen fabrikasi.

Susut tak terpakai per tahap (= 1 − rendemen efektif − porsi produk ikutan) hanya memo; untuk tahap yang tidak dilalui nilainya nol.
Input: L3.PRD16.SCALE_LOSS (lewat rendemen furnace = 1 − scale loss), L3.PRD16.REND_MILL, L3.PRD16.REND_SLIT, L3.PRD16.REND_FAB (semuanya mengisi L2.E3.REND_PCT tahap masing-masing; jangan mengisi L2.E3.REND_PCT).

**K-22 Jam mesin, jam orang, utilisasi.** Jam mesin per tahap = jumlah atas produk dari ton **masuk** tahap × jam mesin per ton masuk. Jam orang dihitung dengan cara yang sama memakai jam orang per ton masuk. Utilisasi tahap = jam mesin ÷ jam tersedia **shift dasar** (K-20); nilainya boleh di atas 1; tahap dengan jam tersedia nol berutilisasi nol. Utilisasi penentu = utilisasi tertinggi di antara keempat tahap (di skenario ini rolling mill). Jam mesin dan jam orang **per produk** = jumlah atas semua tahap yang dilalui.
Input: L3.PRD16.JAM_FURNACE, L3.PRD16.JAM_MILL, L3.PRD16.JAM_SLIT, L3.PRD16.JAM_LAS (jam mesin per ton masuk furnace, mill, slitting, dan fabrikasi; mengisi L2.E3.JAM_MESIN_UNIT, jangan mengisi L2.E3.JAM_MESIN_UNIT), L3.PRD16.JAM_ORANG_TAHAP (mengisi L2.E3.JAM_ORANG_UNIT, jangan mengisi L2.E3.JAM_ORANG_UNIT).

**K-22a Shift tambahan.** Tiap tahap boleh punya shift cadangan (di paket ini hanya rolling mill: satu shift, biaya Rp 45 jt per bulan pada tingkat upah awal).
- Jam mesin per shift = hari kerja × jam per shift × jumlah lini × (1 − persen henti), yaitu jam satu shift.
- Kekurangan jam = max(0; jam mesin dibutuhkan − jam tersedia shift dasar).
- Shift tambahan yang dibuka = min(shift cadangan; kekurangan jam ÷ jam mesin per shift, **dibulatkan ke atas ke bilangan bulat**). Bila shift cadangan kosong atau jam per shift nol, tidak ada shift yang dibuka. Jadi kekurangan sekecil apa pun membuka satu shift penuh.
- Jam tersedia termasuk shift tambahan = jam tersedia shift dasar + shift dibuka × jam mesin per shift (hanya untuk cek kapasitas).

Biaya shift tambahan tahap = shift dibuka × biaya per shift per bulan × indeks upah × (1 + skenario upah). Biaya ini bukan per ton: ia melompat saat shift dibuka. Biaya ini menjadi bagian upah harian dan borongan kelompok LANGSUNG di lapis umum (K-52), ikut dasar utang gaji (K-56), tidak menambah dasar BPJS, dan ikut dialokasikan ke produk bersama seluruh biaya SDM langsung (K-33). Shift tambahan **tidak** mengubah utilisasi (K-22) dan faktor serap (K-31). Pada masukan ini jam mesin rolling mill melebihi jam tersedia shift dasar di Februari dan Maret, sehingga satu shift dibuka di kedua bulan itu; di Januari tidak ada.
Input: L2.E3.SHIFT_CADANGAN, L2.E3.BIAYA_SHIFT_DASAR.

**K-23 Rencana barang jadi.** Target stok akhir barang jadi (ton) = volume jual produk bulan berikut (semua kanal, K-03) × hari stok barang jadi ÷ hari kalender **bulan itu**. Ton dihapus (susut opname) = stok barang jadi awal bulan × persen susut opname (diisi untuk batang dan lembaran). Volume produksi = volume jual + target stok akhir + ton dihapus − stok awal, minimal nol. Stok akhir = stok awal + produksi − jual − dihapus.
Input: L3.PRD16.HARI_STOK_JADI (mengisi L2.E3.DIO_JADI), L3.PRD16.SUSUT_OPNAME (mengisi L2.E3.PENGHAPUSAN_PCT). Jangan mengisi L2.E3.DIO_JADI dan L2.E3.PENGHAPUSAN_PCT.
Saldo awal: L2.E3.STOK_JADI_UNIT.

**K-23a Produk ikutan terbentuk dan kreditnya.** Satu jenis produk ikutan, scrap mill dan afal, terbentuk di tiga tahap = ton masuk tahap × porsi scrap tahap itu:
- rolling mill (baja batang): porsi miss roll dan crop;
- slitting dan shearing (lembaran): porsi sisa lebar dan ujung;
- fabrikasi struktur (baja struktur): porsi sisa potong.

Pemanasan ulang billet tidak menghasilkan produk ikutan (scale loss adalah susut). Jumlah ton terbentuk = jumlah atas produk dan tahap.
Nilai realisasi neto (NRV) per ton produk ikutan = harga jual scrap bulan itu × (1 + skenario harga) × (1 − persen biaya olah dan jual).
Produk ikutan dinilai pada NRV saat terbentuk: nilai masuk persediaan produk ikutan = ton terbentuk × NRV. Jumlah yang sama **mengurangi** biaya produksi produk utama asalnya (kredit produk ikutan per produk = ton scrap asal produk itu × NRV).
Input: L3.PRD16.KOEF_SCRAP_MILL, L3.PRD16.KOEF_SCRAP_SLIT, L3.PRD16.KOEF_SCRAP_FAB (mengisi L2.E3.KOEF_IKUTAN tahap masing-masing; jangan mengisi L2.E3.KOEF_IKUTAN), L3.PRD16.HARGA_IKUTAN_L3, L3.PRD16.BIAYA_OLAH_IKUTAN.

**K-23b Persediaan dan penjualan produk ikutan.** Target stok akhir produk ikutan (ton) = ton terbentuk bulan berikut (K-03) × hari stok produk ikutan ÷ hari kalender bulan itu. Ton terjual = max(0; stok awal + ton terbentuk − target stok akhir). Stok akhir = stok awal + terbentuk − terjual.
Metode rata-rata tertimbang bulanan: nilai rata-rata per ton = (saldo Rp awal + nilai masuk bulan itu) ÷ (stok awal + ton terbentuk); nol bila pembaginya nol. Beban pokok produk ikutan = ton terjual × nilai rata-rata. Saldo akhir Rp = saldo awal + nilai masuk − beban pokok produk ikutan. Beban pokok produk ikutan masuk beban pokok penjualan (K-37). Pendapatannya di K-15 memakai harga jual penuh, bukan NRV.
Input: L2.E3.DIO_IKUTAN.
Saldo awal: L2.E3.STOK_IKUTAN_UNIT, L2.E3.SALDO_IKUTAN.

---

## D. Bahan dan energi

**K-24 Pemakaian bahan.** Dua jalur, dijumlahkan per produk × bahan:
- bahan utama per ton masuk: input produksi (K-21) × kebutuhan bahan per ton masuk × (1 − porsi pekerjaan ulang produk itu). Baja batang memakai billet (per ton masuk furnace), lembaran memakai hot rolled coil (per ton masuk slitting), dan baja struktur memakai plat dan profil baja (per ton masuk fabrikasi). Porsi pekerjaan ulang hanya diisi untuk baja struktur; ia **mengurangi** pemakaian bahan utama (dianggap sisa yang didaur ulang menggantikan bahan baru) dan tidak menambah jam, upah, atau ton masuk;
- bahan per ton barang jadi: volume produksi × kebutuhan per ton barang jadi. Kawat las dan cat hanya untuk baja struktur; kemasan dan pengikat untuk ketiga produk.

Pemakaian rencana = jumlah kedua jalur (selisih pemakaian kosong, K-17). Pemakaian per bahan = jumlah atas produk. Satuan semua bahan adalah ton.
Input: L3.PRD16.RESEP_BILLET, L3.PRD16.RESEP_COIL, L3.PRD16.RESEP_PLAT (mengisi L2.E3.RESEP_MASUK bahan masing-masing), L3.PRD16.KAWAT_TON, L3.PRD16.KEMASAN_TON (mengisi L2.E3.RESEP_KELUAR bahan masing-masing), L3.PRD16.ULANG_FAB (mengisi L2.E3.REWORK_PCT). Jangan mengisi L2.E3.RESEP_MASUK, L2.E3.RESEP_KELUAR, L2.E3.REWORK_PCT.

**K-25 Harga bahan.** Harga bahan per ton (tanpa PPN, tidak diindeks) = harga dari lapis khusus ÷ (1 − persen potongan lot bahan itu) × (1 + skenario bahan). Bila (1 − persen potongan lot) nol, harga nol.
- Billet: harga billet landed per bulan; potongan lot diisi.
- Hot rolled coil: harga coil landed; potongan lot diisi.
- Plat dan profil baja, kawat las dan cat, kemasan dan pengikat: harga masing-masing; potongan lot kosong, jadi harga dipakai apa adanya.

Catatan arti: persen potongan lot **menaikkan** harga per ton yang dicatat (harga dibagi 1 − persen), seperti susut tonase yang dibayar penuh; ia bukan potongan harga yang menurunkan harga. Tonase pemakaian, pembelian, dan stok bahan tetap ton yang dipakai.
Input: L3.PRD16.HARGA_BILLET, L3.PRD16.HARGA_COIL, L3.PRD16.HARGA_PLAT, L3.PRD16.HARGA_KAWAT, L3.PRD16.HARGA_KEMASAN (mengisi L2.E3.HARGA_LOKAL bahan masing-masing), L3.PRD16.POTONGAN_LOT (mengisi L2.E3.REFAKSI_PCT). Jangan mengisi L2.E3.HARGA_LOKAL dan L2.E3.REFAKSI_PCT. L2.E3.HARGA_USD kosong (K-17); L1.1.KURS tidak dipakai.

**K-26 Pembelian bahan.** Target stok akhir bahan = pemakaian bahan bulan berikut (K-03) × hari stok bahan bulan itu ÷ hari kalender bulan itu. Pembelian (ton) = pemakaian + target stok akhir − stok awal, minimal nol. Pembelian (Rp) = pembelian ton × harga bahan bulan itu (K-25). Hari stok billet berubah per bulan; bahan lain satu nilai.
Input: L3.PRD16.HARI_STOK_BAHAN (mengisi L2.E3.DIO_BAHAN; jangan mengisi L2.E3.DIO_BAHAN).

**K-27 Metode biaya bahan: rata-rata tertimbang bulanan.** Harga rata-rata bulan itu = (saldo Rp awal + pembelian Rp) ÷ (stok ton awal + pembelian ton); nol bila pembaginya nol. Pemakaian Rp = pemakaian ton × harga rata-rata. Saldo akhir Rp = saldo awal + pembelian − pemakaian. Biaya bahan per produk = pemakaian produk itu × harga rata-rata bahan.
Saldo awal: L2.E3.STOK_UNIT, L2.E3.SALDO_BAHAN.

**K-28 Energi proses.** Dibebankan langsung ke produk sebagai biaya variabel, tidak lewat pool: ton **masuk** tahap × pemakaian energi per ton masuk × harga energi × indeks inflasi × (1 + skenario energi), dijumlah atas tahap dan jenis energi.
- Gas furnace di pemanasan ulang billet (baja batang): pemakaian per ton masuk = gas per ton billet masuk × (1 + tambahan gas karena billet tertahan bulan itu). Pemakaian efektif ini tercantum sebagai pos rinci L3.PRD16.GAS_EFEKTIF.
- Listrik di rolling mill (baja batang), slitting dan shearing (lembaran), dan fabrikasi struktur (baja struktur), masing-masing kWh per ton masuk tahap itu.
- Tidak ada listrik proses di furnace dan tidak ada gas di tahap lain.

Input: L3.PRD16.GAS_TON, L3.PRD16.TUNDA_PCT (keduanya lewat gas efektif per ton), L3.PRD16.LISTRIK_MILL, L3.PRD16.LISTRIK_SLIT, L3.PRD16.LISTRIK_FAB (mengisi L2.E3.ENERGI_UNIT), L3.PRD16.HARGA_GAS, L3.PRD16.HARGA_LISTRIK (mengisi L2.E3.HARGA_ENERGI). Jangan mengisi L2.E3.ENERGI_UNIT dan L2.E3.HARGA_ENERGI.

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
| 9 | Mutu, laboratorium, sanitasi | Dasar × indeks inflasi | TETAP | volume produksi (ton jadi) |
| 10 | Asuransi pabrik | Dasar × indeks inflasi | TETAP | jam mesin |

Pool 1–3 dikalikan porsi biaya bersama engine; porsi itu 1 karena paket hanya berisi satu engine. Jam orang, jam mesin, dan volume produksi per produk menurut K-22 dan K-23. Pool 3 di paket ini memuat penyusutan lini furnace dan rolling mill, mesin las otomatis baru (mulai bulan siap pakai), dan aset hak guna gudang coil sewaan (mulai bulan mulai sewa).
Input: L2.E3.POOL_LISTRIK_DASAR, L2.E3.POOL_AIR_DASAR, L2.E3.POOL_PEML_MESIN_DASAR, L2.E3.POOL_PEML_BANG_DASAR, L2.E3.POOL_RT_PABRIK_DASAR, L2.E3.POOL_MUTU_DASAR, L2.E3.POOL_ASURANSI_PABRIK_DASAR, L2.E3.LUAS_PRODUK, L2.E3.PORSI_BERSAMA (= 1).

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 punya tarif per jam mesin, pada harga awal; ketiganya diisi di paket ini. Bagian mengikuti kegiatan pool itu = tarif × jumlah jam mesin semua produk dan semua tahap bulan itu (K-22) × indeks inflasi, dan untuk listrik juga × (1 + skenario energi). Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk overhead pabrik tunai, dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke produk menurut porsi jam mesin produk terhadap jumlah jam mesin semua produk, seluruhnya variabel, tanpa faktor serap. Ia menambah overhead per produk (K-34).

Input: L2.E3.POOL_LISTRIK_TARIF, L2.E3.POOL_AIR_TARIF, L2.E3.POOL_PEML_MESIN_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (untuk pool 4–6: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap. Di paket ini porsi variabel diisi untuk SDM tidak langsung, listrik pabrik, air dan utilitas, pemeliharaan mesin, dan mutu dan sanitasi.
Input: L2.E3.POOL_VAR_PCT.

**K-31 Kapasitas normal dan beban kapasitas menganggur (PSAK 202).** Faktor serap = min(1; utilisasi penentu ÷ utilisasi kapasitas normal). Bagian tetap yang diserap ke produk = bagian tetap × faktor serap. Bagian tetap yang tidak terserap langsung dibebankan sebagai "Beban kapasitas menganggur" di beban pokok penjualan bulan itu, tidak masuk persediaan. Selain itu, bila jumlah basis alokasi suatu pool atas semua produk bernilai nol, bagian variabel dan bagian tetap terserap pool itu juga masuk beban kapasitas menganggur (di masukan ini tidak terjadi). Utilisasi penentu memakai jam tersedia shift dasar, jadi bulan dengan shift tambahan tetap berfaktor serap 1.
Input: L3.PRD16.KAP_NORMAL_L3 (mengisi L2.E3.KAP_NORMAL; jangan mengisi L2.E3.KAP_NORMAL).

**K-32 Urutan dan cara alokasi overhead.**
1. Kumpulkan sepuluh pool (K-29; untuk pool 4–6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke produk menurut porsi basis produk itu terhadap jumlah basis semua produk (jam orang per produk, jam mesin per produk, luas per produk, atau ton jadi per produk).
5. Tambahkan bagian mengikuti kegiatan per produk (K-29a).

Tidak ada alokasi bertahap antarpool. Energi proses dan upah langsung tidak masuk pool.

**K-33 Upah langsung.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan, upah harian dan borongan termasuk biaya shift tambahan, THR, bonus, BPJS) × porsi biaya bersama dialokasikan ke produk menurut porsi jam orang produk (semua tahap) terhadap jumlah jam orang semua produk. Tidak ada penelusuran langsung per tahap, dan tidak terkena faktor serap.
Upah harian dan borongan sendiri dihitung di K-52 dari basis upah tiap tahap: pemanasan ulang billet BULANAN, rolling mill BULANAN, slitting dan shearing JAM, fabrikasi struktur BORONG.
Input: L2.E3.BASIS_UPAH, L2.E3.TARIF_BORONG, L1.9.TARIF_JAM_HARIAN, L3.PRD16.JAM_ORANG_TAHAP.

**K-34 Biaya produksi dan barang dalam proses.** Biaya produksi produk bulan itu = biaya bahan (K-27) + upah langsung (K-33) + energi proses (K-28) + overhead per produk (alokasi pool + bagian mengikuti kegiatan) − kredit produk ikutan (K-23a). Saldo akhir barang dalam proses (Rp) = biaya produksi bulan itu × hari WIP produk ÷ hari kalender bulan itu. WIP tidak dilacak dalam ton. Biaya selesai = biaya produksi + WIP awal − WIP akhir (− varians, nol pada bulan BP). Jumlah upah langsung, energi proses, dan overhead per produk disebut **biaya konversi**; di TB jumlah ini dicatat sebagai pengurang beban di akun BIAYA_DISERAP (O.2). Pencatatan itu tidak mengubah biaya produksi.
Input: L2.E3.HARI_WIP.
Saldo awal: L2.E3.SALDO_WIP.

**K-35 Barang jadi: rata-rata tertimbang bulanan.** Biaya per ton = (saldo barang jadi awal Rp + biaya selesai) ÷ (stok barang jadi awal + volume produksi); nol bila pembaginya nol. Beban pokok produk = volume jual (dikirim, semua kanal) × biaya per ton. Penghapusan (susut opname) = ton dihapus × biaya per ton, dibebankan ke "Beban pokok – afkir dan kedaluwarsa". Saldo akhir = saldo awal + biaya selesai − beban pokok − penghapusan. Beban pokok kontrak tidak mengikuti progres (K-15a).
Saldo awal: L2.E3.SALDO_JADI.

**K-36 Varians produksi.** Pada bulan BP varians nol.
Input: L2.E3.COGM_GL, L2.E3.COGM_KARTU, L2.E3.PAKAI_GL, L2.E3.SUSUT_UKUR (kosong pada bulan BP).

**K-37 Beban pokok penjualan di laporan.** Jumlah beban pokok semua produk + beban kapasitas menganggur + penghapusan barang jadi + beban pokok produk ikutan terjual (K-23b) + varians (nol) + pos blok yang tidak dipakai (nol, K-17).

**K-38 Lingkup engine.** Paket hanya berisi engine E3, jadi tidak ada penjualan internal, eliminasi, atau pembagian biaya bersama antar-engine: porsi biaya bersama = 1 dan porsi penjualan internal kosong. Kanal `c` engine dipakai bersama oleh lapis umum (piutang, porsi kena PPN, cadangan kerugian, komisi, pengiriman).

---

## F. Beban penjualan

**K-40† Pengiriman.** Volume jual (ton dikirim per kanal, semua produk, sesudah skenario volume, sebelum retur) × ongkos kirim per ton kanal itu. Tidak diindeks. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.KIRIM_UNIT.

**K-41† Komisi.** Pendapatan bersih kanal × persen komisi kanal itu. Pendapatan bersih kanal = pendapatan neto penjualan kanal (K-14) + pendapatan kontrak menurut progres kanal itu (K-15a, bertanda). Di masukan ini komisi hanya diisi untuk kanal distributor dan toko besi, yang tidak punya kontrak, jadi pendapatan progres tidak menimbulkan komisi. Dibayar tunai di bulan yang sama, tanpa PPN masukan dan tanpa utang.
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

**K-50 Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG, TIDAK_LANGSUNG, STAF_PABRIK, JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di PRD-16). Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52. Kebutuhan operator per tahap dan jumlah pekerja harian hanya dipakai cek jumlah orang.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = (jam orang di tahap berbasis JAM (K-22) × tarif jam harian + ton **keluar** tahap berbasis BORONG × tarif borongan tahap itu) × indeks upah × (1 + skenario upah), **ditambah biaya shift tambahan (K-22a)**. Di paket ini tahap JAM adalah slitting dan shearing (jam orang lembaran) dan tahap BORONG adalah fabrikasi struktur (ton keluar fabrikasi = volume produksi baja struktur, karena hanya baja struktur yang melalui tahap itu, K-20a). Tarif borongan per produk kosong; bila diisi, selisihnya terhadap tarif tahap ditambahkan per ton keluar produk itu. Tahap berbasis BULANAN tidak menimbulkan upah harian; pekerjanya dibayar lewat gaji bulanan kelompok LANGSUNG.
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

**K-80† PPN keluaran.** Terutang pada bulan penjualan. Dasar = pendapatan neto penjualan per kanal (dasar tagihan K-14, setelah potongan, klaim, retur) × porsi kena PPN kanal itu, ditambah penjualan produk ikutan (K-15, seluruhnya kena PPN). Pendapatan kontrak menurut progres (K-15a) **tidak** masuk dasar PPN keluaran; PPN atas kontrak terutang mengikuti tagihan. PPN keluaran = dasar × tarif PPN.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bahan (K-26) + dasar pembelian non-bahan + belanja modal. Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead pabrik tunai (pool 4–10) + energi proses + pengiriman + promosi + listing + beban olah dan jual produk ikutan (K-15). Overhead pabrik tunai mencakup bagian dasar dan bagian bertarif pool 4–6 (K-29a). PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan. Satu porsi berlaku untuk semua jenis pembelian.

Tidak masuk dasar PPN masukan: gaji, upah, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96); saldo lebih bayar tidak dipindah ke aset.

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Jadi beban bulanan bisa negatif bila laba kumulatif turun. Koreksi fiskal positif menambah penghasilan kena pajak. Rugi fiskal awal adalah angka tetap untuk setahun.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96); tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi; tidak ada liabilitas pajak tangguhan tersendiri.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86 PPh final.** Tidak ada penghasilan final di PRD-16 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = pendapatan neto penjualan kanal bulan itu (dasar tagihan K-14) × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Piutang termasuk PPN; penjualan produk ikutan dan pendapatan kontrak menurut progres (K-15a) tidak menimbulkan piutang. Cadangan kerugian kanal = saldo piutang kanal × persen cadangan. Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (disajikan di beban penjualan). Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91 Utang usaha bahan.** Saldo = pembelian bahan bulan itu × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92 Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.

**K-93 Uang muka.** Uang muka pelanggan (per kanal) dan uang muka pemasok diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Uang muka pelanggan tidak dikenai PPN dalam model.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Persediaan = saldo bahan (K-27) + barang dalam proses (K-34) + barang jadi (K-35, semua produk) + persediaan produk ikutan (K-23b), dikurangi cadangan penurunan nilai (nol).

**K-95† Aset modal kerja.** (Piutang dana talangan tidak dipakai di PRD-16; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (= saldo aset kontrak semua kanal, K-15a) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol). **PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96).

**K-96† Liabilitas modal kerja.** Utang usaha bahan + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain engine (= saldo liabilitas kontrak semua kanal, K-15a; blok liabilitas engine lain nol). Saldo PPN atau PPh yang lebih bayar masuk sebagai angka negatif dan mengurangi pos ini.

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-16: penjualan neto + pendapatan kontrak menurut progres + penjualan produk ikutan)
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
  - − kenaikan aset modal kerja (K-95, termasuk persediaan bahan, WIP, barang jadi, dan produk ikutan, piutang neto, aset kontrak, dan biaya dibayar di muka)
  - \+ kenaikan liabilitas modal kerja (K-96, termasuk liabilitas kontrak dan perubahan saldo PPN dan utang PPh bertanda)
  - \+ penyesuaian pengukuran kembali imbalan kerja (pos nonkas yang ikut mengubah liabilitas imbalan kerja)
  - − laba selisih kurs nonkas
  - − perubahan nilai wajar derivatif di laba rugi + kas derivatif

  Pendapatan kontrak menurut progres tidak menghasilkan kas: ia dinetralkan oleh perubahan aset dan liabilitas kontrak. Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal), dan pembayaran biaya dibayar di muka berada di operasi.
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

## O. Pos memo, definisi pos rinci, dan isi akun TB

Pos berikut adalah memo, analisis, atau cek, dan tidak masuk KUNCI kecuali yang tercantum di `POS-RINCI.csv`:
- di engine: susut tak terpakai per tahap, ton keluar per tahap, kapasitas input per bulan (shift dasar dan termasuk shift tambahan), jam mesin per shift dan kekurangan jam, jam tersedia termasuk shift tambahan, kebutuhan operator dan jam orang tersedia, tahap penentu (nama), harga bersih per ton, margin per ton dan margin kotor per produk, bagian variabel beban pokok (HPP variabel), upah variabel dan overhead variabel per produk, posisi neto kontrak, dan semua cek (rendemen, neraca massa, kapasitas mesin, kapasitas input, jam orang, kredit produk ikutan, mutasi bahan, mutasi barang jadi, mutasi produk ikutan, alokasi habis, pemakaian lawan buku besar, dan cek blok yang tidak dipakai);
- di lapis 1: analisis biaya variabel dan tetap (kontribusi, titik impas, tingkat leverage operasi, batas aman) dan cek jumlah orang;
- di lapis khusus: spread lembaran terhadap coil per rendemen, margin per ton pesanan fabrikasi (harga bersih dikurangi bahan dan upah per ton, tanpa energi dan overhead), volume jual total, jam mill terpakai, kredit scrap per ton barang jadi, varians total (nol), harga jual bersih, biaya, margin, bahan, energi, upah, dan overhead per ton barang jadi, rendemen kumulatif, utilisasi tahap penentu, aset kontrak dan liabilitas kontrak (jumlah ulang saldo engine, K-15a), dan peta FSLI (pendapatan usaha, bahan, upah, overhead dan energi, kapasitas menganggur, persediaan bahan, BDP, dan barang jadi, penjualan afal, aset kontrak, persediaan produk ikutan). Peta FSLI hanya menjumlah ulang pos engine dan **tidak** mengikuti penyajian laporan: "pendapatan usaha" di peta hanya pendapatan neto penjualan (tanpa pendapatan progres dan tanpa produk ikutan), sedangkan "penjualan afal" yang di peta berlabel pendapatan lain-lain disajikan di laporan sebagai bagian pendapatan bersih (K-15, K-16).

Pembanding aktual (bahan diterima menurut timbangan dan menurut surat jalan, stok bahan opname, jam jalan per tahap, termin menurut faktur, aset dan liabilitas kontrak menurut buku besar, stok barang jadi opname, billet masuk furnace, scale, produk dan scrap mill, input, output baik, reject, dan susut per produk, biaya pindah ke barang jadi, beban pokok dan overhead menurut buku besar, ton terjual menurut faktur) kosong pada bulan BP, dan cek yang merujuknya tidak dinilai.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L3.PRD16.TERIMA_AKTUAL, L3.PRD16.SURAT_JALAN_AKTUAL, L3.PRD16.STOK_AKTUAL, L3.PRD16.JAM_JALAN_AKTUAL, L3.PRD16.TERMIN_AKT, L3.PRD16.ASET_KONTRAK_AKT, L3.PRD16.LIAB_KONTRAK_AKT, L3.PRD16.OPNAME_AKTUAL, L3.PRD16.BILLET_MASUK_AKT, L3.PRD16.SCALE_AKT, L3.PRD16.PRODUK_MILL_AKT, L3.PRD16.SCRAP_MILL_AKT, L3.PRD16.MASUK_AKT, L3.PRD16.BAIK_AKT, L3.PRD16.REJECT_AKT, L3.PRD16.SUSUT_AKT, L3.PRD16.PINDAH_GL, L3.PRD16.HPP_GL, L3.PRD16.OVH_GL, L3.PRD16.TON_JUAL_AKT.

### O.1 Definisi pos rinci (`POS-RINCI.csv`)

Satu kalimat per pos: apa yang termasuk dan apa yang tidak. Semua angka per bulan, kecuali saldo (akhir bulan).
- **L2.E3.INPUT_STASIUN** (p,s): ton masuk tahap menurut K-21; nol untuk tahap yang tidak dilalui produk (K-20a); tidak termasuk produk ikutan atau susut.
- **L2.E3.INPUT_UNIT** (p): ton masuk tahap pertama yang dilalui produk (input produksi, K-21), sama dengan ton masuk furnace (batang), slitting (lembaran), atau fabrikasi (struktur).
- **L2.E3.VOL_PROD** (p): ton barang jadi bagus selesai bulan itu (K-23); tidak termasuk produk ikutan dan tidak dikurangi susut opname.
- **L2.E3.JAM_MESIN** (s): jam mesin dibutuhkan tahap itu atas semua produk yang melaluinya (K-22); tidak termasuk jam shift tambahan yang tersedia.
- **L2.E3.JAM_TERSEDIA** (s): jam mesin tersedia **shift dasar** (K-20); tidak termasuk jam shift tambahan yang dibuka.
- **L2.E3.UTIL_PENENTU** (–): utilisasi tertinggi antartahap terhadap jam shift dasar (K-22); boleh di atas 1; tidak memakai jam shift tambahan.
- **L2.E3.SHIFT_AKTIF** (s): jumlah shift tambahan yang dibuka (bilangan bulat, K-22a); nol untuk tahap tanpa shift cadangan.
- **L2.E3.BIAYA_SHIFT** (s): biaya shift tambahan sesudah indeks upah dan skenario upah (K-22a); tidak termasuk upah harian dan borongan per jam atau per ton.
- **L2.E3.JAM_MESIN_P** (p): jam mesin produk itu dijumlah atas tahap yang dilaluinya (K-22).
- **L2.E3.JAM_ORANG_P** (p): jam orang produk itu dijumlah atas tahap yang dilaluinya (K-22); tidak termasuk jam operator shift tambahan.
- **L2.E3.VOL_IKUTAN** (b): ton scrap terbentuk dari mill, slitting, dan fabrikasi (K-23a); tidak termasuk scale loss furnace dan susut lain.
- **L2.E3.KREDIT_IKUTAN** (p): ton scrap asal produk itu × NRV per ton (K-23a); pengurang biaya produksi; tidak sama dengan pendapatan scrap.
- **L2.E3.VOL_JUAL_IKUTAN** (b): ton scrap terjual (K-23b).
- **L2.E3.PDPT_IKUTAN** (b): pendapatan scrap pada harga jual penuh (K-15), sebelum beban olah dan jual; tanpa PPN.
- **L2.E3.HPP_IKUTAN** (b): beban pokok scrap terjual pada nilai rata-rata (K-23b); tidak termasuk beban olah dan jual (itu beban penjualan).
- **L2.E3.SALDO_IKUTAN** (b): saldo persediaan scrap akhir bulan dalam rupiah (K-23b).
- **L2.E3.PAKAI_M** (m): ton bahan dipakai atas semua produk (K-24), sesudah pengurang pekerjaan ulang.
- **L2.E3.HARGA_BAHAN** (m): harga beli per ton sesudah potongan lot dan skenario bahan (K-25); bukan harga rata-rata.
- **L2.E3.BELI_RP** (m): nilai pembelian bahan bulan itu tanpa PPN (K-26).
- **L2.E3.SALDO_BAHAN** (m): saldo persediaan bahan akhir bulan dalam rupiah (K-27).
- **L2.E3.ENERGI** (p): energi proses gas dan listrik produk itu sesudah indeks inflasi (K-28); tidak termasuk pool listrik pabrik (pool 4).
- **L2.E3.UPAH_VARIABEL** (–): upah harian tahap JAM ditambah upah borongan tahap BORONG, sesudah indeks upah dan skenario upah (K-52); **tidak** termasuk biaya shift tambahan (biaya shift baru ditambahkan saat upah ini dibawa ke upah harian dan borongan lapis umum) dan tidak termasuk gaji bulanan.
- **L2.E3.UPAH_PRODUK** (p): bagian produk itu dari seluruh biaya SDM kelompok LANGSUNG (K-33), termasuk gaji, upah harian dan borongan, biaya shift tambahan, THR, bonus, dan BPJS.
- **L2.E3.POOL_GERAK_TOTAL** (–): jumlah bagian mengikuti kegiatan pool listrik, air, dan pemeliharaan mesin (K-29a); tidak termasuk bagian dasar pool itu.
- **L2.E3.FAKTOR_SERAP** (–): min(1; utilisasi penentu ÷ kapasitas normal) (K-31).
- **L2.E3.IDLE** (–): beban kapasitas menganggur bulan itu (K-31), termasuk pool berbasis nol bila ada; tidak termasuk bagian mengikuti kegiatan.
- **L2.E3.OVH_PRODUK** (p): alokasi sepuluh pool ditambah bagian mengikuti kegiatan untuk produk itu (K-32); tidak termasuk energi proses, upah langsung, dan beban kapasitas menganggur.
- **L2.E3.BIAYA_PROD** (p): bahan + upah langsung + energi + overhead − kredit scrap (K-34); belum dikoreksi WIP.
- **L2.E3.SALDO_WIP** (p): saldo barang dalam proses akhir bulan (K-34).
- **L2.E3.HPP_UNIT** (p): biaya rata-rata per ton barang jadi bulan itu (K-35).
- **L2.E3.HPP** (p): beban pokok ton yang dikirim (K-35); tidak termasuk kapasitas menganggur, susut opname, dan beban pokok scrap.
- **L2.E3.AFKIR** (p): nilai susut opname barang jadi (K-35).
- **L2.E3.SALDO_JADI** (p): saldo barang jadi akhir bulan dalam rupiah (K-35).
- **L2.E3.PDPT_NETO** (p,c): pendapatan neto penjualan sesudah potongan, klaim, dan retur (K-14); tidak termasuk pendapatan progres dan scrap.
- **L2.E3.TERMIN_BULAN** (c): penagihan kontrak bulan itu = pendapatan neto penjualan semua produk kanal kontrak (K-15a); nol untuk kanal tanpa nilai kontrak.
- **L2.E3.PDPT_PROGRES** (c): pendapatan kontrak menurut progres di luar penagihan, bertanda (K-15a); nol untuk kanal tanpa nilai kontrak.
- **L2.E3.SALDO_ASET_KONTRAK** (c): bagian positif posisi kontrak neto akhir bulan (K-15a).
- **L2.E3.SALDO_LIAB_KONTRAK** (c): bagian negatif posisi kontrak neto akhir bulan, ditulis positif (K-15a).
- **L3.PRD16.HARGA_DAFTAR** (p,c): harga daftar per ton sebelum skenario harga, potongan, klaim, dan retur (K-10a), juga untuk pasangan tanpa volume.
- **L3.PRD16.GAS_EFEKTIF** (p): gas per ton masuk furnace termasuk tambahan karena billet tertahan (K-28); nol untuk produk tanpa gas.

### O.2 Isi akun TB laba rugi (`tb_akhir.csv`)

Saldo akun laba rugi di TB adalah **kumulatif sejak Januari** (Februari = Januari + Februari, dan seterusnya), bertanda debit positif dan kredit negatif. Akun pendapatan bersaldo kredit (negatif); potongan, klaim, dan retur bersaldo debit. Biaya yang masuk biaya produksi (gaji, upah, BPJS, penyusutan, overhead, energi) dicatat penuh di akun menurut sifatnya. Bagian yang dibebankan ke produk dikeluarkan lagi dari beban lewat akun pengurang beban BIAYA_DISERAP, lalu kembali menjadi beban lewat HPP saat barang terjual atau AFKIR saat dihapus. Jadi biaya konversi **tidak** terhitung dua kali.
- PENJUALAN: pendapatan kotor semua produk dan kanal (volume × harga daftar × skenario, K-10), sebelum potongan, klaim, dan retur.
- POTONGAN, KLAIM, RETUR: K-11, K-12, K-13, semua produk dan kanal.
- K3_PDPT_PROGRES: pendapatan kontrak menurut progres (K-15a); pendapatan progres negatif tampil sebagai saldo debit.
- PDPT_SAMPINGAN: penjualan scrap (K-15).
- HPP: beban pokok per produk (K-35) dijumlah atas produk; tidak termasuk kapasitas menganggur, susut opname, dan beban pokok scrap.
- BIAYA_DISERAP: biaya konversi (K-34) semua produk bulan itu, bertanda **negatif**: − (upah langsung yang dibebankan ke produk, K-33 + energi proses, K-28 + overhead per produk, yaitu alokasi sepuluh pool ditambah bagian mengikuti kegiatan, K-32 dan K-29a). **Tidak termasuk** bahan, beban kapasitas menganggur, WIP awal atau akhir, dan kredit scrap (kredit tidak mengurangi angka ini).
- IDLE: beban kapasitas menganggur (K-31); akun reklasifikasi tanpa akun lawan, lihat hubungan kontrol di bawah. AFKIR: susut opname barang jadi (K-35). HPP_IKUTAN: beban pokok scrap terjual (K-23b). VARIANS: nol.
- ENERGI: energi proses semua produk (K-28) bulan itu, bukan bagian yang terjual.
- OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN: biaya pool tunai bagian dasar **ditambah** bagian mengikuti kegiatan (K-29a). OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK: pool 7–10 (K-29).
- GAJI_POKOK: gaji bulanan termasuk lembur semua lima kelompok (K-51). UPAH_HARIAN: upah harian dan borongan **termasuk** biaya shift tambahan (K-52). THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP: semua lima kelompok (K-53 s.d. K-55). IMBALAN: K-57.
- PENY: penyusutan semua aset tetap semua tujuan (K-62). PENY_ROU: penyusutan aset hak guna (K-64).
- KIRIM, KOMISI, PROMOSI, LISTING: K-40 s.d. K-43. CKPN_BEBAN: K-90. JUAL_KHUSUS: beban olah dan jual scrap (K-15).
- GA_*: 14 pos beban umum tunai (K-45). AMORT_PREPAID: K-65. JASA_MANAJEMEN: alokasi biaya bersama (nol).
- LABA_JUAL_ASET: laba (rugi) pelepasan (K-63; rugi tampil debit). LAIN_LAIN: input lain-lain (pendapatan tampil kredit). PROVISI_BEBAN: K-67.
- BUNGA_BANK: bunga pinjaman berjangka dan rekening koran (K-70, K-71). BUNGA_SEWA: K-64. PDPT_BUNGA: K-100. SELISIH_KURS, DERIVATIF_LR: nol.
- PAJAK_KINI: K-83. PAJAK_TANGGUHAN: K-85. PPH_FINAL: nol.
- Akun blok yang tidak dipakai (royalti, cukai, kemasan beredar, deplesi, provisi engine, akresi, penurunan nilai persediaan): nol.

**Tentang BIAYA_DISERAP.** Akun ini pengurang beban, bersaldo kredit (ditulis negatif), kumulatif sejak Januari 2027, tanpa saldo pembuka. Nilainya mengikuti **produksi** bulan itu, bukan penjualan. Jumlah sebulan juga sama dengan biaya SDM kelompok LANGSUNG (K-58, kali porsi biaya bersama) + energi proses + jumlah biaya sepuluh pool (bagian dasar dan bagian mengikuti kegiatan) − beban kapasitas menganggur, sehingga bisa diperiksa dari dua arah.

**Hubungan kontrol TB** (berlaku tiap akhir bulan):
- Jumlah semua akun neraca = nol. Saldo laba di neraca sudah memuat laba bersih sampai bulan itu, jadi akun laba rugi tidak ikut dijumlah di sini.
- Jumlah semua akun laba rugi + laba bersih kumulatif sejak Januari = saldo akun IDLE. IDLE satu-satunya akun reklasifikasi tanpa akun lawan di paket ini: biaya tetap yang tidak terserap sudah ada di akun gaji, penyusutan, dan overhead, lalu dicatat sekali lagi di IDLE. Dengan kata lain, jumlah akun laba rugi **selain IDLE** = minus laba bersih kumulatif.
- HPP + AFKIR + HPP_IKUTAN = pemakaian bahan kumulatif (K-27) + biaya konversi kumulatif (kebalikan tanda BIAYA_DISERAP) − kenaikan saldo barang dalam proses, barang jadi, dan persediaan scrap sejak saldo pembuka (varians nol di bulan BP). Jadi selisih antara biaya konversi yang diserap dan bagiannya di beban pokok adalah perubahan persediaan.

Dua akun dari blok hak ambil-atau-bayar bahan, K3_HAK_BAHAN (uang muka, akun neraca) dan K3_BEBAN_HAK_BAHAN (beban pokok), bernilai nol karena blok itu kosong di paket ini (K-17).

---

## P. Anggota dimensi, atribut, dan pembagi

**(a) Dimensi, anggota, dan atribut yang dipakai masukan.** Lingkup `E3` di `anggota.csv` (nama dicocokkan tanpa beda huruf besar; tulis persis):
- produk `p`: `baja batang dan profil`, `lembaran slitting`, `baja struktur fabrikasi`. Satuan produk ton. Ketiga nama dirujuk langsung oleh lapis khusus.
- kanal `c`: `distributor dan toko besi`, `proyek dan kontraktor`. Kanal ini juga kanal lapis umum (piutang, DSO, cadangan kerugian, porsi kena PPN, komisi, ongkos kirim). `proyek dan kontraktor` adalah kanal kontrak (K-15a) dan dirujuk langsung oleh lapis khusus.
- tahap `s`, **berurutan dari hulu**: `pemanasan ulang billet`, `rolling mill`, `slitting dan shearing`, `fabrikasi struktur`. Urutan menentukan alur massa (K-21). Atribut `L2.E3.BASIS_UPAH` per tahap (ditulis di kolom atribut `anggota.csv` dan juga di `isian.csv` dengan nilai sama): pemanasan ulang billet `BULANAN`, rolling mill `BULANAN`, slitting dan shearing `JAM`, fabrikasi struktur `BORONG` (K-52). Keempat nama dirujuk langsung oleh lapis khusus. Penanda rute "tidak melalui tahap" diisi `YA` untuk delapan pasangan produk × tahap di K-20a.
- bahan `m`: `billet`, `hot rolled coil`, `plat dan profil baja`, `kawat las dan cat`, `kemasan dan pengikat` (semuanya ton). Kelima nama dirujuk langsung oleh lapis khusus.
- produk ikutan `b`: `scrap mill dan afal` (ton), dirujuk langsung oleh lapis khusus.
- energi `j`: `gas furnace` (satuan gas), `listrik` (kWh); keduanya dirujuk langsung oleh lapis khusus.
- pool `g`, **sepuluh dan berurutan** seperti tabel K-29: `SDM tidak langsung`, `staf pabrik`, `penyusutan pabrik`, `listrik pabrik`, `air dan utilitas`, `pemeliharaan mesin`, `pemeliharaan bangunan`, `rumah tangga pabrik`, `mutu dan sanitasi`, `asuransi pabrik`. Porsi variabel pool (K-30) dibaca menurut nama ini.

Lingkup `L1`:
- kelompok SDM `k`: `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` (nama wajib persis);
- tujuan `u`: `PABRIK`, `JUAL`, `UMUM` (wajib persis);
- departemen `d`: `keuangan dan umum` (satu departemen; beban umum dasar diisi di sini);
- aset `a` dengan atribut `L1.11.TUJUAN`: `lini furnace dan rolling mill` (PABRIK), `mesin las otomatis baru` (PABRIK; aset baru dari belanja modal), `truk angkut` (JUAL; dilepas Maret), `peralatan kantor` (UMUM). Tujuan juga diisi di `isian.csv`;
- sewa `l` dengan atribut `L1.12.TUJUAN_SEWA`: `gudang coil sewaan` (PABRIK; penyusutan hak gunanya masuk pool 3);
- fasilitas `f` dengan atribut `L1.12.JENIS`: `kredit investasi` (BERJANGKA), `rekening koran` (REVOLVER).

Dimensi lain (kemasan beredar `q`, peta GL `n`) tidak punya anggota; blok yang memakainya netral.
Daftar dimensi (tidak diisi nilai, anggotanya dari `anggota.csv` di atas): L2.E3.PRODUK, L2.E3.KANAL, L2.E3.STASIUN, L2.E3.BAHAN, L2.E3.IKUTAN, L2.E3.JENIS_ENERGI, L2.E3.POOL, dan dimensi lapis khusus yang mengisinya L3.PRD16.PRODUK, L3.PRD16.KANAL, L3.PRD16.STASIUN, L3.PRD16.BAHAN, L3.PRD16.IKUTAN, L3.PRD16.JENIS_ENERGI.

**(b) Pembagi yang bisa nol pada masukan ini dan perlakuannya.**
- Harga rata-rata bahan, nilai rata-rata produk ikutan, dan biaya rata-rata barang jadi: nol bila (stok awal + masuk bulan itu) nol (K-27, K-23b, K-35). Pada masukan ini pembagi itu tidak nol untuk semua bahan, produk, dan bulan.
- Harga bahan: nol bila (1 − potongan lot) nol (K-25). Tidak terjadi.
- Rendemen di tahap yang tidak dilalui dianggap 1 (K-20a, K-21), jadi ton masuk tahap tidak pernah dibagi nol. Rendemen yang diisi untuk tahap yang dilalui semuanya positif.
- Utilisasi tahap: nol bila jam tersedia tahap nol (K-22). Shift tambahan: nol bila jam per shift nol atau shift cadangan kosong (K-22a). Tidak terjadi untuk jam tersedia.
- Alokasi pool dan bagian mengikuti kegiatan: bila jumlah basis atas semua produk nol, alokasi nol dan pool itu masuk beban kapasitas menganggur (K-31, K-32). Tidak terjadi: jam orang, jam mesin, luas, dan volume produksi semua produk positif.
- **Tanpa penjaga** (nol akan membuat mesin galat, bukan nol): utilisasi kapasitas normal (K-31), jumlah jam orang semua produk (K-33), dan hari kalender. Pada masukan ini ketiganya positif.
- Pos memo per ton (harga bersih, margin, biaya per ton, kredit scrap per ton, rendemen kumulatif, spread coil) bernilai nol bila volume jual, volume produksi, input produksi, atau rendemen pembaginya nol; tidak terjadi. Bagian variabel beban pokok per produk dibagi volume produksi tanpa penjaga (memo saja).
- Kontrak menurut progres tidak punya pembagi.
- Bulan terakhir (Maret 2027) memakai nilai bulan itu sendiri untuk "bulan berikut" (K-03): target stok barang jadi, bahan, dan produk ikutan.
