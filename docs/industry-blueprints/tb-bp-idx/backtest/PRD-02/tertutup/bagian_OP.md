## O. Pos memo lapis khusus PRD-02 yang tidak memengaruhi laporan

Pos di bagian ini tidak masuk laporan keuangan. Tiga di antaranya ada di `POS-RINCI.csv` (kemasan primer per kg, harga jual bersih per pak, biaya per pak); sisanya tidak masuk kunci.

**K-110 Konversi per pak.** Angka per pak = angka per kg × berat per pak (gram) ÷ 1.000. Berat per pak diisi per produk.
Input: L3.PRD02.BERAT_PAK.

**K-111 Analisis per pak (Rp per pak), per produk per bulan.**
- Harga jual bersih per pak = harga bersih per kg (K-14) × berat per pak ÷ 1.000.
- Biaya per pak = biaya rata-rata per kg barang jadi bulan itu (K-35) × berat per pak ÷ 1.000.
- Margin per pak = harga jual bersih per pak − biaya per pak.
- Bahan per pak = (jumlah biaya bahan produk itu ÷ volume produksi) × berat ÷ 1.000.
- Energi per pak, upah per pak, overhead per pak = (energi proses, upah langsung, atau overhead per produk termasuk bagian mengikuti kegiatan) ÷ volume produksi × berat ÷ 1.000.
- Kemasan per pak = (biaya bahan kemasan primer + karton kemasan produk itu) ÷ volume produksi × berat ÷ 1.000.
- Afkir per pak = penghapusan barang jadi ÷ volume jual × berat ÷ 1.000.
- Daya dan energi per pak = (energi proses + biaya bahan minyak goreng) ÷ volume produksi × berat ÷ 1.000.

Setiap pembagian bernilai nol bila pembaginya nol. Komponen per pak **tidak** berjumlah sama dengan biaya per pak: kredit produk ikutan tidak punya baris per pak, dan biaya per pak memakai biaya rata-rata stok, bukan biaya produksi bulan itu.

**K-112 Rasio dan penanda lain.**
- Rendemen kumulatif = volume produksi ÷ input produksi (nol bila input nol). Ada dua baris dengan isi yang sama (rendemen kumulatif dan rendemen protein kumulatif).
- Porsi protein formula = 1 − porsi pengisi per kg barang jadi.
- Harga protein bersih = harga bahan protein bahan baku (K-26).
- Kemasan primer per kg dan karton per kg (K-24) adalah pengisi resep, dan juga tersaji sebagai pos memo.
- Utilisasi penentu (K-22).
- Ringkasan pos laporan dari engine: pendapatan neto semua produk dan kanal; saldo bahan; saldo barang dalam proses; saldo barang jadi; biaya bahan; upah langsung; overhead per produk + energi proses; penghapusan; beban pokok produk; saldo produk ikutan; beban kapasitas menganggur.

**K-113 Pembanding aktual dan cek.** Semua pembanding aktual kosong pada bulan BP, sehingga selisih timbangan formula, persen susut tak terjelaskan (bernilai nol bila bahan keluar aktual kosong), dan cek yang merujuk aktual tidak bermakna di paket ini. Cek bertanda (umur simpan, rendemen, kapasitas, alokasi habis, mutasi persediaan, jumlah operator) tidak memengaruhi laporan.
Input (kosong pada bulan BP): L3.PRD02.TERIMA_AKTUAL, L3.PRD02.KELUAR_AKTUAL, L3.PRD02.DRIP_AKTUAL, L3.PRD02.TRIMMING_AKTUAL, L3.PRD02.TIMBANG_AKTUAL, L3.PRD02.LOSS_MASAK_AKTUAL, L3.PRD02.PAK_AKTUAL, L3.PRD02.REJECT_AKTUAL, L3.PRD02.JAM_JALAN_AKTUAL, L3.PRD02.JADI_AKTUAL, L3.PRD02.HPP_GL.

**K-114 Memo lapis umum.** Biaya variabel, biaya tetap, margin kontribusi, titik impas, leverage operasi, dan margin keamanan (analisis impas lapis umum) serta peta GL dan saldo GL aktual tidak masuk kunci. Peta GL hanya dipakai di bulan aktual.
Input (kosong): L1.16.MAP_GL, L1.16.POSISI, L1.16.AKTUAL_GL.

### Isi akun TB: biaya konversi yang diserap dan hubungan kontrol
Akun di bagian ini masuk kunci, berbeda dengan pos memo di atas. Saldo akun laba rugi di TB (kunci `AKUN:<akun>`) bersifat **kumulatif sejak Januari 2027**, tanpa saldo pembuka. Tanda: debit positif, kredit negatif. Biaya pabrik (gaji, upah, BPJS, penyusutan, overhead, energi) dicatat penuh di akun menurut sifatnya; bagian yang dibebankan ke produk dikeluarkan lagi lewat akun BIAYA_DISERAP, lalu kembali menjadi beban lewat akun HPP dan AFKIR saat barang terjual atau dihapus. Jadi biaya pabrik tidak tercatat dua kali.

- **BIAYA_DISERAP** (pengurang beban, bersaldo kredit, ditulis **negatif**) = − jumlah atas semua produk dari biaya konversi bulan itu, dijumlah sejak Januari. Biaya konversi produk = upah langsung per produk (K-33) + energi proses per produk (K-28) + overhead per produk, yaitu alokasi pool ditambah bagian mengikuti kegiatan (K-32, K-29a). **Tidak termasuk** biaya bahan, kredit produk ikutan, beban kapasitas menganggur, dan saldo barang dalam proses awal atau akhir. Dasarnya produksi bulan itu, bukan penjualan. Pemeriksaan silang: besarnya sama dengan biaya SDM LANGSUNG + jumlah biaya sepuluh pool (bagian dasar dan bagian mengikuti kegiatan) + energi proses − beban kapasitas menganggur.
- **HPP** = beban pokok semua produk terjual (K-35), berisi bahan dan biaya konversi yang ikut terjual sesudah dikurangi kredit produk ikutan; tidak termasuk penghapusan barang jadi (akun AFKIR), kapasitas menganggur (akun IDLE), dan produk ikutan (akun HPP_IKUTAN). Selisih antara BIAYA_DISERAP dan biaya konversi di dalam HPP dan AFKIR adalah perubahan persediaan barang dalam proses dan barang jadi.
- **IDLE** = beban kapasitas menganggur (K-31). Ini akun reklasifikasi: biayanya sudah tercatat di akun menurut sifat dan belum punya akun lawan.
- **K3_HAK_BAHAN** (aset) dan **K3_BEBAN_HAK_BAHAN** (beban) adalah akun hak ambil-atau-bayar bahan; keduanya nol karena blok itu kosong di paket ini (K-17).

**Hubungan kontrol TB.** (1) Jumlah semua akun neraca = 0; akun SALDO_LABA sudah memuat laba bersih berjalan. (2) Jumlah semua akun laba rugi = − laba bersih kumulatif sejak Januari + saldo akun IDLE. IDLE adalah satu-satunya akun reklasifikasi tanpa lawan di paket ini.

---

## P. Anggota dimensi, atribut, dan pembagi

Tidak ada syarat skenario: masukan sudah ditetapkan (`masukan/`). Cabang rumus yang tidak teruji oleh masukan ini dicatat penulis secara terpisah.

**(a) Dimensi, anggota, dan atribut yang dipakai masukan.** Lingkup `E3` di `anggota.csv` mengisi dimensi engine (L2.E3.PRODUK, L2.E3.KANAL, L2.E3.STASIUN, L2.E3.BAHAN, L2.E3.IKUTAN, L2.E3.JENIS_ENERGI, L2.E3.POOL) dan menggantikan daftar di catatan dimensi lapis khusus (L3.PRD02.PRODUK, L3.PRD02.KANAL, L3.PRD02.STASIUN, L3.PRD02.BAHAN, L3.PRD02.IKUTAN, L3.PRD02.JENIS_ENERGI). Dimensi kemasan beredar (L2.E3.KEMASAN) tidak punya anggota, sehingga semua pos kemasan beredar nol (K-17).
- Produk `p` (E3): `daging olahan beku`, `ikan olahan beku`, `siap saji beku`. Satuan kg barang jadi; berat per pak 500 g, 400 g, dan 1.000 g.
- Kanal `c` (E3): `ritel modern`, `horeka dan institusi`, `distributor beku`, `daring`. Kanal ini juga dipakai lapis umum (piutang, porsi kena PPN, cadangan kerugian, komisi, pengiriman, listing).
- Tahap `s` (E3), **berurutan dari hulu**: `thawing`, `penggilingan`, `pembentukan`, `pemasakan`, `pembekuan`, `pengemasan`. Urutan ini menentukan rantai massa (K-21). Atribut `L2.E3.BASIS_UPAH` (juga diisi di `isian.csv` dengan nilai yang sama): `JAM` (upah per jam orang × tarif jam harian), `BULANAN` (tanpa upah harian; dibayar lewat gaji bulanan), `BORONG` (per kg keluar tahap × tarif borongan). Thawing, penggilingan, pembekuan JAM; pembentukan, pemasakan BULANAN; pengemasan BORONG.
- Bahan `m` (E3): `protein bahan baku` (kg protein bersih; harganya per kg netto berglazing, K-26), `bahan pengisi dan bumbu` (kg), `minyak goreng` (kg), `kemasan primer` (satuan kemasan), `karton kemasan` (satuan karton).
- Produk ikutan `b` (E3): `trimming dan potongan`, `produk turun kelas` (kg).
- Energi `j` (E3): `gas` (m³), `listrik pembekuan` (kWh), `uap` (satuan uap; tidak punya baris pemakaian lapis khusus, diisi di sel engine).
- Pool `g` (E3), **berurutan** seperti tabel K-29: `SDM tidak langsung`, `staf pabrik`, `penyusutan pabrik`, `listrik pabrik`, `air dan utilitas`, `pemeliharaan mesin`, `pemeliharaan bangunan`, `rumah tangga pabrik`, `mutu dan sanitasi`, `asuransi pabrik`.
- Lapis umum (L1): kelompok SDM `k` = `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM`; tujuan `u` = `PABRIK`, `JUAL`, `UMUM`; departemen `d` = `keuangan dan umum`; aset `a` dengan atribut `L1.11.TUJUAN` (`lini produksi beku` dan `freezer spiral baru` PABRIK, `kendaraan berpendingin` JUAL, `peralatan kantor` UMUM); sewa `l` = `gudang beku sewaan` dengan atribut `L1.12.TUJUAN_SEWA` = PABRIK; fasilitas `f` dengan atribut `L1.12.JENIS`: `kredit investasi` BERJANGKA, `rekening koran` REVOLVER.

Nama tahap, bahan, produk ikutan, dan energi di atas dirujuk langsung oleh pengisi lapis khusus, sehingga harus ditulis persis (tanpa beda huruf besar kecil). Nama `k`, `u`, dan nilai atribut juga dirujuk rumus.

**(b) Pembagi yang bisa nol dan perlakuannya.**
- Dijaga (hasil nol bila pembagi nol): harga rata-rata bahan, barang jadi, dan produk ikutan (stok awal + masuk); utilisasi tahap (jam tersedia); jam per shift di shift tambahan; alokasi pool (jumlah basis semua produk; sisanya ke kapasitas menganggur, K-32); bagian mengikuti kegiatan per produk (jumlah jam mesin); harga bersih per kg dan semua pos per pak (volume jual atau produksi); rendemen kumulatif (input produksi); kemasan per kg (berat per pak); harga bahan bila persen refaksi = 1; persen susut tak terjelaskan (bahan keluar aktual).
- Tidak dijaga, tetapi **tidak nol** pada masukan ini: jumlah jam orang semua produk (alokasi upah langsung, K-33); utilisasi kapasitas normal (faktor serap, K-31); hari kalender; rantai rendemen (semua rendemen di atas nol). Bila salah satunya nol, mesin memberi galat, bukan nol.
- Siap saji beku tidak punya volume di kanal distributor beku: semua pos produk × kanal itu nol; tidak ada pembagian per produk × kanal.
