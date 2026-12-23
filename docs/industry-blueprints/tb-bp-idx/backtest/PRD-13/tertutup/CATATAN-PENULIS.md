# CATATAN PENULIS KEBIJAKAN PRD-13 (tertutup; boleh memuat potongan rumus)

Ditulis paling akhir. Kebijakan menggambarkan rumus registry apa adanya; keraguan di bawah TIDAK dibetulkan di KEBIJAKAN.md.

## Pemeriksaan sendiri
- `hitung_tangan.py` (dari kalimat KEBIJAKAN + `masukan/`, Fraction) lawan mesin `/tmp/s7/f/PRD-13` (dibuat mandor, registry dan masukan terkini; mesin tidak saya jalankan):
  - POS-LAPORAN: 123 dari 123 sel (41 pos × 3 bulan) cocok;
  - POS-RINCI: 40 pos, 576 dari 576 sel cocok;
  - TB: 112 akun × 3 bulan = 336 sel, 0 beda;
  - semua baris antara yang dihitung (2.025 sel) cocok. Tidak ada selisih yang perlu dijelaskan.
- `periksa_penulis.py`: semua id di baris Input ada di DAFTAR-INPUT, semua input engine dan L3 disebut, tidak ada sisa `[SESUAIKAN]`, tidak ada fungsi rumus registry di dokumen, POS-RINCI cocok registry (dimensi, satuan, label), MUTASI terpasang dan terbaca parser.
- `bukti_mutasi.py` (sebelum revisi 10): 22 dari 22 mutasi mengubah angka di hitung tangan (bendera yang meniru mutasi). Mandor tetap perlu menjalankan `uji_mutasi_kunci.py PRD-13` dengan mesin.

## K-nn lapis umum yang diubah (†)
K-01, K-07, K-08, K-09, K-40, K-41, K-43, K-44, K-45, K-50, K-52, K-64, K-65, K-66, K-80, K-81, K-82, K-84, K-85, K-86, K-90, K-91, K-94, K-95, K-96, K-102. Isi pokok: satuan kg; skenario bahan hanya ke harga beli K-26b; pembelian barang dagang untuk PPN masukan dan utang usaha = `BELI_RP + PROSES_KAP` (`L2.E1.IF_BELI`); saldo PPN dan utang PPh **bertanda** di liabilitas modal kerja (`L1.15.MK_LIAB` memuat `L1.13.UTANG_PPH + L1.13.SALDO_PPN` tanpa MAKS), pajak tangguhan bertanda di jumlah aset; kerangka penyiap memakai kalimat lama "kurang bayar liabilitas, lebih bayar aset" yang tidak sesuai L1. Sebelum revisi 10 saldo PPN Februari negatif; sesudah revisi 10 positif di ketiga bulan (lihat bagian Revisi 10).

## Keraguan atas rumus (urut penting)
1. **SUDAH DIPERBAIKI di revisi 10; uraian ini keadaan lama.** **Kadar air dihitung dua kali** (celah 2 CATATAN-PAKET). `HARGA_BELI_KERING` = harga harian `/ L3.PRD13.FAKTOR_KERING[p]` (harga per kg setara kering) tetapi dikalikan `L2.E1.BELI_UNIT` (kg basah sebelum proses), sementara `SUSUT_PROSES_PCT` juga mengurangi kg layak karena susut pengeringan. Untuk porsi harian, beban air ditanggung dua kali (harga dinaikkan dan kg diturunkan). Kebijakan K-26b menulisnya apa adanya ("harga ini dipakai untuk setiap kg dibeli").
2. **Bagian klaim SUDAH DIPERBAIKI di revisi 11 (lihat bagian Revisi 11); bagian biaya proses atas kg yang ditolak masih berlaku.** **Biaya proses dan klaim atas kg yang tidak diproses.** `L2.E1.PROSES_KAP = L2.E1.BELI_UNIT[p] * L2.E1.BIAYA_PROSES_UNIT[p]` membebankan energi dan perlakuan pada kg yang ditolak saat terima dan kg yang hilang di pengeringan; `L2.E1.KLAIM_TERIMA_RP` = kg diklaim × `L2.E1.HARGA_BELI[p]` yang **memuat** `BIAYA_PROSES_UNIT`, jadi klaim ke pemasok ikut menagih biaya proses perusahaan sendiri (dan mengurangi persediaan sebesar itu). Wajarnya klaim dinilai `HARGA_BELI − BIAYA_PROSES_UNIT` dan proses dihitung dari kg setelah terima.
3. **Porsi kontrak memakai kg dibeli dan mengambang mengikuti volume.** `PORSI_KONTRAK = MIN(1, KG_CALON_BENIH / BELI_UNIT)`: kg calon benih dari kontrak dibandingkan dengan kg dibeli bulan itu, sehingga kenaikan permintaan menurunkan porsi kontrak dan menggeser harga ke harga harian; kg calon benih yang melebihi kebutuhan bulan itu hilang (padi Maret terpotong 1). Selain itu `L2.E1.PORSI_PRINSIPAL` (isian: kemasan eceran 100% penangkar, komoditas 30%) tidak sejalan dengan porsi kontrak (keduanya 0); di paket ini tidak mengubah angka karena hanya membagi klaim terhitung, tetapi `KLAIM_TERHITUNG[r]` per prinsipal tidak bermakna.
4. **Benih sumber diperlakukan sebagai uang tunai.** `UANG_MUKA_PENANGKAR = UANG_MUKA_KONTRAK[r] + BENIH_SUMBER_KG[r] * HARGA_BENIH_SUMBER[r]` mengisi saldo `L2.E1.UM_PRINSIPAL`; kenaikannya keluar di arus kas operasi seolah dibayar tunai, padahal benih sumber diserahkan dari stok (persediaan tidak berkurang). Juga `UANG_MUKA_KONTRAK` diisi per bulan dan dibaca sebagai **saldo**, bukan arus; labelnya ambigu.
5. **Pajak lebih bayar tidak dipindah ke aset.** Saldo PPN negatif dan utang PPh negatif (keduanya tidak terjadi di masukan ini sesudah revisi 10) tetap di liabilitas modal kerja sebagai angka negatif. Konsisten dengan K-82/K-84 baru, tetapi neraca tidak menyajikan "pajak dibayar di muka".

Keraguan lain (lebih kecil):
- `L3.PRD13.BIAYA_LANDED_CABANG` berlabel "di cabang" tetapi `= L2.E1.HARGA_BELI[p]` tanpa dimensi kanal (memo).
- `L3.PRD13.NILAI_MASUK = TERIMA_LAYAK * HARGA_BELI` memakai harga per kg dibeli (termasuk biaya proses) dikali kg layak; tidak sama dengan nilai yang masuk persediaan (memo).
- `L2.E1.IDLE` menambah `(POOL_VAR + TETAP_DISERAP)` pool tanpa basis ke beban menganggur; tidak terjadi di sini.
- Kebutuhan beli dihitung sebelum harga; `PORSI_KONTRAK` bergantung pada `BELI_UNIT` sehingga harga perolehan berubah bila parameter susut berubah walau harga kontrak dan harian tetap (mutasi faktor terima mengubah harga beli juga).

## Mutasi yang hanya tertangkap kunci TB atau kunci rinci
- `bagian bertarif listrik dibagi ke produk menurut jam orang` (`L2.E1.OVH_GERAK`): pos laporan tidak berubah (seluruh biaya layan dibebankan bulan itu); tertangkap hanya di POS-RINCI (`OVH_GERAK`, `OVH_PRODUK`, `BIAYA_LAYAN`).
- `faktor serap tanpa batas atas satu` (`L2.E1.FAKTOR_SERAP`): Januari dan Februari faktor > 1, beban menganggur negatif tetapi alokasi naik sebesar yang sama; beban pokok laporan tidak berubah. Tertangkap di akun TB `IDLE` dan POS-RINCI (`FAKTOR_SERAP`, `IDLE`, `OVH_PRODUK`, `BIAYA_LAYAN`). Kunci perlu memuat baris `AKUN:IDLE` atau kunci rinci.
- `uang muka penangkar lupa nilai benih sumber`: hanya pos neraca dan arus kas (12 sel laporan), tidak ada pos laba rugi.

## Cabang tak teruji (masukan ini)
- Engine E1 tidak punya blok shift tambahan; tidak ada cabang shift.
- Ruang simpan: `RUANG_UNIT` dan `KAP_RUANG` kosong → `UTIL_RUANG` nol; cabang "utilisasi ruang lebih tinggi daripada utilisasi aktivitas" di faktor serap tidak teruji.
- Promo dan rafaksi, garansi, beban penjualan khusus, jasa pendukung, kanal internal, valas dan bea masuk, ongkos kirim masuk engine: kosong.
- Rabat pembelian, kompensasi penurunan harga, insentif, klaim barang rusak, persen ditolak, hari tagih klaim (piutang prinsipal), pembiayaan persediaan dan bunganya: kosong (klaim terhitung tidak nol tetapi tidak berujung ke angka laporan).
- Kebutuhan beli tidak pernah nol (batas bawah nol tidak teruji); utilisasi tidak pernah di atas 1; porsi stok berisiko tidak pernah terpotong 1.
- Saldo PPN lebih bayar (negatif): tidak teruji lagi sesudah revisi 10.
- Jaga pembagi: faktor setara kering nol (kini hanya tampilan), kadar air akhir 100%, unit dibeli nol, jumlah jam alat nol, pool tanpa basis (cabang tambahan di `IDLE`): tidak terjadi.
- Porsi kontrak terpotong 1 **teruji** (padi Maret); porsi kontrak nol karena luas kosong **teruji** (komoditas, kemasan); porsi gagal uji nol karena minimum kosong **teruji** (komoditas).
- Revolver hanya pelunasan (Januari); penarikan dan batas plafon tidak teruji. Pencairan pinjaman, setoran modal, rugi fiskal awal, PPh 29, PPh tahun berjalan negatif (lantai nol), utang PPh negatif, pajak tangguhan negatif: tidak teruji.
- Pembayaran bonus (bulan 12) di luar horizon; batas BPJS Kesehatan tidak mengikat (dasar upah tertinggi 10,5 juta < 12 juta), batas JP mengikat untuk kelompok UMUM.
- Sisa masa saldo awal biaya dibayar di muka kosong (cabang "sisa masa diisi" tidak teruji). Derivatif, kas dibatasi, selisih kurs, alokasi biaya bersama, HC khusus: kosong.
- Semua input skenario L1.17 kosong.

## Berkas
- `hitung_tangan.py`, `periksa_penulis.py`, `buat_pos_rinci.py`, `buat_mutasi.py` (menulis `MUTASI.csv`), `bukti_mutasi.py`, `KEBIJAKAN-kerangka-asli.md` (salinan kerangka penyiap sebelum ditulis ulang).

## Revisi 10
Sumber: butir R-a01 `kerja/REVISI-10b.md`. Tahap 1 tidak mengenai paket ini; masukan tidak berubah.

**Yang diubah**
- K-26b: harga beli = harga per kg basah (`L3.PRD13.HARGA_BELI_BASAH`, mengisi `L2.E1.HARGA_LOKAL`); kadar air terima dan standar hanya cek dan tampilan. K-82: kalimat "saldo Februari negatif" dicabut karena tidak benar lagi. Bagian O.1, O.3, P(b), dan kalimat pengantar paket disesuaikan.
- `POS-RINCI.csv`: `HARGA_BELI_KERING` diganti `HARGA_BELI_BASAH`; tetap 40 pos.
- `MUTASI.csv` kini 23 baris. Mutasi atas `HARGA_BELI_KERING` diganti dua mutasi atas `HARGA_BELI_BASAH`: harga harian dibagi faktor setara kering (mengembalikan kesalahan lama), dan harga harian dibayar penuh di atas porsi kontrak. Salinan `MUTASI.csv` di folder paket (di luar `tertutup/`) tidak disentuh dan masih versi lama.

**Pemeriksaan** (`hitung_tangan.py` lawan `/tmp/s7/f/PRD-13` sesudah revisi; mesin tidak saya jalankan)
- POS-LAPORAN 123 dari 123 sel; POS-RINCI 40 pos, 576 dari 576 sel; TB 336 sel, 0 beda; semua baris yang dihitung 2.049 sel, 0 beda, termasuk harga setara kering dan cek kadar air jual (nol di 12 sel).
- Batas cocok diperketat dari 0,5 menjadi 1e-9 (relatif, dan mutlak untuk angka kecil). Batas lama terlalu longgar untuk pos berupa rasio seperti porsi kontrak dan faktor terima.
- `bukti_mutasi.py`: 23 dari 23 mengubah pos kunci (lewat bendera hitung tangan). `periksa_penulis.py`: semua potongan `lama` ada di rumus terkini. Uji dengan mesin tetap pada mandor.

**Keraguan untuk pemilik (tidak diubah)**
1. **Harga harian per kg apa?** Peta paket (`PETA-PRD-13.csv`, PR-E2.3) menyebut "kg setara kering, harga harian", sedangkan label isian "Harga harian per kg netto" dan engine kini memperlakukannya sebagai harga per kg basah. Bila harga itu memang per kg setara kering, nilai beli seharusnya kg basah × faktor setara kering × harga, jadi lebih rendah lagi daripada sekarang untuk porsi harian ketiga produk yang faktornya di bawah 1 (padi, kedelai, komoditas); kemasan eceran tidak berubah.
2. **Harga kontrak** juga dipakai per kg basah. Labelnya "per kg calon benih", tanpa menyebut kadar air acuan.
3. **Cek kadar air jual** membandingkan pengeringan dengan kadar air **terima**, sedangkan susut kering memakai kadar air **awal pengeringan**. Di masukan ini keduanya sama per produk. Bila diisi berbeda, cek bisa negatif atau nol karena beda isian, bukan karena kurang kering.
4. Pohon driver di peta (`ue:buy`) masih menunjuk `HARGA_BELI_KERING`, yang kini tidak sampai ke laporan. Pembaca yang mengubah driver itu tidak akan melihat perubahan laba.
5. **Saldo pembuka persediaan masih setingkat biaya lama.** Komoditas dibuka 6.400 per kg, sedangkan biaya rata-ratanya sesudah revisi 5.894 / 5.963 / 5.714 (sebelum revisi Januari 6.451). Sebagian penurunan beban pokok karena itu baru terasa sesudah stok pembuka habis terjual. Masukan tidak diubah.

## Revisi 11
Sumber: butir R-a02 `kerja/REVISI-11.md`. Tahap b (akun TB) tidak mengubah akun paket ini. Masukan tidak berubah. KEBIJAKAN tidak dirakit dari potongan dan tidak membaca paket lain; versi lama disimpan di `KEBIJAKAN-sebelum-revisi11.md`. Angka hasil di bagian lain catatan ini adalah keadaan sebelum revisi 11.

**Yang diubah**
- K-27: klaim saat terima = unit diklaim x (`HARGA_BELI` - `BIAYA_PROSES_UNIT`). O.1 `KLAIM_TERIMA_RP` mengikuti.
- O.2: paragraf pengantar dibetulkan dan hubungan kontrol TB dinyatakan (akun reklasifikasi: `IDLE`).
- `POS-RINCI.csv` tidak berubah; tidak ada id mati.
- `MUTASI.csv` tetap 23 mutasi. Baris 11 "klaim saat terima dinilai tanpa biaya proses" dicabut karena maknanya basi, diganti "klaim saat terima ikut menagih biaya proses sendiri" (mengembalikan rumus lama). `MUTASI.csv` di akar paket tidak disentuh.

**Pemeriksaan** (`hitung_tangan.py` lawan `/tmp/s7/f/PRD-13` sesudah revisi; mesin tidak saya jalankan)
- POS-LAPORAN 123 dari 123 sel; POS-RINCI 40 pos, 576 dari 576 sel; TB 336 sel, 0 beda; semua baris yang dihitung 2.049 sel, 0 beda. Batas 1e-9. Sebelum kalimat dan skrip diubah: 138 sel beda, POS-LAPORAN 66 dari 123.
- Kontrol TB di ketiga bulan, dari hitung tangan dan dari mesin: jumlah akun neraca nol; jumlah akun laba rugi + laba bersih kumulatif = saldo `IDLE` (0 / 0 / 14,378 juta).
- `bukti_mutasi.py`: 23 dari 23 mengubah pos kunci lewat bendera hitung tangan; mutasi klaim baru mengubah 57 sel laporan. Tiap potongan `lama` ada tepat satu kali di rumus sekarang. Uji dengan mesin tetap pada mandor.

**Keraguan sesudah revisi (tidak diubah)**
1. Biaya proses masih dikapitalisasi atas seluruh kg dibeli, termasuk kg yang ditolak saat terima dan diklaim. Karena klaim kini tidak lagi menutupnya, biaya itu seluruhnya ditanggung kg layak lewat biaya rata-rata. Bila kg rusak ditolak sebelum masuk pengering, dasar yang wajar adalah kg sesudah selisih terima.
2. Klaim ikut menagih kemasan dan ongkos pindah antar-gudang (`BIAYA_MASUK_UNIT`), padahal keduanya juga biaya perusahaan sendiri, bukan harga pemasok. Alasan yang dipakai untuk mengeluarkan biaya proses berlaku juga untuk keduanya, terutama kemasan yang belum terpakai saat barang ditolak.

**Cabang tak teruji tambahan:** tidak ada; biaya proses bernilai di produk yang diklaim, jadi rumus baru teruji.
