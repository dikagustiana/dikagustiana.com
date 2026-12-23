## O. Lapis khusus PRD-06 dan pos engine yang tidak memengaruhi laporan
Analisis per ekor, per kg, dan per ekor-hari di lapis khusus adalah memo atau subtotal ulang: biaya akumulasi per ekor hidup, kg keluaran per ekor masuk kumulatif (egg mass atau bobot panen setelah deplesi), selisih produksi telur terhadap standar strain dan ceknya, konversi pakan per kg telur, harga jual rata-rata per kg, biaya per kg produk, persediaan telur, beban susut telur, bobot panen, konversi pakan per kg hidup, indeks performa (IP, tanpa pengali skala), beban kemitraan, nilai afkir per ekor, biaya per kg keluaran flok, beban pokok total, nilai afkir per kg telur kumulatif, utilisasi per kandang, upah per ekor-hari, overhead per ekor-hari, upah dan overhead per kg, aset biologis, persediaan pakan dan OVK, pendapatan telur dan ayam, pakan per kg, OVK per kg, DOC per kg, deplesi per flok, dan margin per kg. Begitu juga di engine: ekor masuk kumulatif, ekor mati dan culling kumulatif, deplesi kumulatif, bobot hidup masuk, pertambahan bobot, hasil kumulatif, utilisasi per kandang, kebutuhan anak kandang, pakan dipakai dan konversi pakan, pemisahan aset biologis belum menghasilkan dan menghasilkan, nilai tercatat bagian bernilai wajar, porsi ekor dipanen, harga bersih per kg, bagian variabel beban pokok, overhead variabel per flok, dan semua cek (kapasitas kandang, mutasi bahan, mutasi persediaan hasil, alokasi habis, bauran menutup biaya, kecukupan operator, HDP di bawah standar). Pos-pos ini tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.
Beberapa pos memo adalah rasio yang pembaginya nol pada masukan ini (lihat bagian P butir b). Pos seperti itu boleh tidak terhitung; ia tidak dipakai pos laporan mana pun.
Pembanding aktual (pemakaian bahan menurut buku besar, biaya flok menurut kartu biaya dan buku besar, aset biologis menurut buku besar, konversi pakan menurut rekap performa, bobot timbang aktual, populasi hitung fisik, pakan keluar gudang, laporan penutupan flok) kosong pada bulan BP, dan cek yang merujuknya tidak dinilai.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input memo atau aktual (tidak menggerakkan laporan): L3.PRD06.HDP_STD, L2.E4.PAKAI_GL, L2.E4.COGM_KARTU, L2.E4.COGM_GL, L2.E4.BIO_GL, L2.E4.FCR_AKTUAL, L3.PRD06.BOBOT_AKTUAL_G, L3.PRD06.POP_FISIK_FLOK, L3.PRD06.PAKAN_GUDANG, L3.PRD06.LAP_TUTUP_FLOK.

**Akun TB `BIAYA_DISERAP` dan hubungan kontrol TB.** Saldo akun laba rugi di TB = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif.
- Gaji, upah, penyusutan, dan overhead peternakan dicatat penuh di akun menurut sifatnya. Bagian yang dibebankan ke flok masuk aset biologis atau persediaan hasil, lalu menjadi beban pokok. `BIAYA_DISERAP` adalah pengurang beban yang mencegah biaya itu tercatat dua kali.
- Isi per bulan = jumlah atas **semua** flok dari biaya konversi (K-34), yaitu upah langsung per flok (K-33) + overhead per flok (K-32, termasuk bagian mengikuti kegiatan, K-29a). Yang dipakai adalah biaya konversi **seluruhnya**, baik yang dikapitalisasi ke aset biologis maupun yang langsung menjadi biaya telur; porsi dikapitalisasi tidak dikalikan di sini.
- Tidak termasuk: pakan, OVK, dan sekam (K-27); pembelian DOC dan pullet (K-28); biaya kemitraan (K-35b); beban kematian dan amortisasi aset biologis (K-35); penyesuaian nilai wajar (K-35a); beban kapasitas menganggur (K-31).
- Tanda dan saldo: akun ini bersaldo **kredit**, jadi ditulis **negatif**, dan kumulatif sejak Januari. Nilainya mengikuti biaya pemeliharaan bulan itu, bukan penjualan. Selisihnya dengan biaya konversi yang sudah sampai ke beban pokok adalah perubahan biaya konversi di aset biologis dan persediaan hasil.
- Pemeriksaan: isi per bulan juga sama dengan biaya SDM kelompok LANGSUNG + jumlah biaya sembilan pool (K-29, termasuk bagian mengikuti kegiatan) − beban kapasitas menganggur.

Hubungan kontrol TB setiap bulan: jumlah semua akun neraca (aset, liabilitas, ekuitas; saldo laba sudah memuat laba sampai bulan itu) = nol. Jumlah semua akun laba rugi = minus laba bersih kumulatif + saldo akun `IDLE`. `IDLE` (K-31) satu-satunya akun yang masih mencatat ulang biaya tanpa akun lawan: overhead tetap yang tidak terserap sudah tercatat menurut sifat.

---

## P. Anggota dimensi dan pembagi yang bisa nol

**(a) Dimensi, anggota, dan atribut yang dipakai masukan.**

Dimensi engine (lingkup `E4` di `anggota.csv`; daftar ini mengisi L2.E4.KOHORT, L2.E4.KANDANG, L2.E4.PRODUK, L2.E4.KANAL, L2.E4.BAHAN, L2.E4.POOL dan menggantikan daftar di L3.PRD06.KOHORT, L3.PRD06.KANDANG, L3.PRD06.PRODUK, L3.PRD06.KANAL, L3.PRD06.BAHAN). Dimensi engine tidak memakai atribut; penempatan flok di kandang diisi lewat isian teks (K-18), bukan atribut.
- Flok `h`:
  - `flok layer berjalan`: ayam petelur dewasa yang sedang berproduksi; biayanya langsung menjadi biaya telur (porsi dikapitalisasi kosong), aset biologisnya diamortisasi, ekornya diafkir bertahap ke produk `ayam afkir layer`;
  - `flok layer pengganti`: pullet di kandang pullet yang mulai bertelur dan kemudian pindah ke kandang layer; menerima pullet siap bertelur; biayanya dikapitalisasi sebagian menurut fase;
  - `flok broiler mandiri`: broiler di kandang sendiri; DOC masuk tiap bulan, dipanen ke `ayam hidup broiler`; sebagian diukur pada nilai wajar;
  - `flok broiler kemitraan`: broiler di kandang plasma; tanpa penempatan kandang (K-18); perusahaan menanggung DOC, pakan, dan OVK, dan membayar biaya kemitraan per kg hidup (K-35b).
- Kandang `s`: `kandang pullet`, `kandang layer`, `kandang broiler`. Nama ini juga nilai teks isian penempatan (K-18); ejaan harus sama persis.
- Produk `p` (semua dalam kg): `telur grade besar`, `telur grade sedang`, `telur grade kecil`, `telur retak dan reject` (dari bauran grade telur), `ayam hidup broiler` (panen broiler), `ayam afkir layer` (afkir layer). Nama produk telur dan `ayam afkir layer` dirujuk pos memo lapis khusus.
- Kanal `c`: `agen dan pedagang telur`, `ritel modern`, `industri dan horeka`, `pengepul dan rumah potong ayam`.
- Bahan `m`: `pakan pullet`, `pakan layer`, `pakan broiler` (kg; diisi sebagai gram per ekor-hari), `vaksin`, `obat dan vitamin`, `desinfektan dan sanitasi`, `sekam dan litter` (satuan beli masing-masing; diisi per ekor-hari tanpa konversi). Nama bahan pakan dan OVK dirujuk pos memo lapis khusus.
- Pool `g`, **wajib sembilan dan berurutan** seperti tabel K-29: `SDM tidak langsung`, `staf farm`, `penyusutan kandang`, `listrik dan air kandang`, `pemeliharaan kandang`, `sanitasi dan biosekuriti`, `rumah tangga farm`, `laboratorium kesehatan`, `asuransi ternak`. Porsi variabel pool (K-30) diisi menurut nama ini.

Dimensi lapis umum (lingkup `L1`):
- kelompok SDM `k`: `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` (wajib persis; dirujuk rumus engine);
- tujuan `u`: `PABRIK`, `JUAL`, `UMUM` (wajib persis);
- departemen `d`: `keuangan dan umum` (beban umum tunai, K-45);
- aset tetap `a` dengan atribut `L1.11.TUJUAN` (tujuan penyusutan, K-62): `kandang dan instalasi farm` dan `mesin grading telur baru` (PABRIK, masuk pool 3), `kendaraan angkut lama` (JUAL), `peralatan kantor` (UMUM);
- sewa `l` dengan atribut `L1.12.TUJUAN_SEWA`: `lahan kandang sewaan` (PABRIK, penyusutan aset hak gunanya masuk pool 3);
- fasilitas `f` dengan atribut `L1.12.JENIS`: `kredit investasi` (BERJANGKA, K-70), `rekening koran` (REVOLVER, K-71).

**(b) Pembagi yang bisa nol pada masukan ini dan perlakuannya.**

Pembagi yang **dijaga** (bila nol, hasilnya nol; tidak ada galat):
- harga rata-rata bahan (K-27), biaya akumulasi per ekor (K-35), biaya rata-rata per kg produk (K-36b), porsi amortisasi (K-35), bagian mengikuti kegiatan per flok (K-29a), utilisasi per kandang (K-23), dan alokasi pool (K-32: pool tanpa basis masuk beban kapasitas menganggur). Pada masukan ini pembagi K-27, K-35, dan K-36b semuanya tidak nol: setiap bahan punya stok awal, setiap flok punya populasi awal, dan setiap produk mendapat produksi di setiap bulan (produk ayam tanpa stok awal tetap mendapat panen setiap bulan). Kandang pullet di Maret tidak berisi flok (flok pengganti pindah ke kandang layer): ekor-hari terisinya nol, tetapi kapasitasnya tetap ikut pembagi utilisasi rata-rata.
- Pool 8 (keluaran kg) pada Januari: `flok layer pengganti` belum bertelur dan tidak dipanen, sehingga basisnya nol dan tidak mendapat bagian pool 8; jumlah basis atas semua flok tetap tidak nol.

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat; pada masukan ini tidak nol):
- utilisasi kandang normal (K-31);
- jumlah jam orang semua flok (K-33);
- jumlah biaya flok bulan itu semua flok (varians dibagi menurut biaya flok; varians nol di bulan BP, K-36, tetapi pembagian tetap dilakukan).

Pembagi memo yang **nol** pada masukan ini (pos memo bernilai nol atau tidak terhitung; tidak masuk KUNCI): konversi pakan per kg telur dan nilai afkir per kg telur kumulatif untuk flok broiler di setiap bulan dan `flok layer pengganti` di Januari (tanpa telur); konversi pakan per kg hidup dan IP untuk `flok layer berjalan` di Februari dan Maret (pertambahan bobot dipotong nol karena bobot yang keluar lewat kematian dan culling melebihi pertumbuhan); biaya, upah dan overhead, pakan, OVK, dan DOC per kg keluaran untuk `flok layer pengganti` di Januari (keluaran nol).

Saldo awal kuantitas yang dirujuk bulan lalu (L2.E4.UMUR, L2.E4.BOBOT, L2.E4.KG_HIDUP, L2.E4.MASUK_KUM, L2.E4.KELUAR_KUM, L2.E4.HASIL_KG_KUM) sudah diisi; selain umur dan bobot, nilainya hanya memengaruhi pos memo.
