# CATATAN PENULIS KEBIJAKAN OPS-37 (tertutup; boleh memuat potongan rumus)

Ditulis paling akhir. Kebijakan menggambarkan rumus registry apa adanya; keraguan di bawah TIDAK dibetulkan di KEBIJAKAN.md.

## Dasar dan pemeriksaan sendiri
- Pekerjaan dilanjutkan dari penulis sebelumnya yang terputus: `bagian_BE.md` (bagian B–E) dan `hitung_tangan.py` diperiksa ulang terhadap registry L2-E6, L3-OPS-37, dan masukan, lalu dipakai tanpa perubahan. Bagian A, F–N, O, P, POS-RINCI, MUTASI, dan catatan ini baru.
- Registry L1 identik byte demi byte dengan OPS-32; registry L2-E6 identik dengan OPS-41.
- `hitung_tangan.py` lawan keluaran mesin `/tmp/s7/f/OPS-37` (dibuat mandor; mesin tidak saya jalankan): POS-LAPORAN 123 dari 123 sel (41 pos × 3 bulan); POS-RINCI 40 pos, 630 dari 630 sel; TB 324 sel (108 akun × 3), 0 beda; semua baris antara yang dihitung (3.181 sel) cocok. Delapan akun TB tidak punya baris di hitung tangan karena bernilai nol di mesin: DERIVATIF, DERIVATIF_LR, KAS_DIBATASI_LAIN, KIRIM, PIUTANG_TALANGAN, PPH_FINAL, SELISIH_KURS, UTANG_PPH_FINAL.
- Batas bukti: `hitung_tangan.py` ditulis oleh pihak yang membaca rumus, jadi kecocokannya membuktikan isi hitungan, bukan bahwa kalimat KEBIJAKAN cukup jelas bagi pembaca yang tidak melihat rumus. Itu baru terbukti lewat penyusun kunci.
- `bukti_mutasi.py`: 24 dari 24 mutasi mengubah pos kunci di hitung tangan. Mandor tetap perlu mengujinya dengan mesin.

## K-nn lapis umum yang diubah (†)
K-01, 03, 05, 07, 08, 09, 40–45, 50, 52, 54, 55, 56, 58, 60–66, 71, 80, 81, 82, 84, 85, 86, 90–96, 100–103. Pokok: "biaya operasi tunai engine" (K-66) dipakai di akrual, PPN masukan, dan utang lain-lain; pembelian truk masuk dasar PPN masukan (K-81) dan arus kas investasi (K-103); laba lepas unit engine dan klaim asuransi pulih di pendapatan lain-lain (K-100); saldo PPN, utang PPh, dan pajak tangguhan bertanda.

## Blok shift dan tarif pool
Engine E6 tidak punya blok shift (K-11a). Tarif pool bengkel dan utilitas per unit-hari siap diisi dan teruji.

## Keraguan atas rumus (urut penting)
1. (Selesai di revisi 10.) **Uang jalan diperlakukan sebagai tagihan pemasok sekaligus uang muka tunai.** `IF_OVH_TUNAI` memuat `BEBAN_UJ`, sehingga uang jalan dan tol ikut dasar akrual, utang lain-lain (21 hari), dan PPN masukan, padahal `KASBON_SALDO` mencatatnya sebagai uang yang sudah dibayar ke sopir. Utang modal kerja dan PPN masukan cenderung terlalu besar.
2. (Selesai di revisi 10.) **Penyusutan unit kelolaan tidak turun sesudah pelepasan.** `PENY_UNIT_BUKA` memakai `UNIT_BUKA_ASAL / UNIT_SISA_UMUR`; 2 dari 6 truk engkel dilepas Februari tetapi cicilan tetap 37,5 juta. Beban Februari dan Maret terlalu besar, saldo habis lebih cepat.
3. **Truk baru disusutkan sebelum beroperasi.** `PENY_UNIT_BARU` mulai bulan pembelian, sedangkan `UNIT_TERSEDIA = AWAL(UNIT_AKHIR)` baru memakainya bulan berikut; asuransi (`POOL_ASURANSI`) juga baru mulai bulan berikut.
4. **Upah sopir bisa dibayar dua kali dan dialokasikan tanpa kaitan trip.** Jam awak × tarif jam ditambahkan di atas gaji bulanan (celah 1 CATATAN-PAKET); jumlah sopir per truk tidak mengalikan jam awak; `UPAH_ARMADA` membagi seluruhnya menurut `HC_V`, sehingga premi per trip suatu kelas ditanggung kelas lain.
5. **Muatan balik bisa mengurangi km kosong dan menambah km bermuatan sekaligus.** `ORDER_BALIK_PCT` dan trip kanal `muatan balik` tidak diselaraskan (celah 3 CATATAN-PAKET). Km, solar, ban, dan servis bergantung padanya.

Keraguan lain (lebih kecil):
- Pelepasan truk lama lewat `UNIT_LEPAS` tidak punya akibat keuangan, dan harga beli serta hasil lepas tidak punya baris lapis khusus (celah 2 CATATAN-PAKET).
- `UTIL_ARMADA` menjumlah hari jalan semua kelas; kelas yang kelebihan beban menutupi kelas yang menganggur, sehingga beban kapasitas menganggur bisa terlalu kecil.
- `L3.OPS37.LF` memakai tonase bongkar (sesudah susut) dan tidak dibatasi kapasitas, sedangkan tarif per ton memakai muatan efektif sebelum susut.
- `L3.OPS37.MARGIN_VENDOR_TRIP` tidak memuat surcharge, potongan, dan klaim, padahal pendapatan trip vendor memuatnya. `L3.OPS37.BBM_TRIP` tanpa selisih pemakaian, jadi tidak sama dengan beban BBM per trip.
- `L3.OPS37.PIUTANG_POD` berlabel "belum tertagih" tetapi isinya seluruh piutang usaha.
- `L3.OPS37.MT_KM` mencampur servis per km tanpa indeks inflasi dengan ban dan penyusutan nominal bulan itu, dan tidak memuat penyusutan unit kelolaan.
- Klaim asuransi yang pulih disajikan di pendapatan lain-lain, sedangkan biaya daruratnya di beban pokok; margin kotor tidak mencerminkan pemulihan.
- PPN keluaran 11% penuh dan satu porsi PPN masukan 0,9 untuk semua pembelian (termasuk uang jalan dan sewa vendor) adalah asumsi masukan. Perlakuan PPN jasa angkutan perlu diputuskan pemilik; tidak saya periksa ke peraturan.

## Catatan atas masukan (tidak diubah)
- Akumulasi penyusutan pembuka keempat armada lama lebih kecil daripada penyusutan bulanan × bulan sejak `L1.11.TGL` (misalnya truk engkel 3,15 miliar lawan 87,5 juta × 48 = 4,2 miliar). Tidak mengubah hitungan tiga bulan ini; K-60 meminta penyusun kunci memakainya apa adanya.
- CATATAN-PAKET menyebut galat di `CEK_BBM_KM` dan `KECEPATAN`. Registry sekarang sudah menjaga kedua pembagi itu, dan `galat.csv` terbaru hanya memuat satu peringatan BERIKUT.

## Mutasi yang hanya tertangkap sebagian kunci
- "upah awak dibagi menurut unit tersedia": hanya kunci rinci (`UPAH_ARMADA`, `HPP`, per kelas); jumlahnya tetap.
- "utilisasi memakai seluruh trip termasuk trip vendor": akun TB `IDLE` dan kunci rinci; beban pokok laporan tetap karena hanya memindahkan angka antara overhead kelas dan beban menganggur.
- 22 mutasi lain mengubah pos laporan.

## Cabang tak teruji (masukan ini)
- Muatan efektif: tonase selalu di bawah kapasitas, jadi batas kapasitas tidak pernah mengikat. Tarif kontrak diisi nol tidak terjadi.
- Jumlah dibeli minimal nol; umur ban dan interval servis kosong; kelompok input `LAIN`; harga USD; porsi km kosong mendekati 1.
- Batas unit kelolaan dilepas (2 diisi, 6 tersedia), kedua batas "paling banyak" penyusutan unit, dan rugi pelepasan. Pelepasan unit yang hanya diisi di salah satu tempat.
- Perawatan besar (docking), porsi penjualan internal, luas area.
- Trip melebihi kapasitas, utilisasi di atas 1, pool tanpa basis. Faktor serap terpotong 1 dan di bawah 1 keduanya **teruji**.
- Revolver: pelunasan sebagian (Januari), pelunasan penuh (Februari), dan penarikan (Maret) **teruji**; batas plafon tidak.
- Saldo PPN, utang PPh, dan pajak tangguhan negatif; lantai nol PPh; beban pajak kini negatif; setoran modal; PPh final; talangan; derivatif; kas dibatasi; selisih kurs.
- Pengiriman lapis umum; aset yang umurnya habis dalam horizon; batas BPJS Kesehatan (batas JP teruji untuk UMUM); jumlah orang khusus.
- Semua input skenario L1.17 kosong. Empat baris AKTUAL lapis khusus dan tiga CEK-nya hanya bermakna di bulan aktual.

## Celah registry baru
Belum tercantum di CATATAN-PAKET: keraguan 1 (uang jalan di akrual, utang, dan PPN masukan), 2 (cicilan penyusutan tidak turun sesudah pelepasan), 3 (penyusutan mendahului operasi), label `PIUTANG_POD`, serta perbedaan dasar `BBM_TRIP` dan `MARGIN_VENDOR_TRIP`. Yang menyangkut engine E6 (1 sampai 3) berlaku juga untuk paket E6 lain.

## Berkas
`bagian_A.md`, `bagian_BE.md`, `bagian_FN.md`, `bagian_OP.md` (digabung berurutan menjadi `../KEBIJAKAN.md`), `hitung_tangan.py`, `periksa_penulis.py`, `buat_pos_rinci.py`, `buat_mutasi.py`, `bukti_mutasi.py`, `KEBIJAKAN-kerangka-asli.md`.

## Revisi 10
Dasar: `kerja/REVISI-10b.md` butir R-a16 dan R-a17; tahap 1 tidak mengenai paket ini. Masukan tidak berubah.

**K-nn yang berubah:** K-24, K-28a, K-28b, K-66, K-81, K-92. Bagian O: definisi `BEBAN_UJ` dan `PENY_UNIT`, daftar memo engine. Bagian P(b): porsi unit dilepas. POS-RINCI tetap 40 pos, tidak ada yang diganti. Potongan yang diubah: `bagian_BE.md`, `bagian_FN.md`, `bagian_OP.md`; gabungannya sama byte demi byte dengan `../KEBIJAKAN.md`.

**Pemeriksaan** (`hitung_tangan.py` diperbarui, lawan `/tmp/s7/f/OPS-37` sesudah revisi; mesin tidak saya jalankan):
- POS-LAPORAN 123 dari 123 sel; POS-RINCI 630 dari 630 sel; TB 324 dari 324 sel; semua baris yang dihitung 3.229 dari 3.229 sel, termasuk `PORSI_LEPAS`, `BRUTO_LEPAS`, `BRUTO_BARU`, dan `CAPEX_SUSUT`. Sebelum skrip diperbarui, TB beda 26 sel.
- Batas bukti sama seperti di atas: skrip ditulis oleh pihak yang membaca rumus.

**Mutasi:** 24 mutasi lama masih terpasang. Tiga ditambahkan: cicilan saldo pembuka tidak turun sesudah unit dilepas (`UNIT_BUKA_ASAL`), porsi lepas dibagi seluruh armada (`PORSI_LEPAS`), dan uang jalan ikut akrual, utang lain, dan PPN masukan (`IF_OVH_TUNAI`). Di hitung tangan 27 dari 27 mengubah pos kunci; uji dengan mesin tetap tugas mandor. Mutasi atas `IF_OVH_TUNAI` tidak mengenai pos rinci, hanya laporan dan TB.

**Cabang tak teruji, tambahan:** pengurang cicilan pembelian (`BRUTO_LEPAS`, `CAPEX_SUSUT`) selalu nol karena hanya truk engkel, yang seluruhnya unit pembuka, yang dilepas; batas bawah nol di `PENY_UNIT_BARU` dan batas sisa saldo pembuka juga tidak mengikat. Cabang ini teruji sebagian di OPS-38.

**Keraguan baru atas rumus:**
1. **Pengurang penyusutan memakai jendela umur yang salah letak.** `CAPEX_SUSUT` negatif disusutkan penuh `UMUR_UNIT` sejak bulan lepas, sedangkan pembelian asalnya habis lebih dulu. Sesudah pembelian asal habis, pengurang itu masih berjalan dan memotong penyusutan pembelian lain di kelas yang sama. Batas bawah nol hanya mencegah angka negatif. Baru terasa bila horizon melewati umur unit.
2. **Unit yang dilepas masih bekerja sebulan penuh tanpa penyusutan.** `UNIT_TERSEDIA` memakai armada akhir bulan lalu, jadi truk yang dilepas Februari menghasilkan pendapatan Februari, tetapi penyusutannya berhenti di Februari. Ini konsisten dengan register aset lapis umum (K-63), tetapi tidak dengan jumlah unit di K-10.
3. **Dasar saldo pembuka utang lain dan akrual tidak terbaca dari masukan.** Kebijakan menyebutnya "cara lama" sesuai arahan. Angkanya sendiri (utang lain 650 juta, akrual 180 juta) lebih dekat ke Januari cara baru (696,1 dan 146,4 juta) daripada cara lama (1.404,9 dan 300,0 juta). Jadi besar "penyesuaian sekali" di kas Januari tidak bisa disimpulkan dari saldo pembuka saja.
4. **Tol, bongkar, dan biaya jalan ber-faktur ikut dianggap tanpa PPN masukan.** Semua isi `UJ_LAYANAN` dikeluarkan dari dasar PPN. Bila sebagian bon jalan memuat PPN yang dapat dikreditkan, angkanya kurang; perlakuan pajaknya tidak saya periksa ke peraturan.

## Revisi 11
Dasar: `kerja/REVISI-11.md` butir R-a15; tahap b tidak mengenai paket ini. Masukan tidak berubah.

**Rakitan.** Gabungan `bagian_A`, `bagian_BE`, `bagian_FN`, `bagian_OP` terbukti sama byte demi byte dengan KEBIJAKAN sebelum disunting; tidak membaca paket lain, jadi tidak ada yang perlu dibekukan. Salinan lama: `KEBIJAKAN-sebelum-revisi11.md`. `bagian_FN.md` tidak diubah (dibaca `OPS-43/tertutup/buat_fn.py`).

**Yang berubah:** K-27; O.1 `PIUTANG_KLAIM`; O.2 kalimat kontrol TB; O.3 cek hari klaim. K-95 diperiksa, kalimatnya tetap benar. POS-RINCI tetap 40 pos.

**Pemeriksaan** (lawan `/tmp/s7/f/OPS-37` sesudah revisi; mesin tidak saya jalankan):
- `hitung_tangan.py` diperbarui: POS-LAPORAN 123 dari 123; POS-RINCI 630 dari 630; TB 324 dari 324; semua baris 3.232 dari 3.232 sel, termasuk `CEK_HARI_KLAIM`. Sebelum diperbarui 45 sel beda.
- `periksa_rev11.py`: 51 sel `hasil.csv` dan 14 sel `tb_akhir.csv` berubah, semuanya di pos yang diharapkan; jumlah akun laba rugi tanpa `IDLE` + laba kumulatif nol di ketiga bulan.
- Batas bukti sama: skrip ditulis oleh pihak yang membaca rumus.

**Mutasi:** baris 15 (piutang klaim dari biaya darurat bruto) kini memakai potongan panjang yang muncul sekali dan mengganti kedua suku. Ditambah tiga: tanpa sisa klaim bulan lalu, porsi klaim bulan itu tidak dibatasi satu, dan kelebihan hari dibagi hari kalender bulan itu. Jumlah 30; di hitung tangan 30 dari 30 mengubah pos kunci. `periksa_penulis.py` kini menuntut potongan muncul tepat sekali. Uji dengan mesin tetap tugas mandor.

**Cabang tak teruji:** hari klaim di bawah satu bulan, batas 1 atas porsi bulan lalu, dan cek hari klaim negatif. Dua yang terakhir teruji di OPS-38.

**Keraguan baru:** saldo pembuka (25 juta) dianggap cair seluruhnya di Januari, padahal dengan 45 hari sebagian klaim Desember baru cair di Februari. Kas Januari bisa terlalu tinggi, paling banyak 25 juta. Klaim Desember tidak ada di masukan, jadi besarnya tidak bisa dihitung.
