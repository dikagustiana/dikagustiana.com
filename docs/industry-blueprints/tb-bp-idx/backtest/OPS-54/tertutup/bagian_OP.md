## O. Engine dan lapis khusus OPS-54 yang tidak memengaruhi laporan
Analisis per hari-inspektur adalah memo atau subtotal ulang: nilai penugasan ditolak, utilisasi tertagih inspektur, perjalanan tidak tertagih, biaya alat dan bahan per hari-inspektur, biaya orang per hari-inspektur tertagih, margin per hari-inspektur, rasio biaya inspektur terhadap pendapatan, serta jumlah ulang pendapatan, beban inspektur, beban dinas, beban alat dan bahan, piutang, dan uang muka dinas. Begitu juga di engine: jam alat tersedia, utilisasi alat, dan cek kapasitas alat; jam menganggur per peran, utilisasi tertagih dan utilisasi total per peran, nama peran penentu, cek kapasitas jam orang, kebutuhan orang per peran, cek pembagian orang per peran; tarif bersih, biaya, upah, dan margin per hari-inspektur ditagih, markup atas biaya tenaga, rasio biaya karyawan; bagian variabel beban pokok; cek mutasi persediaan bahan dan cek alokasi. Pos-pos ini tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.
Pembanding aktual (jam tertagih menurut rekap tagihan, jam dibayar menurut absensi, jam tersedia menurut rekap HR, pendapatan, pemakaian bahan, biaya layanan, dan biaya SDM langsung menurut buku besar, upah per lini menurut kartu biaya, penugasan selesai, laporan terbit dan tertunda, uang muka dinas diberikan dan dipertanggungjawabkan) kosong pada bulan BP, dan cek yang merujuknya tidak dinilai.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L2.E8.JAM_TERTAGIH_AKTUAL, L2.E8.JAM_DIBAYAR_AKTUAL, L2.E8.PDPT_GL, L2.E8.PAKAI_GL, L2.E8.BIAYA_SDM_GL, L2.E8.UPAH_KARTU, L3.OPS54.JAM_TERSEDIA_AKTUAL, L3.OPS54.SELESAI_AKTUAL, L3.OPS54.TERBIT_AKTUAL, L3.OPS54.TERTUNDA_AKTUAL, L3.OPS54.UM_DIBERIKAN_AKTUAL, L3.OPS54.UM_PERTANGGUNGJAWAB_AKTUAL, dan pembanding biaya layanan di K-36.

**Definisi pos rincian yang terkait revisi 10** (`POS-RINCI.csv`; per bulan, bukan kumulatif):
- L2.E8.IF_DASAR_PPN: dasar PPN keluaran per jenis penugasan (K-19 butir 6) = dasar tagihan + uang muka kontrak diterima bulan itu; **sebelum** dikali porsi kena PPN dan **bukan** PPN-nya; **tidak** termasuk penagihan ulang biaya perjalanan dan saldo pembuka uang muka kontrak.
- L2.E8.TAGIHAN: dasar tagihan per jenis penugasan (K-19 butir 5), tanpa PPN; **tidak** termasuk uang muka kontrak diterima dan penagihan ulang biaya perjalanan.
- L2.E8.PDPT_TAGIH_DINAS: pendapatan penagihan ulang biaya perjalanan per lini (K-15), hanya atas hari-inspektur yang ditagih, tanpa PPN; **tidak** termasuk perjalanan pekerjaan tanpa tagihan.
- L2.E8.KAPITAL_PENGEMBANGAN: biaya SDM TIDAK_LANGSUNG dan STAF_PABRIK yang dikapitalisasi **bulan itu** (K-28); bukan saldo.
- L2.E8.POOL_SDM_TL: nilai pool 1 (K-29) **sesudah** dikurangi bagian yang dikapitalisasi.
- L2.E8.AMORT_PENGEMBANGAN: amortisasi bulan itu (K-28), kapitalisasi baru + saldo pembuka; bagian saldo pembuka nol karena sisa masanya kosong.

**Isi akun TB yang terkait revisi 10** (`AKUN-TB.csv`). Debit positif, kredit negatif. Akun laba rugi = jumlah arus Januari sampai bulan itu; akun neraca = saldo akhir bulan. TB dicatat menurut sifat: biaya SDM dan penyusutan dicatat di akun SDM dan penyusutan, bukan di akun beban pokok; beban kapasitas menganggur dan beban tenaga menganggur dicatat lagi di akunnya sendiri walau isinya sudah ada di akun sifat.

| Akun | Isi |
|---|---|
| K8_HPP | nilai bahan habis pakai yang **dipakai** saja: biaya bahan semua lini jasa (K-25); **tidak** memuat upah, perjalanan dinas, subkontraktor, overhead, dan unsur beban pokok lain; debit |
| KAPITALISASI_BIAYA | pengurang beban: biaya SDM TIDAK_LANGSUNG dan STAF_PABRIK yang dikapitalisasi (K-28); **kredit** |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | beban kelima kelompok (K-51, K-53 sampai K-55), **tanpa** dikurangi kapitalisasi (pengurangnya di KAPITALISASI_BIAYA); GAJI_POKOK memuat tunjangan dan lembur |
| K8_PDPT_ULANG | pendapatan penagihan ulang biaya perjalanan (K-15); kredit |
| K8_LIAB_MUKA | saldo liabilitas kontrak semua jenis penugasan (K-19 butir 4), tanpa PPN; kredit |
| UTANG_GAJI | utang gaji kelima kelompok, termasuk LANGSUNG (K-56); kredit. Tidak ada lagi akun utang gaji engine |
| UTANG_PPN dan PPN_MASUK | PPN_MASUK = jumlah PPN masukan sejak Januari (K-81), debit; UTANG_PPN = − (saldo PPN bertanda K-82 + saldo akun PPN_MASUK), jadi memuat PPN atas uang muka kontrak |
| K18_ASET_PENGEMBANGAN, K18_BEBAN_AMORT_PENGEMBANGAN | saldo aset pengembangan; amortisasinya (K-28); dua-duanya debit |
| SALDO_LABA | saldo laba akhir bulan (K-72), sudah memuat laba tahun berjalan dan dividen; kredit |

Dengan isi itu, jumlah semua akun laba rugi TB = −(laba bersih kumulatif) + saldo akun IDLE + saldo akun K8_BENCH. Laba rugi laporan dihitung dari K-100, bukan dari jumlah akun. Akun TB lain tidak berubah isinya.

---

## P. Anggota dimensi dan syarat skenario

**Anggota dimensi engine** (ditulis di `anggota.csv` dengan lingkup `E8`; daftar ini mengisi L2.E8.JASA, L2.E8.KANAL, L2.E8.PERAN, L2.E8.SUMBER_DAYA, L2.E8.BAHAN, L2.E8.POOL dan menggantikan daftar di L3.OPS54.JASA, L3.OPS54.KANAL, L3.OPS54.PERAN, L3.OPS54.ALAT_UJI, L3.OPS54.BAHAN):
- lini jasa `p`: `survei kargo`, `inspeksi teknis dan riksa uji keselamatan kerja`, `pengujian tanpa rusak`, `sertifikasi sistem`;
- jenis penugasan `c`: `kontrak kerangka`, `penugasan sekali jalan`;
- peran `r`: `inspektur lapangan`, `penyusun laporan dan reviewer`;
- peralatan uji `s`: `alat ultrasonik`, `kalibrator`, `alat ukur lapangan`;
- bahan `m`: `bahan habis pakai pengujian`;
- pool `g`, **wajib sepuluh dan berurutan** seperti tabel K-29: `upah tidak langsung`, `gaji staf penyelia`, `penyusutan peralatan layanan`, `pemeliharaan dan kalibrasi peralatan`, `kendaraan operasional`, `akreditasi dan lisensi layanan`, `utilitas operasi`, `asuransi operasi dan tanggung gugat`, `pelatihan dan sertifikasi personel`, `pemeliharaan fasilitas operasi`. Porsi variabel pool (K-30) diisi menurut nama ini.

Engine ini tidak punya atribut teks pada anggotanya; kolom atribut anggota engine dikosongkan. Sifat dan basis alokasi pool sudah tetap seperti tabel K-29 dan tidak diisi.

**Nama yang wajib persis** (dirujuk rumus engine dan lapis khusus):
- pool `g`: `penyusutan peralatan layanan` (lingkup `E8`; dirujuk pos memo);
- kelompok SDM `k` (lingkup `L1`): `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM`;
- tujuan `u` (lingkup `L1`): `PABRIK`, `JUAL`, `UMUM`.

Nama lini jasa, jenis penugasan, peran, peralatan, dan bahan tidak dirujuk rumus, tetapi pakai nama di atas supaya seragam. Dimensi lapis umum lain mengikuti pola `PRD-03/masukan/anggota.csv` (atribut tujuan aset, tujuan sewa, dan jenis fasilitas pinjaman tetap wajib). Jenis penugasan `c` dipakai bersama lapis umum (piutang, porsi kena PPN, uang muka pelanggan, komisi, pengiriman, listing).

**Pembagi yang wajib tidak nol** (bila nol, mesin memberi galat, bukan nol):
- hari-inspektur per penugasan di setiap lini jasa (K-20);
- jumlah jam penyusunan + jam review semua peran di setiap lini jasa (K-20), juga bila jam revisinya nol;
- jam tersedia reguler setiap peran (K-10, K-21): orang bulanan + pekerja harian, jam kerja per hari, dan (hari kerja − hari tidak hadir) semuanya lebih dari nol di setiap peran;
- jumlah jam kapasitas semua peran (K-21);
- utilisasi kapasitas normal (K-31);
- jumlah jam orang, jumlah jam alat, jumlah unit dikerjakan, dan jumlah luas area semua lini jasa (K-32, K-33);
- stok awal + jumlah dibeli tiap bahan (K-25);
- masa amortisasi aset pengembangan: diisi lebih dari nol atau dikosongkan, tidak diisi nol (K-28);
- dua pembagi dijaga, jadi tidak wajib diisi: unit dikerjakan per lini di K-15 (nol membuat penagihan ulang nol) dan sisa masa amortisasi saldo pembuka aset pengembangan di K-28 (kosong atau nol membuat amortisasi saldo pembuka nol);
- supaya pos memo tidak galat: setiap lini jasa punya unit ditagih lebih dari nol di setiap bulan, setiap peralatan punya jam alat tersedia lebih dari nol, dan jumlah orang kelompok LANGSUNG lebih dari nol.

**Syarat skenario** (supaya kunci menguji semua kebijakan di atas):
1. Tiga bulan, Januari sampai Maret 2027, semua berstatus BP. Empat lini jasa, dua jenis penugasan, dua peran, tiga peralatan uji, satu bahan, sepuluh pool. Hari libur (L1.1.HARI_LIBUR) tidak nol di setiap bulan.
2. Tenaga: porsi peran berjumlah 1 dan berbeda antarperan. Pekerja harian tidak nol di paling sedikit satu peran. Hari tidak hadir tidak nol dan berbeda antarperan. Jam lembur terencana tidak nol pada peran yang menjadi peran penentu (supaya jam kapasitas berbeda dari jam tersedia reguler di peran itu).
3. Volume: penugasan diterima tidak nol di setiap lini jasa dan di kedua jenis penugasan. Hari-inspektur per penugasan **berbeda** antarlini dan bukan 1 di paling sedikit dua lini. Penugasan ditolak tidak nol di paling sedikit satu sel. Volume dikerjakan tanpa tagihan tidak nol di paling sedikit satu sel, pada lini yang memakai bahan dan perjalanan dinas dan yang perjalanannya sebagian ditagihkan ulang (K-15).
4. Tarif: jam tunggu tertagih dan tarif tunggu per jam tidak nol di paling sedikit satu sel. Diskon kontrak dan potongan keterlambatan laporan tidak nol **di sel yang sama** (supaya urutan K-14 teruji).
5. Aset kontrak: hari pekerjaan selesai belum ditagih tidak nol di kedua jenis penugasan, saldo awalnya tidak nol, dan pendapatan neto berubah antarbulan (supaya kenaikan aset kontrak tidak nol dan berbeda dari saldonya).
6. Uang muka kontrak, di **satu** jenis penugasan: saldo awal liabilitas kontrak tidak nol; uang muka diterima di paling sedikit satu bulan; di paling sedikit satu bulan jumlah (saldo bulan lalu + diterima) **lebih besar** dari pendapatan neto bulan itu (pengakuan dibatasi pendapatan dan saldo tersisa), dan di paling sedikit satu bulan lain jumlah itu **lebih kecil** dari pendapatan neto (saldo habis diakui). Jenis penugasan yang lain tanpa uang muka. Porsi kena PPN jenis penugasan yang menerima uang muka tidak nol (supaya PPN saat uang muka diterima teruji). Uang muka pelanggan lapis umum (K-93) kosong.
7. Jam: jam lapangan diisi hanya untuk peran inspektur lapangan; jam penyusunan dan jam review dua-duanya tidak nol di setiap lini jasa; jam revisi tidak nol di paling sedikit dua lini, salah satunya lini yang memakai peralatan uji dan bahan; porsi hari perjalanan, porsi jam tunggu tidak tertagih, dan porsi mutu masing-masing tidak nol di paling sedikit satu lini.
8. Engine ini tidak punya shift tambahan (K-11a); tidak ada syarat shift.
9. Tarif pool: tarif pemeliharaan dan kalibrasi peralatan dan tarif kendaraan operasional diisi di semua bulan; tarif utilitas operasi diisi di paling sedikit satu bulan dan dikosongkan di paling sedikit satu bulan. Porsi variabel diisi untuk pool SEMI (1, 4, 5, 7) dan kosong untuk pool TETAP.
10. Basis alokasi berbeda polanya: jam peralatan uji per hari-inspektur tidak nol di paling sedikit dua lini jasa dan **nol di paling sedikit satu lini** (lini itu tidak menerima pool berbasis jam alat); luas area tidak nol di paling sedikit dua lini dan porsinya berbeda dari porsi jam orang. Jumlah unit, jam operasi, dan waktu henti alat diisi untuk ketiga peralatan.
11. Utilisasi: di paling sedikit satu bulan utilisasi peran penentu ÷ utilisasi kapasitas normal di bawah 1 (beban kapasitas menganggur tidak nol), dan di paling sedikit satu bulan jumlah jam dibutuhkan di bawah jumlah jam kapasitas (beban tenaga menganggur tidak nol). Kedua peran punya utilisasi total yang berbeda.
12. Bahan: bahan per hari-inspektur tidak nol di paling sedikit dua lini jasa; selisih pemakaian dan hari stok tidak nol. Harga beli bulan itu **berbeda** dari biaya per satuan saldo awal (atau harga berubah antarbulan), supaya harga rata-rata berbeda dari harga beli. Jumlah dibeli positif di setiap bulan.
13. Perjalanan dinas: satuan dinas dan biaya per satuan tidak nol di paling sedikit dua lini; porsi ditagihkan di antara 0 dan 1 di paling sedikit satu lini dan nol di paling sedikit satu lini lain; hari uang muka dinas dan saldo awal uang muka dinas tidak nol. Biaya subkontraktor tidak nol di paling sedikit satu lini; biaya langsung lain tidak nol di paling sedikit satu lini pada satu bulan.
14. Aset pengembangan: porsi dikapitalisasi tidak nol (di antara 0 dan 1) di semua bulan, masa amortisasi diisi, sisa masa amortisasi saldo pembuka dikosongkan, dan saldo awal aset pengembangan tidak nol (supaya teruji bahwa saldo pembuka tidak diamortisasi bila sisa masanya kosong). Jumlah orang kelompok TIDAK_LANGSUNG dan STAF_PABRIK tidak nol.
15. Utang gaji: hari gaji belum dibayar lapis umum (K-56) tidak nol dan saldo awal utang gaji kelima kelompok tidak nol. Engine tidak punya utang gaji sendiri.
16. Inflasi dan kenaikan upah tidak nol di paling sedikit satu bulan (K-07), supaya pos yang diindeks berbeda dari yang tidak.
17. Pajak: porsi kena PPN di bawah 1 di paling sedikit satu jenis penugasan (supaya teruji bahwa penagihan ulang biaya perjalanan kena PPN penuh). Komisi lapis umum (K-41) diisi di paling sedikit satu jenis penugasan.
18. Porsi biaya bersama engine = 1. Blok K-17 kosong. Pengiriman lapis umum (K-40) boleh diisi atau kosong; beban penjualan khusus engine (K-18) diisi di paling sedikit satu jenis penugasan.
19. Semua input skenario (L1.17) kosong.
