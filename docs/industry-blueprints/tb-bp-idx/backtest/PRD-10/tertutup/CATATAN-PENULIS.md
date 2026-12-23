# CATATAN PENULIS KEBIJAKAN PRD-10 (E3 pabrik + E4 kebun)

Ditulis paling akhir. Berkas terbuka: `KEBIJAKAN.md` (1129 baris), `POS-RINCI.csv` (39 pos). Berkas tertutup: `MUTASI.csv` (23 mutasi),
`bagian_BE.md`, `bagian_OP.md`, `bangun_kebijakan.py` (menyusun KEBIJAKAN dari `KEBIJAKAN-kerangka-asli.md`), `periksa_penulis.py`,
`hitung_tangan.py`. Berkas terlarang tidak dibuka. `masukan/`, registry, paket, mesin, dan `alat/` tidak diubah. Mesin hitung tidak dijalankan.

## Cara memeriksa yang dipakai
- Registry L1 paket ini identik dengan L1 PRD-11, PRD-06, dan OPS-78 (diff kosong). Registry E3 identik dengan PRD-11, dan E4 identik dengan PRD-06.
  Hanya L2-IF (gabungan E3 + E4) dan L3 yang baru. Karena itu kalimat lapis umum diambil dari pola OPS-78 (multi-engine) dan PRD-11 (K-64, K-65),
  lalu disesuaikan dengan antarmuka E3 + E4. Rumus L1 yang membaca L2.IF sudah dibaca satu per satu.
- `hitung_tangan.py` menghitung kedua engine dari `masukan/` menurut kalimat bagian B–E. Biaya SDM, penyusutan PABRIK, indeks, dan hari kerja lapis umum
  diambil dari keluaran mesin lama `/tmp/p10` (19 Des, **sebelum** registry dibangun ulang 20 Des). Hasilnya 687 sel engine cocok, 0 beda (tol. 1e-6 relatif),
  termasuk semua pos rinci. Risiko: blok baru di registry 20 Des dianggap netral (kata mandor). Bila ternyata tidak netral, kalimat lapis umum
  tentang penjaga pembagi dan kebutuhan operator dengan shift perlu dibaca ulang. Untuk E3, kebutuhan operator dengan shift tetap memo, dan shift tidak dibuka di sini.
- Lapis umum tidak dihitung ulang tangan oleh penulis. Kalimatnya sama dengan paket yang kuncinya cocok penuh, ditambah penyesuaian antarmuka.

## Keraguan dan kemungkinan celah registry (kebijakan menggambarkan rumus apa adanya)
1. **Populasi-hari mencampur pokok dan hektare** (CATATAN-PAKET celah 1). Hal ini memengaruhi tiga hitungan:
   - basis pool 4, 6, dan 9 kebun;
   - tarif pool bergerak listrik dan sanitasi (dikali jumlah populasi-hari semua kohort);
   - utilisasi rata-rata hamparan.

   Akibatnya petak tebu hampir tidak memikul pool itu. Kalimat K-129, K-129a, dan K-123 menyebutnya terang-terangan supaya penyusun tidak "membetulkan" satuannya.
2. **Sisip ke kohort berisi mengulang umur seluruh kohort** (celah 2). Umur blok karet belum menghasilkan turun dari 931 ke 134 hari di Februari. Di sini tidak berdampak uang
   (porsi menghasilkan 0). Kalimat K-121 menyebut aturan ini.
3. **Bahan penolong berlabel "per kg masuk" tetapi dikali kg barang jadi** (celah 3). K-24 menulis perilaku rumus. Penyusun yang mengikuti label akan meleset.
4. **Kuantitas transfer tidak ditautkan** (K-142). Porsi kanal kebun diisi 34 digit supaya volume ke pabrik sama dengan pembelian unit bahan kebun sendiri.
   Penyusun yang membulatkan porsi kanal akan mendapat selisih kecil di penjualan internal dan pembelian bersih. Penyusun harus memakai isian apa adanya,
   dan presisi float biasa sudah cukup untuk toleransi kunci.
5. **Harga transfer = harga pokok rata-rata kebun bulan itu**, termasuk nilai stok awal hasil kebun (bukan biaya produksi bulan itu). Penyusun harus menghitung
   seluruh kebun sampai K-136b sebelum harga bahan pabrik. Urutan hitung ditulis di awal bagian B.
6. **Satu porsi bersama membagi semua biaya SDM pabrik, termasuk penyusutan PABRIK** (OPS-62 no. 3, OPS-49 no. 2). Dua akibatnya: 62% penyusutan pabrik gula dan dryer dipikul kebun,
   dan 38% upah borongan dan premi kebun dipikul pabrik. Ditulis di K-141 dan K-52.
7. **Porsi bulan kosong di petak tebu keprasan.** Hektare yang ditebang tidak mengurangi populasi-hari bulan itu, dan kg tebang dinilai pada biomassa akhir bulan.
   Ini rumus apa adanya (K-120, K-121).
8. **Memo beban sadap, tebang, dan panen (L3) tidak memakai indeks upah**, sedangkan upah harian kebun di laporan memakainya. Memo ini juga menjumlah dimensi `s` E4 dengan `p` E3.
   Ditulis di O.3 sebagai peringatan.
9. **Cek kapasitas pemurnian gula negatif** karena data kapasitas per jam (skala keluaran gula). Cek ini hanya memo (K-38).
10. **Nama akun TB kebun memakai istilah peternakan** (OVH_T_*, BEBAN_DEPLESI, SUSUT_PERS); isinya dipetakan di O.2.
11. **Label registry E4 masih "ekor/kandang".** POS-RINCI memakai label registry (wajib cocok), jadi O.1 menerangkan artinya.
12. **Pos rinci tarif borongan memakai baris lapis khusus** L3.PRD10.TARIF_UPAH_POPULASI, karena L2.E4.TARIF_UPAH_EKOR bertipe ASUMSI dan pemeriksa POS-RINCI menuntut RUMUS. Nilainya sama.

## Mutasi yang hanya tertangkap kunci rinci
- `kg masuk tahap tanpa penanda rute` (L2.E3.INPUT_STASIUN). Di tahap yang tidak dilalui, jam mesin, jam orang, energi, dan produk ikutan per kg kosong, jadi tidak ada uang yang pindah.
  Mutasi ini hanya mengubah kg masuk per tahap (pos rinci) dan cek kapasitas (memo).
- Perkiraan: 22 mutasi lain mengubah laba, neraca, atau arus kas. Mutasi ini belum diuji dengan mesin (penulis dilarang menjalankannya), jadi `uji_mutasi_kunci.py` perlu dijalankan
  oleh mandor sesudah kunci ada. Salin `tertutup/MUTASI.csv` ke akar paket bila skrip membaca dari sana.
  Mutasi yang paling mungkin lolos laporan:
  - `stok target hasil kebun dari hasil bulan berikut`: hanya menggeser volume jual dan persediaan kebun, tetapi tetap mengubah laba lewat harga pokok rata-rata;
  - `upah harian pabrik dari jam orang semua tahap`.

## Cabang tak teruji oleh masukan ini
- **E3:**
  - shift cadangan dan biaya shift, termasuk pembulatan ke atas;
  - tahap BORONG, tarif borongan per tahap dan per produk;
  - rework, harga USD, kontrak progres, royalti, cukai dan pita, PPN harga eceran, cadangan NRV, kemasan beredar, aset dan provisi engine;
  - beban penjualan khusus;
  - rendemen kosong di tahap yang dilalui, dan pool tanpa basis yang masuk beban kapasitas menganggur;
  - porsi internal pabrik.
- **E4:**
  - nilai wajar (termasuk penyesuaian dilepas saat tebang), kemitraan plasma, penjualan afkir, culling, mati saat tanam, hari hamparan kosong;
  - bobot saat masuk, dosis sekali per populasi masuk, harga USD, susut pengolahan, klaim dan retur kebun, beban penjualan khusus;
  - faktor serap kebun di bawah 1 (utilisasi selalu di atas normal);
  - porsi dikapitalisasi antara 0 dan 1;
  - batas bawah sisa hari produksi;
  - panen pada kohort yang sekaligus diamortisasi, dan sisip pada kohort menghasilkan;
  - pool kebun tanpa basis;
  - jam kurang di Januari dan Maret (nol); jam kurang hanya diuji di Februari.
- **Lapis umum:**
  - uang muka pelanggan dan pemasok, piutang talangan;
  - PPh 29, rugi fiskal, pajak tangguhan, PPh final;
  - setoran modal, pencairan pinjaman, penarikan revolver (rekening koran hanya dilunasi di Januari);
  - provisi umum, derivatif, valas, alokasi biaya bersama entitas, jumlah orang khusus, pengukuran kembali imbalan kerja;
  - saldo PPN lebih bayar.

## Yang belum dikerjakan
- Pengecekan angka lapis umum penuh terhadap keluaran mesin (hanya engine yang dihitung ulang).
- Uji mutasi dengan mesin.

## Revisi 11 (paket jenis `tb`, 22 Des 2026)
- **Yang berubah:** hanya bagian O.2: baris dan definisi akun `BIAYA_DISERAP`, hubungan kontrol TB, dan satu kalimat tentang dua akun hak bahan yang nol beserta isiannya. Kalimat lama "TB tidak seimbang menurut fungsi" diganti karena kini salah. Tidak ada K-nn yang berubah: rumus `BIAYA_PROD` dan `BIAYA_KOTOR` hanya dikelompokkan ulang, nilainya sama. `POS-RINCI.csv` tetap.
- **Perakit:** `bangun_kebijakan.py` hanya membaca `tertutup/` paket ini; sebelum disunting rakitannya sama byte demi byte dengan KEBIJAKAN. Yang disunting: `bagian_OP.md`. Versi lama: `KEBIJAKAN-sebelum-revisi11.md`.
- **Mutasi:** semua mutasi lama masih terpasang tepat satu kali. Ditambah dua, satu per sumber akun baru: "biaya konversi budidaya tanpa overhead" (`L2.E4.BIAYA_KONVERSI`) dan "biaya konversi pabrik tanpa energi" (`L2.E3.BIAYA_KONVERSI`); jumlah kini 25. Keduanya juga mengubah biaya produk dan laporan, bukan hanya akun TB. Belum diuji dengan mesin (tugas mandor).
- **Pemeriksaan:** `periksa_rev11.py` semua cocok: 10455 sel hasil dan 405 sel TB lama sama; `BIAYA_DISERAP` cocok di tiga bulan lewat dua jalur (komponen menurut O.2, dan biaya SDM LANGSUNG + energi + seluruh pool dikurangi beban kapasitas menganggur); akun neraca nol; akun laba rugi + laba bersih kumulatif = saldo `IDLE`. Komponen diambil dari keluaran mesin, jadi ini bukan hitung tangan penuh.
- **Keterbatasan:** `hitung_tangan.py` tidak diubah, jadi belum menghitung akun `BIAYA_DISERAP`.
- **Keraguan baru:** jalur kedua dan hubungan kontrol laba rugi TB hanya berlaku bila porsi biaya bersama kedua engine berjumlah 1. Bila tidak, menurut penalaran atas rumus (tidak diuji), biaya bersama yang tidak terbagi tetap ada di akun menurut sifat tetapi tidak masuk laba, sehingga selisih TB bertambah sebesar itu. Bulan berstatus AKTUAL dengan varians tidak teruji.
