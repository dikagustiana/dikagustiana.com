# Rencana revisi registry 10, bagian a (L1, E1, E2, E3, E4, E6, E7)

Status: USULAN, 22 Des 2026. Data rekaan. Berkas tertutup bagi penyusun kunci (memuat rumus). Tidak ada registry, masukan, kebijakan, kunci, atau mesin yang diubah; mesin tidak dijalankan. Dampak dihitung satu per satu dari `backtest/<KODE>/keluaran/hasil.csv`, tanpa efek berantai ke pajak, persediaan, dan kas. Angka jt rupiah, urut Januari / Februari / Maret.

## 1. Ringkasan
1. Dari 76 butir 9a: KELAS A 19, KELAS B 23, KELAS C 11, KELAS D 16, dan 7 butir murni E5 (no. 3, 6, 16, 25, 38, 57, 60) diserahkan ke bagian b.
2. Dengan tambahan temuan lama dan 9b, rencana ini memuat 22 nomor KELAS A (R-a01 sampai R-a22), satu paket memo murah (R-a23), dan 12 nomor KELAS C netral (R-a24 sampai R-a35).
3. Paket yang angkanya berubah: 22. Laporan keuangan 19 (OPS-27, 28, 29, 32, 36, 37, 38, 39, 41, 42, 44, 62, 79, PRD-13, 47, 59, 66, 77, 80); hanya akun TB 3 (OPS-63, PRD-60, PRD-71).
4. TIDAK ADA butir KELAS A yang menyentuh L1. Yang menyentuh L1 hanya R-a24 sampai R-a27, semuanya KELAS C.
5. Terbesar: R-a11 (18.065, salah tempat di arus kas), R-a12 (7.486, umpan), R-a15 (1.200, piutang klaim), R-a18 (1.023, pendapatan). R-a01 melebihi separuh laba Januari paketnya.
6. Paling luas: engine E6 (R-a15 tujuh paket, R-a16 empat paket, R-a17 tujuh paket). Kerjakan E6 dalam satu putaran.
7. Masukan rekaan harus diubah hanya di PRD-80 (saldo pembuka dipecah), PRD-77 dan PRD-59 (sisa umur menurun), dan bila baris dihapus di PRD-60, 61, 71 (isiannya kosong).
8. Sebagian butir A juga tercantum di daftar keputusan pemilik yang masih terbuka: R-a11 (no. 4), R-a12 (no. 8), R-a16 (sebagian no. 10), R-a18 dan R-a01 (no. 11), R-a21 (no. 12). Rencana ini bukan persetujuan pemilik; mandor perlu memastikan butir itu boleh dikerjakan.
9. Empat butir A laten (angka tidak berubah): R-a06, R-a07, R-a10, R-a22.
10. OPS-62, OPS-63, OPS-79, dan PRD-77 juga memuat engine bagian b. Tinjau ulang kuncinya sesudah kedua bagian selesai.

## 2. Matriks paket terdampak
X = angka laporan berubah; T = hanya akun TB; o = baris berubah tetapi angka tetap (laten). KELAS C (R-a24 sampai R-a35): nol di semua paket selama isian baru kosong.

| Paket | Engine | X (laporan) | T | o |
|---|---|---|---|---|
| OPS-27, OPS-28, OPS-29 | E1 | a03 | - | a02 |
| OPS-30, OPS-31, OPS-33, OPS-34, OPS-70 | E1 (dan lain) | - | - | a02; a03 di OPS-30 |
| OPS-32 | E1 | a05 | - | a02 |
| OPS-35 | E1 | - | - | a02, a03, a07 |
| OPS-36 | E1 | a04 | - | a02, a03 |
| OPS-37 | E6 | a15, a16, a17 | - | - |
| OPS-38 | E6 | a15, a16, a17 | - | - |
| OPS-39 | E1+E6 | a15, a17 | - | a02, a06, a16 |
| OPS-41 | E6 | a16, a17 | - | a15 |
| OPS-42 | E1+E6 | a15, a17 | - | a02, a06, a16 |
| OPS-44 | E6+E7 | a15, a18, a19 | - | a09, a16, a17, a20, a22 |
| OPS-46 | E7 | - | - | a09, a20, a22 |
| OPS-62 | E5+E6 | a15, a16, a17 | - | - |
| OPS-63 | E7+E8 | - | a21 | a09, a20, a22 |
| OPS-79 | E5+E6 | a15, a17 | - | a16 |
| PRD-13 | E1 | a01, a02 | - | - |
| PRD-47 | E2+E7 | a20 | - | a09, a22 |
| PRD-59 | E3+E4 | a14 (lewat masukan) | - | a11 |
| PRD-60 | E7 | - | a09, a21 | a10, a20, a22 |
| PRD-61 | E2 | - | - | a09, a10 |
| PRD-66 | E2 | a08 | - | a09 |
| PRD-71 | E2 | - | a09 | a10 |
| PRD-77 | E3+E5 | a14 (lewat masukan) | - | a11 |
| PRD-80 | E3 | a11, a12, a13 | - | - |
| Paket E2 dan E3 lain | E2, E3 | - | - | a09 (E2), a11 (E3): baris baru bernilai nol |

Beban tinjau kunci: 22 paket dengan angka berubah. Paket bertanda o hanya mendapat baris baru atau rumus setara; cukup dibanding mesin lama lawan baru (selisih harus nol).

## 3. Blok per butir

### 3.1 Engine E1 dan lapis khususnya

**R-a01** (9a no. 26). KELAS A: hitung ganda kadar air. `registry-L3-PRD-13.csv`. Tidak menyentuh L1.
- Bukti: `RENDEMEN_PROSES` = (1 - `SUSUT_KERING`) x rendemen sortasi, jadi susut air sudah mengurangi kg. `HARGA_BELI_KERING` membagi harga harian dengan `FAKTOR_KERING`, lalu dikalikan `BELI_UNIT` dalam kg basah.
- Sekarang: `L3.PRD13.HARGA_BELI_KERING` mengisi `L2.E1.HARGA_LOKAL[p]`.
- Usulan: baris baru `L3.PRD13.HARGA_BELI_BASAH[p]` (Rp/kg, RUMUS TARIF, masuk_ke `L2.E1.HARGA_LOKAL[p]`) = `L3.PRD13.PORSI_KONTRAK[p] * L3.PRD13.HARGA_KONTRAK_KG[p] + (L1.0.SATU - L3.PRD13.PORSI_KONTRAK[p]) * L3.PRD13.HARGA_HARIAN_KG[p]`. `HARGA_BELI_KERING` tetap sebagai memo dengan masuk_ke dikosongkan.
- Angka: PRD-13 pembelian turun 147,5 / 120,1 / 108,9; persediaan, beban pokok, utang usaha, PPN masukan, dan laba ikut berubah. Masukan: tidak diubah.
- Uji: nilai beli = kg basah x harga per kg basah; `CEK` mutasi persediaan nol; harga per kg layak = harga basah / faktor terima.

**R-a02** (9a no. 41, bagian yang jelas). KELAS A: bertentangan dengan `L2.E1.BELI_RP`, yang sudah mengeluarkan biaya proses sendiri. `registry-L2-E1.csv`. Tidak menyentuh L1.
- Sekarang: `L2.E1.KLAIM_TERIMA_RP` = `L2.E1.UNIT_KLAIM_TERIMA[p] * L2.E1.HARGA_BELI[p]`.
- Usulan: `L2.E1.UNIT_KLAIM_TERIMA[p] * (L2.E1.HARGA_BELI[p] - L2.E1.BIAYA_PROSES_UNIT[p])`.
- Angka: hanya PRD-13 (satu-satunya paket E1 dengan `BIAYA_PROSES_UNIT` tidak nol): klaim turun 1,04 / 0,92 / 0,65; biaya rata-rata persediaan naik. Masukan: tidak diubah.
- Tidak dicakup: ongkos masuk, bea, dan biaya penanganan di dalam klaim (KELAS B, tergantung syarat pemasok).

**R-a03** (9a no. 39). KELAS A: jam awak dibayar lebih kecil daripada jam trip. `registry-L3-OPS-27.csv`, `-28`, `-29`, `-30`, `-35`, `-36`, baris `L3.<KODE>.JAM_AWAK_UNIT`. Tidak menyentuh L1.
- Sekarang: penyebut `JUMLAH_c(L2.E1.UNIT_KANAL[c])`, lalu dikalikan `UNIT_AKTIVITAS` yang berbobot 0,9.
- Usulan (contoh OPS-27): `JIKA(JUMLAH_p(L2.E1.UNIT_AKTIVITAS[p,s=muat dan kirim]), JUMLAH_c(L2.E1.TRIP[c] * L3.OPS27.JAM_TRIP[c]) / JUMLAH_p(L2.E1.UNIT_AKTIVITAS[p,s=muat dan kirim]), L1.0.NOL)`. Catatan ditambah: per unit yang ditangani aktivitas itu.
- Angka: upah harian naik OPS-27 2,78 / 2,65 / 2,28; OPS-28 2,66 / 2,53 / 1,95; OPS-29 1,09 / 1,05 / 0,85 (sebelum indeks upah). OPS-30, 35, 36 tidak berubah karena bobotnya 1; angka OPS-30 di 9a tidak terbukti dari keluaran mesin. Akun: upah harian, utang gaji, biaya gudang dan layan.
- Uji: `JAM_ORANG[muat dan kirim]` = jumlah trip x jam trip; `CEK_JAM_ORANG` tetap nol.

**R-a04** (9a no. 27). KELAS A: insentif kanal special bid dibayar atas semua kanal. `registry-L3-OPS-36.csv`. Tidak menyentuh L1, tanpa isian baru karena kanalnya sudah ada.
- Sekarang: `L3.OPS36.INSENTIF_TOTAL` = `L3.OPS36.MDF_UNIT[p] + L3.OPS36.BACKEND_BID_UNIT[p]`.
- Usulan: `L3.OPS36.MDF_UNIT[p] + JIKA(L2.E1.VOL_JUAL_P[p], L3.OPS36.BACKEND_BID_UNIT[p] * L2.E1.VOL_JUAL_BP[p,c=proyek special bid] / L2.E1.VOL_JUAL_P[p], L1.0.NOL)`. Label `BACKEND_BID_UNIT` menjadi "per unit terjual di kanal special bid".
- Angka: OPS-36 insentif turun 138,4 / 144,0 / 112,5; beban pokok naik, piutang prinsipal dan klaim ditolak turun. Masukan: tidak diubah.
- Risiko: nama kanal tertulis tetap di rumus; bila nama anggota diganti, nilainya nol tanpa galat.

**R-a05** (9a no. 37). KELAS A: kompensasi yang sudah menurunkan biaya persediaan tidak dihitung lagi bulan berikutnya, dan pembaginya bukan dasar saldo. `registry-L3-OPS-32.csv`. Tidak menyentuh L1.
- Sekarang: `L3.OPS32.NRV_MODEL_LAMA` = `JIKA(L2.E1.HARGA_BELI[p], MAKS(L1.0.NOL, PENURUNAN_HARGA_UNIT[p] - PP_DITERIMA_UNIT[p]) / L2.E1.HARGA_BELI[p], L1.0.NOL)`.
- Usulan: baris baru `L3.OPS32.PP_KUM_UNIT[p]` (MEMO) = `AWAL(L3.OPS32.PP_KUM_UNIT[p]) + L3.OPS32.PP_DITERIMA_UNIT[p]`; `NRV_MODEL_LAMA` = `JIKA(L2.E1.HPP_UNIT[p], MAKS(L1.0.NOL, L3.OPS32.PENURUNAN_HARGA_UNIT[p] - L3.OPS32.PP_KUM_UNIT[p]) / L2.E1.HPP_UNIT[p], L1.0.NOL)`. Memo `EKSPOSUR_MODEL_LAMA` ikut memakai `PP_KUM_UNIT`.
- Angka: OPS-32 penyisihan ponsel 0 / 3,38 / 10,37 menjadi 0 / 3,44 / 2,64; komputer naik sekitar 0,1 per bulan. Pos: penyisihan persediaan dan beban penurunan nilai.
- Risiko: `PENURUNAN_HARGA_UNIT` harus dibaca sebagai penurunan kumulatif yang masih berlaku (data rekaan memang begitu); tulis di catatan baris.

**R-a06** (9a no. 52). KELAS A laten: skenario volume dikali dua kali; pola perbaikannya sudah dipakai di OPS-33. `registry-L3-OPS-39.csv` (`M3_KONSOL`), `registry-L3-OPS-42.csv` (`TRIP_BBM`, `TRIP_GAS`). Tidak menyentuh L1.
- Usulan `M3_KONSOL`: `L2.E6.VOL_LAYANAN[v=laut LCL konsolidasi,c] * L3.OPS39.VOLUME_M3[v=laut LCL konsolidasi,c]` (volume sebelum skenario).
- Usulan `TRIP_BBM` dan `TRIP_GAS`: seluruh rumus sekarang dibungkus `JIKA(L1.0.SATU + L1.17.SKEN_VOL, (<rumus sekarang>) / (L1.0.SATU + L1.17.SKEN_VOL), L1.0.NOL)`.
- Angka: nol, karena skenario volume kosong. Uji: skenario 10 persen memberi trip 1,10 kali, bukan 1,21; `CEK_VOLUME_E1_E6_BBM` dan `_GAS` nol. Pekerjaan tambah OPS-44 yang hanya kena skenario di satu engine tidak dicakup.

**R-a07** (9a no. 53, bagian OPS-35). KELAS A laten: harga rupiah hilang dari harga penawaran, padahal `L2.E1.HARGA_BELI` memuatnya. `registry-L3-OPS-35.csv`. Tidak menyentuh L1.
- Usulan `L3.OPS35.LANDED_ASUMSI`: `L2.E1.HARGA_LOKAL[p] + L3.OPS35.HARGA_USD_PEMASOK[p] * L3.OPS35.KURS_PENAWARAN * (L1.0.SATU + L2.E1.BEA_PCT[p]) + L3.OPS35.FREIGHT_UNIT[p] + L3.OPS35.PPJK_UNIT[p]`.
- Angka: nol (`HARGA_LOKAL` nol di semua produk). Uji: satu produk berharga rupiah mendapat harga jual di atas biaya masuknya.

### 3.2 Engine E2 dan lapis khususnya

**R-a08** (temuan lama PRD-66 no. 1). KELAS A: upah borongan produk tangan dibebankan ke produk mesin, padahal engine sudah punya tarif per produk sejak revisi 6. `registry-L3-PRD-66.csv`. Tidak menyentuh L1.
- Sekarang: hanya `L3.PRD66.TARIF_BORONG_LINTING` (rata-rata terbobot) yang mengisi `L2.E2.TARIF_BORONG[s=linting]`.
- Usulan: `L3.PRD66.TARIF_PAK_BORONG[p]` diberi masuk_ke `L2.E2.TARIF_BORONG_PRODUK[p,s=linting]`; rumusnya tetap. `TARIF_BORONG_LINTING` tetap mengisi tarif stasiun. Catatan "engine memakai tarif tunggal" dihapus.
- Angka: PRD-66, total upah tetap. Kretek mesin 83,1 / 107,7 / 92,8 menjadi nol; putih mesin 17,1 / 18,8 / 15,9 menjadi nol; lintingan tangan 50,1 / 59,5 / 50,6 menjadi 150,3 / 186,1 / 159,3. Pos: biaya per produk, persediaan jadi dan dalam proses, beban pokok (hanya sebesar pergeseran stok), beban penurunan nilai bila ambangnya terlewati.
- Risiko: pembangkit workbook membaca tarif produk nol sebagai kosong (SISA-CELAH). Produk mesin bernilai nol, jadi hal ini HARUS diuji di workbook. Bila gagal, pembangkit diperbaiki dulu.

**R-a09** (9a no. 59; 9b no. 52). KELAS A, hanya akun TB: gaji bruto tetap di akun beban walau sebagian menjadi aset. `registry-L2-E2.csv`, `registry-L2-E7.csv`, dan daftar akun tambahan. Tidak menyentuh L1.
- Usulan: baris baru `L2.E2.KAPITAL_LAWAN` dan `L2.E7.KAPITAL_LAWAN` (RUMUS ARUS, akun "TB:Pengurang beban – biaya pengembangan dikapitalisasi") = `L2.E2.KAPITAL_PENGEMBANGAN` dan `L2.E7.KAPITAL_PENGEMBANGAN`. Nama akun harus berawalan "Pengurang beban" supaya mesin memberi saldo normal kredit.
- Angka: akun baru kumulatif PRD-60 91,6 / 183,1 / 274,7; PRD-71 138,5 / 277,0 / 415,5. Laporan tidak berubah. E8 kena hal yang sama; pakai nama akun yang sama dengan bagian b.
- Uji: selisih jumlah akun laba rugi terhadap laba turun tepat sebesar angka itu. Sisa selisih berasal dari akun reklasifikasi (keputusan pemilik no. 18) dan tetap ada.

**R-a10** (9a no. 53, PRD-60; temuan lama PRD-61 no. 1 dan PRD-71). KELAS A laten: isian "pihak berelasi dalam grup" menghapus penjualan nyata. `registry-L3-PRD-60.csv`, `-61`, `-71`. Tidak menyentuh L1.
- Baris: `L3.PRD60.PORSI_INTERNAL_C`, `L3.PRD61.PORSI_INTERNAL_PC`, `L3.PRD71.PORSI_INTERNAL_C`, sekarang masuk_ke `PORSI_INTERNAL` engine.
- Usulan: hapus ketiga baris. Mengosongkan masuk_ke saja akan ditolak validator (prinsip 1: ASUMSI harus menjangkau baris berakun). Bila memo pihak berelasi diperlukan, buat RUMUS memo tersendiri kelak.
- Angka: nol (isian kosong, `L2.IF.PDPT_INTERNAL` nol). Masukan: buang baris isian kosong itu dan segarkan DAFTAR-INPUT. PRD-72 punya baris sejenis di E11 (bagian b).

### 3.3 Engine E3 dan lapis khususnya

**R-a11** (9a no. 2; keputusan pemilik no. 4). KELAS A: pembayaran bahan dicatat sebagai aset tetap, belanja modal, dan penyusutan. `registry-L2-E3.csv`, `registry-L3-PRD-80.csv`, daftar akun tambahan. Tidak menyentuh L1.
- Baris baru E3 (kosong berarti nol): `L2.E3.BAYAR_HAK_BAHAN`, `L2.E3.PAKAI_HAK_BAHAN`, `L2.E3.HANGUS_HAK_BAHAN` (ASUMSI ARUS); `L2.E3.SALDO_HAK_BAHAN` (RUMUS SALDO, akun aset baru "Uang muka – hak ambil-atau-bayar bahan") = `AWAL(L2.E3.SALDO_HAK_BAHAN) + L2.E3.BAYAR_HAK_BAHAN - L2.E3.PAKAI_HAK_BAHAN - L2.E3.HANGUS_HAK_BAHAN`. Akun beban baru untuk pakai dan hangus: "Beban pokok – ambil-atau-bayar bahan".
- Rumus E3 yang berubah: `IF_ASET_OPS_LAIN` ditambah `+ L2.E3.SALDO_HAK_BAHAN`; `IF_HPP` ditambah `+ L2.E3.PAKAI_HAK_BAHAN + L2.E3.HANGUS_HAK_BAHAN`; `IF_DASAR_PPN_MASUKAN` = `L2.E3.IF_CAPEX_LAIN + L2.E3.BAYAR_HAK_BAHAN` (sengaja, supaya PPN masukan 1.788 di Februari tetap; perlakuan pajaknya KELAS B).
- Rumus PRD-80: `CAPEX_TOTAL` = `L3.PRD80.KATALIS_PASANG + L3.PRD80.TA_BIAYA_KAP`; `DEPLESI_TOTAL` = `L3.PRD80.AMORT_KAT + L3.PRD80.AMORT_TA + L3.PRD80.TA_HAPUS_SISA`; `TOTAL_KOMP` = `L3.PRD80.SALDO_KAT + L3.PRD80.SALDO_TA`; `FSLI_6` = `L2.E3.SALDO_HAK_BAHAN`. `BAYAR_TOP`, `AMORT_TOP`, `HANGUS_TOP` diberi masuk_ke ke tiga baris baru. Label dan CEK komponen disesuaikan.
- Angka: PRD-80. Februari 18.065 pindah dari arus investasi ke arus operasi; EBITDA turun 500 / 3.613 / 2.587; aset tetap engine turun dan aset modal kerja naik sebesar `SALDO_TOP` 1.500 / 15.952 / 13.365. Laba bersih, PPN, dan kas akhir tetap. Paket E3 lain: nol.
- Masukan PRD-80: saldo pembuka `L2.E3.SALDO_ASET_LAIN` 48.000 menjadi 46.000, `L2.E3.SALDO_HAK_BAHAN` 2.000, akun `K3_ASET_ENGINE` di `tb_awal` dipecah sama. `L3.PRD80.SALDO_TOP` 2.000 tetap.
- Uji: neraca nol; `SALDO_HAK_BAHAN` = `SALDO_TOP`; arus kas bersih tidak berubah; 20 paket E3 lain identik.

**R-a12** (9a no. 5; keputusan pemilik no. 8). KELAS A: bertentangan dengan catatan `BOBOT_RSV` ("jumlah umpan fisik tetap utuh"). `registry-L3-PRD-80.csv`. Tidak menyentuh L1.
- Sekarang: bobot dinormalkan dengan `HASIL_PCT`, padahal dikalikan `L2.E3.INPUT_UNIT` yang baurannya berbeda.
- Usulan: baris baru `L3.PRD80.INPUT_GABUNG` (kuantitas) = `JUMLAH_p(L3.PRD80.GABUNGAN[p] * L2.E3.INPUT_UNIT[p])`; `S_RSV` = `JUMLAH_p(L3.PRD80.GABUNGAN[p] * L2.E3.INPUT_UNIT[p] * L3.PRD80.NRV_P[p])` (satuan Rp); `BOBOT_RSV` = `JIKA(L3.PRD80.S_RSV, L3.PRD80.GABUNGAN[p] * L3.PRD80.NRV_P[p] * L3.PRD80.INPUT_GABUNG / L3.PRD80.S_RSV, L1.0.NOL) + (L1.0.SATU - L3.PRD80.GABUNGAN[p])`. Pembagian biaya menurut nilai jual relatif tetap berlaku.
- Angka: PRD-80 pemakaian umpan 89.399 / 45.554 / 92.289 ton menjadi 88.565 / 45.576 / 92.312 (fisik 88.523 / 45.550 / 92.263); nilainya turun 7.486, naik 199, naik 202. Ikut berubah: jam, energi, dan jam orang unit utama, pembelian umpan, persediaan, beban pokok, utang usaha, subsidi (karena memakai `HPP_UNIT`), pajak.
- Risiko: periksa rujukan sirkular (dari pembacaan rumus tidak ada, sebab `INPUT_UNIT` tidak memakai bobot, jam, atau resep). Sisa beda 0,05 persen berasal dari porsi olah ulang per produk. Pembelian Januari turun sehingga stok pembuka tetap.

**R-a13** (9a no. 19). KELAS A: gas yang sama diindeks inflasi bila menjadi bahan bakar, tidak bila menjadi umpan. `registry-L3-PRD-80.csv`. Tidak menyentuh L1.
- Sekarang: `L3.PRD80.HARGA_GAS_BAKAR` = `L3.PRD80.HARGA_GAS_USD * L1.1.KURS`; engine mengalikan lagi `L1.1.IDX_INFL`.
- Usulan: `JIKA(L1.1.IDX_INFL, L3.PRD80.HARGA_GAS_USD * L1.1.KURS / L1.1.IDX_INFL, L1.0.NOL)`; catatan ditambah: dibagi indeks karena engine mengalikannya kembali.
- Angka: PRD-80 beban energi turun 110 / 114 / 374; utang lain, akrual, PPN masukan, persediaan, beban pokok ikut. Hitung sesudah R-a12 karena bobot energi berubah.

**R-a14** (9a no. 31). KELAS A, masukan dan catatan saja: baris berlabel "sisa umur" diisi angka tetap, sehingga garis lurus menjadi menurun. Rumus tidak diubah.
- Baris: `L3.PRD77.SISA_UMUR_KOMPONEN` (36 / 36 / 36) dan `L3.PRD59.SISA_UMUR_JALAN` (90 / 90 / 90). `registry-L3-PRD-77.csv`, `-59`: catatan ditambah "sisa umur termasuk bulan ini; berkurang satu tiap bulan". Tidak menyentuh L1.
- Masukan: PRD-77 menjadi 36 / 35 / 34; PRD-59 menjadi 90 / 89 / 88.
- Angka: penyusutan PRD-77 naik sekitar 0 / 19 / 48; PRD-59 naik 0 / 1,2 / 2,4. Aset engine turun, beban pokok naik. PRD-80 tidak dimasukkan: sisa bulan turnaround sudah menurun dan umur katalis diisi ulang tiap bulan.
- Bila mandor membatasi revisi 10 pada registry, tunda perubahan masukan ini; angka PRD-59 dan PRD-77 lalu tetap.

### 3.4 Engine E4
Tidak ada butir KELAS A. Umur kohort yang diulang saat ada tanaman masuk (temuan lama PRD-59 no. 1, PRD-10 no. 2) butuh kohort per bulan tanam atau rata-rata tertimbang; dampaknya kecil di data rekaan (KELAS B).

### 3.5 Engine E6

**R-a15** (9a no. 14). KELAS A: saldo piutang melebihi klaim yang pernah diakui. `registry-L2-E6.csv`. Tidak menyentuh L1.
- Sekarang: `L2.E6.PIUTANG_KLAIM` = `JUMLAH_v(L2.E6.KLAIM_PULIH[v]) * L2.E6.HARI_KLAIM / L1.1.HARI_KAL`.
- Usulan: `JUMLAH_v(L2.E6.KLAIM_PULIH[v]) * MIN(L1.0.SATU, L2.E6.HARI_KLAIM / L1.1.HARI_KAL) + JIKA(BULAN_PERTAMA(L1.1.PERIODE), L1.0.NOL, AWAL(JUMLAH_v(L2.E6.KLAIM_PULIH[v])) * MIN(L1.0.SATU, MAKS(L1.0.NOL, L2.E6.HARI_KLAIM - L1.1.HARI_KAL) / AWAL(L1.1.HARI_KAL)))`. Sama dengan rumus lama bila hari klaim tidak melebihi hari kalender.
- Angka (perubahan piutang, kas berlawanan; laba tetap): OPS-38 0 / -1.200 / +769; OPS-44 0 / -109,7 / -6,9; OPS-79 0 / -51,0 / +42,0; OPS-37 -9,5 / +10,1 / -8,1; OPS-39 0 / -1,8 / +1,5; OPS-62 0 / -1,9 / 0; OPS-42 0 / -0,3 / 0. OPS-41 tetap (20 hari).
- Batas: umur klaim paling lama sekitar dua bulan; hari lebih besar dari itu butuh jadwal lain, tambahkan CEK. Saldo pembuka dianggap diterima Januari, sama seperti sekarang. Masukan: tidak diubah.
- Uji: saldo tidak melebihi klaim dua bulan terakhir. Kas berubah, jadi periksa fasilitas revolver dan bunga.

**R-a16** (9a no. 7, bagian penyusutan; 9b no. 34). KELAS A: unit yang sudah dijual terus disusutkan. `registry-L2-E6.csv`. Tidak menyentuh L1.
- Baris baru: `L2.E6.PORSI_LEPAS[v]` = `JIKA(AWAL(L2.E6.UNIT_KELOLA[v]), L2.E6.LEPAS_KELOLA[v] / AWAL(L2.E6.UNIT_KELOLA[v]), L1.0.NOL)`; `L2.E6.BRUTO_LEPAS[v]` = `L2.E6.PORSI_LEPAS[v] * AWAL(L2.E6.BRUTO_BARU[v])`; `L2.E6.BRUTO_BARU[v]` = `AWAL(L2.E6.BRUTO_BARU[v]) + L2.E6.CAPEX_UNIT[v] - L2.E6.BRUTO_LEPAS[v]`; `L2.E6.CAPEX_SUSUT[v]` = `L2.E6.CAPEX_UNIT[v] - L2.E6.BRUTO_LEPAS[v]`. Semuanya MEMO tanpa akun.
- Rumus berubah: `UNIT_BUKA_ASAL` = `JIKA(BULAN_PERTAMA(L1.1.PERIODE), AWAL(L2.E6.ASET_UNIT_SALDO[v]), AWAL(L2.E6.UNIT_BUKA_ASAL[v])) * (L1.0.SATU - L2.E6.PORSI_LEPAS[v])`; `UNIT_BUKA_AWAL` = `JIKA(BULAN_PERTAMA(L1.1.PERIODE), AWAL(L2.E6.ASET_UNIT_SALDO[v]), AWAL(L2.E6.UNIT_BUKA_AKHIR[v])) * (L1.0.SATU - L2.E6.PORSI_LEPAS[v])`; di `PENY_UNIT_BARU` suku `GARIS_LURUS(L2.E6.CAPEX_UNIT[v], ...)` menjadi `GARIS_LURUS(L2.E6.CAPEX_SUSUT[v], L2.E6.UMUR_UNIT[v], L1.1.PERIODE)`; batas nilai buku tetap.
- Angka (penyusutan turun): OPS-38 0 / 0 / 196,3; OPS-37 0 / 12,5 / 12,5; OPS-41 0 / 9,6 / 9,6 (tidak disebut di 9a); OPS-62 0 / 0 / 5,0. Pos: beban pokok, aset unit, EBITDA tetap, laba naik. OPS-39, 42, 44, 79 tidak melepas unit kelolaan.
- Konsisten dengan `BUKU_LEPAS`, yang memakai saldo awal bulan: unit yang dijual tidak disusutkan di bulan lepas. Harga pelepasan rata-rata lawan per kelompok TIDAK diubah di sini (lihat R-a32).
- Uji: setelah semua unit dilepas, saldo dan penyusutan nol; masa kohort negatif berakhir tidak lebih dulu daripada kohort aslinya (sisa ekor dibatasi nilai buku).

**R-a17** (9a no. 15). KELAS A: uang jalan sudah dibayar lewat kasbon (aset), tetapi dicatat pula sebagai tagihan pemasok, akrual, dan dasar PPN. `registry-L2-E6.csv`. Tidak menyentuh L1.
- Usulan `L2.E6.IF_OVH_TUNAI`: `L2.E6.POOL_TUNAI + JUMLAH_v(L2.E6.BEBAN_SERVIS[v] + L2.E6.SEWA_VENDOR[v] + L2.E6.BEBAN_RUTE[v] + L2.E6.DARURAT[v] + L2.E6.BEBAN_TANGANI[v])` (suku `BEBAN_UJ` dibuang). Baris ini hanya dipakai `L1.12.AKRUAL` dan `L1.13.DASAR_BELI_LAIN`; beban pokok tidak berubah.
- Angka, utang lain turun: OPS-37 708,8 / 603,5 / 775,5; OPS-79 306,5 / 286,0 / 318,6; OPS-38 272,8 / 206,5 / 277,7; OPS-41 125,3 / 124,1 / 126,7; OPS-42 92,6 / 85,4 / 98,9; OPS-62 88,2 / 79,1 / 98,4; OPS-39 15,6 / 13,6 / 17,3.
- Akrual turun: OPS-37 153,6 / 130,7 / 168,0; OPS-38 59,1 / 44,7 / 60,2; OPS-79 55,8 / 52,1 / 58,0; OPS-41 28,5 / 28,2 / 28,8; OPS-62 19,3 / 17,3 / 21,5; OPS-42 14,1 / 13,0 / 15,0; OPS-39 2,4 / 2,1 / 2,6.
- PPN masukan turun: OPS-37 94,3 / 72,5 / 103,1; OPS-38 36,3 / 24,8 / 36,9; OPS-79 28,5 / 24,1 / 29,7; OPS-41 17,5 / 15,7 / 17,7; OPS-62 9,9 / 8,0 / 11,0; OPS-42 8,6 / 7,2 / 9,2; OPS-39 1,5 / 1,1 / 1,6. OPS-44 nol.
- Akibat: kas turun sebesar penurunan utang dan akrual; revolver dan bunga bisa berubah, terutama OPS-37 (sekitar 862 di Januari). Laba lain tetap.
- Ragu: bila sebagian uang jalan berfaktur pajak, porsinya bisa ditambah lewat R-a25. Saldo pembuka utang tidak diubah.

### 3.6 Engine E7 dan lapis khususnya

**R-a18** (9a no. 12; keputusan pemilik no. 11). KELAS A: kenaikan indeks menilai ulang volume yang sudah selesai. `registry-L3-OPS-44.csv`. Tidak menyentuh L1 atau rumus E7.
- Sekarang: `L3.OPS44.NILAI_TARIF` = `JUMLAH_i(L2.E7.VOL_RAP[r,i] * L3.OPS44.TARIF_EFEKTIF[r,i])`.
- Usulan: `JIKA(BULAN_PERTAMA(L1.1.PERIODE), JUMLAH_i(L2.E7.VOL_RAP[r,i] * L3.OPS44.TARIF_EFEKTIF[r,i]), AWAL(L3.OPS44.NILAI_TARIF[r]) + JUMLAH_i(L2.E7.VOL_RAP[r,i] * (L1.0.SATU - AWAL(L2.E7.KURVA_S_KUM[r,i])) * (L3.OPS44.TARIF_EFEKTIF[r,i] - AWAL(L3.OPS44.TARIF_EFEKTIF[r,i]))))`. Tarif baru hanya berlaku untuk volume yang belum dikerjakan di awal bulan.
- Angka: OPS-44 Maret saja. Kenaikan nilai kontrak 3.550 / 819 / 313 (kontrak utama, hauling, sewa alat) menjadi 2.021 / 766 / 19. Pendapatan turun 723 + 6 + 294 = 1.023; termin turun 46 + 2 + 19 = 67; aset kontrak, piutang, PPN, retensi, provisi ikut. Januari dan Februari tetap, saldo pembuka tidak diubah.
- Batas: dengan pengakuan menurut progres biaya, sisa kenaikan 1.058 tetap diakui menurut persentase penyelesaian, sedangkan 9a menghitung 212 bila eskalasi diakui langsung per volume bulan itu. Pilihan pengakuan langsung adalah KELAS B dan butuh jalur baru di E7.
- Uji: kontrak yang selesai di bulan perubahan hanya naik atas sisa volumenya; `BUKU_PESANAN` lebih dekat ke sisa nilai kontrak.

**R-a19** (9a no. 43). KELAS A, kecil: catatan `HARGA_VO` "kosong berarti memakai harga kontrak", tetapi yang dipakai harga sebaran anggaran. `registry-L3-OPS-44.csv`. Tidak menyentuh L1.
- Usulan: `L3.OPS44.TARIF_EFEKTIF[r,i]` diberi masuk_ke `L2.E7.HARGA_VO`; rumusnya tetap.
- Angka: OPS-44 nilai pekerjaan tambah Februari 849,4 menjadi 850,1; bagian sah naik 0,5, pendapatan kumulatif naik sekitar 0,2. Uji: `NILAI_VO` = 30.000 x 28.336.

**R-a20** (9a no. 34). KELAS A: "nilai kontrak awal" berubah sesudah kontrak ditandatangani, bertentangan dengan labelnya dan dengan `BUKU_PESANAN`. `registry-L2-E7.csv`. Tidak menyentuh L1.
- Baris baru `L2.E7.KONTRAK_BERLAKU[r]` (MEMO) = `JIKA(SAMA(L1.1.PERIODE, L2.E7.BULAN_KONTRAK[r]), L1.0.SATU, JIKA(BULAN_PERTAMA(L1.1.PERIODE), JIKA(AWAL(L2.E7.BUKU_PESANAN[r]), L1.0.SATU, L1.0.NOL), AWAL(L2.E7.KONTRAK_BERLAKU[r])))`.
- `L2.E7.NILAI_KONTRAK_AWAL` = `JIKA(KOSONG(L2.E7.NILAI_KONTRAK_LANGSUNG[r]), JIKA(AWAL(L2.E7.KONTRAK_BERLAKU[r]), AWAL(L2.E7.NILAI_KONTRAK_AWAL[r]), L2.E7.NILAI_RAB[r] * (L1.0.SATU - L2.E7.DISKON_NEGO[r])), L2.E7.NILAI_KONTRAK_LANGSUNG[r])`.
- Angka: hanya PRD-47 Maret: nilai kontrak infrastruktur 14.670 menjadi 14.421; pendapatan turun 28,5; termin turun 12,4; aset kontrak, piutang, PPN ikut. OPS-46 memakai anggaran juga, tetapi nilainya tetap 37.467 dan 16.879, jadi tidak berubah. OPS-44, OPS-63, PRD-60 memakai nilai langsung.
- Uji: `BUKU_PESANAN` = nilai kontrak + pekerjaan tambah sah - pendapatan kumulatif. Provisi kerugian bisa muncul karena biaya naik tanpa kenaikan harga; itu benar.

**R-a21** (9a no. 58; 9b no. 53; keputusan pemilik no. 12). KELAS A, hanya akun TB: pemakaian provisi dicatat di akun kedua tanpa lawan. `registry-L3-PRD-60.csv` (`BIAYA_PERBAIKAN_GARANSI`), `registry-L3-OPS-63.csv` (`BIAYA_PERBAIKAN_E7`). Tidak menyentuh L1.
- Usulan: kosongkan `akun_penampung` kedua baris dan isi `fsli` "Provisi biaya pemeliharaan". Ini pola `L3.OPS46.BIAYA_PERBAIKAN_CACAT`, yang TB-nya seimbang.
- Angka: akun `K18_PROVISI_GARANSI` PRD-60 0 / -40 / -95 dan OPS-63 0 / 0 / -15 menjadi nol; TB seimbang. Laporan tidak berubah. Akun itu lalu tidak punya pengisi di kedua paket; buang dari daftar akun paket bila tidak dipakai baris lain.
- Uji: jumlah akun aset, liabilitas, ekuitas nol di semua paket. `CEK_TB` sekarang tidak menangkap kesalahan ini, jadi pakai penjumlahan terpisah.

**R-a22** (9a no. 53, bagian OPS-44 no. 2). KELAS A laten: tenaga langsung hilang dari beban bila jam orang kontrak nol, padahal tetap dibayar. `registry-L2-E7.csv`. Tidak menyentuh L1.
- Usulan: `L2.E7.IDLE` ditambah `+ JIKA(SAMA(L2.E7.JAM_ORANG_TOTAL, L1.0.NOL), L1.9.BIAYA_SDM[k=LANGSUNG] * L2.E7.PORSI_BERSAMA, L1.0.NOL)`. Sama dengan perlakuan pool tanpa dasar pembagi di baris itu juga. `CEK_ALOKASI` dikurangi suku yang sama.
- Angka: nol, jam orang kelima paket E7 tidak nol. Uji: jam orang dinolkan di salinan; laba turun sebesar porsi SDM langsung dan `CEK_NERACA` nol.

### 3.7 Memo salah jelas yang murah

**R-a23** (9a no. 62, 63, 65, 66 dan temuan lama OPS-62 no. 1). KELAS D, tanpa pengaruh laporan. Tidak menyentuh L1. Kerjakan bila paketnya memang sudah dibuka (OPS-30 dan OPS-34 tidak punya butir X).
- `L3.OPS30.PENJUALAN_HILANG` = `JUMLAH_p(L2.E1.PDPT_HILANG[p])` (Januari 1.571 menjadi 524).
- `L3.OPS36.KEBOCORAN_UNIT`: `L2.E1.PENYISIHAN_SALDO[p]` menjadi `(L2.E1.PENYISIHAN_SALDO[p] - AWAL(L2.E1.PENYISIHAN_SALDO[p]))`.
- `L3.OPS34.MARGIN_UNIT_BARU`: buang suku `- L3.OPS34.SELISIH_BBN_UNIT[p=baru]` (sudah ada di biaya unit).
- `L3.OPS39.GP_PER_KG` = `JIKA(JUMLAH_c(L2.E6.VOL_BP[v,c] * L2.E6.MUATAN_EFEKTIF[v,c]), L2.E6.MARGIN_LAYANAN[v] * L2.E6.VOL_JUAL_V[v] / JUMLAH_c(L2.E6.VOL_BP[v,c] * L2.E6.MUATAN_EFEKTIF[v,c]), L1.0.NOL)`.
- `L3.OPS62.HARI_PIUTANG` = `JIKA(L3.OPS62.F_JASA + L3.OPS62.F_MATERIAL, L3.OPS62.F_PIUTANG * L1.1.HARI_KAL / (L3.OPS62.F_JASA + L3.OPS62.F_MATERIAL), L1.0.NOL)`.

### 3.8 KELAS C, netral selama isian baru kosong
Semua di bawah ini: angka semua paket tetap; masukan rekaan tidak diubah. Risiko bersama: baris ASUMSI baru menambah DAFTAR-INPUT semua paket engine itu, dan pengisian datanya kelak mengubah kunci. Saran: kerjakan bersama revisi 10 hanya R-a28, R-a29, R-a32, R-a34; sisanya boleh menunggu keputusan pemilik.

**R-a24** (9a no. 9) utang usaha valas. `registry-L1.csv`. **L1, SEMUA PAKET KENA** (struktur); netral.
- Baru: `L1.14.PORSI_VALAS_UTANG` (ASUMSI); `L1.12.SELISIH_KURS_UTANG` (RUMUS ARUS, akun selisih kurs) = `L1.0.NOL - AWAL(L1.14.UTANG_BAHAN) * L1.14.PORSI_VALAS_UTANG * L1.12.FAKTOR_KURS`. `L1.15.KEUANGAN` ditambah `- L1.12.SELISIH_KURS_UTANG`. Jangan ditambahkan kembali di `L1.15.AK_OPERASI`: selisihnya dibayar kas saat utang lunas. Bila diisi: PRD-80, PRD-60, OPS-35, OPS-36; rugi atau laba kurs menurut 9a sampai 3.354 per bulan.

**R-a25** (9a no. 17) porsi PPN masukan per kelompok. `registry-L1.csv`. **L1, SEMUA PAKET KENA** (struktur); netral.
- Baru: `L1.13.PORSI_PPN_OVH_ENGINE` (ASUMSI) dan `L1.13.PORSI_PPN_OVH_EF` = `JIKA(KOSONG(L1.13.PORSI_PPN_OVH_ENGINE), L1.13.PORSI_PPN_MASUKAN, L1.13.PORSI_PPN_OVH_ENGINE)`. `PPN_MASUKAN` ditambah `+ L2.IF.OVH_TUNAI * L1.13.TARIF_PPN * (L1.13.PORSI_PPN_OVH_EF - L1.13.PORSI_PPN_MASUKAN)`; `L1.14.UTANG_LAIN` ditambah suku yang sama x `L1.14.DPO_LAIN / L1.1.HARI_KAL`. Sasaran: OPS-39 (471 / 360 / 537).

**R-a26** (9b, uang muka kapal OPS-79; keputusan pemilik no. 6) uang muka aset tetap. `registry-L1.csv`. **L1, SEMUA PAKET KENA** (struktur); netral.
- Baru: `L1.14.UM_ASET_TETAP` (ASUMSI SALDO, akun baru). `L1.15.TOTAL_ASET` ditambah `+ L1.14.UM_ASET_TETAP`; `L1.15.AK_INVESTASI` ditambah `- (L1.14.UM_ASET_TETAP - AWAL(L1.14.UM_ASET_TETAP))`. Data OPS-79 dipindah belakangan (3.500 di Februari). Mungkin juga ditulis bagian b; kerjakan sekali saja.

**R-a27** (9a no. 10) uang muka pembelian melunasi utang. `registry-L1.csv`, antarmuka `L2.IF`, `registry-L2-E1.csv`. **L1, SEMUA PAKET KENA** (struktur, dan setiap engine butuh baris ekspor baru bernilai nol); netral.
- Baru: `L2.E1.PORSI_LUNAS_UM[r]` (ASUMSI); `L2.E1.IF_BELI_LUNAS` = `JUMLAH_p((L2.E1.BELI_RP[p] + L2.E1.PROSES_KAP[p]) * JUMLAH_r(L2.E1.PORSI_PRINSIPAL[p,r] * L2.E1.PORSI_LUNAS_UM[r]))`; `L1.14.UTANG_BAHAN`: `(L2.IF.BELI - L2.IF.PDPT_INTERNAL)` menjadi `(L2.IF.BELI - L2.IF.PDPT_INTERNAL - L2.IF.BELI_LUNAS)`. Paling mahal di antara KELAS C; saran: revisi berikutnya. Sasaran: OPS-42 (uang muka 2.800 / 2.350 / 3.140), OPS-35.

**R-a28** (9a no. 13) hari tagih jasa. `registry-L2-E1.csv`. Tidak menyentuh L1.
- Baru: `L2.E1.HARI_TAGIH_JASA[v]` (ASUMSI); `L2.E1.PIUTANG_JASA[v]` (RUMUS SALDO, akun piutang usaha) = `L2.E1.PDPT_JASA[v] * (L1.0.SATU + L1.13.TARIF_PPN) * L2.E1.HARI_TAGIH_JASA[v] / L1.1.HARI_KAL`; ditambahkan ke `IF_ASET_OPS_LAIN`. Sasaran: OPS-39, OPS-34, OPS-32, OPS-70. Uji akun piutang yang diisi dua baris saldo.

**R-a29** (9a no. 21) porsi beban pokok jasa yang berfaktur. `registry-L2-E1.csv`. Tidak menyentuh L1. Bukan KELAS A karena catatan `BIAYA_JASA_UNIT` memuat upah teknisi, yang memang tanpa faktur.
- Baru: `L2.E1.PORSI_FAKTUR_JASA[v]` (ASUMSI). `IF_OVH_TUNAI` = `L2.E1.POOL_TUNAI + JUMLAH_v(L2.E1.HPP_JASA[v] * L2.E1.PORSI_FAKTUR_JASA[v])`. Sasaran: OPS-39 (utang lain sampai 361), OPS-32, OPS-34, OPS-70.

**R-a30** (9a no. 28) masa pengakuan garansi tambahan. `registry-L2-E1.csv`. Tidak menyentuh L1.
- Baru: `L2.E1.MASA_JASA[v]` (ASUMSI, bulan); `L2.E1.JASA_TUNDA[v]` = `JIKA(KOSONG(L2.E1.MASA_JASA[v]), L1.0.NOL, L2.E1.PDPT_JASA[v] - GARIS_LURUS(L2.E1.PDPT_JASA[v], L2.E1.MASA_JASA[v], L1.1.PERIODE))`; `L2.E1.LIAB_JASA[v]` = `AWAL(L2.E1.LIAB_JASA[v]) + L2.E1.JASA_TUNDA[v]` masuk `IF_LIAB_OPS_LAIN`. Pengurang pendapatan harus lewat jalur yang tidak mengubah dasar PPN (`IF_PDPT_SAMPINGAN` dipakai untuk keduanya), jadi rancangan akhirnya perlu satu baris antarmuka lagi. Saran: tunda. Sasaran: OPS-32 (131 / 137 / 121).

**R-a31** (9a no. 42) beban jual tanpa faktur. `registry-L2-E1.csv`. Tidak menyentuh L1.
- Baru: `L2.E1.PORSI_NONFAKTUR_JUAL[c]` (ASUMSI); `IF_BEBAN_JUAL_NONKAS` = `JUMLAH_c(L2.E1.BEBAN_JUAL_LAIN[c] * L2.E1.PORSI_NONFAKTUR_JUAL[c])`. Lapis umum sudah mengurangkannya dari dasar PPN dan utang. Sasaran: OPS-30 (dasar di bawah 3 per bulan), OPS-32 subsidi cicilan (158 / 166 / 145).

**R-a32** (9a no. 7, bagian harga pelepasan; keputusan pemilik no. 10) pelepasan per kelompok unit. `registry-L2-E6.csv`, sesudah R-a16. Tidak menyentuh L1.
- Bukan KELAS A: label `BUKU_PER_UNIT` memang "rata-rata", dan unit mana yang dijual adalah fakta. Baru: `L2.E6.LEPAS_BUKA[v]` (ASUMSI, unit lama kelolaan yang dijual). Bila terisi, porsi lepas dihitung terpisah: saldo pembuka = `L2.E6.LEPAS_BUKA[v]` / unit lama tersisa, pembelian baru = sisanya / unit baru tersisa, dan `BUKU_LEPAS` = jumlah kedua bagian. Bila kosong, rumus R-a16 berlaku. Butuh baris jumlah unit per kelompok. Sasaran: OPS-38 (laba Maret bergeser 4.070).

**R-a33** (9a no. 18) penutupan kontrak. `registry-L2-E7.csv`. Tidak menyentuh L1.
- Baru: `L2.E7.TUTUP_PROVISI_PCT[r]` (ASUMSI, porsi provisi dibalik di bulan serah terima akhir); `L2.E7.PROVISI_BALIK[r]` = `JIKA(SAMA(L1.1.PERIODE, L2.E7.BULAN_FHO[r]), (AWAL(L2.E7.PROVISI_PEML[r]) + L2.E7.BEBAN_PEML[r] - L2.E7.BIAYA_PERBAIKAN[r]) * L2.E7.TUTUP_PROVISI_PCT[r], L1.0.NOL)`; dikurangkan di `PROVISI_PEML` dan `IF_HPP`. Sisa aset kontrak cukup lewat isian termin (kumulatif 98,4 persen di OPS-44 dan 95,6 persen di PRD-47). Sasaran Maret: provisi OPS-46 421, PRD-47 150, OPS-44 134, PRD-60 110.

**R-a34** (9a no. 53, saldo pembuka pengembangan; keputusan pemilik no. 16) amortisasi saldo pembuka. `registry-L2-E7.csv`. Tidak menyentuh L1.
- Salin pola E2 yang sudah ada (`SISA_MASA_PENGEMBANGAN_AWAL`, `MASA_PENGEMBANGAN_AWAL_EF`, `AMORT_PENGEMBANGAN_AWAL`, `SISA_PENGEMBANGAN_AWAL`), lalu `AMORT_PENGEMBANGAN` ditambah `+ L2.E7.AMORT_PENGEMBANGAN_AWAL`. Netral karena saldo pembuka E7 nol di semua paket. E8 di bagian b.

**R-a35** (9a no. 4, 30, 36 dan temuan lama PRD-57 no. 3) empat isian penanda kecil. Tidak menyentuh L1.
- `L2.E3.PORSI_LUAR_PPN[c]`: `IF_DASAR_PPN` = `L2.E3.IF_DASAR_PIUTANG[c] * (L1.0.SATU - L2.E3.PORSI_LUAR_PPN[c]) + JUMLAH_p(L2.E3.PPN_HT_SELISIH[p,c])`. Piutang di L1 masih memuat PPN penuh, jadi perlu tinjauan L1 sebelum diisi. Sasaran: PRD-80 subsidi (7.905 / 4.307 / 6.863).
- `L2.E7.DENDA_TERMIN[r]` (nilai denda yang ditagih di akhir): `TERMIN_BRUTO` = `(L2.E7.NILAI_EFEKTIF[r] + L2.E7.DENDA_TERMIN[r]) * L2.E7.TERMIN_PCT[r]`. Sasaran: PRD-60 (36 / 60 / 60).
- `L2.E1.TOLAK_RABAT_PCT[r]`, kosong berarti sama dengan `TOLAK_PCT`: persen ditolak khusus rabat dan insentif. Sasaran: OPS-42 (23 / 20 / 24).
- `L3.PRD57.BEBAS_DMO[c]`: `KLAIM_DMO` dikalikan `(L1.0.SATU - L3.PRD57.BEBAS_DMO[c])`. Sasaran: pengurang harga pada kargo ekspor PRD-57 (195 / 108 / 184).

## 4. KELAS B untuk pemilik (urut dampak rupiah sebulan terbesar)
1. Pajak lebih bayar negatif di liabilitas (9a no. 1, L1, semua paket): 29.058 di PRD-80. Catatan: PPh final di baris L1 yang sama sudah dipindah ke aset; netral untuk laba.
2. Porsi olah ulang mengurangi bahan baru (no. 8, E2 dan E3): 3.241 / 1.667 / 3.397 di PRD-80; arti isian.
3. Pembiayaan persediaan di arus operasi atau pendanaan (no. 11, E1): 2.916 di OPS-36.
4. PPN masukan atas pembayaran ambil-atau-bayar (bagian no. 2): 1.788 di PRD-80.
5. Dasar kekurangan ambil-atau-bayar: pembelian atau pemakaian, dan periodenya (no. 56): beban 1.542 di PRD-77.
6. Biaya armada dibagi menurut nilai terpasang termasuk alat sewa, dan mobilisasi (no. 46): 1.313 di OPS-44.
7. Eskalasi solar diakui langsung per volume atau menurut progres (sisa no. 12): sekitar 850 di OPS-44 Maret.
8. Pesanan ditahan kredit hilang atau tertunda; porsi kontrak PRD-13 (no. 51): 722 di OPS-36.
9. Tenaga langsung proyek yang menganggur ikut biaya kontrak (9b no. 14, E7): 360 / 470 / 380 di OPS-63, klaim penulis.
10. Rabat linier tanpa ambang (no. 20): 367 dan 223 di OPS-36.
11. Layanan berlangganan diakui menurut biaya atau garis lurus (9b no. 17, E7): 286 / 202 / -5 di OPS-63.
12. Bulan mulai susut unit baru (no. 22, E6): 189 di OPS-38, 32 di OPS-37, 29 di OPS-62, 15 di OPS-42.
13. Listrik toko di beban pokok atau beban penjualan (no. 23): 171 di OPS-30. Catatan registry sengaja memilih beban pokok.
14. Refund pembiayaan: pendapatan usaha atau lain-lain, dan kaitan volumenya (no. 24): 171 di OPS-34.
15. Sisi pembeli penjualan antar-engine (memo bagian G, L1): 149 di OPS-70; juga PRD-04, 15, 20, 47.
16. Upah variabel satu engine dibagi porsi bersama (no. 29, L1 dan semua engine): 101 di PRD-59, 52 di PRD-47.
17. Kapitalisasi pengembangan sebelum beban menganggur (no. 54): dasar 92 per bulan di PRD-60.
18. Bibit antar-engine memakai biaya bulan lalu (no. 32): 32 di PRD-59; catatan registry menyebutnya sengaja, untuk memutus sirkular.
19. Benih sumber: keluar dari stok atau dibeli (no. 33): 30 di PRD-13.
20. Unit keluar tanpa hapus buku (no. 35): 26 per bulan di OPS-42; bisa lewat register aset lapis umum.
21. Insentif atas unit retur (no. 40): 2,3 di OPS-36.
22. Klaim memuat ongkos masuk dan bea (sisa no. 41), dan klaim terima tidak mengurangi utang (9b no. 35): 2 di OPS-33; paket lain tidak dihitung.
23. Beban garansi tanpa provisi, dasar potongan kartu, dan BBN (no. 55; 9b no. 32): PPN atas garansi 1,5 di OPS-70; lainnya tidak dihitung.
24. Voyage lintas bulan diakui penuh (no. 44): tidak dihitung.
25. Hari ballast di waktu kapal, dan bunker sewa berjangka (no. 45): tidak dihitung; bila diperbaiki, volume OPS-38 harus diturunkan karena hari terpakai 386 lawan 305.
26. Pembagian premi awak dan arti jam awak bertarif (no. 47): tidak dihitung.
27. Muatan balik dan km kosong (no. 48); volume konsolidasi OPS-39 (no. 49); dasar susut OPS-42 (no. 50): cek dulu, tidak dihitung.
28. Saldo hari klaim prinsipal di atas 30 hari (E1, pola serupa R-a15): sama dengan cara piutang usaha dihitung, jadi dibiarkan kecuali pemilik ingin jadwal.
29. Harga beli elemen PRD-47 diisi tangan (bagian no. 53): nol sekarang; ikut keputusan bagian G.

## 5. KELAS D
16 butir (9a no. 61 sampai 76). Empat di antaranya masuk R-a23 karena salah jelas dan murah (no. 62, 63, 65, 66), ditambah satu memo lama OPS-62.

## 6. Urutan kerja yang disarankan
1. E6 (R-a15, a16, a17), lalu lapis khusus E1 (a01 sampai a07), E2 (a08, a10), E3 (a12, a13, lalu a11), E7 (a18 sampai a22), terakhir akun (a09, a21).
2. Sesudah tiap kelompok, bandingkan semua paket dengan garis dasar: yang bertanda o atau tidak tercantum harus identik.
3. Lanjutkan ke tinjauan kebijakan dan kunci 22 paket hanya sesudah bagian b juga masuk.
