# CATATAN PENULIS KEBIJAKAN OPS-35 (tertutup; boleh memuat potongan rumus)

Ditulis paling akhir. Kebijakan menggambarkan rumus registry apa adanya; keraguan di bawah TIDAK dibetulkan di KEBIJAKAN.md.

## Dasar dan pemeriksaan sendiri
- Registry `registry-L1.csv`, `registry-L2-E1.csv`, `registry-L2-IF.csv` paket ini identik byte demi byte dengan OPS-29, OPS-30, OPS-31, OPS-32, dan OPS-34. Lapis umum dan engine dibangun dari kebijakan OPS-29 (blok hidup paling mirip: jam awak, armada sendiri, pesanan tertahan kredit, NRV, pembiayaan persediaan); tiap K-nn diperiksa ulang terhadap `masukan/` OPS-35 dan angka contohnya diganti.
- `hitung_tangan.py` (dari kalimat KEBIJAKAN + `masukan/`, Fraction; kerangka dari `OPS-29/tertutup/hitung_tangan.py`, blok B, D, dan memo lapis khusus ditulis ulang) lawan mesin `/tmp/s7/f/OPS-35` (dibuat mandor; mesin tidak saya jalankan):
  - POS-LAPORAN: 123 dari 123 sel (41 pos × 3 bulan) cocok;
  - POS-RINCI: 40 pos, 651 dari 651 sel cocok;
  - TB: 112 akun × 3 bulan = 336 sel, 0 beda;
  - semua baris antara yang dihitung (2.475 sel, termasuk seluruh baris RUMUS lapis khusus OPS-35) cocok.
- `periksa_penulis.py`: semua id di baris Input ada di DAFTAR-INPUT, semua 131 input engine dan L3 disebut di baris Input, tidak ada sisa `[SESUAIKAN]`, tidak ada fungsi rumus registry di dokumen, 90 K-nn tanpa rujukan yatim, POS-RINCI cocok registry, 26 MUTASI terpasang dan terbaca parser.
- `bukti_mutasi.py`: 26 dari 26 mutasi mengubah angka di hitung tangan (bendera yang meniru mutasi). Mandor tetap perlu menjalankan `uji_mutasi_kunci.py OPS-35` dengan mesin setelah kunci ada.
- `bangun_kebijakan.py` membangun KEBIJAKAN.md dari kebijakan OPS-29 (sejak revisi 10 dari salinan beku di folder ini) dengan penggantian bertanda (teks lama wajib ada tepat satu kali) dan bagian `tertutup/bagian/` (B, D, O1, O3, P).

## K-nn lapis umum yang diubah (†)
K-01, K-07, K-08, K-09, K-40, K-41, K-42, K-43, K-44, K-45, K-50, K-52, K-61, K-62, K-64, K-65, K-66, K-71, K-72, K-80, K-81, K-82, K-84, K-85, K-86, K-90, K-91, K-93, K-94, K-95, K-96, K-100, K-102. Isi pokok OPS-35: pembelian dalam USD dengan kurs aktual, selisih kurs dikapitalisasi, revaluasi valas nol (K-09); skenario bahan hanya ke harga USD × kurs × (1 + bea), tidak ke freight dan PPJK (K-08); promosi 30 juta, listing stockist 12/12/8 juta; beban penjualan khusus kanal proyek masuk beban penjualan engine; forklift dan rak baru (PABRIK, AdP Jan–Feb, siap Feb); sewa kantor penjualan cabang bertujuan **JUAL** (penyusutan aset hak guna ke beban penjualan); revolver pembuka 1 M dilunasi penuh Januari, kas di atas minimum 1,5 M; dividen 500 juta Maret; utang PPh **negatif di Maret** (lebih bayar ≈ 12,8 juta) tetap di liabilitas modal kerja; DSO 45/60/30, CKPN 0,3%/1%/0,5%, DPO 30; uang muka pelanggan hanya proyek. Kerangka penyiap (`KEBIJAKAN-kerangka-asli.md`) tidak dipakai.

## Keraguan atas rumus (urut penting)
1. **Landed cost penawaran tidak mengenal harga rupiah, dan bea per produk.** `L3.OPS35.LANDED_ASUMSI = HARGA_USD_PEMASOK[p] * KURS_PENAWARAN * (1 + L2.E1.BEA_PCT[p]) + FREIGHT_UNIT[p] + PPJK_UNIT[p]` tidak memuat `L2.E1.HARGA_LOKAL`, padahal hasilnya mengisi `L2.E1.HARGA[p,c]`. Produk yang dibeli dalam rupiah akan dijual seharga freight + PPJK saja. Bea juga per produk, bukan per pemasok: bagian bahan kimia dan bearing dari pemasok lokal ikut kena bea impor (celah 1 CATATAN-PAKET). Masukan menghindarinya (HARGA_LOKAL kosong).
2. **Selisih kurs dikapitalisasi, tetapi memo "laba rugi kurs" berlabel FSLI laba rugi.** `L2.E1.HARGA_BELI` memakai `L1.1.KURS`, jadi selisih kurs masuk persediaan dan HPP; `L1.12`/`SELISIH_KURS` tetap nol. `L3.OPS35.LABA_RUGI_KURS = JUMLAH_p(SELISIH_KURS_LANDED[p] * L2.E1.BELI_UNIT[p])` (Feb ≈ 91,9 juta, Mar ≈ 36,0 juta) memakai unit **dibeli** (bukan terjual), mengabaikan skenario bahan, dan bila dibukukan akan menghitung ganda (celah 2). Kebijakan menyebutnya memo saja.
3. **`L3.OPS35.LANDED_AKTUAL` menghitung PPJK dua kali (celah baru).** Rumus `L2.E1.HARGA_BELI[p] + L2.E1.BIAYA_MASUK_UNIT[p]`, padahal `HARGA_BELI` sudah memuat `BIAYA_MASUK_UNIT` (= PPJK). Memo; ditulis apa adanya di O.3.
4. **Gross margin dan margin per order bukan yang dikatakan label.** `GROSS_MARGIN_RP = JUMLAH_p(MARGIN_UNIT[p] * VOL_JUAL_P[p])` (unit sebelum retur, tanpa biaya layan, susut, rusak, penyisihan, klaim ditolak, insentif; Jan ≈ 1.136 juta lawan laba kotor laporan ≈ 954 juta). `MARGIN_PER_ORDER` adalah jumlah rupiah sebulan, bukan per pesanan (celah 3, 4). Memo.
5. **Jam awak satu angka untuk semua produk.** `L3.OPS35.JAM_AWAK_UNIT` (dimensi `-`) mengisi `JAM_ORANG_UNIT[p,s=muat dan kirim]` untuk keempat produk; valve (berat, sedikit unit) dan bahan kimia (ringan, banyak unit) mendapat jam awak per unit yang sama, sehingga upah layan langsung dan pool berbasis jam orang tersebar menurut unit, bukan menurut beban kirim. Di masukan ini bobot keluar `muat dan kirim` = 1, jadi tidak ada jam awak yang hilang (berbeda dari OPS-29).

Keraguan lain (lebih kecil):
- Dua jalur uang muka pembelian: `L3.OPS35.UANG_MUKA_PEMASOK` → `L2.E1.UM_PRINSIPAL` (aset operasi lain engine) dan `L1.14.UM_PEMASOK` (lapis umum) keduanya diisi; tidak ada penjaga agar uang muka yang sama tidak dicatat di keduanya.
- PPN masukan atas pembelian impor memakai dasar bruto yang memuat bea, freight, PPJK, dan selisih kurs, dengan satu porsi PPN masukan (95%); tidak ada perlakuan PPN impor atau PPh 22 impor terpisah. Utang usaha tidak direvaluasi walaupun ditagih USD.
- Klaim saat terima dinilai `HARGA_BELI` yang memuat bea, freight, PPJK, dan selisih kurs (semua ikut ditagih ke pemasok); klaim ditolak dihitung juga atas bagian rabat.
- `L3.OPS35.SELISIH_TERIMA` dan `PORSI_TAHAN_KREDIT` tanpa batas 1; `PORSI_TAHAN_KREDIT` membuat penjualan hilang, bukan tertunda (label "Penjualan tertunda" pada `PENJUALAN_TERTAHAN`).
- `L3.OPS35.SIKLUS_KAS[c]` memakai hari stok rata-rata semua produk yang sama untuk ketiga kanal; hanya DSO yang membedakan kanal. Memo.
- `RABAT_PER_UNIT` dan `HARGA_BELI_NETO` membagi dengan `BELI_UNIT` (dijaga JIKA di registry L3 ini; catatan paket menyebut Excel menulis 0 dan mesin GALAT pada kasus uji lain, jadi periksa lagi bila kebutuhan beli bisa nol).

## Mutasi yang hanya tertangkap kunci TB atau kunci rinci
- `bagian bertarif listrik dibagi ke produk menurut jam orang` (`L2.E1.OVH_GERAK`): pos laporan dan TB tidak berubah (seluruh biaya layan dibebankan bulan itu); tertangkap hanya di POS-RINCI (`OVH_GERAK`, `OVH_PRODUK`).
- `faktor serap tanpa batas atas satu` (`L2.E1.FAKTOR_SERAP`): Januari dan Februari utilisasi acuan ÷ 0,85 > 1; beban menganggur negatif tetapi alokasi naik sama besar, beban pokok laporan tidak berubah. Tertangkap di akun TB `IDLE` dan POS-RINCI (`FAKTOR_SERAP`, `IDLE`, `OVH_PRODUK`).
- `bunga modal kerja stok dari saldo akhir bulan itu`: tidak ada pos rinci yang berubah; tertangkap di laporan dan akun TB `BEBAN_BUNGA_STOK`.

## Cabang tak teruji (masukan ini)
- Engine E1 tidak punya blok shift tambahan. Tarif pool mengikuti jam alat **teruji** (listrik 12.000, air 1.500, pemeliharaan alat 6.000 per jam alat).
- Trip sisi muatan (`UNIT_KANAL * PORSI_SENDIRI / KAP_MUAT`) tidak pernah menang di `MAKS` (muatan per trip 720/240/1.500 < 1.200/600/2.000).
- Utilisasi ruang (≈ 0,10 / 0,09 / 0,08) selalu di bawah utilisasi penentu; cabang "ruang menentukan faktor serap" tidak teruji. Utilisasi aktivitas tidak pernah di atas 1. Faktor serap = 1 (Jan, Feb) dan < 1 (Mar, ≈ 0,829, menganggur ≈ 25,6 juta) **teruji**.
- Kebutuhan beli nol (batas bawah `MAKS(0, …)`) tidak terjadi; pembagi `BELI_UNIT` nol di memo tidak terjadi (lihat catatan uji di CATATAN-PAKET).
- `HARGA_LOKAL` kosong (jalur rupiah K-26 dan celah landed cost tidak teruji); skenario L1.17 semua kosong (termasuk SKEN_BAHAN pada jalur USD).
- Dimensi jasa `v` tanpa anggota; garansi, kanal internal, biaya proses, susut proses: kosong. HC khusus kosong.
- `HARI_STOK_TAMBAH` hanya valve Februari; `PORSI_STOK_DIBIAYAI` kosong untuk bahan kimia dan alat safety; kompensasi penurunan harga hanya alat safety Maret; insentif hanya bearing dan valve; penghapusan hanya bahan kimia dan alat safety.
- Revolver: hanya pelunasan penuh (Jan) **teruji**; penarikan dan plafon tidak. Pencairan pinjaman, setoran modal, rugi fiskal awal, PPh 29, saldo PPN negatif, pajak tangguhan negatif: tidak teruji. Utang PPh negatif **teruji** (Mar).
- Pembayaran bonus (bulan 12) di luar horizon. Derivatif, kas dibatasi, porsi valas (revaluasi), alokasi biaya bersama: kosong.
- Empat baris AKTUAL lapis khusus (`STOK_OPNAME`, `UNIT_FAKTUR`, `PO_PEMASOK_UNIT`, `BIAYA_IMPOR_DIBAYAR`) dan CEK yang merujuknya: tidak teruji di bulan BP.

## Celah registry baru
- `L3.OPS35.LANDED_AKTUAL` menambahkan `BIAYA_MASUK_UNIT` ke `HARGA_BELI` yang sudah memuatnya (PPJK dua kali; butir 3). Tidak mengubah laporan (memo).
- Tidak ada celah baru yang mengubah angka laporan. Celah 1–4 CATATAN-PAKET dikonfirmasi (butir 1, 2, 4).

## Berkas
- `hitung_tangan.py`, `periksa_penulis.py`, `bangun_kebijakan.py`, `bagian/` (B, D, O1, O3, P), `buat_pos_rinci.py`, `buat_mutasi.py` (menulis `MUTASI.csv`), `bukti_mutasi.py`, `KEBIJAKAN-kerangka-asli.md`.

## Revisi 10 (R-a03)

### Yang berubah
- K-15b, K-22, K-52, urutan hitung di paragraf pembuka; O.1 (`JAM_AWAK_UNIT`, `JAM_ORANG`); P (pembagi dijaga). K-15a, K-21, K-32, K-33 diperiksa, kalimatnya tetap benar.
- Rumus: pembagi `L3.OPS35.JAM_AWAK_UNIT` dari `JUMLAH_c(L2.E1.UNIT_KANAL[c])` menjadi `JUMLAH_p(L2.E1.UNIT_AKTIVITAS[p,s=muat dan kirim])`. Tidak ada angka yang berubah: `BOBOT_KELUAR` `muat dan kirim` = 1, `BOBOT_MASUK` dan `BOBOT_RETUR` kosong.
- POS-RINCI: tidak ada pos diganti; label `JAM_AWAK_UNIT` mengikuti registry.
- MUTASI: tidak ada yang diganti atau ditambah. `jam awak per unit lupa jam per trip` tetap terpasang. Mutasi "kembali ke pembagi lama" sengaja tidak dipasang karena hasilnya sama pada masukan ini.

### Pemeriksaan
- `periksa_rev10.py`: `hasil.csv` 5.247 sel dan `tb_akhir.csv` 336 sel, 0 beda antara sebelum dan sesudah revisi; unit ditangani = unit terkirim dan jam orang = trip × jam per trip di ketiga bulan; 26 dari 26 mutasi terpasang.
- `hitung_tangan.py` disesuaikan ke pembagi baru, lawan mesin sesudah revisi: POS-LAPORAN 123 dari 123, POS-RINCI 651 dari 651, TB 336 sel 0 beda.
- `bukti_mutasi.py`: 26 dari 26 mengubah pos di hitung tangan (bukan di mesin). Mutasi jam awak: 54 sel laporan, 18 sel TB, 33 sel rinci.

### Cabang yang tidak teruji
- Bobot arus `muat dan kirim` selain 1 (juga bobot masuk atau retur yang terisi): pembagi lama dan baru tidak bisa dibedakan oleh kunci paket ini. Yang mengujinya OPS-27, OPS-28, dan OPS-29.
- Pembagi nol (penjaga jam awak): tidak terjadi.

### Keraguan
- Keraguan 5 tetap untuk bagian "satu angka untuk semua produk". Kalimat "berbeda dari OPS-29" di sana sudah usang: sesudah revisi jam awak OPS-29 juga tidak hilang.
- Baru: bila bobot arus `muat dan kirim` nol sementara trip ada, jam awak per unit nol dan seluruh upah awak hilang tanpa galat (pembaginya dijaga). Tidak terjadi di masukan ini.

### Rakitan
- `bangun_kebijakan.py` kini membaca `BAHAN-KEBIJAKAN-OPS-29-beku.md` (salinan KEBIJAKAN OPS-29 sebelum revisi 10) di folder ini. Sebelum isinya diubah, rakitan dari bahan beku terbukti sama byte demi byte dengan KEBIJAKAN lama (md5 `f4316478d42aa5b078b226cf1e6913db`). Beri nama berkas sebagai argumen untuk merakit ke tempat lain tanpa menimpa KEBIJAKAN.md.
- `KEBIJAKAN-sebelum-revisi10.md` = KEBIJAKAN OPS-35 lama.

## Revisi 11 (jenis `kalimat`)

### Yang berubah
- K-27; K-10 (harga lokal masuk landed cost penawaran); O.1 (`KLAIM_TERIMA_RP`, `LANDED_ASUMSI`); O.2 kalimat pembuka (hubungan kontrol TB).
- MUTASI: 26 baris, tidak ada yang diganti atau ditambah; mutasi yang membuang harga lokal atau biaya proses hasilnya sama di masukan ini.
- Rakitan: sebelum disunting, hasil perakit terbukti sama byte demi byte dengan KEBIJAKAN lama.
- `KEBIJAKAN-sebelum-revisi11.md` = KEBIJAKAN lama. Tidak ada angka laporan, akun TB, atau pos rinci yang berubah.

### Pemeriksaan
- `periksa_rev11.py`: `hasil.csv` 5.247 sel dan `tb_akhir.csv` 336 sel, 0 beda; K-27 12 dari 12; landed cost penawaran 12 dari 12; kontrol TB 6 dari 6; mutasi 26 dari 26; rakitan sama.
- `hitung_tangan.py` disesuaikan: 2.475 sel, 0 beda; POS-LAPORAN 123 dari 123; POS-RINCI 651 dari 651; TB 336 sel, 0 beda. `bukti_mutasi.py` 26 dari 26 (hitung tangan, bukan mesin).

### Cabang yang tidak teruji
- Biaya proses sendiri per unit kosong. Harga lokal kosong.

### Keraguan
- Keraguan 1 di atas SELESAI untuk harga rupiah. Bea per produk (bukan per pemasok) tetap.
- Bea hanya mengenai harga USD, tidak mengenai harga lokal, sama seperti di harga beli K-26.
