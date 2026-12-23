# CATATAN PENULIS KEBIJAKAN: OPS-73 (E12 marketplace + E10 langganan dan iklan)

Status: usulan. Penulis membaca rumus registry, `mesin/MESIN.md`, dan nilai tersimpan workbook `model/o73x.xlsx` (lewat `wb.py`; workbook itu sama dengan mesin sel demi sel menurut CATATAN-PAKET). Mesin hitung tidak dijalankan. Tidak membuka `spec56.json`, `spec-induk.json`, `scan.json`, atau `larangan.txt`. `masukan/` tidak diubah. Penyusun kunci tidak membaca berkas ini.

## 0. Bukti kebijakan cukup

`hitung_e10.py` dan `hitung_e12.py` menghitung dengan tangan **dari kalimat kebijakan**, memakai `masukan/` apa adanya. Hasilnya dibandingkan dengan workbook, dan semuanya **cocok** (toleransi 0,5 Rp) di tiga bulan.

E10:
- per paket: pelanggan, pendapatan tetap dan pemakaian, diskon, kredit SLA, kas prabayar, saldo prabayar, kedaluwarsa, pendapatan belum ditagih, pendapatan neto, tagihan, aset komisi, amortisasi, dan komisi perpanjangan;
- biaya SDM langsung E10, biaya per jam, kapitalisasi, beban riset, rilis, amortisasi, dan saldo perangkat lunak;
- biaya per pemakaian, biaya dukungan, delapan nilai pool, faktor serap, beban menganggur, overhead per paket, dan beban pokok per paket.

E12:
- pendapatan neto, NTB, pengurang, beban promo, tagihan kredit, piutang refund, dana titipan, utang kepada mitra, kas dibatasi, pungutan, poin, dompet, upah harian, beban menganggur, dan biaya langsung.

Simpul lapis umum:
- pendapatan bersih, beban pokok, dan beban pokok sebelum eliminasi;
- penjualan internal = biaya pasokan;
- PPN keluaran, piutang ketiga kanal, dasar pembelian non-bahan, akrual, beban penjualan, dan pendapatan (beban) lain-lain;
- aset modal kerja, arus kas investasi, dan penyusutan total.

Lapis umum lain (pajak, kas, revolver, neraca) memakai kalimat yang sama dengan OPS-67. L1 kedua paket identik, dan kalimat itu sudah teruji kunci 111/111 di OPS-67.

## 1. Keraguan dan kemungkinan celah registry

1. **Beban penelitian dan pengembangan E10 masuk "pendapatan (beban) lain-lain"** (ekspor `IF_PL_LAIN` = − total beban riset). Pos ini berada di dalam laba usaha, tetapi di luar laba kotor, beban penjualan, dan beban umum. Fase "pemeliharaan" berporsi kapitalisasi kosong, sehingga jam pemeliharaan **seluruhnya** menjadi beban riset, bukan beban pokok. Beban riset total sekitar 0,61–0,64 M per bulan. Ini mungkin tidak disengaja. Kebijakan K-229b dan K-100 menulisnya apa adanya.
2. **Upah harian E12 ikut dipikul E10.** Upah tenaga lepas harian E12 masuk biaya SDM LANGSUNG lapis umum, yang kemudian dibagi 45/55. Akibatnya 55% upah harian marketplace menjadi biaya tenaga teknologi E10 (sebagian dikapitalisasi ke perangkat lunak). Ini kemungkinan celah desain di antarmuka `IF_UPAH_VARIABEL` untuk paket multi-engine. Kebijakan K-52 dan K-241 menulisnya.
3. **Pembelian bersih = biaya pasokan − penjualan internal** di dasar PPN masukan dan utang usaha bahan. Di masukan ini nilainya nol karena keduanya dibuat sama persis. Registry tidak punya cek kesamaan. Bila tidak sama, selisihnya (bisa negatif) dikenai PPN masukan dan utang bahan. Lihat K-242 dan kasus uji ubah 1 di CATATAN-PAKET.
4. **Komisi lapis umum di kanal E10.** Catatan registry `L2.E10.KOMISI_KAPITAL` meminta komisi lapis umum kanal E10 **kosong** supaya tidak terbeban ganda. Masukan mengisi 3% di `iklan tayang`. Saya menafsirkannya sebagai komisi agensi iklan, yang berbeda dari komisi perolehan pelanggan (K-41), karena komisi perolehan hanya ada di kanal `langganan konsumen`. Pemilik perlu memastikan tafsiran ini.
5. **Pool 1 E10 (biaya SDM operasi layanan) bersifat SEMI tetapi tanpa porsi variabel**, sehingga seluruhnya tetap dan terkena faktor serap. Beban menganggur E10 Maret (0,96 M) sebagian besar berasal dari pool ini dan pool tetap lain, karena kapasitas segmen naik dari 1,35 juta menjadi 2,1 juta. Ini wajar menurut rumus.
6. **Faktor serap E10 berbasis utilisasi kapasitas segmen** (pelanggan × beban kapasitas per pelanggan), bukan jam. Bila utilisasi melebihi normal, faktor dibatasi 1 dan tidak ada "serapan lebih" (Jan dan Feb: utilisasi 0,788 dan 0,795 lawan normal 0,75).
7. **Kebijakan OPS-67 K-35 sudah usang.** Teks itu menyebut jumlah basis alokasi "wajib tidak nol", padahal registry E12 (identik di OPS-67 dan OPS-73) sekarang menjaga alokasi (`JIKA`) dan mengalihkan pool tanpa basis ke beban menganggur. Di sini ditulis menurut registry sekarang (K-35, K-235). Hal ini tidak berpengaruh pada kunci OPS-67.
8. **Pembagi tanpa penjaga yang masih ada** (bagian P b):
   - E10: umur pelanggan (dipakai di **semua** paket oleh realisasi bundel, aktivasi, dan amortisasi komisi), umur manfaat perangkat lunak, umur perangkat dipasang, harga jual berdiri sendiri perangkat + berulang (pengganjal 1 di masukan), dan jam operasi + jam fase;
   - E12: utilisasi normal (kedua engine) dan jumlah jam layanan E12.

   Celah 1 CATATAN-PAKET untuk `ALOK_PERANGKAT` dan `PENY_PERANGKAT` tetap terbuka.
9. **Dasar PPN E10 = tagihan terbit + kas prabayar diterima.** Pendapatan kedaluwarsa tidak dikenai PPN lagi, dan kredit SLA serta diskon mengurangi dasar lewat pendapatan. PPN atas kas prabayar dikenakan saat diterima walaupun pendapatannya diakui kemudian. Saya menilainya konsisten. Tidak dicek lawan aturan pajak.
10. **Amortisasi perangkat lunak mulai bulan sesudah rilis**, karena dasarnya saldo siap pakai bulan lalu. Rilis Maret (2,46 M) baru diamortisasi April, di luar horizon.
11. **Saldo prabayar target memakai hari kalender bulan itu.** Februari (28 hari) menaikkan target saldo relatif terhadap pendapatan. Kas prabayar paket tahunan Februari melonjak menjadi 6,6 M, antara lain karena diskon tahunan turun dari 10% ke 6% dan hari kalender lebih pendek. Ini wajar menurut rumus.
12. **Nama pool E12** mewarisi nama biro perjalanan ("reservasi", "usaha perjalanan"). Kebijakan memakai nama anggota apa adanya dan memberi keterangan.
13. **Baris L3 yang mencampur kanal dua engine** (`PDPT_NETO_TOTAL`, `ARPU_TOTAL`, dan `LABA_KOTOR_PER_PENGGUNA`) dan `HPP_TOTAL` sebelum eliminasi sudah dikenal di CATATAN-PAKET. Di kebijakan keduanya hanya ditulis sebagai memo (bagian O).
14. **Volume terdistribusi E10 dipakai dengan dua arti** (voucher lawan tayang). Akibatnya susut jaringan tidak bermakna; ini sudah dikenal (OPS-69 celah 3). Ditulis sebagai memo.

## 2. Kalimat lapis umum yang diubah

33 nomor bertanda †: K-01, K-06, K-07, K-08, K-09, K-40, K-41, K-44, K-45, K-50, K-52, K-56, K-58, K-62, K-65, K-66, K-68, K-80, K-81, K-82, K-84, K-85, K-90, K-91, K-92, K-93, K-94, K-95, K-96, K-100, K-101, K-102, K-103.

Perubahan menurut kelompok:
- **K-09 dan K-52.** Baris Input kerangka menyebut `L2.E10.BASIS_UPAH` dan `L2.E10.TARIF_BORONG`, yang tidak ada di registry. Keduanya diganti dengan input upah harian E12. Untuk K-09, `L2.E10.HARGA_USD` memang ada (perangkat, tidak hidup) dan dipertahankan.
- **K-82, K-84, K-85, K-95, K-96, K-102.** Saldo PPN dan PPh bertanda berada di liabilitas, dan pajak tangguhan bertanda berada di aset (sama dengan OPS-67; L1 identik).
- **K-80, K-81, K-90, K-91.** Diubah untuk eliminasi internal, dasar PPN dan dasar piutang E10 (tagihan + kas prabayar), dan pembelian bersih.
- **K-100, K-101, K-102, K-103.** Ditambah beban riset di lain-lain, amortisasi perangkat lunak di penyusutan, aset tetap engine di aset, dan kapitalisasi di arus kas investasi.
- **K-45.** Rujukan amortisasi biaya dibayar di muka dikoreksi dari K-63 ke K-65. Pada K-55 hanya penandanya yang dihapus.
- **Tidak diubah:** K-02 sampai K-05, K-42, K-43, K-51, K-53 sampai K-55, K-57, K-60, K-61, K-63, K-64, K-67, K-70 sampai K-72, K-83, K-86, K-87, dan K-104.

## 3. Blok engine

- **Shift tambahan:** tidak ada di E10 maupun E12 (K-30a).
- **Tarif pool mengikuti kegiatan:**
  - E12: sistem reservasi (per transaksi) dan pusat layanan (per jam layanan), K-32a;
  - E10: pusat data (per jam server, ikut skenario energi) dan pemeliharaan platform (per pelanggan ditagih), K-232.
- **Hidup:**
  - E12: peran AGEN/MERCHANT, komisi, biaya layanan, refund dan komisi batal, poin, promo, insentif mitra, kredit, dana titipan, piutang refund, utang kepada mitra, kas dibatasi, dompet, pungutan, biaya kartu, kompensasi, penipuan, beban penjualan khusus, upah harian, sembilan pool, dan porsi internal;
  - E10: pelanggan, paket tetap, iklan berjenjang, diskon, SLA, prabayar, kedaluwarsa, belum ditagih, komisi dikapitalisasi, perpanjangan, biaya per pemakaian, dukungan, pasokan, tenaga teknologi, kapitalisasi, rilis, amortisasi, kapasitas segmen, delapan pool, dan kontrak merugi.
- **Tidak hidup** (diuraikan singkat):
  - E12: blok, deposit, tur, pihak ketiga, kasbon, utang biaya, dana jamaah, dan uang muka pembeli;
  - E10: lisensi, pemeliharaan, perangkat bundel dan dipasang, aktivasi, kompensasi tarif, garansi, dan pungutan regulator.

## 4. Mutasi

33 mutasi di `tertutup/MUTASI.csv` (tujuh terakhir ditambah di revisi 10, bagian 7), dengan format OPS-67 (`nama,id,lama,baru`): 20 di E10, 12 di E12, dan 1 di lapis umum (eliminasi pendapatan). `periksa_penulis.py` memastikan setiap `lama` ada di rumus dan rumus hasil mutasi terbaca parser `mesin/rumus.py`.

`bukti_mutasi.py` memastikan setiap `lama` muncul tepat sekali, dan selisih langsung di sel yang dimutasi tidak nol di paling sedikit satu bulan. Selisih ini dihitung dari nilai workbook. Uji tangkap sebenarnya belum dijalankan, karena kunci belum ada.

**Hanya tertangkap kunci rinci** (jumlah beban pokok tidak berubah, karena alokasi + menganggur selalu sama dengan nilai pool):
- "faktor serap E10 tanpa batas atas 1": tertangkap di `L2.E10.FAKTOR_SERAP`, `IDLE`, `OVH_PLAN`, dan `HPP_O`;
- "bagian mengikuti kegiatan pusat data dibagi menurut jam tenaga": tertangkap di `L2.E10.OVH_PLAN` dan `HPP_O`;
- "jam tersedia E12 tanpa porsi biaya bersama": tertangkap di `L2.E12.IDLE` dan `BIAYA_LANGSUNG`. E12 hanya punya satu kanal, jadi beban menganggur dan alokasi saling menutup di laporan.

Mutasi alokasi E12 antar kanal sengaja tidak dibuat, karena E12 hanya punya satu kanal sehingga tidak mengubah angka.

## 5. Cabang tak teruji oleh masukan ini

E12:
- seluruh cabang PRINSIPAL (penjualan bruto, refund prinsipal, dasar PPN dari nilai ditagih, unit blok, uang muka bulan berikut);
- cabang pelanggan menurut kontrak PENGGUNA;
- batas pengurang pendapatan yang mengikat (pengurang selalu < pendapatan sebelum imbalan) dan batas nol pendapatan sebelum imbalan;
- batas nol setoran dana titipan, setoran kepada mitra, dan setoran pungutan (semua setoran positif);
- insentif volume; selisih tarif; porsi komisi dibalik di antara 0 dan 1 (masukan: 1);
- porsi penampung kosong;
- alokasi ke lebih dari satu kanal (semua porsi basis = 1);
- alokasi dengan jumlah basis nol;
- tarif pool kosong;
- blok, deposit, tur, pihak ketiga, kasbon, dan dana jamaah.

E10:
- porsi prabayar di antara 0 dan 1;
- batas nol kas prabayar (kas selalu positif);
- kedaluwarsa paket tahunan (kosong);
- lisensi, pemeliharaan, perangkat (bundel, dipasang, persediaan, harga rata-rata, target bulan berikut), aktivasi, kompensasi tarif, garansi, dan pungutan regulator;
- porsi penjualan internal E10;
- lebih dari satu segmen (segmen penentu trivial);
- kapasitas segmen kosong;
- basis luas (tidak dipakai pool);
- porsi variabel di pool 1;
- jumlah basis nol;
- varians bulan AKTUAL;
- rilis di dua bulan berturut-turut.

Cabang yang **teruji**: faktor serap dibatasi 1 (Jan dan Feb) dan di bawah 1 (Mar), batas nol kredit SLA (Jan dan Mar), dan batas atas jenjang dibatasi lawan tanpa batas.

Lapis umum:
- penarikan revolver (saldo rekening koran nol di ketiga bulan);
- PPN dan PPh lebih bayar (saldo selalu positif);
- pengiriman, listing, dan uang muka lapis umum;
- pembelian bersih tidak nol;
- cek biaya bersama tidak nol;
- semua skenario L1.17.

## 6. Alat (`tertutup/`)

- `KEBIJAKAN-kerangka-asli.md`: salinan kerangka penyiap.
- `bagian_BE.md`, `bagian_OP.md`: bahan bagian B–E (per engine + E.3 aliran antar-engine) dan bagian O–P.
- `bangun_kebijakan.py`: menyusun KEBIJAKAN.md. Setiap penggantian diperiksa kena tepat sekali, dan tidak ada sisa `[SESUAIKAN]`.
- `periksa_penulis.py`: memeriksa bahwa:
  - id di baris Input ada di DAFTAR-INPUT, dan id saldo awal ada di POS-SALDO;
  - semua 234 input engine dan lapis khusus disebut di baris Input;
  - tidak ada rujukan K tanpa definisi (122 nomor);
  - tidak ada nama fungsi rumus di dokumen;
  - POS-RINCI (40 baris) cocok registry;
  - mutasi terbaca parser.
- `wb.py`: dulu pembaca nilai tersimpan workbook; sejak revisi 10 membaca `/tmp/s7/f/OPS-73/hasil.csv` (bagian 7). `hitung_e10.py` dan `hitung_e12.py`: hitung tangan dari kebijakan lawan workbook. `bukti_mutasi.py`: bukti mutasi mengubah angka.
- Uji mutasi membaca `OPS-73/MUTASI.csv`, jadi mandor perlu menyalin `tertutup/MUTASI.csv` ke sana saat uji (sama dengan OPS-67).

## 7. Revisi 10 (22 Des 2026)

**Yang mengenai paket ini:** R-b03 (E12) dan R-b10 (E10). Masukan tidak berubah.
- R-b03: `L2.E12.PPN_PIUTANG` = `IF_DASAR_PPN` x `PORSI_KREDIT` x porsi kena PPN x tarif; `L2.E12.IF_DASAR_PIUTANG` = (`TAGIH_KREDIT` x (1 - porsi internal) + `PPN_PIUTANG`) / (1 + porsi kena PPN x tarif). Lapis umum mengalikan faktor PPN itu lagi, jadi kebijakan menjelaskan piutang langsung sebagai tagihan + PPN; hasilnya sama. Hanya kanal `komisi transaksi platform` yang kena.
- R-b10: baris baru `L2.E10.KAPITAL_PENGURANG` = `KAPITAL_TOTAL` ke akun `KAPITALISASI_BIAYA`; `POOL_SDM_OPS` memakai baris itu. Nilai pool, kapitalisasi, dan beban pokok sama.

**K-nn yang berubah:** K-20, K-90, K-229b (penyajian TB); penjelasan di K-240 dan K-242. K-16, K-80, K-222, K-243, bagian P, dan POS-RINCI diperiksa dan tetap benar. Kebijakan paket ini tidak punya bagian O.2, jadi isi akun TB ditambahkan sebagai tabel di akhir bagian O. Tabel itu juga menjawab catatan penyusun kunci bahwa kebijakan belum menyebut akun TB biaya yang dikapitalisasi.

**Pemeriksaan:**
- `hitung_e10.py` dan `hitung_e12.py` (piutang E12 diperbarui) kini dibandingkan dengan keluaran mesin sesudah revisi, bukan workbook: semua cocok. `model/o73x.xlsx` masih versi sebelum revisi.
- `periksa_rev10.py` menghitung semua sel yang berubah antara `/tmp/dasar10/OPS-73` dan `/tmp/s7/f/OPS-73`: 117 dari 117 cocok (POS-LAPORAN 54, akun TB 24, sisanya baris antara dan memo). Pos hilir memakai komponen yang tidak berubah dari keluaran lama; skrip berhenti bila komponen itu ternyata berubah. Sel lain sama dengan keluaran lama: POS-LAPORAN 69, akun TB 444, POS-RINCI 369. Neraca hitung tangan seimbang.
- Kontrol TB di bagian O diperiksa pada keluaran mesin: jumlah akun laba rugi tanpa `K14_BEBAN_RD` dan `IDLE` = - laba bersih kumulatif di tiga bulan. Sebelum revisi kontrol ini meleset sebesar kapitalisasi kumulatif.

**Mutasi:** 26 mutasi lama tetap terpasang tepat sekali; tidak ada yang diganti. "Dasar PPN E12 tanpa eliminasi penjualan internal" kini juga mengubah piutang E12. Tujuh ditambah: lima atas piutang E12 (PPN tanpa porsi kredit; PPN dari nilai tagihan penuh, perilaku lama; tanpa PPN; tidak disetarakan ke sebelum PPN; tanpa eliminasi internal) dan dua atas E10 (pengurang kapitalisasi tidak dicatat; biaya dikapitalisasi tetap masuk pool). `bukti_mutasi.py`: 33 dari 33 mengubah angka. Uji lewat mesin belum dijalankan; mandor perlu menyalin daftar baru ke `OPS-73/MUTASI.csv`.

**Keraguan baru:**
1. **Saldo pembuka belum disetarakan.** Piutang pembuka kanal komisi 7.000 jt masih menurut cara lama. Bila susunannya sama dengan Januari, kelebihannya kira-kira 657 jt (perkiraan: 7.000 x 713,9 / 7.600,5). Sebesar itu kas operasi Januari terbantu sekali, dan beban kerugian piutang Januari menjadi pemulihan. Perbaikan bersih: turunkan saldo pembuka piutang dan cadangannya, lawan saldo laba. Itu mengubah masukan dan kunci.
2. **`K14_BEBAN_RD` masih ganda di TB**, seperti `IDLE`: biaya yang sama sudah ada di akun gaji, dan tidak ada akun lawannya. Kapitalisasi kini punya lawan, beban riset belum. Laporan tidak kena, tetapi jumlah TB laba rugi tidak sama dengan laba tanpa kontrol khusus di atas.

## 8. Revisi 11 (22 Des 2026)

**Yang mengenai paket ini:** hanya R-b04 (E12). Baris memo baru `L2.E12.GTV_P_TUNAI` = `GTV_P` x (1 - `PORSI_KREDIT`); `L2.E12.UM_PELANGGAN` kini membaca baris itu. Jenis paket `kalimat`: tidak ada angka yang berubah. Masukan tidak berubah.

**Yang berubah di dokumen:** K-26, K-96 (keterangan komponen), bagian O (pos memo baru dan kalimat jumlah akun neraca). K-20, K-90, K-93, K-243, dan bagian P diperiksa dan tetap benar. POS-RINCI tetap 40 pos.

**Mengapa hasilnya sama:** kanal `komisi transaksi platform` punya porsi kredit 5 persen, tetapi berperan AGEN. NTB prinsipalnya nol dan hari muka kosong, jadi uang muka nol dengan rumus lama maupun baru.

**Pemeriksaan (`tertutup/periksa_rev11.py`):** 5.775 dari 5.775 sel lama sama; sel baru hanya `GTV_P_TUNAI`. Uang muka menurut K-26: 9 dari 9 cocok, semuanya nol. Jumlah akun neraca nol; sisa akun laba rugi sama dengan `K14_BEBAN_RD` + `IDLE` di tiga bulan. `hitung_e10.py` dan `hitung_e12.py` dijalankan ulang: semua cocok.

**Mutasi:** 33 dari 33 terpasang tepat sekali dan menurut `bukti_mutasi.py` mengubah angka; tidak ada yang diganti. Mutasi atas uang muka tidak ditambahkan karena hasilnya tetap nol.

**Rakitan:** sebelum disunting, hasil `bangun_kebijakan.py` sama byte demi byte dengan `KEBIJAKAN.md`. Skrip hanya membaca `tertutup/` paket ini, jadi tidak ada yang perlu dibekukan.

**Keraguan baru:** tidak ada. `K14_BEBAN_RD` tetap tanpa akun lawan (bagian 7).
