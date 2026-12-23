# CATATAN PENULIS KEBIJAKAN: PRD-65 (engine E3, pabrik minuman beralkohol)

Status: usulan. Penulis membaca rumus registry (dibangun ulang 20 Des 2026), `mesin/MESIN.md`, `CATATAN-PAKET.md`, `masukan/`, dan keluaran mesin lama di `/tmp/p65/` (dibuat penyiap 19 Des sesudah pencabutan pengganjal; mesin **tidak** dijalankan penulis). Registry L1, L2-E3, dan L2-IF paket ini identik byte demi byte dengan PRD-11 (kuncinya cocok penuh), jadi bagian A dan F–N mengikuti `PRD-11/KEBIJAKAN.md`; B–E, O, dan P ditulis ulang untuk lapis khusus PRD-65 (cukai dan pita, NRV, kemasan beredar, impor dengan kurs).

Registry 20 Des: jumlah baris sama, dan semua rumus pembagi yang disebut "tanpa penjaga" di P(b) dibaca ulang dan masih tanpa penjaga (`FAKTOR_SERAP` atas kapasitas normal, `UPAH_PRODUK` atas jumlah jam orang, `INPUT_RANTAI` atas hasil kali rendemen hilir, hari kalender; juga memo `HPP_VAR` atas volume produksi). Pembagi yang dijaga (harga rata-rata, pita rata-rata, cukai melekat rata-rata, nilai buku kemasan, alokasi pool, memo per botol, porsi WIP) ditulis "nol bila pembagi nol".

Pemeriksaan sendiri:
- `hitung_tangan.py /tmp/p65`: menghitung pos engine dan lapis khusus dengan cara yang tertulis di B–E langsung dari `masukan/` (biaya SDM per kelompok dan penyusutan PABRIK diambil dari keluaran lama). **654 dari 654 sel cocok** (semua 37 pos rinci engine dan 3 pos rinci lapis khusus, ditambah stok barang jadi, utilisasi per tahap, pita, cadangan, kemasan, memo per botol, porsi WIP, memo selisih kurs; tiga bulan).
- Isi akun TB di O.2 dan O.2b dicocokkan ke `tb_akhir.csv` lama untuk 27 akun (termasuk semua akun K18_, BEBAN_NRV, PENYISIHAN_PERS, PERS_JADI = barang jadi + cukai melekat, UTANG_PPN dan UTANG_PPH bruto, SALDO_LABA): semua cocok.
- Interaksi lapis umum dicocokkan ke keluaran lama: penyusutan total memuat penyusutan dan penghapusan kemasan; lain-lain memuat jaminan hangus; beban keuangan memuat biaya jaminan cukai; PPN masukan memuat pembelian kemasan; arus investasi mengurangi pembelian kemasan. Semua cocok.
- `periksa_penulis.py`: semua id ada di DAFTAR-INPUT/POS-SALDO/POS-RINCI dan registry; semua 172 input engine dan lapis khusus disebut di baris Input; tanpa sisa penanda; tanpa fungsi rumus; semua rujukan K-nn terdefinisi (93 K); POS-RINCI cocok registry; 28 mutasi terbaca parser.

## 1. Keraguan dan kemungkinan celah registry

1. **Biaya per botol, laba kotor per botol, dan uji NRV tidak memuat cukai lunas saat keluar** (celah 4 CATATAN-PAKET, kini berdampak penuh untuk bir karena porsi 1). Laporan tetap benar; yang menyimpang memo margin bir (terlalu tinggi ±9.300/botol) dan uji NRV bir (NRV 9.000 dibanding biaya tanpa cukai). Kebijakan menulisnya apa adanya (K-19, O.1).
2. **Susut penguapan "per bulan pematangan" tidak dikalikan lama pematangan** (celah 2). Spirit 30 hari dan bir 14 hari kena satu angka per produk. Ditulis apa adanya (K-21).
3. **Bea dan angkut sebagai pembagi** (celah 7): (1 − 10%) membuat tambahan 11,1%, bukan 10%. Ditulis apa adanya (K-25).
4. **Kemasan keluar memakai penjualan semua produk** (celah 5): anggur dan spirit ikut "mengeluarkan" botol beredar, krat, dan keg. Koefisien rata-rata. Ditulis apa adanya (K-19a).
5. **Refund cukai barang musnah tanpa piutang**: saldo cukai melekat berkurang penuh, beban hanya (1 − refund); bagian refund menjadi kas masuk bulan itu lewat perubahan persediaan. Waktu kas refund mungkin terlalu cepat. Ditulis apa adanya (K-18a).
6. **WIP berumur panjang dihitung ulang dari biaya produksi bulan itu** (celah 3): hari WIP 26–49 hari membuat biaya selesai bergejolak saat produksi berubah. Ditulis apa adanya (K-34).
7. **Satuan produk ikutan per setara botol dan resep dibagi yield sementara unit masuk sudah dibesarkan rendemen fermentasi** (celah 6): kemungkinan susut fermentasi terhitung dua kali di pemakaian bahan. Ditulis apa adanya (K-15, K-23a, K-24).
8. **Selisih pakai bahan diterapkan di bulan BP** (bukan varians aktual): pemakaian standar dinaikkan 0,5–2%. Ditulis tegas di K-24 karena mudah terlewat.
9. **Utang cukai dihitung ulang dari arus bulan itu × hari tunda ÷ hari kalender**, bukan saldo awal + timbul − bayar. Untuk anggur dan spirit 60 hari tunda, saldo = 80% × 60/31 × cukai timbul sebulan (hampir dua bulan), konsisten dengan pola hari. Biaya jaminan memakai saldo akhir, bukan rata-rata.
10. **Pita bir nol**: penjaga baru `PITA_RATA` (pembagi nol → nol) bekerja; tanpa isian pita bir semua baris pita bir nol. Bila porsi lunas keluar bir diubah ke < 1, pita bir mulai dari stok nol.
11. **Memo selisih kurs bahan impor** memakai unit dibeli × (kurs bulan − kurs pencatatan 16.000), tetapi tidak dibukukan; selisih kurs lapis umum nol. Memo saja.
12. **Selisih opname cairan** di bulan BP bernilai minus liter buku (aktual kosong dibaca nol), bukan nol. Memo saja; tidak masuk POS-RINCI.
13. **Uji mutasi membaca `MUTASI.csv` di akar paket**, bukan `tertutup/MUTASI.csv`. Sesuai kartu, mutasi hanya ditulis di `tertutup/`; mandor perlu menyalinnya ke `backtest/PRD-65/MUTASI.csv` sebelum menjalankan `uji_mutasi_kunci.py`.

## 2. Kalimat lapis umum yang diubah (bertanda †)
Isi baru khusus paket: K-01 (botol, setara botol, lembar pita, buah kemasan), K-07 (tanpa borongan dan shift; daftar tidak diindeks memuat kurs, tarif cukai, NRV, kemasan), K-08 (harga bahan sesudah kurs dan bea; cukai, NRV, kemasan tanpa skenario), K-09 (kurs dipakai harga impor), K-40 (botol), K-52 (satu tahap JAM, tanpa BORONG dan shift), K-66 (tebus pita, cukai, kemasan di luar akrual), K-80 (porsi kena PPN 1; cukai tidak menambah dasar), K-81 (pembelian kemasan beredar masuk dasar PPN masukan), K-82 (PPN kurang bayar ketiga bulan), K-92 (kemasan, pita, cukai tanpa utang lain-lain), K-94 (pita, cukai melekat, cadangan NRV), K-96 (utang cukai dan jaminan kemasan), K-100 (jaminan hangus di lain-lain, biaya jaminan cukai di beban keuangan), K-101 (penyusutan dan penghapusan kemasan), K-102 (kemasan beredar neto), K-103 (pita, cukai, jaminan di modal kerja; pembelian kemasan di investasi). Tetap seperti PRD-11 tetapi bertanda: K-44, K-45, K-56, K-64, K-65, K-84, K-85, K-90, K-95. K-50 dan K-86 hanya ganti kode paket (oleh penyiap).

## 3. Blok engine: hidup, netral, memo
- Hidup dan disentuh masukan: penjualan dengan potongan per kanal dan retur; dua produk ikutan dari fermentasi dengan saldo awal; alur tiga tahap; jam mesin, jam orang, utilisasi (penentu pembotolan); pool sepuluh dengan tarif tiga pool SEMI; faktor serap dan kapasitas menganggur (Januari); bahan lokal dan impor dengan kurs dan bea, selisih pakai; energi uap dan listrik; upah JAM (pembotolan) dan BULANAN; WIP; barang jadi dengan afkir; cukai lewat pita (anggur, spirit) dan lunas saat keluar (bir), penundaan, jaminan, refund; cadangan NRV (anggur Februari, dibalik Maret); kemasan beredar tiga jenis dengan jaminan.
- Netral (input kosong): kontrak menurut progres, royalti, pajak rokok, PPN hasil tembakau, aset dan provisi engine, shift tambahan, borongan, tarif borongan per produk, rework, produk tidak lewat tahap, penjualan internal, beban penjualan khusus, klaim.
- Memo: lihat O.1.

## 4. Mutasi (`tertutup/MUTASI.csv`, 28 baris)
Semua dipilih supaya mengubah angka pada masukan yang ada; mutasi shift PRD-11 dibuang (shift tidak dipakai). Mutasi baru: blok cukai (pita rusak, target pita, refund, porsi tunda, pembagi 12 biaya jaminan, cukai keluar di beban pokok, tarif tanpa isi liter), NRV (tanpa cukai melekat), kemasan (penyusutan dari kemasan kembali, hilang dari kemasan keluar, jaminan tanpa hilang, jaminan hangus bukan pendapatan, kemasan keluar dari produksi), bahan (tanpa bea, tanpa kurs, porsi buah tanpa malt), lapis khusus (rendemen pematangan tanpa susut, hari WIP tanpa siap botol), retur sebelum potongan.
Perkiraan tangkapan (belum diuji jalan karena mesin tidak dijalankan penulis): semua mengubah pendapatan, biaya produk, persediaan, beban pokok, utang cukai, kemasan, atau laba, jadi diperkirakan tertangkap pos laporan. Yang dampak laporannya paling kecil dan mungkin hanya tertangkap kunci rinci: "upah langsung dibagi menurut jam mesin" (memindah upah antarproduk; laporan berubah hanya lewat beda stok akhir; tertangkap `UPAH_PRODUK`), "target stok pita memakai bulan berjalan" (hanya lembar ditebus dan saldo pita; tertangkap `PITA_TEBUS_UNIT`, `PITA_SALDO`, dan lewat utang cukai), dan "biaya jaminan cukai tidak dibagi dua belas" (hanya beban keuangan; tertangkap `BEBAN_JAMINAN_CUKAI`).

## 5. Cabang tak teruji oleh masukan ini
- Cukai: porsi lunas keluar campuran (0 < porsi < 1); pita rusak dan hari pita bir; pajak rokok dan utang pajak rokok; PPN hasil tembakau; refund spirit; afkir spirit; stok pita yang cukup sehingga tebus minimal nol; cukai melekat rata-rata dengan pembagi nol.
- NRV: cadangan untuk bir dan spirit; NRV kosong (cadangan nol); cadangan yang dibalik sebagian.
- Kemasan: harga atau putaran kosong; kemasan dimiliki + dibeli = 0; pembelian dengan harga berubah per bulan.
- Shift tambahan seluruhnya; borongan dan tarif borongan per produk; tahap BORONG.
- Pool dengan jumlah basis nol ke kapasitas menganggur; tarif pool kosong.
- Batas minimal nol pada volume produksi, pembelian bahan, dan produk ikutan terjual (semua positif); pembagi rata-rata nol untuk bahan, produk ikutan, barang jadi; yield nol; (1 − bea) = 0; rendemen kosong (dianggap 1); produk tidak lewat tahap; rework.
- Revaluasi valas pinjaman, sewa, kas (porsi valas kosong; kurs berubah tetapi selisih kurs nol).
- Rekening koran: hanya pelunasan penuh di Januari; penarikan dan batas plafon tidak teruji.
- Bonus dibayar (di luar horizon); THR dibayar Maret teruji.
- PPN lebih bayar, PPh badan lebih bayar, penghasilan kena pajak negatif, rugi fiskal awal, PPh 29, pajak tangguhan, PPh final tidak teruji.
- Sisa masa saldo awal biaya dibayar di muka; komisi kanal pengecer; uang muka; talangan; provisi umum; derivatif; setoran modal; pencairan pinjaman; pengukuran kembali imbalan kerja; biaya bersama antarentitas; aset yang umurnya habis dalam horizon.
- Semua skenario L1.17; porsi biaya bersama selain 1; penjualan internal.
- Semua pembanding aktual dan cek yang merujuknya (bulan BP).

## 6. Alat (semua di `tertutup/`)
- `bangun_kebijakan.py`: menyusun `KEBIJAKAN.md` dari `KEBIJAKAN-kerangka-asli.md` + `bagian_BE.md` + `bagian_OP.md` (tiap penggantian tepat sekali).
- `bangun_pos_rinci.py`: menulis `POS-RINCI.csv` (40 baris) dengan label, dimensi, dan satuan disalin dari registry.
- `tulis_mutasi.py`: menulis `MUTASI.csv`.
- `periksa_penulis.py`: pemeriksaan id, penanda, fungsi rumus, rujukan K-nn, POS-RINCI, MUTASI.
- `hitung_tangan.py <folder keluaran>`: hitung tangan engine menurut kebijakan, dibandingkan dengan keluaran mesin lama. Tidak boleh dipakai penyusun kunci (memakai keluaran mesin).

## Revisi 11 (22 Des 2026)

**Yang mengenai paket ini:** jenis `tb`. Registry dibandingkan dengan versi sebelum revisi (arsip kerja 10): hanya engine E3 dan daftar akun yang berbeda; lapis umum, antarmuka, dan lapis khusus sama.
- Akun `BIAYA_DISERAP` lewat baris baru `L2.E3.BIAYA_KONVERSI`; `L2.E3.BIAYA_PROD` kini membaca baris itu, nilainya sama.
- Blok hak ambil-atau-bayar bahan (empat baris baru, dua akun baru), kosong. `IF_HPP`, `IF_ASET_OPS_LAIN`, dan `IF_DASAR_PPN_MASUKAN` ditambah suku yang nol di sini.

**Dokumen yang berubah:** K-17, K-34, K-95, dan O.2 (pembuka, baris `BIAYA_DISERAP`, kalimat dua akun nol, Kontrol TB).  Potongan di `tertutup/` disunting lalu dirakit ulang; rakitan sebelum disunting sama byte demi byte dengan KEBIJAKAN lama, yang disimpan di `KEBIJAKAN-sebelum-revisi11.md`. Perakit tidak membaca paket lain.

**Pemeriksaan (`periksa_rev11.py`, tanpa menjalankan mesin):**
- Sel lama sama: 5562 dari 5562 di `hasil.csv`, 366 dari 366 di `tb_akhir.csv`.
- `BIAYA_DISERAP` cocok 3 dari 3 bulan dengan dua cara: dari komponen per produk, dan dari biaya menurut sifat dikurangi kapasitas menganggur.
- Jumlah akun neraca nol, dan akun laba rugi + laba bersih kumulatif = `IDLE`, masing-masing 3 dari 3.

**Mutasi:** 29 baris, semua terpasang tepat satu kali. Ditambah satu: "biaya konversi diserap tanpa energi proses". Mutasi ini juga mengubah biaya produksi, karena `BIAYA_PROD` membaca baris yang sama; belum diuji dengan mesin. `POS-RINCI.csv` tetap (tidak ada id yang mati).

**Keraguan:**
- `IDLE` masih tercatat dua kali di TB; menunggu keputusan pemilik tentang akun lawannya.
- Pembayaran hak ambil-atau-bayar masuk dasar PPN masukan saat dibayar. Perlakuan pajaknya belum diputuskan dan tidak teruji di paket ini.
