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
