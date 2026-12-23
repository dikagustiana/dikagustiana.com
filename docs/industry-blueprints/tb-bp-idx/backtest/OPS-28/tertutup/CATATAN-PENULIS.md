# CATATAN PENULIS KEBIJAKAN OPS-28 (tertutup; boleh memuat potongan rumus)

Ditulis paling akhir. Kebijakan menggambarkan rumus registry apa adanya; keraguan di bawah TIDAK dibetulkan di KEBIJAKAN.md.

## Pemeriksaan sendiri
- `hitung_tangan.py` (dari kalimat KEBIJAKAN + `masukan/`, Fraction; kerangka E1 dan lapis umum dari `PRD-13/tertutup/hitung_tangan.py`, blok B dan D ditulis ulang untuk lapis khusus OPS-28) lawan mesin `/tmp/s7/f/OPS-28` (dibuat mandor; mesin tidak saya jalankan):
  - POS-LAPORAN: 123 dari 123 sel (41 pos × 3 bulan) cocok;
  - POS-RINCI: 40 pos, 612 dari 612 sel cocok;
  - TB: 112 akun × 3 bulan = 336 sel, 0 beda;
  - semua baris antara yang dihitung (2.139 sel) cocok. Tidak ada selisih yang perlu dijelaskan.
- `periksa_penulis.py`: semua id di baris Input ada di DAFTAR-INPUT, semua 139 input engine dan L3 disebut di baris Input, tidak ada sisa `[SESUAIKAN]`, tidak ada fungsi rumus registry di dokumen (satu temuan `JUMLAH_` adalah id input `L3.OPS28.JUMLAH_SALESMAN`), POS-RINCI cocok registry (dimensi, satuan, label), MUTASI terpasang dan terbaca parser.
- `bukti_mutasi.py`: 23 dari 23 mutasi mengubah angka POS-LAPORAN di hitung tangan (35–81 sel laporan per mutasi). Mandor tetap perlu menjalankan `uji_mutasi_kunci.py OPS-28` dengan mesin.

## K-nn lapis umum yang diubah (†)
K-01, K-07, K-08, K-09, K-40, K-41, K-43, K-44, K-45, K-50, K-52, K-64, K-65, K-66, K-71, K-80, K-81, K-82, K-84, K-85, K-86, K-90, K-91, K-94, K-95, K-96, K-100, K-102. Isi pokok: satuan pak; skenario bahan hanya ke harga beli prinsipal; listing modern trade diisi (K-43, masuk PPN masukan dan utang lain, tidak masuk akrual); jumlah orang khusus JUAL = jumlah salesman (K-50); sewa gudang transit bertujuan PABRIK sehingga penyusutan ROU masuk pool penyusutan (K-64, K-44); revolver ditarik Jan–Feb dan dilunasi sebagian Mar (K-71); bunga pembiayaan persediaan di beban keuangan (K-100); saldo PPN dan utang PPh **bertanda** di liabilitas modal kerja, pajak tangguhan bertanda di jumlah aset (kerangka penyiap memakai kalimat lama "kurang bayar liabilitas, lebih bayar aset"). Saldo PPN dan utang PPh positif di ketiga bulan, jadi kalimat bertanda tidak teruji untuk nilai negatif.

## Blok shift dan tarif pool
- Engine E1 tidak punya blok shift tambahan.
- Tarif pool mengikuti jam alat diisi (listrik 8.000, air 1.500, pemeliharaan alat 5.000 per jam alat) dan teruji (mutasi tarif listrik tanpa inflasi tertangkap di laporan).

## Keraguan atas rumus (urut penting)
1. **Ukuran drop tidak ikut kunjungan** (celah 1 CATATAN-PAKET). `L2.E1.UKURAN_DROP` diisi angka tetap di engine; `L3.OPS28.DROP_SIZE` hanya membacanya. Padahal lapis khusus punya pesanan dan outlet berbelanja, sehingga logisnya ukuran drop = pesanan ÷ outlet berbelanja. Akibatnya jumlah titik antar = unit ÷ ukuran tetap, dan trip turun sebanding unit, bukan sebanding outlet berbelanja.
2. **Jam awak per unit dikirim dipakai dengan bobot 0,9.** `L3.OPS28.JAM_AWAK_UNIT = JUMLAH_c(TRIP × JAM_TRIP) / JUMLAH_c(UNIT_KANAL)` mengisi `L2.E1.JAM_ORANG_UNIT[p,s=muat dan kirim]`, lalu dikalikan `UNIT_AKTIVITAS[p,muat dan kirim]` yang memakai `BOBOT_KELUAR = 0,9`. Jam orang `muat dan kirim` jadi 0,9 × jam awak sebenarnya. Pembagi juga memuat unit kanal yang dikirim pihak ketiga (modern trade 30%, grosir 50%), padahal pembilangnya hanya trip armada sendiri; jam per unit jadi rata-rata campuran. Satu angka untuk semua produk walau berat berbeda. Jam awak juga dibayar sebagai upah harian JAM (bergantung `BASIS_UPAH` muat dan kirim = JAM, tidak ditetapkan registry).
3. **Rabat target sebagai pengali, bukan ambang.** `L3.OPS28.RABAT_PCT = CAPAI_TARGET × TARIF_RABAT_TARGET`: pencapaian 105% memberi rabat 2,1% (bukan 2%), pencapaian 90% tetap memberi 1,35% walau target tidak tercapai. Rabat dibukukan setiap bulan atas seluruh pembelian, bukan saat target dinilai. Kebijakan menulisnya apa adanya.
4. **Kapasitas muat dari berat tidak pernah mengikat.** `MUAT_UNIT` (213,6; 531,1; 719,9 unit) selalu di atas muatan per trip menurut titik antar (112,5; 480; 180), sehingga hitungan titik antar selalu yang lebih besar di `L2.E1.TRIP`. `BERAT_UNIT` dan `KAP_KG_ARMADA` hanya mengubah POS-RINCI (`BERAT_RATA`, `MUAT_UNIT`), tidak laporan. Jasa angkut pihak ketiga tetap per unit (`TARIF_ANGKUT`, celah 2 CATATAN-PAKET) walau berat per kanal dihitung.
5. **Biaya salesman dan faktur tunai (memo).** `L3.OPS28.BIAYA_SALESMAN` membagi seluruh `L1.9.BIAYA_SDM[k=JUAL]` (termasuk 2 penyelia dari HC_DASAR) menurut jumlah salesman; `FAKTUR_TUNAI` = seluruh pendapatan neto kanal termasuk kredit (modern trade DSO 45). Keduanya memo, tidak mengubah laporan, tetapi `CEK_SETORAN` di bulan AKTUAL akan salah di kanal kredit.

Keraguan lain (lebih kecil):
- Insentif prinsipal dihitung dari unit terjual **sebelum** retur (`INSENTIF_RP = VOL_JUAL_P × INSENTIF_UNIT`), jadi unit yang diretur tetap mendapat insentif.
- `KLAIM_TERHITUNG` memuat insentif dan rabat; persen ditolak berlaku sama untuk rabat, insentif, dan klaim barang, lalu seluruh yang ditolak menjadi beban pokok, sementara rabat yang ditolak sudah mengurangi biaya persediaan (tidak dikoreksi).
- Porsi stok berisiko = porsi umur lama tetap per produk, sehingga penyisihan turun mengikuti saldo persediaan (pemulihan Februari dan Maret) walau stok lama tidak terjual.
- `L2.E1.UM_PRINSIPAL` diisi sebagai saldo, perubahan langsung ke arus kas operasi; tidak terkait pembelian.
- Pembagi tanpa penjaga di lapis khusus (celah 5 CATATAN-PAKET): `UNIT_PER_SALESMAN_HARI` dan `BIAYA_SALESMAN` memakai JIKA, tetapi `UNIT_PER_SALESMAN_HARI` membagi hasil JIKA dengan `HARI_KAL` di luar penjaga (aman). Tidak ada pembagi nol di masukan ini.
- `L2.E1.IDLE` menambah `(POOL_VAR + TETAP_DISERAP)` pool tanpa basis ke beban menganggur; tidak terjadi di sini.

## Mutasi yang hanya tertangkap kunci TB atau kunci rinci
- Tidak ada. Semua 23 mutasi mengubah pos laporan. Mutasi yang **sengaja tidak dipakai** karena tidak mengubah angka laporan pada masukan ini: kapasitas muat tanpa berat (`MUAT_UNIT`), berat rata-rata tidak tertimbang (hitungan muatan tidak mengikat, keraguan 4); faktor serap tanpa batas satu (Februari >1 hanya menggeser antara `IDLE` dan alokasi; laporan tetap, hanya TB `IDLE` dan POS-RINCI); jam tersedia dari hari kalender (sama: hanya faktor serap dan `IDLE`).

## Cabang tak teruji (masukan ini)
- Engine E1 tidak punya blok shift tambahan; tidak ada cabang shift.
- Hitungan muatan di `TRIP` (cabang MAKS kedua) tidak pernah menang; kapasitas muat dari berat tidak memengaruhi laporan.
- Utilisasi ruang diisi tetapi selalu di bawah utilisasi aktivitas: cabang "ruang menentukan faktor serap" tidak teruji. Utilisasi aktivitas tidak pernah di atas 1. Faktor serap terpotong 1 **teruji** (Februari).
- Kebutuhan beli tidak pernah nol (batas bawah nol tidak teruji). Pembagi biaya rata-rata tidak pernah nol.
- Jasa pendukung, garansi, beban penjualan khusus, kanal internal, valas dan bea masuk, biaya masuk lain per unit, biaya proses dikapitalisasi, susut proses: kosong.
- Promo kosong di tujuh pasangan produk × kanal; retur alasan 1 kosong di modern trade dan alasan 3 kosong di dua kanal; insentif kosong untuk barang lambat; penghapusan kosong untuk dua produk; kompensasi penurunan harga hanya Februari barang menengah.
- Revolver: penarikan (Jan, Feb) dan pelunasan sebagian (Mar) **teruji**; batas plafon dan pelunasan penuh tidak teruji. Pencairan pinjaman, setoran modal, rugi fiskal awal, PPh 29, PPh tahun berjalan negatif (lantai nol), utang PPh negatif, saldo PPN negatif, pajak tangguhan negatif: tidak teruji.
- Pembayaran bonus (bulan 12) di luar horizon; batas BPJS Kesehatan tidak mengikat; batas JP mengikat untuk kelompok UMUM.
- Sisa masa saldo awal biaya dibayar di muka kosong. Derivatif, kas dibatasi, selisih kurs, alokasi biaya bersama, pengiriman dan komisi lapis umum: kosong.
- Semua input skenario L1.17 kosong.
- Lima baris AKTUAL lapis khusus dan empat CEK L3 hanya bermakna di bulan AKTUAL.

## Celah registry baru
- Tidak ada yang baru di luar tujuh celah CATATAN-PAKET; keraguan 2 (bobot 0,9 dan pembagi campuran pada jam awak) dan keraguan 3 (rabat sebagai pengali) adalah rincian tambahan atas celah 6 dan atas blok rabat target.

## Berkas
- `hitung_tangan.py`, `periksa_penulis.py`, `buat_pos_rinci.py`, `buat_mutasi.py` (menulis `MUTASI.csv`), `bukti_mutasi.py`, `KEBIJAKAN-kerangka-asli.md` (salinan kerangka penyiap sebelum ditulis ulang).

## Revisi 10 (R-a03)

### Yang berubah
- K-15b, K-22, K-52, urutan hitung di paragraf pembuka; kalimat keadaan masukan di K-22 (penentu) dan K-31; O.1 (`JAM_AWAK_UNIT`, `JAM_ORANG`); P(b). K-15a, K-21, K-32, K-33 diperiksa, kalimatnya tetap benar.
- Rumus: pembagi `L3.OPS28.JAM_AWAK_UNIT` dari `JUMLAH_c(L2.E1.UNIT_KANAL[c])` menjadi `JUMLAH_p(L2.E1.UNIT_AKTIVITAS[p,s=muat dan kirim])`.
- POS-RINCI: tidak ada pos diganti; label `JAM_AWAK_UNIT` mengikuti registry.
- MUTASI: tambah `jam awak per unit dibagi unit terkirim bukan unit berbobot muat dan kirim` (kembali ke pembagi lama). Mutasi lama `jam awak per unit lupa jam per trip` tetap terpasang satu kali dan tetap mengubah pos.

### Pemeriksaan
- `hitung_tangan.py` diperbarui dari kalimat K-15b yang baru, lawan `/tmp/s7/f/OPS-28` sesudah revisi: POS-LAPORAN 123 dari 123; POS-RINCI 612 dari 612; TB 336 sel 0 beda; semua baris antara 2.139 sel 0 beda.
- `periksa_penulis.py` tanpa temuan baru. `bukti_mutasi.py`: 24 dari 24 mengubah angka di hitung tangan (bukan di mesin; mandor yang menguji dengan mesin).
- Utilisasi penentu berpindah dari `ambil dan kemas` ke `muat dan kirim` di ketiga bulan (0,889 / 0,916 / 0,651; sebelumnya 0,814 / 0,853 / 0,616). Faktor serap Januari kini dibatasi 1 (sebelumnya 0,958) dan Maret 0,766 (sebelumnya 0,725). Kalimat K-22 dan K-31 disesuaikan; perevisi registry tidak menyebut K-31.

### Keraguan
- Keraguan 2, bagian bobot 0,9: **selesai** oleh revisi ini. Sisanya tetap: pembagi memuat unit yang dikirim pihak ketiga (tidak lagi memengaruhi jumlah jam, hanya nilai per unit), satu angka untuk semua produk, dan upah bergantung `BASIS_UPAH` = JAM.
- Baru: jam awak di jalan (menyetir) dihitung penuh sebagai jam orang aktivitas gudang `muat dan kirim`, jadi ikut utilisasi aktivitas dan kini menentukan faktor serap biaya tetap gudang. Trip yang lebih panjang membuat gudang tampak lebih terpakai dan beban menganggur turun, padahal kapasitas gudang tidak berubah.
- Baru: bila bobot arus `muat dan kirim` nol sementara trip ada, jam awak per unit nol dan seluruh upah awak hilang tanpa galat (pembaginya dijaga). Tidak terjadi di masukan ini.

### Berkas
- `KEBIJAKAN-sebelum-revisi10.md` = KEBIJAKAN lama.

## Revisi 11 (R-a02; jenis `kalimat`)

### Yang berubah
- K-27 (klaim saat terima); O.1 (`KLAIM_TERIMA_RP`); O.2 (kalimat pengantar, baris `IDLE`).
- Rumus: `L2.E1.KLAIM_TERIMA_RP` kini unit diklaim × (`HARGA_BELI` dikurangi `BIAYA_PROSES_UNIT`). `BIAYA_PROSES_UNIT` kosong di masukan, jadi nilainya tetap.
- O.2 lama salah sejak awal: menyebut biaya gudang tercatat dua kali lewat biaya layan, padahal `BIAYA_LAYAN` tidak berakun. Selisih TB laba rugi lawan laba hanya sebesar `IDLE`.
- POS-RINCI dan MUTASI tidak diubah. Mutasi "klaim terima tanpa mengurangi biaya proses" sengaja tidak dipasang karena hasilnya sama di masukan ini.

### Pemeriksaan
- `periksa_rev11.py`: `hasil.csv` dan `tb_akhir.csv` sama sebelum dan sesudah revisi; K-27 cocok di semua sel; kontrol TB O.2 terpenuhi di ketiga bulan; 24 dari 24 mutasi terpasang tepat satu kali; 40 pos rinci hidup.
- `hitung_tangan.py` disesuaikan ke K-27 yang baru, lawan mesin sesudah revisi: POS-LAPORAN 123 dari 123, POS-RINCI 612 dari 612, TB 336 sel 0 beda.
- `bukti_mutasi.py`: 24 dari 24 mengubah pos di hitung tangan (bukan di mesin).

### Cabang yang tidak teruji
- Biaya proses per unit tidak nol bersama unit diklaim saat terima.

### Keraguan
- Baru: bila biaya proses kelak diisi, biaya proses atas unit yang diklaim tetap dikapitalisasi dan terserap ke biaya rata-rata unit layak, tidak menjadi beban sendiri. Tidak terjadi di masukan ini.

### Rakitan
- Paket ini tidak punya `bangun_kebijakan.py`; KEBIJAKAN.md disunting langsung.
- `KEBIJAKAN-sebelum-revisi11.md` = KEBIJAKAN sesudah revisi 10, sebelum revisi 11.
