## B. Kanal, volume, dan pendapatan

Paket ini memakai dua engine dalam satu entitas perkebunan dan pengolahan hasil perkebunan:
- **Engine pabrik (E3)**, konversi rendemen: karet remah, gula kristal, dan biji kakao kering, dengan produk ikutan tetes tebu serta ampas dan blotong. Kanal miliknya `pembeli domestik` dan `pembeli ekspor`. Nomor kebijakannya K-10 sampai K-38.
- **Engine kebun (E4)**, kohort biologis: blok karet belum menghasilkan, blok karet menghasilkan, petak tebu tanaman pertama, petak tebu keprasan, dan blok kakao menghasilkan. Hasilnya karet kering, tebu tebang, dan biji kakao basah. Kanal miliknya `pabrik pengolahan sendiri` dan `pembeli luar`. Nomor kebijakannya K-110 sampai K-137.

Sebagian besar hasil kebun diserahkan ke pabrik sendiri dengan harga sama dengan harga pokok per kg kebun, lalu dieliminasi. Aliran antar-engine (lingkup kanal, biaya bersama, harga transfer, eliminasi, urutan hitung) ada di K-140 sampai K-143. Kalimat "per kanal" di bagian engine hanya berlaku untuk kanal milik engine itu; kanal milik engine lain bernilai nol di engine ini.

**Urutan hitung yang disarankan untuk tiap bulan** (dasarnya K-141 dan K-142):
1. kuantitas pabrik: volume produksi, kg masuk tiap tahap, jam orang, dan upah harian pabrik (K-20 sampai K-23, K-33);
2. kuantitas kebun: populasi, populasi-hari, hasil, tebang, dan upah borongan kebun (K-118 sampai K-123a);
3. biaya SDM dan penyusutan lapis umum (bagian H dan I), karena upah harian kedua engine masuk biaya SDM LANGSUNG;
4. biaya kebun sampai harga pokok per kg hasil kebun (K-124 sampai K-136b);
5. harga bahan kebun sendiri di pabrik = harga pokok per kg itu, lalu biaya pabrik (K-24 sampai K-37);
6. lapis umum (bagian F sampai N).

### B.1 Engine pabrik (E3)

**K-10 Volume jual dan harga.** Pendapatan diakui pada bulan produk olahan dikirim ke pelanggan. Tidak ada pendapatan diterima di muka, kontrak menurut progres, atau konsinyasi.
- Volume jual per produk × kanal (kg) = input volume penjualan produk olahan × (1 + skenario volume).
- Harga jual = harga jual produk olahan per kg (tanpa PPN, tidak diindeks) × (1 + skenario harga).
- Pendapatan kotor = volume jual × harga jual.

Di masukan ini karet remah dan biji kakao kering dijual ke kedua kanal; gula kristal hanya ke `pembeli domestik`. Pasangan produk × kanal tanpa volume tidak menghasilkan pendapatan.
Input: L3.PRD10.VOL_JUAL_OLAHAN (mengisi L2.E3.VOL_JUAL), L3.PRD10.HARGA_OLAHAN (mengisi L2.E3.HARGA). Jangan mengisi L2.E3.VOL_JUAL dan L2.E3.HARGA.

**K-11 Potongan mutu.** Persen dari pendapatan kotor, per produk × kanal (premi atau diskon mutu, dipotong di faktur). Mengurangi pendapatan dan dasar PPN.
Input: L3.PRD10.POTONGAN_MUTU (mengisi L2.E3.DISKON_PCT; jangan mengisi L2.E3.DISKON_PCT).

**K-12 Klaim pelanggan.** Persen dari pendapatan **kotor** (bukan sesudah potongan). Mengurangi pendapatan dan dasar PPN pada bulan penjualan. Di masukan ini hanya karet remah dan biji kakao kering di `pembeli ekspor` yang punya klaim.
Input: L2.E3.KLAIM_PCT.

**K-13 Retur.** Retur = persen retur × (pendapatan kotor − potongan mutu), **tidak** dikurangi klaim. Diakui pada bulan penjualan dan mengurangi pendapatan dan dasar PPN. Barang retur dianggap rusak: **tidak** kembali ke persediaan, dan beban pokok tetap dihitung dari volume yang dikirim. Tidak ada biaya penanganan retur. Di masukan ini retur hanya ada di `pembeli domestik` (ketiga produk).
Input: L2.E3.RETUR_PCT.

**K-14 Pendapatan neto.** Per produk × kanal = kotor − potongan mutu − klaim − retur. Pendapatan neto per kanal (jumlah atas ketiga produk) adalah dasar piutang (K-90), dasar PPN keluaran (K-80), dan dasar komisi (K-41). Porsi penjualan internal kedua kanal pabrik kosong, jadi dasar tagihan dan dasar PPN = pendapatan neto.

**K-15 Penjualan produk ikutan.** Dua produk ikutan (tetes tebu, ampas dan blotong) terbentuk di proses gula (K-23a) dan dijual dari persediaannya (K-23b).
- Pendapatannya = kg produk ikutan terjual × harga jual produk ikutan × (1 + skenario harga). Disajikan sebagai bagian pendapatan bersih ("penjualan produk sampingan"), dianggap tunai (tanpa piutang), dan dikenai PPN keluaran penuh pada tarif umum (tanpa porsi kena PPN kanal).
- Beban olah dan jual produk ikutan = pendapatan produk ikutan × persen biaya jual jenis itu. Beban ini disajikan di beban penjualan (K-44), kena PPN masukan, dan masuk utang lain-lain.

Input: L3.PRD10.HARGA_IKUTAN_L3 (mengisi L2.E3.HARGA_IKUTAN), L3.PRD10.BIAYA_JUAL_IKUTAN (mengisi L2.E3.BIAYA_IKUTAN_PCT). Jangan mengisi L2.E3.HARGA_IKUTAN dan L2.E3.BIAYA_IKUTAN_PCT.

**K-16 Pendapatan pabrik yang diekspor ke lapis umum.** Pendapatan neto per kanal (K-14) dan penjualan produk ikutan (K-15). Pabrik tidak menjual ke engine lain: porsi penjualan internal pabrik kosong. Eliminasi penjualan kebun ke pabrik ada di K-142.
Input: L2.E3.PORSI_INTERNAL (kosong).

**K-17 Blok engine pabrik yang tidak dipakai bisnis ini.** Netral karena inputnya kosong:
- kontrak menurut progres, royalti dan iuran, cukai dan pita, pajak rokok, PPN berbasis harga eceran;
- cadangan penurunan nilai barang jadi, kemasan beredar dan jaminannya;
- aset tetap dan provisi yang dikelola engine;
- harga bahan dalam USD, tarif borongan per tahap dan per produk, bahan kembali ke proses (rework);
- shift cadangan dan biaya shift tambahan (K-22a);
- beban penjualan khusus engine.

Input: L2.E3.NILAI_KONTRAK, L2.E3.PCT_SELESAI, L2.E3.BEBAN_ROYALTI, L2.E3.HARI_BAYAR_ROYALTI, L2.E3.PUNGUT_TARIF, L2.E3.PUNGUT_PAJAK_PCT, L2.E3.PUNGUT_PORSI_KELUAR, L2.E3.PUNGUT_RUSAK_PCT, L2.E3.PUNGUT_DIO_PITA, L2.E3.PUNGUT_TUNDA_PCT, L2.E3.PUNGUT_HARI_TUNDA, L2.E3.PUNGUT_JAMINAN_PCT, L2.E3.PUNGUT_REFUND_PCT, L2.E3.PPN_HT_HJE, L2.E3.PPN_HT_TARIF, L2.E3.CAD_NRV_UNIT, L2.E3.KEMASAN, L2.E3.KEM_HARGA, L2.E3.KEM_BELI, L2.E3.KEM_KELUAR, L2.E3.KEM_KEMBALI_PCT, L2.E3.KEM_HILANG_PCT, L2.E3.KEM_PUTARAN, L2.E3.KEM_JAMINAN_UNIT, L2.E3.CAPEX_ASET_LAIN, L2.E3.DEPLESI_ASET_LAIN, L2.E3.BEBAN_PROVISI, L2.E3.AKRESI_LAIN, L2.E3.REALISASI_PROVISI, L2.E3.HARGA_USD, L2.E3.TARIF_BORONG, L2.E3.TARIF_BORONG_PRODUK, L2.E3.REWORK_PCT, L2.E3.SHIFT_CADANGAN, L2.E3.BIAYA_SHIFT_DASAR, L2.E3.BEBAN_JUAL_LAIN.
Saldo awal (nol): L2.E3.SALDO_ASET_LAIN, L2.E3.SALDO_PROVISI_LAIN, L2.E3.SALDO_UTANG_ROYALTI, L2.E3.SALDO_ASET_KONTRAK, L2.E3.SALDO_LIAB_KONTRAK, L2.E3.PITA_STOK_UNIT, L2.E3.PITA_SALDO, L2.E3.CUKAI_JADI_SALDO, L2.E3.UTANG_CUKAI, L2.E3.UTANG_PAJAK_ROKOK, L2.E3.CAD_NRV, L2.E3.KEM_PASAR, L2.E3.KEM_MILIK, L2.E3.SALDO_KEMASAN, L2.E3.SALDO_JAMINAN.

### B.2 Engine kebun (E4)

Istilah: "kohort" = blok atau petak tanaman yang dilacak bersama (dimensi `h`); "hamparan" = wilayah kerja kebun (dimensi `s`; di engine disebut kandang); "bahan" = pupuk serta pestisida dan herbisida (dimensi `m`). **Populasi** karet dan kakao dihitung dalam **pokok**; populasi tebu dihitung dalam **hektare** (kepadatan 1 per hektare). "Populasi-hari" = populasi × hari (di engine disebut ekor-hari). Semua hasil kebun diukur dalam kg. Populasi, populasi-hari, dan kg boleh pecahan.

**K-110 Volume jual hasil kebun.** Tidak ada input permintaan: hasil kebun yang dijual adalah pasokan di atas stok target. Volume jual per produk (kg) dihitung di K-136b.
- Volume jual per produk × kanal = volume jual produk × porsi kanal itu. Porsi kanal tiap produk harus berjumlah 1.
- Volume jual per kanal (dipakai K-40) = jumlah kg semua produk di kanal itu.

Volume ke kanal `pabrik pengolahan sendiri` adalah kuantitas transfer ke pabrik (K-142).
Input: L3.PRD10.PORSI_KANAL_KEBUN (mengisi L2.E4.PORSI_KANAL; jangan mengisi L2.E4.PORSI_KANAL).

**K-111 Harga jual dan pendapatan kotor kebun.** Pendapatan diakui pada bulan hasil dijual atau diserahkan.
- Kanal `pembeli luar`: harga jual daftar per kg per produk (tanpa PPN, tidak diindeks) diisi di lapis khusus.
- Kanal `pabrik pengolahan sendiri`: harga transfer = harga pokok rata-rata per kg produk itu **bulan itu** (K-136b) ÷ (1 + skenario harga).
- Harga jual = harga daftar × (1 + skenario harga). Untuk kanal pabrik sendiri, harga jual sesudah skenario tepat sama dengan harga pokok per kg bulan itu.
- Pendapatan kotor per produk × kanal = volume jual (K-110) × harga jual.

Input: L3.PRD10.HARGA_JUAL_LUAR (mengisi L2.E4.HARGA kanal pembeli luar). Harga transfer adalah rumus lapis khusus (tanpa isian) yang mengisi L2.E4.HARGA kanal pabrik sendiri. Jangan mengisi L2.E4.HARGA.

**K-112 Potongan, klaim, dan retur kebun.** Per produk × kanal:
- potongan = pendapatan kotor × persen potongan;
- klaim = pendapatan kotor × persen klaim;
- retur = (pendapatan kotor − potongan) × persen retur.

Ketiganya diakui pada bulan penjualan dan mengurangi pendapatan, dasar piutang, dan dasar PPN; retur tidak kembali ke persediaan. Di masukan ini hanya karet kering dan biji kakao basah di `pembeli luar` yang punya potongan; klaim dan retur kosong; kanal pabrik sendiri tanpa potongan.
Input: L2.E4.DISKON_PCT, L2.E4.KLAIM_PCT (kosong), L2.E4.RETUR_PCT (kosong).

**K-113 Pendapatan neto kebun.** Per produk × kanal = kotor − potongan − klaim − retur. Pendapatan neto per kanal = jumlah atas produk.
- Dasar tagihan (piutang) dan dasar PPN per kanal = pendapatan neto kanal × (1 − porsi penjualan internal kanal itu).
- Porsi penjualan internal kanal `pabrik pengolahan sendiri` = 1 (rumus lapis khusus, bukan isian); kanal `pembeli luar` = 0.

Jadi kanal pabrik sendiri tidak berpiutang dan tidak dikenai PPN.

**K-114 Penjualan populasi afkir.** Tidak dipakai: porsi afkir dijual dan harga afkir kosong, jadi nol. (Bila diisi: populasi di-culling × bobot akhir bulan × porsi dijual × harga per kg × (1 + skenario harga), tunai, kena PPN penuh.)
Input: L2.E4.PORSI_AFKIR_JUAL, L2.E4.HARGA_AFKIR (kosong).

**K-115 Beban penjualan khusus kebun.** Kosong (nol). Bila diisi: nominal per kanal per bulan, ke beban penjualan, dasar PPN masukan, dan utang lain-lain, tanpa akrual.
Input: L2.E4.BEBAN_JUAL_LAIN (kosong).

**K-116 Pendapatan kebun yang diekspor ke lapis umum.** Pendapatan neto per kanal (K-113), termasuk kanal pabrik sendiri, + penjualan afkir (nol). Penjualan internal kebun = pendapatan neto kanal pabrik sendiri × 1; eliminasinya di K-142.

**K-117 Blok engine kebun yang tidak dipakai bisnis ini.** Netral karena inputnya kosong:
- mati saat tanam, culling, hari hamparan kosong, bobot saat masuk, pemakaian bahan sekali per populasi masuk;
- harga bahan dalam USD, susut pengolahan hasil;
- nilai wajar aset biologis (K-135a), kemitraan plasma (K-135b), penjualan afkir (K-114);
- penanda pakan (hanya membentuk rasio konversi pakan, memo).

Input: L2.E4.MATI_TIBA_PCT, L2.E4.CULL_PCT, L2.E4.HARI_KOSONG, L2.E4.BOBOT_MASUK, L2.E4.DOSIS_MASUK, L2.E4.HARGA_USD, L2.E4.SUSUT_PROSES, L2.E4.TANDA_PAKAN, L2.E4.FCR_AKTUAL.

---

## C. Kapasitas dan proses pabrik (E3); populasi, pertumbuhan, dan hasil kebun (E4)

### C.1 Engine pabrik (E3): tahap, rute, rendemen, dan rencana produksi

**K-20 Jam tersedia (shift dasar).** Jam tersedia per tahap = hari kerja (K-05) × jumlah shift × jam olah per shift × jumlah lini × (1 − persen waktu henti tahap itu).
Input: L3.PRD10.SHIFT_TAHAP, L3.PRD10.JAM_SHIFT_TAHAP, L3.PRD10.LINI_TAHAP, L3.PRD10.HENTI_TAHAP (masing-masing mengisi L2.E3.SHIFT, L2.E3.JAM_SHIFT, L2.E3.LINI, L2.E3.HENTI_PCT; jangan mengisi keempat baris L2 itu).
Input yang hanya dipakai pembanding kapasitas dan cek jumlah orang (tidak memengaruhi laporan): L3.PRD10.KAP_JAM_TAHAP (kg masuk per jam per lini; mengisi L2.E3.KAP_JAM), L3.PRD10.ORANG_LINI (mengisi L2.E3.ORANG_PER_LINI), L2.E3.HC_HARIAN.

**K-21 Rute dan rendemen.** Tujuh tahap, dengan urutan tetap dari hulu ke hilir:
1. penggilingan dan pencucian karet;
2. pengeringan karet;
3. pengepresan dan kemas karet;
4. penggilingan tebu dan ekstraksi nira;
5. pemurnian dan kristalisasi gula;
6. fermentasi kakao;
7. pengeringan kakao.

Rute tiap produk:
- karet remah melewati tahap 1–3;
- gula kristal melewati tahap 4–5;
- biji kakao kering melewati tahap 6–7.

Tahap yang tidak dilalui ditandai "tidak melalui tahap" = YA (14 pasangan produk × tahap). Di tahap itu produk tidak masuk: kg masuk, kg keluar, jam mesin, jam orang, energi, dan produk ikutan semuanya nol, dan rendemennya dianggap 1 (tidak memengaruhi hitungan tahap lain).

Rendemen suatu tahap = kg keluar bagus ÷ kg masuk tahap itu; kg keluar tahap = kg masuk × rendemen. Kg keluar tahap terakhir rute = volume produksi (kg barang jadi, K-23). Karena itu:
- kg masuk tahap s pada rute produk = volume produksi ÷ hasil kali rendemen semua tahap rute dari s sampai tahap terakhir rute (termasuk s);
- **input produksi** = kg masuk tahap pertama rute = volume produksi ÷ hasil kali rendemen semua tahap rute.

Rendemen **tidak** dikurangi porsi produk ikutan. Selisih 1 − rendemen − jumlah porsi produk ikutan tahap itu adalah susut tak terpakai (memo). Rendemen kosong di tahap yang dilalui berarti 1 (tidak terjadi di masukan ini).
Input: L3.PRD10.REND_TAHAP (mengisi L2.E3.REND_PCT; jangan mengisi L2.E3.REND_PCT), L2.E3.TIDAK_LEWAT.

**K-22 Jam mesin, jam orang, utilisasi.**
- Jam mesin per tahap = jumlah atas produk dari kg **masuk** tahap × jam mesin per kg masuk. Jam orang per tahap dihitung dengan cara yang sama memakai jam orang per kg masuk.
- Jam mesin dan jam orang **per produk** = jumlah atas ketujuh tahap.
- Utilisasi tahap = jam mesin ÷ jam tersedia shift dasar (K-20); boleh di atas 1; tahap dengan jam tersedia nol berutilisasi nol.
- Utilisasi penentu = utilisasi tertinggi di antara ketujuh tahap.

Di masukan ini tahap penentu adalah penggilingan tebu di Januari dan Maret, dan pengeringan kakao di Februari.
Input: L3.PRD10.JAM_MESIN_KG (mengisi L2.E3.JAM_MESIN_UNIT; jangan mengisi L2.E3.JAM_MESIN_UNIT), L2.E3.JAM_ORANG_UNIT (diisi langsung).

**K-22a Shift tambahan pabrik.** Engine pabrik punya blok shift cadangan, tetapi di masukan ini shift cadangan dan biaya per shift kosong. Jadi tidak ada shift yang dibuka, biaya shift nol, dan jam tersedia termasuk shift tambahan = jam tersedia shift dasar. Bila diisi, aturan PRD-11 berlaku:
- shift dibuka = min(shift cadangan; kekurangan jam ÷ jam satu shift, dibulatkan ke atas);
- biaya shift = shift dibuka × biaya per shift × indeks upah × (1 + skenario upah), ditambahkan di upah harian lapis umum (K-52), bukan di upah harian engine (K-33).

Kebutuhan operator per tahap (orang per lini × lini × shift) hanya untuk cek jumlah orang (memo).
Input: L2.E3.SHIFT_CADANGAN, L2.E3.BIAYA_SHIFT_DASAR (kosong).

**K-23 Rencana barang jadi.** Per produk:
- target stok akhir barang jadi (kg) = volume jual produk itu **bulan berikut** (semua kanal, K-03) × hari stok barang jadi ÷ hari kalender **bulan itu**;
- kg dihapus (susut gudang) = stok barang jadi awal bulan × persen susut gudang;
- volume produksi = volume jual + target stok akhir + kg dihapus − stok awal, minimal nol;
- stok akhir = stok awal + produksi − jual − dihapus.

Input: L3.PRD10.DIO_JADI_L3 (mengisi L2.E3.DIO_JADI), L3.PRD10.SUSUT_GUDANG (mengisi L2.E3.PENGHAPUSAN_PCT). Jangan mengisi L2.E3.DIO_JADI dan L2.E3.PENGHAPUSAN_PCT.
Saldo awal: L2.E3.STOK_JADI_UNIT.

**K-23a Produk ikutan terbentuk dan kreditnya.** Produk ikutan terbentuk = kg **masuk** tahap asalnya × porsi produk ikutan per kg masuk tahap itu. Di masukan ini hanya gula kristal yang menghasilkan produk ikutan:
- ampas dan blotong: di penggilingan tebu dan ekstraksi nira, dan di pemurnian dan kristalisasi gula;
- tetes tebu: di pemurnian dan kristalisasi gula.

Jumlah per jenis = jumlah atas produk dan tahap.
- Nilai realisasi neto (NRV) per kg = harga jual produk ikutan × (1 + skenario harga) × (1 − persen biaya jual jenis itu).
- Produk ikutan masuk persediaannya pada NRV: nilai masuk = kg terbentuk × NRV.
- Jumlah yang sama **mengurangi** biaya produksi produk utama asalnya: kredit produk ikutan per produk = jumlah atas jenis dari (kg terbentuk asal produk itu × NRV jenis itu).

Input: L3.PRD10.KOEF_IKUTAN_TAHAP (mengisi L2.E3.KOEF_IKUTAN; jangan mengisi L2.E3.KOEF_IKUTAN).

**K-23b Persediaan dan penjualan produk ikutan.** Per jenis:
- target stok akhir (kg) = kg terbentuk **bulan berikut** (K-03) × hari stok produk ikutan ÷ hari kalender bulan itu;
- kg terjual = max(0; stok awal + kg terbentuk − target stok akhir);
- stok akhir = stok awal + terbentuk − terjual;
- nilai rata-rata per kg = (saldo Rp awal + nilai masuk bulan itu) ÷ (stok awal + kg terbentuk); nol bila pembaginya nol;
- beban pokok produk ikutan = kg terjual × nilai rata-rata; masuk beban pokok penjualan (K-37);
- saldo akhir Rp = saldo awal + nilai masuk − beban pokok produk ikutan.

Pendapatannya (K-15) memakai harga jual penuh, bukan NRV.
Input: L3.PRD10.DIO_IKUTAN_L3 (mengisi L2.E3.DIO_IKUTAN; jangan mengisi L2.E3.DIO_IKUTAN).
Saldo awal: L2.E3.STOK_IKUTAN_UNIT, L2.E3.SALDO_IKUTAN.

### C.2 Engine kebun (E4): populasi, pertumbuhan, hasil, dan kapasitas hamparan

**K-118 Kohort dan hamparan.** Tiap kohort ditempatkan di satu hamparan, diisi sebagai teks nama anggota hamparan (ejaan persis seperti di `anggota.csv`):
- blok karet belum menghasilkan dan blok karet menghasilkan di `hamparan karet`;
- kedua petak tebu di `hamparan tebu`;
- blok kakao menghasilkan di `hamparan kakao`.

Penempatan dipakai untuk tiga hitungan per hamparan: populasi-hari terisi dan utilisasi (K-123), jam orang dan jam kurang (K-123a), serta upah borongan dan premi per populasi-hari (K-123a, K-52). Semua hitungan lain per kohort.
Input: L3.PRD10.HAMPARAN_BLOK (mengisi L2.E4.KANDANG_H; jangan mengisi L2.E4.KANDANG_H).

**K-118a Populasi masuk (tanam atau sisip).** Populasi masuk kohort bulan itu = luas ditanam atau disisip bulan itu (ha) × kepadatan (populasi per ha).
- Di masukan ini: sisip 20 ha blok karet belum menghasilkan di Februari (× 500 pokok per ha) dan tanam 120 ha petak tebu tanaman pertama di Januari (× 1).
- Kohort tanpa isian luas tanam tidak punya populasi masuk.

Kepadatan juga dipakai jam orang per populasi-hari (K-123a). Luas kohort (ha) adalah basis alokasi pool 3 dan 5 (K-129) dan hanya memo untuk biaya per ha dan hasil per ha; luas tidak menghitung populasi.
Input: L3.PRD10.LUAS_TANAM, L3.PRD10.KEPADATAN (hasilnya mengisi L2.E4.MASUK; jangan mengisi L2.E4.MASUK), L3.PRD10.LUAS_BLOK (mengisi L2.E4.LUAS_H; jangan mengisi L2.E4.LUAS_H).

**K-119 Mutasi populasi.** Per kohort, berurutan:
1. Populasi tersedia = populasi akhir bulan lalu + populasi masuk.
2. Populasi mati = populasi tersedia × persen mati bulanan.
3. Populasi hidup sebelum tebang = populasi tersedia × (1 − persen mati).
4. Populasi ditebang = populasi hidup sebelum tebang × porsi petak ditebang bulan itu. Hanya petak tebu keprasan yang punya porsi tebang; kohort lain nol.
5. Populasi akhir = populasi akhir bulan lalu + populasi masuk − mati − ditebang.

Regenerasi keprasan sesudah tebang tidak dimodelkan: hektare yang ditebang keluar dari kohort.
Input: L3.PRD10.MORT_POPULASI (mengisi L2.E4.MORT_PCT), L3.PRD10.PORSI_TEBANG (mengisi L2.E4.PORSI_PANEN). Jangan mengisi L2.E4.MORT_PCT dan L2.E4.PORSI_PANEN.
Saldo awal: L2.E4.POP per kohort. L2.E4.MASUK_KUM dan L2.E4.KELUAR_KUM hanya membentuk deplesi kumulatif (memo).

**K-120 Populasi-hari.** Per kohort:
- populasi-hari terisi = [populasi akhir bulan lalu + (masuk − mati − ditebang) × porsi bulan] × hari kalender;
- porsi bulan adalah satu angka per kohort untuk seluruh mutasi bersih bulan itu. Di masukan ini porsi bulan 0,5 untuk blok karet belum menghasilkan dan petak tebu tanaman pertama, dan **kosong (nol)** untuk tiga kohort lain. Jadi mati dan tebang di kohort itu tidak mengurangi populasi-hari bulan itu.
- populasi-hari produktif = populasi-hari terisi × porsi populasi menghasilkan. Porsi itu 1 untuk blok karet menghasilkan dan blok kakao menghasilkan, dan 0 untuk tiga kohort lain.

Input: L2.E4.PORSI_BULAN, L3.PRD10.PORSI_PRODUKTIF_BLOK (mengisi L2.E4.PORSI_PRODUKTIF; jangan mengisi L2.E4.PORSI_PRODUKTIF).

**K-121 Umur dan biomassa.** Dihitung per kohort pada akhir bulan, dengan dua keadaan:
- **Bulan tanpa populasi masuk:** umur = umur akhir bulan lalu + hari kalender; bobot per populasi = bobot akhir bulan lalu + pertambahan harian × hari kalender.
- **Bulan dengan populasi masuk** (berapa pun jumlahnya): umur = umur saat tercatat + hari kalender × porsi bulan; bobot = 0 + pertambahan harian × hari kalender × porsi bulan (bobot saat masuk kosong).

Pada keadaan kedua, umur dan bobot populasi lama **tidak** dirata-ratakan: seluruh kohort memakai angka populasi masuk. Di masukan ini umur blok karet belum menghasilkan turun di Februari karena sisip; tidak berpengaruh ke uang karena kohort itu tidak diamortisasi.

Bobot hanya berarti untuk tebu: biomassa tebu (kg per ha), dengan pertambahan harian = pertambahan biomassa per ha per hari. Untuk karet dan kakao bobot nol.
- Bobot populasi = populasi akhir × bobot akhir bulan (memo).
- Kg ditebang = populasi ditebang (ha) × bobot **akhir bulan itu** (kg per ha), bukan bobot tengah bulan.

Input: L3.PRD10.UMUR_TANAM (mengisi L2.E4.UMUR_MASUK), L3.PRD10.PERTUMBUHAN_TEBU (mengisi L2.E4.ADG). Jangan mengisi L2.E4.UMUR_MASUK dan L2.E4.ADG.
Saldo awal: L2.E4.UMUR, L2.E4.BOBOT per kohort; L2.E4.KG_HIDUP dan L2.E4.HASIL_KG_KUM (memo).

**K-122 Hasil berulang dan keluaran kohort.** Per kohort:
- satuan hasil = populasi-hari produktif (K-120) × target hasil per populasi produktif per hari × (1 + skenario volume);
- hasil berulang (kg) = satuan hasil × berat per satuan hasil (kg). Di masukan ini hasil berulang ada di blok karet menghasilkan (sadap; target turun di Februari–Maret karena gugur daun) dan blok kakao menghasilkan;
- keluaran kohort (kg) = hasil berulang + kg ditebang (K-121). Keluaran ini basis alokasi pool 8 (K-129) dan dasar hasil rata-rata per hamparan (K-123a).

Input: L3.PRD10.TARGET_HASIL (mengisi L2.E4.HASIL_EKOR_HARI), L3.PRD10.BERAT_PER_HASIL (mengisi L2.E4.BERAT_HASIL). Jangan mengisi L2.E4.HASIL_EKOR_HARI dan L2.E4.BERAT_HASIL.

**K-122a Shift tambahan kebun.** Engine kebun **tidak punya** blok shift tambahan. Kekurangan jam pekerja bulanan ditutup pekerja harian per jam (K-123a, K-52), tanpa jenjang dan tanpa pembulatan.

**K-123 Kapasitas dan utilisasi hamparan.**
- Kapasitas populasi-hari hamparan = jumlah hanca atau petak kerja × populasi per hanca × (hari kalender − hari kosong; hari kosong kosong).
- Populasi-hari terisi hamparan = jumlah populasi-hari terisi semua kohort di hamparan itu.
- Utilisasi rata-rata = jumlah populasi-hari terisi semua hamparan ÷ jumlah kapasitas semua hamparan. Ini rasio dua jumlah, bukan rata-rata utilisasi per hamparan.

Jumlah ini mencampur pokok-hari karet dan kakao dengan hektare-hari tebu, sehingga tebu praktis tidak berpengaruh pada utilisasi rata-rata.
Input: L3.PRD10.JML_PLOT (mengisi L2.E4.JML_KANDANG), L3.PRD10.POPULASI_PLOT (mengisi L2.E4.KAP_EKOR). Jangan mengisi L2.E4.JML_KANDANG dan L2.E4.KAP_EKOR.

**K-123a Jam orang, jam kurang, dan tarif borongan per populasi-hari.**
1. Jam orang per populasi-hari kohort = hari kerja per ha per tahun × jam per hari kerja ÷ kepadatan ÷ 12 ÷ hari kalender bulan itu (nol bila kepadatan kosong).
2. Jam orang kohort = populasi-hari terisi × jam orang per populasi-hari. Jam orang dibutuhkan hamparan = jumlah atas kohort di hamparan itu.
3. Kebutuhan pekerja bulanan hamparan = jumlah hanca × pekerja per hanca. Jam orang tersedia = kebutuhan itu × jam kerja per orang per hari × **hari kerja** (K-05).
4. Jam kurang hamparan = jam dibutuhkan − jam tersedia, **minimal nol**, dihitung per hamparan. Kelebihan jam di satu hamparan tidak menutup kekurangan hamparan lain. Di masukan ini jam kurang hanya timbul di Februari, di hamparan karet dan hamparan kakao.
5. Hasil rata-rata per populasi-hari hamparan = jumlah keluaran kohort (K-122) di hamparan itu ÷ jumlah populasi-hari terisi kohort di hamparan itu; nol bila pembaginya nol.
6. Upah borongan dan premi per populasi-hari hamparan = borongan perawatan per populasi-hari + premi sadap, tebang, atau panen per kg × hasil rata-rata (butir 5). Tarif ini pada harga Desember 2026; indeks upah dikalikan di K-52.

Jumlah pekerja harian hanya dipakai cek kecukupan pekerja (memo).
Input: L3.PRD10.HK_HA_TAHUN, L3.PRD10.JAM_PER_HK (lewat butir 1 mengisi L2.E4.JAM_ORANG_EKOR_HARI; jangan mengisi L2.E4.JAM_ORANG_EKOR_HARI), L3.PRD10.PEKERJA_PLOT (mengisi L2.E4.ORANG_PER_KANDANG), L2.E4.JAM_ORANG_HARI, L3.PRD10.BORONG_RAWAT, L3.PRD10.PREMI_KG (lewat butir 6 mengisi L2.E4.TARIF_UPAH_EKOR; jangan mengisi L2.E4.TARIF_UPAH_EKOR dan L2.E4.ORANG_PER_KANDANG), L2.E4.HC_HARIAN.

---

## D. Bahan dan energi

### D.1 Engine pabrik (E3): bahan dan energi proses

**K-24 Pemakaian bahan pabrik.** Dua jalur, dijumlahkan per produk × bahan, lalu dikali (1 + persen selisih pemakaian bahan itu):
- **Jalur masuk:** input produksi (K-21) × kg bahan per kg input produksi. Porsinya per bulan:
  - karet remah: karet kebun sendiri + karet petani (jumlah porsinya 1), dalam kg kering;
  - gula kristal: tebu kebun sendiri + tebu rakyat (jumlah 1), ditambah jasa tebang dan angkut tebu dengan porsi yang sama dengan tebu kebun sendiri (jadi kg jasa tebang = kg tebu kebun sendiri);
  - biji kakao kering: biji kakao basah kebun sendiri + petani (jumlah 1).
- **Jalur keluar:** volume produksi (kg barang jadi, K-23) × pemakaian per kg barang jadi:
  - kemasan dan karung (satuan per kg produk), untuk ketiga produk;
  - bahan penolong olah (kg per kg), untuk karet remah dan gula kristal. Walaupun label isiannya "per kg masuk", isian ini dikalikan kg **barang jadi**, bukan kg masuk.

Selisih pemakaian: bahan penolong 2% dan kemasan 1%; bahan lain kosong. Pemakaian per bahan = jumlah atas produk.
Input: L3.PRD10.PORSI_BAHAN_MASUK (mengisi L2.E3.RESEP_MASUK), L3.PRD10.KEMASAN_KG, L3.PRD10.PENOLONG_KG (mengisi L2.E3.RESEP_KELUAR kemasan dan bahan penolong), L2.E3.SELISIH_PAKAI. Jangan mengisi L2.E3.RESEP_MASUK dan L2.E3.RESEP_KELUAR.

**K-25 Harga bahan pabrik.** Harga beli per satuan (tanpa PPN, tidak diindeks):
- karet kebun sendiri, tebu kebun sendiri, biji kakao basah kebun sendiri: harga pokok per kg hasil kebun bulan itu (K-136b), lewat harga transfer (K-142);
- karet petani: harga lump per kg basah ÷ kadar karet kering (nol bila kadar kosong);
- biji kakao basah petani: harga biji basah dari petani;
- tebu rakyat: porsi gula untuk petani × rendemen gula bulan itu × harga gula acuan bagi hasil. Rendemen gula = volume produksi gula kristal ÷ input produksi gula kristal (K-21), yaitu hasil kali rendemen kedua tahap gula;
- jasa tebang dan angkut tebu, bahan penolong olah, kemasan dan karung: tarif atau harga per satuan.

Harga bahan = harga beli ÷ (1 − refaksi bahan itu) × (1 + skenario bahan); nol bila (1 − refaksi) nol. Refaksi diisi hanya untuk karet petani (3%) dan biji kakao basah petani (2%).
- Kg pemakaian, pembelian, dan stok adalah kg **bersih** sesudah refaksi.
- Untuk bahan kebun sendiri, harga transfer sudah disesuaikan sehingga refaksi dan skenario bahan tidak mengubah harga: harga bahan = harga pokok per kg kebun.

Input: L3.PRD10.HARGA_BASAH_KARET, L3.PRD10.KKK_PCT, L3.PRD10.HARGA_BASAH_KAKAO, L3.PRD10.PORSI_PETANI, L3.PRD10.HARGA_GULA_REF, L3.PRD10.HARGA_JASA_TEBANG, L3.PRD10.HARGA_PENOLONG, L3.PRD10.HARGA_KEMASAN (langsung atau lewat rumus lapis khusus mengisi L2.E3.HARGA_LOKAL; jangan mengisi L2.E3.HARGA_LOKAL), L2.E3.REFAKSI_PCT.

**K-26 Pembelian bahan pabrik.** Per bahan:
- target stok akhir = pemakaian bahan **bulan berikut** (K-03) × hari stok bahan ÷ hari kalender bulan itu;
- pembelian (satuan) = pemakaian + target stok akhir − stok awal, minimal nol;
- pembelian (Rp) = pembelian satuan × harga bahan bulan itu (K-25).

Hari stok tebu kebun sendiri, kakao kebun sendiri, dan jasa tebang nol, jadi pembeliannya = pemakaiannya. Karet kebun sendiri punya hari stok 2.
Input: L3.PRD10.DIO_BAHAN_PABRIK (mengisi L2.E3.DIO_BAHAN; jangan mengisi L2.E3.DIO_BAHAN).

**K-27 Metode biaya bahan pabrik: rata-rata tertimbang bulanan.** Per bahan:
- harga rata-rata = (saldo Rp awal + pembelian Rp) ÷ (stok awal + pembelian satuan); nol bila pembaginya nol;
- pemakaian Rp = pemakaian satuan × harga rata-rata;
- saldo akhir Rp = saldo awal + pembelian − pemakaian;
- biaya bahan per produk = pemakaian produk itu × harga rata-rata bahan.

Saldo awal: L2.E3.STOK_UNIT, L2.E3.SALDO_BAHAN.

**K-28 Energi proses.** Dibebankan langsung ke produk sebagai biaya variabel, tidak lewat pool: kg **masuk** tahap × pemakaian energi per kg masuk × harga energi × indeks inflasi × (1 + skenario energi), dijumlah atas tahap dan jenis energi.
- Listrik jaringan dipakai di ketujuh tahap pada rute masing-masing produk.
- Bahan bakar dryer dan boiler dipakai di pengeringan karet, penggilingan tebu, dan pengeringan kakao.

Input: L3.PRD10.ENERGI_KG (mengisi L2.E3.ENERGI_UNIT), L3.PRD10.HARGA_ENERGI_L3 (mengisi L2.E3.HARGA_ENERGI). Jangan mengisi L2.E3.ENERGI_UNIT dan L2.E3.HARGA_ENERGI.

### D.2 Engine kebun (E4): pupuk, pestisida, dan bibit

**K-124 Pemakaian bahan per populasi-hari.** Per kohort × bahan: pemakaian per populasi-hari = dosis per populasi per tahun ÷ 12 ÷ hari kalender **bulan itu**. Untuk tebu, dosis diisi per hektare per tahun.
Input: L3.PRD10.DOSIS_TAHUN (lewat rumus ini mengisi L2.E4.KONS_EKOR_HARI; jangan mengisi L2.E4.KONS_EKOR_HARI).

**K-125 Pemakaian bahan kebun.** Per kohort × bahan:
- pemakaian standar = populasi-hari terisi (K-120) × pemakaian per populasi-hari (pemakaian sekali per populasi masuk kosong);
- pemakaian rencana = pemakaian standar × (1 + persen selisih pemakaian bahan itu). Selisih pemakaian hanya diisi untuk pupuk (2%).

Pemakaian per bahan = jumlah pemakaian rencana semua kohort.
Input: L2.E4.SELISIH_PAKAI.

**K-126 Harga, pembelian, dan stok bahan kebun.** Per bahan:
- harga bahan = harga beli × (1 + skenario bahan), tanpa PPN, tidak diindeks (harga pupuk naik di Maret);
- target stok akhir = pemakaian **bulan berikut** (K-03) × hari stok ÷ hari kalender bulan itu;
- unit dibeli = pemakaian + target stok akhir − stok awal, minimal nol;
- stok akhir = stok awal + unit dibeli − pemakaian;
- nilai pembelian = unit dibeli × harga bahan.

Karena target stok memakai pemakaian bulan berikut, hitung dahulu populasi dan populasi-hari ketiga bulan.
Input: L3.PRD10.HARGA_PUPUK, L3.PRD10.HARGA_PESTISIDA (mengisi L2.E4.HARGA_LOKAL), L3.PRD10.DIO_BAHAN_KEBUN (mengisi L2.E4.DIO_BAHAN). Jangan mengisi L2.E4.HARGA_LOKAL dan L2.E4.DIO_BAHAN.
Saldo awal: L2.E4.STOK_UNIT.

**K-127 Persediaan bahan kebun: rata-rata tertimbang bulanan.** Per bahan:
- harga rata-rata = (saldo Rp awal + nilai pembelian) ÷ (stok awal + unit dibeli); nol bila pembaginya nol;
- nilai bahan dipakai = pemakaian × harga rata-rata;
- saldo akhir Rp = saldo awal + pembelian − pemakaian;
- biaya bahan per kohort = jumlah atas bahan dari (pemakaian rencana kohort itu × harga rata-rata bahan).

Saldo awal: L2.E4.SALDO_BAHAN.

**K-128 Bibit dan bahan tanam.** Pembelian bibit per kohort = populasi masuk (K-118a) × harga bibit per populasi. Untuk tebu, harga diisi per hektare. Pembelian bibit:
- tidak diindeks dan tidak terkena skenario;
- langsung menambah aset biologis (K-135), tidak lewat persediaan;
- bersama pembelian bahan (K-126) adalah "pembelian kebun" yang dipakai PPN masukan (K-81) dan utang usaha (K-91).

Input: L3.PRD10.BIBIT_HARGA (mengisi L2.E4.HARGA_MASUK; jangan mengisi L2.E4.HARGA_MASUK).

---

## E. Pool biaya, aset biologis, beban pokok, dan aliran antar-engine

### E.1 Engine pabrik (E3): upah langsung, overhead pabrik, dan beban pokok

**K-29 Pool overhead pabrik.** Sepuluh pool (nama anggota `g` pabrik sesuai urutan), dengan sifat dan basis alokasi:

| No | Pool | Isi | Sifat | Basis alokasi ke produk |
|---|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM TIDAK_LANGSUNG (K-58) × porsi bersama pabrik | SEMI | jam orang |
| 2 | staf pabrik | Biaya SDM STAF_PABRIK × porsi bersama pabrik | TETAP | jam orang |
| 3 | penyusutan pabrik | Penyusutan aset tetap dan aset hak guna bertujuan PABRIK × porsi bersama pabrik | TETAP | jam mesin |
| 4 | listrik pabrik | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | jam mesin |
| 5 | air dan utilitas | Bagian dasar: dasar × indeks inflasi | SEMI | jam mesin |
| 6 | pemeliharaan mesin | Bagian dasar: dasar × indeks inflasi | SEMI | jam mesin |
| 7 | pemeliharaan bangunan | Dasar × indeks inflasi | TETAP | luas per produk |
| 8 | rumah tangga pabrik | Dasar × indeks inflasi | TETAP | jam orang |
| 9 | mutu dan laboratorium | Dasar × indeks inflasi | TETAP | volume produksi (kg jadi) |
| 10 | asuransi pabrik | Dasar × indeks inflasi | TETAP | jam mesin |

Porsi biaya bersama pabrik = 0,38 (K-141). Jam orang dan jam mesin per produk menurut K-22, volume produksi menurut K-23.
Input: L2.E3.POOL_LISTRIK_DASAR, L2.E3.POOL_AIR_DASAR, L2.E3.POOL_PEML_MESIN_DASAR, L2.E3.POOL_PEML_BANG_DASAR, L2.E3.POOL_RT_PABRIK_DASAR, L2.E3.POOL_MUTU_DASAR, L2.E3.POOL_ASURANSI_PABRIK_DASAR, L2.E3.LUAS_PRODUK; porsi bersama: K-141.

**K-29a Bagian pool pabrik yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 punya tarif per **jam mesin**, pada harga Desember 2026; ketiganya diisi.
- Bagian mengikuti kegiatan = tarif × jumlah jam mesin semua produk bulan itu (K-22) × indeks inflasi, dan untuk listrik juga × (1 + skenario energi).
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk overhead tunai, dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke produk menurut porsi jam mesin produk terhadap jumlah jam mesin semua produk, seluruhnya variabel, tanpa faktor serap.

Input: L2.E3.POOL_LISTRIK_TARIF, L2.E3.POOL_AIR_TARIF, L2.E3.POOL_PEML_MESIN_TARIF.

**K-30 Pemisahan variabel dan tetap pabrik.** Bagian variabel pool = nilai pool (pool 4–6: bagian dasar saja) × porsi variabel pool itu; sisanya tetap. Porsi variabel diisi untuk SDM tidak langsung, listrik pabrik, air dan utilitas, pemeliharaan mesin, serta mutu dan laboratorium; pool lain seluruhnya tetap.
Input: L2.E3.POOL_VAR_PCT.

**K-31 Kapasitas normal pabrik dan beban kapasitas menganggur (PSAK 202).**
- Faktor serap = min(1; utilisasi penentu (K-22) ÷ utilisasi kapasitas normal).
- Bagian tetap yang diserap produk = bagian tetap × faktor serap. Bagian tetap yang tidak terserap langsung menjadi "Beban kapasitas menganggur" di beban pokok penjualan bulan itu.
- Bila jumlah basis suatu pool atas semua produk nol, bagian variabel dan bagian tetap terserap pool itu juga masuk beban kapasitas menganggur (tidak terjadi di masukan ini).

Di masukan ini faktor serap di bawah 1 hanya di Februari.
Input: L2.E3.KAP_NORMAL.

**K-32 Urutan dan cara alokasi overhead pabrik.**
1. Kumpulkan sepuluh pool (K-29; pool 4–6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke produk menurut porsi basis produk itu terhadap jumlah basis semua produk.
5. Tambahkan bagian mengikuti kegiatan per produk (K-29a). Hasilnya **overhead per produk**.

Tidak ada alokasi bertahap antarpool. Energi proses dan upah langsung tidak masuk pool.

**K-33 Upah langsung pabrik.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58) × porsi biaya bersama pabrik (0,38) dialokasikan ke produk menurut porsi jam orang produk (semua tahap) terhadap jumlah jam orang semua produk. Biaya SDM LANGSUNG itu sudah memuat upah harian kedua engine (K-52). Tidak ada penelusuran per tahap, dan tidak terkena faktor serap.
**Upah harian pabrik** (pos rinci L2.E3.UPAH_VARIABEL) = jam orang di tahap berbasis JAM × tarif jam harian × indeks upah × (1 + skenario upah).
- Basis upah tahap diisi sebagai atribut anggota tahap: JAM di pengepresan dan kemas karet dan di fermentasi kakao; BULANAN di lima tahap lain. Tidak ada tahap BORONG.
- Pos ini **tidak** memuat biaya shift tambahan (nol di sini) dan **tidak** memuat upah borongan dan harian kebun (K-52).

Input: L2.E3.BASIS_UPAH (atribut anggota `s` pabrik), L1.9.TARIF_JAM_HARIAN.

**K-34 Biaya produksi dan barang dalam proses.** Per produk:
- biaya produksi bulan itu = biaya bahan (K-27) + upah langsung (K-33) + energi proses (K-28) + overhead per produk (K-32) − kredit produk ikutan (K-23a);
- saldo akhir barang dalam proses (Rp) = biaya produksi bulan itu × hari WIP produk ÷ hari kalender bulan itu. WIP tidak dilacak dalam kg;
- biaya selesai = biaya produksi + WIP awal − WIP akhir (− varians, nol pada bulan BP).

Input: L2.E3.HARI_WIP.
Saldo awal: L2.E3.SALDO_WIP.

**K-35 Barang jadi: rata-rata tertimbang bulanan.** Per produk:
- biaya per kg = (saldo barang jadi awal Rp + biaya selesai) ÷ (stok barang jadi awal + volume produksi); nol bila pembaginya nol;
- beban pokok produk = volume jual (semua kanal) × biaya per kg;
- susut gudang = kg dihapus (K-23) × biaya per kg, ke beban pokok penjualan;
- saldo akhir = saldo awal + biaya selesai − beban pokok − susut gudang.

Saldo awal: L2.E3.SALDO_JADI.

**K-36 Varians produksi pabrik.** Pada bulan BP varians nol.
Input: L2.E3.COGM_GL, L2.E3.COGM_KARTU, L2.E3.PAKAI_GL, L2.E3.SUSUT_UKUR (kosong pada bulan BP).

**K-37 Beban pokok penjualan pabrik.** Jumlah atas produk dari:
- beban pokok produk (K-35) + susut gudang (K-35);
- \+ beban kapasitas menganggur (K-31);
- \+ beban pokok produk ikutan terjual (K-23b);
- \+ varians (nol) + pos blok yang tidak dipakai (nol, K-17).

Biaya bahan kebun sendiri di dalamnya dinilai pada harga transfer (= harga pokok kebun, K-142).

**K-38 Pos memo pabrik.** Rendemen kumulatif, bahan per kg, biaya olah per kg, kredit produk samping per kg, biaya dan margin per kg, utilisasi pabrik, hari stok, cek kapasitas per tahap, cek karet, cek gula, dan cek kakao hanya memo dan tidak memengaruhi laporan. Cek kapasitas tahap pemurnian dan kristalisasi gula negatif di ketiga bulan (kapasitas per jam terisi pada skala gula, bukan kg nira masuk); cek ini tidak menggerakkan uang.

### E.2 Engine kebun (E4): upah langsung, overhead kebun, aset biologis, dan beban pokok

**K-129 Pool biaya kebun.** Sembilan pool (nama anggota `g` kebun sesuai urutan). "Tujuan PABRIK" dan kelompok SDM pabrik di lapis umum dibagi ke kebun dengan porsi biaya bersama kebun 0,62 (K-141).

| No | Pool | Isi | Sifat | Basis alokasi ke kohort |
|---|---|---|---|---|
| 1 | SDM tidak langsung kebun | Biaya SDM TIDAK_LANGSUNG × porsi bersama kebun | SEMI | jam orang kohort (K-123a) |
| 2 | staf kebun | Biaya SDM STAF_PABRIK × porsi bersama kebun | TETAP | jam orang kohort |
| 3 | penyusutan kebun | Penyusutan aset tetap dan aset hak guna bertujuan PABRIK × porsi bersama kebun | TETAP | luas kohort (ha) |
| 4 | listrik dan air kebun | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | populasi-hari terisi kohort |
| 5 | pemeliharaan jalan dan saluran | Dasar × indeks inflasi | TETAP | luas kohort (ha) |
| 6 | pengendalian hama dan limbah | Bagian dasar: dasar × indeks inflasi | SEMI | populasi-hari terisi kohort |
| 7 | rumah tangga dan keamanan kebun | Dasar × indeks inflasi | TETAP | jam orang kohort |
| 8 | laboratorium tanah dan daun | Dasar × indeks inflasi | TETAP | keluaran kohort (kg, K-122) |
| 9 | asuransi tanaman | Dasar × indeks inflasi | TETAP | populasi-hari terisi kohort |

Basis populasi-hari menjumlah pokok-hari karet dan kakao dengan hektare-hari tebu apa adanya, sehingga petak tebu hampir tidak mendapat bagian pool 4, 6, dan 9. Luas kohort diisi per kohort per bulan; luas blok karet belum menghasilkan naik dari 300 ke 320 ha di Februari. Kohort tanpa keluaran (blok karet belum menghasilkan, petak tebu tanaman pertama) tidak mendapat bagian pool 8.
Input: L2.E4.POOL_LISTRIK_DASAR, L2.E4.POOL_PEML_KDG_DASAR, L2.E4.POOL_SANITASI_DASAR, L2.E4.POOL_RT_FARM_DASAR, L2.E4.POOL_LAB_KESEHATAN_DASAR, L2.E4.POOL_ASURANSI_TERNAK_DASAR; luas: K-118a; porsi bersama: K-141.

**K-129a Bagian pool kebun yang mengikuti kegiatan (tarif pool).** Pool 4 dan pool 6 punya tarif per **populasi-hari**, pada harga Desember 2026; keduanya diisi.
- Bagian mengikuti kegiatan = tarif × jumlah populasi-hari terisi **semua kohort** bulan itu (K-120; pokok-hari dan hektare-hari dijumlah apa adanya) × indeks inflasi, dan untuk pool 4 juga × (1 + skenario energi).
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk overhead tunai, dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-130), faktor serap (K-131), dan alokasi pool (K-132).
- Bagian mengikuti kegiatan dibebankan **langsung** ke kohort menurut porsi populasi-hari terisi kohort terhadap jumlah populasi-hari semua kohort, tanpa faktor serap.

Input: L2.E4.POOL_LISTRIK_TARIF, L2.E4.POOL_SANITASI_TARIF.

**K-130 Pemisahan variabel dan tetap kebun.** Bagian variabel pool = nilai pool (pool 4 dan 6: bagian dasar saja) × porsi variabel pool itu; sisanya tetap. Porsi variabel diisi untuk SDM tidak langsung kebun, listrik dan air kebun, serta pengendalian hama dan limbah.
Input: L2.E4.POOL_VAR_PCT.

**K-131 Kapasitas normal kebun dan beban kapasitas menganggur.**
- Faktor serap = min(1; utilisasi rata-rata hamparan (K-123) ÷ utilisasi normal).
- Bagian tetap yang tidak terserap menjadi "Beban kapasitas menganggur" kebun di beban pokok bulan itu.

Di masukan ini utilisasi rata-rata di atas utilisasi normal di ketiga bulan, jadi faktor serap kebun = 1 dan beban kapasitas menganggur kebun nol.
Input: L2.E4.KAP_NORMAL.

**K-132 Urutan dan cara alokasi overhead kebun.**
1. Kumpulkan sembilan pool (K-129; pool 4 dan 6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-130).
3. Hitung faktor serap dan beban kapasitas menganggur (K-131).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke kohort menurut porsi basis kohort terhadap jumlah basis semua kohort. Bila jumlah basis suatu pool nol, seluruh (variabel + tetap terserap) pool itu masuk beban kapasitas menganggur.
5. Tambahkan bagian mengikuti kegiatan per kohort (K-129a). Hasilnya **overhead per kohort**.

**K-133 Upah langsung per kohort.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58) × porsi biaya bersama kebun (0,62) dialokasikan ke kohort menurut porsi jam orang kohort (K-123a) terhadap jumlah jam orang semua kohort. Tidak terkena faktor serap.
**Upah harian dan borongan kebun** (pos rinci L2.E4.UPAH_VARIABEL) = (jumlah jam kurang semua hamparan × tarif jam harian + jumlah atas hamparan dari (populasi-hari terisi hamparan × upah borongan dan premi per populasi-hari hamparan, K-123a)) × indeks upah × (1 + skenario upah). Pos ini masuk upah harian lapis umum (K-52) bersama upah harian pabrik, tidak langsung ke kohort.

**K-134 Biaya kohort bulan itu dan kapitalisasi.** Per kohort:
- biaya kohort = biaya bahan (K-127) + upah langsung (K-133) + overhead (K-132). Pembelian bibit (K-128) **tidak** termasuk di sini;
- biaya dikapitalisasi ke aset biologis = biaya kohort × porsi biaya dikapitalisasi;
- biaya langsung menjadi biaya hasil = biaya kohort × (1 − porsi dikapitalisasi).

Porsi dikapitalisasi 1 untuk blok karet belum menghasilkan dan kedua petak tebu; 0 untuk blok karet menghasilkan dan blok kakao menghasilkan. Biaya tebu dikapitalisasi lalu keluar lewat tebang (K-135 butir 4).
Input: L3.PRD10.PORSI_KAPITAL_BLOK (mengisi L2.E4.PORSI_KAPITAL; jangan mengisi L2.E4.PORSI_KAPITAL).

**K-135 Aset biologis menurut biaya akumulasi.** Per kohort, berurutan:
1. Biaya tersedia = saldo akhir bulan lalu + pembelian bibit bulan itu (K-128) + biaya dikapitalisasi bulan itu (K-134).
2. Biaya per populasi = biaya tersedia ÷ (populasi akhir bulan lalu + populasi masuk); nol bila pembaginya nol.
3. Beban kematian tanaman = populasi mati (K-119) × biaya per populasi, langsung ke beban pokok penjualan (K-137).
4. Biaya tanaman ditebang = populasi ditebang × biaya per populasi; pindah ke persediaan hasil (K-136a).
5. Sisa hari produksi = umur ekonomis − umur akhir bulan (K-121) + hari kalender, **paling sedikit** hari kalender bulan itu.
6. Porsi amortisasi = porsi populasi menghasilkan (K-120) × hari kalender ÷ sisa hari produksi. Kohort dengan porsi menghasilkan nol tidak diamortisasi.
7. Amortisasi = (biaya tersedia − beban kematian − biaya ditebang) × porsi amortisasi. Amortisasi menjadi biaya hasil (K-136a), bukan beban langsung dan bukan penyusutan (K-101).
8. Saldo akhir = biaya tersedia − beban kematian − biaya ditebang − amortisasi.

Di masukan ini yang diamortisasi hanya blok karet menghasilkan dan blok kakao menghasilkan.
Input: L3.PRD10.UMUR_EKONOMIS (mengisi L2.E4.UMUR_AFKIR; jangan mengisi L2.E4.UMUR_AFKIR).
Saldo awal: L2.E4.BIO_BIAYA per kohort.

**K-135a Nilai wajar aset biologis.** Tidak dipakai: porsi nilai wajar kosong, jadi penyesuaian nilai wajar, penyesuaian dilepas saat tebang, dan keuntungan (kerugian) nilai wajar semuanya nol. Aset biologis tercatat = saldo biaya akumulasi (K-135). Jumlahnya atas kohort adalah "aset operasi lain engine" (K-95). Pemisahan tanaman belum menghasilkan dan menghasilkan (aset biologis × (1 − porsi menghasilkan) dan × porsi menghasilkan) hanya memo.
Input: L2.E4.HARGA_WAJAR, L2.E4.BIAYA_JUAL_NW, L2.E4.PORSI_NW (kosong).
Saldo awal: L2.E4.ADJ_NW (nol).

**K-135b Kemitraan plasma.** Tidak dipakai: tarif dan hari bayar kosong, biaya kemitraan nol, utang plasma nol.
Input: L2.E4.TARIF_PLASMA, L2.E4.HARI_BAYAR_PLASMA (kosong).
Saldo awal: L2.E4.UTANG_PLASMA (nol).

**K-136 Varians biaya kohort.** Pada bulan BP varians nol.
Input: L2.E4.COGM_KARTU, L2.E4.COGM_GL, L2.E4.PAKAI_GL, L2.E4.BIO_GL (kosong pada bulan BP).

**K-136a Hasil kebun dan biaya yang masuk persediaan hasil.** Per kohort:
- biaya hasil berulang = biaya langsung menjadi biaya hasil (K-134) + amortisasi (K-135 butir 7);
- biaya tanaman ditebang yang pindah ke persediaan = biaya ditebang (K-135 butir 4) + penyesuaian nilai wajar dilepas (nol) + biaya kemitraan (nol).

Per kohort × produk:
- hasil masuk persediaan (kg) = (hasil berulang (K-122) × bauran hasil berulang produk itu + kg ditebang (K-121) × bauran tebang produk itu) × (1 − susut pengolahan; kosong);
- biaya masuk persediaan = biaya hasil berulang × bauran hasil berulang + biaya ditebang × bauran tebang.

Di masukan ini:
- karet menghasilkan → karet kering kebun (bauran 1);
- kakao menghasilkan → biji kakao basah kebun (bauran 1);
- tebu keprasan dan tebu tanaman pertama → tebu tebang kebun (bauran tebang 1; tanaman pertama belum ditebang).

Blok karet belum menghasilkan tidak punya bauran; biaya hasilnya nol karena seluruh biayanya dikapitalisasi. Hasil per produk dan biaya masuk per produk = jumlah atas kohort.
Input: L3.PRD10.BAURAN_HASIL_KEBUN (mengisi L2.E4.BAURAN_HASIL), L3.PRD10.BAURAN_TEBANG (mengisi L2.E4.BAURAN_PANEN). Jangan mengisi L2.E4.BAURAN_HASIL dan L2.E4.BAURAN_PANEN.

**K-136b Persediaan hasil kebun: stok, volume jual, dan harga pokok per kg.** Per produk, dalam kg:
- target stok akhir = hasil masuk persediaan **bulan itu** (K-136a) × hari stok ÷ hari kalender (bukan hasil bulan berikut);
- susut persediaan (kg) = stok akhir bulan lalu × persen susut;
- volume jual = stok akhir bulan lalu + hasil masuk − target stok akhir − susut, **minimal nol**;
- stok akhir = stok akhir bulan lalu + hasil masuk − volume jual − susut;
- **harga pokok rata-rata per kg** = (saldo Rp akhir bulan lalu + biaya masuk persediaan bulan itu) ÷ (stok kg akhir bulan lalu + hasil masuk bulan itu); nol bila pembaginya nol;
- beban pokok produk terjual = volume jual × harga pokok per kg (semua kanal, termasuk kanal pabrik sendiri);
- beban susut persediaan = susut (kg) × harga pokok per kg;
- saldo akhir Rp = saldo awal + biaya masuk − beban pokok − beban susut.

Harga pokok per kg ini juga harga transfer ke pabrik (K-111, K-142).
Input: L3.PRD10.DIO_HASIL_KEBUN (mengisi L2.E4.DIO_STOK; jangan mengisi L2.E4.DIO_STOK), L2.E4.SUSUT_PCT.
Saldo awal: L2.E4.STOK_KG, L2.E4.SALDO_HASIL.

**K-137 Beban pokok penjualan kebun.** Jumlah atas semua produk dari beban pokok produk terjual (K-136b)
- \+ beban kapasitas menganggur kebun (K-131, K-132 butir 4)
- \+ beban kematian tanaman semua kohort (K-135 butir 3)
- \+ beban susut persediaan hasil (K-136b)
- \+ varians (nol, K-136).

Pupuk, pestisida, upah, overhead, bibit, dan amortisasi aset biologis **tidak** muncul sendiri di beban pokok; pengaruhnya lewat aset biologis dan persediaan hasil. Beban pokok kebun ini masih memuat biaya hasil yang diserahkan ke pabrik; bagian itu dieliminasi di K-142.

### E.3 Aliran antar-engine dan lingkup

**K-140 Lingkup kanal.** Lapis umum memakai keempat kanal dengan urutan `pembeli domestik`, `pembeli ekspor`, `pabrik pengolahan sendiri`, `pembeli luar`. Kanal-kanal ini menjadi dasar piutang, cadangan kerugian, hari piutang, porsi kena PPN, komisi, pengiriman, listing, dan uang muka pelanggan lapis umum.
- Pabrik hanya mengisi `pembeli domestik` dan `pembeli ekspor`; kebun hanya mengisi `pabrik pengolahan sendiri` dan `pembeli luar`.
- Angka per kanal yang dibaca lapis umum (pendapatan neto, dasar piutang, dasar PPN, kg terjual untuk pengiriman) = angka pabrik kanal itu + angka kebun kanal itu.
- Isian lapis umum kanal `pabrik pengolahan sendiri` (porsi kena PPN, hari piutang, cadangan, ongkos kirim) kosong.

**K-141 Biaya bersama lapis umum.** Biaya berikut dibagi ke kedua engine dengan porsi biaya bersama kebun 0,62 dan pabrik 0,38 (jumlahnya harus 1):
- biaya SDM kelompok LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK (K-58);
- penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64).

Bagian masing-masing engine:
- pabrik: LANGSUNG ke upah langsung per produk (K-33); TIDAK_LANGSUNG, STAF_PABRIK, dan penyusutan PABRIK ke pool 1, 2, dan 3 (K-29);
- kebun: LANGSUNG ke upah langsung per kohort (K-133); TIDAK_LANGSUNG, STAF_PABRIK, dan penyusutan PABRIK ke pool 1, 2, dan 3 (K-129).

Akibatnya:
- 62% penyusutan pabrik gula, pabrik karet dan kakao, dryer baru, dan gudang sewaan ikut dipikul kebun;
- 38% upah borongan dan premi kebun ikut dipikul pabrik.

Lapis umum tidak membebankan biaya bersama ini di tempat lain. Bila jumlah kedua porsi bukan 1, sebagian biaya hilang atau terhitung dua kali (cek porsi bersama, memo).
Input: L3.PRD10.PORSI_BERSAMA_E4 (mengisi L2.E4.PORSI_BERSAMA), L3.PRD10.PORSI_BERSAMA_E3 (mengisi L2.E3.PORSI_BERSAMA). Jangan mengisi kedua baris L2 itu.

**K-142 Transfer hasil kebun ke pabrik, harga transfer, dan eliminasi.**
1. **Kuantitas.** Kebun menyerahkan ke pabrik volume jual kanal `pabrik pengolahan sendiri` (K-110). Pabrik mencatat pembelian bahan "kebun sendiri" menurut rencana pembeliannya sendiri (K-26). Kedua kuantitas **tidak** ditautkan; di masukan ini porsi kanal kebun sudah diisi sehingga keduanya sama tiap bulan dan produk (cek transfer kuantitas, memo, nol).
2. **Harga.** Harga transfer per kg = harga pokok rata-rata per kg hasil kebun bulan itu (K-136b), untuk karet kering, tebu tebang, dan biji kakao basah. Di sisi pabrik, harga bahan kebun sendiri (K-25) = angka yang sama.
3. **Penjualan internal** = jumlah atas kanal dari (pendapatan neto kanal kebun × porsi penjualan internal kanal itu) + jumlah yang sama untuk pabrik (nol). Jadi penjualan internal = pendapatan neto kanal pabrik sendiri = nilai pembelian bahan kebun sendiri di pabrik (cek transfer nilai, memo, nol).
4. **Eliminasi di lapis umum** (sekali):
   - Pendapatan bersih = pendapatan neto semua kanal kedua engine + penjualan produk sampingan − penjualan internal.
   - Beban pokok = beban pokok pabrik (K-37) + beban pokok kebun (K-137) − penjualan internal.
   - Pembelian bersih untuk PPN masukan dan utang usaha bahan = pembelian bahan pabrik + pembelian bahan dan bibit kebun − penjualan internal (K-81, K-91). Bila kuantitas transfer tidak sama, selisihnya ikut menjadi pembelian bersih.
   - Dasar piutang dan dasar PPN kanal pabrik sendiri sudah nol di kebun (K-113).
5. Komisi lapis umum (K-41) memakai pendapatan neto kanal **sebelum** eliminasi.

Porsi penjualan internal kanal pabrik sendiri = 1 adalah rumus lapis khusus (tanpa isian); porsi pabrik kosong.
Input: L2.E4.PORSI_INTERNAL, L2.E3.PORSI_INTERNAL (keduanya tidak diisi).

**K-143 Penjumlahan ekspor kedua engine ke lapis umum.** Setiap angka yang dibaca lapis umum dari engine adalah jumlah angka pabrik dan kebun:

| Angka di lapis umum | Pabrik (E3) | Kebun (E4) |
|---|---|---|
| Pendapatan neto per kanal | K-14 | K-113 (termasuk kanal pabrik sendiri) |
| Pendapatan sampingan tunai | penjualan produk ikutan (K-15) | penjualan afkir (nol) |
| Penjualan internal (K-142) | nol | pendapatan neto kanal pabrik sendiri |
| Beban pokok | K-37 | K-137 |
| Beban penjualan engine (K-44) | beban olah dan jual produk ikutan (+ beban penjualan khusus, nol) | beban penjualan khusus (nol) |
| Overhead tunai (K-66, K-81, K-92) | pool 4–10 termasuk bagian mengikuti kegiatan + energi proses | pool 4–9 termasuk bagian mengikuti kegiatan |
| Pembelian (K-81, K-91) | pembelian bahan Rp | pembelian bahan Rp + pembelian bibit |
| Persediaan (K-94) | bahan + barang dalam proses + barang jadi + produk ikutan | bahan kebun + persediaan hasil |
| Aset operasi lain (K-95) | aset kontrak (nol) | aset biologis (biaya akumulasi + nilai wajar, nol) |
| Liabilitas operasi lain (K-96) | provisi, royalti, kontrak, cukai, jaminan (nol) | utang plasma (nol) |
| Upah harian kelompok LANGSUNG (K-52) | upah harian + biaya shift (nol) | upah harian dan borongan |
| Laba rugi lain engine (K-100) | jaminan kemasan hangus (nol) | keuntungan (kerugian) nilai wajar (nol) |
| Kebutuhan operator dan pekerja harian (memo) | operator per tahap; pekerja harian | pekerja bulanan per hamparan; pekerja harian |

Pos ekspor lain (aset tetap engine, belanja dan penyusutan aset engine, beban keuangan engine, investasi, PPh final, koreksi fiskal, kas dibatasi, bunga dikapitalisasi, pelepasan aset engine, dasar PPN masukan engine) nol di kedua engine.
