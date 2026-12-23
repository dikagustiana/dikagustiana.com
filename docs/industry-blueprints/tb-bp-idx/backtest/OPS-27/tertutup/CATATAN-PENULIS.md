# CATATAN PENULIS KEBIJAKAN OPS-27 (tertutup; boleh memuat potongan rumus)

Ditulis paling akhir. Kebijakan menggambarkan rumus registry apa adanya; keraguan di bawah TIDAK dibetulkan di KEBIJAKAN.md.

## Pemeriksaan sendiri
- `hitung_tangan.py` (dari kalimat KEBIJAKAN + `masukan/`, Fraction; kerangka E1 dan lapis umum dari `PRD-13/tertutup/hitung_tangan.py`, registry L1/E1/IF paket ini identik dengan PRD-13) lawan mesin `/tmp/s7/f/OPS-27` (dibuat mandor; mesin tidak saya jalankan):
  - POS-LAPORAN: 123 dari 123 sel (41 pos × 3 bulan) cocok;
  - POS-RINCI: 40 pos, 618 dari 618 sel cocok;
  - TB: 112 akun × 3 bulan = 336 sel, 0 beda;
  - semua baris antara yang dihitung (2.148 sel) cocok. Satu-satunya perbedaan bentuk: `L2.E1.UM_PRINSIPAL[r=prinsipal pendukung]` kosong di mesin, nol di hitung tangan (K-04). Tidak ada selisih angka.
- `periksa_penulis.py`: semua id di baris Input ada di DAFTAR-INPUT, semua 133 input engine dan L3 disebut, tidak ada sisa `[SESUAIKAN]`, tidak ada fungsi rumus registry di dokumen, POS-RINCI cocok registry (dimensi, satuan, label), MUTASI terpasang dan terbaca parser.
- `bukti_mutasi.py`: 24 dari 24 mutasi mengubah angka di hitung tangan (bendera yang meniru mutasi). Mandor tetap perlu menjalankan `uji_mutasi_kunci.py OPS-27` dengan mesin.

## K-nn lapis umum yang diubah (†)
K-01, K-07, K-08, K-09, K-40, K-41, K-43, K-44, K-45, K-50, K-52, K-61, K-62, K-64, K-65, K-66, K-71, K-80, K-81, K-82, K-84, K-85, K-86, K-90, K-91, K-94, K-95, K-96, K-100, K-102. Isi pokok: satuan pak; skenario bahan hanya ke harga beli (bukan ongkos masuk); komisi dan pengiriman lapis umum kosong (dihitung engine); listing 3 juta per bulan kanal toko; sewa gudang transit bertujuan PABRIK sehingga penyusutan aset hak guna masuk pool penyusutan gudang; rak tambahan gudang (AdP Jan–Feb); revolver ditarik Jan–Feb dan dilunasi sebagian Maret; pembiayaan persediaan masuk liabilitas modal kerja dan bunganya di beban keuangan; saldo PPN dan utang PPh **bertanda** di liabilitas modal kerja (utang PPh Maret negatif, jadi kalimat bertanda teruji), pajak tangguhan bertanda di jumlah aset. Kerangka penyiap memuat kalimat dari paket lain (stasiun, produk KW, biaya retur, energi proses) yang diganti.

## Keraguan atas rumus (urut penting)
1. **Jam awak satu angka untuk semua produk, dan 10% hilang lewat bobot keluar.** `L3.OPS27.JAM_AWAK_UNIT` berdimensi `-` = `JUMLAH_c(L2.E1.TRIP[c] * L3.OPS27.JAM_TRIP[c]) / JUMLAH_c(L2.E1.UNIT_KANAL[c])` dan mengisi `L2.E1.JAM_ORANG_UNIT[p,s=muat dan kirim]` untuk semua produk (berat 5 sampai 40 kg tidak dibedakan, celah 1 CATATAN-PAKET). Jam orang `muat dan kirim` = unit ditangani × jam per unit, dan unit ditangani = 0,9 × unit terjual (`BOBOT_KELUAR`), sedangkan pembagi jam per unit adalah 1,0 × unit terkirim: jam awak yang dibayar hanya 90% dari Σ trip × jam per trip. Upah awak juga hanya mengalir bila atribut `BASIS_UPAH` aktivitas itu = JAM (registry tidak memaksa).
2. **Titik antar identik dengan jumlah pesanan.** `L3.OPS27.UNIT_PER_PESANAN = UNIT_KANAL / PESANAN_BULAN` mengisi `L2.E1.UKURAN_DROP`, lalu `L2.E1.DROP = UNIT_KANAL / UKURAN_DROP` = `PESANAN_BULAN`. Drop size tidak punya pengaruh ekonomi; trip di ketiga kanal selalu ditentukan sisi titik antar (pesanan ÷ titik antar per rute), sehingga kapasitas muat (`KAP_KG_ARMADA`, `BERAT_RATA` → `MUAT_UNIT`) tidak pernah mengubah angka di masukan ini. Bila pesanan kosong, `JIKA` mengembalikan nol dan trip diam-diam jatuh ke sisi muatan saja (bukan galat, berbeda dengan dugaan celah 2 CATATAN-PAKET).
3. **Insentif atas unit yang diretur.** `L2.E1.INSENTIF_RP = VOL_JUAL_P * INSENTIF_UNIT` memakai unit terjual sebelum retur, jadi unit retur (termasuk yang rusak) tetap mendapat insentif; insentif juga masuk `KLAIM_TERHITUNG` dan terkena persen ditolak. Klaim saat terima dinilai `HARGA_BELI` yang memuat `ONGKOS_MASUK`, sehingga ongkos kirim masuk perusahaan ikut ditagihkan ke prinsipal.
4. **Klaim ditolak ke beban pokok tanpa koreksi persediaan, dan dihitung juga atas rabat.** `KLAIM_DITOLAK = KLAIM_TERHITUNG * TOLAK_PCT`; `KLAIM_TERHITUNG` memuat rabat (yang sudah mengurangi biaya rata-rata) dan insentif (yang sudah mengurangi beban pokok). Penolakan dibebankan sebagai tambahan beban pokok bulan itu; tidak ganda, tetapi rabat yang "hilang" (`L3.OPS27.RABAT_HILANG`) tidak pernah mengoreksi nilai persediaan yang telah turun. Piutang prinsipal dihitung dari arus klaim bulan itu × hari tagih, tanpa memperhitungkan saldo pembuka (70 juta) sebagai klaim yang harus ditagih.
5. **Pembiayaan persediaan di arus kas operasi.** `L2.E1.SALDO_PEMBIAYAAN` (saldo persediaan sebelum penyisihan × porsi dibiayai) masuk `IF_LIAB_OPS_LAIN` → liabilitas modal kerja, jadi perubahan utangnya (turun 29 juta di Januari) adalah arus kas operasi, bukan pendanaan; bunganya beban keuangan. Konsisten dengan K-28d/K-96, tetapi klasifikasi PSAK lazimnya pendanaan.

Keraguan lain (lebih kecil):
- `L3.OPS27.PORSI_UMUR_LAMA` mengisi `L2.E1.USANG_PCT` langsung tanpa batas 1 (tidak terjadi; nilai 2%–20%).
- `L3.OPS27.NILAI_BERSIH_TARGET` (memo) memakai `L2.E1.HAPUS_PCT[p]` sebagai risiko usang per bulan tambahan, padahal hapus adalah persen stok bulanan; tidak memengaruhi angka.
- `L3.OPS27.SIKLUS_KAS` menjumlah hari stok rata-rata (unit) + DSO kanal − DPO bahan; memo.
- `L2.E1.IDLE` menambah `(POOL_VAR + TETAP_DISERAP)` pool tanpa basis ke beban menganggur; tidak terjadi di sini.
- Saldo PPN lebih bayar dan utang PPh negatif tetap di liabilitas modal kerja sebagai angka negatif (utang PPh Maret −10,5 juta); neraca tidak menyajikan "pajak dibayar di muka".

## Mutasi yang hanya tertangkap kunci TB atau kunci rinci
- `bagian bertarif listrik dibagi ke produk menurut jam orang` (`L2.E1.OVH_GERAK`): pos laporan dan TB tidak berubah (seluruh biaya layan dibebankan bulan itu); tertangkap hanya di POS-RINCI (`OVH_GERAK`, `OVH_PRODUK`).
- `faktor serap tanpa batas atas satu` (`L2.E1.FAKTOR_SERAP`): Februari utilisasi acuan ÷ kapasitas normal ≈ 1,015; beban menganggur menjadi negatif tetapi alokasi naik sebesar yang sama, beban pokok laporan tidak berubah. Tertangkap di akun TB `IDLE` (2 sel) dan POS-RINCI (`FAKTOR_SERAP`, `IDLE`, `OVH_PRODUK`).
- `bunga pembiayaan persediaan dari saldo akhir bulan itu`: tidak ada pos rinci (`BUNGA_PEMBIAYAAN` bukan POS-RINCI); tertangkap di laporan dan akun TB `BEBAN_BUNGA_STOK`.

## Cabang tak teruji (masukan ini)
- Engine E1 tidak punya blok shift tambahan; tidak ada cabang shift. Tarif pool mengikuti jam alat **teruji** (listrik, air, pemeliharaan alat).
- Trip sisi muatan (`UNIT_KANAL * PORSI_SENDIRI / KAP_MUAT`) tidak pernah menang di `MAKS`; mutasi pada `MUAT_UNIT`, `BERAT_RATA` (selain lewat tarif angkut), atau `KAP_KG_ARMADA` tidak akan tertangkap.
- Utilisasi ruang ada (≈ 0,66 / 0,66 / 0,56) tetapi selalu di bawah utilisasi penentu; cabang "ruang menentukan faktor serap" tidak teruji. Utilisasi tidak pernah di atas 1. Batas atas faktor serap 1 **teruji** (Februari).
- Pesanan per bulan kosong (unit per pesanan nol), unit terkirim kanal nol, jumlah jam alat nol, pool tanpa basis: tidak terjadi.
- Kebutuhan beli tidak pernah nol (batas bawah nol tidak teruji).
- Jasa pendukung, garansi, beban penjualan khusus, kanal internal, valas dan bea masuk, biaya masuk dan biaya proses per unit lapis khusus, susut proses: kosong.
- Kompensasi penurunan harga hanya barang menengah Februari; penghapusan hanya barang lambat; uang muka prinsipal pendukung kosong.
- Revolver: penarikan (Jan, Feb) dan pelunasan sebagian (Mar) **teruji**; batas plafon tidak tercapai. Pencairan pinjaman, setoran modal, rugi fiskal awal, PPh 29, PPh tahun berjalan negatif (lantai nol), saldo PPN negatif, pajak tangguhan negatif: tidak teruji. Utang PPh negatif **teruji** (Maret).
- Pembayaran bonus (bulan 12) di luar horizon; batas BPJS Kesehatan tidak mengikat (dasar upah tertinggi 10,5 juta < 12 juta), batas JP mengikat untuk kelompok UMUM.
- Sisa masa saldo awal biaya dibayar di muka kosong. Derivatif, kas dibatasi, selisih kurs, alokasi biaya bersama, HC khusus, semua input skenario L1.17: kosong.
- Tiga baris AKTUAL lapis khusus (`STOK_OPNAME`, `UNIT_FAKTUR`, `RABAT_DITERIMA`) dan cek yang merujuknya: tidak teruji di bulan BP.

## Celah registry baru
- Tidak ada celah baru yang mengubah angka. Pengamatan butir 1 dan 2 di atas melengkapi celah 1 dan 2 CATATAN-PAKET: (a) bobot keluar `muat dan kirim` 0,9 memotong jam awak 10%; (b) `UNIT_PER_PESANAN` dijaga `JIKA`, jadi pesanan kosong tidak memberi galat, tetapi membuat titik antar nol tanpa peringatan.

## Berkas
- `hitung_tangan.py`, `periksa_penulis.py`, `buat_pos_rinci.py`, `buat_mutasi.py` (menulis `MUTASI.csv`), `bukti_mutasi.py`, `KEBIJAKAN-kerangka-asli.md` (salinan kerangka penyiap sebelum ditulis ulang).

## Revisi 10 (R-a03)

### Yang berubah
- K-15b, K-22, K-52, urutan hitung di paragraf pembuka; kalimat keadaan masukan di K-31; O.1 (`JAM_AWAK_UNIT`, `JAM_ORANG`); P(b). K-15a, K-21, K-32, K-33 diperiksa, kalimatnya tetap benar.
- Rumus: pembagi `L3.OPS27.JAM_AWAK_UNIT` dari `JUMLAH_c(L2.E1.UNIT_KANAL[c])` menjadi `JUMLAH_p(L2.E1.UNIT_AKTIVITAS[p,s=muat dan kirim])`.
- POS-RINCI: tidak ada pos diganti; label `JAM_AWAK_UNIT` mengikuti registry.
- MUTASI: tambah `jam awak per unit dibagi unit terkirim bukan unit berbobot muat dan kirim` (kembali ke pembagi lama). Mutasi lama `jam awak per unit lupa jam per trip` tetap terpasang satu kali dan tetap mengubah pos.

### Pemeriksaan
- `hitung_tangan.py` diperbarui dari kalimat K-15b yang baru, lawan `/tmp/s7/f/OPS-27` sesudah revisi: POS-LAPORAN 123 dari 123; POS-RINCI 618 dari 618; TB 336 sel 0 beda; semua baris antara 2.148 sel 0 beda.
- `periksa_penulis.py` tanpa temuan baru. `bukti_mutasi.py`: 25 dari 25 mengubah angka di hitung tangan (bukan di mesin; mandor yang menguji dengan mesin).
- Faktor serap: Januari kini juga dibatasi 1 (utilisasi `muat dan kirim` 0,929; sebelumnya 0,837 sehingga faktor serap 0,984). Batas atas teruji di Januari dan Februari. Catatan lama "Februari sekitar 1,015" menjadi sekitar 1,094 (Januari) dan 1,128 (Februari); Maret 0,895 (sebelumnya 0,806). Mutasi `faktor serap tanpa batas atas satu` kini tertangkap di akun TB `IDLE` 3 sel.
- Utang PPh Maret tetap negatif (sekitar -12,3 juta; catatan lama -10,5 juta).

### Keraguan
- Keraguan 1, bagian "10% hilang": **selesai** oleh revisi ini. Sisanya tetap: satu angka untuk semua produk, dan upah awak hanya mengalir bila `BASIS_UPAH` aktivitas itu = JAM.
- Baru: jam awak di jalan (menyetir) dihitung penuh sebagai jam orang aktivitas gudang `muat dan kirim`, jadi ikut utilisasi aktivitas dan kini menentukan faktor serap biaya tetap gudang. Trip yang lebih panjang membuat gudang tampak lebih terpakai dan beban menganggur turun, padahal kapasitas gudang tidak berubah.
- Baru: bila bobot arus `muat dan kirim` nol sementara trip ada, jam awak per unit nol dan seluruh upah awak hilang tanpa galat (pembaginya dijaga). Tidak terjadi di masukan ini.

### Berkas
- `KEBIJAKAN-sebelum-revisi10.md` = KEBIJAKAN lama (bahan beku OPS-29 adalah salinannya).

## Revisi 11 (R-a02; jenis `kalimat`)

### Yang berubah
- K-27 (klaim saat terima); O.1 (`KLAIM_TERIMA_RP`); O.2 (kalimat pengantar, baris `IDLE`).
- Rumus: `L2.E1.KLAIM_TERIMA_RP` kini unit diklaim × (`HARGA_BELI` dikurangi `BIAYA_PROSES_UNIT`). `BIAYA_PROSES_UNIT` kosong di masukan, jadi nilainya tetap.
- O.2 lama salah sejak awal: menyebut biaya gudang tercatat dua kali lewat biaya layan, padahal `BIAYA_LAYAN` tidak berakun. Selisih TB laba rugi lawan laba hanya sebesar `IDLE`.
- POS-RINCI dan MUTASI tidak diubah. Mutasi "klaim terima tanpa mengurangi biaya proses" sengaja tidak dipasang karena hasilnya sama di masukan ini.

### Pemeriksaan
- `periksa_rev11.py`: `hasil.csv` dan `tb_akhir.csv` sama sebelum dan sesudah revisi; K-27 cocok di semua sel; kontrol TB O.2 terpenuhi di ketiga bulan; 25 dari 25 mutasi terpasang tepat satu kali; 40 pos rinci hidup.
- `hitung_tangan.py` tidak diubah (harga perolehan di sana memang belum memuat biaya proses, jadi sudah sama dengan K-27 yang baru), lawan mesin sesudah revisi: POS-LAPORAN 123 dari 123, POS-RINCI 618 dari 618, TB 336 sel 0 beda.
- `bukti_mutasi.py`: 25 dari 25 mengubah pos di hitung tangan (bukan di mesin).

### Cabang yang tidak teruji
- Biaya proses per unit tidak nol bersama unit diklaim saat terima.

### Keraguan
- Baru: bila biaya proses kelak diisi, biaya proses atas unit yang diklaim tetap dikapitalisasi dan terserap ke biaya rata-rata unit layak, tidak menjadi beban sendiri. Tidak terjadi di masukan ini.

### Rakitan
- Paket ini tidak punya `bangun_kebijakan.py`; KEBIJAKAN.md disunting langsung.
- `KEBIJAKAN-sebelum-revisi11.md` = KEBIJAKAN sesudah revisi 10, sebelum revisi 11.
