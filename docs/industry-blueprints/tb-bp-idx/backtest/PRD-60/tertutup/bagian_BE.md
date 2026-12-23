---

## B. Kontrak, anggaran, progres, dan pendapatan

Semua hitungan di bagian B sampai E dilakukan per kontrak (`r`) dan, bila disebut, per item pekerjaan (`i`), per bahan (`m`), per sumber daya (`s`), per pool (`g`), atau per kelompok pelanggan (`c`). **Setiap input dibaca pada bulan yang sedang dihitung**, dengan satu pengecualian: nilai kontrak awal yang berasal **dari anggaran** terkunci sejak kontrak berlaku (K-11). Nilai kontrak langsung, yang dipakai ketiga kontrak paket ini, tidak terkunci. Anggaran, nilai kontrak langsung, dan progres dihitung ulang tiap bulan dari isian bulan itu; isian berperiode `*` berlaku untuk semua bulan, isian berperiode menimpa `*` untuk bulan itu saja.

**K-10 Anggaran biaya kontrak (RAP).**
- Biaya bahan anggaran per satuan item (per item, sama untuk semua kontrak) = jumlah atas semua bahan dari (kebutuhan bahan per satuan item × harga anggaran bahan).
- Biaya langsung anggaran per satuan item, per kontrak × item = biaya bahan anggaran per satuan item + biaya jam orang anggaran per satuan item + biaya alat dan fasilitas anggaran per satuan item.
- Anggaran biaya langsung per kontrak × item = volume item kontrak × biaya langsung anggaran per satuan item.
- Anggaran biaya kontrak (RAP total) per kontrak = jumlah anggaran biaya langsung semua item + overhead anggaran kontrak.

Harga anggaran bahan, biaya jam orang anggaran, dan biaya alat anggaran **hanya** membentuk anggaran dan ukuran progres (K-13, K-14). Biaya yang sesungguhnya dibebankan dihitung terpisah di bagian C sampai E. Kebutuhan bahan per satuan item dipakai dua kali: di anggaran ini dan di pemakaian bahan (K-20). Kebutuhan bahan tidak berdimensi kontrak: satu satuan item yang sama memakai bahan yang sama di semua kontrak.
Input: L3.PRD60.VOL_ITEM (mengisi L2.E7.VOL_RAP), L3.PRD60.KOEF_BAHAN (mengisi L2.E7.KOEF), L3.PRD60.HARGA_ANGGARAN_BAHAN (mengisi L2.E7.HARGA_RAP_BAHAN), L3.PRD60.JAM_ANGGARAN_UNIT (mengisi L2.E7.RAP_UPAH_UNIT), L3.PRD60.ALAT_ANGGARAN_UNIT (mengisi L2.E7.RAP_ALAT_UNIT), L3.PRD60.OVERHEAD_ANGGARAN (mengisi L2.E7.RAP_OVH).

**K-11† Denda keterlambatan dan nilai kontrak awal.** Per kontrak, setiap bulan:
- Persen denda = yang **lebih kecil** antara batas denda dan (hari keterlambatan yang diperkirakan bulan itu × denda per hari). Keduanya persen dari harga nominal.
- Estimasi denda = persen denda × harga kontrak nominal.
- Harga kontrak neto denda = harga kontrak nominal − estimasi denda. Harga ini **selalu** mengisi nilai kontrak langsung engine, jadi ketiga kontrak bernilai kontrak langsung.
- Nilai kontrak awal = nilai kontrak langsung itu (harga neto denda bulan itu). Nilai RAB = RAP total ÷ (1 − markup) × (1 + skenario harga) dihitung sebagai memo, tetapi markup dan potongan negosiasi tidak dipakai; keduanya kosong.
- **Nilai kontrak langsung mengikuti isian tiap bulan dan tidak pernah terkunci**: nilai kontrak awal setiap bulan = harga neto denda bulan itu, juga sesudah kontrak berlaku.
- **Nilai kontrak dari anggaran terkunci sejak kontrak berlaku** (hanya untuk kontrak tanpa nilai kontrak langsung; tidak ada di masukan ini). Sampai dan termasuk bulan kontrak mulai berlaku, nilainya = nilai RAB bulan itu × (1 − potongan negosiasi). Mulai bulan berikutnya dipakai nilai bulan lalu, sehingga perubahan anggaran, markup, potongan, atau skenario harga tidak lagi mengubahnya. Kontrak mulai berlaku pada bulan tanda tangan; kontrak yang punya saldo pembuka buku pesanan berlaku sejak awal horizon dan terkunci pada nilai bulan pertama horizon (Januari 2027). Kontrak yang ditandatangani sebelum horizon tetapi tanpa saldo pembuka buku pesanan tidak pernah terkunci.

Denda adalah imbalan variabel yang mengurangi harga transaksi, **bukan** provisi dan bukan beban. Karena hari keterlambatan dibaca tiap bulan, perubahan estimasi denda mengubah nilai kontrak awal mulai bulan itu, dan pendapatan kumulatif dihitung ulang pada nilai baru (K-15): penurunan harga atas pekerjaan yang sudah selesai diakui sekaligus di bulan perubahan. Nilai kontrak awal yang turun juga menurunkan termin bruto (K-19), karena termin dihitung dari nilai kontrak efektif bulan itu. Hari keterlambatan yang tidak diisi untuk suatu bulan berarti nol (tanpa denda).
Input: L3.PRD60.HARGA_NOMINAL, L3.PRD60.HARI_TERLAMBAT, L3.PRD60.TARIF_DENDA_HARI, L3.PRD60.BATAS_DENDA (hasilnya mengisi L2.E7.NILAI_KONTRAK_LANGSUNG), L2.E7.MARKUP, L2.E7.DISKON_NEGO (keduanya kosong).

**K-11a Shift tambahan.** Engine E7 **tidak punya** blok shift tambahan: tidak ada shift cadangan, biaya per shift, atau pembulatan ke atas. Shift per hari hanya salah satu faktor jam tersedia sumber daya (K-25). Jam yang melebihi kapasitas tidak dibatasi dan tidak menimbulkan biaya tambahan; ia hanya memunculkan cek kapasitas (memo) dan menaikkan utilisasi (K-31).

**K-12 Harga kontrak per satuan item dan pekerjaan tambah kurang (VO).** Blok VO hidup tetapi seluruh isiannya kosong di masukan ini, sehingga nilai VO sah nol dan **nilai kontrak efektif = nilai kontrak awal** (K-11) setiap bulan. Aturannya, per kontrak:
- Harga kontrak per satuan item = nilai kontrak awal × biaya langsung anggaran per satuan item ÷ jumlah anggaran biaya langsung semua item kontrak itu (tanpa overhead anggaran). Pembagian ke item memakai anggaran bulan itu; yang bisa terkunci hanya jumlah nilai kontraknya (K-11, kontrak dari anggaran).
- Nilai VO dikerjakan = jumlah atas item dari (volume VO bulan itu × harga VO; harga VO kosong berarti harga kontrak per satuan item).
- Nilai VO sah = nilai VO dikerjakan × porsi VO sah; VO sah kumulatif = kumulatif bulan lalu + VO sah bulan itu.
- Nilai kontrak efektif = nilai kontrak awal + VO sah kumulatif (termasuk bulan itu). Nilai VO sah tidak ikut terkunci: ia menambah nilai kontrak awal, baik yang terkunci maupun yang langsung.

Input (kosong): L2.E7.VOL_VO, L2.E7.HARGA_VO, L2.E7.VO_SAH_PCT.
Saldo awal: L2.E7.VO_SAH_KUM (nol) dan L2.E7.VOL_VO_KUM (tidak diisi, nol).

**K-13 Volume terpasang dan progres fisik.**
- Volume terpasang bulan itu, per kontrak × item = volume item kontrak × porsi penyelesaian item bulan itu × (1 + skenario volume) + volume VO bulan itu (nol). Porsi penyelesaian yang tidak diisi untuk suatu kontrak, item, dan bulan berarti nol.
- Nilai terpasang bulan itu menurut anggaran, per kontrak = jumlah atas item dari (volume terpasang × biaya langsung anggaran per satuan item, K-10).
- Nilai terpasang kumulatif = nilai terpasang kumulatif bulan lalu + nilai terpasang bulan itu.
- Anggaran biaya langsung termasuk VO, per kontrak = jumlah atas item dari ((volume item kontrak + volume VO kumulatif) × biaya langsung anggaran per satuan item).
- Progres fisik kumulatif = nilai terpasang kumulatif ÷ anggaran biaya langsung termasuk VO. Tidak dibatasi 1.

Volume terpasang adalah penggerak semua biaya langsung: pemakaian bahan (K-20), subkontrak (K-24), jam sumber daya (K-25), dan jam orang (K-27). Porsi penyelesaian kumulatif tidak membatasi apa pun (hanya cek memo).
Input: L3.PRD60.KURVA_PENYELESAIAN (mengisi L2.E7.KURVA_S_BULAN).
Saldo awal: nilai terpasang kumulatif per kontrak (L2.E7.EV_KUM). Porsi penyelesaian kumulatif (L2.E7.KURVA_S_KUM) hanya dipakai cek memo.

**K-14 Estimasi biaya sampai selesai (EAC) dan persentase penyelesaian.** Per kontrak:
- Biaya kontrak kumulatif = biaya kontrak kumulatif bulan lalu + biaya kontrak bulan itu (K-34) + biaya dari engine lain (kosong, nol).
- Sisa biaya langsung = (anggaran biaya langsung termasuk VO − nilai terpasang kumulatif) (K-13) × (1 + perkiraan kelebihan biaya sisa pekerjaan).
- Sisa overhead = overhead anggaran kontrak (K-10) × (1 − progres fisik kumulatif).
- EAC = biaya kontrak kumulatif + sisa biaya langsung + sisa overhead.
- Persentase penyelesaian kumulatif: nol bila EAC nol; selain itu yang **lebih kecil** antara 1 dan (biaya kontrak kumulatif ÷ EAC).

Sisa pekerjaan dinilai pada anggaran, kecuali lewat persen kelebihan biaya. Beban garansi (K-19b), beban kerugian kontrak (K-19c), beban bahan usang (K-23), dan beban kapasitas menganggur (K-31, termasuk tenaga langsung di bulan tanpa jam orang) **bukan** biaya kontrak dan tidak masuk biaya kontrak kumulatif maupun EAC.
Input: L3.PRD60.OVERRUN_KONTRAK (mengisi L2.E7.OVERRUN_SISA), L2.E7.BIAYA_ENGINE_LAIN (kosong).
Saldo awal: biaya kontrak kumulatif per kontrak (L2.E7.BIAYA_KUM).

**K-15 Pendapatan menurut progres.** Per kontrak:
- Pendapatan kumulatif = nilai kontrak efektif **bulan itu** (K-12, sudah neto denda bulan itu) × persentase penyelesaian kumulatif (K-14).
- Pendapatan bulan itu = pendapatan kumulatif bulan itu − pendapatan kumulatif bulan lalu. Hasilnya boleh negatif.

Di Januari pengurangnya adalah saldo pembuka pendapatan kumulatif, sehingga perbedaan antara nilai kontrak dan estimasi pembuka ikut diakui di Januari. Pendapatan tidak bergantung pada termin dan tidak menunggu bulan tanda tangan: kontrak yang punya biaya kontrak dan EAC langsung mengakui pendapatan (kontrak purna jual dan perawatan mengakui pendapatan sejak Januari).
Saldo awal: pendapatan kumulatif per kontrak (L2.E7.PDPT_KUM).

**K-16 Pendapatan per kelompok pelanggan dan pendapatan total.** Setiap kontrak dimiliki tepat satu kelompok pelanggan. Pendapatan neto per kelompok = jumlah pendapatan bulan itu (K-15) kontrak milik kelompok itu; inilah dasar komisi lapis umum (K-41). Pendapatan **bukan** dasar piutang dan **bukan** dasar PPN keluaran: piutang dihitung dari termin (K-19, K-90) dan PPN keluaran dari uang muka dan termin (K-19, K-80). Pendapatan bersih di laporan = jumlah pendapatan bulan itu ketiga kontrak. Tidak ada pendapatan sampingan dan tidak ada penjualan internal (K-17).
Input: L3.PRD60.PEMILIK_R1, L3.PRD60.PEMILIK_R2, L3.PRD60.PEMILIK_R3 (masing-masing mengisi L2.E7.PEMILIK untuk kontrak produksi serial, sistem pertahanan, dan purna jual dan perawatan; teks persis nama kelompok, bagian P).

**K-17† Blok dan isian yang tidak dipakai.** Semuanya netral bila kosong:
- porsi penjualan ke engine lain dalam paket (kosong; paket hanya berisi satu engine, dan lapis khusus tidak punya isian untuk ini; lihat bagian O.3);
- biaya dari engine lain yang dibebankan ke kontrak (paket hanya berisi satu engine);
- volume, harga, dan porsi sah VO (K-12);
- tarif borongan (tidak ada item berbasis BORONG, K-28);
- jumlah pekerja harian (hanya cek kecukupan tenaga, memo).

Input (semuanya kosong): L2.E7.PORSI_INTERNAL, L2.E7.BIAYA_ENGINE_LAIN, L2.E7.VOL_VO, L2.E7.HARGA_VO, L2.E7.VO_SAH_PCT, L2.E7.TARIF_BORONG, L2.E7.HC_HARIAN.

**K-18 Beban tender dan jaminan (beban penjualan khusus engine).** Per kelompok pelanggan per bulan:
- Nilai tender menang = nilai penawaran dikirim × tingkat menang tender.
- Beban tender dan jaminan = (nilai penawaran dikirim + nilai tender dilewati) × tarif biaya dokumen dan telaah + nilai tender menang × tarif biaya jaminan dan mobilisasi awal.

Tidak diindeks. Disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tetapi tidak masuk akrual (K-66). Nilai tender menang tidak menjadi kontrak baru.
Input: L2.E7.NILAI_DITAWAR, L2.E7.NILAI_DILEWATI, L2.E7.WIN_RATE, L2.E7.TARIF_TELAAH, L2.E7.TARIF_AWAL.

**K-19 Termin, uang muka, dan retensi.** Per kontrak:
- Termin bruto bulan itu = nilai kontrak efektif bulan itu (K-12) × porsi harga kontrak yang ditagih bulan itu.
- Uang muka diterima: **hanya** pada bulan kontrak ditandatangani, sebesar nilai kontrak awal bulan itu (K-11, neto denda) × porsi uang muka; di bulan lain nol. Diterima tunai bulan itu. Kontrak yang ditandatangani sebelum Januari 2027 tidak menerima uang muka di horizon.
- Pelunasan uang muka dari termin = yang **lebih kecil** antara (saldo uang muka akhir bulan lalu + uang muka diterima bulan itu) dan (termin bruto × porsi uang muka).
- Saldo uang muka kontrak = saldo bulan lalu + uang muka diterima − pelunasan uang muka.
- Retensi ditahan bulan itu = termin bruto × porsi retensi. Dasarnya termin **bruto**. Kontrak tanpa porsi retensi tidak menahan retensi.
- Retensi ditagih: **hanya** pada bulan serah terima akhir, sebesar saldo piutang retensi akhir bulan lalu + retensi ditahan bulan itu; di bulan lain nol.
- Saldo piutang retensi = saldo bulan lalu + retensi ditahan − retensi ditagih. Piutang retensi dicatat tanpa PPN.
- Termin neto = termin bruto − pelunasan uang muka − retensi ditahan.
- Dasar piutang per kontrak = termin neto + retensi ditagih. Dasar piutang per kelompok pelanggan = jumlah kontrak milik kelompok itu (K-90).
- Dasar PPN keluaran per kontrak = uang muka diterima + termin bruto − pelunasan uang muka. Dasar per kelompok pelanggan = jumlah kontrak milik kelompok itu (K-80). Retensi ditahan tidak mengurangi dasar ini dan retensi ditagih tidak menambahnya.

Termin kumulatif (memo) tidak membatasi termin.
Input: L3.PRD60.TERMIN_KONTRAK (mengisi L2.E7.TERMIN_PCT), L3.PRD60.UM_KONTRAK (mengisi L2.E7.UM_PCT), L3.PRD60.RETENSI_KONTRAK (mengisi L2.E7.RETENSI_PCT), L3.PRD60.BULAN_TTD (mengisi L2.E7.BULAN_KONTRAK), L3.PRD60.BULAN_SERAH (mengisi L2.E7.BULAN_FHO).
Saldo awal: saldo uang muka kontrak (L2.E7.UM_SALDO) dan saldo piutang retensi (L2.E7.RETENSI_SALDO) per kontrak. Termin bruto kumulatif (L2.E7.TERMIN_KUM) hanya dipakai cek memo.

**K-19a Aset kontrak dan liabilitas kontrak.** Per kontrak:
- Posisi neto kontrak = posisi neto bulan lalu + pendapatan bulan itu (K-15) − termin bruto bulan itu (K-19). Posisi ini bertanda.
- Bila posisi neto positif: aset kontrak = posisi neto, liabilitas kontrak nol.
- Bila posisi neto negatif: liabilitas kontrak = nilai mutlak posisi neto, aset kontrak nol.

Pemisahan dilakukan per kontrak; aset kontrak satu kontrak tidak dihapus dengan liabilitas kontrak kontrak lain. Uang muka dan retensi tidak ikut posisi neto (keduanya punya saldo sendiri, K-19).
Saldo awal: posisi neto kontrak bertanda (L2.E7.NETO_KONTRAK), aset kontrak (L2.E7.ASET_KONTRAK), dan liabilitas kontrak (L2.E7.LIAB_KONTRAK) per kontrak, saling selaras. Buku pesanan (L2.E7.BUKU_PESANAN) hanya memo.

**K-19b Provisi garansi.** Per kontrak:
- Beban garansi bulan itu = pendapatan bulan itu (K-15) × porsi garansi. Ikut negatif bila pendapatan bulan itu negatif.
- Biaya perbaikan garansi bulan itu diisi nominal. Biaya ini **memakai provisi**: mengurangi saldo provisi dan kas, tidak menjadi beban, tanpa PPN masukan dan tanpa utang.
- Saldo provisi garansi = saldo bulan lalu + beban garansi − biaya perbaikan. Tidak ada batas bawah nol.

Beban garansi masuk beban pokok penjualan (K-37), nonkas, dan **bukan** biaya kontrak (K-14).
Input: L3.PRD60.GARANSI_KONTRAK (mengisi L2.E7.GARANSI_PCT), L3.PRD60.BIAYA_PERBAIKAN_GARANSI (mengisi L2.E7.BIAYA_PERBAIKAN).
Saldo awal: L2.E7.PROVISI_PEML per kontrak.

**K-19c Kerugian kontrak.** Per kontrak:
- Kerugian kontrak belum terealisasi = (EAC − nilai kontrak efektif, minimal nol) × (1 − persentase penyelesaian kumulatif).
- Beban kerugian kontrak bulan itu = kerugian belum terealisasi bulan itu − saldo provisi kerugian kontrak akhir bulan lalu. Negatif berarti pembalikan.
- Saldo provisi kerugian kontrak = kerugian belum terealisasi bulan itu.

Beban kerugian masuk beban pokok penjualan (K-37), nonkas, dan bukan biaya kontrak. Di masukan ini EAC setiap kontrak di bawah nilai kontrak efektif, sehingga beban dan provisinya nol.
Saldo awal: L2.E7.RUGI_KONTRAK_SALDO per kontrak.

---

## C. Bahan, subkontrak, sumber daya, dan biaya langsung lain

**K-20 Pemakaian bahan.**
- Pemakaian standar, per kontrak × item × bahan = volume terpasang (K-13, **seluruh** volume, termasuk bagian yang dikerjakan subkontraktor) × kebutuhan bahan per satuan item.
- Pemakaian rencana = pemakaian standar × (1 + selisih pakai bahan itu, termasuk sisa potong).
- Pemakaian per bahan = jumlah pemakaian rencana atas semua kontrak dan item.

Input: L3.PRD60.SELISIH_PAKAI_M (mengisi L2.E7.SELISIH_PAKAI). Kebutuhan bahan: K-10.

**K-21† Harga, penerimaan, dan stok bahan (satuan).** Per bahan:
- Harga beli setelah kurs dan skenario = (harga lokal rupiah + harga dolar × kurs bulan itu) × (1 + skenario bahan). Bahan yang dibeli dalam rupiah tidak punya harga dolar, dan sebaliknya; harga tanpa PPN, **tidak diindeks inflasi**, dan boleh berbeda dari harga anggaran bahan (K-10); selisihnya hanya memo.
- Target stok akhir = pemakaian bahan itu **bulan berikut** (K-03) × hari persediaan ÷ hari kalender **bulan itu**.
- Jumlah diterima = pemakaian + target stok akhir − stok akhir bulan lalu, **minimal nol**.
- Stok akhir = stok akhir bulan lalu + jumlah diterima − pemakaian.
- Nilai bahan diterima = jumlah diterima × harga beli setelah kurs dan skenario.

Kurs pencatatan **tidak** dipakai di sini (K-21a).
Input: L3.PRD60.HARGA_LOKAL_M (mengisi L2.E7.HARGA_LOKAL), L3.PRD60.HARGA_USD_M (mengisi L2.E7.HARGA_USD), L1.1.KURS, L3.PRD60.DIO_BAHAN_M (mengisi L2.E7.DIO_BAHAN).
Saldo awal: stok per bahan (L2.E7.STOK_UNIT).

**K-21a Efek kurs atas bahan impor (memo lapis khusus).** Efek kurs bulan itu = jumlah atas bahan dari (harga dolar × jumlah diterima × (kurs bulan itu − kurs pencatatan)). Memo saja: tidak mengubah harga beli, persediaan, beban pokok, maupun laba (rugi) selisih kurs lapis umum (K-09).
Input: L3.PRD60.KURS_CATAT.

**K-22 Persediaan bahan: rata-rata tertimbang bulanan, dan biaya bahan per kontrak.** Per bahan:
- Harga rata-rata = (saldo Rp akhir bulan lalu + nilai bahan diterima) ÷ (stok akhir bulan lalu + jumlah diterima). Bila pembagi nol, harga rata-rata nol.
- Nilai bahan terpasang = pemakaian per bahan (K-20) × harga rata-rata.
- Saldo akhir Rp = saldo akhir bulan lalu + nilai bahan diterima − nilai bahan terpasang.

Biaya bahan per kontrak × item × bahan = pemakaian rencana (K-20) × harga rata-rata bahan itu. Biaya bahan terpasang per kontrak = jumlahnya atas item dan bahan; inilah yang masuk biaya kontrak (K-34).
Saldo awal: saldo Rp per bahan (L2.E7.SALDO_MATERIAL) dan stok per bahan (L2.E7.STOK_UNIT).

**K-23 Cadangan bahan usang.** Per bahan:
- Cadangan penurunan nilai = saldo akhir Rp bahan itu (K-22) × porsi yang diperkirakan usang bulan itu. Dihitung ulang tiap bulan.
- Beban penurunan nilai persediaan bulan itu = jumlah atas bahan dari (cadangan bulan itu − cadangan bulan lalu). Boleh negatif.

Beban ini masuk beban pokok penjualan langsung (K-37), nonkas, dan bukan biaya kontrak. Cadangan mengurangi persediaan di neraca (K-94).
Input: L3.PRD60.USANG_BAHAN_M (mengisi L2.E7.USANG_BAHAN_PCT).
Saldo awal: cadangan per bahan (L2.E7.CAD_USANG_BAHAN).

**K-24 Subkontrak.** Biaya subkontrak per kontrak × item = volume terpasang (K-13) × porsi item yang dikerjakan subkontraktor × harga subkontrak per satuan item. Tidak diindeks. Porsi subkontrak mengurangi jam orang (K-27) tetapi **tidak** mengurangi pemakaian bahan (K-20) dan jam sumber daya (K-25).
Input: L3.PRD60.PORSI_SUBKON_RI (mengisi L2.E7.PORSI_SUBKON), L3.PRD60.HARGA_SUBKON_RI (mengisi L2.E7.HARGA_SUBKON).

**K-25 Sumber daya berkapasitas, utilisasi, dan sewa mesin.**
- Jam tersedia per sumber daya = hari kerja (K-05) × shift per hari × jam efektif per shift × jumlah unit milik sendiri × (1 − porsi waktu henti).
- Jam dibutuhkan per kontrak × sumber daya = jumlah atas item dari (volume terpasang × jam mesin per satuan item).
- Jam dibutuhkan per sumber daya = jumlah atas kontrak.
- **Jam sumber daya kontrak** = jumlah jam dibutuhkan kontrak itu atas **kedua** sumber daya (termasuk jam yang dipenuhi dengan sewa). Inilah basis "jam sumber daya" di bagian E.
- Jam milik sendiri per sumber daya = jam dibutuhkan × (1 − porsi jam disewa).
- Utilisasi per sumber daya = jam milik sendiri ÷ jam tersedia (nol bila jam tersedia nol). Boleh di atas 1.
- Utilisasi sumber daya penentu = utilisasi **terbesar** di antara sumber daya.
- Biaya sewa mesin per kontrak × item = jumlah atas sumber daya dari (volume terpasang × jam mesin per satuan item × porsi jam disewa × tarif sewa per jam). Tidak diindeks.
- Biaya subkontrak dan sewa per kontrak = jumlah atas item dari (biaya subkontrak, K-24 + biaya sewa mesin).

Jumlah nilai bahan diterima (K-21) ditambah biaya subkontrak dan sewa ketiga kontrak adalah "pembelian" lapis umum: dasar PPN masukan (K-81) dan utang usaha (K-91).
Input: L3.PRD60.UNIT_ALAT (mengisi L2.E7.UNIT_SD), L3.PRD60.SHIFT_ALAT (mengisi L2.E7.SHIFT), L3.PRD60.JAM_SHIFT_ALAT (mengisi L2.E7.JAM_SHIFT), L3.PRD60.HENTI_ALAT (mengisi L2.E7.HENTI_PCT), L3.PRD60.JAM_ALAT_ITEM (mengisi L2.E7.JAM_SD_UNIT), L3.PRD60.PORSI_SEWA_ALAT (mengisi L2.E7.PORSI_SEWA), L3.PRD60.TARIF_SEWA_ALAT (mengisi L2.E7.TARIF_SEWA), L1.1.HARI_LIBUR.

**K-26 Overhead keterlambatan dan mobilisasi.** Per kontrak, keduanya diisi nominal pada bulan diakui: overhead tambahan akibat keterlambatan, dan biaya mobilisasi dan demobilisasi. Keduanya masuk biaya kontrak kontrak itu (K-34) **langsung**, tidak lewat pool, tidak terkena faktor serap, dan tidak diindeks. Keduanya dianggap dibayar tunai bulan itu: tidak masuk dasar PPN masukan, utang, maupun akrual. Overhead keterlambatan **tidak** berhubungan dengan denda keterlambatan (K-11): denda mengurangi harga, overhead ini menambah biaya.
Input: L2.E7.OVH_TUNDA, L2.E7.MOBIL_DEMOB.

---

## D. Tenaga kerja kontrak

**K-27† Jam orang dan volume dikerjakan sendiri.**
- Jam orang per kontrak × item = volume terpasang (K-13) × jam orang per satuan item (diisi langsung dalam jam) × (1 − porsi item yang dikerjakan subkontraktor, K-24).
- Jam orang per kontrak = jumlah atas item. Jam orang per item = jumlah atas kontrak. Jam orang total = jumlah ketiga kontrak.
- Volume dikerjakan sendiri per item = jumlah atas kontrak dari (volume terpasang × (1 − porsi subkontrak)).
- Kebutuhan tenaga (memo) = jam orang total ÷ (hari kerja × jam kerja per orang per hari).

Jam kerja per orang per hari hanya dipakai kebutuhan tenaga dan cek jam orang (memo); ia **tidak** mengalikan jam orang per satuan item. Gaji tenaga bulanan dihitung dari jumlah orang kelompok LANGSUNG (K-50, K-51).
Input: L3.PRD60.JAM_ORANG_ITEM (mengisi L2.E7.JAM_ORANG_UNIT), L3.PRD60.JAM_ORANG_HARI (mengisi L2.E7.JAM_HARI_ORANG).

**K-28 Basis upah per item.** Setiap item punya satu basis upah: `JAM`, `BORONG`, atau `BULANAN`. Item berbasis JAM dibayar per jam orang (upah harian, K-52), item berbasis BORONG per satuan volume dikerjakan sendiri, dan item berbasis BULANAN tidak menimbulkan upah harian (pekerjanya dibayar lewat gaji bulanan kelompok LANGSUNG). Di masukan ini rekayasa kontrak dan uji penerimaan berbasis BULANAN, produksi dan integrasi berbasis JAM; tidak ada item BORONG.
Input: L2.E7.BASIS_UPAH (atribut anggota item di `anggota.csv`, bagian P), L2.E7.TARIF_BORONG (kosong), L1.9.TARIF_JAM_HARIAN.

**K-33 Upah langsung per kontrak.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan, upah harian, THR, bonus, BPJS) × porsi biaya bersama engine (= 1) dialokasikan ke kontrak menurut porsi jam orang kontrak itu terhadap jam orang total (K-27; jam orang semua item, apa pun basis upahnya). Tidak terkena faktor serap. Bila jam orang total bulan itu nol, upah langsung semua kontrak nol dan seluruh biaya SDM LANGSUNG × porsi biaya bersama masuk beban kapasitas menganggur (K-31), jadi tetap sampai ke laba rugi.
Input: L3.PRD60.PORSI_BERSAMA_E7 (mengisi L2.E7.PORSI_BERSAMA).

---

## E. Pool biaya produksi, kapitalisasi pengembangan, biaya kontrak, dan beban pokok

**K-29† Pool biaya produksi.** Sepuluh pool, berurutan, dengan sifat dan basis alokasi:

| No | Pool (nama anggota `g`) | Isi | Sifat | Basis alokasi |
|---|---|---|---|---|
| 1 | `sdm tidak langsung` | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) × porsi biaya bersama × (1 − porsi kapitalisasi pengembangan) | SEMI | jam orang |
| 2 | `staf program` | Biaya SDM kelompok STAF_PABRIK × porsi biaya bersama × (1 − porsi kapitalisasi pengembangan) | TETAP | jam orang |
| 3 | `penyusutan fasilitas` | Penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64) × porsi biaya bersama | TETAP | jam sumber daya |
| 4 | `kantor program` | Kantor dan fasilitas program, dasar × indeks inflasi | TETAP | luas area kerja |
| 5 | `utilitas lini rakit` | Listrik dan utilitas lini rakit, bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | jam sumber daya |
| 6 | `pemeliharaan mesin` | Pemeliharaan mesin, oven, dan fasilitas uji, bagian dasar: dasar × indeks inflasi | SEMI | jam sumber daya |
| 7 | `keselamatan kerja` | Dasar × indeks inflasi | TETAP | jam orang |
| 8 | `asuransi program` | Dasar × indeks inflasi | TETAP | nilai terpasang |
| 9 | `pengamanan fasilitas` | Dasar × indeks inflasi | TETAP | luas area kerja |
| 10 | `inspeksi mutu` | Inspeksi mutu dan uji, bagian dasar: dasar × indeks inflasi | SEMI | nilai terpasang |

Basis per kontrak: jam orang kontrak (K-27), jam sumber daya kontrak (K-25), nilai terpasang bulan itu menurut anggaran (K-13), dan luas area kerja kontrak (diisi). Porsi biaya bersama engine **wajib 1** (kosong berarti nol, bukan 1). Pool 1 dan 2 sudah dikurangi bagian yang dikapitalisasi (K-29b); pool 3 tidak.
Input: L3.PRD60.KANTOR_LAP (mengisi L2.E7.POOL_KANTOR_LAP_DASAR), L3.PRD60.UTIL_LAP (mengisi L2.E7.POOL_UTIL_LAP_DASAR), L3.PRD60.PEML_ALAT (mengisi L2.E7.POOL_PEML_ALAT_DASAR), L3.PRD60.KESELAMATAN (mengisi L2.E7.POOL_KESELAMATAN_DASAR), L3.PRD60.ASURANSI_PROGRAM (mengisi L2.E7.POOL_ASURANSI_CAR_DASAR), L3.PRD60.PENGAMANAN (mengisi L2.E7.POOL_PENGAMANAN_DASAR), L3.PRD60.UJI_MUTU (mengisi L2.E7.POOL_UJI_MUTU_DASAR), L2.E7.LUAS_LOKASI, L3.PRD60.PORSI_BERSAMA_E7.

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 5, 6, dan 10 punya tarif per satuan basisnya, pada harga Desember 2026:
- pool 5 (`utilitas lini rakit`): tarif per jam × jumlah jam sumber daya ketiga kontrak bulan itu (K-25) × indeks inflasi × (1 + skenario energi);
- pool 6 (`pemeliharaan mesin`): tarif per jam × jumlah jam sumber daya ketiga kontrak × indeks inflasi;
- pool 10 (`inspeksi mutu`): tarif per rupiah nilai terpasang × jumlah nilai terpasang bulan itu ketiga kontrak (K-13) × indeks inflasi.

Jam sumber daya di sini adalah **seluruh** jam dibutuhkan (termasuk yang disewa), bukan jam milik sendiri. Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk overhead tunai engine (pool 4–10), dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke kontrak, tanpa faktor serap: bagian pool 5 dan pool 6 menurut porsi jam sumber daya kontrak terhadap jumlah jam sumber daya ketiga kontrak; bagian pool 10 menurut porsi nilai terpasang kontrak terhadap jumlah nilai terpasang ketiga kontrak. Bila jumlah basisnya nol, bagian itu tidak dibebankan ke kontrak. Ia menambah overhead kontrak (K-32 butir 5).

Input: L2.E7.POOL_UTIL_LAP_TARIF, L2.E7.POOL_PEML_ALAT_TARIF, L2.E7.POOL_UJI_MUTU_TARIF.

**K-29b Kapitalisasi biaya pengembangan sendiri (lapis khusus PRD-60).**
- Bagian tenaga tidak langsung yang dikapitalisasi bulan itu = biaya SDM TIDAK_LANGSUNG (K-58) × porsi biaya bersama × porsi kapitalisasi. Jumlah inilah yang dikurangkan dari pool 1 (K-29).
- Bagian staf yang dikapitalisasi bulan itu = biaya SDM STAF_PABRIK (K-58) × porsi biaya bersama × porsi kapitalisasi. Jumlah inilah yang dikurangkan dari pool 2 (K-29).
- Biaya pengembangan dikapitalisasi bulan itu = jumlah kedua bagian itu.
- Amortisasi bulan itu = jumlah atas **setiap bulan kapitalisasi dalam horizon sampai dan termasuk bulan itu** dari (kapitalisasi bulan itu ÷ masa amortisasi dalam bulan), selama bulan itu masih di dalam masa amortisasi. Amortisasi dimulai pada **bulan kapitalisasi itu sendiri**. Jadi amortisasi Januari = kapitalisasi Januari ÷ masa; Februari = (kapitalisasi Januari + Februari) ÷ masa; dan seterusnya. Saldo pembuka aset pengembangan **tidak** ikut diamortisasi. Masa amortisasi kosong berarti amortisasi nol.
- Saldo aset pengembangan = saldo bulan lalu + kapitalisasi − amortisasi.

Biaya SDM yang dikapitalisasi tetap dibayar lewat lapis umum (gaji, THR, bonus, BPJS, utang gaji dan BPJS) seperti biasa; kapitalisasi hanya memindahkan sebagian biayanya dari pool ke aset. Akibatnya: kapitalisasi **tidak** masuk biaya kontrak, beban kapasitas menganggur, maupun beban pokok; aset pengembangan masuk jumlah aset (K-102) sebagai aset tetap kelolaan engine; kapitalisasi adalah arus kas **investasi** keluar (K-103); amortisasi disajikan di pendapatan (beban) lain-lain sebagai pengurang (K-100), **di luar** beban pokok, dan ikut penyusutan total (K-101). Kapitalisasi tidak dikenai PPN masukan dan tidak menimbulkan utang. Di TB, biaya SDM tetap tercatat penuh di akun sifatnya, dan kedua bagian yang dikapitalisasi dicatat sebagai pengurang beban (kredit) di akun KAPITALISASI_BIAYA, lawan dari penambahan aset pengembangan (O.2).
Input: L3.PRD60.PORSI_KAPITAL_PENG (mengisi L2.E7.PORSI_KAPITAL), L3.PRD60.MASA_AMORT_PENG (mengisi L2.E7.MASA_AMORT_PENGEMBANGAN).
Saldo awal: aset pengembangan (L2.E7.SALDO_PENGEMBANGAN).

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (untuk pool 5, 6, dan 10: bagian dasar saja; untuk pool 1 dan 2: setelah dikurangi kapitalisasi) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap.
Input: L2.E7.POOL_VAR_PCT (diisi menurut nama pool, bagian P).

**K-31 Faktor serap dan beban kapasitas menganggur.**
- Faktor serap = yang lebih kecil antara 1 dan (utilisasi sumber daya penentu, K-25 ÷ utilisasi normal fasilitas).
- Bagian tetap yang diserap = bagian tetap tiap pool × faktor serap.
- Beban kapasitas menganggur = jumlah bagian tetap semua pool − jumlah bagian tetap yang diserap, **ditambah** (variabel + tetap terserap) pool yang jumlah basisnya nol di bulan itu, **ditambah** tenaga langsung di bulan tanpa jam orang (butir berikut). Kedua tambahan itu nol di masukan ini. Beban ini disajikan di beban pokok penjualan bulan itu, **tidak** ke kontrak, sehingga tidak masuk biaya kontrak kumulatif (K-14).
- Tenaga langsung di bulan tanpa jam orang: bila jam orang total ketiga kontrak (K-27) nol, **seluruh** biaya SDM kelompok LANGSUNG (K-58) × porsi biaya bersama (= 1) menjadi beban kapasitas menganggur bulan itu. Bila jam orang total tidak nol, berapa pun kecilnya, tambahan ini nol dan seluruh biaya itu dibagi ke kontrak (K-33); sisa waktu tenaga yang tidak terpakai tidak dihitung terpisah.

Input: L3.PRD60.KAP_NORMAL_PABRIK (mengisi L2.E7.KAP_NORMAL).

**K-32 Urutan dan cara alokasi pool.**
1. Kumpulkan sepuluh pool (K-29; pool 1 dan 2 setelah kapitalisasi; pool 5, 6, dan 10 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke kontrak menurut porsi basis kontrak itu terhadap jumlah basis ketiga kontrak (tabel K-29).
5. Tambahkan bagian mengikuti kegiatan per kontrak (K-29a). Hasilnya **overhead kontrak** (overhead lapangan per proyek).

Tidak ada alokasi bertahap antarpool. Kontrak yang luas area kerjanya diisi tetap menerima alokasi pool 4 dan 9 walau bulan itu volume terpasangnya kecil atau nol.

**K-34 Biaya kontrak per kontrak.** Biaya kontrak bulan itu = biaya bahan terpasang (K-22)
- \+ upah langsung (K-33)
- \+ biaya subkontrak dan sewa (K-24, K-25)
- \+ overhead kontrak (K-32)
- \+ overhead keterlambatan dan biaya mobilisasi dan demobilisasi (K-26).

Biaya kontrak adalah dasar biaya kontrak kumulatif, EAC, dan persentase penyelesaian (K-14), sehingga cara biaya dibagi antarkontrak ikut menentukan pendapatan.

**K-36 Biaya langsung yang belum dibebankan ke kontrak (varians).** Pada bulan BP nol.
Input (kosong pada bulan BP): L2.E7.BIAYA_GL_BAHAN, L2.E7.BIAYA_GL_UPAH, L2.E7.BIAYA_GL_SUBKON, L2.E7.BIAYA_GL_SEWA, L2.E7.BIAYA_GL_MOBIL, L2.E7.BIAYA_GL_TUNDA, L2.E7.BIAYA_KARTU.

**K-37 Beban pokok penjualan di laporan.** Beban pokok penjualan = jumlah atas ketiga kontrak dari (biaya kontrak, K-34 + beban garansi, K-19b + beban kerugian kontrak, K-19c)
- \+ beban kapasitas menganggur (K-31, termasuk tenaga langsung di bulan tanpa jam orang; nol di masukan ini)
- \+ varians (nol, K-36)
- \+ beban penurunan nilai persediaan (K-23).

Seluruh biaya kontrak dibebankan pada bulan terjadinya; tidak ada barang dalam proses. Yang tersisa di neraca hanya persediaan bahan (K-22) dan aset pengembangan (K-29b). Amortisasi aset pengembangan **tidak** masuk beban pokok. Sebagai kontrol: jumlah overhead kontrak ketiga kontrak + beban kapasitas menganggur **di luar** tenaga langsung tanpa jam orang = jumlah nilai sepuluh pool (pool 1 dan 2 setelah kapitalisasi) + bagian mengikuti kegiatan.
