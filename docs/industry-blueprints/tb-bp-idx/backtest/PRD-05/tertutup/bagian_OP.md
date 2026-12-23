## O. Engine dan lapis khusus PRD-05 yang tidak memengaruhi laporan
Pos berikut adalah memo, analisis, atau cek, dan tidak masuk KUNCI kecuali yang tercantum di `POS-RINCI.csv`:
- di engine: susut tak terpakai per tahap, kapasitas input per bulan (shift dasar dan termasuk shift tambahan), kebutuhan operator dan jam orang tersedia, tahap penentu (nama), harga bersih per ton, margin per ton dan margin kotor per produk, bagian variabel beban pokok (HPP variabel), upah variabel dan overhead variabel per produk, jam mesin per shift dan kekurangan jam, dan semua cek (rendemen, kapasitas mesin, kapasitas input, jam orang, kredit produk ikutan, mutasi bahan, mutasi barang jadi, mutasi produk ikutan, alokasi habis, neraca massa);
- di lapis 1: analisis biaya variabel dan tetap (kontribusi, titik impas, tingkat leverage operasi, batas aman) dan cek jumlah orang;
- di lapis khusus: biaya per ton bahan kering jagung, biaya formula per ton campuran dan spread rencana terhadap harga jual, harga jual bersih, biaya, margin, bahan, energi, upah, overhead, dan karung per ton barang jadi, rendemen kumulatif campuran ke pakan jadi, dan peta FSLI (pendapatan usaha, persediaan bahan, barang dalam proses, barang jadi, beban pokok bahan, upah, overhead dan energi, kapasitas tidak terpakai, persediaan produk ikutan). Peta FSLI hanya menjumlah ulang pos engine.

Selisih biaya formula terhadap dosing aktual dan selisih shrink terhadap standar adalah pos memo yang merujuk data aktual; keduanya nol pada bulan BP dan **tidak** tersambung ke barang dalam proses atau beban pokok, walaupun labelnya menyebut pos laporan itu.

Pembanding aktual (bahan diterima, bahan basah masuk dan bahan kering keluar pengering, dosing, campuran masuk pelet, pakan jadi sesudah pendingin, karung terisi, jam jalan, stok silo, biaya pindah ke barang jadi dan beban pokok menurut buku besar) kosong pada bulan BP, dan cek yang merujuknya tidak dinilai.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L3.PRD05.TERIMA_AKTUAL, L3.PRD05.BASAH_AKTUAL, L3.PRD05.KERING_AKTUAL, L3.PRD05.DOSING_AKTUAL, L3.PRD05.MASH_AKTUAL, L3.PRD05.JADI_AKTUAL, L3.PRD05.KARUNG_AKTUAL, L3.PRD05.JAM_JALAN_AKTUAL, L3.PRD05.STOK_SILO_AKTUAL, L3.PRD05.PINDAH_GL, L3.PRD05.HPP_GL.

### Isi akun TB: biaya konversi yang diserap dan hubungan kontrol
Akun di bagian ini masuk kunci, berbeda dengan pos memo di atas. Saldo akun laba rugi di TB (kunci `AKUN:<akun>`) bersifat **kumulatif sejak Januari 2027**, tanpa saldo pembuka. Tanda: debit positif, kredit negatif. Biaya pabrik (gaji, upah, BPJS, penyusutan, overhead, energi) dicatat penuh di akun menurut sifatnya; bagian yang dibebankan ke produk dikeluarkan lagi lewat akun BIAYA_DISERAP, lalu kembali menjadi beban lewat akun HPP dan AFKIR saat barang terjual atau dihapus. Jadi biaya pabrik tidak tercatat dua kali.

- **BIAYA_DISERAP** (pengurang beban, bersaldo kredit, ditulis **negatif**) = − jumlah atas semua produk dari biaya konversi bulan itu, dijumlah sejak Januari. Biaya konversi produk = upah langsung per produk (K-33) + energi proses per produk (K-28) + overhead per produk, yaitu alokasi pool ditambah bagian mengikuti kegiatan (K-32, K-29a). **Tidak termasuk** biaya bahan, kredit produk ikutan, beban kapasitas menganggur, dan saldo barang dalam proses awal atau akhir. Dasarnya produksi bulan itu, bukan penjualan. Pemeriksaan silang: besarnya sama dengan biaya SDM LANGSUNG + jumlah biaya sepuluh pool (bagian dasar dan bagian mengikuti kegiatan) + energi proses − beban kapasitas menganggur.
- **HPP** = beban pokok semua produk terjual (K-35), berisi bahan dan biaya konversi yang ikut terjual sesudah dikurangi kredit produk ikutan; tidak termasuk penghapusan barang jadi (akun AFKIR), kapasitas menganggur (akun IDLE), dan produk ikutan (akun HPP_IKUTAN). Selisih antara BIAYA_DISERAP dan biaya konversi di dalam HPP dan AFKIR adalah perubahan persediaan barang dalam proses dan barang jadi.
- **IDLE** = beban kapasitas menganggur (K-31). Ini akun reklasifikasi: biayanya sudah tercatat di akun menurut sifat dan belum punya akun lawan.
- **K3_HAK_BAHAN** (aset) dan **K3_BEBAN_HAK_BAHAN** (beban) adalah akun hak ambil-atau-bayar bahan; keduanya nol karena blok itu kosong di paket ini (K-17).

**Hubungan kontrol TB.** (1) Jumlah semua akun neraca = 0; akun SALDO_LABA sudah memuat laba bersih berjalan. (2) Jumlah semua akun laba rugi = − laba bersih kumulatif sejak Januari + saldo akun IDLE. IDLE adalah satu-satunya akun reklasifikasi tanpa lawan di paket ini.

---

## P. Anggota dimensi, atribut, dan pembagi

**(a) Dimensi, anggota, dan atribut yang dipakai masukan.** Lingkup `E3` di `anggota.csv` (nama dicocokkan tanpa beda huruf besar; tulis persis):
- produk `p`: `pakan unggas`, `pakan ruminansia`, `pakan akuakultur`. Satuan produk ton.
- kanal `c`: `peternak mitra`, `distributor dan toko pakan`, `peternak mandiri`. Kanal ini juga kanal lapis umum (piutang, DSO, cadangan kerugian, porsi kena PPN, komisi, ongkos kirim).
- tahap `s`, **berurutan dari hulu**: `penggilingan`, `pencampuran`, `pelet dan pendinginan`, `pengemasan`. Urutan menentukan alur massa (K-21) dan tahap pertama (input produksi). Atribut `L2.E3.BASIS_UPAH` per tahap (ditulis di kolom atribut `anggota.csv` dan juga di `isian.csv` dengan nilai sama): penggilingan `JAM`, pencampuran `BULANAN`, pelet dan pendinginan `BULANAN`, pengemasan `BORONG` (K-52). Nama `penggilingan`, `pencampuran`, dan `pelet dan pendinginan` dirujuk langsung oleh lapis khusus.
- bahan `m`: `jagung dan bahan kasar`, `bungkil dan sumber protein`, `premix dan aditif` (ton), `karung` (lembar). Keempat nama dirujuk langsung oleh lapis khusus.
- produk ikutan `b`: `debu dan sisa giling` (ton), dirujuk langsung oleh lapis khusus.
- energi `j`: `listrik` (kWh), `uap` (satuan uap); keduanya dirujuk langsung oleh lapis khusus.
- pool `g`, **sepuluh dan berurutan** seperti tabel K-29: `SDM tidak langsung`, `staf pabrik`, `penyusutan pabrik`, `listrik pabrik`, `air dan utilitas`, `pemeliharaan mesin`, `pemeliharaan bangunan`, `rumah tangga pabrik`, `mutu dan sanitasi`, `asuransi pabrik`. Porsi variabel pool (K-30) dibaca menurut nama ini.

Lingkup `L1`:
- kelompok SDM `k`: `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` (nama wajib persis);
- tujuan `u`: `PABRIK`, `JUAL`, `UMUM` (wajib persis);
- departemen `d`: `keuangan dan umum` (satu departemen; beban umum dasar diisi di sini);
- aset `a` dengan atribut `L1.11.TUJUAN`: `hammer mill dan pellet mill` (PABRIK), `pengering jagung baru` (PABRIK; aset baru dari belanja modal), `truk pengiriman pakan` (JUAL; dilepas Maret), `peralatan kantor` (UMUM). Tujuan juga diisi di `isian.csv`;
- sewa `l` dengan atribut `L1.12.TUJUAN_SEWA`: `gudang bahan sewaan` (PABRIK; penyusutan hak gunanya masuk pool 3);
- fasilitas `f` dengan atribut `L1.12.JENIS`: `kredit investasi` (BERJANGKA), `rekening koran` (REVOLVER).

Dimensi lain (kemasan beredar `q`, peta GL `n`) tidak punya anggota; blok yang memakainya netral.
Daftar dimensi (tidak diisi nilai, anggotanya dari `anggota.csv` di atas): L2.E3.PRODUK, L2.E3.KANAL, L2.E3.STASIUN, L2.E3.BAHAN, L2.E3.IKUTAN, L2.E3.JENIS_ENERGI, L2.E3.POOL, dan dimensi lapis khusus yang mengisinya L3.PRD05.PRODUK, L3.PRD05.KANAL, L3.PRD05.STASIUN, L3.PRD05.BAHAN, L3.PRD05.IKUTAN, L3.PRD05.JENIS_ENERGI.

**(b) Pembagi yang bisa nol pada masukan ini dan perlakuannya.**
- Harga rata-rata bahan, nilai rata-rata produk ikutan, dan biaya rata-rata barang jadi: nol bila (stok awal + masuk bulan itu) nol (K-27, K-23b, K-35). Pada masukan ini pembagi itu tidak nol untuk semua bahan, produk, dan bulan.
- Harga jagung per ton bersih: nol bila (1 − susut kadar air) nol (K-25). Rendemen kemas: nol bila (1 + kelebihan berat) nol. Keduanya tidak terjadi.
- Utilisasi tahap: nol bila jam tersedia tahap nol (K-22). Shift tambahan: nol bila jam per shift nol (K-22a).
- Alokasi pool dan bagian mengikuti kegiatan: bila jumlah basis atas semua produk nol, alokasi nol dan pool itu masuk beban kapasitas menganggur (K-31, K-32). Tidak terjadi: jam orang, jam mesin, luas, dan volume produksi semua produk positif.
- **Tanpa penjaga** (nol akan membuat mesin galat, bukan nol): utilisasi kapasitas normal (K-31), jumlah jam orang semua produk (K-33), dan hari kalender. Pada masukan ini ketiganya positif.
- Pos memo per ton (harga bersih, margin, biaya per ton) bernilai nol bila volume jual atau volume produksi produk itu nol; tidak terjadi. Bagian variabel beban pokok per produk dibagi volume produksi tanpa penjaga (memo saja).
- Bulan terakhir (Maret 2027) memakai nilai bulan itu sendiri untuk "bulan berikut" (K-03): target stok barang jadi, bahan, dan produk ikutan.
