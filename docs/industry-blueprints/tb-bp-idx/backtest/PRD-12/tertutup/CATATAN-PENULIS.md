# CATATAN PENULIS KEBIJAKAN: PRD-12 (engine E3)

Status: usulan. Penulis membaca rumus registry (L1, E3, IF, L3 PRD-12), `mesin/MESIN.md`, `kerja/RUTE-PRODUK.md`, dan `CATATAN-PAKET.md`; mesin hitung tidak dijalankan. Masukan (`masukan/`) dibaca, tidak diubah. Penyusun kunci tidak boleh membaca berkas ini.

## 1. Keraguan dan kemungkinan celah registry

1. **Pola PRD-01 belum memuat perlakuan pajak bertanda.** Kartu tugas menyebut K-82/84/85/95/96/102 di `PRD-01/KEBIJAKAN.md` sudah dicocokkan ke L1, tetapi teks yang ada di berkas itu masih kalimat kerangka lama (PPN dan PPh lebih bayar sebagai aset, pajak tangguhan negatif sebagai liabilitas). Rumus L1 paket ini (identik dengan L1 PRD-01): saldo PPN dan utang PPh masuk `MK_LIAB` bertanda, tidak ada bagian lebih bayar di `MK_ASET`, dan saldo pajak tangguhan bertanda di jumlah aset. Kebijakan PRD-12 mengikuti rumus (pola OPS-67). Pada masukan ini saldo pajak tangguhan kosong; PPN bisa lebih bayar di bulan tertentu (ekspor tanpa PPN keluaran), sehingga perbedaan ini bisa terlihat di aset dan liabilitas modal kerja. Mandor perlu meninjau teks PRD-01.
2. **Loss ekstraksi tidak memakai porsi bungkil** (celah 2 CATATAN-PAKET). Rendemen ekstraksi = kadar − zat tersisa × porsi ampas dan onggok. Untuk minyak kasar (porsi bungkil 42%, porsi ampas 3%) loss menjadi sangat kecil dan bungkil tidak mengurangi rendemen. Kebijakan K-21 menuliskannya apa adanya; satu mutasi menguji bahwa bungkil memang tidak ikut.
3. **Satu harga bahan segar, satu harga kemasan, dan satu harga grade bawah untuk semua produk** (celah 1). Bahan dan harga tidak berdimensi produk; sak 25 kg dan jeriken 20 kg berharga sama.
4. **Arti rafaksi.** Label harga "per kg bayar", tetapi rumus membagi harga dengan (1 − rafaksi), sehingga harga per kg yang dipakai lebih tinggi dari harga bayar. Penafsiran yang cocok dengan rumus: satuan pembelian dan pemakaian adalah kg bersih, dan harga per kg kotor dibayar penuh. Kalau maksud bisnisnya "kg dibayar = kg diterima × (1 − rafaksi)", harga per kg diterima seharusnya lebih rendah. Selain itu kotoran juga dikeluarkan lagi sebagai produk ikutan "kulit dan kotoran" di persiapan. Ditulis apa adanya (K-26).
5. **Upah langsung dan biaya shift dibagi menurut jam orang semua tahap**, termasuk tahap BULANAN. Biaya shift tambahan ekstraksi di Maret ikut terbagi ke produk menurut jam orang semua tahap, bukan menurut jam ekstraksi.
6. **Kemasan dalam analisis per kg dihitung dua kali dan tidak ada overhead per kg** (celah 5); biaya per kg per grade = biaya per kg barang jadi (celah 6). Hanya memo (bagian O).
7. **Pembagi tanpa penjaga:** jumlah jam orang semua produk (upah langsung), hasil kali rendemen efektif hilir (kg masuk rantai), utilisasi kapasitas normal (faktor serap), jumlah biaya produksi (pembagian varians), dan volume produksi di bagian variabel beban pokok (memo). Semuanya tidak nol pada masukan ini.
8. **Bagian mengikuti kegiatan tanpa jam mesin.** Bila jumlah jam mesin semua produk nol, bagian bertarif juga nol (tarif × jam), jadi tidak ada kebocoran. Tetapi pool dasar dengan jumlah basis nol masuk beban kapasitas menganggur (K-32 butir 4); tidak teruji di sini.
9. **Rendemen kosong lewat lapis khusus.** K-21 menyebut rendemen persiapan atau porsi grade utama yang tidak diisi berarti 1. Itu berlaku bila sel tujuan yang diisi baris lapis 3 kosong tetap terbaca "kosong" oleh mesin. Dari `MESIN.md` §2–§3.3 tampaknya begitu, tetapi belum teruji (semua rendemen terisi di masukan ini).
10. **Pekerja harian, kapasitas per jam, dan operator per lini hanya memo.** CEK_HC di lapis umum dan cek kapasitas engine tidak memengaruhi laporan. Biaya pekerja harian sepenuhnya berasal dari jam orang di tahap JAM.
11. **Ekspor:** porsi kena PPN nol untuk kanal, tetapi produk ikutan tetap kena PPN penuh, juga bila dijual ke luar negeri. Ini cocok dengan rumus L1.
12. **`BERIKUT` di Maret** memakai nilai Maret sendiri dan memberi 4 peringatan. Ini sesuai K-03.
13. **Akumulasi penyusutan pembuka lini ekstraksi** (1.100 jt) tidak sama dengan 66 bulan × 25 jt sejak 2021-07. Model memakai akumulasi register apa adanya, dan penyusutan bulanan tetap 25 jt. Ini bukan celah rumus, tetapi angka masukan yang tidak konsisten secara internal.

## 2. Kalimat lapis umum yang diubah

22 nomor bertanda †: K-01, K-07, K-08, K-40, K-44, K-45, K-52, K-56, K-58, K-65, K-66, K-80, K-81, K-82, K-84, K-85, K-90, K-91, K-94, K-95, K-96, K-102.
- K-01, K-07, K-08, K-40, K-44, K-80, K-81, K-90, K-94: produk KW, pak, dan biaya retur diganti kg, produk ikutan, dan beban olah serta jual produk ikutan. K-07 dan K-08 juga memuat tarif pool dan biaya shift.
- K-52, K-56, K-58: borongan dihitung per kg keluar tahap BORONG; tarif borongan per produk (kosong) dan biaya shift tambahan masuk upah LANGSUNG.
- K-45: rujukan amortisasi biaya dibayar di muka dari K-63 dibetulkan menjadi K-65. K-65 menambah sisa masa saldo pembuka (`L1.12.SISA_MASA_AWAL`). K-66 menegaskan bahwa bagian bertarif ikut akrual.
- K-82, K-84, K-85, K-95, K-96, K-102: saldo pajak bertanda (lihat butir 1.1).
- Penanda dibuang tanpa perubahan isi: K-50, K-55. Tidak diubah: K-02 sampai K-06, K-09, K-41 sampai K-43, K-51, K-53, K-54, K-57, K-60 sampai K-64, K-67, K-68, K-70 sampai K-72, K-83, K-86, K-87, K-92, K-93, K-100, K-101, K-103, K-104.

## 3. Blok engine: hidup, netral, memo

- **Shift tambahan: ada.** Cadangan 1 shift di ekstraksi dan di pengeringan. Menurut hitungan pemeriksa `tertutup/hitung_cabang.py` (bukan kunci), hanya ekstraksi di Maret yang membuka 1 shift: kekurangan ±13,9 jam, dibulatkan ke atas menjadi 1 shift, biayanya 24 jt × 1,05. Pengeringan tidak pernah kurang jam.
- **Tarif pool mengikuti kegiatan: ada.** Ketiga tarif (listrik, air, pemeliharaan mesin) diisi per jam mesin.
- **Rute: ada.** Minyak kasar tidak melalui pengeringan.
- **Hidup:** empat produk, tiga kanal, empat produk ikutan, dua bahan dengan rafaksi dan selisih pakai, tiga energi, sepuluh pool dengan porsi variabel di lima pool, faktor serap di bawah 1 hanya di Januari (utilisasi penentu ±70,3% lawan kapasitas normal 85%), susut opname, dan basis upah JAM, BORONG, dan BULANAN.
- **Netral:** proses ulang, harga USD, tarif borongan per produk, penjualan internal, beban jual khusus kanal, dan semua blok K-17.

## 4. Cabang tak teruji oleh masukan ini

Menurut `tertutup/hitung_cabang.py`, semua angka berikut positif di ketiga bulan: volume produksi, pembelian bahan, dan produk ikutan terjual. Karena itu cabang berikut tidak teruji:
- batas nol volume produksi, pembelian bahan, dan penjualan produk ikutan;
- shift cadangan yang membatasi. Di Maret hasil pembulatan sama dengan cadangan (1 = 1), sehingga batas cadangan tidak terbedakan;
- cadangan kosong lawan cadangan terisi tanpa kekurangan jam (pengeringan: terisi, tidak kurang; dua tahap lain: kosong). Keduanya bernilai nol;
- faktor serap 1 lawan di atas 1: batas 1 teruji di Februari dan Maret;
- pool dengan jumlah basis nol (ke beban kapasitas menganggur), dan bagian bertarif dengan jumlah jam mesin nol;
- rendemen kosong (dianggap 1; butir 1.9), kadar kosong, dan isi per sak kosong (kemasan nol);
- rafaksi 100% (harga nol) dan harga rata-rata dengan penyebut nol;
- proses ulang, harga USD dan kurs, tarif borongan per produk, skenario L1.17 (semua kosong), dan penjualan internal;
- semua blok K-17 (kontrak, royalti, cukai dan pita, PPN harga eceran, cadangan NRV, kemasan beredar, aset dan provisi engine);
- pembanding aktual dan varians (bulan BP);
- lapis umum: uang muka pelanggan dan pemasok, provisi, derivatif, kas dibatasi lain, valas, talangan, biaya bersama grup, rugi fiskal, PPh 29, pajak tangguhan, setoran modal, pencairan pinjaman, pengukuran kembali imbalan kerja, bonus dibayar (bulan bonus 12), dan batas BPJS Kesehatan (dasar upah semua kelompok di bawah 12 jt). Batas JP mengikat untuk kelompok UMUM.

## 5. Mutasi

26 mutasi di `tertutup/MUTASI.csv` (format PRD-01). `tertutup/periksa_penulis.py` menegaskan bahwa semua `lama` ada di rumusnya dan rumus hasil mutasi terbaca parser `mesin/rumus.py`. Uji tangkap belum dijalankan karena butuh kunci. Semua mutasi dipilih supaya mengubah angka pada masukan yang ada:
- shift, dibulatkan dan tanpa indeks: Maret;
- faktor serap memakai jam termasuk shift: Maret;
- faktor serap tanpa batas: Februari dan Maret;
- loss memakai porsi bungkil: hanya minyak kasar.

**Hanya tertangkap kunci rinci:**
- "penanda rute diabaikan untuk unit masuk tahap". Kg masuk pengeringan minyak kasar menjadi tidak nol, tetapi isian jam, energi, dan koefisien minyak kasar di pengeringan kosong, sehingga tidak ada pos laporan yang berubah. Hanya `L2.E3.INPUT_STASIUN` di `POS-RINCI.csv` yang menangkapnya.

**Mungkin hanya rinci (angka laporan berubah kecil):**
- "upah langsung dibagi menurut jam mesin". Jumlah upah langsung tetap; yang berubah hanya pembagian ke produk, dan lewat itu saldo WIP dan barang jadi.

**Tidak dipasang:** mutasi PRD-01 tentang harga rata-rata kelas mutu tidak berlaku (blok itu tidak ada di PRD-12). Mutasi proses ulang juga tidak dipasang (input kosong, tidak mengubah angka).

## 6. Catatan alat

- `tertutup/bangun_kebijakan.py`: menyusun KEBIJAKAN.md dari `KEBIJAKAN-kerangka-asli.md` (salinan kerangka penyiap) + `bagian_BE.md` + `bagian_OP.md`. Tiap penggantian diperiksa kena tepat sekali. KEBIJAKAN.md berisi 495 baris.
- `tertutup/periksa_penulis.py` (dari pola OPS-67). Hasilnya:
  - id di baris Input ada di DAFTAR-INPUT (210 id), dan id saldo awal ada di POS-SALDO (7);
  - semua 142 input engine dan lapis khusus disebut, dan tidak ada rujukan K tanpa definisi (85 K);
  - POS-RINCI (38 baris) cocok dengan registry;
  - tidak ada penanda atau nama fungsi rumus di dokumen. Hanya id DIMENSI yang disebut di luar baris Input (di bagian P).
- `tertutup/hitung_cabang.py`: hitungan pemeriksa engine dari masukan, dengan float, untuk menentukan cabang yang hidup. Bukan kunci, dan tidak dibandingkan dengan mesin. Angkanya cocok dengan ringkasan CATATAN-PAKET (utilisasi 70,3/92,0/101,8%; 1 shift Maret; kapasitas efektif ekstraksi 700.378 kg lawan masuk 476.629 kg).
- Registry, paket, masukan, mesin, dan `alat/` tidak diubah. `MUTASI.csv` hanya ada di `tertutup/`. `uji_mutasi_kunci.py` membaca `PRD-12/MUTASI.csv`, jadi mandor perlu menyalinnya saat uji.

## Revisi 11 (jenis `tb`)

**Berubah:** K-34 (nama "biaya konversi" dan rujukan ke akun BIAYA_DISERAP), K-17 (blok hak ambil-atau-bayar bahan, kosong), dan bagian O, subbagian baru "Isi akun TB laba rugi" (di akhir bagian O). Potongan `bagian_BE.md` dan `bagian_OP.md` yang disunting, lalu `bangun_kebijakan.py` dijalankan.

**Rakitan:** sebelum disunting, rakitan sama byte demi byte dengan `KEBIJAKAN.md`. Perakit hanya membaca `tertutup/` paket ini, jadi tidak ada bahan paket lain yang perlu dibekukan. Naskah lama disimpan di `KEBIJAKAN-sebelum-revisi11.md`.

**Mutasi:** semua mutasi lama masih terpasang. Ditambah satu: "biaya konversi diserap tanpa energi proses" (`L2.E3.BIAYA_KONVERSI`), sehingga menjadi 27. `MUTASI.csv` ditambah langsung. Baris itu juga dibaca biaya produksi, jadi mutasinya mengubah akun BIAYA_DISERAP sekaligus persediaan dan beban pokok. Uji tangkap dengan mesin belum dijalankan. `MUTASI.csv` di akar paket belum memuat baris ini.

**Pemeriksaan** (`periksa_rev11.py`):

```
COCOK hasil.csv: 6468 dari 6468 sel lama sama; id baru: ['L2.E3.BAYAR_HAK_BAHAN', 'L2.E3.BIAYA_KONVERSI', 'L2.E3.HANGUS_HAK_BAHAN', 'L2.E3.PAKAI_HAK_BAHAN', 'L2.E3.SALDO_HAK_BAHAN']
COCOK tb_akhir.csv: 366 dari 366 sel lama sama; id baru: ['BIAYA_DISERAP', 'K3_BEBAN_HAK_BAHAN', 'K3_HAK_BAHAN']
COCOK BIAYA_DISERAP = minus (upah langsung + energi + overhead per produk): 3 dari 3 bulan 
COCOK BIAYA_DISERAP arah kedua (SDM LANGSUNG + energi + pool - menganggur): 3 dari 3 bulan 
COCOK K3_HAK_BAHAN nol: 3 dari 3 bulan 
COCOK K3_BEBAN_HAK_BAHAN nol: 3 dari 3 bulan 
COCOK semua akun TB ada di AKUN-TB.csv
COCOK jumlah akun neraca nol: 3 dari 3 bulan 
COCOK jumlah akun laba rugi + laba bersih kumulatif = saldo IDLE: 3 dari 3 bulan 
      sisa (juta): [25.061, 25.061, 25.061] | BIAYA_DISERAP (juta): [-413.614, -900.69, -1449.693]
COCOK HPP + AFKIR + HPP_IKUTAN = bahan + konversi - kenaikan persediaan: 3 dari 3 bulan 
COCOK isi akun laba rugi menurut bagian O (akun lain nol): 228 dari 228 sel
COCOK mutasi: 27 dari 27 potongan ada tepat satu kali 
COCOK pos rinci hidup: 38 dari 38 
COCOK baris lama KEBIJAKAN yang diubah: 3, semuanya di K-17, K-34, dan isi akun TB 
SELESAI: semua cocok
```

Nilai BIAYA_DISERAP dihitung dari baris engine menurut kalimat kebijakan, dari dua arah. Ini bukan hitung tangan penuh dari masukan.

**Batas dan keraguan:**
- IDLE tetap tanpa akun lawan. Selisihnya menunggu keputusan pemilik (`REVISI-11b.md` bagian 5).
- Blok hak ambil-atau-bayar bahan kosong, jadi cabangnya tidak teruji di masukan ini.
- Varians produksi nol di bulan BP. Hubungan akun BIAYA_DISERAP dengan varians di bulan aktual tidak teruji.
