# CATATAN PENULIS KEBIJAKAN: PRD-19 (engine E3, kertas kemasan dan karton gelombang)

Status: usulan. Penulis membaca rumus registry, `mesin/MESIN.md`, `CATATAN-PAKET.md`, `masukan/`, dan keluaran mesin lama di `/tmp/s7/a/PRD-19/` (dibuat penyiap sesudah masukan terakhir; mesin **tidak** dijalankan penulis). Registry L1, L2-E3, L2-IF, dan BP-SKEMA paket ini identik byte demi byte dengan PRD-11 (kunci cocok penuh); akun-tb-usulan hanya bertambah `K3_OVH_GL`. Karena itu bagian A dan F–N dibangun dari kerangka penyiap dengan penggantian yang sama seperti PRD-11 (`bangun_kebijakan.py`), lalu disesuaikan ke masukan PRD-19. Bagian B–E dan O–P ditulis baru.

Pemeriksaan sendiri:
- `hitung_tangan.py /tmp/s7/a/PRD-19`: pos engine dan lapis khusus dihitung menurut bagian B–E langsung dari `masukan/` (biaya SDM per kelompok dan penyusutan PABRIK diambil dari keluaran lama). Hasil: **345 dari 345 sel cocok** (toleransi 1e-6 atau relatif 1e-9): semua pos rinci (termasuk 5 pos lapis khusus), ton masuk tahap per produk × tahap, input produksi, rendemen kumulatif, harga per ton uap, pendapatan neto per produk × kanal, tiga bulan.
- Isi akun TB laba rugi bagian O.2 dicocokkan ke `tb_akhir.csv` lama untuk 13 akun yang dipengaruhi engine (kumulatif Maret, tanda): semua cocok.
- `periksa_penulis.py`: semua id di dokumen ada di DAFTAR-INPUT/POS-SALDO/POS-RINCI dan registry, semua 177 input engine dan lapis khusus disebut di baris Input, tanpa sisa penanda, tanpa fungsi rumus, semua rujukan K-nn terdefinisi (87 K), POS-RINCI (40) cocok registry, 24 MUTASI terbaca parser dan teks lamanya ada di rumus.

## 1. Keraguan dan kemungkinan celah registry

1. **Potongan lot bekerja terbalik dari labelnya.** `POTONGAN_LOT` ("potongan harga lot kadar sampah tinggi") masuk ke refaksi, sehingga harga OCC = harga landed ÷ (1 − 2%), **naik** 2%, bukan turun. Kalau maksudnya diskon harga, rumus seharusnya mengalikan (1 − potongan). Kebijakan (K-25) menggambarkan hitungan apa adanya dan menyebut perbedaannya.
2. **Broke (REWORK_PCT) mengurangi semua bahan jalur per ton masuk**, tidak hanya OCC, dan tidak mengubah ton masuk tahap, jam, energi, atau rendemen. Di masukan ini hanya OCC terkena (resep roll kertas kemasan nol). Secara fisik broke 3% menambah beban pulper dan mesin; model mengabaikannya. Ditulis apa adanya (K-24).
3. **Kertas roll converting tidak terhubung ke produksi kertas sendiri** (celah 3 CATATAN-PAKET): dibeli pada harga transfer seperti bahan luar, stok kertas kemasan tidak berkurang, tidak ada eliminasi. Juga **resep kertas "per ton masuk converting" masuk ke resep per ton input produksi** (celah 4): benar hanya karena input produksi = ton masuk rantai di tahap pertama daftar dengan rendemen tahap tak dilalui = 1. Bila karton suatu saat melalui tahap hulu dengan rendemen < 1, pemakaian roll ikut berubah.
4. **Bahan bakar boiler adalah bahan, bukan energi** (celah 2): masuk persediaan bahan, harga rata-rata, PPN masukan, dan FSLI bahan baku; FSLI persediaan bahan dan FSLI persediaan bahan bakar sama-sama memuatnya; memo "energi per ton kertas" menjumlahkan bahan bakar dengan listrik. Kebijakan menulis perlakuan laporan apa adanya (K-24, O.1).
5. **Biaya shift converting dibagi ke kedua produk menurut jam orang** (K-33). Shift Maret dibuka karena karton, tetapi kertas kemasan ikut menanggung bagian besar (jam orang kertas tiga tahap). Pola sama dengan PRD-11.
6. **Utilisasi dan faktor serap memakai shift dasar**, dan penentu berpindah antartahap (converting Jan/Mar, mesin kertas Feb). Faktor serap satu angka untuk seluruh pabrik walau kedua produk melalui tahap yang sepenuhnya terpisah; kapasitas menganggur Januari (converting 74%) ikut membebani pool kertas. Keputusan pemilik.
7. **Rendemen tidak dikurangi porsi trim**: susut tak terpakai = 1 − rendemen − trim (rewinding 1%, converting 3%). Konsisten, tetapi isian yang tidak konsisten bisa membuat susut negatif tanpa menghentikan hitungan (hanya cek).
8. **Cek pcs karton galat untuk kertas kemasan** (pembagi tanpa penjaga di CEK). Tidak memengaruhi laporan; disebut di O.1 dan P(b).
9. **Harga daftar memakai satu bauran mutu per produk untuk semua kanal**; grade kedua tidak punya volume atau persediaan sendiri.
10. **Uji mutasi membaca `MUTASI.csv` di akar paket**, bukan `tertutup/MUTASI.csv`. Sesuai kartu, mutasi hanya ditulis di `tertutup/`; mandor perlu menyalinnya ke `backtest/PRD-19/MUTASI.csv` sebelum `uji_mutasi_kunci.py`.

## 2. Kalimat lapis umum yang diubah (bertanda †)
Sama dengan PRD-11 kecuali isi khusus paket: K-01 (ton, kWh; bahan bakar boiler dalam ton), K-07 (daftar tidak diindeks: harga dasar dan bauran mutu, harga keenam bahan, potongan lot, harga afal; tarif listrik diindeks), K-08 (harga bahan sesudah potongan lot), K-40 (ton dikirim), K-43 (listing kosong), K-44 (afal), K-52 (tahap JAM: rewinding dan converting; tanpa BORONG; biaya shift converting Maret), K-80 (porsi kena PPN 1 di kedua kanal), K-81, K-90, K-94, K-103 (afal). Tanpa perubahan isi dari PRD-11 tetapi tetap bertanda: K-45, K-56, K-64, K-65, K-66, K-82 (saldo PPN Februari lebih bayar juga terjadi di sini, −129 jt), K-84, K-85, K-95, K-96, K-102. K-09, K-50, K-95 hanya ganti kode paket. Fakta masukan lapis umum (THR Maret, revolver lunas Januari, batas JP mengikat UMUM saja, PPN Februari lebih bayar) diperiksa ulang terhadap masukan dan keluaran PRD-19.

## 3. Blok engine: hidup, netral, memo
- Hidup dan disentuh masukan: penjualan dengan harga menurut bauran mutu, potongan (3 pasangan), klaim dan retur (kanal pabrik pengguna kemasan); satu produk ikutan (afal) dari dua tahap, dengan saldo awal; **rute produk** (4 pasangan tidak dilalui); alur massa empat tahap; jam mesin mesin kertas dari kecepatan × lebar × gramatur × faktor dengan penjaga nol; **shift tambahan** (converting, Maret); pool sepuluh dengan **tarif tiga pool per jam mesin**; faktor serap dan kapasitas menganggur (Januari); enam bahan rata-rata tertimbang dengan potongan lot (OCC); **broke** (rework) kertas kemasan; bahan bakar boiler dari uap; resep roll dari desain pcs; listrik empat tahap; upah JAM (dua tahap) dan BULANAN; WIP; barang jadi dengan susut opname.
- Netral (input kosong): kontrak menurut progres, royalti, cukai dan pita, PPN hasil tembakau, cadangan NRV, kemasan beredar, aset dan provisi engine, harga USD, tarif borongan (tahap dan produk), selisih pemakaian, penjualan internal, beban penjualan khusus.
- Memo: lihat O.1.

## 4. Mutasi (`tertutup/MUTASI.csv`, 24 baris)
Semua dipilih supaya mengubah angka pada masukan yang ada. Dari pola PRD-11 dibuang: borongan memakai ton masuk (tidak ada tahap BORONG), tarif listrik memakai jam orang, energi per ton keluar, target stok barang jadi bulan berjalan, biaya shift tanpa indeks upah (diwakili mutasi upah harian tanpa indeks dan mutasi shift lain), dan tiga mutasi lapis khusus PRD-11. Ditambah delapan mutasi khas PRD-19: broke tidak mengurangi bahan, input produksi nol bila tahap pertama tidak dilalui, tahap tidak dilalui tetap menerima ton masuk, rendemen stock tanpa kadar sampah, kapasitas mesin kertas tanpa faktor, bahan bakar tanpa susut uap, kertas per pcs tanpa take-up, harga daftar tanpa bauran mutu.
Perkiraan tangkapan (belum diuji jalan karena mesin tidak dijalankan penulis):
- **hanya kunci rinci**: "tahap tidak dilalui tetap menerima ton masuk" — karena jam, jam orang, listrik, dan trim untuk pasangan tak dilalui semuanya kosong, mutasi ini hanya mengubah `L2.E3.INPUT_STASIUN` (pos rinci) dan cek kapasitas; laporan tidak berubah;
- kemungkinan kecil di laporan, terutama tertangkap rinci: "target stok afal memakai bulan berjalan" (`VOL_JUAL_IKUTAN`, `SALDO_IKUTAN`), "upah langsung dibagi menurut jam mesin" (memindah biaya antarproduk; laporan hanya lewat stok akhir), "utilisasi memakai jam termasuk shift tambahan" (Maret converting turun ke ±0,72 < 0,85, timbul kapasitas menganggur Maret);
- sisanya mengubah biaya produk, persediaan, beban pokok, pendapatan, atau upah sehingga diperkirakan tertangkap pos laporan.

## 5. Cabang tak teruji oleh masukan ini
- Shift: batas shift cadangan tidak mengikat (dibutuhkan tepat 1, cadangan 1); lebih dari satu shift; shift di tahap lain; skenario upah atas biaya shift.
- Tarif borongan tahap dan per produk (tidak ada tahap BORONG); upah borongan nol.
- Pool dengan jumlah basis nol ke kapasitas menganggur; tarif pool kosong.
- Batas minimal nol pada volume produksi, pembelian bahan, dan afal terjual (semua positif); pembagi rata-rata nol; harga dengan (1 − potongan lot) = 0; rasio uap × (1 − susut) = 0; kg per ton = 0; rendemen tahap dilalui yang kosong (dianggap 1) atau nol (galat).
- Rute: produk yang tidak melalui tahap **tengah** dengan rendemen hulu < 1 (di sini karton tidak melalui hulu sama sekali, kertas hanya tidak melalui tahap terakhir); rendemen kosong pada tahap dilalui.
- Broke untuk produk dengan resep per ton masuk lebih dari satu bahan; selisih pemakaian.
- Potongan lot pada bahan selain OCC.
- Harga USD dan kurs; revaluasi valas pinjaman, sewa, kas.
- Rekening koran: hanya pelunasan (Januari); penarikan dan batas plafon tidak teruji.
- Bonus dibayar (bulan 12 di luar horizon); THR dibayar Maret teruji.
- PPN lebih bayar teruji (Februari); PPh badan lebih bayar, penghasilan kena pajak negatif, rugi fiskal awal, PPh 29, pajak tangguhan, PPh final tidak teruji.
- Sisa masa saldo awal biaya dibayar di muka; batas cicilan amortisasi saldo awal tidak mengikat.
- Batas BPJS KES tidak mengikat; batas JP hanya mengikat UMUM.
- Komisi di kanal pabrik pengguna kemasan; listing; uang muka pelanggan dan pemasok; talangan; provisi umum; derivatif; setoran modal; pencairan pinjaman; pengukuran kembali imbalan kerja; biaya bersama antarentitas; aset yang umurnya habis dalam horizon.
- Porsi kena PPN di bawah 1 (kedua kanal = 1).
- Semua skenario L1.17; porsi biaya bersama selain 1; penjualan internal.
- Semua pembanding aktual dan cek yang merujuknya (bulan BP).

## 6. Alat (semua di `tertutup/`)
- `KEBIJAKAN-kerangka-asli.md`: salinan kerangka penyiap sebelum ditimpa.
- `bangun_kebijakan.py`: menyusun `KEBIJAKAN.md` dari kerangka + `bagian_BE.md` + `bagian_OP.md` (tiap penggantian tepat sekali).
- `bangun_pos_rinci.py`: menulis `POS-RINCI.csv` (40 baris; label, dimensi, satuan dari registry).
- `tulis_mutasi.py`: menulis `MUTASI.csv`.
- `periksa_penulis.py`: pemeriksaan id, penanda, fungsi rumus, rujukan K-nn, POS-RINCI, MUTASI.
- `hitung_tangan.py <folder keluaran>`: hitung tangan bagian engine menurut kebijakan, dibandingkan keluaran mesin lama. Tidak boleh dipakai penyusun kunci.

## Revisi 11 (jenis `tb`)

**Berubah:** K-34 (nama "biaya konversi" dan rujukan ke akun BIAYA_DISERAP), K-17 (blok hak ambil-atau-bayar bahan, kosong), dan bagian O.2. Potongan `bagian_BE.md` dan `bagian_OP.md` yang disunting, lalu `bangun_kebijakan.py` dijalankan.

**Rakitan:** sebelum disunting, rakitan sama byte demi byte dengan `KEBIJAKAN.md`. Perakit hanya membaca `tertutup/` paket ini, jadi tidak ada bahan paket lain yang perlu dibekukan. Naskah lama disimpan di `KEBIJAKAN-sebelum-revisi11.md`.

**Mutasi:** semua mutasi lama masih terpasang. Ditambah satu: "biaya konversi diserap tanpa energi proses" (`L2.E3.BIAYA_KONVERSI`), sehingga menjadi 25. Ditambahkan lewat `tulis_mutasi.py`. Baris itu juga dibaca biaya produksi, jadi mutasinya mengubah akun BIAYA_DISERAP sekaligus persediaan dan beban pokok. Uji tangkap dengan mesin belum dijalankan. `MUTASI.csv` di akar paket belum memuat baris ini.

**Pemeriksaan** (`periksa_rev11.py`):

```
COCOK hasil.csv: 4716 dari 4716 sel lama sama; id baru: ['L2.E3.BAYAR_HAK_BAHAN', 'L2.E3.BIAYA_KONVERSI', 'L2.E3.HANGUS_HAK_BAHAN', 'L2.E3.PAKAI_HAK_BAHAN', 'L2.E3.SALDO_HAK_BAHAN']
COCOK tb_akhir.csv: 366 dari 366 sel lama sama; id baru: ['BIAYA_DISERAP', 'K3_BEBAN_HAK_BAHAN', 'K3_HAK_BAHAN']
COCOK BIAYA_DISERAP = minus (upah langsung + energi + overhead per produk): 3 dari 3 bulan 
COCOK BIAYA_DISERAP arah kedua (SDM LANGSUNG + energi + pool - menganggur): 3 dari 3 bulan 
COCOK K3_HAK_BAHAN nol: 3 dari 3 bulan 
COCOK K3_BEBAN_HAK_BAHAN nol: 3 dari 3 bulan 
COCOK semua akun TB ada di AKUN-TB.csv
COCOK jumlah akun neraca nol: 3 dari 3 bulan 
COCOK jumlah akun laba rugi + laba bersih kumulatif = saldo IDLE: 3 dari 3 bulan 
      sisa (juta): [55.853, 55.853, 55.853] | BIAYA_DISERAP (juta): [-1401.155, -3236.041, -5217.244]
COCOK HPP + AFKIR + HPP_IKUTAN = bahan + konversi - kenaikan persediaan: 3 dari 3 bulan 
COCOK isi akun laba rugi menurut bagian O (akun lain nol): 228 dari 228 sel
COCOK mutasi: 25 dari 25 potongan ada tepat satu kali 
COCOK pos rinci hidup: 40 dari 40 
COCOK baris lama KEBIJAKAN yang diubah: 6, semuanya di K-17, K-34, dan isi akun TB 
SELESAI: semua cocok
```

Nilai BIAYA_DISERAP dihitung dari baris engine menurut kalimat kebijakan, dari dua arah. Ini bukan hitung tangan penuh dari masukan.

**Batas dan keraguan:**
- IDLE tetap tanpa akun lawan. Selisihnya menunggu keputusan pemilik (`REVISI-11b.md` bagian 5).
- Blok hak ambil-atau-bayar bahan kosong, jadi cabangnya tidak teruji di masukan ini.
- Varians produksi nol di bulan BP. Hubungan akun BIAYA_DISERAP dengan varians di bulan aktual tidak teruji.
