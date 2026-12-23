## B. Penjualan dan pendapatan

**K-10 Pengakuan pendapatan dan volume jual.** Pendapatan diakui pada bulan barang dikirim ke pelanggan (kendali beralih saat penyerahan). Untuk garmen CMT, yang dijual adalah jasa jahit: kain titipan pembeli tidak pernah menjadi milik perusahaan, tidak masuk persediaan, dan tidak masuk pendapatan; yang diakui hanya ongkos jahit per pcs pada bulan pcs jadi dikirim. Tidak ada pendapatan diterima di muka, konsinyasi, atau kontrak menurut progres.
- Volume jual per produk × kanal (pcs untuk garmen, meter untuk kain jadi) diisi langsung per bulan. Pasangan yang tidak diisi bernilai nol (tujuh pasangan berpenjualan: garmen FOB atasan dan garmen FOB bawahan ke pembeli merek FOB dan ke ritel dan daring; garmen CMT ke pembeli CMT; kain jadi ke distributor kain dan ke ritel dan daring).
- Volume jual setelah skenario = volume jual × (1 + skenario volume). Angka inilah yang dipakai di semua kebijakan berikut (pendapatan, pengiriman K-40, target stok K-23).
- Pendapatan kotor = volume jual setelah skenario × harga setelah skenario (K-10a).

Input: L2.E2.VOL_JUAL (diisi langsung; tidak ada pengisi lapis khusus).

**K-10a Harga per produk × kanal.** Harga per unit diisi langsung per produk × kanal, tanpa PPN, tidak diindeks, sama untuk ketiga bulan: harga FOB per pcs untuk garmen FOB, ongkos jahit per pcs untuk garmen CMT, harga per meter untuk kain jadi. Harga hanya diisi untuk tujuh pasangan berpenjualan; pasangan lain bernilai nol. Harga setelah skenario = harga × (1 + skenario harga).
Input: L3.PRD21.HARGA_FOB_CMT (mengisi L2.E2.HARGA; jangan mengisi L2.E2.HARGA).

**K-11 Potongan dagang.** Persen dari pendapatan kotor, sama untuk semua produk di satu kanal, dipotong di faktur. Mengurangi pendapatan dan dasar PPN. Kanal pembeli CMT tanpa potongan.
Input: L3.PRD21.DISKON_KANAL (mengisi L2.E2.DISKON_PCT; jangan mengisi L2.E2.DISKON_PCT).

**K-12 Klaim kelebihan konsumsi kain (CMT).** Pembeli CMT memotong tagihan bila pabrik memakai kain titipan melebihi jatah. Persen klaim per produk × kanal = max(0; konsumsi kain per pcs − jatah kain per pcs) × harga kain pembeli per meter ÷ harga setelah skenario produk × kanal itu (K-10a); bila harga itu nol, persen klaim nol. Klaim = pendapatan kotor × persen klaim (dari pendapatan kotor, bukan dari pendapatan setelah potongan). Klaim mengurangi pendapatan dan dasar PPN pada bulan penjualan.
Di masukan ini konsumsi, jatah, dan harga kain pembeli hanya diisi untuk garmen CMT: (1,33 − 1,30) × 30.000 ÷ 25.000 = 3,6% dari ongkos jahit ke pembeli CMT. Produk lain klaimnya nol. Karena harga pembagi sudah memuat skenario harga, nilai klaim dalam rupiah per pcs (0,03 m × 30.000) tidak berubah oleh skenario harga.
Input: L3.PRD21.KONSUMSI_CMT, L3.PRD21.JATAH_KAIN, L3.PRD21.HARGA_KAIN_PEMBELI (hasilnya mengisi L2.E2.KLAIM_PCT; jangan mengisi L2.E2.KLAIM_PCT).

**K-13 Retur penjualan.** Retur = persen retur produk × kanal × (pendapatan kotor − potongan dagang), diakui pada bulan penjualan, mengurangi pendapatan dan dasar PPN bulan itu. Barang retur **tidak** kembali ke persediaan; beban pokok tetap dihitung dari volume yang dikirim. Tidak ada biaya tarik atau musnah retur di paket ini (beban penjualan khusus engine kosong).
Input: L3.PRD21.RETUR_KANAL (mengisi L2.E2.RETUR_PCT; jangan mengisi L2.E2.RETUR_PCT), L2.E2.BEBAN_JUAL_LAIN (kosong).

**K-14 Pendapatan neto.** Per produk × kanal = kotor − potongan − klaim − retur. Inilah dasar piutang (K-90), PPN keluaran (K-80), dan komisi (K-41).

**K-15 Penjualan afal dan reject.** Unit reject total produk bulan itu = input produksi (K-21a) − volume produksi (K-23); ini jumlah reject di semua stasiun yang dilewati, termasuk uji dan kemas. Porsi rework (K-25) **tidak** mengurangi unit reject ini. Sebagian reject (porsi afal terjual) dijual dengan harga bersih afal per unit:
penjualan afal produk = unit reject total × porsi afal terjual × harga bersih afal.
Hasilnya diakui sebagai pendapatan "produk sampingan" pada bulan yang sama, dianggap tunai (tanpa piutang), dan dikenai PPN keluaran penuh pada tarif umum. Biaya reject tidak dipisah: seluruh biaya produksi dibebankan ke unit bagus (K-35). Harga afal tidak diindeks dan tidak terkena skenario harga. Garmen CMT tidak punya porsi afal terjual dan harga afal (reject jasa jahit milik pembeli), jadi penjualan afalnya nol.
Input: L3.PRD21.AFAL_JUAL_PCT (mengisi L2.E2.GRADE2_PCT), L3.PRD21.NRV_AFAL (mengisi L2.E2.NRV_GRADE2); jangan mengisi kedua baris engine itu.

**K-16 Pendapatan total.** Pendapatan bersih di laporan = jumlah pendapatan neto semua produk dan kanal + penjualan afal semua produk. Tidak ada kanal internal (eliminasi nol).
Input: L2.E2.PORSI_INTERNAL (kosong).

**K-17 Blok yang tidak dipakai paket ini.** Semua input blok berikut kosong, sehingga blok netral (tidak menghasilkan angka). Bila diisi, maknanya:
- liabilitas rabat dan retur terutang (hari rabat terutang, hari retur terutang) dengan tagihan bruto pasangannya, dan aset hak pengembalian barang (porsi barang retur dipulihkan pada biaya pokok): kosong;
- garansi produk (persen pendapatan neto, nilai per unit terjual, porsi saldo provisi dipakai per bulan) ke beban pokok dan provisi garansi: kosong;
- royalti (persen pendapatan neto, royalti minimum per bulan, hari bayar): kosong;
- PPnBM (tarif, hari setor) dengan utang dan piutang PPnBM: kosong;
- cukai, pita, pajak rokok, dan jaminan penundaannya; PPN hasil tembakau atas harga eceran: kosong;
- cadangan penurunan nilai barang jadi ke nilai bersih terealisasi per unit, dan cadangan usang bahan dan barang jadi (persen saldo): kosong;
- kapitalisasi biaya pengembangan dari pool SDM pabrik (porsi dikapitalisasi, masa amortisasi, sisa masa saldo awal): kosong, jadi pool 1 dan 2 seluruhnya tetap di overhead (K-29);
- penghapusan barang jadi di gudang (persen dari stok awal): kosong, jadi unit dihapus dan afkir nol (K-23, K-35);
- tarif borongan khusus per produk (K-33): kosong;
- harga bahan dalam USD (K-26): kosong;
- kemasan lain lapis khusus (penanda kelompok kemasan dan pemakaian kemasan lain per unit keluar): kosong; tidak ada bahan bertanda kemasan lain, sehingga resep dan basis pakai semua bahan tetap mengikuti K-24 dan K-25.

Dipakai di paket ini, bukan blok netral: rute produk (K-21), rework (K-25), bahan berbasis proses dengan stasiun titik pakai (K-25), shift tambahan (K-22a), tarif pool mengikuti kegiatan (K-29a), dan klaim CMT (K-12).
Input: L2.E2.HARI_LIAB_DISKON, L2.E2.HARI_LIAB_RETUR, L2.E2.HAK_KEMBALI_PCT, L2.E2.GARANSI_PCT, L2.E2.GARANSI_UNIT, L2.E2.GARANSI_PAKAI_PCT, L2.E2.ROYALTI_PCT, L2.E2.ROYALTI_MIN, L2.E2.HARI_BAYAR_ROYALTI, L2.E2.PPNBM_TARIF, L2.E2.HARI_SETOR_PPNBM, L2.E2.PUNGUT_TARIF, L2.E2.PUNGUT_PAJAK_PCT, L2.E2.PUNGUT_PORSI_KELUAR, L2.E2.PUNGUT_RUSAK_PCT, L2.E2.PUNGUT_DIO_PITA, L2.E2.PUNGUT_TUNDA_PCT, L2.E2.PUNGUT_HARI_TUNDA, L2.E2.PUNGUT_JAMINAN_PCT, L2.E2.PUNGUT_REFUND_PCT, L2.E2.PPN_HT_HJE, L2.E2.PPN_HT_TARIF, L2.E2.CAD_NRV_UNIT, L2.E2.USANG_BAHAN_PCT, L2.E2.USANG_JADI_PCT, L2.E2.PORSI_KAPITAL, L2.E2.MASA_AMORT_PENGEMBANGAN, L2.E2.SISA_MASA_PENGEMBANGAN_AWAL, L2.E2.PENGHAPUSAN_PCT, L2.E2.TARIF_BORONG_PRODUK, L3.PRD21.KELOMPOK_KEMASAN, L3.PRD21.KEMASAN_LAIN_UNIT.

---

## C. Kapasitas, rute, dan rencana produksi

**K-20 Jam tersedia (shift dasar).** Jam kerja kotor stasiun = hari kerja (K-05) × jumlah shift × jam efektif per shift × jumlah lini. Persen henti stasiun = henti lain + (jam per setup × jumlah setup per bulan) ÷ jam kerja kotor; bila jam kerja kotor nol, bagian setup nol. Jam tersedia = jam kerja kotor × (1 − persen henti). Uji dan kemas tidak punya setup (bagian setup nol).
Kapasitas nominal per jam, operator per lini, dan jumlah pekerja harian hanya dipakai pembanding kapasitas dan cek jumlah orang (memo, O.1; tidak memengaruhi laporan).
Input: L3.PRD21.LINI_L3 (mengisi L2.E2.LINI), L3.PRD21.SHIFT_L3 (mengisi L2.E2.SHIFT), L3.PRD21.JAM_SHIFT_L3 (mengisi L2.E2.JAM_SHIFT), L3.PRD21.HENTI_LAIN_PCT, L3.PRD21.SETUP_JAM, L3.PRD21.SETUP_KALI (ketiganya mengisi L2.E2.HENTI_PCT; jangan mengisi L2.E2.LINI, L2.E2.SHIFT, L2.E2.JAM_SHIFT, L2.E2.HENTI_PCT). Memo: L3.PRD21.KAP_JAM_L3 (mengisi L2.E2.KAP_JAM), L3.PRD21.ORANG_LINI (mengisi L2.E2.ORANG_PER_LINI), L2.E2.HC_HARIAN.

**K-21 Urutan stasiun dan rute produk.** Enam stasiun, berurutan menurut daftar anggota (bagian P): potong, jahit, washing dan finishing, tenun atau rajut, celup kain, uji dan kemas. Satu daftar berlaku untuk semua produk; urutan daftar hanya dipakai untuk faktor hilir (K-21a), jadi bahwa tenun atau rajut ada sesudah washing di daftar tidak mengubah hitungan kain jadi. Sel produk × stasiun yang ditandai "tidak lewat" (nilai `YA`) berarti produk itu tidak melewati stasiun itu. Rute di paket ini:
- garmen FOB atasan dan garmen FOB bawahan: potong → jahit → washing dan finishing → uji dan kemas;
- garmen CMT: jahit → washing dan finishing → uji dan kemas;
- kain jadi: tenun atau rajut → celup kain → uji dan kemas.

Input: L2.E2.TIDAK_LEWAT.

**K-21a Alur unit antarstasiun dan reject.** Persen reject suatu stasiun adalah persen dari unit yang **masuk** stasiun itu. Untuk produk p:
- Faktor hilir stasiun s = hasil kali (1 − reject) atas stasiun **yang dilewati** p, dari s sampai stasiun terakhir dalam daftar. Reject stasiun yang tidak dilewati diabaikan (faktor 1). Reject yang tidak diisi bernilai nol (mis. garmen CMT di washing dan finishing).
- Unit masuk stasiun s = volume produksi (K-23) ÷ faktor hilir s, bila p melewati s; nol bila tidak.
- Unit keluar stasiun = unit masuk × (1 − reject stasiun). Unit keluar stasiun terakhir yang dilewati = volume produksi.
- **Input produksi** produk = volume produksi ÷ faktor hilir stasiun pertama dalam daftar = volume produksi ÷ hasil kali (1 − reject) semua stasiun yang dilewati. Nilainya sama dengan unit masuk stasiun pertama yang dilewati produk itu.
- Unit boleh pecahan; tidak ada pembulatan. Rework (K-25) tidak mengubah alur unit ini.

Input: L3.PRD21.REJECT_STASIUN (mengisi L2.E2.REJECT_PCT; jangan mengisi L2.E2.REJECT_PCT).

**K-22 Jam mesin, jam orang, utilisasi.** Jam mesin stasiun = jumlah atas produk dari unit **masuk** stasiun × jam mesin per unit masuk. Jam orang dihitung dengan cara yang sama memakai jam orang per unit masuk, yang ditentukan golongan stasiun (atribut golongan stasiun, bagian P):
- golongan JAHIT (stasiun jahit): jam orang per pcs = SAM (jam per pcs) ÷ efisiensi lini produk itu; bila efisiensi lini kosong, nol (kain jadi tidak dijahit);
- golongan LAIN (lima stasiun lain): jam orang per unit diisi langsung per produk × stasiun dari studi waktu; kosong berarti nol.

Utilisasi stasiun = jam mesin ÷ jam tersedia **shift dasar** (K-20), nol bila jam tersedia nol; nilainya boleh di atas 1. Utilisasi penentu = utilisasi tertinggi di antara keenam stasiun (titik sempit). Jam mesin dan jam orang **per produk** = jumlah atas semua stasiun.
Input: L3.PRD21.JAM_MESIN_STD (mengisi L2.E2.JAM_MESIN_UNIT), L3.PRD21.SAM_JAM, L3.PRD21.EFISIENSI_LINI, L3.PRD21.JAM_ORANG_LAIN, L3.PRD21.GRUP_STASIUN (keempatnya mengisi L2.E2.JAM_ORANG_UNIT); jangan mengisi L2.E2.JAM_MESIN_UNIT dan L2.E2.JAM_ORANG_UNIT.

**K-22a Shift tambahan.** Stasiun boleh punya shift cadangan. Di paket ini hanya jahit yang punya shift cadangan (satu), dengan biaya 180 juta per shift per bulan pada tingkat upah Desember 2026.
- Jam mesin satu shift = hari kerja × jam efektif per shift × jumlah lini × (1 − persen henti stasiun, K-20).
- Kekurangan jam = max(0; jam mesin dibutuhkan − jam tersedia shift dasar).
- Shift tambahan yang dibuka = min(shift cadangan; kekurangan jam ÷ jam mesin satu shift, **dibulatkan ke atas ke bilangan bulat**). Bila shift cadangan kosong atau jam satu shift nol, tidak ada shift dibuka.
- Biaya shift tambahan stasiun = shift dibuka × biaya per shift per bulan × indeks upah × (1 + skenario upah). Biaya ini melompat saat shift dibuka; tidak bergantung pada berapa jam yang benar-benar kurang.
- Biaya ini **tidak** termasuk upah harian dan borongan engine (K-33 bagian 1); ia ditambahkan sesudahnya pada angka upah harian dan borongan yang dikirim ke lapis umum (K-38, K-52). Ia ikut dasar utang gaji (K-56), tidak menambah dasar BPJS, dan dibebankan ke produk menurut K-33 bagian 2.
- Shift tambahan **tidak** mengubah utilisasi (K-22) dan faktor serap (K-31). Jam tersedia termasuk shift tambahan, jam orang tersedia termasuk shift tambahan, dan kebutuhan operator termasuk shift tambahan hanya dipakai cek kapasitas dan cek jumlah orang (O.1).

Input: L2.E2.SHIFT_CADANGAN, L2.E2.BIAYA_SHIFT_DASAR.

**K-23 Rencana barang jadi.** Untuk tiap produk (pcs atau meter):
- Target stok akhir barang jadi = volume jual produk bulan berikut (semua kanal, K-10, K-03) × hari stok barang jadi ÷ hari kalender **bulan itu**.
- Unit dihapus di gudang = stok awal × persen penghapusan; persen ini kosong di paket ini, jadi nol (K-17).
- Volume produksi (unit bagus) = volume jual + target stok akhir + unit dihapus (nol) − stok awal, minimal nol.
- Stok akhir = stok awal + produksi − jual − dihapus (nol). Stok awal Januari = saldo pembuka.

Input: L3.PRD21.HARI_FG (mengisi L2.E2.DIO_JADI; jangan mengisi L2.E2.DIO_JADI), L2.E2.PENGHAPUSAN_PCT (kosong).
Saldo awal: L2.E2.STOK_JADI_UNIT.

---

## D. Bahan dan energi

**K-24 Resep per unit.** Angka resep per produk × bahan diisi dari lapis khusus:
- kain utama (meter per pcs) = meter kain per pcs standar ÷ efisiensi marker; bila efisiensi marker kosong, nol. Hanya garmen FOB atasan (1,05 ÷ 0,84 = 1,25 m) dan garmen FOB bawahan (1,20 ÷ 0,86) yang memakai kain utama sendiri; garmen CMT memakai kain titipan pembeli dan kain jadi dibuat dari benang, jadi keduanya nol;
- benang (kg per meter) = benang per meter kain, hanya diisi untuk kain jadi (0,16 kg per meter);
- aksesori (satuan per pcs) = aksesori per pcs, hanya diisi untuk garmen FOB atasan dan bawahan; aksesori garmen CMT dipasok pembeli (nol);
- zat warna dan kimia (kg per unit) = kimia per unit × (1 + porsi celup ulang); porsi celup ulang hanya diisi untuk garmen FOB bawahan dan kain jadi;
- karton dan kemasan (kemasan per unit) = 1 ÷ isi per kemasan bila isinya tidak nol, selain itu nol. Untuk garmen isinya pcs per karton; untuk kain jadi isinya meter per gulungan (80), jadi kain jadi memakai 1/80 kemasan per meter.

Bahan tanpa angka untuk suatu produk bernilai nol. Blok kemasan lain netral (K-17). Resep ini dipakai untuk pemakaian (K-25).
Input: L3.PRD21.METER_PCS_STD, L3.PRD21.MARKER_EFF, L3.PRD21.BENANG_METER, L3.PRD21.AKSESORI_PCS, L3.PRD21.KIMIA_UNIT, L3.PRD21.ULANG_CELUP_PCT, L3.PRD21.PCS_PER_KARTON (semuanya mengisi L2.E2.RESEP; jangan mengisi L2.E2.RESEP).

**K-25 Pemakaian bahan menurut basis pakai dan rework.** Tiap bahan punya basis pakai:
- **MASUK** (bahan yang ikut unit masuk proses): input produksi (K-21a) × (1 − porsi rework produk) × resep. Porsi rework adalah porsi yang menggantikan bahan baru (lapis khusus menyebutnya porsi pcs reject yang diperbaiki dan dipakai ulang); dalam hitungan porsi ini dikalikan ke **seluruh** input produksi, bukan hanya ke unit reject. Rework mengurangi pemakaian bahan MASUK saja, dan tidak mengubah alur unit, jam, reject, afal, maupun bahan PROSES dan BAGUS;
- **PROSES** (bahan yang dipakai di stasiun titik pakai): jumlah unit **keluar** stasiun bertanda titik pakai × resep, tanpa rework. Titik pakai di paket ini: washing dan finishing **dan** celup kain. Karena unit keluar stasiun yang tidak dilewati nol, garmen memakai zat warna menurut keluaran washing dan finishing, kain jadi menurut keluaran celup kain;
- **BAGUS** (bahan yang mengikuti unit bagus): volume produksi (K-23) × resep, tanpa rework.

Basis lain atau kosong diperlakukan seperti MASUK. Pemakaian rencana produk × bahan = pemakaian menurut basis × (1 + selisih pemakaian bahan itu). Pemakaian per bahan = jumlah atas produk.
Di paket ini: kain utama dan benang berbasis MASUK; zat warna dan kimia berbasis PROSES; aksesori dan karton dan kemasan berbasis BAGUS. Porsi rework: 30% untuk ketiga garmen, 10% untuk kain jadi. Contoh: pemakaian kain utama garmen FOB atasan = input produksi × 0,70 × 1,25 × 1,015.
Input: L2.E2.BASIS_PAKAI, L2.E2.STASIUN_PROSES, L3.PRD21.REWORK_L3 (mengisi L2.E2.REWORK_PCT), L3.PRD21.SELISIH_PAKAI_STD (mengisi L2.E2.SELISIH_PAKAI); jangan mengisi L2.E2.REWORK_PCT dan L2.E2.SELISIH_PAKAI.

**K-26 Harga landed dan pembelian bahan.**
- Harga landed per satuan **diterima** = (harga pesanan beli × (1 − porsi lot ditolak atau dipotong) + ongkos angkut masuk per satuan) ÷ (1 − susut terima). Bila susut terima = 100%, harga landed nol. Harga pesanan dan ongkos angkut tidak diindeks inflasi. Harga pesanan kain utama dan benang berbeda per bulan (isian berperiode); bahan lain sama tiap bulan. Zat warna dan kimia tanpa potongan lot; karton dan kemasan tanpa potongan lot dan tanpa susut.
- Harga bahan = (harga landed + harga USD × kurs) × (1 + skenario bahan). Harga tanpa PPN.
- Target stok akhir bahan (satuan) = pemakaian bahan bulan berikut (K-03) × hari stok bahan ÷ hari kalender bulan itu.
- Pembelian (satuan) = pemakaian + target stok akhir − stok awal, minimal nol. Pembelian (Rp) = pembelian satuan × harga bahan.

Input: L3.PRD21.HARGA_PO, L3.PRD21.POTONGAN_LOT, L3.PRD21.ONGKOS_ANGKUT, L3.PRD21.SUSUT_TERIMA (hasilnya mengisi L2.E2.HARGA_LOKAL; jangan mengisi L2.E2.HARGA_LOKAL), L2.E2.HARGA_USD (kosong), L1.1.KURS, L3.PRD21.HARI_STOK (mengisi L2.E2.DIO_BAHAN; jangan mengisi L2.E2.DIO_BAHAN).

**K-27 Metode biaya bahan: rata-rata tertimbang bulanan.** Harga rata-rata bulan itu = (saldo Rp awal + pembelian Rp) ÷ (stok satuan awal + pembelian satuan); bila pembaginya nol, harga rata-rata nol. Pemakaian Rp = pemakaian satuan × harga rata-rata. Saldo akhir Rp = saldo awal + pembelian − pemakaian; stok akhir satuan = stok awal + pembelian − pemakaian. Biaya bahan per produk = pemakaian produk itu × harga rata-rata bahan.
Saldo awal: L2.E2.STOK_UNIT, L2.E2.SALDO_BAHAN.

**K-28 Energi proses.** Dibebankan langsung ke produk sebagai biaya variabel, tidak lewat pool: unit **keluar** stasiun × pemakaian energi per unit keluar × harga energi × indeks inflasi × (1 + skenario energi), dijumlah atas stasiun dan jenis energi (listrik, gas, uap). Energi di stasiun yang tidak dilewati produk nol karena unit keluarnya nol.
Input: L3.PRD21.ENERGI_STD (mengisi L2.E2.ENERGI_UNIT), L3.PRD21.HARGA_ENERGI_L3 (mengisi L2.E2.HARGA_ENERGI); jangan mengisi kedua baris engine itu.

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

Porsi biaya bersama engine = 1 (100%) karena paket hanya berisi satu engine. Pool 1 dan 2 tidak dikapitalisasi (K-17). Pool 3 memuat penyusutan aset hak guna gudang barang jadi yang bertujuan PABRIK (K-64), mulai Februari, dan penyusutan mesin stenter baru mulai bulan siap pakainya (K-61, K-62). Volume produksi pool 9 dijumlah apa adanya walau satuannya campuran (pcs dan meter).
Input: L2.E2.POOL_LISTRIK_DASAR, L2.E2.POOL_AIR_DASAR, L2.E2.POOL_PEML_MESIN_DASAR, L2.E2.POOL_PEML_BANG_DASAR, L2.E2.POOL_RT_PABRIK_DASAR, L2.E2.POOL_MUTU_DASAR, L2.E2.POOL_ASURANSI_PABRIK_DASAR, L2.E2.LUAS_PRODUK, L2.E2.PORSI_BERSAMA (= 1).

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 masing-masing punya tarif per jam mesin, pada harga awal. Bagian mengikuti kegiatan pool itu = tarif × jumlah jam mesin semua produk bulan itu (K-22) × indeks inflasi, dan untuk listrik juga × (1 + skenario energi). Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk overhead pabrik tunai (K-38), dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke produk menurut porsi jam mesin produk terhadap jumlah jam mesin semua produk, seluruhnya variabel, tanpa faktor serap (nol bila jumlah jam mesin nol). Ia menambah overhead per produk (K-34).

Input: L2.E2.POOL_LISTRIK_TARIF, L2.E2.POOL_AIR_TARIF, L2.E2.POOL_PEML_MESIN_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (untuk pool 4–6: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap; di paket ini porsi variabel hanya diisi untuk listrik pabrik (50%), air dan utilitas (40%), dan pemeliharaan mesin (30%), sehingga pool 1 (bersifat SEMI) pun seluruhnya tetap.
Input: L3.PRD21.POOL_VAR_L3 (mengisi L2.E2.POOL_VAR_PCT; jangan mengisi L2.E2.POOL_VAR_PCT).

**K-31 Kapasitas normal dan beban kapasitas menganggur (PSAK 202).** Faktor serap = min(1; utilisasi penentu (K-22) ÷ utilisasi kapasitas normal). Bagian tetap yang diserap ke produk = bagian tetap × faktor serap. Bagian tetap yang tidak terserap langsung dibebankan sebagai "Beban kapasitas menganggur" di beban pokok penjualan bulan itu, tidak masuk persediaan. Bila utilisasi di atas normal, overhead tetap tidak diserap lebih dari 100%. Bila jumlah basis alokasi suatu pool semua produk nol, seluruh bagian variabel dan bagian tetap terserap pool itu juga masuk beban kapasitas menganggur (tidak terjadi di paket ini).
Input: L3.PRD21.UTIL_NORMAL (mengisi L2.E2.KAP_NORMAL; jangan mengisi L2.E2.KAP_NORMAL).

**K-32 Urutan dan cara alokasi overhead.**
1. Kumpulkan sepuluh pool (K-29; untuk pool 4–6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke produk menurut porsi basis produk itu terhadap jumlah basis semua produk: jam orang per produk, jam mesin per produk (K-22), luas per produk, atau volume produksi (unit bagus, K-23).
5. Tambahkan bagian mengikuti kegiatan per produk (K-29a).

Tidak ada alokasi bertahap antarpool. Energi proses dan upah langsung tidak masuk pool.

**K-33 Upah langsung per produk.** Biaya SDM kelompok LANGSUNG (K-58) × porsi biaya bersama dibebankan ke produk dalam tiga bagian, tanpa faktor serap:
1. **Upah harian dan borongan, ditelusuri langsung.** Upah variabel produk = (jam orang produk di stasiun berbasis JAM × tarif jam harian + unit **keluar** produk di stasiun berbasis BORONG × tarif borongan stasiun itu) × indeks upah × (1 + skenario upah). Bila tarif borongan khusus produk di stasiun itu diisi, tarif khusus itulah yang dipakai untuk produk itu (kosong di paket ini). Stasiun berbasis BULANAN tidak menimbulkan upah variabel. Bagian ini **tidak** memuat biaya shift tambahan.
2. **Biaya shift tambahan (K-22a).** Biaya shift stasiun dibagi ke produk menurut porsi jam mesin produk **di stasiun itu** (unit masuk × jam mesin per unit masuk) terhadap jam mesin stasiun itu; nol bila jam mesin stasiun nol. Shift tambahan jahit dibagi ke ketiga garmen (kain jadi tidak lewat jahit).
3. **Sisa** = biaya SDM LANGSUNG × porsi biaya bersama − upah harian dan borongan seluruhnya **termasuk** biaya shift (K-52). Sisa ini adalah gaji bulanan, THR, bonus, dan BPJS kelompok LANGSUNG. Sisa dibagi menurut porsi jam orang produk (semua stasiun) terhadap jumlah jam orang semua produk.

Upah langsung produk = bagian 1 + bagian 2 + bagian 3. Jumlah atas produk sama dengan biaya SDM LANGSUNG × porsi biaya bersama. Upah staf pabrik dan pekerja tidak langsung masuk pool, bukan upah langsung.
Basis upah stasiun di paket ini: JAM untuk potong (tarif jam harian 23.000); BULANAN untuk jahit, washing dan finishing, tenun atau rajut, dan celup kain; BORONG untuk uji dan kemas (220 per unit keluar, sama untuk pcs dan meter).
Input: L3.PRD21.BASIS_UPAH_L3 (mengisi L2.E2.BASIS_UPAH), L3.PRD21.TARIF_BORONG_L3 (mengisi L2.E2.TARIF_BORONG), L1.9.TARIF_JAM_HARIAN; jangan mengisi L2.E2.BASIS_UPAH dan L2.E2.TARIF_BORONG.

**K-34 Biaya produksi dan barang dalam proses.** Biaya produksi produk bulan itu = biaya bahan (K-27) + upah langsung (K-33) + energi proses (K-28) + overhead per produk (alokasi pool + bagian mengikuti kegiatan, K-32). Upah langsung, energi proses, dan overhead per produk bersama-sama disebut **biaya konversi** (dipakai untuk akun TB `BIAYA_DISERAP`, O.2). Saldo akhir barang dalam proses (Rp) = biaya produksi bulan itu × hari barang dalam proses produk ÷ hari kalender bulan itu. WIP tidak dilacak dalam unit. Biaya selesai (pindah ke barang jadi) = biaya produksi + WIP awal − WIP akhir − varians produksi produk (nol pada bulan BP, K-36).
Input: L3.PRD21.HARI_BDP (mengisi L2.E2.HARI_WIP; jangan mengisi L2.E2.HARI_WIP).
Saldo awal: L2.E2.SALDO_WIP.

**K-35 Barang jadi: rata-rata tertimbang bulanan.** Biaya per unit = (saldo barang jadi awal Rp + biaya selesai) ÷ (stok barang jadi awal unit + volume produksi); nol bila pembaginya nol. Beban pokok produk = volume jual (dikirim, semua kanal) × biaya per unit. Afkir = unit dihapus (nol, K-23) × biaya per unit. Saldo akhir = saldo awal + biaya selesai − beban pokok − afkir.
Saldo awal: L2.E2.SALDO_JADI.

**K-36 Varians produksi.** Pada bulan BP varians nol. Varians hanya timbul di bulan aktual sebagai selisih biaya produksi menurut GL terhadap kartu biaya, lalu dibagi ke produk menurut porsi biaya produksi.
Input: L2.E2.COGM_GL, L2.E2.COGM_KARTU, L2.E2.PAKAI_GL (kosong pada bulan BP).

**K-37 Beban pokok penjualan di laporan.** Jumlah beban pokok semua produk (K-35) + beban kapasitas menganggur (K-31) + afkir semua produk (nol) + varians (nol) + pos blok yang tidak dipakai (nol, K-17: cukai, penurunan nilai, garansi, amortisasi pengembangan, royalti, hak pengembalian, usang).

**K-38 Angka engine yang dipakai lapis umum.**
- Upah harian dan borongan kelompok LANGSUNG yang dikirim ke lapis umum (K-52) = upah variabel semua produk (K-33 bagian 1) + biaya shift semua stasiun (K-22a). Angka engine "upah harian dan borongan" sendiri (pos rinci) **tidak** memuat biaya shift; penjumlahan dengan biaya shift baru terjadi di angka yang dikirim ke lapis umum.
- Overhead pabrik tunai = jumlah biaya pool 4–10 (bagian dasar + bagian mengikuti kegiatan) + energi proses semua produk. Angka ini masuk akrual (K-66) dan dasar pembelian non-bahan (K-81, K-92).
- Pembelian bahan (Rp) semua bahan masuk PPN masukan (K-81) dan utang usaha bahan (K-91).
- Persediaan (K-94) = saldo bahan + barang dalam proses + barang jadi.
- Kebutuhan operator (jumlah atas stasiun dari operator per lini × lini × (shift dasar + shift tambahan dibuka)) dan jumlah pekerja harian dikirim ke cek jumlah orang lapis umum (memo, O.1).
- Engine tidak punya aset operasi lain, liabilitas operasi lain, aset tetap sendiri, beban keuangan, pendapatan investasi, PPh final, atau koreksi fiskal di paket ini: semuanya nol.
