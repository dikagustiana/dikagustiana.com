# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-23 (pabrik kabel listrik, panel listrik, dan lampu: kabel instalasi, kabel daya, panel listrik, lampu dan perlengkapan)

Paket: lapis 1 umum, engine E2 (manufaktur berbasis resep dan stasiun: rute produk, reject per stasiun, rework, bahan berbasis titik pakai proses, shift tambahan, pool overhead dengan tarif kegiatan, upah jam harian dan borongan), lapis khusus PRD-23 (harga jual terikat harga acuan tembaga, resep tembaga, compound, komponen, pelat, cat, dan drum, jam teknisi panel, harga landed, setup).
Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ditetapkan; dokumen ini menjelaskan cara menghitung dari masukan itu.

Dokumen ini menjelaskan cara templat **dimaksudkan** menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03; kebijakan yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, dan untuk yang bertanda itu jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus engine E2 dan PRD-23. "Unit" berarti meter untuk kabel dan unit untuk panel dan lampu; "jam" berarti jam mesin atau jam orang menurut konteks.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan, satuan produk adalah meter untuk kabel instalasi dan kabel daya, dan unit untuk panel listrik dan lampu dan perlengkapan; bahan memakai satuannya sendiri (kg tembaga, compound, pelat, dan cat; satuan komponen; satu drum, peti, atau karton). Unit produk, unit bahan, dan jam boleh pecahan. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga jual, harga pesanan bahan, ongkos angkut, harga afal, dan tarif jasa adalah harga **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03 Nilai bulan berikut di bulan terakhir.** Beberapa target stok memakai arus bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral).

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur. Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan (mis. Minggu).
Input: L1.1.HARI_LIBUR.

**K-06 Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians produksi dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah yang diisi di Januari sudah berlaku penuh di Januari. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), semua pool overhead pabrik tunai dasar (K-29), tarif pool mengikuti kegiatan (K-29a), dan harga energi proses (K-28).
- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian, tarif borongan (K-52), dan biaya per shift tambahan (K-22a).
- Tidak diindeks (nilai nominal bulan itu): harga konversi dan harga acuan tembaga yang membentuk harga jual (K-10a), harga pesanan bahan dan ongkos angkut (K-26), harga bersih afal (K-15), ongkos kirim per unit, listing, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume jual (SKEN_VOL, K-10); harga jual daftar yang sudah dibentuk dari harga konversi dan harga acuan tembaga (SKEN_HARGA, K-10a); harga bahan (SKEN_BAHAN; tidak mengubah harga jual); harga energi proses dan pool listrik pabrik, baik bagian dasar maupun bagian mengikuti kegiatan (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, tarif borongan, dan biaya per shift tambahan (SKEN_UPAH).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09 Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD dikonversi dengan kurs bulan itu. Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada skenario dasar seluruhnya kosong.
Input: L1.1.KURS, L2.E2.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

## B. Penjualan dan pendapatan

**K-10 Pengakuan pendapatan dan volume jual.** Pendapatan diakui pada bulan barang dikirim ke pelanggan (kendali beralih saat penyerahan). Tidak ada pendapatan diterima di muka, konsinyasi, atau kontrak menurut progres; panel listrik juga diakui saat unit diserahkan, bukan menurut progres pesanan.
- Volume jual per produk × kanal diisi langsung di engine, dalam satuan produk (meter untuk kabel, unit untuk panel dan lampu). Pasangan tanpa isian bervolume nol; di masukan ini: kabel instalasi ke pabrik pengguna, kabel daya ke daring, panel listrik ke distributor listrik dan ke daring, lampu dan perlengkapan ke pabrik pengguna.
- Volume jual setelah skenario = volume jual × (1 + skenario volume). Angka inilah yang dipakai di semua kebijakan yang menyebut volume jual: pendapatan (K-10a sampai K-14), pengiriman (K-40), rencana produksi dan target stok barang jadi (K-23), dan beban pokok (K-35).
- Pendapatan kotor = volume jual setelah skenario × harga daftar setelah skenario (K-10a).

Input: L2.E2.VOL_JUAL.

**K-10a Harga daftar terikat harga acuan tembaga.** Harga daftar per unit produk, tanpa PPN, dihitung dari lapis khusus dan **sama untuk semua kanal**:
harga daftar produk = harga konversi per unit produk + kg tembaga per unit produk × harga acuan tembaga bulan itu (Rp per kg).
- Harga acuan tembaga diisi per bulan (150.000 / 152.000 / 156.000) dan tidak diindeks. Harga konversi diisi untuk semua bulan dan tidak diindeks.
- Angka "kg tembaga per unit" adalah angka yang sama dengan resep rod tembaga (K-24). Panel listrik dan lampu tidak berisi angka itu, jadi harga daftarnya sama dengan harga konversinya (52.000.000 per panel; 105.000 per lampu).
- Contoh Januari: kabel instalasi 1.600 + 0,0225 × 150.000 = 4.975 per meter; kabel daya 32.000 + 0,573 × 150.000 = 117.950 per meter.
- Pasangan produk × kanal tanpa volume tetap punya harga, tetapi pendapatannya nol.
- Harga setelah skenario = harga daftar × (1 + skenario harga).

Input: L3.PRD23.HARGA_KONVERSI, L3.PRD23.HARGA_ACUAN_TEMBAGA, L3.PRD23.KG_TEMBAGA_M (hasilnya mengisi L2.E2.HARGA; jangan mengisi L2.E2.HARGA).

**K-11 Potongan dagang.** Persen dari pendapatan kotor, sama untuk semua produk di satu kanal, dipotong di faktur. Mengurangi pendapatan dan dasar PPN.
Input: L3.PRD23.DISKON_KANAL (mengisi L2.E2.DISKON_PCT; jangan mengisi L2.E2.DISKON_PCT).

**K-12 Klaim pelanggan.** Persen dari pendapatan kotor (bukan dari pendapatan setelah potongan), per produk × kanal, mengurangi pendapatan dan dasar PPN pada bulan penjualan. Di paket ini klaim kosong untuk semua pasangan (nol).
Input: L2.E2.KLAIM_PCT (kosong).

**K-13 Retur penjualan.** Retur = persen retur produk × kanal × (pendapatan kotor − potongan dagang), diakui pada bulan penjualan, mengurangi pendapatan dan dasar PPN bulan itu. Barang retur **tidak** kembali ke persediaan; beban pokok tetap dihitung dari volume yang dikirim. Pasangan tanpa persen retur bernilai nol (panel listrik tanpa retur). Tidak ada biaya tarik atau musnah retur di paket ini (beban penjualan khusus engine kosong).
Input: L3.PRD23.RETUR_KANAL (mengisi L2.E2.RETUR_PCT; jangan mengisi L2.E2.RETUR_PCT), L2.E2.BEBAN_JUAL_LAIN (kosong).

**K-14 Pendapatan neto.** Per produk × kanal = kotor − potongan − klaim − retur. Inilah dasar piutang (K-90), PPN keluaran (K-80), dan komisi (K-41).

**K-15 Penjualan afal dan reject.** Unit reject total produk bulan itu = input produksi (K-21a) − volume produksi (K-23); ini jumlah reject di semua stasiun yang dilewati produk itu. Sebagian reject (porsi afal terjual) dijual dengan harga bersih afal per unit produk (per meter untuk kabel, per unit untuk lampu):
penjualan afal produk = unit reject total × porsi afal terjual × harga bersih afal.
Hasilnya diakui sebagai pendapatan "produk sampingan" pada bulan yang sama, dianggap tunai (tanpa piutang), dan dikenai PPN keluaran penuh pada tarif umum. Biaya reject tidak dipisah: seluruh biaya produksi dibebankan ke unit bagus (K-35). Harga afal tidak diindeks, tidak terikat harga acuan tembaga, dan tidak terkena skenario harga. Panel listrik tidak punya porsi afal terjual (reject diperbaiki), jadi penjualan afalnya nol.
Input: L3.PRD23.AFAL_JUAL_PCT (mengisi L2.E2.GRADE2_PCT), L3.PRD23.NRV_AFAL (mengisi L2.E2.NRV_GRADE2); jangan mengisi kedua baris engine itu.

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
- penghapusan barang jadi di gudang (persen stok awal yang dihapus): kosong, jadi unit dihapus dan afkir nol (K-23, K-35);
- tarif borongan khusus per produk (K-33): kosong;
- harga bahan dalam USD (K-26): kosong.

Dipakai di paket ini, bukan blok netral: rute produk (K-21), rework (K-25), bahan berbasis titik pakai proses (K-25), shift tambahan (K-22a), tarif pool mengikuti kegiatan (K-29a), dan upah borongan (K-33).
Input: L2.E2.HARI_LIAB_DISKON, L2.E2.HARI_LIAB_RETUR, L2.E2.HAK_KEMBALI_PCT, L2.E2.GARANSI_PCT, L2.E2.GARANSI_UNIT, L2.E2.GARANSI_PAKAI_PCT, L2.E2.ROYALTI_PCT, L2.E2.ROYALTI_MIN, L2.E2.HARI_BAYAR_ROYALTI, L2.E2.PPNBM_TARIF, L2.E2.HARI_SETOR_PPNBM, L2.E2.PUNGUT_TARIF, L2.E2.PUNGUT_PAJAK_PCT, L2.E2.PUNGUT_PORSI_KELUAR, L2.E2.PUNGUT_RUSAK_PCT, L2.E2.PUNGUT_DIO_PITA, L2.E2.PUNGUT_TUNDA_PCT, L2.E2.PUNGUT_HARI_TUNDA, L2.E2.PUNGUT_JAMINAN_PCT, L2.E2.PUNGUT_REFUND_PCT, L2.E2.PPN_HT_HJE, L2.E2.PPN_HT_TARIF, L2.E2.CAD_NRV_UNIT, L2.E2.USANG_BAHAN_PCT, L2.E2.USANG_JADI_PCT, L2.E2.PORSI_KAPITAL, L2.E2.MASA_AMORT_PENGEMBANGAN, L2.E2.SISA_MASA_PENGEMBANGAN_AWAL, L2.E2.PENGHAPUSAN_PCT, L2.E2.TARIF_BORONG_PRODUK.

---

## C. Kapasitas, rute, dan rencana produksi

**K-20 Jam tersedia (shift dasar).** Jam kerja kotor stasiun = hari kerja (K-05) × jumlah shift × jam efektif per shift × jumlah lini. Persen henti stasiun = henti lain + (jam per setup × jumlah setup per bulan) ÷ jam kerja kotor; bila jam kerja kotor nol, bagian setup nol. Jumlah setup adalah jumlah per bulan untuk seluruh stasiun (bukan per lini atau per shift). Jam tersedia = jam kerja kotor × (1 − persen henti). Uji dan rilis kabel dan perakitan dan FAT panel tidak punya setup (bagian setup nol).
Contoh Januari (hari kerja 25), stranding dan ekstrusi: jam kotor 25 × 3 × 7 × 3 = 1.575; henti 0,08 + 1,5 × 40 ÷ 1.575; jam tersedia 1.389.
Kapasitas nominal per jam, operator per lini, dan jumlah pekerja harian hanya dipakai pembanding kapasitas dan cek jumlah orang (memo, tidak memengaruhi laporan). Kebutuhan operator stasiun (memo) = operator per lini × jumlah lini × (jumlah shift dasar + shift tambahan yang dibuka bulan itu, K-22a); jadi di bulan shift tambahan terbuka kebutuhan operator stasiun itu naik (stranding dan ekstrusi Maret: 3 × 3 × (3 + 1) = 36 orang, Januari–Februari 27). Kebutuhan operator semua stasiun dikirim ke lapis umum hanya untuk cek jumlah orang (O.1).
Input: L3.PRD23.LINI_L3 (mengisi L2.E2.LINI), L3.PRD23.SHIFT_L3 (mengisi L2.E2.SHIFT), L3.PRD23.JAM_SHIFT_L3 (mengisi L2.E2.JAM_SHIFT), L3.PRD23.HENTI_LAIN_PCT, L3.PRD23.SETUP_JAM, L3.PRD23.SETUP_KALI (ketiganya mengisi L2.E2.HENTI_PCT; jangan mengisi L2.E2.LINI, L2.E2.SHIFT, L2.E2.JAM_SHIFT, L2.E2.HENTI_PCT). Memo: L3.PRD23.KAP_JAM_L3 (mengisi L2.E2.KAP_JAM), L3.PRD23.ORANG_LINI (mengisi L2.E2.ORANG_PER_LINI), L2.E2.HC_HARIAN.

**K-21 Urutan stasiun dan rute produk.** Enam stasiun, berurutan dari hulu ke hilir menurut daftar anggota (bagian P): drawing dan annealing, stranding dan ekstrusi, uji dan rilis kabel, fabrikasi box panel, perakitan dan FAT panel, perakitan lampu. Satu daftar berlaku untuk semua produk. Sel produk × stasiun yang ditandai "tidak lewat" (nilai `YA`) berarti produk itu tidak melewati stasiun itu. Rute di paket ini:
- kabel instalasi dan kabel daya: drawing dan annealing → stranding dan ekstrusi → uji dan rilis kabel;
- panel listrik: fabrikasi box panel → perakitan dan FAT panel;
- lampu dan perlengkapan: perakitan lampu.

Input: L2.E2.TIDAK_LEWAT.

**K-21a Alur unit antarstasiun dan reject.** Persen reject suatu stasiun adalah persen dari unit yang **masuk** stasiun itu. Untuk produk p:
- Faktor hilir stasiun s = hasil kali (1 − reject) atas stasiun **yang dilewati** p, dari s sampai stasiun terakhir dalam daftar. Reject stasiun yang tidak dilewati diabaikan (faktor 1).
- Unit masuk stasiun s = volume produksi (K-23) ÷ faktor hilir s, bila p melewati s; nol bila tidak.
- Unit keluar stasiun = unit masuk × (1 − reject stasiun). Unit keluar stasiun terakhir yang dilewati = volume produksi.
- **Input produksi** produk = volume produksi ÷ faktor hilir stasiun pertama dalam daftar = volume produksi ÷ hasil kali (1 − reject) semua stasiun yang dilewati. Nilainya sama dengan unit masuk stasiun pertama yang dilewati produk itu (untuk panel: fabrikasi box panel; untuk lampu: perakitan lampu).
- Unit boleh pecahan; tidak ada pembulatan.

Input: L3.PRD23.REJECT_STASIUN (mengisi L2.E2.REJECT_PCT; jangan mengisi L2.E2.REJECT_PCT).

**K-22 Jam mesin, jam orang, utilisasi.** Jam mesin stasiun = jumlah atas produk dari unit **masuk** stasiun × jam mesin per unit masuk. Jam orang dihitung dengan cara yang sama memakai jam orang per unit masuk. Utilisasi stasiun = jam mesin ÷ jam tersedia **shift dasar** (K-20), nol bila jam tersedia nol; nilainya boleh di atas 1. Utilisasi penentu = utilisasi tertinggi di antara keenam stasiun (titik sempit; di masukan ini stranding dan ekstrusi setiap bulan). Jam mesin dan jam orang **per produk** = jumlah atas semua stasiun.
Jam orang per unit masuk diambil dari dua sumber menurut golongan stasiun (atribut `GRUP_STASIUN`, bagian P):
- stasiun golongan **PANEL** (hanya perakitan dan FAT panel): jam teknisi per unit + jam perbaikan per unit produk, sama untuk stasiun itu (panel listrik: 60 + 4 = 64 jam per panel masuk). Jam estimasi per panel tidak dipakai (hanya cek, O.1);
- stasiun golongan **LAIN** (lima stasiun lainnya): jam orang per unit yang diisi per produk × stasiun.
Isian jam orang per produk × stasiun untuk stasiun PANEL diabaikan, dan jam teknisi atau jam perbaikan tidak dipakai di stasiun LAIN.
Input: L3.PRD23.JAM_MESIN_STD (mengisi L2.E2.JAM_MESIN_UNIT), L3.PRD23.GRUP_STASIUN, L3.PRD23.JAM_TEKNISI, L3.PRD23.JAM_PERBAIKAN, L3.PRD23.JAM_ORANG_LAIN (keempatnya mengisi L2.E2.JAM_ORANG_UNIT); jangan mengisi L2.E2.JAM_MESIN_UNIT dan L2.E2.JAM_ORANG_UNIT. Memo: L3.PRD23.JAM_ESTIMASI.

**K-22a Shift tambahan.** Stasiun boleh punya shift cadangan. Di paket ini hanya stranding dan ekstrusi yang punya shift cadangan (satu).
- Jam mesin satu shift = hari kerja × jam efektif per shift × jumlah lini × (1 − persen henti stasiun, K-20).
- Kekurangan jam = max(0; jam mesin dibutuhkan − jam tersedia shift dasar).
- Shift tambahan yang dibuka = min(shift cadangan; kekurangan jam ÷ jam mesin satu shift, **dibulatkan ke atas ke bilangan bulat**). Bila shift cadangan kosong atau jam satu shift nol, tidak ada shift dibuka.
- Biaya shift tambahan stasiun = shift dibuka × biaya per shift per bulan × indeks upah × (1 + skenario upah). Biaya ini melompat saat shift dibuka; tidak bergantung pada berapa jam yang benar-benar kurang.
- Biaya ini **tidak** termasuk upah harian dan borongan engine (K-33 bagian 1); ia ditambahkan sesudahnya pada angka upah harian dan borongan yang dikirim ke lapis umum (K-38, K-52). Ia ikut dasar utang gaji (K-56), tidak menambah dasar BPJS, dan dibebankan ke produk menurut K-33 bagian 2.
- Shift tambahan **tidak** mengubah utilisasi (K-22) dan faktor serap (K-31). Jam tersedia termasuk shift tambahan hanya dipakai cek kapasitas dan cek jam orang; kebutuhan operator memakai shift tambahan menurut K-20 (memo).

Input: L2.E2.SHIFT_CADANGAN, L2.E2.BIAYA_SHIFT_DASAR.

**K-23 Rencana barang jadi.** Untuk tiap produk (meter atau unit):
- Target stok akhir barang jadi = volume jual produk bulan berikut (semua kanal, K-10, K-03) × hari stok barang jadi ÷ hari kalender **bulan itu**.
- Unit dihapus di gudang = stok barang jadi awal × persen penghapusan; persen itu kosong di paket ini, jadi nol (K-17).
- Volume produksi (unit bagus) = volume jual + target stok akhir + unit dihapus − stok awal (= stok akhir bulan lalu; Januari: saldo pembuka), minimal nol.
- Stok akhir = stok awal + produksi − jual − dihapus.

Input: L3.PRD23.HARI_FG (mengisi L2.E2.DIO_JADI; jangan mengisi L2.E2.DIO_JADI), L2.E2.PENGHAPUSAN_PCT (kosong).
Saldo awal: L2.E2.STOK_JADI_UNIT.

---

## D. Bahan dan energi

**K-24 Resep per unit produk.** Angka resep per produk × bahan diisi dari lapis khusus, per unit produk (per meter kabel, per panel, per lampu):
- rod tembaga: kg tembaga per unit (angka yang sama dipakai harga daftar, K-10a); hanya kabel;
- compound insulasi dan selubung: kg compound per unit; hanya kabel;
- komponen panel: jumlah komponen per unit + komponen tambahan per unit (panel listrik: 120 + 6 = 126);
- pelat baja: kg pelat per unit (panel listrik 180);
- cat: kg cat per unit (panel listrik 6; lampu 0,02);
- komponen lampu: komponen per unit (lampu 4);
- kemasan dan drum: 1 ÷ panjang per drum produk, bila panjang per drum diisi; nol bila kosong. Untuk kabel panjang per drum adalah meter per drum (kabel instalasi 2.000, kabel daya 500). Untuk panel (1) dan lampu (50) isian yang sama dibaca sebagai unit per peti atau karton, sehingga panel memakai 1 dan lampu 1/50 satuan "kemasan dan drum" per unit; harga satu satuan sama untuk drum, peti, dan karton (K-26).

Bahan tanpa angka untuk suatu produk bernilai nol (mis. tembaga di panel dan lampu, cat di kabel).
Baris "kemasan lain" lapis khusus (kelompok kemasan per bahan dan pemakaian kemasan lain per unit keluar bagus) tidak terisi: tidak ada bahan yang ditandai kemasan lain, sehingga baris itu tidak menambah atau mengganti resep apa pun. Bila suatu bahan ditandai `KEMASAN_LAIN`, resep bahan itu diganti pemakaian kemasan lain per unit yang diisi, dan basis pakainya menjadi BAGUS (K-25), kecuali bahan yang sudah punya baris resep sendiri di atas, yang tetap memakai baris itu.
Input: L3.PRD23.KG_TEMBAGA_M, L3.PRD23.KG_COMPOUND_M, L3.PRD23.QTY_KOMPONEN, L3.PRD23.KOMPONEN_TAMBAHAN, L3.PRD23.PELAT_UNIT, L3.PRD23.CAT_UNIT, L3.PRD23.KOMPONEN_LAMPU, L3.PRD23.PANJANG_DRUM, L3.PRD23.KELOMPOK_KEMASAN (kosong), L3.PRD23.KEMASAN_LAIN_UNIT (kosong) (semuanya mengisi L2.E2.RESEP; jangan mengisi L2.E2.RESEP).

**K-25 Pemakaian bahan menurut basis pakai.** Tiap bahan punya basis pakai:
- **MASUK** (bahan yang ikut massa masuk proses): input produksi (K-21a) × (1 − porsi rework produk) × resep. Porsi rework adalah bagian input yang berasal dari unit pengerjaan ulang dan tidak memakai bahan baru;
- **PROSES** (bahan yang dipakai di stasiun titik pakai): jumlah unit **keluar** produk itu di semua stasiun bertanda titik pakai × resep. Porsi rework tidak dipakai;
- **BAGUS** (bahan yang mengikuti unit bagus): volume produksi (K-23) × resep. Porsi rework tidak dipakai.

Basis lain atau kosong diperlakukan seperti MASUK. Pemakaian rencana produk × bahan = pemakaian menurut basis × (1 + selisih pemakaian bahan itu). Pemakaian per bahan = jumlah atas produk.
Di paket ini:
- MASUK: rod tembaga, compound insulasi dan selubung, pelat baja, komponen lampu. Porsi rework: kabel instalasi dan kabel daya 10%, panel listrik 80%, lampu 20%. Contoh: pelat baja panel = input produksi panel × (1 − 0,8) × 180 × 1,03;
- PROSES: cat. Stasiun titik pakai: fabrikasi box panel dan perakitan lampu. Jadi cat panel = unit keluar fabrikasi box panel × 6 × 1,05, dan cat lampu = unit keluar perakitan lampu (= volume produksi lampu) × 0,02 × 1,05. Kabel tidak melewati kedua stasiun dan resep catnya nol;
- BAGUS: komponen panel, kemasan dan drum;
- selisih pemakaian: rod tembaga 0,5%, compound 2%, komponen panel 1%, pelat baja 3%, cat 5%, komponen lampu 1%; kemasan dan drum tanpa selisih.

Input: L2.E2.BASIS_PAKAI, L2.E2.STASIUN_PROSES, L3.PRD23.REWORK_L3 (mengisi L2.E2.REWORK_PCT; jangan mengisi L2.E2.REWORK_PCT), L3.PRD23.SELISIH_PAKAI_STD (mengisi L2.E2.SELISIH_PAKAI; jangan mengisi L2.E2.SELISIH_PAKAI).

**K-26 Harga landed dan pembelian bahan.**
- Harga landed per satuan **diterima** = (harga pesanan beli × (1 − porsi lot ditolak atau dipotong) + ongkos angkut masuk per satuan) ÷ (1 − susut terima). Bila susut terima = 100%, harga landed nol. Harga pesanan dan ongkos angkut tidak diindeks inflasi. Harga pesanan rod tembaga dan komponen panel diisi per bulan (rod 146.000 / 148.500 / 152.500 per kg); bahan lain sama setiap bulan.
- Harga bahan = (harga landed + harga USD × kurs) × (1 + skenario bahan). Harga tanpa PPN. Harga bahan tidak terikat harga acuan tembaga secara otomatis; kenaikan harga rod sudah diisi di harga pesanan.
- Target stok akhir bahan (satuan) = pemakaian bahan bulan berikut (K-03) × hari stok bahan ÷ hari kalender bulan itu.
- Pembelian (satuan) = pemakaian + target stok akhir − stok awal, minimal nol. Pembelian (Rp) = pembelian satuan × harga bahan.

Input: L3.PRD23.HARGA_PO, L3.PRD23.POTONGAN_LOT, L3.PRD23.ONGKOS_ANGKUT, L3.PRD23.SUSUT_TERIMA (hasilnya mengisi L2.E2.HARGA_LOKAL; jangan mengisi L2.E2.HARGA_LOKAL), L2.E2.HARGA_USD (kosong), L1.1.KURS, L3.PRD23.HARI_STOK (mengisi L2.E2.DIO_BAHAN; jangan mengisi L2.E2.DIO_BAHAN).

**K-27 Metode biaya bahan: rata-rata tertimbang bulanan.** Harga rata-rata bulan itu = (saldo Rp awal + pembelian Rp) ÷ (stok satuan awal + pembelian satuan); bila pembaginya nol, harga rata-rata nol. Pemakaian Rp = pemakaian satuan × harga rata-rata. Saldo akhir Rp = saldo awal + pembelian − pemakaian; stok akhir satuan = stok awal + pembelian − pemakaian. Biaya bahan per produk = pemakaian produk itu × harga rata-rata bahan.
Saldo awal: L2.E2.STOK_UNIT, L2.E2.SALDO_BAHAN.

**K-28 Energi proses.** Dibebankan langsung ke produk sebagai biaya variabel, tidak lewat pool: unit **keluar** stasiun × pemakaian energi per unit keluar × harga energi × indeks inflasi × (1 + skenario energi), dijumlah atas stasiun dan jenis energi (listrik, gas). Energi di stasiun yang tidak dilewati produk nol karena unit keluarnya nol. Gas dipakai kabel di drawing dan annealing dan panel di fabrikasi box panel.
Input: L3.PRD23.ENERGI_STD (mengisi L2.E2.ENERGI_UNIT), L3.PRD23.HARGA_ENERGI_L3 (mengisi L2.E2.HARGA_ENERGI); jangan mengisi kedua baris engine itu.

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

Porsi biaya bersama engine = 1 (100%) karena paket hanya berisi satu engine. Pool 1 dan 2 tidak dikapitalisasi (K-17). Pool 3 memuat penyusutan aset hak guna gudang drum dan barang jadi yang bertujuan PABRIK (K-64), mulai Februari, dan penyusutan lini ekstrusi baru mulai bulan siap pakainya, Maret (K-61, K-62).
Basis "volume produksi" (pool 9) menjumlah volume produksi semua produk apa adanya, meskipun satuannya berbeda (meter kabel ditambah unit panel dan lampu); akibatnya hampir seluruh pool 9 jatuh ke kabel.
Input: L2.E2.POOL_LISTRIK_DASAR, L2.E2.POOL_AIR_DASAR, L2.E2.POOL_PEML_MESIN_DASAR, L2.E2.POOL_PEML_BANG_DASAR, L2.E2.POOL_RT_PABRIK_DASAR, L2.E2.POOL_MUTU_DASAR, L2.E2.POOL_ASURANSI_PABRIK_DASAR, L2.E2.LUAS_PRODUK, L2.E2.PORSI_BERSAMA (= 1).

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 masing-masing punya tarif per jam mesin, pada harga awal (listrik 9.000, air 1.200, pemeliharaan mesin 4.000). Bagian mengikuti kegiatan pool itu = tarif × jumlah jam mesin semua produk bulan itu (K-22) × indeks inflasi, dan untuk listrik juga × (1 + skenario energi). Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk overhead pabrik tunai (K-38), dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke produk menurut porsi jam mesin produk terhadap jumlah jam mesin semua produk, seluruhnya variabel, tanpa faktor serap (nol bila jumlah jam mesin nol). Ia menambah overhead per produk (K-34).

Input: L2.E2.POOL_LISTRIK_TARIF, L2.E2.POOL_AIR_TARIF, L2.E2.POOL_PEML_MESIN_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (untuk pool 4–6: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap; di paket ini porsi variabel hanya diisi untuk listrik pabrik (50%), air dan utilitas (30%), dan pemeliharaan mesin (40%), sehingga pool 1 (bersifat SEMI) pun seluruhnya tetap.
Input: L3.PRD23.POOL_VAR_L3 (mengisi L2.E2.POOL_VAR_PCT; jangan mengisi L2.E2.POOL_VAR_PCT).

**K-31 Kapasitas normal dan beban kapasitas menganggur (PSAK 202).** Faktor serap = min(1; utilisasi penentu (K-22) ÷ utilisasi kapasitas normal). Bagian tetap yang diserap ke produk = bagian tetap × faktor serap. Bagian tetap yang tidak terserap langsung dibebankan sebagai "Beban kapasitas menganggur" di beban pokok penjualan bulan itu, tidak masuk persediaan. Bila utilisasi di atas normal, overhead tetap tidak diserap lebih dari 100%. Di masukan ini hanya Februari yang di bawah normal (utilisasi stranding dan ekstrusi ±80% lawan normal 85%). Bila jumlah basis alokasi suatu pool semua produk nol, seluruh bagian variabel dan bagian tetap terserap pool itu juga masuk beban kapasitas menganggur (tidak terjadi di paket ini).
Input: L3.PRD23.UTIL_NORMAL (mengisi L2.E2.KAP_NORMAL; jangan mengisi L2.E2.KAP_NORMAL).

**K-32 Urutan dan cara alokasi overhead.**
1. Kumpulkan sepuluh pool (K-29; untuk pool 4–6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke produk menurut porsi basis produk itu terhadap jumlah basis semua produk: jam orang per produk, jam mesin per produk (K-22), luas per produk, atau volume produksi (unit bagus, K-23).
5. Tambahkan bagian mengikuti kegiatan per produk (K-29a).

Tidak ada alokasi bertahap antarpool. Energi proses dan upah langsung tidak masuk pool.

**K-33 Upah langsung per produk.** Biaya SDM kelompok LANGSUNG (K-58) × porsi biaya bersama dibebankan ke produk dalam tiga bagian, tanpa faktor serap:
1. **Upah harian dan borongan, ditelusuri langsung.** Upah variabel produk = (jam orang produk di stasiun berbasis JAM × tarif jam harian + unit **keluar** produk di stasiun berbasis BORONG × tarif borongan stasiun itu) × indeks upah × (1 + skenario upah). Bila tarif borongan khusus produk di stasiun itu diisi, tarif khusus itulah yang dipakai untuk produk itu (kosong di paket ini). Stasiun berbasis BULANAN tidak menimbulkan upah variabel. Bagian ini **tidak** memuat biaya shift tambahan.
2. **Biaya shift tambahan (K-22a).** Biaya shift stasiun dibagi ke produk menurut porsi jam mesin produk **di stasiun itu** (unit masuk × jam mesin per unit masuk) terhadap jam mesin stasiun itu; nol bila jam mesin stasiun nol. Di paket ini biaya shift stranding dan ekstrusi dibagi antara kabel instalasi dan kabel daya.
3. **Sisa** = biaya SDM LANGSUNG × porsi biaya bersama − upah harian dan borongan seluruhnya **termasuk** biaya shift (K-52). Sisa ini adalah gaji bulanan, THR, bonus, dan BPJS kelompok LANGSUNG. Sisa dibagi menurut porsi jam orang produk (semua stasiun, apa pun basis upahnya, K-22) terhadap jumlah jam orang semua produk.

Upah langsung produk = bagian 1 + bagian 2 + bagian 3. Jumlah atas produk sama dengan biaya SDM LANGSUNG × porsi biaya bersama. Upah staf pabrik dan pekerja tidak langsung masuk pool, bukan upah langsung.
Basis upah stasiun di paket ini: BULANAN untuk drawing dan annealing, stranding dan ekstrusi, uji dan rilis kabel, dan perakitan dan FAT panel; JAM untuk fabrikasi box panel (jam orang panel di sana × tarif jam harian); BORONG untuk perakitan lampu (950 per lampu keluar).
Input: L3.PRD23.BASIS_UPAH_L3 (mengisi L2.E2.BASIS_UPAH), L3.PRD23.TARIF_BORONG_L3 (mengisi L2.E2.TARIF_BORONG), L1.9.TARIF_JAM_HARIAN; jangan mengisi L2.E2.BASIS_UPAH dan L2.E2.TARIF_BORONG.

**K-34 Biaya produksi dan barang dalam proses.** Biaya produksi produk bulan itu = biaya bahan (K-27) + upah langsung (K-33) + energi proses (K-28) + overhead per produk (alokasi pool + bagian mengikuti kegiatan, K-32). Saldo akhir barang dalam proses (Rp) = biaya produksi bulan itu × hari barang dalam proses produk ÷ hari kalender bulan itu. WIP tidak dilacak dalam unit. Biaya selesai (pindah ke barang jadi) = biaya produksi + WIP awal − WIP akhir − varians produksi produk (nol pada bulan BP, K-36).
Input: L3.PRD23.HARI_BDP (mengisi L2.E2.HARI_WIP; jangan mengisi L2.E2.HARI_WIP).
Saldo awal: L2.E2.SALDO_WIP.

**K-35 Barang jadi: rata-rata tertimbang bulanan.** Biaya per unit = (saldo barang jadi awal Rp + biaya selesai) ÷ (stok barang jadi awal unit + volume produksi); nol bila pembaginya nol. Beban pokok produk = volume jual (dikirim, semua kanal) × biaya per unit. Afkir = unit dihapus (K-23, nol di paket ini) × biaya per unit yang sama. Saldo akhir = saldo awal + biaya selesai − beban pokok − afkir.
Saldo awal: L2.E2.SALDO_JADI.

**K-36 Varians produksi.** Pada bulan BP varians nol. Varians hanya timbul di bulan aktual sebagai selisih biaya produksi menurut GL terhadap kartu biaya, lalu dibagi ke produk menurut porsi biaya produksi.
Input: L2.E2.COGM_GL, L2.E2.COGM_KARTU, L2.E2.PAKAI_GL (kosong pada bulan BP).

**K-37 Beban pokok penjualan di laporan.** Jumlah beban pokok semua produk (K-35) + beban kapasitas menganggur (K-31) + afkir semua produk (K-35, nol) + varians (nol) + pos blok yang tidak dipakai (nol, K-17: cukai, penurunan nilai, garansi, amortisasi pengembangan, royalti, hak pengembalian, usang).

**K-38 Angka engine yang dipakai lapis umum.**
- Upah harian dan borongan kelompok LANGSUNG yang dikirim ke lapis umum (K-52) = upah variabel semua produk (K-33 bagian 1) + biaya shift semua stasiun (K-22a). Angka engine "upah harian dan borongan" sendiri (pos rinci) **tidak** memuat biaya shift; penjumlahan dengan biaya shift baru terjadi di angka yang dikirim ke lapis umum.
- Overhead pabrik tunai = jumlah biaya pool 4–10 (bagian dasar + bagian mengikuti kegiatan) + energi proses semua produk. Angka ini masuk akrual (K-66) dan dasar pembelian non-bahan (K-81, K-92).
- Pembelian bahan (Rp) semua bahan masuk PPN masukan (K-81) dan utang usaha bahan (K-91).
- Kebutuhan operator semua stasiun (K-20, termasuk shift tambahan) dan jumlah pekerja harian hanya masuk cek jumlah orang lapis umum (memo).
- Persediaan (K-94) = saldo bahan + barang dalam proses + barang jadi.
- Engine tidak punya aset operasi lain, liabilitas operasi lain, aset tetap sendiri, beban keuangan, pendapatan investasi, PPh final, atau koreksi fiskal di paket ini: semuanya nol.

---

## F. Beban penjualan

**K-40† Pengiriman.** Volume jual (unit dikirim, semua produk, sebelum retur) per kanal × ongkos kirim per unit kanal itu. Meter kabel dan unit panel atau lampu dijumlah apa adanya, dengan satu ongkos per unit untuk kanal itu (mis. distributor listrik: 60 × (meter kabel + unit lampu)). Tidak diindeks. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.KIRIM_UNIT.

**K-41 Komisi.** Pendapatan neto kanal × persen komisi kanal itu. Dibayar tunai di bulan yang sama, tanpa PPN masukan dan tanpa utang.
Input: L1.8.KOMISI_PCT.

**K-42 Promosi.** Dasar promosi × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.PROMOSI_DASAR.

**K-43 Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Pengiriman + komisi + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL + beban kerugian piutang (K-90) + beban penjualan khusus engine per kanal (K-13; kosong di paket ini). Tidak ada biaya tarik dan musnah retur. Beban penjualan khusus engine, bila diisi, kena PPN masukan dan masuk utang lain-lain.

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

**K-50 Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG, TIDAK_LANGSUNG, STAF_PABRIK, JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di PRD-23). Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = (jam orang di stasiun berbasis JAM × tarif jam harian + unit keluar stasiun berbasis BORONG × tarif borongan stasiun itu, atau tarif khusus produk bila diisi) × indeks upah × (1 + skenario upah), **ditambah biaya shift tambahan semua stasiun (K-22a)**. Penjumlahan dengan biaya shift terjadi di angka yang dikirim engine ke lapis umum (K-38); angka engine "upah harian dan borongan" sendiri (pos rinci, K-33 bagian 1) tanpa biaya shift. Jam orang dan unit keluar dijumlah atas semua produk (K-22, K-21a). Di paket ini hanya fabrikasi box panel yang berbasis JAM dan hanya perakitan lampu yang berbasis BORONG (950 per lampu keluar). Stasiun berbasis BULANAN tidak menimbulkan upah harian; pekerjanya dibayar lewat gaji bulanan kelompok LANGSUNG. Pembebanan ke produk di K-33.
Input: L2.E2.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN, L2.E2.TARIF_BORONG, L2.E2.TARIF_BORONG_PRODUK (ketiga baris engine diisi lapis khusus atau kosong, lihat K-33).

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

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian/borongan (K-52, termasuk biaya shift tambahan, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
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

**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Nilai kini dihitung dari pembayaran sewa yang diisi; di paket ini pembayaran sama setiap bulan sejak bulan mulai, dan sebelum bulan mulai tidak ada pembayaran.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka. Aset hak guna awal sama besar.
- Pada bulan mulai: aset hak guna dan liabilitas bertambah sebesar nilai itu, pembayaran pertama langsung mengurangi liabilitas, dan bunga bulan itu nol.
- Bulan berikutnya: bunga = saldo liabilitas akhir bulan lalu × tarif ÷ 12; liabilitas akhir = awal + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa, dengan tujuan yang sama seperti K-62. Sewa gudang drum dan barang jadi bertujuan PABRIK dan mulai Februari, jadi penyusutannya masuk pool 3 (K-29) mulai Februari.
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka biaya dibayar di muka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ masa manfaat yang diisi, atau ÷ sisa masa saldo awal bila sisa masa itu diisi (kosong di paket ini); cicilan berhenti saat saldo pembuka habis. Cicilan saldo pembuka dan cicilan pembayaran baru dijumlahkan.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead pabrik tunai (K-38: pool 4–10, bagian dasar dan bagian mengikuti kegiatan, + energi proses)) bulan itu × hari akrual ÷ hari kalender. Akrual tanpa PPN. Lihat juga K-92: hari akrual dan hari utang lain-lain adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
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

**K-80† PPN keluaran.** Terutang pada bulan penjualan. Dasar = jumlah atas kanal dari (pendapatan neto kanal, semua produk, setelah potongan, klaim, retur) × porsi kena PPN kanal itu, ditambah penjualan afal (K-15, seluruhnya kena PPN). PPN keluaran = dasar × tarif PPN. Keempat kanal berporsi 1.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bahan (K-26, semua bahan) + dasar pembelian non-bahan + belanja modal. Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead pabrik tunai (K-38: pool 4–10, bagian dasar dan bagian mengikuti kegiatan) + energi proses + pengiriman + promosi + listing + beban penjualan khusus engine (kosong). PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan. Satu porsi berlaku untuk semua jenis pembelian.

Tidak masuk dasar PPN masukan: gaji, upah, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96).

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Jadi beban bulanan bisa negatif bila laba kumulatif turun. Koreksi fiskal positif menambah penghasilan kena pajak. Rugi fiskal awal adalah angka tetap untuk setahun.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96); tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86 PPh final.** Tidak ada penghasilan final di PRD-23 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = pendapatan neto kanal bulan itu × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Pendapatan neto kanal adalah jumlah semua produk. Piutang termasuk PPN; penjualan afal tidak menimbulkan piutang. Cadangan kerugian kanal = saldo piutang kanal × persen cadangan. Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (disajikan di beban penjualan). Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91† Utang usaha bahan.** Saldo = pembelian bahan bulan itu (semua bahan) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92 Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.

**K-93 Uang muka.** Uang muka pelanggan (per kanal) dan uang muka pemasok diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Uang muka pelanggan tidak dikenai PPN dalam model.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94 Persediaan di neraca.** Persediaan = saldo bahan + barang dalam proses + barang jadi (semua produk), dikurangi cadangan penurunan nilai (nol).

**K-95† Aset modal kerja.** (Piutang dana talangan tidak dipakai di PRD-23; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (nol, K-17) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol). **PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96).

**K-96† Liabilitas modal kerja.** Utang usaha bahan + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain engine (nol, K-17). Saldo PPN atau PPh yang lebih bayar masuk sebagai angka negatif dan mengurangi pos ini.

---

## N. Laporan

**K-100 Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-16)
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
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap + aset dalam penyelesaian + aset hak guna + saldo pajak tangguhan neto (**bertanda**, K-85; saldo negatif mengurangi jumlah aset) + kas dibatasi lain dan nilai wajar derivatif (nol, K-68).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset
  - − kenaikan aset modal kerja (K-95, termasuk persediaan, piutang neto, dan biaya dibayar di muka)
  - \+ kenaikan liabilitas modal kerja (K-96, termasuk perubahan saldo PPN dan utang PPh bertanda)
  - \+ penyesuaian pengukuran kembali imbalan kerja (pos nonkas yang ikut mengubah liabilitas imbalan kerja)
  - − laba selisih kurs nonkas
  - − perubahan nilai wajar derivatif di laba rugi + kas derivatif

  Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal), dan pembayaran biaya dibayar di muka berada di operasi.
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

## O. Pos memo, akun TB laba rugi, dan definisi pos rinci

**O.1 Pos yang tidak memengaruhi laporan.** Pos berikut adalah memo, analisis, atau cek, dan tidak masuk KUNCI kecuali yang tercantum di `POS-RINCI.csv`:
- di engine: kapasitas per bulan (dengan dan tanpa shift tambahan), cek kapasitas unit, mesin, dan jam orang (jam orang tersedia shift dasar dan jam orang termasuk shift tambahan), kebutuhan operator per stasiun (K-20, termasuk shift tambahan), stasiun penentu, unit terjual per produk, harga bersih per unit, laba kotor dan margin per unit, bagian variabel beban pokok dan overhead variabel per produk, cek alokasi habis, cek upah langsung habis terbagi, cek mutasi bahan dan barang jadi (saldo Rp = unit × harga rata-rata), dan cek pemakaian lawan buku besar;
- di lapis khusus: utilisasi per stasiun dan utilisasi stranding dan ekstrusi, selisih pemakaian bahan dalam rupiah, analisis per unit (harga bersih, biaya per unit, bahan, upah, energi, overhead, biaya konversi, barang dalam proses, margin, margin panel, biaya box panel dari pelat dan cat, penyusutan pabrik per unit menurut jam mesin, biaya tunai per unit), nilai tembaga per unit (resep rod × harga rata-rata rod), premi konversi (harga bersih − nilai tembaga), selisih waktu harga tembaga (harga beli bulan itu − harga rata-rata, × resep rod), hasil tembaga di drawing (unit keluar ÷ unit masuk drawing; nol untuk produk yang tidak lewat drawing), harga lot terpakai (= harga rata-rata bahan), volume jual per produk, pendapatan neto kabel dan panel, biaya kapasitas menganggur, persediaan total (jumlah ulang), dan cek jam teknisi lawan jam estimasi panel;
- lapis umum: analisis kontribusi (biaya variabel, biaya tetap, rasio kontribusi, titik impas, DOL, margin keamanan) dan cek jumlah orang (jumlah orang LANGSUNG + pekerja harian lawan kebutuhan operator semua stasiun, K-20).

Pembanding aktual (surat jalan dan kuantitas diterima, pemakaian bahan aktual, komponen kurang, neraca massa tembaga: kg rod keluar, kg di kabel, kg scrap, kg susut; biaya pesanan panel diserahkan, meter keluar ekstruder, dirilis, grade B, dan dipotong; mutasi barang jadi menurut GL; input, hasil baik, dan reject fisik; penjualan bruto menurut GL; kelompok akun GL dan overhead menurut GL) kosong pada bulan BP, dan cek yang merujuknya tidak dinilai.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L3.PRD23.SJ_AKTUAL, L3.PRD23.TERIMA_AKTUAL, L3.PRD23.PAKAI_AKTUAL, L3.PRD23.KOMPONEN_KURANG, L3.PRD23.KG_ROD_KELUAR, L3.PRD23.KG_DI_KABEL, L3.PRD23.KG_SCRAP_CU, L3.PRD23.KG_SUSUT_CU, L3.PRD23.BIAYA_PESANAN_SERAH, L3.PRD23.M_KELUAR_EXTRUDER, L3.PRD23.M_DIRILIS, L3.PRD23.M_GRADE_B, L3.PRD23.M_DIPOTONG, L3.PRD23.GL_MUTASI_JADI, L3.PRD23.INPUT_FISIK, L3.PRD23.BAIK_FISIK, L3.PRD23.REJECT_FISIK, L3.PRD23.PDPT_GL, L3.PRD23.KELOMPOK_GL, L2.E2.GARANSI_PAKAI_GL.

**O.2 Isi akun TB laba rugi.** Neraca saldo pembuka (`tb_awal.csv`) hanya berisi akun neraca, jadi setiap akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = **jumlah kumulatif** Januari sampai bulan itu, debit positif: beban, potongan, klaim, dan retur bertanda positif; pendapatan dan akun pengurang beban bertanda negatif. Biaya pabrik dicatat **menurut sifatnya** di akun SDM, penyusutan, overhead, dan energi. Bagian yang bulan itu dibebankan ke produk dikeluarkan lagi dari beban lewat akun pengurang BIAYA_DISERAP karena menjadi persediaan, lalu menjadi beban lewat HPP pada saat barangnya terjual. Jadi biaya konversi **tidak** tercatat dua kali. Yang masih tercatat ulang hanya beban kapasitas menganggur: biayanya sudah ada di akun menurut sifat dan muncul sekali lagi di IDLE, akun reklasifikasi yang belum punya akun lawan. Laporan laba rugi tetap dihitung dari kebijakan K-100, bukan dari TB.

| Akun | Isi (per bulan, lalu dikumulatifkan) |
|---|---|
| PENJUALAN | Pendapatan kotor semua produk × kanal (K-10, K-10a), sebelum potongan, klaim, dan retur; kredit |
| POTONGAN, KLAIM, RETUR | Potongan dagang (K-11), klaim (K-12; nol), dan retur (K-13) semua produk × kanal; masing-masing debit |
| PDPT_SAMPINGAN | Penjualan afal semua produk (K-15): kabel instalasi, kabel daya, lampu; kredit |
| HPP | Beban pokok produk saja (K-35: volume jual × biaya per unit), tanpa kapasitas menganggur dan afkir |
| IDLE | Beban kapasitas menganggur (K-31); di masukan ini hanya Februari yang menambah |
| AFKIR | Afkir barang jadi dihapus (K-35); nol di paket ini |
| BIAYA_DISERAP | Pengurang beban: biaya konversi pabrik yang bulan itu dibebankan ke produk dan masuk barang dalam proses, semua produk = upah langsung per produk (K-33, ketiga bagian, termasuk biaya shift tambahan) + energi proses (K-28) + overhead per produk (K-32: alokasi pool variabel dan tetap terserap + bagian mengikuti kegiatan K-29a). **Tidak termasuk** biaya bahan dan beban kapasitas menganggur. Nilainya menurut **produksi** bulan itu, bukan penjualan. Bersaldo **kredit**, ditulis negatif |
| KAPITALISASI_BIAYA | Pengurang beban: biaya SDM pabrik yang dikapitalisasi menjadi aset pengembangan produk; nol di paket ini karena porsi dikapitalisasi kosong (K-17). Biaya konversi yang masuk persediaan **bukan** di akun ini, melainkan di BIAYA_DISERAP |
| VARIANS, BEBAN_NRV, JUAL_KHUSUS, K18_\*, K3_ROYALTI, K20_BEBAN_HAK_KEMBALI | Nol (K-36, K-17) |
| ENERGI | Energi proses semua produk (K-28) |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | Nilai pool 4, 5, 6: bagian dasar + bagian mengikuti kegiatan (K-29, K-29a), sebelum alokasi |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | Nilai pool 7–10 (K-29), sebelum alokasi |
| GAJI_POKOK | Gaji bulanan termasuk lembur (K-51), lima kelompok |
| UPAH_HARIAN | Upah harian dan borongan kelompok LANGSUNG yang dikirim ke lapis umum, **termasuk** biaya shift tambahan (K-38, K-52) |
| THR, BONUS | Akrual THR dan bonus (K-53, K-54), lima kelompok |
| BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | Iuran BPJS perusahaan per program (K-55), lima kelompok |
| IMBALAN | Beban imbalan kerja (K-57) |
| KIRIM, KOMISI, PROMOSI, LISTING, CKPN_BEBAN | K-40, K-41, K-42, K-43, dan beban kerugian piutang (K-90) |
| GA_\* (14 akun) | Beban umum tunai per jenis (K-45), semua departemen; di masukan ini hanya sewa kantor, jasa profesional, dan ATK yang tidak nol |
| AMORT_PREPAID | Amortisasi biaya dibayar di muka (K-65) |
| PENY | Penyusutan semua aset tetap, semua tujuan (K-62) |
| PENY_ROU | Penyusutan aset hak guna (K-64) |
| BUNGA_SEWA, BUNGA_BANK | Bunga sewa (K-64) dan bunga pinjaman berjangka + revolver (K-70, K-71) |
| PDPT_BUNGA, LAIN_LAIN | Pendapatan bunga dan pendapatan (beban) lain-lain input (K-100); kredit bila pendapatan |
| LABA_JUAL_ASET | Laba (rugi) pelepasan aset tetap (K-63); kredit bila laba |
| PAJAK_KINI | Beban pajak kini (K-83) |
| PAJAK_TANGGUHAN, PPH_FINAL, PROVISI_BEBAN, JASA_MANAJEMEN, SELISIH_KURS, DERIVATIF_LR | Nol di masukan ini |

Hubungan kontrol TB setiap akhir bulan:
- Jumlah semua akun neraca = nol; akun SALDO_LABA di TB sudah memuat laba tahun berjalan.
- Jumlah semua akun laba rugi (kumulatif, debit positif) = − laba bersih kumulatif + saldo IDLE. IDLE satu-satunya akun reklasifikasi tanpa akun lawan di paket ini; tanpa IDLE, jumlah akun laba rugi sama dengan minus laba bersih kumulatif.
- Besar BIAYA_DISERAP (tanpa tanda) = biaya SDM kelompok LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK (K-58) + penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64) + ketujuh akun OVH_ + ENERGI − IDLE, semuanya kumulatif.
- HPP = biaya bahan yang dipakai (K-27) + besar BIAYA_DISERAP − kenaikan saldo barang dalam proses dan barang jadi sejak saldo pembuka, semuanya kumulatif. Karena itu BIAYA_DISERAP tidak sama dengan bagian konversi di beban pokok; selisihnya adalah perubahan persediaan.

**O.3 Definisi pos rinci.** Satu kalimat per pos di `POS-RINCI.csv`; semua angka per bulan, bukan kumulatif. "Unit" berarti meter untuk kabel dan unit untuk panel dan lampu.

| Pos | Termasuk | Tidak termasuk |
|---|---|---|
| L2.E2.INPUT_STASIUN | Unit masuk stasiun per produk × stasiun (K-21a) | Nol untuk stasiun yang tidak dilewati |
| L2.E2.OUTPUT_STASIUN | Unit masuk × (1 − reject stasiun) (K-21a) | Nol untuk stasiun yang tidak dilewati |
| L2.E2.INPUT_UNIT | Input produksi = unit masuk stasiun pertama yang dilewati (K-21a) | Pengurangan rework (rework hanya mengurangi pemakaian bahan MASUK, K-25) |
| L2.E2.VOL_PROD | Unit bagus diproduksi (K-23) | Reject |
| L2.E2.STOK_JADI_UNIT | Stok barang jadi akhir (unit) sesudah jual (K-23) | — |
| L2.E2.JAM_TERSEDIA | Jam tersedia shift dasar (K-20) | Jam shift tambahan |
| L2.E2.JAM_MESIN | Jam mesin dibutuhkan per stasiun, semua produk (K-22) | — |
| L2.E2.JAM_ORANG | Jam orang dibutuhkan per stasiun, semua produk, dengan jam orang per unit menurut golongan stasiun (K-22) | Jam estimasi panel |
| L2.E2.JAM_MESIN_P | Jam mesin per produk, semua stasiun (K-22) | — |
| L2.E2.JAM_ORANG_P | Jam orang per produk, semua stasiun, apa pun basis upahnya (K-22) | — |
| L2.E2.UTIL_PENENTU | Utilisasi tertinggi di antara stasiun, terhadap jam shift dasar, sebagai pecahan (K-22) | Jam shift tambahan |
| L2.E2.FAKTOR_SERAP | min(1; utilisasi penentu ÷ normal) (K-31) | — |
| L2.E2.SHIFT_AKTIF | Jumlah shift tambahan dibuka per stasiun (bilangan bulat, K-22a) | — |
| L2.E2.BIAYA_SHIFT | Biaya shift tambahan per stasiun, sudah diindeks upah (K-22a) | — |
| L2.E2.HC_STASIUN | Kebutuhan operator per stasiun = operator per lini × lini × (shift dasar + shift tambahan dibuka) (K-20) | Pekerja harian |
| L2.E2.SHIFT_PRODUK | Biaya shift tambahan yang dibebankan ke produk (K-33 bagian 2) | Upah variabel dan sisa upah |
| L2.E2.PDPT_KOTOR | Volume jual setelah skenario × harga daftar terikat tembaga setelah skenario (K-10, K-10a) | Afal |
| L2.E2.PDPT_NETO | Kotor − potongan − klaim − retur (K-14) | Afal |
| L2.E2.PDPT_GRADE2 | Penjualan afal per produk (K-15) | — |
| L2.E2.HARGA_BAHAN | Harga landed per satuan diterima setelah kurs dan skenario (K-26) | PPN |
| L2.E2.PAKAI_STD | Pemakaian menurut basis pakai sesudah rework (MASUK), dari unit keluar stasiun titik pakai (PROSES), atau dari unit bagus (BAGUS) (K-25) | Selisih pemakaian |
| L2.E2.PAKAI | Pemakaian rencana produk × bahan = pemakaian menurut basis × (1 + selisih pemakaian) (K-25) | — |
| L2.E2.PAKAI_M | Jumlah pemakaian rencana per bahan atas produk (K-25) | — |
| L2.E2.BELI_RP | Pembelian satuan × harga bahan (K-26) | PPN |
| L2.E2.HARGA_RATA | Harga rata-rata tertimbang bulan itu (K-27) | — |
| L2.E2.SALDO_BAHAN | Saldo persediaan bahan akhir (Rp) (K-27) | — |
| L2.E2.UPAH_VARIABEL | Upah jam harian (stasiun JAM: fabrikasi box panel) + borongan (stasiun BORONG: perakitan lampu) semua produk, sudah diindeks (K-33 bagian 1) | **Biaya shift tambahan** (baru ditambahkan di angka ke lapis umum, K-38) |
| L2.E2.UPAH_VAR_PRODUK | Bagian 1 K-33 per produk | Biaya shift dan sisa upah |
| L2.E2.UPAH_PRODUK | Upah langsung per produk = bagian 1 + 2 + 3 K-33 | — |
| L2.E2.ENERGI | Energi proses per produk (K-28) | Pool listrik pabrik |
| L2.E2.POOL_LISTRIK_GERAK | Bagian mengikuti kegiatan pool listrik (K-29a) | Bagian dasar |
| L2.E2.POOL_NILAI | Nilai sepuluh pool; untuk pool 4–6 hanya bagian dasar (K-29, K-32 butir 1) | Bagian mengikuti kegiatan |
| L2.E2.IDLE | Bagian tetap pool yang tidak terserap (K-31) | — |
| L2.E2.OVH_GERAK | Bagian mengikuti kegiatan ketiga pool yang dibebankan ke produk (K-29a) | Alokasi pool |
| L2.E2.OVH_PRODUK | Alokasi pool (variabel + tetap terserap) + bagian mengikuti kegiatan per produk (K-32) | Energi proses, upah langsung |
| L2.E2.BIAYA_PROD | Bahan + upah langsung + energi + overhead per produk (K-34) | WIP awal |
| L2.E2.SALDO_WIP | Saldo barang dalam proses akhir (K-34) | — |
| L2.E2.HPP_UNIT | Biaya rata-rata per unit barang jadi bulan itu (K-35) | — |
| L2.E2.HPP | Beban pokok produk = volume jual × biaya per unit (K-35) | Afkir, kapasitas menganggur |
| L2.E2.SALDO_JADI | Saldo barang jadi akhir (Rp) (K-35) | — |

---

## P. Anggota dimensi, isian teks, dan pembagi

**(a) Dimensi, anggota, dan atribut yang dipakai masukan.** Daftar resmi ada di `masukan/anggota.csv`; urutan baris di sana adalah urutan anggota.

Lingkup `E2` (daftar ini mengisi L2.E2.PRODUK, L2.E2.KANAL, L2.E2.STASIUN, L2.E2.BAHAN, L2.E2.JENIS_ENERGI, L2.E2.POOL dan menggantikan daftar di L3.PRD23.PRODUK, L3.PRD23.KANAL, L3.PRD23.STASIUN, L3.PRD23.BAHAN, L3.PRD23.JENIS_ENERGI):
- produk `p`: `kabel instalasi` (meter), `kabel daya` (meter), `panel listrik` (unit), `lampu dan perlengkapan` (unit). Nama `kabel instalasi`, `kabel daya`, dan `panel listrik` dirujuk langsung oleh memo lapis khusus;
- kanal `c`: `distributor listrik`, `kontraktor dan proyek`, `pabrik pengguna`, `daring`; semuanya kena PPN penuh (porsi kena PPN 1). Kanal dipakai bersama lapis umum (piutang, cadangan, porsi kena PPN, komisi, pengiriman, listing);
- stasiun `s`, **berurutan dari hulu** (urutan ini menentukan faktor hilir dan input produksi, K-21a): `drawing dan annealing`, `stranding dan ekstrusi`, `uji dan rilis kabel`, `fabrikasi box panel`, `perakitan dan FAT panel`, `perakitan lampu`. Dua atribut:
  - `L3.PRD23.GRUP_STASIUN` = golongan sumber jam orang (K-22): `PANEL` untuk perakitan dan FAT panel; `LAIN` untuk lima stasiun lainnya;
  - `L3.PRD23.BASIS_UPAH_L3` = basis upah (K-33): `BULANAN` untuk drawing dan annealing, stranding dan ekstrusi, uji dan rilis kabel, dan perakitan dan FAT panel; `JAM` untuk fabrikasi box panel; `BORONG` untuk perakitan lampu.
  Nilai yang sama juga ditulis di `isian.csv`. Nama `perakitan dan FAT panel` (tujuan jam teknisi), `drawing dan annealing`, dan `stranding dan ekstrusi` dirujuk langsung oleh rumus atau memo lapis khusus dan wajib persis;
- bahan `m`: `rod tembaga` (kg), `compound insulasi dan selubung` (kg), `komponen panel` (satuan komponen), `pelat baja` (kg), `cat` (kg), `komponen lampu` (satuan komponen), `kemasan dan drum` (satu drum, peti, atau karton). Ketujuh nama dirujuk langsung oleh baris resep lapis khusus (K-24) dan wajib persis. Atribut kelompok kemasan (`L3.PRD23.KELOMPOK_KEMASAN`) tidak diisi untuk bahan mana pun;
- energi `j`: `listrik`, `gas`;
- pool `g`, **berurutan** seperti tabel K-29: `SDM tidak langsung`, `staf pabrik`, `penyusutan pabrik`, `listrik pabrik`, `air dan utilitas`, `pemeliharaan mesin`, `pemeliharaan bangunan`, `rumah tangga pabrik`, `mutu dan sanitasi`, `asuransi pabrik`. Porsi variabel pool (K-30) diisi menurut nama ini.

Lingkup `L1`:
- kelompok SDM `k`: `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` (wajib persis);
- tujuan `u`: `PABRIK`, `JUAL`, `UMUM` (wajib persis);
- departemen `d`: `keuangan dan umum`;
- aset `a` dengan atribut tujuan (`L1.11.TUJUAN`): `mesin drawing dan ekstrusi` (PABRIK), `peralatan uji dan panel` (PABRIK), `lini ekstrusi baru` (PABRIK; aset baru, belanja Januari dan Februari, siap pakai Maret), `kendaraan distribusi` (JUAL; dilepas Maret), `peralatan kantor` (UMUM);
- sewa `l`: `gudang drum dan barang jadi`, tujuan PABRIK (`L1.12.TUJUAN_SEWA`), mulai Februari;
- fasilitas `f` dengan atribut jenis (`L1.12.JENIS`): `kredit investasi` (BERJANGKA), `rekening koran` (REVOLVER).

Isian teks di `isian.csv` (bukan angka): status bulan `BP` (L1.1.STATUS); penanda rute `YA` (L2.E2.TIDAK_LEWAT, lima belas sel produk × stasiun, K-21); penanda titik pakai `YA` (L2.E2.STASIUN_PROSES: fabrikasi box panel dan perakitan lampu, K-25); basis pakai `MASUK`, `PROSES`, `BAGUS` (L2.E2.BASIS_PAKAI, K-25); golongan stasiun dan basis upah seperti di atas. Isian berperiode menimpa isian `*` untuk bulan itu.

**(b) Pembagi yang bisa nol dan perlakuannya.** Pada masukan ini tidak ada pembagi bernilai nol di hitungan yang sampai ke laporan: panjang per drum diisi untuk keempat produk, semua stasiun punya jam kerja kotor, jam tersedia, dan jam mesin positif, setiap bahan punya stok awal, setiap produk punya stok awal dan produksi, dan jumlah basis setiap pool positif. Pembagi nol hanya muncul di memo hasil tembaga di drawing untuk panel dan lampu (unit masuk drawing nol, hasil nol). Perlakuan bila nol:
- panjang per drum (K-24): resep kemasan dan drum nol;
- 1 − susut terima (K-26): harga landed nol;
- jam kerja kotor stasiun (K-20): bagian setup dari persen henti nol;
- jam tersedia shift dasar (K-22): utilisasi nol; jam satu shift (K-22a): tidak ada shift dibuka;
- stok satuan awal + pembelian bahan (K-27): harga rata-rata nol;
- stok barang jadi awal + produksi (K-35): biaya per unit nol;
- jumlah basis pool semua produk (K-31, K-32): pool itu tidak dialokasi dan seluruh bagian variabel dan tetap terserapnya masuk beban kapasitas menganggur;
- jumlah jam mesin semua produk (K-29a): bagian mengikuti kegiatan tidak dialokasi ke produk; jam mesin stasiun (K-33 bagian 2): biaya shift stasiun itu tidak dialokasi;
- volume jual produk (harga bersih per unit, memo) dan volume produksi produk (analisis per unit, memo): nol;
- **tanpa penjaga** (mesin memberi galat, bukan nol): utilisasi kapasitas normal (K-31), jumlah jam orang semua produk (K-33 bagian 3), dan hasil kali (1 − reject) di stasiun yang dilewati (K-21a; reject 100%). Ketiganya tidak nol di masukan ini.
