# CATATAN PENULIS KEBIJAKAN: PRD-61 (engine E2)

Status: usulan. Penulis membaca rumus registry, `masukan/`, dan `CATATAN-PAKET.md`; mesin hitung tidak dijalankan. Registry L1, L2-E2, L2-IF, akun TB, dan BP-SKEMA paket ini identik byte per byte dengan PRD-24, dan kerangka penyiap sama kecuali nama paket. Karena itu kalimat lapis umum dan uraian engine dasar mengikuti KEBIJAKAN PRD-24. Yang ditulis baru:
- lapis khusus PRD-61;
- tujuh blok engine yang kini hidup: insentif dan retur terutang dengan tagihan bruto, hak pengembalian, PPnBM, garansi dan recall, harga USD (kit dengan bea masuk), rework, dan cadangan usang;
- pelajaran gelombang 1: definisi pos rinci, isi akun TB laba rugi, dan upah harian engine tanpa biaya shift.

`tertutup/cek_operasi.py` menghitung ulang dari masukan menurut KEBIJAKAN, lalu membandingkan 96 sel dengan keluaran mesin lama di `/tmp/p61` (boleh untuk penulis): **0 beda**. Sel yang dibandingkan: unit dihapus, volume produksi, unit masuk stasiun, input produksi, utilisasi, shift dibuka, biaya shift, harga kit, beban dan saldo garansi, liabilitas insentif dan retur, serta piutang PPnBM.

Angka pokok rakit dan uji akhir (penentu tiap bulan):

| Bulan | Utilisasi | Shift tambahan | Faktor serap |
|---|---|---|---|
| Jan | 74,8% | tidak dibuka | 0,880 (kapasitas menganggur 342,7 juta) |
| Feb | 100,09% | 1 dibuka; kekurangan hanya 0,26 jam | 1 |
| Mar | 109,8% | 1 dibuka | 1 |

Biaya shift: 180 juta × 1,065 = 191,7 juta.

Dengan tangan dicocokkan juga terhadap mesin lama:
- beban pokok laporan Januari = HPP + IDLE + AFKIR + garansi + hak pengembalian + usang (47,5128 miliar);
- LIAB_DISKON, ASET_HAK, dan PIUTANG_PPNBM unit rakitan Januari;
- akun TB kumulatif (PENJUALAN, HPP, BEBAN_NRV, K18_BEBAN_GARANSI, K20_BEBAN_HAK_KEMBALI).

## 1. Keraguan dan kemungkinan celah registry

1. **Rework mengurangi pemakaian bahan.** `PAKAI_STD` basis MASUK memakai input produksi × (1 − porsi rework). Rework 1% menurunkan pemakaian ketiga bahan unit rakitan. Itu berlawanan dengan arti bisnis rework, yang biasanya menambah pemakaian bahan. Dokumen menggambarkan rumus apa adanya (K-25).
2. **Satuan campur** (celah 2 CATATAN-PAKET).
   - Pool mutu dan uji tipe dialokasi menurut volume produksi yang menjumlah kendaraan dan suku cadang apa adanya. Akibatnya sebagian besar pool 9 jatuh ke suku cadang.
   - Hal yang sama terjadi pada pool 7 menurut luas, tetapi itu pilihan data.
   - Ditulis tegas di K-29 supaya penyusun kunci tidak "membetulkan".
3. **PPnBM tidak masuk dasar PPN dan tidak masuk piutang usaha.** Piutang PPnBM memakai hari piutang kanal; utang PPnBM memakai hari setor. Pada kanal armada (DSO 45) piutang PPnBM lebih besar dari utangnya.
   - Pungutan dari porsi internal dikecualikan. `PORSI_INTERNAL_PC` (celah 1) kosong, jadi aman.
   - Dalam aturan nyata dasar PPN bisa memuat PPnBM; model tidak memuatnya.
4. **Aset hak pengembalian memakai biaya per unit bulan itu dan hari retur terutang.** Saldo dihitung ulang tiap bulan, bukan dari mutasi. Bebannya = saldo lalu − saldo kini, sehingga bisa negatif (Februari dan Maret).
   - Barang retur tidak kembali ke persediaan dan tidak menambah produksi.
   - Aset hak pengembalian tidak punya pasangan pengurang beban pokok saat retur. Penyesuaiannya hanya lewat selisih saldo.
5. **Cadangan usang dihitung dari saldo bruto akhir × persen.** Bebannya = perubahan cadangan, sehingga bisa negatif: Maret −54,2 juta karena saldo persediaan turun.
   - Beban ini masuk akun TB `BEBAN_NRV` (label "penurunan nilai persediaan"). Akun NRV dan usang berbagi satu akun.
   - Ditulis di O.2.
6. **Garansi atas suku cadang memakai satu provisi per unit (6.000), tanpa recall.** Pemakaian provisi diambil dari saldo **awal** × porsi, bukan dari klaim. Pemakaian tidak masuk dasar PPN masukan dan tidak lewat utang; kasnya hanya terlihat di perubahan liabilitas.
7. **Pembagi tanpa penjaga.** Daftarnya: kapasitas normal (`FAKTOR_SERAP`), jumlah jam orang semua produk (`UPAH_PRODUK`), hasil kali (1 − reject) (`INPUT_RANTAI`), jumlah biaya produksi (`VARIANS_P`, hanya bulan aktual), dan volume produksi di memo `HPP_VAR`. Semuanya tidak nol di masukan ini.
8. **Basis upah kosong** untuk press dan las serta rakit dan uji akhir diperlakukan seperti BULANAN, karena `UPAH_VARIABEL` hanya menyaring JAM dan BORONG.
   - Registry tidak menyebut bawaan basis upah kosong secara tegas.
   - Ditulis di K-33 dan K-52.
9. **Shift Februari dibuka karena kekurangan 0,26 jam** (utilisasi 100,09%). Kepekaan ini terhadap pembulatan besar sekali; lihat mutasi "tidak dibulatkan ke atas".
   - Bila jam shift ikut utilisasi, faktor serap Februari 282,26/423 = 0,667, lalu ÷ 0,85 = 0,785.
   - Akibatnya muncul kapasitas menganggur di Februari dan Maret. Rancangan yang dipakai (shift tidak mengubah faktor serap) menghindari itu.
10. **Memo lapis khusus yang menyesatkan pada bulan BP.**
    - `FSLI_20` sama dengan seluruh nilai buku register (celah 3).
    - `FSLI_12` sampai `FSLI_14` dan `PERKAKAS_PENY_UNIT` memakai seluruh register (celah 4).
    - `KURS_BEDA_MEMO` tidak dibukukan.
    - Semuanya ditulis di O.1 sebagai memo, bukan laporan.
11. **TB laba rugi mencatat biaya pabrik dua kali** (menurut sifat, dan lewat HPP/IDLE/AFKIR), seperti dicatat MESIN.md §6. Bagian O.2 menyebutnya.
12. **Isian berperiode menimpa `*`**: harga dealer Maret 201 juta, dan insentif dealer unit rakitan Januari 5%, Februari–Maret 4%. Ini konvensi mesin; ditulis di K-10a, K-11, dan P(a).
13. `CATATAN-PAKET` menulis bahwa `DAFTAR-INPUT.csv` belum memuat `L2.E2.TIDAK_LEWAT`. Berkas yang ada sekarang sudah memuatnya.

## 2. Kalimat lapis umum yang diubah

Ada 26 nomor bertanda †: K-01, K-07, K-08, K-09, K-40, K-44, K-45, K-52, K-56, K-58, K-63, K-64, K-65, K-66, K-80, K-81, K-82, K-84, K-85, K-90, K-91, K-94, K-95, K-96, K-102, K-103.

Sama dengan PRD-24:
- K-82, K-84, K-85, K-102, K-103: saldo PPN dan utang PPh bertanda, pajak tangguhan bertanda.
- K-52, K-56, K-58: biaya shift masuk upah harian LANGSUNG.
- K-64, K-65, K-66.

Baru untuk PRD-61:
- **K-94**: persediaan neto cadangan usang.
- **K-95 dan K-96**: aset dan liabilitas operasi lain engine kini tidak nol (tagihan bruto, hak pengembalian, piutang dan utang PPnBM, provisi garansi, liabilitas insentif dan retur).
- **K-09**: kit USD dan memo kurs.
- **K-40**: ongkos kirim hanya untuk armada.
- **K-63**: tidak ada pelepasan.
- **K-80 dan K-90**: PPnBM terpisah, tanpa afal.
- **K-81 dan K-91**: kit dengan bea masuk.
- **K-01, K-07, K-08**: satuan unit, nilai yang tidak diindeks, dan skenario bahan termasuk kit.

K-50 dan K-55: hanya penanda dihapus.

## 3. Blok engine

- **Shift tambahan: ada** (rakit dan uji akhir, cadangan 1, 180 juta). Terbuka di Februari dan Maret.
- **Tarif pool mengikuti kegiatan: ada** untuk listrik (150.000), air (20.000), dan pemeliharaan mesin (80.000) per jam mesin.
- Hidup: rute (3 sel suku cadang), reject, rework, harga USD, penghapusan barang jadi, insentif dan retur terutang dengan tagihan bruto, hak pengembalian, PPnBM, garansi per unit, cadangan usang bahan dan barang jadi, basis upah JAM di stasiun cat.
- Netral (K-17): royalti, cukai dan pita, PPN hasil tembakau, NRV, kapitalisasi pengembangan, basis PROSES, borongan, afal, klaim, garansi persen pendapatan, porsi internal, beban penjualan khusus engine.

## 4. Cabang tak teruji oleh masukan ini

- **Shift**: batas cadangan mengikat; lebih dari satu shift; stasiun lain tanpa cadangan; jam satu shift nol.
- **Rute**: jam, energi, dan reject suku cadang memang kosong. Penanda rute hanya mengubah unit masuk dan keluar stasiun (pos rinci) dan cek kapasitas unit.
- **Basis upah dan basis pakai**: basis upah BORONG dan BULANAN eksplisit; tarif borongan khusus produk; basis pakai PROSES dan BAGUS.
- **Penjaga nol**: pool dengan jumlah basis nol; jumlah jam mesin nol; jam mesin stasiun nol; penjaga harga rata-rata (semua bahan punya stok awal); penjaga biaya per unit barang jadi.
- **Blok netral K-17**: semuanya; juga garansi persen pendapatan (`GARANSI_PCT`); porsi internal dan pengecualian PPnBM atas porsi itu.
- **Hak pengembalian dan usang**: porsi hak pengembalian kosong (barang retur tidak bernilai); bahan cat tanpa cadangan usang (teruji sebagai nol, tetapi tanpa saldo pembuka).
- **Varians produksi** (bulan aktual); skenario L1.17; semua cek pembanding aktual L3 dan `CEK_GARANSI_PAKAI`.
- **Lapis umum**:
  - kurs untuk valas pinjaman, sewa, dan kas; derivatif; kas dibatasi; uang muka; talangan; provisi umum;
  - pengukuran kembali dan pesangon; setoran modal; rugi fiskal awal; PPh 29; saldo PPN lebih bayar;
  - revolver (kas tetap di atas kas minimum; tidak ditarik); pelepasan aset; pendapatan lain-lain;
  - pembayaran bonus (Desember, di luar horizon); lembur STAF_PABRIK, JUAL, UMUM; batas JHT/JKK/JKM;
  - beban umum selain sewa kantor, profesional, dan ATK; alokasi biaya bersama; pajak tangguhan.

## 5. Mutasi

Ada 25 mutasi di `tertutup/MUTASI.csv` (format PRD-01). Semua `lama` ada di rumus, dan rumus hasil mutasi terbaca parser `mesin/rumus.py` (`periksa_penulis.py`).
- Uji tangkap belum dijalankan karena butuh kunci.
- `uji_mutasi_kunci.py` membaca `PRD-61/MUTASI.csv`, jadi mandor perlu menyalinnya dari `tertutup/` saat uji.

Perubahan dari pola PRD-24:
- **Dibuang**, karena tidak mengubah angka di masukan ini: sisa upah dibagi menurut jam mesin (suku cadang tanpa jam mesin maupun jam orang); borongan per unit masuk (tidak ada stasiun BORONG); basis BAGUS; dan mutasi lapis khusus PRD-24.
- **Ditambah**: upah harian memakai jam mesin, rework diabaikan, recall tanpa peluang, garansi per unit diproduksi, liabilitas insentif tanpa hari, hak pengembalian tanpa porsi, piutang PPnBM dengan hari setor, PPnBM dari pendapatan kotor, cadangan usang dari pembelian, beban usang tanpa barang jadi, bea masuk tidak masuk harga kit.

**Hanya tertangkap kunci rinci:**
- "rute diabaikan" (hanya unit masuk stasiun suku cadang).

**Tidak mengubah laba; tertangkap di neraca dan pos rinci:**
- "liabilitas insentif tanpa hari terutang": aset dan liabilitas naik sama besar.
- "piutang PPnBM memakai hari setor": hanya kanal armada; jumlah aset dan arus kas operasi berubah.

**Bergantung pada bulan:**
- Mutasi shift ("tidak dibulatkan", "tanpa indeks upah", "tidak dibayar lewat upah", "faktor serap memakai jam termasuk shift") hanya mengubah Februari–Maret.
- "overhead diserap lebih dari 100%" hanya mengubah Februari–Maret.
- "target stok bahan memakai bulan berjalan" tidak mengubah Maret secara langsung.
- "penghapusan" dan "unit dihapus tidak diganti" hanya mengubah suku cadang.

## 6. Catatan alat

- `tertutup/bangun_kebijakan.py` menyusun KEBIJAKAN.md (632 baris) dari `KEBIJAKAN-kerangka-asli.md` (salinan kerangka penyiap), `bagian_BE.md`, dan `bagian_OP.md`. Ada 48 penggantian, dan tiap penggantian diperiksa kena tepat sekali.
- `tertutup/periksa_penulis.py` memeriksa:
  - 249 id di baris Input ada di DAFTAR-INPUT, dan 14 id saldo awal ada di POS-SALDO;
  - semua 150 input engine dan lapis khusus disebut (baris DIMENSI disebut di bagian P);
  - 93 nomor K tanpa rujukan yatim;
  - POS-RINCI 40 baris cocok dengan registry;
  - tidak ada penanda atau nama fungsi rumus di dokumen.
- `tertutup/cek_operasi.py`: 96 sel dibandingkan dengan `/tmp/p61`, 0 beda.
- Registry, paket, `masukan/`, mesin, dan `alat/` tidak diubah. Potongan rumus hanya ada di `tertutup/`.

## Revisi 11

Jenis `tb`: tidak ada angka laporan yang berubah. Dokumen untuk penyusun kunci: `REVISI-11-KEBIJAKAN.md`.

- **Kalimat yang diubah:** K-16, K-34, dan O.2 (paragraf pembuka, hubungan kontrol, baris BIAYA_DISERAP, KAPITALISASI_BIAYA, ENERGI). Diubah di `bagian_BE.md` dan `bagian_OP.md`, lalu dirakit ulang dengan `bangun_kebijakan.py` yang tidak diubah.
- **Rakitan:** sebelum disunting, hasil perakit sama byte demi byte dengan `KEBIJAKAN.md`. Perakit hanya membaca `tertutup/` paket ini, jadi tidak ada bahan paket lain yang perlu dibekukan. Dokumen lama: `KEBIJAKAN-sebelum-revisi11.md`.
- **Mutasi:** kini 26 baris, masing-masing terpasang tepat satu kali. Ditambah satu: energi tidak masuk biaya konversi diserap. Mutasi energi mengubah akun BIAYA_DISERAP dan juga biaya produksi, karena keduanya membaca baris yang sama. Perubahan `MUTASI.csv` hanya di `tertutup/`; uji tangkap dengan mesin belum dijalankan (tugas mandor).
- **Pos rinci:** tetap; tidak ada id yang mati.
- **Pemeriksaan (`periksa_rev11.py`):** semua sel lama sama sebelum dan sesudah revisi (batas 0,000001 rupiah, tanpa pengecualian selain baris porsi internal lapis khusus yang dihapus dan selalu kosong). BIAYA_DISERAP, KAPITALISASI_BIAYA, kedua persamaan biaya konversi, jumlah akun neraca, dan jumlah akun laba rugi cocok di ketiga bulan. `periksa_penulis.py` tetap bersih.
- **Batas pemeriksaan:** komponen akun diambil dari baris engine di keluaran mesin, sesuai arahan jenis `tb`; ini bukan hitung tangan penuh.
- **Keraguan:** IDLE masih tanpa akun lawan, menunggu keputusan pemilik. Persamaan biaya konversi belum teruji untuk bulan aktual dengan varians produksi, dan untuk pool tanpa basis alokasi. Porsi penjualan internal di engine tetap kosong, jadi cabangnya tidak teruji.
