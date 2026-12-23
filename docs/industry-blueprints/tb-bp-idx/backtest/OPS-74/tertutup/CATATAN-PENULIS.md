# CATATAN PENULIS KEBIJAKAN OPS-74 (E10 + E8) — ditulis paling akhir

Berkas tertutup: boleh memuat potongan rumus. Penyusun kunci tidak membaca berkas ini.

**Bagian-bagian di bawah ditulis SEBELUM revisi registry 10. Yang berlaku sekarang ada di bagian "Revisi 10" di akhir berkas.**

## Cara kerja dan bukti
- KEBIJAKAN.md dibangun oleh `bangun_kebijakan.py` dari `KEBIJAKAN-kerangka-asli.md` (salinan kerangka penyiap) + `bagian_BE.md` + `bagian_OP.md`. Setiap penggantian kena tepat sekali; tidak ada sisa `[SESUAIKAN]`. 1.189 baris, 118 nomor K, 34 nomor lapis umum bertanda †.
- `periksa_penulis.py`: semua id di baris Input ada di DAFTAR-INPUT, semua id Saldo awal ada di POS-SALDO, 288 input engine + L3 semuanya disebut di baris Input, tidak ada nama fungsi rumus di dokumen, tidak ada rujukan K tanpa definisi, POS-RINCI 40 baris cocok registry, MUTASI 25 baris terbaca parser.
- `hitung_engine.py`: hitung tangan E10 dan E8 dari `masukan/` **menurut kalimat kebijakan** (angka lapis umum yang menjadi masukan engine diambil dari keluaran mesin lama `/tmp/o74`). 191 dari 191 baris-sel (semua pos rinci + beberapa antara) cocok dengan keluaran mesin lama. Lapis umum tidak dihitung ulang di sini; kalimatnya disalin dari pola OPS-73/OPS-78 (L1 identik) dan disesuaikan untuk E8 dari pola OPS-54.
- `bukti_mutasi.py`: tiap mutasi `lama` muncul tepat sekali di rumus, dan selisih langsung di sel yang dimutasi tidak nol di paling sedikit satu bulan.
- Mesin tidak dijalankan. Registry dibangun ulang agen lain (20 Des 01:08, paket kerja sisa7: penjaga pembagi). Satu-satunya perubahan yang menyentuh kalimat saya: `L2.E8.TERSERAP_PCT` kini dijaga bila jumlah jam kapasitas nol; kalimat K-21 dan bagian P sudah disesuaikan, dan mutasinya dipindah ke pembagi (bukan ke syarat penjaga). `/tmp/o74` dihasilkan sebelum pembangunan ulang; pada masukan ini nilainya tidak berubah (penjaga tidak aktif).

## Keraguan dan kemungkinan celah registry (kebijakan menggambarkan rumus apa adanya)
1. **Pemeliharaan atas lisensi baru jatuh di kanal lisensi** (sama dengan celah 1 CATATAN-PAKET). `PDPT_PEMELIHARAAN[o,c] = AWAL(LIS_TERPASANG[o,c]) * HARGA_LISENSI_BP[o,c] * ...`: basis terpasang tidak pindah ke kanal pemeliharaan. Akibatnya pemeliharaan 30/45 jt di Feb/Mar memakai DSO kanal lisensi (45 hari) dan harga lisensi kanal lisensi. Kebijakan K-215 menulisnya terang-terangan dengan contoh angka.
2. **Utang gaji tenaga jasa E8 ganda dan tanpa porsi** (celah 2 CATATAN-PAKET). `L2.E8.UTANG_GAJI = (L1.9.GAJI_BULANAN[k=LANGSUNG] + L2.E8.IF_UPAH_VARIABEL) * HARI_UTANG_GAJI / HARI_KAL` di samping `L1.9.UTANG_GAJI[LANGSUNG]`, dan memuat gaji tenaga teknologi E10. K-34 menulisnya apa adanya.
3. **Biaya pasokan E10 = penjualan internal E8 hanya karena data** (celah 3). Tidak ada rumus atau cek yang menautkan `VOL_DISTRIBUSI × BIAYA_PASOKAN_UNIT` dengan `L2.E8.IF_PDPT_INTERNAL`. Kebijakan K-242 menyatakan "sama lewat isian, bukan lewat rumus" dan menjelaskan akibat bila berbeda.
4. **Orang LANGSUNG vs biaya LANGSUNG.** Jam tersedia E8 memakai `HC[LANGSUNG] × PORSI_PERAN` (jumlah porsi 0,45), sedangkan biaya memakai `PORSI_BERSAMA`. Upah harian E8 masuk `BIAYA_SDM[LANGSUNG]` sehingga 55%-nya dipikul E10 (masuk biaya per jam teknologi, lalu kapitalisasi dan riset). Kebijakan K-10, K-241 menulisnya; secara ekonomi janggal.
5. **Pilihan registry E10 yang mudah keliru dibaca penyusun kunci:** kompensasi tarif seluruhnya pascabayar walaupun paket UKM 50% prabayar (`PDPT_PASCA` menambah `PDPT_KOMPENSASI` utuh); pungutan regulator dihitung dari pendapatan kotor termasuk perangkat dan aktivasi; beban garansi dari pendapatan perangkat hasil alokasi (bukan harga ditagih); pembagi harga alokasi dihitung untuk pasangan paket × perangkat yang tidak dipakai (paket lisensi: `SSP_PERANGKAT + kosong`), aman hanya karena SSP perangkat diisi.
6. Lain-lain: baris L3 `PDPT_NETO_TOTAL`, `HPP_TOTAL`, `LABA_KOTOR_PEL` sebelum eliminasi (celah 4, memo); `SUSUT_JARINGAN` tidak bermakna (satuan berbeda); TB disusun menurut sifat sehingga biaya SDM yang dikapitalisasi (E10 dan E8) tidak punya akun lawan di AKUN-TB — penyusun kunci OPS-73 menemui hal yang sama (neraca saldo baris `AKUN:` berselisih sebesar kapitalisasi kumulatif); akun `K8_HPP` dan `K14_HPP_KARTU` tidak punya arus model.

## Mutasi yang hanya tertangkap kunci rinci (atau akun TB)
- `porsi kapasitas terserap memakai jam tersedia tanpa lembur` (L2.E8.TERSERAP_PCT): upah langsung per lini + beban tenaga menganggur selalu = biaya SDM LANGSUNG × porsi E8, jadi beban pokok laporan tidak berubah. Tertangkap di `L2.E8.TERSERAP_PCT`, `UPAH_PRODUK`, `BENCH`, `HPP[p]` dan akun `K8_BENCH`.
- Semua mutasi lain mengubah pos laporan (pendapatan, beban pokok, PPN, modal kerja, atau arus kas) pada paling sedikit satu bulan; lihat keluaran `bukti_mutasi.py`.

## Cabang tak teruji oleh masukan ini
- Skenario L1.17 (semua kosong): faktor skenario di volume, harga, bahan, energi, upah kedua engine.
- E10: porsi prabayar 1 (prabayar penuh) dan 0 pada paket berpendapatan berulang; batas nol kas prabayar diterima (tidak terpotong); porsi penjualan internal E10; pungutan di kanal lisensi dan pemeliharaan (kosong); jenjang dengan pemakaian di bawah batas bawah; harga rata-rata perangkat dengan penyebut nol; pembelian perangkat gerbang (nol tiga bulan: stok awal mencukupi, sehingga harga rata-rata = harga saldo awal) — pembelian hanya diuji untuk perangkat akses; harga rupiah + USD bersamaan; utilisasi segmen dengan kapasitas kosong; pool tanpa basis; varians aktual; pembanding aktual; fase dengan porsi kapitalisasi pecahan; rilis di bulan selain Maret.
- E8: pengakuan dari uang muka yang dibatasi pendapatan (saldo + uang muka tidak pernah melebihi pendapatan neto; cabang MIN tidak mengikat); dasar tagihan negatif; jumlah dibeli bahan bernilai nol; harga bahan rupiah; masa amortisasi kosong; jam alat nol di satu lini (kedua lini punya jam alat); utilisasi > 1; porsi peran berjumlah 1; skenario volume pada unit tanpa tagihan.
- Lapis umum: komisi, pengiriman, listing, uang muka pelanggan/pemasok lapis umum kosong; PPh final, derivatif, valas pinjaman kosong.
- Tidak ada blok shift dan tidak ada upah borongan di kedua engine (K-11a, K-52).

## Revisi 10
**K-nn yang berubah:** K-02, K-15, K-19, K-28, K-34 (dihapus), K-56, K-80, K-96, K-103, K-241, K-243; kalimat penjelas di K-16, K-240, K-242; bagian O.1, O.2, dan P (b). Potongan `bagian_BE.md`, `bagian_OP.md`, dan `bangun_kebijakan.py` diubah lalu dirakit ulang; sebelum diubah, rakitannya sama persis dengan KEBIJAKAN.md lama.

**Pemeriksaan** (lawan `/tmp/s7/f/OPS-74` sesudah revisi; mesin tidak saya jalankan):
- `hitung_engine.py`: 210 dari 210 baris (masing-masing 3 bulan) cocok.
- `periksa_rev10.py`: POS-LAPORAN 123 dari 123 sel; 21 pos berubah dan ke-63 selnya dihitung dari kebijakan, sisanya sama persis sebelum dan sesudah revisi. TB 426 dari 426 sel (8 akun, 24 sel, dihitung). POS-RINCI 40 pos, 864 dari 864 sel (288 di antaranya kanal engine lain, nol). Neraca seimbang.
- Jumlah akun laba rugi TB + laba kumulatif - `IDLE` - `K8_BENCH` - `K14_BEBAN_RD` = 0 di ketiga bulan.
- Batas bukti: angka yang tidak disentuh revisi (beban pokok, beban, utang usaha, penyusutan, dan seterusnya) diambil dari keluaran mesin sebelum revisi (`/tmp/dasar10/OPS-74`), dan masukan lapis umum untuk engine dari keluaran sesudah revisi. Lapis umum tidak dihitung ulang dari nol. Skrip disesuaikan oleh pihak yang membaca rumus.

**Pos rinci:** `L2.E8.UTANG_GAJI` diganti `L2.E8.IF_DASAR_PPN` (per kanal).

**Mutasi:** 32 baris (dari 25). `bukti_mutasi.py`: 32 mengubah nilai sel yang dimutasi; dampaknya ke pos kunci diuji mandor dengan mesin.
- Dihapus: "utang gaji tenaga jasa dikali porsi biaya bersama E8".
- Potongan diganti: "kapitalisasi pengembangan tidak mengurangi pool upah tidak langsung" (` - L2.E8.KAPITAL_SDM_TL`).
- Nama diganti: mutasi `L2.E8.IF_DASAR_PIUTANG`, karena kini hanya mengubah piutang.
- Baru (8): dasar PPN tanpa uang muka dan dasar PPN tanpa eliminasi internal (`IF_DASAR_PPN`), penagihan ulang memuat unit tanpa tagihan (`PDPT_TAGIH_DINAS`), liabilitas engine memuat lagi utang gaji langsung (`IF_LIAB_OPS_LAIN`), bahan dinilai harga beli (`BIAYA_BAHAN`, akun `K8_HPP`; hanya Maret, kecil), gaji staf dikapitalisasi seluruhnya (`KAPITAL_STAF`), kapitalisasi E10 tidak mengurangi biaya SDM operasi (`KAPITAL_PENGURANG`), amortisasi hanya atas kapitalisasi bulan itu (`AMORT_PENGEMBANGAN`; hanya Maret).

**Cabang tak teruji tambahan:**
- Amortisasi saldo pembuka pengembangan (`PENGEMBANGAN_AWAL_LEPAS`): saldo pembuka nol dan sisa masa kosong, jadi tidak ada mutasi atas baris itu yang mengubah angka.
- Liabilitas kontrak E8 selalu nol di akhir bulan, karena uang muka habis diakui pada bulan yang sama. Mutasi yang membuang `PDPT_MUKA` dari liabilitas tidak akan tertangkap.
- Unit dikerjakan nol di penagihan ulang.

**Keraguan lama yang selesai:** butir 2 (utang gaji ganda) dan bagian butir 6 tentang kapitalisasi tanpa akun lawan serta `K8_HPP` tanpa arus. Butir 1, 3, 4, 5 tidak tersentuh revisi ini.

**Keraguan sesudah revisi:**
1. Porsi internal 20% juga memotong uang muka di dasar PPN (`(TAGIHAN + UM_KONTRAK_TERIMA) * (1 - PORSI_INTERNAL)`), sedangkan `PDPT_MUKA` dan kas menerima uang muka penuh. Bila uang muka seluruhnya dari pelanggan luar, dasar PPN kurang 120 juta di Januari dan 90 juta di Maret (PPN kurang 13,2 dan 9,9 juta). Bila sebagian dari engine langganan, kas dan liabilitas kontraknya yang seharusnya dieliminasi.
2. `ASET_BELUM_TAGIH` dan `PDPT_MUKA` E8 disajikan penuh di neraca, sebelum porsi internal, padahal pendapatan dan piutangnya sudah dieliminasi. Selisihnya jatuh ke kas operasi.
3. `L2.E8.SISA_MASA_PENGEMBANGAN` tidak punya pasangan `L3.OPS74.*_E8`, berbeda dari isian E8 lain di paket ini; pengisi harus mengisinya langsung di baris L2.
4. `IDLE`, `K8_BENCH`, dan `K14_BEBAN_RD` masih tercatat ganda di TB menurut sifat (tidak punya akun lawan seperti `KAPITALISASI_BIAYA`), jadi jumlah akun laba rugi TB belum sama dengan laba laporan.
