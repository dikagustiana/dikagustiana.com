---

## O. Pos rincian, akun TB laba rugi, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan (arus bulan itu, bukan kumulatif, kecuali yang namanya kumulatif atau saldo) menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.PRD60.DENDA_ESTIMASI | Estimasi denda keterlambatan per kontrak bulan itu (K-11) = min(batas denda; hari terlambat × denda per hari) × harga nominal; angka **posisi** (tidak dikurangi denda bulan lalu); **bukan** bagian denda yang masuk pendapatan bulan itu dan bukan beban. |
| L2.E7.NILAI_KONTRAK_AWAL | Nilai kontrak awal per kontrak bulan itu (K-11) = harga nominal − estimasi denda bulan itu; nilai kontrak langsung, jadi mengikuti isian tiap bulan dan **tidak** terkunci; **tidak** termasuk VO, dan tidak memakai RAB, markup, atau potongan negosiasi. |
| L2.E7.RAP_TOTAL | Anggaran biaya kontrak per kontrak (K-10) = jumlah volume item × (bahan anggaran + jam orang anggaran + alat anggaran per satuan) + overhead anggaran; **tidak** memakai harga beli bahan dan tidak termasuk VO. |
| L2.E7.VOL_TERPASANG | Volume terpasang bulan itu per kontrak × item (K-13) = volume item × porsi penyelesaian bulan itu; **termasuk** bagian yang dikerjakan subkontraktor; bukan kumulatif. |
| L2.E7.EV_BULAN | Nilai terpasang bulan itu per kontrak (K-13) = jumlah volume terpasang × biaya langsung anggaran per satuan; **tidak** termasuk overhead anggaran dan bukan biaya sesungguhnya. |
| L2.E7.PROGRES_KUM | Progres fisik kumulatif per kontrak (K-13) = nilai terpasang kumulatif ÷ anggaran biaya langsung termasuk VO; **tidak** sama dengan persentase penyelesaian berbasis biaya. |
| L2.E7.BIAYA_KUM | Biaya kontrak kumulatif per kontrak (K-14) = saldo pembuka + biaya kontrak semua bulan sampai bulan itu; **tidak** termasuk beban garansi, beban kapasitas menganggur, dan beban bahan usang. |
| L2.E7.EAC | Estimasi biaya sampai selesai per kontrak (K-14) = biaya kumulatif + sisa biaya langsung × (1 + kelebihan biaya) + sisa overhead; **tidak** termasuk beban garansi, kerugian kontrak, bahan usang, dan beban kapasitas menganggur. |
| L2.E7.POC_KUM | Persentase penyelesaian kumulatif per kontrak (K-14) = min(1; biaya kumulatif ÷ EAC); nol bila EAC nol; **bukan** progres fisik. |
| L2.E7.PDPT_POC | Pendapatan bulan itu per kontrak (K-15) = nilai kontrak efektif bulan itu (neto denda) × persentase penyelesaian − pendapatan kumulatif bulan lalu; **termasuk** efek penurunan harga karena denda atas pekerjaan masa lalu; **bukan** termin. |
| L2.E7.TERMIN_BRUTO | Termin bruto per kontrak (K-19) = nilai kontrak efektif bulan itu (neto denda) × porsi ditagih; **sebelum** pelunasan uang muka dan retensi; tanpa PPN. |
| L2.E7.UM_DITERIMA | Uang muka diterima per kontrak (K-19), hanya di bulan tanda tangan = nilai kontrak awal bulan itu × porsi uang muka; **bukan** saldo uang muka. |
| L2.E7.POTONG_UM | Pelunasan uang muka dari termin per kontrak (K-19) = min(saldo uang muka bulan lalu + uang muka diterima; termin bruto × porsi uang muka); **tidak** sama dengan uang muka diterima. |
| L2.E7.RETENSI_CAIR | Retensi ditagih per kontrak (K-19), hanya di bulan serah terima akhir = saldo retensi bulan lalu + retensi ditahan bulan itu; **termasuk** retensi yang ditahan di bulan serah terima itu sendiri. |
| L2.E7.TAGIH_PIUTANG | Dasar piutang per kontrak (K-19) = termin bruto − pelunasan uang muka − retensi ditahan + retensi ditagih; **tanpa** PPN, bukan saldo piutang, dan **bukan** pendapatan. |
| L2.E7.ASET_KONTRAK | Aset kontrak per kontrak (K-19a) = posisi neto (lalu + pendapatan − termin bruto) bila positif; **tidak** termasuk piutang retensi dan saldo uang muka. |
| L2.E7.LIAB_KONTRAK | Liabilitas kontrak per kontrak (K-19a) = nilai mutlak posisi neto bila negatif; **tidak** termasuk saldo uang muka kontrak. |
| L2.E7.PROVISI_PEML | Saldo provisi garansi per kontrak (K-19b) = saldo lalu + pendapatan bulan itu × porsi garansi − biaya perbaikan; **tidak** termasuk provisi umum lapis umum dan provisi kerugian kontrak. |
| L2.E7.HARGA_BAHAN | Harga beli per satuan bahan bulan itu (K-21) = (harga lokal + harga dolar × kurs bulan itu) × (1 + skenario bahan); **tidak** memakai kurs pencatatan dan bukan harga rata-rata. |
| L2.E7.BELI_UNIT | Jumlah bahan diterima dalam satuan (K-21) = pemakaian + target stok (pemakaian bulan berikut × hari persediaan ÷ hari kalender bulan itu) − stok bulan lalu, minimal nol; **bukan** rupiah. |
| L2.E7.HARGA_RATA | Harga rata-rata tertimbang bahan bulan itu (K-22) = (saldo Rp lalu + nilai diterima) ÷ (stok lalu + jumlah diterima); **tidak** sama dengan harga beli bulan itu. |
| L2.E7.SALDO_MATERIAL | Saldo persediaan bahan akhir bulan per bahan, Rp (K-22); **sebelum** dikurangi cadangan bahan usang. |
| L2.E7.BEBAN_USANG | Beban penurunan nilai persediaan (K-23) = jumlah cadangan bahan usang akhir − jumlah cadangan bulan lalu; boleh negatif; **bukan** biaya kontrak. |
| L2.E7.BIAYA_BAHAN_R | Biaya bahan terpasang per kontrak (K-22) = pemakaian rencana × harga rata-rata, semua item dan bahan; **termasuk** bahan untuk bagian yang disubkontrakkan; **bukan** nilai bahan diterima. |
| L2.E7.UTILISASI | Utilisasi per sumber daya (K-25) = jam milik sendiri (jam dibutuhkan × (1 − porsi sewa)) ÷ jam tersedia; **tidak** memakai jam sewa. |
| L2.E7.FAKTOR_SERAP | Faktor serap (K-31) = min(1; utilisasi terbesar ÷ utilisasi normal fasilitas). |
| L2.E7.IDLE | Beban kapasitas menganggur (K-31) = bagian tetap pool yang tidak terserap (pool 1 dan 2 setelah kapitalisasi) + isi pool yang basisnya nol + biaya tenaga langsung di bulan tanpa jam orang (dua yang terakhir nol di masukan ini); **tidak** termasuk bagian mengikuti kegiatan dan bukan biaya kontrak. |
| L2.E7.BIAYA_SUBKON_SEWA | Biaya subkontrak dan sewa mesin per kontrak (K-24, K-25); **tidak** termasuk bahan dan tidak diindeks. |
| L2.E7.UPAH_VARIABEL | Upah harian engine (K-52) = jam orang item berbasis JAM semua kontrak × tarif jam harian × indeks upah; **tidak** termasuk gaji bulanan kelompok LANGSUNG dan item berbasis BULANAN; tidak ada biaya shift. |
| L2.E7.UPAH_PROYEK | Upah langsung per kontrak (K-33) = **seluruh** biaya SDM LANGSUNG (gaji, upah harian, THR, bonus, BPJS) × porsi jam orang kontrak; **tidak** ditelusuri dari upah harian kontrak itu sendiri dan tidak terkena faktor serap. |
| L2.E7.POOL_UTIL_LAP_GERAK | Bagian mengikuti kegiatan pool utilitas lini rakit (K-29a) = tarif per jam × jumlah jam sumber daya (termasuk jam sewa) × indeks inflasi; **tidak** termasuk bagian dasar. |
| L2.E7.POOL_UJI_MUTU_GERAK | Bagian mengikuti kegiatan pool inspeksi mutu (K-29a) = tarif × jumlah nilai terpasang bulan itu × indeks inflasi; **tidak** termasuk bagian dasar. |
| L2.E7.OVH_PROYEK | Overhead kontrak (K-32) = alokasi sepuluh pool (variabel + tetap terserap) + bagian mengikuti kegiatan; **tidak** termasuk upah langsung, overhead keterlambatan, mobilisasi, dan beban kapasitas menganggur. |
| L2.E7.BIAYA_KONTRAK | Biaya kontrak bulan itu per kontrak (K-34) = bahan + upah langsung + subkontrak dan sewa + overhead kontrak + overhead keterlambatan + mobilisasi dan demobilisasi; **tidak** termasuk beban garansi, kerugian kontrak, bahan usang, kapasitas menganggur, dan kapitalisasi pengembangan. |
| L2.E7.KAPITAL_PENGEMBANGAN | Biaya pengembangan dikapitalisasi bulan itu (K-29b) = bagian tenaga tidak langsung + bagian staf, masing-masing biaya SDM kelompoknya × porsi biaya bersama (1) × porsi kapitalisasi; arus bulan itu, sebelum amortisasi; **tidak** termasuk SDM LANGSUNG dan penyusutan. |
| L2.E7.AMORT_PENGEMBANGAN | Amortisasi aset pengembangan bulan itu (K-29b) = jumlah kapitalisasi horizon sampai bulan itu ÷ masa amortisasi, mulai bulan kapitalisasi; **tidak** termasuk saldo pembuka dan **bukan** beban pokok. |
| L2.E7.BEBAN_JUAL_LAIN | Beban tender dan jaminan per kelompok pelanggan (K-18); **tidak** termasuk komisi, listing, dan promosi. |
| L3.PRD60.KURS_BEDA_MEMO | Efek kurs memo (K-21a) = jumlah harga dolar × jumlah diterima × (kurs bulan itu − kurs pencatatan); **tidak** masuk laba rugi dan tidak termasuk revaluasi pinjaman atau kas. |
| L3.PRD60.FSLI_19 | Memo bagian denda dalam pendapatan bulan itu = jumlah atas kontrak dari (pendapatan bulan itu ÷ nilai kontrak efektif bulan itu × estimasi denda bulan itu), nol bila nilai kontrak efektif nol; **bukan** selisih pendapatan karena perubahan denda dan tidak mengurangi pendapatan lagi. |
| L3.PRD60.TARIF_JAM_MEMO | Tarif jam terisi kontrak = (jumlah upah langsung + jumlah overhead kontrak ketiga kontrak) ÷ jam orang total, nol bila jam orang nol; **tidak** termasuk bahan, subkontrak, sewa, overhead keterlambatan, dan mobilisasi. |

### O.2 Isi akun TB

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. TB dicatat **menurut sifat**: biaya SDM, penyusutan, dan pool tunai dicatat di akun sifatnya, sedangkan upah langsung per kontrak dan overhead kontrak tidak punya akun laba rugi sendiri karena biayanya sudah ada di akun sifat. Bagian SDM yang dikapitalisasi juga sudah ada di akun sifat, lalu dikurangi lewat KAPITALISASI_BIAYA. Jumlah akun laba rugi TB berbeda dari laba bersih kumulatif laporan (K-100) **hanya** sebesar saldo IDLE: bagian pool yang tidak terserap (dan tenaga langsung di bulan tanpa jam orang, bila ada) sudah tercatat di akun sifatnya, lalu dicatat sekali lagi di IDLE tanpa akun lawan.

| Akun | Isi (arus bulanan yang dijumlah) |
|---|---|
| PDPT_KONSTRUKSI | pendapatan menurut progres ketiga kontrak (K-15), neto denda; kredit |
| PENJUALAN | tidak terisi |
| HPP_BAHAN_KONTRAK | biaya bahan terpasang ketiga kontrak (K-22) |
| HPP_SUBKON_KONTRAK | biaya subkontrak (K-24) |
| HPP_SEWA_ALAT_KONTRAK | biaya sewa mesin (K-25) |
| HPP_OVH_TUNDA | overhead keterlambatan (K-26) |
| K7_HPP_MOBIL_DEMOB | mobilisasi dan demobilisasi (K-26) |
| HPP_PEMELIHARAAN | beban garansi (K-19b) |
| HPP_RUGI_KONTRAK | beban kerugian kontrak (K-19c), nol di masukan ini |
| VARIANS_KONTRAK | nol pada bulan BP (K-36) |
| IDLE | beban kapasitas menganggur (K-31), termasuk tenaga langsung di bulan tanpa jam orang (nol di masukan ini); debit |
| BEBAN_NRV | beban penurunan nilai persediaan (K-23) |
| OVH_LAP_KANTOR_LAP, OVH_LAP_KESELAMATAN, OVH_LAP_ASURANSI_CAR, OVH_LAP_PENGAMANAN | pool 4, 7, 8, 9 (dasar × indeks) |
| OVH_LAP_UTIL_LAP, OVH_LAP_PEML_ALAT, OVH_LAP_UJI_MUTU | pool 5, 6, 10: bagian dasar **plus** bagian mengikuti kegiatan |
| JUAL_KHUSUS | beban tender dan jaminan (K-18) |
| K20_BEBAN_AMORT_LUAR_HPP | amortisasi aset pengembangan (K-29b) |
| KAPITALISASI_BIAYA | pengurang beban: bagian tenaga tidak langsung + bagian staf yang dikapitalisasi ke aset pengembangan (K-29b), **sebelum** amortisasi; kredit |
| GAJI_POKOK | gaji bulanan termasuk lembur kelima kelompok (K-51), **sebelum** dibagi ke kontrak, pool, atau aset pengembangan |
| UPAH_HARIAN | upah harian (K-52) |
| THR, BONUS | akrual THR dan bonus kelima kelompok (K-53, K-54), bukan pembayaran |
| BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | iuran per program kelima kelompok (K-55) |
| IMBALAN | K-57 |
| KIRIM | nol (K-40) |
| KOMISI, PROMOSI, LISTING, CKPN_BEBAN | K-41, K-42, K-43, beban kerugian piutang K-90 |
| GA_SEWA_KANTOR sampai GA_LAIN_UMUM (14 akun) | tiap pos beban umum tunai (K-45), kedua departemen; yang tidak diisi nol |
| JASA_MANAJEMEN | alokasi biaya bersama entitas lain (K-45) |
| AMORT_PREPAID | K-65 |
| PENY, PENY_ROU | penyusutan register dan aset hak guna, semua tujuan (K-62, K-64), sebelum dibagi ke pool |
| BUNGA_BANK | bunga pinjaman berjangka + revolver (K-70, K-71) |
| BUNGA_SEWA | K-64 |
| PDPT_BUNGA, LAIN_LAIN, LABA_JUAL_ASET | K-100 dan K-63; kredit bila pendapatan atau laba |
| PROVISI_BEBAN | K-67 |
| PAJAK_KINI, PAJAK_TANGGUHAN | K-83, K-85 |
| PPH_FINAL, SELISIH_KURS, DERIVATIF_LR | nol |

Akun neraca TB yang **tidak** sama dengan pos laporan: UTANG_PPN = saldo pembuka PPN + PPN keluaran kumulatif − setoran kumulatif (kredit), sedangkan PPN masukan kumulatif dicatat terpisah di PPN_MASUK (debit); UTANG_PPH = utang PPh laporan + PPh 25 kumulatif (kredit), sedangkan PPh 25 kumulatif di PPH25 (debit); PERS_MATERIAL = saldo bahan sebelum cadangan, PENYISIHAN_PERS = cadangan (kredit); UTANG_BANK = pinjaman berjangka + revolver; UM_KONTRAK = saldo uang muka kontrak; PROVISI_PEMELIHARAAN = saldo provisi garansi ketiga kontrak (K-19b; kredit), yaitu saldo pembuka + beban garansi − biaya perbaikan garansi, jadi pemakaian provisi **sudah** mengurangi akun ini dan tidak dicatat di akun lain; K18_ASET_PENGEMBANGAN = saldo aset pengembangan setelah amortisasi. Paket ini tidak punya akun provisi garansi kedua. SALDO_LABA = saldo laba laporan (kredit), sudah memuat laba berjalan, sehingga jumlah akun neraca TB nol setiap bulan.

### O.3 Pos memo yang tidak memengaruhi laporan

Pos berikut adalah memo, rasio, cek, atau penjumlah ulang. Tidak masuk kunci, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo engine:** margin rencana; RAB; harga kontrak per item; buku pesanan dan kontrak baru (buku pesanan kontrak sistem pertahanan ikut berubah karena nilai kontrak neto denda berubah); penanda kontrak sudah berlaku (K-11; bernilai 1 untuk ketiga kontrak sejak Januari, tanpa pengaruh karena semuanya bernilai kontrak langsung); nilai VO dan VO sah kumulatif (nol); porsi penyelesaian kumulatif dan ceknya; jam per sumber daya, jam milik sendiri, sumber daya penentu, cek kapasitas; kebutuhan tenaga dan cek jam orang; biaya per item dan upah per item; margin per kontrak; termin kumulatif dan ceknya; selisih harga beli bahan terhadap harga anggaran; bagian variabel beban pokok dan overhead variabel per kontrak; cek alokasi dan cek mutasi bahan.

**Memo lapis khusus (peta pos laporan keuangan dan analisis):**
- pendapatan kontrak = pendapatan kontrak produksi serial + sistem pertahanan (tanpa purna jual); pendapatan suku cadang dan jasa perawatan = pendapatan kontrak purna jual dan perawatan; jumlah keduanya = pendapatan bersih;
- laba kotor kontrak dan laba kotor purna jual = pendapatan − biaya kontrak − beban garansi − beban kerugian, per kontrak dijumlah (tanpa beban kapasitas menganggur dan bahan usang);
- persentase penyelesaian dan EAC kontrak produksi serial; beban pokok kontrak (jumlah biaya kontrak); bahan terpasang; subkontrak dan sewa; jam orang total;
- biaya rekayasa kontrak serial = bahan + upah langsung bagian item itu (upah langsung × jam orang item ÷ jam orang total) + subkontrak + sewa item rekayasa kontrak produksi serial, **tanpa** overhead;
- modal kerja kontrak = jumlah aset kontrak + jumlah saldo bahan (sebelum cadangan) − jumlah saldo uang muka kontrak;
- persediaan bahan baku dan komponen = saldo bahan selain suku cadang; persediaan suku cadang = saldo bahan suku cadang; persediaan barang dalam proses nol; cadangan penurunan nilai = jumlah cadangan;
- aset kontrak, liabilitas kontrak (liabilitas kontrak + saldo uang muka), piutang retensi, provisi kerugian, provisi garansi, beban garansi, subkontrak, beban pokok kontrak, aset pengembangan, amortisasi pengembangan, piutang usaha (jumlah piutang lapis umum): penjumlah ulang pos engine;
- beban kerugian produksi abnormal = beban kapasitas menganggur + varians;
- "liabilitas" denda = jumlah atas kontrak dari (estimasi denda × persentase penyelesaian); memo saja, tidak ada saldo liabilitas karena denda sudah mengurangi harga;
- efek kurs (K-21a) dan pengurang pendapatan denda (pos rinci).

**Memo lapis umum:** analisis kontribusi; cek jumlah orang; cek biaya bersama (nol bila porsi biaya bersama = 1).

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai. Cek pembanding lapis khusus tidak dijaga status bulan, jadi nilainya tidak nol di bulan BP; abaikan.
Input (kosong pada bulan BP): L2.E7.ASET_KONTRAK_GL, L2.E7.LIAB_KONTRAK_GL, L2.E7.PDPT_GL, L2.E7.PAKAI_GL, L3.PRD60.PDPT_GL, L3.PRD60.POSISI_KONTRAK_GL, L3.PRD60.STOK_MATERIAL_FISIK, L3.PRD60.STOK_SERI_FISIK, L3.PRD60.KURS_GL, dan pembanding biaya di K-36.
Saldo awal memo: L2.E7.BUKU_PESANAN (juga menentukan kontrak mana yang sudah berlaku sejak awal horizon, K-11), L2.E7.KONTRAK_BERLAKU dan L2.E7.NILAI_KONTRAK_AWAL (keduanya tidak diisi, dianggap nol), L2.E7.TERMIN_KUM, L2.E7.KURVA_S_KUM, L2.E7.ASET_KONTRAK_GL, L2.E7.LIAB_KONTRAK_GL, L3.PRD60.POSISI_KONTRAK_GL (tidak diisi).
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL, L1.16.MAP_GL) hanya dipakai di bulan aktual; entitas grup (L1.18.ENTITAS) tidak punya anggota.

**Porsi penjualan internal.** Lapis khusus tidak punya isian porsi pendapatan dari pihak berelasi. Penjualan ke pelanggan berelasi diperlakukan seperti penjualan biasa: tidak ada bagian yang dikeluarkan dari pendapatan, beban pokok, piutang, utang usaha, atau PPN. Porsi penjualan ke engine lain di engine (L2.E7.PORSI_INTERNAL) hanya untuk paket yang berisi lebih dari satu engine; di paket ini dikosongkan (K-17).

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota). Lingkup `E7` mengisi dimensi engine dan menggantikan daftar di catatan baris DIMENSI lapis khusus.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kontrak `r` | E7 | `kontrak produksi serial` (pelanggan komersial dan ekspor; ditandatangani 2025-10, serah terima akhir 2027-12), `kontrak sistem pertahanan` (pelanggan pemerintah; 2025-04, 2028-06; satu-satunya dengan hari keterlambatan), `kontrak purna jual dan perawatan` (pelanggan pemerintah; ditandatangani 2027-01, serah terima akhir 2027-03) | B, K-19 |
| item `i` | E7 | `rekayasa kontrak` (atribut `L2.E7.BASIS_UPAH=BULANAN`), `produksi dan integrasi` (`JAM`), `uji penerimaan` (`BULANAN`) | K-10, K-28 |
| kelompok pelanggan `c` | E7 | `pelanggan pemerintah`, `pelanggan komersial dan ekspor`; dipakai juga oleh lapis umum (piutang, porsi kena PPN, komisi, listing) | K-16, K-90 |
| bahan `m` | E7 | `bahan baku dan komponen long-lead` (rupiah), `elektronik dan avionik` (dolar), `suku cadang dan komponen purna jual` (rupiah; satu-satunya dengan porsi usang) | K-20 sampai K-23 |
| sumber daya `s` | E7 | `mesin perkakas dan oven komposit` (sebagian jam disewa), `fasilitas uji` | K-25 |
| pool `g` | E7 | `sdm tidak langsung`, `staf program`, `penyusutan fasilitas`, `kantor program`, `utilitas lini rakit`, `pemeliharaan mesin`, `keselamatan kerja`, `asuransi program`, `pengamanan fasilitas`, `inspeksi mutu` (**berurutan** seperti tabel K-29) | K-29, K-30 |
| kelompok SDM `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan`, `SDM dan umum` | K-45 |
| aset `a` | L1 | `mesin perkakas lima sumbu`, `oven komposit`, `sel uji getaran baru` (belanja Januari dan Februari, siap pakai Februari), `kendaraan operasional pabrik` (umurnya habis sebelum horizon, dilepas Maret), semuanya `L1.11.TUJUAN=PABRIK`; `kendaraan pemasaran` (`JUAL`); `peralatan kantor` (`UMUM`) | K-60 sampai K-63 |
| sewa `l` | L1 | `hanggar dan gudang komponen`, atribut `L1.12.TUJUAN_SEWA=PABRIK`, mulai Februari | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E7.PROYEK, L2.E7.ITEM, L2.E7.KANAL, L2.E7.BAHAN, L2.E7.SUMBER, L2.E7.POOL (lewat `anggota.csv` lingkup E7); L3.PRD60.KONTRAK, L3.PRD60.ITEM, L3.PRD60.PEMILIK, L3.PRD60.BAHAN, L3.PRD60.SUMBER (catatannya diganti `anggota.csv`).
Input (daftar anggota lapis umum): L1.1.PERIODE (dari `periode.csv`), L1.9.KELOMPOK, L1.10.TUJUAN, L1.10.DEPT, L1.11.ASET, L1.12.SEWA, L1.12.FASILITAS.

Hal yang berlaku untuk tabel di atas:
- Basis upah ditulis sebagai atribut `L2.E7.BASIS_UPAH` anggota item, nilainya persis `JAM`, `BORONG`, atau `BULANAN`.
- Kelompok pelanggan tiap kontrak diisi lewat tiga isian teks lapis khusus (L3.PRD60.PEMILIK_R1, _R2, _R3, periode `*`) dengan nama kelompok persis; nomor 1, 2, 3 mengikuti urutan kontrak di tabel.
- Bulan tanda tangan dan serah terima akhir ditulis `YYYY-MM` (L3.PRD60.BULAN_TTD, L3.PRD60.BULAN_SERAH). Bulan di luar horizon berarti tidak ada uang muka atau retensi ditagih di horizon.
- Isian teks lain: status `BP` (L1.1.STATUS); tujuan aset, tanggal perolehan, bulan siap, dan bulan lepas (`YYYY-MM`); mulai sewa; jenis fasilitas.
- Isian berperiode menimpa isian `*` untuk bulan itu saja. Hari keterlambatan kontrak sistem pertahanan diisi per bulan; kontrak lain `*` = 0.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol atau sesuai aturan kebijakan). Pada masukan ini tidak ada pembagi dijaga yang bernilai nol pada pos laporan atau pos rinci. Jaga ini berlaku antara lain untuk:
- harga rata-rata bahan (K-22): ketiga bahan punya stok awal;
- utilisasi bila jam tersedia nol (K-25);
- alokasi pool dan bagian mengikuti kegiatan bila jumlah basisnya nol (K-29a, K-31, K-32); di masukan ini jumlah jam orang, jam sumber daya, nilai terpasang, dan luas ketiga kontrak tidak nol di setiap bulan, walau beberapa sel kontrak × item bervolume nol (purna jual: uji penerimaan Januari, rekayasa kontrak Maret);
- upah langsung bila jam orang total nol (K-33; biaya tenaganya masuk beban kapasitas menganggur, K-31);
- persentase penyelesaian bila EAC nol (K-14);
- amortisasi pengembangan bila masa kosong (K-29b);
- memo: tarif jam terisi, pengurang pendapatan denda, margin rencana, kebutuhan tenaga, faktor kurs lapis umum (kurs bulan lalu di Januari kosong, jadi faktornya nol).

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan). Pada masukan ini semuanya tidak nol, dan hitung tangan memakainya apa adanya:
- (1 − markup) tiap kontrak (K-11, memo RAB; markup kosong);
- jumlah anggaran biaya langsung tiap kontrak (harga kontrak per item, K-12) dan anggaran biaya langsung termasuk VO tiap kontrak (progres, K-13);
- utilisasi normal fasilitas (K-31);
- hari kalender (dari `periode.csv`: target stok, piutang, utang, akrual);
- umur aset dan masa sewa (K-62, K-64); masa amortisasi pengembangan bila kapitalisasi tidak nol (K-29b). Cicilan saldo pembuka biaya dibayar di muka dijaga: tanpa masa, cicilannya nol (K-65).
