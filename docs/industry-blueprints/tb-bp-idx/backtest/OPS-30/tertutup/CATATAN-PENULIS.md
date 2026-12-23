# CATATAN PENULIS KEBIJAKAN OPS-30 (tertutup; boleh memuat potongan rumus)

Ditulis paling akhir. Kebijakan menggambarkan rumus registry apa adanya; keraguan di bawah TIDAK dibetulkan di KEBIJAKAN.md.

## Pemeriksaan sendiri
- `hitung_tangan.py` (Fraction, dari kalimat KEBIJAKAN + `masukan/`; kerangka E1 dan lapis umum dari `OPS-28/tertutup/hitung_tangan.py` — registry L1, L2-E1, L2-IF identik byte demi byte — blok B, D, K-18, dan memo lapis khusus ditulis ulang untuk OPS-30) lawan mesin `/tmp/s7/f/OPS-30` (dibuat mandor; mesin tidak saya jalankan):
  - POS-LAPORAN: 123 dari 123 sel (41 pos × 3 bulan) cocok;
  - POS-RINCI: 40 pos, 594 dari 594 sel cocok;
  - TB: 112 akun × 3 bulan = 336 sel, 0 beda;
  - semua baris antara yang dihitung (2.460 sel) cocok. Tidak ada selisih yang perlu dijelaskan.
- `periksa_penulis.py`: semua id di baris Input ada di DAFTAR-INPUT, semua 136 input engine dan L3 disebut di baris Input, tidak ada sisa `[SESUAIKAN]`, tidak ada fungsi rumus registry (satu temuan `JUMLAH_` adalah id input `L3.OPS30.JUMLAH_TOKO`), POS-RINCI cocok registry (dimensi, satuan, label), MUTASI terpasang dan terbaca parser.
- `bukti_mutasi.py`: 22 dari 22 mutasi mengubah angka POS-LAPORAN di hitung tangan (12–80 sel laporan per mutasi). Mandor tetap perlu menjalankan `uji_mutasi_kunci.py OPS-30` dengan mesin.
- POS-RINCI.csv ditulis dengan skrip sekali jalan (pola `OPS-28/tertutup/buat_pos_rinci.py`; dimensi, satuan, label diambil dari registry).

## K-nn lapis umum yang diubah (†)
K-01, K-07, K-08, K-09, K-40, K-41, K-43, K-44, K-45, K-50, K-52, K-61, K-62, K-64, K-65, K-66, K-71, K-80, K-81, K-82, K-84, K-85, K-86, K-90, K-91, K-93, K-94, K-95, K-96, K-100, K-102. Isi pokok: satuan unit dengan harga beli per kg; listing dan cadangan piutang kosong; jumlah orang khusus JUAL = karyawan toko (K-50); listrik toko dan DC mengisi pool listrik sehingga ikut akrual, PPN masukan, utang lain, dan beban menganggur (K-66, K-81); aset perlengkapan toko baru dan sewa toko baru bertujuan JUAL (K-61, K-62, K-64, K-44); revolver dilunasi penuh di Januari dan tidak ditarik lagi (K-71); porsi kena PPN parsial per kanal dan porsi PPN masukan 0,7 (K-80, K-81); saldo PPN dan utang PPh **bertanda** di liabilitas modal kerja, pajak tangguhan bertanda di jumlah aset (kerangka penyiap memakai kalimat lama). Saldo PPN dan utang PPh positif di ketiga bulan, jadi kalimat bertanda tidak teruji untuk nilai negatif.

## Blok shift dan tarif pool
- Engine E1 tidak punya blok shift tambahan.
- Tarif pool mengikuti jam alat diisi (listrik 2.500, air 400, pemeliharaan alat 1.500 per jam alat) dan teruji (mutasi tarif listrik tanpa inflasi tertangkap di laporan).

## Keraguan atas rumus (urut penting)
1. **Listrik toko masuk pool gudang dan kapasitas menganggur pusat distribusi** (celah 4 CATATAN-PAKET). `L3.OPS30.LISTRIK_TOKO_TOTAL` (toko + DC) mengisi `L2.E1.POOL_LISTRIK_DASAR`: listrik 10 toko dialokasikan ke produk menurut jam alat pusat distribusi, 70% bagiannya dianggap tetap dan ikut `IDLE` saat utilisasi DC turun (Maret), diindeks inflasi dan SKEN_ENERGI, serta masuk akrual. Listrik toko tidak tampil di beban penjualan. Kebijakan menuliskannya apa adanya (K-18, K-29, K-31).
2. **Kapasitas ruang = luas area jual toko, ruang terpakai = stok DC** (celah 3). `RUANG_JUAL_TOTAL` → `KAP_RUANG`, sedangkan `RUANG_PAKAI = STOK_UNIT × RUANG_UNIT` (stok DC × ruang rak). Satuan dan tempat berbeda; utilisasi 0,17–0,21 tidak pernah menentukan faktor serap.
3. **Penjualan hilang lapis khusus dikali jumlah kanal** (celah 1). `L3.OPS30.PENJUALAN_HILANG = JUMLAH_c(JUMLAH_p(L2.E1.PDPT_HILANG[p]))`, padahal `PDPT_HILANG[p]` sudah `JUMLAH_c(...)`. Memo; kebijakan O.3 menulis "dikali jumlah kanal (tiga)". Tidak dimasukkan POS-RINCI supaya kunci tidak bergantung pada celah.
4. **Biaya toko membagi seluruh SDM JUAL termasuk 5 orang kantor pusat** (celah 2). `BIAYA_TOKO` memakai `L1.9.BIAYA_SDM[k=JUAL] × toko × karyawan / HC_TOKO_TOTAL`, pembagi tanpa `HC_DASAR`; biaya toko dan kontribusi per toko terlalu berat sekitar 5/81 dan 5/87. Memo.
5. **Selisih kas kasir diperlakukan seperti beban berfaktur.** `SELISIH_KAS` → `BEBAN_JUAL_LAIN` masuk `IF_BEBAN_JUAL_ENGINE`, sehingga ikut dasar PPN masukan (K-81) dan utang lain-lain (K-92), padahal selisih kas tidak punya faktur dan tidak dibayar ke pihak lain. Akibatnya PPN masukan dan utang lain sedikit lebih besar. Kebijakan menuliskannya apa adanya (K-15, K-44, K-81).

Keraguan lain (lebih kecil):
- Jam awak per unit (celah 6): satu angka untuk semua produk; pembagi memuat unit gerai segar yang dikirim pihak ketiga (40%) padahal pembilang hanya trip armada sendiri. Dibayar sebagai upah harian JAM (bergantung `BASIS_UPAH` muat dan kirim = JAM).
- Susut trimming tidak dipisah sebagai beban: biayanya menaikkan biaya rata-rata unit layak (lewat `FAKTOR_TERIMA` di `BELI_UNIT`), sementara unit hilang ikut `UNIT_AKTIVITAS` arus masuk. Wajar, tetapi `NILAI_SUSUT` lapis khusus tidak memuatnya.
- Rabat target sebagai pengali (`CAPAI_TARGET × TARIF_RABAT_TARGET`): pencapaian 0,9 tetap memberi rabat 0,9%.
- Insentif pemasok dari unit terjual sebelum retur; klaim ditolak berlaku juga atas rabat dan insentif tanpa koreksi biaya persediaan.
- `CEK_SETORAN` memakai pendapatan neto tanpa PPN × porsi tunai (celah 5); hanya bermakna di bulan AKTUAL.
- Hari buka toko adalah input terpisah dari hari kerja DC; di masukan sama dengan hari kalender.

## Mutasi yang hanya tertangkap kunci TB atau kunci rinci
- Tidak ada. Semua 22 mutasi mengubah pos laporan. Mutasi yang **sengaja tidak dipakai** karena tidak mengubah angka laporan pada masukan ini: kapasitas ruang tanpa jumlah toko atau luas rak tanpa stok (utilisasi ruang tidak menentukan; hanya POS-RINCI `UTIL_RUANG`); hitungan kapasitas muat di `TRIP` (cabang MAKS kedua tidak pernah menang); faktor serap tanpa batas satu (di Januari dan Februari faktor >1 hanya memindahkan angka antara `IDLE` negatif dan alokasi ke produk; jumlah beban pokok laporan tetap, yang berubah hanya TB `IDLE` dan POS-RINCI).

## Cabang tak teruji (masukan ini)
- Engine E1 tidak punya blok shift tambahan; tidak ada cabang shift.
- Hitungan kapasitas muat di `TRIP` tidak pernah menang (titik antar selalu lebih besar di ketiga kanal dan bulan).
- Utilisasi ruang selalu di bawah utilisasi aktivitas: cabang "ruang menentukan faktor serap" tidak teruji. Utilisasi aktivitas tidak pernah di atas 1. Faktor serap terpotong 1 **teruji** (Januari, Februari); di bawah 1 teruji (Maret).
- Kebutuhan beli tidak pernah nol (batas bawah nol tidak teruji). Pembagi biaya rata-rata tidak pernah nol. Pool tanpa basis tidak terjadi.
- Jasa pendukung, garansi, kanal internal, valas dan bea masuk, biaya masuk lain per unit, biaya proses dikapitalisasi: kosong. Susut proses teruji lewat trimming (segar, berpendingin).
- Promo kosong di tujuh pasangan produk × kanal; retur kosong di enam pasangan; trimming, penyisihan, klaim rusak, dan insentif kosong untuk sebagian produk; kompensasi penurunan harga hanya Februari barang berpendingin; uang muka pemasok engine hanya pemasok utama.
- Listing, komisi dan pengiriman lapis umum, cadangan kerugian piutang (beban kerugian piutang nol, cabang negatif tidak teruji), piutang talangan: kosong.
- Revolver: hanya pelunasan penuh (Januari) teruji; penarikan, batas plafon, dan pelunasan sebagian tidak teruji. Pencairan pinjaman, setoran modal, rugi fiskal awal, PPh 29, PPh tahun berjalan negatif (lantai nol), utang PPh negatif, saldo PPN negatif, pajak tangguhan negatif: tidak teruji.
- Pembayaran bonus (bulan 12) di luar horizon; batas BPJS Kesehatan tidak mengikat; batas JP mengikat untuk kelompok UMUM.
- Sisa masa saldo awal biaya dibayar di muka kosong. Derivatif, kas dibatasi, selisih kurs, alokasi biaya bersama: kosong.
- Semua input skenario L1.17 kosong.
- Tiga baris AKTUAL lapis khusus (`STOK_OPNAME`, `TUTUP_KASIR`, `SETORAN_BANK`) dan tiga CEK L3 hanya bermakna di bulan AKTUAL; `PORSI_TUNAI` tidak memengaruhi angka bulan BP.

## Celah registry baru
- Keraguan 5 (selisih kas kasir masuk dasar PPN masukan dan utang lain-lain lewat `BEBAN_JUAL_LAIN`) tidak tercantum di tujuh celah CATATAN-PAKET. Lainnya rincian atas celah 1–6 yang sudah dicatat.

## Berkas
- `hitung_tangan.py`, `periksa_penulis.py`, `buat_mutasi.py` (menulis `MUTASI.csv`), `bukti_mutasi.py`, `periksa_rev10.py`, `KEBIJAKAN-sebelum-revisi10.md`, `KEBIJAKAN-kerangka-asli.md` (salinan kerangka penyiap sebelum ditulis ulang).

## Revisi 10 (R-a03)

### Yang berubah
- K-15b, K-22, K-52, urutan hitung di paragraf pembuka; O.1 (`JAM_AWAK_UNIT`, `JAM_ORANG`); P (pembagi dijaga). K-15a, K-21, K-32, K-33 diperiksa, kalimatnya tetap benar.
- Rumus: pembagi `L3.OPS30.JAM_AWAK_UNIT` dari `JUMLAH_c(L2.E1.UNIT_KANAL[c])` menjadi `JUMLAH_p(L2.E1.UNIT_AKTIVITAS[p,s=muat dan kirim])`. Tidak ada angka yang berubah: `BOBOT_KELUAR` `muat dan kirim` = 1, `BOBOT_MASUK` dan `BOBOT_RETUR` kosong.
- POS-RINCI: tidak ada pos diganti; label `JAM_AWAK_UNIT` mengikuti registry.
- MUTASI: tidak ada yang diganti atau ditambah. `jam awak per unit lupa jam per trip` tetap terpasang. Mutasi "kembali ke pembagi lama" sengaja tidak dipasang karena hasilnya sama pada masukan ini.

### Pemeriksaan
- `periksa_rev10.py`: `hasil.csv` 5.394 sel dan `tb_akhir.csv` 336 sel, 0 beda antara sebelum dan sesudah revisi; unit ditangani = unit terkirim dan jam orang = trip × jam per trip di ketiga bulan; 22 dari 22 mutasi terpasang.
- `hitung_tangan.py` disesuaikan ke pembagi baru, lawan mesin sesudah revisi: POS-LAPORAN 123 dari 123, POS-RINCI 594 dari 594, TB 336 sel 0 beda.
- `bukti_mutasi.py`: 22 dari 22 mengubah pos di hitung tangan (bukan di mesin). Mutasi jam awak: 54 sel laporan, 18 sel TB, 33 sel rinci.

### Cabang yang tidak teruji
- Bobot arus `muat dan kirim` selain 1 (juga bobot masuk atau retur yang terisi): pembagi lama dan baru tidak bisa dibedakan oleh kunci paket ini. Yang mengujinya OPS-27, OPS-28, dan OPS-29.
- Pembagi nol (penjaga jam awak): tidak terjadi.

### Keraguan
- Celah 6 tetap: satu angka untuk semua produk, dan unit yang dikirim pihak ketiga ikut di pembagi. Jumlah jam awak tidak hilang; hanya pembagiannya antarproduk yang kasar.
- Baru: bila bobot arus `muat dan kirim` nol sementara trip ada, jam awak per unit nol dan seluruh upah awak hilang tanpa galat (pembaginya dijaga). Tidak terjadi di masukan ini.

### Rakitan
- Paket ini tidak punya `bangun_kebijakan.py`; KEBIJAKAN.md disunting langsung dan tidak membaca paket lain. Naskah lama ada di `KEBIJAKAN-sebelum-revisi10.md`.

## Revisi 11 (R-a02, R-a23; jenis `kalimat`)

### Yang berubah
- K-27 (klaim saat terima); O.1 (`KLAIM_TERIMA_RP`); O.2 (kalimat pengantar, baris `IDLE`); O.3 (penjualan hilang).
- Rumus: `L2.E1.KLAIM_TERIMA_RP` kini unit diklaim × (`HARGA_BELI` dikurangi `BIAYA_PROSES_UNIT`). `BIAYA_PROSES_UNIT` kosong di masukan, jadi nilainya tetap.
- Rumus memo: `L3.OPS30.PENJUALAN_HILANG` dari `JUMLAH_c(JUMLAH_p(L2.E1.PDPT_HILANG[p]))` menjadi `JUMLAH_p(L2.E1.PDPT_HILANG[p])`; O.3 dibetulkan. Keraguan 3 di atas (celah 1, "dikali jumlah kanal"): **selesai**. `CATATAN-PAKET.md` butir 1 masih menyebut rumus lama; berkas itu tidak diubah.
- O.2 lama salah sejak awal: menyebut biaya gudang tercatat dua kali lewat biaya layan, padahal `BIAYA_LAYAN` tidak berakun. Selisih TB laba rugi lawan laba hanya sebesar `IDLE`.
- POS-RINCI dan MUTASI tidak diubah. Mutasi "klaim terima tanpa mengurangi biaya proses" sengaja tidak dipasang karena hasilnya sama di masukan ini. Mutasi atas memo penjualan hilang juga tidak dipasang: memo itu tidak masuk pos laporan, TB, atau pos rinci, jadi pasti lolos.

### Pemeriksaan
- `periksa_rev11.py`: `hasil.csv` dan `tb_akhir.csv` sama sebelum dan sesudah revisi kecuali 3 sel memo penjualan hilang, yang cocok dengan kalimat O.3 yang baru; K-27 cocok di semua sel; kontrol TB O.2 terpenuhi di ketiga bulan; 22 dari 22 mutasi terpasang tepat satu kali; 40 pos rinci hidup.
- `hitung_tangan.py` disesuaikan ke K-27 dan O.3 yang baru, lawan mesin sesudah revisi: POS-LAPORAN 123 dari 123, POS-RINCI 594 dari 594, TB 336 sel 0 beda.
- `bukti_mutasi.py`: 22 dari 22 mengubah pos di hitung tangan (bukan di mesin).

### Cabang yang tidak teruji
- Biaya proses per unit tidak nol bersama unit diklaim saat terima.

### Keraguan
- Baru: bila biaya proses kelak diisi, biaya proses atas unit yang diklaim tetap dikapitalisasi dan terserap ke biaya rata-rata unit layak, tidak menjadi beban sendiri. Tidak terjadi di masukan ini.

### Rakitan
- Paket ini tidak punya `bangun_kebijakan.py`; KEBIJAKAN.md disunting langsung.
- `KEBIJAKAN-sebelum-revisi11.md` = KEBIJAKAN sesudah revisi 10, sebelum revisi 11.
