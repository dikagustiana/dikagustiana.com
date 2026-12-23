# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-12 (pengolahan hasil tani: empat produk dari satu bahan segar, empat tahap, produk ikutan)

Paket: lapis 1 umum, engine E3 (konversi rendemen: bahan masuk, rute dan rendemen per tahap, produk ikutan), lapis khusus PRD-12.
Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, dan BP-SKEMA §1–§3.

Dokumen ini menjelaskan cara templat **dimaksudkan** menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03 dan PRD-01; kebijakan yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, dan untuk yang bertanda itu jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus engine E3 dan PRD-12. Masukan (`masukan/`) sudah ditetapkan; bagian P menjelaskan anggota dimensinya.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan produk, bahan segar, dan produk ikutan adalah kg; satuan kemasan adalah sak (atau jeriken); energi dalam satuannya masing-masing (kWh, m³, satuan bahan bakar). Kg, sak, shift sebelum dibulatkan, dan jam boleh pecahan. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga jual, harga bahan, dan tarif jasa adalah harga **tanpa PPN**.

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
- Tidak diindeks (nilai nominal bulan itu): harga jual, harga bahan segar dan kemasan, harga jual produk ikutan, ongkos kirim per kg, listing, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume jual (SKEN_VOL); harga jual daftar dan harga jual produk ikutan (SKEN_HARGA); harga bahan (SKEN_BAHAN); harga energi proses dan pool listrik pabrik, baik bagian dasar maupun bagian bertarif (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, tarif borongan, dan biaya per shift tambahan (SKEN_UPAH).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09 Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD dikonversi dengan kurs bulan itu. Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada skenario dasar seluruhnya kosong.
Input: L1.1.KURS, L2.E3.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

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


## F. Beban penjualan

**K-40† Pengiriman.** Volume jual (kg dikirim, sebelum retur, semua produk, K-10) per kanal × ongkos kirim per kg kanal itu. Produk ikutan tidak menanggung ongkos kirim. Tidak diindeks. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.KIRIM_UNIT.

**K-41 Komisi.** Pendapatan neto kanal × persen komisi kanal itu. Dibayar tunai di bulan yang sama, tanpa PPN masukan dan tanpa utang.
Input: L1.8.KOMISI_PCT.

**K-42 Promosi.** Dasar promosi × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.PROMOSI_DASAR.

**K-43 Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Pengiriman + komisi + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL + beban kerugian piutang (K-90) + beban olah dan jual produk ikutan (K-15). Beban olah dan jual produk ikutan kena PPN masukan dan masuk utang lain-lain. Tidak ada biaya retur.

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

**K-50 Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG, TIDAK_LANGSUNG, STAF_PABRIK, JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di PRD-12). Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = (jam orang di tahap berbasis JAM × tarif jam harian + kg keluar bagus tahap berbasis BORONG × tarif borongan tahap itu + kg keluar bagus tahap berbasis BORONG × selisih tarif borongan produk) × indeks upah × (1 + skenario upah), **ditambah biaya shift tambahan (K-22a)**.
- Jam orang dan kg keluar mengikuti K-21 dan K-22 (tahap yang tidak dilalui produk menyumbang nol). Kg keluar bagus tahap terakhir sama dengan volume produksi.
- Selisih tarif borongan produk = tarif borongan produk di tahap itu − tarif borongan tahap; kosong berarti tanpa selisih (kosong di paket ini).
- Di paket ini: persiapan bahan dan pengeringan berbasis JAM, sortasi dan kemas berbasis BORONG, ekstraksi atau pengepresan berbasis BULANAN. Tahap BULANAN tidak menimbulkan upah harian; pekerjanya dibayar lewat gaji bulanan kelompok LANGSUNG.
Input: L2.E3.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN, L2.E3.TARIF_BORONG, L2.E3.TARIF_BORONG_PRODUK (kosong).

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok. Pada bulan pembayaran THR (nomor bulan kalender 1–12), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54 Bonus.** Sama dengan THR, memakai faktor bonus dan bulan bonus.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55 BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas. Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur. Iuran bagian karyawan dan potongan PPh 21 tidak dimodelkan terpisah. Iuran atas pekerja harian dan borongan tidak dihitung (lingkup model).
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan borongan bulan itu, untuk LANGSUNG termasuk biaya shift tambahan K-22a) × hari gaji belum dibayar ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum (tidak dialokasi ke pabrik) dan bersifat nonkas. Pembayaran pesangon mengurangi liabilitas dan kas. Pengukuran kembali (positif = liabilitas naik) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian/borongan (termasuk biaya shift tambahan, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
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

**K-64 Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka. Aset hak guna awal sama besar.
- Pada bulan mulai: aset hak guna dan liabilitas bertambah sebesar nilai itu, pembayaran pertama langsung mengurangi liabilitas, dan bunga bulan itu nol.
- Bulan berikutnya: bunga = saldo liabilitas akhir bulan lalu × tarif ÷ 12; liabilitas akhir = awal + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa, dengan tujuan yang sama seperti K-62.
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka biaya dibayar di muka diamortisasi rata selama sisa masa saldo pembuka (kosong berarti sama dengan masa manfaat yang diisi), mulai Januari, sampai habis; cicilan ini ditambahkan ke amortisasi bulan itu. Pembayaran sebelum Januari tidak diamortisasi lagi di luar saldo pembuka itu.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.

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

**K-80† PPN keluaran.** Terutang pada bulan penjualan. Dasar = pendapatan neto per kanal (setelah potongan, klaim, retur) × porsi kena PPN kanal itu, ditambah penjualan produk ikutan (K-15, seluruhnya kena PPN). Kanal ekspor berporsi nol. PPN keluaran = dasar × tarif PPN.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bahan (bahan segar dan kemasan, K-26) + dasar pembelian non-bahan + belanja modal. Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead pabrik tunai (pool 4–10) + energi proses + pengiriman + promosi + listing + beban olah dan jual produk ikutan (K-15). Overhead pabrik tunai mencakup bagian dasar dan bagian bertarif pool 4–6 (K-29a). PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan. Satu porsi berlaku untuk semua jenis pembelian.

Tidak masuk dasar PPN masukan: gaji, upah, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96).

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Jadi beban bulanan bisa negatif bila laba kumulatif turun. Koreksi fiskal positif menambah penghasilan kena pajak. Rugi fiskal awal adalah angka tetap untuk setahun.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96); tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi. Di paket ini kosong (nol).
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86 PPh final.** Tidak ada penghasilan final di PRD-12 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = pendapatan neto kanal bulan itu × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Piutang termasuk PPN (kanal ekspor tanpa PPN karena porsinya nol); penjualan produk ikutan tidak menimbulkan piutang. Cadangan kerugian kanal = saldo piutang kanal × persen cadangan. Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (disajikan di beban penjualan). Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91† Utang usaha bahan.** Saldo = pembelian bahan bulan itu (bahan segar dan kemasan) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92 Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.

**K-93 Uang muka.** Uang muka pelanggan (per kanal) dan uang muka pemasok diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Uang muka pelanggan tidak dikenai PPN dalam model.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Persediaan = saldo bahan (bahan segar dan kemasan) + barang dalam proses + barang jadi (semua produk) + persediaan produk ikutan (K-23b), dikurangi cadangan penurunan nilai (nol).

**K-95† Aset modal kerja.** (Piutang dana talangan tidak dipakai di PRD-12; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Piutang usaha bruto − cadangan kerugian piutang + persediaan + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (bila saldo PPh final negatif; nol di paket ini) + aset operasi lain engine (nol, K-17). **PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96).

**K-96† Liabilitas modal kerja.** Utang usaha bahan + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (bila positif; nol) + provisi + liabilitas operasi lain engine (nol, K-17). Saldo PPN atau PPh yang lebih bayar masuk sebagai angka negatif dan mengurangi pos ini.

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
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap + aset dalam penyelesaian + aset hak guna + saldo pajak tangguhan neto (**bertanda**, K-85; saldo negatif mengurangi jumlah aset) + aset tetap engine, investasi, kas dibatasi, dan nilai wajar derivatif (semuanya nol di paket ini).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103 Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset
  - − kenaikan aset modal kerja (K-95, termasuk persediaan, piutang neto, biaya dibayar di muka, pajak dibayar di muka)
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

## O. Engine dan lapis khusus PRD-12 yang tidak memengaruhi laporan
Pos berikut adalah memo, cek, atau subtotal ulang dan tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`:
- **Kapasitas dan orang (engine):** kapasitas input per bulan shift dasar = jam tersedia (K-20) × kapasitas input per jam per lini; kapasitas termasuk shift tambahan = jam tersedia termasuk shift tambahan (K-22a) × kapasitas per jam, dan cek kapasitas input (negatif bila kg masuk semua produk melebihinya); cek jam mesin terhadap jam tersedia termasuk shift tambahan; kebutuhan operator = operator per lini × lini × shift dasar; jam orang tersedia (shift dasar, dan termasuk operator shift tambahan) dan cek jam orang; tahap penentu (nama tahap dengan utilisasi tertinggi); cek jumlah orang LANGSUNG + pekerja harian terhadap kebutuhan operator (L1).
- **Massa dan biaya (engine):** susut tak terpakai per tahap (K-21 butir 5), cek rendemen dan produk ikutan tidak melebihi kg masuk, neraca massa per tahap dan sepanjang rantai lawan susut terukur, cek kredit produk ikutan sama dengan nilai persediaan ikutan, cek mutasi bahan, barang jadi, dan produk ikutan (saldo Rp = kg × rata-rata), cek alokasi overhead habis, upah variabel per produk dan overhead variabel per produk, bagian variabel beban pokok, harga bersih per kg, laba kotor per kg dan margin per produk, serta ekspor kebutuhan operator dan pekerja harian.
- **Lapis khusus PRD-12:** loss ekstraksi dan rendemen ekstraksi dan pengeringan sebagai angka tersendiri (dipakai K-21), harga bahan bersih per kg (cermin harga bahan segar sesudah rafaksi, K-26), kemasan per kg (dipakai K-24), analisis per kg barang jadi (harga jual bersih, biaya per kg dan biaya per kg per grade yang sama dengan biaya rata-rata barang jadi K-35, margin, biaya bahan per kg termasuk kemasan, upah langsung dan kemasan per kg, energi per kg, kredit produk samping per kg, biaya per kg produk kering), rendemen kumulatif bahan ke barang jadi (volume produksi ÷ input produksi), modal kerja persediaan jadi menurut hari stok, dan peta FSLI (persediaan bahan dikurangi utang bahan, upah langsung, BDP, energi, barang jadi, persediaan dan penjualan produk samping, susut persediaan, pendapatan usaha, overhead ditambah energi). Komponen per kg tidak dijumlahkan menjadi biaya per kg (kemasan terhitung dua kali dan overhead tidak punya baris sendiri).
- **Analisis lapis umum:** biaya variabel, kontribusi, titik impas, DOL, dan margin keamanan (lapis umum bagian 7).

Pembanding aktual (bahan diterima dan kg dibayar sesudah rafaksi, lot dan restan menunggu, sak terisi, bahan olah, produk utama, produk samping, kulit, air menguap, dan loss per lot, opname barang jadi, susut terukur per tahap, pemakaian bahan dan biaya produksi menurut buku besar dan kartu biaya) kosong pada bulan BP. Cek yang merujuknya (lot, terima, kg dibayar, sak, opname, neraca massa lot, kadar, biaya transfer, neraca massa engine, susut terukur, pemakaian GL) dan rasio loss tak terjelaskan (dijaga: nol bila bahan olah kosong) tidak dinilai.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L3.PRD12.TERIMA_AKTUAL, L3.PRD12.DIBAYAR_AKTUAL, L3.PRD12.LOT_AKTUAL, L3.PRD12.RESTAN_AKTUAL, L3.PRD12.SAK_AKTUAL, L3.PRD12.BAHAN_AKTUAL, L3.PRD12.UTAMA_AKTUAL, L3.PRD12.SAMPING_AKTUAL, L3.PRD12.KULIT_AKTUAL, L3.PRD12.AIR_AKTUAL, L3.PRD12.LOSS_AKTUAL, L3.PRD12.OPNAME_AKTUAL, L2.E3.SUSUT_UKUR, L2.E3.PAKAI_GL, L2.E3.COGM_KARTU, L2.E3.COGM_GL.

### Isi akun TB laba rugi
Saldo akun laba rugi di `tb_akhir.csv` (kunci `AKUN:<akun>`) = jumlah **kumulatif sejak Januari 2027** sampai bulan itu dari arus bulanan di bawah; tidak ada saldo pembuka akun laba rugi. Tanda: debit positif, kredit negatif. Akun beban dan akun pengurang pendapatan (potongan, klaim, retur) bersaldo debit; akun pendapatan dan akun pengurang beban bersaldo kredit (angka negatif). Biaya yang masuk biaya produksi (gaji, upah, BPJS, penyusutan, overhead, energi) dicatat penuh di akun menurut sifatnya. Bagian yang dibebankan ke produk dikeluarkan lagi dari beban lewat akun pengurang beban BIAYA_DISERAP, lalu kembali menjadi beban lewat HPP saat barang terjual atau AFKIR saat dihapus. Jadi biaya konversi **tidak** terhitung dua kali. Bahan tidak punya akun laba rugi sendiri; biayanya muncul lewat HPP.

| Akun | Arus bulanan yang dijumlah |
|---|---|
| PENJUALAN | − pendapatan kotor semua produk dan kanal (K-10) |
| POTONGAN, KLAIM, RETUR | K-11, K-12, K-13 |
| PDPT_SAMPINGAN | − penjualan produk ikutan (K-15) |
| HPP | beban pokok keempat produk (K-35), tanpa kapasitas menganggur, susut opname, dan produk ikutan |
| AFKIR | susut opname barang jadi (K-35) |
| HPP_IKUTAN | beban pokok produk ikutan terjual (K-23b) |
| IDLE | beban kapasitas menganggur (K-31); akun reklasifikasi tanpa akun lawan, lihat hubungan kontrol di bawah |
| BIAYA_DISERAP | biaya konversi (K-34) semua produk bulan itu, bertanda **negatif**: − (upah langsung yang dibebankan ke produk, K-33 + energi proses, K-28 + overhead per produk, yaitu alokasi sepuluh pool ditambah bagian mengikuti kegiatan, K-32 dan K-29a). **Tidak termasuk** bahan, beban kapasitas menganggur, WIP awal atau akhir, dan kredit produk ikutan (kredit tidak mengurangi angka ini) |
| ENERGI | energi proses semua produk, tahap, dan jenis (K-28), bukan hanya bagian yang terjual |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | pool 4, 5, 6: bagian dasar ditambah bagian mengikuti kegiatan (K-29, K-29a) |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | pool 7 sampai 10 (K-29) |
| GAJI_POKOK | gaji bulanan termasuk lembur, semua kelompok (K-51) |
| UPAH_HARIAN | upah harian dan borongan LANGSUNG termasuk biaya shift tambahan (K-52) |
| THR, BONUS | akrual THR dan bonus semua kelompok (K-53, K-54), bukan pembayarannya |
| BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | iuran perusahaan per program, semua kelompok (K-55) |
| IMBALAN | beban imbalan kerja (K-57) |
| PENY, PENY_ROU | penyusutan aset tetap (K-62) dan aset hak guna (K-64), semua tujuan |
| KIRIM, KOMISI, PROMOSI, LISTING | K-40, K-41, K-42, K-43 |
| CKPN_BEBAN | beban kerugian piutang (K-90) |
| JUAL_KHUSUS | beban olah dan jual produk ikutan (K-15) |
| GA_ (14 akun) | beban umum tunai per pos (K-45) |
| AMORT_PREPAID | amortisasi biaya dibayar di muka (K-65) |
| LABA_JUAL_ASET | − laba pelepasan aset tetap (K-63); rugi tampil positif |
| LAIN_LAIN | − pendapatan (beban) lain-lain (K-100) |
| BUNGA_BANK, BUNGA_SEWA | bunga pinjaman (K-70, K-71) dan bunga sewa (K-64) |
| PDPT_BUNGA | − pendapatan bunga |
| PAJAK_KINI | beban pajak kini bulanan (K-83) |
| akun laba rugi lain | nol di masukan ini |

**Tentang BIAYA_DISERAP.** Akun ini pengurang beban, bersaldo kredit (ditulis negatif), kumulatif sejak Januari 2027, tanpa saldo pembuka. Nilainya mengikuti **produksi** bulan itu, bukan penjualan. Jumlah sebulan juga sama dengan biaya SDM kelompok LANGSUNG (K-58, kali porsi biaya bersama) + energi proses + jumlah biaya sepuluh pool (bagian dasar dan bagian mengikuti kegiatan) − beban kapasitas menganggur, sehingga bisa diperiksa dari dua arah.

**Hubungan kontrol TB** (berlaku tiap akhir bulan):
- Jumlah semua akun neraca = nol. Saldo laba di neraca sudah memuat laba bersih sampai bulan itu, jadi akun laba rugi tidak ikut dijumlah di sini.
- Jumlah semua akun laba rugi + laba bersih kumulatif sejak Januari = saldo akun IDLE. IDLE satu-satunya akun reklasifikasi tanpa akun lawan di paket ini: biaya tetap yang tidak terserap sudah ada di akun gaji, penyusutan, dan overhead, lalu dicatat sekali lagi di IDLE. Dengan kata lain, jumlah akun laba rugi **selain IDLE** = minus laba bersih kumulatif.
- HPP + AFKIR + HPP_IKUTAN = pemakaian bahan kumulatif (K-27) + biaya konversi kumulatif (kebalikan tanda BIAYA_DISERAP) − kenaikan saldo barang dalam proses, barang jadi, dan persediaan produk ikutan sejak saldo pembuka (varians nol di bulan BP). Jadi selisih antara biaya konversi yang diserap dan bagiannya di beban pokok adalah perubahan persediaan.

Dua akun dari blok hak ambil-atau-bayar bahan, K3_HAK_BAHAN (uang muka, akun neraca) dan K3_BEBAN_HAK_BAHAN (beban pokok), bernilai nol karena blok itu kosong di paket ini (K-17).

---

## P. Anggota dimensi dan pembagi pada masukan ini

Masukan (`masukan/`) sudah ditetapkan dan tidak diubah. Bagian ini menjelaskan isinya supaya kebijakan di atas bisa dipakai menghitung.

**(a) Dimensi, anggota, dan atribut yang dipakai masukan.** Anggota engine ditulis di `anggota.csv` dengan lingkup `E3`; daftar ini mengisi L2.E3.PRODUK, L2.E3.KANAL, L2.E3.STASIUN, L2.E3.BAHAN, L2.E3.IKUTAN, L2.E3.JENIS_ENERGI, L2.E3.POOL dan menggantikan daftar di L3.PRD12.PRODUK, L3.PRD12.KANAL, L3.PRD12.STASIUN, L3.PRD12.BAHAN, L3.PRD12.IKUTAN, L3.PRD12.JENIS_ENERGI.
- produk `p` (satuan kg): `produk pati`, `produk minyak kasar`, `produk jagung olahan`, `produk kacang olahan`. Pati, jagung olahan, dan kacang olahan dikemas dalam sak 25 kg, minyak kasar dalam jeriken 20 kg (isi per sak, K-24).
- kanal `c`: `pabrik pengguna`, `distributor`, `ekspor`. Kanal ini juga kanal lapis umum (piutang, cadangan kerugian, porsi kena PPN, komisi, ongkos kirim, listing). `ekspor` berporsi kena PPN nol (tanpa PPN keluaran dan piutang tanpa PPN); dua kanal lain berporsi 1.
- tahap `s`, **berurutan dari hulu** (urutan menentukan K-21): `persiapan bahan`, `ekstraksi atau pengepresan`, `pengeringan`, `sortasi dan kemas`. Atribut basis upah (L2.E3.BASIS_UPAH) di `anggota.csv` dan di `isian.csv` (sama): `persiapan bahan` = JAM, `ekstraksi atau pengepresan` = BULANAN, `pengeringan` = JAM, `sortasi dan kemas` = BORONG (K-52).
- rute: L2.E3.TIDAK_LEWAT = `YA` hanya untuk `produk minyak kasar` × `pengeringan` (K-21).
- bahan `m`: `bahan segar` (kg; satu bahan dan satu harga untuk keempat produk), `kemasan` (sak atau jeriken; satu harga).
- produk ikutan `b`: `ampas dan onggok`, `bungkil`, `kulit dan kotoran`, `grade bawah` (K-23a).
- energi `j`: `bahan bakar pengering`, `listrik`, `air proses` (K-28).
- pool `g`, **berurutan seperti tabel K-29**: `SDM tidak langsung`, `staf pabrik`, `penyusutan pabrik`, `listrik pabrik`, `air dan utilitas`, `pemeliharaan mesin`, `pemeliharaan bangunan`, `rumah tangga pabrik`, `mutu dan sanitasi`, `asuransi pabrik`. Porsi variabel pool (K-30) diisi menurut nama ini: SDM tidak langsung, listrik pabrik, air dan utilitas, pemeliharaan mesin, dan mutu dan sanitasi; pool lain kosong (seluruhnya tetap).
- lapis umum: kelompok SDM `k` = `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM`; tujuan `u` = `PABRIK`, `JUAL`, `UMUM`; departemen `d` = `keuangan dan umum`; aset `a` dengan atribut tujuan (L1.11.TUJUAN): `lini ekstraksi dan pengepresan` (PABRIK, aset lama), `pengering bahan bakar baru` (PABRIK, aset dalam penyelesaian yang siap pakai Februari), `kendaraan distribusi` (JUAL, dilepas Maret), `peralatan kantor` (UMUM); sewa `l` = `gudang barang jadi` dengan atribut tujuan sewa PABRIK (mulai Februari); fasilitas `f` dengan atribut jenis: `kredit investasi` (BERJANGKA), `rekening koran` (REVOLVER).
- Nama kelompok, tujuan, dan jenis fasilitas wajib persis karena dirujuk rumus.

**(b) Pembagi yang bisa nol pada masukan ini dan perlakuannya.**
- Kg masuk pengeringan minyak kasar nol (rute). Tidak ada pos yang membagi dengan angka ini kecuali memo biaya per kg produk kering, yang bernilai nol untuk minyak kasar.
- Rendemen ekstraksi memakai kadar sebagai pembagi loss; kadar diisi untuk keempat produk, sehingga tidak ada bagi nol. Bila kadar suatu produk yang melalui ekstraksi kosong, rendemen nol dan kg masuk tahap hulu tidak terhitung (galat), bukan nol.
- Isi per sak diisi untuk keempat produk; bila kosong, kemasan per kg = 0 (dijaga, K-24).
- Rafaksi 4% (bukan 100%), jadi pembagi harga bahan segar tidak nol; rafaksi kemasan kosong berarti pembagi 1.
- Pembagi yang tidak dijaga dan bukan nol pada masukan ini: hasil kali rendemen efektif hilir (K-21), jumlah jam orang semua produk (upah langsung, K-33), utilisasi kapasitas normal 85% (K-31), dan jumlah biaya produksi semua produk (pembagian varians, nol di bulan BP).
- Pembagi yang dijaga (hasil nol bila pembagi nol) dan bukan nol pada masukan ini: jam tersedia (utilisasi), jam per shift (shift tambahan), jumlah basis tiap pool dan jumlah jam mesin (alokasi), stok awal + pembelian (harga rata-rata bahan), stok awal + produksi (biaya per kg barang jadi), stok awal + terbentuk (nilai rata-rata produk ikutan), dan volume jual per produk (harga bersih per kg, memo).
- Pembagi pos memo lapis khusus yang dijaga: volume produksi (analisis per kg), input produksi (rendemen kumulatif), kg keluar pengeringan (biaya per kg produk kering), dan bahan olah aktual (rasio loss tak terjelaskan, nol di bulan BP).
