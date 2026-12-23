# CATATAN PENULIS KEBIJAKAN: PRD-66 (engine E2, pabrik rokok)

Status: usulan. Penulis membaca rumus registry, `masukan/`, dan `CATATAN-PAKET.md`; mesin hitung tidak dijalankan. Registry L1, L2-E2, L2-IF paket ini (dibangun ulang 20 Des) identik dengan paket PRD-24 per id dan rumus, jadi kalimat lapis umum dan uraian engine inti mengikuti KEBIJAKAN PRD-24 (408/408 pos laporan, 777/777 pos rinci, 25/25 mutasi di back test-nya). Yang ditulis baru: lapis khusus PRD-66 dan blok engine yang baru hidup di paket ini: pita cukai, cukai melekat, cukai keluar pabrik, utang cukai/pajak rokok dan jaminan, PPN hasil tembakau, cadangan NRV, basis pakai PROSES.

`tertutup/cek_operasi.py` menghitung ulang engine dari masukan menurut KEBIJAKAN (angka lapis umum yang dipakai engine, yaitu biaya SDM per kelompok dan penyusutan pabrik, diambil dari keluaran), lalu membandingkannya dengan keluaran mesin lama di `/tmp/p66` (boleh untuk penulis): **492 sel, 0 beda**, mencakup ke-40 pos rinci dan PPN keluaran. Akun TB K18_BEBAN_CUKAI, BEBAN_NRV, K18_BEBAN_JAMINAN_CUKAI, UPAH_HARIAN, HPP, OVH_LISTRIK, PENJUALAN (kumulatif Maret) dicocokkan dengan `/tmp/p66/tb_akhir.csv`: cocok. Angka pokok: utilisasi kemas dan pita 78,6% / 111,2% / 95,8% (penentu tiap bulan); satu shift cadangan kemas terbuka Februari (60 juta × 1,06 = 63,6 juta); faktor serap Januari 0,924, Februari–Maret 1; tarif borongan stasiun linting 219,9 / 211,2 / 209,8 per pak.

## 1. Keraguan dan kemungkinan celah registry

1. **Upah borongan linting dibagi ke ketiga produk** (celah 1 CATATAN-PAKET). Tarif stasiun = rata-rata tertimbang (hanya kretek tangan 660/pak), lalu dikalikan unit keluar linting **setiap** produk. Total benar, tetapi produk mesin menanggung borongan pelinting. K-33 menuliskannya apa adanya dan tegas, supaya penyusun kunci tidak "membetulkan".
2. **NRV dan biaya per pak tanpa cukai keluar pabrik** (celah 2). Dasar NRV = biaya per pak + rata-rata pungutan melekat; cukai 20% rokok putih yang dilunasi saat keluar tidak ikut. K-35e menyebutnya.
3. **Pengembalian cukai barang musnah tanpa piutang.** Seluruh cukai melekat unit dihapus keluar dari persediaan, hanya (1 − 50%) yang dibebankan; sisanya hilang dari neraca tanpa aset pengganti, sehingga efektif menjadi kas masuk bulan itu lewat arus kas operasi. Bisa jadi tidak dimaksudkan (pengembalian biasanya diterima belakangan).
4. **Piutang memakai PPN umum atas pendapatan neto, PPN keluaran memakai PPN hasil tembakau atas HJE.** Piutang (K-90) dan saldo PPN (K-82) tidak konsisten satu sama lain: PPN yang ditagih ke pelanggan menurut piutang ≠ PPN yang terutang. Rumus apa adanya.
5. **Utang cukai dihitung ulang dari arus satu bulan** × porsi tunda × 60 hari ÷ hari kalender (bukan dari jadwal jatuh tempo). Dengan penundaan 60 hari, saldo setara ±2 bulan arus bulan berjalan, bukan arus dua bulan terakhir. Cukai timbul memakai pita **ditebus** (bukan pita terpakai). Jaminan dihitung dari saldo akhir, bukan rata-rata.
6. **PPN hasil tembakau** dihitung dari volume jual × HJE di bulan penjualan, sedangkan memo FSLI_17 memakai pita ditebus. Timing dibayar di muka saat tebus pita belum dimodelkan (celah dikenal).
7. **Stasiun linting mencampur mesin dan tangan** (celah 3): hanya memo (kapasitas linting, kebutuhan operator). Utilisasi linting kecil (11–16%), tidak memengaruhi penentu.
8. **Pita rusak** ikut "terpakai" dan nilainya melekat ke pak baik (tidak dibebankan terpisah).
9. **Beban NRV boleh negatif** (pemulihan); di masukan ini saldo cadangan naik tiap bulan.
10. **Pembagi tanpa penjaga** (dibaca ulang di registry 20 Des): kapasitas normal (`FAKTOR_SERAP`), jumlah jam orang semua produk (`UPAH_PRODUK`), hasil kali (1 − reject) (`INPUT_RANTAI`), tarif PPN umum (`PPN_HT_SELISIH`), volume produksi di memo `HPP_VAR`, dan hari kalender (selalu > 0). Pembagi memo L3 (`TARIF_BORONG_LINTING`, `RACIKAN_PAK`, `KONVERSI_PAK`, `KEMAS_PAK_BIAYA`, `PORSI_MATANG_DAUN`, `TARIF_PAK_BORONG`, `UPAH_SATUAN_MODEL`, `KAP_JAM_LINTING`) dijaga. Tidak ada yang nol di masukan ini.
11. **Catatan FSLI_13 usang**: berlabel liabilitas tetapi berisi arus potongan bulan itu; engine punya liabilitas rabat terutang (kosong). Satuan `CEK_BERAT_DAUN` dan `CEK_PITA_PAKAI` tertulis Rp (celah 5).
12. **TB laba rugi mencatat biaya pabrik dua kali** (menurut sifat dan lewat HPP/IDLE/AFKIR); disebut di O.2. Cukai tidak dicatat menurut sifat (hanya K18_BEBAN_CUKAI), jadi tidak dobel.
13. Isian berperiode menimpa `*` (harga kretek mesin ke grosir Maret 14.000; harga daun per bulan) adalah konvensi mesin; disebut di K-10a, K-26, P(a).

## 2. Kalimat lapis umum yang diubah (†)

K-01, K-07, K-08, K-44, K-45, K-52, K-56, K-58, K-64, K-65, K-66, K-80, K-81, K-82, K-84, K-85, K-90, K-91, K-94, K-95, K-96, K-100, K-102, K-103 (24 nomor).
- Sama dengan PRD-24: K-82/84/85/95/96/102/103 (saldo PPN dan PPh bertanda, pajak tangguhan bertanda), K-44, K-45, K-52/56/58 (shift masuk upah harian LANGSUNG di angka antarmuka), K-65, K-66.
- Baru untuk PRD-66: K-80 (dasar PPN hasil tembakau), K-81 dan K-91 (pita bukan pembelian bahan), K-90 (piutang tetap PPN umum atas neto), K-94 (pita, cukai melekat, cadangan NRV), K-96 (utang cukai dan pajak rokok), K-100 (beban jaminan di beban keuangan), K-103 (perubahan saldo cukai di operasi), K-64 (gudang pematangan daun, mulai Januari), K-01/07/08 (pak, cukai/HJE/NRV tidak diindeks, skenario).
- Tanpa †: K-40 ("semua produk"), K-63 (kalimat "tidak ada pelepasan"), K-09/50/55 (penanda dihapus).

## 3. Blok engine

- **Shift tambahan: ada** (K-22a), hanya kemas dan pita, terbuka Februari.
- **Tarif pool mengikuti kegiatan: ada** (listrik 20.000, air 3.000, pemeliharaan mesin 15.000 per jam mesin).
- Hidup: reject tiga stasiun, basis pakai MASUK/PROSES/BAGUS dengan titik pakai linting, borongan linting, sepuluh pool, faktor serap, penghapusan dan afkir, pita, cukai melekat, cukai keluar, utang cukai/pajak rokok, jaminan, PPN hasil tembakau, NRV, potongan, retur.
- Netral (K-17): rabat/retur terutang, hak pengembalian, garansi, royalti, PPnBM, usang, pengembangan, rework, rute "tidak lewat", tarif borongan khusus produk, USD, penjualan internal, afal, klaim, beban penjualan khusus engine.

## 4. Cabang tak teruji oleh masukan ini

- Shift: cadangan mengikat (kekurangan > cadangan), lebih dari satu shift, stasiun lain dengan cadangan, jam satu shift nol.
- Rute "tidak lewat" (kosong: semua produk lewat semua stasiun); basis upah JAM (tidak ada); tarif borongan khusus produk; basis pakai kosong/lain; rework.
- Pool dengan jumlah basis nol; jumlah jam mesin nol; jam mesin stasiun nol pada biaya shift.
- Penjaga rata-rata bahan, biaya per pak, rata-rata pita, rata-rata pungutan melekat (semua pembagi positif); pembelian bahan, pita ditebus, dan volume produksi pada batas nol tidak diperiksa satu per satu.
- Blok cukai: produk tanpa tarif cukai (penjaga KOSONG pada rata-rata pita dan pungutan); produk tanpa tarif PPN hasil tembakau (dasar biasa); NRV kosong; pemulihan NRV (beban negatif); porsi tunda kosong; porsi keluar 100%.
- Teruji: tarif borongan per pak nol untuk produk mesin (batang per satuan kosong); porsi cengkeh kosong (rokok putih); isian berperiode; penghapusan; utilisasi di bawah dan di atas normal; PPh lebih bayar (saldo negatif).
- Varians produksi (bulan aktual); skenario L1.17; semua cek pembanding aktual L3 dan `CEK_PAKAI_GL`.
- Lapis umum: kurs dan valas, derivatif, kas dibatasi, talangan, provisi, pengukuran kembali imbalan kerja, setoran modal, rugi fiskal awal, PPh 29, pajak tangguhan, pelepasan aset, penarikan dan pelunasan revolver (kas tidak pernah di bawah minimum), pembayaran bonus (Desember), saldo PPN lebih bayar, uang muka pelanggan, alokasi biaya bersama, beban umum selain sewa kantor, jasa profesional, ATK.

## 5. Mutasi

25 mutasi di `tertutup/MUTASI.csv` (format PRD-01). Semua `lama` ada di rumus dan rumus hasil mutasi terbaca parser (`periksa_penulis.py`). Uji tangkap belum dijalankan (butuh kunci); `uji_mutasi_kunci.py` membaca `PRD-66/MUTASI.csv`, jadi mandor perlu menyalinnya dari `tertutup/`. Semua dipilih supaya mengubah angka pada masukan ini (parameter yang disentuh tidak nol). Tidak dipakai dari pola PRD-24: rute diabaikan (tidak ada sel "tidak lewat"), faktor serap memakai jam shift (penentu tetap kemas, faktor serap Feb tetap 1), bahan landed/setup/SKU/EO/karantina/klaim (baris tidak ada atau kosong).

**Kemungkinan hanya tertangkap kunci rinci atau lemah di laporan:**
- "sisa upah langsung dibagi menurut jam mesin": jumlah upah langsung tetap; laporan berubah hanya lewat pergeseran saldo barang jadi, beban pokok, dan NRV antarproduk (kemungkinan besar tetap tertangkap karena jam orang kretek tangan jauh lebih besar dari jam mesinnya).
- "biaya shift tidak dibayar lewat upah": biaya produk tetap; tertangkap lewat akun UPAH_HARIAN, utang gaji, dan kas (Februari dan sesudahnya).

**Bergantung pada bulan atau produk:** mutasi shift dan "overhead tetap diserap lebih dari 100%" hanya Februari dan sesudahnya; "target stok bahan bulan berjalan" tidak mengubah Maret; "porsi lunas keluar tetap memakai pita" hanya rokok putih; "resep daun mengabaikan porsi cengkeh" hanya produk kretek; "pengembalian cukai diabaikan" kecil (unit dihapus × rata-rata × 50%).

## 6. Catatan alat

- `tertutup/bangun_kebijakan.py`: menyusun KEBIJAKAN.md dari `KEBIJAKAN-kerangka-asli.md` (salinan kerangka penyiap) + `bagian_BE.md` + `bagian_OP.md`; 49 penggantian, tiap penggantian diperiksa kena tepat sekali.
- `tertutup/periksa_penulis.py`: 267 id di baris Input ada di DAFTAR-INPUT; 11 id saldo awal ada di POS-SALDO; semua 168 input engine dan lapis khusus disebut (baris DIMENSI disebut di bagian P); 93 nomor K tanpa rujukan yatim; POS-RINCI 40 baris cocok registry; tidak ada penanda atau nama fungsi rumus di dokumen.
- `tertutup/cek_operasi.py`: 492 sel, 0 beda dengan `/tmp/p66`.
- Registry, paket, `masukan/`, mesin, dan `alat/` tidak diubah. Potongan rumus hanya ada di `tertutup/`.

## Revisi 11

Bahan: `kerja/REVISI-11.md` butir R-a08 dan `kerja/REVISI-11b.md` (akun lawan biaya konversi E2). Masukan, `DAFTAR-INPUT.csv`, dan `POS-SALDO.csv` tidak berubah; `AKUN-TB.csv` bertambah `BIAYA_DISERAP` dan `KAPITALISASI_BIAYA`.

**Yang diubah di KEBIJAKAN:** K-17 (tarif borongan stasiun yang kosong, bukan tarif produk), K-33 bagian 1 dan baris Input, K-34 (biaya konversi didefinisikan; nilai biaya produksi tetap menurut susunan yang sama), K-52, O.1 (tarif rata-rata stasiun kini tampilan), O.2 (kalimat pembuka, hubungan kontrol TB, baris BIAYA_DISERAP, KAPITALISASI_BIAYA, IDLE), O.3 (UPAH_VARIABEL, UPAH_VAR_PRODUK, TARIF_BORONG_LINTING), P(b). K-38 diperiksa: kalimatnya tetap benar, tidak diubah. Lewat potongan `bagian_BE.md`, `bagian_OP.md`, dan `bangun_kebijakan.py`; sebelum disunting rakitannya sama byte demi byte dengan KEBIJAKAN lama (`KEBIJAKAN-sebelum-revisi11.md`). Perakit hanya membaca `tertutup/` paket ini, jadi tidak ada bahan paket lain yang perlu dibekukan.

**Butir lama yang gugur:** bagian 1 butir 1 (borongan dibagi ke ketiga produk) dan butir 12 (biaya pabrik dua kali di TB). Di bagian 4, "tarif borongan khusus produk" kini teruji. `cek_operasi.py` memakai aturan borongan lama dan keluaran `/tmp/p66`; dibiarkan sebagai arsip, diganti `periksa_rev11.py`.

**Pos rinci:** tidak ada yang diganti; ke-40 id hidup.

**Mutasi (28 baris):** "borongan dibayar per unit masuk" ditulis ulang, karena potongan lamanya masih terpasang tetapi mati (tarif stasiun kosong). Tambahan: upah borongan dibebankan ke semua produk dengan tarif rata-rata stasiun; tarif rata-rata linting dibobot unit masuk (hanya mengubah pos rinci `TARIF_BORONG_LINTING`); energi proses tidak ikut biaya konversi. Keempatnya ditiru di `periksa_rev11.py` (varian `borong_masuk`, `tarif_rata`, `bobot_masuk`, `tanpa_energi`) dan mengubah pos yang dinilai; uji dengan mesin dijalankan mandor. Perubahan `CEK_UPAH_BORONG` tidak diberi mutasi karena cek itu tidak dinilai di bulan BP.

**Pemeriksaan `periksa_rev11.py` lawan `/tmp/s7/f/PRD-66`:** 669 perbandingan, 0 beda (batas relatif 1e-6). Pos rinci 423 dari 423 sel. Pos laporan 123 sel: 54 dihitung, 69 lainnya terbukti sama dengan keluaran sebelum revisi. Akun TB: ke-30 sel yang berubah atau baru dihitung dan cocok. Jumlah akun neraca nol; jumlah akun laba rugi + laba bersih kumulatif = saldo `IDLE` di ketiga bulan. Yang berubah tetapi tidak dihitung hanya memo dan isian antarbaris (analisis kontribusi L1.7, bagian variabel beban pokok, margin memo, `CEK_CADANGAN`, tarif borongan engine, dua baris kapitalisasi bernilai nol); tidak ada yang dinilai. Biaya SDM, penyusutan, beban penjualan dan umum, serta akun neraca lain diambil dari keluaran mesin, bukan dihitung ulang.

**Keraguan baru:**
1. `BIAYA_DISERAP` tidak menutup `IDLE`; jumlah akun laba rugi TB masih berbeda dari laba sebesar saldo `IDLE` (menunggu keputusan pemilik, `REVISI-11b.md` bagian 5).
2. Tarif produk mesin bernilai nol, bukan kosong. Kalau tarif stasiun engine suatu saat diisi, produk mesin tetap tidak memikul borongan, karena nol dianggap terisi. Sesuai maksud paket ini, tetapi pembaca workbook bisa salah menganggap nol sama dengan kosong (K-04).
3. Sisa upah LANGSUNG (gaji bulanan, THR, BPJS) tetap dibagi menurut jam orang semua stasiun, jadi kretek lintingan tangan yang jam orangnya besar memikul borongan penuh **dan** bagian terbesar gaji bulanan, walaupun pelintingnya dibayar borongan. Apa adanya; dulu sebagian tertutup oleh borongan yang ikut dipikul produk mesin.

**Cabang tak teruji tambahan:** produk dengan tarif borongan produk kosong yang memakai tarif stasiun; kapitalisasi pengembangan (nol).
