## B. Penjualan dan pendapatan (engine E3)

**K-10 Pengakuan pendapatan.** Pendapatan diakui pada bulan semen, bata ringan, atau mortar dikirim ke pelanggan. Tidak ada pendapatan diterima di muka, konsinyasi, atau kontrak menurut progres. Volume jual per produk × kanal (ton untuk kedua semen dan mortar, m³ untuk bata ringan) = input volume × (1 + skenario volume). Pendapatan kotor = volume jual × harga daftar × (1 + skenario harga). Harga daftar per produk × kanal diisi langsung di engine (Rp per ton atau per m³, tanpa PPN, tidak diindeks, sama ketiga bulan). Pasangan produk × kanal yang volumenya kosong tidak menghasilkan pendapatan (di masukan ini semen kantong hanya dijual di toko bangunan dan distributor serta proyek dan kontraktor; semen curah di proyek dan kontraktor serta pabrik beton; bata ringan dan mortar di toko bangunan dan distributor serta proyek dan kontraktor).
Input: L2.E3.VOL_JUAL, L2.E3.HARGA.

**K-11 Potongan dagang.** Persen dari pendapatan kotor, per produk × kanal, dipotong di faktur. Mengurangi pendapatan dan dasar PPN. Di masukan ini setiap kanal punya potongan (sama untuk keempat produk).
Input: L2.E3.DISKON_PCT.

**K-12 Klaim pelanggan.** Persen dari pendapatan kotor (bukan dari pendapatan sesudah potongan). Mengurangi pendapatan dan dasar PPN pada bulan penjualan. Di masukan ini hanya kanal proyek dan kontraktor yang punya klaim.
Input: L2.E3.KLAIM_PCT.

**K-13 Retur.** Retur = persen retur × (pendapatan kotor − potongan dagang), diakui pada bulan penjualan, mengurangi pendapatan dan dasar PPN. Di masukan ini hanya kanal toko bangunan dan distributor yang punya retur. Barang retur dianggap rusak dan **tidak** kembali ke persediaan; beban pokok tetap dihitung dari volume yang dikirim. Tidak ada biaya penanganan retur di paket ini.
Input: L2.E3.RETUR_PCT. L2.E3.BEBAN_JUAL_LAIN kosong.

**K-14 Pendapatan neto.** Per produk × kanal = kotor − potongan − klaim − retur. Pendapatan neto per kanal (jumlah atas keempat produk) adalah dasar piutang, PPN keluaran, dan komisi.

**K-15 Penjualan produk ikutan.** Satu produk ikutan, "reject bata ringan dan sisa produk" (m³), terbentuk di tahap pencetakan bata ringan (K-23a) dan dijual dari persediaannya (K-23b). Pendapatannya = m³ produk ikutan terjual × harga jual produk ikutan bulan itu × (1 + skenario harga), disajikan sebagai bagian pendapatan bersih ("penjualan produk sampingan"), dianggap tunai (tanpa piutang), dan dikenai PPN keluaran penuh pada tarif umum (tanpa porsi kena PPN kanal). Harga jual produk ikutan naik di Maret.
Beban olah dan jual produk ikutan = pendapatan produk ikutan × persen biaya olah dan jual. Beban ini disajikan di beban penjualan (K-44), kena PPN masukan, dan masuk utang lain-lain.
Input: L3.PRD14.HARGA_IKUTAN_L3 (per bulan; mengisi L2.E3.HARGA_IKUTAN, jangan mengisi L2.E3.HARGA_IKUTAN), L3.PRD14.BIAYA_OLAH_IKUTAN (mengisi L2.E3.BIAYA_IKUTAN_PCT, jangan mengisi L2.E3.BIAYA_IKUTAN_PCT).

**K-16 Pendapatan total.** Pendapatan bersih di laporan = jumlah pendapatan neto semua produk dan kanal + penjualan produk ikutan. Tidak ada kanal internal (porsi penjualan internal kosong), jadi tidak ada eliminasi.
Input: L2.E3.PORSI_INTERNAL (kosong).

**K-17 Blok engine yang tidak dipakai bisnis ini.** Kontrak menurut progres, royalti dan iuran, cukai dan pita, pajak rokok, PPN berbasis harga eceran, cadangan penurunan nilai barang jadi, kemasan beredar dan jaminannya, aset tetap dan provisi yang dikelola engine, harga bahan dalam USD, bahan kembali ke proses (rework), dan selisih pemakaian bahan: semuanya netral karena inputnya kosong. Blok hak ambil-atau-bayar bahan (uang muka hak, pemakaian, dan hak yang hangus) juga kosong. **Dipakai** di paket ini: tanda "produk tidak melalui tahap" (K-21) dan tarif borongan per produk (K-33).
Input: L2.E3.NILAI_KONTRAK, L2.E3.PCT_SELESAI, L2.E3.BEBAN_ROYALTI, L2.E3.HARI_BAYAR_ROYALTI, L2.E3.PUNGUT_TARIF, L2.E3.PUNGUT_PAJAK_PCT, L2.E3.PUNGUT_PORSI_KELUAR, L2.E3.PUNGUT_RUSAK_PCT, L2.E3.PUNGUT_DIO_PITA, L2.E3.PUNGUT_TUNDA_PCT, L2.E3.PUNGUT_HARI_TUNDA, L2.E3.PUNGUT_JAMINAN_PCT, L2.E3.PUNGUT_REFUND_PCT, L2.E3.PPN_HT_HJE, L2.E3.PPN_HT_TARIF, L2.E3.CAD_NRV_UNIT, L2.E3.KEMASAN, L2.E3.KEM_HARGA, L2.E3.KEM_BELI, L2.E3.KEM_KELUAR, L2.E3.KEM_KEMBALI_PCT, L2.E3.KEM_HILANG_PCT, L2.E3.KEM_PUTARAN, L2.E3.KEM_JAMINAN_UNIT, L2.E3.CAPEX_ASET_LAIN, L2.E3.DEPLESI_ASET_LAIN, L2.E3.BEBAN_PROVISI, L2.E3.AKRESI_LAIN, L2.E3.REALISASI_PROVISI, L2.E3.BAYAR_HAK_BAHAN, L2.E3.PAKAI_HAK_BAHAN, L2.E3.HANGUS_HAK_BAHAN, L2.E3.HARGA_USD, L2.E3.REWORK_PCT, L2.E3.SELISIH_PAKAI.
Saldo awal (nol): L2.E3.SALDO_HAK_BAHAN, L2.E3.SALDO_ASET_LAIN, L2.E3.SALDO_PROVISI_LAIN, L2.E3.SALDO_UTANG_ROYALTI, L2.E3.SALDO_ASET_KONTRAK, L2.E3.SALDO_LIAB_KONTRAK, L2.E3.PITA_STOK_UNIT, L2.E3.PITA_SALDO, L2.E3.CUKAI_JADI_SALDO, L2.E3.UTANG_CUKAI, L2.E3.UTANG_PAJAK_ROKOK, L2.E3.CAD_NRV, L2.E3.KEM_PASAR, L2.E3.KEM_MILIK, L2.E3.SALDO_KEMASAN, L2.E3.SALDO_JAMINAN.

---

## C. Kapasitas, rute, rendemen, dan rencana produksi

**K-20 Jam tersedia (shift dasar).** Jam tersedia per tahap = hari kerja (K-05) × jumlah shift × jam per shift × jumlah lini × (1 − persen henti tahap itu). Hari kerja dipakai juga untuk kiln walaupun kiln berjalan terus (tidak ada kalender per tahap). Persen henti penggilingan bahan baku, kiln, dan penggilingan semen diisi di lapis khusus; tahap lain diisi langsung di engine.
Input: L2.E3.SHIFT, L2.E3.JAM_SHIFT, L2.E3.LINI, L3.PRD14.HENTI_RAW, L3.PRD14.HENTI_KILN, L3.PRD14.HENTI_FINISH (masing-masing mengisi L2.E3.HENTI_PCT tahapnya; jangan mengisi sel itu), L2.E3.HENTI_PCT (diisi langsung untuk pengantongan atau curah, pencetakan bata ringan, autoklaf, dan pencampuran mortar).
Input yang hanya dipakai pembanding kapasitas dan cek jumlah orang (tidak memengaruhi laporan): kapasitas input per jam per lini (unit masuk per jam, diisi di engine untuk ketujuh tahap), orang per lini, dan jumlah pekerja harian: L2.E3.KAP_JAM, L2.E3.ORANG_PER_LINI, L2.E3.HC_HARIAN.

**K-21 Rute produk, alur massa antartahap, dan rendemen.** Tujuh tahap, berurutan dari hulu ke hilir: penggilingan bahan baku, pembakaran klinker (kiln), penggilingan semen, pengantongan atau curah, pencetakan bata ringan, autoklaf, pencampuran mortar. Tiap produk hanya melalui sebagian tahap; tahap yang **tidak** dilalui ditandai YA di tanda "produk tidak melalui tahap":
- semen kantong dan semen curah: melalui empat tahap pertama (penggilingan bahan baku, kiln, penggilingan semen, pengantongan atau curah); tidak melalui pencetakan, autoklaf, dan pencampuran;
- bata ringan AAC: hanya pencetakan bata ringan dan autoklaf;
- mortar instan: hanya pencampuran mortar.

Di tahap yang tidak dilalui: rendemen dianggap 1 (penuh) dan unit masuk tahap itu **nol**, sehingga jam mesin, jam orang, energi, upah borongan, dan produk ikutan tahap itu juga nol untuk produk tersebut. Isian rendemen produk di tahap yang tidak dilaluinya diabaikan (walau bernilai nol).
Rendemen efektif suatu tahap = unit keluar bagus ÷ unit masuk tahap itu (1 untuk tahap yang tidak dilalui). Unit keluar tahap = unit masuk × rendemen efektif. Unit keluar tahap terakhir yang dilalui = volume produksi (K-23). Karena itu unit masuk tahap s yang dilalui = volume produksi ÷ hasil kali rendemen efektif semua tahap dari s sampai tahap ketujuh (termasuk s; tahap yang tidak dilalui ikut dengan nilai 1). **Input produksi** produk = volume produksi ÷ hasil kali rendemen efektif ketujuh tahap, yaitu unit masuk tahap pertama yang dilalui produk itu (bahan baku semen masuk penggilingan bahan baku; adonan bata ringan masuk pencetakan; campuran mortar masuk pencampuran).
Rendemen per produk per tahap yang dilalui:
- penggilingan bahan baku (semen): 1 − loss penggilingan bahan baku;
- kiln (semen): ton klinker per ton umpan kiln ÷ [faktor klinker × (1 − porsi klinker beli)], dengan faktor klinker = 1 − porsi gypsum − porsi aditif per ton semen; bila penyebut nol, rendemennya nol. Artinya ton masuk kiln (umpan) = ton masuk penggilingan semen × faktor klinker × (1 − porsi klinker beli) ÷ ton klinker per ton umpan: kiln hanya membuat klinker yang tidak dibeli. "Unit keluar kiln" dalam model = ton masuk penggilingan semen (bukan ton klinker fisik). Porsi klinker beli naik di Maret, sehingga rendemen kiln berubah di Maret;
- penggilingan semen: angka isian "loss penggilingan semen" dipakai **langsung sebagai rendemen** (di masukan 0,99), bukan 1 − angka itu;
- pengantongan atau curah: rendemen pengantongan atau curah, diisi langsung;
- pencetakan bata ringan: 1 − reject bata ringan setelah potong − porsi reject yang dijual sebagai produk ikutan;
- autoklaf: diisi langsung di engine;
- pencampuran mortar: angka isian "loss pencampuran mortar" dipakai **langsung sebagai rendemen** (di masukan 0,985).

Rendemen **tidak** dikurangi lagi porsi produk ikutan selain yang tertulis di atas; selisih 1 − rendemen − porsi produk ikutan adalah susut tak terpakai (hanya memo). Rendemen tahap yang dilalui tetapi tidak diisi dianggap 1 (tidak terjadi di masukan ini).
Input: L2.E3.TIDAK_LEWAT, L3.PRD14.LOSS_RAW, L3.PRD14.REND_KLINKER_FISIK, L3.PRD14.PORSI_GYPSUM, L3.PRD14.PORSI_ADITIF, L3.PRD14.PORSI_KLINKER_BELI, L3.PRD14.LOSS_FINISH, L3.PRD14.REND_PACK, L3.PRD14.REJECT_AAC, L3.PRD14.KOEF_REJECT, L3.PRD14.LOSS_MORTAR (semuanya, langsung atau lewat rendemen tahap, mengisi L2.E3.REND_PCT; jangan mengisi sel itu), L2.E3.REND_PCT (diisi langsung hanya untuk autoklaf).
Rendemen kiln tercantum sebagai pos rinci L3.PRD14.REND_KILN (dihitung untuk semua produk; untuk bata ringan dan mortar nilainya nol karena ton klinker per ton umpan kosong, walau rendemen efektifnya 1).

**K-22 Jam mesin, jam orang, utilisasi.** Jam mesin per tahap = jumlah atas produk dari unit **masuk** tahap × jam mesin per unit masuk. Jam mesin per unit masuk autoklaf = siklus per unit masuk × jam per siklus. Jam orang dihitung dengan cara yang sama memakai jam orang per unit masuk. Utilisasi tahap = jam mesin ÷ jam tersedia **shift dasar** (K-20); nilainya boleh di atas 1; tahap dengan jam tersedia nol berutilisasi nol. Utilisasi penentu = utilisasi tertinggi di antara ketujuh tahap. Di masukan ini tahap penentu: Januari kiln (di atas kapasitas normal), Februari pencetakan bata ringan (di bawah kapasitas normal), Maret pengantongan atau curah (di atas 1). Jam mesin dan jam orang **per produk** = jumlah atas ketujuh tahap. Jam kiln per ton umpan naik di Maret.
Input: L3.PRD14.JAM_RAW, L3.PRD14.JAM_KILN, L3.PRD14.JAM_FINISH, L3.PRD14.JAM_CETAK, L3.PRD14.SIKLUS_UNIT, L3.PRD14.JAM_SIKLUS (masing-masing, langsung atau lewat jam autoklaf, mengisi L2.E3.JAM_MESIN_UNIT tahapnya), L2.E3.JAM_MESIN_UNIT (diisi langsung hanya untuk pengantongan atau curah dan pencampuran mortar), L3.PRD14.JAM_ORANG_TAHAP (semua tahap yang dilalui; mengisi L2.E3.JAM_ORANG_UNIT; jangan mengisi sel itu).

**K-22a Shift tambahan.** Tiap tahap boleh punya shift cadangan (di paket ini pengantongan atau curah dan pencetakan bata ringan, masing-masing satu shift). Jam mesin per shift = hari kerja × jam per shift × jumlah lini × (1 − persen henti), yaitu jam satu shift. Kekurangan jam = max(0; jam mesin dibutuhkan − jam tersedia shift dasar). Shift tambahan yang dibuka = min(shift cadangan; kekurangan jam ÷ jam mesin per shift, **dibulatkan ke atas ke bilangan bulat**). Bila shift cadangan kosong, tidak ada shift yang dibuka. Jam tersedia termasuk shift tambahan = jam tersedia shift dasar + shift dibuka × jam mesin per shift (hanya untuk cek kapasitas).
Biaya shift tambahan tahap = shift dibuka × biaya per shift per bulan × indeks upah × (1 + skenario upah). Biaya ini bukan per unit: ia melompat saat shift dibuka. Biaya ini **tidak** termasuk upah harian dan borongan engine (K-33); ia baru ditambahkan pada upah harian dan borongan kelompok LANGSUNG di lapis umum (K-52), ikut dasar utang gaji (K-56), tidak menambah dasar BPJS, dan ikut dialokasikan ke produk bersama seluruh biaya SDM langsung (K-33), jadi semua produk ikut menanggungnya menurut jam orang. Shift tambahan **tidak** mengubah utilisasi (K-22) dan faktor serap (K-31).
Kebutuhan operator tahap (memo, hanya untuk cek jumlah orang) = orang per lini × lini × (shift dasar + shift tambahan dibuka); jadi operator shift tambahan ikut dihitung di bulan shift dibuka. Jam orang tersedia tetap dihitung dari shift dasar.
Pada masukan ini jam mesin pengantongan atau curah di Januari dan Februari di bawah jam tersedia shift dasar, dan di Maret melebihinya, sehingga **satu** shift tambahan dibuka di tahap itu dan biaya shiftnya timbul di Maret saja. Pencetakan bata ringan tidak pernah melebihi jam shift dasar (tidak ada shift dibuka).
Input: L2.E3.SHIFT_CADANGAN, L2.E3.BIAYA_SHIFT_DASAR.

**K-23 Rencana barang jadi.** Target stok akhir barang jadi (unit) = volume jual produk bulan berikut (semua kanal, K-03) × hari stok barang jadi ÷ hari kalender **bulan itu**. Unit dihapus (susut opname) = stok barang jadi awal bulan × persen susut opname. Volume produksi = volume jual + target stok akhir + unit dihapus − stok awal, minimal nol. Stok akhir = stok awal + produksi − jual − dihapus.
Input: L3.PRD14.HARI_STOK_JADI (mengisi L2.E3.DIO_JADI), L3.PRD14.SUSUT_OPNAME (mengisi L2.E3.PENGHAPUSAN_PCT). Jangan mengisi L2.E3.DIO_JADI dan L2.E3.PENGHAPUSAN_PCT.
Saldo awal: L2.E3.STOK_JADI_UNIT.

**K-23a Produk ikutan terbentuk dan kreditnya.** Produk ikutan terbentuk (m³) = m³ masuk tahap pencetakan bata ringan × porsi reject bata ringan yang dijual sebagai produk ikutan (hanya bata ringan; produk lain tidak masuk tahap itu).
Nilai realisasi neto (NRV) per m³ produk ikutan = harga jual produk ikutan bulan itu × (1 + skenario harga) × (1 − persen biaya olah dan jual).
Produk ikutan dinilai pada NRV saat terbentuk: nilai masuk persediaan produk ikutan = m³ terbentuk × NRV. Jumlah yang sama **mengurangi** biaya produksi bata ringan (kredit produk ikutan).
Input: L3.PRD14.KOEF_REJECT (mengisi L2.E3.KOEF_IKUTAN tahap pencetakan; jangan mengisi L2.E3.KOEF_IKUTAN; angka yang sama juga mengurangi rendemen pencetakan, K-21), L3.PRD14.HARGA_IKUTAN_L3, L3.PRD14.BIAYA_OLAH_IKUTAN.

**K-23b Persediaan dan penjualan produk ikutan.** Target stok akhir (m³) = m³ terbentuk bulan berikut (K-03) × hari stok produk ikutan ÷ hari kalender bulan itu. M³ terjual = max(0; stok awal + m³ terbentuk − target stok akhir). Stok akhir = stok awal + terbentuk − terjual.
Metode rata-rata tertimbang bulanan: nilai rata-rata per m³ = (saldo Rp awal + nilai masuk bulan itu) ÷ (stok awal + m³ terbentuk); nol bila pembaginya nol. Beban pokok produk ikutan = m³ terjual × nilai rata-rata. Saldo akhir Rp = saldo awal + nilai masuk − beban pokok produk ikutan. Beban pokok produk ikutan masuk beban pokok penjualan (K-37). Pendapatannya di K-15 memakai harga jual penuh, bukan NRV.
Input: L2.E3.DIO_IKUTAN.
Saldo awal: L2.E3.STOK_IKUTAN_UNIT, L2.E3.SALDO_IKUTAN.

---

## D. Bahan dan energi

**K-24 Pemakaian bahan.** Dua jalur, dijumlahkan per produk × bahan:
- **per unit input produksi** (K-21: unit masuk tahap pertama yang dilalui produk itu):
  - batu kapur dan tanah liat: input produksi semen × ton per ton masuk (di masukan 1 untuk kedua semen);
  - semen untuk bata ringan: input produksi × ton semen per unit masuk (bata ringan per m³ masuk pencetakan; mortar per ton masuk pencampuran). Walau labelnya "per m³ bata ringan", pengalinya input produksi, bukan volume produksi;
  - pasir dan kapur: input produksi × ton per unit masuk (bata ringan dan mortar);
- **per unit volume produksi** (barang jadi):
  - gypsum: volume produksi semen × porsi gypsum per ton semen;
  - aditif dan fly ash: volume produksi semen × porsi aditif per ton semen;
  - klinker beli: volume produksi semen × faktor klinker × porsi klinker beli (faktor klinker menurut K-21). Klinker produksi sendiri tidak dicatat sebagai bahan; biayanya adalah biaya bahan baku, energi, upah, dan overhead tahap hulu;
  - kantong dan kemasan (lembar): volume produksi × (1 ÷ isi bersih per sak) × (1 + persen kantong pecah); nol bila isi per sak nol. Isi per sak diisi untuk keempat produk: semen kantong 0,05 ton, mortar 0,04 ton, dan juga semen curah (30 ton per segel muatan) dan bata ringan (2 m³ per bungkus palet), semuanya dengan harga kantong yang sama. Kantong per unit termasuk pecah adalah pos rinci L3.PRD14.KANTONG_RESEP. Isi sak mortar yang kedua (khusus cek mortar) tidak dipakai di sini.
- **Kemasan lain**: pemakaian per unit keluar hanya untuk bahan yang ditandai kelompok "kemasan lain". Di masukan ini tidak ada bahan bertanda dan pemakaiannya kosong, jadi jalur ini nol (netral).

Pemakaian per bahan = jumlah atas produk. Satuan: ton untuk semua bahan kecuali kantong dan kemasan (lembar). Rework dan selisih pemakaian kosong (K-17), jadi tidak mengubah pemakaian. Klinker beli per ton semen tercantum sebagai pos rinci L3.PRD14.KLINKER_BELI_TON.
Input: L3.PRD14.RESEP_RAW, L3.PRD14.SEMEN_M3, L3.PRD14.PASIR_M3 (mengisi L2.E3.RESEP_MASUK pasangan masing-masing), L3.PRD14.PORSI_GYPSUM, L3.PRD14.PORSI_ADITIF, L3.PRD14.PORSI_KLINKER_BELI (lewat klinker beli per ton), L3.PRD14.ISI_SAK, L3.PRD14.PECAH_PCT (lewat kantong per ton), L3.PRD14.KELOMPOK_KEMASAN, L3.PRD14.KEMASAN_LAIN_UNIT (kosong; mengisi L2.E3.RESEP_KELUAR). Jangan mengisi L2.E3.RESEP_MASUK dan L2.E3.RESEP_KELUAR. L3.PRD14.ISI_SAK_MORTAR hanya dipakai cek (O.1).

**K-25 Harga bahan.** Harga bahan per satuan (tanpa PPN, tidak diindeks) = harga isian ÷ (1 − refraksi bahan itu) × (1 + skenario bahan); bila (1 − refraksi) nol, harga nol. Refraksi (potongan mutu) diisi untuk batu kapur dan tanah liat, gypsum, serta pasir dan kapur; bahan lain tanpa refraksi. Harga isian:
- batu kapur dan tanah liat: biaya penambangan per ton. Batu kapur ditambang sendiri, tetapi biayanya diperlakukan sebagai harga beli bahan: ikut pembelian, utang usaha bahan, dan PPN masukan seperti bahan lain;
- klinker beli: harga per ton, naik di Maret;
- gypsum, aditif dan fly ash, pasir dan kapur, semen untuk bata ringan: harga per ton;
- kantong dan kemasan: harga per lembar.

Satuan pemakaian, pembelian, dan stok bahan adalah satuan **bersih** sesudah refraksi; refraksi tidak dicatat sebagai pemakaian. Batubara, listrik, dan bahan bakar boiler bukan bahan; ketiganya energi proses (K-28).
Input: L3.PRD14.BIAYA_QUARRY, L3.PRD14.HARGA_KLINKER_BELI, L3.PRD14.HARGA_GYPSUM, L3.PRD14.HARGA_ADITIF, L3.PRD14.HARGA_PASIR, L3.PRD14.HARGA_SEMEN_BATA, L3.PRD14.HARGA_KANTONG (mengisi L2.E3.HARGA_LOKAL bahan masing-masing), L3.PRD14.REFAKSI_BAHAN (mengisi L2.E3.REFAKSI_PCT). Jangan mengisi L2.E3.HARGA_LOKAL dan L2.E3.REFAKSI_PCT. L2.E3.HARGA_USD kosong (K-17); L1.1.KURS tidak dipakai.

**K-26 Pembelian bahan.** Target stok akhir bahan = pemakaian bahan bulan berikut (K-03) × hari stok bahan ÷ hari kalender bulan itu. Pembelian (satuan) = pemakaian + target stok akhir − stok awal, minimal nol. Pembelian (Rp) = pembelian satuan × harga bahan bulan itu (K-25).
Input: L3.PRD14.HARI_STOK_BAHAN (per bahan; mengisi L2.E3.DIO_BAHAN; jangan mengisi L2.E3.DIO_BAHAN).

**K-27 Metode biaya bahan: rata-rata tertimbang bulanan.** Harga rata-rata bulan itu = (saldo Rp awal + pembelian Rp) ÷ (stok satuan awal + pembelian satuan); nol bila pembaginya nol. Pemakaian Rp = pemakaian satuan × harga rata-rata. Saldo akhir Rp = saldo awal + pembelian − pemakaian. Biaya bahan per produk × bahan = pemakaian produk itu × harga rata-rata bahan (pos rinci L2.E3.BIAYA_BAHAN).
Saldo awal: L2.E3.STOK_UNIT, L2.E3.SALDO_BAHAN.

**K-28 Energi proses.** Dibebankan langsung ke produk sebagai biaya variabel, tidak lewat pool: unit **masuk** tahap × pemakaian energi per unit masuk × harga energi × indeks inflasi × (1 + skenario energi), dijumlah atas tahap dan jenis energi. Harga energi diisi pada tingkat harga Desember 2026 dan diindeks inflasi. Di paket ini:
- batubara (ton) di kiln, kedua semen: ton batubara per ton umpan kiln = (panas spesifik per ton klinker ÷ nilai kalor batubara) × ton klinker per ton umpan; nol bila nilai kalor nol. Nilai kalor turun dan harga batubara naik di Maret. Batubara per ton umpan tercantum sebagai pos rinci L3.PRD14.BATUBARA_UMPAN;
- listrik (kWh): penggilingan bahan baku dan penggilingan semen dari lapis khusus; kiln dan pengantongan atau curah (kedua semen), pencetakan dan autoklaf (bata ringan), dan pencampuran (mortar) diisi langsung di engine;
- bahan bakar boiler di autoklaf, bata ringan.

Input: L3.PRD14.PANAS_SPESIFIK, L3.PRD14.NILAI_KALOR (lewat batubara per ton umpan), L3.PRD14.LISTRIK_RAW, L3.PRD14.LISTRIK_FINISH, L3.PRD14.BOILER_M3 (mengisi L2.E3.ENERGI_UNIT tahap dan jenisnya), L2.E3.ENERGI_UNIT (sel listrik kiln, pengantongan, pencetakan, autoklaf, pencampuran), L3.PRD14.HARGA_BATUBARA, L3.PRD14.HARGA_LISTRIK, L3.PRD14.HARGA_BBM_BOILER (mengisi L2.E3.HARGA_ENERGI; jangan mengisi L2.E3.HARGA_ENERGI).

---

## E. Upah langsung dan overhead pabrik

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
| 9 | Mutu, laboratorium, sanitasi | Dasar × indeks inflasi | TETAP | volume produksi (unit jadi; ton dan m³ dijumlah apa adanya) |
| 10 | Asuransi pabrik | Dasar × indeks inflasi | TETAP | jam mesin |

Pool 1–3 dikalikan porsi biaya bersama engine; porsi itu 1 karena paket hanya berisi satu engine. Jam orang, jam mesin, dan volume produksi per produk menurut K-22 dan K-23. Penyusutan pabrik memuat kiln dan penggilingan, mesin cetak bata ringan baru (mulai Februari), dan aset hak guna gudang semen sewaan (mulai Februari).
Input: L2.E3.POOL_LISTRIK_DASAR, L2.E3.POOL_AIR_DASAR, L2.E3.POOL_PEML_MESIN_DASAR, L2.E3.POOL_PEML_BANG_DASAR, L2.E3.POOL_RT_PABRIK_DASAR, L2.E3.POOL_MUTU_DASAR, L2.E3.POOL_ASURANSI_PABRIK_DASAR, L2.E3.LUAS_PRODUK, L2.E3.PORSI_BERSAMA (= 1).

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 punya tarif per jam mesin, pada harga awal; ketiganya diisi di paket ini. Bagian mengikuti kegiatan pool itu = tarif × jumlah jam mesin semua produk dan semua tahap bulan itu (K-22) × indeks inflasi, dan untuk listrik juga × (1 + skenario energi). Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk overhead pabrik tunai, dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke produk menurut porsi jam mesin produk terhadap jumlah jam mesin semua produk, seluruhnya variabel, tanpa faktor serap. Ia menambah overhead per produk (K-34).

Input: L2.E3.POOL_LISTRIK_TARIF, L2.E3.POOL_AIR_TARIF, L2.E3.POOL_PEML_MESIN_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (untuk pool 4–6: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap. Di paket ini porsi variabel diisi untuk SDM tidak langsung, listrik pabrik, air dan utilitas, pemeliharaan mesin, dan mutu dan sanitasi.
Input: L2.E3.POOL_VAR_PCT.

**K-31 Kapasitas normal dan beban kapasitas menganggur (PSAK 202).** Faktor serap = min(1; utilisasi penentu ÷ utilisasi kapasitas normal). Utilisasi penentu memakai jam tersedia **shift dasar** (K-22), walaupun shift tambahan dibuka. Bagian tetap yang diserap ke produk = bagian tetap × faktor serap. Bagian tetap yang tidak terserap langsung dibebankan sebagai "Beban kapasitas menganggur" di beban pokok penjualan bulan itu, tidak masuk persediaan. Selain itu, bila jumlah basis alokasi suatu pool atas semua produk bernilai nol, bagian variabel dan bagian tetap terserap pool itu juga masuk beban kapasitas menganggur (di masukan ini tidak terjadi). Di masukan ini faktor serap di bawah 1 hanya di Februari (utilisasi pencetakan bata ringan, tahap penentu bulan itu, di bawah kapasitas normal); Januari dan Maret faktor serap = 1 dan beban kapasitas menganggur nol.
Input: L3.PRD14.KAP_NORMAL_L3 (mengisi L2.E3.KAP_NORMAL; jangan mengisi L2.E3.KAP_NORMAL).

**K-32 Urutan dan cara alokasi overhead.**
1. Kumpulkan sepuluh pool (K-29; untuk pool 4–6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke produk menurut porsi basis produk itu terhadap jumlah basis semua produk (jam orang per produk, jam mesin per produk, luas per produk, atau unit jadi per produk).
5. Tambahkan bagian mengikuti kegiatan per produk (K-29a).

Tidak ada alokasi bertahap antarpool dan tidak ada alokasi per tahap. Energi proses dan upah langsung tidak masuk pool.

**K-33 Upah langsung.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan, upah harian dan borongan termasuk biaya shift tambahan, THR, bonus, BPJS) × porsi biaya bersama dialokasikan ke produk menurut porsi jam orang produk (semua tahap) terhadap jumlah jam orang semua produk. Tidak ada penelusuran langsung per tahap, dan tidak terkena faktor serap.
Upah harian dan borongan **engine** (pos rinci L2.E3.UPAH_VARIABEL) = (jam orang di tahap berbasis JAM × tarif jam harian + jumlah atas produk dari unit **keluar** tahap berbasis BORONG × tarif borongan yang berlaku untuk produk itu) × indeks upah × (1 + skenario upah). Tarif yang berlaku = tarif borongan per produk di tahap itu bila diisi, selain itu tarif borongan tahap. Pos ini **tidak** memuat biaya shift tambahan; biaya shift baru ditambahkan di lapis umum (K-52).
Basis upah tiap tahap: penggilingan bahan baku, kiln, penggilingan semen, dan autoklaf BULANAN; pengantongan atau curah BORONG; pencetakan bata ringan dan pencampuran mortar JAM. Di pengantongan atau curah: semen kantong memakai tarif tahap (per ton keluar), semen curah memakai tarif borongan per produknya (lebih rendah); unit keluar tahap itu = volume produksi semen (bata ringan dan mortar tidak melalui tahap itu, jadi tidak dibayar borongan di sana).
Karena seluruh biaya SDM LANGSUNG dibagi menurut jam orang, tarif borongan per produk mengubah jumlah upah variabel, bukan langsung upah per ton produk itu.
Input: L2.E3.BASIS_UPAH, L2.E3.TARIF_BORONG, L2.E3.TARIF_BORONG_PRODUK, L1.9.TARIF_JAM_HARIAN, L3.PRD14.JAM_ORANG_TAHAP.

**K-34 Biaya produksi dan barang dalam proses.** Biaya produksi produk bulan itu = biaya bahan (K-27, semua bahan) + upah langsung (K-33) + energi proses (K-28) + overhead per produk (alokasi pool + bagian mengikuti kegiatan) − kredit produk ikutan (K-23a). Saldo akhir barang dalam proses (Rp) = biaya produksi bulan itu × hari WIP produk ÷ hari kalender bulan itu. WIP tidak dilacak dalam unit. Biaya selesai = biaya produksi + WIP awal − WIP akhir (− varians, nol pada bulan BP). Jumlah upah langsung, energi proses, dan overhead per produk disebut **biaya konversi**; di TB jumlah ini dicatat sebagai pengurang beban di akun BIAYA_DISERAP (O.2). Pencatatan itu tidak mengubah biaya produksi.
Input: L2.E3.HARI_WIP.
Saldo awal: L2.E3.SALDO_WIP.

**K-35 Barang jadi: rata-rata tertimbang bulanan.** Biaya per unit = (saldo barang jadi awal Rp + biaya selesai) ÷ (stok barang jadi awal + volume produksi); nol bila pembaginya nol. Beban pokok produk = volume jual (dikirim, semua kanal) × biaya per unit. Susut opname = unit dihapus × biaya per unit, dibebankan ke "Beban pokok – afkir dan kedaluwarsa". Saldo akhir = saldo awal + biaya selesai − beban pokok − susut opname.
Saldo awal: L2.E3.SALDO_JADI.

**K-36 Varians produksi.** Pada bulan BP varians nol.
Input: L2.E3.COGM_GL, L2.E3.COGM_KARTU, L2.E3.PAKAI_GL, L2.E3.SUSUT_UKUR (kosong pada bulan BP).

**K-37 Beban pokok penjualan di laporan.** Jumlah beban pokok keempat produk + beban kapasitas menganggur + susut opname barang jadi + beban pokok produk ikutan terjual (K-23b) + varians (nol) + pos blok yang tidak dipakai (nol, K-17).

**K-38 Lingkup engine.** Paket hanya berisi engine E3, jadi tidak ada penjualan internal, eliminasi, atau pembagian biaya bersama antar-engine: porsi biaya bersama = 1 dan porsi penjualan internal kosong. Semen untuk bata ringan dan mortar dibeli sebagai bahan (K-25), bukan dipindah dari semen produksi sendiri. Kanal `c` engine dipakai bersama oleh lapis umum (piutang, porsi kena PPN, cadangan kerugian, komisi, pengiriman, listing).
