# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-46 (jasa konstruksi: gedung dan perumahan, sipil jalan dan jembatan, MEP dan interior, design and build)

Paket: lapis 1 umum, engine E7 (proyek dan kontrak: anggaran per item pekerjaan, progres, pendapatan menurut persentase penyelesaian, termin, dan biaya per proyek), lapis khusus OPS-46.
Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, dan BP-SKEMA §1–§3.

Dokumen ini menjelaskan cara templat **dimaksudkan** menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03; kebijakan yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, dan untuk yang bertanda itu jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus engine E7 dan OPS-46. Kata "kanal" di lapis umum berarti kelas pemilik proyek; "unit terjual" tidak ada di paket ini (K-40).

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Tidak ada satuan jual tunggal: pekerjaan diukur per item pekerjaan dalam satuan item itu sendiri; volume, jam, hari orang, dan jumlah unit sumber daya boleh pecahan. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Nilai kontrak, termin, harga bahan, harga opname subkon, tarif sewa alat, dan tarif jasa adalah nilai **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03 Nilai bulan berikut di bulan terakhir.** Beberapa target stok memakai arus bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral).

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur. Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan (mis. Minggu).
Input: L1.1.HARI_LIBUR.

**K-06† Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Biaya langsung yang belum dibebankan ke proyek (varians, K-36) dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah yang diisi di Januari sudah berlaku penuh di Januari. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), serta pool lapangan tunai dasar dan tarif pool (K-29, K-29a).
- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian, dan tarif borongan per satuan item (K-52).
- Tidak diindeks (nilai nominal bulan itu): harga bahan acuan, harga upah dan harga alat per satuan item, dan anggaran overhead lapangan dalam anggaran proyek; nilai kontrak langsung dan harga VO; harga beli material; harga opname subkon; tarif sewa alat; biaya overhead keterlambatan per minggu; biaya mobilisasi dan demobilisasi; biaya perbaikan per cacat; nilai tender; listing, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: bagian volume terpasang yang berasal dari kurva S, tidak termasuk volume VO (SKEN_VOL, K-13); nilai RAB, sehingga tidak mengenai proyek bernilai kontrak langsung, harga VO yang diisi, dan nilai kontrak yang sudah terkunci (SKEN_HARGA, K-11); harga beli material, bukan harga bahan acuan anggaran (SKEN_BAHAN, K-21); pool listrik, air, dan bahan bakar kerja lapangan, bagian dasar dan bagian bertarif (SKEN_ENERGI, K-29, K-29a); dasar upah bulanan, tarif jam harian, dan tarif borongan (SKEN_UPAH).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Harga beli material dalam USD dikonversi dengan kurs bulan itu; di OPS-46 tidak ada pembelian valas (K-17). Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada skenario dasar seluruhnya kosong.
Input: L1.1.KURS, L2.E7.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

## B. Kontrak, anggaran, progres, dan pendapatan

Semua hitungan di bagian B sampai E dilakukan per proyek (`r`) dan, bila disebut, per item pekerjaan (`i`), per material (`m`), per sumber daya (`s`), atau per kelas pemilik (`c`). **Setiap input dibaca pada bulan yang sedang dihitung**, dengan satu pengecualian: nilai kontrak awal yang berasal dari anggaran **terkunci** sejak kontrak berlaku (K-11). Anggaran, nilai kontrak langsung, bobot harga kontrak per item, dan progres dihitung ulang tiap bulan dari isian bulan itu. Karena itu isian anggaran dan kontrak (K-10, K-11, porsi uang muka, porsi retensi) diisi sama untuk semua bulan (periode `*`).

**K-10 Anggaran biaya proyek (RAP).**
- Biaya bahan anggaran per satuan item (per item, sama untuk semua proyek) = jumlah atas semua material dari (koefisien bahan per satuan item × harga bahan acuan).
- Biaya langsung anggaran per satuan item, per proyek × item = biaya bahan anggaran per satuan item + harga upah per satuan item + harga alat per satuan item.
- Anggaran biaya langsung per proyek × item = volume item menurut take-off × biaya langsung anggaran per satuan item.
- Anggaran biaya proyek (RAP total) per proyek = jumlah anggaran biaya langsung semua item + anggaran overhead lapangan proyek.

Harga bahan acuan, harga upah per satuan item, dan harga alat per satuan item **hanya** membentuk anggaran, bobot harga kontrak (K-12), dan ukuran progres (K-13, K-14). Biaya yang sesungguhnya dibebankan dihitung terpisah di bagian C sampai E. Koefisien bahan dipakai dua kali: di anggaran ini dan di pemakaian material (K-20).
Input: L3.OPS46.VOL_TAKEOFF (mengisi L2.E7.VOL_RAP), L3.OPS46.KOEF_AHS (mengisi L2.E7.KOEF), L3.OPS46.HARGA_AHS_BAHAN (mengisi L2.E7.HARGA_RAP_BAHAN), L3.OPS46.AHS_UPAH (mengisi L2.E7.RAP_UPAH_UNIT), L3.OPS46.AHS_ALAT (mengisi L2.E7.RAP_ALAT_UNIT), L3.OPS46.RAP_OVH_L3 (mengisi L2.E7.RAP_OVH). Jangan mengisi L2.E7.VOL_RAP, L2.E7.KOEF, L2.E7.HARGA_RAP_BAHAN, L2.E7.RAP_UPAH_UNIT, L2.E7.RAP_ALAT_UNIT, dan L2.E7.RAP_OVH.

**K-11 Nilai RAB dan nilai kontrak awal.** Per proyek:
- Nilai RAB = RAP total (K-10) ÷ (1 − markup penawaran) × (1 + skenario harga). Markup adalah **margin atas RAB** (bagian dari nilai RAB), bukan tambahan atas biaya.
- Nilai kontrak awal: bila nilai kontrak langsung **kosong**, nilai kontrak awal berasal dari anggaran = nilai RAB × (1 − potongan negosiasi), menurut aturan kunci di bawah. Bila nilai kontrak langsung **diisi**, nilai kontrak awal = nilai kontrak langsung bulan itu; RAB, markup, potongan negosiasi, dan aturan kunci tidak dipakai. Nilai kontrak langsung mengikuti isian **tiap bulan**, juga sesudah kontrak berlaku. Nilai kontrak langsung yang diisi nol dianggap terisi (kontrak nol), jadi proyek yang memakai RAB harus benar-benar dikosongkan nilai kontrak langsungnya.

Aturan kunci nilai kontrak dari anggaran:
- Nilai kontrak **terkunci pada nilai bulan kontrak berlaku**, yaitu bulan kontrak ditandatangani (K-19). Bulan itu sendiri masih dihitung dari RAB bulan itu; mulai bulan berikutnya nilai kontrak awal = nilai kontrak awal bulan lalu, tidak dihitung ulang.
- Kontrak **bersaldo pembuka** (saldo pembuka buku pesanannya tidak nol) terkunci pada nilai **bulan pertama horizon**: Januari dihitung dari RAB Januari, lalu dipakai mulai Februari.
- Sebelum kontrak berlaku, nilainya dihitung ulang tiap bulan. Sekali berlaku, kontrak tetap berlaku sampai akhir horizon. Kontrak yang ditandatangani sebelum horizon tetapi tanpa saldo pembuka buku pesanan tidak pernah dianggap berlaku, jadi nilainya terus dihitung ulang (tidak ada di masukan ini).
- Sesudah terkunci, perubahan RAP, markup, potongan negosiasi, atau skenario harga tidak mengubah nilai kontrak.

Di masukan ini dua proyek memakai anggaran: `gedung dan perumahan` (bersaldo pembuka) dan `MEP dan interior` (ditandatangani Januari 2027). Keduanya terkunci pada nilai Januari, 37.467 juta dan 16.879 juta. Karena isian anggarannya sama di ketiga bulan, menghitung ulang memberi angka yang sama, jadi kunci tidak mengubah angka apa pun. `sipil jalan dan jembatan` (34.500 juta) dan `design and build` (21.500 juta) bernilai langsung.

Markup wajib di bawah 1 di **setiap** proyek, juga di proyek bernilai kontrak langsung (nilai RAB tetap dihitung sebagai pos memo).
Input: L3.OPS46.MARKUP_PENAWARAN (mengisi L2.E7.MARKUP), L3.OPS46.POTONGAN_NEGOSIASI (mengisi L2.E7.DISKON_NEGO), L2.E7.NILAI_KONTRAK_LANGSUNG. Jangan mengisi L2.E7.MARKUP dan L2.E7.DISKON_NEGO.
Saldo awal: buku pesanan per proyek (L2.E7.BUKU_PESANAN), hanya untuk menentukan apakah kontrak sudah berlaku di awal horizon. L2.E7.KONTRAK_BERLAKU dan L2.E7.NILAI_KONTRAK_AWAL tidak diisi (dianggap nol), jadi Januari tidak pernah memakai nilai terkunci.

**K-11a Shift tambahan.** Engine E7 **tidak punya** blok shift tambahan: tidak ada shift cadangan, biaya per shift, atau pembulatan ke atas. Shift per hari hanya salah satu faktor jam tersedia sumber daya (K-25). Jam yang melebihi kapasitas tidak dibatasi dan tidak menimbulkan biaya tambahan; ia hanya memunculkan cek kapasitas (memo) dan menaikkan utilisasi (K-31).

**K-12 Harga kontrak per satuan item dan pekerjaan tambah kurang (VO).** Per proyek:
- Harga kontrak per satuan item, per proyek × item = nilai kontrak awal (K-11) × biaya langsung anggaran per satuan item (K-10) ÷ jumlah anggaran biaya langsung semua item proyek itu (**tanpa** anggaran overhead lapangan). Jadi jumlah (volume take-off × harga kontrak) atas semua item sama dengan nilai kontrak awal. Yang terkunci (K-11) adalah jumlah nilai kontrak; pembagiannya ke item selalu memakai anggaran bulan itu.
- Harga VO yang dipakai, per proyek × item: bila harga satuan VO **kosong**, pakai harga kontrak per satuan item; bila **diisi**, pakai harga satuan VO itu (nol dianggap terisi).
- Nilai VO dikerjakan bulan itu = jumlah atas item dari (volume VO bulan itu × harga VO yang dipakai). Volume VO boleh negatif (pekerjaan kurang).
- Nilai VO sah bulan itu = nilai VO dikerjakan bulan itu × porsi VO sah tertulis bulan itu.
- Nilai VO sah kumulatif = VO sah kumulatif bulan lalu + nilai VO sah bulan itu.
- Nilai kontrak efektif = nilai kontrak awal (K-11, terkunci bila berasal dari anggaran dan kontrak sudah berlaku) + nilai VO sah kumulatif (**termasuk** bulan itu). Nilai VO sah tidak ikut terkunci.

VO yang dikerjakan tetapi tidak sah tetap menambah volume, biaya, dan anggaran (K-13), tetapi tidak menambah nilai kontrak.
Input: L3.OPS46.VOL_VO_L3 (mengisi L2.E7.VOL_VO), L3.OPS46.HARGA_VO_BARU (mengisi L2.E7.HARGA_VO), L3.OPS46.VO_SAH_PCT_L3 (mengisi L2.E7.VO_SAH_PCT). Jangan mengisi L2.E7.VOL_VO, L2.E7.HARGA_VO, dan L2.E7.VO_SAH_PCT.
Saldo awal: nilai VO sah kumulatif per proyek (L2.E7.VO_SAH_KUM) dan volume VO kumulatif per proyek × item (L2.E7.VOL_VO_KUM).

**K-13 Volume terpasang dan progres fisik.**
- Volume terpasang bulan itu, per proyek × item = volume take-off × porsi kurva S bulan itu × (1 + skenario volume) + volume VO bulan itu.
- Volume VO kumulatif, per proyek × item = volume VO kumulatif bulan lalu + volume VO bulan itu.
- Nilai terpasang bulan itu menurut anggaran, per proyek = jumlah atas item dari (volume terpasang × biaya langsung anggaran per satuan item, K-10).
- Nilai terpasang kumulatif = nilai terpasang kumulatif bulan lalu + nilai terpasang bulan itu.
- Anggaran biaya langsung termasuk VO, per proyek = jumlah atas item dari ((volume take-off + volume VO kumulatif) × biaya langsung anggaran per satuan item).
- Progres fisik kumulatif = nilai terpasang kumulatif ÷ anggaran biaya langsung termasuk VO. Tidak dibatasi 1.

Volume terpasang adalah penggerak semua biaya langsung: pemakaian material (K-20), subkon (K-24), jam sumber daya (K-25), dan jam orang (K-27). Porsi kurva S kumulatif tidak membatasi apa pun (hanya cek memo).
Input: L3.OPS46.KURVA_S_RENCANA (mengisi L2.E7.KURVA_S_BULAN; jangan mengisi L2.E7.KURVA_S_BULAN).
Saldo awal: nilai terpasang kumulatif per proyek (L2.E7.EV_KUM). Porsi kurva S kumulatif (L2.E7.KURVA_S_KUM) hanya dipakai cek memo.

**K-14 Estimasi biaya sampai selesai (EAC) dan persentase penyelesaian.** Per proyek:
- Biaya kontrak kumulatif = biaya kontrak kumulatif bulan lalu + biaya kontrak bulan itu (K-34).
- Sisa biaya langsung = (anggaran biaya langsung termasuk VO − nilai terpasang kumulatif) (K-13) × (1 + persen kenaikan biaya sisa pekerjaan).
- Sisa overhead lapangan = anggaran overhead lapangan proyek (K-10) × (1 − progres fisik kumulatif).
- EAC = biaya kontrak kumulatif + sisa biaya langsung + sisa overhead lapangan.
- Persentase penyelesaian kumulatif: nol bila EAC nol; selain itu yang **lebih kecil** antara 1 dan (biaya kontrak kumulatif ÷ EAC).

Sisa pekerjaan dinilai pada anggaran (bukan pada biaya sesungguhnya per satuan), kecuali lewat persen kenaikan biaya sisa. Beban pemeliharaan (K-19b), beban kerugian kontrak (K-19c), beban material usang (K-23), dan beban kapasitas menganggur (K-31, termasuk tenaga langsung di bulan tanpa jam orang) **bukan** biaya kontrak dan tidak masuk biaya kontrak kumulatif maupun EAC.
Input: L3.OPS46.OVERRUN_SISA_L3 (mengisi L2.E7.OVERRUN_SISA; jangan mengisi L2.E7.OVERRUN_SISA).
Saldo awal: biaya kontrak kumulatif per proyek (L2.E7.BIAYA_KUM).

**K-15 Pendapatan menurut progres.** Per proyek:
- Pendapatan kumulatif = nilai kontrak efektif bulan itu (K-12) × persentase penyelesaian kumulatif (K-14).
- Pendapatan bulan itu = pendapatan kumulatif bulan itu − pendapatan kumulatif bulan lalu. Hasilnya boleh negatif.

Di Januari pengurangnya adalah saldo pembuka pendapatan kumulatif, sehingga perubahan estimasi atas pekerjaan masa lalu ikut diakui di Januari. Pendapatan tidak bergantung pada termin dan tidak menunggu bulan kontrak ditandatangani: proyek yang punya biaya kontrak dan EAC langsung mengakui pendapatan.
Saldo awal: pendapatan kumulatif per proyek (L2.E7.PDPT_KUM).

**K-16 Pendapatan per kelas pemilik dan pendapatan total.** Setiap proyek dimiliki tepat satu kelas pemilik. Pendapatan neto per kelas pemilik = jumlah pendapatan bulan itu (K-15) semua proyek milik kelas itu; inilah dasar komisi lapis umum (K-41). Pendapatan **bukan** dasar piutang dan **bukan** dasar PPN keluaran: piutang dihitung dari termin (K-19, K-90) dan PPN keluaran dari uang muka dan termin (K-19, K-80). Pendapatan bersih di laporan = jumlah pendapatan bulan itu semua proyek. Tidak ada pendapatan sampingan dan tidak ada penjualan internal (K-17).
Input: L3.OPS46.PEMILIK_PROYEK (mengisi L2.E7.PEMILIK; jangan mengisi L2.E7.PEMILIK; cara menulisnya di bagian P).

**K-17 Blok dan isian yang tidak dipakai.** Semuanya netral bila kosong:
- kelas pemilik internal antar-engine (porsi penjualan internal);
- harga beli material dalam valuta asing;
- biaya dari engine lain yang dibebankan ke proyek (paket hanya berisi satu engine);
- kapitalisasi biaya pengembangan dari pool SDM dan amortisasinya (aset tetap kelolaan engine, pengeluaran aset engine, dan amortisasi aset engine seluruhnya nol). Bagian yang dikapitalisasi dicatat sebagai pengurang beban di akun sendiri, `KAPITALISASI_BIAYA`, yang nol karena porsinya kosong;
- jumlah pekerja harian (hanya dipakai cek kecukupan tenaga, memo).

Input (semuanya kosong): L2.E7.PORSI_INTERNAL, L2.E7.HARGA_USD, L2.E7.BIAYA_ENGINE_LAIN, L2.E7.PORSI_KAPITAL, L2.E7.MASA_AMORT_PENGEMBANGAN, L2.E7.HC_HARIAN.
Saldo awal: aset pengembangan (L2.E7.SALDO_PENGEMBANGAN) nol.

**K-18 Beban tender dan jaminan (beban penjualan khusus engine).** Per kelas pemilik per bulan:
- Nilai tender menang = nilai penawaran dikirim × tingkat menang tender.
- Beban tender dan jaminan = (nilai penawaran dikirim + nilai tender dilewati) × tarif biaya dokumen dan telaah + nilai tender menang × tarif biaya jaminan dan mobilisasi awal.

Tidak diindeks. Disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tetapi tidak masuk akrual (K-66). Nilai tender menang tidak harus sama dengan nilai kontrak baru; selisihnya hanya cek memo dan tidak mengubah angka apa pun.
Input: L3.OPS46.NILAI_DITAWAR_L3 (mengisi L2.E7.NILAI_DITAWAR), L3.OPS46.NILAI_DILEWATI_L3 (mengisi L2.E7.NILAI_DILEWATI), L3.OPS46.WIN_RATE_L3 (mengisi L2.E7.WIN_RATE), L2.E7.TARIF_TELAAH, L2.E7.TARIF_AWAL. Jangan mengisi L2.E7.NILAI_DITAWAR, L2.E7.NILAI_DILEWATI, dan L2.E7.WIN_RATE.

**K-19 Termin, uang muka, dan retensi.** Per proyek:
- Termin bruto bulan itu = nilai kontrak efektif bulan itu (K-12) × porsi termin yang ditagih bulan itu.
- Uang muka diterima: **hanya** pada bulan kontrak ditandatangani, sebesar nilai kontrak awal (K-11) × porsi uang muka; di bulan lain nol. Diterima tunai bulan itu.
- Pelunasan uang muka dari termin = yang **lebih kecil** antara (saldo uang muka akhir bulan lalu + uang muka diterima bulan itu) dan (termin bruto × porsi uang muka).
- Saldo uang muka kontrak = saldo bulan lalu + uang muka diterima − pelunasan uang muka.
- Retensi ditahan bulan itu = termin bruto × porsi retensi. Dasarnya termin **bruto**, bukan termin setelah pelunasan uang muka.
- Retensi ditagih: **hanya** pada bulan serah terima akhir, sebesar saldo piutang retensi akhir bulan lalu + retensi ditahan bulan itu; di bulan lain nol.
- Saldo piutang retensi = saldo bulan lalu + retensi ditahan − retensi ditagih. Piutang retensi dicatat tanpa PPN.
- Termin neto = termin bruto − pelunasan uang muka − retensi ditahan.
- Dasar piutang per proyek = termin neto + retensi ditagih. Dasar piutang per kelas pemilik = jumlah proyek milik kelas itu (K-90).
- Dasar PPN keluaran per proyek = uang muka diterima + termin bruto − pelunasan uang muka. Dasar per kelas pemilik = jumlah proyek milik kelas itu (K-80). Retensi ditahan tidak mengurangi dasar ini dan retensi ditagih tidak menambahnya.

Termin kumulatif (memo) tidak membatasi termin; penagihan di atas nilai kontrak hanya memunculkan cek memo.
Input: L3.OPS46.SKEMA_TERMIN (mengisi L2.E7.TERMIN_PCT), L3.OPS46.UANG_MUKA_PCT (mengisi L2.E7.UM_PCT), L3.OPS46.RETENSI_PCT_KONTRAK (mengisi L2.E7.RETENSI_PCT), L3.OPS46.BULAN_TANDA_KONTRAK (mengisi L2.E7.BULAN_KONTRAK), L3.OPS46.BULAN_SERAH_TERIMA_AKHIR (mengisi L2.E7.BULAN_FHO). Jangan mengisi L2.E7.TERMIN_PCT, L2.E7.UM_PCT, L2.E7.RETENSI_PCT, L2.E7.BULAN_KONTRAK, dan L2.E7.BULAN_FHO. Cara menulis bulan ada di bagian P.
Saldo awal: saldo uang muka kontrak (L2.E7.UM_SALDO) dan saldo piutang retensi (L2.E7.RETENSI_SALDO) per proyek. Termin bruto kumulatif (L2.E7.TERMIN_KUM) hanya dipakai cek memo.

**K-19a Aset kontrak dan liabilitas kontrak.** Per proyek:
- Posisi neto kontrak = posisi neto bulan lalu + pendapatan bulan itu (K-15) − termin bruto bulan itu (K-19). Posisi ini bertanda.
- Bila posisi neto positif: aset kontrak = posisi neto, liabilitas kontrak nol.
- Bila posisi neto negatif: liabilitas kontrak = nilai mutlak posisi neto, aset kontrak nol.

Pemisahan dilakukan per proyek; aset kontrak satu proyek tidak dihapus dengan liabilitas kontrak proyek lain. Uang muka dan retensi tidak ikut posisi neto (keduanya punya saldo sendiri, K-19).
Saldo awal: posisi neto kontrak bertanda (L2.E7.NETO_KONTRAK), aset kontrak (L2.E7.ASET_KONTRAK), dan liabilitas kontrak (L2.E7.LIAB_KONTRAK) per proyek. Ketiganya wajib selaras: aset kontrak pembuka = posisi neto pembuka bila positif, liabilitas kontrak pembuka = nilai mutlaknya bila negatif. Buku pesanan (L2.E7.BUKU_PESANAN) tidak ikut hitungan ini; saldo pembukanya hanya menentukan kapan nilai kontrak dari anggaran terkunci (K-11).

**K-19b Provisi pemeliharaan.** Per proyek:
- Beban pemeliharaan bulan itu = pendapatan bulan itu (K-15) × porsi biaya pemeliharaan. Ikut negatif bila pendapatan bulan itu negatif.
- Biaya perbaikan cacat bulan itu = jumlah cacat pada daftar serah terima × biaya perbaikan per cacat. Biaya ini **memakai provisi**: mengurangi saldo provisi dan kas, tidak menjadi beban, tanpa PPN masukan dan tanpa utang.
- Saldo provisi pemeliharaan = saldo bulan lalu + beban pemeliharaan − biaya perbaikan cacat. Tidak ada batas bawah nol.

Beban pemeliharaan masuk beban pokok penjualan (K-37), nonkas, dan **bukan** biaya kontrak (K-14).
Input: L3.OPS46.GARANSI_PCT_L3 (mengisi L2.E7.GARANSI_PCT), L3.OPS46.CACAT_PHO, L3.OPS46.BIAYA_PER_CACAT (hasil kalinya mengisi L2.E7.BIAYA_PERBAIKAN). Jangan mengisi L2.E7.GARANSI_PCT dan L2.E7.BIAYA_PERBAIKAN.
Saldo awal: L2.E7.PROVISI_PEML per proyek.

**K-19c Kerugian kontrak.** Per proyek:
- Kerugian kontrak belum terealisasi = (EAC − nilai kontrak efektif, minimal nol) × (1 − persentase penyelesaian kumulatif).
- Beban kerugian kontrak bulan itu = kerugian belum terealisasi bulan itu − saldo provisi kerugian kontrak akhir bulan lalu. Negatif berarti pembalikan.
- Saldo provisi kerugian kontrak = saldo bulan lalu + beban kerugian bulan itu (jadi selalu sama dengan kerugian belum terealisasi bulan itu).

Beban kerugian masuk beban pokok penjualan (K-37), nonkas, dan bukan biaya kontrak.
Saldo awal: L2.E7.RUGI_KONTRAK_SALDO per proyek.

---

## C. Material, subkontraktor, sumber daya, dan biaya langsung lain

**K-20 Pemakaian material.**
- Pemakaian standar, per proyek × item × material = volume terpasang (K-13, **seluruh** volume, termasuk bagian yang dikerjakan subkontraktor) × koefisien bahan per satuan item.
- Pemakaian rencana = pemakaian standar × (1 + persen waste material itu).
- Pemakaian per material = jumlah pemakaian rencana atas semua proyek dan item.

Input: L3.OPS46.WASTE_PCT (mengisi L2.E7.SELISIH_PAKAI; jangan mengisi L2.E7.SELISIH_PAKAI). Koefisien: K-10.

**K-21 Harga, penerimaan, dan stok material (satuan).** Per material:
- Harga beli setelah skenario = harga beli material × (1 + skenario bahan). Harga tanpa PPN, **tidak diindeks inflasi**, dan boleh berbeda dari harga bahan acuan anggaran (K-10); selisihnya hanya memo.
- Target stok akhir = pemakaian material itu **bulan berikut** (K-03) × hari stok di lapangan ÷ hari kalender **bulan itu**.
- Jumlah diterima = pemakaian + target stok akhir − stok akhir bulan lalu, **minimal nol**.
- Stok akhir = stok akhir bulan lalu + jumlah diterima − pemakaian.
- Nilai material diterima = jumlah diterima × harga beli setelah skenario.

Input: L3.OPS46.HARGA_BELI_MATERIAL (mengisi L2.E7.HARGA_LOKAL), L3.OPS46.HARI_STOK_LAPANGAN (mengisi L2.E7.DIO_BAHAN). Jangan mengisi L2.E7.HARGA_LOKAL dan L2.E7.DIO_BAHAN.
Saldo awal: stok per material (L2.E7.STOK_UNIT).

**K-22 Persediaan material: rata-rata tertimbang bulanan, dan biaya material per proyek.** Per material:
- Harga rata-rata = (saldo Rp akhir bulan lalu + nilai material diterima) ÷ (stok akhir bulan lalu + jumlah diterima). Pembagi ini wajib tidak nol.
- Nilai material terpasang = pemakaian per material (K-20) × harga rata-rata.
- Saldo akhir Rp = saldo akhir bulan lalu + nilai material diterima − nilai material terpasang.

Biaya material per proyek × item × material = pemakaian rencana (K-20) × harga rata-rata material itu. Biaya material terpasang per proyek = jumlahnya atas item dan material; inilah yang masuk biaya kontrak (K-34).
Saldo awal: saldo Rp per material (L2.E7.SALDO_MATERIAL) dan stok per material (L2.E7.STOK_UNIT), dua-duanya diisi.

**K-23 Cadangan material usang.** Per material:
- Cadangan penurunan nilai = saldo akhir Rp material itu (K-22) × porsi saldo yang diperkirakan usang bulan itu. Saldo cadangan dihitung ulang tiap bulan.
- Beban penurunan nilai persediaan bulan itu = jumlah atas material dari (cadangan bulan itu − cadangan bulan lalu). Boleh negatif.

Beban ini masuk beban pokok penjualan langsung (K-37), nonkas, dan bukan biaya kontrak. Cadangan mengurangi persediaan di neraca (K-94).
Input: L2.E7.USANG_BAHAN_PCT.
Saldo awal: cadangan per material (L2.E7.CAD_USANG_BAHAN); yang tidak diisi berarti nol.

**K-24 Subkontraktor.** Biaya subkon per proyek × item = volume terpasang (K-13) × porsi pekerjaan item yang disubkonkan × harga opname subkon per satuan item. Tidak diindeks. Porsi subkon mengurangi jam orang (K-27) tetapi **tidak** mengurangi pemakaian material (K-20) dan jam sumber daya (K-25).
Input: L3.OPS46.PORSI_SUBKON_L3 (mengisi L2.E7.PORSI_SUBKON), L3.OPS46.HARGA_OPNAME_SUBKON (mengisi L2.E7.HARGA_SUBKON). Jangan mengisi L2.E7.PORSI_SUBKON dan L2.E7.HARGA_SUBKON.

**K-25 Sumber daya berkapasitas, utilisasi, dan sewa alat.**
- Jam tersedia per sumber daya = hari kerja (K-05) × shift per hari × jam efektif per shift × jumlah unit milik sendiri × (1 − porsi waktu henti dan cuaca).
- Jam dibutuhkan per proyek × sumber daya = jumlah atas item dari (volume terpasang × jam sumber daya per satuan item).
- Jam dibutuhkan per sumber daya = jumlah atas proyek.
- **Jam sumber daya proyek** = jumlah jam dibutuhkan proyek itu atas **semua** sumber daya (alat, perancah, dan regu; termasuk jam yang dipenuhi dengan sewa). Inilah basis "jam sumber daya" di bagian E.
- Jam milik sendiri per sumber daya = jam dibutuhkan × (1 − porsi jam yang disewa).
- Utilisasi per sumber daya = jam milik sendiri ÷ jam tersedia. Boleh di atas 1.
- Utilisasi sumber daya penentu = utilisasi **terbesar** di antara semua sumber daya.
- Biaya sewa alat per proyek × item = jumlah atas sumber daya dari (volume terpasang × jam sumber daya per satuan item × porsi jam yang disewa × tarif sewa per jam). Tidak diindeks.
- Biaya subkon dan sewa alat per proyek = jumlah atas item dari (biaya subkon, K-24 + biaya sewa alat).

Jumlah nilai material diterima (K-21) ditambah biaya subkon dan sewa alat semua proyek adalah "pembelian" lapis umum: dasar PPN masukan (K-81) dan utang usaha (K-91).
Input: L2.E7.UNIT_SD, L2.E7.SHIFT, L2.E7.JAM_SHIFT, L2.E7.HENTI_PCT, L2.E7.JAM_SD_UNIT, L3.OPS46.PORSI_ALAT_SEWA (mengisi L2.E7.PORSI_SEWA), L3.OPS46.TARIF_SEWA_ALAT (mengisi L2.E7.TARIF_SEWA), L1.1.HARI_LIBUR. Jangan mengisi L2.E7.PORSI_SEWA dan L2.E7.TARIF_SEWA.

**K-26 Overhead keterlambatan dan mobilisasi.** Per proyek:
- Overhead lapangan tambahan akibat keterlambatan bulan itu = minggu keterlambatan bulan itu × biaya overhead lapangan per minggu.
- Biaya mobilisasi dan demobilisasi diisi nominal pada bulan diakui.

Keduanya masuk biaya kontrak proyek itu (K-34) **langsung**, tidak lewat pool dan tidak terkena faktor serap, dan tidak diindeks. Keduanya dianggap dibayar tunai bulan itu: tidak masuk dasar PPN masukan, utang, maupun akrual.
Input: L3.OPS46.MINGGU_TUNDA, L3.OPS46.BIAYA_PER_MINGGU (hasil kalinya mengisi L2.E7.OVH_TUNDA; jangan mengisi L2.E7.OVH_TUNDA), L2.E7.MOBIL_DEMOB.

---

## D. Tenaga kerja lapangan

**K-27 Jam orang dan volume dikerjakan sendiri.**
- Jam orang per satuan item = hari orang per satuan item × jam efektif per orang per hari.
- Jam orang per proyek × item = volume terpasang (K-13) × jam orang per satuan item × (1 − porsi pekerjaan item yang disubkonkan, K-24).
- Jam orang per proyek = jumlah atas item. Jam orang per item = jumlah atas proyek. Jam orang total = jumlah semua proyek.
- Volume dikerjakan sendiri per item = jumlah atas proyek dari (volume terpasang × (1 − porsi disubkonkan)).
- Kebutuhan tenaga lapangan (memo) = jam orang total ÷ (hari kerja × jam efektif per orang per hari).

Kebutuhan tenaga lapangan hanya cek kecukupan; gaji tenaga lapangan bulanan dihitung dari jumlah orang kelompok LANGSUNG (K-50, K-51).
Input: L3.OPS46.HARI_ORANG_UNIT, L2.E7.JAM_HARI_ORANG (hasil kalinya mengisi L2.E7.JAM_ORANG_UNIT; jangan mengisi L2.E7.JAM_ORANG_UNIT).

**K-28 Basis upah per item.** Setiap item pekerjaan punya satu basis upah: `JAM`, `BORONG`, atau `BULANAN` (ejaan wajib persis). Basis ini menentukan upah harian dan borongan (K-52): item berbasis JAM dibayar per jam orang, item berbasis BORONG per satuan volume yang dikerjakan sendiri, dan item berbasis BULANAN tidak menimbulkan upah harian.
Input: L3.OPS46.BASIS_UPAH_ITEM (mengisi L2.E7.BASIS_UPAH; cara menulisnya di bagian P), L3.OPS46.TARIF_BORONG_ITEM (mengisi L2.E7.TARIF_BORONG), L1.9.TARIF_JAM_HARIAN. Jangan mengisi L2.E7.BASIS_UPAH dan L2.E7.TARIF_BORONG.

**K-33 Upah langsung per proyek.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan, upah harian dan borongan, THR, bonus, BPJS) × porsi biaya bersama (= 1) dialokasikan ke proyek menurut porsi jam orang proyek itu terhadap jam orang total (K-27; jam orang semua item, apa pun basis upahnya). Tidak terkena faktor serap. Bila jam orang total bulan itu nol, upah langsung semua proyek nol dan seluruh biaya SDM LANGSUNG × porsi biaya bersama masuk beban kapasitas menganggur (K-31), jadi tetap sampai ke laba rugi.

---

## E. Pool biaya lapangan, biaya kontrak, dan beban pokok

**K-29 Pool biaya lapangan.** Sepuluh pool, dengan sifat dan basis alokasi. "Tujuan PABRIK" dan kelompok SDM "pabrik" pada lapis umum di paket ini berarti operasi lapangan proyek.

| No | Pool | Isi | Sifat | Basis alokasi |
|---|---|---|---|---|
| 1 | SDM tidak langsung lapangan | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) | SEMI | jam orang |
| 2 | Staf proyek | Biaya SDM kelompok STAF_PABRIK | TETAP | jam orang |
| 3 | Penyusutan alat dan fasilitas lapangan | Penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64) | TETAP | jam sumber daya |
| 4 | Kantor lapangan dan direksi keet | Dasar × indeks inflasi | TETAP | luas area kerja |
| 5 | Listrik, air, dan bahan bakar kerja lapangan | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | jam sumber daya |
| 6 | Pemeliharaan alat milik sendiri | Bagian dasar: dasar × indeks inflasi | SEMI | jam sumber daya |
| 7 | Keselamatan kerja dan lingkungan | Dasar × indeks inflasi | TETAP | jam orang |
| 8 | Asuransi pekerjaan konstruksi | Dasar × indeks inflasi | TETAP | nilai terpasang |
| 9 | Pengamanan, kebersihan, dan pagar lokasi | Dasar × indeks inflasi | TETAP | luas area kerja |
| 10 | Pengujian mutu dan survei lapangan | Bagian dasar: dasar × indeks inflasi | SEMI | nilai terpasang |

Basis per proyek: jam orang proyek (K-27), jam sumber daya proyek (K-25), nilai terpasang bulan itu menurut anggaran (K-13), dan luas area kerja proyek (diisi per bulan). Pool 1, 2, dan 3 dikalikan porsi biaya bersama engine, yang = 100% karena paket hanya berisi satu engine; isian ini **wajib 1** (kosong berarti nol, bukan 1). Pool 1 dan 2 tidak dikurangi kapitalisasi pengembangan (nol, K-17).
Input: L2.E7.POOL_KANTOR_LAP_DASAR, L2.E7.POOL_UTIL_LAP_DASAR, L2.E7.POOL_PEML_ALAT_DASAR, L2.E7.POOL_KESELAMATAN_DASAR, L2.E7.POOL_ASURANSI_CAR_DASAR, L2.E7.POOL_PENGAMANAN_DASAR, L2.E7.POOL_UJI_MUTU_DASAR, L2.E7.LUAS_LOKASI, L2.E7.PORSI_BERSAMA (= 1).

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 5, 6, dan 10 boleh punya tarif per satuan basisnya, pada harga Desember 2026:
- pool 5 (listrik, air, dan bahan bakar kerja lapangan): tarif per jam × jumlah jam sumber daya semua proyek bulan itu (K-25) × indeks inflasi × (1 + skenario energi);
- pool 6 (pemeliharaan alat milik sendiri): tarif per jam × jumlah jam sumber daya semua proyek × indeks inflasi;
- pool 10 (pengujian mutu dan survei): tarif per rupiah nilai terpasang × jumlah nilai terpasang bulan itu semua proyek (K-13) × indeks inflasi.

Tarif kosong berarti bagian ini nol. Jam sumber daya di sini adalah **seluruh** jam dibutuhkan (termasuk yang disewa), bukan jam milik sendiri.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk pool lapangan tunai (pool 4–10), dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke proyek, tanpa faktor serap: bagian pool 5 dan pool 6 menurut porsi jam sumber daya proyek terhadap jumlah jam sumber daya semua proyek; bagian pool 10 menurut porsi nilai terpasang proyek terhadap jumlah nilai terpasang semua proyek. Bila jumlah basisnya nol, bagian itu nol. Ia menambah overhead lapangan proyek (K-32 butir 5).

Input: L2.E7.POOL_UTIL_LAP_TARIF, L2.E7.POOL_PEML_ALAT_TARIF, L2.E7.POOL_UJI_MUTU_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (untuk pool 5, 6, dan 10: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap.
Input: L2.E7.POOL_VAR_PCT.

**K-31 Faktor serap dan beban kapasitas menganggur.**
- Faktor serap = yang lebih kecil antara 1 dan (utilisasi sumber daya penentu, K-25 ÷ utilisasi kapasitas normal).
- Bagian tetap yang diserap = bagian tetap tiap pool × faktor serap. Bagian tetap yang tidak terserap (jumlah bagian tetap semua pool − jumlah yang diserap) dibebankan sebagai "Beban kapasitas menganggur" di beban pokok penjualan bulan itu, **tidak** ke proyek, sehingga tidak masuk biaya kontrak kumulatif (K-14).
- Pool yang jumlah basisnya nol di bulan itu tidak bisa dibagi ke proyek; (variabel + tetap terserap) pool itu ikut beban kapasitas menganggur.
- Tenaga langsung di bulan tanpa jam orang: bila jam orang total semua proyek (K-27) nol, **seluruh** biaya SDM kelompok LANGSUNG (K-58) × porsi biaya bersama (= 1) ikut beban kapasitas menganggur bulan itu. Bila jam orang total tidak nol, berapa pun kecilnya, tambahan ini nol dan seluruh biaya itu dibagi ke proyek (K-33); sisa waktu tenaga yang tidak terpakai tidak dihitung terpisah.
- Di masukan ini semua basis pool dan jam orang total tidak nol di setiap bulan, jadi kedua tambahan itu nol.

Input: L2.E7.KAP_NORMAL (wajib tidak nol).

**K-32 Urutan dan cara alokasi pool.**
1. Kumpulkan sepuluh pool (K-29; untuk pool 5, 6, dan 10 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke proyek menurut porsi basis proyek itu terhadap jumlah basis semua proyek (lihat tabel K-29).
5. Tambahkan bagian mengikuti kegiatan per proyek (K-29a). Hasilnya **overhead lapangan proyek**.

Tidak ada alokasi bertahap antarpool. Jumlah jam orang, jumlah jam sumber daya, jumlah nilai terpasang, dan jumlah luas area kerja semua proyek tidak nol di setiap bulan masukan ini; bila ada yang nol, K-31 yang berlaku. Proyek yang luas area kerjanya diisi tetap menerima alokasi pool 4 dan 9 walau bulan itu tidak ada volume terpasang.

**K-34 Biaya kontrak per proyek.** Biaya kontrak bulan itu = biaya material terpasang (K-22)
- \+ upah langsung (K-33)
- \+ biaya subkon dan sewa alat (K-24, K-25)
- \+ overhead lapangan proyek (K-32)
- \+ overhead keterlambatan dan biaya mobilisasi dan demobilisasi (K-26).

Biaya kontrak adalah dasar biaya kontrak kumulatif, EAC, dan persentase penyelesaian (K-14), sehingga cara biaya dibagi antarproyek ikut menentukan pendapatan.

**K-36 Biaya langsung yang belum dibebankan ke proyek (varians).** Pada bulan BP nol.
Input (kosong pada bulan BP): L2.E7.BIAYA_GL_BAHAN, L2.E7.BIAYA_GL_UPAH, L2.E7.BIAYA_GL_SUBKON, L2.E7.BIAYA_GL_SEWA, L2.E7.BIAYA_GL_MOBIL, L2.E7.BIAYA_GL_TUNDA, L3.OPS46.BIAYA_GL_PROYEK (mengisi L2.E7.BIAYA_KARTU).

**K-37 Beban pokok penjualan di laporan.** Beban pokok penjualan = jumlah atas semua proyek dari (biaya kontrak, K-34 + beban pemeliharaan, K-19b + beban kerugian kontrak, K-19c)
- \+ beban kapasitas menganggur (K-31, termasuk tenaga langsung di bulan tanpa jam orang; nol di masukan ini)
- \+ varians (nol, K-36)
- \+ beban penurunan nilai persediaan (K-23).

Seluruh biaya kontrak dibebankan pada bulan terjadinya; tidak ada pekerjaan dalam proses. Yang tersisa di neraca hanya persediaan material (K-22). Sebagai kontrol: jumlah overhead lapangan semua proyek + beban kapasitas menganggur **di luar** tenaga langsung tanpa jam orang = jumlah nilai sepuluh pool + bagian mengikuti kegiatan.

---

## F. Beban penjualan

**K-40† Pengiriman.** Engine proyek tidak punya satuan unit terjual, sehingga beban pengiriman lapis umum selalu **nol** di OPS-46, berapa pun ongkos kirim per unit diisi. Isian ini dikosongkan.
Input: L1.8.KIRIM_UNIT.

**K-41† Komisi.** Pendapatan neto kelas pemilik (K-16: pendapatan menurut progres proyek milik kelas itu, bukan termin; ikut negatif bila pendapatannya negatif) × persen komisi kelas itu. Dibayar tunai di bulan yang sama, tanpa PPN masukan dan tanpa utang.
Input: L1.8.KOMISI_PCT.

**K-42 Promosi.** Dasar promosi × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.PROMOSI_DASAR.

**K-43 Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Pengiriman (nol, K-40) + komisi (K-41) + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL + beban kerugian piutang (K-90) + beban tender dan jaminan (K-18, jumlah semua kelas pemilik). Beban tender dan jaminan kena PPN masukan dan masuk utang lain-lain. Tidak ada biaya retur.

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

**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (tenaga lapangan bergaji bulanan), TIDAK_LANGSUNG (mandor, logistik, dan pembantu lapangan), STAF_PABRIK (staf proyek), JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di OPS-46). Kebutuhan tenaga lapangan (K-27) tidak mengubah jumlah orang. Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Setiap item pekerjaan punya basis upah (K-28). Upah harian dan borongan = (jumlah jam orang semua item berbasis JAM, semua proyek (K-27) × tarif jam harian + jumlah atas item berbasis BORONG dari (volume dikerjakan sendiri item itu, K-27 × tarif borongan item itu)) × indeks upah × (1 + skenario upah). Item berbasis BULANAN tidak menimbulkan upah harian; pekerjanya dibayar lewat gaji bulanan kelompok LANGSUNG. Tarif jam harian satu angka untuk semua item. Engine ini tidak punya biaya shift tambahan (K-11a).
Input: L1.9.TARIF_JAM_HARIAN, L3.OPS46.BASIS_UPAH_ITEM, L3.OPS46.TARIF_BORONG_ITEM.

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok. Pada bulan pembayaran THR (nomor bulan kalender 1–12), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54 Bonus.** Sama dengan THR, memakai faktor bonus dan bulan bonus.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55 BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas. Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur. Iuran bagian karyawan dan potongan PPh 21 tidak dimodelkan terpisah. Iuran atas pekerja harian dan borongan tidak dihitung (lingkup model).
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56 Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan borongan bulan itu) × hari gaji belum dibayar ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum (tidak dialokasi ke pabrik) dan bersifat nonkas. Pembayaran pesangon mengurangi liabilitas dan kas. Pengukuran kembali (positif = liabilitas naik) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian dan borongan (K-52, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
- LANGSUNG ke upah langsung per proyek (K-33), lalu ke biaya kontrak (K-34) dan beban pokok penjualan bulan itu;
- TIDAK_LANGSUNG ke pool 1 (K-29);
- STAF_PABRIK ke pool 2 (K-29);
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60 Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil dari register aset (saldo per 31 Des 2026). Nilai ini sama dengan saldo pembuka neraca untuk aset itu.
Input: L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61 Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis. Aset dalam penyelesaian tidak disusutkan. Penyusutan per tujuan:
- PABRIK (alat dan fasilitas lapangan) ke pool penyusutan alat dan fasilitas lapangan (pool 3, K-29), lalu ke biaya kontrak lewat overhead lapangan proyek atau ke beban kapasitas menganggur; tidak ada bagian yang masuk persediaan;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

Jumlah unit sumber daya milik sendiri (K-25) diisi terpisah dan tidak dihitung dari register ini.
Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63† Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran. Pelepasan di register ini tidak mengubah jumlah unit sumber daya di K-25.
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

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead tunai engine) bulan itu × hari akrual ÷ hari kalender. **Overhead tunai engine** = pool lapangan tunai (pool 4–10, bagian dasar dan bagian bertarif, K-29a), tidak lebih. Penerimaan material, subkon, sewa alat, overhead keterlambatan, mobilisasi dan demobilisasi, biaya perbaikan cacat, dan beban tender tidak masuk dasar akrual. Akrual tanpa PPN. Lihat juga K-92: hari akrual dan hari utang lain-lain adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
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

**K-80† PPN keluaran.** Terutang saat uang muka diterima dan saat termin ditagih, **bukan** saat pendapatan diakui. Dasar per kelas pemilik = jumlah atas proyek milik kelas itu dari (uang muka diterima + termin bruto − pelunasan uang muka dari termin) (K-19), dikalikan porsi kena PPN kelas itu. Retensi yang ditahan tidak mengurangi dasar, dan retensi yang ditagih setelah serah terima akhir tidak dikenai PPN lagi. PPN keluaran = jumlah dasar semua kelas × tarif PPN. Hasil pelepasan aset (K-63) tidak dikenai PPN keluaran.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian engine + dasar pembelian non-bahan + belanja modal register aset (K-61). Pembelian engine = jumlah nilai material diterima semua material (K-21) + biaya subkon dan sewa alat semua proyek (K-24, K-25). Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead tunai engine (pool 4–10, K-66) + pengiriman (nol, K-40) + promosi + listing + beban tender dan jaminan (K-18). PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan. Satu porsi berlaku untuk semua jenis pembelian.

Tidak masuk dasar PPN masukan: gaji, upah (termasuk upah harian dan borongan), BPJS, komisi, overhead keterlambatan, biaya mobilisasi dan demobilisasi, biaya perbaikan cacat, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, penyusutan, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96).

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Jadi beban bulanan bisa negatif bila laba kumulatif turun. Koreksi fiskal positif menambah penghasilan kena pajak. Rugi fiskal awal adalah angka tetap untuk setahun.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96); tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86 PPh final.** Tidak ada penghasilan final di OPS-46 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kelas pemilik = dasar piutang kelas itu bulan itu (K-19: termin neto setelah pelunasan uang muka dan retensi ditahan, ditambah retensi yang ditagih) × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Dasarnya **termin, bukan pendapatan**; saldo dihitung ulang tiap bulan, jadi kelas pemilik yang bulan itu tidak punya termin bersaldo nol. Seluruh dasar piutang, termasuk retensi yang ditagih, dikalikan (1 + porsi kena PPN × tarif PPN). Cadangan kerugian kanal = saldo piutang kanal × persen cadangan. Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (disajikan di beban penjualan). Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91† Utang usaha (material, subkon, dan sewa alat).** Saldo = pembelian engine bulan itu (K-81: nilai material diterima + biaya subkon dan sewa alat) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal tidak menimbulkan utang. Overhead keterlambatan, biaya mobilisasi dan demobilisasi, dan biaya perbaikan cacat dibayar tunai bulan itu, tanpa utang.
Input: L1.14.DPO_LAIN.

**K-93† Uang muka.** Uang muka pelanggan (per kanal) dan uang muka pemasok diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Uang muka pelanggan tidak dikenai PPN dalam model. Uang muka kontrak proyek dihitung di K-19, bukan di sini; uang muka pelanggan lapis umum dikosongkan supaya tidak ganda.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Persediaan = jumlah saldo persediaan material semua material (K-22) − jumlah cadangan material usang (K-23). Tidak ada barang dalam proses atau barang jadi; pekerjaan yang sudah diakui pendapatannya tetapi belum ditagih disajikan sebagai aset kontrak (K-19a).

**K-95† Aset modal kerja.** (Piutang dana talangan tidak dipakai di OPS-46; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (aset kontrak, K-19a, + piutang retensi, K-19, semua proyek) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol). **PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96).

**K-96† Liabilitas modal kerja.** Utang usaha (K-91) + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain engine (liabilitas kontrak, K-19a, + saldo uang muka kontrak, K-19, + provisi pemeliharaan, K-19b, + provisi kerugian kontrak, K-19c, semua proyek). Saldo PPN atau PPh yang lebih bayar masuk sebagai angka negatif dan mengurangi pos ini.

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-16)
- − Beban pokok penjualan (K-37)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset register (K-63) + input lain-lain − beban provisi umum (K-67). Engine tidak menambah pos ini di OPS-46 (amortisasi aset pengembangan nol, K-17)
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman + bunga sewa − pendapatan bunga − laba selisih kurs
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap register + penyusutan aset hak guna + amortisasi aset kelolaan engine (nol, K-17), yaitu **seluruh** penyusutan yang terjadi bulan itu. EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap register + aset dalam penyelesaian + aset hak guna + aset tetap kelolaan engine (nol, K-17) + saldo pajak tangguhan neto (**bertanda**, K-85; saldo negatif mengurangi jumlah aset) + kas dibatasi dan nilai wajar derivatif (nol, K-68).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba (rugi) pelepasan aset register (K-63)
  - − kenaikan aset modal kerja (K-95, termasuk persediaan, piutang neto, aset kontrak, piutang retensi, dan biaya dibayar di muka)
  - \+ kenaikan liabilitas modal kerja (K-96, termasuk liabilitas kontrak, uang muka kontrak, provisi pemeliharaan, dan provisi kerugian kontrak)
  - \+ penyesuaian pengukuran kembali imbalan kerja (pos nonkas yang ikut mengubah liabilitas imbalan kerja)
  - − laba selisih kurs nonkas
  - − perubahan nilai wajar derivatif di laba rugi + kas derivatif

  Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal), uang muka kontrak yang diterima, biaya perbaikan cacat, dan pembayaran biaya dibayar di muka berada di operasi.
- **Investasi** = hasil pelepasan aset tetap register − belanja modal register (tanpa PPN). Engine tidak punya arus investasi di OPS-46 (K-17).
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

## O. Engine dan lapis khusus OPS-46 yang tidak memengaruhi laporan
Analisis per proyek, per item, dan per material adalah memo atau subtotal ulang: margin rencana atas RAB dan atas kontrak serta penurunannya, buku pesanan per proyek dan total, penanda kontrak sudah berlaku (menentukan kunci nilai kontrak, K-11; tidak punya nilai rupiah), laju pembakaran buku pesanan, book to bill, kontrak baru bulan ini, selisih harga beli terhadap harga acuan, volume material diterima dan terpasang, persediaan material belum terpasang, beban bahan, subkon dan sewa, dan upah per proyek, indeks biaya per item terhadap anggaran, produktivitas tenaga, kebutuhan tenaga lapangan, laba kotor dan margin kotor per proyek, margin VO, biaya VO tanpa pendapatan, margin akhir dan fade margin, posisi kas proyek, selisih pendapatan dan termin, bagian variabel beban pokok dan overhead variabel per proyek, sumber daya penentu, termin kumulatif, porsi kurva S kumulatif, cek kapasitas, cek jam orang, cek mutasi material, cek termin kumulatif, cek kurva S, cek pipa tender lawan kontrak baru, dan cek alokasi. Pos-pos ini tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`. Beberapa pos memo berupa rasio dan bisa tidak terhitung pada proyek atau item yang bulan itu tidak punya volume, pendapatan, atau VO; hal itu tidak memengaruhi laporan.
**Akun TB baru:** `KAPITALISASI_BIAYA` (pengurang beban, kredit) = upah tidak langsung lapangan dan gaji staf proyek yang dikapitalisasi sebagai pengembangan. Nol di ketiga bulan karena porsi kapitalisasinya kosong (K-17).
**Pos rincian `L2.E7.IDLE`** (arus bulan itu; saldo akun TB `IDLE` adalah jumlah kumulatifnya, debit): beban kapasitas menganggur menurut K-31 = bagian tetap pool yang tidak terserap + isi pool yang basisnya nol + biaya tenaga langsung di bulan tanpa jam orang (dua yang terakhir nol di masukan ini). Tidak termasuk bagian mengikuti kegiatan dan bukan biaya kontrak.
**Hubungan kontrol TB.** Debit positif, kredit negatif. Akun laba rugi mulai dari nol dan bersifat kumulatif sejak Januari; akun neraca adalah saldo akhir bulan, dengan `SALDO_LABA` sudah memuat laba berjalan. Jumlah semua akun neraca nol di setiap bulan. Jumlah semua akun laba rugi = minus laba bersih kumulatif sejak Januari (K-100) **ditambah** saldo `IDLE`. `IDLE` satu-satunya akun reklasifikasi di paket ini: biayanya sudah tercatat di akun gaji, penyusutan, dan overhead, lalu dicatat sekali lagi tanpa akun lawan.
Pembanding aktual (aset dan liabilitas kontrak, pendapatan, pemakaian material, upah langsung, dan biaya langsung menurut buku besar; biaya menurut kartu biaya proyek; volume selesai dan progres menurut opname) kosong pada bulan BP, dan cek yang merujuknya tidak dinilai.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L2.E7.ASET_KONTRAK_GL, L2.E7.LIAB_KONTRAK_GL, L2.E7.PDPT_GL, L2.E7.PAKAI_GL, L3.OPS46.VOL_SELESAI_AKTUAL, L3.OPS46.PROGRES_OPNAME, dan pembanding biaya di K-36.
Saldo awal: buku pesanan total (L3.OPS46.BUKU_PESANAN_TOTAL) diisi sebesar jumlah buku pesanan pembuka semua proyek (L2.E7.BUKU_PESANAN); keduanya dipakai pos memo, dan saldo per proyek juga menentukan apakah nilai kontrak dari anggaran sudah terkunci (K-11).

---

## P. Anggota dimensi dan syarat skenario

**Anggota dimensi engine** (ditulis di `anggota.csv` dengan lingkup `E7`; daftar ini mengisi L2.E7.PROYEK, L2.E7.ITEM, L2.E7.KANAL, L2.E7.BAHAN, L2.E7.SUMBER, L2.E7.POOL dan menggantikan daftar di L3.OPS46.PROYEK, L3.OPS46.ITEM, L3.OPS46.KANAL, L3.OPS46.BAHAN, L3.OPS46.SUMBER):
- proyek `r`: `gedung dan perumahan`, `sipil jalan dan jembatan`, `MEP dan interior`, `design and build`;
- item pekerjaan `i`: `persiapan dan tanah`, `pondasi dan struktur`, `arsitektur dan finishing`, `mekanikal dan elektrikal`, `pekerjaan luar dan sipil`;
- kelas pemilik `c`: `pemilik swasta`, `pemilik pemerintah`, `pengembang properti`, `kontraktor utama pemberi subkon`;
- material `m`: `semen dan beton siap pakai`, `baja tulangan`, `kayu dan bekisting`, `bata dan blok`, `keramik dan lapisan akhir`, `kabel dan pipa`, `aspal dan agregat`, `cat dan pelapis`;
- sumber daya `s`: `alat gali dan angkut`, `alat angkat`, `perancah dan bekisting`, `regu tukang`;
- pool `g`, **wajib sepuluh dan berurutan** seperti tabel K-29: `sdm tidak langsung`, `staf proyek`, `penyusutan alat`, `kantor lapangan`, `utilitas lapangan`, `pemeliharaan alat`, `keselamatan kerja`, `asuransi konstruksi`, `pengamanan lokasi`, `uji mutu`. Porsi variabel pool (K-30) diisi menurut nama ini.

**Atribut dan isian teks yang wajib:**
- kelas pemilik tiap proyek: atribut anggota proyek di `anggota.csv` dengan kunci `L3.OPS46.PEMILIK_PROYEK` dan nilai **nama kelas pemilik persis** seperti daftar di atas (mis. `L3.OPS46.PEMILIK_PROYEK=pemilik swasta`). Setiap proyek wajib punya satu kelas pemilik; proyek tanpa kelas pemilik tidak masuk pendapatan, piutang, dan PPN mana pun;
- basis upah tiap item: atribut anggota item di `anggota.csv` dengan kunci `L3.OPS46.BASIS_UPAH_ITEM` dan nilai `JAM`, `BORONG`, atau `BULANAN`;
- kunci dan nilai atribut wajib persis; jangan ditulis juga di `isian.csv`;
- bulan kontrak ditandatangani dan bulan serah terima akhir: ditulis di `isian.csv` (id L3.OPS46.BULAN_TANDA_KONTRAK dan L3.OPS46.BULAN_SERAH_TERIMA_AKHIR, indeks proyek, periode `*`) dengan format `YYYY-MM`. Kontrak yang ditandatangani sebelum Januari 2027 ditulis dengan bulan sebenarnya (mis. `2026-09`) sehingga tidak ada uang muka diterima di horizon; proyek yang serah terima akhirnya di luar horizon ditulis dengan bulan sebenarnya atau dikosongkan.

**Nama yang wajib persis** (dirujuk rumus engine):
- kelompok SDM `k` (lingkup `L1`): `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM`;
- tujuan `u` (lingkup `L1`): `PABRIK`, `JUAL`, `UMUM`;
- nilai basis upah: `JAM`, `BORONG`, `BULANAN`.

Nama proyek, item, material, sumber daya, dan pool tidak dirujuk rumus, tetapi pakai nama di atas supaya seragam. Dimensi lapis umum lain mengikuti pola `PRD-03/masukan/anggota.csv`. Kelas pemilik `c` dipakai bersama lapis umum (piutang, porsi kena PPN, uang muka pelanggan, komisi, listing).

**Pembagi yang wajib tidak nol** (bila nol, mesin memberi galat, bukan nol):
- (1 − markup penawaran) di setiap proyek (K-11);
- jumlah anggaran biaya langsung semua item di setiap proyek (K-12) dan nilai kontrak awal di setiap proyek;
- anggaran biaya langsung termasuk VO di setiap proyek (K-13): setiap proyek dalam daftar wajib punya volume take-off dan biaya langsung anggaran per satuan item lebih dari nol, juga proyek yang belum mulai atau sudah selesai;
- stok akhir bulan lalu + jumlah diterima untuk **setiap** material di setiap bulan (K-22): setiap material wajib punya stok awal lebih dari nol atau penerimaan lebih dari nol;
- jam tersedia setiap sumber daya (K-25): unit milik sendiri, shift per hari, dan jam per shift lebih dari nol dan waktu henti di bawah 1 untuk **keempat** sumber daya, juga yang sebagian besar disewa;
- utilisasi kapasitas normal (K-31);
- hari kerja × jam efektif per orang per hari, dan hari orang per satuan item di setiap item (pos memo K-27).

EAC nol tidak menimbulkan galat (K-14). Jumlah jam orang, jumlah jam sumber daya, jumlah nilai terpasang bulan itu, dan jumlah luas area kerja semua proyek yang nol juga tidak menimbulkan galat (K-31 sampai K-33), tetapi skenario ini tetap menjaga keempatnya tidak nol di setiap bulan.

**Syarat skenario** (supaya kunci menguji semua kebijakan di atas):
1. Tiga bulan, Januari sampai Maret 2027, semua berstatus BP. Empat proyek, lima item, empat kelas pemilik, delapan material, empat sumber daya, sepuluh pool. Hari libur (L1.1.HARI_LIBUR) tidak nol di setiap bulan. Paling sedikit dua kelas pemilik punya proyek, dengan hari piutang berbeda.
2. Proyek: (a) paling sedikit satu proyek **sedang berjalan** sejak sebelum horizon, dengan saldo awal kumulatif tidak nol (nilai terpasang, biaya kontrak, pendapatan, termin, posisi neto kontrak); (b) paling sedikit satu proyek **baru** yang kontraknya ditandatangani pada Januari atau Februari 2027 dengan porsi uang muka tidak nol dan seluruh saldo awalnya nol; (c) paling sedikit satu proyek memakai **nilai kontrak langsung** (K-11) dan paling sedikit dua proyek memakai RAB dengan markup dan potongan negosiasi tidak nol; (d) paling sedikit satu proyek yang **bulan serah terima akhirnya** Februari atau Maret 2027, dengan saldo awal piutang retensi tidak nol **dan** porsi termin tidak nol pada bulan serah terima itu.
3. Anggaran: anggaran overhead lapangan tidak nol di setiap proyek; harga upah dan harga alat per satuan item berbeda antarproyek di paling sedikit satu item. Semua isian K-10 dan K-11 sama untuk ketiga bulan.
4. VO: volume VO tidak nol di paling sedikit dua bulan pada satu proyek (supaya kumulatifnya teruji). Di paling sedikit satu sel harga VO dikosongkan (memakai harga kontrak, pada proyek ber-RAB) dan di paling sedikit satu sel lain harga VO diisi berbeda dari harga kontrak. Porsi VO sah di antara 0 dan 1 di paling sedikit satu proyek dan bulan yang ada VO-nya. Paling sedikit satu proyek punya saldo awal VO sah kumulatif dan volume VO kumulatif tidak nol.
5. Progres: porsi kurva S berbeda antarbulan dan antaritem; paling sedikit satu proyek punya bulan tanpa volume terpasang tetapi luas area kerjanya tidak nol. Persen kenaikan biaya sisa pekerjaan tidak nol di paling sedikit satu proyek.
6. Kerugian kontrak: di paling sedikit satu proyek EAC melebihi nilai kontrak efektif pada paling sedikit dua bulan dengan persentase penyelesaian di bawah 1 (beban kerugian tidak nol), dan saldo awal provisi kerugian proyek itu tidak nol. Di proyek lain EAC di bawah nilai kontrak efektif.
7. Termin: porsi termin tidak nol di paling sedikit tiga proyek dan nol di paling sedikit satu bulan pada satu proyek. Paling sedikit satu proyek berakhir dengan aset kontrak dan paling sedikit satu proyek dengan liabilitas kontrak; bila bisa, satu proyek berpindah tanda dalam horizon.
8. Uang muka: pada paling sedikit satu proyek dan bulan, batas saldo **mengikat** (saldo uang muka bulan lalu + uang muka diterima lebih kecil dari termin bruto × porsi uang muka), mis. proyek berjalan dengan saldo awal uang muka kecil; pada proyek lain batas itu tidak mengikat.
9. Retensi: porsi retensi tidak nol di semua proyek yang bertermin.
10. Pemeliharaan: porsi biaya pemeliharaan tidak nol di paling sedikit dua proyek; jumlah cacat dan biaya per cacat tidak nol di paling sedikit satu proyek dan bulan; saldo awal provisi pemeliharaan tidak nol di proyek itu.
11. Material: setiap material dipakai di paling sedikit satu item (koefisien tidak nol), dan pemakaian tiap material berbeda antarbulan. Persen waste tidak nol untuk paling sedikit dua material dan nol untuk paling sedikit satu. Hari stok tidak nol. Harga beli bulan itu **berbeda** dari harga acuan anggaran dan dari biaya per satuan saldo awal, sehingga harga rata-rata berbeda dari harga beli. Untuk paling sedikit satu material pada satu bulan, stok awal melebihi pemakaian + target stok sehingga jumlah diterima nol (batas minimal nol teruji).
12. Material usang: porsi usang tidak nol untuk paling sedikit satu material, dengan saldo awal cadangannya tidak nol dan tidak sama dengan saldo awal persediaan × porsi (supaya beban Januari tidak nol).
13. Subkon: porsi disubkonkan di antara 0 dan 1 di paling sedikit dua sel dengan harga opname tidak nol, pada item yang berbasis JAM atau BORONG.
14. Sumber daya: jam sumber daya per satuan item tidak nol untuk setiap sumber daya di paling sedikit satu item bervolume. Waktu henti tidak nol di paling sedikit satu sumber daya. Porsi jam disewa di antara 0 dan 1 dengan tarif sewa tidak nol di paling sedikit satu sumber daya, **termasuk** sumber daya yang utilisasinya terbesar di paling sedikit satu bulan. Shift per hari lebih dari 1 di paling sedikit satu sumber daya.
15. Faktor serap di bawah 1 di paling sedikit satu bulan (beban kapasitas menganggur tidak nol); bila bisa, sama dengan 1 di satu bulan lain.
16. Upah: paling sedikit satu item berbasis JAM, satu BORONG, dan satu BULANAN, masing-masing dengan jam orang tidak nol; tarif jam harian dan tarif borongan tidak nol; hari orang per satuan item tidak nol di semua item. Jumlah orang kelompok LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK tidak nol.
17. Tarif pool: tarif listrik, air, dan bahan bakar kerja lapangan diisi di semua bulan; tarif pemeliharaan alat diisi di paling sedikit satu bulan dan dikosongkan di paling sedikit satu bulan; tarif pengujian mutu diisi di paling sedikit dua bulan. Dasar ketujuh pool tunai tidak nol. Porsi variabel diisi untuk pool SEMI (1, 5, 6, 10) dan kosong untuk pool TETAP.
18. Basis alokasi: luas area kerja tidak nol di paling sedikit tiga proyek, dan porsi luas, porsi jam orang, porsi jam sumber daya, dan porsi nilai terpasang antarproyek saling berbeda.
19. Keterlambatan dan mobilisasi: minggu keterlambatan dan biaya per minggu tidak nol di paling sedikit satu proyek dan bulan; biaya mobilisasi dan demobilisasi tidak nol di paling sedikit satu proyek dan bulan.
20. Tender: nilai penawaran dikirim, nilai tender dilewati, tingkat menang, tarif telaah, dan tarif jaminan tidak nol di paling sedikit satu kelas pemilik.
21. Inflasi dan kenaikan upah tidak nol di paling sedikit satu bulan (K-07), supaya pos yang diindeks berbeda dari yang tidak.
22. Porsi biaya bersama engine = 1. Blok K-17 kosong. Ongkos kirim per unit (K-40) dan uang muka pelanggan lapis umum (K-93) kosong. Komisi lapis umum (K-41) boleh diisi atau kosong.
23. Semua input skenario (L1.17) kosong. Neraca pembuka seimbang, termasuk persediaan material dan cadangan usangnya, aset kontrak, piutang retensi, liabilitas kontrak, uang muka kontrak, provisi pemeliharaan, dan provisi kerugian kontrak; saldo awal Rp persediaan dan stok material konsisten (biaya per satuan awal wajar); aset kontrak dan liabilitas kontrak pembuka selaras dengan posisi neto kontrak pembuka (K-19a). Alat milik sendiri di register aset (K-60) bertujuan PABRIK.
24. Saldo PPN dan utang PPh boleh menjadi lebih bayar (negatif); perlakuannya di K-82, K-84, K-95, dan K-96. Bila terjadi, tulis di KUNCI.md.
