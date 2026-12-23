## B. Penjualan dan pendapatan (engine E3)

**K-10 Pengakuan pendapatan.** Pendapatan diakui pada bulan beras atau tepung dikirim ke pelanggan. Tidak ada pendapatan diterima di muka, konsinyasi, atau kontrak menurut progres. Volume jual per produk × kanal (kg) = input volume × (1 + skenario volume). Pendapatan kotor = volume jual × harga daftar × (1 + skenario harga). Harga daftar per produk × kanal diisi langsung di engine (Rp per kg, tanpa PPN, tidak diindeks). Pasangan produk × kanal yang volumenya kosong tidak menghasilkan pendapatan.
Input: L2.E3.VOL_JUAL, L2.E3.HARGA.

**K-11 Potongan dagang.** Persen dari pendapatan kotor, per produk × kanal, dipotong di faktur. Mengurangi pendapatan dan dasar PPN.
Input: L2.E3.DISKON_PCT.

**K-12 Klaim pelanggan.** Persen dari pendapatan kotor (bukan dari pendapatan sesudah potongan). Mengurangi pendapatan dan dasar PPN pada bulan penjualan. Di masukan ini hanya kanal ritel modern yang punya klaim.
Input: L2.E3.KLAIM_PCT.

**K-13 Retur.** Retur = persen retur × (pendapatan kotor − potongan dagang), diakui pada bulan penjualan, mengurangi pendapatan dan dasar PPN. Barang retur dianggap rusak dan **tidak** kembali ke persediaan; beban pokok tetap dihitung dari volume yang dikirim. Tidak ada biaya penanganan retur di paket ini.
Input: L2.E3.RETUR_PCT. L2.E3.BEBAN_JUAL_LAIN kosong.

**K-14 Pendapatan neto.** Per produk × kanal = kotor − potongan − klaim − retur. Pendapatan neto per kanal (jumlah atas kedua produk) adalah dasar piutang, PPN keluaran, dan komisi.

**K-15 Penjualan produk ikutan.** Lima produk ikutan (sekam, menir, dedak, beras patah, bran dan pollard) terbentuk di proses (K-23a) dan dijual dari persediaannya (K-23b). Pendapatannya = kg produk ikutan terjual × harga jual produk ikutan bulan itu × (1 + skenario harga), disajikan sebagai bagian pendapatan bersih ("penjualan produk sampingan"), dianggap tunai (tanpa piutang), dan dikenai PPN keluaran penuh pada tarif umum (tanpa porsi kena PPN kanal). Harga menir, dedak, dan beras patah berubah di Maret; harga sekam dan bran dan pollard tetap.
Beban olah dan jual produk ikutan = pendapatan produk ikutan × persen biaya olah dan jual jenis itu. Beban ini disajikan di beban penjualan (K-44), kena PPN masukan, dan masuk utang lain-lain.
Input: L3.PRD11.HARGA_IKUTAN_L3 (per jenis dan per bulan; mengisi L2.E3.HARGA_IKUTAN, jangan mengisi L2.E3.HARGA_IKUTAN), L3.PRD11.BIAYA_OLAH_IKUTAN (per jenis; mengisi L2.E3.BIAYA_IKUTAN_PCT, jangan mengisi L2.E3.BIAYA_IKUTAN_PCT).

**K-16 Pendapatan total.** Pendapatan bersih di laporan = jumlah pendapatan neto semua produk dan kanal + penjualan produk ikutan. Tidak ada kanal internal (porsi penjualan internal kosong), jadi tidak ada eliminasi.
Input: L2.E3.PORSI_INTERNAL (kosong).

**K-17 Blok engine yang tidak dipakai bisnis ini.** Kontrak menurut progres, royalti dan iuran, cukai dan pita, pajak rokok, PPN berbasis harga eceran, cadangan penurunan nilai barang jadi, kemasan beredar dan jaminannya, aset tetap dan provisi yang dikelola engine, hak ambil-atau-bayar bahan, harga bahan dalam USD, tarif borongan per produk, bahan kembali ke proses (rework), selisih pemakaian bahan, dan tanda "produk tidak melalui tahap": semuanya netral karena inputnya kosong. Bila tanda "tidak melalui tahap" diisi YA untuk suatu produk dan tahap, produk itu tidak masuk tahap tersebut (kg masuk, jam, energi, dan produk ikutan tahap itu nol) dan rendemennya di tahap itu dianggap 1. Di paket ini kedua produk melewati kelima tahap (tepung juga lewat pembersihan dan tempering).
Input: L2.E3.NILAI_KONTRAK, L2.E3.PCT_SELESAI, L2.E3.BEBAN_ROYALTI, L2.E3.HARI_BAYAR_ROYALTI, L2.E3.PUNGUT_TARIF, L2.E3.PUNGUT_PAJAK_PCT, L2.E3.PUNGUT_PORSI_KELUAR, L2.E3.PUNGUT_RUSAK_PCT, L2.E3.PUNGUT_DIO_PITA, L2.E3.PUNGUT_TUNDA_PCT, L2.E3.PUNGUT_HARI_TUNDA, L2.E3.PUNGUT_JAMINAN_PCT, L2.E3.PUNGUT_REFUND_PCT, L2.E3.PPN_HT_HJE, L2.E3.PPN_HT_TARIF, L2.E3.CAD_NRV_UNIT, L2.E3.KEMASAN, L2.E3.KEM_HARGA, L2.E3.KEM_BELI, L2.E3.KEM_KELUAR, L2.E3.KEM_KEMBALI_PCT, L2.E3.KEM_HILANG_PCT, L2.E3.KEM_PUTARAN, L2.E3.KEM_JAMINAN_UNIT, L2.E3.CAPEX_ASET_LAIN, L2.E3.DEPLESI_ASET_LAIN, L2.E3.BEBAN_PROVISI, L2.E3.AKRESI_LAIN, L2.E3.REALISASI_PROVISI, L2.E3.BAYAR_HAK_BAHAN, L2.E3.PAKAI_HAK_BAHAN, L2.E3.HANGUS_HAK_BAHAN, L2.E3.HARGA_USD, L2.E3.TARIF_BORONG_PRODUK, L2.E3.REWORK_PCT, L2.E3.SELISIH_PAKAI, L2.E3.TIDAK_LEWAT.
Saldo awal (nol): L2.E3.SALDO_ASET_LAIN, L2.E3.SALDO_PROVISI_LAIN, L2.E3.SALDO_UTANG_ROYALTI, L2.E3.SALDO_ASET_KONTRAK, L2.E3.SALDO_LIAB_KONTRAK, L2.E3.PITA_STOK_UNIT, L2.E3.PITA_SALDO, L2.E3.CUKAI_JADI_SALDO, L2.E3.UTANG_CUKAI, L2.E3.UTANG_PAJAK_ROKOK, L2.E3.CAD_NRV, L2.E3.KEM_PASAR, L2.E3.KEM_MILIK, L2.E3.SALDO_KEMASAN, L2.E3.SALDO_JAMINAN, L2.E3.SALDO_HAK_BAHAN.

---

## C. Kapasitas, rendemen, dan rencana produksi

**K-20 Jam tersedia (shift dasar).** Jam tersedia per tahap = hari kerja (K-05) × jumlah shift × jam per shift × jumlah lini × (1 − persen henti tahap itu).
Input: L2.E3.SHIFT, L2.E3.JAM_SHIFT, L2.E3.LINI, L3.PRD11.HENTI_TAHAP (mengisi L2.E3.HENTI_PCT; jangan mengisi L2.E3.HENTI_PCT).
Input yang hanya dipakai pembanding kapasitas dan cek jumlah orang (tidak memengaruhi laporan): kapasitas input per jam per lini (kg per jam, diisi di engine untuk kelima tahap), orang per lini, dan jumlah pekerja harian: L2.E3.KAP_JAM, L2.E3.ORANG_PER_LINI, L2.E3.HC_HARIAN.

**K-21 Alur massa antartahap dan rendemen.** Lima tahap berurutan dari hulu ke hilir: pembersihan dan pengeringan, pecah kulit atau tempering, penyosohan atau penggilingan roller, sortasi dan grading, pengemasan. Rendemen suatu tahap = kg keluar bagus ÷ kg masuk tahap itu. Kg keluar tahap = kg masuk × rendemen tahap. Kg keluar tahap terakhir = volume produksi (kg barang jadi, K-23). Karena itu kg masuk tahap s = volume produksi ÷ hasil kali rendemen semua tahap dari s sampai tahap terakhir (termasuk s). Kg masuk tahap pertama (pembersihan dan pengeringan) disebut **input produksi** (gabah atau gandum masuk lini).
Rendemen per produk per tahap, semuanya per kg masuk tahap itu:
- pembersihan dan pengeringan: 1 − susut pengeringan (untuk tepung: susut pembersihan gandum);
- pecah kulit atau tempering: diisi langsung (tepung = 1);
- penyosohan atau penggilingan roller: rendemen giling, diisi langsung;
- sortasi dan grading: porsi beras kepala (untuk tepung: porsi tepung grade utama), diisi langsung;
- pengemasan: (1 − reject kemas) ÷ (1 + kelebihan berat isi terhadap label).

Rendemen **tidak** dikurangi porsi produk ikutan: porsi produk ikutan (K-23a) adalah angka terpisah, dan selisih 1 − rendemen − jumlah porsi produk ikutan tahap itu adalah susut tak terpakai (hanya memo). Rendemen yang tidak diisi dianggap 1.
Input: L3.PRD11.SUSUT_KERING (Maret naik untuk beras), L3.PRD11.REND_PECAH, L3.PRD11.REND_GILING, L3.PRD11.PORSI_KEPALA, L3.PRD11.REJECT_KEMAS, L3.PRD11.SELISIH_ISI (semuanya, langsung atau lewat rendemen tahap, mengisi L2.E3.REND_PCT; jangan mengisi L2.E3.REND_PCT).
Rendemen pengeringan dan rendemen kemas tercantum sebagai pos rinci L3.PRD11.REND_KERING dan L3.PRD11.REND_KEMAS.

**K-22 Jam mesin, jam orang, utilisasi.** Jam mesin per tahap = jumlah atas produk dari kg **masuk** tahap × jam mesin per kg masuk. Jam orang dihitung dengan cara yang sama memakai jam orang per kg masuk. Utilisasi tahap = jam mesin ÷ jam tersedia **shift dasar** (K-20); nilainya boleh di atas 1; tahap dengan jam tersedia nol berutilisasi nol. Utilisasi penentu = utilisasi tertinggi di antara kelima tahap (di masukan ini tahap pembersihan dan pengeringan di ketiga bulan; di Maret di atas 1). Jam mesin dan jam orang **per produk** = jumlah atas kelima tahap.
Input: L3.PRD11.JAM_KERING (pengeringan; beras berubah di Maret), L3.PRD11.JAM_PECAH, L3.PRD11.JAM_GILING, L3.PRD11.JAM_SORTASI (masing-masing mengisi L2.E3.JAM_MESIN_UNIT tahapnya), L2.E3.JAM_MESIN_UNIT (diisi langsung hanya untuk pengemasan), L3.PRD11.JAM_ORANG_TAHAP (semua tahap; mengisi L2.E3.JAM_ORANG_UNIT; jangan mengisi L2.E3.JAM_ORANG_UNIT).

**K-22a Shift tambahan.** Tiap tahap boleh punya shift cadangan (di paket ini hanya tahap pembersihan dan pengeringan: satu shift). Jam mesin per shift = hari kerja × jam per shift × jumlah lini × (1 − persen henti), yaitu jam satu shift. Kekurangan jam = max(0; jam mesin dibutuhkan − jam tersedia shift dasar). Shift tambahan yang dibuka = min(shift cadangan; kekurangan jam ÷ jam mesin per shift, **dibulatkan ke atas ke bilangan bulat**). Bila shift cadangan kosong, tidak ada shift yang dibuka. Jam tersedia termasuk shift tambahan = jam tersedia shift dasar + shift dibuka × jam mesin per shift (hanya untuk cek kapasitas).
Biaya shift tambahan tahap = shift dibuka × biaya per shift per bulan × indeks upah × (1 + skenario upah). Biaya ini bukan per kg: ia melompat saat shift dibuka. Biaya ini **tidak** termasuk upah harian dan borongan engine (K-33); ia baru ditambahkan pada upah harian dan borongan kelompok LANGSUNG di lapis umum (K-52), ikut dasar utang gaji (K-56), tidak menambah dasar BPJS, dan ikut dialokasikan ke produk bersama seluruh biaya SDM langsung (K-33). Shift tambahan **tidak** mengubah utilisasi (K-22) dan faktor serap (K-31).
Pada masukan ini jam mesin pengeringan di Januari dan Februari di bawah jam tersedia shift dasar (tidak ada shift dibuka); di Maret jam mesin pengeringan melebihi jam tersedia shift dasar, sehingga **satu** shift tambahan dibuka di tahap itu dan biaya shiftnya timbul di Maret saja.
Input: L2.E3.SHIFT_CADANGAN, L2.E3.BIAYA_SHIFT_DASAR.

**K-23 Rencana barang jadi.** Target stok akhir barang jadi (kg) = volume jual produk bulan berikut (semua kanal, K-03) × hari stok barang jadi ÷ hari kalender **bulan itu**. Kg dihapus (susut opname) = stok barang jadi awal bulan × persen susut opname. Volume produksi = volume jual + target stok akhir + kg dihapus − stok awal, minimal nol. Stok akhir = stok awal + produksi − jual − dihapus.
Input: L3.PRD11.HARI_STOK_JADI (mengisi L2.E3.DIO_JADI), L3.PRD11.SUSUT_OPNAME (mengisi L2.E3.PENGHAPUSAN_PCT). Jangan mengisi L2.E3.DIO_JADI dan L2.E3.PENGHAPUSAN_PCT.
Saldo awal: L2.E3.STOK_JADI_UNIT.

**K-23a Produk ikutan terbentuk dan kreditnya.** Produk ikutan terbentuk = kg masuk tahap asalnya × porsi produk ikutan per kg masuk tahap itu:
- sekam: tahap pecah kulit atau tempering (hanya beras);
- menir dan dedak: tahap penyosohan atau penggilingan roller (hanya beras);
- bran dan pollard: tahap penyosohan atau penggilingan roller (hanya tepung);
- beras patah: tahap sortasi dan grading (hanya beras).

Porsi yang tidak diisi untuk suatu produk bernilai nol. Jumlah per jenis = jumlah atas produk.
Nilai realisasi neto (NRV) per kg produk ikutan = harga jual produk ikutan bulan itu × (1 + skenario harga) × (1 − persen biaya olah dan jual jenis itu).
Produk ikutan dinilai pada NRV saat terbentuk: nilai masuk persediaan produk ikutan = kg terbentuk × NRV. Jumlah yang sama **mengurangi** biaya produksi produk utama asalnya (kredit produk ikutan per produk = jumlah atas jenis dari kg terbentuk asal produk itu × NRV jenis itu).
Input: L3.PRD11.KOEF_SEKAM, L3.PRD11.KOEF_MENIR, L3.PRD11.KOEF_DEDAK, L3.PRD11.KOEF_BRAN, L3.PRD11.KOEF_PATAH (masing-masing mengisi L2.E3.KOEF_IKUTAN jenis dan tahapnya; jangan mengisi L2.E3.KOEF_IKUTAN), L3.PRD11.HARGA_IKUTAN_L3, L3.PRD11.BIAYA_OLAH_IKUTAN.

**K-23b Persediaan dan penjualan produk ikutan.** Per jenis: target stok akhir (kg) = kg terbentuk bulan berikut (K-03) × hari stok produk ikutan jenis itu ÷ hari kalender bulan itu. Kg terjual = max(0; stok awal + kg terbentuk − target stok akhir). Stok akhir = stok awal + terbentuk − terjual.
Metode rata-rata tertimbang bulanan per jenis: nilai rata-rata per kg = (saldo Rp awal + nilai masuk bulan itu) ÷ (stok awal + kg terbentuk); nol bila pembaginya nol. Beban pokok produk ikutan = kg terjual × nilai rata-rata. Saldo akhir Rp = saldo awal + nilai masuk − beban pokok produk ikutan. Beban pokok produk ikutan masuk beban pokok penjualan (K-37). Pendapatannya di K-15 memakai harga jual penuh, bukan NRV.
Input: L2.E3.DIO_IKUTAN.
Saldo awal: L2.E3.STOK_IKUTAN_UNIT, L2.E3.SALDO_IKUTAN.

---

## D. Bahan dan energi

**K-24 Pemakaian bahan.** Dua jalur, dijumlahkan per produk × bahan:
- bahan pokok: input produksi (kg masuk pembersihan dan pengeringan, K-21) × kg bahan per kg masuk tahap pertama. Beras hanya memakai gabah dan tepung hanya memakai gandum (sel produk × bahan lain kosong, jadi nol). Di masukan ini kedua angka = 1, jadi pemakaian gabah = input produksi beras dan pemakaian gandum = input produksi tepung;
- kemasan (sak): volume produksi (kg barang jadi) × sak per kg barang jadi. Sak per kg = (1 + persen sak rusak dan terbuang) ÷ isi bersih per sak (5 kg untuk beras, 25 kg untuk tepung); nol bila isi per sak nol. Pos rinci L3.PRD11.KEMASAN_KG.

Pemakaian per bahan = jumlah atas produk. Satuan: kg untuk gabah dan gandum, sak (lembar) untuk kemasan. Rework dan selisih pemakaian kosong (K-17), jadi tidak mengubah pemakaian.
Input: L3.PRD11.RESEP_GABAH, L3.PRD11.RESEP_GANDUM (mengisi L2.E3.RESEP_MASUK pasangan masing-masing), L3.PRD11.ISI_SAK, L3.PRD11.SAK_RUSAK (lewat sak per kg mengisi L2.E3.RESEP_KELUAR untuk kemasan). Jangan mengisi L2.E3.RESEP_MASUK dan L2.E3.RESEP_KELUAR.

**K-25 Harga gabah, gandum, dan kemasan.** Harga bahan per satuan (tanpa PPN, tidak diindeks):
- gabah: harga per kg bayar ÷ (1 − refraksi gabah) × (1 + skenario bahan). Refraksi dan harga gabah berubah per bulan (Maret: harga turun, refraksi naik);
- gandum: harga per kg bayar ÷ (1 − refraksi gandum) × (1 + skenario bahan);
- kemasan: harga per sak × (1 + skenario bahan); tanpa refraksi.

Bila (1 − refraksi) nol, harga nol. Kg pemakaian, pembelian, dan stok bahan adalah kg **bersih** sesudah refraksi; refraksi tidak dicatat sebagai pemakaian. Bahan bakar pengering bukan bagian harga gabah; ia energi proses (K-28).
Input: L3.PRD11.HARGA_GABAH, L3.PRD11.HARGA_GANDUM, L3.PRD11.HARGA_KARUNG (mengisi L2.E3.HARGA_LOKAL bahan masing-masing), L3.PRD11.REFRAKSI_GABAH, L3.PRD11.REFRAKSI_GANDUM (mengisi L2.E3.REFAKSI_PCT bahan masing-masing). Jangan mengisi L2.E3.HARGA_LOKAL dan L2.E3.REFAKSI_PCT. L2.E3.HARGA_USD kosong (K-17); L1.1.KURS tidak dipakai.
Harga gabah dan gandum bersih juga tercantum sebagai memo lapis khusus; nilainya sama dengan harga bahan di atas.

**K-26 Pembelian bahan.** Target stok akhir bahan = pemakaian bahan bulan berikut (K-03) × hari stok bahan ÷ hari kalender bulan itu. Pembelian (satuan) = pemakaian + target stok akhir − stok awal, minimal nol. Pembelian (Rp) = pembelian satuan × harga bahan bulan itu (K-25). Hari stok gabah naik di Maret (stok panen).
Input: L2.E3.DIO_BAHAN (diisi langsung per bahan dan per bulan).

**K-27 Metode biaya bahan: rata-rata tertimbang bulanan.** Harga rata-rata bulan itu = (saldo Rp awal + pembelian Rp) ÷ (stok satuan awal + pembelian satuan); nol bila pembaginya nol. Pemakaian Rp = pemakaian satuan × harga rata-rata. Saldo akhir Rp = saldo awal + pembelian − pemakaian. Biaya bahan per produk = pemakaian produk itu × harga rata-rata bahan.
Saldo awal: L2.E3.STOK_UNIT, L2.E3.SALDO_BAHAN.

**K-28 Energi proses.** Dibebankan langsung ke produk sebagai biaya variabel, tidak lewat pool: kg **masuk** tahap × pemakaian energi per kg masuk × harga energi × indeks inflasi × (1 + skenario energi), dijumlah atas tahap dan jenis energi. Di paket ini:
- listrik di kelima tahap untuk kedua produk; listrik tahap penyosohan atau penggilingan roller dari lapis khusus, tahap lain diisi langsung di engine;
- bahan bakar pengering di tahap pembersihan dan pengeringan, hanya beras (tepung kosong, jadi nol).

Input: L3.PRD11.LISTRIK_GILING (mengisi L2.E3.ENERGI_UNIT listrik tahap roller), L3.PRD11.BBM_KERING (mengisi L2.E3.ENERGI_UNIT bahan bakar pengering tahap pengeringan), L2.E3.ENERGI_UNIT (sel listrik tahap pengeringan, pecah kulit, sortasi, dan pengemasan), L3.PRD11.HARGA_ENERGI_L3 (mengisi L2.E3.HARGA_ENERGI; jangan mengisi L2.E3.HARGA_ENERGI).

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
| 9 | Mutu, laboratorium, sanitasi | Dasar × indeks inflasi | TETAP | volume produksi (kg jadi) |
| 10 | Asuransi pabrik | Dasar × indeks inflasi | TETAP | jam mesin |

Pool 1–3 dikalikan porsi biaya bersama engine; porsi itu 1 karena paket hanya berisi satu engine. Jam orang, jam mesin, dan volume produksi per produk menurut K-22 dan K-23. Penyusutan pabrik memuat lini penggilingan, pengering gabah baru (mulai Februari), dan aset hak guna gudang gabah (mulai Februari).
Input: L2.E3.POOL_LISTRIK_DASAR, L2.E3.POOL_AIR_DASAR, L2.E3.POOL_PEML_MESIN_DASAR, L2.E3.POOL_PEML_BANG_DASAR, L2.E3.POOL_RT_PABRIK_DASAR, L2.E3.POOL_MUTU_DASAR, L2.E3.POOL_ASURANSI_PABRIK_DASAR, L2.E3.LUAS_PRODUK, L2.E3.PORSI_BERSAMA (= 1).

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 punya tarif per jam mesin, pada harga awal; ketiganya diisi di paket ini. Bagian mengikuti kegiatan pool itu = tarif × jumlah jam mesin semua produk dan semua tahap bulan itu (K-22) × indeks inflasi, dan untuk listrik juga × (1 + skenario energi). Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk overhead pabrik tunai, dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke produk menurut porsi jam mesin produk terhadap jumlah jam mesin semua produk, seluruhnya variabel, tanpa faktor serap. Ia menambah overhead per produk (K-34).

Input: L2.E3.POOL_LISTRIK_TARIF, L2.E3.POOL_AIR_TARIF, L2.E3.POOL_PEML_MESIN_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (untuk pool 4–6: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap. Di paket ini porsi variabel diisi untuk SDM tidak langsung, listrik pabrik, air dan utilitas, pemeliharaan mesin, dan mutu dan sanitasi.
Input: L2.E3.POOL_VAR_PCT.

**K-31 Kapasitas normal dan beban kapasitas menganggur (PSAK 202).** Faktor serap = min(1; utilisasi penentu ÷ utilisasi kapasitas normal). Utilisasi penentu memakai jam tersedia **shift dasar** (K-22), walaupun shift tambahan dibuka. Bagian tetap yang diserap ke produk = bagian tetap × faktor serap. Bagian tetap yang tidak terserap langsung dibebankan sebagai "Beban kapasitas menganggur" di beban pokok penjualan bulan itu, tidak masuk persediaan. Selain itu, bila jumlah basis alokasi suatu pool atas semua produk bernilai nol, bagian variabel dan bagian tetap terserap pool itu juga masuk beban kapasitas menganggur (di masukan ini tidak terjadi). Di masukan ini faktor serap di bawah 1 hanya di Januari; Februari dan Maret faktor serap = 1 dan beban kapasitas menganggur nol.
Input: L3.PRD11.KAP_NORMAL_L3 (mengisi L2.E3.KAP_NORMAL; jangan mengisi L2.E3.KAP_NORMAL).

**K-32 Urutan dan cara alokasi overhead.**
1. Kumpulkan sepuluh pool (K-29; untuk pool 4–6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke produk menurut porsi basis produk itu terhadap jumlah basis semua produk (jam orang per produk, jam mesin per produk, luas per produk, atau kg jadi per produk).
5. Tambahkan bagian mengikuti kegiatan per produk (K-29a).

Tidak ada alokasi bertahap antarpool. Energi proses dan upah langsung tidak masuk pool.

**K-33 Upah langsung.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan, upah harian dan borongan termasuk biaya shift tambahan, THR, bonus, BPJS) × porsi biaya bersama dialokasikan ke produk menurut porsi jam orang produk (semua tahap) terhadap jumlah jam orang semua produk. Tidak ada penelusuran langsung per tahap, dan tidak terkena faktor serap.
Upah harian dan borongan **engine** (pos rinci L2.E3.UPAH_VARIABEL) = (jam orang di tahap berbasis JAM × tarif jam harian + kg **keluar** tahap berbasis BORONG × tarif borongan tahap itu) × indeks upah × (1 + skenario upah). Pos ini **tidak** memuat biaya shift tambahan; biaya shift baru ditambahkan di lapis umum (K-52). Basis upah tiap tahap: pembersihan dan pengeringan JAM, pecah kulit atau tempering BULANAN, penyosohan atau penggilingan roller BULANAN, sortasi dan grading JAM, pengemasan BORONG (kg keluar pengemasan = volume produksi).
Input: L2.E3.BASIS_UPAH, L2.E3.TARIF_BORONG, L1.9.TARIF_JAM_HARIAN, L3.PRD11.JAM_ORANG_TAHAP.

**K-34 Biaya produksi dan barang dalam proses.** Biaya produksi produk bulan itu = biaya bahan (K-27) + upah langsung (K-33) + energi proses (K-28) + overhead per produk (alokasi pool + bagian mengikuti kegiatan) − kredit produk ikutan (K-23a). Upah langsung, energi proses, dan overhead per produk bersama-sama disebut **biaya konversi** (dipakai untuk akun TB BIAYA_DISERAP, bagian O). Saldo akhir barang dalam proses (Rp) = biaya produksi bulan itu × hari WIP produk ÷ hari kalender bulan itu. WIP tidak dilacak dalam kg. Biaya selesai = biaya produksi + WIP awal − WIP akhir (− varians, nol pada bulan BP).
Input: L2.E3.HARI_WIP.
Saldo awal: L2.E3.SALDO_WIP.

**K-35 Barang jadi: rata-rata tertimbang bulanan.** Biaya per kg = (saldo barang jadi awal Rp + biaya selesai) ÷ (stok barang jadi awal + volume produksi); nol bila pembaginya nol. Beban pokok produk = volume jual (dikirim, semua kanal) × biaya per kg. Susut opname = kg dihapus × biaya per kg, dibebankan ke "Beban pokok – afkir dan kedaluwarsa". Saldo akhir = saldo awal + biaya selesai − beban pokok − susut opname.
Saldo awal: L2.E3.SALDO_JADI.

**K-36 Varians produksi.** Pada bulan BP varians nol.
Input: L2.E3.COGM_GL, L2.E3.COGM_KARTU, L2.E3.PAKAI_GL, L2.E3.SUSUT_UKUR (kosong pada bulan BP).

**K-37 Beban pokok penjualan di laporan.** Jumlah beban pokok kedua produk + beban kapasitas menganggur + susut opname barang jadi + beban pokok produk ikutan terjual (K-23b) + varians (nol) + pos blok yang tidak dipakai (nol, K-17).

**K-38 Lingkup engine.** Paket hanya berisi engine E3, jadi tidak ada penjualan internal, eliminasi, atau pembagian biaya bersama antar-engine: porsi biaya bersama = 1 dan porsi penjualan internal kosong. Kanal `c` engine dipakai bersama oleh lapis umum (piutang, porsi kena PPN, cadangan kerugian, komisi, pengiriman, listing).
