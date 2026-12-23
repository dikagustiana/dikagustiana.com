# CATATAN PENULIS KEBIJAKAN: OPS-39 (engine E6 + E1)

Status: usulan. Ditulis dari kolom `rumus` registry paket, `masukan/` (dibaca, tidak diubah), dan `CATATAN-PAKET.md`. Registry L1, L2-E1, dan L2-E6 identik (diff) dengan OPS-36 dan OPS-38. Mesin hitung **tidak dijalankan**.

Pemeriksaan sendiri: `hitung_tangan.py` menghitung seluruh model dengan pecahan eksak dari `masukan/`, tanpa membaca registry, lalu membandingkan dengan keluaran mesin yang **sudah** dibuat mandor di `/tmp/s7/f/OPS-39`:
- pos laporan 123 dari 123 (41 × 3 bulan);
- POS-RINCI 510 dari 510 sel (40 pos; sama dengan jumlah sel mesin untuk id itu);
- akun TB 420 dari 420 (140 akun × 3 bulan). ELIMINASI dan MAP tidak ada di keluaran mesin;
- pos antara lain: 2.061 sel dibanding seluruhnya, 0 beda.

Toleransi 1e-6 atau relatif 1e-11. Batas bukti: skrip ditulis orang yang sama yang membaca rumus, dan kerangka lapis umumnya diambil dari skrip OPS-38. Jadi ia membuktikan cara hitungnya cocok, bukan bahwa kalimatnya cukup bagi pembaca yang belum melihat rumus; itu diuji penyusun kunci.

## 1. Keraguan atas rumus (lima terpenting di atas; kebijakan menggambarkan apa adanya)

1. **PPN masukan carrier penuh, PPN keluaran freight 10%.** `L1.13.PPN_MASUKAN` memakai satu porsi (90%) untuk semua pembelian termasuk `L2.E6.SEWA_VENDOR`, sedangkan `PORSI_KENA_PPN` freight 0,1. Akibatnya saldo PPN lebih bayar terus membesar (−363, −696, −1.113 juta) dan menekan liabilitas modal kerja. Bila jasa freight memakai dasar nilai lain, pajak masukannya umumnya perlu diperlakukan khusus; tidak ada isian porsi per jenis pembelian. Perlu keputusan pemilik.
2. **Pendapatan jasa E1 tanpa piutang** (celah 6 CATATAN-PAKET) **dan beban pokok jasa tanpa PPN masukan, utang, dan akrual.** `HPP_JASA` tidak masuk `L2.E1.IF_OVH_TUNAI`, padahal isinya tagihan pihak ketiga (pelabuhan, agen). PPN keluarannya 100%. Biaya jasa diindeks inflasi tetapi tarif jasa tidak, jadi margin jasa tergerus tiap bulan.
3. **Seluruh overhead E6 dan 45% biaya bersama jatuh ke pickup** (celah 4 CATATAN-PAKET). Margin pickup negatif dan margin moda carrier tidak memuat biaya staf operasi. Laporan total tidak terpengaruh; laba per moda menyesatkan.
4. **M3 diterima gudang tidak sama dengan m3 LCL dari E6.** `M3_KONSOL` hanya mengisi permintaan (`VOL_PESAN`); `BELI_UNIT` dihitung mundur dari m3 keluar dan target isi gudang. Januari: 848 m3 dikirim, 769,8 diterima, 791,2 keluar. Sisa 5% dan 10% yang tidak ditangani hilang. Jam terima, jam alat, dan pool bertarif memakai 769,8.
5. **Porsi biaya bersama satu angka untuk semua jenis biaya.** Penyusutan bangunan gudang dan sewa perluasan gudang 45% dipikul freight; penyusutan pickup 55% dipikul gudang; borongan stuffing 45% dipikul pickup. Total beban pokok tidak berubah selama porsi berjumlah 1.
6. Akrual (5 hari) dan utang lain-lain (30 hari) sama-sama dihitung dari beban carrier penuh bulan itu; memo `AKRUAL_CARRIER` (8%) angka ketiga yang tidak terhubung.
7. `LISTING`, `KOMISI`, dan DSO hanya melihat pendapatan freight; tidak ada cara mengenakan komisi pada jasa.

## 2. Celah registry baru

- **`SKEN_VOL` terhitung dua kali di gudang.** `L3.OPS39.M3_KONSOL` memakai `L2.E6.VOL_BP` (sudah × (1 + SKEN_VOL)), lalu `L2.E1.VOL_JUAL_BP` = `VOL_PESAN` × `PEMENUHAN` × (1 + SKEN_VOL) lagi. Skenario volume 10% menjadi 21% di gudang dan di jasa handling, tetapi 10% di jasa kepabeanan dan agen. Tidak berdampak di masukan ini (skenario kosong). K-08 dan K-110 menyebutnya. Pola yang sama mungkin ada di paket multi-engine lain yang mengalirkan volume antar-engine; belum saya periksa.
- **`L3.OPS39.GP_PER_KG`** membagi margin per shipment dengan `JUMLAH_c(MUATAN_EFEKTIF)`, yaitu muatan per shipment kontrak + spot. Dengan dua kanal hasilnya kira-kira separuh GP per kg sebenarnya (laut FCL Januari 180 per kg; tertimbang shipment sekitar 353). Penyebut yang wajar: jumlah shipment × muatan ÷ jumlah shipment. Hanya memo, tetapi masuk POS-RINCI, jadi definisinya di O.1 ditulis apa adanya.
- Celah 1, 5, 6 dan baris FSLI campuran di CATATAN-PAKET tetap berlaku.

## 3. Kebijakan lapis umum yang diubah (†)

K-01, K-03, K-04, K-07, K-08, K-09, K-40, K-41, K-43, K-44, K-45, K-50, K-52, K-58, K-61 sampai K-66, K-71, K-72, K-80 sampai K-86, K-90 sampai K-96, K-100 sampai K-103. Baru: K-93a (talangan).
- K-82, K-84, K-85, K-95, K-96, K-102: perlakuan bertanda menggantikan kalimat kerangka "lebih bayar disajikan sebagai aset". PPN lebih bayar teruji di ketiga bulan.
- K-65: sisa masa saldo awal 2 bulan, amortisasi saldo pembuka berhenti Februari.
- Paragraf tanpa perubahan arti (K-02, K-42, K-51, K-53, K-54, K-60, K-67, K-68, K-70, K-87, K-104) disalin utuh dari OPS-38 oleh `bangun_kebijakan.py`.

## 4. Mutasi (`MUTASI.csv`, 24 baris)

`lama` ada tepat sekali di rumus tiap `id`; rumus hasil terbaca parser. `bukti_mutasi.py` meniru tiap mutasi di hitung tangan: 24 dari 24 mengubah pos kunci. Uji dengan mesin adalah bagian mandor (`uji_mutasi_kunci.py` membaca `backtest/OPS-39/MUTASI.csv`, jadi berkas perlu disalin dari `tertutup/`).
- Tidak mengubah pos laporan: `utilisasi armada memakai shipment vendor juga` (tertangkap lewat akun IDLE dan pos rinci; beban menganggur dan overhead hanya bertukar tempat di beban pokok bulan yang sama).
- Tidak mengubah pos rinci, tertangkap pos laporan dan akun TB: `overhead tunai lupa beban carrier`, `PPN keluaran lupa pendapatan jasa pendukung`, `piutang talangan dibagi hari kerja`.
- Tidak ada mutasi yang hanya tertangkap kunci rinci.
- Tarif pool kedua engine diuji (`tarif bengkel ...`, `listrik gudang bertarif ...`). Kedua engine tidak punya blok shift.

## 5. Cabang tak teruji oleh masukan ini

E6:
- Kapasitas ruang yang membatasi muatan efektif (berat ditagih selalu di bawah kapasitas).
- Batas nol jumlah dibeli; penanganan muatan; input berkelompok LAIN; harga USD.
- Pembelian dan pelepasan unit, docking, unit kelolaan engine (kosong).
- Alokasi antar-moda: hanya pickup punya basis, jadi porsinya selalu 100%.
- Potongan dan klaim bersamaan pada satu pasangan moda × kanal; jam lewat selain laut FCL spot.
- Utilisasi armada di atas 1.

E1:
- Seluruh blok barang: harga, retur, prinsipal, klaim, penyisihan, pembiayaan, pengiriman, garansi, biaya saluran.
- Alokasi antarproduk (satu produk); aktivitas berbasis JAM; utilisasi ruang yang menjadi penentu; rasio jam alat atau jam orang sebagai penentu utilisasi `terima dan cek` (di ketiga bulan penentunya rasio kapasitas m3).
- Batas nol kebutuhan m3; utilisasi di atas 1.

Kedua engine: pool dengan jumlah basis nol; porsi bersama yang tidak berjumlah 1; porsi penjualan internal.

Lapis umum:
- Revolver (tidak pernah ditarik atau dilunasi); PPN kurang bayar yang disetor selain saldo pembuka; utang PPh lebih bayar; PPh tahun berjalan nol atau turun; rugi fiskal awal.
- Aset dalam penyelesaian bersaldo di akhir bulan (belanja dan siap pakai di bulan yang sama); aset habis umur di dalam horizon; sewa bertujuan JUAL atau UMUM.
- Setoran modal, valas, derivatif, kas dibatasi, PPh final, skenario, ongkos kirim lapis umum: kosong.

## 6. Yang belum selesai

Tidak ada untuk peran penulis. Kunci hitung tangan (penyusun kunci) dan uji mutasi dengan mesin (mandor) belum dibuat.

## 7. Revisi 10

Hanya tahap 2 (R-a17, R-a06, R-a16) yang mengenai paket ini; masukan tidak berubah.
- **K-nn berubah arti:** K-24, K-66, K-155, K-81, K-92 (uang jalan keluar dari overhead tunai); K-150, K-110, K-08, K-111, K-151 (skenario volume satu kali); K-28 (unit dilepas, laten). **Hanya angka penanda:** K-71, K-82. O.1 (`M3_KONSOL`, `VOL_JUAL_BP`, `BEBAN_UJ`), O.3, dan P(b) disesuaikan. Tidak ada pos rinci yang diganti.
- **Perakitan:** `bangun_kebijakan.py` tidak lagi membaca kebijakan OPS-38. Sebelas paragrafnya disimpan di `paragraf_umum.md`; rakitan terbukti sama byte dengan KEBIJAKAN lama sebelum disunting.
- **Pemeriksaan:** `hitung_tangan.py` diubah menurut kebijakan baru, lalu dibandingkan dengan `/tmp/s7/f/OPS-39` sesudah revisi: laporan 123 dari 123, TB 420 dari 420, pos rinci 510 dari 510, semua sel 2.061 tanpa beda. Sebelum diubah, skrip lama berbeda di 27 sel laporan dan 12 sel TB.
- **Batas bukti:** K-28 dan skenario volume tidak hidup di masukan ini, jadi kalimatnya hanya dicocokkan dengan rumus, bukan dengan angka mesin.
- **Mutasi:** 24 lama tetap terpasang tepat satu kali. Ditambah dua atas `L2.E6.IF_OVH_TUNAI`: uang jalan masuk lagi, dan biaya rute hilang. 26 dari 26 mengubah pos kunci menurut hitung tangan; belum diuji dengan mesin. `M3_KONSOL` sudah punya mutasi hidup; mutasi yang mengembalikan skenario ganda tidak dibuat karena tidak mengubah angka di masukan ini.
- **Celah lama yang selesai:** bagian 2 butir pertama (`SKEN_VOL` terhitung dua kali di gudang).
- **Keraguan baru:**
  1. Biaya rute (pickup spot) tetap berakrual, berutang, dan berPPN masukan, padahal di lapangan sering dibayar dari kasbon yang sama. Kecil di sini, tetapi perlu ditegaskan pemilik.
  2. Saldo pembuka akrual (220 juta) dan utang lain-lain (5,2 M) tidak ditata ulang, jadi sebagian perubahan kas Januari adalah penyesuaian definisi, bukan arus kas usaha.
  3. Angka di bagian 1 butir 1 (saldo PPN) kini −361, −693, −1.108 juta.

## 8. Revisi 11

Hanya tahap a (R-a15, dan R-a02 laten) yang mengenai paket ini; akun TB tidak bertambah dan masukan tidak berubah.
- **K-nn berubah arti:** K-27 (piutang klaim dua bagian). **Laten:** K-122 (klaim selisih terima tanpa biaya proses sendiri). O.2 (`ARM_PIUTANG_KLAIM`) dan O.3 (cek hari klaim) disesuaikan. Pos rinci tetap 40.
- **Perakitan:** rakitan dari `tertutup/` sama byte dengan KEBIJAKAN lama sebelum disunting; tidak ada bahan paket lain yang perlu dibekukan. Salinan lama: `KEBIJAKAN-sebelum-revisi11.md`.
- **Pemeriksaan:** `hitung_tangan.py` menurut kebijakan baru lawan `/tmp/s7/f/OPS-39` sesudah revisi: laporan 123 dari 123, TB 420 dari 420, pos rinci 510 dari 510, semua sel 2.064 tanpa beda. Kontrol TB diperiksa di ketiga bulan: akun neraca nol, sisa laba rugi sama dengan `IDLE`.
- **Mutasi:** 26 lama tetap terpasang tepat satu kali. Ditambah tiga atas `L2.E6.PIUTANG_KLAIM`: batas satu kali klaim dihapus, sisa klaim bulan lalu hilang, dan sisa dibagi hari kalender bulan itu. 29 dari 29 mengubah pos kunci menurut hitung tangan; belum diuji dengan mesin. Untuk R-a02 tidak ada mutasi: harga beli kosong, jadi mutasi apa pun atas `L2.E1.KLAIM_TERIMA_RP` tidak mengubah angka.
- **Cabang tak teruji:** batas atas sisa klaim bulan lalu; saldo pembuka piutang klaim yang tidak nol; hari klaim lebih dari dua bulan; klaim di dua bulan berurutan; klaim selisih terima bernilai.
- **Keraguan baru:**
  1. Sisa klaim bulan lalu memakai hari klaim bulan berjalan. Bila hari klaim diubah di tengah horizon, klaim lama ikut dihitung dengan hari yang baru.
  2. Saldo pembuka piutang klaim cair seluruhnya di Januari, juga bila hari klaim (45) lebih panjang dari sebulan. Tidak berdampak di sini karena saldo pembukanya nol.
