# CATATAN PENULIS KEBIJAKAN: PRD-17 (engine E2)

Status: usulan. Penulis membaca rumus registry, `masukan/`, dan `CATATAN-PAKET.md`; mesin hitung tidak dijalankan. Keluaran mesin lama di `/tmp/p17` (dibuat sesudah pengganjal dicabut: laba bersih 72.283.568 / 30.406.916 / 138.841.630, sama dengan tabel "baru" CATATAN-PAKET) dipakai untuk memeriksa kalimat sendiri, terutama isi akun TB (O.3). `tertutup/cek_operasi.py` menghitung kasar alur unit, henti, jam, utilisasi, shift, harga landed, dan harga daftar menurut KEBIJAKAN, lalu membandingkannya dengan `/tmp/p17`: semua cocok. Utilisasi molding 81,4% (Jan), 102,5% (Feb), 102,4% (Mar); kekurangan jam molding ±0,05 shift di Feb dan Mar, dibulatkan ke 1 shift (biaya 42 juta × 1,06).

## 1. Keraguan dan kemungkinan celah registry

1. **Harga jual terikat resin** (`L3.PRD17.HARGA_JUAL_RESIN`). Label "porsi perubahan harga resin diteruskan", tetapi rumus mengalikan porsi itu ke **seluruh** biaya resin per pcs, bukan ke perubahannya terhadap harga dasar. Dengan porsi 0,8 (botol), 20% biaya resin tidak pernah masuk harga. Resep resin mentah (tanpa regrind, reject, selisih pemakaian) dan harga beli bulan itu (bukan rata-rata). Masterbatch, tinta, film laminasi, perekat tidak ikut. K-10a menulis rumus apa adanya.
2. **Regrind mengurangi semua bahan berbasis MASUK** (celah 4 CATATAN-PAKET): masterbatch ikut berkurang, padahal regrind biasanya sudah berwarna sebagian dan hanya menggantikan resin baru. Selain itu reject yang di-regrind tetap dihitung sebagai afal terjual (K-15): satu unit reject bisa "dipakai ulang" lewat regrind **dan** dijual. Rumus apa adanya.
3. **Borongan potong dan kantong** (20 per pcs keluar) adalah tafsiran pencabut pengganjal, menurut CATATAN-PAKET belum dikonfirmasi pemilik. Akibatnya paket tidak punya stasiun berbasis JAM sama sekali; tarif jam harian 22.000 terisi tetapi tidak terpakai.
4. **Shift tambahan untuk kekurangan kecil**: kekurangan ±22–25 jam (±5% satu shift) membuka satu shift penuh 44,5 juta per bulan. Biaya shift dibagi ke produk menurut jam mesin **di molding** (ember menanggung bagian besar), sedangkan sisa upah langsung menurut jam orang semua stasiun. Shift tidak mengubah utilisasi dan faktor serap, jadi Feb–Mar faktor serap tetap 1 walau jam efektif naik ±50%.
5. **Golongan stasiun dan jam mesin molding**: jam mesin molding diisi oleh baris berselektor anggota tetap `molding`, terlepas dari golongan SIKLUS; stasiun lain bergolongan SIKLUS tidak punya sumber jam mesin (nol). Golongan SIKLUS di luar molding tidak bermakna. Baris pengisi jam mesin lain menyaring golongan LAIN dua kali (di rumus dan di sasaran), tidak salah tetapi berlebih.
6. Cek pembanding aktual lapis khusus berkatalog "Hanya bulan AKTUAL" tidak menjaga status bulan (celah 3 CATATAN-PAKET); tidak dinilai mesin pada bulan BP.
7. **Penyusutan cetakan per pcs** kini berpenjaga (umur shot × cavity), jadi kantong nol, bukan galat; CATATAN-PAKET bagian "celah yang tersisa" menggambarkan keadaan sebelum penjaga dipasang. Kebijakan mengikuti registry sekarang.
8. Berat film dari ketebalan hanya cocok dengan gram bila satuannya mikron × g/cm³ × m² (50 × 0,92 × 0,25 = 11,5 = berat BOM kantong); faktor satuan tidak tertulis di registry. Memo saja.
9. Kanal `daring` ada di catatan registry tetapi tidak di `anggota.csv`; tidak berpengaruh (daftar resmi dari anggota.csv).
10. Pembagi tanpa penjaga yang tersisa di engine: kapasitas normal, jumlah jam orang semua produk, hasil kali (1 − reject), jumlah biaya produksi (varians, bulan aktual), volume produksi di memo beban pokok variabel. Tidak nol di masukan ini.
11. Aset hak guna dihitung ulang tiap bulan dari pembayaran sewa bulan itu (T-06 mesin); pembayaran sama (15 juta Feb dan Mar), jadi aman. Saldo pembuka biaya dibayar di muka diamortisasi dengan masa manfaat pembayaran baru (12 bulan) karena sisa masa saldo awal kosong.

## 2. Kalimat lapis umum yang diubah

21 nomor bertanda †: K-01, K-07, K-08, K-44, K-45, K-52, K-56, K-58, K-64, K-65, K-66, K-80, K-81, K-82, K-84, K-85, K-90, K-95, K-96, K-102, K-103 (sama dengan PRD-22 kecuali K-91 tidak diubah karena tidak ada jasa subkon, dan kalimat kanal ekspor dihapus dari K-80/K-90).
- K-82, K-84, K-85, K-95, K-96, K-102, K-103: saldo PPN dan utang PPh bertanda di liabilitas modal kerja, pajak tangguhan bertanda di jumlah aset (registry L1 paket ini identik dengan PRD-22, yang kuncinya cocok 264/264).
- K-44, K-80, K-81, K-90: biaya retur dan "produk KW" diganti beban penjualan khusus engine (kosong) dan penjualan afal. K-81, K-66: overhead tunai termasuk bagian mengikuti kegiatan.
- K-52, K-56, K-58: biaya shift tambahan masuk upah harian LANGSUNG **di lapis umum**; K-52 kini menyebut tegas bahwa pos rinci upah harian dan borongan engine tidak memuat biaya shift (pelajaran PRD-22).
- K-45: rujukan amortisasi biaya dibayar di muka dikoreksi ke K-65. K-65: aturan sisa masa saldo awal. K-64: pembayaran sama tiap bulan; sewa gudang bertujuan PABRIK.
- K-40: hanya ditambah "semua produk" (tanpa †). K-09, K-50, K-55: hanya penanda dihapus.

## 3. Blok engine

- **Shift tambahan: ada** (K-22a). Hanya molding (cadangan 1); terbuka Februari dan Maret.
- **Tarif pool mengikuti kegiatan: ada** untuk listrik, air dan utilitas, pemeliharaan mesin (K-29a), per jam mesin.
- Hidup: rute (7 sel tidak lewat), reject per stasiun, basis pakai MASUK dan PROSES, regrind, harga landed (potongan lot, ongkos angkut, susut terima), harga jual terikat resin, resep dari berat BOM, jam mesin dari siklus dan cavity, setup, basis upah BULANAN dan BORONG, sepuluh pool, faktor serap (Januari 0,9575, beban menganggur ±10,1 juta), WIP hari, rata-rata tertimbang bahan dan barang jadi, penjualan afal, potongan, klaim, retur.
- Netral (K-17): rabat dan retur terutang, hak pengembalian, garansi, royalti, PPnBM, cukai dan pita, PPN hasil tembakau, penurunan nilai dan usang, kapitalisasi pengembangan, penghapusan barang jadi, tarif borongan khusus produk, harga USD, penjualan internal, beban penjualan khusus engine.

## 4. Cabang tak teruji oleh masukan ini

- Basis upah JAM (tidak ada stasiun berbasis JAM; tarif jam harian tidak menggerakkan angka); basis pakai BAGUS; tarif borongan khusus produk; basis upah kosong.
- Batas shift cadangan mengikat (shift dibutuhkan > cadangan); stasiun lain tanpa cadangan; jam satu shift nol.
- Molding bergolongan LAIN (aturan "anggota tetap menang"); stasiun bergolongan SIKLUS selain molding; cavity kosong untuk produk yang **lewat** molding.
- Pool dengan jumlah basis nol (seluruh pool ke beban menganggur); jumlah jam mesin nol pada bagian mengikuti kegiatan.
- Penjaga harga rata-rata bahan dan biaya per unit barang jadi; pembelian bahan dan volume produksi pada batas nol; harga landed dengan susut 100%.
- Afkir dan penghapusan barang jadi; varians produksi (bulan aktual); semua blok K-17.
- Lapis umum: skenario L1.17, kurs dan valas, derivatif, kas dibatasi, uang muka, talangan, provisi, pengukuran kembali imbalan kerja, setoran modal, rugi fiskal awal, PPh 29, PPh tahun berjalan pada batas nol, pelunasan revolver (revolver baru ditarik Maret) dan batas plafon, bonus (bulan bayar Desember di luar horizon), lembur kelompok STAF_PABRIK, JUAL, UMUM, batas upah BPJS Kesehatan (dasar upah tertinggi ±11,1 juta < 12 juta), beban umum selain sewa kantor, jasa profesional, dan ATK, alokasi biaya bersama antarentitas, komisi kanal selain distributor, listing kanal selain ritel modern.
- Semua cek pembanding aktual dan memo lapis khusus (tidak masuk kunci).

## 5. Mutasi

25 mutasi di `tertutup/MUTASI.csv` (format PRD-01): 18 di engine (sama dengan PRD-22 minus "bahan basis BAGUS", yang tidak mengubah angka karena paket ini tanpa bahan BAGUS) dan 7 di lapis khusus PRD-17. Semua `lama` ada di rumus dan rumus hasil mutasi terbaca parser `mesin/rumus.py` (`periksa_penulis.py`). Uji tangkap belum dijalankan (butuh kunci). `uji_mutasi_kunci.py` membaca `PRD-17/MUTASI.csv`, jadi mandor perlu menyalinnya dari `tertutup/` saat uji.

Tiap mutasi dipilih supaya mengubah angka pada masukan yang ada. Shift dan faktor serap teruji karena Feb–Mar membuka shift dan utilisasi penentu di atas normal; dengan jam termasuk shift, utilisasi penentu Feb–Mar turun ke ±0,68 (< 0,85), sehingga beban menganggur muncul. Overhead diserap > 100% membuat beban menganggur Feb–Mar negatif.

- "rute diabaikan" kini juga mengubah laporan: ember dan botol mendapat unit keluar di potong dan kantong yang berbasis BORONG, sehingga upah borongan naik (di PRD-22 mutasi ini hanya tertangkap kunci rinci).

**Pasti tertangkap kunci rinci, laporan bergantung pada pergeseran persediaan antarproduk:**
- "biaya shift per produk menurut jam orang" (Feb dan Mar; jumlah upah langsung tetap, pembagian ember lawan botol berubah);
- "sisa upah langsung dibagi menurut jam mesin" (jumlah upah langsung tetap).

**Bergantung pada bulan:** "target stok bahan memakai bulan berjalan" tidak mengubah Maret; "biaya shift tanpa indeks upah", "shift tidak dibulatkan", "biaya shift tidak dibayar lewat upah", "faktor serap memakai jam termasuk shift", dan "overhead diserap lebih dari 100%" hanya mengubah Februari dan sesudahnya.

## 6. Catatan alat

- `tertutup/bangun_kebijakan.py`: menyusun KEBIJAKAN.md dari `KEBIJAKAN-kerangka-asli.md` (salinan kerangka penyiap) + `bagian_BE.md` + `bagian_OP.md`; 44 penggantian, tiap penggantian diperiksa kena tepat sekali. Jangan menjalankan `alat/siapkan_backtest.py` (menimpa KEBIJAKAN); bila kerangka dibangun ulang, jalankan ulang skrip ini.
- `tertutup/bangun_pos_rinci.py`: menulis POS-RINCI.csv (40 pos) dari registry.
- `tertutup/periksa_penulis.py`: semua id di baris Input ada di DAFTAR-INPUT; id saldo awal ada di POS-SALDO; semua 156 input engine dan lapis khusus disebut; 87 nomor K tanpa rujukan yatim; POS-RINCI cocok registry; tidak ada penanda atau nama fungsi rumus di dokumen; MUTASI terbaca parser.
- `tertutup/cek_operasi.py`: hitung kasar alur unit dan kapasitas (bukan mesin), dibandingkan dengan `/tmp/p17` bila ada.
- Registry, paket, `masukan/`, mesin, dan `alat/` tidak diubah. Potongan rumus hanya ada di `tertutup/`.

## Revisi 11

Jenis `tb`. Status: USULAN.

- **Kebijakan.** K-34 (istilah biaya konversi); bagian O.3: akun `BIAYA_DISERAP`, `KAPITALISASI_BIAYA`, alur biaya pabrik di TB, dan hubungan kontrol TB.
- **Rakitan.** Sebelum disunting, `bangun_kebijakan.py` menghasilkan dokumen yang sama byte demi byte dengan KEBIJAKAN lama; perakit hanya membaca `tertutup/` paket ini, jadi tidak ada bahan yang perlu dibekukan. Yang diubah `bagian_BE.md` dan `bagian_OP.md`. Dokumen lama: `KEBIJAKAN-sebelum-revisi11.md`.
- **Pemeriksaan** (`periksa_rev11.py`): 6540 dari 6540 sel lama `hasil.csv` dan 354 dari 354 sel lama `tb_akhir.csv` sama; 6 sel TB baru. `BIAYA_DISERAP` cocok di ketiga bulan; akun nol memang nol; jumlah akun neraca nol; jumlah akun laba rugi sama dengan minus laba bersih kumulatif + `IDLE`; pemeriksaan silang besar `BIAYA_DISERAP` dan hubungannya dengan `HPP` cocok.
- **Mutasi** (26 baris): ditambah satu, "energi proses tidak ikut biaya konversi yang diserap". Baris lain masih terpasang tepat satu kali. Mutasi baru pasti mengubah `BIAYA_DISERAP` karena energi proses tidak nol; belum diuji dengan mesin.
- **Cabang tak teruji yang baru:** kapitalisasi biaya pengembangan; `BIAYA_DISERAP` di bulan AKTUAL dengan varians produksi.
- **Keraguan baru:** di bulan AKTUAL varians produksi masuk akun `VARIANS`, sedangkan `BIAYA_DISERAP` tetap menurut biaya rencana; apakah hubungan kontrol laba rugi tetap berlaku belum terbukti.
