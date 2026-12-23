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
