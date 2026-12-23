# CATATAN PENULIS KEBIJAKAN OPS-29 (tertutup; boleh memuat potongan rumus)

Ditulis paling akhir. Kebijakan menggambarkan rumus registry apa adanya; keraguan di bawah TIDAK dibetulkan di KEBIJAKAN.md.

## Pemeriksaan sendiri
- `hitung_tangan.py` (dari kalimat KEBIJAKAN + `masukan/`, Fraction; kerangka E1 dan lapis umum dari `OPS-27/tertutup/hitung_tangan.py`; registry L1, L2-E1, L2-IF paket ini identik byte demi byte dengan OPS-27) lawan mesin `/tmp/s7/f/OPS-29` (dibuat mandor; mesin tidak saya jalankan):
  - POS-LAPORAN: 123 dari 123 sel (41 pos × 3 bulan) cocok;
  - POS-RINCI: 40 pos, 615 dari 615 sel cocok;
  - TB: 112 akun × 3 bulan = 336 sel, 0 beda;
  - semua baris antara yang dihitung (2.355 sel, termasuk 19 baris memo lapis khusus) cocok. Perbedaan bentuk saja: sel kosong di mesin (mis. `L2.E1.UM_PRINSIPAL[r=prinsipal obat]`) bernilai nol di hitung tangan (K-04).
- `periksa_penulis.py`: semua id di baris Input ada di DAFTAR-INPUT, semua 135 input engine dan L3 disebut di baris Input, tidak ada sisa `[SESUAIKAN]`, tidak ada fungsi rumus registry di dokumen, 90 K-nn tanpa rujukan yatim, POS-RINCI cocok registry (dimensi, satuan, label), 24 MUTASI terpasang dan terbaca parser.
- `bukti_mutasi.py`: 24 dari 24 mutasi mengubah angka di hitung tangan (bendera yang meniru mutasi). Mandor tetap perlu menjalankan `uji_mutasi_kunci.py OPS-29` dengan mesin setelah kunci ada.
- `bangun_kebijakan.py` membangun KEBIJAKAN.md dari kebijakan OPS-27 dengan penggantian bertanda (tiap teks lama wajib ada tepat satu kali).

## K-nn lapis umum yang diubah (†)
K-01, K-07, K-08, K-09, K-40, K-41, K-43, K-44, K-45, K-50, K-52, K-61, K-62, K-64, K-65, K-66, K-71, K-80, K-81, K-82, K-84, K-85, K-86, K-90, K-91, K-94, K-95, K-96, K-100, K-102 (himpunan sama dengan OPS-27, isi disesuaikan). Isi pokok OPS-29: satuan unit tanpa berat; skenario bahan hanya ke harga faktur neto (bukan angkut masuk); pool listrik dan pemeliharaan alat dasar dari lapis khusus tetap diindeks inflasi; listing 2 juta per bulan kanal apotek; komisi kanal toko obat dihitung engine; ruang pendingin tambahan (AdP Jan–Feb, siap Feb); sewa gudang transit bertujuan PABRIK; revolver dengan saldo pembuka 100 juta: dilunasi sebagian Jan, ditarik Feb, dilunasi sebagian Mar, plafon 1,5 M tidak tercapai; saldo PPN dan utang PPh **bertanda** di liabilitas modal kerja (keduanya positif tiga bulan); CKPN rumah sakit 1%, toko obat 0,5%, apotek kosong. Kerangka penyiap (salinan di `KEBIJAKAN-kerangka-asli.md`) memuat kalimat paket lain; semua diganti.

## Keraguan atas rumus (urut penting)
1. **Pool listrik dan pemeliharaan alat seluruhnya dari baris ruang pendingin.** `L3.OPS29.LISTRIK_RANTAI_DINGIN` → `L2.E1.POOL_LISTRIK_DASAR` dan `L3.OPS29.PEMELIHARAAN_PENDINGIN` → `L2.E1.POOL_PEML_ALAT_DASAR` mengisi seluruh bagian dasar pool (celah 3 CATATAN-PAKET). Listrik gudang biasa dan pemeliharaan rak atau alat angkut tidak punya tempat kecuali digabung ke angka "pendingin". Akibatnya biaya yang berlabel rantai dingin dialokasikan ke semua produk menurut jam alat (produk rantai dingin hanya mendapat porsi jam alatnya), bukan dibebankan ke produk rantai dingin. Kebijakan K-29 menulisnya apa adanya.
2. **`L3.OPS29.HPP_PER_UNIT` tidak sesuai labelnya.** Rumus `JUMLAH_p(L2.E1.HPP_BARANG[p]) / JUMLAH_p(L2.E1.VOL_JUAL_P[p])`: pembilang sudah bersih retur, pembagi unit kotor sebelum retur, dan tidak ada susut, rusak, insentif, maupun pendapatan prinsipal yang disebut label. Masuk POS-RINCI dengan definisi apa adanya (O.1).
3. **Jam awak satu angka untuk semua produk, dan 10% hilang lewat bobot keluar.** `L3.OPS29.JAM_AWAK_UNIT` berdimensi `-` = `JUMLAH_c(L2.E1.TRIP[c] * L3.OPS29.JAM_TRIP[c]) / JUMLAH_c(L2.E1.UNIT_KANAL[c])` mengisi `L2.E1.JAM_ORANG_UNIT[p,s=muat dan kirim]` untuk semua produk (celah 1). Jam orang `muat dan kirim` = unit ditangani × jam per unit dengan unit ditangani = 0,9 × unit terjual, sedangkan pembaginya 1,0 × unit terkirim: jam awak yang dibayar hanya 90% dari Σ trip × jam per trip. Upah awak hanya mengalir bila `BASIS_UPAH` aktivitas itu = JAM (diisi JAM di masukan).
4. **Ukuran drop, kapasitas muat, tarif angkut, dan persen ditolak tanpa baris lapis khusus.** Keempatnya diisi langsung di engine (celah 2). `L3.OPS29.DROP_SIZE` dan `L3.OPS29.PESANAN_PER_FAKTUR` sama-sama `L2.E1.UKURAN_DROP[c]`; `L3.OPS29.VOL_TEREALISASI` dan `L3.OPS29.UNIT_DIAMBIL` sama-sama `L2.E1.UNIT_KANAL[c]` (celah 5). Kapasitas muat tidak pernah menentukan trip (muatan per trip 300/300/320 < 600/900/700), sehingga hanya `CEK_MUATAN` dan memo `UTIL_MUATAN` yang memakainya.
5. **Klaim prinsipal: insentif atas unit diretur, angkut masuk ikut diklaim, penolakan atas rabat.** `L2.E1.INSENTIF_RP = VOL_JUAL_P * INSENTIF_UNIT` memakai unit sebelum retur. Klaim saat terima dinilai `HARGA_BELI` yang memuat `ONGKOS_MASUK` (angkut masuk dibayar perusahaan ikut ditagih ke prinsipal). `KLAIM_DITOLAK = KLAIM_TERHITUNG * TOLAK_PCT` dihitung juga atas rabat (yang sudah menurunkan biaya rata-rata) dan dibebankan ke beban pokok tanpa koreksi persediaan. Piutang prinsipal dihitung dari arus bulan itu × hari tagih, saldo pembuka (65 juta) tidak "ditagih".

Keraguan lain (lebih kecil):
- Pembiayaan persediaan (`L2.E1.SALDO_PEMBIAYAAN`) masuk liabilitas modal kerja; perubahannya arus kas operasi, bukan pendanaan.
- `L3.OPS29.TITIK_PESAN_SKU` = `L2.E1.TITIK_PESAN` = jual × (tunggu + pengaman) ÷ hari kalender, tanpa hari siklus; target stok K-25 memakai siklus. Memo.
- `L3.OPS29.NILAI_BERSIH_TARGET` memakai `L2.E1.HAPUS_PCT[p]` (persen stok per bulan) sebagai risiko per hari tambahan; memo.
- `L3.OPS29.PORSI_UMUR_LAMA` mengisi `USANG_PCT` tanpa batas 1 (nilai 3%–6%).
- Diskon on-faktur hanya lewat `HARGA_LOKAL`; bila kelak `HARGA_USD` diisi, diskon on-faktur tidak mengenai bagian valas.

## Mutasi yang hanya tertangkap kunci TB atau kunci rinci
- `bagian bertarif listrik dibagi ke produk menurut jam orang` (`L2.E1.OVH_GERAK`): pos laporan dan TB tidak berubah (seluruh biaya layan dibebankan bulan itu); tertangkap hanya di POS-RINCI (`OVH_GERAK`, `OVH_PRODUK`).
- `faktor serap tanpa batas atas satu` (`L2.E1.FAKTOR_SERAP`): Januari utilisasi acuan ÷ kapasitas normal ≈ 1,009 dan Februari ≈ 1,052; beban menganggur menjadi negatif tetapi alokasi naik sama besar, beban pokok laporan tidak berubah. Tertangkap di akun TB `IDLE` dan POS-RINCI (`FAKTOR_SERAP`, `IDLE`, `OVH_PRODUK`).
- `bunga pembiayaan persediaan dari saldo akhir bulan itu`: tidak ada pos rinci; tertangkap di laporan dan akun TB `BEBAN_BUNGA_STOK`.

## Cabang tak teruji (masukan ini)
- Engine E1 tidak punya blok shift tambahan; tidak ada cabang shift. Tarif pool mengikuti jam alat **teruji** (listrik, air, pemeliharaan alat).
- Trip sisi muatan (`UNIT_KANAL * PORSI_SENDIRI / KAP_MUAT`) tidak pernah menang di `MAKS`; mutasi pada `KAP_MUAT` atau sisi muatan `TRIP` hanya tertangkap bila mengubah `MAKS`.
- Utilisasi ruang (≈ 0,49 / 0,47 / 0,40) selalu di bawah utilisasi penentu; cabang "ruang menentukan faktor serap" tidak teruji. Utilisasi aktivitas tidak pernah di atas 1. Batas atas faktor serap 1 **teruji** (Jan, Feb); faktor serap di bawah 1 **teruji** (Mar).
- Unit terkirim kanal nol, ukuran drop nol, jumlah jam alat nol, pool tanpa basis, kebutuhan beli nol (batas bawah): tidak terjadi.
- Jasa pendukung, garansi, beban penjualan khusus, kanal internal, valas dan bea masuk, biaya masuk dan biaya proses per unit, susut proses: kosong.
- Diskon on-faktur dan penghapusan kedaluwarsa alat kesehatan kosong; kompensasi penurunan harga hanya obat bebas Februari; uang muka prinsipal obat kosong; retur alasan 3 hanya tiga pasangan.
- Revolver: pelunasan sebagian (Jan, Mar) dan penarikan (Feb) **teruji**; plafon tidak tercapai. Pencairan pinjaman, setoran modal, rugi fiskal awal, PPh 29, PPh tahun berjalan negatif, saldo PPN negatif, utang PPh negatif, pajak tangguhan negatif: tidak teruji.
- Pembayaran bonus (bulan 12) di luar horizon. Sisa masa saldo awal biaya dibayar di muka kosong. Derivatif, kas dibatasi, selisih kurs, alokasi biaya bersama, HC khusus, semua input skenario L1.17: kosong.
- Tiga baris AKTUAL lapis khusus (`STOK_OPNAME`, `UNIT_FAKTUR`, `RABAT_DITERIMA`) dan cek yang merujuknya: tidak teruji di bulan BP.

## Celah registry baru
- Tidak ada celah baru yang mengubah angka. Tambahan atas celah CATATAN-PAKET: (a) bobot keluar `muat dan kirim` 0,9 memotong jam awak 10% (butir 3); (b) baris pendingin menutup seluruh pool listrik dan pemeliharaan alat sehingga biaya rantai dingin tersebar ke semua produk menurut jam alat (butir 1).

## Berkas
- `hitung_tangan.py`, `periksa_penulis.py`, `bangun_kebijakan.py`, `buat_pos_rinci.py`, `buat_mutasi.py` (menulis `MUTASI.csv`), `bukti_mutasi.py`, `KEBIJAKAN-kerangka-asli.md`.

## Revisi 10 (R-a03)

### Yang berubah
- K-15b, K-22, K-52, urutan hitung di paragraf pembuka; kalimat keadaan masukan di K-71; O.1 (`JAM_AWAK_UNIT`, `JAM_ORANG`); P(b). K-15a, K-21, K-32, K-33 diperiksa, kalimatnya tetap benar.
- Rumus: pembagi `L3.OPS29.JAM_AWAK_UNIT` dari `JUMLAH_c(L2.E1.UNIT_KANAL[c])` menjadi `JUMLAH_p(L2.E1.UNIT_AKTIVITAS[p,s=muat dan kirim])`.
- POS-RINCI: tidak ada pos diganti; label `JAM_AWAK_UNIT` mengikuti registry.
- MUTASI: tambah `jam awak per unit dibagi unit terkirim bukan unit berbobot muat dan kirim` (kembali ke pembagi lama). Mutasi lama `jam awak per unit lupa jam per trip` tetap terpasang satu kali dan tetap mengubah pos.

### Pemeriksaan
- `hitung_tangan.py` diperbarui dari kalimat K-15b yang baru, lawan `/tmp/s7/f/OPS-29` sesudah revisi: POS-LAPORAN 123 dari 123; POS-RINCI 615 dari 615; TB 336 sel 0 beda; semua baris antara 2.355 sel 0 beda.
- `periksa_penulis.py` tanpa temuan baru. `bukti_mutasi.py`: 25 dari 25 mengubah angka di hitung tangan (bukan di mesin; mandor yang menguji dengan mesin).
- Utilisasi penentu tetap `ambil dan kemas`; faktor serap dan `IDLE` tidak berubah. Utilisasi `muat dan kirim` juga tidak berubah, karena rasio terbesarnya bukan rasio jam orang.
- K-71: perkiraan revolver di masukan ini menjadi 64 / 502 / 84 juta (sebelumnya 65 / 501 / 85).

### Keraguan
- Keraguan 3, bagian "10% hilang" (juga butir (a) di Celah registry baru): **selesai** oleh revisi ini. Sisanya tetap: satu angka untuk semua produk, dan upah bergantung `BASIS_UPAH` = JAM.
- Baru: jam awak di jalan (menyetir) dihitung penuh sebagai jam orang aktivitas gudang `muat dan kirim`, jadi ikut utilisasi aktivitas dan dasar pembagian pool berbasis jam orang. Di masukan ini tidak menentukan faktor serap, tetapi bisa bila jam per trip naik.
- Baru: bila bobot arus `muat dan kirim` nol sementara trip ada, jam awak per unit nol dan seluruh upah awak hilang tanpa galat (pembaginya dijaga). Tidak terjadi di masukan ini.

### Rakitan
- `bangun_kebijakan.py` kini membaca `BAHAN-KEBIJAKAN-OPS-27-beku.md` (salinan KEBIJAKAN OPS-27 sebelum revisi 10) di folder ini, bukan berkas OPS-27. Sebelum isinya diubah, rakitan dari bahan beku terbukti sama byte demi byte dengan KEBIJAKAN lama (md5 `d012cccf8f0259af50a7dbe1b099811d`).
- `KEBIJAKAN-sebelum-revisi10.md` = KEBIJAKAN OPS-29 lama, bahan untuk perakit OPS-34, OPS-35, dan OPS-36.

## Revisi 11 (R-a02; jenis `kalimat`)

### Yang berubah
- K-27 (klaim saat terima); O.1 (`KLAIM_TERIMA_RP`); O.2 (kalimat pengantar, baris `IDLE`).
- Rumus: `L2.E1.KLAIM_TERIMA_RP` kini unit diklaim × (`HARGA_BELI` dikurangi `BIAYA_PROSES_UNIT`). `BIAYA_PROSES_UNIT` kosong di masukan, jadi nilainya tetap.
- O.2 lama salah sejak awal: menyebut biaya gudang tercatat dua kali lewat biaya layan, padahal `BIAYA_LAYAN` tidak berakun. Selisih TB laba rugi lawan laba hanya sebesar `IDLE`.
- POS-RINCI dan MUTASI tidak diubah. Mutasi "klaim terima tanpa mengurangi biaya proses" sengaja tidak dipasang karena hasilnya sama di masukan ini.

### Pemeriksaan
- `periksa_rev11.py`: `hasil.csv` dan `tb_akhir.csv` sama sebelum dan sesudah revisi; K-27 cocok di semua sel; kontrol TB O.2 terpenuhi di ketiga bulan; 25 dari 25 mutasi terpasang tepat satu kali; 40 pos rinci hidup.
- `hitung_tangan.py` tidak diubah (harga perolehan di sana memang belum memuat biaya proses, jadi sudah sama dengan K-27 yang baru), lawan mesin sesudah revisi: POS-LAPORAN 123 dari 123, POS-RINCI 615 dari 615, TB 336 sel 0 beda.
- `bukti_mutasi.py`: 25 dari 25 mengubah pos di hitung tangan (bukan di mesin).

### Cabang yang tidak teruji
- Biaya proses per unit tidak nol bersama unit diklaim saat terima.

### Keraguan
- Baru: bila biaya proses kelak diisi, biaya proses atas unit yang diklaim tetap dikapitalisasi dan terserap ke biaya rata-rata unit layak, tidak menjadi beban sendiri. Tidak terjadi di masukan ini.

### Rakitan
- Sebelum disunting, perakit dijalankan ke berkas sementara: sama byte demi byte dengan KEBIJAKAN yang ada. Perakit hanya membaca `BAHAN-KEBIJAKAN-OPS-27-beku.md` di folder ini, jadi tidak ada bahan baru yang dibekukan. Perubahan ditulis sebagai blok "revisi 11" di `bangun_kebijakan.py`, lalu KEBIJAKAN dirakit ulang.
- `KEBIJAKAN-sebelum-revisi11.md` = KEBIJAKAN sesudah revisi 10, sebelum revisi 11.
