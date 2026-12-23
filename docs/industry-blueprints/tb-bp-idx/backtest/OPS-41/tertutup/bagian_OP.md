## O. Engine dan lapis khusus OPS-41 yang tidak memengaruhi laporan
Analisis per unit, per km, dan per unit-hari adalah memo atau subtotal ulang: okupansi kursi, operasi (sopir, BBM, tol) per km, premi per unit per bulan, servis dan asuransi per unit per bulan, penyusutan per unit per bulan, nilai buku dan laba pelepasan kendaraan (jumlah ulang register aset), biaya dan margin per unit-hari siap, utilisasi hari tersewa, unit-hari cadangan, dan unit-hari menganggur di luar cadangan. Begitu juga di engine: kapasitas layanan per bulan, unit lama yang dilepas lewat register, porsi unit kelolaan dilepas serta harga perolehan pembelian yang ikut dilepas, yang masih dimiliki, dan yang disusutkan (langkah antara K-28a dan K-28b), pendapatan bersih, beban pokok, dan margin per layanan, pendapatan dan beban pokok per unit-hari siap, utilisasi per kelas, unit-hari menganggur, unit-hari tidak siap, unit-hari libur tidak beroperasi, bagian variabel beban pokok, km kosong, cek kapasitas, cek mutasi persediaan input, cek pemakaian lawan beban, cek pelepasan unit kelolaan, cek hari klaim (hari klaim yang melampaui jumlah hari kalender bulan itu dan bulan lalu; nol di masukan ini), dan cek alokasi. Pos-pos ini tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.
Pembanding aktual (unit menurut register, pemakaian input dan beban pokok menurut buku besar, nilai buku unit baru menurut buku besar, unit-hari menurut log perjalanan dan sistem rental, unit berstatus tersewa) kosong pada bulan BP, dan cek yang merujuknya tidak dinilai.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L2.E6.UNIT_REGISTER, L2.E6.PAKAI_GL, L2.E6.ASET_UNIT_GL, L2.E6.HARI_JALAN_AKTUAL, L3.OPS41.HARI_SEWA_AKTUAL, L3.OPS41.UNIT_STATUS_SEWA, dan pembanding beban pokok di K-36.

**Pos rincian `L2.E6.PIUTANG_KLAIM`** (juga saldo akun TB `ARM_PIUTANG_KLAIM`, debit): **saldo** akhir bulan piutang klaim menurut K-27, semua kelas dijumlah, tanpa PPN; bagian klaim bulan itu ditambah bagian klaim bulan lalu. Bukan klaim yang pulih selama bulan itu, dan saldo pembuka tidak ikut terbawa.

**Hubungan kontrol TB.** Debit positif, kredit negatif. Akun laba rugi mulai dari nol dan bersifat kumulatif sejak Januari; akun neraca adalah saldo akhir bulan, dengan `SALDO_LABA` sudah memuat laba berjalan. Jumlah semua akun neraca nol di setiap bulan. Jumlah semua akun laba rugi = minus laba bersih kumulatif sejak Januari (K-100) **ditambah** saldo `IDLE` (beban kapasitas menganggur, K-31). `IDLE` satu-satunya akun reklasifikasi di paket ini: biayanya sudah tercatat di akun gaji, penyusutan, dan overhead, lalu dicatat sekali lagi tanpa akun lawan.

---

## P. Anggota dimensi dan syarat skenario

**Anggota dimensi engine** (ditulis di `anggota.csv` dengan lingkup `E6`; daftar ini mengisi L2.E6.ARMADA, L2.E6.KANAL, L2.E6.BAHAN_OPS, L2.E6.POOL dan menggantikan daftar di L3.OPS41.ARMADA, L3.OPS41.KANAL, L3.OPS41.BAHAN):
- kelas unit `v`: `mobil penumpang`, `minibus dan van`, `bus pariwisata`;
- jenis sewa `c`: `kontrak korporat`, `sewa harian`, `sewa dengan sopir`, `shuttle karyawan`;
- input operasi `m`: `bahan bakar`, `ban`, `pelumas`. Kelompok tiap input ditulis sebagai atribut anggota dengan kunci `L3.OPS41.KELOMPOK_INPUT`: `bahan bakar` bernilai `BBM`; `ban` dan `pelumas` bernilai `PERAWATAN` (kunci dan nilai wajib persis; jangan ditulis juga di `isian.csv`);
- pool `g`, **wajib sembilan dan berurutan** seperti tabel K-29: `sdm tidak langsung`, `staf armada`, `penyusutan armada`, `asuransi armada`, `izin dan uji berkala`, `pemeliharaan pool`, `telematika`, `utilitas pool`, `rumah tangga pool`. Porsi variabel pool (K-30) diisi menurut nama ini.

**Nama yang wajib persis** (dirujuk rumus engine dan lapis khusus):
- input operasi `m`: `bahan bakar` (lingkup `E6`; menerima standar pemakaian dan harga dari lapis khusus, K-21 dan K-22);
- pool `g`: `penyusutan armada` (lingkup `E6`; dirujuk pos memo);
- kelompok SDM `k` (lingkup `L1`): `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM`;
- tujuan `u` (lingkup `L1`): `PABRIK`, `JUAL`, `UMUM`.

Nama kelas unit dan jenis sewa tidak dirujuk rumus, tetapi pakai nama di atas supaya seragam. Dimensi lapis umum lain mengikuti pola `PRD-03/masukan/anggota.csv`. Jenis sewa `c` dipakai bersama lapis umum (piutang, porsi kena PPN, uang muka pelanggan, komisi, pengiriman, listing).

**Pembagi yang wajib tidak nol** (bila nol, mesin memberi galat, bukan nol):
- km odometer per unit per bulan, umur unit saat dilepas, dan km odometer saat dilepas di setiap kelas (K-10);
- durasi kontrak di setiap jenis sewa (K-12);
- layanan per unit-hari siap di setiap kelas (K-11, K-31);
- (1 − porsi km kosong) di setiap kelas (K-20);
- stok awal + jumlah dibeli tiap input (K-23);
- jumlah unit-hari siap, jumlah orang-hari siap, dan jumlah kebutuhan awak semua kelas (K-31, K-32, K-33); supaya pos memo per kelas tidak galat, setiap kelas punya unit tersedia, hari siap, sopir per unit, kursi per unit, hari sewa, dan km total lebih dari nol di setiap bulan;
- utilisasi kapasitas normal (K-31);
- interval manfaat perawatan besar di bulan ada pengeluaran, dan umur ekonomis di kelas dan bulan ada pembelian unit (K-28, K-28a); sisa umur manfaat saldo awal diisi lebih dari nol atau dikosongkan, tidak diisi nol.

**Syarat skenario** (supaya kunci menguji semua kebijakan di atas):
1. Tiga bulan, Januari sampai Maret 2027, semua berstatus BP. Tiga kelas unit, empat jenis sewa, tiga input operasi, sembilan pool. Hari libur (L1.1.HARI_LIBUR) tidak nol di setiap bulan.
2. Armada: saldo awal unit tidak nol di setiap kelas dan berbeda antarkelas. Pembelian unit di paling sedikit satu kelas pada Januari atau Februari (supaya unit baru ikut beroperasi dan tersusutkan dalam horizon). Di paling sedikit satu kelas umur sampai dilepas ditentukan umur, dan di paling sedikit satu kelas lain ditentukan km (dua angka di K-10 berbeda di setiap kelas).
3. Hari servis, hari libur yang tetap disewakan, dan porsi unit cadangan tidak nol di paling sedikit satu kelas. Sopir per unit **berbeda** antarkelas (supaya porsi orang-hari berbeda dari porsi unit-hari).
4. Volume: porsi unit ke jenis sewa berbeda antarkelas dan berjumlah di bawah 1 di paling sedikit satu kelas; durasi kontrak dan hari menganggur antarsewa tidak nol di paling sedikit dua jenis sewa. Porsi dilayani pihak ketiga di antara 0 dan 1 di paling sedikit satu sel, dengan tarif pihak ketiga tidak nol.
5. Tarif: paling sedikit satu sel memakai tarif bulanan (tarif harian kosong) dan satu sel memakai tarif harian. Tambahan tarif, jam lewat dan tarif jam lewat, potongan kontrak, dan klaim pelanggan tidak nol; potongan dan klaim tidak nol **di sel yang sama**; jam lewat tidak nol di sel yang sebagian dilayani pihak ketiga.
6. Km: porsi km ditanggung di antara 0 dan 1 di paling sedikit satu jenis sewa dan nol di paling banyak satu jenis sewa; porsi km kosong tidak nol.
7. Input operasi: standar pemakaian tidak nol untuk ketiga input; selisih pemakaian tidak nol untuk paling sedikit satu input; hari stok tidak nol. Harga beli bulan itu **berbeda** dari biaya per satuan saldo awal (atau harga berubah antarbulan), supaya harga rata-rata berbeda dari harga beli. Jumlah dibeli positif untuk setiap input di setiap bulan.
8. Engine ini tidak punya shift tambahan (K-11a); tidak ada syarat shift.
9. Tarif pool: tarif pemeliharaan pool dan bengkel diisi di semua bulan; tarif utilitas pool diisi di paling sedikit satu bulan dan dikosongkan di paling sedikit satu bulan. Porsi variabel diisi untuk pool SEMI (1, 6, 8) dan kosong untuk pool TETAP.
10. Faktor serap di bawah 1 di paling sedikit satu bulan, sehingga beban kapasitas menganggur tidak nol.
11. Upah awak: jam awak harian per hari sewa dan premi per hari sewa tidak nol di paling sedikit satu sel masing-masing; tarif jam harian tidak nol.
12. Uang jalan, biaya rute, biaya penanganan, servis per km, servis per unit per bulan, premi asuransi, dan hari kasbon tidak nol. Penumpang rata-rata **di atas** kursi per unit di paling sedikit satu sel dan di bawahnya di paling sedikit satu sel lain, keduanya dengan biaya penanganan tidak nol.
13. Kerusakan, porsi klaim yang pulih, dan hari klaim tidak nol di paling sedikit satu bulan.
14. Perawatan besar: saldo awal tidak nol dengan sisa umur diisi di paling sedikit satu kelas; pengeluaran baru dengan interval manfaat di paling sedikit satu kelas pada Januari atau Februari.
15. Unit baru kelolaan engine: saldo awal unit kelolaan dan nilai buku tidak nol dengan sisa umur diisi di paling sedikit satu kelas; unit kelolaan dilepas diisi di kelas itu pada paling sedikit satu bulan (lebih kecil dari unit kelolaan bulan lalu), dengan harga jual lepas berbeda dari nilai buku per unit. Kelas itu juga punya pembelian unit di bulan sebelum pelepasan, supaya penurunan cicilan saldo pembuka dan cicilan pembelian (K-28a) dua-duanya teruji. Di paling sedikit satu kelas **lain** yang unit kelolaan bulan lalunya nol, unit kelolaan dilepas tetap diisi dan harga jual lepasnya tidak nol (supaya batas di K-28b teruji; hasilnya nol unit dilepas dan nol laba).
16. Inflasi dan kenaikan upah tidak nol di paling sedikit satu bulan (K-07), supaya pos yang diindeks berbeda dari yang tidak.
17. Porsi biaya bersama engine = 1. Blok K-17 kosong. Pengiriman dan komisi lapis umum (K-40, K-41) boleh diisi atau kosong; beban penjualan khusus engine (K-18) diisi di paling sedikit satu jenis sewa.
18. Semua input skenario (L1.17) kosong. Neraca pembuka seimbang, termasuk persediaan input, kasbon, piutang klaim, saldo perawatan besar, dan nilai buku unit baru; saldo awal Rp persediaan dan stok input konsisten (biaya per satuan awal wajar). Unit lama di register aset (K-60) bertujuan PABRIK dan tidak mencakup unit kelolaan engine.
19. Saldo PPN dan utang PPh boleh menjadi lebih bayar (negatif), misalnya karena PPN masukan atas pembelian unit; perlakuannya di K-82, K-84, K-95, dan K-96. Bila terjadi, tulis di KUNCI.md.
