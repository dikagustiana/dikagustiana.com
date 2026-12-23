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
