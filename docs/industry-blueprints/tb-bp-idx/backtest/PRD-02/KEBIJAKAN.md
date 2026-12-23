# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-02 (pengolahan makanan beku berbasis rendemen)

Paket: lapis 1 umum, engine E3 (konversi rendemen: bahan masuk, rendemen per tahap, produk ikutan), lapis khusus PRD-02.
Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, dan BP-SKEMA §1–§3.

Dokumen ini menjelaskan cara templat **dimaksudkan** menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03 dan PRD-01; nomor bertanda † disesuaikan dengan rumus lapis umum dan antarmuka engine paket ini. Bagian B sampai E khusus engine E3 dan PRD-02; bagian O memuat pos memo dan bagian P anggota dimensi.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan produk adalah **kg barang jadi**: volume jual, produksi, stok, harga jual, ongkos kirim, dan tarif borongan semuanya per kg. Pak (berat per pak dalam gram) hanya dipakai untuk mengubah resep kemasan per pak menjadi per kg (K-24) dan untuk pos memo per pak (bagian O). Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga jual, harga bahan, dan tarif jasa adalah harga **tanpa PPN**.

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
- Tidak diindeks (nilai nominal bulan itu): harga jual, harga bahan (termasuk harga protein), harga jual produk ikutan, ongkos kirim per kg, listing, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume jual (SKEN_VOL); harga jual daftar dan harga jual produk ikutan (SKEN_HARGA); harga bahan (SKEN_BAHAN); harga energi proses dan pool listrik pabrik, baik bagian dasar maupun bagian bertarif (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, tarif borongan, dan biaya per shift tambahan (SKEN_UPAH).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09 Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD dikonversi dengan kurs bulan itu. Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada skenario dasar seluruhnya kosong.
Input: L1.1.KURS, L2.E3.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

## B. Penjualan dan pendapatan

**K-10 Pengakuan pendapatan.** Pendapatan diakui pada bulan barang dikirim ke pelanggan. Tidak ada pendapatan diterima di muka, konsinyasi, atau kontrak menurut progres. Satuan jual adalah kg barang jadi (K-01). Volume jual per produk × kanal = input volume × (1 + skenario volume). Pendapatan kotor = volume jual × harga daftar per kg × (1 + skenario harga).
Harga daftar per produk × kanal diisi **langsung** di sel engine (tidak ada pengisi lapis khusus). Produk yang tidak punya volume dan harga di suatu kanal (di paket ini: siap saji beku di kanal distributor beku) tidak dijual di kanal itu; semua pos per produk × kanal-nya nol.
Input: L2.E3.VOL_JUAL, L2.E3.HARGA.

**K-11 Potongan dagang.** Persen dari pendapatan kotor, per produk × kanal, dipotong di faktur. Mengurangi pendapatan dan dasar PPN.
Input: L2.E3.DISKON_PCT.

**K-12 Klaim pelanggan.** Persen dari pendapatan kotor (bukan dari kotor setelah potongan). Mengurangi pendapatan dan dasar PPN pada bulan penjualan.
Input: L2.E3.KLAIM_PCT.

**K-13 Retur.** Retur = persen retur × (pendapatan kotor − potongan dagang), diakui pada bulan penjualan, mengurangi pendapatan dan dasar PPN. Barang retur dianggap rusak dan **tidak** kembali ke persediaan; beban pokok tetap dihitung dari volume yang dikirim. Tidak ada biaya tarik atau musnah retur di paket ini.
Input: L2.E3.RETUR_PCT. Beban penjualan khusus per kanal (L2.E3.BEBAN_JUAL_LAIN) kosong.

**K-14 Pendapatan neto.** Per produk × kanal = kotor − potongan − klaim − retur. Inilah dasar piutang, PPN keluaran, dan komisi. Harga bersih per kg suatu produk = jumlah pendapatan neto produk itu di semua kanal ÷ jumlah volume jualnya (nol bila volumenya nol); angka ini hanya dipakai pos memo (bagian O).

**K-15 Penjualan produk ikutan.** Dua jenis produk ikutan: **trimming dan potongan** (terbentuk di tahap penggilingan) dan **produk turun kelas** (terbentuk di tahap pengemasan). Keduanya terbentuk di proses (K-23a) dan dijual dari persediaannya (K-23b). Pendapatannya = kg produk ikutan terjual × harga jual produk ikutan **bulan itu** × (1 + skenario harga), disajikan sebagai "Penjualan produk sampingan", dianggap tunai (tanpa piutang), dan dikenai PPN keluaran penuh pada tarif umum. Harga jual produk ikutan boleh berubah antarbulan dan tidak diindeks.
Beban olah dan jual produk ikutan = pendapatan produk ikutan × persen biaya olah dan jual jenis itu. Beban ini disajikan di beban penjualan (K-44), kena PPN masukan, dan masuk utang lain-lain.
Input: L3.PRD02.HARGA_IKUTAN_L3 (mengisi L2.E3.HARGA_IKUTAN), L3.PRD02.BIAYA_OLAH_IKUTAN (mengisi L2.E3.BIAYA_IKUTAN_PCT). Jangan mengisi L2.E3.HARGA_IKUTAN dan L2.E3.BIAYA_IKUTAN_PCT.

**K-16 Pendapatan total.** Pendapatan bersih di laporan = jumlah pendapatan neto semua produk dan kanal + penjualan produk ikutan. Tidak ada kanal internal.
Input: L2.E3.PORSI_INTERNAL (kosong).

**K-17 Blok yang tidak dipakai bisnis ini.** Kontrak menurut progres, royalti dan iuran, cukai dan pita, pajak rokok, PPN berbasis harga eceran, cadangan penurunan nilai barang jadi, kemasan beredar dan jaminannya, aset tetap dan provisi yang dikelola engine, hak ambil-atau-bayar bahan: semuanya netral (input kosong, semua pos turunannya nol).
Input: L2.E3.NILAI_KONTRAK, L2.E3.PCT_SELESAI, L2.E3.BEBAN_ROYALTI, L2.E3.HARI_BAYAR_ROYALTI, L2.E3.PUNGUT_TARIF, L2.E3.PUNGUT_PAJAK_PCT, L2.E3.PUNGUT_PORSI_KELUAR, L2.E3.PUNGUT_RUSAK_PCT, L2.E3.PUNGUT_DIO_PITA, L2.E3.PUNGUT_TUNDA_PCT, L2.E3.PUNGUT_HARI_TUNDA, L2.E3.PUNGUT_JAMINAN_PCT, L2.E3.PUNGUT_REFUND_PCT, L2.E3.PPN_HT_HJE, L2.E3.PPN_HT_TARIF, L2.E3.CAD_NRV_UNIT, L2.E3.KEM_HARGA, L2.E3.KEM_BELI, L2.E3.KEM_KELUAR, L2.E3.KEM_KEMBALI_PCT, L2.E3.KEM_HILANG_PCT, L2.E3.KEM_PUTARAN, L2.E3.KEM_JAMINAN_UNIT, L2.E3.CAPEX_ASET_LAIN, L2.E3.DEPLESI_ASET_LAIN, L2.E3.BEBAN_PROVISI, L2.E3.AKRESI_LAIN, L2.E3.REALISASI_PROVISI, L2.E3.BAYAR_HAK_BAHAN, L2.E3.PAKAI_HAK_BAHAN, L2.E3.HANGUS_HAK_BAHAN.
Saldo awal (nol): L2.E3.SALDO_HAK_BAHAN.

---

## C. Kapasitas, rendemen, dan rencana produksi

Urutan hitung yang disarankan: hitung dulu rencana barang jadi (K-23) untuk ketiga bulan berurutan, lalu rantai massa (K-21), jam (K-22, K-22a), produk ikutan (K-23a, K-23b), bahan (K-24 sampai K-27), dan biaya (bagian E). Target stok bahan dan produk ikutan memakai angka bulan berikut (K-03), jadi pemakaian dan produk ikutan bulan berikut harus sudah dihitung.

**K-20 Jam tersedia (shift dasar).** Jam tersedia per tahap = hari kerja × jumlah shift × jam per shift × jumlah lini × (1 − persen henti tahap itu).
Input: L2.E3.SHIFT, L2.E3.JAM_SHIFT, L2.E3.LINI, L3.PRD02.HENTI_TAHAP (mengisi L2.E3.HENTI_PCT; jangan mengisi L2.E3.HENTI_PCT). Kapasitas input per jam (kosong), orang per lini, dan jumlah pekerja harian hanya dipakai pembanding kapasitas dan cek jumlah operator (tidak memengaruhi laporan): L2.E3.KAP_JAM, L2.E3.ORANG_PER_LINI, L2.E3.HC_HARIAN.

**K-21 Alur massa antartahap dan rendemen.** Enam tahap berurutan dari hulu ke hilir: **thawing, penggilingan, pembentukan, pemasakan, pembekuan, pengemasan**. Semua produk melewati keenam tahap (penanda produk tidak melewati tahap, L2.E3.TIDAK_LEWAT, kosong). Rendemen suatu tahap = kg keluar bagus ÷ kg masuk tahap itu. Kg keluar tahap = kg masuk × rendemen tahap. Kg keluar tahap terakhir = volume produksi (kg barang jadi). Karena itu kg masuk tahap s = volume produksi ÷ hasil kali rendemen semua tahap **dari s sampai pengemasan, termasuk s**. Kg masuk tahap thawing disebut **input produksi**.
Rendemen per produk per tahap:
- thawing: 1 − drip loss;
- penggilingan: rendemen giling (diisi langsung);
- pembentukan: rendemen bentuk (diisi langsung);
- pemasakan: 1 − susut masak;
- pembekuan: rendemen beku (diisi langsung);
- pengemasan: 1 − persen reject kemas.

Rendemen tahap yang kosong dianggap 1 (tidak terjadi di paket ini). Produk ikutan (K-23a) diambil dari bagian massa yang tidak keluar sebagai produk bagus; ia tidak mengubah rantai di atas. Bahan pengisi, bumbu, dan minyak goreng dipakai per kg barang jadi (K-24) dan **tidak** menambah massa rantai.
Input: L3.PRD02.DRIP, L3.PRD02.REND_GILING, L3.PRD02.REND_BENTUK, L3.PRD02.LOSS_MASAK, L3.PRD02.REND_BEKU, L3.PRD02.REJECT_KEMAS (semuanya mengisi L2.E3.REND_PCT; jangan mengisi L2.E3.REND_PCT), L2.E3.TIDAK_LEWAT (kosong).

**K-22 Jam mesin, jam orang, utilisasi.** Jam mesin per tahap = jumlah atas produk dari kg **masuk** tahap × jam mesin per kg masuk. Jam orang dihitung dengan cara yang sama. Utilisasi tahap = jam mesin ÷ jam tersedia **shift dasar** (K-20); nilainya boleh di atas 1 (nol bila jam tersedia nol). Utilisasi penentu = utilisasi tertinggi di antara keenam tahap. Jam mesin dan jam orang **per produk** = jumlah atas keenam tahap.
Sumber jam mesin per kg masuk:
- thawing, pembentukan, pemasakan, pengemasan: diisi di sel engine;
- penggilingan: jam mesin giling dari lapis khusus;
- pembekuan: jam freezer dari lapis khusus.

Jam orang per kg masuk diisi lapis khusus untuk keenam tahap.
Input: L2.E3.JAM_MESIN_UNIT (hanya thawing, pembentukan, pemasakan, pengemasan), L3.PRD02.JAM_GILING (mengisi L2.E3.JAM_MESIN_UNIT tahap penggilingan), L3.PRD02.JAM_BEKU (mengisi L2.E3.JAM_MESIN_UNIT tahap pembekuan), L3.PRD02.JAM_ORANG_TAHAP (mengisi L2.E3.JAM_ORANG_UNIT; jangan mengisi L2.E3.JAM_ORANG_UNIT).

**K-22a Shift tambahan.** Tiap tahap boleh punya shift cadangan (di paket ini pemasakan dan pembekuan, masing-masing satu). Jam mesin per shift = hari kerja × jam per shift × jumlah lini × (1 − persen henti), yaitu jam satu shift. Kekurangan jam = max(0; jam mesin dibutuhkan − jam tersedia shift dasar). Shift tambahan yang dibuka = min(shift cadangan; kekurangan jam ÷ jam mesin per shift, **dibulatkan ke atas ke bilangan bulat**). Bila shift cadangan kosong, atau jam per shift nol, tidak ada shift yang dibuka. Jam tersedia termasuk shift tambahan = jam tersedia shift dasar + shift dibuka × jam mesin per shift; angka ini hanya dipakai cek kapasitas.
Biaya shift tambahan tahap = shift dibuka × biaya per shift per bulan × indeks upah × (1 + skenario upah). Biaya ini bukan per kg: ia melompat saat shift dibuka. Biaya ini menjadi bagian upah harian dan borongan kelompok LANGSUNG (K-52), ikut dasar utang gaji (K-56), tidak menambah dasar BPJS, THR, atau bonus, dan ikut dialokasikan ke produk bersama seluruh biaya SDM langsung (K-33). Shift tambahan **tidak** mengubah utilisasi (K-22) dan faktor serap (K-31).
Input: L2.E3.SHIFT_CADANGAN, L2.E3.BIAYA_SHIFT_DASAR.

**K-23 Rencana barang jadi.** Target stok akhir barang jadi (kg) = volume jual produk bulan berikut (K-03) × hari stok barang jadi ÷ hari kalender **bulan itu**. Kg dihapus (kedaluwarsa dimusnahkan) = stok barang jadi awal bulan × persen kedaluwarsa. Volume produksi = volume jual + target stok akhir + kg dihapus − stok awal, minimal nol. Stok akhir = stok awal + produksi − jual − dihapus. Umur simpan hanya dipakai cek (hari stok tidak boleh melebihi umur simpan).
Input: L3.PRD02.HARI_STOK_JADI (mengisi L2.E3.DIO_JADI), L3.PRD02.KEDALUWARSA (mengisi L2.E3.PENGHAPUSAN_PCT), L3.PRD02.UMUR_SIMPAN (cek). Jangan mengisi L2.E3.DIO_JADI dan L2.E3.PENGHAPUSAN_PCT.
Saldo awal: L2.E3.STOK_JADI_UNIT, L2.E3.SALDO_JADI.

**K-23a Produk ikutan terbentuk dan kreditnya.** Produk ikutan terbentuk di suatu tahap = kg masuk tahap itu × koefisien produk ikutan (porsi dari **masuk** tahap). Di paket ini:
- trimming dan potongan = kg masuk tahap penggilingan × porsi trimming;
- produk turun kelas = kg masuk tahap pengemasan × koefisien turun kelas. Koefisien ini adalah porsi dari kg **masuk tahap pengemasan**, bukan porsi dari reject kemas, walaupun labelnya menyebut reject.

Jumlah per jenis = jumlah atas semua produk.
Nilai realisasi neto (NRV) per kg produk ikutan = harga jual produk ikutan bulan itu × (1 + skenario harga) × (1 − persen biaya olah dan jual).
Produk ikutan dinilai pada NRV saat terbentuk: nilai masuk persediaan produk ikutan per jenis = kg terbentuk × NRV. Jumlah yang sama **mengurangi** biaya produksi produk utama asalnya (kredit produk ikutan per produk utama = jumlah atas jenis dari kg ikutan asal produk itu × NRV jenis itu).
Sisa massa yang bukan produk bagus dan bukan produk ikutan adalah susut tak terpakai (memo).
Input: L3.PRD02.KOEF_TRIMMING (mengisi L2.E3.KOEF_IKUTAN jenis trimming dan potongan, tahap penggilingan), L3.PRD02.KOEF_TURUN_KELAS (mengisi L2.E3.KOEF_IKUTAN jenis produk turun kelas, tahap pengemasan). Jangan mengisi L2.E3.KOEF_IKUTAN.

**K-23b Persediaan dan penjualan produk ikutan.** Target stok akhir produk ikutan (kg) = kg terbentuk bulan berikut (K-03) × hari stok produk ikutan ÷ hari kalender bulan itu. Kg terjual = max(0; stok awal + kg terbentuk − target stok akhir). Stok akhir = stok awal + terbentuk − terjual.
Metode rata-rata tertimbang bulanan: nilai rata-rata per kg = (saldo Rp awal + nilai masuk bulan itu) ÷ (stok awal + kg terbentuk); nol bila pembaginya nol. Beban pokok produk ikutan terjual = kg terjual × nilai rata-rata. Saldo akhir Rp = saldo awal + nilai masuk − beban pokok produk ikutan. Beban pokok produk ikutan masuk beban pokok penjualan (K-37). Pendapatannya di K-15.
Input: L2.E3.DIO_IKUTAN.
Saldo awal: L2.E3.STOK_IKUTAN_UNIT, L2.E3.SALDO_IKUTAN.

---

## D. Bahan dan energi

**K-24 Pemakaian bahan.** Dua jalur, dijumlahkan per produk × bahan:
- bahan yang mengikuti massa masuk: input produksi (kg masuk thawing, K-21) × pemakaian per kg masuk × (1 − porsi rework bentuk produk itu). Di paket ini hanya **protein bahan baku** (protein per kg masuk tahap pertama). Rework bentuk (reject bentuk kembali ke adonan) menggantikan bahan baru **hanya di jalur ini**;
- bahan yang mengikuti barang jadi: volume produksi × pemakaian per kg barang jadi:
  - bahan pengisi dan bumbu: porsi pengisi per kg barang jadi;
  - minyak goreng: minyak per kg barang jadi;
  - kemasan primer: kemasan primer per pak ÷ (berat per pak dalam gram ÷ 1.000), yaitu jumlah pak per kg × kemasan per pak;
  - karton kemasan: karton per pak ÷ (berat per pak ÷ 1.000).

  Bila berat per pak kosong atau nol, pemakaian kemasan primer dan karton per kg nol.

Pemakaian rencana = jumlah kedua jalur × (1 + penyimpangan takaran bahan itu). Pemakaian per bahan = jumlah atas produk.
Input: L3.PRD02.RESEP_PROTEIN (mengisi L2.E3.RESEP_MASUK bahan protein), L3.PRD02.PORSI_PENGISI (mengisi L2.E3.RESEP_KELUAR bahan pengisi dan bumbu), L3.PRD02.MINYAK_KG (mengisi L2.E3.RESEP_KELUAR minyak goreng), L3.PRD02.KEMASAN_PAK dan L3.PRD02.KARTON_PAK dengan L3.PRD02.BERAT_PAK (mengisi L2.E3.RESEP_KELUAR kemasan primer dan karton kemasan), L3.PRD02.REWORK_BENTUK (mengisi L2.E3.REWORK_PCT), L3.PRD02.SELISIH_TAKARAN (mengisi L2.E3.SELISIH_PAKAI). Sel engine L2.E3.RESEP_MASUK dan L2.E3.RESEP_KELUAR untuk pasangan produk × bahan lain kosong; jangan mengisi L2.E3.REWORK_PCT dan L2.E3.SELISIH_PAKAI.

**K-26 Pembelian bahan.** Target stok akhir bahan = pemakaian bahan bulan berikut (K-03) × hari stok bahan ÷ hari kalender bulan itu. Pembelian (satuan) = pemakaian + target stok akhir − stok awal, minimal nol. Pembelian (Rp) = pembelian satuan × harga bahan.
Harga bahan = (harga rupiah + harga USD × kurs) ÷ (1 − persen refaksi) × (1 + skenario bahan); nol bila persen refaksi = 1.
- Protein bahan baku: harga rupiah = harga protein per kg netto bulan itu; persen refaksi = glazing (air es pelapis bahan beku). Harga efektif per kg protein bersih = harga per kg netto ÷ (1 − glazing).
- Bahan lain: harga rupiah diisi di sel engine; refaksi kosong.

Harga tanpa PPN dan tidak diindeks inflasi.
Input: L2.E3.DIO_BAHAN, L3.PRD02.HARGA_PROTEIN (mengisi L2.E3.HARGA_LOKAL bahan protein), L3.PRD02.GLAZING (mengisi L2.E3.REFAKSI_PCT bahan protein), L2.E3.HARGA_LOKAL (hanya bahan selain protein), L2.E3.REFAKSI_PCT (kosong untuk bahan lain), L2.E3.HARGA_USD (kosong), L1.1.KURS.

**K-27 Metode biaya bahan: rata-rata tertimbang bulanan.** Harga rata-rata bulan itu = (saldo Rp awal + pembelian Rp) ÷ (stok satuan awal + pembelian satuan); nol bila pembaginya nol. Pemakaian Rp = pemakaian satuan × harga rata-rata. Saldo akhir Rp = saldo awal + pembelian − pemakaian. Biaya bahan per produk = pemakaian produk itu × harga rata-rata bahan.
Saldo awal: L2.E3.STOK_UNIT, L2.E3.SALDO_BAHAN.

**K-28 Energi proses.** Dibebankan langsung ke produk sebagai biaya variabel, tidak lewat pool: kg **masuk** tahap × pemakaian energi per kg masuk × harga energi × indeks inflasi × (1 + skenario energi), dijumlah atas tahap dan jenis energi. Empat pasangan tahap × energi dipakai:
- gas di pemasakan (semua produk), dari lapis khusus;
- listrik pembekuan di pembekuan (semua produk), dari lapis khusus;
- listrik pembekuan di pengemasan (ruang kemas berpendingin), diisi di sel engine;
- uap di pemasakan (hanya siap saji beku), diisi di sel engine.

Harga per satuan energi untuk ketiga jenis dari lapis khusus. Minyak goreng adalah bahan (K-24), bukan energi.
Input: L3.PRD02.GAS_KG (mengisi L2.E3.ENERGI_UNIT gas di pemasakan), L3.PRD02.LISTRIK_BEKU (mengisi L2.E3.ENERGI_UNIT listrik pembekuan di pembekuan), L2.E3.ENERGI_UNIT (hanya listrik pembekuan di pengemasan dan uap di pemasakan), L3.PRD02.HARGA_ENERGI_L3 (mengisi L2.E3.HARGA_ENERGI; jangan mengisi L2.E3.HARGA_ENERGI).

---

## E. Upah langsung dan overhead pabrik

**K-29 Pool overhead pabrik.** Sepuluh pool, dengan sifat dan basis alokasi:

| No | Pool | Isi | Sifat | Basis alokasi |
|---|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) × porsi biaya bersama | SEMI | jam orang |
| 2 | Staf pabrik | Biaya SDM kelompok STAF_PABRIK × porsi biaya bersama | TETAP | jam orang |
| 3 | Penyusutan pabrik | (Penyusutan aset tetap + penyusutan aset hak guna bertujuan PABRIK) × porsi biaya bersama | TETAP | jam mesin |
| 4 | Listrik pabrik | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | jam mesin |
| 5 | Air dan utilitas | Bagian dasar: dasar × indeks inflasi | SEMI | jam mesin |
| 6 | Pemeliharaan mesin | Bagian dasar: dasar × indeks inflasi | SEMI | jam mesin |
| 7 | Pemeliharaan bangunan | Dasar × indeks inflasi | TETAP | luas per produk |
| 8 | Rumah tangga pabrik | Dasar × indeks inflasi | TETAP | jam orang |
| 9 | Mutu, laboratorium, sanitasi | Dasar × indeks inflasi | TETAP | volume produksi (kg barang jadi) |
| 10 | Asuransi pabrik | Dasar × indeks inflasi | TETAP | jam mesin |

Porsi biaya bersama engine = 100% karena paket hanya berisi satu engine.
Input: L2.E3.POOL_LISTRIK_DASAR, L2.E3.POOL_AIR_DASAR, L2.E3.POOL_PEML_MESIN_DASAR, L2.E3.POOL_PEML_BANG_DASAR, L2.E3.POOL_RT_PABRIK_DASAR, L2.E3.POOL_MUTU_DASAR, L2.E3.POOL_ASURANSI_PABRIK_DASAR, L2.E3.LUAS_PRODUK, L2.E3.PORSI_BERSAMA (= 1).

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 boleh punya tarif per jam mesin, pada harga awal; di paket ini ketiganya diisi. Bagian mengikuti kegiatan pool itu = tarif × jumlah jam mesin semua produk bulan itu (K-22) × indeks inflasi, dan untuk listrik juga × (1 + skenario energi). Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk overhead pabrik tunai, dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke produk menurut porsi jam mesin produk terhadap jumlah jam mesin semua produk (nol bila jumlah itu nol), seluruhnya variabel, tanpa faktor serap. Ia menambah overhead per produk (K-34).
Input: L2.E3.POOL_LISTRIK_TARIF, L2.E3.POOL_AIR_TARIF, L2.E3.POOL_PEML_MESIN_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (untuk pool 4–6: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap.
Input: L2.E3.POOL_VAR_PCT.

**K-31 Kapasitas normal dan beban kapasitas menganggur (PSAK 202).** Faktor serap = min(1; utilisasi penentu ÷ utilisasi kapasitas normal). Bagian tetap yang diserap ke produk = bagian tetap × faktor serap. Bagian tetap yang tidak terserap langsung dibebankan sebagai "Beban kapasitas menganggur" di beban pokok penjualan bulan itu, tidak masuk persediaan.
Input: L3.PRD02.KAP_NORMAL_L3 (mengisi L2.E3.KAP_NORMAL; jangan mengisi L2.E3.KAP_NORMAL).

**K-32 Urutan dan cara alokasi overhead.**
1. Kumpulkan sepuluh pool (K-29; untuk pool 4–6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke produk menurut porsi basis produk itu terhadap jumlah basis semua produk (jam orang per produk, jam mesin per produk, luas per produk, atau kg barang jadi per produk). Bila jumlah basis semua produk untuk suatu pool nol, pool itu tidak dialokasikan: bagian variabel dan tetap terserapnya ikut beban kapasitas menganggur (tidak terjadi di paket ini).
5. Tambahkan bagian mengikuti kegiatan per produk (K-29a).

Tidak ada alokasi bertahap antarpool. Energi proses dan upah langsung tidak masuk pool.

**K-33 Upah langsung.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan, upah harian dan borongan termasuk biaya shift tambahan, THR, bonus, BPJS) × porsi biaya bersama dialokasikan ke produk menurut porsi jam orang produk (keenam tahap) terhadap jumlah jam orang semua produk. Tidak ada penelusuran langsung per tahap, dan tidak terkena faktor serap.
Upah harian dan borongan sendiri dihitung di K-52 dari basis upah tiap tahap: thawing, penggilingan, dan pembekuan berbasis JAM; pembentukan dan pemasakan berbasis BULANAN; pengemasan berbasis BORONG.
Input: L2.E3.BASIS_UPAH, L2.E3.TARIF_BORONG, L2.E3.TARIF_BORONG_PRODUK (kosong), L1.9.TARIF_JAM_HARIAN, L3.PRD02.JAM_ORANG_TAHAP.

**K-34 Biaya produksi dan barang dalam proses.** Biaya produksi produk bulan itu = biaya bahan + upah langsung + energi proses + overhead per produk (alokasi pool + bagian mengikuti kegiatan) − kredit produk ikutan (K-23a). Upah langsung, energi proses, dan overhead per produk bersama-sama disebut **biaya konversi** (dipakai untuk akun TB BIAYA_DISERAP, bagian O). Saldo akhir barang dalam proses (Rp) = biaya produksi bulan itu × hari WIP produk ÷ hari kalender bulan itu. WIP tidak dilacak dalam kg. Biaya selesai = biaya produksi + WIP awal − WIP akhir (− bagian varians produk, nol pada bulan BP).
Input: L2.E3.HARI_WIP.
Saldo awal: L2.E3.SALDO_WIP.

**K-35 Barang jadi: rata-rata tertimbang bulanan.** Biaya per kg = (saldo barang jadi awal Rp + biaya selesai) ÷ (stok barang jadi awal + volume produksi); nol bila pembaginya nol. Beban pokok produk = volume jual (dikirim) × biaya per kg. Penghapusan = kg dihapus × biaya per kg, dibebankan ke "Beban pokok – afkir dan kedaluwarsa". Saldo akhir = saldo awal + biaya selesai − beban pokok − penghapusan.

**K-36 Varians produksi.** Pada bulan BP varians nol.
Input: L2.E3.COGM_GL, L2.E3.COGM_KARTU, L2.E3.PAKAI_GL, L2.E3.SUSUT_UKUR (kosong pada bulan BP).

**K-37 Beban pokok penjualan di laporan.** Jumlah beban pokok semua produk + beban kapasitas menganggur + penghapusan barang jadi + beban pokok produk ikutan terjual (K-23b) + varians (nol) + pos blok yang tidak dipakai (nol, K-17).

---

## F. Beban penjualan

**K-40† Pengiriman.** Volume jual (kg dikirim, sebelum retur, jumlah semua produk) per kanal × ongkos kirim per kg kanal itu. Tidak diindeks. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.KIRIM_UNIT.

**K-41 Komisi.** Pendapatan neto kanal × persen komisi kanal itu. Dibayar tunai di bulan yang sama, tanpa PPN masukan dan tanpa utang.
Input: L1.8.KOMISI_PCT.

**K-42 Promosi.** Dasar promosi × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.PROMOSI_DASAR.

**K-43 Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Pengiriman + komisi + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL + beban kerugian piutang (K-90) + beban penjualan khusus engine, yaitu beban olah dan jual produk ikutan (K-15) ditambah beban penjualan khusus per kanal (kosong, K-13). Beban penjualan khusus engine kena PPN masukan dan masuk utang lain-lain.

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

**K-50 Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG, TIDAK_LANGSUNG, STAF_PABRIK, JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di PRD-02). Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = (jam orang di tahap berbasis JAM × tarif jam harian + kg keluar tahap berbasis BORONG × tarif borongan tahap itu) × indeks upah × (1 + skenario upah), **ditambah biaya shift tambahan (K-22a)**. Jam orang tahap = jumlah atas produk dari kg masuk tahap × jam orang per kg masuk (K-22). Kg keluar tahap pengemasan = volume produksi. Tahap berbasis BULANAN tidak menimbulkan upah harian; pekerjanya dibayar lewat gaji bulanan kelompok LANGSUNG. Tarif borongan per produk (kosong) bila diisi menggantikan tarif tahap untuk produk itu.
Input: L2.E3.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN, L2.E3.TARIF_BORONG, L2.E3.TARIF_BORONG_PRODUK.

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok. Pada bulan pembayaran THR (nomor bulan kalender 1–12), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54 Bonus.** Sama dengan THR, memakai faktor bonus dan bulan bonus.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55 BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas. Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur. Iuran bagian karyawan dan potongan PPh 21 tidak dimodelkan terpisah. Iuran atas pekerja harian dan borongan tidak dihitung (lingkup model).
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan borongan bulan itu, termasuk biaya shift tambahan) × hari gaji belum dibayar ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum (tidak dialokasi ke pabrik) dan bersifat nonkas. Pembayaran pesangon mengurangi liabilitas dan kas. Pengukuran kembali (positif = liabilitas naik) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian/borongan (termasuk biaya shift tambahan, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
- LANGSUNG ke biaya produk (K-33);
- TIDAK_LANGSUNG ke pool 1 (K-29);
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

**K-64 Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka. Aset hak guna awal sama besar.
- Pada bulan mulai: aset hak guna dan liabilitas bertambah sebesar nilai itu, pembayaran pertama langsung mengurangi liabilitas, dan bunga bulan itu nol.
- Bulan berikutnya: bunga = saldo liabilitas akhir bulan lalu × tarif ÷ 12; liabilitas akhir = awal + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa, dengan tujuan yang sama seperti K-62.
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Saldo pembuka biaya dibayar di muka diamortisasi sama rata mulai Januari: cicilan bulanan = saldo pembuka ÷ sisa masa saldo pembuka (bila kosong, masa manfaat), dan tidak melebihi sisa saldo pembuka yang belum diamortisasi. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL (kosong).

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead pabrik tunai pool 4–10, termasuk bagian mengikuti kegiatan K-29a, + energi proses) bulan itu × hari akrual ÷ hari kalender. Akrual tanpa PPN. Lihat juga K-92: hari akrual dan hari utang lain-lain adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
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

**K-80† PPN keluaran.** Terutang pada bulan penjualan. Dasar = pendapatan neto per kanal (setelah potongan, klaim, retur) × porsi kena PPN kanal itu, ditambah penjualan produk ikutan (K-15, seluruhnya kena PPN). PPN keluaran = dasar × tarif PPN.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bahan + dasar pembelian non-bahan + belanja modal. Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead pabrik tunai (pool 4–10, termasuk bagian bertarif pool 4–6, K-29a) + energi proses + pengiriman + promosi + listing + beban penjualan khusus engine (beban olah dan jual produk ikutan, K-15). PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan. Satu porsi berlaku untuk semua jenis pembelian.

Tidak masuk dasar PPN masukan: gaji, upah, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96).

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Jadi beban bulanan bisa negatif bila laba kumulatif turun. Koreksi fiskal positif menambah penghasilan kena pajak. Rugi fiskal awal adalah angka tetap untuk setahun.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96); tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi. Di paket ini saldo kosong (nol) di semua bulan.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86 PPh final.** Tidak ada penghasilan final di PRD-02 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = pendapatan neto kanal bulan itu (semua produk) × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Piutang termasuk PPN; penjualan produk ikutan tidak menimbulkan piutang. Cadangan kerugian kanal = saldo piutang kanal × persen cadangan. Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (disajikan di beban penjualan). Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91 Utang usaha bahan.** Saldo = pembelian bahan bulan itu × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92 Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.

**K-93 Uang muka.** Uang muka pelanggan (per kanal) dan uang muka pemasok diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Uang muka pelanggan tidak dikenai PPN dalam model.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Persediaan = saldo bahan (semua bahan) + barang dalam proses + barang jadi (semua produk) + persediaan produk ikutan (K-23b), dikurangi cadangan penurunan nilai (nol). Persediaan pita dan cukai melekat nol (K-17).

**K-95† Aset modal kerja.** (Piutang dana talangan tidak dipakai di PRD-02; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (aset kontrak dan hak ambil-atau-bayar bahan, nol) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (saldo PPh final bila negatif; nol, K-86). **PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96).

**K-96† Liabilitas modal kerja.** Utang usaha bahan + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (saldo PPh final bila positif; nol) + provisi + liabilitas operasi lain engine (provisi engine, liabilitas kontrak, utang royalti, utang cukai dan pajak rokok, jaminan kemasan; semuanya nol, K-17). Saldo PPN atau PPh badan yang lebih bayar masuk sebagai angka negatif dan mengurangi pos ini.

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
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap register + aset dalam penyelesaian + aset hak guna + aset tetap yang dikelola engine (nol) + saldo pajak tangguhan neto (**bertanda**, K-85; saldo negatif mengurangi jumlah aset) + investasi, kas dibatasi, dan nilai wajar derivatif (nol, K-68).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset
  - − kenaikan aset modal kerja (K-95, termasuk persediaan, piutang neto, dan biaya dibayar di muka)
  - \+ kenaikan liabilitas modal kerja (K-96)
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

## O. Pos memo lapis khusus PRD-02 yang tidak memengaruhi laporan

Pos di bagian ini tidak masuk laporan keuangan. Tiga di antaranya ada di `POS-RINCI.csv` (kemasan primer per kg, harga jual bersih per pak, biaya per pak); sisanya tidak masuk kunci.

**K-110 Konversi per pak.** Angka per pak = angka per kg × berat per pak (gram) ÷ 1.000. Berat per pak diisi per produk.
Input: L3.PRD02.BERAT_PAK.

**K-111 Analisis per pak (Rp per pak), per produk per bulan.**
- Harga jual bersih per pak = harga bersih per kg (K-14) × berat per pak ÷ 1.000.
- Biaya per pak = biaya rata-rata per kg barang jadi bulan itu (K-35) × berat per pak ÷ 1.000.
- Margin per pak = harga jual bersih per pak − biaya per pak.
- Bahan per pak = (jumlah biaya bahan produk itu ÷ volume produksi) × berat ÷ 1.000.
- Energi per pak, upah per pak, overhead per pak = (energi proses, upah langsung, atau overhead per produk termasuk bagian mengikuti kegiatan) ÷ volume produksi × berat ÷ 1.000.
- Kemasan per pak = (biaya bahan kemasan primer + karton kemasan produk itu) ÷ volume produksi × berat ÷ 1.000.
- Afkir per pak = penghapusan barang jadi ÷ volume jual × berat ÷ 1.000.
- Daya dan energi per pak = (energi proses + biaya bahan minyak goreng) ÷ volume produksi × berat ÷ 1.000.

Setiap pembagian bernilai nol bila pembaginya nol. Komponen per pak **tidak** berjumlah sama dengan biaya per pak: kredit produk ikutan tidak punya baris per pak, dan biaya per pak memakai biaya rata-rata stok, bukan biaya produksi bulan itu.

**K-112 Rasio dan penanda lain.**
- Rendemen kumulatif = volume produksi ÷ input produksi (nol bila input nol). Ada dua baris dengan isi yang sama (rendemen kumulatif dan rendemen protein kumulatif).
- Porsi protein formula = 1 − porsi pengisi per kg barang jadi.
- Harga protein bersih = harga bahan protein bahan baku (K-26).
- Kemasan primer per kg dan karton per kg (K-24) adalah pengisi resep, dan juga tersaji sebagai pos memo.
- Utilisasi penentu (K-22).
- Ringkasan pos laporan dari engine: pendapatan neto semua produk dan kanal; saldo bahan; saldo barang dalam proses; saldo barang jadi; biaya bahan; upah langsung; overhead per produk + energi proses; penghapusan; beban pokok produk; saldo produk ikutan; beban kapasitas menganggur.

**K-113 Pembanding aktual dan cek.** Semua pembanding aktual kosong pada bulan BP, sehingga selisih timbangan formula, persen susut tak terjelaskan (bernilai nol bila bahan keluar aktual kosong), dan cek yang merujuk aktual tidak bermakna di paket ini. Cek bertanda (umur simpan, rendemen, kapasitas, alokasi habis, mutasi persediaan, jumlah operator) tidak memengaruhi laporan.
Input (kosong pada bulan BP): L3.PRD02.TERIMA_AKTUAL, L3.PRD02.KELUAR_AKTUAL, L3.PRD02.DRIP_AKTUAL, L3.PRD02.TRIMMING_AKTUAL, L3.PRD02.TIMBANG_AKTUAL, L3.PRD02.LOSS_MASAK_AKTUAL, L3.PRD02.PAK_AKTUAL, L3.PRD02.REJECT_AKTUAL, L3.PRD02.JAM_JALAN_AKTUAL, L3.PRD02.JADI_AKTUAL, L3.PRD02.HPP_GL.

**K-114 Memo lapis umum.** Biaya variabel, biaya tetap, margin kontribusi, titik impas, leverage operasi, dan margin keamanan (analisis impas lapis umum) serta peta GL dan saldo GL aktual tidak masuk kunci. Peta GL hanya dipakai di bulan aktual.
Input (kosong): L1.16.MAP_GL, L1.16.POSISI, L1.16.AKTUAL_GL.

### Isi akun TB: biaya konversi yang diserap dan hubungan kontrol
Akun di bagian ini masuk kunci, berbeda dengan pos memo di atas. Saldo akun laba rugi di TB (kunci `AKUN:<akun>`) bersifat **kumulatif sejak Januari 2027**, tanpa saldo pembuka. Tanda: debit positif, kredit negatif. Biaya pabrik (gaji, upah, BPJS, penyusutan, overhead, energi) dicatat penuh di akun menurut sifatnya; bagian yang dibebankan ke produk dikeluarkan lagi lewat akun BIAYA_DISERAP, lalu kembali menjadi beban lewat akun HPP dan AFKIR saat barang terjual atau dihapus. Jadi biaya pabrik tidak tercatat dua kali.

- **BIAYA_DISERAP** (pengurang beban, bersaldo kredit, ditulis **negatif**) = − jumlah atas semua produk dari biaya konversi bulan itu, dijumlah sejak Januari. Biaya konversi produk = upah langsung per produk (K-33) + energi proses per produk (K-28) + overhead per produk, yaitu alokasi pool ditambah bagian mengikuti kegiatan (K-32, K-29a). **Tidak termasuk** biaya bahan, kredit produk ikutan, beban kapasitas menganggur, dan saldo barang dalam proses awal atau akhir. Dasarnya produksi bulan itu, bukan penjualan. Pemeriksaan silang: besarnya sama dengan biaya SDM LANGSUNG + jumlah biaya sepuluh pool (bagian dasar dan bagian mengikuti kegiatan) + energi proses − beban kapasitas menganggur.
- **HPP** = beban pokok semua produk terjual (K-35), berisi bahan dan biaya konversi yang ikut terjual sesudah dikurangi kredit produk ikutan; tidak termasuk penghapusan barang jadi (akun AFKIR), kapasitas menganggur (akun IDLE), dan produk ikutan (akun HPP_IKUTAN). Selisih antara BIAYA_DISERAP dan biaya konversi di dalam HPP dan AFKIR adalah perubahan persediaan barang dalam proses dan barang jadi.
- **IDLE** = beban kapasitas menganggur (K-31). Ini akun reklasifikasi: biayanya sudah tercatat di akun menurut sifat dan belum punya akun lawan.
- **K3_HAK_BAHAN** (aset) dan **K3_BEBAN_HAK_BAHAN** (beban) adalah akun hak ambil-atau-bayar bahan; keduanya nol karena blok itu kosong di paket ini (K-17).

**Hubungan kontrol TB.** (1) Jumlah semua akun neraca = 0; akun SALDO_LABA sudah memuat laba bersih berjalan. (2) Jumlah semua akun laba rugi = − laba bersih kumulatif sejak Januari + saldo akun IDLE. IDLE adalah satu-satunya akun reklasifikasi tanpa lawan di paket ini.

---

## P. Anggota dimensi, atribut, dan pembagi

Tidak ada syarat skenario: masukan sudah ditetapkan (`masukan/`). Cabang rumus yang tidak teruji oleh masukan ini dicatat penulis secara terpisah.

**(a) Dimensi, anggota, dan atribut yang dipakai masukan.** Lingkup `E3` di `anggota.csv` mengisi dimensi engine (L2.E3.PRODUK, L2.E3.KANAL, L2.E3.STASIUN, L2.E3.BAHAN, L2.E3.IKUTAN, L2.E3.JENIS_ENERGI, L2.E3.POOL) dan menggantikan daftar di catatan dimensi lapis khusus (L3.PRD02.PRODUK, L3.PRD02.KANAL, L3.PRD02.STASIUN, L3.PRD02.BAHAN, L3.PRD02.IKUTAN, L3.PRD02.JENIS_ENERGI). Dimensi kemasan beredar (L2.E3.KEMASAN) tidak punya anggota, sehingga semua pos kemasan beredar nol (K-17).
- Produk `p` (E3): `daging olahan beku`, `ikan olahan beku`, `siap saji beku`. Satuan kg barang jadi; berat per pak 500 g, 400 g, dan 1.000 g.
- Kanal `c` (E3): `ritel modern`, `horeka dan institusi`, `distributor beku`, `daring`. Kanal ini juga dipakai lapis umum (piutang, porsi kena PPN, cadangan kerugian, komisi, pengiriman, listing).
- Tahap `s` (E3), **berurutan dari hulu**: `thawing`, `penggilingan`, `pembentukan`, `pemasakan`, `pembekuan`, `pengemasan`. Urutan ini menentukan rantai massa (K-21). Atribut `L2.E3.BASIS_UPAH` (juga diisi di `isian.csv` dengan nilai yang sama): `JAM` (upah per jam orang × tarif jam harian), `BULANAN` (tanpa upah harian; dibayar lewat gaji bulanan), `BORONG` (per kg keluar tahap × tarif borongan). Thawing, penggilingan, pembekuan JAM; pembentukan, pemasakan BULANAN; pengemasan BORONG.
- Bahan `m` (E3): `protein bahan baku` (kg protein bersih; harganya per kg netto berglazing, K-26), `bahan pengisi dan bumbu` (kg), `minyak goreng` (kg), `kemasan primer` (satuan kemasan), `karton kemasan` (satuan karton).
- Produk ikutan `b` (E3): `trimming dan potongan`, `produk turun kelas` (kg).
- Energi `j` (E3): `gas` (m³), `listrik pembekuan` (kWh), `uap` (satuan uap; tidak punya baris pemakaian lapis khusus, diisi di sel engine).
- Pool `g` (E3), **berurutan** seperti tabel K-29: `SDM tidak langsung`, `staf pabrik`, `penyusutan pabrik`, `listrik pabrik`, `air dan utilitas`, `pemeliharaan mesin`, `pemeliharaan bangunan`, `rumah tangga pabrik`, `mutu dan sanitasi`, `asuransi pabrik`.
- Lapis umum (L1): kelompok SDM `k` = `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM`; tujuan `u` = `PABRIK`, `JUAL`, `UMUM`; departemen `d` = `keuangan dan umum`; aset `a` dengan atribut `L1.11.TUJUAN` (`lini produksi beku` dan `freezer spiral baru` PABRIK, `kendaraan berpendingin` JUAL, `peralatan kantor` UMUM); sewa `l` = `gudang beku sewaan` dengan atribut `L1.12.TUJUAN_SEWA` = PABRIK; fasilitas `f` dengan atribut `L1.12.JENIS`: `kredit investasi` BERJANGKA, `rekening koran` REVOLVER.

Nama tahap, bahan, produk ikutan, dan energi di atas dirujuk langsung oleh pengisi lapis khusus, sehingga harus ditulis persis (tanpa beda huruf besar kecil). Nama `k`, `u`, dan nilai atribut juga dirujuk rumus.

**(b) Pembagi yang bisa nol dan perlakuannya.**
- Dijaga (hasil nol bila pembagi nol): harga rata-rata bahan, barang jadi, dan produk ikutan (stok awal + masuk); utilisasi tahap (jam tersedia); jam per shift di shift tambahan; alokasi pool (jumlah basis semua produk; sisanya ke kapasitas menganggur, K-32); bagian mengikuti kegiatan per produk (jumlah jam mesin); harga bersih per kg dan semua pos per pak (volume jual atau produksi); rendemen kumulatif (input produksi); kemasan per kg (berat per pak); harga bahan bila persen refaksi = 1; persen susut tak terjelaskan (bahan keluar aktual).
- Tidak dijaga, tetapi **tidak nol** pada masukan ini: jumlah jam orang semua produk (alokasi upah langsung, K-33); utilisasi kapasitas normal (faktor serap, K-31); hari kalender; rantai rendemen (semua rendemen di atas nol). Bila salah satunya nol, mesin memberi galat, bukan nol.
- Siap saji beku tidak punya volume di kanal distributor beku: semua pos produk × kanal itu nol; tidak ada pembagian per produk × kanal.
