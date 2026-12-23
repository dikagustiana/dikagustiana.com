# CATATAN PENULIS KEBIJAKAN OPS-32 (tertutup; boleh memuat potongan rumus)

Ditulis paling akhir. Kebijakan menggambarkan rumus registry apa adanya; keraguan di bawah TIDAK dibetulkan di KEBIJAKAN.md.

## Dasar dan pemeriksaan sendiri
- Registry L1, L2-E1, dan L2-IF paket ini identik byte demi byte dengan OPS-27, OPS-30, dan OPS-31. Lapis umum (bagian A, F–N) dan kerangka engine dibangun dari `OPS-30/KEBIJAKAN.md` dan `OPS-30/tertutup/hitung_tangan.py`; setiap K-nn diperiksa ulang terhadap `masukan/` OPS-32 (angka, kanal, kelompok, isian kosong). Bagian B, D (K-27, K-28a), K-14a, K-14b, K-18, O, dan P ditulis ulang untuk lapis khusus OPS-32.
- `hitung_tangan.py` (Fraction, dari kalimat KEBIJAKAN + `masukan/`) lawan keluaran mesin `/tmp/s7/f/OPS-32` (dibuat mandor; mesin tidak saya jalankan):
  - POS-LAPORAN: 123 dari 123 sel (41 pos × 3 bulan) cocok;
  - POS-RINCI: 40 pos, 606 dari 606 sel cocok;
  - TB: 112 akun × 3 bulan = 336 sel, 0 beda;
  - semua baris antara yang dihitung tangan (2.549 sel) cocok. Tidak ada selisih yang perlu dijelaskan.
- `periksa_penulis.py`: semua id di baris Input ada di DAFTAR-INPUT, semua 130 input engine dan L3 disebut di baris Input, tidak ada sisa `[SESUAIKAN]`, tidak ada fungsi rumus registry (satu temuan `JUMLAH_` adalah id input `L3.OPS32.JUMLAH_TOKO`), 91 K-nn tanpa rujukan yatim, POS-RINCI cocok registry (dimensi, satuan, label), MUTASI terpasang dan terbaca parser.
- `bukti_mutasi.py`: 24 dari 24 mutasi mengubah angka POS-LAPORAN di hitung tangan (12–80 sel laporan per mutasi). Mandor tetap perlu menjalankan `uji_mutasi_kunci.py OPS-32` dengan mesin.
- `buat_pos_rinci.py` menulis POS-RINCI.csv (dimensi, satuan, label dari registry; tiap id dipastikan ada di `hasil.csv`). `buat_mutasi.py` menulis MUTASI.csv.

## K-nn lapis umum yang diubah (†)
K-01, K-05, K-07, K-08, K-09, K-40, K-41, K-42, K-43, K-44, K-45, K-50, K-52, K-61, K-62, K-64, K-65, K-66, K-71, K-80, K-81, K-82, K-84, K-85, K-86, K-90, K-91, K-93, K-94, K-95, K-96, K-100, K-102. Isi pokok terhadap OPS-30: satuan unit dan unit jasa; suku cadang jasa diindeks inflasi (K-07); kelompok JUAL = 66 + teknisi pecahan (K-50); `terima` BORONG 2.500 dan `muat dan kirim` BULANAN (K-52); promosi 90 juta, sewa kantor 20 juta, sewa toko 25 juta; kas minimum 1,5 M (revolver 100 juta dilunasi Januari); PPN keluaran memuat pendapatan jasa penuh, porsi kena PPN 1, porsi PPN masukan 0,95, dan dasar non-bahan memuat MDR, subsidi, dan garansi tetapi tidak suku cadang jasa (K-80, K-81); cadangan kerugian piutang hidup untuk kanal pembiayaan, beban negatif di Maret (K-90); DSO 2/14/5, DPO 30, PPh 25 60 juta, dividen 400 juta. Saldo PPN, utang PPh, dan pajak tangguhan **bertanda** (kerangka penyiap memakai kalimat lama).

## Blok shift dan tarif pool
- Engine E1 tidak punya blok shift tambahan (K-22a).
- Tarif pool mengikuti jam alat diisi (listrik 9.000, air 1.500, pemeliharaan alat 4.000 per jam alat) dan teruji (mutasi tarif listrik tanpa inflasi tertangkap di laporan).

## Keraguan atas rumus (urut penting)
1. **SUDAH DIPERBAIKI di revisi 11 (lihat bagian Revisi 11); uraian ini keadaan lama.** **Penyisihan model lama hanya mengurangkan price protection bulan yang sama** (celah 2 CATATAN-PAKET). `L3.OPS32.NRV_MODEL_LAMA = MAKS(0, PENURUNAN_HARGA_UNIT − PP_DITERIMA_UNIT) / HARGA_BELI`. PP adalah arus sekali (`PP_RP = AWAL(STOK_UNIT) × PP_UNIT`), penurunan harga adalah keadaan. Ponsel: persen NRV 2,08% (Feb) lalu 8,32% (Mar), padahal kompensasi Februari sudah menurunkan biaya rata-rata. Masuk laporan lewat beban penurunan nilai. Selain itu `HARGA_BELI` adalah harga perolehan unit **baru** bulan itu, bukan biaya rata-rata stok yang dinilai; untuk ponsel yang harga belinya turun di Februari, pembagi dan dasar berbeda.
2. **Pendapatan garansi tambahan diakui seluruhnya saat jual** (baru, tidak di CATATAN-PAKET). `PDPT_JASA = VOL_JASA × TARIF_JASA` untuk ketiga lini, termasuk `garansi tambahan` (garansi diperpanjang yang menurut PSAK 72 adalah kewajiban pelaksanaan sepanjang masa garansi dan semestinya ditangguhkan). Tidak ada pendapatan diterima di muka; seluruhnya masuk pendapatan dan dasar PPN keluaran bulan itu. Ditulis apa adanya (K-14a).
3. **Biaya teknisi per lini jasa membagi seluruh SDM JUAL** (celah 1). `BIAYA_TEKNISI_JASA` memakai `L1.9.BIAYA_SDM[k=JUAL]` yang memuat 66 pramuniaga (teknisi hanya 4,3–4,9 dari sekitar 70,7 orang), sehingga `MARGIN_PAKET` servis dan pemasangan negatif dan `MARGIN_TRANSAKSI` tertekan. Memo; ditulis apa adanya di O.3. Tidak dimasukkan POS-RINCI.
4. **Suku cadang jasa tanpa PPN masukan dan tanpa utang** (baru). `HPP_JASA` masuk `IF_HPP`, tetapi tidak di `L1.13.DASAR_BELI_LAIN` (yang memuat `IF_BEBAN_JUAL_ENGINE`, termasuk garansi dan subsidi) maupun `IF_BELI`. Akibatnya pembelian suku cadang dianggap tunai tanpa PPN masukan, berbeda dengan beban garansi (biaya kirim servis) yang dapat dikreditkan dan masuk utang lain-lain. PPN masukan sedikit terlalu kecil, utang lain-lain terlalu kecil.
5. **Penyisihan dikenakan pada porsi umur lama saja, eksposur pada seluruh stok** (celah 3). `PENYISIHAN_SALDO = SALDO_DAGANG × USANG_PCT × NRV_POTONG_PCT` dengan `USANG_PCT = PORSI_UMUR_LAMA`; `EKSPOSUR_MODEL_LAMA` memakai seluruh `STOK_UNIT`. Dua konsep (umur stok dan penurunan harga model) tercampur: penurunan harga berlaku untuk seluruh stok model lama, bukan hanya porsi berumur.

Keraguan lain (lebih kecil):
- `UNIT_SERVIS_GARANSI` adalah unit per bulan, bukan per unit terjual (celah 5); `GARANSI_DARI_SERVIS` membagi dengan pendapatan neto produk hanya untuk dikalikan kembali di `BEBAN_GARANSI`, dan pembagi itu tidak dijaga (produk tanpa penjualan akan galat). Mutasi "garansi dari pendapatan kotor" tetap tertangkap karena pembilang dan pembagi tidak lagi sama.
- `HC_TEKNISI` pecahan masuk `HC_KHUSUS[k=JUAL]` dan digaji dengan gaji pokok pramuniaga, ikut THR, bonus, dan BPJS penuh (celah 6).
- `SUBSIDI_CICILAN` bertanda MEMO/"Analisis" tetapi mengisi `BEBAN_JUAL_LAIN`, beban nyata yang ikut dasar PPN masukan dan utang lain-lain (celah 7). Subsidi ke perusahaan pembiayaan biasanya dipotong dari pencairan, bukan difakturkan.
- `PENDAPATAN_PRINSIPAL_RP` berlabel "insentif dan price protection" tetapi rumusnya `RABAT_BELI_RP + INSENTIF_RP + KLAIM_BARANG` tanpa `PP_RP` (baru). Memo; O.3 menyebutkan apa adanya.
- `TAGIHAN_LEASING` dihitung untuk semua kanal sebagai arus tanpa PPN, tanpa `masuk_ke` (celah 4); `UANG_MUKA_PCT` tidak mengubah angka laporan. Piutang pembiayaan di neraca berasal dari DSO 14 hari.
- MDR dihitung dari pendapatan neto **tanpa** PPN, sedangkan MDR riil dipotong dari nilai transaksi termasuk PPN.
- Rabat target sebagai pengali (`CAPAI_TARGET × TARIF_RABAT_TARGET`): pencapaian 0,9 tetap memberi rabat 0,9%; pencapaian 1,05 memberi 2,1%.
- Insentif distributor dari unit terjual sebelum retur; klaim ditolak juga atas rabat, insentif, dan price protection tanpa koreksi biaya persediaan.

## Mutasi yang hanya tertangkap kunci TB atau kunci rinci
- Tidak ada. Semua 24 mutasi mengubah pos laporan di hitung tangan. Mutasi yang **sengaja tidak dipakai** karena tidak mengubah angka laporan pada masukan ini: hitungan kapasitas muat di `TRIP` tanpa porsi armada (cabang kedua tidak pernah menang); utilisasi ruang tanpa stok (tidak menentukan faktor serap); faktor serap tanpa batas satu (di Januari dan Februari hanya memindahkan angka antara `IDLE` negatif dan alokasi produk; beban pokok laporan tetap); `TAGIHAN_LEASING`, `BIAYA_TEKNISI_JASA`, `MARGIN_PAKET`, `EKSPOSUR_MODEL_LAMA` (memo).
- Mutasi `L3.OPS32.VOL_PAKET` memakai `JUMLAH_p(JUMLAH_c(L2.E1.VOL_PESAN[p,c]))` (terbaca parser); hitung tangan menirunya dengan permintaan sebelum pemenuhan.

## Cabang tak teruji (masukan ini)
- Engine E1 tidak punya blok shift tambahan; tidak ada cabang shift.
- Hitungan kapasitas muat di `TRIP` tidak pernah menang (titik antar × porsi ÷ 10 per 2,5 atau 2 unit selalu lebih besar dari unit × porsi ÷ 40).
- Utilisasi ruang selalu di bawah utilisasi aktivitas: cabang "ruang menentukan faktor serap" tidak teruji. Utilisasi aktivitas tidak pernah di atas 1. Faktor serap terpotong 1 **teruji** (Januari, Februari); di bawah 1 teruji (Maret).
- Kebutuhan beli tidak pernah nol (batas bawah nol tidak teruji). Pembagi biaya rata-rata tidak pernah nol. Pool tanpa basis tidak terjadi.
- Batas bawah nol di persen NRV (`MAKS(0, …)`) tidak pernah aktif dengan nilai negatif: televisi dan audio Maret tepat nol (300.000 − 300.000), ponsel Februari positif. Harga perolehan nol (jaga NRV) tidak terjadi.
- Persen garansi dengan pendapatan produk nol (pembagi tidak dijaga) tidak terjadi.
- Kanal internal, valas dan bea masuk, biaya masuk lain per unit, biaya proses dikapitalisasi, susut proses: kosong.
- MDR kanal pembiayaan, subsidi kanal tunai, diskon kanal pembiayaan, penurunan harga dan price protection peralatan rumah tangga: kosong (nol). Penghapusan hanya ponsel dan komputer; promo hanya tiga pasangan; pembiayaan persediaan hanya televisi dan peralatan rumah tangga; uang muka distributor engine hanya distributor utama.
- Listing, komisi dan pengiriman lapis umum, piutang talangan: kosong. Cadangan kerugian piutang hidup hanya kanal pembiayaan; beban negatif **teruji** (Maret).
- Revolver: hanya pelunasan penuh (Januari) teruji; penarikan, batas plafon, dan pelunasan sebagian tidak teruji. Pencairan pinjaman, setoran modal, rugi fiskal awal, PPh 29, PPh tahun berjalan negatif (lantai nol), utang PPh negatif, saldo PPN negatif, pajak tangguhan negatif: tidak teruji.
- Pembayaran bonus (bulan 12) di luar horizon; batas BPJS Kesehatan tidak mengikat; batas JP mengikat untuk kelompok UMUM.
- Sisa masa saldo awal biaya dibayar di muka kosong. Derivatif, kas dibatasi, selisih kurs, alokasi biaya bersama: kosong.
- Semua input skenario L1.17 kosong (cabang skenario harga atas tarif jasa, skenario bahan, energi, upah tidak teruji).
- Empat baris AKTUAL lapis khusus (`STOK_OPNAME`, `RABAT_DITERIMA`, `TAGIHAN_LEASING_BUKU`, `HPP_SN_BUKU`) dan empat CEK L3 hanya bermakna di bulan AKTUAL; `UANG_MUKA_PCT` tidak memengaruhi angka bulan BP.

## Celah registry baru
- Keraguan 2 (pendapatan garansi tambahan tidak ditangguhkan), keraguan 4 (suku cadang jasa tanpa PPN masukan dan utang), dan label `PENDAPATAN_PRINSIPAL_RP` yang menyebut price protection padahal rumusnya tidak memuatnya: tidak tercantum di delapan celah CATATAN-PAKET. Keraguan 1 bagian kedua (pembagi NRV memakai harga perolehan unit baru, bukan biaya rata-rata stok) adalah rincian atas celah 2. Lainnya rincian atas celah 1–7 yang sudah dicatat.

## Berkas
- `hitung_tangan.py`, `periksa_penulis.py`, `buat_mutasi.py` (menulis `MUTASI.csv`), `bukti_mutasi.py`, `buat_pos_rinci.py` (menulis `../POS-RINCI.csv`), `KEBIJAKAN-kerangka-asli.md` (salinan kerangka penyiap sebelum ditulis ulang).

## Revisi 11
Sumber: butir R-a05 dan R-a02 `kerja/REVISI-11.md`. Tahap b (akun TB) tidak mengubah akun paket ini. Masukan tidak berubah. KEBIJAKAN tidak dirakit dari potongan dan tidak membaca paket lain; versi lama disimpan di `KEBIJAKAN-sebelum-revisi11.md`. Angka hasil di bagian lain catatan ini adalah keadaan sebelum revisi 11.

**Yang diubah**
- K-28a butir 2: pengurang memakai `PP_KUM_UNIT` (kumulatif), pembagi `HPP_UNIT` (biaya rata-rata). Butir 4: tanda beban di masukan ini menjadi negatif, positif, negatif. Saldo awal `PP_KUM_UNIT` disebut nol.
- K-27: klaim saat terima tanpa biaya proses per unit; laten karena biaya proses kosong.
- O.1 (`PENYISIHAN_SALDO`, `NRV_MODEL_LAMA`), O.2 (paragraf pengantar dan hubungan kontrol TB; akun reklasifikasi: `IDLE`), O.3 (memo kumulatif price protection dan risiko stok), P(b) (pembagi dijaga).
- `POS-RINCI.csv` tidak berubah: tidak ada id mati dan jumlahnya sudah 40. `PP_KUM_UNIT` tidak dimasukkan; kesalahannya tertangkap lewat `NRV_MODEL_LAMA`.
- `MUTASI.csv` dari 24 menjadi 26. Baris 20 "potongan NRV tanpa dikurangi price protection" ditulis ulang dengan potongan rumus baru. Tambahan: price protection dikurangkan hanya pada bulan diterima (atas `PP_KUM_UNIT`), dan potongan NRV dibagi harga perolehan (atas `NRV_MODEL_LAMA`); keduanya mengembalikan separuh rumus lama. Tidak ada mutasi untuk klaim saat terima karena hasilnya sama di masukan ini. `MUTASI.csv` di akar paket tidak disentuh.

**Pemeriksaan** (`hitung_tangan.py` lawan `/tmp/s7/f/OPS-32` sesudah revisi; mesin tidak saya jalankan)
- POS-LAPORAN 123 dari 123 sel; POS-RINCI 40 pos, 606 dari 606 sel; TB 336 sel, 0 beda; semua baris yang dihitung 2.561 sel (termasuk 12 sel `PP_KUM_UNIT`), 0 beda. Sebelum kalimat dan skrip diubah: 63 sel beda, POS-LAPORAN 75 dari 123.
- Kontrol TB di ketiga bulan, dari hitung tangan dan dari mesin: jumlah akun neraca nol; jumlah akun laba rugi + laba bersih kumulatif = saldo `IDLE` (0 / 0 / 6,862 juta).
- `bukti_mutasi.py`: 26 dari 26 mengubah pos kunci lewat bendera hitung tangan. Tiap potongan `lama` ada tepat satu kali di rumus sekarang. Uji dengan mesin tetap pada mandor.

**Keraguan sesudah revisi (tidak diubah)**
1. **Dua isian berdampingan dibaca berbeda.** `PENURUNAN_HARGA_UNIT` adalah keadaan kumulatif, `PP_DITERIMA_UNIT` tambahan bulan itu. Catatan isian hanya ada di yang pertama. Bila price protection diisi untuk semua bulan (`*`), ia menumpuk tiap bulan dan penyisihan hilang tanpa cek yang memberi tahu.
2. **Kumulatif tidak pernah turun.** Kompensasi model lama tetap mengurangi penurunan harga model berikutnya walau stok lamanya sudah habis. Untuk horizon tiga bulan tidak terasa; untuk model multi-tahun penyisihan bisa terlalu kecil.
3. **Saldo pembuka kumulatif nol.** Komputer dan aksesoris sudah punya penurunan 400.000 dan saldo penyisihan pembuka. Bila tahun 2026 ada kompensasi untuk produk itu, penyisihannya terlalu besar sampai saldo pembuka diisi.
4. **Penurunan harga dikenakan juga pada unit yang dibeli sesudah harga turun.** Harga beli ponsel sudah turun 150.000 sejak Februari, tetapi sisa 50.000 per unit tetap dikenakan pada seluruh saldo berumur. Porsi umur lama hanya membatasi sebagian.

**Cabang tak teruji tambahan:** klaim saat terima dengan biaya proses tidak nol; saldo pembuka kumulatif price protection tidak nol; kumulatif price protection lebih besar daripada penurunan harga (batas bawah nol hanya teruji tepat nol, televisi dan audio Maret); biaya rata-rata nol (jaga pembagi). Kumulatif yang terbawa ke bulan berikutnya **teruji** (ponsel Maret).
