# CATATAN PENULIS KEBIJAKAN: PRD-18 (engine E2)

Status: usulan. Penulis membaca rumus registry, `mesin/MESIN.md`, `CATATAN-PAKET.md`, dan `masukan/`; mesin hitung tidak dijalankan. `masukan/`, registry, paket, mesin, dan `alat/` tidak diubah. Berkas terlarang (`spec56.json`, `spec-induk.json`, `scan.json`, `larangan.txt`) tidak dibuka.

## 1. Keraguan dan kemungkinan celah registry

1. **Rework mengurangi bahan aktif.** Pemakaian berbasis MASUK dikali (1 − porsi rework) untuk semua bahan MASUK, termasuk bahan aktif kimia. Label lapis khusus menyebut rework sebagai "porsi batch reject dipakai ulang", tetapi di rumus ia porsi dari input, bukan dari reject. Di masukan ini rework kimia formulasi kosong, jadi bahan aktif tidak terpengaruh. Ditulis apa adanya (K-25). Sama dengan celah 3 di CATATAN-PAKET.
2. **Golongan GILING tidak dipakai rumus.** Jam mesin dispersi selalu dari jam giling per batch (anggota tetap), apa pun golongannya; stasiun lain bergolongan GILING tidak mendapat jam mesin sama sekali. K-22 menulis perilaku ini, bukan maksud label. Celah 4 CATATAN-PAKET.
3. **Utilisasi dan faktor serap memakai jam tersedia shift dasar**, bukan jam efektif termasuk shift tambahan. Di Februari dan Maret utilisasi penentu 125% dan 102% walau shift cadangan sudah dibuka, sehingga faktor serap 1. Bisa disengaja (kapasitas normal diukur pada shift dasar), tetapi tidak dijelaskan registry (K-22, K-22a).
4. **Biaya shift tambahan masuk upah harian kelompok LANGSUNG**, sehingga ikut utang gaji, tetapi tidak ikut dasar BPJS. Di produk ia dibagi menurut jam mesin stasiun, bukan jam orang. Ditulis apa adanya (K-22a, K-33, K-52, K-56).
5. **Unit input produksi dihitung dari stasiun pertama tanpa melihat penanda rute** (hasil kali reject semua stasiun yang dilewati). Benar selama stasiun pertama dilewati semua produk, seperti di sini. Bila suatu produk tidak melewati stasiun pertama, unit input tetap terhitung, padahal liter masuk stasiun itu nol.
6. **Pembagi tanpa penjaga**: kapasitas normal (faktor serap), jumlah jam orang semua produk (sisa upah langsung), produksi bagus per produk (bagian variabel beban pokok, memo), jumlah biaya produksi (pembagian varians). Tidak nol di masukan ini (bagian P), tetapi produk yang tidak berproduksi sebulan akan membuat bagian variabel beban pokok galat.
7. **Afal terjual kena PPN penuh tanpa porsi kena PPN kanal dan tanpa piutang** (K-15, K-80, K-90). Masuk akal untuk penjualan tunai sisa produksi; ditulis apa adanya.
8. **Retur tidak mengembalikan barang dan tidak punya biaya tarik.** Beban pokok dihitung dari liter dikirim, dan aset hak pengembalian kosong. Untuk cat yang retur lazimnya dijual ulang atau diolah ulang, ini konservatif (K-13).
9. **Kemasan satu anggota dan harga jual tanpa lapis khusus** (celah 5 dan 6 CATATAN-PAKET); label `SPREAD_KG` berbunyi "per liter" tetapi id-nya kilogram (celah 7). Tidak memengaruhi laporan.
10. **Cek pembanding aktual lapis khusus tanpa penjaga status** (celah 8 CATATAN-PAKET): di bulan BP nilainya tidak nol tetapi "tidak dinilai". Bagian O menyatakannya memo.

## 2. Kalimat lapis umum yang diubah (bertanda †)

24 nomor: K-01, K-07, K-08, K-40, K-44, K-45, K-50, K-52, K-55, K-56, K-58, K-65, K-66, K-80, K-81, K-82, K-84, K-85, K-90, K-91, K-95, K-96, K-102, K-103 (dan judul paket).
- K-82, K-84, K-85, K-95, K-96, K-102: saldo PPN dan utang PPh bertanda seluruhnya di liabilitas modal kerja; pajak tangguhan bertanda di jumlah aset (dicocokkan ke `L1.15.MK_ASET`, `MK_LIAB`, `TOTAL_ASET` paket ini). Kerangka masih memuat kalimat lama (lebih bayar sebagai aset).
- K-52, K-56, K-58, K-55: biaya shift tambahan bagian upah harian LANGSUNG (`L1.9.UPAH_HARIAN` membaca ekspor upah variabel + biaya shift).
- K-66, K-81: overhead tunai termasuk bagian mengikuti kegiatan pool 4–6.
- K-44, K-80, K-90: kerangka menyebut biaya tarik retur dan produk KW milik PRD-03; diganti beban penjualan khusus engine (kosong) dan afal.
- K-45: rujukan K-63 dikoreksi ke K-65. K-65: sisa masa saldo awal ditambahkan. K-09: baris Input hanya dihapus penandanya (ditambah keterangan kosong).
- Tidak diubah: K-02 sampai K-06, K-09 (isi), K-41 sampai K-43, K-51, K-53, K-54, K-57, K-60 sampai K-64, K-67, K-68, K-70 sampai K-72, K-83, K-86, K-87, K-92 sampai K-94, K-100, K-101, K-104.

## 3. Blok engine: hidup, netral, memo

- **Shift tambahan: ada** (K-22a). Dispersi punya 1 shift cadangan; terbuka di Februari dan Maret (masing-masing 1 shift karena dibulatkan ke atas).
- **Tarif pool mengikuti kegiatan: ada** (K-29a) untuk listrik, air dan utilitas, pemeliharaan mesin, per jam mesin.
- **Rute stasiun: ada** (penanda tidak lewat, K-21).
- Hidup: potongan per kanal, klaim, retur, afal, kapasitas dan henti dengan setup, reject per stasiun, resep formula/aktif/tinter/kemasan, tiga basis pakai, harga landed, rata-rata tertimbang bahan dan barang jadi, penghapusan barang jadi, energi dua jenis, upah JAM/BORONG/BULANAN, sepuluh pool, faktor serap, WIP.
- Netral (K-17): cukai dan pita, PPN hasil tembakau, garansi, royalti, liabilitas rabat dan retur, hak pengembalian, PPnBM, cadangan NRV dan usang, kapitalisasi pengembangan, beban penjualan khusus engine, tarif borongan per produk, penjualan internal, harga USD.

## 4. Cabang tak teruji oleh masukan ini

- Batas shift cadangan (kebutuhan shift tidak pernah melebihi cadangan); stasiun tanpa cadangan yang kekurangan jam.
- Pool dengan jumlah basis nol (nilainya menjadi beban kapasitas menganggur).
- Produksi bagus nol (batas maks 0) dan pembelian bahan nol; rata-rata tertimbang dengan penyebut nol.
- Saldo PPN lebih bayar dan utang PPh negatif (saldo selalu positif); pajak tangguhan tidak nol; PPh final.
- Golongan GILING di stasiun selain dispersi; basis pakai kosong atau di luar MASUK/PROSES/BAGUS; liter per batch nol; susut terima 100%; tarif borongan per produk; produk yang tidak melewati stasiun pertama.
- Varians produksi dan semua pembanding aktual (bulan AKTUAL tidak ada); semua skenario dan kurs; porsi biaya bersama selain 1; pembayaran bonus (bulan 12 di luar horizon); batas plafon rekening koran (terpakai 1,26 dari 1,5 miliar); sisa masa biaya dibayar di muka; semua blok netral K-17.

## 5. Mutasi

26 mutasi di `tertutup/MUTASI.csv` (format PRD-01). Semua `lama` ada tepat di rumus, dan rumus hasil mutasi terbaca parser `mesin/rumus.py`. Semua dipilih karena mengubah angka pada masukan yang ada (diperiksa dengan nalar terhadap isian; uji tangkap belum dijalankan karena butuh kunci).

**Hanya tertangkap kunci rinci:**
- "penanda tidak lewat diabaikan" (`L2.E2.LEWAT`): hanya liter masuk dan keluar stasiun yang tidak dilewati yang berubah; jam, energi, upah, dan tinter di pasangan itu kosong, sehingga tidak ada pos laporan yang bergerak (sama dengan temuan CATATAN-PAKET saat penanda ditambahkan). Tertangkap lewat `L2.E2.INPUT_STASIUN` di POS-RINCI.

**Mungkin hanya tertangkap kunci rinci** (jumlah biaya produksi tidak berubah; laporan bergerak hanya lewat beda campuran stok antarproduk, yang kecil tetapi biasanya > 1 rupiah):
- "biaya shift per produk menurut jam orang" (`SHIFT_PRODUK`, `UPAH_PRODUK`, `HPP`);
- "sisa upah langsung dibagi menurut jam mesin" (`UPAH_PRODUK`, `HPP`).

**Tertangkap hanya di neraca dan arus kas, bukan laba:** "biaya shift tidak dibayar lewat upah" (laba tetap karena upah per produk tidak berubah; utang gaji LANGSUNG, liabilitas modal kerja, kas, dan rekening koran berubah).

## 6. Catatan alat dan bukti

- `tertutup/bangun_kebijakan.py`: menyusun KEBIJAKAN.md dari `KEBIJAKAN-kerangka-asli.md` (salinan kerangka penyiap) + `bagian_BE.md` + `bagian_OP.md`; tiap penggantian diperiksa kena tepat sekali.
- `tertutup/periksa_penulis.py`: id di baris Input ada di DAFTAR-INPUT (243 id), id saldo awal ada di POS-SALDO, semua 144 input engine dan lapis khusus disebut, tidak ada rujukan K tanpa definisi (86 K), POS-RINCI (38 baris) cocok registry, mutasi terpasang dan terbaca parser, tidak ada penanda atau nama fungsi rumus di dokumen.
- `tertutup/periksa_hitung.py`: hitung tangan engine **menurut teks kebijakan** (bukan rumus) dari `masukan/`, dibandingkan dengan keluaran mesin yang sudah dibuat penyusun workbook di `/tmp/p18` (tidak menjalankan mesin; nilai lapis umum yang dibutuhkan engine dibaca dari keluaran itu). Hasil: **738 sel, 0 beda**, mencakup ke-38 pos POS-RINCI di tiga bulan, ditambah pendapatan, PPN keluaran dan masukan, dasar pembelian non-bahan, akrual, piutang, komisi, utang bahan, utang lain-lain, dan utang gaji LANGSUNG. Folder `/tmp/p18` bisa hilang; skrip menerima folder keluaran lain sebagai argumen.
- `MUTASI.csv` hanya di `tertutup/`; `uji_mutasi_kunci.py` membaca `PRD-18/MUTASI.csv`, jadi mandor perlu menyalinnya saat uji.

## Revisi 11

Jenis `tb`. Status: USULAN.

- **Kebijakan.** K-34 (istilah biaya konversi); bagian O: akun `BIAYA_DISERAP`, `KAPITALISASI_BIAYA`, alur biaya pabrik di TB, dan hubungan kontrol TB. Paket ini dulu tidak punya isi akun TB; satu tabel pendek ditambahkan di akhir bagian O tanpa nomor baru.
- **Rakitan.** Sebelum disunting, `bangun_kebijakan.py` menghasilkan dokumen yang sama byte demi byte dengan KEBIJAKAN lama; perakit hanya membaca `tertutup/` paket ini, jadi tidak ada bahan yang perlu dibekukan. Yang diubah `bagian_BE.md` dan `bagian_OP.md`. Dokumen lama: `KEBIJAKAN-sebelum-revisi11.md`.
- **Pemeriksaan** (`periksa_rev11.py`): 8139 dari 8139 sel lama `hasil.csv` dan 354 dari 354 sel lama `tb_akhir.csv` sama; 6 sel TB baru. `BIAYA_DISERAP` cocok di ketiga bulan; akun nol memang nol; jumlah akun neraca nol; jumlah akun laba rugi sama dengan minus laba bersih kumulatif + `IDLE`; pemeriksaan silang besar `BIAYA_DISERAP` dan hubungannya dengan `HPP` cocok.
- Dari tabel akun baru, 34 akun dicocokkan sendiri-sendiri di ketiga bulan. `LISTING`, `IMBALAN`, `CKPN_BEBAN`, `AMORT_PREPAID`, `BUNGA_BANK`, `BUNGA_SEWA`, `PDPT_BUNGA`, `LAIN_LAIN`, dan `LABA_JUAL_ASET` hanya teruji lewat jumlah semua akun laba rugi.
- **Mutasi** (27 baris): ditambah satu, "energi proses tidak ikut biaya konversi yang diserap". Baris lain masih terpasang tepat satu kali. Mutasi baru pasti mengubah `BIAYA_DISERAP` karena energi proses tidak nol; belum diuji dengan mesin.
- **Cabang tak teruji yang baru:** kapitalisasi biaya pengembangan; `BIAYA_DISERAP` di bulan AKTUAL dengan varians produksi.
- **Keraguan baru:** di bulan AKTUAL varians produksi masuk akun `VARIANS`, sedangkan `BIAYA_DISERAP` tetap menurut biaya rencana; apakah hubungan kontrol laba rugi tetap berlaku belum terbukti.
