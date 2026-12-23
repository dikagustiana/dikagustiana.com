# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-60 (industri dirgantara dan pertahanan: kontrak produksi serial, kontrak sistem pertahanan, kontrak purna jual dan perawatan)

Paket: lapis 1 umum, engine E7 (proyek dan kontrak: anggaran per item pekerjaan, progres, pendapatan menurut persentase penyelesaian, termin, dan biaya per kontrak), lapis khusus PRD-60 (denda keterlambatan sebagai pengurang harga kontrak, harga bahan impor dalam dolar, kapitalisasi biaya pengembangan sendiri).
Pembaca: penyusun KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, BP-SKEMA §1–§3, dan `masukan/` yang sudah ada.

Dokumen ini menjelaskan cara templat menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03 dan OPS-46; kebijakan yang isinya **disesuaikan** terhadap kerangka umum diberi tanda † di nomornya, dan yang bertanda itu jangan disalin dari paket lain tanpa membaca ulang. Bagian B sampai E khusus engine E7 dan PRD-60; di sana tanda † menandai kebijakan yang berbeda dari pola engine E7 yang sudah teruji (OPS-46), karena lapis khusus PRD-60 (denda, harga dolar, jam orang langsung dalam jam, kapitalisasi pengembangan) atau karena blok yang hidup berbeda. Kata "proyek" di engine berarti kontrak; "kanal" di lapis umum berarti kelompok pelanggan (kelas pemilik kontrak); "tujuan PABRIK" dan kelompok SDM "pabrik" berarti operasi produksi dan uji kontrak. Tidak ada "unit terjual" di paket ini (K-40).

Banyak input engine diisi lewat baris lapis khusus PRD-60 yang **mengisi** baris engine. Di setiap kebijakan, input ditulis dengan id yang ada di `masukan/isian.csv`; bila baris lapis khusus mengisi baris engine, keduanya disebut dengan kata "mengisi" (id lapis khusus lebih dulu). Baris engine yang sudah diisi lapis khusus tidak diisi lagi di `isian.csv`.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Tidak ada satuan jual tunggal: pekerjaan diukur per item pekerjaan dalam satuan item itu sendiri; volume, jam, satuan bahan, dan jumlah unit sumber daya boleh pecahan. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di kunci. Harga kontrak, termin, harga bahan (rupiah dan dolar), harga subkontrak, tarif sewa mesin, dan tarif jasa adalah nilai **tanpa PPN**. Harga bahan dalam dolar dikonversi ke rupiah dengan kurs bulan itu (K-09, K-21).

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03 Nilai bulan berikut di bulan terakhir.** Target stok bahan memakai pemakaian bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral).

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur. Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan.
Input: L1.1.HARI_LIBUR.

**K-06† Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Biaya langsung yang belum dibebankan ke kontrak (varians, K-36) dan semua pembanding aktual bernilai nol atau tidak dinilai pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah yang diisi di Januari sudah berlaku penuh di Januari. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), serta ketujuh pool tunai dasar dan ketiga tarif pool (K-29, K-29a).
- Diindeks upah: gaji pokok + tunjangan (K-51) dan tarif jam pekerja harian (K-52).
- Tidak diindeks (nilai nominal bulan itu): harga kontrak nominal dan denda; harga anggaran bahan, biaya jam orang dan biaya alat anggaran per satuan item, dan overhead anggaran kontrak; harga beli bahan (rupiah dan dolar) dan kurs; harga subkontrak; tarif sewa mesin; overhead keterlambatan; mobilisasi dan demobilisasi; biaya perbaikan garansi; nilai tender; listing, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Semua input skenario kosong di masukan ini. Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume terpasang dari kurva penyelesaian, tidak termasuk volume VO (SKEN_VOL, K-13); nilai RAB, sehingga tidak mengenai kontrak bernilai kontrak langsung, yaitu **ketiga** kontrak paket ini (SKEN_HARGA, K-11); harga beli bahan setelah kurs, bukan harga anggaran bahan (SKEN_BAHAN, K-21); pool listrik dan utilitas lini rakit, bagian dasar dan bagian bertarif (SKEN_ENERGI, K-29, K-29a); dasar upah bulanan dan tarif jam harian (SKEN_UPAH).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Harga beli bahan dalam dolar dikali kurs **bulan itu** (K-21); selisih terhadap kurs pencatatan hanya memo lapis khusus (K-21a) dan tidak masuk laba rugi. Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas diisi; ketiganya kosong, jadi laba (rugi) selisih kurs lapis umum nol walaupun kurs berubah antarbulan.
Input: L1.1.KURS, L3.PRD60.HARGA_USD_M (mengisi L2.E7.HARGA_USD), L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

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

---

## F. Beban penjualan

**K-40† Pengiriman.** Engine kontrak tidak punya satuan unit terjual, sehingga beban pengiriman lapis umum selalu **nol**, berapa pun ongkos kirim per unit diisi. Isian ini kosong.
Input: L1.8.KIRIM_UNIT.

**K-41† Komisi.** Pendapatan neto kelompok pelanggan (K-16: pendapatan menurut progres kontrak milik kelompok itu, bukan termin; ikut negatif bila pendapatannya negatif) × persen komisi kelompok itu. Dibayar tunai di bulan yang sama, tanpa PPN masukan dan tanpa utang.
Input: L1.8.KOMISI_PCT.

**K-42 Promosi.** Dasar promosi × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.PROMOSI_DASAR.

**K-43 Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Pengiriman (nol, K-40) + komisi (K-41) + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL + beban kerugian piutang (K-90) + beban tender dan jaminan (K-18, jumlah kedua kelompok pelanggan). Tidak ada biaya retur.

---

## G. Beban umum dan administrasi

**K-45† Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi: sewa kantor jangka pendek, listrik dan air kantor, telepon dan internet, ATK, perjalanan, jasa profesional, perizinan, asuransi non-pabrik, TI, pemeliharaan kantor dan kendaraan, representasi, sumbangan, administrasi bank, dan lain-lain. Yang tidak diisi bernilai nol. Semuanya kena PPN masukan, masuk akrual, dan masuk utang lain-lain (K-92).
- Biaya SDM kelompok UMUM.
- Penyusutan aset tetap dan aset hak guna bertujuan UMUM.
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-65).
- Alokasi biaya bersama dari entitas lain = biaya bersama × porsi entitas. Dibayar tunai di bulan yang sama dan tidak kena PPN.

Amortisasi aset pengembangan **tidak** di sini (K-29b, K-100).
Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PERJALANAN_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.TI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.BANK_DASAR, L1.10.LAIN_UMUM_DASAR (semuanya per departemen), L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

---

## H. Sumber daya manusia

**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (tenaga produksi, perakitan, dan uji bergaji bulanan), TIDAK_LANGSUNG (pendukung produksi), STAF_PABRIK (staf program dan rekayasa), JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di PRD-60). Kebutuhan tenaga (K-27) tidak mengubah jumlah orang. Pekerja harian tidak dihitung per orang; biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian.** Hanya untuk kelompok LANGSUNG. Upah harian dan borongan = (jumlah jam orang semua item berbasis JAM, semua kontrak (K-27) × tarif jam harian + jumlah atas item berbasis BORONG dari (volume dikerjakan sendiri × tarif borongan)) × indeks upah × (1 + skenario upah). Di masukan ini hanya item produksi dan integrasi yang berbasis JAM; bagian borongan nol. Item berbasis BULANAN tidak menimbulkan upah harian. Tarif jam harian satu angka untuk semua item. Engine ini tidak punya biaya shift tambahan (K-11a), jadi upah harian di lapis umum sama persis dengan upah harian engine.
Input: L1.9.TARIF_JAM_HARIAN, L2.E7.BASIS_UPAH, L2.E7.TARIF_BORONG.

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok. Pada bulan pembayaran THR (nomor bulan kalender 1–12), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54 Bonus.** Sama dengan THR, memakai faktor bonus dan bulan bonus.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55 BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas. Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur. Iuran atas pekerja harian tidak dihitung.
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56 Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian bulan itu) × hari gaji belum dibayar ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diisi. Seluruhnya disajikan di beban umum dan bersifat nonkas. Pembayaran pesangon mengurangi liabilitas dan kas. Pengukuran kembali (positif = liabilitas naik) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian (K-52, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
- LANGSUNG ke upah langsung per kontrak (K-33), lalu ke biaya kontrak (K-34) dan beban pokok penjualan bulan itu;
- TIDAK_LANGSUNG: bagian (1 − porsi kapitalisasi) ke pool 1 (K-29), sisanya ke aset pengembangan (K-29b);
- STAF_PABRIK: bagian (1 − porsi kapitalisasi) ke pool 2, sisanya ke aset pengembangan;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60 Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil dari register aset (saldo per 31 Des 2026). Nilai ini sama dengan saldo pembuka neraca untuk aset itu.
Input: L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.
Saldo awal: L1.11.HARGA, L1.11.AKUM, L1.11.ADP per aset.

**K-61 Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register), selama umur. Aset yang umurnya sudah habis sebelum Januari 2027 tidak disusutkan lagi. Aset dalam penyelesaian tidak disusutkan. Penyusutan per tujuan:
- PABRIK (mesin, oven, fasilitas uji, kendaraan operasional) ke pool penyusutan fasilitas (pool 3, K-29), lalu ke biaya kontrak lewat overhead kontrak atau ke beban kapasitas menganggur; tidak ada bagian yang dikapitalisasi;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

Jumlah unit sumber daya (K-25) diisi terpisah dan tidak dihitung dari register ini.
Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63† Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64 Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka. Aset hak guna awal sama besar.
- Pada bulan mulai: aset hak guna dan liabilitas bertambah sebesar nilai itu, pembayaran pertama langsung mengurangi liabilitas, dan bunga bulan itu nol.
- Bulan berikutnya: bunga = saldo liabilitas akhir bulan lalu × tarif ÷ 12; liabilitas akhir = awal + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa, dengan tujuan sewa seperti K-62.
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan.
Input: L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka biaya dibayar di muka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ sisa masa saldo awal (bila diisi; bila tidak, ÷ masa manfaat); cicilan berhenti saat saldo pembuka habis.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.

**K-66† Akrual beban.** Akrual = (beban umum tunai + overhead tunai engine) bulan itu × hari akrual ÷ hari kalender. **Overhead tunai engine** = pool 4–10, bagian dasar dan bagian bertarif (K-29a), tidak lebih. Penerimaan bahan, subkontrak, sewa mesin, overhead keterlambatan, mobilisasi dan demobilisasi, biaya perbaikan garansi, kapitalisasi pengembangan, dan beban tender tidak masuk dasar akrual. Akrual tanpa PPN. Hari akrual dan hari utang lain-lain (K-92) adalah dua periode berurutan.
Input: L1.12.HARI_AKRUAL.

**K-67 Provisi umum.** Beban provisi disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian provisi mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian.
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68 Derivatif dan kas dibatasi.** Tidak dipakai (kosong).
Input: L1.12.DERIVATIF_NW, L1.12.DERIVATIF_KAS, L1.12.PORSI_LINDUNG, L1.12.KAS_DIBATASI_LAIN.

---

## K. Pendanaan

**K-70 Pinjaman berjangka.** Pencairan menambah dan angsuran pokok mengurangi saldo pinjaman. Bunga bulan itu = saldo pinjaman **akhir bulan lalu** × suku bunga tahunan ÷ 12. Pencairan atau penarikan bulan itu belum berbunga. Bunga dibayar tunai bulan itu dan disajikan di arus kas operasi; pencairan dan angsuran di pendanaan.
Input: L1.12.FASILITAS, L1.12.JENIS (= BERJANGKA), L1.12.CAIR, L1.12.ANGSURAN, L1.12.BUNGA_PCT.

**K-71 Rekening koran (revolver) dan kas minimum.** Ada satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver (+ efek kurs atas kas, nol). Bila kas itu di bawah kas minimum, revolver ditarik sebesar kekurangannya, paling banyak sampai sisa plafon (plafon − saldo revolver akhir bulan lalu). Bila di atas kas minimum, kelebihannya dipakai melunasi revolver, paling banyak sebesar saldo revolver akhir bulan lalu. Bunga revolver mengikuti K-70. Penarikan dan pelunasan revolver masuk arus kas pendanaan.
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

**K-72 Ekuitas.** Setoran modal menambah modal disetor dan kas (pendanaan). Dividen mengurangi saldo laba dan dibayar tunai di bulan yang sama (pendanaan), tanpa utang dividen. Saldo laba akhir = awal + laba bersih − dividen. Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu.
Input: L1.13.SETOR_MODAL, L1.13.DIVIDEN.

---

## L. Pajak

**K-80† PPN keluaran.** Terutang saat uang muka diterima dan saat termin ditagih, **bukan** saat pendapatan diakui. Dasar per kelompok pelanggan = jumlah atas kontrak milik kelompok itu dari (uang muka diterima + termin bruto − pelunasan uang muka dari termin) (K-19), dikalikan porsi kena PPN kelompok itu. Retensi tidak mengubah dasar. PPN keluaran = jumlah dasar kedua kelompok × tarif PPN. Hasil pelepasan aset (K-63) tidak dikenai PPN keluaran.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian engine + dasar pembelian non-bahan + belanja modal register aset (K-61). Pembelian engine = jumlah nilai bahan diterima semua bahan (K-21, termasuk bahan impor pada kurs bulan itu) + biaya subkontrak dan sewa ketiga kontrak (K-24, K-25). Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead tunai engine (pool 4–10, K-66) + pengiriman (nol) + promosi + listing + beban tender dan jaminan (K-18). PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan. Satu porsi berlaku untuk semua jenis pembelian.

Tidak masuk dasar PPN masukan: gaji, upah harian, BPJS, komisi, overhead keterlambatan, mobilisasi dan demobilisasi, biaya perbaikan garansi, kapitalisasi pengembangan (K-29b), biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, penyusutan, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut. Di pos laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96).

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun. PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Koreksi fiskal positif menambah penghasilan kena pajak.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96). Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86 PPh final.** Tidak ada penghasilan final di PRD-60 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kelompok pelanggan = dasar piutang kelompok itu bulan itu (K-19: termin neto setelah pelunasan uang muka dan retensi ditahan, ditambah retensi yang ditagih) × (1 + porsi kena PPN × tarif PPN) × hari piutang ÷ hari kalender. Dasarnya **termin, bukan pendapatan**; saldo dihitung ulang tiap bulan. Seluruh dasar piutang, termasuk retensi yang ditagih, dikalikan (1 + porsi kena PPN × tarif PPN). Cadangan kerugian = saldo piutang kelompok × persen cadangan. Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (beban penjualan; boleh negatif). Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.
Saldo awal: L1.14.PIUTANG dan L1.14.CKPN_SALDO per kelompok.

**K-91† Utang usaha (bahan, subkontrak, dan sewa mesin).** Saldo = pembelian engine bulan itu (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Belanja modal, kapitalisasi pengembangan, overhead keterlambatan, mobilisasi dan demobilisasi, dan biaya perbaikan garansi tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.

**K-93† Uang muka.** Uang muka pemasok diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Uang muka pelanggan lapis umum per kanal diisi nol (saldo awal nol, isian kosong) supaya tidak ganda dengan uang muka kontrak (K-19).
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Persediaan = jumlah saldo persediaan bahan ketiga bahan (K-22) − jumlah cadangan bahan usang (K-23). Tidak ada barang dalam proses atau barang jadi.

**K-95† Aset modal kerja.** (Piutang dana talangan tidak dipakai; L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (aset kontrak, K-19a, + piutang retensi, K-19, ketiga kontrak) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol). **PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96). Aset pengembangan **tidak** masuk pos ini (K-102).

**K-96† Liabilitas modal kerja.** Utang usaha (K-91) + utang lain-lain + uang muka pelanggan (nol) + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain engine (liabilitas kontrak, K-19a, + saldo uang muka kontrak, K-19, + provisi garansi, K-19b, + provisi kerugian kontrak, K-19c, ketiga kontrak).

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-16)
- − Beban pokok penjualan (K-37)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset register (K-63) + input lain-lain − beban provisi umum (K-67) − **amortisasi aset pengembangan** (K-29b)
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman + bunga sewa − pendapatan bunga − laba selisih kurs (nol, K-09)
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap register + penyusutan aset hak guna + amortisasi aset pengembangan (K-29b), yaitu **seluruh** penyusutan dan amortisasi aset tidak lancar bulan itu. EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap register + aset dalam penyelesaian + aset hak guna + aset pengembangan (K-29b) + saldo pajak tangguhan neto (**bertanda**, K-85) + kas dibatasi dan nilai wajar derivatif (nol, K-68).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101, termasuk amortisasi aset pengembangan)
  - \+ beban pajak tangguhan
  - − laba (rugi) pelepasan aset register (K-63)
  - − kenaikan aset modal kerja (K-95)
  - \+ kenaikan liabilitas modal kerja (K-96)
  - \+ penyesuaian pengukuran kembali imbalan kerja (pos nonkas yang ikut mengubah liabilitas imbalan kerja)
  - − laba selisih kurs nonkas (nol)
  - − perubahan nilai wajar derivatif di laba rugi + kas derivatif (nol)

  Karena itu bunga, pajak, PPN atas pembelian (termasuk atas belanja modal), uang muka kontrak yang diterima, biaya perbaikan garansi, dan pembayaran biaya dibayar di muka berada di operasi. Bagian biaya SDM yang dikapitalisasi (K-29b) tidak pernah mengurangi laba, sehingga kasnya keluar lewat arus investasi, bukan operasi; perubahan utang gaji, BPJS, THR, dan bonus tetap seluruhnya di operasi.
- **Investasi** = hasil pelepasan aset tetap register − belanja modal register (tanpa PPN) − kapitalisasi pengembangan bulan itu (K-29b).
- **Pendanaan sebelum revolver** = pencairan pinjaman − angsuran − porsi pokok sewa + setoran modal − dividen.
- **Pendanaan** = pendanaan sebelum revolver + penarikan (pelunasan) revolver.
- **Arus kas bersih** = operasi + investasi + pendanaan.
- **Kas akhir** = kas awal + arus kas bersih (+ efek kurs atas kas, nol).

**K-104 Pos memo.**
- PPh badan tahun berjalan = angka kumulatif di K-83.
- Dasar pembelian non-bahan kena PPN = angka di K-81.
- Saldo PPN = saldo bertanda di K-82.
- Utang PPh = saldo bertanda di K-84.
- PPN keluaran, PPN masukan, setoran PPN, beban pajak kini, dan beban pajak tangguhan = arus bulan itu di K-80 sampai K-85; beban PPh final dan saldo PPh final nol; OCI pengukuran kembali = negatif pengukuran kembali (K-57), OCI lindung nilai nol; modal disetor = saldo pembuka (tanpa setoran).

---

## O. Pos rincian, akun TB laba rugi, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan (arus bulan itu, bukan kumulatif, kecuali yang namanya kumulatif atau saldo) menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.PRD60.DENDA_ESTIMASI | Estimasi denda keterlambatan per kontrak bulan itu (K-11) = min(batas denda; hari terlambat × denda per hari) × harga nominal; angka **posisi** (tidak dikurangi denda bulan lalu); **bukan** bagian denda yang masuk pendapatan bulan itu dan bukan beban. |
| L2.E7.NILAI_KONTRAK_AWAL | Nilai kontrak awal per kontrak bulan itu (K-11) = harga nominal − estimasi denda bulan itu; nilai kontrak langsung, jadi mengikuti isian tiap bulan dan **tidak** terkunci; **tidak** termasuk VO, dan tidak memakai RAB, markup, atau potongan negosiasi. |
| L2.E7.RAP_TOTAL | Anggaran biaya kontrak per kontrak (K-10) = jumlah volume item × (bahan anggaran + jam orang anggaran + alat anggaran per satuan) + overhead anggaran; **tidak** memakai harga beli bahan dan tidak termasuk VO. |
| L2.E7.VOL_TERPASANG | Volume terpasang bulan itu per kontrak × item (K-13) = volume item × porsi penyelesaian bulan itu; **termasuk** bagian yang dikerjakan subkontraktor; bukan kumulatif. |
| L2.E7.EV_BULAN | Nilai terpasang bulan itu per kontrak (K-13) = jumlah volume terpasang × biaya langsung anggaran per satuan; **tidak** termasuk overhead anggaran dan bukan biaya sesungguhnya. |
| L2.E7.PROGRES_KUM | Progres fisik kumulatif per kontrak (K-13) = nilai terpasang kumulatif ÷ anggaran biaya langsung termasuk VO; **tidak** sama dengan persentase penyelesaian berbasis biaya. |
| L2.E7.BIAYA_KUM | Biaya kontrak kumulatif per kontrak (K-14) = saldo pembuka + biaya kontrak semua bulan sampai bulan itu; **tidak** termasuk beban garansi, beban kapasitas menganggur, dan beban bahan usang. |
| L2.E7.EAC | Estimasi biaya sampai selesai per kontrak (K-14) = biaya kumulatif + sisa biaya langsung × (1 + kelebihan biaya) + sisa overhead; **tidak** termasuk beban garansi, kerugian kontrak, bahan usang, dan beban kapasitas menganggur. |
| L2.E7.POC_KUM | Persentase penyelesaian kumulatif per kontrak (K-14) = min(1; biaya kumulatif ÷ EAC); nol bila EAC nol; **bukan** progres fisik. |
| L2.E7.PDPT_POC | Pendapatan bulan itu per kontrak (K-15) = nilai kontrak efektif bulan itu (neto denda) × persentase penyelesaian − pendapatan kumulatif bulan lalu; **termasuk** efek penurunan harga karena denda atas pekerjaan masa lalu; **bukan** termin. |
| L2.E7.TERMIN_BRUTO | Termin bruto per kontrak (K-19) = nilai kontrak efektif bulan itu (neto denda) × porsi ditagih; **sebelum** pelunasan uang muka dan retensi; tanpa PPN. |
| L2.E7.UM_DITERIMA | Uang muka diterima per kontrak (K-19), hanya di bulan tanda tangan = nilai kontrak awal bulan itu × porsi uang muka; **bukan** saldo uang muka. |
| L2.E7.POTONG_UM | Pelunasan uang muka dari termin per kontrak (K-19) = min(saldo uang muka bulan lalu + uang muka diterima; termin bruto × porsi uang muka); **tidak** sama dengan uang muka diterima. |
| L2.E7.RETENSI_CAIR | Retensi ditagih per kontrak (K-19), hanya di bulan serah terima akhir = saldo retensi bulan lalu + retensi ditahan bulan itu; **termasuk** retensi yang ditahan di bulan serah terima itu sendiri. |
| L2.E7.TAGIH_PIUTANG | Dasar piutang per kontrak (K-19) = termin bruto − pelunasan uang muka − retensi ditahan + retensi ditagih; **tanpa** PPN, bukan saldo piutang, dan **bukan** pendapatan. |
| L2.E7.ASET_KONTRAK | Aset kontrak per kontrak (K-19a) = posisi neto (lalu + pendapatan − termin bruto) bila positif; **tidak** termasuk piutang retensi dan saldo uang muka. |
| L2.E7.LIAB_KONTRAK | Liabilitas kontrak per kontrak (K-19a) = nilai mutlak posisi neto bila negatif; **tidak** termasuk saldo uang muka kontrak. |
| L2.E7.PROVISI_PEML | Saldo provisi garansi per kontrak (K-19b) = saldo lalu + pendapatan bulan itu × porsi garansi − biaya perbaikan; **tidak** termasuk provisi umum lapis umum dan provisi kerugian kontrak. |
| L2.E7.HARGA_BAHAN | Harga beli per satuan bahan bulan itu (K-21) = (harga lokal + harga dolar × kurs bulan itu) × (1 + skenario bahan); **tidak** memakai kurs pencatatan dan bukan harga rata-rata. |
| L2.E7.BELI_UNIT | Jumlah bahan diterima dalam satuan (K-21) = pemakaian + target stok (pemakaian bulan berikut × hari persediaan ÷ hari kalender bulan itu) − stok bulan lalu, minimal nol; **bukan** rupiah. |
| L2.E7.HARGA_RATA | Harga rata-rata tertimbang bahan bulan itu (K-22) = (saldo Rp lalu + nilai diterima) ÷ (stok lalu + jumlah diterima); **tidak** sama dengan harga beli bulan itu. |
| L2.E7.SALDO_MATERIAL | Saldo persediaan bahan akhir bulan per bahan, Rp (K-22); **sebelum** dikurangi cadangan bahan usang. |
| L2.E7.BEBAN_USANG | Beban penurunan nilai persediaan (K-23) = jumlah cadangan bahan usang akhir − jumlah cadangan bulan lalu; boleh negatif; **bukan** biaya kontrak. |
| L2.E7.BIAYA_BAHAN_R | Biaya bahan terpasang per kontrak (K-22) = pemakaian rencana × harga rata-rata, semua item dan bahan; **termasuk** bahan untuk bagian yang disubkontrakkan; **bukan** nilai bahan diterima. |
| L2.E7.UTILISASI | Utilisasi per sumber daya (K-25) = jam milik sendiri (jam dibutuhkan × (1 − porsi sewa)) ÷ jam tersedia; **tidak** memakai jam sewa. |
| L2.E7.FAKTOR_SERAP | Faktor serap (K-31) = min(1; utilisasi terbesar ÷ utilisasi normal fasilitas). |
| L2.E7.IDLE | Beban kapasitas menganggur (K-31) = bagian tetap pool yang tidak terserap (pool 1 dan 2 setelah kapitalisasi) + isi pool yang basisnya nol + biaya tenaga langsung di bulan tanpa jam orang (dua yang terakhir nol di masukan ini); **tidak** termasuk bagian mengikuti kegiatan dan bukan biaya kontrak. |
| L2.E7.BIAYA_SUBKON_SEWA | Biaya subkontrak dan sewa mesin per kontrak (K-24, K-25); **tidak** termasuk bahan dan tidak diindeks. |
| L2.E7.UPAH_VARIABEL | Upah harian engine (K-52) = jam orang item berbasis JAM semua kontrak × tarif jam harian × indeks upah; **tidak** termasuk gaji bulanan kelompok LANGSUNG dan item berbasis BULANAN; tidak ada biaya shift. |
| L2.E7.UPAH_PROYEK | Upah langsung per kontrak (K-33) = **seluruh** biaya SDM LANGSUNG (gaji, upah harian, THR, bonus, BPJS) × porsi jam orang kontrak; **tidak** ditelusuri dari upah harian kontrak itu sendiri dan tidak terkena faktor serap. |
| L2.E7.POOL_UTIL_LAP_GERAK | Bagian mengikuti kegiatan pool utilitas lini rakit (K-29a) = tarif per jam × jumlah jam sumber daya (termasuk jam sewa) × indeks inflasi; **tidak** termasuk bagian dasar. |
| L2.E7.POOL_UJI_MUTU_GERAK | Bagian mengikuti kegiatan pool inspeksi mutu (K-29a) = tarif × jumlah nilai terpasang bulan itu × indeks inflasi; **tidak** termasuk bagian dasar. |
| L2.E7.OVH_PROYEK | Overhead kontrak (K-32) = alokasi sepuluh pool (variabel + tetap terserap) + bagian mengikuti kegiatan; **tidak** termasuk upah langsung, overhead keterlambatan, mobilisasi, dan beban kapasitas menganggur. |
| L2.E7.BIAYA_KONTRAK | Biaya kontrak bulan itu per kontrak (K-34) = bahan + upah langsung + subkontrak dan sewa + overhead kontrak + overhead keterlambatan + mobilisasi dan demobilisasi; **tidak** termasuk beban garansi, kerugian kontrak, bahan usang, kapasitas menganggur, dan kapitalisasi pengembangan. |
| L2.E7.KAPITAL_PENGEMBANGAN | Biaya pengembangan dikapitalisasi bulan itu (K-29b) = bagian tenaga tidak langsung + bagian staf, masing-masing biaya SDM kelompoknya × porsi biaya bersama (1) × porsi kapitalisasi; arus bulan itu, sebelum amortisasi; **tidak** termasuk SDM LANGSUNG dan penyusutan. |
| L2.E7.AMORT_PENGEMBANGAN | Amortisasi aset pengembangan bulan itu (K-29b) = jumlah kapitalisasi horizon sampai bulan itu ÷ masa amortisasi, mulai bulan kapitalisasi; **tidak** termasuk saldo pembuka dan **bukan** beban pokok. |
| L2.E7.BEBAN_JUAL_LAIN | Beban tender dan jaminan per kelompok pelanggan (K-18); **tidak** termasuk komisi, listing, dan promosi. |
| L3.PRD60.KURS_BEDA_MEMO | Efek kurs memo (K-21a) = jumlah harga dolar × jumlah diterima × (kurs bulan itu − kurs pencatatan); **tidak** masuk laba rugi dan tidak termasuk revaluasi pinjaman atau kas. |
| L3.PRD60.FSLI_19 | Memo bagian denda dalam pendapatan bulan itu = jumlah atas kontrak dari (pendapatan bulan itu ÷ nilai kontrak efektif bulan itu × estimasi denda bulan itu), nol bila nilai kontrak efektif nol; **bukan** selisih pendapatan karena perubahan denda dan tidak mengurangi pendapatan lagi. |
| L3.PRD60.TARIF_JAM_MEMO | Tarif jam terisi kontrak = (jumlah upah langsung + jumlah overhead kontrak ketiga kontrak) ÷ jam orang total, nol bila jam orang nol; **tidak** termasuk bahan, subkontrak, sewa, overhead keterlambatan, dan mobilisasi. |

### O.2 Isi akun TB

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. TB dicatat **menurut sifat**: biaya SDM, penyusutan, dan pool tunai dicatat di akun sifatnya, sedangkan upah langsung per kontrak dan overhead kontrak tidak punya akun laba rugi sendiri karena biayanya sudah ada di akun sifat. Bagian SDM yang dikapitalisasi juga sudah ada di akun sifat, lalu dikurangi lewat KAPITALISASI_BIAYA. Jumlah akun laba rugi TB berbeda dari laba bersih kumulatif laporan (K-100) **hanya** sebesar saldo IDLE: bagian pool yang tidak terserap (dan tenaga langsung di bulan tanpa jam orang, bila ada) sudah tercatat di akun sifatnya, lalu dicatat sekali lagi di IDLE tanpa akun lawan.

| Akun | Isi (arus bulanan yang dijumlah) |
|---|---|
| PDPT_KONSTRUKSI | pendapatan menurut progres ketiga kontrak (K-15), neto denda; kredit |
| PENJUALAN | tidak terisi |
| HPP_BAHAN_KONTRAK | biaya bahan terpasang ketiga kontrak (K-22) |
| HPP_SUBKON_KONTRAK | biaya subkontrak (K-24) |
| HPP_SEWA_ALAT_KONTRAK | biaya sewa mesin (K-25) |
| HPP_OVH_TUNDA | overhead keterlambatan (K-26) |
| K7_HPP_MOBIL_DEMOB | mobilisasi dan demobilisasi (K-26) |
| HPP_PEMELIHARAAN | beban garansi (K-19b) |
| HPP_RUGI_KONTRAK | beban kerugian kontrak (K-19c), nol di masukan ini |
| VARIANS_KONTRAK | nol pada bulan BP (K-36) |
| IDLE | beban kapasitas menganggur (K-31), termasuk tenaga langsung di bulan tanpa jam orang (nol di masukan ini); debit |
| BEBAN_NRV | beban penurunan nilai persediaan (K-23) |
| OVH_LAP_KANTOR_LAP, OVH_LAP_KESELAMATAN, OVH_LAP_ASURANSI_CAR, OVH_LAP_PENGAMANAN | pool 4, 7, 8, 9 (dasar × indeks) |
| OVH_LAP_UTIL_LAP, OVH_LAP_PEML_ALAT, OVH_LAP_UJI_MUTU | pool 5, 6, 10: bagian dasar **plus** bagian mengikuti kegiatan |
| JUAL_KHUSUS | beban tender dan jaminan (K-18) |
| K20_BEBAN_AMORT_LUAR_HPP | amortisasi aset pengembangan (K-29b) |
| KAPITALISASI_BIAYA | pengurang beban: bagian tenaga tidak langsung + bagian staf yang dikapitalisasi ke aset pengembangan (K-29b), **sebelum** amortisasi; kredit |
| GAJI_POKOK | gaji bulanan termasuk lembur kelima kelompok (K-51), **sebelum** dibagi ke kontrak, pool, atau aset pengembangan |
| UPAH_HARIAN | upah harian (K-52) |
| THR, BONUS | akrual THR dan bonus kelima kelompok (K-53, K-54), bukan pembayaran |
| BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | iuran per program kelima kelompok (K-55) |
| IMBALAN | K-57 |
| KIRIM | nol (K-40) |
| KOMISI, PROMOSI, LISTING, CKPN_BEBAN | K-41, K-42, K-43, beban kerugian piutang K-90 |
| GA_SEWA_KANTOR sampai GA_LAIN_UMUM (14 akun) | tiap pos beban umum tunai (K-45), kedua departemen; yang tidak diisi nol |
| JASA_MANAJEMEN | alokasi biaya bersama entitas lain (K-45) |
| AMORT_PREPAID | K-65 |
| PENY, PENY_ROU | penyusutan register dan aset hak guna, semua tujuan (K-62, K-64), sebelum dibagi ke pool |
| BUNGA_BANK | bunga pinjaman berjangka + revolver (K-70, K-71) |
| BUNGA_SEWA | K-64 |
| PDPT_BUNGA, LAIN_LAIN, LABA_JUAL_ASET | K-100 dan K-63; kredit bila pendapatan atau laba |
| PROVISI_BEBAN | K-67 |
| PAJAK_KINI, PAJAK_TANGGUHAN | K-83, K-85 |
| PPH_FINAL, SELISIH_KURS, DERIVATIF_LR | nol |

Akun neraca TB yang **tidak** sama dengan pos laporan: UTANG_PPN = saldo pembuka PPN + PPN keluaran kumulatif − setoran kumulatif (kredit), sedangkan PPN masukan kumulatif dicatat terpisah di PPN_MASUK (debit); UTANG_PPH = utang PPh laporan + PPh 25 kumulatif (kredit), sedangkan PPh 25 kumulatif di PPH25 (debit); PERS_MATERIAL = saldo bahan sebelum cadangan, PENYISIHAN_PERS = cadangan (kredit); UTANG_BANK = pinjaman berjangka + revolver; UM_KONTRAK = saldo uang muka kontrak; PROVISI_PEMELIHARAAN = saldo provisi garansi ketiga kontrak (K-19b; kredit), yaitu saldo pembuka + beban garansi − biaya perbaikan garansi, jadi pemakaian provisi **sudah** mengurangi akun ini dan tidak dicatat di akun lain; K18_ASET_PENGEMBANGAN = saldo aset pengembangan setelah amortisasi. Paket ini tidak punya akun provisi garansi kedua. SALDO_LABA = saldo laba laporan (kredit), sudah memuat laba berjalan, sehingga jumlah akun neraca TB nol setiap bulan.

### O.3 Pos memo yang tidak memengaruhi laporan

Pos berikut adalah memo, rasio, cek, atau penjumlah ulang. Tidak masuk kunci, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo engine:** margin rencana; RAB; harga kontrak per item; buku pesanan dan kontrak baru (buku pesanan kontrak sistem pertahanan ikut berubah karena nilai kontrak neto denda berubah); penanda kontrak sudah berlaku (K-11; bernilai 1 untuk ketiga kontrak sejak Januari, tanpa pengaruh karena semuanya bernilai kontrak langsung); nilai VO dan VO sah kumulatif (nol); porsi penyelesaian kumulatif dan ceknya; jam per sumber daya, jam milik sendiri, sumber daya penentu, cek kapasitas; kebutuhan tenaga dan cek jam orang; biaya per item dan upah per item; margin per kontrak; termin kumulatif dan ceknya; selisih harga beli bahan terhadap harga anggaran; bagian variabel beban pokok dan overhead variabel per kontrak; cek alokasi dan cek mutasi bahan.

**Memo lapis khusus (peta pos laporan keuangan dan analisis):**
- pendapatan kontrak = pendapatan kontrak produksi serial + sistem pertahanan (tanpa purna jual); pendapatan suku cadang dan jasa perawatan = pendapatan kontrak purna jual dan perawatan; jumlah keduanya = pendapatan bersih;
- laba kotor kontrak dan laba kotor purna jual = pendapatan − biaya kontrak − beban garansi − beban kerugian, per kontrak dijumlah (tanpa beban kapasitas menganggur dan bahan usang);
- persentase penyelesaian dan EAC kontrak produksi serial; beban pokok kontrak (jumlah biaya kontrak); bahan terpasang; subkontrak dan sewa; jam orang total;
- biaya rekayasa kontrak serial = bahan + upah langsung bagian item itu (upah langsung × jam orang item ÷ jam orang total) + subkontrak + sewa item rekayasa kontrak produksi serial, **tanpa** overhead;
- modal kerja kontrak = jumlah aset kontrak + jumlah saldo bahan (sebelum cadangan) − jumlah saldo uang muka kontrak;
- persediaan bahan baku dan komponen = saldo bahan selain suku cadang; persediaan suku cadang = saldo bahan suku cadang; persediaan barang dalam proses nol; cadangan penurunan nilai = jumlah cadangan;
- aset kontrak, liabilitas kontrak (liabilitas kontrak + saldo uang muka), piutang retensi, provisi kerugian, provisi garansi, beban garansi, subkontrak, beban pokok kontrak, aset pengembangan, amortisasi pengembangan, piutang usaha (jumlah piutang lapis umum): penjumlah ulang pos engine;
- beban kerugian produksi abnormal = beban kapasitas menganggur + varians;
- "liabilitas" denda = jumlah atas kontrak dari (estimasi denda × persentase penyelesaian); memo saja, tidak ada saldo liabilitas karena denda sudah mengurangi harga;
- efek kurs (K-21a) dan pengurang pendapatan denda (pos rinci).

**Memo lapis umum:** analisis kontribusi; cek jumlah orang; cek biaya bersama (nol bila porsi biaya bersama = 1).

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai. Cek pembanding lapis khusus tidak dijaga status bulan, jadi nilainya tidak nol di bulan BP; abaikan.
Input (kosong pada bulan BP): L2.E7.ASET_KONTRAK_GL, L2.E7.LIAB_KONTRAK_GL, L2.E7.PDPT_GL, L2.E7.PAKAI_GL, L3.PRD60.PDPT_GL, L3.PRD60.POSISI_KONTRAK_GL, L3.PRD60.STOK_MATERIAL_FISIK, L3.PRD60.STOK_SERI_FISIK, L3.PRD60.KURS_GL, dan pembanding biaya di K-36.
Saldo awal memo: L2.E7.BUKU_PESANAN (juga menentukan kontrak mana yang sudah berlaku sejak awal horizon, K-11), L2.E7.KONTRAK_BERLAKU dan L2.E7.NILAI_KONTRAK_AWAL (keduanya tidak diisi, dianggap nol), L2.E7.TERMIN_KUM, L2.E7.KURVA_S_KUM, L2.E7.ASET_KONTRAK_GL, L2.E7.LIAB_KONTRAK_GL, L3.PRD60.POSISI_KONTRAK_GL (tidak diisi).
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL, L1.16.MAP_GL) hanya dipakai di bulan aktual; entitas grup (L1.18.ENTITAS) tidak punya anggota.

**Porsi penjualan internal.** Lapis khusus tidak punya isian porsi pendapatan dari pihak berelasi. Penjualan ke pelanggan berelasi diperlakukan seperti penjualan biasa: tidak ada bagian yang dikeluarkan dari pendapatan, beban pokok, piutang, utang usaha, atau PPN. Porsi penjualan ke engine lain di engine (L2.E7.PORSI_INTERNAL) hanya untuk paket yang berisi lebih dari satu engine; di paket ini dikosongkan (K-17).

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota). Lingkup `E7` mengisi dimensi engine dan menggantikan daftar di catatan baris DIMENSI lapis khusus.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kontrak `r` | E7 | `kontrak produksi serial` (pelanggan komersial dan ekspor; ditandatangani 2025-10, serah terima akhir 2027-12), `kontrak sistem pertahanan` (pelanggan pemerintah; 2025-04, 2028-06; satu-satunya dengan hari keterlambatan), `kontrak purna jual dan perawatan` (pelanggan pemerintah; ditandatangani 2027-01, serah terima akhir 2027-03) | B, K-19 |
| item `i` | E7 | `rekayasa kontrak` (atribut `L2.E7.BASIS_UPAH=BULANAN`), `produksi dan integrasi` (`JAM`), `uji penerimaan` (`BULANAN`) | K-10, K-28 |
| kelompok pelanggan `c` | E7 | `pelanggan pemerintah`, `pelanggan komersial dan ekspor`; dipakai juga oleh lapis umum (piutang, porsi kena PPN, komisi, listing) | K-16, K-90 |
| bahan `m` | E7 | `bahan baku dan komponen long-lead` (rupiah), `elektronik dan avionik` (dolar), `suku cadang dan komponen purna jual` (rupiah; satu-satunya dengan porsi usang) | K-20 sampai K-23 |
| sumber daya `s` | E7 | `mesin perkakas dan oven komposit` (sebagian jam disewa), `fasilitas uji` | K-25 |
| pool `g` | E7 | `sdm tidak langsung`, `staf program`, `penyusutan fasilitas`, `kantor program`, `utilitas lini rakit`, `pemeliharaan mesin`, `keselamatan kerja`, `asuransi program`, `pengamanan fasilitas`, `inspeksi mutu` (**berurutan** seperti tabel K-29) | K-29, K-30 |
| kelompok SDM `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan`, `SDM dan umum` | K-45 |
| aset `a` | L1 | `mesin perkakas lima sumbu`, `oven komposit`, `sel uji getaran baru` (belanja Januari dan Februari, siap pakai Februari), `kendaraan operasional pabrik` (umurnya habis sebelum horizon, dilepas Maret), semuanya `L1.11.TUJUAN=PABRIK`; `kendaraan pemasaran` (`JUAL`); `peralatan kantor` (`UMUM`) | K-60 sampai K-63 |
| sewa `l` | L1 | `hanggar dan gudang komponen`, atribut `L1.12.TUJUAN_SEWA=PABRIK`, mulai Februari | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E7.PROYEK, L2.E7.ITEM, L2.E7.KANAL, L2.E7.BAHAN, L2.E7.SUMBER, L2.E7.POOL (lewat `anggota.csv` lingkup E7); L3.PRD60.KONTRAK, L3.PRD60.ITEM, L3.PRD60.PEMILIK, L3.PRD60.BAHAN, L3.PRD60.SUMBER (catatannya diganti `anggota.csv`).
Input (daftar anggota lapis umum): L1.1.PERIODE (dari `periode.csv`), L1.9.KELOMPOK, L1.10.TUJUAN, L1.10.DEPT, L1.11.ASET, L1.12.SEWA, L1.12.FASILITAS.

Hal yang berlaku untuk tabel di atas:
- Basis upah ditulis sebagai atribut `L2.E7.BASIS_UPAH` anggota item, nilainya persis `JAM`, `BORONG`, atau `BULANAN`.
- Kelompok pelanggan tiap kontrak diisi lewat tiga isian teks lapis khusus (L3.PRD60.PEMILIK_R1, _R2, _R3, periode `*`) dengan nama kelompok persis; nomor 1, 2, 3 mengikuti urutan kontrak di tabel.
- Bulan tanda tangan dan serah terima akhir ditulis `YYYY-MM` (L3.PRD60.BULAN_TTD, L3.PRD60.BULAN_SERAH). Bulan di luar horizon berarti tidak ada uang muka atau retensi ditagih di horizon.
- Isian teks lain: status `BP` (L1.1.STATUS); tujuan aset, tanggal perolehan, bulan siap, dan bulan lepas (`YYYY-MM`); mulai sewa; jenis fasilitas.
- Isian berperiode menimpa isian `*` untuk bulan itu saja. Hari keterlambatan kontrak sistem pertahanan diisi per bulan; kontrak lain `*` = 0.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol atau sesuai aturan kebijakan). Pada masukan ini tidak ada pembagi dijaga yang bernilai nol pada pos laporan atau pos rinci. Jaga ini berlaku antara lain untuk:
- harga rata-rata bahan (K-22): ketiga bahan punya stok awal;
- utilisasi bila jam tersedia nol (K-25);
- alokasi pool dan bagian mengikuti kegiatan bila jumlah basisnya nol (K-29a, K-31, K-32); di masukan ini jumlah jam orang, jam sumber daya, nilai terpasang, dan luas ketiga kontrak tidak nol di setiap bulan, walau beberapa sel kontrak × item bervolume nol (purna jual: uji penerimaan Januari, rekayasa kontrak Maret);
- upah langsung bila jam orang total nol (K-33; biaya tenaganya masuk beban kapasitas menganggur, K-31);
- persentase penyelesaian bila EAC nol (K-14);
- amortisasi pengembangan bila masa kosong (K-29b);
- memo: tarif jam terisi, pengurang pendapatan denda, margin rencana, kebutuhan tenaga, faktor kurs lapis umum (kurs bulan lalu di Januari kosong, jadi faktornya nol).

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan). Pada masukan ini semuanya tidak nol, dan hitung tangan memakainya apa adanya:
- (1 − markup) tiap kontrak (K-11, memo RAB; markup kosong);
- jumlah anggaran biaya langsung tiap kontrak (harga kontrak per item, K-12) dan anggaran biaya langsung termasuk VO tiap kontrak (progres, K-13);
- utilisasi normal fasilitas (K-31);
- hari kalender (dari `periode.csv`: target stok, piutang, utang, akrual);
- umur aset dan masa sewa (K-62, K-64); masa amortisasi pengembangan bila kapitalisasi tidak nol (K-29b). Cicilan saldo pembuka biaya dibayar di muka dijaga: tanpa masa, cicilannya nol (K-65).
