## B. Penjualan dan pendapatan

**K-10 Pengakuan pendapatan.** Pendapatan diakui pada bulan barang dikirim ke pelanggan. Tidak ada pendapatan diterima di muka, konsinyasi, atau kontrak menurut progres. Volume jual (kg) per produk × kanal = input volume × (1 + skenario volume). Pendapatan kotor = volume jual × harga daftar per kg × (1 + skenario harga). Harga daftar diisi langsung per produk × kanal; pasangan produk × kanal tanpa volume tidak menghasilkan apa pun. Paket ini satu engine, jadi tidak ada penjualan internal, biaya bersama antar-engine, atau eliminasi.
Input: L2.E3.VOL_JUAL, L2.E3.HARGA.

**K-11 Potongan dagang.** Persen dari pendapatan kotor, per produk × kanal, dipotong di faktur. Mengurangi pendapatan dan dasar PPN.
Input: L2.E3.DISKON_PCT.

**K-12 Klaim pelanggan.** Persen dari pendapatan kotor (bukan dari kotor sesudah potongan), per produk × kanal. Mengurangi pendapatan dan dasar PPN pada bulan penjualan.
Input: L2.E3.KLAIM_PCT.

**K-13 Retur.** Retur = persen retur × (pendapatan kotor − potongan dagang), diakui pada bulan penjualan, mengurangi pendapatan dan dasar PPN. Barang retur dianggap rusak dan **tidak** kembali ke persediaan; beban pokok tetap dihitung dari volume yang dikirim. Tidak ada biaya penanganan retur dan tidak ada beban penjualan khusus per kanal di paket ini.
Input: L2.E3.RETUR_PCT, L2.E3.BEBAN_JUAL_LAIN (kosong).

**K-14 Pendapatan neto.** Per produk × kanal = kotor − potongan − klaim − retur. Inilah dasar piutang, PPN keluaran, dan komisi kanal (K-41, K-80, K-90).

**K-15 Penjualan produk ikutan.** Empat produk ikutan (ampas dan onggok, bungkil, kulit dan kotoran, grade bawah) terbentuk di proses (K-23a) dan dijual dari persediaannya (K-23b).
- Pendapatan per jenis = kg terjual × harga jual per kg jenis itu bulan itu × (1 + skenario harga). Harga boleh berbeda antarbulan; satu harga per jenis berlaku untuk semua produk asal.
- Pendapatan ini disajikan sebagai "Penjualan produk sampingan" di pendapatan bersih, dianggap tunai (tanpa piutang), dan dikenai PPN keluaran **penuh** pada tarif umum (tidak memakai porsi kena PPN kanal).
- Beban olah dan jual produk ikutan per jenis = pendapatan jenis itu × persen biaya olah dan jual jenis itu. Disajikan di beban penjualan (K-44), kena PPN masukan, dan masuk utang lain-lain (K-81, K-92).
Input: L3.PRD12.HARGA_IKUTAN_L3 (mengisi L2.E3.HARGA_IKUTAN), L3.PRD12.BIAYA_OLAH_IKUTAN (mengisi L2.E3.BIAYA_IKUTAN_PCT). Jangan mengisi L2.E3.HARGA_IKUTAN dan L2.E3.BIAYA_IKUTAN_PCT.

**K-16 Pendapatan total.** Pendapatan bersih di laporan = jumlah pendapatan neto semua produk dan kanal + penjualan produk ikutan. Tidak ada kanal internal.
Input: L2.E3.PORSI_INTERNAL (kosong).

**K-17 Blok engine yang tidak dipakai bisnis ini.** Semuanya netral karena inputnya kosong, dan tidak menghasilkan angka di laporan: kontrak menurut progres; royalti dan iuran atas penjualan; cukai, pajak rokok, dan pita; PPN berbasis harga jual eceran; cadangan penurunan nilai barang jadi; kemasan beredar dan jaminannya (dimensi `q` tidak punya anggota); aset tetap dan provisi yang dikelola engine; hak ambil-atau-bayar bahan (uang muka hak, pemakaian, dan hak yang hangus).
Input (semuanya kosong): L2.E3.NILAI_KONTRAK, L2.E3.PCT_SELESAI, L2.E3.BEBAN_ROYALTI, L2.E3.HARI_BAYAR_ROYALTI, L2.E3.PUNGUT_TARIF, L2.E3.PUNGUT_PAJAK_PCT, L2.E3.PUNGUT_PORSI_KELUAR, L2.E3.PUNGUT_RUSAK_PCT, L2.E3.PUNGUT_DIO_PITA, L2.E3.PUNGUT_TUNDA_PCT, L2.E3.PUNGUT_HARI_TUNDA, L2.E3.PUNGUT_JAMINAN_PCT, L2.E3.PUNGUT_REFUND_PCT, L2.E3.PPN_HT_HJE, L2.E3.PPN_HT_TARIF, L2.E3.CAD_NRV_UNIT, L2.E3.KEMASAN, L2.E3.KEM_HARGA, L2.E3.KEM_BELI, L2.E3.KEM_KELUAR, L2.E3.KEM_KEMBALI_PCT, L2.E3.KEM_HILANG_PCT, L2.E3.KEM_PUTARAN, L2.E3.KEM_JAMINAN_UNIT, L2.E3.CAPEX_ASET_LAIN, L2.E3.DEPLESI_ASET_LAIN, L2.E3.BEBAN_PROVISI, L2.E3.AKRESI_LAIN, L2.E3.REALISASI_PROVISI, L2.E3.BAYAR_HAK_BAHAN, L2.E3.PAKAI_HAK_BAHAN, L2.E3.HANGUS_HAK_BAHAN.

Karena itu pos laporan berikut nol di paket ini: aset dan liabilitas operasi lain engine, laba rugi lain engine, akresi, aset tetap engine dan arusnya, cadangan penurunan nilai persediaan, dan semua ekspor engine untuk investasi, PPh final, koreksi fiskal, kas dibatasi, dan bunga dikapitalisasi.

---

## C. Kapasitas, rute, rendemen, dan rencana produksi

**K-20 Jam tersedia (shift dasar).** Jam mesin tersedia per tahap = hari kerja (K-05) × jumlah shift × jam efektif per shift × jumlah lini × (1 − persen waktu henti tahap itu).
Input: L2.E3.SHIFT, L2.E3.JAM_SHIFT, L2.E3.LINI, L3.PRD12.HENTI_TAHAP (mengisi L2.E3.HENTI_PCT; jangan mengisi L2.E3.HENTI_PCT). Kapasitas input per jam, operator per lini, dan jumlah pekerja harian hanya dipakai pembanding kapasitas dan kebutuhan orang (bagian O), tidak memengaruhi laporan: L2.E3.KAP_JAM, L2.E3.ORANG_PER_LINI, L2.E3.HC_HARIAN.

**K-21 Rute, alur massa, dan rendemen.** Empat tahap berurutan dari hulu ke hilir: `persiapan bahan`, `ekstraksi atau pengepresan`, `pengeringan`, `sortasi dan kemas`. Satuan massa di semua tahap adalah kg.
1. **Rute.** Produk yang ditandai `YA` sebagai tidak melalui suatu tahap **tidak punya kg masuk** di tahap itu, sehingga di tahap itu tidak ada jam mesin, jam orang, energi, produk ikutan, susut, upah, atau kapasitas terpakai; rendemen tahap itu dianggap 1 (kg lewat begitu saja). Tanpa tanda (kosong), produk melalui tahap. Di paket ini hanya minyak kasar yang tidak melalui pengeringan; isian rendemen dan biaya pengeringan untuk minyak kasar diabaikan.
2. **Rendemen efektif** tahap = 1 bila produk tidak melalui tahap; selain itu rendemen tahap menurut butir 4 (rendemen yang tidak diisi berarti 1).
3. **Kg masuk.** Kg masuk rantai di tahap s = volume produksi (kg barang jadi grade utama, K-23) ÷ hasil kali rendemen efektif semua tahap dari s sampai tahap terakhir (termasuk s). Kg masuk tahap = kg masuk rantai bila produk melalui tahap itu, selain itu nol. Kg keluar bagus tahap = kg masuk tahap × rendemen efektif. Kg keluar tahap terakhir = volume produksi. **Input produksi** = kg masuk rantai di tahap pertama.
4. **Rendemen per produk per tahap:**
   - persiapan bahan: rendemen persiapan, diisi langsung;
   - ekstraksi atau pengepresan: kadar zat utama bahan segar × (1 − loss ekstraksi), dengan loss ekstraksi = zat utama tersisa di ampas × porsi ampas dan onggok ÷ kadar zat utama (bila kadar kosong atau nol, loss = 0). Jadi rendemen ekstraksi = kadar − zat tersisa × porsi ampas dan onggok. Porsi bungkil **tidak** ikut menghitung loss. Kadar wajib diisi untuk produk yang melalui ekstraksi; kadar kosong membuat rendemen nol dan kg masuk tidak terhitung (bagi nol);
   - pengeringan: 1 − susut air pengeringan (susut kosong berarti 1);
   - sortasi dan kemas: porsi grade utama dari kg masuk sortasi.
5. Sisa kg masuk sesudah kg keluar bagus dan produk ikutan (K-23a) adalah susut tak terpakai; ia tidak bernilai dan tidak dicatat terpisah di laporan.

Input: L2.E3.TIDAK_LEWAT (rute, nilai `YA`), L3.PRD12.REND_PERSIAPAN, L3.PRD12.KADAR_UTAMA, L3.PRD12.SISA_AMPAS, L3.PRD12.KOEF_AMPAS, L3.PRD12.SUSUT_AIR, L3.PRD12.PORSI_GRADE_UTAMA (semuanya, langsung atau lewat rendemen ekstraksi dan pengeringan, mengisi L2.E3.REND_PCT; jangan mengisi L2.E3.REND_PCT).

**K-22 Jam mesin, jam orang, utilisasi.** Jam mesin per tahap = jumlah atas produk dari kg **masuk** tahap × jam mesin per kg masuk. Jam orang dihitung dengan cara yang sama memakai jam orang per kg masuk. Utilisasi tahap = jam mesin ÷ jam tersedia **shift dasar** (K-20); bila jam tersedia nol, utilisasi nol. Nilainya boleh di atas 1. Utilisasi penentu = utilisasi tertinggi di antara keempat tahap. Jam mesin dan jam orang **per produk** = jumlah atas keempat tahap (tahap yang tidak dilalui menyumbang nol).
Input: L3.PRD12.JAM_PERSIAPAN, L3.PRD12.JAM_EKSTRAKSI, L3.PRD12.JAM_KERING, L3.PRD12.JAM_KEMAS (berurutan untuk keempat tahap; mengisi L2.E3.JAM_MESIN_UNIT), L3.PRD12.JAM_ORANG_TAHAP (per produk × tahap; mengisi L2.E3.JAM_ORANG_UNIT). Jangan mengisi L2.E3.JAM_MESIN_UNIT dan L2.E3.JAM_ORANG_UNIT.

**K-22a Shift tambahan.** Tiap tahap boleh punya shift cadangan.
- Jam mesin per shift = hari kerja × jam efektif per shift × jumlah lini × (1 − persen henti), yaitu jam satu shift.
- Kekurangan jam = max(0; jam mesin dibutuhkan − jam tersedia shift dasar).
- Shift tambahan yang dibuka = min(shift cadangan; kekurangan jam ÷ jam mesin per shift **dibulatkan ke atas ke bilangan bulat**). Bila shift cadangan kosong atau jam per shift nol, tidak ada shift yang dibuka. Satu jam kurang pun membuka satu shift penuh.
- Jam tersedia termasuk shift tambahan = jam tersedia shift dasar + shift dibuka × jam mesin per shift (hanya untuk pembanding kapasitas, bagian O).
- Biaya shift tambahan tahap = shift dibuka × biaya per shift per bulan × indeks upah × (1 + skenario upah). Biaya ini bukan per kg: ia melompat saat shift dibuka. Biaya ini menjadi bagian upah harian dan borongan kelompok LANGSUNG (K-52), ikut dasar utang gaji (K-56), tidak menambah dasar BPJS, THR, atau bonus, dan ikut dialokasikan ke produk bersama seluruh biaya SDM langsung (K-33).
- Shift tambahan **tidak** mengubah utilisasi (K-22) dan faktor serap (K-31).
Input: L2.E3.SHIFT_CADANGAN, L2.E3.BIAYA_SHIFT_DASAR.

**K-23 Rencana barang jadi.** Semua dalam kg barang jadi grade utama.
- Target stok akhir = volume jual produk itu bulan berikut (semua kanal, K-03) × hari stok barang jadi ÷ hari kalender **bulan itu**.
- Kg dihapus (susut opname) = stok barang jadi awal bulan × persen susut opname.
- Volume produksi = max(0; volume jual + target stok akhir + kg dihapus − stok awal).
- Stok akhir = stok awal + produksi − jual − dihapus.
Input: L3.PRD12.HARI_STOK_JADI (mengisi L2.E3.DIO_JADI), L3.PRD12.SUSUT_OPNAME (mengisi L2.E3.PENGHAPUSAN_PCT). Jangan mengisi L2.E3.DIO_JADI dan L2.E3.PENGHAPUSAN_PCT.
Saldo awal: L2.E3.STOK_JADI_UNIT per produk.

**K-23a Produk ikutan terbentuk dan kreditnya.** Produk ikutan terbentuk di suatu tahap = kg **masuk** tahap itu × porsi produk ikutan (porsi dari kg masuk tahap). Pasangan jenis dan tahap di paket ini:

| Jenis | Tahap | Porsi dari kg masuk tahap |
|---|---|---|
| kulit dan kotoran | persiapan bahan | porsi kulit dan kotoran |
| ampas dan onggok | ekstraksi atau pengepresan | porsi ampas dan onggok (porsi yang sama dipakai loss ekstraksi, K-21) |
| bungkil | ekstraksi atau pengepresan | porsi bungkil (hanya diisi untuk minyak kasar) |
| grade bawah | sortasi dan kemas | porsi grade bawah |

Kg per jenis = jumlah atas semua produk dan tahap. Produk yang tidak melalui suatu tahap tidak membentuk produk ikutan di tahap itu.
Nilai realisasi neto (NRV) per kg jenis = harga jual produk ikutan bulan itu × (1 + skenario harga) × (1 − persen biaya olah dan jual jenis itu).
Produk ikutan dinilai pada NRV saat terbentuk: nilai masuk persediaan per jenis = kg terbentuk × NRV. Jumlah yang sama **mengurangi** biaya produksi produk utama asalnya: kredit produk ikutan per produk = jumlah atas jenis dari (kg ikutan yang berasal dari produk itu × NRV jenis itu).
Input: L3.PRD12.KOEF_KULIT, L3.PRD12.KOEF_AMPAS, L3.PRD12.KOEF_BUNGKIL, L3.PRD12.KOEF_GRADE_BAWAH (semuanya mengisi L2.E3.KOEF_IKUTAN; jangan mengisi L2.E3.KOEF_IKUTAN).

**K-23b Persediaan dan penjualan produk ikutan.** Per jenis:
- Target stok akhir (kg) = kg terbentuk bulan berikut (K-03) × hari stok produk ikutan ÷ hari kalender bulan itu.
- Kg terjual = max(0; stok awal + kg terbentuk − target stok akhir). Stok akhir = stok awal + terbentuk − terjual.
- Rata-rata tertimbang bulanan: nilai rata-rata per kg = (saldo Rp awal + nilai masuk bulan itu) ÷ (stok awal + kg terbentuk); nol bila penyebutnya nol. Beban pokok produk ikutan terjual = kg terjual × nilai rata-rata. Saldo akhir Rp = saldo awal + nilai masuk − beban pokok produk ikutan.
- Beban pokok produk ikutan masuk beban pokok penjualan (K-37). Pendapatannya di K-15, dihitung dari harga jual (bukan dari NRV).
Input: L2.E3.DIO_IKUTAN.
Saldo awal: L2.E3.STOK_IKUTAN_UNIT dan L2.E3.SALDO_IKUTAN per jenis.

---

## D. Bahan dan energi

**K-24 Pemakaian bahan.** Dua bahan: `bahan segar` (kg) dan `kemasan` (sak atau jeriken). Per produk × bahan:
- bahan segar mengikuti massa masuk: input produksi (kg masuk rantai tahap pertama, K-21) × kg bahan segar per kg masuk tahap pertama × (1 − porsi proses ulang produk itu; kosong di paket ini);
- kemasan mengikuti barang jadi: volume produksi × kemasan per kg barang jadi. Kemasan per kg = (1 + persen sak rusak dan kemasan terbuang) ÷ isi bersih per sak (kg). Bila isi per sak kosong atau nol, kemasan per kg = 0.

Pemakaian rencana = hasil di atas × (1 + selisih pemakaian bahan itu). Pemakaian per bahan = jumlah atas produk.
Input: L3.PRD12.RESEP_BAHAN (mengisi L2.E3.RESEP_MASUK untuk bahan segar), L3.PRD12.ISI_SAK dan L3.PRD12.SAK_RUSAK (menghasilkan L2.E3.RESEP_KELUAR untuk kemasan), L2.E3.RESEP_MASUK dan L2.E3.RESEP_KELUAR (sel lain; kosong), L2.E3.REWORK_PCT (kosong), L2.E3.SELISIH_PAKAI.

**K-26 Pembelian bahan.** Per bahan:
- Target stok akhir (satuan) = pemakaian bahan itu bulan berikut (K-03) × hari stok bahan ÷ hari kalender bulan itu.
- Pembelian (satuan) = max(0; pemakaian + target stok akhir − stok awal). Pembelian (Rp) = pembelian satuan × harga bahan.
- Harga bahan = (harga rupiah + harga USD × kurs) ÷ (1 − persen rafaksi) × (1 + skenario bahan). Bila rafaksi 100%, harga = 0. Rafaksi adalah potongan berat atau mutu: harga per kg bersih naik sebesar pembagi sisa berat. Untuk bahan segar, harga rupiah adalah harga per kg dibayar (berubah per bulan) dan rafaksi berlaku; untuk kemasan, harga rupiah adalah harga per sak dan rafaksi kosong. Satu harga bahan segar dan satu harga kemasan berlaku untuk semua produk. Harga tanpa PPN dan tidak diindeks inflasi.
Input: L2.E3.DIO_BAHAN, L3.PRD12.HARGA_BAHAN_L3 (mengisi L2.E3.HARGA_LOKAL untuk bahan segar), L3.PRD12.HARGA_KEMASAN (mengisi L2.E3.HARGA_LOKAL untuk kemasan), L3.PRD12.RAFAKSI (mengisi L2.E3.REFAKSI_PCT untuk bahan segar), L2.E3.HARGA_LOKAL dan L2.E3.REFAKSI_PCT (sel lain; kosong), L2.E3.HARGA_USD (kosong), L1.1.KURS.
Saldo awal: L2.E3.STOK_UNIT dan L2.E3.SALDO_BAHAN per bahan.

**K-27 Metode biaya bahan: rata-rata tertimbang bulanan.** Harga rata-rata bulan itu = (saldo Rp awal + pembelian Rp) ÷ (stok satuan awal + pembelian satuan); nol bila penyebutnya nol. Pemakaian Rp = pemakaian satuan × harga rata-rata. Saldo akhir Rp = saldo awal + pembelian − pemakaian. Biaya bahan per produk = pemakaian produk itu × harga rata-rata bahan.

**K-28 Energi proses.** Dibebankan langsung ke produk sebagai biaya variabel, tidak lewat pool: kg **masuk** tahap × pemakaian energi per kg masuk × harga energi × indeks inflasi × (1 + skenario energi), dijumlah atas tahap dan jenis energi. Pasangan yang diisi:

| Jenis energi | Tahap | Sumber pemakaian per kg masuk |
|---|---|---|
| air proses (m³) | persiapan bahan | air proses per kg masuk persiapan |
| listrik (kWh) | ekstraksi atau pengepresan | listrik proses per kg masuk ekstraksi |
| bahan bakar pengering | pengeringan | bahan bakar pengering per kg masuk |
| listrik (kWh) | pengeringan, sortasi dan kemas | sel engine per produk × tahap |

Energi proses ikut overhead pabrik tunai: masuk akrual (K-66), dasar PPN masukan (K-81), dan utang lain-lain (K-92).
Input: L3.PRD12.AIR_PROSES_KG, L3.PRD12.LISTRIK_PROSES, L3.PRD12.BBM_KERING (mengisi L2.E3.ENERGI_UNIT di tahapnya; jangan mengisi sel itu), L2.E3.ENERGI_UNIT (hanya listrik di pengeringan dan sortasi dan kemas), L3.PRD12.HARGA_ENERGI_L3 (mengisi L2.E3.HARGA_ENERGI).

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

Porsi biaya bersama = 1 (100%) karena paket hanya berisi satu engine. Aset hak guna gudang barang jadi bertujuan PABRIK, jadi penyusutannya masuk pool 3.
Input: L2.E3.POOL_LISTRIK_DASAR, L2.E3.POOL_AIR_DASAR, L2.E3.POOL_PEML_MESIN_DASAR, L2.E3.POOL_PEML_BANG_DASAR, L2.E3.POOL_RT_PABRIK_DASAR, L2.E3.POOL_MUTU_DASAR, L2.E3.POOL_ASURANSI_PABRIK_DASAR, L2.E3.LUAS_PRODUK, L2.E3.PORSI_BERSAMA (= 1).

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 boleh punya tarif per jam mesin, pada harga awal. Bagian mengikuti kegiatan pool itu = tarif × jumlah jam mesin semua produk bulan itu (K-22) × indeks inflasi, dan untuk listrik juga × (1 + skenario energi). Tarif kosong berarti bagian ini nol. Di paket ini ketiga tarif diisi.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk overhead pabrik tunai, dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke produk menurut porsi jam mesin produk terhadap jumlah jam mesin semua produk, seluruhnya variabel, tanpa faktor serap. Ia menambah overhead per produk (K-34).
Input: L2.E3.POOL_LISTRIK_TARIF, L2.E3.POOL_AIR_TARIF, L2.E3.POOL_PEML_MESIN_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (untuk pool 4–6: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap (termasuk pool bersifat SEMI yang porsinya kosong).
Input: L2.E3.POOL_VAR_PCT.

**K-31 Kapasitas normal dan beban kapasitas menganggur (PSAK 202).** Faktor serap = min(1; utilisasi penentu (K-22) ÷ utilisasi kapasitas normal). Bagian tetap yang diserap ke produk = bagian tetap × faktor serap. Bagian tetap yang tidak terserap langsung dibebankan sebagai "Beban kapasitas menganggur" di beban pokok penjualan bulan itu, tidak masuk persediaan.
Input: L3.PRD12.KAP_NORMAL_L3 (mengisi L2.E3.KAP_NORMAL; jangan mengisi L2.E3.KAP_NORMAL).

**K-32 Urutan dan cara alokasi overhead.**
1. Kumpulkan sepuluh pool (K-29; untuk pool 4–6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke produk menurut porsi basis produk itu terhadap jumlah basis semua produk: jam orang per produk, jam mesin per produk, luas per produk, atau kg barang jadi (volume produksi) per produk. Bila jumlah basis suatu pool nol, bagian variabel dan tetap terserap pool itu tidak dialokasikan dan ikut masuk beban kapasitas menganggur.
5. Tambahkan bagian mengikuti kegiatan per produk (K-29a).

Tidak ada alokasi bertahap antarpool. Energi proses dan upah langsung tidak masuk pool.

**K-33 Upah langsung.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan, upah harian dan borongan termasuk biaya shift tambahan, THR, bonus, BPJS) × porsi biaya bersama dialokasikan ke produk menurut porsi jam orang produk (semua tahap) terhadap jumlah jam orang semua produk. Tidak ada penelusuran langsung per tahap, dan tidak terkena faktor serap.
Upah harian dan borongan sendiri dihitung di K-52 dari basis upah tiap tahap.
Input: L2.E3.BASIS_UPAH, L2.E3.TARIF_BORONG, L2.E3.TARIF_BORONG_PRODUK, L1.9.TARIF_JAM_HARIAN, L3.PRD12.JAM_ORANG_TAHAP.

**K-34 Biaya produksi dan barang dalam proses.** Biaya produksi produk bulan itu = biaya bahan (bahan segar + kemasan, K-27) + upah langsung (K-33) + energi proses (K-28) + overhead per produk (alokasi pool + bagian mengikuti kegiatan) − kredit produk ikutan (K-23a). Saldo akhir barang dalam proses (Rp) = biaya produksi bulan itu × hari WIP produk ÷ hari kalender bulan itu. WIP tidak dilacak dalam kg. Biaya selesai = biaya produksi + WIP awal − WIP akhir. Jumlah upah langsung, energi proses, dan overhead per produk disebut **biaya konversi**; di TB jumlah ini dicatat sebagai pengurang beban di akun BIAYA_DISERAP (bagian O, "Isi akun TB laba rugi"). Pencatatan itu tidak mengubah biaya produksi.
Input: L2.E3.HARI_WIP.
Saldo awal: L2.E3.SALDO_WIP per produk.

**K-35 Barang jadi: rata-rata tertimbang bulanan.** Biaya per kg = (saldo barang jadi awal Rp + biaya selesai) ÷ (stok barang jadi awal + volume produksi); nol bila penyebutnya nol. Beban pokok produk = volume jual (dikirim, semua kanal) × biaya per kg. Susut opname = kg dihapus × biaya per kg, dibebankan ke "Beban pokok – afkir dan kedaluwarsa" (susut persediaan). Saldo akhir = saldo awal + biaya selesai − beban pokok − susut opname.
Saldo awal: L2.E3.SALDO_JADI per produk.

**K-36 Varians produksi.** Pada bulan BP varians nol, dan biaya selesai tidak dikoreksi.
Input: L2.E3.COGM_GL, L2.E3.COGM_KARTU, L2.E3.PAKAI_GL, L2.E3.SUSUT_UKUR (kosong pada bulan BP).

**K-37 Beban pokok penjualan di laporan.** Jumlah beban pokok semua produk + beban kapasitas menganggur + susut opname barang jadi + beban pokok produk ikutan terjual (K-23b) + varians (nol) + pos blok yang tidak dipakai (nol, K-17).

---

