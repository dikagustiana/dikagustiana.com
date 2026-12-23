# CATATAN PENULIS KEBIJAKAN: PRD-71 (engine E2)

Status: usulan. Penulis membaca rumus registry, `masukan/`, dan `CATATAN-PAKET.md`; mesin hitung tidak dijalankan. Registry L1, L2-E2, L2-IF dan akun TB paket ini identik byte per byte dengan PRD-24 (kebijakan E2 yang kuncinya cocok penuh), jadi kalimat lapis umum mengikuti KEBIJAKAN PRD-24. Yang ditulis baru: lapis khusus PRD-71 dan blok engine yang di PRD-24 netral tetapi di sini hidup (rabat dan retur terutang, hak pengembalian, royalti, harga USD, cadangan usang, rework, kapitalisasi pengembangan).

`tertutup/cek_operasi.py` menghitung ulang engine dari masukan **menurut kalimat kebijakan** (volume, alur unit, utilisasi, faktor serap, pendapatan, rabat/retur terutang, royalti, harga dan mutasi bahan, energi, biaya SDM lima kelompok, sepuluh pool, beban menganggur, upah langsung, biaya produk, WIP, barang jadi, afkir, hak pengembalian, usang, pengembangan, memo kurs, `L1.15.PENDAPATAN`, `L1.15.HPP`) lalu membandingkannya dengan keluaran mesin lama di `/tmp/p71` (boleh untuk penulis): **429 sel, 0 beda**. Angka pokok: utilisasi kemas 69,8% / 91,9% / 83,5%; faktor serap Januari 0,8724 (beban menganggur 355,5 juta), Februari–Maret 1; royalti 450,0 / 523,1 / 569,9 juta (minimum mengikat di Januari); amortisasi pengembangan 152,3 / 154,6 / 156,9 juta. Isi akun TB laba rugi di O.2 dicocokkan dengan `/tmp/p71/tb_akhir.csv` Maret (kumulatif): HPP, IDLE, AFKIR, K3_ROYALTI, K18_BEBAN_AMORT_PENGEMBANGAN, K20_BEBAN_HAK_KEMBALI (negatif), BEBAN_NRV (= beban usang), UPAH_HARIAN nol, GA hanya empat akun tidak nol.

## 1. Keraguan dan kemungkinan celah registry

1. **Peta penyajian beban pokok tidak lengkap** (celah 1 CATATAN-PAKET). `FSLI_2` hanya obat sendiri + lisensi; beban pokok jasa maklon, beban usang, dan hak pengembalian tidak punya pos penyajian. Laporan (`L1.15.HPP`) tetap lengkap; hanya memo FSLI yang tidak menjumlah ke beban pokok. Kebijakan menggambarkan FSLI apa adanya (O.1).
2. **Amortisasi pengembangan masuk beban pokok**, padahal `FSLI_13` berlabel beban riset dan pengembangan (celah 2). K-29b dan K-37 menulis tegas: beban pokok. Amortisasi kapitalisasi baru dimulai **bulan kapitalisasi itu sendiri** (mode kohort `GARIS_LURUS`), dan cicilan saldo pembuka memakai `MIN(sisa, cicilan bulan lalu)`. Bila penyusun kunci memulai bulan berikutnya, selisih ±2,3 juta per bulan.
3. **Reject tidak menjadi kerugian produksi abnormal** (celah 3): biaya reject menempel ke biaya per kotak; afkir hanya dari kedaluwarsa. Catatan L3 `REJECT_PS` bertentangan dengan engine; kebijakan mengikuti engine (K-15, K-21a).
4. **Memo selisih kurs memakai harga termasuk bea masuk** (celah 4), dan bea masuk ikut harga bahan sehingga ikut dasar PPN masukan dan utang usaha bahan (K-26, K-81, K-91). Secara pajak bea masuk tidak berPPN masukan dari pemasok; ini pilihan model yang dicatat, bukan dikoreksi.
5. **Kemasan berbasis MASUK** (basis pakai kosong): kemasan ikut input produksi termasuk reject granulasi dan kompresi, dan ikut dikurangi rework. Secara bisnis kemasan semestinya BAGUS dan tanpa rework. Pilihan data; selisihnya kecil (±3% kemasan).
6. **Aset hak pengembalian memakai biaya per kotak bulan berjalan** dan hari retur terutang; bebannya (pemulihan) bisa negatif. Tagihan bruto rabat/retur tidak dicadangkan CKPN dan tidak ber-PPN (K-90, K-95).
7. **Royalti tanpa PPN dan tanpa akrual**: pembayaran ke prinsipal luar negeri lazimnya kena PPN jasa luar (reverse charge) dan PPh 26; model tidak memuatnya. Bagian variabel beban pokok (analisis kontribusi) memakai persen royalti tanpa minimum.
8. **Utilisasi Februari 91,9% di atas normal 80% tanpa shift cadangan**: faktor serap dibatasi 1, tidak ada biaya tambahan. Jam mesin per kotak sama untuk semua produk, sehingga basis jam mesin dan jam orang proporsional sama (lihat mutasi yang dibuang).
9. `PORSI_KARANTINA` dan `FSLI_5/6` hanya penyajian; `FSLI_20` dengan nilai terpulihkan kosong = seluruh nilai buku (pola PRD-61 no. 3), tidak dibukukan.
10. Cek pembanding aktual L3 tidak menjaga status bulan (celah dikenal). `PORSI_INTERNAL_C` tidak dihidupkan (PRD-61 no. 1).
11. Pembagi tanpa penjaga: kapasitas normal, jumlah jam orang, hasil kali (1 − reject), masa amortisasi bila kapitalisasi tidak nol, volume produksi di `HPP_VAR`. Tidak nol di masukan ini.

## 2. Kalimat lapis umum yang diubah

25 nomor bertanda †: 22 nomor PRD-24 (K-01, K-07, K-08, K-44, K-45, K-52, K-56, K-58, K-64, K-65, K-66, K-80, K-81, K-82, K-84, K-85, K-90, K-91, K-95, K-96, K-102, K-103) ditulis ulang untuk paket ini, ditambah **K-09** (kurs bahan aktif; selisih kurs hanya memo), **K-94** (cadangan usang mengurangi persediaan), **K-101** (amortisasi pengembangan masuk penyusutan total).
- K-95/K-96: aset dan liabilitas operasi lain engine kini tidak nol (tagihan bruto, aset hak; utang royalti, liabilitas rabat dan retur).
- K-102/K-103: aset pengembangan di jumlah aset; kapitalisasi keluar di arus kas investasi.
- K-52/K-56/K-58: upah harian nol (basis upah kosong, tanpa shift); K-58 menyebut porsi SDM yang dikapitalisasi.
- K-80/K-81/K-90/K-91: jasa maklon berPPN, tanpa afal, bea masuk di pembelian, kapitalisasi dan royalti di luar dasar PPN.
- K-40 (tanpa †): ditambah "semua produk termasuk jasa maklon". K-50, K-55: hanya penanda dihapus.

## 3. Blok engine

- **Shift tambahan: tidak hidup** (shift cadangan kosong; diuraikan singkat di K-22a).
- **Tarif pool mengikuti kegiatan: hidup** untuk listrik 120.000, air 25.000, pemeliharaan mesin 60.000 per jam mesin (K-29a).
- Hidup: reject per tahap, rework, harga USD, cadangan usang bahan dan barang jadi, penghapusan kedaluwarsa, rabat dan retur terutang + tagihan bruto, hak pengembalian, royalti dengan minimum, kapitalisasi dan amortisasi pengembangan, faktor serap.
- Netral (K-17): garansi, PPnBM, cukai/pita, PPN hasil tembakau, NRV, shift, rute, basis upah dan borongan, basis pakai, titik pakai, afal, klaim, penjualan internal, beban jual khusus.

## 4. Cabang tak teruji oleh masukan ini

- Shift tambahan seluruhnya; rute (tidak lewat); basis upah JAM/BORONG dan tarif borongan khusus; basis pakai BAGUS/PROSES dan titik pakai; afal; klaim; porsi internal.
- Royalti: produk tanpa minimum dengan persen saja (hanya satu produk berroyalti); persen di atas minimum terjadi Februari–Maret, minimum mengikat Januari (keduanya teruji).
- Pengembangan: cicilan saldo pembuka habis (sisa 40 bulan, di luar horizon); masa kosong; kapitalisasi lebih dari 60 bulan.
- Usang dan hak pengembalian: produk tanpa persen (maklon) hanya nol.
- Pool dengan jumlah basis nol; harga rata-rata dan biaya per kotak dengan pembagi nol; pembelian bahan pada batas nol (tidak diperiksa satu per satu).
- Varians produksi (bulan aktual); skenario L1.17.
- Lapis umum: valas pinjaman/sewa/kas, derivatif, kas dibatasi, uang muka, talangan, provisi, pengukuran kembali, setoran modal, rugi fiskal, PPh 29, pelepasan aset, pembayaran bonus (Desember), revolver (tidak pernah ditarik), saldo PPN lebih bayar, pajak tangguhan, alokasi antarentitas.
- Semua cek pembanding aktual L3.

## 5. Mutasi

24 mutasi di `tertutup/MUTASI.csv` (format PRD-01/PRD-24). Semua `lama` ada di rumus dan rumus hasil mutasi terbaca parser (`periksa_penulis.py`). **Uji tangkap belum dijalankan** (butuh kunci; mesin tidak boleh dijalankan penulis). `uji_mutasi_kunci.py` membaca `PRD-71/MUTASI.csv`, jadi mandor perlu menyalinnya dari `tertutup/`.

Semua dipilih karena mengubah angka pada masukan ini. Dibuang dari pola PRD-24: "sisa upah langsung dibagi menurut jam mesin" (jam mesin dan jam orang per kotak sama untuk semua produk, jadi porsinya identik), mutasi shift dan borongan (blok netral), afal, SKU tertahan, sterilisasi, karantina, klaim.

**Kemungkinan hanya tertangkap kunci rinci atau selisih kecil:**
- "beban hak pengembalian bertanda terbalik" (beberapa juta per bulan di beban pokok);
- "rabat terutang memakai hari retur" (aset dan liabilitas modal kerja naik bersama; laba dan kas tidak berubah, tetapi jumlah aset berubah);
- "kapitalisasi tidak keluar di arus kas investasi" (arus investasi dan, lewat dasar PPN masukan engine yang jadi negatif, PPN);
- "target stok bahan memakai bulan berjalan" tidak mengubah Maret; "royalti tanpa minimum" hanya Januari; "royalti dari pendapatan kotor" Februari–Maret.

## 6. Catatan alat

- `bangun_kebijakan.py`: menyusun KEBIJAKAN.md dari `KEBIJAKAN-kerangka-asli.md` + `bagian_BE.md` + `bagian_OP.md`; 51 penggantian, masing-masing kena tepat sekali. Jangan menjalankan `alat/siapkan_backtest.py`.
- `periksa_penulis.py`: 253 id baris Input ada di DAFTAR-INPUT; 13 id saldo awal ada di POS-SALDO; 154 input engine dan lapis khusus semuanya disebut (baris DIMENSI di bagian P); 93 nomor K tanpa rujukan yatim; POS-RINCI 40 baris cocok registry; tidak ada penanda atau nama fungsi rumus di dokumen.
- `cek_operasi.py`: 429 sel, 0 beda terhadap `/tmp/p71`.
- Registry, paket, `masukan/`, mesin, dan `alat/` tidak diubah. Potongan rumus hanya di `tertutup/`.

## Revisi 11

Jenis `tb`: tidak ada angka laporan yang berubah. Dokumen untuk penyusun kunci: `REVISI-11-KEBIJAKAN.md`.

- **Kalimat yang diubah:** K-16, K-29b, K-34, dan O.2 (paragraf pembuka, hubungan kontrol, baris BIAYA_DISERAP, KAPITALISASI_BIAYA, ENERGI). Diubah di `bagian_BE.md` dan `bagian_OP.md`, lalu dirakit ulang dengan `bangun_kebijakan.py` yang tidak diubah.
- **Rakitan:** sebelum disunting, hasil perakit sama byte demi byte dengan `KEBIJAKAN.md`. Perakit hanya membaca `tertutup/` paket ini, jadi tidak ada bahan paket lain yang perlu dibekukan. Dokumen lama: `KEBIJAKAN-sebelum-revisi11.md`.
- **Mutasi:** kini 26 baris, masing-masing terpasang tepat satu kali. Baris 9 (kapitalisasi tidak mengurangi pool SDM tidak langsung) ditulis ulang untuk susunan rumus baru. Ditambah dua: energi tidak masuk biaya konversi diserap, dan kapitalisasi staf pabrik dihitung dari biaya SDM tidak langsung. Mutasi energi mengubah akun BIAYA_DISERAP dan juga biaya produksi, karena keduanya membaca baris yang sama. Perubahan `MUTASI.csv` hanya di `tertutup/`; uji tangkap dengan mesin belum dijalankan (tugas mandor).
- **Pos rinci:** tetap; tidak ada id yang mati.
- **Pemeriksaan (`periksa_rev11.py`):** semua sel lama sama sebelum dan sesudah revisi (batas 0,000001 rupiah, tanpa pengecualian selain baris porsi internal lapis khusus yang dihapus dan selalu kosong). BIAYA_DISERAP, KAPITALISASI_BIAYA, kedua persamaan biaya konversi, jumlah akun neraca, dan jumlah akun laba rugi cocok di ketiga bulan. `periksa_penulis.py` tetap bersih.
- **Batas pemeriksaan:** komponen akun diambil dari baris engine di keluaran mesin, sesuai arahan jenis `tb`; ini bukan hitung tangan penuh.
- **Keraguan:** IDLE masih tanpa akun lawan, menunggu keputusan pemilik. Persamaan biaya konversi belum teruji untuk bulan aktual dengan varians produksi, dan untuk pool tanpa basis alokasi. Porsi penjualan internal di engine tetap kosong, jadi cabangnya tidak teruji.
