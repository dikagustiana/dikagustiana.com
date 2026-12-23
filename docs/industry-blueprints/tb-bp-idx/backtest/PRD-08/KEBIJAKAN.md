# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-08 (tambak udang dan ikan terpadu dengan pabrik pembekuan)

Paket: lapis 1 umum, dua engine dalam satu entitas, dan lapis khusus PRD-08.
- **E4 (tambak):** kohort kolam udang intensif, udang tradisional, dan ikan; tebar, pertumbuhan, mortalitas, panen, aset biologis menurut biaya akumulasi; hasil panen segar dijual ke pasar atau diserahkan ke pabrik sendiri pada harga pokok.
- **E3 (pabrik pembekuan):** empat tahap dengan rendemen, produk ikutan kepala, kulit, dan tulang, bahan segar dari tambak sendiri dan pemasok, glazing dan karton, shift tambahan pembekuan.
Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ada dan tidak boleh diubah.

Dokumen ini menjelaskan cara templat **dimaksudkan** menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03, PRD-11, PRD-06, dan OPS-78. Kebijakan yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya; untuk nomor bertanda itu, jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus kedua engine dan PRD-08, dengan subjudul per engine (E4: K-110 sampai K-137; E3: K-10 sampai K-38) dan aliran antar-engine di E.3 (K-240 sampai K-243). Kata "kanal" di lapis umum berarti salah satu dari empat kanal paket (K-240).

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, dan persen ditulis sebagai pecahan. Satuan:
- E4: ekor dan ekor-hari untuk populasi; kg untuk hasil panen, bobot, pakan, kapur, dan obat; m² untuk luas kolam; berat benur dan pertambahan bobot diisi dalam gram lalu dibagi 1.000;
- E3: kg untuk produk beku, produk ikutan, bahan segar, dan es glazing; karton untuk karton dan kemasan; kWh dan satuan bahan bakar untuk energi;
- jam untuk jam mesin, jam orang, dan jam aerator.

Ekor, kg, dan jam boleh pecahan. Tidak ada pembulatan di langkah antara, kecuali shift tambahan yang dibulatkan ke atas (K-22a): hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga jual, harga bahan, harga benur, dan tarif adalah harga **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03† Nilai bulan berikut di bulan terakhir.** Target stok yang memakai arus bulan berikutnya: bahan E3 (K-26), barang jadi E3 (K-23), produk ikutan E3 (K-23b), dan bahan tambak E4 (K-126). Target stok hasil panen E4 (K-136b) memakai kg masuk bulan itu sendiri. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral).

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur. Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan (mis. Minggu).
Input: L1.1.HARI_LIBUR.

**K-06† Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians produksi E3 (K-36), varians biaya kohort E4 (K-136), dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah yang diisi di Januari sudah berlaku penuh di Januari. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), dasar pool tunai dan tarif pool E3 (K-29, K-29a), harga energi proses E3 (K-28), dan dasar pool tunai dan tarif pool E4 (K-129, K-129a; dasar listrik dan aerasi yang dihitung dari aerator juga diindeks).
- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian (E3 dan E4) dan tarif borongan E3 (K-52), dan biaya per shift tambahan E3 (K-22a).
- Tidak diindeks (nilai nominal bulan itu): harga jual produk beku, harga pasar hasil segar, harga transfer, harga produk ikutan, harga ekor dibuang; harga bahan pabrik dan tambak, harga benur, persen reject; ongkos kirim per kg, listing, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke:
- SKEN_VOL: volume jual produk beku E3 (K-10). Volume E4 tidak ikut (volume jual E4 berasal dari panen, K-136b);
- SKEN_HARGA: harga jual E3 (K-10), harga produk ikutan (K-15), harga pasar hasil segar dan harga ekor dibuang E4 (K-111, K-114). Untuk kanal pabrik sendiri pengali ini dihapus lagi oleh harga transfer (K-111);
- SKEN_BAHAN: harga bahan pabrik dari pemasok, karton, dan es (K-25) dan harga bahan tambak (K-126). Harga bahan tambak sendiri tetap sama dengan biaya rata-rata per kg E4 (K-25), dan harga benur tidak ikut;
- SKEN_ENERGI: energi proses E3 (K-28), pool listrik pabrik E3 dan pool listrik dan aerasi E4, bagian dasar dan bagian bertarif (K-29, K-29a, K-129, K-129a);
- SKEN_UPAH: dasar upah bulanan, tarif jam harian, tarif borongan, dan biaya shift tambahan (K-51, K-52, K-22a).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD dikonversi dengan kurs bulan itu; di PRD-08 kedua engine tidak punya harga USD (kosong). Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada skenario dasar seluruhnya kosong.
Input: L1.1.KURS, L2.E3.HARGA_USD, L2.E4.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

## B. Kanal, volume, dan pendapatan

Paket ini memakai dua engine dalam satu entitas tambak dan pabrik pembekuan hasil perairan:
- **Engine tambak (E4, kohort biologis)**: kolam udang dan ikan dipelihara per kohort sampai panen; hasil panen segar dijual ke pasar segar dan pengepul atau diserahkan ke pabrik sendiri. Kanal miliknya `pabrik pengolahan sendiri` dan `pasar segar dan pengepul`. Nomor kebijakannya K-110 sampai K-137.
- **Engine pabrik (E3, konversi rendemen)**: udang dan ikan segar diolah menjadi produk beku lewat empat tahap, dengan produk ikutan. Kanal miliknya `pembeli ekspor` dan `distributor dalam negeri`. Nomor kebijakannya K-10 sampai K-38.

Hasil panen yang diserahkan ke pabrik sendiri dijual E4 dengan harga sama dengan biaya rata-rata per kg, dibeli E3 sebagai bahan `udang segar tambak sendiri` dan `ikan segar tambak sendiri` dengan harga yang sama, lalu dieliminasi sekali di lapis umum. Aliran antar-engine (penjualan internal, biaya bersama, eliminasi, lingkup kanal) ada di K-240 sampai K-243. Kalimat "per kanal" di bagian engine hanya berlaku untuk kanal milik engine itu.

Urutan hitung yang dianjurkan: E4 lebih dulu (biaya rata-rata per kg hasil panen menjadi harga bahan sendiri E3), lalu E3, lalu lapis umum. Lapis umum membagi biaya SDM LANGSUNG, TIDAK_LANGSUNG, STAF_PABRIK, dan penyusutan PABRIK ke kedua engine (K-241), sedangkan biaya SDM LANGSUNG sendiri memuat upah harian dari kedua engine (K-52). Upah harian engine tidak bergantung pada biaya SDM, jadi urutannya: upah harian kedua engine → biaya SDM lapis umum → biaya kohort dan biaya produk.

### B.1 Engine tambak (E4)

Istilah: "kohort" = satu kelompok udang atau ikan yang ditebar bersama di satu kelas kolam (dimensi `h`); "kelas kolam" (dimensi `s`); "bahan tambak" (dimensi `m`: pakan pelet, kapur dan probiotik persiapan, obat dan kimia tambak); "hasil panen segar" (dimensi `p`, dalam **kg**). Ekor, ekor-hari, dan kg boleh pecahan; tidak ada pembulatan.

**K-110 Volume jual E4.** Tidak ada input permintaan: yang dijual adalah pasokan hasil panen di atas stok target (K-136b). Volume jual per produk dan kanal = volume jual produk (K-136b) × porsi volume panen kanal itu. Porsi kedua kanal tiap produk berjumlah 1; porsi diisi dengan banyak angka desimal dan harus dipakai apa adanya (porsi kanal `pabrik pengolahan sendiri` diisi sebesar kebutuhan bahan sendiri pabrik, K-242). Volume jual per kanal (untuk pengiriman, K-40) = jumlah kg kedua produk di kanal itu.
Input: L3.PRD08.PORSI_KANAL_PANEN (mengisi L2.E4.PORSI_KANAL; jangan mengisi L2.E4.PORSI_KANAL).

**K-111 Harga jual dan pendapatan kotor E4.** Pendapatan diakui pada bulan hasil panen dijual atau diserahkan. Harga per kg tanpa PPN dan tidak diindeks:
- kanal `pasar segar dan pengepul`: harga pasar hasil segar per produk per bulan;
- kanal `pabrik pengolahan sendiri`: **harga transfer** = biaya rata-rata per kg produk itu bulan itu (K-136b) ÷ (1 + skenario harga); bila (1 + skenario harga) nol, harga transfer nol. Harga transfer adalah rumus lapis khusus (pos rinci L3.PRD08.HARGA_TRANSFER_UDANG dan L3.PRD08.HARGA_TRANSFER_IKAN), bukan isian.

Harga jual = harga × (1 + skenario harga). Pendapatan kotor = volume jual (K-110) × harga jual. Akibatnya pendapatan kotor kanal pabrik sendiri tepat sama dengan volume yang diserahkan × biaya rata-rata per kg.
Input: L3.PRD08.HARGA_PASAR_SEGAR (mengisi L2.E4.HARGA kanal pasar; jangan mengisi L2.E4.HARGA).

**K-112 Potongan, klaim, dan retur E4.** Per produk dan kanal:
- potongan = pendapatan kotor × persen potongan (di masukan ini 1% untuk kedua produk di kanal pasar; kanal pabrik sendiri tanpa potongan);
- klaim = pendapatan kotor × persen klaim (kosong);
- retur = (pendapatan kotor − potongan) × persen retur (kosong).

Ketiganya mengurangi pendapatan, dasar piutang, dan dasar PPN. Barang retur tidak kembali ke persediaan.
Input: L2.E4.DISKON_PCT, L2.E4.KLAIM_PCT, L2.E4.RETUR_PCT.

**K-113 Pendapatan neto E4.** Per produk dan kanal = kotor − potongan − klaim − retur. Pendapatan neto per kanal (jumlah atas produk) **sebelum** eliminasi adalah dasar komisi lapis umum (K-41) dan dasar penjualan internal (K-242). Dasar piutang dan dasar PPN keluaran per kanal = pendapatan neto kanal × (1 − porsi penjualan internal kanal itu); untuk kanal pabrik sendiri porsinya 1, jadi dasarnya nol.

**K-114 Penjualan ekor dibuang (produk sampingan).** Per kohort = ekor dibuang atau dipanen dini karena penyakit bulan itu (K-119 butir 5) × bobot rata-rata per ekor **akhir bulan itu** (K-121) × porsi ekor dibuang yang dijual × harga jual per kg × (1 + skenario harga). Di masukan ini hanya kohort kolam udang intensif yang porsi dan harganya diisi; ekor dibuang kohort lain dimusnahkan (nol). Hasil ini tunai di bulan yang sama, tidak menimbulkan piutang, tidak masuk kanal mana pun, dan **seluruhnya** kena PPN keluaran (K-80). Biaya ekor dibuang tetap seluruhnya menjadi beban kematian (K-135 butir 3); hasil jualnya tidak mengurangi beban itu.
Input: L2.E4.PORSI_AFKIR_JUAL, L2.E4.HARGA_AFKIR.

**K-115 Beban penjualan khusus E4.** Nominal per kanal per bulan; kosong di masukan ini. Bila diisi: beban penjualan (K-44), dasar PPN masukan, dan utang lain-lain, tetapi tidak masuk akrual.
Input: L2.E4.BEBAN_JUAL_LAIN.

**K-116 Kanal internal E4.** Porsi penjualan internal kanal `pabrik pengolahan sendiri` = 1, kanal pasar = 0. Porsi ini rumus lapis khusus. Seluruh pendapatan neto kanal pabrik sendiri adalah penjualan internal (K-242).
Input: L2.E4.PORSI_INTERNAL (jangan diisi; diisi rumus lapis khusus bernilai 1 untuk kanal pabrik sendiri).

**K-117 Blok E4 yang tidak dipakai.** Netral karena isiannya kosong:
- harga bahan dalam USD;
- produksi hasil berulang dari ekor hidup (hasil per ekor-hari produktif × berat per hasil), porsi ekor produktif, bauran hasil berulang, umur akhir produksi, dan amortisasi aset biologis yang mengikutinya (amortisasi = (biaya tersedia − beban kematian − biaya dipanen) × porsi produktif × hari kalender ÷ sisa hari produksi; nol bila porsi produktif kosong);
- pengukuran nilai wajar (bobot hidup × harga wajar × (1 − biaya menjual), porsi nilai wajar; keuntungan nilai wajar ke pendapatan lain-lain);
- kemitraan plasma (bobot dipanen × tarif per kg; utang plasma = biaya bulan itu × hari bayar ÷ hari kalender);
- upah borongan per ekor-hari kelas kolam.

Input (semuanya kosong): L2.E4.HARGA_USD, L2.E4.HASIL_EKOR_HARI, L2.E4.BERAT_HASIL, L2.E4.PORSI_PRODUKTIF, L2.E4.BAURAN_HASIL, L2.E4.UMUR_AFKIR, L2.E4.HARGA_WAJAR, L2.E4.BIAYA_JUAL_NW, L2.E4.PORSI_NW, L2.E4.TARIF_PLASMA, L2.E4.HARI_BAYAR_PLASMA, L2.E4.TARIF_UPAH_EKOR.
Saldo awal (nol): L2.E4.ADJ_NW, L2.E4.UTANG_PLASMA.

### B.2 Engine pabrik (E3)

Satuan produk, produk ikutan, dan bahan segar adalah **kg**; karton dan kemasan dalam karton; es glazing dalam kg.

**K-10 Volume jual dan pendapatan kotor E3.** Per produk beku dan kanal: volume jual = volume isian × (1 + skenario volume); harga setelah skenario = harga jual per kg × (1 + skenario harga), tidak diindeks; pendapatan kotor = volume jual × harga setelah skenario. Pendapatan diakui pada bulan produk dikirim. Keempat produk dijual di kedua kanal.
Input: L3.PRD08.VOL_JUAL_BEKU (mengisi L2.E3.VOL_JUAL), L3.PRD08.HARGA_JUAL_BEKU (mengisi L2.E3.HARGA). Jangan mengisi L2.E3.VOL_JUAL dan L2.E3.HARGA.

**K-11 Potongan mutu dan program dagang.** Potongan = pendapatan kotor × persen potongan (ekspor 1,5%, distributor 3%). Mengurangi pendapatan, dasar piutang, dan dasar PPN.
Input: L3.PRD08.POTONGAN_MUTU (mengisi L2.E3.DISKON_PCT; jangan mengisi L2.E3.DISKON_PCT).

**K-12 Klaim pelanggan.** Klaim = pendapatan kotor × persen klaim (dasarnya kotor, bukan sesudah potongan). Di masukan ini hanya udang headless besar dan kecil di kanal ekspor.
Input: L2.E3.KLAIM_PCT.

**K-13 Retur.** Retur = (pendapatan kotor − potongan) × persen retur, tidak dikurangi klaim. Di masukan ini keempat produk di kanal distributor. Barang retur tidak kembali ke persediaan; beban pokok tetap dari volume dikirim; tidak ada biaya penanganan retur.
Input: L2.E3.RETUR_PCT.

**K-14 Pendapatan neto E3.** Per produk dan kanal = kotor − potongan − klaim − retur. Pendapatan neto per kanal (jumlah atas produk) adalah dasar piutang, PPN keluaran, dan komisi. Porsi penjualan internal kanal E3 kosong.
Input: L2.E3.PORSI_INTERNAL (kosong).

**K-15 Penjualan produk ikutan.** Dua produk ikutan (kepala dan kulit udang; tulang dan kepala ikan) terbentuk di proses (K-23a) dan dijual dari persediaannya (K-23b). Pendapatan = kg terjual × harga jual per kg × (1 + skenario harga); tunai, tanpa piutang, dan dikenai PPN keluaran penuh (tanpa porsi kena PPN kanal). Beban olah dan jual produk ikutan = pendapatan produk ikutan × persen biaya olah dan jual jenis itu (10%); disajikan di beban penjualan (K-44), kena PPN masukan, masuk utang lain-lain, tidak masuk akrual.
Input: L3.PRD08.HARGA_IKUTAN_L3 (mengisi L2.E3.HARGA_IKUTAN), L3.PRD08.BIAYA_JUAL_IKUTAN (mengisi L2.E3.BIAYA_IKUTAN_PCT). Jangan mengisi L2.E3.HARGA_IKUTAN dan L2.E3.BIAYA_IKUTAN_PCT.

**K-16 Pendapatan E3.** Pendapatan neto semua produk dan kanal + penjualan produk ikutan. E3 tidak menjual ke engine lain.

**K-17 Blok E3 yang tidak dipakai.** Netral karena isiannya kosong: kontrak menurut progres; royalti dan iuran; cukai, pita, pajak rokok, penundaan dan jaminannya; PPN atas harga jual eceran; cadangan penurunan nilai barang jadi; kemasan beredar dan jaminannya; aset tetap dan provisi yang dikelola engine; harga bahan dalam USD; tarif borongan per produk; bahan kembali ke proses; penanda "produk tidak melalui tahap" (keempat produk melewati keempat tahap); beban penjualan khusus E3.
Input: L2.E3.NILAI_KONTRAK, L2.E3.PCT_SELESAI, L2.E3.BEBAN_ROYALTI, L2.E3.HARI_BAYAR_ROYALTI, L2.E3.PUNGUT_TARIF, L2.E3.PUNGUT_PAJAK_PCT, L2.E3.PUNGUT_PORSI_KELUAR, L2.E3.PUNGUT_RUSAK_PCT, L2.E3.PUNGUT_DIO_PITA, L2.E3.PUNGUT_TUNDA_PCT, L2.E3.PUNGUT_HARI_TUNDA, L2.E3.PUNGUT_JAMINAN_PCT, L2.E3.PUNGUT_REFUND_PCT, L2.E3.PPN_HT_HJE, L2.E3.PPN_HT_TARIF, L2.E3.CAD_NRV_UNIT, L2.E3.KEM_HARGA, L2.E3.KEM_BELI, L2.E3.KEM_KELUAR, L2.E3.KEM_KEMBALI_PCT, L2.E3.KEM_HILANG_PCT, L2.E3.KEM_PUTARAN, L2.E3.KEM_JAMINAN_UNIT, L2.E3.CAPEX_ASET_LAIN, L2.E3.DEPLESI_ASET_LAIN, L2.E3.BEBAN_PROVISI, L2.E3.AKRESI_LAIN, L2.E3.REALISASI_PROVISI, L2.E3.HARGA_USD, L2.E3.TARIF_BORONG_PRODUK, L2.E3.REWORK_PCT, L2.E3.TIDAK_LEWAT, L2.E3.BEBAN_JUAL_LAIN (semuanya kosong).
Saldo awal (nol): L2.E3.SALDO_ASET_LAIN, L2.E3.SALDO_PROVISI_LAIN, L2.E3.SALDO_UTANG_ROYALTI, L2.E3.SALDO_ASET_KONTRAK, L2.E3.SALDO_LIAB_KONTRAK, L2.E3.PITA_STOK_UNIT, L2.E3.PITA_SALDO, L2.E3.CUKAI_JADI_SALDO, L2.E3.UTANG_CUKAI, L2.E3.UTANG_PAJAK_ROKOK, L2.E3.CAD_NRV, L2.E3.KEM_PASAR, L2.E3.KEM_MILIK, L2.E3.SALDO_KEMASAN, L2.E3.SALDO_JAMINAN.

---

## C. Populasi kolam (E4) dan proses pabrik (E3)

### C.1 Engine tambak (E4): penempatan, populasi, pertumbuhan, dan kapasitas kolam

**K-118 Penempatan kohort di kelas kolam.** Setiap kohort ditempatkan di satu kelas kolam, diisi sebagai **teks nama anggota kelas kolam** (ejaan persis). Di masukan ini setiap kohort berada di kelas kolam yang bernama sama tanpa kata "kohort", di ketiga bulan.
Input: L3.PRD08.KOLAM_KOHORT (mengisi L2.E4.KANDANG_H; jangan mengisi L2.E4.KANDANG_H).

**K-119 Tebar dan mutasi populasi.** Per kohort, dalam ekor:
1. Ekor masuk (benur atau bibit ditebar, bruto) = luas kolam ditebar bulan itu (m²) × kepadatan tebar rencana (ekor per m²). Luas diisi **hanya** di bulan tebar (bulan lain 0), sehingga ekor masuk hanya timbul di bulan itu (intensif Februari, tradisional Januari, ikan Maret). Pos rinci L3.PRD08.TEBAR.
2. Ekor masuk hidup = ekor masuk × (1 − persen benur mati atau ditolak saat tiba).
3. Ekor tersedia = populasi akhir bulan lalu + ekor masuk hidup.
4. Ekor mati = ekor masuk × persen ditolak saat tiba + ekor tersedia × persen mortalitas bulanan.
5. Ekor dibuang (dipanen dini karena penyakit) = ekor tersedia × persen dibuang.
6. Ekor hidup sebelum panen = ekor tersedia × (1 − persen mortalitas − persen dibuang).
7. Ekor dipanen = ekor hidup sebelum panen × porsi populasi dipanen bulan itu (1 = panen habis; kosong atau 0 = tidak ada panen).
8. Populasi akhir = populasi akhir bulan lalu + ekor masuk − ekor mati − ekor dibuang − ekor dipanen.

Persen ditolak saat tiba yang diisi untuk semua bulan hanya berpengaruh di bulan ada ekor masuk. Kohort yang dipanen habis tetap punya kepadatan isian; populasinya nol sampai tebar berikutnya.
Input: L3.PRD08.LUAS_KOLAM, L3.PRD08.KEPADATAN, L3.PRD08.BENUR_DITOLAK_PCT (mengisi L2.E4.MATI_TIBA_PCT), L3.PRD08.MORT_BULANAN (mengisi L2.E4.MORT_PCT), L3.PRD08.CULL_PANEN_DINI (mengisi L2.E4.CULL_PCT), L3.PRD08.PORSI_PANEN_KOLAM (mengisi L2.E4.PORSI_PANEN). Ekor masuk mengisi L2.E4.MASUK. Jangan mengisi L2.E4.MASUK, L2.E4.MATI_TIBA_PCT, L2.E4.MORT_PCT, L2.E4.CULL_PCT, dan L2.E4.PORSI_PANEN.
Saldo awal: L2.E4.POP per kohort.

**K-120 Ekor-hari.** Per kohort: ekor-hari terisi = [populasi akhir bulan lalu + (ekor masuk − ekor mati − ekor dibuang − ekor dipanen) × porsi bulan] × hari kalender. Porsi bulan berlaku untuk **seluruh mutasi bersih** bulan itu (masuk dan keluar bersama-sama); di masukan ini 0,5 untuk semua kohort dan bulan. Ekor masuk di sini bruto (termasuk yang ditolak saat tiba).
Input: L2.E4.PORSI_BULAN.

**K-121 Umur dan bobot.** Per kohort pada akhir bulan:
- **Bulan tanpa ekor masuk**: umur = umur akhir bulan lalu + hari kalender; bobot rata-rata per ekor = bobot akhir bulan lalu + pertambahan bobot harian × hari kalender. Ini berlaku juga untuk kohort yang populasinya nol (angkanya terus bertambah tetapi tidak dipakai karena populasi nol).
- **Bulan dengan ekor masuk**: umur = umur benur saat tebar + hari kalender × porsi bulan (K-120); bobot = berat benur saat tebar + pertambahan bobot harian × hari kalender × porsi bulan. Angka populasi lama (bila ada) tidak dirata-ratakan.

Berat benur saat tebar = isian dalam gram ÷ 1.000 (kg per ekor). Pertambahan bobot harian = isian gram per hari ÷ 1.000.
- Bobot hidup dipanen = ekor dipanen × bobot rata-rata **akhir bulan itu**.
- Bobot hidup populasi = populasi akhir × bobot akhir (hanya memo).

Input: L3.PRD08.UMUR_PL (mengisi L2.E4.UMUR_MASUK), L3.PRD08.ABW_BENUR_G (÷ 1.000 mengisi L2.E4.BOBOT_MASUK), L3.PRD08.ADG_G (÷ 1.000 mengisi L2.E4.ADG). Jangan mengisi L2.E4.UMUR_MASUK, L2.E4.BOBOT_MASUK, dan L2.E4.ADG.
Saldo awal: L2.E4.UMUR, L2.E4.BOBOT per kohort; L2.E4.KG_HIDUP, L2.E4.MASUK_KUM, L2.E4.KELUAR_KUM, L2.E4.HASIL_KG_KUM (hanya memo).

**K-122 Keluaran kohort.** Tidak ada produksi hasil berulang (K-117), jadi keluaran kohort dalam kg = bobot hidup dipanen (K-121). Angka ini basis pool laboratorium (K-129).

**K-122a Shift tambahan E4.** Engine E4 **tidak punya** blok shift tambahan; kekurangan jam teknisi kolam ditutup pekerja harian per jam (K-123a, K-52).

**K-123 Kapasitas dan utilisasi kolam.**
- Kapasitas ekor-hari kelas kolam = jumlah kolam × kapasitas ekor per kolam × (hari kalender − hari kolam kosong dan dikeringkan).
- Ekor-hari terisi kelas kolam = jumlah ekor-hari terisi semua kohort yang ditempatkan di kelas itu (K-118).
- Utilisasi rata-rata = jumlah ekor-hari terisi semua kelas ÷ jumlah kapasitas ekor-hari semua kelas (rasio dua jumlah; boleh di atas 1). Di masukan ini 0,557 / 0,670 / 0,751.

Input: L3.PRD08.JML_KOLAM (mengisi L2.E4.JML_KANDANG), L3.PRD08.KAP_EKOR_KOLAM (mengisi L2.E4.KAP_EKOR), L3.PRD08.KOSONG_KOLAM (mengisi L2.E4.HARI_KOSONG). Jangan mengisi ketiga baris L2 itu.

**K-123a Jam orang dan kekurangan jam.**
- Jam orang kohort = ekor-hari terisi kohort × jam orang per ekor-hari kohort itu.
- Jam orang dibutuhkan kelas kolam = jumlah jam orang kohort di kelas itu.
- Jam orang tersedia kelas kolam = jumlah kolam × teknisi per kolam × jam kerja per orang per hari × **hari kerja** (K-05).
- Jam kurang kelas kolam = jam dibutuhkan − jam tersedia, **minimal nol**, per kelas (kelebihan di satu kelas tidak menutup kelas lain). Di masukan ini jam kurang hanya di kolam ikan (Januari dan Maret).

Jumlah pekerja harian hanya dipakai cek kecukupan operator (memo).
Input: L3.PRD08.JAM_ORANG_KOLAM (mengisi L2.E4.JAM_ORANG_EKOR_HARI), L3.PRD08.ORANG_PER_KOLAM (mengisi L2.E4.ORANG_PER_KANDANG), L2.E4.JAM_ORANG_HARI, L2.E4.HC_HARIAN. Jangan mengisi L2.E4.JAM_ORANG_EKOR_HARI dan L2.E4.ORANG_PER_KANDANG.

### C.2 Engine pabrik (E3): tahap, rendemen, kapasitas, dan rencana produksi

Empat tahap berurutan dari hulu ke hilir: `cuci dan potong kepala atau kupas`, `sortir ukuran`, `pembekuan`, `glazing dan kemas`.

**K-20 Jam tersedia (shift dasar).** Per tahap = hari kerja (K-05) × shift per hari × jam efektif per shift × jumlah lini × (1 − persen henti dan ganti ukuran).
Kapasitas input per bulan (jam tersedia × kapasitas kg per jam per lini) hanya pembanding kapasitas (memo).
Input: L3.PRD08.LINI_TAHAP (mengisi L2.E3.LINI), L3.PRD08.SHIFT_TAHAP (mengisi L2.E3.SHIFT), L3.PRD08.JAM_SHIFT_TAHAP (mengisi L2.E3.JAM_SHIFT), L3.PRD08.HENTI_TAHAP (mengisi L2.E3.HENTI_PCT), L3.PRD08.KAP_JAM_TAHAP (mengisi L2.E3.KAP_JAM). Jangan mengisi kelima baris L2 itu.

**K-21 Alur massa dan rendemen.** Rendemen tahap = kg keluar bagus ÷ kg masuk tahap itu; kosong berarti 1 (di masukan ini semua diisi). Kg masuk tahap s = volume produksi (K-23) ÷ hasil kali rendemen semua tahap dari s sampai tahap terakhir (termasuk s). Kg keluar tahap = kg masuk × rendemen. Kg masuk tahap pertama disebut **input produksi** (bahan segar masuk lini).
Rendemen **tidak** dikurangi porsi produk ikutan; selisih 1 − rendemen − porsi ikutan adalah susut tak terpakai (memo).
Input: L3.PRD08.REND_TAHAP (mengisi L2.E3.REND_PCT; jangan mengisi L2.E3.REND_PCT).

**K-22 Jam mesin, jam orang, utilisasi.** Jam mesin per tahap = jumlah atas produk dari kg **masuk** tahap × jam mesin per kg masuk; jam orang sama dengan jam orang per kg masuk. Jam mesin dan jam orang **per produk** = jumlah atas keempat tahap. Tahap cuci tidak punya jam mesin (utilisasinya nol). Utilisasi tahap = jam mesin ÷ jam tersedia **shift dasar** (K-20); boleh di atas 1; jam tersedia nol berarti utilisasi nol. Utilisasi penentu = utilisasi tertinggi; di masukan ini tahap pembekuan di ketiga bulan (Februari di atas 1).
Input: L3.PRD08.JAM_MESIN_KG (mengisi L2.E3.JAM_MESIN_UNIT), L3.PRD08.JAM_ORANG_KG (mengisi L2.E3.JAM_ORANG_UNIT). Jangan mengisi kedua baris L2 itu.

**K-22a Shift tambahan.** Di masukan ini hanya tahap pembekuan yang punya shift cadangan (satu), dengan biaya Rp 30 juta per shift per bulan.
- Jam mesin per shift = hari kerja × jam per shift × jumlah lini × (1 − persen henti).
- Kekurangan jam = jam mesin dibutuhkan − jam tersedia shift dasar, minimal nol.
- Shift dibuka = yang lebih kecil antara shift cadangan dan (kekurangan jam ÷ jam mesin per shift, **dibulatkan ke atas** ke bilangan bulat). Shift cadangan kosong atau jam per shift nol berarti tidak ada shift dibuka.
- Biaya shift tambahan = shift dibuka × biaya per shift × indeks upah × (1 + skenario upah). Biaya ini melompat saat shift dibuka, bukan per kg.

Di masukan ini satu shift dibuka di pembekuan hanya di **Februari**. Biaya shift **tidak** termasuk upah harian dan borongan engine (K-33); ia baru ditambahkan pada upah harian kelompok LANGSUNG di lapis umum (K-52), ikut dasar utang gaji (K-56), tidak menambah dasar BPJS, dan ikut dialokasikan ke produk dan kohort bersama biaya SDM LANGSUNG (K-33, K-133). Shift tambahan **tidak** mengubah utilisasi dan faktor serap (K-31); ia hanya menambah jam tersedia untuk cek kapasitas dan kebutuhan operator (memo: operator per lini × lini × (shift dasar + shift dibuka)).
Input: L2.E3.SHIFT_CADANGAN, L2.E3.BIAYA_SHIFT_DASAR, L3.PRD08.ORANG_PER_LINI_TAHAP (mengisi L2.E3.ORANG_PER_LINI; jangan mengisi L2.E3.ORANG_PER_LINI; memo), L2.E3.HC_HARIAN (memo).

**K-23 Rencana barang jadi.** Per produk: target stok akhir = volume jual bulan berikut (semua kanal, K-03) × hari stok barang jadi ÷ hari kalender **bulan itu**; kg dihapus (susut cold storage) = stok barang jadi awal bulan × persen susut; volume produksi = volume jual + target stok akhir + kg dihapus − stok awal, minimal nol; stok akhir = stok awal + produksi − jual − dihapus.
Input: L3.PRD08.DIO_JADI_L3 (mengisi L2.E3.DIO_JADI), L3.PRD08.SUSUT_COLD (mengisi L2.E3.PENGHAPUSAN_PCT). Jangan mengisi L2.E3.DIO_JADI dan L2.E3.PENGHAPUSAN_PCT.
Saldo awal: L2.E3.STOK_JADI_UNIT.

**K-23a Produk ikutan terbentuk dan kreditnya.** Produk ikutan hanya terbentuk di tahap cuci dan potong kepala atau kupas: kg terbentuk = kg masuk tahap itu × porsi ikutan per kg masuk. Kepala dan kulit udang berasal dari ketiga produk udang; tulang dan kepala ikan dari fillet. Nilai realisasi neto (NRV) per kg = harga jual ikutan × (1 + skenario harga) × (1 − persen biaya olah dan jual). Produk ikutan masuk persediaannya pada NRV, dan jumlah yang sama **mengurangi** biaya produksi produk asalnya (kredit ikutan per produk = jumlah atas jenis dari kg terbentuk asal produk itu × NRV).
Input: L3.PRD08.KOEF_IKUTAN_TAHAP (mengisi L2.E3.KOEF_IKUTAN; jangan mengisi L2.E3.KOEF_IKUTAN).

**K-23b Persediaan dan penjualan produk ikutan.** Per jenis: target stok akhir = kg terbentuk bulan berikut (K-03) × hari stok ikutan ÷ hari kalender bulan itu; kg terjual = max(0; stok awal + terbentuk − target); stok akhir = stok awal + terbentuk − terjual. Nilai rata-rata per kg = (saldo Rp awal + nilai masuk) ÷ (stok awal + terbentuk), nol bila pembagi nol. Beban pokok ikutan = kg terjual × nilai rata-rata (masuk beban pokok, K-37). Pendapatannya (K-15) memakai harga jual penuh.
Input: L3.PRD08.DIO_IKUTAN_L3 (mengisi L2.E3.DIO_IKUTAN; jangan mengisi L2.E3.DIO_IKUTAN).
Saldo awal: L2.E3.STOK_IKUTAN_UNIT, L2.E3.SALDO_IKUTAN.

---

## D. Bahan tambak (E4) dan bahan pabrik (E3)

### D.1 Engine tambak (E4)

**K-124 Pemakaian per ekor-hari dan per ekor masuk.** Per kohort:
- pakan pelet per ekor-hari (kg) = rasio konversi pakan rencana × pertambahan bobot harian dalam kg (gram ÷ 1.000);
- obat dan kimia tambak per ekor-hari = isian langsung (kg);
- kapur dan probiotik persiapan per ekor masuk (kg) = bahan persiapan per m² ÷ kepadatan tebar; bila kepadatan nol, nol.

Input: L3.PRD08.FCR_RENCANA, L3.PRD08.OBAT_EKOR_HARI (keduanya mengisi L2.E4.KONS_EKOR_HARI), L3.PRD08.PERSIAPAN_M2 (mengisi L2.E4.DOSIS_MASUK). Jangan mengisi L2.E4.KONS_EKOR_HARI dan L2.E4.DOSIS_MASUK.

**K-125 Pemakaian bahan tambak.** Per kohort dan bahan: pemakaian standar = ekor-hari terisi (K-120) × pemakaian per ekor-hari + ekor masuk **bruto** (K-119 butir 1) × pemakaian per ekor masuk; pemakaian rencana = standar × (1 + persen selisih pemakaian bahan itu; di masukan ini 3% untuk pakan). Pemakaian per bahan = jumlah atas kohort. Penanda pakan hanya membentuk rasio konversi pakan memo.
Input: L2.E4.SELISIH_PAKAI, L2.E4.TANDA_PAKAN.

**K-126 Harga, pembelian, dan stok bahan tambak.** Per bahan:
- harga = harga beli rupiah × (1 + skenario bahan), tanpa PPN, tidak diindeks;
- target stok akhir = pemakaian **bulan berikut** (K-03) × hari stok bahan ÷ hari kalender bulan itu;
- unit dibeli = pemakaian + target stok akhir − stok awal, minimal nol;
- stok akhir = stok awal + dibeli − dipakai; nilai pembelian = unit dibeli × harga.

Input: L3.PRD08.HARGA_PAKAN, L3.PRD08.HARGA_KAPUR, L3.PRD08.HARGA_OBAT (mengisi L2.E4.HARGA_LOKAL), L3.PRD08.DIO_BAHAN_TAMBAK (mengisi L2.E4.DIO_BAHAN). Jangan mengisi L2.E4.HARGA_LOKAL dan L2.E4.DIO_BAHAN.
Saldo awal: L2.E4.STOK_UNIT.

**K-127 Persediaan bahan tambak: rata-rata tertimbang bulanan.** Harga rata-rata = (saldo Rp awal + pembelian Rp) ÷ (stok awal + unit dibeli), nol bila pembagi nol. Nilai dipakai = pemakaian × harga rata-rata; saldo akhir = awal + pembelian − dipakai. Biaya bahan per kohort = pemakaian rencana kohort × harga rata-rata.
Saldo awal: L2.E4.SALDO_BAHAN.

**K-128 Pembelian benur dan bibit.** Per kohort = ekor masuk bruto × harga per ekor. Tidak diindeks dan tidak terkena skenario. Nilainya langsung menambah aset biologis (K-135), tidak lewat persediaan, dan bersama pembelian bahan menjadi "pembelian" E4 untuk PPN masukan dan utang usaha (K-81, K-91).
Input: L3.PRD08.HARGA_BENUR (mengisi L2.E4.HARGA_MASUK; jangan mengisi L2.E4.HARGA_MASUK).

### D.2 Engine pabrik (E3)

Bahan `m`: `udang segar tambak sendiri`, `udang segar pemasok`, `ikan segar tambak sendiri`, `ikan segar pemasok` (kg), `karton dan kemasan` (karton), `air dan es glazing` (kg).

**K-24 Pemakaian bahan pabrik.** Per produk dan bahan, dua jalur dijumlahkan, lalu × (1 + persen selisih pemakaian bahan itu; karton 1%, es 2%, bahan segar kosong):
- bahan segar: input produksi (K-21) × porsi bahan per kg masuk tahap pertama. Produk udang memakai bahan udang dan fillet memakai bahan ikan; porsi berubah per bulan (bagian tambak sendiri besar di Januari untuk udang, di Januari dan Februari untuk ikan);
- karton: volume produksi × karton per kg berat bersih;
- es glazing: volume produksi × es per kg berat bersih, dengan es per kg = persen glazing ÷ (1 − persen glazing); nol bila (1 − persen glazing) nol. Persen glazing adalah persen terhadap berat kotor.

Pemakaian per bahan = jumlah atas produk.
Input: L3.PRD08.PORSI_BAHAN_MASUK (mengisi L2.E3.RESEP_MASUK), L3.PRD08.KARTON_PER_KG, L3.PRD08.GLAZING_PCT (keduanya mengisi L2.E3.RESEP_KELUAR), L2.E3.SELISIH_PAKAI. Jangan mengisi L2.E3.RESEP_MASUK dan L2.E3.RESEP_KELUAR.

**K-25 Harga bahan pabrik.** Harga per satuan tanpa PPN, tidak diindeks:
- udang dan ikan segar pemasok: harga per kg ÷ (1 − persen reject pemasok) × (1 + skenario bahan); kg pemakaian dan pembelian adalah kg bersih sesudah reject;
- udang dan ikan segar tambak sendiri: harga = **biaya rata-rata per kg** produk hasil panen padanannya di E4 bulan itu (K-136b; udang panen segar untuk udang, ikan panen segar untuk ikan). Rumus lapis khusus membentuknya dari harga transfer (K-111) dengan menetralkan skenario harga dan skenario bahan, dikali (1 − persen reject bahan itu, kosong); engine lalu membagi lagi dengan (1 − persen reject), jadi hasilnya tetap biaya rata-rata per kg E4. Pos rinci lapis khusus pembentuknya tidak perlu dihitung terpisah;
- karton dan es: harga per satuan × (1 + skenario bahan).

Bila (1 − persen reject) nol, harga nol.
Input: L3.PRD08.HARGA_PEMASOK_UDANG, L3.PRD08.HARGA_PEMASOK_IKAN, L3.PRD08.HARGA_KARTON, L3.PRD08.HARGA_ES (mengisi L2.E3.HARGA_LOKAL bahan masing-masing; harga bahan sendiri juga mengisi L2.E3.HARGA_LOKAL lewat rumus lapis khusus), L3.PRD08.REJECT_PEMASOK_PCT (mengisi L2.E3.REFAKSI_PCT). Jangan mengisi L2.E3.HARGA_LOKAL dan L2.E3.REFAKSI_PCT.

**K-26 Pembelian bahan pabrik.** Target stok akhir = pemakaian bahan bulan berikut (K-03) × hari stok bahan ÷ hari kalender bulan itu; pembelian (satuan) = pemakaian + target − stok awal, minimal nol; pembelian (Rp) = satuan × harga (K-25). Bahan tambak sendiri berhari stok 0 dan bersaldo awal nol, sehingga dibeli tepat sebesar pemakaian bulan itu.
Input: L3.PRD08.DIO_BAHAN_PABRIK (mengisi L2.E3.DIO_BAHAN; jangan mengisi L2.E3.DIO_BAHAN).
Saldo awal: L2.E3.STOK_UNIT.

**K-27 Biaya bahan pabrik: rata-rata tertimbang bulanan.** Harga rata-rata = (saldo Rp awal + pembelian Rp) ÷ (stok awal + pembelian satuan), nol bila pembagi nol. Pemakaian Rp = pemakaian × harga rata-rata; saldo akhir = awal + pembelian − pemakaian. Biaya bahan per produk = pemakaian produk itu × harga rata-rata.
Saldo awal: L2.E3.SALDO_BAHAN.

**K-28 Energi proses.** Dibebankan langsung ke produk sebagai biaya variabel, tidak lewat pool: jumlah atas tahap dan jenis energi dari kg **masuk** tahap × energi per kg masuk × harga energi, × indeks inflasi × (1 + skenario energi). Di masukan ini listrik jaringan di keempat tahap dan bahan bakar genset di pembekuan.
Input: L3.PRD08.ENERGI_KG (mengisi L2.E3.ENERGI_UNIT), L3.PRD08.HARGA_ENERGI_L3 (mengisi L2.E3.HARGA_ENERGI). Jangan mengisi kedua baris L2 itu.

---

## E. Pool biaya, beban pokok, dan aliran antar-engine

### E.1 Engine tambak (E4): upah langsung, overhead tambak, aset biologis, persediaan hasil, beban pokok

**K-129 Pool overhead tambak.** Sembilan pool, **berurutan** menurut nama anggota `g` E4 (bagian P). "Tujuan PABRIK" dan kelompok STAF_PABRIK di lapis umum mencakup tambak dan pabrik; E4 memikul porsi biaya bersama E4 (K-241).

| No | Pool | Isi | Basis alokasi ke kohort |
|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM TIDAK_LANGSUNG (K-58) × porsi E4 | jam orang kohort (K-123a) |
| 2 | staf tambak | Biaya SDM STAF_PABRIK × porsi E4 | jam orang kohort |
| 3 | penyusutan tambak | (Penyusutan aset tetap + aset hak guna bertujuan PABRIK) × porsi E4 | luas kolam ditebar kohort bulan itu |
| 4 | listrik dan aerasi | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | ekor-hari terisi kohort (K-120) |
| 5 | pemeliharaan kolam | Dasar × indeks inflasi | luas kolam ditebar kohort bulan itu |
| 6 | sanitasi dan biosekuriti | Bagian dasar: dasar × indeks inflasi | ekor-hari terisi kohort |
| 7 | rumah tangga tambak | Dasar × indeks inflasi | jam orang kohort |
| 8 | laboratorium kualitas air | Dasar × indeks inflasi | keluaran kohort dalam kg (K-122) |
| 9 | asuransi tambak | Dasar × indeks inflasi | ekor-hari terisi kohort |

- Dasar pool 4 tidak diisi langsung: dasar = jumlah aerator × daya per aerator (kW) × jam aerator per bulan × tarif listrik tambak per kWh (rumus lapis khusus, pada harga Desember 2026).
- Basis luas pool 3 dan pool 5 adalah **luas kolam ditebar** (K-119 butir 1), yang di masukan ini hanya terisi untuk satu kohort per bulan. Karena itu seluruh bagian alokasi pool 3 dan 5 jatuh ke kohort yang menebar bulan itu (Januari tradisional, Februari intensif, Maret ikan), walaupun kohort lain juga memakai kolam.
- Pool 4 sampai 9 adalah **pool tunai E4**; jumlahnya (bagian dasar + bagian mengikuti kegiatan, K-129a) menjadi overhead tunai E4 (K-66, K-81, K-92).

Input: L3.PRD08.UNIT_AERATOR, L3.PRD08.DAYA_AERATOR, L3.PRD08.JAM_AERATOR, L3.PRD08.TARIF_LISTRIK_TAMBAK (dasar pool 4; hasilnya mengisi L2.E4.POOL_LISTRIK_DASAR; jangan mengisi L2.E4.POOL_LISTRIK_DASAR), L2.E4.POOL_PEML_KDG_DASAR, L2.E4.POOL_SANITASI_DASAR, L2.E4.POOL_RT_FARM_DASAR, L2.E4.POOL_LAB_KESEHATAN_DASAR, L2.E4.POOL_ASURANSI_TERNAK_DASAR. Luas kohort mengisi L2.E4.LUAS_H (K-119; jangan mengisi L2.E4.LUAS_H).

**K-129a Bagian pool E4 yang mengikuti kegiatan.** Pool 4 dan pool 6 punya tarif per ekor-hari pada harga Desember 2026. Bagian mengikuti kegiatan = tarif × jumlah ekor-hari terisi **semua kohort** × indeks inflasi; untuk pool 4 juga × (1 + skenario energi).
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan; jumlah inilah yang dibayar dan masuk overhead tunai E4.
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-130), faktor serap (K-131), dan alokasi pool (K-132).
- Bagian mengikuti kegiatan dibebankan **langsung** ke kohort menurut porsi ekor-hari kohort terhadap jumlah ekor-hari semua kohort, tanpa faktor serap (nol bila jumlah ekor-hari nol).

Input: L2.E4.POOL_LISTRIK_TARIF, L2.E4.POOL_SANITASI_TARIF.

**K-130 Pemisahan variabel dan tetap E4.** Bagian variabel pool = nilai pool (pool 4 dan 6: bagian dasar saja) × porsi variabel pool itu; sisanya tetap. Di masukan ini porsi variabel diisi untuk SDM tidak langsung, listrik dan aerasi, serta sanitasi dan biosekuriti.
Input: L2.E4.POOL_VAR_PCT.

**K-131 Faktor serap dan beban kapasitas menganggur E4.** Faktor serap = min(1; utilisasi rata-rata kolam (K-123) ÷ utilisasi kolam normal). Bagian tetap diserap = bagian tetap × faktor serap; bagian tetap tidak terserap menjadi **beban kapasitas menganggur E4** di beban pokok bulan itu, tidak masuk aset biologis atau persediaan. Di masukan ini faktor serap di bawah 1 hanya di Januari. Utilisasi normal wajib tidak nol (tidak dijaga).
Input: L2.E4.KAP_NORMAL.

**K-132 Urutan alokasi overhead E4.**
1. Kumpulkan sembilan pool (K-129; pool 4 dan 6 bagian dasar saja).
2. Pecah tiap pool (K-130), hitung faktor serap (K-131).
3. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke kohort menurut porsi basis kohort terhadap jumlah basis semua kohort. Bila jumlah basis suatu pool nol, (variabel + tetap terserap) pool itu masuk beban kapasitas menganggur E4 (tidak terjadi di masukan ini).
4. Tambahkan bagian mengikuti kegiatan per kohort (K-129a). Hasilnya **overhead per kohort**.

**K-133 Upah langsung per kohort.** Biaya SDM LANGSUNG seluruhnya (K-58, termasuk upah harian kedua engine dan biaya shift E3, K-52) × porsi biaya bersama E4 dialokasikan ke kohort menurut porsi jam orang kohort (K-123a) terhadap jumlah jam orang semua kohort. Tanpa faktor serap. Jumlah jam orang semua kohort wajib tidak nol (tidak dijaga).

**K-134 Biaya kohort bulan itu dan kapitalisasi.** Biaya kohort = bahan tambak (K-127) + upah langsung (K-133) + overhead (K-132). Pembelian benur (K-128) **tidak** termasuk. Biaya dikapitalisasi ke aset biologis = biaya kohort × porsi dikapitalisasi (diisi 1 untuk semua kohort, jadi seluruhnya dikapitalisasi); sisanya (nol) menjadi biaya hasil berulang.
Input: L3.PRD08.PORSI_KAPITAL_KOLAM (mengisi L2.E4.PORSI_KAPITAL; jangan mengisi L2.E4.PORSI_KAPITAL).

**K-135 Aset biologis menurut biaya akumulasi.** Per kohort, berurutan:
1. Biaya tersedia = saldo aset biologis bulan lalu + pembelian benur (K-128) + biaya dikapitalisasi (K-134).
2. Biaya per ekor = biaya tersedia ÷ (populasi akhir bulan lalu + ekor masuk **bruto**); nol bila pembagi nol.
3. Beban kematian = (ekor mati + ekor dibuang, K-119) × biaya per ekor; langsung ke beban pokok (K-137).
4. Biaya dipanen = ekor dipanen × biaya per ekor.
5. Amortisasi = nol (K-117).
6. Saldo akhir = biaya tersedia − beban kematian − biaya dipanen − amortisasi.

Kohort yang dipanen habis bersaldo nol sesudah panen (seluruh biaya tersedia habis ke kematian dan panen). Nilai wajar tidak dipakai, jadi aset biologis tercatat = biaya akumulasi.
Saldo awal: L2.E4.BIO_BIAYA per kohort.

**K-136 Varians biaya kohort.** Nol pada bulan BP.
Input: L2.E4.COGM_KARTU, L2.E4.COGM_GL (kosong).

**K-136a Hasil panen masuk persediaan.** Per kohort dan produk: kg masuk = bobot hidup dipanen (K-121) × bauran produk panen × (1 − persen susut pengolahan produk itu); biaya masuk = biaya dipanen (K-135 butir 4) × bauran produk panen. Susut pengolahan (1% untuk udang, diisi di engine) mengurangi kg, **bukan** biaya. Kohort udang ke `udang panen segar`, kohort ikan ke `ikan panen segar` (bauran 1).
Input: L3.PRD08.BAURAN_PANEN_PRODUK (mengisi L2.E4.BAURAN_PANEN; jangan mengisi L2.E4.BAURAN_PANEN), L2.E4.SUSUT_PROSES.

**K-136b Persediaan hasil panen: stok, volume jual, rata-rata tertimbang bulanan.** Per produk, dalam kg:
- target stok akhir = kg masuk **bulan itu** (K-136a) × hari stok hasil segar ÷ hari kalender (bukan bulan berikut);
- susut persediaan (kg) = stok awal × persen susut stok;
- volume jual = stok awal + kg masuk − target − susut, minimal nol;
- stok akhir = stok awal + kg masuk − jual − susut;
- biaya rata-rata per kg = (saldo Rp awal + biaya masuk bulan itu) ÷ (stok awal + kg masuk), nol bila pembagi nol. Angka ini juga harga transfer ke pabrik (K-111) dan harga bahan sendiri E3 (K-25);
- beban pokok produk = volume jual (kedua kanal) × biaya rata-rata; beban susut = susut kg × biaya rata-rata;
- saldo akhir Rp = awal + biaya masuk − beban pokok − beban susut.

Bulan tanpa panen (udang di Februari, ikan di Maret) tetap menjual dari stok awal dengan biaya rata-rata stok awal.
Input: L3.PRD08.DIO_HASIL_SEGAR (mengisi L2.E4.DIO_STOK), L3.PRD08.SUSUT_HASIL_SEGAR (mengisi L2.E4.SUSUT_PCT). Jangan mengisi L2.E4.DIO_STOK dan L2.E4.SUSUT_PCT.
Saldo awal: L2.E4.STOK_KG, L2.E4.SALDO_HASIL.

**K-137 Beban pokok E4.** Jumlah beban pokok kedua produk (K-136b, **termasuk** yang diserahkan ke pabrik sendiri) + beban kapasitas menganggur E4 (K-131, K-132) + beban kematian semua kohort (K-135) + beban susut persediaan hasil (K-136b) + varians (nol). Bahan, upah, overhead, dan benur tidak muncul sendiri; pengaruhnya lewat aset biologis dan persediaan hasil. Beban pokok di laporan dibentuk di K-242.

### E.2 Engine pabrik (E3): upah langsung, overhead pabrik, beban pokok

**K-29 Pool overhead pabrik.** Sepuluh pool, **berurutan** menurut nama anggota `g` E3 (bagian P):

| No | Pool | Isi | Basis alokasi ke produk |
|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM TIDAK_LANGSUNG × porsi E3 | jam orang per produk |
| 2 | staf pabrik | Biaya SDM STAF_PABRIK × porsi E3 | jam orang per produk |
| 3 | penyusutan pabrik | (Penyusutan aset tetap + aset hak guna bertujuan PABRIK) × porsi E3 | jam mesin per produk |
| 4 | listrik pabrik | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | jam mesin per produk |
| 5 | air dan utilitas | Bagian dasar: dasar × indeks inflasi | jam mesin per produk |
| 6 | pemeliharaan mesin | Bagian dasar: dasar × indeks inflasi | jam mesin per produk |
| 7 | pemeliharaan bangunan | Dasar × indeks inflasi | luas per produk |
| 8 | rumah tangga pabrik | Dasar × indeks inflasi | jam orang per produk |
| 9 | mutu dan sanitasi | Dasar × indeks inflasi | volume produksi per produk (kg, K-23) |
| 10 | asuransi pabrik | Dasar × indeks inflasi | jam mesin per produk |

Jam orang dan jam mesin per produk = jumlah atas semua tahap (K-22). Pool 4 sampai 10 adalah **pool tunai E3**; jumlahnya (bagian dasar + bagian mengikuti kegiatan) ditambah energi proses (K-28) menjadi overhead tunai E3 (K-66, K-81, K-92).
Input: L2.E3.POOL_LISTRIK_DASAR, L2.E3.POOL_AIR_DASAR, L2.E3.POOL_PEML_MESIN_DASAR, L2.E3.POOL_PEML_BANG_DASAR, L2.E3.POOL_RT_PABRIK_DASAR, L2.E3.POOL_MUTU_DASAR, L2.E3.POOL_ASURANSI_PABRIK_DASAR, L2.E3.LUAS_PRODUK.

**K-29a Bagian pool E3 yang mengikuti kegiatan.** Pool 4, 5, dan 6 punya tarif per jam mesin pada harga Desember 2026. Bagian mengikuti kegiatan = tarif × jumlah jam mesin semua produk (K-22) × indeks inflasi, dan untuk listrik juga × (1 + skenario energi). Aturan bagian dasar dan pembebanan langsung sama dengan K-129a, dengan basis jam mesin per produk.
Input: L2.E3.POOL_LISTRIK_TARIF, L2.E3.POOL_AIR_TARIF, L2.E3.POOL_PEML_MESIN_TARIF.

**K-30 Pemisahan variabel dan tetap E3.** Bagian variabel = nilai pool (pool 4–6: bagian dasar saja) × porsi variabel; sisanya tetap. Di masukan ini porsi variabel diisi untuk SDM tidak langsung, listrik pabrik, air dan utilitas, pemeliharaan mesin, serta mutu dan sanitasi.
Input: L2.E3.POOL_VAR_PCT.

**K-31 Faktor serap dan beban kapasitas menganggur E3.** Faktor serap = min(1; utilisasi penentu E3 (K-22, shift dasar) ÷ utilisasi kapasitas normal E3). Bagian tetap tidak terserap menjadi **beban kapasitas menganggur E3** di beban pokok bulan itu. Faktor serap E3 terpisah dari faktor serap E4. Di masukan ini faktor serap di bawah 1 hanya di Januari. Utilisasi normal wajib tidak nol (tidak dijaga).
Input: L2.E3.KAP_NORMAL.

**K-32 Urutan alokasi overhead E3.** Sama dengan K-132, dengan sepuluh pool, objek biaya produk, dan basis menurut tabel K-29; bagian mengikuti kegiatan per produk dari K-29a. Hasilnya **overhead per produk**. Energi proses dan upah langsung tidak masuk pool.

**K-33 Upah langsung E3.** Biaya SDM LANGSUNG seluruhnya (K-58, termasuk upah harian kedua engine dan biaya shift, K-52) × porsi biaya bersama E3 dialokasikan ke produk menurut porsi jam orang produk (semua tahap) terhadap jumlah jam orang semua produk. Tanpa faktor serap. Jumlah jam orang semua produk wajib tidak nol (tidak dijaga).
**Upah harian dan borongan engine E3** (pos rinci L2.E3.UPAH_VARIABEL) = (jam orang di tahap berbasis JAM × tarif jam harian + kg **keluar** tahap berbasis BORONG × tarif borongan tahap itu) × indeks upah × (1 + skenario upah). Basis tahap: cuci dan potong kepala atau kupas BORONG (Rp 800 per kg keluar), sortir ukuran JAM, pembekuan BULANAN, glazing dan kemas BORONG (Rp 150 per kg keluar = volume produksi). Pos ini **tidak** memuat biaya shift tambahan (K-22a).
Input: L3.PRD08.BASIS_UPAH_TAHAP (mengisi L2.E3.BASIS_UPAH), L3.PRD08.TARIF_BORONG_TAHAP (mengisi L2.E3.TARIF_BORONG), L1.9.TARIF_JAM_HARIAN. Jangan mengisi L2.E3.BASIS_UPAH dan L2.E3.TARIF_BORONG.

**K-34 Biaya produksi dan barang dalam proses.** Biaya produksi produk = bahan (K-27) + upah langsung (K-33) + energi (K-28) + overhead per produk (K-32) − kredit produk ikutan (K-23a). Saldo barang dalam proses akhir = biaya produksi bulan itu × hari barang dalam proses ÷ hari kalender (tidak dilacak dalam kg). Biaya selesai = biaya produksi + saldo barang dalam proses bulan lalu − saldo akhir − varians (nol).
Input: L3.PRD08.HARI_BDP (mengisi L2.E3.HARI_WIP; jangan mengisi L2.E3.HARI_WIP).
Saldo awal: L2.E3.SALDO_WIP.

**K-35 Barang jadi: rata-rata tertimbang bulanan.** Biaya per kg = (saldo barang jadi Rp awal + biaya selesai) ÷ (stok awal + volume produksi), nol bila pembagi nol. Beban pokok produk = volume jual semua kanal × biaya per kg. Susut cold storage = kg dihapus × biaya per kg ("beban pokok – afkir dan kedaluwarsa"). Saldo akhir = awal + biaya selesai − beban pokok − susut.
Saldo awal: L2.E3.SALDO_JADI.

**K-36 Varians produksi E3.** Nol pada bulan BP (dibagi ke produk menurut biaya produksi; pembagi wajib tidak nol, tidak dijaga).
Input: L2.E3.COGM_GL, L2.E3.COGM_KARTU, L2.E3.PAKAI_GL, L2.E3.SUSUT_UKUR (kosong pada bulan BP).

**K-37 Beban pokok E3.** Beban pokok semua produk + beban kapasitas menganggur E3 + susut cold storage + beban pokok produk ikutan (K-23b) + varians (nol) + pos blok tidak dipakai (nol, K-17). Bahan dari tambak sendiri sudah masuk biaya produk pada harga transfer; eliminasinya di K-242.

**K-38 Ringkasan biaya per kg memo lapis khusus.** Bahan segar per kg, upah per kg, energi per kg, kemasan dan glazing per kg, kredit ikutan per kg, biaya per kg, harga bersih dan margin per kg, rendemen kumulatif, hari stok, dan bauran ukuran adalah pembagian ulang angka K-21 sampai K-35 (memo, bagian O).

### E.3 Aliran antar-engine dan lingkup

**K-240 Lingkup kanal.** Lapis umum memakai keempat kanal dengan urutan `pembeli ekspor`, `distributor dalam negeri`, `pabrik pengolahan sendiri`, `pasar segar dan pengepul`. Kanal-kanal ini menjadi dasar piutang, cadangan kerugian, hari piutang, porsi kena PPN, komisi, pengiriman, listing, dan uang muka pelanggan lapis umum.
- E3 hanya mengisi `pembeli ekspor` dan `distributor dalam negeri`; E4 hanya `pabrik pengolahan sendiri` dan `pasar segar dan pengepul`. Tiap engine hanya mendaftar kanal miliknya.
- Angka per kanal yang dibaca lapis umum (pendapatan neto, dasar piutang, dasar PPN, kg terjual untuk pengiriman) = angka engine pemilik kanal itu.
- Di masukan ini kanal `pabrik pengolahan sendiri` tidak punya ongkos kirim, komisi, hari piutang, porsi kena PPN, atau persen cadangan (kosong), dan saldo piutang awalnya nol.

**K-241 Biaya bersama lapis umum.** Biaya berikut dibagi ke kedua engine dengan porsi biaya bersama E4 dan E3 (masukan: 0,25 dan 0,75; jumlahnya harus 1):
- biaya SDM kelompok LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK (K-58);
- penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64), **seluruhnya**, tanpa melihat apakah aset itu ada di tambak atau di pabrik.

Bagian E4: LANGSUNG ke upah langsung per kohort (K-133); TIDAK_LANGSUNG, STAF_PABRIK, dan penyusutan PABRIK ke pool 1, 2, dan 3 E4 (K-129). Bagian E3: LANGSUNG ke upah langsung per produk (K-33); ketiga lainnya ke pool 1, 2, dan 3 E3 (K-29). Biaya SDM LANGSUNG memuat upah harian kedua engine dan biaya shift E3, jadi 25% biaya shift pembekuan ikut dipikul tambak. Bila jumlah porsi bukan 1, sebagian biaya hilang dari laba rugi atau terhitung dua kali (cek biaya bersama, memo).
Input: L3.PRD08.PORSI_BERSAMA_E4 (mengisi L2.E4.PORSI_BERSAMA), L3.PRD08.PORSI_BERSAMA_E3 (mengisi L2.E3.PORSI_BERSAMA). Jangan mengisi kedua baris L2 itu.

**K-242 Penjualan internal dan eliminasi.** Hasil panen yang diserahkan ke pabrik sendiri:
- Penjualan internal = pendapatan neto kanal `pabrik pengolahan sendiri` E4 × porsi internal (1) = kg diserahkan × biaya rata-rata per kg E4 (K-111, K-136b). Porsi internal kanal E3 kosong.
- Di sisi E3, penyerahan itu adalah pembelian bahan tambak sendiri (K-26) pada harga yang sama (K-25).
- **Kuantitas kedua sisi dihitung terpisah**: kg yang dijual E4 ke pabrik berasal dari volume jual E4 × porsi kanal (K-110), sedangkan kg yang dibeli E3 berasal dari kebutuhan bahan pabrik (K-24, K-26). Di masukan ini porsi kanal sudah diisi sehingga keduanya sama setiap bulan (cek transfer kg dan Rp, memo, nol). Bila berbeda, eliminasi tetap memakai angka sisi E4, sedangkan pembelian E3 memakai sisi E3.

Eliminasi di lapis umum (sekali):
- Pendapatan bersih = jumlah pendapatan neto semua kanal kedua engine + pendapatan sampingan kedua engine (produk ikutan E3, ekor dibuang E4) − penjualan internal.
- Beban pokok = beban pokok E3 (K-37) + beban pokok E4 (K-137) − penjualan internal.
- Pembelian bersih untuk PPN masukan dan utang usaha = pembelian bahan E3 (termasuk bahan tambak sendiri) + pembelian bahan E4 + pembelian benur − penjualan internal. Karena pembelian bahan tambak sendiri sama dengan penjualan internal, pembelian bersih = pembelian dari pemasok luar.
- Dasar piutang dan dasar PPN keluaran kanal internal sudah nol di E4 (K-113).
- Komisi (K-41) memakai pendapatan neto kanal **sebelum** eliminasi.

**K-243 Penjumlahan ekspor kedua engine ke lapis umum.** Setiap angka yang dibaca lapis umum dari engine adalah jumlah angka E3 dan E4:

| Angka di lapis umum | E3 | E4 |
|---|---|---|
| Pendapatan neto per kanal | K-14 (+ progres, nol) | K-113 (termasuk kanal internal) |
| Pendapatan sampingan tunai | penjualan produk ikutan (K-15) | penjualan ekor dibuang (K-114) |
| Penjualan internal (K-242) | nol | kanal `pabrik pengolahan sendiri` |
| Beban pokok | K-37 | K-137 |
| Beban penjualan engine (K-44) | beban olah dan jual produk ikutan + beban khusus (nol) | beban khusus (nol) |
| Overhead tunai (K-66, K-81, K-92) | pool 4–10 termasuk bagian mengikuti kegiatan + energi proses | pool 4–9 termasuk bagian mengikuti kegiatan |
| Pembelian (K-81, K-91) | pembelian bahan Rp (semua bahan) | pembelian bahan Rp + pembelian benur |
| Persediaan (K-94) | bahan + barang dalam proses + barang jadi + ikutan (+ pita, − cadangan; nol) | bahan tambak + hasil panen segar |
| Aset operasi lain (K-95) | aset kontrak (nol) | aset biologis (biaya akumulasi + penyesuaian nilai wajar, nol) |
| Liabilitas operasi lain (K-96) | provisi, liabilitas kontrak, utang royalti, cukai, jaminan kemasan (nol) | utang plasma (nol) |
| Pendapatan (beban) lain-lain engine (K-100) | jaminan kemasan hangus (nol) | keuntungan nilai wajar (nol) |
| Upah harian kelompok LANGSUNG (K-52) | upah harian dan borongan engine + biaya shift | upah jam kurang (+ borongan per ekor-hari, nol) |
| Biaya bersama yang dipikul (memo cek) | porsi E3 × biaya bersama | porsi E4 × biaya bersama |
| Kebutuhan operator dan pekerja harian (memo) | operator per tahap termasuk shift dibuka; pekerja harian | teknisi per kelas kolam; pekerja harian |

Pos ekspor lain (aset tetap, belanja, penyusutan, dan beban keuangan engine; investasi; PPh final; koreksi fiskal; kas dibatasi; bunga dikapitalisasi; pelepasan aset engine; bagian beban penjualan tanpa PPN; dasar PPN masukan tanpa utang) nol di kedua engine.

---

## F. Beban penjualan

**K-40† Pengiriman.** Kg terjual per kanal × ongkos kirim per kg kanal itu. Kg terjual: kanal E3 = volume jual produk beku sesudah skenario volume, sebelum retur (K-10); kanal E4 = volume jual hasil panen (K-110), termasuk kanal pabrik sendiri (ongkos kirimnya kosong). Penjualan produk ikutan dan ekor dibuang tidak punya kanal dan tidak menimbulkan ongkos kirim. Tidak diindeks. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.KIRIM_UNIT.

**K-41† Komisi.** Pendapatan neto kanal sebelum eliminasi internal (K-14, K-113, K-242) × persen komisi kanal itu (di masukan ini hanya kanal ekspor). Komisi ini dibayar tunai di bulan yang sama, tanpa PPN masukan dan tanpa utang.
Input: L1.8.KOMISI_PCT.

**K-42 Promosi.** Dasar promosi × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.PROMOSI_DASAR.

**K-43 Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Pengiriman (K-40) + komisi (K-41) + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL + beban kerugian piutang (K-90) + beban penjualan engine (K-243): beban olah dan jual produk ikutan E3 (K-15) dan beban penjualan khusus E3 dan E4 (kosong). Beban penjualan engine kena PPN masukan dan masuk utang lain-lain. Tidak ada biaya retur.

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

**K-50† Kelompok dan jumlah orang.** Lima kelompok:
- LANGSUNG: teknisi kolam dan operator pabrik bulanan, dipikul kedua engine (K-241);
- TIDAK_LANGSUNG: supervisor dan administrasi operasi, dipikul kedua engine;
- STAF_PABRIK: staf teknis tambak dan pabrik, dipikul kedua engine;
- JUAL;
- UMUM.

Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di PRD-08). Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52. Kebutuhan operator dan pekerja harian engine hanya dipakai cek jumlah orang (memo).
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Upah harian kelompok LANGSUNG di lapis umum = jumlah tiga bagian:
1. Upah harian dan borongan engine E3 (K-33) = (jam orang di tahap berbasis JAM × tarif jam harian + kg **keluar** tahap berbasis BORONG × tarif borongan tahap itu) × indeks upah × (1 + skenario upah). Tahap berbasis BULANAN (pembekuan) tidak menimbulkan upah harian.
2. Upah jam kurang E4 = jumlah jam kurang semua kelas kolam (K-123a) × tarif jam harian × indeks upah × (1 + skenario upah) (+ ekor-hari kelas kolam × upah borongan per ekor-hari, kosong).
3. Biaya shift tambahan E3 semua tahap (K-22a).

Upah ini masuk biaya SDM LANGSUNG, lalu dibagi ke kedua engine (K-241).
Input: L1.9.TARIF_JAM_HARIAN; basis dan tarif borongan tahap: K-33.

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok. Pada bulan pembayaran THR (nomor bulan kalender 1–12), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54 Bonus.** Sama dengan THR, memakai faktor bonus dan bulan bonus.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55† BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas. Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur. Iuran bagian karyawan dan potongan PPh 21 tidak dimodelkan terpisah. Iuran atas upah harian, borongan, dan biaya shift tambahan tidak dihitung (lingkup model).
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian kelompok itu (K-52, termasuk biaya shift; hanya LANGSUNG) bulan itu) × hari gaji belum dibayar ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum (tidak dialokasi ke pabrik) dan bersifat nonkas. Pembayaran pesangon mengurangi liabilitas dan kas. Pengukuran kembali (positif = liabilitas naik) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian (K-52, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tiga kelompok pertama dibagi ke kedua engine menurut porsi biaya bersama (K-241). Tujuannya:
- LANGSUNG: bagian E3 ke upah langsung per produk (K-33); bagian E4 ke upah langsung per kohort (K-133);
- TIDAK_LANGSUNG: ke pool 1 E3 dan pool 1 E4;
- STAF_PABRIK: ke pool 2 E3 dan pool 2 E4;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60 Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil dari register aset (saldo per 31 Des 2026). Nilai ini sama dengan saldo pembuka neraca untuk aset itu.
Input: L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61 Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis. Aset dalam penyelesaian tidak disusutkan. Penyusutan per tujuan:
- PABRIK (lini pembekuan dan cold storage, kolam dan saluran tambak, kincir dan pompa tambak baru): **jumlahnya** dibagi ke pool 3 E3 dan pool 3 E4 menurut porsi biaya bersama (K-241), tanpa melihat letak aset; bagian E3 lalu ke biaya produk atau beban kapasitas menganggur, bagian E4 ke aset biologis atau beban kapasitas menganggur;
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

Nilai kini dihitung ulang setiap bulan dari pembayaran sewa yang diisi bulan itu; karena itu pembayaran sewa diisi sama setiap bulan sejak bulan mulai, dan penyusutan hak guna bulan itu = nilai kini tersebut ÷ masa sewa (mulai bulan mulai sewa). Penyusutan hak guna bertujuan PABRIK ikut dibagi ke kedua engine (K-241). Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka biaya dibayar di muka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ masa manfaat yang diisi, atau ÷ sisa masa saldo awal bila sisa masa itu diisi (di sini kosong). Cicilan berhenti saat saldo pembuka habis.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead tunai engine) bulan itu × hari akrual ÷ hari kalender.

**Overhead tunai engine** terdiri atas:
- E3: pool 4 sampai 10, bagian dasar dan bagian mengikuti kegiatan (K-29, K-29a), ditambah energi proses (K-28);
- E4: pool 4 sampai 9, bagian dasar dan bagian mengikuti kegiatan (K-129, K-129a).

Yang **tidak** masuk dasar akrual: pembelian bahan dan benur, beban olah dan jual produk ikutan, dan biaya shift. Akrual tanpa PPN. Lihat juga K-92: hari akrual dan hari utang lain-lain adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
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

**K-80† PPN keluaran.** Terutang pada bulan penjualan. Dasar per kanal = pendapatan neto kanal (K-14, K-113) × (1 − porsi penjualan internal kanal itu); kanal pabrik sendiri berdasar nol. PPN keluaran = (jumlah atas kanal dari (dasar × porsi kena PPN kanal itu) + pendapatan sampingan kedua engine: penjualan produk ikutan E3 dan penjualan ekor dibuang E4, **seluruhnya** kena PPN) × tarif PPN. Di masukan ini porsi kena PPN kanal ekspor dan pasar segar nol, kanal distributor 1, kanal pabrik sendiri kosong. Hasil pelepasan aset tidak dikenai PPN keluaran.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar terdiri atas:
- pembelian engine bersih: pembelian bahan E3 (K-26, termasuk bahan tambak sendiri) + pembelian bahan tambak E4 (K-126) + pembelian benur E4 (K-128) − penjualan internal (K-242). Karena pembelian bahan tambak sendiri sama dengan penjualan internal, angka ini = pembelian dari pemasok luar;
- dasar pembelian non-bahan;
- belanja modal register aset (K-61);
- dasar PPN masukan engine tanpa utang (nol).

Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead tunai engine (K-66) + pengiriman (K-40) + promosi + listing + beban penjualan engine (K-44). PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan. Satu porsi berlaku untuk semua jenis pembelian.

Tidak masuk dasar PPN masukan: gaji, upah, biaya shift, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, penyusutan, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96).

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Jadi beban bulanan bisa negatif bila laba kumulatif turun. Koreksi fiskal positif menambah penghasilan kena pajak. Rugi fiskal awal adalah angka tetap untuk setahun.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86 PPh final.** Tidak ada penghasilan final di PRD-08 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = dasar tagihan kanal bulan itu × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Dasar tagihan = pendapatan neto kanal (K-14, K-113) × (1 − porsi penjualan internal), jadi kanal pabrik sendiri tidak berpiutang. Piutang termasuk PPN; penjualan produk ikutan dan ekor dibuang tidak menimbulkan piutang. Cadangan kerugian kanal = saldo piutang kanal × persen cadangan. Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (disajikan di beban penjualan). Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91† Utang usaha bahan.** Saldo = pembelian engine bersih (K-81: pembelian bahan E3 + pembelian bahan tambak E4 + pembelian benur E4 − penjualan internal) bulan itu × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92 Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.

**K-93 Uang muka.** Uang muka pelanggan (per kanal) dan uang muka pemasok diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Uang muka pelanggan tidak dikenai PPN dalam model.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Persediaan = saldo bahan pabrik (K-27) + barang dalam proses (K-34) + barang jadi (K-35) + produk ikutan (K-23b) + pita dan cukai melekat (nol) − cadangan penurunan nilai (nol) + saldo bahan tambak (K-127) + saldo hasil panen segar (K-136b). Aset biologis **bukan** bagian persediaan (K-95).

**K-95† Aset modal kerja.** (Piutang dana talangan tidak dipakai di PRD-08; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Aset modal kerja = piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol). **Aset operasi lain engine** = aset biologis semua kohort E4 (biaya akumulasi K-135 + penyesuaian nilai wajar, nol) + aset kontrak E3 (nol). **PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96).

**K-96† Liabilitas modal kerja.** Utang usaha bahan (K-91) + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi umum + liabilitas operasi lain engine (utang plasma E4 dan liabilitas E3 menurut K-243; semuanya nol di masukan ini). Saldo PPN atau PPh yang lebih bayar masuk sebagai angka negatif dan mengurangi pos ini.

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-242: pendapatan neto kedua engine + pendapatan sampingan kedua engine − penjualan internal)
- − Beban pokok penjualan (K-242: beban pokok E3 + beban pokok E4 − penjualan internal)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset register (K-63) + input lain-lain − beban provisi umum + pendapatan (beban) lain-lain engine (keuntungan nilai wajar E4 dan jaminan hangus E3; nol, K-243)
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman + bunga sewa + beban keuangan engine (nol) − pendapatan bunga − laba selisih kurs
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap register + penyusutan aset hak guna + deplesi dan amortisasi aset engine (nol), yaitu **seluruh** penyusutan yang terjadi bulan itu, termasuk bagian yang masih melekat di aset biologis, barang dalam proses, persediaan, dan yang dibebankan lewat beban kapasitas menganggur. Beban kematian dan amortisasi aset biologis bukan penyusutan. EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95, termasuk aset biologis) + nilai buku aset tetap register + aset dalam penyelesaian + aset hak guna + saldo pajak tangguhan neto (**bertanda**, K-85; saldo negatif mengurangi jumlah aset) + aset tetap, investasi, dan kas dibatasi engine (nol) + kas dibatasi lain dan nilai wajar derivatif (nol, K-68).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset
  - − kenaikan aset modal kerja (K-95, termasuk persediaan pabrik dan tambak, aset biologis, piutang neto, dan biaya dibayar di muka)
  - \+ kenaikan liabilitas modal kerja (K-96)
  - \+ penyesuaian pengukuran kembali imbalan kerja (pos nonkas yang ikut mengubah liabilitas imbalan kerja)
  - − laba selisih kurs nonkas
  - − perubahan nilai wajar derivatif di laba rugi + kas derivatif

  Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal), pembayaran biaya dibayar di muka, dan pembelian benur berada di operasi.
- **Investasi** = hasil pelepasan aset tetap register − belanja modal register (tanpa PPN) − belanja aset engine (nol).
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

## O. Pos rincian, akun TB laba rugi, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.PRD08.TEBAR | Ekor masuk bruto per kohort (K-119 butir 1) = luas kolam ditebar × kepadatan; **tidak** dikurangi benur ditolak saat tiba. |
| L2.E4.EKOR_HARI | Ekor-hari terisi per kohort (K-120), dengan mutasi bersih dikali porsi bulan; **tidak** dikali porsi produktif dan **tidak** memakai populasi akhir penuh. |
| L2.E4.PANEN_KG | Bobot hidup dipanen per kohort (K-121) = ekor dipanen × bobot akhir bulan; **tidak** dikurangi susut pengolahan (K-136a) dan tidak termasuk ekor dibuang. |
| L2.E4.UTIL_RATA | Utilisasi rata-rata kolam (K-123) = jumlah ekor-hari terisi ÷ jumlah kapasitas ekor-hari; **tidak** rata-rata utilisasi per kelas dan tidak dibatasi 1. |
| L2.E4.JAM_KURANG | Jam orang kurang per kelas kolam (K-123a), minimal nol per kelas; **tidak** dikurangi kelebihan jam kelas lain. |
| L2.E4.UPAH_VARIABEL | Upah harian E4 (K-52 butir 2) = jumlah jam kurang × tarif jam harian × indeks upah × (1 + skenario upah); **tidak** termasuk upah harian dan borongan E3 maupun biaya shift. |
| L2.E4.BELI_RP | Nilai pembelian bahan tambak (K-126) = unit dibeli × harga; **tidak** termasuk pembelian benur (K-128). |
| L2.E4.OVH_H | Overhead per kohort (K-132): alokasi sembilan pool (variabel + tetap terserap) + bagian mengikuti kegiatan; **tidak** termasuk beban kapasitas menganggur dan upah langsung. |
| L2.E4.UPAH_H | Upah langsung per kohort (K-133) = biaya SDM LANGSUNG × porsi E4 × porsi jam orang kohort; **tidak** termasuk bagian E3. |
| L2.E4.FAKTOR_SERAP | Faktor serap overhead tetap E4 (K-131), paling besar 1; **tidak** sama dengan faktor serap E3. |
| L2.E4.IDLE | Beban kapasitas menganggur E4 (K-131, K-132); **tidak** termasuk beban kapasitas menganggur E3. |
| L2.E4.BELI_MASUK | Pembelian benur atau bibit per kohort (K-128) = ekor masuk bruto × harga per ekor; **tidak** lewat persediaan bahan. |
| L2.E4.KEMATIAN_RP | Beban kematian per kohort (K-135 butir 3) = (ekor mati + ekor dibuang) × biaya per ekor; **tidak** dikurangi hasil jual ekor dibuang (K-114). |
| L2.E4.BIO_BIAYA | Saldo aset biologis per kohort akhir bulan menurut biaya akumulasi (K-135 butir 6); **tidak** termasuk persediaan hasil panen. |
| L2.E4.PROD_KG_P | Kg hasil panen masuk persediaan per produk (K-136a), sesudah susut pengolahan; **tidak** termasuk stok awal. |
| L2.E4.JUAL_P | Volume jual per produk E4 (K-136b), kedua kanal termasuk yang diserahkan ke pabrik; **tidak** termasuk susut persediaan. |
| L2.E4.HPP_KG | Biaya rata-rata per kg hasil panen (K-136b) = (saldo awal + biaya masuk) ÷ (stok awal + kg masuk); **tidak** termasuk beban kematian, susut persediaan, dan beban kapasitas menganggur. |
| L2.E4.SALDO_HASIL | Saldo persediaan hasil panen segar akhir per produk (K-136b); **tidak** termasuk aset biologis dan bahan segar di pabrik. |
| L2.E4.PDPT_NETO | Pendapatan neto E4 per produk dan kanal (K-113), termasuk kanal `pabrik pengolahan sendiri`; **tidak** dikurangi eliminasi. |
| L2.E4.PDPT_AFKIR | Penjualan ekor dibuang per kohort (K-114); **tidak** masuk kanal dan tidak termasuk hasil panen. |
| L3.PRD08.HARGA_TRANSFER_UDANG | Harga transfer udang ke pabrik per kg (K-111) = biaya rata-rata per kg udang panen segar ÷ (1 + skenario harga); **tidak** sama dengan harga pasar segar. |
| L3.PRD08.HARGA_TRANSFER_IKAN | Harga transfer ikan ke pabrik per kg (K-111), dengan cara yang sama untuk ikan panen segar; **tidak** sama dengan harga pasar segar. |
| L2.E4.IF_PDPT_INTERNAL | Penjualan internal E4 (K-242) = pendapatan neto kanal `pabrik pengolahan sendiri`; **tidak** termasuk penjualan ke pasar segar. |
| L2.E4.IF_HPP | Beban pokok E4 yang dikirim ke lapis umum (K-137), sebelum eliminasi; termasuk kematian, susut persediaan, dan beban kapasitas menganggur E4; **tidak** termasuk biaya E3. |
| L2.E3.PDPT_NETO | Pendapatan neto E3 per produk dan kanal (K-14): kotor − potongan − klaim − retur; **tidak** termasuk penjualan produk ikutan. |
| L2.E3.INPUT_UNIT | Input produksi per produk (K-21) = kg masuk tahap cuci dan potong kepala atau kupas; **tidak** sama dengan pembelian bahan segar (yang memuat perubahan stok). |
| L2.E3.UTIL_PENENTU | Utilisasi tertinggi di antara empat tahap (K-22) dari jam tersedia shift dasar; **tidak** memakai jam shift tambahan. |
| L2.E3.FAKTOR_SERAP | Faktor serap overhead tetap E3 (K-31), paling besar 1; **tidak** terkait faktor serap E4. |
| L2.E3.IDLE | Beban kapasitas menganggur E3 (K-31, K-32); **tidak** termasuk beban kapasitas menganggur E4. |
| L2.E3.UPAH_VARIABEL | Upah harian dan borongan engine E3 (K-33): jam orang tahap JAM × tarif jam + kg keluar tahap BORONG × tarif borongan, × indeks upah × (1 + skenario upah); **tidak** termasuk biaya shift tambahan (K-22a) dan upah jam kurang E4. |
| L2.E3.BIAYA_SHIFT | Biaya shift tambahan per tahap (K-22a) = shift dibuka × biaya per shift × indeks upah × (1 + skenario upah); **tidak** termasuk upah harian dan borongan engine. |
| L2.E3.BELI_UNIT | Satuan bahan pabrik dibeli (K-26), termasuk kg tambak sendiri; **tidak** sama dengan pemakaian bila ada perubahan stok. |
| L2.E3.BELI_RP | Nilai pembelian bahan pabrik (K-26), termasuk bahan tambak sendiri pada harga transfer; **tidak** dikurangi eliminasi. |
| L2.E3.ENERGI | Energi proses per produk (K-28), diindeks inflasi; **tidak** termasuk pool listrik pabrik dan bagian mengikuti kegiatannya. |
| L2.E3.KREDIT_IKUTAN | Kredit produk ikutan per produk (K-23a) = kg ikutan terbentuk asal produk × NRV per kg; **tidak** memakai harga jual penuh. |
| L2.E3.OVH_PRODUK | Overhead per produk E3 (K-32): alokasi sepuluh pool + bagian mengikuti kegiatan; **tidak** termasuk energi proses, upah langsung, dan beban kapasitas menganggur. |
| L2.E3.UPAH_PRODUK | Upah langsung per produk E3 (K-33) = biaya SDM LANGSUNG × porsi E3 × porsi jam orang produk, termasuk upah harian dan biaya shift di dalam biaya SDM LANGSUNG; **tidak** termasuk bagian E4. |
| L2.E3.BIAYA_PROD | Biaya produksi per produk (K-34) = bahan + upah langsung + energi + overhead − kredit ikutan; **tidak** termasuk perubahan barang dalam proses. |
| L2.E3.HPP_UNIT | Biaya rata-rata per kg barang jadi (K-35), sesudah perubahan barang dalam proses; **tidak** termasuk beban kapasitas menganggur dan susut cold storage. |
| L2.E3.IF_HPP | Beban pokok E3 yang dikirim ke lapis umum (K-37), termasuk susut cold storage, beban pokok ikutan, dan beban kapasitas menganggur E3; **tidak** dikurangi eliminasi. |

### O.2 Isi akun TB laba rugi

Saldo TB akun laba rugi = jumlah arus Januari sampai bulan itu (horizon dalam satu tahun buku). Tanda mengikuti `KONTRAK.md`: debit positif, kredit negatif. TB **tidak** memuat eliminasi penjualan internal: akun penjualan dan beban pokok berisi angka kedua engine sebelum eliminasi (K-242).

| Akun | Engine atau lapis | Isi (arus bulanan yang dijumlah) |
|---|---|---|
| PENJUALAN | E3 + E4 | pendapatan kotor E3 (K-10) + pendapatan kotor E4 kedua kanal, **termasuk** kanal pabrik sendiri (K-111) |
| POTONGAN | E3 + E4 | potongan mutu E3 (K-11) + potongan E4 di kanal pasar (K-112) |
| KLAIM, RETUR | E3 (+ E4, nol) | K-12, K-13 |
| PDPT_SAMPINGAN | E3 + E4 | penjualan produk ikutan (K-15) + penjualan ekor dibuang (K-114) |
| JUAL_KHUSUS | E3 | beban olah dan jual produk ikutan (K-15); beban khusus kanal nol |
| HPP | E3 + E4 | beban pokok per produk E3 (K-35) + beban pokok hasil panen E4 (K-136b), termasuk yang diserahkan ke pabrik |
| IDLE | E3 + E4 | beban kapasitas menganggur E3 (K-31) + E4 (K-131) |
| AFKIR | E3 | susut cold storage barang jadi (K-35) |
| HPP_IKUTAN | E3 | beban pokok produk ikutan (K-23b) |
| BEBAN_DEPLESI | E4 | beban kematian kohort (K-135) |
| SUSUT_PERS | E4 | beban susut persediaan hasil panen (K-136b) |
| BIAYA_DISERAP | E3 + E4 | pengurang beban, saldo kredit (negatif): biaya konversi pabrik pembekuan (K-33, K-28, K-32) + biaya konversi tambak (K-133, K-132); komponen dan yang tidak termasuk di bawah tabel |
| ENERGI | E3 | energi proses (K-28), menurut sifat |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | E3 | pool 4, 5, 6 E3: bagian dasar + bagian mengikuti kegiatan |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | E3 | pool 7 sampai 10 E3 |
| OVH_T_LISTRIK, OVH_T_SANITASI | E4 | pool 4 dan 6 E4: bagian dasar + bagian mengikuti kegiatan |
| OVH_T_PEML_KDG, OVH_T_RT_FARM, OVH_T_LAB_KESEHATAN, OVH_T_ASURANSI_TERNAK | E4 | pool 5, 7, 8, 9 E4 |
| VARIANS, UNTUNG_NW | E3, E4 | nol |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | lapis umum | kelima kelompok, sebelum dibagi ke engine (K-51 sampai K-55) |
| UPAH_HARIAN | lapis umum, dari kedua engine | upah harian dan borongan E3 + biaya shift E3 + upah jam kurang E4 (K-52) |
| KIRIM, KOMISI, PROMOSI, LISTING, CKPN_BEBAN | lapis umum | K-40 sampai K-43, K-90 |
| IMBALAN, AMORT_PREPAID, JASA_MANAJEMEN | lapis umum | K-57, K-65, K-45 |
| GA_SEWA_KANTOR sampai GA_LAIN_UMUM | lapis umum | 14 pos beban umum tunai (K-45); di masukan ini hanya sewa kantor, ATK, dan jasa profesional yang diisi |
| PENY, PENY_ROU | lapis umum | penyusutan register dan aset hak guna, semua tujuan (K-62, K-64) |
| BUNGA_BANK, BUNGA_SEWA, PDPT_BUNGA | lapis umum | K-70, K-71, K-64, K-100 |
| LABA_JUAL_ASET, LAIN_LAIN, PROVISI_BEBAN | lapis umum | K-63, K-100, K-67 |
| PAJAK_KINI, PAJAK_TANGGUHAN | lapis umum | K-83, K-85 |
| PPH_FINAL, SELISIH_KURS, DERIVATIF_LR, akun K3_ dan K18_ laba rugi, BEBAN_NRV | lapis umum dan E3 | nol di masukan ini |

**Akun BIAYA_DISERAP.** Biaya konversi yang bulan itu dibebankan ke produk pabrik pembekuan dan ke kohort tambak, dicatat **kredit (negatif)**, kumulatif sejak Januari. Nilai per bulan adalah jumlah dua sumber:
1. Pabrik pembekuan (E3): jumlah semua produk dari upah langsung (K-33) + energi proses (K-28) + overhead per produk (K-32). Ini biaya produksi K-34 tanpa bahan dan **sebelum** dikurangi kredit produk ikutan (K-23a).
2. Tambak (E4): jumlah semua kohort kolam dari upah langsung (K-133) + overhead per kohort (K-132). Ini biaya kohort K-134 tanpa bahan, seluruhnya, baik yang dikapitalisasi ke aset biologis maupun yang langsung menjadi biaya hasil.

Tidak termasuk: bahan tambak (K-127) dan bahan pabrik (K-27), pembelian benur dan bibit (K-128), dan beban kapasitas menganggur kedua engine. Udang dan ikan yang dikirim ke pabrik pembekuan sendiri adalah bahan bagi pabrik pembekuan; upah tambak di dalamnya tidak dihitung lagi sebagai biaya konversi pabrik pembekuan. Nilainya mengikuti **produksi dan pekerjaan** bulan itu, bukan penjualan. Biaya ini kembali ke laba rugi lewat HPP, HPP_IKUTAN, AFKIR, SUSUT_PERS, dan BEBAN_DEPLESI saat barang terjual, susut, atau populasi mati; yang belum kembali masih berada di aset biologis kolam dan persediaan.

**Hubungan kontrol TB.** Jumlah semua akun neraca = nol. Jumlah semua akun laba rugi = minus laba bersih kumulatif (K-100) + saldo IDLE. IDLE adalah satu-satunya akun reklasifikasi yang masih tanpa lawan di paket ini: overhead yang tidak terserap sudah tercatat di akun gaji, penyusutan, dan overhead, tidak ikut dikurangkan lewat BIAYA_DISERAP, lalu dicatat sekali lagi di IDLE. Penjualan internal tidak menimbulkan selisih, karena penjualan dan beban pokoknya sama-sama bruto di TB (K-242).

Akun K3_HAK_BAHAN (uang muka hak ambil-atau-bayar bahan, neraca) dan K3_BEBAN_HAK_BAHAN (beban ambil-atau-bayar bahan, laba rugi) ada di daftar akun tetapi nol, karena paket ini tidak punya kontrak ambil-atau-bayar.
Input (kosong di masukan ini): L2.E3.BAYAR_HAK_BAHAN, L2.E3.PAKAI_HAK_BAHAN, L2.E3.HANGUS_HAK_BAHAN.
Saldo awal (nol): L2.E3.SALDO_HAK_BAHAN.

### O.3 Pos memo yang tidak memengaruhi laporan

Pos berikut adalah memo, rasio, cek, atau penjumlah ulang. Pos ini tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo di E4:** kapasitas ekor-hari dan utilisasi per kelas kolam; kebutuhan teknisi; ekor masuk dan keluar kumulatif dan deplesi kumulatif; bobot hidup masuk dan pertambahan bobot; hasil kumulatif; pakan dipakai dan rasio konversi pakan; pemisahan aset biologis belum menghasilkan dan menghasilkan; nilai tercatat bagian bernilai wajar; porsi ekor dipanen; harga bersih per kg; bagian variabel beban pokok dan overhead variabel per kohort; cek kapasitas, mutasi bahan, mutasi persediaan hasil, alokasi habis, bauran menutup biaya.

**Memo di E3:** kapasitas input per bulan (dengan dan tanpa shift), jam orang tersedia dan efektif, kebutuhan operator per tahap (termasuk shift dibuka), tahap penentu; kg keluar, susut tak terpakai, dan ikutan per tahap; harga neto, margin per kg dan persen; bagian variabel beban pokok (membagi dengan volume produksi, tidak dijaga), upah variabel dan overhead variabel per produk; selisih tarif borongan per produk (nol); cek kapasitas, jam orang, rendemen, neraca massa, kredit ikutan, mutasi bahan, barang jadi, ikutan, pita, cukai, cadangan, kemasan, alokasi habis.

**Memo di lapis khusus:** biaya benur per ekor tebar dan biaya benur total; rasio konversi pakan bulan berjalan; tingkat kelangsungan hidup; biomassa hidup dan biaya per kg biomassa; proyeksi bobot panen; beban mortalitas per kg panen; aset biologis kolam (penjumlah ulang); kerugian aset biologis dan susut (menjumlahkan beban kematian E4, susut persediaan E4, dan susut cold storage E3; suku E3 tercatat nol di mesin, lihat catatan penulis); ukuran panen (ekor per kg); biaya per kg panen; cek transfer kg udang, kg ikan, dan Rp (nol); bahan segar diterima dan persediaan bahan segar; bahan segar, upah, energi, kemasan dan glazing, dan kredit ikutan per kg produk; rendemen kumulatif; bauran ukuran terjual; beban bahan baku, upah langsung, overhead dan kemasan; persediaan barang dalam proses dan barang jadi; pendapatan produk ikutan; biaya, harga bersih, dan margin per kg; hari stok; modal kerja persediaan per produk; cek massa lot; cek porsi biaya bersama (nol). Harga bahan sendiri udang dan ikan (K-25) juga rumus lapis khusus yang nilainya sama dengan biaya rata-rata per kg E4.

Pos memo rasio yang pembaginya nol pada suatu bulan bernilai nol (dijaga): biaya benur per ekor di bulan tanpa tebar, biaya per kg biomassa untuk kohort tanpa populasi, beban mortalitas per kg dan biaya per kg panen di bulan tanpa panen, rasio konversi pakan bila pertambahan bobot nol.

**Pembanding aktual** kosong pada bulan BP, dan cek yang merujuknya tidak dinilai: pemakaian bahan menurut buku besar (E3, E4), biaya produksi menurut buku besar dan kartu biaya (E3), biaya kohort menurut kartu dan buku besar (E4), aset biologis menurut buku besar, rasio konversi pakan aktual, susut terukur per tahap, bahan segar diterima menurut timbangan.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L2.E4.PAKAI_GL, L2.E4.BIO_GL, L2.E4.FCR_AKTUAL, L3.PRD08.KG_TERIMA_TIMBANG.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`). Lingkup `E3` dan `E4` mengisi dimensi engine itu; isinya menggantikan daftar di catatan baris DIMENSI lapis khusus.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kanal `c` | L1 | `pembeli ekspor`, `distributor dalam negeri`, `pabrik pengolahan sendiri`, `pasar segar dan pengepul` (urutan ini) | kanal lapis umum (K-240) |
| kohort `h` | E4 | `kohort kolam udang intensif` (panen habis Januari, tebar ulang Februari), `kohort kolam udang tradisional` (tebar Januari, panen 15% Maret), `kohort kolam ikan` (panen 40% Januari, panen habis Februari, tebar ulang Maret) | K-118 sampai K-121 |
| kelas kolam `s` | E4 | `kolam udang intensif`, `kolam udang tradisional`, `kolam ikan`; nama ini juga nilai teks penempatan kohort (K-118) | K-123 |
| bahan `m` | E4 | `pakan pelet`, `kapur dan probiotik persiapan`, `obat dan kimia tambak` (kg) | K-124 sampai K-127 |
| produk `p` | E4 | `udang panen segar`, `ikan panen segar` (kg) | K-136a; nama dirujuk rumus lapis khusus harga transfer dan cek transfer |
| kanal `c` | E4 | `pabrik pengolahan sendiri`, `pasar segar dan pengepul` | K-110; nama kanal internal dirujuk rumus lapis khusus |
| pool `g` | E4 | `SDM tidak langsung`, `staf tambak`, `penyusutan tambak`, `listrik dan aerasi`, `pemeliharaan kolam`, `sanitasi dan biosekuriti`, `rumah tangga tambak`, `laboratorium kualitas air`, `asuransi tambak` | sembilan pool K-129, **berurutan** |
| produk `p` | E3 | `udang beku headless ukuran besar`, `udang beku headless ukuran kecil`, `udang beku kupas`, `fillet ikan beku` | K-10 |
| kanal `c` | E3 | `pembeli ekspor`, `distributor dalam negeri` | K-10 |
| tahap `s` | E3 | `cuci dan potong kepala atau kupas`, `sortir ukuran`, `pembekuan`, `glazing dan kemas` (**berurutan**); atribut basis upah `BORONG`, `JAM`, `BULANAN`, `BORONG` | K-20 sampai K-22a, K-33 |
| bahan `m` | E3 | `udang segar tambak sendiri`, `udang segar pemasok`, `ikan segar tambak sendiri`, `ikan segar pemasok`, `karton dan kemasan`, `air dan es glazing` | K-24 sampai K-27; nama bahan tambak sendiri dirujuk rumus lapis khusus |
| ikutan `b` | E3 | `kepala dan kulit udang`, `tulang dan kepala ikan` | K-15, K-23a, K-23b |
| energi `j` | E3 | `listrik jaringan`, `bahan bakar genset` | K-28 |
| pool `g` | E3 | `SDM tidak langsung`, `staf pabrik`, `penyusutan pabrik`, `listrik pabrik`, `air dan utilitas`, `pemeliharaan mesin`, `pemeliharaan bangunan`, `rumah tangga pabrik`, `mutu dan sanitasi`, `asuransi pabrik` | sepuluh pool K-29, **berurutan** |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | `lini pembekuan dan cold storage`, `kolam dan saluran tambak`, `kincir dan pompa tambak baru` (atribut `L1.11.TUJUAN=PABRIK`; yang terakhir dibangun Januari–Februari, siap pakai Februari), `truk berpendingin` (`JUAL`, dilepas Maret), `peralatan kantor` (`UMUM`) | K-60 sampai K-63 |
| sewa `l` | L1 | `cold storage sewaan`, atribut `L1.12.TUJUAN_SEWA=PABRIK`, mulai Februari | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E4.KOHORT, L2.E4.KANDANG, L2.E4.BAHAN, L2.E4.PRODUK, L2.E4.KANAL, L2.E4.POOL, L2.E3.STASIUN, L2.E3.IKUTAN, L2.E3.PRODUK, L2.E3.KANAL, L2.E3.POOL, L2.E3.BAHAN, L2.E3.JENIS_ENERGI, L2.E3.KEMASAN (diisi lewat `anggota.csv` lingkup engine; kemasan beredar tanpa anggota); L3.PRD08.KOHORT, L3.PRD08.KOLAM, L3.PRD08.BAHAN_T, L3.PRD08.PRODUK_T, L3.PRD08.KANAL_T, L3.PRD08.TAHAP, L3.PRD08.IKUTAN, L3.PRD08.PRODUK_P, L3.PRD08.KANAL_P, L3.PRD08.BAHAN_P, L3.PRD08.ENERGI (daftar anggota lapis khusus; isinya sama dengan tabel di atas).

Hal yang berlaku untuk tabel di atas:
- Basis upah tahap ditulis dua kali dengan nilai sama: sebagai atribut anggota `s` E3 dan sebagai isian `L3.PRD08.BASIS_UPAH_TAHAP`. Nilai teks persis `JAM`, `BORONG`, atau `BULANAN`.
- Dimensi `s`, `m`, `p`, `c`, dan `g` dipakai kedua engine dengan anggota berbeda; isian engine diisi menurut nama anggota di lingkup engine masing-masing.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol): harga rata-rata bahan (K-27, K-127), biaya per ekor (K-135), biaya rata-rata per kg hasil panen dan barang jadi (K-136b, K-35), nilai rata-rata ikutan (K-23b), harga bahan bila (1 − reject) nol (K-25), harga transfer bila (1 + skenario harga) nol (K-111), dosis persiapan bila kepadatan nol (K-124), es per kg bila (1 − glazing) nol (K-24), utilisasi tahap dan utilisasi rata-rata kolam bila kapasitas nol, shift dibuka bila jam per shift nol, alokasi pool bila jumlah basis nol (masuk beban kapasitas menganggur, K-32, K-132), bagian mengikuti kegiatan bila jumlah basis nol. Pada masukan ini tidak satu pun pembagi laporan itu bernilai nol:
- setiap kohort punya populasi awal atau ekor masuk di setiap bulan (tradisional menebar Januari, intensif Februari, ikan Maret), jadi biaya per ekor selalu terhitung;
- setiap produk E4 punya stok awal atau kg masuk (udang Februari dan ikan Maret hanya dari stok);
- basis luas pool 3 dan 5 E4 hanya terisi untuk satu kohort per bulan, tetapi jumlahnya tidak nol; basis keluaran kg pool 8 E4 tidak nol di setiap bulan;
- bahan tambak sendiri bersaldo awal nol tetapi dibeli setiap bulan;
- tahap cuci tidak punya jam mesin (utilisasi nol, bukan galat).

Pos memo rasio dengan pembagi nol pada bulan tertentu bernilai nol (O.3).

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan). Pada masukan ini semuanya tidak nol, dan perhitungan tangan memakainya apa adanya:
- hasil kali rendemen tahap hilir E3 (K-21);
- utilisasi kapasitas normal E3 dan E4 (K-31, K-131);
- jumlah jam orang semua produk E3 (K-33) dan semua kohort E4 (K-133);
- jumlah biaya produksi semua produk E3 dan jumlah biaya kohort semua kohort E4 (pembagi varians per objek; varians nol di bulan BP, K-36, K-136);
- volume produksi tiap produk E3 (memo bagian variabel beban pokok);
- hari kalender (dari `periode.csv`).
