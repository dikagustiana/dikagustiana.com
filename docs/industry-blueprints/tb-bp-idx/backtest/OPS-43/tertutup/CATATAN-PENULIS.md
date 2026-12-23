# CATATAN PENULIS KEBIJAKAN OPS-43 (tertutup; boleh memuat potongan rumus)

Ditulis paling akhir. Kebijakan menggambarkan rumus registry apa adanya; keraguan di bawah TIDAK dibetulkan di KEBIJAKAN.md.

## Dasar dan pemeriksaan sendiri
- Registry L2-E5 identik dengan OPS-40; registry L1 identik dengan OPS-37. Paragraf lapis umum yang isinya sama diambil dari OPS-37 (`buat_fn.py`), sisanya ditulis ulang untuk paket ini.
- `hitung_tangan.py` lawan keluaran mesin `/tmp/s7/f/OPS-43` (dibuat mandor; mesin tidak saya jalankan): POS-LAPORAN 123 dari 123 sel (41 pos × 3 bulan); POS-RINCI 40 pos, 345 dari 345 sel; TB 360 sel (120 akun × 3), 0 beda; semua baris antara yang dihitung (1.636 sel) cocok. 33 akun TB tidak punya baris di hitung tangan karena bernilai nol di mesin (semua K17_*, empat K5 yang tidak dipakai, KIRIM, dan akun lapis umum yang kosong).
- Batas bukti: `hitung_tangan.py` ditulis oleh pihak yang membaca rumus, jadi kecocokannya membuktikan isi hitungan, bukan bahwa kalimat KEBIJAKAN cukup jelas bagi pembaca yang tidak melihat rumus. Itu baru terbukti lewat penyusun kunci.
- `bukti_mutasi.py`: 24 dari 24 mutasi mengubah pos kunci di hitung tangan. Mandor tetap perlu mengujinya dengan mesin.

## K-nn lapis umum yang diubah (†)
K-01, 03, 05, 07, 08, 40–45, 50, 52, 54–56, 58, 60–66, 71, 80–86, 90–96, 100–103. Pokok: dasar tagihan dan dasar PPN keluaran disesuaikan pembayaran di muka (K-80, K-90); "biaya operasi tunai engine" didefinisikan di K-38 dan dipakai di akrual, PPN masukan, dan utang lain-lain; aset kontrak, pendapatan diterima di muka, dan uang jaminan masuk modal kerja (K-95, K-96); uang jaminan dipotong masuk pendapatan lain-lain (K-100); saldo PPN, utang PPh, dan pajak tangguhan bertanda.

## Blok shift dan tarif pool
Engine E5 tidak punya blok shift (K-22a). Tarif pool listrik, air, dan pemeliharaan alat ketiganya diisi dan teruji.

## Keraguan atas rumus (urut penting)
1. **Regu alat bisa dibayar dua kali.** `UPAH_VARIABEL` membayar jam orang alat (4,3 jam per jam alat) dengan tarif jam harian, lalu menambah upah TKBM per ton, di atas gaji bulanan 14 orang LANGSUNG. Januari: upah harian 139,75 juta + TKBM 936 juta. Bila regu adalah TKBM atau karyawan bulanan, biayanya terhitung ganda. Jumlah pekerja harian (`HC_HARIAN` = 25) tidak terkait dengan biaya.
2. **Truk timbang dan gerbang dihitung dari dua sumber.** Januari 5.200 truk dari alat + 3.143 dari lapangan. Barang yang dibongkar ke lapangan lalu keluar dengan truk dihitung dua kali (celah 3 CATATAN-PAKET). Kebijakan K-23 menjumlah keduanya.
3. **Aset kontrak menumpuk di atas piutang.** `IF_DASAR_PIUTANG` tidak dikurangi pendapatan yang belum bernota, jadi pendapatan tambat dan tumpuk 4 dan 2 hari terakhir ada di piutang (lewat DSO) dan di `ASET_KONTRAK` (Januari 46,9 juta). PPN keluaran juga sudah terutang atas bagian yang belum bernota.
4. **Okupansi total menjumlah satuan berbeda.** Meter-jam, jam alat, dan m²-hari dijumlah lurus; faktor serap praktis ditentukan lapangan dan dermaga, jam alat (sekitar 1.300) tidak berpengaruh. Beban kapasitas menganggur Maret 47,6 juta bergantung pada pilihan satuan ini. Basis pool air dan pool mutu punya masalah yang sama.
5. **Beban pokok per tipe tidak bermakna untuk dermaga dan lapangan.** Pool penyusutan berbasis jam alat, dan jam alat hanya ada di alat, sehingga penyusutan dermaga dan lapangan 60 juta per bulan jatuh ke alat. Sebaliknya upah TKBM dibagi menurut jam orang, sehingga sebagian jatuh ke dermaga dan lapangan, dan `HPP_Q` bongkar muat nol. Totalnya benar; angka per tipe dan per lini tidak.

Keraguan lain (lebih kecil):
- `KETERSEDIAAN_FISIK` membagi jam turun dengan jam operasi satu unit, jadi isian harus rata-rata per unit (celah 2 CATATAN-PAKET). K-20 menyebutnya terang.
- Klaim susut berbasis pendapatan tumpuk, bukan nilai atau berat barang yang susut.
- Diskon nota dan hari belum bernota tidak menjangkau layanan, padahal bongkar muat adalah pendapatan terbesar (celah 4 CATATAN-PAKET).
- Suku cadang dibebankan langsung per jam alat, sedangkan pool pemeliharaan alat juga punya bagian dasar dan bagian per jam alat; pemisahannya harus dijaga di isian.
- `F_TKBM` berlabel "upah TKBM dan sewa alat" tetapi hanya memuat TKBM, dan membagi dengan `UPAH_VARIABEL` tanpa penjaga: bila tidak ada upah harian dan TKBM, hasilnya galat (memo).
- `BIAYA_PER_TON` dan `MARGIN_PER_TON` tidak memuat beban kapasitas menganggur, jadi margin per ton Maret terlalu tinggi dibanding laba kotor. `BBM_PER_TON` tanpa indeks inflasi, jadi tidak sama dengan solar per ton di beban pokok.
- Saldo pembuka pendapatan diterima di muka tidak pernah dilepas (sama seperti OPS-40); di masukan ini nol, jadi tidak berpengaruh.
- PPN keluaran 11% penuh atas semua jasa dan satu porsi PPN masukan 0,9 adalah asumsi masukan. Perlakuan PPN jasa kepelabuhanan perlu diputuskan pemilik; tidak saya periksa ke peraturan.

## Catatan atas masukan dan CATATAN-PAKET (tidak diubah)
- CATATAN-PAKET menyebut galat pembagian nol di `MARGIN_PCT` tipe alat. Registry sekarang sudah menjaganya; `galat.csv` terbaru hanya memuat satu peringatan BERIKUT.
- Basis upah tiap tipe ditulis dua kali (atribut di `anggota.csv` dan `isian.csv`), nilainya sama.

## Mutasi yang hanya tertangkap sebagian kunci
- "upah langsung dibagi menurut jam alat": hanya kunci rinci (`UPAH_T`, `HPP_T`).
- "jam henti karena pelanggan ikut mengurangi kapasitas", "kapasitas memakai hari kalender tanpa hari tutup", dan "faktor serap tanpa okupansi normal": akun TB `IDLE` dan kunci rinci; beban pokok laporan tetap karena hanya memindahkan angka antara overhead tipe dan beban menganggur.
- 20 mutasi lain mengubah pos laporan.

## Cabang tak teruji (masukan ini)
- Minimum tagihan kontrak; permintaan melebihi kapasitas di dermaga dan alat (di lapangan **teruji**, Februari).
- Hari bebas melebihi dwell (batas porsi 1); pembelian bahan terpotong nol; harga USD.
- Basis upah BORONG; energi per satuan layanan; pool tanpa basis. Faktor serap terpotong 1 dan di bawah 1 keduanya **teruji**.
- Pembayaran di muka bermasa habis di dalam horizon dan saldo pembukanya; lebih dari satu penerimaan.
- Porsi penjualan internal, pungutan, sewa garis lurus, insentif, properti investasi, blok konsesi, blok konten.
- Revolver: pelunasan penuh (Januari) teruji; penarikan, pelunasan sebagian, dan batas plafon tidak.
- Saldo PPN, utang PPh, dan pajak tangguhan negatif; lantai nol PPh; rugi fiskal awal; beban pajak kini negatif; setoran modal; PPh final; talangan; derivatif; kas dibatasi; selisih kurs.
- Pembayaran bonus (bulan 12); sisa masa saldo pembuka biaya dibayar di muka; uang muka lapis umum; pengiriman lapis umum; jumlah orang khusus; aset yang umurnya habis dalam horizon; rugi pelepasan.
- Semua input skenario L1.17 kosong. Sembilan baris AKTUAL lapis khusus dan CEK yang merujuknya hanya bermakna di bulan aktual.

## Celah registry baru
Belum tercantum di CATATAN-PAKET: keraguan 1 (regu alat, gaji bulanan, dan TKBM bisa berganda), keraguan 3 (aset kontrak di atas piutang; sudah dicatat di OPS-40, berlaku untuk semua paket E5), bagian penyusutan dermaga pada keraguan 5, pembagi `F_TKBM` tanpa penjaga, dan beban menganggur yang tidak masuk biaya per ton.

## Berkas
`bagian_A.md`, `bagian_BE.md`, `bagian_FN.md` (dari `buat_fn.py`), `bagian_OP.md` digabung berurutan menjadi `../KEBIJAKAN.md`; `hitung_tangan.py`, `periksa_penulis.py`, `buat_pos_rinci.py`, `buat_mutasi.py`, `bukti_mutasi.py`, `KEBIJAKAN-kerangka-asli.md`.

## Revisi 11
Jenis `tb`: angka laporan tetap; `L2.E5.BIAYA_BAHAN_T` dan `L2.E5.BIAYA_BAHAN_Q` kini berakun `HPP`.

- **Kebijakan:** K-17 (batas utang kontraktor dan akun bunga dikapitalisasi, keduanya nol) dan O.2 (pengantar, hubungan kontrol, `HPP`, `KAPITALISASI_BUNGA`, `IDLE`, `BUNGA_BANK`). K-24 tidak disentuh: kalimatnya hanya tentang satuan bahan dan tidak menyebut akun.
- **Rakitan:** `buat_fn.py` dulu membaca `OPS-37/tertutup/bagian_FN.md`. Bahan itu dibekukan ke `sumber_OPS-37_bagian_FN.md` dan perakit kini hanya membaca folder ini. Sebelum disunting: hasil `buat_fn.py` sama byte demi byte dengan `bagian_FN.md`, dan gabungan keempat bagian sama dengan `KEBIJAKAN.md`. Yang disunting: `bagian_BE.md` (K-17) dan `bagian_OP.md` (O.2). Paket lain ada yang membaca potongan paket ini; versi lamanya disimpan sebagai `bagian_BE-sebelum-revisi11.md`, `bagian_OP-sebelum-revisi11.md`, dan `KEBIJAKAN-sebelum-revisi11.md`. `bagian_A.md` dan `bagian_FN.md` tidak berubah.
- **Mutasi:** satu mutasi baru atas `L2.E5.BIAYA_BAHAN_Q` (harga beli menggantikan harga rata-rata; hanya Maret yang berbeda, karena harga air bersih baru naik di Maret). Jumlah 25; yang lama semuanya masih terpasang.
- **Pemeriksaan** (`periksa_rev11.py`): 3.879 sel `hasil.csv` dan 360 sel TB lama sama; akun `HPP` 3 dari 3 bulan lewat dua jalan; hubungan kontrol cocok. `hitung_tangan.py` (kini memuat akun `HPP`): laporan 123 dari 123, rinci 345 dari 345, TB 366 dari 366. `bukti_mutasi.py`: 25 dari 25. Mandor tetap perlu menguji mutasi dengan mesin.
- `POS-RINCI.csv` tidak berubah; semua id masih dihitung mesin.

Keraguan baru:
1. Nama akun `HPP` ("Beban pokok penjualan – per produk") menyesatkan di paket E5: isinya hanya bahan, jauh di bawah beban pokok laporan. Nama seperti "pemakaian bahan" lebih tepat; perlu keputusan pemilik.
2. `IDLE` tetap mencatat ulang biaya yang sudah ada di akun sifat, sehingga TB laba rugi berbeda dari laba sebesar saldonya. Menunggu keputusan akun lawan (REVISI-11b bagian 5).

Cabang tak teruji: batas utang kontraktor dan bunga dikapitalisasi (tidak ada konsesi).
