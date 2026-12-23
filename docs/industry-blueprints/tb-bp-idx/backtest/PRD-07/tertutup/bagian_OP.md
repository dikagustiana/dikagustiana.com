## O. Lapis khusus PRD-07 dan pos engine yang tidak memengaruhi laporan
Analisis per ekor, per kg, dan per ekor-hari di lapis khusus (biaya bakalan per kg hidup masuk, biaya pakan per ekor, biaya ransum per kg bahan kering, biaya pakan per ekor-hari, konversi pakan bahan kering, beban kematian ternak, biaya akumulasi per kg hidup, aset biologis ternak, persediaan pakan dan obat, biaya per liter susu, persediaan susu, berat jual rata-rata, hari pelihara, nilai jual per ekor, biaya akumulasi per ekor, biaya per kg jual, margin per ekor, beban pokok penjualan ternak, pendapatan ternak dan susu, utilisasi pen, upah per ekor-hari, overhead per ekor-hari, upah dan overhead per ekor) adalah memo atau subtotal ulang. Begitu juga di engine: ekor masuk kumulatif, ekor mati dan culling kumulatif, deplesi kumulatif, bobot hidup masuk, pertambahan bobot, hasil berulang kumulatif, utilisasi per pen, kebutuhan anak kandang, pakan dipakai dan konversi pakan, pemisahan aset biologis belum menghasilkan dan menghasilkan, nilai tercatat bagian bernilai wajar, porsi ekor dipanen, harga bersih per kg, bagian variabel beban pokok, overhead variabel per kelompok, dan semua cek (kapasitas pen, mutasi bahan, mutasi persediaan hasil, alokasi habis, bauran menutup biaya, kecukupan operator). Pos-pos ini tidak masuk KUNCI.
Beberapa pos memo adalah rasio yang pembaginya bisa nol (mis. konversi pakan kelompok yang bobotnya tidak bertambah, deplesi kumulatif kelompok tanpa ekor masuk kumulatif, biaya bakalan per kg pada bulan tanpa ekor masuk). Pos seperti itu boleh tidak terhitung; ia tidak dipakai pos laporan mana pun.
Pembanding aktual (pemakaian bahan menurut buku besar, biaya kelompok menurut kartu biaya dan buku besar, aset biologis menurut buku besar, konversi pakan menurut rekap performa, ransum dikirim ke pen, ekor hitung fisik, biaya akumulasi menurut register kelompok) kosong pada bulan BP, dan cek yang merujuknya tidak dinilai.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L2.E4.PAKAI_GL, L2.E4.COGM_KARTU, L2.E4.COGM_GL, L2.E4.BIO_GL, L2.E4.FCR_AKTUAL, L3.PRD07.PAKAN_GUDANG, L3.PRD07.EKOR_FISIK, L3.PRD07.REG_BIO_KELOMPOK.

**Akun TB `BIAYA_DISERAP` dan hubungan kontrol TB.** Saldo akun laba rugi di TB = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif.
- Gaji, upah, penyusutan, dan overhead peternakan dicatat penuh di akun menurut sifatnya. Bagian yang dibebankan ke kelompok masuk aset biologis atau persediaan hasil, lalu menjadi beban pokok. `BIAYA_DISERAP` adalah pengurang beban yang mencegah biaya itu tercatat dua kali.
- Isi per bulan = jumlah atas **semua** kelompok dari biaya konversi (K-34), yaitu upah langsung per kelompok (K-33) + overhead per kelompok (K-32, termasuk bagian mengikuti kegiatan, K-29a). Yang dipakai adalah biaya konversi **seluruhnya**, baik yang dikapitalisasi ke aset biologis maupun yang langsung menjadi biaya hasil; porsi dikapitalisasi tidak dikalikan di sini.
- Tidak termasuk: pakan, obat, dan bahan pemeliharaan (K-27); pembelian ternak (K-28); biaya kemitraan (K-35b); beban kematian dan amortisasi aset biologis (K-35); penyesuaian nilai wajar (K-35a); beban kapasitas menganggur (K-31).
- Tanda dan saldo: akun ini bersaldo **kredit**, jadi ditulis **negatif**, dan kumulatif sejak Januari. Nilainya mengikuti biaya pemeliharaan bulan itu, bukan penjualan. Selisihnya dengan biaya konversi yang sudah sampai ke beban pokok adalah perubahan biaya konversi di aset biologis dan persediaan hasil.
- Pemeriksaan: isi per bulan juga sama dengan biaya SDM kelompok LANGSUNG + jumlah biaya sembilan pool (K-29, termasuk bagian mengikuti kegiatan) − beban kapasitas menganggur.

Hubungan kontrol TB setiap bulan: jumlah semua akun neraca (aset, liabilitas, ekuitas; saldo laba sudah memuat laba sampai bulan itu) = nol. Jumlah semua akun laba rugi = minus laba bersih kumulatif + saldo akun `IDLE`. `IDLE` (K-31) satu-satunya akun yang masih mencatat ulang biaya tanpa akun lawan: overhead tetap yang tidak terserap sudah tercatat menurut sifat.

---

## P. Anggota dimensi dan syarat skenario

**Anggota dimensi engine** (ditulis di `anggota.csv` dengan lingkup `E4`; daftar ini mengisi L2.E4.KOHORT, L2.E4.KANDANG, L2.E4.PRODUK, L2.E4.KANAL, L2.E4.BAHAN, L2.E4.POOL dan menggantikan daftar di L3.PRD07.KOHORT, L3.PRD07.KANDANG, L3.PRD07.PRODUK, L3.PRD07.KANAL, L3.PRD07.BAHAN). Nama berikut **wajib persis** kecuali kanal:
- kelompok `h`, berurutan: `kelompok penggemukan sapi`, `kelompok induk perah`, `kelompok kambing dan domba`. Nama `kelompok induk perah` dirujuk rumus harga jual (K-11);
- pen `s`: `pen penggemukan`, `kandang induk perah`, `kandang kambing dan domba`. Nama ini juga nilai teks isian penempatan (K-18);
- produk `p`: `ternak hidup jual`, `karkas dan daging`, `susu segar mutu baik`, `susu segar mutu standar`. Nama `karkas dan daging` dirujuk rumus susut pengolahan (K-36a);
- bahan `m`: `hijauan`, `konsentrat`, `silase`, `mineral dan premiks`, `obat dan vitamin`, `vaksin`, `alas kandang`;
- kanal `c` (nama bebas, generik; anjuran): `pedagang ternak dan jagal`, `rumah potong dan pengolah daging`, `pengolah susu dan koperasi`, `ritel dan horeka`;
- pool `g`, **wajib sembilan dan berurutan** seperti tabel K-29: `SDM tidak langsung`, `staf farm`, `penyusutan kandang`, `listrik dan air kandang`, `pemeliharaan kandang`, `sanitasi dan biosekuriti`, `rumah tangga farm`, `laboratorium kesehatan`, `asuransi ternak`. Porsi variabel pool (K-30) diisi menurut nama ini.

**Nama yang wajib persis di lapis umum** (dirujuk rumus engine; lingkup `L1`):
- kelompok SDM `k`: `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM`;
- tujuan `u`: `PABRIK`, `JUAL`, `UMUM`.

Dimensi lapis umum lain mengikuti pola `PRD-03/masukan/anggota.csv`.

**Pembagi yang wajib tidak nol** (bila nol, mesin memberi galat, bukan nol):
- berat per liter susu `kelompok induk perah` di setiap bulan (K-11);
- kapasitas ekor-hari tiap pen: jumlah pen dan kapasitas per pen tidak nol, hari kosong di bawah hari kalender (K-23);
- stok awal + unit dibeli tiap bahan di setiap bulan, juga bahan yang tidak dipakai (K-27);
- utilisasi kandang normal (K-31);
- jumlah atas semua kelompok dari: jam orang, ekor-hari terisi, luas pen, dan keluaran dalam kg, di setiap bulan (K-32, K-33); jadi harus ada susu atau panen di setiap bulan;
- populasi akhir bulan lalu + ekor masuk tiap kelompok di setiap bulan (K-35): tidak ada kelompok yang kosong, dan tidak ada kelompok yang dipanen habis sebelum bulan terakhir;
- stok kg akhir bulan lalu + produk jadi tiap produk di setiap bulan (K-36b): setiap produk mendapat produksi di setiap bulan.

Saldo awal ekor masuk kumulatif per kelompok (L2.E4.MASUK_KUM) diisi tidak nol supaya pos memo deplesi terhitung; nilainya tidak memengaruhi laporan.

**Syarat skenario** (supaya kunci menguji semua kebijakan di atas):
1. Tiga bulan, Januari sampai Maret 2027, semua berstatus BP. Tiga kelompok, tiga pen, empat produk, paling sedikit dua kanal (anjuran empat), tujuh bahan, sembilan pool.
2. Semua kelompok punya populasi awal, umur awal, bobot awal, dan saldo biaya akumulasi awal. Mortalitas bulanan dan culling tidak nol di semua kelompok.
3. `kelompok penggemukan sapi` menerima ekor masuk di **satu atau dua** bulan (tidak di ketiga bulan), dengan persen mati saat tiba, susut perjalanan, dosis karantina, harga bakalan, dan pertambahan bobot harian tidak nol, serta porsi bulan di antara 0 dan 1 (bukan 0 dan bukan 1). `kelompok induk perah` **tidak** menerima ekor masuk sepanjang horizon. Dengan begitu kedua keadaan K-21 teruji.
4. Panen: porsi ekor dijual selalu di bawah 1; berbeda antarbulan; paling sedikit satu kelompok tidak panen di paling sedikit satu bulan; di setiap bulan kedua produk ternak (`ternak hidup jual` dan `karkas dan daging`) mendapat produksi. `kelompok induk perah` punya afkir (porsi dijual kecil) di paling sedikit satu bulan. Persentase karkas di bawah 1.
5. Susu: `kelompok induk perah` punya porsi laktasi di antara 0 dan 1, liter per ekor per hari, berat per liter **tidak sama dengan 1**, bauran mutu ke dua produk susu berjumlah 1, porsi biaya dikapitalisasi kosong, dan umur afkir yang membuat sisa hari produksi lebih panjang daripada satu bulan. `kelompok kambing dan domba` punya porsi biaya dikapitalisasi **di antara 0 dan 1**, hasil susu (porsi laktasi dan liter tidak nol), bauran mutu berjumlah 1, dan umur afkir. `kelompok penggemukan sapi`: porsi dikapitalisasi 1, tanpa susu.
6. Penempatan pen diisi untuk setiap kelompok di setiap bulan, dan paling sedikit satu kelompok pindah pen pada satu bulan. Faktor serap di bawah 1 di paling sedikit satu bulan (beban kapasitas menganggur tidak nol) dan terpotong menjadi 1 di paling sedikit satu bulan lain (utilisasi kandang normal boleh berbeda antarbulan).
7. Jam orang: hari libur tidak nol; jam orang per ekor-hari berbeda antarkelompok; jam kurang positif di paling sedikit satu pen pada satu bulan dan nol di paling sedikit satu pen pada bulan yang sama. Tarif jam harian tidak nol; upah borongan per ekor-hari tidak nol di paling sedikit satu pen dan kosong di paling sedikit satu pen.
8. Bahan: setiap kelompok punya ransum (konsumsi bahan kering, porsi ransum berjumlah 1, kg segar per kg bahan kering tidak sama dengan 1 untuk paling sedikit dua bahan) dan pemakaian obat per ekor-hari. Selisih pemakaian tidak nol di paling sedikit dua bahan. Hari stok tidak nol. Pemakaian berbeda antarbulan (supaya "bulan berikut" berbeda dari "bulan itu"). Paling sedikit satu bahan punya stok awal yang cukup besar sehingga unit dibeli Januari nol; bahan lain dibeli setiap bulan.
9. Pool: semua dasar tidak nol. Tarif pool 4 (listrik dan air kandang) diisi di ketiga bulan; tarif pool 6 (sanitasi) diisi di sebagian bulan saja dan kosong di paling sedikit satu bulan. Porsi variabel diisi untuk pool 1, 4, dan 6 dan kosong untuk pool lain. Luas pen berbeda antarkelompok.
10. Nilai wajar: paling sedikit satu kelompok yang punya panen memakai porsi nilai wajar tidak nol, dengan harga wajar dan persen biaya menjual tidak nol dan saldo awal penyesuaian tidak nol; `kelompok induk perah` porsi nilai wajar kosong.
11. Kemitraan: tarif kemitraan tidak nol pada satu kelompok yang punya panen; hari pembayaran plasma dan saldo awal utang plasma tidak nol.
12. Persediaan hasil: hari stok tidak nol untuk semua produk; persen susut persediaan tidak nol di paling sedikit satu produk yang punya stok awal; stok kg awal dan saldo Rp awal tidak nol di paling sedikit dua produk dan konsisten (biaya per kg awal wajar). Volume jual positif untuk setiap produk di setiap bulan.
13. Penjualan: porsi kanal tiap produk berjumlah 1; potongan, klaim, dan retur tidak nol, dan ketiganya tidak nol bersama di paling sedikit satu sel produk × kanal. Porsi ekor culling dijual dan harga afkir tidak nol di paling sedikit satu kelompok.
14. Beban penjualan: ongkos kirim per kg, komisi, dan beban penjualan khusus engine masing-masing tidak nol di paling sedikit satu kanal.
15. Inflasi dan kenaikan upah tidak nol di paling sedikit satu bulan (K-07), supaya pos yang diindeks berbeda dari yang tidak.
16. Engine ini tidak punya shift tambahan (K-22a); tidak ada syarat shift.
17. Porsi biaya bersama engine = 1. Blok K-17 kosong. Semua input skenario (L1.17) kosong. Jumlah orang khusus (L1.9.HC_KHUSUS) kosong.
18. Neraca pembuka seimbang, termasuk aset biologis (biaya akumulasi dan penyesuaian nilai wajar), persediaan bahan, persediaan hasil, dan utang plasma; saldo awal Rp dan unit persediaan konsisten.
