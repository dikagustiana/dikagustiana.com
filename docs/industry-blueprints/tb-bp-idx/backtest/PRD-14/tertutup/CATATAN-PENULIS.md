# CATATAN PENULIS KEBIJAKAN: PRD-14 (engine E3, pabrik semen terpadu dengan bata ringan dan mortar)

Status: usulan. Penulis membaca rumus registry paket, `mesin/MESIN.md`, `CATATAN-PAKET.md`, `kerja/SISA-REGISTRY-7.md`, `masukan/` (tidak diubah), pola `PRD-11` dan `PRD-45` (E3, kunci cocok penuh), dan keluaran mesin di `/tmp/p14/` (dibuat orang lain 20 Des 01.54 dari `backtest/PRD-14/paket` yang disalin 01.31, jadi **sesudah** registry dibangun ulang: kebutuhan operator pengantongan Maret sudah 18 = 6 × 1 × (2 + 1)). Mesin **tidak** dijalankan penulis. Registry L1, L2-E3, L2-IF paket ini identik byte demi byte dengan PRD-11 dan PRD-45, jadi bagian A dan F–N mengikuti `PRD-11/KEBIJAKAN.md` dengan penyesuaian bertanda †; B–E, O, P ditulis baru.

Rebuild 20 Des: (A) kebutuhan operator kini memuat shift tambahan; hanya memo (cek jumlah orang Maret −1), tidak menyentuh laporan; ditulis di K-22a, K-50, O.1. (B) baris kemasan lain PRD-14 (`KELOMPOK_KEMASAN`, `KEMASAN_LAIN_UNIT`, `KEMASAN_LAIN_RESEP`) netral karena masukan tidak menandai bahan apa pun; ditulis di K-24 dan P(a). Masukan tetap memakai isi sak curah 30 t dan bata ringan 2 m³ dengan harga kantong (pengganjal lama yang belum dicabut).

Pemeriksaan sendiri:
- `hitung_tangan.py /tmp/p14` menghitung pos engine dan lapis khusus menurut bagian B–E langsung dari `masukan/` (biaya SDM per kelompok dan penyusutan PABRIK diambil dari keluaran). Hasil: **1.068 dari 1.068 sel cocok** (semua 40 pos rinci, unit masuk dan keluar tahap, rendemen efektif, utilisasi, jam orang, kebutuhan operator, pemakaian dan biaya bahan per produk × bahan, pembelian unit, biaya selesai, unit dihapus, beban pokok ekspor engine, upah ke lapis umum, overhead tunai; tiga bulan) dan **19 akun TB laba rugi** (kumulatif, O.2: penjualan, potongan, klaim, retur, sampingan, HPP, afkir, idle, HPP ikutan, energi, upah harian, tujuh akun overhead, jual khusus) cocok di ketiga bulan.
- Fakta lapis umum yang ditulis (PPN selalu kurang bayar, rekening koran lunas Januari, THR dibayar Maret, pengiriman menjumlah ton dan m³ apa adanya, porsi kena PPN 1) dicocokkan ke keluaran.
- `periksa_penulis.py`: semua id di dokumen sah; semua 164 input engine dan lapis khusus disebut di baris Input; tanpa penanda dan tanpa fungsi rumus; 87 K-nn terdefinisi; POS-RINCI (40) cocok registry; 26 MUTASI terbaca parser dan teks lamanya ada di rumus.

## 1. Keraguan dan kemungkinan celah registry
1. **Label "loss" dipakai sebagai rendemen** (celah 2 CATATAN-PAKET). `LOSS_FINISH` dan `LOSS_MORTAR` masuk langsung ke rendemen; masukan mengisi 0,99 dan 0,985. Kebijakan menulis tegas "angka isian dipakai langsung sebagai rendemen" (K-21). Risiko terbesar bagi penyusun kunci yang membaca label di DAFTAR-INPUT; `LOSS_RAW` justru lewat 1 − loss.
2. **Rendemen kiln adalah rasio buatan**, bukan ton klinker per ton umpan: unit keluar kiln = ton masuk penggilingan semen. Gypsum, aditif, dan klinker beli tidak menambah massa di alur; ton masuk penggilingan semen = semen ÷ (rendemen giling × rendemen kantong). Hasil uangnya konsisten (umpan kiln = kebutuhan klinker sendiri ÷ ton klinker per umpan), tetapi cek massa dan memo "biaya per ton klinker" membagi dengan ton masuk penggilingan semen, bukan ton klinker. Rendemen kiln memo untuk bata ringan dan mortar = 0 (bukan 1); kebijakan menjelaskannya di O.3.
3. **Kemasan curah dan bata ringan lewat isi sak** (celah 4): segel 1 per 30 t curah dan bungkus palet 1 per 2 m³ bata ringan berharga kantong 4.200. Baris kemasan lain dari rebuild ada tetapi tidak dipakai masukan. Begitu masukan dialihkan, biaya kantong curah dan bata ringan pindah ke bahan lain; kebijakan perlu diperbarui.
4. **Batu kapur tambang sendiri sebagai harga beli** (celah 6): ikut utang usaha bahan, PPN masukan (porsi 0,85 yang sama), dan **refraksi 5%** (potongan mutu atas bahan sendiri, harga bersih 40.000 dari 38.000). Royalti tambang dan provisi reklamasi tidak dipakai. Ditulis apa adanya (K-25, K-81).
5. **Semen untuk bata ringan dan mortar dibeli luar** (celah 5) dan dihitung per unit **masuk** pencetakan atau pencampuran, bukan per m³ produk (label "per m³"). Selisihnya kecil (rendemen 0,95 × 0,99 dan 0,985) tetapi nyata. Ditulis apa adanya (K-24).
6. **Faktor serap dari tahap tertinggi lintas lini tak berhubungan.** Februari kapasitas menganggur Rp 94,3 jt dihitung dari pencetakan bata ringan (77,7%), padahal kiln 73,6%; sebaliknya Januari kiln 85,9% membuat serap = 1 walau lini bata ringan 67%. Satu faktor serap untuk pabrik campuran mungkin bukan maksud PSAK 202. Ditulis apa adanya (K-31).
7. **Biaya shift pengantongan Maret ditanggung semua produk** menurut jam orang, termasuk bata ringan dan mortar (K-33). Sama dengan sifat E3 di paket lain.
8. **Satuan campuran**: pool mutu dialokasi menurut volume produksi (ton + m³), pengiriman per unit (ton + m³), memo penyusutan per unit membagi dengan jumlah ton dan m³; kiln memakai hari kerja walau berjalan terus (celah 9). Ditulis apa adanya.
9. **Memo lapis khusus**: FSLI bahan bakar = FSLI listrik = seluruh energi (celah 7); biaya listrik penggilingan per unit memakai tarif listrik **tanpa** indeks inflasi, tidak konsisten dengan energi engine; cek faktor klinker memakai faktor semen kantong (celah 8); isi sak mortar dobel (`ISI_SAK` dan `ISI_SAK_MORTAR`). Semua memo, tidak menyentuh laporan.
10. **Kebutuhan operator** kini memuat shift tambahan, tetapi `HC_HARIAN` dan `HC_DASAR` tidak; cek jumlah orang Maret −1 (memo). Tidak menyentuh laporan.
11. **Uji mutasi membaca `MUTASI.csv` di akar paket**, bukan `tertutup/MUTASI.csv`. Mandor perlu menyalinnya ke `backtest/PRD-14/MUTASI.csv` sebelum `uji_mutasi_kunci.py` (penulis tidak menyentuh berkas di luar `tertutup/`, KEBIJAKAN, dan POS-RINCI).

## 2. Kalimat lapis umum yang diubah (bertanda †)
Dari pola PRD-11, isi khusus paket: K-01 (ton dan m³, lembar, kWh, kkal; penjumlahan ton dan m³ apa adanya), K-07 (energi tiga jenis diindeks; daftar harga bahan tidak diindeks), K-40 (unit dikirim, ton dan m³ dijumlah), K-50 (kebutuhan operator termasuk shift tambahan, memo), K-52 (JAM: pencetakan dan pencampuran; BORONG: pengantongan dengan tarif per produk semen curah; shift Maret), K-80 (porsi kena PPN 1 di ketiga kanal, keempat produk), K-81 (biaya tambang batu kapur ikut pembelian bahan), K-82 (PPN selalu kurang bayar). Bertanda tanpa perubahan isi dari PRD-11: K-08, K-44, K-45, K-56, K-64, K-65, K-66, K-84, K-85, K-90, K-94, K-95, K-96, K-102, K-103. K-09, K-86 hanya ganti kode paket.

## 3. Blok engine: hidup, netral, memo
- Hidup dan disentuh masukan: penjualan dengan potongan (semua kanal), klaim (proyek), retur (toko); **rute per produk (17 tanda tidak lewat)**; alur massa tujuh tahap; jam mesin, jam orang, utilisasi; **shift tambahan (dibuka Maret di pengantongan; cadangan pencetakan tidak terpakai)**; satu produk ikutan dari pencetakan dengan saldo awal; tujuh bahan rata-rata tertimbang dengan refraksi tiga bahan; energi batubara, listrik, bahan bakar boiler; upah BULANAN, JAM, BORONG dengan **tarif borongan per produk** (semen curah); pool sepuluh dengan tarif ketiga pool SEMI; faktor serap dan kapasitas menganggur (Februari); WIP; barang jadi dengan susut opname.
- Netral (input kosong): kontrak menurut progres, royalti, cukai dan pita, PPN hasil tembakau, cadangan NRV, kemasan beredar, aset dan provisi engine, harga USD, rework, selisih pemakaian, penjualan internal, beban penjualan khusus, kemasan lain lapis khusus.
- Memo: lihat bagian O.1.

## 4. Mutasi (`tertutup/MUTASI.csv`, 26 baris)
Semua dipilih supaya mengubah angka pada masukan ini. Dibanding PRD-11: dibuang nilai pool tanpa pemisahan dasar, target stok jadi dan bahan bulan berjalan, utilisasi dengan jam efektif (yang terakhir hanya mengubah utilisasi penentu karena serap tetap 1), rendemen L3 PRD-11. Ditambah: tarif borongan per produk diabaikan (semen curah dibayar tarif kantong), produk mengalir di tahap yang tidak dilaluinya (bata ringan dan mortar ikut dibayar borongan pengantongan), resep per unit masuk memakai volume produksi, dan enam mutasi lapis khusus (faktor klinker tanpa aditif, klinker beli tanpa porsi beli, batubara per ton klinker, kantong tanpa pecah, rendemen cetak tanpa porsi reject dijual, jam autoklaf tanpa jam per siklus).
Perkiraan tangkapan (belum diuji jalan karena mesin tidak dijalankan penulis): semua mengubah biaya produk, persediaan, beban pokok, upah, atau pendapatan, sehingga diperkirakan tertangkap pos laporan. Yang efek laporannya paling kecil dan mungkin hanya tertangkap kunci rinci: "target stok produk ikutan memakai bulan berjalan" (ratusan ribu rupiah per bulan; tertangkap `VOL_JUAL_IKUTAN`, `SALDO_IKUTAN`), "upah langsung dibagi menurut jam mesin" dan "jam autoklaf tanpa jam per siklus" (memindah biaya antarproduk; laporan berubah hanya lewat beda stok akhir; tertangkap `UPAH_PRODUK`, `OVH_PRODUK`, `JAM_MESIN_P`), "shift tambahan tanpa pembulatan" (hanya Maret).

## 5. Cabang tak teruji oleh masukan ini
- Shift: batas shift cadangan tidak mengikat (kebutuhan 0,12 shift dibulatkan ke 1, cadangan 1); shift lebih dari satu; shift di pencetakan (cadangan ada, tidak pernah dibuka); skenario upah atas biaya shift.
- Rute: rendemen kosong di tahap yang dilalui (dianggap 1); tanda tidak lewat pada tahap pertama semen; produk ikutan di tahap yang tidak dilalui.
- Tarif borongan per produk berisi nol (dibaca berbeda dari kosong); borongan di tahap lain.
- Kemasan lain (bahan bertanda dan pemakaian per unit keluar).
- Pool dengan jumlah basis nol ke beban kapasitas menganggur; tarif pool kosong.
- Batas minimal nol pada volume produksi, pembelian bahan, dan produk ikutan terjual (semua positif); pembagi rata-rata nol; refraksi = 1; isi sak nol; nilai kalor nol; faktor klinker × (1 − porsi beli) nol; rendemen di atas 1.
- Harga USD dan kurs, revaluasi valas pinjaman, sewa, kas.
- Rekening koran: hanya pelunasan (Januari, sampai saldo habis); penarikan dan batas plafon tidak teruji.
- Bonus dibayar (bulan 12 di luar horizon); THR dibayar Maret teruji.
- PPN lebih bayar, PPh badan lebih bayar, penghasilan kena pajak negatif, rugi fiskal awal, PPh 29, pajak tangguhan, PPh final tidak teruji.
- Sisa masa saldo awal biaya dibayar di muka; batas cicilan amortisasi saldo awal tidak mengikat dalam horizon.
- Batas BPJS Kesehatan tidak mengikat; batas JP mengikat STAF_PABRIK dan UMUM; JHT, JKK, JKM tanpa batas.
- Porsi kena PPN di bawah 1; komisi di kanal selain toko bangunan dan distributor; listing; uang muka pelanggan dan pemasok; talangan; provisi umum; derivatif; setoran modal; pencairan pinjaman; pengukuran kembali imbalan kerja; biaya bersama antarentitas; aset yang umurnya habis dalam horizon.
- Semua skenario L1.17; porsi biaya bersama selain 1; penjualan internal.
- Semua pembanding aktual dan cek yang merujuknya (bulan BP).

## 6. Alat (semua di `tertutup/`)
- `KEBIJAKAN-kerangka-asli.md`: salinan kerangka penyiap sebelum diisi.
- `bangun_kebijakan.py`: menyusun `KEBIJAKAN.md` dari kerangka + `bagian_BE.md` + `bagian_OP.md` (tiap penggantian tepat sekali).
- `bangun_pos_rinci.py`: menulis `POS-RINCI.csv` (40 baris) dengan label, dimensi, dan satuan disalin dari registry.
- `tulis_mutasi.py`: menulis `MUTASI.csv`.
- `periksa_penulis.py`: pemeriksaan id, penanda, fungsi rumus, rujukan K-nn, POS-RINCI, MUTASI.
- `hitung_tangan.py <folder keluaran>`: hitung tangan bagian engine menurut kebijakan, dibandingkan dengan keluaran mesin. Tidak boleh dipakai penyusun kunci (memakai keluaran mesin).

## Revisi 11 (jenis `tb`)

**Berubah:** K-34 (nama "biaya konversi" dan rujukan ke akun BIAYA_DISERAP), K-17 (blok hak ambil-atau-bayar bahan, kosong), dan bagian O.2. Potongan `bagian_BE.md` dan `bagian_OP.md` yang disunting, lalu `bangun_kebijakan.py` dijalankan.

**Rakitan:** sebelum disunting, rakitan sama byte demi byte dengan `KEBIJAKAN.md`. Perakit hanya membaca `tertutup/` paket ini, jadi tidak ada bahan paket lain yang perlu dibekukan. Naskah lama disimpan di `KEBIJAKAN-sebelum-revisi11.md`.

**Mutasi:** semua mutasi lama masih terpasang. Ditambah satu: "biaya konversi diserap tanpa energi proses" (`L2.E3.BIAYA_KONVERSI`), sehingga menjadi 27. Ditambahkan lewat `tulis_mutasi.py`. Baris itu juga dibaca biaya produksi, jadi mutasinya mengubah akun BIAYA_DISERAP sekaligus persediaan dan beban pokok. Uji tangkap dengan mesin belum dijalankan. `MUTASI.csv` di akar paket belum memuat baris ini.

**Pemeriksaan** (`periksa_rev11.py`):

```
COCOK hasil.csv: 7977 dari 7977 sel lama sama; id baru: ['L2.E3.BAYAR_HAK_BAHAN', 'L2.E3.BIAYA_KONVERSI', 'L2.E3.HANGUS_HAK_BAHAN', 'L2.E3.PAKAI_HAK_BAHAN', 'L2.E3.SALDO_HAK_BAHAN']
COCOK tb_akhir.csv: 366 dari 366 sel lama sama; id baru: ['BIAYA_DISERAP', 'K3_BEBAN_HAK_BAHAN', 'K3_HAK_BAHAN']
COCOK BIAYA_DISERAP = minus (upah langsung + energi + overhead per produk): 3 dari 3 bulan 
COCOK BIAYA_DISERAP arah kedua (SDM LANGSUNG + energi + pool - menganggur): 3 dari 3 bulan 
COCOK K3_HAK_BAHAN nol: 3 dari 3 bulan 
COCOK K3_BEBAN_HAK_BAHAN nol: 3 dari 3 bulan 
COCOK semua akun TB ada di AKUN-TB.csv
COCOK jumlah akun neraca nol: 3 dari 3 bulan 
COCOK jumlah akun laba rugi + laba bersih kumulatif = saldo IDLE: 3 dari 3 bulan 
      sisa (juta): [0.0, 94.283, 94.283] | BIAYA_DISERAP (juta): [-6776.422, -12628.28, -20955.19]
COCOK HPP + AFKIR + HPP_IKUTAN = bahan + konversi - kenaikan persediaan: 3 dari 3 bulan 
COCOK isi akun laba rugi menurut bagian O (akun lain nol): 228 dari 228 sel
COCOK mutasi: 27 dari 27 potongan ada tepat satu kali 
COCOK pos rinci hidup: 40 dari 40 
COCOK baris lama KEBIJAKAN yang diubah: 6, semuanya di K-17, K-34, dan isi akun TB 
SELESAI: semua cocok
```

Nilai BIAYA_DISERAP dihitung dari baris engine menurut kalimat kebijakan, dari dua arah. Ini bukan hitung tangan penuh dari masukan.

**Batas dan keraguan:**
- IDLE tetap tanpa akun lawan. Selisihnya menunggu keputusan pemilik (`REVISI-11b.md` bagian 5).
- Blok hak ambil-atau-bayar bahan kosong, jadi cabangnya tidak teruji di masukan ini.
- Varians produksi nol di bulan BP. Hubungan akun BIAYA_DISERAP dengan varians di bulan aktual tidak teruji.
