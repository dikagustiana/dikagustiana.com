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
