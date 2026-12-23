# CATATAN PENULIS KEBIJAKAN: OPS-31 (engine E1)

Status: usulan. Penulis membaca rumus registry; penyusun kunci tidak.

## 1. Keraguan dalam menafsirkan rumus

1. **Engine E1 tidak punya blok shift tambahan.** Tidak ada baris `SHIFT_CADANGAN`, biaya shift, atau pembulatan ke atas di registry-L2-E1. K-22a menyatakannya, syarat skenario nomor 8 kosong, dan MUTASI tidak punya mutasi shift tambahan. Pengganti terdekat: mutasi jam tersedia shift dasar (hari kalender menggantikan hari kerja).
2. **Biaya gudang dan layan seluruhnya menjadi beban pokok bulan itu.** Akibatnya pemisahan variabel dan tetap, faktor serap, beban kapasitas menganggur, dan alokasi antarproduk **tidak mengubah jumlah beban pokok** (alokasi + menganggur selalu sama dengan nilai pool). Kesalahan di rumus itu hanya tertangkap di kunci rinci (`POS-RINCI.csv`: FAKTOR_SERAP, IDLE, OVH_GERAK, OVH_PRODUK, UPAH_PRODUK, BIAYA_LAYAN), tidak di 231-an pos laporan. Mutasi yang hanya tertangkap di rinci: jam tersedia, alokasi bagian bertarif listrik menurut jam orang. Mutasi "bagian bertarif ikut nilai pool" dan "bagian bertarif tidak masuk biaya gudang per produk" mengubah jumlah beban pokok.
3. **Pembagi tanpa penjaga.** Blok pengiriman tidak netral bila kosong: unit per titik antar, titik antar per trip, dan kapasitas muat adalah pembagi, sehingga kosong berarti galat yang merambat ke beban penjualan dan seluruh laporan. Begitu juga pembagi kapasitas tiap aktivitas, kapasitas ruang, kapasitas normal, dan jumlah basis alokasi. Semua ditulis di bagian P ("Pembagi yang wajib tidak nol"). Ini kelemahan registry yang sudah tercatat di MESIN §9.3, bukan diubah di sini.
4. **Dasar PPN masukan memuat seluruh beban penjualan engine**, termasuk biaya saluran (komisi marketplace) dan subsidi ongkos kirim, karena ekspor "bagian tanpa PPN" engine ini nol. Secara pajak komisi platform memang kena PPN, tetapi subsidi ongkir belum tentu. Ditulis apa adanya menurut rumus (K-44, K-81).
5. **Pembelian untuk PPN masukan dan utang usaha adalah nilai bruto**, sebelum rabat, klaim saat terima, dan kompensasi harga. Klaim saat terima dinilai pada harga perolehan penuh (termasuk ongkos masuk). Ditulis apa adanya (K-26, K-27, K-81, K-91).
6. **Piutang klaim prinsipal tanpa PPN**, dan bagian yang tidak tertahan di piutang dianggap diterima tunai (lewat perubahan modal kerja). Saldo dihitung ulang tiap bulan dari hari tagih.
7. **Rabat per prinsipal** dihitung dua kali dengan cara berbeda: per produk (bauran porsi × tarif) untuk persediaan, dan per prinsipal (tarif prinsipal sendiri) untuk klaim terhitung. Jumlah keduanya sama bila porsi per produk berjumlah 1; syarat itu ditulis di K-27.
8. **Persen retur dan potongan dari lapis khusus berlaku untuk semua kanal**, bukan hanya daring atau konsinyasi (pengisinya tanpa selektor kanal). Kebijakan menyuruh mengosongkan sel kanal yang tidak relevan.
9. **Subsidi ongkir** (`L3.OPS31.BEBAN_SALURAN_LAIN`) bertipe RUMUS/MEMO tetapi mengisi sel engine berakun (ARUS). Ditafsirkan: nilainya menjadi beban penjualan khusus.
10. **Uang muka vendor**: isian lewat lapis khusus, saldo awal lewat `saldo_awal.csv` pada id sel engine (`L2.E1.UM_PRINSIPAL`, sesuai POS-SALDO). Belum diuji apakah mesin membaca saldo awal sel yang diisi lewat `masuk_ke` dengan cara itu.
11. **Dimensi lini jasa `v`** tidak punya daftar di lapis khusus. Disarankan satu anggota tanpa isian. Belum diuji apakah daftar kosong juga aman.
12. **Kelompok JUAL**: jumlah orang khusus diisi rumus lapis khusus (SPG); hasilnya bisa pecahan. `L1.9.HC_KHUSUS` kelompok lain tetap boleh diisi langsung menurut registry, tetapi kebijakan menyuruh mengosongkannya.
13. **Utilisasi ruang** memakai stok akhir bulan itu (bukan rata-rata), dan faktor serap memakai yang lebih tinggi antara utilisasi aktivitas dan ruang.
14. `L1.12.SISA_MASA_AWAL` ada di DAFTAR-INPUT tetapi tidak disebut dengan id di bagian lapis umum (juga tidak di dokumen PRD-01). Tidak diubah; di luar tugas.

## 2. Kalimat lapis umum yang diubah

Bertanda `[SESUAIKAN]` (diganti, penanda dihapus): K-01, K-07 (dua butir), K-08, K-40, K-44, K-50, K-52, K-58, K-80, K-81, K-90. K-55 dan K-56 hanya dihapus penandanya (isi tetap berlaku untuk E1).

**Tidak bertanda tetapi diubah karena salah untuk paket ini:**
- Kepala: judul, baris Paket, dan kalimat "sama dengan kebijakan lapis umum" diberi keterangan penyesuaian.
- K-01: "harga bahan" menjadi "harga beli barang dagang".
- K-07 butir "Diindeks inflasi": energi proses dan pool pabrik diganti pool gudang, tarif pool, BBM, dan perawatan armada.
- K-09: kalimat harga USD diberi keterangan tidak ada pembelian valas.
- K-41: ditambah bahwa komisi lapis umum kosong (komisi dihitung engine; catatan registry melarang ganda).
- K-50 baris Input: `L1.9.HC_KHUSUS` diganti pengisi lapis khususnya.
- K-62: tujuan PABRIK tidak lagi "ke persediaan".
- K-66: dasar akrual tanpa energi proses; ditegaskan beban penjualan engine tidak masuk.
- K-81 kalimat "Tidak masuk dasar": ditambah bunga pembiayaan persediaan dan kata "lapis umum" pada komisi.
- K-91: pembelian bahan menjadi pembelian barang dagang bruto.
- K-94: isi persediaan (barang dagang dikurangi penyisihan, yang **tidak** nol).
- K-95: ditambah aset operasi lain engine (piutang prinsipal dan uang muka vendor).
- K-96: liabilitas operasi lain engine tidak nol (utang pembiayaan persediaan).
- K-100: beban keuangan ditambah bunga pembiayaan persediaan.
- K-103: daftar "berada di operasi" ditambah bunga dan perubahan utang pembiayaan persediaan.

Tidak diubah walau istilahnya milik pabrik: K-06 ("varians produksi"), K-101 ("melekat di persediaan"; di E1 tidak ada).

## 3. Bagian engine yang sengaja tidak dijelaskan karena netral

Dinyatakan kosong di K-17: jasa pendukung, garansi dan servis, kanal internal, harga USD dan bea masuk, biaya proses dikapitalisasi, susut penanganan sebelum masuk stok. Rumusnya tidak diuraikan.
Tidak diuraikan karena memo atau analisis (bagian O): titik pesan ulang, hari stok, bagian variabel beban pokok dan analisis titik impas, semua baris CEK, pembanding aktual, dan ekspor engine yang bernilai nol (aset tetap engine, investasi, PPh final, koreksi fiskal, kas dibatasi, bunga dikapitalisasi).

## 4. Catatan alat

- `periksa_penulis.py`: pemeriksaan sendiri (id baris Input ada di DAFTAR-INPUT; semua input engine dan lapis khusus disebut; `lama` mutasi ada di rumus; tidak ada penanda tersisa).
- Tiap rumus hasil mutasi diuji dengan parser `mesin/rumus.py` (hanya parser; mesin hitung tidak dijalankan): semua terbaca.

## Revisi 11 (jenis `kalimat`)

### Yang berubah
- K-27 (klaim saat terima di luar biaya proses sendiri); O: paragraf hubungan kontrol TB (baru). KEBIJAKAN paket ini tidak punya perakit, jadi disunting langsung.
- MUTASI (`tertutup/MUTASI.csv`; salinan di akar paket tidak diubah): dua baris diperbaiki karena rumusnya sudah berubah SEBELUM revisi 11 (penjaga pembagi nol). `trip memakai hitungan yang lebih kecil`: potongan lama tidak ada lagi. `biaya rata-rata dibagi unit dibeli bukan unit layak`: potongan lama muncul dua kali, dan penggantian pertama hanya mengenai penjaga sehingga hasil tidak berubah. Jumlah tetap 20. Belum diuji dengan mesin.
- `periksa_penulis.py` kini membaca `tertutup/MUTASI.csv`.
- `KEBIJAKAN-sebelum-revisi11.md` = KEBIJAKAN lama. Tidak ada angka laporan, akun TB, atau pos rinci yang berubah.

### Pemeriksaan
- `periksa_rev11.py`: `hasil.csv` 3.969 sel dan `tb_akhir.csv` 336 sel, 0 beda; K-27 6 dari 6; kontrol TB 6 dari 6; mutasi 20 dari 20 terpasang tepat satu kali.
- Paket ini tidak punya `hitung_tangan.py`.

### Cabang yang tidak teruji
- Biaya proses sendiri per unit kosong.

### Keraguan
- Kalimat K-15a dan P bahwa pembagi nol memberi galat kira-kira usang: `TRIP`, `DROP`, `UTIL_RUANG`, dan `HPP_UNIT` kini dijaga dan memberi nol. Itu bukan perubahan revisi 11, jadi tidak disentuh. Keraguan 3 di atas ikut usang untuk baris itu.
