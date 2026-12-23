# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-45 (tambang terbuka batubara atau bijih: produk kualitas utama dan produk blending kualitas rendah)

Paket: lapis 1 umum, engine E3 (konversi rendemen: bahan masuk, rendemen per tahap, produk ikutan), lapis khusus PRD-45 (penggalian dan pengupasan oleh kontraktor per bcm dan per ton, crushing dan blending sendiri sebagai tahap penentu dengan shift tambahan, angkutan kontraktor ke pelabuhan, pemuatan; harga dari harga acuan dan kualitas; royalti, deplesi properti tambang, dan provisi reklamasi).
Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, dan BP-SKEMA §1–§3.

Dokumen ini menjelaskan cara templat **dimaksudkan** menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03 dan PRD-01; kebijakan yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, dan untuk yang bertanda itu jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus engine E3 dan PRD-45. Masukan (`masukan/`) sudah ditetapkan; kebijakan ini menerangkan cara menghitung dari masukan itu.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan produk, produk ikutan, dan jasa kontraktor adalah **ton**; volume pengupasan dalam bcm; solar dalam liter; listrik dalam kWh; kualitas dalam kal per satuan; cadangan dalam ton. Harga dan tarif per satuan berarti per ton (atau per bcm, per liter, per kWh, per jam). Ton dan jam boleh pecahan. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga jual, harga bahan, dan tarif jasa adalah harga **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03 Nilai bulan berikut di bulan terakhir.** Beberapa target stok memakai arus bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral).

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur. Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan (mis. Minggu).
Input: L1.1.HARI_LIBUR.

**K-06 Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians produksi dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah yang diisi di Januari sudah berlaku penuh di Januari. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), semua pool overhead pabrik tunai dasar dan tarif pool (K-29, K-29a), dan harga energi proses (solar dan listrik, K-28).
- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian, tarif borongan (K-52), dan biaya per shift tambahan (K-22a).
- Tidak diindeks (nilai nominal bulan itu): harga acuan dan harga jual, harga jasa kontraktor (tarif per bcm, eskalasi BBM, tarif gali, tarif angkut), harga jual produk ikutan, tarif royalti, pengeluaran properti tambang, estimasi biaya penutupan, pencairan reklamasi, ongkos kirim per ton, listing, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume jual (SKEN_VOL; ikut menggerakkan royalti); harga jual daftar, harga jual produk ikutan, dan harga acuan untuk royalti (SKEN_HARGA); harga jasa kontraktor (SKEN_BAHAN); harga energi proses dan pool listrik pabrik, baik bagian dasar maupun bagian bertarif (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, tarif borongan, dan biaya per shift tambahan (SKEN_UPAH).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09 Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD dikonversi dengan kurs bulan itu (di PRD-45 kosong). Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada skenario dasar seluruhnya kosong.
Input: L1.1.KURS, L2.E3.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

## B. Penjualan, pendapatan, dan royalti (engine E3)

**K-10 Pengakuan pendapatan dan harga daftar.** Pendapatan diakui pada bulan produk dimuat ke kapal pembeli (tonase final). Tidak ada pendapatan diterima di muka, konsinyasi, atau kontrak menurut progres. Volume jual per produk × kanal (ton) = target penjualan bulanan per kontrak × (1 + skenario volume). Pendapatan kotor = volume jual × harga daftar × (1 + skenario harga).
Harga daftar per produk × kanal (Rp per ton, tanpa PPN, tidak diindeks) = harga acuan bulan itu × (kualitas jual produk ÷ kualitas harga acuan) × (1 + penyesuaian harga kanal). Kualitas dalam kal per satuan; bila kualitas acuan nol, harga daftar nol. Penyesuaian kanal yang tidak diisi bernilai nol (di masukan ini produk kualitas utama di kanal kontrak pembeli utama tanpa penyesuaian). Kualitas **rencana** tidak dipakai di harga; ia hanya untuk memo dilusi (bagian O.1). Harga daftar tercantum sebagai pos rinci L3.PRD45.HARGA_DAFTAR.
Input: L3.PRD45.TARGET_JUAL (mengisi L2.E3.VOL_JUAL; jangan mengisi L2.E3.VOL_JUAL), L3.PRD45.HARGA_ACUAN, L3.PRD45.KUALITAS_JUAL, L3.PRD45.KUALITAS_ACUAN, L3.PRD45.PREMI_KANAL (ketiganya lewat harga daftar mengisi L2.E3.HARGA; jangan mengisi L2.E3.HARGA).

**K-11 Potongan dagang.** Persen dari pendapatan kotor, per produk × kanal, dipotong di faktur. Mengurangi pendapatan dan dasar PPN. Di masukan ini hanya kanal kontrak pembeli utama yang punya potongan.
Input: L2.E3.DISKON_PCT.

**K-12 Klaim pelanggan.** Persen dari pendapatan kotor (bukan dari pendapatan sesudah potongan). Mengurangi pendapatan dan dasar PPN pada bulan penjualan. Di masukan ini hanya kanal pembeli spot yang punya klaim (klaim kualitas dan tonase).
Input: L2.E3.KLAIM_PCT.

**K-13 Retur.** Retur = persen retur × (pendapatan kotor − potongan dagang), diakui pada bulan penjualan. Di masukan ini persen retur kosong, jadi retur nol. Barang retur tidak kembali ke persediaan; beban pokok tetap dihitung dari volume yang dikirim.
Input: L2.E3.RETUR_PCT (kosong). L2.E3.BEBAN_JUAL_LAIN kosong.

**K-14 Pendapatan neto.** Per produk × kanal = kotor − potongan − klaim − retur. Pendapatan neto per kanal (jumlah atas kedua produk) adalah dasar piutang, PPN keluaran, dan komisi.

**K-15 Penjualan produk ikutan.** Satu jenis produk ikutan, "low grade dan fines terjual", terbentuk di dua tahap (K-23a) dan dijual dari persediaannya (K-23b). Pendapatannya = ton produk ikutan terjual × harga jual produk ikutan × (1 + skenario harga), disajikan sebagai bagian pendapatan bersih ("penjualan produk sampingan"), dianggap tunai (tanpa piutang), dan dikenai PPN keluaran penuh pada tarif umum (tanpa porsi kena PPN kanal). Harga jual produk ikutan diisi langsung di engine (Rp per ton, tetap ketiga bulan, tidak diindeks).
Beban olah dan jual produk ikutan = pendapatan produk ikutan × persen biaya olah dan jual. Beban ini disajikan di beban penjualan (K-44), kena PPN masukan, dan masuk utang lain-lain.
Input: L2.E3.HARGA_IKUTAN, L2.E3.BIAYA_IKUTAN_PCT.

**K-16 Pendapatan total.** Pendapatan bersih di laporan = jumlah pendapatan neto semua produk dan kanal + penjualan produk ikutan. Tidak ada kanal internal (porsi penjualan internal kosong), jadi tidak ada eliminasi.
Input: L2.E3.PORSI_INTERNAL (kosong).

**K-17 Blok engine yang tidak dipakai bisnis ini.** Kontrak menurut progres, cukai dan pita, pajak rokok, PPN berbasis harga eceran, cadangan penurunan nilai barang jadi, kemasan beredar dan jaminannya, harga bahan dalam USD, refraksi bahan, hari stok bahan, tarif borongan per produk, bahan kembali ke proses (rework), selisih pemakaian bahan, hak ambil-atau-bayar bahan, dan tanda "produk tidak melalui tahap": semuanya netral karena inputnya kosong. Bila tanda "tidak melalui tahap" diisi YA untuk suatu produk dan tahap, produk itu tidak masuk tahap tersebut (ton masuk, jam, energi, dan produk ikutan tahap itu nol) dan rendemennya di tahap itu dianggap 1. Di paket ini kedua produk melewati keempat tahap. Royalti, aset tetap yang dikelola engine (properti tambang), dan provisi yang dikelola engine (reklamasi) **dipakai** di paket ini: lihat K-18, K-39, dan K-39a. Hak ambil-atau-bayar bahan (pembayaran kepada pemasok atas bahan yang belum diambil) juga kosong. Bila diisi: saldo hak = saldo bulan lalu + pembayaran − pemakaian − bagian yang hangus, dan disajikan sebagai aset operasi lain engine (K-95), bukan aset tetap; pemakaian dan bagian yang hangus masuk beban pokok (K-37), tetapi bukan penyusutan atau deplesi (K-101); pembayarannya arus kas operasi dan masuk dasar PPN masukan bulan itu (K-81) tanpa menimbulkan utang.
Input: L2.E3.NILAI_KONTRAK, L2.E3.PCT_SELESAI, L2.E3.PUNGUT_TARIF, L2.E3.PUNGUT_PAJAK_PCT, L2.E3.PUNGUT_PORSI_KELUAR, L2.E3.PUNGUT_RUSAK_PCT, L2.E3.PUNGUT_DIO_PITA, L2.E3.PUNGUT_TUNDA_PCT, L2.E3.PUNGUT_HARI_TUNDA, L2.E3.PUNGUT_JAMINAN_PCT, L2.E3.PUNGUT_REFUND_PCT, L2.E3.PPN_HT_HJE, L2.E3.PPN_HT_TARIF, L2.E3.CAD_NRV_UNIT, L2.E3.KEMASAN, L2.E3.KEM_HARGA, L2.E3.KEM_BELI, L2.E3.KEM_KELUAR, L2.E3.KEM_KEMBALI_PCT, L2.E3.KEM_HILANG_PCT, L2.E3.KEM_PUTARAN, L2.E3.KEM_JAMINAN_UNIT, L2.E3.HARGA_USD, L2.E3.REFAKSI_PCT, L2.E3.DIO_BAHAN, L2.E3.TARIF_BORONG_PRODUK, L2.E3.REWORK_PCT, L2.E3.SELISIH_PAKAI, L2.E3.TIDAK_LEWAT, L2.E3.BAYAR_HAK_BAHAN, L2.E3.PAKAI_HAK_BAHAN, L2.E3.HANGUS_HAK_BAHAN.
Saldo awal (nol): L2.E3.SALDO_ASET_KONTRAK, L2.E3.SALDO_LIAB_KONTRAK, L2.E3.PITA_STOK_UNIT, L2.E3.PITA_SALDO, L2.E3.CUKAI_JADI_SALDO, L2.E3.UTANG_CUKAI, L2.E3.UTANG_PAJAK_ROKOK, L2.E3.CAD_NRV, L2.E3.KEM_PASAR, L2.E3.KEM_MILIK, L2.E3.SALDO_KEMASAN, L2.E3.SALDO_JAMINAN, L2.E3.SALDO_HAK_BAHAN.

**K-18 Royalti dan utang royalti.** Beban royalti dan iuran bulan itu = tarif royalti × harga acuan bulan itu × (1 + skenario harga) × volume jual total (ton, semua produk dan kanal, sesudah skenario volume). Dasarnya harga **acuan**, tanpa koreksi kualitas, tanpa penyesuaian kanal, dan tanpa dikurangi potongan atau klaim. Royalti tidak ikut produk ikutan.
- Royalti adalah beban pokok penjualan bulan itu (K-37), bukan bahan: tidak masuk persediaan, tidak terkena skenario bahan, dan tidak dikenai PPN.
- Saldo utang royalti akhir bulan = beban royalti **bulan itu** × hari antara beban dan setoran ÷ hari kalender bulan itu (tidak ditambah saldo bulan lalu). Selisih saldo awal + beban − saldo akhir dianggap disetor tunai bulan itu; arus kasnya masuk operasi lewat perubahan liabilitas modal kerja (K-96, K-103).
- Utang royalti masuk liabilitas modal kerja sebagai liabilitas operasi lain engine (K-96), terpisah dari utang usaha dan utang lain-lain.

Input: L3.PRD45.TARIF_ROYALTI, L3.PRD45.HARGA_ACUAN (lewat beban royalti mengisi L2.E3.BEBAN_ROYALTI; jangan mengisi L2.E3.BEBAN_ROYALTI), L3.PRD45.HARI_BAYAR_ROYALTI (mengisi L2.E3.HARI_BAYAR_ROYALTI; jangan mengisi L2.E3.HARI_BAYAR_ROYALTI).
Saldo awal: L2.E3.SALDO_UTANG_ROYALTI.

---

## C. Kapasitas, rendemen, dan rencana produksi

**K-20 Jam tersedia (shift dasar).** Jam tersedia per tahap = hari kerja (K-05) × jumlah shift × jam per shift × jumlah lini × (1 − persen henti tahap itu). Persen henti per tahap diisi di lapis khusus; henti penggalian dan henti crushing berubah per bulan (Februari musim hujan).
Input: L2.E3.SHIFT, L2.E3.JAM_SHIFT, L2.E3.LINI, L3.PRD45.HENTI_GALI, L3.PRD45.HENTI_CRUSH, L3.PRD45.HENTI_HAUL, L3.PRD45.HENTI_LOAD (masing-masing mengisi L2.E3.HENTI_PCT tahapnya; jangan mengisi L2.E3.HENTI_PCT).
Input yang hanya dipakai pembanding kapasitas dan cek jumlah orang (tidak memengaruhi laporan): kapasitas input per jam per lini (ton per jam, diisi di engine untuk keempat tahap), orang per lini, dan jumlah pekerja harian: L2.E3.KAP_JAM, L2.E3.ORANG_PER_LINI, L2.E3.HC_HARIAN.

**K-21 Alur massa antartahap dan rendemen.** Empat tahap berurutan dari hulu ke hilir: penggalian dan grade control, crushing screening dan blending, hauling dan stockpile pelabuhan, pemuatan dan tonase final. Rendemen suatu tahap = ton keluar bagus ÷ ton masuk tahap itu. Ton keluar tahap = ton masuk × rendemen tahap. Ton keluar tahap terakhir = volume produksi (ton dimuat, K-23). Karena itu ton masuk tahap s = volume produksi ÷ hasil kali rendemen semua tahap dari s sampai tahap terakhir (termasuk s). Ton masuk tahap pertama disebut **input produksi** (ton cadangan yang digali). Ton keluar tahap penggalian disebut **ton ROM** (run of mine); ton ROM semua produk dipakai deplesi dan reklamasi (K-39, K-39a).
Rendemen per produk per tahap, semuanya per ton masuk tahap itu dan diisi langsung:
- penggalian dan grade control: rendemen cadangan menjadi ROM;
- crushing screening dan blending: rendemen pengolahan;
- hauling dan stockpile pelabuhan: rendemen angkut (ton tiba ÷ ton berangkat);
- pemuatan dan tonase final: rendemen pemuatan.

Rendemen **tidak** dikurangi porsi produk ikutan: porsi produk ikutan (K-23a) adalah angka terpisah, dan selisih 1 − rendemen − porsi produk ikutan tahap itu adalah susut tak terpakai (hanya memo). Rendemen yang tidak diisi dianggap 1.
Input: L3.PRD45.REND_GALI, L3.PRD45.REND_CRUSH, L3.PRD45.REND_HAUL, L3.PRD45.REND_LOAD (masing-masing mengisi L2.E3.REND_PCT tahapnya; jangan mengisi L2.E3.REND_PCT).

**K-22 Jam mesin, jam orang, utilisasi.** Jam mesin per tahap = jumlah atas produk dari ton **masuk** tahap × jam mesin per ton masuk. Tahap penggalian **tidak** punya jam mesin (alat milik kontraktor), jadi jam mesinnya nol dan utilisasinya nol; henti penggalian hanya mengubah jam tersedia tahap itu. Jam orang dihitung dengan cara yang sama memakai jam orang per ton masuk (diisi untuk keempat tahap). Utilisasi tahap = jam mesin ÷ jam tersedia **shift dasar** (K-20); nilainya boleh di atas 1; tahap dengan jam tersedia nol berutilisasi nol. Utilisasi penentu = utilisasi tertinggi di antara keempat tahap (di masukan ini tahap crushing screening dan blending di ketiga bulan; Februari dan Maret di atas 1). Jam mesin dan jam orang **per produk** = jumlah atas keempat tahap.
Input: L3.PRD45.JAM_CRUSH, L3.PRD45.JAM_HAUL, L3.PRD45.JAM_LOAD (masing-masing mengisi L2.E3.JAM_MESIN_UNIT tahapnya; jangan mengisi L2.E3.JAM_MESIN_UNIT), L3.PRD45.JAM_ORANG_TAHAP (semua tahap; mengisi L2.E3.JAM_ORANG_UNIT; jangan mengisi L2.E3.JAM_ORANG_UNIT).

**K-22a Shift tambahan.** Tiap tahap boleh punya shift cadangan (di paket ini hanya tahap crushing screening dan blending: satu shift). Jam mesin per shift = hari kerja × jam per shift × jumlah lini × (1 − persen henti), yaitu jam satu shift. Kekurangan jam = max(0; jam mesin dibutuhkan − jam tersedia shift dasar). Shift tambahan yang dibuka = min(shift cadangan; kekurangan jam ÷ jam mesin per shift, **dibulatkan ke atas ke bilangan bulat**). Bila shift cadangan kosong, tidak ada shift yang dibuka. Jam tersedia termasuk shift tambahan = jam tersedia shift dasar + shift dibuka × jam mesin per shift (hanya untuk cek kapasitas).
Biaya shift tambahan tahap = shift dibuka × biaya per shift per bulan × indeks upah × (1 + skenario upah). Biaya ini bukan per ton: ia melompat saat shift dibuka. Biaya ini **tidak** termasuk upah harian dan borongan engine (K-33); ia baru ditambahkan pada upah harian dan borongan kelompok LANGSUNG di lapis umum (K-52), ikut dasar utang gaji (K-56), tidak menambah dasar BPJS, dan ikut dialokasikan ke produk bersama seluruh biaya SDM langsung (K-33). Shift tambahan **tidak** mengubah utilisasi (K-22) dan faktor serap (K-31).
Pada masukan ini jam mesin crushing di Januari di bawah jam tersedia shift dasar (tidak ada shift dibuka); di Februari (henti hujan dan penumpukan stok) dan Maret jam mesin crushing melebihi jam tersedia shift dasar, sehingga **satu** shift tambahan dibuka di tahap itu pada kedua bulan tersebut.
Input: L2.E3.SHIFT_CADANGAN, L2.E3.BIAYA_SHIFT_DASAR.

**K-23 Rencana barang jadi (stok pelabuhan).** Target stok akhir barang jadi (ton) = volume jual produk bulan berikut (semua kanal, K-03) × hari stok produk di pelabuhan ÷ hari kalender **bulan itu**. Ton dihapus (susut opname dari survei stockpile) = stok barang jadi awal bulan × persen susut opname. Volume produksi = volume jual + target stok akhir + ton dihapus − stok awal, minimal nol. Stok akhir = stok awal + produksi − jual − dihapus.
Input: L3.PRD45.HARI_STOK_JADI (mengisi L2.E3.DIO_JADI), L3.PRD45.SUSUT_OPNAME (mengisi L2.E3.PENGHAPUSAN_PCT). Jangan mengisi L2.E3.DIO_JADI dan L2.E3.PENGHAPUSAN_PCT.
Saldo awal: L2.E3.STOK_JADI_UNIT.

**K-23a Produk ikutan terbentuk dan kreditnya.** Produk ikutan terbentuk = ton masuk tahap asalnya × porsi produk ikutan per ton masuk tahap itu, dengan dua tahap asal untuk satu jenis yang sama:
- low grade: tahap penggalian dan grade control (porsi low grade dari penggalian);
- fines dan oversize: tahap crushing screening dan blending (porsi fines dan oversize).

Jumlah ton terbentuk = jumlah atas kedua produk dan kedua tahap.
Nilai realisasi neto (NRV) per ton produk ikutan = harga jual produk ikutan × (1 + skenario harga) × (1 − persen biaya olah dan jual).
Produk ikutan dinilai pada NRV saat terbentuk: nilai masuk persediaan produk ikutan = ton terbentuk × NRV. Jumlah yang sama **mengurangi** biaya produksi produk utama asalnya (kredit produk ikutan per produk = ton terbentuk asal produk itu, kedua tahap, × NRV).
Input: L3.PRD45.KOEF_LOWGRADE, L3.PRD45.KOEF_FINES (masing-masing mengisi L2.E3.KOEF_IKUTAN tahapnya; jangan mengisi L2.E3.KOEF_IKUTAN), L2.E3.HARGA_IKUTAN, L2.E3.BIAYA_IKUTAN_PCT.

**K-23b Persediaan dan penjualan produk ikutan.** Target stok akhir (ton) = ton terbentuk bulan berikut (K-03) × hari stok produk ikutan ÷ hari kalender bulan itu. Ton terjual = max(0; stok awal + ton terbentuk − target stok akhir). Stok akhir = stok awal + terbentuk − terjual.
Metode rata-rata tertimbang bulanan: nilai rata-rata per ton = (saldo Rp awal + nilai masuk bulan itu) ÷ (stok awal + ton terbentuk); nol bila pembaginya nol. Beban pokok produk ikutan = ton terjual × nilai rata-rata. Saldo akhir Rp = saldo awal + nilai masuk − beban pokok produk ikutan. Beban pokok produk ikutan masuk beban pokok penjualan (K-37). Pendapatannya di K-15 memakai harga jual penuh, bukan NRV.
Input: L2.E3.DIO_IKUTAN.
Saldo awal: L2.E3.STOK_IKUTAN_UNIT, L2.E3.SALDO_IKUTAN.

---

## D. Jasa kontraktor dan energi

**K-24 Pemakaian jasa kontraktor.** Dua "bahan" engine adalah jasa kontraktor yang dihitung per ton. Jalur pemakaian per produk:
- jasa penambangan dan pengupasan: input produksi (ton masuk tahap penggalian, K-21) × jasa per ton masuk penggalian (di masukan ini 1 untuk kedua produk);
- jasa angkutan: volume produksi (ton keluar tahap pemuatan, K-23) × jasa angkut per ton (di masukan ini 1). Basisnya volume **produksi**, bukan ton terjual dan bukan ton keluar tahap hauling.

Pemakaian per jasa = jumlah atas produk. Satuan: ton. Rework dan selisih pemakaian kosong (K-17), jadi tidak mengubah pemakaian.
Input: L3.PRD45.RESEP_JASA (mengisi L2.E3.RESEP_MASUK untuk jasa penambangan; jangan mengisi L2.E3.RESEP_MASUK), L3.PRD45.ANGKUT_TON (mengisi L2.E3.RESEP_KELUAR untuk jasa angkutan; jangan mengisi L2.E3.RESEP_KELUAR).

**K-25 Harga jasa kontraktor.** Harga per ton (tanpa PPN, tidak diindeks):
- jasa penambangan dan pengupasan, per ton masuk penggalian = biaya pengupasan per ton + tarif gali dan muat per ton. Biaya pengupasan per ton = rasio pengupasan (bcm per ton) × tarif kontraktor per bcm × (1 + eskalasi BBM). Rasio kupas dan eskalasi berubah per bulan;
- jasa angkutan = tarif angkut per ton.

Keduanya × (1 + skenario bahan). Tidak ada refraksi dan tidak ada harga USD. Harga ini adalah harga pembelian jasa bulan itu (pos rinci L2.E3.HARGA_BAHAN).
Input: L3.PRD45.STRIP_RATIO, L3.PRD45.TARIF_OB, L3.PRD45.ESKALASI_BBM, L3.PRD45.TARIF_GALI (lewat harga jasa penambangan), L3.PRD45.TARIF_ANGKUT (semuanya mengisi L2.E3.HARGA_LOKAL jasa masing-masing; jangan mengisi L2.E3.HARGA_LOKAL).

**K-26 Pembelian jasa (tanpa persediaan).** Jasa tidak disimpan: hari stok bahan kosong, jadi target stok akhir nol, dan stok serta saldo awal nol. Pembelian (ton) = pemakaian + target stok akhir (nol) − stok awal (nol) = pemakaian, minimal nol. Pembelian (Rp) = pembelian ton × harga jasa bulan itu (K-25). Pembelian jasa diperlakukan sebagai pembelian bahan di lapis umum: masuk dasar PPN masukan (K-81) dan utang usaha bahan (K-91).
Saldo awal (nol): L2.E3.STOK_UNIT, L2.E3.SALDO_BAHAN.

**K-27 Metode biaya bahan: rata-rata tertimbang bulanan.** Harga rata-rata bulan itu = (saldo Rp awal + pembelian Rp) ÷ (stok awal + pembelian); nol bila pembaginya nol. Karena stok selalu nol, harga rata-rata = harga jasa bulan itu dan saldo akhir Rp = nol. Biaya jasa per produk = pemakaian produk itu × harga rata-rata.

**K-28 Energi proses.** Dibebankan langsung ke produk sebagai biaya variabel, tidak lewat pool: ton **masuk** tahap × pemakaian energi per ton masuk × harga energi × indeks inflasi × (1 + skenario energi), dijumlah atas tahap dan jenis energi. Di paket ini energi proses hanya di tahap crushing screening dan blending, untuk kedua produk: solar dan genset (liter per ton) dan listrik (kWh per ton). Harga solar berubah per bulan (Maret naik); tarif listrik tetap. Harga energi diisi pada tingkat harga Desember 2026 dan diindeks inflasi seperti pos lain (K-07).
Input: L3.PRD45.SOLAR_CRUSH, L3.PRD45.LISTRIK_CRUSH (mengisi L2.E3.ENERGI_UNIT tahap crushing; jangan mengisi L2.E3.ENERGI_UNIT), L3.PRD45.HARGA_SOLAR, L3.PRD45.HARGA_LISTRIK (mengisi L2.E3.HARGA_ENERGI; jangan mengisi L2.E3.HARGA_ENERGI).

---

## E. Upah langsung, overhead pabrik, aset tambang, dan provisi reklamasi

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
| 9 | Mutu, laboratorium, sanitasi | Dasar × indeks inflasi | TETAP | volume produksi (ton dimuat) |
| 10 | Asuransi pabrik | Dasar × indeks inflasi | TETAP | jam mesin |

Pool 1–3 dikalikan porsi biaya bersama engine; porsi itu 1 karena paket hanya berisi satu engine. Jam orang, jam mesin, dan volume produksi per produk menurut K-22 dan K-23. Penyusutan pabrik memuat crusher dan conveyor, genset baru (mulai Februari), dan aset hak guna lahan stockpile pelabuhan (mulai Februari). Deplesi properti tambang **bukan** bagian pool ini (K-39).
Input: L2.E3.POOL_LISTRIK_DASAR, L2.E3.POOL_AIR_DASAR, L2.E3.POOL_PEML_MESIN_DASAR, L2.E3.POOL_PEML_BANG_DASAR, L2.E3.POOL_RT_PABRIK_DASAR, L2.E3.POOL_MUTU_DASAR, L2.E3.POOL_ASURANSI_PABRIK_DASAR, L2.E3.LUAS_PRODUK, L2.E3.PORSI_BERSAMA (= 1).

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 punya tarif per jam mesin, pada harga awal; ketiganya diisi di paket ini. Bagian mengikuti kegiatan pool itu = tarif × jumlah jam mesin semua produk dan semua tahap bulan itu (K-22) × indeks inflasi, dan untuk listrik juga × (1 + skenario energi). Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk overhead pabrik tunai, dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke produk menurut porsi jam mesin produk terhadap jumlah jam mesin semua produk, seluruhnya variabel, tanpa faktor serap. Ia menambah overhead per produk (K-34).

Input: L2.E3.POOL_LISTRIK_TARIF, L2.E3.POOL_AIR_TARIF, L2.E3.POOL_PEML_MESIN_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (untuk pool 4–6: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap. Di paket ini porsi variabel diisi untuk SDM tidak langsung, listrik pabrik, air dan utilitas, pemeliharaan mesin, dan mutu dan sanitasi.
Input: L2.E3.POOL_VAR_PCT.

**K-31 Kapasitas normal dan beban kapasitas menganggur (PSAK 202).** Faktor serap = min(1; utilisasi penentu ÷ utilisasi kapasitas normal). Utilisasi penentu memakai jam tersedia **shift dasar** (K-22), walaupun shift tambahan dibuka. Bagian tetap yang diserap ke produk = bagian tetap × faktor serap. Bagian tetap yang tidak terserap langsung dibebankan sebagai "Beban kapasitas menganggur" di beban pokok penjualan bulan itu, tidak masuk persediaan. Selain itu, bila jumlah basis alokasi suatu pool atas semua produk bernilai nol, bagian variabel dan bagian tetap terserap pool itu juga masuk beban kapasitas menganggur (di masukan ini tidak terjadi). Di masukan ini faktor serap di bawah 1 hanya di Januari (utilisasi crushing di bawah kapasitas normal); Februari dan Maret faktor serap = 1 dan beban kapasitas menganggur nol.
Input: L3.PRD45.KAP_NORMAL_L3 (mengisi L2.E3.KAP_NORMAL; jangan mengisi L2.E3.KAP_NORMAL).

**K-32 Urutan dan cara alokasi overhead.**
1. Kumpulkan sepuluh pool (K-29; untuk pool 4–6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke produk menurut porsi basis produk itu terhadap jumlah basis semua produk (jam orang per produk, jam mesin per produk, luas per produk, atau ton dimuat per produk).
5. Tambahkan bagian mengikuti kegiatan per produk (K-29a).

Tidak ada alokasi bertahap antarpool. Energi proses, jasa kontraktor, upah langsung, royalti, deplesi, dan reklamasi tidak masuk pool.

**K-33 Upah langsung.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan, upah harian dan borongan termasuk biaya shift tambahan, THR, bonus, BPJS) × porsi biaya bersama dialokasikan ke produk menurut porsi jam orang produk (semua tahap) terhadap jumlah jam orang semua produk. Tidak ada penelusuran langsung per tahap, dan tidak terkena faktor serap.
Upah harian dan borongan **engine** (pos rinci L2.E3.UPAH_VARIABEL) = (jam orang di tahap berbasis JAM × tarif jam harian + ton **keluar** tahap berbasis BORONG × tarif borongan tahap itu) × indeks upah × (1 + skenario upah). Pos ini **tidak** memuat biaya shift tambahan; biaya shift baru ditambahkan di lapis umum (K-52). Basis upah tiap tahap: penggalian dan grade control BULANAN, crushing screening dan blending BULANAN, hauling dan stockpile pelabuhan JAM, pemuatan dan tonase final BORONG (ton keluar pemuatan = volume produksi).
Input: L2.E3.BASIS_UPAH, L2.E3.TARIF_BORONG, L1.9.TARIF_JAM_HARIAN, L3.PRD45.JAM_ORANG_TAHAP.

**K-34 Biaya produksi dan barang dalam proses (stok ROM dan produk di area olah).** Biaya produksi produk bulan itu = biaya jasa kontraktor (K-27, kedua jasa) + upah langsung (K-33) + energi proses (K-28) + overhead per produk (alokasi pool + bagian mengikuti kegiatan) − kredit produk ikutan (K-23a). Royalti, deplesi, dan penambahan provisi reklamasi **tidak** termasuk biaya produksi (K-37). Jumlah upah langsung + energi proses + overhead per produk disebut **biaya konversi**; di TB jumlah itu juga dicatat di akun `BIAYA_DISERAP` (O.2). Pencatatan ini tidak mengubah biaya produksi. Saldo akhir barang dalam proses (Rp) = biaya produksi bulan itu × hari stok ROM dan produk di area olah ÷ hari kalender bulan itu. WIP tidak dilacak dalam ton. Biaya selesai = biaya produksi + WIP awal − WIP akhir (− varians, nol pada bulan BP).
Input: L3.PRD45.HARI_ROM (mengisi L2.E3.HARI_WIP; jangan mengisi L2.E3.HARI_WIP).
Saldo awal: L2.E3.SALDO_WIP.

**K-35 Barang jadi: rata-rata tertimbang bulanan.** Biaya per ton = (saldo barang jadi awal Rp + biaya selesai) ÷ (stok barang jadi awal + volume produksi); nol bila pembaginya nol. Beban pokok produk = volume jual (dimuat, semua kanal) × biaya per ton. Susut opname = ton dihapus × biaya per ton, dibebankan ke "Beban pokok – afkir dan kedaluwarsa". Saldo akhir = saldo awal + biaya selesai − beban pokok − susut opname.
Saldo awal: L2.E3.SALDO_JADI.

**K-36 Varians produksi.** Pada bulan BP varians nol.
Input: L2.E3.COGM_GL, L2.E3.COGM_KARTU, L2.E3.PAKAI_GL, L2.E3.SUSUT_UKUR (kosong pada bulan BP).

**K-37 Beban pokok penjualan di laporan.** Jumlah beban pokok kedua produk + beban kapasitas menganggur + susut opname barang jadi + beban pokok produk ikutan terjual (K-23b) + **royalti (K-18) + deplesi properti tambang (K-39) + penambahan provisi reklamasi (K-39a)** + varians (nol) + pos blok yang tidak dipakai (nol, K-17). Ketiga pos tebal itu dibebankan langsung bulan itu, tidak lewat persediaan.

**K-38 Lingkup engine.** Paket hanya berisi engine E3, jadi tidak ada penjualan internal, eliminasi, atau pembagian biaya bersama antar-engine: porsi biaya bersama = 1 dan porsi penjualan internal kosong. Kanal `c` engine dipakai bersama oleh lapis umum (piutang, porsi kena PPN, cadangan kerugian, komisi, pengiriman, listing).

**K-39 Properti tambang dan deplesi.** Properti dan pengembangan tambang adalah aset tetap yang dikelola engine (terpisah dari register aset tetap lapis umum K-60, dan tidak masuk pool penyusutan pabrik).
- Pengeluaran properti dan pengembangan tambang bulan itu menambah saldo, dibayar tunai pada bulan itu (tanpa utang), disajikan di arus kas investasi (K-103), dan dikenai PPN masukan (K-81) tanpa menimbulkan utang lain-lain.
- Tarif deplesi per ton = (saldo properti tambang **awal bulan** + pengeluaran bulan itu) ÷ cadangan tersisa bulan itu (ton, diisi per bulan). Metode unit produksi.
- Deplesi bulan itu = tarif deplesi × ton ROM semua produk (ton keluar tahap penggalian, K-21).
- Saldo akhir = saldo awal + pengeluaran − deplesi.
- Deplesi dibebankan langsung ke beban pokok penjualan bulan itu (K-37), bukan ke persediaan. Deplesi termasuk penyusutan total untuk EBITDA dan arus kas operasi (K-101, K-103), tetapi tidak termasuk beban penyusutan aset tetap lapis umum.

Tarif deplesi tercantum sebagai pos rinci L3.PRD45.TARIF_DEPLESI dan saldo akhir sebagai L2.E3.SALDO_ASET_LAIN.
Input: L3.PRD45.CAPEX_TAMBANG (mengisi L2.E3.CAPEX_ASET_LAIN; jangan mengisi L2.E3.CAPEX_ASET_LAIN), L3.PRD45.CADANGAN_TON (lewat deplesi mengisi L2.E3.DEPLESI_ASET_LAIN; jangan mengisi L2.E3.DEPLESI_ASET_LAIN).
Saldo awal: L2.E3.SALDO_ASET_LAIN.

**K-39a Provisi reklamasi dan akresi.** Provisi reklamasi dan penutupan tambang adalah provisi yang dikelola engine (terpisah dari provisi umum lapis umum K-67).
- Beban reklamasi per ton = max(0; estimasi biaya reklamasi dan penutupan − saldo provisi **awal bulan**) ÷ cadangan tersisa bulan itu (ton). Pos rinci L3.PRD45.TUTUP_TON.
- Penambahan provisi bulan itu = beban reklamasi per ton × ton ROM semua produk (sama dengan K-39). Dibebankan langsung ke beban pokok penjualan (K-37).
- Akresi bulan itu = saldo provisi **awal bulan** × tarif akresi bulanan. Akresi disajikan di beban keuangan (K-100), bukan beban pokok.
- Pencairan provisi untuk kegiatan reklamasi (diisi per bulan) mengurangi saldo provisi. Kas keluarnya masuk arus kas operasi lewat perubahan liabilitas modal kerja (K-103); tidak ada PPN.
- Saldo akhir = saldo awal + penambahan + akresi − pencairan. Saldo ini masuk liabilitas modal kerja sebagai liabilitas operasi lain engine (K-96). Penambahan dan akresi bersifat nonkas.

Luas lahan terganggu diisi tetapi hanya dipakai pembanding aktual (memo, bagian O.1); ia tidak menggerakkan angka laporan. Saldo akhir tercantum sebagai pos rinci L2.E3.SALDO_PROVISI_LAIN.
Input: L3.PRD45.ESTIMASI_TUTUP (lewat penambahan provisi mengisi L2.E3.BEBAN_PROVISI; jangan mengisi L2.E3.BEBAN_PROVISI), L3.PRD45.TARIF_AKRESI (lewat akresi mengisi L2.E3.AKRESI_LAIN; jangan mengisi L2.E3.AKRESI_LAIN), L3.PRD45.REALISASI_RECL (mengisi L2.E3.REALISASI_PROVISI; jangan mengisi L2.E3.REALISASI_PROVISI), L3.PRD45.LUAS_LAHAN (memo).
Saldo awal: L2.E3.SALDO_PROVISI_LAIN.

---

## F. Beban penjualan

**K-40† Pengiriman.** Volume jual (ton dimuat per kanal, semua produk, sesudah skenario volume, sebelum retur) × ongkos kirim per ton kanal itu. Tidak diindeks. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.KIRIM_UNIT.

**K-41 Komisi.** Pendapatan neto kanal × persen komisi kanal itu. Dibayar tunai di bulan yang sama, tanpa PPN masukan dan tanpa utang.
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

**K-50 Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG, TIDAK_LANGSUNG, STAF_PABRIK, JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di PRD-45). Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52. Kebutuhan operator per tahap dan jumlah pekerja harian hanya dipakai cek jumlah orang.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = (jam orang di tahap berbasis JAM (K-22) × tarif jam harian + ton **keluar** tahap berbasis BORONG × tarif borongan tahap itu) × indeks upah × (1 + skenario upah), yaitu upah harian dan borongan engine (K-33), **ditambah biaya shift tambahan (K-22a)**. Di paket ini tahap JAM adalah hauling dan stockpile pelabuhan, dan tahap BORONG adalah pemuatan dan tonase final (ton keluar pemuatan = volume produksi). Biaya shift tambahan timbul di Februari dan Maret. Tarif borongan per produk kosong; bila diisi, selisihnya terhadap tarif tahap ditambahkan per ton keluar produk itu. Tahap berbasis BULANAN (penggalian dan crushing) tidak menimbulkan upah harian; pekerjanya dibayar lewat gaji bulanan kelompok LANGSUNG.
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

**K-67† Provisi umum.** Beban provisi disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian provisi mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian. Provisi umum ini kosong di PRD-45; provisi reklamasi tambang adalah provisi yang dikelola engine (K-39a) dan tidak lewat pos ini.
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

**K-80† PPN keluaran.** Terutang pada bulan penjualan. Dasar = pendapatan neto per kanal (setelah potongan, klaim, retur) × porsi kena PPN kanal itu, ditambah penjualan produk ikutan (K-15, seluruhnya kena PPN). Porsi kena PPN diisi per kanal dan berlaku untuk kedua produk di kanal itu; di masukan ini porsinya 1 di kedua kanal. Royalti tidak menimbulkan PPN. PPN keluaran = dasar × tarif PPN.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bahan (K-26) + dasar pembelian non-bahan + belanja modal. Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead pabrik tunai (pool 4–10) + energi proses + pengiriman + promosi + listing + beban olah dan jual produk ikutan (K-15). Overhead pabrik tunai mencakup bagian dasar dan bagian bertarif pool 4–6 (K-29a). Pembelian bahan mencakup pembelian jasa kontraktor (K-26). Belanja modal mencakup belanja modal aset tetap lapis umum **dan** pengeluaran properti tambang (K-39); pengeluaran properti tambang menambah dasar PPN masukan tetapi tidak menimbulkan utang lain-lain. Royalti, deplesi, provisi reklamasi, akresi, dan pencairan reklamasi tidak masuk dasar PPN masukan. PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan. Satu porsi berlaku untuk semua jenis pembelian.

Tidak masuk dasar PPN masukan: gaji, upah, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96); saldo lebih bayar tidak dipindah ke aset. Di masukan ini saldo PPN akhir setiap bulan kurang bayar (positif), sehingga seluruhnya disetor bulan berikutnya; cabang lebih bayar tidak teruji.

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Jadi beban bulanan bisa negatif bila laba kumulatif turun. Koreksi fiskal positif menambah penghasilan kena pajak. Rugi fiskal awal adalah angka tetap untuk setahun.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96); tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi; tidak ada liabilitas pajak tangguhan tersendiri.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86 PPh final.** Tidak ada penghasilan final di PRD-45 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = pendapatan neto kanal bulan itu (K-14) × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Piutang termasuk PPN; penjualan produk ikutan tidak menimbulkan piutang. Cadangan kerugian kanal = saldo piutang kanal × persen cadangan. Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (disajikan di beban penjualan). Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91 Utang usaha bahan.** Saldo = pembelian bahan bulan itu × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92 Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.

**K-93 Uang muka.** Uang muka pelanggan (per kanal) dan uang muka pemasok diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Uang muka pelanggan tidak dikenai PPN dalam model.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Persediaan = saldo bahan (K-27) + barang dalam proses (K-34) + barang jadi (K-35, semua produk) + persediaan produk ikutan (K-23b), dikurangi cadangan penurunan nilai (nol).

**K-95† Aset modal kerja.** (Piutang dana talangan tidak dipakai di PRD-45; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (aset kontrak dan hak ambil-atau-bayar bahan, K-17; nol) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol). **PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96).

**K-96† Liabilitas modal kerja.** Utang usaha bahan + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi umum (K-67; nol) + liabilitas operasi lain engine (saldo provisi reklamasi K-39a + utang royalti K-18). Saldo PPN atau PPh yang lebih bayar masuk sebagai angka negatif dan mengurangi pos ini.

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-16)
- − Beban pokok penjualan (K-37)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset, input lain-lain, dikurangi beban provisi
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman + bunga sewa + akresi provisi reklamasi (K-39a) − pendapatan bunga − laba selisih kurs
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap + penyusutan aset hak guna + deplesi properti tambang (K-39), yaitu **seluruh** penyusutan yang terjadi bulan itu, termasuk bagian yang masih melekat di persediaan. EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap + aset dalam penyelesaian + aset hak guna + saldo pajak tangguhan neto (**bertanda**, K-85; saldo negatif mengurangi jumlah aset) + aset tetap yang dikelola engine (saldo properti tambang, K-39) + investasi dan kas dibatasi yang dikelola engine (nol) + kas dibatasi lain dan nilai wajar derivatif (nol, K-68).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset
  - − kenaikan aset modal kerja (K-95, termasuk persediaan bahan, WIP, barang jadi, dan produk ikutan, piutang neto, dan biaya dibayar di muka)
  - \+ kenaikan liabilitas modal kerja (K-96, termasuk perubahan saldo PPN dan utang PPh bertanda, provisi reklamasi, dan utang royalti; karena itu setoran royalti dan pencairan reklamasi berada di operasi)
  - \+ penyesuaian pengukuran kembali imbalan kerja (pos nonkas yang ikut mengubah liabilitas imbalan kerja)
  - − laba selisih kurs nonkas
  - − perubahan nilai wajar derivatif di laba rugi + kas derivatif

  Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal), dan pembayaran biaya dibayar di muka berada di operasi.
- **Investasi** = hasil pelepasan aset tetap − belanja modal aset tetap lapis umum (tanpa PPN) − pengeluaran properti tambang (K-39, tanpa PPN).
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

## O. Pos memo, isi akun TB laba rugi, dan definisi pos rinci

### O.1 Engine dan lapis khusus PRD-45 yang tidak memengaruhi laporan
Pos berikut adalah memo, analisis, atau cek, dan tidak masuk KUNCI kecuali yang tercantum di `POS-RINCI.csv`:
- di engine: susut tak terpakai per tahap, kapasitas input per bulan (shift dasar dan termasuk shift tambahan), kebutuhan operator (termasuk operator shift tambahan) dan jam orang tersedia, tahap penentu (nama), harga bersih per ton, margin per ton dan margin kotor per produk, bagian variabel beban pokok (HPP variabel; di ekspor lapis umum royalti dihitung seluruhnya variabel), upah variabel dan overhead variabel per produk, jam mesin per shift dan kekurangan jam, jam tersedia termasuk shift tambahan, dan semua cek (rendemen, kapasitas mesin, kapasitas input, jam orang, kredit produk ikutan, mutasi bahan, mutasi barang jadi, mutasi produk ikutan, alokasi habis, neraca massa);
- di lapis 1: analisis biaya variabel dan tetap (kontribusi, titik impas, tingkat leverage operasi, batas aman) dan cek jumlah orang;
- di lapis khusus:
  - batas volume = nilai terkecil dari kuota produksi RKAB, kapasitas angkut bulanan, dan cadangan tersisa; cek kuota = min(0; batas volume − volume jual total). Batas ini **tidak** membatasi volume jual atau produksi; ia hanya cek (di masukan ini nol tiap bulan);
  - umur cadangan (tahun) = cadangan tersisa ÷ (volume jual total × 12); nol bila volume jual nol;
  - dilusi kualitas = kualitas jual ÷ kualitas rencana − 1 (nol bila kualitas rencana nol, lalu dikurangi 1); cek dilusi = kualitas rencana − kualitas jual (bertipe cek tetapi bernilai 100 kal per satuan tiap bulan karena dilusi memang disengaja);
  - biaya pengupasan per ton dan harga jasa penambangan per ton (sama dengan K-25);
  - biaya pengolahan per ton produk = (energi proses + overhead per produk) ÷ volume produksi; biaya angkut per ton produk = biaya jasa angkutan produk itu ÷ volume produksi; energi per ton barang jadi = energi proses ÷ volume produksi; semuanya nol bila volume produksi nol;
  - royalti per ton jual = beban royalti ÷ volume jual total; volume jual total = jumlah volume jual semua produk dan kanal; jam pengolahan terpakai = jam mesin tahap crushing;
  - deplesi dan penyusutan per ton jual = (deplesi + pool penyusutan pabrik) ÷ volume jual total;
  - harga jual bersih per ton = pendapatan neto produk ÷ volume jual produk; biaya per ton termasuk royalti, deplesi, dan reklamasi = biaya rata-rata per ton barang jadi (K-35) + (royalti + deplesi + penambahan provisi) ÷ volume jual total; margin kotor per ton = harga jual bersih − biaya per ton itu;
  - rendemen kumulatif = volume produksi ÷ input produksi; selisih biaya produksi total = varians (nol di BP);
  - peta FSLI (pendapatan batubara atau bijih, jasa penambangan, biaya pengolahan, jasa angkutan, royalti, deplesi dan penyusutan, persediaan ROM dan produk, provisi reklamasi, persediaan dan pendapatan produk ikutan). Peta FSLI hanya menjumlah ulang pos engine. FSLI biaya pengolahan (overhead + energi) dan FSLI deplesi dan penyusutan (deplesi + pool penyusutan pabrik) sama-sama memuat penyusutan pabrik yang sudah dialokasi, jadi keduanya tidak boleh dijumlahkan. FSLI jasa penambangan dan jasa angkutan adalah biaya **produksi** (sebelum persediaan), bukan beban pokok bulan itu.

Input yang hanya dipakai memo: L3.PRD45.KUOTA_RKAB, L3.PRD45.KAP_ANGKUT, L3.PRD45.KUALITAS_RENCANA, L3.PRD45.LUAS_LAHAN.
Pembanding aktual (bcm estimasi dan survei, kualitas sertifikat, tiket ROM, timbangan pengolahan dan reject, perubahan stok ROM, timbangan berangkat dan tiba, opname stok pelabuhan, belt scale dan draft survey, deplesi, akresi, dan beban pokok menurut buku besar, luas lahan survei) kosong pada bulan BP, dan cek yang merujuknya tidak dinilai (cek-cek itu tidak dijaga status bulan sehingga di bulan BP bernilai bukan nol; abaikan). Provisi reklamasi menurut buku besar (L3.PRD45.PROVISI_AKT) juga hanya pembanding.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L3.PRD45.BCM_ESTIMASI_AKT, L3.PRD45.BCM_SURVEI_AKT, L3.PRD45.KUALITAS_FINAL_AKT, L3.PRD45.ROM_TIKET_AKT, L3.PRD45.ROM_MASUK_AKT, L3.PRD45.PRODUK_OLAH_AKT, L3.PRD45.REJECT_OLAH_AKT, L3.PRD45.DELTA_STOK_ROM_AKT, L3.PRD45.TON_BERANGKAT_AKT, L3.PRD45.TON_TIBA_AKT, L3.PRD45.OPNAME_AKTUAL, L3.PRD45.BELT_AKT, L3.PRD45.DRAFT_AKT, L3.PRD45.DEPLESI_BUKU_AKT, L3.PRD45.LUAS_AKT, L3.PRD45.AKRESI_BUKU_AKT, L3.PRD45.HPP_GL, L3.PRD45.PROVISI_AKT.

### O.2 Isi akun TB laba rugi
Saldo akun laba rugi di `tb_akhir.csv` (kunci `AKUN:<akun>`) = jumlah **kumulatif sejak Januari 2027** sampai bulan itu dari arus bulanan di bawah (tidak ada saldo pembuka akun laba rugi). Tanda: debit positif, kredit negatif. Akun beban (kecuali pengurang beban `BIAYA_DISERAP`) dan akun pengurang pendapatan (potongan, klaim, retur) bersaldo debit; akun pendapatan bersaldo kredit (angka negatif). Biaya pabrik (gaji, upah, BPJS, penyusutan, overhead, energi) dicatat penuh **menurut sifat** di akunnya masing-masing. Bagian yang dibebankan ke produk dikeluarkan lagi lewat akun pengurang beban `BIAYA_DISERAP`, lalu kembali sebagai beban pokok di akun HPP, AFKIR, atau HPP_IKUTAN saat barang keluar dari persediaan. Jadi biaya pabrik yang diserap produk tidak tercatat dua kali; selisih antara `BIAYA_DISERAP` dan bagian konversi di beban pokok adalah perubahan persediaan. Biaya jasa kontraktor tidak punya akun laba rugi sendiri: ia hanya muncul lewat HPP. Semua akun diisi oleh engine E3 dan lapis umum paket ini saja (tanpa eliminasi).

| Akun | Arus bulanan yang dijumlah |
|---|---|
| PENJUALAN | − pendapatan kotor semua produk dan kanal (K-10) |
| POTONGAN | potongan dagang (K-11) |
| KLAIM | klaim pelanggan (K-12) |
| RETUR | retur (K-13; nol) |
| PDPT_SAMPINGAN | − penjualan produk ikutan, harga penuh (K-15) |
| HPP | beban pokok kedua produk (K-35), tanpa kapasitas menganggur, susut opname, produk ikutan, royalti, deplesi, dan reklamasi |
| AFKIR | susut opname barang jadi (K-35) |
| IDLE | beban kapasitas menganggur (K-31) |
| VARIANS | varians produksi (nol di BP) |
| HPP_IKUTAN | beban pokok produk ikutan terjual (K-23b) |
| K3_ROYALTI | beban royalti (K-18) |
| K3_DEPLESI | deplesi properti tambang (K-39) |
| K3_BEBAN_PROVISI | penambahan provisi reklamasi (K-39a), tanpa akresi |
| K3_AKRESI | akresi provisi reklamasi (K-39a) |
| BIAYA_DISERAP | − biaya konversi yang diserap ke persediaan = −(upah langsung (K-33) + energi proses (K-28) + overhead per produk (K-32: alokasi pool terserap + bagian mengikuti kegiatan)), jumlah semua produk. Pengurang beban: bersaldo kredit, ditulis negatif. Dihitung dari **produksi** bulan itu, bukan penjualan. **Tidak** termasuk biaya jasa kontraktor, kapasitas menganggur (K-31), dan kredit produk ikutan; tidak dikurangi perubahan barang dalam proses |
| ENERGI | energi proses semua produk dan tahap (K-28), penuh sebelum kapitalisasi |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | pool 4, 5, 6: bagian dasar **+** bagian mengikuti kegiatan (K-29, K-29a), penuh |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | pool 7–10 (K-29), penuh |
| GAJI_POKOK | gaji bulanan termasuk lembur, semua kelompok (K-51) |
| UPAH_HARIAN | upah harian dan borongan LANGSUNG **termasuk** biaya shift tambahan (K-52) |
| THR, BONUS | akrual THR dan bonus semua kelompok (K-53, K-54), bukan pembayarannya |
| BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | iuran perusahaan per program, semua kelompok (K-55) |
| IMBALAN | beban imbalan kerja (K-57) |
| PENY | penyusutan aset tetap lapis umum semua tujuan (K-62); **tidak** termasuk deplesi |
| PENY_ROU | penyusutan aset hak guna semua tujuan (K-64) |
| KIRIM, KOMISI, PROMOSI, LISTING | K-40, K-41, K-42, K-43 |
| CKPN_BEBAN | beban kerugian piutang (K-90; bisa negatif bila cadangan turun) |
| JUAL_KHUSUS | beban olah dan jual produk ikutan (K-15) + beban penjualan khusus engine (kosong) |
| GA_SEWA_KANTOR, GA_ATK, GA_PROFESIONAL (dan GA_ lain, nol) | beban umum tunai per pos (K-45) |
| AMORT_PREPAID | amortisasi biaya dibayar di muka (K-65) |
| JASA_MANAJEMEN | alokasi biaya bersama (nol) |
| LABA_JUAL_ASET | − laba pelepasan aset tetap (K-63); rugi tampil positif |
| LAIN_LAIN | − pendapatan (beban) lain-lain input (K-100) |
| PROVISI_BEBAN | beban provisi umum (K-67; nol) |
| PDPT_BUNGA | − pendapatan bunga |
| BUNGA_BANK | bunga pinjaman berjangka dan revolver (K-70) |
| BUNGA_SEWA | bunga sewa (K-64) |
| SELISIH_KURS, DERIVATIF_LR, PPH_FINAL, PAJAK_TANGGUHAN | nol di masukan ini |
| PAJAK_KINI | beban pajak kini bulanan (K-83) |

`K3_BEBAN_HAK_BAHAN` (beban pokok ambil-atau-bayar bahan) dan akun neraca `K3_HAK_BAHAN` (uang muka hak ambil-atau-bayar bahan) bernilai nol karena blok itu kosong di paket ini (K-17).

**Kontrol TB** (berlaku tiap bulan):
1. Jumlah semua akun neraca = nol.
2. Jumlah semua akun laba rugi, termasuk `PAJAK_KINI` = − laba bersih kumulatif sejak Januari + saldo akun `IDLE`.

`IDLE` adalah satu-satunya akun reklasifikasi yang bernilai di paket ini. Isinya overhead tetap yang tidak terserap (K-31), yang sudah tercatat di akun gaji, penyusutan, dan overhead, dan belum punya akun lawan. Karena itu hanya jumlah inilah yang tercatat dua kali di TB.

### O.3 Definisi pos rinci (`POS-RINCI.csv`)
Satuan "unit" di registry berarti ton (produk, produk ikutan, jasa kontraktor). Tiap definisi menyebut yang termasuk dan yang tidak.
- L2.E3.INPUT_STASIUN [p,s]: ton masuk tahap per produk (K-21); termasuk ton yang nanti menjadi susut dan produk ikutan; untuk penggalian = ton cadangan yang digali, bukan ton ROM.
- L2.E3.VOL_PROD [p]: ton barang jadi keluar tahap pemuatan (K-23); tidak termasuk produk ikutan.
- L2.E3.JAM_MESIN [s]: jam mesin dibutuhkan per tahap, semua produk (K-22); tidak dibatasi jam tersedia; penggalian nol.
- L2.E3.JAM_TERSEDIA [s]: jam tersedia shift **dasar** sesudah henti (K-20); tidak termasuk shift tambahan.
- L2.E3.UTIL_PENENTU: utilisasi tertinggi antartahap terhadap shift dasar (K-22); tidak dibatasi 1.
- L2.E3.SHIFT_AKTIF [s]: jumlah shift tambahan dibuka, bilangan bulat (K-22a); tidak termasuk shift dasar.
- L2.E3.BIAYA_SHIFT [s]: biaya shift tambahan tahap sesudah indeks upah (K-22a); tidak termasuk upah harian, borongan, atau gaji.
- L2.E3.JAM_MESIN_P [p]: jam mesin produk, jumlah keempat tahap (K-22); tidak termasuk jam shift tambahan yang tidak terpakai.
- L2.E3.JAM_ORANG_P [p]: jam orang produk, jumlah keempat tahap termasuk penggalian (K-22); tidak termasuk jam operator shift tambahan.
- L2.E3.VOL_IKUTAN [b]: ton produk ikutan terbentuk di penggalian dan crushing, semua produk (K-23a); tidak termasuk stok awal.
- L2.E3.KREDIT_IKUTAN [p]: nilai NRV produk ikutan asal produk itu (K-23a); bukan pendapatan produk ikutan.
- L2.E3.VOL_JUAL_IKUTAN [b]: ton produk ikutan terjual (K-23b); tidak termasuk susut.
- L2.E3.PDPT_IKUTAN [b]: penjualan produk ikutan pada harga penuh (K-15); tidak dikurangi biaya olah dan jual, tanpa PPN.
- L2.E3.HPP_IKUTAN [b]: beban pokok produk ikutan terjual pada nilai rata-rata (K-23b); tidak termasuk biaya olah dan jual.
- L2.E3.SALDO_IKUTAN [b]: saldo Rp persediaan produk ikutan akhir bulan (K-23b); bukan persediaan produk utama.
- L2.E3.PAKAI_M [m]: pemakaian per jasa, semua produk, dalam ton (K-24); jasa penambangan atas ton masuk penggalian, jasa angkutan atas volume produksi.
- L2.E3.HARGA_BAHAN [m]: harga jasa per ton sesudah skenario (K-25); untuk jasa penambangan termasuk biaya pengupasan dengan eskalasi BBM dan tarif gali; tanpa PPN.
- L2.E3.BELI_RP [m]: nilai pembelian jasa tanpa PPN (K-26); sama dengan biaya jasa bulan itu karena jasa tidak disimpan.
- L2.E3.ENERGI [p]: energi proses produk (solar dan listrik crushing) sesudah indeks inflasi (K-28); tidak termasuk pool listrik pabrik.
- L2.E3.UPAH_VARIABEL: upah harian (tahap hauling) dan borongan (tahap pemuatan) engine sesudah indeks upah (K-33); **tidak** termasuk biaya shift tambahan dan gaji bulanan.
- L2.E3.UPAH_PRODUK [p]: seluruh biaya SDM LANGSUNG yang dialokasi ke produk (K-33); termasuk gaji bulanan, upah harian dan borongan, biaya shift tambahan, THR, bonus, dan BPJS kelompok LANGSUNG.
- L2.E3.POOL_LISTRIK_GERAK, L2.E3.POOL_PEML_MESIN_GERAK: bagian mengikuti kegiatan pool 4 dan 6 (K-29a); tidak termasuk bagian dasar.
- L2.E3.OVH_GERAK [p]: jumlah ketiga bagian mengikuti kegiatan (pool 4, 5, 6) yang dibebankan ke produk menurut jam mesin (K-29a); tidak termasuk alokasi bagian dasar.
- L2.E3.FAKTOR_SERAP: min(1; utilisasi penentu ÷ kapasitas normal) (K-31); tidak memakai jam shift tambahan.
- L2.E3.IDLE: beban kapasitas menganggur (K-31); tidak masuk persediaan.
- L2.E3.OVH_PRODUK [p]: alokasi sepuluh pool (variabel + tetap terserap) + bagian mengikuti kegiatan (K-32); tidak termasuk energi proses, jasa kontraktor, upah langsung, kapasitas menganggur, dan deplesi.
- L2.E3.BIAYA_PROD [p]: biaya produksi bulan itu sesudah dikurangi kredit produk ikutan (K-34); tidak termasuk WIP awal, royalti, deplesi, dan reklamasi.
- L2.E3.SALDO_WIP [p]: saldo Rp barang dalam proses (stok ROM dan produk di area olah) akhir bulan (K-34).
- L2.E3.HPP_UNIT [p]: biaya rata-rata per ton barang jadi (K-35); tidak termasuk royalti, deplesi, dan reklamasi.
- L2.E3.HPP [p]: beban pokok produk terjual (K-35); tidak termasuk susut opname, kapasitas menganggur, produk ikutan, royalti, deplesi, dan reklamasi.
- L2.E3.AFKIR [p]: susut opname barang jadi dalam Rp (K-35).
- L2.E3.SALDO_JADI [p]: saldo Rp barang jadi (stok pelabuhan) akhir bulan (K-35).
- L2.E3.PDPT_NETO [p,c]: pendapatan neto sesudah potongan, klaim, dan retur (K-14); tanpa PPN, tidak termasuk produk ikutan.
- L2.E3.SALDO_ASET_LAIN: saldo properti tambang akhir bulan sesudah pengeluaran dan deplesi (K-39); tidak termasuk aset tetap lapis umum.
- L2.E3.SALDO_PROVISI_LAIN: saldo provisi reklamasi akhir bulan termasuk akresi dan sesudah pencairan (K-39a); tidak termasuk provisi umum lapis umum.
- L2.E3.SALDO_UTANG_ROYALTI: saldo utang royalti akhir bulan = royalti bulan itu × hari bayar ÷ hari kalender (K-18); tidak memuat saldo bulan lalu.
- L3.PRD45.HARGA_DAFTAR [p,c]: harga jual daftar per ton menurut harga acuan, kualitas jual, dan penyesuaian kanal (K-10); sebelum skenario harga, potongan, dan klaim.
- L3.PRD45.TARIF_DEPLESI: tarif deplesi per ton ROM = (saldo properti awal bulan + pengeluaran bulan itu) ÷ cadangan tersisa (K-39).
- L3.PRD45.TUTUP_TON: beban reklamasi per ton ROM = sisa estimasi yang belum diprovisikan (minimal nol) ÷ cadangan tersisa (K-39a); tidak termasuk akresi.

---

## P. Anggota dimensi, atribut, dan pembagi

**(a) Dimensi, anggota, dan atribut yang dipakai masukan.** Lingkup `E3` di `anggota.csv` (nama dicocokkan tanpa beda huruf besar; tulis persis):
- produk `p`: `produk kualitas utama` (kualitas jual 5.200 kal), `produk blending kualitas rendah` (4.300 kal). Satuan produk ton. Kedua nama dirujuk lapis khusus.
- kanal `c`: `kontrak pembeli utama`, `pembeli spot`. Kanal ini juga kanal lapis umum (piutang, DSO, cadangan kerugian, porsi kena PPN, komisi, ongkos kirim, listing).
- tahap `s`, **berurutan dari hulu**: `penggalian dan grade control`, `crushing screening dan blending`, `hauling dan stockpile pelabuhan`, `pemuatan dan tonase final`. Urutan menentukan alur massa (K-21), tahap pertama (input produksi), dan ton ROM (keluar tahap pertama). Atribut `L2.E3.BASIS_UPAH` per tahap (ditulis di kolom atribut `anggota.csv` dan juga di `isian.csv` dengan nilai sama): penggalian dan grade control `BULANAN`, crushing screening dan blending `BULANAN`, hauling dan stockpile pelabuhan `JAM`, pemuatan dan tonase final `BORONG` (K-33, K-52). Keempat nama dirujuk langsung oleh lapis khusus.
- bahan `m`: `jasa penambangan dan pengupasan`, `jasa angkutan` (ton). Keduanya jasa tanpa persediaan (K-26) dan dirujuk langsung oleh lapis khusus.
- produk ikutan `b`: `low grade dan fines terjual` (ton; satu jenis dari dua tahap).
- energi `j`: `solar dan genset` (liter), `listrik` (kWh); keduanya dirujuk langsung oleh lapis khusus.
- pool `g`, **sepuluh dan berurutan** seperti tabel K-29: `SDM tidak langsung`, `staf pabrik`, `penyusutan pabrik`, `listrik pabrik`, `air dan utilitas`, `pemeliharaan mesin`, `pemeliharaan bangunan`, `rumah tangga pabrik`, `mutu dan sanitasi`, `asuransi pabrik`. Porsi variabel pool (K-30) dibaca menurut nama ini.

Lingkup `L1`:
- kelompok SDM `k`: `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` (nama wajib persis);
- tujuan `u`: `PABRIK`, `JUAL`, `UMUM` (wajib persis);
- departemen `d`: `keuangan dan umum` (satu departemen; beban umum dasar diisi di sini);
- aset `a` dengan atribut `L1.11.TUJUAN`: `crusher dan conveyor` (PABRIK), `genset baru` (PABRIK; aset baru dari belanja modal Januari dan Februari, siap pakai Februari), `kendaraan sarana tambang` (JUAL; dilepas Maret), `peralatan kantor` (UMUM). Tujuan juga diisi di `isian.csv`;
- sewa `l` dengan atribut `L1.12.TUJUAN_SEWA`: `lahan stockpile pelabuhan sewaan` (PABRIK; mulai Februari; penyusutan hak gunanya masuk pool 3);
- fasilitas `f` dengan atribut `L1.12.JENIS`: `kredit investasi` (BERJANGKA), `rekening koran` (REVOLVER; saldo pembuka dilunasi di Januari).

Dimensi lain (kemasan beredar `q`, peta GL `n`) tidak punya anggota; blok yang memakainya netral. Properti tambang, provisi reklamasi, dan utang royalti tidak berdimensi (satu angka per bulan).
Daftar dimensi (tidak diisi nilai, anggotanya dari `anggota.csv` di atas): L2.E3.PRODUK, L2.E3.KANAL, L2.E3.STASIUN, L2.E3.BAHAN, L2.E3.IKUTAN, L2.E3.JENIS_ENERGI, L2.E3.POOL, dan dimensi lapis khusus yang mengisinya L3.PRD45.PRODUK, L3.PRD45.KANAL, L3.PRD45.STASIUN, L3.PRD45.BAHAN, L3.PRD45.IKUTAN, L3.PRD45.JENIS_ENERGI.

Isian teks di `isian.csv` (bukan angka): status bulan `BP` (L1.1.STATUS), basis upah per tahap (di atas), tujuan aset dan sewa, jenis fasilitas, dan bulan (`2022-06` dan seterusnya) untuk tanggal register, bulan siap pakai, bulan lepas, dan bulan mulai sewa.

**(b) Pembagi yang bisa nol pada masukan ini dan perlakuannya.**
- Harga rata-rata jasa, nilai rata-rata produk ikutan, dan biaya rata-rata barang jadi: nol bila (stok awal + masuk bulan itu) nol (K-27, K-23b, K-35). Pada masukan ini pembagi itu tidak nol untuk kedua jasa (pembelian positif), produk ikutan (punya stok awal), kedua produk, dan semua bulan.
- Harga daftar: nol bila kualitas harga acuan nol (K-10). Tidak terjadi.
- Utilisasi tahap: nol bila jam tersedia tahap nol (K-22). Shift tambahan: nol bila jam per shift nol (K-22a). Tidak terjadi. Utilisasi penggalian nol karena jam mesinnya nol, bukan karena pembagi.
- Alokasi pool dan bagian mengikuti kegiatan: bila jumlah basis atas semua produk nol, alokasi nol dan pool itu masuk beban kapasitas menganggur (K-31, K-32). Tidak terjadi: jam orang, jam mesin, luas, dan volume produksi kedua produk positif.
- **Tanpa penjaga** (nol akan membuat mesin galat, bukan nol): cadangan tersisa (tarif deplesi K-39 dan beban reklamasi per ton K-39a), utilisasi kapasitas normal (K-31), jumlah jam orang semua produk (K-33), hasil kali rendemen hilir (K-21; rendemen tahap yang diisi nol), dan hari kalender (termasuk utang royalti K-18). Pada masukan ini semuanya positif.
- Pos memo per ton (biaya pengolahan, angkut, energi, royalti, deplesi dan penyusutan, biaya dan margin per ton, rendemen kumulatif, umur cadangan, dilusi) bernilai nol bila pembaginya nol; tidak terjadi. Bagian variabel beban pokok per produk dibagi volume produksi tanpa penjaga (memo saja).
- Bulan terakhir (Maret 2027) memakai nilai bulan itu sendiri untuk "bulan berikut" (K-03): target stok barang jadi, jasa (tidak berpengaruh karena hari stok jasa kosong), dan produk ikutan.
