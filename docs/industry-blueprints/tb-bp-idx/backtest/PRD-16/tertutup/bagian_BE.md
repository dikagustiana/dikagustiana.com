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
