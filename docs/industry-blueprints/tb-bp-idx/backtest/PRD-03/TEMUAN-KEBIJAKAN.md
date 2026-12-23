# TEMUAN KEBIJAKAN PRD-03 (untuk mandor saja; jangan diberikan ke penyusun skenario)

Dasar: registry-L1, L2-IF, L2-E2, L3-PRD-03 dalam `PRD-03/paket/`, BP-SKEMA v2, dan TINJAUAN (sampai status rilis fase 5).

Cara pakai: `KEBIJAKAN.md` ditulis menurut **niat atau praktik yang benar**. Di tempat rumus menyimpang, KUNCI akan berbeda dari hasil mesin. Selisih itu diharapkan dan dicatat di `SELISIH.md` sebagai "beda kebijakan" dengan rujukan nomor T di bawah.

Prinsip klasifikasi:
- **Penyimpangan (bagian 1):** rumus tidak sesuai praktik akuntansi, label input, atau spec. Tidak tercatat sebagai penyederhanaan yang diterima. KEBIJAKAN ditulis menurut praktik yang benar.
- **Penyederhanaan yang diterima (bagian 2):** sudah tertulis di catatan baris atau di TINJAUAN sebagai BELUM boleh tercatat. KEBIJAKAN mengikuti rumus, sehingga tidak menimbulkan selisih.
- **Konvensi ambigu (bagian 3):** semantik fungsi atau format yang tidak ditetapkan BP-SKEMA. KEBIJAKAN memilih satu tafsiran; mesin harus memakai tafsiran yang sama, atau selisihnya diklasifikasi "salah model".

---

## 1. Penyimpangan rumus dari niat atau praktik

### T-01 (TINGGI): dasar pemakaian minyak dan kemasan salah titik proses; rework mengurangi semua bahan
- **Baris:** `L2.E2.PAKAI_STD` = `L2.E2.INPUT_UNIT[p] * L2.E2.RESEP[p,m] * (L1.0.SATU - L2.E2.REWORK_PCT[p])`. Pengisinya:
  - `L3.PRD03.MINYAK_PAK` (= `OIL_UPTAKE[p] * BERAT_PAK[p] / GRAM_PER_KG`) masuk ke `L2.E2.RESEP[p,m=minyak goreng]`;
  - `L3.PRD03.KEMASAN_PAK` masuk ke `L2.E2.RESEP[p,m=kemasan primer]`;
  - `L3.PRD03.REWORK` (= `TRIM_PCT + REWORK_KEMAS`) masuk ke `L2.E2.REWORK_PCT`.
- **Masalah:**
  1. Label `L2.E2.RESEP` adalah "Pemakaian standar per unit **masuk**" (stasiun pertama). Tetapi minyak per pak dihitung dari "minyak per kg **hasil**", dan kemasan per pak dari "kemasan per pak termasuk rusak" (spec PR-E5.2: kemasan terpakai ÷ pak bagus). Karena dikalikan unit masuk stasiun pertama, kemasan membengkak sebesar 1 ÷ ((1 − reject oven)(1 − reject kemas)). Kemasan terhitung untuk potong yang sudah gugur di oven, padahal belum pernah dikemas. Minyak juga ikut membengkak bila ada reject di hulu oven.
  2. Rework (trim adonan dan remah dari kemas) menggantikan bahan **adonan** baru. Rumus mengalikan (1 − rework) ke semua bahan, termasuk minyak, kemasan primer, karton, dan label.
- **KEBIJAKAN (K-25):**
  - adonan = unit masuk stasiun pertama × takaran × (1 − rework) × (1 + selisih);
  - minyak = unit keluar oven × minyak/pak × (1 + selisih);
  - kemasan = pak bagus × pemakaian/pak × (1 + selisih).
- **Dampak:** biaya bahan per produk, pembelian (unit dan Rp), harga rata-rata, persediaan bahan, WIP, barang jadi, HPP, PPN masukan, utang bahan, kas, dan PPh.
- **Usulan perbaikan:** pemakaian bahan menurut kelompok lewat atribut `KELOMPOK_BAHAN` dengan tiga baris PAKAI (masuk stasiun pertama untuk ADONAN, keluar stasiun penentu untuk MINYAK, pak bagus untuk KEMASAN), atau tambahkan dimensi stasiun pemakaian `RESEP[p,m,s]` dengan basis keluar/masuk stasiun. Rework hanya untuk ADONAN.

### T-02 (SEDANG): upah langsung variabel tidak ditelusuri ke produk
- **Baris:**
  - `L2.E2.UPAH_PRODUK` = `(L1.9.BIAYA_SDM[k=LANGSUNG] * L2.E2.PORSI_BERSAMA) * L2.E2.JAM_ORANG_P[p] / JUMLAH_p(L2.E2.JAM_ORANG_P[p])`;
  - `L2.E2.UPAH_VAR_PRODUK` (memo) memakai pola yang sama.
- **Masalah:** `BIAYA_SDM[LANGSUNG]` sudah memuat upah borongan, yaitu `OUTPUT_STASIUN[p,s BORONG] × TARIF_BORONG`, dan upah jam, yaitu `JAM_ORANG[s JAM] × TARIF_JAM_HARIAN`. Keduanya dapat ditelusuri per produk. Rumus menggabungkan semuanya, lalu membaginya menurut jam orang **semua** stasiun. Produk yang padat jam di stasiun BULANAN ikut memikul upah borongan produk lain. Totalnya tetap sama, tetapi pembagian per produk bergeser. Karena hari WIP, hari stok, dan penghapusan berbeda per produk, saldo persediaan dan HPP total ikut bergeser.
- **KEBIJAKAN (K-33):** borongan dan upah jam ditelusuri langsung ke produk; gaji bulanan LANGSUNG beserta THR, bonus, dan BPJS dialokasikan menurut jam orang.
- **Usulan:** pecah UPAH_PRODUK menjadi bagian terlusur (dari UPAH_VARIABEL per p) dan bagian alokasi (BIAYA_SDM[LANGSUNG] − UPAH_HARIAN[LANGSUNG]).

### T-03 (TINGGI bila blok dipakai; bergantung semantik): amortisasi biaya dibayar di muka
- **Baris:**
  - `L1.12.PREPAID_AMORT` = `GARIS_LURUS(L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.1.PERIODE)`;
  - `L1.12.PREPAID_SALDO` = `AWAL(...) + PREPAID_BAYAR - PREPAID_AMORT`.
  - Pola yang sama ada di `L2.E2.AMORT_PENGEMBANGAN` (netral di PRD-03).
- **Masalah:** argumen pertama adalah arus bulan itu dan argumen ketiga adalah periode berjalan. Bila GARIS_LURUS dibaca per sel (nilai ÷ n mulai periode t), setiap pembayaran hanya diamortisasi 1/n di bulan pembayaran, lalu berhenti. Sisa (n−1)/n tertinggal di neraca selamanya. Saldo pembuka biaya dibayar di muka juga tidak pernah diamortisasi, dan tidak ada input sisa masa manfaat untuk saldo pembuka. Rumus hanya benar bila GARIS_LURUS dimaknai sebagai konvolusi (jumlah jadwal semua pembayaran sebelumnya).
- **KEBIJAKAN (K-65):** jadwal per pembayaran, kumulatif. Saldo pembuka diamortisasi selama MASA_MANFAAT mulai Januari (tafsiran pengganti karena tidak ada inputnya). ISIAN menyarankan saldo pembuka nol.
- **Usulan:** tetapkan semantik GARIS_LURUS atas deret (konvolusi) di BP-SKEMA §4, dan tambahkan input sisa masa saldo pembuka.

### T-04 (SEDANG, risiko input): dua sumber saldo pembuka aset tetap
- **Baris:**
  - `L1.11.HARGA` = `JIKA(BULAN_PERTAMA(...), L1.11.HARGA_AWAL[a], AWAL(L1.11.HARGA[a])) + RIL - HARGA_LEPAS`;
  - `L1.11.HARGA_LEPAS` = `JIKA(SAMA(PERIODE, BULAN_LEPAS), AWAL(L1.11.HARGA[a]), NOL)`;
  - pola yang sama ada di `L1.11.AKUM` dan `L1.11.AKUM_LEPAS`.
- **Masalah:** di bulan pertama, saldo berjalan diambil dari `HARGA_AWAL` (AKTUAL), tetapi pelepasan memakai `AWAL(HARGA)`, yaitu saldo_awal baris HARGA. Bila keduanya tidak sama (mis. saldo_awal HARGA tidak diisi), pelepasan di Januari tidak menghapus aset, dan seluruh hasil jual menjadi laba. Neraca tetap seimbang, jadi uji lama tidak menangkapnya.
- **KEBIJAKAN (K-60, K-63):** satu saldo pembuka. ISIAN meminta saldo_awal `L1.11.HARGA`/`AKUM` = `HARGA_AWAL`/`AKUM_AWAL`.
- **Usulan:** HARGA_LEPAS dan AKUM_LEPAS memakai cabang BULAN_PERTAMA yang sama, atau hapus salah satu sumber.

### T-05 (RENDAH, penyajian): saldo pajak dan derivatif bertanda tidak dipisah aset/liabilitas
- **Baris:**
  - `L1.15.MK_LIAB` memuat `L1.13.UTANG_PPH` dan `L1.13.SALDO_PPN` apa adanya;
  - `L1.15.TOTAL_ASET` memuat `L1.13.PAJAK_TANGGUHAN_SALDO` dan `L1.12.DERIVATIF_NW` apa adanya.
- **Masalah:** saldo lebih bayar PPN atau PPh tampil sebagai liabilitas negatif, dan liabilitas pajak tangguhan atau derivatif tampil sebagai aset negatif. Praktik (dan niat P7-14a, yang sudah diterapkan untuk PPh final lewat MAKS) adalah menyajikan saldo debit sebagai aset dan saldo kredit sebagai liabilitas.
- **KEBIJAKAN:** K-82, K-84, K-85, K-95, K-96, K-102.
- **Dampak:** hanya aset modal kerja, liabilitas modal kerja, jumlah aset, dan jumlah liabilitas, dan hanya bila saldonya negatif. Ekuitas, kas, dan arus kas tidak berubah. Saldo PPh mudah negatif di bulan awal, karena PPh 25 dapat melebihi beban YTD.

---

## 2. Penyederhanaan yang diterima (KEBIJAKAN mengikuti rumus; tidak boleh menjadi selisih)

| No | Baris | Penyederhanaan | Sumber |
|---|---|---|---|
| P-01 | L1.9.KES/JHT/JKK/JKM/JP, L1.9.UTANG_BPJS | Iuran BPJS pekerja harian dan borongan tidak dihitung | catatan baris; TINJAUAN BELUM |
| P-02 | L1.9.UTANG_GAJI | Potongan PPh 21 dan iuran bagian karyawan tidak dipisah | catatan baris |
| P-03 | L2.E2.PDPT_GRADE2 | Produk KW terjual bulan yang sama; biaya tidak dipisah | catatan baris; TINJAUAN |
| P-04 | L2.E2.RETUR | Barang retur rusak, tidak kembali ke persediaan | catatan baris; TINJAUAN |
| P-05 | L1.14.UTANG_LAIN | Belanja modal dicatat saat dibayar, tanpa utang capex | catatan baris |
| P-06 | L1.14.CKPN_BEBAN | Penghapusan dan pemulihan piutang tidak dimodelkan | catatan baris |
| P-07 | L1.13.DIVIDEN | Dividen tunai di bulan pengumuman, tanpa utang dividen | kandidat naik lapis K13 |
| P-08 | L1.12.BUNGA | Bunga dari saldo awal bulan; penarikan bulan itu tidak berbunga | catatan baris |

---

## 3. Konvensi ambigu yang harus dipastikan mesin hitung

### T-06: semantik NILAI_KINI untuk sewa (wajib anuitas di muka)
- **Baris:**
  - `L1.12.ROU_AWAL` = `NILAI_KINI(BAYAR_SEWA, DISKONTO / BULAN_PER_TAHUN, MASA_SEWA)`;
  - `L1.12.BUNGA_SEWA` dihitung dari `AWAL(LIAB_SEWA)`, dan pembayaran pertama jatuh di bulan mulai.
- **Alasan:** bunga bulan mulai = 0 dan pembayaran pertama langsung mengurangi liabilitas. Jadwal ini hanya habis tepat nol di akhir masa bila NILAI_KINI adalah anuitas **di muka**. Bila mesin memakai anuitas biasa (akhir periode), liabilitas tersisa di akhir masa dan bunga terlalu rendah.
- **KEBIJAKAN K-64:** anuitas di muka.
- **Catatan tambahan:**
  - ROU_AWAL dihitung ulang tiap bulan dari BAYAR_SEWA bulan itu, sehingga eskalasi sewa di tengah masa mengubah penyusutan tanpa pengukuran ulang;
  - sewa tidak masuk dasar PPN masukan (sewa bangunan umumnya kena PPN).

### T-07: GARIS_LURUS untuk penyusutan
- Tafsiran KEBIJAKAN K-62: (harga − sisa) ÷ umur per bulan, mulai bulan TGL_MULAI **termasuk** bulan itu (bulan siap pakai, atau bulan dari tanggal register untuk aset lama), sebanyak UMUR bulan, lalu berhenti.
- Di bulan pelepasan, HARGA sudah nol sehingga penyusutan bulan itu nol (sesuai K-63).
- Mesin perlu menetapkan apakah bulan perolehan dihitung penuh (KEBIJAKAN: ya) dan format TGL (KEBIJAKAN: `YYYY-MM`).

### T-08: AWAL dari baris SUBTOTAL di bulan pertama
- **Baris:** `L1.15.AK_OPERASI` memakai `AWAL(L1.15.MK_ASET)` dan `AWAL(L1.15.MK_LIAB)`.
- **Aturan:** di Januari, nilai ini harus disusun dari saldo_awal komponennya. Termasuk komponen yang tidak pernah dirujuk lewat AWAL: PIUTANG, UTANG_BAHAN, UTANG_LAIN, AKRUAL, UTANG_GAJI, UTANG_BPJS, UM_PELANGGAN, UM_PEMASOK, dan baris engine (persediaan dan lainnya).
- **Risiko:** bila mesin membaca saldo_awal baris subtotal itu sendiri (kosong = 0), arus kas operasi Januari salah sebesar modal kerja pembuka neto, dan kas akhir ikut salah. Hal yang sama berlaku untuk `AWAL(JUMLAH_c(L1.14.CKPN_SALDO[c]))`.

### T-09: BERIKUT di bulan terakhir
- **Baris:** `L2.E2.STOK_TARGET`, `L2.E2.STOK_JADI_TARGET`, `L2.E2.PITA_TARGET_UNIT`.
- KEBIJAKAN K-03 memakai nilai bulan itu sendiri. Mesin harus memakai tafsiran yang sama. Bila mesin memakai nol atau kosong, produksi dan pembelian Maret turun, dan selisihnya menjalar ke HPP, persediaan, dan kas Maret.

### T-10: penyebut hari pada target stok
- Target stok = arus bulan **berikut** × hari ÷ hari kalender bulan **berjalan**. Praktik perencanaan umumnya memakai hari bulan berikut.
- KEBIJAKAN mengikuti rumus (K-23, K-26), jadi ini bukan selisih. Dicatat sebagai pilihan desain.

### T-11: INDEKS_KUMULATIF dan tarif bulanan
- KEBIJAKAN K-07 menafsirkan:
  - indeks bulan t termasuk tarif bulan t, dengan basis 1 sebelum bulan pertama;
  - INFLASI adalah tarif bulanan (label "Inflasi bulanan"; catatan "proyeksi resmi atau konsensus" bisa dibaca tahunan).
- `L2.E2.HARGA_ENERGI`, `L1.9.TARIF_JAM_HARIAN`, dan `L2.E2.TARIF_BORONG` adalah input harga per bulan yang tetap diindeks. Bila penyusun mengisi harga nominal per bulan, terjadi pengindeksan ganda. KEBIJAKAN menegaskan bahwa ketiganya diisi pada tingkat harga dasar.

### T-12: format bulan dan pembanding teks
- `L1.9.BULAN_THR` dan `BULAN_BONUS` (TEKS, satuan "bulan") dibandingkan dengan `BULAN_KE(PERIODE)`. KEBIJAKAN memakai nomor bulan 1–12.
- `L1.11.BULAN_SIAP`, `BULAN_LEPAS`, dan `L1.12.MULAI_SEWA` dibandingkan dengan `PERIODE`. KEBIJAKAN memakai format `YYYY-MM`.
- `L1.11.TGL` bersatuan "tanggal" dan dipakai sebagai awal GARIS_LURUS. KEBIJAKAN memakai `YYYY-MM`.

### T-13: kecocokan nama anggota pada selektor
- Selektor literal: `m=minyak goreng`, `m=kemasan primer`, `s=oven`, `s=kemas`, `j=gas`, `j=listrik`, `k=LANGSUNG`, dan seterusnya. Catatan DIMENSI L3 menulis "Minyak goreng" dan "Gas" (huruf besar).
- ISIAN meminta nama persis huruf kecil seperti di selektor. Mesin sebaiknya mencocokkan tanpa membedakan huruf besar, atau melapor bila selektor tidak menemukan anggota. Saat ini kegagalan diam-diam berarti RESEP minyak, kemasan, dan energi oven menjadi kosong.

### T-14: sumber atribut selektor
- Selektor atribut membaca baris ASUMSI: `L1.11.TUJUAN`, `L1.12.TUJUAN_SEWA`, `L1.12.JENIS`, `L2.E2.BASIS_UPAH`, dan `L3.PRD03.KELOMPOK_BAHAN`.
- KONTRAK juga punya kolom `atribut` di anggota.csv. Prioritas keduanya tidak ditetapkan. ISIAN meminta keduanya diisi identik, dengan kunci atribut = id baris.

### T-15: saldo awal baris KUANTITAS
- `L2.E2.STOK_UNIT`, `L2.E2.STOK_JADI_UNIT`, dan `L2.E2.PITA_STOK_UNIT` dirujuk lewat AWAL, padahal arus_saldo-nya KUANTITAS, bukan SALDO.
- KONTRAK §3 menyebut hanya baris SALDO yang perlu saldo awal. Mesin harus tetap menerima saldo_awal untuk baris ini; ISIAN mendaftarnya.

### T-16: lebih dari satu revolver
- `L1.12.REVOLVER[f]` menghitung kekurangan kas total untuk setiap fasilitas REVOLVER. Dengan dua revolver, kekurangan ditarik dua kali.
- ISIAN membatasi satu revolver. Usulan: urutan prioritas fasilitas atau satu revolver per paket (CEK).

### T-17: pembagi nol tanpa penjaga
- Pembagian tanpa penjaga terjadi di:
  - `L2.E2.UPAH_PRODUK` dan `UPAH_VAR_PRODUK` (jumlah jam orang nol);
  - `L2.E2.ALOKASI` dan `OVH_VAR_PRODUK` (jumlah basis nol, mis. POOL_PEML_BANG diisi tetapi LUAS_PRODUK kosong);
  - `L2.E2.FAKTOR_SERAP` (KAP_NORMAL kosong);
  - `L2.E2.HPP_UNIT`, `L2.E2.HARGA_RATA`, dan `L2.E2.UTILISASI`.
- Bila mesin mengganti hasil bagi nol dengan nol, biaya pool atau upah hilang dari laba rugi padahal kasnya keluar. CEK_NERACA menangkapnya, tetapi lewat gejala, bukan sebab.
- ISIAN mewajibkan input penyebutnya.

### T-18: PORSI_BERSAMA kosong
- Bila `L2.E2.PORSI_BERSAMA` kosong (= 0) di paket satu engine, seluruh SDM pabrik, SDM langsung, dan penyusutan pabrik keluar dari biaya produk dan laba rugi, padahal kas tetap dibayar. Sudah ditangkap `L1.9.CEK_SDM_BERSAMA`.
- Usulan: bawaan 1 untuk paket satu engine. ISIAN mewajibkan 1.

---

## 4. Pilihan konvensi yang diikuti KEBIJAKAN (bukan selisih, tetapi layak ditinjau)

- **Imbalan kerja:** seluruh beban imbalan kerja pascakerja masuk beban umum (`L1.10.TOTAL`). Tidak dialokasi ke pabrik atau penjualan. PSAK 219 mengizinkan beban ini masuk biaya persediaan menurut fungsi.
- **Beban kerugian piutang:** `L1.14.CKPN_BEBAN` disajikan di beban penjualan (`L1.8.TOTAL`). PSAK 201 meminta kerugian penurunan nilai sebagai pos tersendiri di laba rugi.
- **EBITDA:** `L1.15.PENY_TOTAL` menambahkan seluruh penyusutan pabrik yang terjadi, termasuk bagian yang masih melekat di persediaan. Konsisten dengan arus kas tidak langsung, tetapi berbeda dari D&A yang dibebankan.
- **Komisi:** `L1.8.KOMISI` dibayar tunai, tanpa PPN masukan dan tanpa utang (tidak ada di `L1.13.DASAR_BELI_LAIN`).
- **PPN masukan:**
  - `L1.13.PPN_MASUKAN` mengkreditkan PPN atas bagian akrual (sebelum faktur). Praktik: baru dapat dikreditkan saat faktur diterima.
  - Satu `PORSI_PPN_MASUKAN` dipakai untuk bahan, opex, dan capex sekaligus. Bahan pokok tertentu (gula, telur) tidak kena PPN, sedangkan asuransi dan jasa bank bukan JKP.
- **PPN produk KW:** penjualan KW dikenai PPN penuh tanpa `PORSI_KENA_PPN` dan tanpa piutang.
- **Arus kas PPN atas capex:** PPN atas capex mengalir lewat saldo PPN ke arus kas operasi, sementara capex neto masuk investasi.
- **Faktor serap:** dihitung dari utilisasi stasiun tertinggi (titik sempit), bukan dari volume produksi aktual terhadap volume normal.
- **Gaji bulanan pekerja langsung:** diserap penuh ke produk tanpa beban kapasitas menganggur.
- **Reject berurutan:** reject antarstasiun dikalikan berurutan (dari unit masuk tiap stasiun). Rumus UE di spec menjumlahkan (1 ÷ (1 − reject oven − reject kemas)). KEBIJAKAN mengikuti registry (K-21).
- **Rework dan KW tumpang tindih:** `L2.E2.PDPT_GRADE2` memakai seluruh reject × porsi KW, sementara rework kemas juga memakai ulang reject. Tidak ada batas porsi KW + rework ≤ 1. Usulan: tambahkan CEK.
- **PPh badan:** `L1.13.RUGI_FISKAL_AWAL` (MEMO) dikurangkan dari YTD setiap bulan. Input ini harus diisi sama di semua bulan (`*`). Bila hanya diisi Januari, PPh Februari dan seterusnya melonjak.
- **Akrual dan utang lain-lain:** `L1.12.AKRUAL` dan `L1.14.UTANG_LAIN` memakai dasar yang hampir sama dengan dua jenis hari berurutan. Dasar akrual tidak memuat pengiriman, promosi, listing, dan biaya retur.

## 5. Catatan basi
- `L1.13.UTANG_PPH`: catatan "pajak tangguhan belum dimodelkan" sudah tidak berlaku sejak PAJAK_TANGGUHAN_SALDO ditambahkan.
- `L1.9.UPAH_HARIAN` dan `L1.9.BIAYA_SDM`: catatan jalur tunggal benar, tetapi tidak menyebut bahwa pembagian ke produk memakai jam orang semua stasiun (lihat T-02).
