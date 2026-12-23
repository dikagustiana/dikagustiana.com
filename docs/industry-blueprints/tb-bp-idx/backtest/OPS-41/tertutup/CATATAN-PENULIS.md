# CATATAN PENULIS KEBIJAKAN: OPS-41 (engine E6)

Status: usulan. Penulis membaca rumus registry (dan, untuk dua hal di butir 1.12 dan 1.13, potongan kode mesin tanpa menjalankannya); penyusun kunci tidak.

## 1. Keraguan dalam menafsirkan rumus dan kemungkinan celah registry

1. **Lapis umum: PPN dan PPh lebih bayar, dan pajak tangguhan (K-82, K-84, K-85, K-95, K-96, K-102 diubah).** Kerangka menulis "utang PPN (bila kurang bayar)", "pajak dibayar di muka (PPN lebih bayar, PPh badan lebih bayar)", dan "aset pajak tangguhan (bila positif)". Rumus `L1.15.MK_LIAB` memuat `L1.13.UTANG_PPH + L1.13.SALDO_PPN` **bertanda**, `L1.15.MK_ASET` hanya memuat PPh final dibayar di muka, dan `L1.15.TOTAL_ASET` memuat `L1.13.PAJAK_TANGGUHAN_SALDO` bertanda (TOTAL_LIAB tidak memuatnya). Kebijakan OPS-41 ditulis menurut rumus. Di paket ini hal itu penting karena PPN masukan atas pembelian unit mudah membuat saldo PPN lebih bayar. **Kalimat lama yang sama masih ada di KEBIJAKAN PRD-01, OPS-31, dan OPS-40** (di sana tidak terpicu karena saldo selalu kurang bayar). Penyajian neraca bruto (lebih bayar di aset) belum ada di registry: kemungkinan celah penyajian.
2. **Unit keluar armada (rumus lapis khusus) tidak punya akibat akuntansi.** `L3.OPS41.PELEPASAN_UNIT` = unit tersedia ÷ umur sampai dilepas mengisi `L2.E6.UNIT_LEPAS` (pecahan tiap bulan), tetapi nilai buku, hasil jual, dan laba hanya bergerak lewat `L2.E6.UNIT_LEPAS_KELOLA` (isian terpisah) atau register aset. `UNIT_LEPAS_LAMA` hanya memo dan tidak tersambung ke `L1.11.BULAN_LEPAS`. Jadi armada menyusut tanpa pelepasan di buku kecuali pengisi mengisi dua tempat lain dengan tangan. Ditulis apa adanya (K-10, K-28b, K-63).
3. **Penyusutan unit baru tidak mengikuti pelepasan.** Cicilan kohort pembelian dan cicilan saldo pembuka tetap berjalan penuh sesudah sebagian unit dilepas; hanya dibatasi nilai buku (`MIN` di `PENY_UNIT_BUKA` dan `PENY_UNIT_BARU`). Sisa saldo pembuka (`UNIT_BUKA_AKHIR`) juga tidak dikurangi nilai buku yang dilepas. Akibatnya unit yang tersisa tersusut lebih cepat. Selain itu penyusutan pembelian mulai **bulan pembelian**, padahal unit baru beroperasi bulan berikutnya. Ditulis apa adanya (K-28a).
4. **Volume tidak dibatasi kapasitas dan memakai hari kalender**, sedangkan hari siap memakai hari kerja + libur beroperasi − servis. Hari servis tidak mengurangi pendapatan; utilisasi bisa di atas 1 (hanya `CEK_KAP`). Jumlah `PORSI_UNIT` atas jenis sewa tidak dicek ≤ 1.
5. **Pendapatan memakai seluruh volume, biaya operasi hanya volume armada sendiri.** Potongan dan klaim pelanggan dua-duanya dari pendapatan tarif dasar (klaim tidak setelah potongan; tambahan dan waktu lewat tidak ikut dasar). Skenario harga hanya mengenai tarif dasar.
6. **Overhead tunai engine memuat uang jalan dan biaya kerusakan**, sehingga keduanya ikut dasar PPN masukan, utang lain-lain, dan akrual. Uang jalan (kas ke sopir) biasanya tanpa PPN dan tanpa faktur; kasbon sopir dihitung terpisah sebagai aset, jadi uang jalan sekaligus menimbulkan aset kasbon dan utang lain-lain. Ditulis apa adanya (K-66, K-81).
7. **PPN masukan atas pembelian unit dan perawatan besar** dikreditkan penuh (dengan porsi umum), tanpa utang. Untuk kendaraan penumpang ini belum tentu boleh dikreditkan; itu urusan isian porsi, tetapi porsinya satu angka untuk semua pembelian. Pelepasan unit tanpa PPN keluaran.
8. **Klaim asuransi yang pulih** masuk pendapatan lain-lain (bukan pengurang beban pokok), tanpa PPN; piutangnya dihitung ulang tiap bulan dari hari klaim.
9. **Isian yang tidak berpengaruh:** `L2.E6.LUAS_ARMADA` (tidak ada pool berbasis LUAS, argumen keempat pemilih basis tidak pernah terpakai) dan `L2.E6.HC_HARIAN` (hanya `L1.9.CEK_HC`). Kebijakan menyuruh mengosongkan (K-17).
10. **Pembagi tanpa penjaga** (bagian P): km odometer per bulan dan umur sampai dilepas, durasi kontrak (juga bila hari jeda nol: 0 ÷ 0), layanan per unit-hari, 1 − porsi km kosong, stok awal + beli, jumlah awak, jumlah unit-hari siap (utilisasi armada, tanpa `JIKA`, berbeda dari `OVH_GERAK` yang dijaga), kapasitas normal, jumlah basis alokasi. Pos memo per kelas (utilisasi, per unit-hari, per km, per unit) galat bila satu kelas tanpa unit atau tanpa volume; tidak merambat ke laporan tetapi `UTILISASI[v]` dipakai `L3.OPS41.UTIL_SEWA`.
11. **Tarif harian "kosong" lawan nol.** `L3.OPS41.HARGA_HARI` memakai uji kosong; tarif harian yang diisi 0 mengalahkan tarif bulanan. Ditulis di K-13.
12. **Kelompok input (teks) lewat lapis khusus.** `L2.E6.JENIS_INPUT` diisi `L3.OPS41.KELOMPOK_INPUT`. Dari pembacaan kode mesin (pencarian atribut anggota memakai id baris yang sedang dihitung), kunci atribut di `anggota.csv` harus `L3.OPS41.KELOMPOK_INPUT` (atau `KELOMPOK_INPUT`), **bukan** `L2.E6.JENIS_INPUT`. Bagian P menulis begitu. Belum diuji jalan; bila mesin tidak menemukannya, beban BBM dan ban menjadi nol dan `CEK_PAKAI_BEBAN` tidak nol. Cadangan: tulis di `isian.csv` (id `L3.OPS41.KELOMPOK_INPUT`, indeks `m=...`, periode `*`).
13. **Kohort garis lurus** (perawatan besar dan pembelian unit): dari kode mesin, masa dibaca pada bulan pengeluaran dan pengeluaran sebelum horizon tidak ikut. Saldo pembuka diamortisasi lewat blok "saldo pembuka" dengan sisa umur. Ditulis begitu di K-28 dan K-28a.
14. **Baris memo di POS-SALDO** (`DOCKING_BUKA_ASAL`, `DOCKING_BUKA_AKHIR`, `UNIT_BUKA_ASAL`, `UNIT_BUKA_AKHIR`): di Januari rumus mengambil saldo pembuka dari `DOCKING_SALDO` dan `ASET_UNIT_SALDO`, jadi baris memo itu tidak perlu saldo awal. Kebijakan menyuruh tidak mengisinya. Belum diuji apakah mengisinya mengubah hasil.
15. **Anggota `c` dipakai bersama lapis umum.** Ditulis lingkup `E6` seperti pola OPS-31. Selektor tetap di lapis khusus: `m=bahan bakar` (pengisi standar dan harga) dan `g=penyusutan armada` (memo `L3.OPS41.PENY_UNIT`).
16. **Pengisi sebagian sel.** `L3.OPS41.LITER_PER_KM` dan `L3.OPS41.HARGA_BBM` hanya mengisi sel bahan bakar; sel ban dan pelumas dibaca dari isian `L2.E6.STANDAR` dan `L2.E6.HARGA_LOKAL`. Kebijakan menyuruh begitu.
17. **Pengiriman dan komisi lapis umum** (K-40, K-41) dibiarkan hidup (tidak ada padanan di engine selain beban penjualan khusus nominal), jadi tidak ada risiko ganda seperti di OPS-31.
18. Id saldo awal engine disebut di baris "Saldo awal:" (ada di POS-SALDO, bukan di DAFTAR-INPUT/POS-RINCI), mengikuti pola OPS-31.

## 2. Kalimat lapis umum yang diubah

Kebijakan yang isinya diubah diberi tanda † di KEBIJAKAN.md (26 nomor): K-01, K-07, K-08, K-09, K-40, K-44, K-50, K-52, K-58, K-62, K-65, K-66, K-80, K-81, K-82, K-84, K-85, K-90, K-91, K-94, K-95, K-96, K-100, K-101, K-102, K-103.

- Bertanda `[SESUAIKAN]` (diganti, penanda dihapus): K-01, K-07 (dua butir), K-08, K-40, K-44, K-50, K-52 (termasuk baris Input yang menyebut id yang tidak ada di E6: `BASIS_UPAH`, `TARIF_BORONG`), K-58, K-80, K-81, K-90. K-55 dan K-56 hanya dihapus penandanya (isi berlaku).
- **Tidak bertanda tetapi diubah karena salah untuk paket ini atau tidak sesuai rumus:**
  - kepala dokumen (judul, baris Paket, kalimat tanda †);
  - K-06 "varians produksi" menjadi "varians beban pokok";
  - K-07 butir "Diindeks inflasi" (pool pabrik dan energi proses diganti pos armada);
  - K-09 (tidak ada pembelian valas);
  - K-41 (rujukan K-16);
  - K-45 rujukan amortisasi biaya dibayar di muka **K-63 dikoreksi menjadi K-65** (salah rujuk di kerangka; juga ada di dokumen paket lain);
  - K-62 (tujuan PABRIK, tanpa persediaan; unit baru di luar register), K-63 (tidak mengubah jumlah unit armada);
  - K-65 (saldo pembuka memakai `L1.12.SISA_MASA_AWAL` bila diisi; id itu ditambahkan ke baris Input, sebelumnya tidak disebut di dokumen mana pun);
  - K-66 (dasar akrual = overhead tunai engine, dirinci);
  - K-81 kalimat "Tidak masuk dasar";
  - K-82, K-84, K-85, K-95, K-96, K-102 (butir 1.1 di atas);
  - K-91 (pembelian input operasi), K-92 (pengeluaran aset engine tanpa utang), K-94;
  - K-100 (lain-lain memuat klaim pulih dan laba lepas unit engine), K-101 (penyusutan aset engine), K-103 (laba lepas engine, investasi engine).
- Tidak diubah: K-02 sampai K-05, K-42, K-43, K-51, K-53 sampai K-57, K-60, K-61, K-64, K-67 sampai K-72, K-83, K-86, K-87, K-92 (selain satu kalimat), K-93, K-104.

## 3. Blok engine: hidup, netral, memo

- **Shift tambahan: tidak ada di E6** (tidak ada `BULAT_ATAS`, shift cadangan, atau biaya shift). K-11a menyatakannya; syarat skenario 8 kosong; tidak ada mutasi shift.
- **Tarif pool mengikuti kegiatan: ada**, pada pemeliharaan pool dan bengkel dan utilitas pool, per unit-hari siap (K-29a; syarat 9; empat mutasi).
- Hidup: armada dan pelepasan menurut umur atau km, volume dari unit tersewa, tarif harian atau bulanan, tambahan dan waktu lewat, potongan dan klaim, pihak ketiga, km ditanggung, tiga input operasi dengan persediaan, uang jalan dan kasbon, rute, penanganan, servis, kerusakan dan klaim pulih, perawatan besar dikapitalisasi, unit baru kelolaan engine dan pelepasannya, upah harian dan premi, sembilan pool.
- Netral (K-17): kanal internal, harga USD, luas area, pekerja harian. Ekspor engine yang nol: pendapatan sampingan, liabilitas operasi lain, beban keuangan engine, investasi, PPh final, koreksi fiskal, kas dibatasi, bunga dikapitalisasi, beban jual nonkas.
- Perawatan besar ("docking") dipakai walau lapis khusus tidak punya pengisinya: isian engine langsung. Bila mandor menganggap blok ini bukan bagian bisnis sewa kendaraan, syarat 14 bisa dicoret dan mutasi amortisasi saldo pembuka perawatan besar ikut gugur.

## 4. Mutasi

25 mutasi di `tertutup/MUTASI.csv` (format OPS-31). Semua `lama` ada di rumus dan rumus hasil mutasi terbaca parser `mesin/rumus.py`.

**Hanya tertangkap kunci rinci** (jumlah beban pokok tidak berubah karena alokasi + menganggur selalu sama dengan nilai pool, dan seluruh biaya armada dibebankan bulan itu):
- "bagian bertarif bengkel dibagi ke kelas menurut orang-hari" (OVH_GERAK, OVH_ARMADA, HPP per kelas);
- "utilisasi memakai seluruh volume termasuk pihak ketiga" (UTIL_ARMADA, FAKTOR_SERAP, IDLE, OVH_ARMADA).

**Bergantung pada syarat skenario** (lolos bila syaratnya dilanggar):
- umur sampai dilepas (syarat 2: dua angka berbeda);
- hari kerja lawan hari kalender, tiga mutasi (syarat 1: hari libur tidak nol; syarat 5: ada sel bertarif bulanan);
- waktu lewat dari volume sendiri (syarat 5: jam lewat di sel yang sebagian dilayani pihak ketiga);
- muatan efektif (syarat 12), km ditanggung (syarat 6), cadangan (syarat 3);
- harga rata-rata lawan harga beli (syarat 7); target stok bulan berikut (pemakaian berbeda antarbulan: terjadi sendiri karena unit dan hari kalender berubah);
- batas unit kelolaan dilepas (syarat 15, kelas tanpa unit kelolaan dengan harga jual lepas tidak nol);
- dua mutasi saldo pembuka (perawatan besar dan unit): baru berbeda mulai Februari;
- indeks inflasi dan upah (syarat 16); tarif bengkel (syarat 9); orang-hari lawan unit-hari (syarat 3: sopir per unit berbeda).

Mutasi "pengeluaran aset engine tidak masuk dasar PPN masukan" tertangkap di PPN masukan, saldo PPN, liabilitas modal kerja, dan kas.

## 5. Catatan alat

- `tertutup/bangun_kebijakan.py`: menyusun KEBIJAKAN.md dari `KEBIJAKAN-kerangka-asli.md` (salinan kerangka penyiap) + `bagian_BE.md` + `bagian_OP.md`; tiap penggantian diperiksa kena tepat sekali.
- `tertutup/periksa_penulis.py`: id di baris Input ada di DAFTAR-INPUT; id saldo awal ada di POS-SALDO; semua 103 input engine dan lapis khusus disebut; tidak ada rujukan K tanpa definisi; POS-RINCI cocok registry (tipe RUMUS, dimensi, satuan, label); `lama` mutasi ada di rumus dan hasil mutasi terbaca parser; tidak ada penanda atau nama fungsi rumus di dokumen. Hasil terakhir: semua lulus.
- Mesin hitung tidak dijalankan. Registry, paket, mesin, dan `alat/` tidak diubah.

## 6. Revisi 10

**K-nn yang berubah:** K-24, K-28a, K-28b, K-66, K-81, K-92 (K-92 kini bertanda †); bagian O (daftar memo) dan bagian P syarat 15. Butir 1.3 (pelepasan tidak mengurangi cicilan) dan bagian uang jalan di butir 1.6 sudah diperbaiki registry dan tidak berlaku lagi; sisa butir 1.3 (penyusutan mulai bulan pembelian) dan sisa butir 1.6 (biaya kerusakan ikut dasar PPN masukan, utang lain, dan akrual) tetap. Jumlah K bertanda † menjadi 27.

**Rakitan.** `bangun_kebijakan.py` hanya membaca berkas di `tertutup/` paket ini. Sebelum disunting, hasil rakitannya sama byte demi byte dengan KEBIJAKAN.md yang ada. Yang diubah: `bagian_BE.md`, `bagian_OP.md`, dan penggantian K-66, K-81, K-92 di skrip.

**Paket lain yang membaca KEBIJAKAN paket ini.** `OPS-46/tertutup/bangun_kebijakan.py` merakit bagian A dan F sampai N dari `OPS-41/KEBIJAKAN.md`. Sesudah revisi ini skrip itu berhenti dengan galat karena teks K-66 dan K-81 berubah. Dokumen lama disimpan di `tertutup/KEBIJAKAN-sebelum-revisi10.md` supaya OPS-46 bisa menunjuk ke sana. Berkas OPS-46 tidak diubah.

**Pemeriksaan.** `hitung_tangan.py` (baru, dari kebijakan dan masukan) lawan `/tmp/s7/f/OPS-41`: pos laporan 123 dari 123, akun TB 324 dari 324, pos rinci 486 dari 486, dan semua 2.307 sel yang dihitung (termasuk langkah antara) cocok. Kerangka lapis umumnya disalin dari hitung tangan OPS-38, jadi bagian itu bukan bukti yang berdiri sendiri dari paket lain. `periksa_penulis.py` lulus.

**Mutasi.** 25 mutasi lama tetap; semuanya masih terpasang. Ditambah 7 (32 baris): dua pada overhead tunai, satu pada porsi lepas, satu pada saldo pembuka yang disusutkan, dan tiga pada harga perolehan pembelian (yang dilepas, yang masih dimiliki, yang disusutkan). `bukti_mutasi.py` meniru tiap mutasi di hitung tangan: 32 dari 32 mengubah pos kunci. Uji dengan mesin belum dijalankan (bagian mandor).

**Cabang tak teruji sesudah revisi**
- Batas bawah nol pada penyusutan pembelian dan batas nilai buku: tidak pernah mengikat di masukan ini.
- Pengurangan sisa saldo pembuka (batas (a) di K-28a): sisanya jauh di atas cicilan, jadi menghapus pengurangan itu tidak mengubah angka.
- Pelepasan kedua di kelas yang sama: pengurangan harga perolehan yang masih dimiliki baru terpakai di pelepasan berikutnya, dan masukan hanya punya satu pelepasan efektif (mobil penumpang, Februari).

**Keraguan baru**
1. Pengurang cicilan pembelian berjalan selama umur ekonomis dihitung dari bulan lepas, sedangkan cicilan pembelian asalnya berhenti lebih dulu. Sesudah pembelian lama habis disusutkan, pengurang yang masih berjalan menekan cicilan pembelian yang lebih baru di kelas yang sama. Batas bawah nol hanya mencegah hasil negatif. Tidak terlihat dalam horizon tiga bulan.
2. Saldo pembuka akrual dan utang lain-lain di masukan tidak disesuaikan, jadi penurunan kedua saldo di Januari terbaca sebagai arus kas keluar operasi sekali. Ini sifat masukan, bukan rumus.
3. Kerusakan yang diperbaiki sendiri atau dibayar tunai tetap dianggap tagihan pemasok ber-PPN; perlakuannya kini berbeda dari uang jalan.

## 7. Revisi 11 (kalimat saja)

**K-nn yang berubah:** K-27 (R-a15) dan K-95 (rujukan). Bagian O: definisi `L2.E6.PIUTANG_KLAIM`, hubungan kontrol TB, memo cek hari klaim. Butir 1.8 di atas tetap, kecuali cara hitung piutangnya.

**Rakitan.** Sebelum disunting, hasil `bangun_kebijakan.py` sama byte demi byte dengan KEBIJAKAN.md yang ada. Perakit hanya membaca `tertutup/` paket ini, jadi tidak ada bahan yang perlu dibekukan. Naskah lama: `KEBIJAKAN-sebelum-revisi11.md`.
Paket lain: OPS-46 memakai salinan beku di foldernya sendiri dan OPS-38 menyimpan bagiannya sendiri, jadi keduanya tidak terpengaruh.

**Pemeriksaan.**
- `periksa_rev11.py`: 5.547 sel lama, 0 hilang, 0 beda; 3 sel baru (`CEK_HARI_KLAIM`), nol. `ARM_PIUTANG_KLAIM` menurut K-27: 3 dari 3. Jumlah akun neraca nol, dan sisa akun laba rugi = `IDLE`, di ketiga bulan.
- Kalimat K-27 lawan rumus registry pada angka coba-coba (hari klaim 0 sampai 90; Januari, Februari, Maret): 27 dari 27. Fungsi kalimatnya ditulis sesudah membaca rumus, jadi ini bukti kesesuaian, bukan bukti berdiri sendiri. Mesin tidak dijalankan untuk cabang itu.
- `hitung_tangan.py` (K-27 diperbarui): laporan 123 dari 123, TB 324 dari 324, rinci 486 dari 486. `periksa_penulis.py` lulus.

**Mutasi:** 32 lama masih terpasang tepat sekali. Ditambah satu: "piutang klaim memakai hari kerja bukan hari kalender". `bukti_mutasi.py`: 33 dari 33 mengubah pos kunci menurut hitung tangan. Mutasi atas bagian klaim bulan lalu tidak dibuat, karena tidak mengubah angka di masukan ini. Uji dengan mesin bagian mandor.

**Keraguan baru.**
1. Saldo pembuka selalu dianggap cair di Januari, juga bila hari klaim lebih dari 31. Untuk Februari dan Maret klaim bulan lalu masih boleh tersisa, jadi Januari tidak konsisten dengan bulan lain.
2. Bagian klaim bulan lalu memakai hari klaim bulan itu, bukan hari klaim saat klaim terjadi. Bila hari klaim diubah di tengah horizon, sisa klaim lama ikut berubah.
3. Hari klaim di atas dua bulan memotong saldo; hanya `CEK_HARI_KLAIM` yang mengingatkan.
