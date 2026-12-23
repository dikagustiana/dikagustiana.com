## B. Kanal, volume, dan pendapatan

Paket ini memakai dua engine dalam satu entitas perkebunan sawit:
- **Engine PKS (E3)**, pengolahan TBS menjadi CPO. Kanal miliknya `kilang dan pembeli domestik` dan `pembeli ekspor`. Nomor kebijakannya K-10 sampai K-37.
- **Engine kebun (E4)**, blok tanaman sawit. Kanal miliknya `PKS sendiri` dan `pabrik kelapa sawit pihak ketiga`. Nomor kebijakannya K-110 sampai K-137.

TBS kebun yang dijual ke kanal `PKS sendiri` adalah transfer ke PKS dengan harga sama dengan biaya per kg TBS, lalu dieliminasi. Aliran antar-engine (penjualan internal, biaya bersama, eliminasi, dan lingkup kanal) ada di K-140 sampai K-143. Lapis umum memakai keempat kanal sekaligus (K-140). Kalimat "per kanal" di bagian engine hanya berlaku untuk kanal milik engine itu; tiap engine hanya mendaftar kanalnya sendiri.

**Urutan hitung yang disarankan untuk satu bulan.**
1. PKS: volume jual dan rencana produksi CPO, alur massa, jam, dan produk ikutan terbentuk (K-10, K-20 sampai K-23b). Ini tidak bergantung pada harga.
2. Kebun: pokok, pokok-hari, janjang, jam orang, jam kurang, dan tarif borongan (K-118 sampai K-123b).
3. Upah harian dan borongan kedua engine (K-52), lalu biaya SDM per kelompok (K-58) dan penyusutan (K-62, K-64).
4. Kebun: bahan, pool, biaya blok, aset biologis, persediaan TBS, dan biaya per kg TBS (K-124 sampai K-137), lalu penjualan TBS (K-110 sampai K-113).
5. PKS: harga bahan (memakai biaya per kg TBS kebun dari langkah 4), bahan, pool, biaya produksi, barang jadi, dan penjualan (K-24 sampai K-37, K-10 sampai K-15).
6. Lapis umum (bagian F sampai N).

### B.1 Engine PKS (E3)

Satuan volume E3 adalah **kg**. Objek biaya E3 adalah produk `p`; di paket ini hanya satu produk, **CPO**. Karena itu semua alokasi "ke produk" di E3 jatuh seluruhnya ke CPO selama basisnya tidak nol.

**K-10 Volume jual dan pendapatan kotor CPO.** Per kanal (`kilang dan pembeli domestik`, `pembeli ekspor`):
- Volume jual = volume isian bulan itu × (1 + skenario volume).
- Harga setelah skenario = harga isian bulan itu × (1 + skenario harga). Harga per kg, tanpa PPN, tidak diindeks.
- Pendapatan kotor = volume jual × harga setelah skenario. Pendapatan diakui pada bulan CPO diserahkan. Tidak ada kontrak menurut progres, pendapatan diterima di muka, atau konsinyasi.

Pada masukan ini pengapalan ekspor Februari kecil, sehingga stok CPO naik di Februari (K-23).
Input: L3.PRD09.VOL_JUAL_CPO (mengisi L2.E3.VOL_JUAL), L3.PRD09.HARGA_CPO (mengisi L2.E3.HARGA). Jangan mengisi L2.E3.VOL_JUAL dan L2.E3.HARGA.

**K-11 Potongan mutu (FFA).** Potongan = pendapatan kotor × persen potongan kanal itu (0,5% domestik, 1% ekspor). Potongan mengurangi pendapatan, dasar piutang, dan dasar PPN.
Input: L3.PRD09.POTONGAN_FFA (mengisi L2.E3.DISKON_PCT; jangan mengisi L2.E3.DISKON_PCT).

**K-12 Klaim pelanggan.** Klaim = pendapatan kotor × persen klaim. Dasarnya pendapatan **kotor**, bukan sesudah potongan. Di masukan ini hanya kanal ekspor (0,2%), diisi langsung di engine. Klaim mengurangi pendapatan pada bulan penjualan.
Input: L2.E3.KLAIM_PCT.

**K-13 Retur.** Retur = (pendapatan kotor − potongan) × persen retur. Kosong di masukan ini (nol). Bila diisi: barang retur dianggap rusak dan tidak kembali ke persediaan, dan beban pokok tetap dihitung dari volume yang dikirim.
Input: L2.E3.RETUR_PCT (kosong).

**K-14 Pendapatan neto CPO.** Per kanal = kotor − potongan − klaim − retur. Porsi penjualan internal kedua kanal E3 kosong, jadi dasar piutang dan dasar PPN keluaran per kanal E3 = pendapatan neto kanal itu. Angka per kanal ini juga dasar komisi lapis umum (K-41).
Input: L2.E3.PORSI_INTERNAL (kosong).

**K-15 Penjualan produk ikutan.** Tiga produk ikutan (`tandan kosong`, `inti sawit`, `cangkang`) terbentuk di proses (K-23a) dan dijual dari persediaannya (K-23b).
- Pendapatan produk ikutan = kg terjual × harga jual produk ikutan × (1 + skenario harga). Disajikan sebagai bagian pendapatan bersih ("penjualan produk sampingan"), dianggap tunai (tanpa piutang), tidak masuk kanal mana pun, dan dikenai PPN keluaran penuh pada tarif umum (tanpa porsi kena PPN kanal, K-80).
- Beban olah dan jual produk ikutan = pendapatan produk ikutan × persen biaya olah dan jual jenis itu. Beban ini disajikan di beban penjualan (K-44), kena PPN masukan, dan masuk utang lain-lain, tetapi **tidak** masuk akrual.

Harga produk ikutan per kg tetap sepanjang horizon.
Input: L3.PRD09.HARGA_IKUTAN_L3 (mengisi L2.E3.HARGA_IKUTAN), L3.PRD09.BIAYA_JUAL_IKUTAN (mengisi L2.E3.BIAYA_IKUTAN_PCT). Jangan mengisi kedua baris L2 itu.

**K-16 Pendapatan total.** Pendapatan bersih di laporan dibentuk di K-142: jumlah pendapatan neto semua kanal kedua engine + penjualan produk ikutan − penjualan internal TBS.

**K-17 Blok E3 yang tidak hidup.** Blok berikut netral karena isiannya kosong:
- kontrak menurut progres (pendapatan progres, aset dan liabilitas kontrak);
- royalti dan iuran atas penjualan;
- cukai dan pajak rokok, pita, penundaan dan jaminannya, PPN atas harga jual eceran;
- cadangan penurunan nilai barang jadi;
- kemasan beredar dan jaminannya;
- aset tetap dan provisi yang dikelola engine;
- harga bahan dalam USD, tarif borongan per produk, bahan kembali ke proses (rework), resep per kg barang jadi, dan penanda "produk tidak melalui tahap";
- shift tambahan (K-22a); beban penjualan khusus E3 per kanal.

Input: L2.E3.NILAI_KONTRAK, L2.E3.PCT_SELESAI, L2.E3.BEBAN_ROYALTI, L2.E3.HARI_BAYAR_ROYALTI, L2.E3.PUNGUT_TARIF, L2.E3.PUNGUT_PAJAK_PCT, L2.E3.PUNGUT_PORSI_KELUAR, L2.E3.PUNGUT_RUSAK_PCT, L2.E3.PUNGUT_DIO_PITA, L2.E3.PUNGUT_TUNDA_PCT, L2.E3.PUNGUT_HARI_TUNDA, L2.E3.PUNGUT_JAMINAN_PCT, L2.E3.PUNGUT_REFUND_PCT, L2.E3.PPN_HT_HJE, L2.E3.PPN_HT_TARIF, L2.E3.CAD_NRV_UNIT, L2.E3.KEMASAN, L2.E3.KEM_HARGA, L2.E3.KEM_BELI, L2.E3.KEM_KELUAR, L2.E3.KEM_KEMBALI_PCT, L2.E3.KEM_HILANG_PCT, L2.E3.KEM_PUTARAN, L2.E3.KEM_JAMINAN_UNIT, L2.E3.CAPEX_ASET_LAIN, L2.E3.DEPLESI_ASET_LAIN, L2.E3.BEBAN_PROVISI, L2.E3.AKRESI_LAIN, L2.E3.REALISASI_PROVISI, L2.E3.TARIF_BORONG_PRODUK, L2.E3.REWORK_PCT, L2.E3.RESEP_KELUAR, L2.E3.TIDAK_LEWAT, L2.E3.BEBAN_JUAL_LAIN (semuanya kosong).
Saldo awal (nol): L2.E3.SALDO_ASET_LAIN, L2.E3.SALDO_PROVISI_LAIN, L2.E3.SALDO_UTANG_ROYALTI, L2.E3.SALDO_ASET_KONTRAK, L2.E3.SALDO_LIAB_KONTRAK, L2.E3.PITA_STOK_UNIT, L2.E3.PITA_SALDO, L2.E3.CUKAI_JADI_SALDO, L2.E3.UTANG_CUKAI, L2.E3.UTANG_PAJAK_ROKOK, L2.E3.CAD_NRV, L2.E3.KEM_PASAR, L2.E3.KEM_MILIK, L2.E3.SALDO_KEMASAN, L2.E3.SALDO_JAMINAN.

### B.2 Engine kebun (E4)

Istilah: "blok" = kelompok tanaman yang dikelola bersama (dimensi `h`, empat blok); "hamparan" = jenis areal (dimensi `s`, dua hamparan); "pokok" = satu tanaman sawit; "janjang" = satu tandan buah. Satu-satunya produk kebun adalah `TBS panen kebun`, diukur dalam **kg**. Kosakata engine berasal dari peternakan: "ekor" berarti pokok, "kandang" berarti hamparan, "kohort/flok" berarti blok, "pakan dan OVK" berarti pupuk dan herbisida.

**K-110 Volume jual TBS.** Tidak ada input permintaan: TBS yang dijual adalah pasokan di atas stok target. Volume jual TBS (kg) dihitung di K-136b. Volume jual per kanal = volume jual TBS × porsi kanal itu bulan itu. Kedua porsi berjumlah 1 setiap bulan. Porsi kanal `PKS sendiri` di masukan ini sudah dipilih supaya kg TBS yang dijual ke PKS sendiri sama dengan kg TBS kebun sendiri yang dibeli PKS (K-26); sisanya dijual ke pabrik pihak ketiga.
Input: L3.PRD09.PORSI_KANAL_TBS (mengisi L2.E4.PORSI_KANAL; jangan mengisi L2.E4.PORSI_KANAL).

**K-111 Harga TBS dan pendapatan kotor.**
- Kanal `pabrik kelapa sawit pihak ketiga`: harga daftar per kg diisi per bulan (tanpa PPN, tidak diindeks).
- Kanal `PKS sendiri`: harga daftar adalah **harga transfer** = biaya rata-rata per kg TBS bulan itu (K-136b) ÷ (1 + skenario harga). Bila (1 + skenario harga) nol, harga transfer nol. Harga transfer adalah rumus lapis khusus, bukan isian.
- Harga jual = harga daftar × (1 + skenario harga). Untuk kanal PKS sendiri, pembagi di atas menghapus pengali ini, sehingga harga jual tepat sama dengan biaya rata-rata per kg TBS bulan itu.
- Pendapatan kotor per kanal = volume jual kanal itu (K-110) × harga jual.

Input: L3.PRD09.HARGA_TBS_LUAR (mengisi L2.E4.HARGA kanal pihak ketiga). Jangan mengisi L2.E4.HARGA untuk kedua kanal.

**K-112 Potongan, klaim, dan retur TBS.** Persen potongan, klaim, dan retur kebun kosong, jadi pendapatan neto sama dengan pendapatan kotor. Bila diisi, cara hitungnya sama dengan K-11 sampai K-13.
Input: L2.E4.DISKON_PCT, L2.E4.KLAIM_PCT, L2.E4.RETUR_PCT (kosong).

**K-113 Pendapatan neto TBS dan porsi internal.** Per kanal = kotor − potongan − klaim − retur. Porsi penjualan internal kanal `PKS sendiri` = 1 (rumus lapis khusus, bukan isian); kanal pihak ketiga 0. Dasar piutang dan dasar PPN keluaran per kanal E4 = pendapatan neto kanal × (1 − porsi internal), jadi kanal PKS sendiri berdasar nol. Pendapatan neto per kanal **sebelum** eliminasi tetap dipakai sebagai dasar komisi lapis umum (K-41) dan dasar penjualan internal (K-142).
Input: L2.E4.PORSI_INTERNAL (diisi lapis khusus untuk kanal PKS sendiri; jangan mengisi).

**K-114 Penjualan pokok culling.** Rumus engine: pokok di-culling × bobot rata-rata × porsi dijual × harga jual afkir × (1 + skenario harga), tunai dan kena PPN penuh. Di masukan ini persen culling, porsi, harga, dan bobot kosong, jadi nol.
Input: L2.E4.CULL_PCT, L2.E4.PORSI_AFKIR_JUAL, L2.E4.HARGA_AFKIR (kosong).

**K-115 Beban penjualan khusus kebun.** Nominal per kanal; kosong (nol). Bila diisi: beban penjualan, dasar PPN masukan, dan utang lain-lain, tetapi tidak akrual.
Input: L2.E4.BEBAN_JUAL_LAIN (kosong).

**K-117 Blok E4 yang tidak hidup.** Netral karena isiannya kosong:
- pengukuran nilai wajar aset biologis (K-135a);
- kemitraan plasma kebun (K-135b; TBS plasma dibeli PKS sebagai bahan, K-25, bukan lewat blok ini);
- culling dan panen pokok (K-119), pertambahan bobot, dosis sekali per pokok masuk;
- harga bahan USD; penanda pakan (hanya rasio konversi pakan, memo).

Input: L2.E4.PORSI_PANEN, L2.E4.BOBOT_MASUK, L2.E4.ADG, L2.E4.DOSIS_MASUK, L2.E4.TANDA_PAKAN, L2.E4.HARGA_WAJAR, L2.E4.BIAYA_JUAL_NW, L2.E4.PORSI_NW, L2.E4.TARIF_PLASMA, L2.E4.HARI_BAYAR_PLASMA, L2.E4.BAURAN_PANEN (semuanya kosong).
Saldo awal (nol, hanya memo): L2.E4.BOBOT, L2.E4.KG_HIDUP, L2.E4.HASIL_KG_KUM, L2.E4.ADJ_NW, L2.E4.UTANG_PLASMA.

---

## C. Proses PKS (E3) dan populasi kebun (E4)

### C.1 Engine PKS (E3): tahap, rendemen, dan rencana produksi

Ada tiga tahap berurutan dari hulu ke hilir: `sterilisasi dan perontokan`, `pengepresan dan pemisahan inti`, `klarifikasi dan pemurnian minyak`.

**K-20 Jam tersedia (shift dasar).** Jam tersedia per tahap = hari kerja (K-05) × shift per hari × jam efektif per shift × jumlah lini × (1 − persen henti tahap itu).
Kapasitas kg per jam per lini, orang per lini, dan jumlah pekerja harian PKS hanya dipakai pembanding kapasitas dan cek kebutuhan operator (memo).
Input: L3.PRD09.LINI_TAHAP (mengisi L2.E3.LINI), L3.PRD09.SHIFT_TAHAP (mengisi L2.E3.SHIFT), L3.PRD09.JAM_SHIFT_TAHAP (mengisi L2.E3.JAM_SHIFT), L3.PRD09.HENTI_TAHAP (mengisi L2.E3.HENTI_PCT), L3.PRD09.KAP_JAM_TAHAP (mengisi L2.E3.KAP_JAM), L3.PRD09.ORANG_LINI (mengisi L2.E3.ORANG_PER_LINI), L2.E3.HC_HARIAN. Jangan mengisi keenam baris L2 yang diisi lapis khusus.

**K-21 Rendemen dan alur massa.** Rendemen tahap = kg keluar bagus ÷ kg masuk tahap itu. Di paket ini rendemen **dihitung** oleh lapis khusus, bukan diisi:
- Rendemen tahap = 1 − jumlah koefisien produk ikutan tahap itu (K-23a) − kehilangan minyak (oil losses) tahap itu.
- Sterilisasi dan perontokan: 1 − 0,22 (tandan kosong) − 0,10 = 0,68. Pengepresan dan pemisahan inti: 1 − 0,074 (inti) − 0,088 (cangkang) − 0,438 = 0,40. Klarifikasi dan pemurnian: 1 − 0,228 = 0,772.

Alur massa per bulan:
1. CPO melalui ketiga tahap (penanda "tidak melalui tahap" kosong).
2. Kg masuk tahap s = volume produksi CPO (K-23) ÷ hasil kali rendemen semua tahap dari s sampai tahap terakhir (termasuk s).
3. Kg keluar tahap = kg masuk × rendemen tahap. Kg keluar tahap terakhir = volume produksi.
4. **Input produksi** (TBS diolah) = kg masuk tahap pertama (sterilisasi). Rendemen minyak (OER) = volume produksi ÷ input produksi = 0,68 × 0,40 × 0,772 = 0,209984 (memo).

Input: L3.PRD09.KOEF_IKUTAN_TAHAP, L3.PRD09.LOSS_TAHAP (keduanya membentuk rendemen yang mengisi L2.E3.REND_PCT untuk CPO; jangan mengisi L2.E3.REND_PCT).

**K-22 Jam mesin, jam orang, utilisasi.** Jam mesin per tahap = kg **masuk** tahap × jam mesin per kg masuk. Jam orang per tahap = kg masuk tahap × jam orang per kg masuk. Jam mesin dan jam orang **per produk** = jumlah atas ketiga tahap. Utilisasi tahap = jam mesin ÷ jam tersedia shift dasar (K-20); bila jam tersedia nol, utilisasi nol. Utilisasi penentu = utilisasi **tertinggi** di antara ketiga tahap (di masukan ini tahap sterilisasi di ketiga bulan).
Input: L3.PRD09.JAM_MESIN_KG (mengisi L2.E3.JAM_MESIN_UNIT; jangan mengisi L2.E3.JAM_MESIN_UNIT), L2.E3.JAM_ORANG_UNIT (diisi langsung di engine).

**K-22a Shift tambahan.** Engine punya blok shift cadangan: bila jam mesin melebihi jam tersedia shift dasar, shift tambahan dibuka sebanyak kekurangan jam ÷ jam satu shift, dibulatkan ke atas, paling banyak sebanyak shift cadangan; biayanya = shift dibuka × biaya per shift × indeks upah × (1 + skenario upah), masuk upah harian lapis umum (K-52 butir 2) dan menambah kebutuhan operator (memo) tanpa mengubah utilisasi. Di masukan ini shift cadangan dan biaya shift kosong, jadi tidak ada shift dibuka dan biaya shift nol di ketiga bulan.
Input: L2.E3.SHIFT_CADANGAN, L2.E3.BIAYA_SHIFT_DASAR (kosong).

**K-23 Rencana barang jadi CPO.**
- Target stok akhir = volume jual CPO bulan berikut (jumlah kedua kanal, K-03) × hari stok barang jadi ÷ hari kalender **bulan itu**.
- Kg dihapus (susut tangki) = stok CPO **awal** bulan × persen susut tangki.
- Volume produksi = volume jual + target stok akhir + kg dihapus − stok awal; bila negatif dipakai nol.
- Stok akhir = stok awal + produksi − jual − dihapus.

Input: L3.PRD09.DIO_JADI_L3 (mengisi L2.E3.DIO_JADI), L3.PRD09.SUSUT_TANGKI (mengisi L2.E3.PENGHAPUSAN_PCT). Jangan mengisi kedua baris L2 itu.
Saldo awal: L2.E3.STOK_JADI_UNIT.

**K-23a Produk ikutan terbentuk dan kreditnya.** Produk ikutan terbentuk (kg) = kg masuk tahap asalnya × koefisien produk ikutan per kg masuk tahap itu:
- tandan kosong: tahap sterilisasi dan perontokan;
- inti sawit dan cangkang: tahap pengepresan dan pemisahan inti.

Nilai realisasi neto (NRV) per kg = harga jual produk ikutan × (1 + skenario harga) × (1 − persen biaya olah dan jual jenis itu). Produk ikutan dinilai pada NRV saat terbentuk: nilai masuk persediaan produk ikutan = kg terbentuk × NRV. Jumlah yang sama **mengurangi** biaya produksi CPO (kredit produk ikutan, K-34).
Input: L3.PRD09.KOEF_IKUTAN_TAHAP (mengisi L2.E3.KOEF_IKUTAN untuk CPO; jangan mengisi L2.E3.KOEF_IKUTAN), L3.PRD09.HARGA_IKUTAN_L3, L3.PRD09.BIAYA_JUAL_IKUTAN.

**K-23b Persediaan dan penjualan produk ikutan.** Per jenis:
- Target stok akhir (kg) = kg terbentuk bulan berikut (K-03) × hari stok produk ikutan ÷ hari kalender bulan itu.
- Kg terjual = stok awal + kg terbentuk − target stok akhir; bila negatif dipakai nol. Stok akhir = stok awal + terbentuk − terjual.
- Nilai rata-rata per kg = (saldo Rp awal + nilai masuk bulan itu) ÷ (stok awal + kg terbentuk); nol bila pembaginya nol.
- Beban pokok produk ikutan = kg terjual × nilai rata-rata. Saldo akhir Rp = saldo awal + nilai masuk − beban pokok produk ikutan.

Beban pokok produk ikutan masuk beban pokok penjualan (K-37). Pendapatannya (K-15) memakai harga jual penuh, bukan NRV.
Input: L3.PRD09.DIO_IKUTAN_L3 (mengisi L2.E3.DIO_IKUTAN; jangan mengisi L2.E3.DIO_IKUTAN).
Saldo awal: L2.E3.STOK_IKUTAN_UNIT, L2.E3.SALDO_IKUTAN.

### C.2 Engine kebun (E4): pokok, produksi TBS, dan kapasitas hamparan

**K-118 Penempatan blok di hamparan.** Setiap blok ditempatkan di satu hamparan, diisi sebagai **teks nama anggota hamparan** (ejaan persis seperti di `anggota.csv`): blok tanaman belum menghasilkan di `hamparan tanaman belum menghasilkan`, tiga blok tanaman menghasilkan di `hamparan tanaman menghasilkan`. Semua blok punya penempatan. Hitungan per hamparan (K-123 sampai K-123b) menjumlah blok yang ditempatkan di hamparan itu.
Input: L3.PRD09.HAMPARAN_BLOK (mengisi L2.E4.KANDANG_H; jangan mengisi L2.E4.KANDANG_H).

**K-119 Mutasi pokok.** Per blok, dalam pokok:
1. Pokok masuk (ditanam) = luas tanam bulan itu (ha) × pokok per hektare blok itu (rumus lapis khusus). Di masukan ini hanya blok tanaman belum menghasilkan di Februari: 50 ha × 136 = 6.800 pokok.
2. Pokok masuk hidup = pokok masuk × (1 − persen bibit afkir saat tanam).
3. Pokok tersedia = pokok akhir bulan lalu + pokok masuk hidup.
4. Pokok mati = pokok masuk × persen bibit afkir + pokok tersedia × persen kematian bulanan.
5. Pokok di-culling dan pokok dipanen: nol (isian kosong, K-117).
6. Pokok akhir = pokok akhir bulan lalu + pokok masuk − pokok mati − culling − panen.

Persen bibit afkir yang diisi untuk semua bulan hanya berpengaruh pada bulan ada pokok masuk.
Input: L3.PRD09.LUAS_TANAM, L3.PRD09.POKOK_HA (keduanya membentuk pokok masuk yang mengisi L2.E4.MASUK), L3.PRD09.AFKIR_BIBIT_PCT (mengisi L2.E4.MATI_TIBA_PCT), L3.PRD09.MORT_POKOK (mengisi L2.E4.MORT_PCT). Jangan mengisi L2.E4.MASUK, L2.E4.MATI_TIBA_PCT, dan L2.E4.MORT_PCT.
Saldo awal: L2.E4.POP per blok; L2.E4.MASUK_KUM dan L2.E4.KELUAR_KUM hanya untuk memo deplesi kumulatif.

**K-120 Pokok-hari.** Per blok:
- Pokok-hari terisi = [pokok akhir bulan lalu + (pokok masuk − pokok mati − culling − panen) × porsi bulan] × hari kalender bulan itu. Porsi bulan adalah satu angka per blok (0,5 untuk semua blok) yang berlaku untuk seluruh mutasi bersih bulan itu.
- Pokok-hari produktif = pokok-hari terisi × porsi tanaman menghasilkan blok itu (0 untuk blok tanaman belum menghasilkan, 1 untuk blok tanaman menghasilkan).

Input: L2.E4.PORSI_BULAN, L3.PRD09.PORSI_TM (mengisi L2.E4.PORSI_PRODUKTIF; jangan mengisi L2.E4.PORSI_PRODUKTIF).

**K-121 Umur blok.** Dihitung per blok pada akhir bulan, dengan dua keadaan:
- **Bulan tanpa pokok masuk**: umur = umur akhir bulan lalu + hari kalender.
- **Bulan dengan pokok masuk** (berapa pun jumlahnya): umur = umur tanam + hari kalender × porsi bulan. Umur pokok lama **tidak** dirata-ratakan; seluruh blok memakai angka ini.

Contoh: blok tanaman belum menghasilkan berumur 540 hari di akhir Desember, 571 di akhir Januari, 365 + 28 × 0,5 = 379 di akhir Februari (bulan tanam), dan 410 di akhir Maret. Umur dipakai sisa umur ekonomis (K-135). Bobot per pokok tidak dipakai (bobot masuk dan pertambahan bobot kosong, jadi nol).
Input: L3.PRD09.UMUR_TANAM (mengisi L2.E4.UMUR_MASUK; jangan mengisi L2.E4.UMUR_MASUK).
Saldo awal: L2.E4.UMUR per blok.

**K-122 Produksi TBS.** Per blok:
- Janjang dipanen = pokok-hari **produktif** (K-120) × janjang per pokok per hari bulan itu × (1 + skenario volume).
- TBS dipanen (kg) = janjang × berat janjang rata-rata (kg per janjang, BJR).
- Keluaran blok (kg) = TBS dipanen + bobot pokok dipanen (nol). Angka ini basis alokasi pool 8 kebun (K-129).

Blok tanaman belum menghasilkan tidak berproduksi. Februari musim trek: janjang per pokok per hari lebih rendah.
Input: L3.PRD09.JANJANG_POKOK_HARI (mengisi L2.E4.HASIL_EKOR_HARI), L3.PRD09.BJR (mengisi L2.E4.BERAT_HASIL). Jangan mengisi kedua baris L2 itu.

**K-122a Shift tambahan kebun.** Engine kebun **tidak punya** blok shift tambahan. Kekurangan jam kerja ditutup pekerja harian per jam (K-123a, K-52).

**K-123 Kapasitas dan utilisasi hamparan.**
- Kapasitas pokok-hari hamparan = jumlah ancak × pokok per ancak × (hari kalender − hari hamparan tidak dipakai; kosong = 0).
- Pokok-hari terisi hamparan = jumlah pokok-hari terisi (K-120) blok yang ditempatkan di hamparan itu (K-118).
- Utilisasi rata-rata kebun = jumlah pokok-hari terisi semua hamparan ÷ jumlah kapasitas pokok-hari semua hamparan (rasio dua jumlah, bukan rata-rata utilisasi per hamparan); bila jumlah kapasitas nol, nol.

Input: L3.PRD09.JML_ANCAK (mengisi L2.E4.JML_KANDANG), L3.PRD09.POKOK_ANCAK (mengisi L2.E4.KAP_EKOR), L2.E4.HARI_KOSONG (kosong). Jangan mengisi L2.E4.JML_KANDANG dan L2.E4.KAP_EKOR.

**K-123a Jam orang dan kekurangan jam.**
- Jam orang per pokok-hari blok (rumus lapis khusus) = hari orang kerja per hektare per tahun × jam per hari orang kerja ÷ pokok per hektare blok itu ÷ 12 ÷ hari kalender bulan itu. Bila pokok per hektare kosong, nol. Yang dipakai adalah **isian** pokok per hektare, bukan pokok hidup sebenarnya.
- Jam orang blok = pokok-hari terisi blok × jam orang per pokok-hari.
- Jam orang dibutuhkan hamparan = jumlah jam orang blok di hamparan itu.
- Pemanen dan perawat tetap hamparan = jumlah ancak × orang per ancak. Jam orang tersedia hamparan = orang itu × jam kerja per orang per hari × **hari kerja** (K-05).
- Jam kurang hamparan = jam orang dibutuhkan − jam orang tersedia, **minimal nol**, per hamparan (kelebihan jam di satu hamparan tidak menutup kekurangan hamparan lain). Jam kurang dibayar dengan tarif jam harian (K-52).

Jumlah orang hamparan dan pekerja harian kebun hanya dipakai cek kebutuhan operator (memo).
Input: L3.PRD09.HK_HA_TAHUN, L3.PRD09.JAM_PER_HK (keduanya membentuk L2.E4.JAM_ORANG_EKOR_HARI; jangan mengisi L2.E4.JAM_ORANG_EKOR_HARI), L3.PRD09.PEMANEN_ANCAK (mengisi L2.E4.ORANG_PER_KANDANG; jangan mengisi), L2.E4.JAM_ORANG_HARI, L2.E4.HC_HARIAN.

**K-123b Tarif borongan per pokok-hari.** Per hamparan (rumus lapis khusus):
- Janjang rata-rata hamparan = jumlah janjang dipanen blok di hamparan itu ÷ jumlah pokok-hari **terisi** blok di hamparan itu; nol bila pembaginya nol.
- Tarif borongan per pokok-hari = borongan rawat per pokok-hari + premi per janjang × janjang rata-rata hamparan.

Hamparan tanaman belum menghasilkan hanya punya borongan rawat (4 per pokok-hari). Contoh hamparan tanaman menghasilkan Januari: 2 + 400 × (jumlah janjang ÷ jumlah pokok-hari) ≈ 11,38. Tarif ini dipakai upah borongan kebun (K-52); ia tidak diindeks di sini, indeks upah dikalikan di K-52.
Input: L3.PRD09.BORONG_RAWAT, L3.PRD09.PREMI_JANJANG (keduanya membentuk L2.E4.TARIF_UPAH_EKOR; jangan mengisi L2.E4.TARIF_UPAH_EKOR).

---

## D. Bahan dan energi

### D.1 Engine PKS (E3): TBS, jasa angkut, bahan kimia, dan energi

Bahan `m`: `TBS kebun sendiri`, `TBS plasma`, `TBS pihak ketiga` (kg), `jasa angkut TBS` (kg diangkut), `bahan kimia dan penolong PKS` (kg).

**K-24 Pemakaian bahan.** Per bahan: pemakaian rencana = input produksi (TBS diolah, K-21 butir 4) × kg bahan per kg TBS diolah bulan itu × (1 − porsi rework; kosong) × (1 + selisih pemakaian bahan itu). Jalur per kg barang jadi kosong.
- Porsi ketiga sumber TBS berjumlah 1 per bulan (Januari 0,52 / 0,25 / 0,23; Februari 0,50 / 0,25 / 0,25; Maret 0,53 / 0,25 / 0,22).
- Jasa angkut TBS per kg TBS diolah = 0,77 / 0,75 / 0,78 (TBS kebun sendiri dan plasma yang diangkut perusahaan).
- Bahan kimia 0,0003 kg per kg TBS diolah, dengan selisih pemakaian 2%. Selisih pemakaian bahan lain kosong.

Input: L3.PRD09.PORSI_BAHAN_MASUK (mengisi L2.E3.RESEP_MASUK; jangan mengisi L2.E3.RESEP_MASUK), L2.E3.SELISIH_PAKAI.

**K-25 Harga bahan PKS.** Harga bahan per kg (bersih sesudah refaksi) = (harga lokal + harga USD × kurs) ÷ (1 − persen refaksi bahan itu) × (1 + skenario bahan). Bila (1 − refaksi) nol, harga nol. Tanpa PPN, tidak diindeks. Kg pemakaian, pembelian, dan stok adalah kg bersih. Harga lokal per bahan:
- **TBS kebun sendiri (rumus lapis khusus):** harga transfer TBS (K-111) × (1 + skenario harga) × (1 − refaksi TBS kebun sendiri) ÷ (1 + skenario bahan); bila (1 + skenario bahan) nol, nol. Sesudah dibagi (1 − refaksi) dan dikali (1 + skenario bahan), **harga bahan TBS kebun sendiri tepat sama dengan biaya rata-rata per kg TBS kebun bulan itu (K-136b)**. Harga lokal antaranya = biaya per kg × 0,99.
- **TBS plasma (rumus lapis khusus):** harga TBS plasma bulan itu × (1 − potongan harga plasma); lalu dibagi (1 − refaksi plasma 3%).
- **TBS pihak ketiga (rumus lapis khusus):** harga TBS pihak ketiga bulan itu × (1 − potongan harga pihak ketiga); lalu dibagi (1 − refaksi pihak ketiga 5%).
- Jasa angkut: 120 per kg; bahan kimia: 25.000 per kg (refaksi kosong).

Input: L3.PRD09.HARGA_TBS_PLASMA, L3.PRD09.POTONGAN_PLASMA, L3.PRD09.HARGA_TBS_PIHAK3, L3.PRD09.POTONGAN_PIHAK3 (membentuk L2.E3.HARGA_LOKAL kedua TBS beli), L3.PRD09.HARGA_ANGKUT, L3.PRD09.HARGA_KIMIA_PKS (mengisi L2.E3.HARGA_LOKAL bahan masing-masing), L2.E3.REFAKSI_PCT (diisi langsung untuk ketiga TBS). Jangan mengisi L2.E3.HARGA_LOKAL. L2.E3.HARGA_USD kosong (K-09).

**K-26 Pembelian bahan PKS.** Target stok akhir = pemakaian bahan bulan berikut (K-03) × hari stok bahan ÷ hari kalender bulan itu (TBS 0,5 hari, jasa angkut 0, bahan kimia 30). Pembelian (kg) = pemakaian + target stok akhir − stok awal; bila negatif, nol. Pembelian (Rp) = pembelian kg × harga bahan (K-25). Pembelian TBS kebun sendiri (kg) adalah TBS yang diterima dari kebun (K-142).
Input: L3.PRD09.DIO_BAHAN_PKS (mengisi L2.E3.DIO_BAHAN; jangan mengisi L2.E3.DIO_BAHAN).

**K-27 Biaya bahan PKS: rata-rata tertimbang bulanan.** Harga rata-rata = (saldo Rp awal + pembelian Rp) ÷ (stok kg awal + pembelian kg); nol bila pembaginya nol. Nilai bahan dipakai = pemakaian × harga rata-rata. Saldo akhir Rp = saldo awal + pembelian − pemakaian Rp. Biaya bahan CPO = jumlah atas bahan dari nilai bahan dipakai.
Saldo awal: L2.E3.STOK_UNIT, L2.E3.SALDO_BAHAN per bahan.

**K-28 Energi proses.** Biaya energi CPO = jumlah atas tahap dan jenis energi dari (kg **masuk** tahap × pemakaian energi per kg masuk × harga energi) × indeks inflasi × (1 + skenario energi). Listrik jaringan di ketiga tahap; solar hanya di sterilisasi. Energi dibebankan langsung ke produk sebagai biaya variabel, tidak lewat pool.
Input: L3.PRD09.ENERGI_KG (mengisi L2.E3.ENERGI_UNIT), L3.PRD09.HARGA_ENERGI_L3 (mengisi L2.E3.HARGA_ENERGI). Jangan mengisi kedua baris L2 itu.

### D.2 Engine kebun (E4): pupuk, herbisida, dan bibit

Bahan `m`: `pupuk` (kg), `herbisida dan pestisida` (liter).

**K-124 Pemakaian per pokok-hari.** Pemakaian per pokok-hari, per blok × bahan (rumus lapis khusus) = dosis per pokok per tahun ÷ 12 ÷ hari kalender bulan itu. Dosis sekali per pokok masuk kosong.
Input: L3.PRD09.DOSIS_TAHUN (membentuk L2.E4.KONS_EKOR_HARI; jangan mengisi L2.E4.KONS_EKOR_HARI).

**K-125 Pemakaian bahan kebun.** Per blok × bahan: pemakaian rencana = pokok-hari **terisi** (K-120) × pemakaian per pokok-hari × (1 + selisih pemakaian bahan itu; pupuk 2%, herbisida kosong). Karena pemakaian per pokok-hari dibagi hari kalender dan pokok-hari dikali hari kalender, hasilnya ≈ pokok rata-rata × dosis tahunan ÷ 12. Pemakaian per bahan = jumlah atas blok.
Input: L2.E4.SELISIH_PAKAI.

**K-126 Harga, pembelian, dan stok bahan kebun.** Per bahan:
- Harga = harga beli rupiah bulan itu × (1 + skenario bahan). Tanpa PPN, tidak diindeks.
- Target stok akhir = pemakaian bulan berikut (K-03) × hari stok bahan ÷ hari kalender bulan itu.
- Pembelian (satuan) = pemakaian + target stok akhir − stok akhir bulan lalu, minimal nol. Pembelian (Rp) = satuan × harga.

Input: L3.PRD09.HARGA_PUPUK, L3.PRD09.HARGA_HERBISIDA (mengisi L2.E4.HARGA_LOKAL bahan masing-masing), L3.PRD09.DIO_BAHAN_KEBUN (mengisi L2.E4.DIO_BAHAN). Jangan mengisi L2.E4.HARGA_LOKAL dan L2.E4.DIO_BAHAN.
Saldo awal: L2.E4.STOK_UNIT per bahan.

**K-127 Persediaan bahan kebun: rata-rata tertimbang bulanan.** Harga rata-rata = (saldo Rp akhir bulan lalu + pembelian Rp) ÷ (stok akhir bulan lalu + pembelian satuan); nol bila pembaginya nol. Nilai bahan dipakai = pemakaian × harga rata-rata. Saldo akhir Rp = saldo awal + pembelian − nilai dipakai. Biaya bahan per blok = jumlah atas bahan dari pemakaian blok itu × harga rata-rata.
Saldo awal: L2.E4.SALDO_BAHAN per bahan.

**K-128 Pembelian bibit.** Pembelian bibit per blok = pokok masuk (bruto, termasuk bibit afkir, K-119) × harga bibit per pokok. Tidak diindeks, tidak terkena skenario. Nilainya langsung menambah aset biologis (K-135), tidak lewat persediaan. Bersama pembelian pupuk dan herbisida, ia adalah pembelian kebun yang dipakai PPN masukan (K-81) dan utang usaha (K-91). Di masukan ini hanya Februari: 6.800 × 45.000.
Input: L3.PRD09.HARGA_BIBIT (mengisi L2.E4.HARGA_MASUK; jangan mengisi L2.E4.HARGA_MASUK).

---

## E. Pool biaya, aset biologis, beban pokok, dan aliran antar-engine

### E.1 Engine PKS (E3): upah langsung, overhead PKS, dan beban pokok

**K-29 Pool overhead PKS.** Sepuluh pool, **berurutan** menurut nama anggota `g` lingkup E3 (bagian P):

| No | Pool | Isi | Sifat | Basis alokasi ke produk |
|---|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG × porsi biaya bersama E3 | SEMI | jam orang |
| 2 | Staf PKS | Biaya SDM kelompok STAF_PABRIK × porsi biaya bersama E3 | TETAP | jam orang |
| 3 | Penyusutan PKS | (Penyusutan aset tetap + aset hak guna bertujuan PABRIK) × porsi biaya bersama E3 | TETAP | jam mesin |
| 4 | Listrik PKS | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | jam mesin |
| 5 | Air dan utilitas | Bagian dasar: dasar × indeks inflasi | SEMI | jam mesin |
| 6 | Pemeliharaan mesin | Bagian dasar: dasar × indeks inflasi | SEMI | jam mesin |
| 7 | Pemeliharaan bangunan | Dasar × indeks inflasi | TETAP | luas per produk |
| 8 | Rumah tangga PKS | Dasar × indeks inflasi | TETAP | jam orang |
| 9 | Mutu dan laboratorium | Dasar × indeks inflasi | TETAP | volume produksi (kg CPO) |
| 10 | Asuransi PKS | Dasar × indeks inflasi | TETAP | jam mesin |

Kolom sifat hanya label; pemisahan variabel dan tetap mengikuti porsi variabel isian (K-30). Pool 4 sampai 10 adalah **pool tunai PKS**; jumlahnya (bagian dasar + bagian mengikuti kegiatan, K-29a) ditambah energi proses (K-28) menjadi overhead tunai PKS (K-66, K-81, K-92). Porsi biaya bersama E3 (0,35): K-141. Penyusutan PABRIK yang dikalikan porsi itu adalah **seluruh** penyusutan PABRIK register dan aset hak guna, termasuk jalan dan bangunan kebun.
Input: L2.E3.POOL_LISTRIK_DASAR, L2.E3.POOL_AIR_DASAR, L2.E3.POOL_PEML_MESIN_DASAR, L2.E3.POOL_PEML_BANG_DASAR, L2.E3.POOL_RT_PABRIK_DASAR, L2.E3.POOL_MUTU_DASAR, L2.E3.POOL_ASURANSI_PABRIK_DASAR, L2.E3.LUAS_PRODUK (semuanya diisi langsung di engine).

**K-29a Bagian pool PKS yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 punya tarif per jam mesin pada harga Desember 2026:
- Bagian mengikuti kegiatan = tarif × jumlah jam mesin semua produk bulan itu (K-22) × indeks inflasi; untuk pool listrik juga × (1 + skenario energi).
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar dan masuk overhead tunai PKS.
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke produk menurut porsi jam mesin, seluruhnya variabel dan tanpa faktor serap. Bila jumlah jam mesin nol, bagian ini tidak dibebankan ke produk.

Input: L2.E3.POOL_LISTRIK_TARIF, L2.E3.POOL_AIR_TARIF, L2.E3.POOL_PEML_MESIN_TARIF.

**K-30 Pemisahan variabel dan tetap PKS.** Bagian variabel pool = nilai pool (pool 4–6: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap. Di masukan ini porsi variabel diisi untuk pool 1, 4, 5, 6, dan 9.
Input: L2.E3.POOL_VAR_PCT.

**K-31 Faktor serap dan beban kapasitas menganggur PKS.** Faktor serap = yang lebih kecil antara 1 dan (utilisasi penentu PKS (K-22) ÷ utilisasi kapasitas normal PKS 0,75). Bagian tetap yang diserap = bagian tetap tiap pool × faktor serap. Bagian tetap yang tidak terserap menjadi **beban kapasitas menganggur PKS**, langsung di beban pokok bulan itu, tidak masuk biaya produk atau persediaan. Di masukan ini faktor serap di bawah 1 hanya di Februari (utilisasi sterilisasi ±0,676). Utilisasi kapasitas normal wajib tidak nol.
Input: L2.E3.KAP_NORMAL.

**K-32 Urutan alokasi overhead PKS.**
1. Kumpulkan sepuluh pool (K-29; pool 4–6 bagian dasar saja).
2. Pecah tiap pool (K-30), lalu hitung faktor serap (K-31).
3. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke produk menurut porsi basis produk terhadap jumlah basis semua produk. Bila jumlah basis suatu pool nol, (variabel + tetap terserap) pool itu ditambahkan ke beban kapasitas menganggur (tidak terjadi di masukan ini).
4. Tambahkan bagian mengikuti kegiatan (K-29a). Hasilnya adalah **overhead per produk**.

Dengan satu produk: overhead CPO = jumlah (variabel + tetap terserap) sepuluh pool + jumlah bagian mengikuti kegiatan. Tidak ada alokasi bertahap antarpool. Energi proses dan upah langsung tidak masuk pool.

**K-33 Upah langsung PKS.** Biaya SDM kelompok LANGSUNG seluruhnya (K-58: gaji bulanan, upah harian dan borongan **kedua** engine, THR, bonus, BPJS) × porsi biaya bersama E3 (0,35) dialokasikan ke produk menurut porsi jam orang produk (semua tahap) terhadap jumlah jam orang semua produk; dengan satu produk seluruhnya ke CPO. Upah langsung tidak terkena faktor serap. Jumlah jam orang semua produk wajib tidak nol.

**K-34 Biaya produksi dan barang dalam proses CPO.**
- Biaya produksi = biaya bahan (K-27) + upah langsung (K-33) + energi proses (K-28) + overhead per produk (K-32) − kredit produk ikutan (K-23a).
- Saldo barang dalam proses akhir (Rp) = biaya produksi bulan itu × hari barang dalam proses (0,5) ÷ hari kalender bulan itu. Tidak dilacak dalam kg.
- Biaya selesai = biaya produksi + saldo barang dalam proses bulan lalu − saldo barang dalam proses akhir − varians (nol, K-36).

Input: L2.E3.HARI_WIP.
Saldo awal: L2.E3.SALDO_WIP.

**K-35 Barang jadi CPO: rata-rata tertimbang bulanan.**
- Biaya rata-rata per kg = (saldo barang jadi Rp bulan lalu + biaya selesai) ÷ (stok barang jadi bulan lalu + volume produksi); nol bila pembaginya nol.
- Beban pokok CPO = volume jual kedua kanal × biaya rata-rata per kg.
- Susut tangki = kg dihapus (K-23) × biaya rata-rata per kg, dibebankan ke "Beban pokok – afkir dan kedaluwarsa".
- Saldo barang jadi akhir = saldo bulan lalu + biaya selesai − beban pokok − susut tangki.

Saldo awal: L2.E3.SALDO_JADI.

**K-36 Varians produksi PKS.** Varians = biaya produksi menurut buku besar − menurut kartu biaya, **hanya** di bulan AKTUAL; nol di bulan BP.
Input: L2.E3.COGM_GL, L2.E3.COGM_KARTU, L2.E3.PAKAI_GL, L2.E3.SUSUT_UKUR (pembanding aktual; kosong).

**K-37 Beban pokok PKS.** Beban pokok E3 = beban pokok CPO (K-35) + beban kapasitas menganggur PKS (K-31) + susut tangki (K-35) + beban pokok produk ikutan (K-23b) + varians (nol) + pos blok yang tidak hidup (nol, K-17). Beban pokok di laporan dibentuk di K-142.

### E.2 Engine kebun (E4): upah, overhead kebun, aset biologis, persediaan TBS, dan beban pokok

**K-129 Pool biaya kebun.** Sembilan pool, **berurutan** menurut nama anggota `g` lingkup E4 (bagian P). "Tujuan PABRIK" dan kelompok SDM "pabrik" lapis umum berarti operasi kebun dan PKS bersama, dibagi dengan porsi biaya bersama (K-141).

| No | Pool | Isi | Sifat | Basis alokasi ke blok |
|---|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG × porsi biaya bersama E4 | SEMI | jam orang blok (K-123a) |
| 2 | Staf kebun | Biaya SDM kelompok STAF_PABRIK × porsi biaya bersama E4 | TETAP | jam orang blok |
| 3 | Penyusutan kebun | (Penyusutan aset tetap + aset hak guna bertujuan PABRIK) × porsi biaya bersama E4 | TETAP | luas blok |
| 4 | Listrik dan air emplasemen | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | pokok-hari terisi blok (K-120) |
| 5 | Pemeliharaan jalan dan jembatan | Dasar × indeks inflasi | TETAP | luas blok |
| 6 | Pengendalian hama dan sanitasi | Bagian dasar: dasar × indeks inflasi | SEMI | pokok-hari terisi blok |
| 7 | Rumah tangga dan keamanan kebun | Dasar × indeks inflasi | TETAP | jam orang blok |
| 8 | Riset agronomi dan analisa daun | Dasar × indeks inflasi | TETAP | keluaran blok (kg TBS, K-122) |
| 9 | Asuransi tanaman | Dasar × indeks inflasi | TETAP | pokok-hari terisi blok |

Luas blok diisi per blok per bulan (blok tanaman belum menghasilkan 400 ha di Januari, 450 ha mulai Februari). Blok tanaman belum menghasilkan tidak punya keluaran, jadi tidak mendapat bagian pool 8. Pool 4 sampai 9 adalah **pool tunai kebun** (overhead tunai kebun, K-66, K-81, K-92). Pool 3 kebun memuat 65% **seluruh** penyusutan PABRIK, termasuk mesin PKS, boiler baru, dan aset hak guna tangki timbun.
Input: L2.E4.POOL_LISTRIK_DASAR, L2.E4.POOL_PEML_KDG_DASAR, L2.E4.POOL_SANITASI_DASAR, L2.E4.POOL_RT_FARM_DASAR, L2.E4.POOL_LAB_KESEHATAN_DASAR, L2.E4.POOL_ASURANSI_TERNAK_DASAR, L3.PRD09.LUAS_BLOK (mengisi L2.E4.LUAS_H; jangan mengisi L2.E4.LUAS_H).

**K-129a Bagian pool kebun yang mengikuti kegiatan (tarif pool).** Pool 4 dan pool 6 punya tarif per **pokok-hari** pada harga Desember 2026:
- Bagian mengikuti kegiatan = tarif × jumlah pokok-hari terisi **semua blok** bulan itu × indeks inflasi; untuk pool 4 juga × (1 + skenario energi).
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan; jumlah ini yang dibayar dan masuk overhead tunai kebun.
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap, faktor serap, dan alokasi (K-130 sampai K-132).
- Bagian mengikuti kegiatan dibebankan **langsung** ke blok menurut porsi pokok-hari terisi blok terhadap jumlah pokok-hari semua blok, tanpa faktor serap.

Input: L2.E4.POOL_LISTRIK_TARIF, L2.E4.POOL_SANITASI_TARIF.

**K-130 Pemisahan variabel dan tetap kebun.** Bagian variabel pool = nilai pool (pool 4 dan 6: bagian dasar saja) × porsi variabel pool itu; sisanya tetap. Di masukan ini porsi variabel diisi untuk pool 1, 4, dan 6.
Input: L2.E4.POOL_VAR_PCT.

**K-131 Faktor serap dan beban kapasitas menganggur kebun.** Faktor serap kebun = yang lebih kecil antara 1 dan (utilisasi rata-rata kebun (K-123) ÷ utilisasi normal kebun 0,90). Bagian tetap yang tidak terserap menjadi beban kapasitas menganggur kebun di beban pokok. Faktor serap kebun terpisah dari faktor serap PKS. Di masukan ini utilisasi kebun 0,93–0,95, jadi faktor serap 1 dan beban kapasitas menganggur kebun nol.
Input: L2.E4.KAP_NORMAL.

**K-132 Alokasi pool kebun ke blok.**
1. Kumpulkan sembilan pool (K-129; pool 4 dan 6 bagian dasar saja).
2. Pecah tiap pool (K-130), lalu hitung faktor serap (K-131).
3. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke blok menurut porsi basis blok terhadap jumlah basis semua blok. Bila jumlah basis suatu pool nol, (variabel + tetap terserap) pool itu masuk beban kapasitas menganggur kebun.
4. Tambahkan bagian mengikuti kegiatan per blok (K-129a). Hasilnya adalah **overhead per blok**.

**K-133 Upah langsung per blok.** Biaya SDM kelompok LANGSUNG seluruhnya (K-58, termasuk upah harian dan borongan kedua engine) × porsi biaya bersama E4 (0,65) dialokasikan ke blok menurut porsi jam orang blok (K-123a) terhadap jumlah jam orang semua blok. Tidak terkena faktor serap. Jumlah jam orang semua blok wajib tidak nol.

**K-134 Biaya blok bulan itu dan kapitalisasi.** Per blok:
- Biaya blok = pupuk dan herbisida (K-127) + upah langsung (K-133) + overhead per blok (K-132). Pembelian bibit (K-128) tidak termasuk di sini.
- Biaya dikapitalisasi ke aset biologis = biaya blok × porsi kapitalisasi (blok tanaman belum menghasilkan 1; blok tanaman menghasilkan 0).
- Biaya langsung menjadi biaya TBS = biaya blok × (1 − porsi kapitalisasi); diteruskan ke persediaan TBS pada bulan itu (K-136a).

Input: L3.PRD09.PORSI_KAPITAL_BLOK (mengisi L2.E4.PORSI_KAPITAL; jangan mengisi L2.E4.PORSI_KAPITAL).

**K-135 Aset biologis (tanaman) menurut biaya akumulasi.** Per blok, berurutan:
1. Biaya tersedia = saldo biaya akumulasi akhir bulan lalu + pembelian bibit bulan itu (K-128) + biaya dikapitalisasi bulan itu (K-134).
2. Biaya per pokok = biaya tersedia ÷ (pokok akhir bulan lalu + pokok masuk bruto); nol bila pembaginya nol.
3. Beban kematian pokok = (pokok mati + pokok culling, K-119) × biaya per pokok. Langsung ke beban pokok bulan itu (K-137). Bibit afkir saat tanam termasuk pokok mati.
4. Biaya pokok dipanen = pokok dipanen × biaya per pokok (nol).
5. Sisa hari produksi = umur ekonomis blok (hari) − umur akhir bulan itu (K-121) + hari kalender bulan itu, **paling sedikit** hari kalender bulan itu.
6. Porsi amortisasi bulan itu = porsi tanaman menghasilkan (K-120) × hari kalender ÷ sisa hari produksi. Blok tanaman belum menghasilkan tidak diamortisasi.
7. Amortisasi = (biaya tersedia − beban kematian − biaya pokok dipanen) × porsi amortisasi. Amortisasi menjadi biaya TBS (K-136a); ia **bukan** penyusutan (K-101).
8. Saldo biaya akumulasi akhir = biaya tersedia − beban kematian − biaya pokok dipanen − amortisasi.

Pemisahan tanaman belum menghasilkan dan menghasilkan hanya memo: saldo × (1 − porsi tanaman menghasilkan) dan saldo × porsi tanaman menghasilkan. Neraca menyajikan jumlahnya sebagai aset biologis di aset operasi lain engine (K-95).
Input: L3.PRD09.UMUR_EKONOMIS (mengisi L2.E4.UMUR_AFKIR; jangan mengisi L2.E4.UMUR_AFKIR).
Saldo awal: L2.E4.BIO_BIAYA per blok.

**K-135a Nilai wajar (tidak hidup).** Porsi nilai wajar kosong, jadi penyesuaian nilai wajar dan keuntungan (kerugian) nilai wajar nol (K-117).

**K-135b Kemitraan plasma kebun (tidak hidup).** Tarif plasma kosong, jadi biaya kemitraan dan utang plasma nol (K-117).

**K-136 Varians biaya blok.** Nol pada bulan BP.
Input: L2.E4.COGM_KARTU, L2.E4.COGM_GL, L2.E4.PAKAI_GL, L2.E4.BIO_GL (kosong pada bulan BP).

**K-136a TBS jadi dan biaya yang masuk persediaan TBS.** Per blok:
- Biaya TBS blok = biaya langsung menjadi biaya TBS (K-134) + amortisasi (K-135 butir 7).
- TBS jadi (kg) = TBS dipanen (K-122) × bauran TBS blok (1) × (1 − susut pengolahan TBS 1%). Susut pengolahan mengurangi kg, **bukan** biaya.
- Biaya masuk persediaan = biaya TBS blok × bauran TBS (1).

TBS jadi dan biaya masuk = jumlah atas semua blok. Blok tanaman belum menghasilkan punya bauran 1 tetapi tanpa produksi dan tanpa biaya langsung.
Input: L3.PRD09.BAURAN_TBS (mengisi L2.E4.BAURAN_HASIL; jangan mengisi L2.E4.BAURAN_HASIL), L2.E4.SUSUT_PROSES.

**K-136b Persediaan TBS di kebun: stok, volume jual, dan rata-rata tertimbang bulanan.** Dalam kg:
- Stok target akhir = TBS jadi **bulan itu** × hari stok TBS (0,5) ÷ hari kalender.
- Susut persediaan (kg) = stok akhir bulan lalu × persen susut persediaan (1%).
- Volume jual = stok akhir bulan lalu + TBS jadi − stok target akhir − susut persediaan, **minimal nol**.
- Stok akhir = stok akhir bulan lalu + TBS jadi − volume jual − susut persediaan.
- **Biaya rata-rata per kg TBS** = (saldo Rp akhir bulan lalu + biaya masuk bulan itu) ÷ (stok kg akhir bulan lalu + TBS jadi bulan itu); nol bila pembaginya nol. Angka ini juga harga transfer ke PKS (K-111) dan harga bahan TBS kebun sendiri (K-25).
- Beban pokok TBS terjual = volume jual (kedua kanal) × biaya rata-rata.
- Beban susut persediaan = susut (kg) × biaya rata-rata.
- Saldo akhir Rp = saldo awal + biaya masuk − beban pokok TBS − beban susut.

Input: L3.PRD09.DIO_TBS_KEBUN (mengisi L2.E4.DIO_STOK; jangan mengisi L2.E4.DIO_STOK), L2.E4.SUSUT_PCT.
Saldo awal: L2.E4.STOK_KG, L2.E4.SALDO_HASIL.

**K-137 Beban pokok kebun.** Beban pokok E4 = beban pokok TBS terjual ke kedua kanal (K-136b, termasuk TBS yang ditransfer ke PKS sendiri) + beban kapasitas menganggur kebun (K-131) + beban kematian pokok (K-135 butir 3) + beban susut persediaan TBS (K-136b) + varians (nol). Pupuk, upah, overhead, bibit, dan amortisasi tidak muncul sendiri; pengaruhnya lewat aset biologis dan persediaan TBS. Beban pokok di laporan dibentuk di K-142.

### E.3 Aliran antar-engine dan lingkup

**K-140 Lingkup kanal.** Lapis umum memakai keempat kanal dengan urutan `kilang dan pembeli domestik`, `pembeli ekspor`, `PKS sendiri`, `pabrik kelapa sawit pihak ketiga`. Kanal-kanal ini menjadi dasar piutang, cadangan kerugian, hari piutang, porsi kena PPN, komisi lapis umum, pengiriman, listing, dan uang muka pelanggan lapis umum.
- E3 hanya mendaftar dan mengisi dua kanal pertama; E4 hanya mendaftar dan mengisi dua kanal terakhir.
- Angka per kanal yang dibaca lapis umum (pendapatan neto, dasar piutang, dasar PPN, kg terjual untuk pengiriman) = angka E3 kanal itu + angka E4 kanal itu (yang tidak didaftar engine dihitung nol).
- "Unit terjual" untuk pengiriman: kg CPO terjual (E3) atau kg TBS terjual (E4).

**K-141 Biaya bersama lapis umum.** Biaya berikut dibagi ke kedua engine dengan porsi biaya bersama E4 dan E3 (masukan: 0,65 dan 0,35; jumlahnya harus 1):
- biaya SDM kelompok LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK (K-58);
- penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64).

Bagian masing-masing engine:
- E4: LANGSUNG ke upah langsung per blok (K-133); TIDAK_LANGSUNG, STAF_PABRIK, dan penyusutan PABRIK ke pool 1, 2, dan 3 kebun (K-129).
- E3: LANGSUNG ke upah langsung CPO (K-33); TIDAK_LANGSUNG, STAF_PABRIK, dan penyusutan PABRIK ke pool 1, 2, dan 3 PKS (K-29).

Biaya SDM LANGSUNG memuat upah harian dan borongan dari **kedua** engine (K-52), jadi 35% upah borongan kebun ikut dipikul PKS dan 65% upah harian PKS ikut dipikul kebun. Bila jumlah kedua porsi bukan 1, sebagian biaya hilang dari laba rugi atau terhitung dua kali, dan cek porsi biaya bersama (memo) tidak nol.
Input: L3.PRD09.PORSI_BERSAMA_E4 (mengisi L2.E4.PORSI_BERSAMA), L3.PRD09.PORSI_BERSAMA_E3 (mengisi L2.E3.PORSI_BERSAMA). Jangan mengisi kedua baris L2 itu.

**K-142 Penjualan internal TBS dan eliminasi.**
- Penjualan internal = jumlah atas kanal dari (pendapatan neto kanal E4 × porsi internal kanal itu) + jumlah yang sama untuk E3. Di masukan ini hanya kanal `PKS sendiri` E4 berporsi 1; porsi E3 kosong. Jadi penjualan internal = kg TBS ke PKS sendiri × biaya rata-rata per kg TBS (K-111, K-136b).
- Di sisi PKS, TBS yang sama dicatat sebagai pembelian bahan TBS kebun sendiri (K-26) pada harga bahan yang sama dengan biaya per kg TBS (K-25). Karena kg-nya sama (K-110) dan harganya sama, pembelian itu sama dengan penjualan internal (cek transfer kg dan Rp, memo, nol). Kuantitas ini tidak ditautkan registry: kesamaannya bergantung pada porsi kanal isian.

Eliminasi di lapis umum (sekali):
- Pendapatan bersih = jumlah pendapatan neto semua kanal kedua engine + penjualan produk ikutan (K-15) + penjualan pokok culling (nol) − penjualan internal.
- Beban pokok = beban pokok E3 (K-37) + beban pokok E4 (K-137) − penjualan internal. Sesudah eliminasi, biaya TBS kebun sendiri tercermin di biaya CPO, bukan di beban pokok TBS kebun.
- Dasar piutang dan dasar PPN keluaran setiap kanal sudah dikalikan (1 − porsi internal) di engine pemiliknya (K-14, K-113).
- Pembelian bersih untuk PPN masukan dan utang usaha bahan = pembelian bahan PKS (termasuk TBS kebun sendiri) + pembelian pupuk dan herbisida + pembelian bibit − penjualan internal (K-81, K-91). Bila pembelian TBS kebun sendiri tidak sama dengan penjualan internal, selisihnya ikut menjadi pembelian bersih.

Komisi lapis umum (K-41) memakai pendapatan neto kanal **sebelum** eliminasi.

**K-143 Penjumlahan ekspor kedua engine ke lapis umum.** Setiap angka yang dibaca lapis umum dari engine adalah jumlah angka E3 dan E4:

| Angka di lapis umum | E3 (PKS) | E4 (kebun) |
|---|---|---|
| Pendapatan neto per kanal | K-14 (+ pendapatan progres, nol) | K-113 |
| Pendapatan sampingan tunai | penjualan produk ikutan (K-15) | penjualan pokok culling (nol) |
| Penjualan internal (K-142) | nol | kanal `PKS sendiri` |
| Beban pokok | K-37 | K-137 |
| Beban penjualan engine (K-44) | beban olah dan jual produk ikutan (+ beban penjualan khusus, nol) | beban penjualan khusus (nol) |
| Overhead tunai (K-66, K-81, K-92) | pool 4–10 termasuk bagian mengikuti kegiatan + energi proses | pool 4–9 termasuk bagian mengikuti kegiatan |
| Pembelian (K-81, K-91) | pembelian bahan Rp (termasuk TBS kebun sendiri) | pembelian pupuk dan herbisida Rp + pembelian bibit |
| Persediaan (K-94) | bahan + barang dalam proses + CPO + produk ikutan | pupuk dan herbisida + TBS |
| Aset operasi lain (K-95) | aset kontrak (nol) | aset biologis (biaya akumulasi + penyesuaian nilai wajar, nol) |
| Liabilitas operasi lain (K-96) | nol (provisi, utang royalti, liabilitas kontrak, utang cukai, jaminan kemasan) | utang plasma (nol) |
| Upah harian kelompok LANGSUNG (K-52) | upah harian dan borongan PKS + biaya shift (nol) | upah harian jam kurang + upah borongan kebun |
| Biaya bersama yang dipikul (memo) | 35% dari LANGSUNG + TIDAK_LANGSUNG + STAF_PABRIK + penyusutan PABRIK | 65% dari jumlah yang sama |
| Laba (rugi) lain engine (K-100) | jaminan kemasan hangus (nol) | keuntungan nilai wajar (nol) |
| Kebutuhan operator dan pekerja harian (memo) | operator per tahap; pekerja harian PKS | orang per hamparan; pekerja harian kebun |

Pos ekspor lain (aset tetap engine, belanja dan penyusutan aset engine, beban keuangan engine, investasi, pendapatan investasi, PPh final, koreksi fiskal, kas dibatasi, bunga dikapitalisasi, pelepasan aset engine) nol di kedua engine. Khususnya, amortisasi tanaman menghasilkan (K-135) **tidak** diekspor sebagai penyusutan engine.
