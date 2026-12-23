# Celah registry dan keraguan rumus, gelombang 9b (17 paket E5, E8, E12)

Status: USULAN seluruhnya; tidak ada rumus, kebijakan, atau kunci yang diubah. Angka dalam juta rupiah, urut Januari / Februari / Maret, data rekaan. Titik = ribuan, koma = desimal. "Terperiksa" berarti dibaca dari `/tmp/s7/f/<KODE>/` tanpa menjalankan mesin.

## 1. Ringkasan

- 75 temuan gabungan: 48 menyentuh laporan keuangan (termasuk klasifikasi arus kas dan yang laten), 8 hanya akun TB, 19 hanya memo atau pembagian per lini.
- Status: 40 BARU, 29 SUDAH TERCATAT, 6 campuran (sebagian baru; rinciannya di butir). Butir berstatus utama BARU atau SUDAH TERCATAT kadang punya bagian kecil berstatus lain.
- Lima terbesar: (1) kewajiban konsesi nonkas di arus kas OPS-75, 10.000 di Februari; (2) aset kontrak di atas piutang E5, saldo sampai 7.510,8 (OPS-58); (3) saldo pembuka uang muka dan insentif E5 yang tidak dilepas, 4.400 (OPS-56); (4) uang muka kapal OPS-79 di arus operasi, 3.500; (5) bunga dikapitalisasi atas seluruh hak OPS-75, sampai 2.761,9.
- Nomor 1 dan 4 hanya klasifikasi arus kas. Nomor 2 adalah saldo berisiko ganda, bukan koreksi pasti. Yang menyentuh laba di antara kelimanya: nomor 3 dan 5.
- Klaim (i) terbukti untuk E5, dan berlaku juga untuk E8. Klaim (ii) terbukti: -15 di Maret, dan CEK_TB tidak menangkapnya.
- Butir lama terbesar: butir 3 di OPS-68, piutang -1.179,0 / -949,3 / -1.394,5.
- Tiga temuan TB berasal dari pemeriksaan ini, bukan dari catatan penulis: pencatatan ulang BENCH, IDLE, dan HPP; biaya kapitalisasi pengembangan; CEK_TB.

## 2. Dampak butir RUMUS-DICURIGAI yang belum diputuskan

Beda = sesudah perbaikan dikurangi sekarang. Angka dampak adalah simulasi hitung tangan penulis, bukan hasil mesin. Nilai dasar utang gaji engine, uang muka diterima, saldo pengembangan, dan pengurang promo Januari sudah dicocokkan dengan keluaran mesin.

| Paket | Butir | Dampak Jan / Feb / Mar | Pos yang berubah | Andaian penulis |
|---|---|---|---|---|
| OPS-49 | 1 | liabilitas modal kerja -116,449 / -133,783 / -121,242; kas -91,449 / -108,783 / 0 | MK_LIAB, TOTAL_LIAB, KAS, arus operasi; Maret pindah ke revolver +96,242; laba tetap | saldo pembuka engine 25 dipindah ke saldo laba; bila tidak, neraca berselisih sebesar itu |
| OPS-50 | 1 | -41,558 / -45,757 / -41,558; kas -1,558 / -5,757 / 0 | sama; revolver Maret +1,558; laba tetap | saldo pembuka engine 40 dipindah ke saldo laba; bila tidak, neraca berselisih sebesar itu |
| OPS-52 | 1 | -271,292 / -297,374 / -275,935; kas 0 / 0 / 0 | MK_LIAB; revolver +31,292 / +57,618 / +36,628; bunga 0 / +0,313 / +0,576; laba bersih 0 / -0,244 / -0,449 | saldo pembuka engine 240 dipindah ke saldo laba; bila tidak, neraca berselisih sebesar itu |
| OPS-53 | 1 | -99,288 / -109,519 / -99,288; kas -14,288 / -24,519 / -14,288 | MK_LIAB, TOTAL_LIAB, KAS, arus operasi; laba tetap | saldo pembuka engine 85 dipindah ke saldo laba; bila tidak, neraca berselisih sebesar itu |
| OPS-63 | 1 | -231,816 / -256,323 / -232,412; kas -201,816 / -226,323 / 0 | sama; revolver Maret +202,412; laba tetap | saldo pembuka engine 30 dipindah ke saldo laba; bila tidak, neraca berselisih sebesar itu |
| OPS-68 | 1 | -139,247 / -153,730 / -139,247; kas -9,247 / -23,730 / 0 | sama; revolver Maret +9,247; laba tetap | saldo pembuka engine 130 dipindah ke saldo laba; bila tidak, neraca berselisih sebesar itu |
| OPS-49 | 2 | 0 / 0 / 0 | tidak ada; hanya baris dasar PPN yang berubah | porsi kena PPN nol untuk semua penjamin; bila 1, PPN Januari +33 |
| OPS-50 | 2 | PPN keluaran +27,5 / +16,5 / 0 | PPN_KELUARAN, SALDO_PPN, MK_LIAB, KAS (setor bulan berikut) | kena PPN penuh; saldo pembuka 200 dianggap sudah dipungut |
| OPS-52 | 2 | 0 / 0 / +13,2 | PPN_KELUARAN, SALDO_PPN; revolver -13,2 | kena PPN penuh; setoran jatuh di April |
| OPS-53 | 2 | +33,0 / 0 / +16,5 | PPN_KELUARAN, SALDO_PPN, MK_LIAB, KAS | kena PPN penuh; saldo pembuka 150 tidak dihitung |
| OPS-63 | 2 | +59,4 / 0 / +39,6 | PPN_KELUARAN, SALDO_PPN; kas Januari; revolver Maret -39,6 | dikalikan 1 - porsi internal 10%; tanpa itu 66 / 0 / 44 |
| OPS-68 | 2 | +64,020 / 0 / +96,030 | sama; revolver Maret -96,030 | dikalikan 1 - porsi internal 3%; saldo pembuka 400 tidak dihitung |
| OPS-49 | 5 | 0 / 0 / 0 | tidak hidup | porsi kapitalisasi, masa, dan saldo pembuka kosong |
| OPS-50 | 5 | beban +4,167 tiap bulan; laba bersih -3,250 | HPP, PENY_TOTAL, LSP, PPH, aset -4,167 / -8,333 / -12,500 | saldo pembuka 150; sisa masa 36 bulan (tidak ada di masukan) |
| OPS-52 | 5 | beban +1,667 tiap bulan; laba bersih -1,300 | sama; aset -1,667 / -3,333 / -5,000 | saldo pembuka 60; sisa masa 36 bulan |
| OPS-53 | 5 | beban +1,667 tiap bulan; laba bersih -1,300 | sama; aset -1,667 / -3,333 / -5,000 | saldo pembuka 60; sisa masa 36 bulan |
| OPS-63 | 5 | beban +11,111 tiap bulan; laba bersih -8,667 | sama; aset -11,111 / -22,222 / -33,333 | saldo pembuka 400; sisa masa 36 bulan |
| OPS-68 | 5 | 0 / 0 / 0 | tidak hidup | porsi kapitalisasi, masa, dan saldo pembuka kosong |
| OPS-68 | 3 | piutang -1.179,044 / -949,334 / -1.394,521; kas +1.179,044 / +949,334 / +99,894 | PIUTANG, CKPN, KAS; revolver Maret -1.294,627; laba bersih +5,876 / -1,061 / +2,110 | PPN piutang = dasar PPN x porsi kredit x tarif (pilihan a); sebagian beda Januari adalah penyesuaian saldo pembuka |
| OPS-70 | 3 | piutang -544,392 / -480,678 / -633,015; kas naik sama besar | PIUTANG, CKPN, KAS, arus operasi; laba bersih +0,790 / +0,106 / +0,279 | sama; tanpa porsi kredit -500,740 / -442,335 / -581,762. Pilihan porsi kredit perlu diputuskan |
| OPS-68 | 6 | PPN keluaran -1,100 / -1,760 / -1,386 | PPN_KELUARAN, SALDO_PPN, KAS; revolver Maret +1,386; laba tetap | promo memotong harga di faktur; hanya kanal digital |
| OPS-70 | 6 | PPN keluaran -31,284 / -24,914 / -37,311 | PPN_KELUARAN, SETOR_PPN, SALDO_PPN, KAS; laba tetap | pengurangnya insentif penjual, dikalikan 1 - porsi internal |
| OPS-33, 43, 48, 51, 55, 56, 58, 62, 75, 79 | 1, 2, 3, 5, 6 | 0 / 0 / 0 | tidak hidup | paket tidak memuat E8 maupun E12 |
| OPS-49, 50, 52, 53, 63 | 3, 6 | 0 / 0 / 0 | tidak hidup | paket tidak memuat E12 |
| OPS-70 | 1, 2, 5 | 0 / 0 / 0 | tidak hidup | paket tidak memuat E8 |
| OPS-54, 74, 67, 73 | sesuai engine | ikut kena, lihat memo lama |  | kunci dibuat sebelum gelombang ini |

Pemeriksaan rumus butir 3 untuk Januari dari keluaran mesin: televisi OPS-68 (5.497,8 - 649,44 x 0,85) x 11% x 45 / 31 = 789,73; elektronik OPS-70 (27.550,125 - 2.556,9 x 0,45) x 11% x 5 / 31 = 468,38. Keduanya sama dengan angka penulis.

## 3. Daftar temuan

### (a) Mengubah angka laporan keuangan

Diurutkan dari angka bulanan terbesar yang diketahui (untuk saldo: saldo yang berisiko salah); yang tanpa angka dan yang laten di akhir.

**1. L2.E5.TAMBAH_HAK, L2.E5.BLOK_CAPEX, L2.E5.IF_CAPEX_LAIN (KEWAJIBAN_KONSESI)** (BARU)
- Kewajiban tetap kepada pemberi konsesi diakui tanpa kas, tetapi disajikan sebagai kas keluar investasi dan kas masuk operasi. Kas total benar, klasifikasinya tidak.
- Sumber: OPS-75. Ikut kena: paket E5 yang mengisi blok konsesi (periksa OPS-76, PRD-77).
- Dampak: 0 / 10.000 / 0: arus kas operasi lebih tinggi dan investasi lebih rendah sebesar itu.
- Mengubah: laporan arus kas (klasifikasi). Usul: perbaiki: keluarkan kewajiban nonkas dari IF_CAPEX_LAIN dan dari kenaikan liabilitas di arus operasi.
- Pemeriksaan: terperiksa dari keluaran mesin: KEWAJIBAN_KONSESI bandara Februari 10.000; IF_CAPEX_LAIN 18.852,669; arus kas operasi 446,213 (menjadi -9.553,787 bila dipisah), investasi -21.852,669 (menjadi -11.852,669).

**2. L2.E5.ASET_KONTRAK, L2.E5.IF_DASAR_PIUTANG** (BARU di kedua berkas rujukan; keraguan yang sama disinggung di TINJAUAN.md baris 614 (OPS-40))
- Pendapatan yang belum bernota dicatat sebagai aset kontrak, tetapi tidak dikurangkan dari dasar piutang; E8 mengurangkannya (L2.E8.TAGIHAN). Bagian yang sama bisa ada di piutang dan aset kontrak.
- Sumber: OPS-43, 48, 49, 55, 56, 58, 75. Ikut kena: semua paket E5 yang mengisi hari belum bernota (juga OPS-62, OPS-79, PRD-77); OPS-33 dan OPS-51 nol.
- Dampak: saldo aset kontrak OPS-58 7.388,5 / 4.917,1 / 7.510,8; OPS-75 4.269,6 / 3.446,4 / 3.967,2; OPS-79 1.320,2 / 1.102,5 / 1.434,0; OPS-62 1.128,5 / 975,9 / 1.257,7; OPS-49 249,5 / 189,7 / 291,4; OPS-48 137,8 / 108,7 / 186,0; OPS-56 147,6 / 115,6 / 135,6; OPS-55 64,7 / 28,1 / 51,1; OPS-43 46,9 / 53,0 / 35,9. Ini saldo yang berisiko ganda (batas atas sebelum PPN), bukan koreksi pasti.
- Mengubah: laporan keuangan (piutang, kas, revolver). Usul: perbaiki dengan pola E8 (dasar tagihan dikurangi kenaikan aset kontrak), atau tetapkan bahwa DSO dihitung sejak nota terbit.
- Pemeriksaan: terperiksa dari keluaran mesin: saldo di atas dan piutang OPS-58 46.780,7 / 31.238,6 / 47.157,7. Hitungan sendiri dengan pola E8: piutang OPS-58 berubah +5.728,5 (Februari) dan -5.423,0 (Maret). Arahnya berganti karena hanya kenaikan bulan itu yang dikurangkan.

**3. L2.E5.DIAKUI_MUKA, L2.E5.INSENTIF_AMORT, fungsi GARIS_LURUS** (SUDAH TERCATAT (RUMUS-DICURIGAI butir 4))
- Saldo pembuka uang muka dan insentif sewa tidak pernah dilepas; hanya penerimaan dalam horizon yang diakui. Uang muka juga dihitung dari pendapatan bulan yang sama dan langsung diakui sebagian.
- Sumber: OPS-43, 48, 49, 51, 55, 56, 58, 62, 75. Ikut kena: OPS-40, OPS-69, OPS-76, PRD-72.
- Dampak: saldo pembuka yang menetap tiap bulan: OPS-56 4.400 (uang muka 1.900, insentif 2.500); OPS-51 3.750; OPS-62 1.300; OPS-75 800; OPS-55 700; OPS-58 400; OPS-48 180; OPS-49 40; OPS-43 0.
- Mengubah: laporan keuangan. Usul: blok baru yang netral bila tidak diisi: sisa masa saldo pembuka.
- Pemeriksaan: terperiksa dari keluaran mesin dan saldo_awal.csv (OPS-56): uang muka 1.900 + diterima 991,722 - diakui 270,299 = 2.621,423; insentif 2.500 + 330 - 9,167 = 2.820,833. Yang dilepas hanya arus baru.

**4. L1.14.UM_PEMASOK** (BARU)
- Uang muka pembelian kapal turun sebagai arus kas operasi, sedangkan harga kapal disajikan penuh di investasi. Kas total benar.
- Sumber: OPS-79. Ikut kena: paket yang memakai uang muka pemasok untuk aset tetap.
- Dampak: 0 / 3.500 / 0: operasi terlalu tinggi, investasi terlalu rendah.
- Mengubah: laporan arus kas (klasifikasi). Usul: blok baru yang netral bila tidak diisi: pisahkan uang muka aset tetap ke arus investasi.
- Pemeriksaan: terperiksa dari keluaran mesin: saldo 5.000 / 1.500 / 1.600; Februari operasi 3.738,203 (menjadi 238,203), investasi -21.000 (menjadi -17.500).

**5. L2.E5.BUNGA_KAPITAL** (SUDAH TERCATAT (CELAH-REGISTRY OPS-75 no. 4 dan 7))
- Bunga dikapitalisasi atas seluruh saldo hak konsesi, termasuk bagian yang sudah berpendapatan dan tidak diamortisasi (SISA_LALIN kosong). Satu perjanjian tidak dapat dipisah menjadi bagian beroperasi dan bagian dibangun.
- Sumber: OPS-75. Ikut kena: PRD-77 bila tarif kapitalisasi diisi.
- Dampak: 2.533,3 / 2.612,7 / 2.761,9 (jumlah 7.907,9) mengurangi beban keuangan; bagian yang berlebih tidak dapat dihitung karena porsi yang masih dibangun tidak ada di masukan.
- Mengubah: laporan keuangan. Usul: blok baru yang netral bila tidak diisi: porsi hak yang masih dibangun.
- Pemeriksaan: terperiksa dari keluaran mesin: BUNGA_KAPITAL bandara persis angka itu; beban keuangan bersih 11.530,4 / 11.346,0 / 11.302,6; laba sebelum pajak 14.600,7 / 8.381,7 / 15.686,4.

**6. L2.E5.UTANG_KONTRAKTOR** (BARU)
- Utang = biaya bulan itu x 1,11 x 45 / hari kalender, tanpa batas dan tanpa sisa tagihan bulan lalu. Pada bulan pertama konstruksi, utang melebihi tagihan yang pernah terjadi.
- Sumber: OPS-75. Ikut kena: paket E5 berkonsesi (periksa OPS-76, PRD-77).
- Dampak: 0 / 0 / 2.506,5 (jalan tol): utang dan kas lebih saji.
- Mengubah: laporan keuangan (utang, kas, arus operasi). Usul: perbaiki: batasi utang pada tagihan yang belum jatuh tempo, atau jadwal bulan lalu.
- Pemeriksaan: terperiksa dari keluaran mesin: biaya konstruksi tol Maret 5.000, dengan PPN 5.550, utang 8.056,452; selisih 2.506,452.

**7. L2.E5.SALDO_PROPERTI, L3.OPS56.PENYUSUTAN_PROPERTI** (SUDAH TERCATAT (CELAH-REGISTRY OPS-56 no. 1))
- Properti investasi hanya bertambah perolehan dan tidak disusutkan; label penyusutan bangunan berisi penyusutan sarana gedung.
- Sumber: OPS-56. Ikut kena: paket E5 yang mengisi properti investasi.
- Dampak: tidak dihitung penulis. Ilustrasi pengumpul: 420.000 / 240 bulan = sekitar 1.750 per bulan bila seluruhnya bangunan bermasa 20 tahun; porsi tanah menurunkannya.
- Mengubah: laporan keuangan. Usul: blok baru yang netral bila tidak diisi: porsi bangunan dan sisa masa.
- Pemeriksaan: saldo 420.000 / 420.000 / 422.500 terperiksa dari keluaran mesin; angka penyusutan hanya ilustrasi.

**8. L2.E12.UM_PELANGGAN** (BARU)
- Uang muka pengiklan = nilai transaksi prinsipal bulan berikut x 15 hari, penuh, walau sebagian nilai itu juga ditagih kredit. Uang mukanya tidak masuk dasar PPN, dan bagian yang dibeli sendiri tidak dieliminasi.
- Sumber: OPS-68, OPS-70. Ikut kena: OPS-67 dan OPS-73 bila memakai kanal prinsipal prabayar.
- Dampak: saldo OPS-68 1.887,1 / 2.678,6 / 2.419,4; OPS-70 411,3 / 694,3 / 627,1. Bagian yang tumpang tindih dengan porsi kredit (hitungan pengumpul: 50% dan 30%) sekitar 943,5 / 1.339,3 / 1.209,7 dan 123,4 / 208,3 / 188,1.
- Mengubah: laporan keuangan. Usul: perbaiki: kalikan dengan (1 - porsi kredit) dan (1 - porsi internal); PPN-nya diputuskan bersama butir 2.
- Pemeriksaan: saldo terperiksa dari keluaran mesin; tumpang tindihnya andaian.

**9. L2.E5.UPAH_VARIABEL, L2.E5.HC_HARIAN, L2.E5.BASIS_UPAH** (BARU untuk E5 (kasus serupa E6: CELAH-REGISTRY OPS-37 no. 1))
- Biaya jam orang tidak bersambung dengan jumlah pekerja. Regu bergaji bulanan bisa dibayar lagi per jam atau borongan, dan pekerja harian bisa tidak dibayar sama sekali bila basis upah BULANAN.
- Sumber: OPS-43, 48, 49, 51, 55, 58. Ikut kena: semua paket E5; pola serupa di OPS-37 (E6).
- Dampak: berpotensi ganda: OPS-43 Januari 1.075,8 (harian 139,8 + borongan 936); OPS-55 204,6 / 88,7 / 151,6; OPS-48 40,7 / 30,5 / 54,8. Berpotensi hilang: OPS-58 sekitar 120 / 115 / 130.
- Mengubah: laporan keuangan bila isian tumpang tindih. Usul: blok baru yang netral bila tidak diisi: cek jam dibayar lawan jam tersedia dan jumlah pekerja harian.
- Pemeriksaan: klaim penulis; hanya upah variabel OPS-58 nol yang terperiksa.

**10. L2.E5.BEBAN_JUAL_LAIN dari L3.OPS56.KOMISI_AGEN** (SUDAH TERCATAT (CELAH-REGISTRY OPS-56 no. 8))
- Komisi agen sewa dibebankan sekaligus atas nilai sewa seluruh masa, sedangkan kontribusi fit-out atas perjanjian yang sama ditangguhkan.
- Sumber: OPS-56. Ikut kena: tidak ada.
- Dampak: 264,6 / 163,6 / 601,8 dibebankan penuh.
- Mengubah: laporan keuangan. Usul: blok baru yang netral bila tidak diisi: tangguhkan selama masa sewa.
- Pemeriksaan: terperiksa dari keluaran mesin.

**11. L1.13.PORSI_PPN_MASUKAN** (SUDAH TERCATAT (CELAH-REGISTRY OPS-48 no. 8))
- PPN masukan yang tidak dapat dikreditkan tidak menambah biaya, persediaan, aset, atau utang; ia hilang dari model.
- Sumber: OPS-48, 49, 55. Ikut kena: semua klien dengan penjualan bebas PPN, termasuk OPS-51.
- Dampak: PPN 11% atas pembelian tanpa belanja modal register: OPS-49 522,3 / 552,1 / 592,7; OPS-55 192,0 / 134,5 / 153,6; OPS-48 95,4 / 96,2 / 119,0; OPS-51 43,1 / 42,3 / 41,4.
- Mengubah: laporan keuangan, kecuali harga isian sudah memuat PPN. Usul: blok baru yang netral bila tidak diisi: porsi PPN menjadi biaya.
- Pemeriksaan: terperiksa dari keluaran mesin (dasar beli x 11%; PPN masukan nol di keempat paket).

**12. L2.E5.LALIN_PERIODE, L2.E5.AMORT_HAK** (SUDAH TERCATAT (CELAH-REGISTRY OPS-75 no. 2))
- m2-hari ruang komersial ikut dihitung sebagai lalu lintas, sehingga amortisasi hak jalan tol lebih tinggi.
- Sumber: OPS-75. Ikut kena: paket E5 berkonsesi dengan ruang komersial (periksa OPS-76).
- Dampak: 556,9 / 476,5 / 575,6 beban lebih saji bila sisa lalu lintas dibaca tanpa ruang komersial.
- Mengubah: laporan keuangan. Usul: perbaiki: saring tipe yang menjadi lalu lintas, dan samakan ukuran sisa lalu lintasnya.
- Pemeriksaan: terperiksa dari keluaran mesin (294.500 dari 2.724.500 satuan di Januari).

**13. L3.OPS58.PORSI_MOBILISASI_MUKA, L3.OPS58.MOBILISASI_DITERIMA, L2.E5.DIAKUI_MUKA** (SUDAH TERCATAT (CELAH-REGISTRY OPS-58 no. 2))
- Mobilisasi punya tiga jalur yang tidak bersambung: hari pindah diakui penuh, 60% dicatat sebagai liabilitas yang tidak menunda pendapatan, dan lini mobilisasi diamortisasi menagih lagi.
- Sumber: OPS-58. Ikut kena: tidak ada.
- Dampak: 516 / 304 / 562 ditagih di atas pendapatan hari pindah.
- Mengubah: laporan keuangan. Usul: perbaiki: pilih satu jalur pengakuan.
- Pemeriksaan: klaim penulis, belum diperiksa.

**14. L2.E7.UPAH_PROYEK** (BARU)
- E7 membebankan seluruh porsi tenaga langsung ke proyek tanpa beban menganggur seperti L2.E8.BENCH. Waktu tidak terpakai ikut biaya kontrak dan mempercepat persentase penyelesaian.
- Sumber: OPS-63. Ikut kena: semua paket E7 (periksa OPS-44, PRD-47, PRD-60).
- Dampak: sekitar 360 / 470 / 380 biaya tidak terpakai di dalam 999,7 / 998,7 / 1.001,9 (sebelum cuti dan lembur); akibat ke pendapatan tidak dihitung.
- Mengubah: laporan keuangan. Usul: blok baru yang netral bila tidak diisi: tenaga proyek menganggur di luar biaya kontrak.
- Pemeriksaan: jumlah upah proyek terperiksa; porsi menganggur klaim penulis.

**15. L2.E5.BAGI_HASIL** (SUDAH TERCATAT (CELAH-REGISTRY OPS-75 no. 3))
- Bagi hasil dihitung dari seluruh pendapatan x porsi lalu lintas, bukan dari pendapatan perjanjian itu.
- Sumber: OPS-75. Ikut kena: paket E5 dengan lebih dari satu perjanjian konsesi.
- Dampak: Januari: bandara kurang 389,0 (302,7 lawan 691,7); tol lebih 68,1 (322,9 lawan 254,8). Februari dan Maret tidak dihitung.
- Mengubah: laporan keuangan. Usul: perbaiki: peta pendapatan per perjanjian.
- Pemeriksaan: 302,7 dan 322,9 terperiksa; pembandingnya klaim penulis.

**16. L2.E5.PUNGUT, L2.E5.IF_DASAR_PIUTANG** (SUDAH TERCATAT (CELAH-REGISTRY OPS-48 no. 1 dan 2); bagian tanpa pengurang kompensasi (OPS-55) BARU)
- Pajak daerah dan pungutan dianggap diterima tunai walau pelanggan bertermin; dasarnya hanya pendapatan kapasitas dan tidak dikurangi kompensasi.
- Sumber: OPS-48, 55, 62. Ikut kena: semua paket E5 yang memungut titipan.
- Dampak: piutang Januari lebih rendah sekitar 310 (OPS-48) dan 118 (OPS-55).
- Mengubah: laporan keuangan. Usul: perbaiki: ikutkan pungutan di dasar piutang.
- Pemeriksaan: klaim penulis, belum diperiksa.

**17. L2.E7.PDPT_POC, L3.OPS63.UM_E7** (BARU)
- Layanan terkelola berlangganan diakui menurut biaya, padahal catatan registry menyebut bulanan sesuai bulan terlayani.
- Sumber: OPS-63. Ikut kena: paket E7 berkontrak langganan (periksa PRD-60).
- Dampak: +285,8 / +201,9 / -5,5 terhadap garis lurus 350 per bulan; aset kontrak 482,2 di akhir Maret.
- Mengubah: laporan keuangan. Usul: blok baru yang netral bila tidak diisi: mode pengakuan garis lurus per kontrak.
- Pemeriksaan: terperiksa dari keluaran mesin: 635,796 / 551,906 / 344,471.

**18. L3.OPS51.TARIF_EFEKTIF, L2.E5.IF_DASAR_PIUTANG** (SUDAH TERCATAT (CELAH-REGISTRY OPS-51 no. 2 dan 4))
- Bagian uang pangkal siswa lama ditagih lagi karena hanya cicilan penerimaan dalam horizon yang dikurangkan. Uang pangkal juga diterima dari calon yang ditolak dan sebelum potongan.
- Sumber: OPS-51. Ikut kena: tidak ada.
- Dampak: sekitar 211 / 209 / 207 per bulan ditagih lagi (220 dikurangi 9,1 / 11,2 / 12,6).
- Mengubah: laporan keuangan (piutang, kas, liabilitas). Usul: perbaiki bersama butir saldo pembuka.
- Pemeriksaan: pengurang 9,067 / 11,193 / 12,593 terperiksa; 220 klaim penulis.

**19. L3.OPS79.TIKET_DIMUKA_NETO** (SUDAH TERCATAT (CELAH-REGISTRY OPS-79 no. 4))
- Tiket di muka dihitung dari tarif sebelum potongan, sedangkan dasar piutangnya neto.
- Sumber: OPS-79. Ikut kena: tidak ada.
- Dampak: 192 di Januari.
- Mengubah: laporan keuangan. Usul: perbaiki: pakai pendapatan neto.
- Pemeriksaan: klaim penulis, belum diperiksa.

**20. L2.E5.VOL_LAYANAN, L2.E5.INTENSITAS** (BARU (CELAH-REGISTRY OPS-58 no. 6 menyangkut kelas rig, bukan kode tagih))
- Intensitas tidak punya dimensi kode tagih, sehingga hari siaga dan pindah tetap memakai sub-kontrak yang tarifnya hanya ada di kode operasi.
- Sumber: OPS-58. Ikut kena: paket E5 dengan kode tagih berbeda per layanan.
- Dampak: 170,0 / 162,0 / 168,4 biaya tanpa pendapatan.
- Mengubah: laporan keuangan. Usul: blok baru yang netral bila tidak diisi: intensitas per kode tagih; sementara itu tarifnya diisi.
- Pemeriksaan: klaim penulis, belum diperiksa.

**21. L1.15.HPP, L1.13.PPN_MASUKAN, L1.14.UTANG_BAHAN (PDPT_INTERNAL)** (SUDAH TERCATAT (RUMUS-DICURIGAI bagian G; CELAH-REGISTRY PRD-04, OPS-68 no. 1); akibatnya ke laba OPS-68 BARU)
- Penjualan antar-engine dieliminasi dari beban pokok dan pembelian walau engine pembeli tidak mencatat biayanya. Laba lebih saji; PPN masukan dan utang bahan kurang saji. Di OPS-63 harga pembeli diisi tangan.
- Sumber: OPS-63, 68, 70. Ikut kena: OPS-69, 73, 74, 76, PRD-04, 15, 20, 47, 72.
- Dampak: laba sebelum pajak OPS-70 115,2 / 97,9 / 149,3 dan OPS-68 70,6 / 35,3 / 80,3; utang bahan OPS-70 kurang 122,5 / 115,3 / 158,8, OPS-68 kurang 75,0 / 41,5 / 85,4; PPN masukan OPS-70 kurang 11,4 / 9,7 / 14,8, OPS-68 kurang 7,0 / 3,5 / 7,9.
- Mengubah: laporan keuangan. Usul: pasang cek pembelian lawan penjualan internal dulu, lalu tautkan per paket.
- Pemeriksaan: nilai penjualan internal terperiksa dari keluaran mesin; sisanya klaim penulis.

**22. L2.E8.IF_ASET_OPS_LAIN, L1.8.KOMISI** (BARU untuk pekerjaan belum ditagih; komisi SUDAH TERCATAT (CELAH-REGISTRY OPS-69 no. 5))
- Eliminasi antar-engine tidak sampai ke pekerjaan belum ditagih dan komisi; laba internal ikut biaya proyek.
- Sumber: OPS-63, 70. Ikut kena: paket multi-engine berporsi internal.
- Dampak: OPS-63 aset 149,8 / 118,5 / 159,0 dan komisi 3,9 / 2,8 / 4,1; OPS-70 komisi 3,5 / 2,9 / 4,5.
- Mengubah: laporan keuangan. Usul: perbaiki bersama keputusan bagian G.
- Pemeriksaan: klaim penulis, belum diperiksa.

**23. L2.E6.PENY_UNIT_BARU, L2.E6.UNIT_TERSEDIA** (BARU)
- Kapal baru disusutkan sejak bulan pembelian, tetapi baru tersedia bulan berikutnya.
- Sumber: OPS-79. Ikut kena: semua paket E6 yang menambah armada.
- Dampak: 0 / 87,5 / 0.
- Mengubah: laporan keuangan. Usul: perbaiki atau tetapkan kebijakan mulai susut.
- Pemeriksaan: klaim penulis, belum diperiksa.

**24. L3.OPS79 (tiket kedaluwarsa), L2.E5.DIAKUI_MUKA** (BARU)
- Pendapatan tiket kedaluwarsa tidak melepas saldo tiket di muka dan kena PPN serta piutang lagi.
- Sumber: OPS-79. Ikut kena: tidak ada.
- Dampak: 84,1 di Januari; bulan lain tidak dihitung.
- Mengubah: laporan keuangan. Usul: perbaiki: ambil dari saldo tiket di muka.
- Pemeriksaan: klaim penulis, belum diperiksa.

**25. L3.OPS48.NOSHOW_TAGIH, L3.OPS55.TIKET_HANGUS** (SUDAH TERCATAT (CELAH-REGISTRY OPS-48 no. 5, OPS-55 no. 1))
- No-show dan tiket hangus diakui sebagai pendapatan lain padahal penjualannya sudah diakui penuh.
- Sumber: OPS-48, 55. Ikut kena: tidak ada.
- Dampak: OPS-48 64,9 / 47,0 / 82,4; OPS-55 66,1 / 23,9 / 42,8.
- Mengubah: laporan keuangan. Usul: perbaiki: keluarkan dari satuan terjual atau hapus tambahan pendapatannya.
- Pemeriksaan: terperiksa dari keluaran mesin (nilai barisnya).

**26. L1.8.KOMISI** (SUDAH TERCATAT (CELAH-REGISTRY OPS-48 no. 6))
- Komisi kanal dihitung atas seluruh pendapatan kanal, termasuk makanan, belanja, dan venue.
- Sumber: OPS-48, 55. Ikut kena: semua paket E5 berlayanan tambahan.
- Dampak: Januari sekitar 23 (OPS-48) dan 77,4 (OPS-55).
- Mengubah: laporan keuangan bila kontrak hanya menyebut kapasitas. Usul: blok baru yang netral bila tidak diisi: dasar komisi per layanan.
- Pemeriksaan: klaim penulis, belum diperiksa.

**27. L3.OPS52.JAM_LEMBUR_TERTAGIH** (SUDAH TERCATAT (CELAH-REGISTRY OPS-52 no. 3))
- Lembur tertagih hanya mengisi memo; biayanya dibebankan tetapi pendapatannya tidak ada.
- Sumber: OPS-52. Ikut kena: tidak ada.
- Dampak: pendapatan kurang sekitar 48 / 44 / 59.
- Mengubah: laporan keuangan. Usul: perbaiki: tautkan ke pendapatan.
- Pemeriksaan: klaim penulis, belum diperiksa.

**28. L2.E8.UTANG_GAJI (PORSI_BERSAMA)** (BARU sebagai rincian butir 1)
- Utang gaji engine memakai gaji seluruh orang langsung tanpa porsi engine. Berdiri di atas butir 1.
- Sumber: OPS-49, 63, 68. Ikut kena: OPS-74.
- Dampak: OPS-68 lebih saji 33,8 / 37,4 / 33,8 di dalam angka butir 1; paket lain tidak dihitung terpisah.
- Mengubah: laporan keuangan. Usul: ikut hilang bila butir 1 diterima; bila ditolak, kalikan porsi.
- Pemeriksaan: total baris terperiksa; bagian porsinya klaim penulis.

**29. L2.E5.TARIF_BORONG_Q, L2.E8.BIAYA_SUBKON (indeks)** (BARU)
- Honor dokter sudah berupa porsi tarif bulan itu, lalu diindeks lagi.
- Sumber: OPS-49. Ikut kena: paket lain dengan honor sebagai porsi tarif.
- Dampak: 6,2 / 17,4 / 35,9 (jasa medis + jasa visite).
- Mengubah: laporan keuangan. Usul: blok baru yang netral bila tidak diisi: penanda tanpa indeks.
- Pemeriksaan: klaim penulis, belum diperiksa.

**30. L3.OPS62 (sanksi), L1.13.KOREKSI** (BARU)
- Sanksi lingkungan mengurangi laba kena pajak karena koreksi fiskal hanya dari isian.
- Sumber: OPS-62. Ikut kena: semua paket yang mencatat denda.
- Dampak: beban 150; pengaruh pajak sekitar 33 bila tidak dapat dikurangkan (hitungan pengumpul, tarif 22%).
- Mengubah: laporan keuangan. Usul: biarkan dan catat sebagai kebijakan: isi KOREKSI.
- Pemeriksaan: klaim penulis, belum diperiksa.

**31. L3.OPS50.PORSI_QC** (SUDAH TERCATAT (CELAH-REGISTRY OPS-50 no. 2 dan 3))
- Sampel QC hanya menambah jam, tidak menambah bahan dan jam instrumen; pengulangan dan QC juga menambah jam petugas sampling.
- Sumber: OPS-50. Ikut kena: OPS-54 bila memakai porsi serupa.
- Dampak: biaya bahan kurang 23,9 / 19,4 / 27,5.
- Mengubah: laporan keuangan. Usul: perbaiki: ikutkan QC di pemakaian.
- Pemeriksaan: klaim penulis, belum diperiksa.

**32. L2.E1 (garansi), L2.IF.DASAR_PPN_MASUKAN** (BARU)
- Garansi 0,5% masuk dasar PPN masukan dan utang lain-lain, tanpa provisi.
- Sumber: OPS-70. Ikut kena: paket E1 yang mengisi garansi.
- Dampak: beban 13,0 / 10,0 / 14,9; PPN-nya sekitar 1,3 / 1,0 / 1,5.
- Mengubah: laporan keuangan (utang, PPN). Usul: perbaiki: ekspor bagian nonkas beban penjualan E1.
- Pemeriksaan: klaim penulis, belum diperiksa.

**33. L2.E8.VOL_KERJA_P, L3 penagihan ulang dinas** (BARU)
- Layanan atau order tanpa tagihan tetap dibayar honornya, dan biaya dinasnya tetap ditagih ulang ke pelanggan.
- Sumber: OPS-49, 53, 68. Ikut kena: paket E8 yang mengisi porsi tanpa tagihan.
- Dampak: OPS-49 5,1 / 4,3 / 6,0; OPS-68 Maret 4,3; OPS-53 0,09 / 0,03 / 0,15.
- Mengubah: laporan keuangan. Usul: biarkan honor sebagai kebijakan; perbaiki dasar tagih ulang.
- Pemeriksaan: klaim penulis, belum diperiksa.

**34. L2.E6.PENY_UNIT_BUKA** (BARU di kedua berkas rujukan (sudah ditulis di kebijakan OPS-38 K-28a))
- Cicilan penyusutan saldo pembuka armada tidak turun setelah unit dilepas.
- Sumber: OPS-62. Ikut kena: OPS-38, OPS-79, dan paket E6 lain yang melepas unit.
- Dampak: 0 / 0 / 5.
- Mengubah: laporan keuangan. Usul: perbaiki: kurangi sebanding unit dilepas.
- Pemeriksaan: cicilan 90 di Februari dan Maret terperiksa; 85 klaim penulis.

**35. L2.E1.KLAIM_TERIMA_RP, L2.E1.IF_BELI** (BARU)
- Bahan yang ditolak tetap masuk pembelian, utang, dan PPN masukan; klaimnya dianggap tunai.
- Sumber: OPS-33. Ikut kena: paket E1 yang mengisi porsi ditolak saat terima.
- Dampak: klaim 2,1 / 1,9 / 2,1.
- Mengubah: laporan keuangan (utang, PPN, kas). Usul: perbaiki: kurangi klaim dari dasar beli.
- Pemeriksaan: klaim penulis, belum diperiksa.

**36. L3.OPS62.TRIP_ANGKUT** (BARU)
- Trip dihitung dari ton ditagih, bukan ton terolah, sehingga minimum tagih menambah perjalanan.
- Sumber: OPS-62. Ikut kena: tidak ada.
- Dampak: Februari 45,5 trip lebih; rupiahnya tidak dihitung.
- Mengubah: laporan keuangan. Usul: perbaiki: pakai TERJUAL.
- Pemeriksaan: terperiksa dari keluaran mesin: ditagih 6.500, terolah 5.940; 711,26 x 560 / 8.754 = 45,5 trip.

**37. L3.OPS43 truk timbang** (SUDAH TERCATAT (CELAH-REGISTRY OPS-43 no. 3))
- Truk timbang dan gerbang dihitung dari dua sumber, sehingga barang lewat lapangan bisa terhitung dua kali.
- Sumber: OPS-43. Ikut kena: tidak ada.
- Dampak: Januari 5.200 + 3.143 truk; rupiahnya tidak dihitung.
- Mengubah: laporan keuangan. Usul: biarkan dan catat sebagai kebijakan, atau tambah porsi langsung.
- Pemeriksaan: klaim penulis, belum diperiksa.

**38. L3.OPS56 (M2_BARU, M2_KOSONG, SEWA_EFEKTIF, TARIF_TAGIH)** (bagian M2_BARU SUDAH TERCATAT (CELAH-REGISTRY OPS-56 no. 2); perataan dan luas kosong BARU)
- Perpanjangan ikut dihitung sebagai perjanjian baru untuk jaminan dan komisi. Perataan bulan bebas tidak tersambung ke tagihan, selisih sewa dihitung sebelum potongan, dan luas kosong lebih dari sebulan jatuh di satu bulan.
- Sumber: OPS-56. Ikut kena: tidak ada.
- Dampak: tidak dihitung.
- Mengubah: laporan keuangan. Usul: perbaiki: pisahkan luas perpanjangan dan tautkan bulan bebas.
- Pemeriksaan: klaim penulis, belum diperiksa.

**39. L2.IF.PPH_FINAL_BEBAN** (SUDAH TERCATAT (CELAH-REGISTRY OPS-56 no. 7))
- PPh final sewa tanah dan bangunan tidak punya baris; laba dikenai tarif umum.
- Sumber: OPS-56. Ikut kena: paket sewa properti lain.
- Dampak: tidak dihitung.
- Mengubah: laporan keuangan. Usul: blok baru yang netral bila tidak diisi.
- Pemeriksaan: klaim penulis; perlakuan pajak belum diperiksa ke peraturan.

**40. L2.E5.TAMBAH_PROVISI dan akresi (penutupan, pengembalian kapal)** (BARU)
- Dasar penyisihan berbeda dari dasar penyusutan aset. Penyebutnya isian tetap, tidak dikurangi saldo provisi, dan estimasi nilai kini diakresi lagi. Pekerjaan penutupan dianggap tunai penuh.
- Sumber: OPS-62, 79. Ikut kena: OPS-75 dan paket E5 berprovisi.
- Dampak: tidak dihitung.
- Mengubah: laporan keuangan (kebijakan akuntansi). Usul: biarkan dan catat sebagai kebijakan; tambah cek saldo lawan estimasi.
- Pemeriksaan: klaim penulis, belum diperiksa.

**41. L3.OPS49 klaim, L2.E5 hari rawat** (BARU)
- Klaim tertunda dikurangkan permanen dari pendapatan, dan hari rawat seluruhnya diakui di bulan admisi.
- Sumber: OPS-49. Ikut kena: OPS-58 (tagihan sengketa tanpa jalur pemulihan).
- Dampak: tidak dihitung.
- Mengubah: laporan keuangan. Usul: blok baru yang netral bila tidak diisi: pemulihan klaim.
- Pemeriksaan: klaim penulis, belum diperiksa.

**42. L3.OPS58 asuransi, L1.12.PREPAID_BAYAR** (BARU)
- Premi asuransi rig menjadi beban tunai di engine walau labelnya diamortisasi; bisa ganda dengan biaya dibayar di muka.
- Sumber: OPS-58. Ikut kena: tidak ada.
- Dampak: tidak dihitung; laten.
- Mengubah: laporan keuangan bila diisi di dua tempat. Usul: biarkan dan catat sebagai kebijakan.
- Pemeriksaan: klaim penulis, belum diperiksa.

**43. L2.E12, L1.14.PIUTANG (cara setor platform)** (BARU)
- Piutang platform dicatat bruto dan komisi terpisah; biaya layanan tidak dibalik saat batal; piutang jasa pemenuhan dan dompet tidak dipisah dari kas.
- Sumber: OPS-33, 70. Ikut kena: OPS-67, OPS-73.
- Dampak: saldo dompet OPS-70 1.600 sampai 2.200 di kas biasa (penyajian); lainnya tidak dihitung.
- Mengubah: laporan keuangan (kas, modal kerja). Usul: biarkan dan catat sebagai kebijakan; perlu fakta kontrak.
- Pemeriksaan: klaim penulis, belum diperiksa.

**44. L2.E5.SALDO_PIUT_KOMP, L2.E5.SALDO_PIUT_KONS** (BARU)
- Piutang kompensasi dan piutang konsesi tidak punya cadangan kerugian.
- Sumber: OPS-75. Ikut kena: OPS-79 (piutang kompensasi 2.464 di Maret), PRD-77.
- Dampak: tidak dihitung.
- Mengubah: laporan keuangan. Usul: blok baru yang netral bila tidak diisi.
- Pemeriksaan: klaim penulis, belum diperiksa.

**45. L3.OPS70.TARIF_ANGKUT_E1** (SUDAH TERCATAT (CELAH-REGISTRY OPS-70 no. 2))
- Tarif kurir dikalikan unit, padahal catatannya per paket.
- Sumber: OPS-70. Ikut kena: OPS-31 dan paket E1 yang mengisi tarif per paket.
- Dampak: nol di masukan ini; 1,6 dan 1,3 kali bila diisi per paket.
- Mengubah: laporan keuangan bila salah isi. Usul: perbaiki catatan registry.
- Pemeriksaan: klaim penulis, belum diperiksa.

**46. L2.E2.BELI_UNIT, L2.E1.VOL_JUAL** (BARU)
- Pemenuhan gudang di bawah 100% tidak mengurangi pembelian dapur.
- Sumber: OPS-33. Ikut kena: tidak ada.
- Dampak: nol; laten.
- Mengubah: laporan keuangan bila pemenuhan di bawah 100%. Usul: perbaiki: tautkan pembelian ke kiriman gudang.
- Pemeriksaan: terperiksa: kg kiriman sama dengan kg dibeli di ketiga bulan.

**47. L2.E6.VOL_BP, L3.OPS49.GAP_TARIF (skenario)** (skenario volume SUDAH TERCATAT (CELAH-REGISTRY OPS-42 no. 2); selisih klaim BARU)
- Skenario volume dikalikan dua kali di armada, dan selisih klaim tidak ikut skenario harga.
- Sumber: OPS-62, 49. Ikut kena: OPS-39, OPS-42.
- Dampak: nol; laten.
- Mengubah: laporan keuangan bila skenario diisi. Usul: perbaiki.
- Pemeriksaan: klaim penulis, belum diperiksa.

**48. L2.E5.JAM_ALAT_UNIT, SISA_LALIN, SIKLUS_BULAN, L3.OPS52.BIAYA_REKRUT_ORANG, L3.OPS53.POTONGAN_KPI_PCT** (BARU)
- Isian mudah salah tanpa peringatan: satuan jam per hari dikalikan ton; angka nol menjadi galat; biaya rekrutmen dan potongan KPI hilang diam-diam bila pembaginya nol.
- Sumber: OPS-62, 75, 52, 53. Ikut kena: paket yang memakai baris sama.
- Dampak: nol; laten.
- Mengubah: laporan keuangan bila salah isi. Usul: tambah cek dan perbaiki label satuan.
- Pemeriksaan: klaim penulis, belum diperiksa.

### (b) Hanya akun TB

**49. L2.E5.PAKAI_RP, BIAYA_BAHAN_T, BIAYA_BAHAN_Q; L2.E8.PAKAI_RP, BIAYA_BAHAN** (BARU)
- Pemakaian bahan hanya berakun persediaan; tidak ada akun beban. Jumlah akun laba rugi meleset dari laba sebesar bahan. E6 dan E7 tidak kena.
- Sumber: OPS-49, 51, 62, 79. Ikut kena: semua paket E5 dan E8 berbahan, termasuk OPS-33, 43, 48, 55, 56, 58, 75 (E5) dan OPS-50, 52, 53, 63, 68 (E8). OPS-40, 54, 69, 74, 76, PRD-72 menurut registry; belum diperiksa angkanya.
- Dampak: lihat tabel pembuktian (i); terbesar OPS-58 5.420,0 / 3.369,7 / 5.704,2 per bulan.
- Mengubah: hanya akun TB. Usul: perbaiki: beri akun beban pada beban bahan (penulis OPS-79 mengusulkan HPP_Q dan BIAYA_BAHAN_T; pengumpul menilai BIAYA_BAHAN_T dan BIAYA_BAHAN_Q lebih aman karena HPP_Q juga memuat energi yang sudah berakun).
- Pemeriksaan: terperiksa dari keluaran mesin, tabel (i).

**50. L2.E5.BUNGA_KAPITAL** (BARU)
- Bertipe MEMO tanpa akun, sehingga BUNGA_BANK di TB tetap bruto.
- Sumber: OPS-75. Ikut kena: PRD-77 bila dipakai.
- Dampak: 2.533,3 / 2.612,7 / 2.761,9.
- Mengubah: hanya akun TB. Usul: perbaiki: akun kapitalisasi yang mengurangi beban bunga.
- Pemeriksaan: terperiksa: sisa selisih akun laba rugi setelah bahan persis angka ini.

**51. L2.E8.BENCH, L2.E<n>.IDLE, L2.E2 (akun HPP)** (BARU)
- Beban tenaga menganggur, beban kapasitas menganggur, dan HPP engine berbahan baku dicatat lagi di akunnya sendiri walau upah, overhead, dan penyusutannya sudah ada di akun sifat.
- Sumber: temuan pengumpul; kebijakan OPS-50, OPS-52, dan OPS-75 menggambarkannya. Ikut kena: semua paket E8 (BENCH), semua engine (IDLE), paket E2 (OPS-33).
- Dampak: BENCH: OPS-49 373,8 / 446,9 / 351,2; OPS-63 289,0 / 673,6 / 341,1; OPS-68 300,1 / 498,5 / 175,6; OPS-53 96,3 / 267,0 / 102,0; OPS-50 78,9 / 128,5 / 19,8; OPS-52 58,1 / 148,5 / 66,8. HPP OPS-33: 315,5 / 310,4 / 338,9.
- Mengubah: hanya akun TB. Usul: perbaiki: akun lawan penyerapan biaya, atau jadikan memo.
- Pemeriksaan: terperiksa dari keluaran mesin; OPS-33: akun HPP 1.029,220 - kiriman internal 322,091 - bahan 391,662 = 315,467.

**52. L2.E8.KAPITAL_PENGEMBANGAN, L2.E7.KAPITAL_PENGEMBANGAN** (BARU)
- Biaya SDM yang dikapitalisasi menambah aset tetapi tidak mengurangi akun beban gaji.
- Sumber: temuan pengumpul; kebijakan OPS-52 menggambarkannya. Ikut kena: OPS-50, 52, 53, 63, PRD-60.
- Dampak: OPS-63 52,3 / 52,3 / 52,3; OPS-50 21,9 / 29,2 / 14,6; OPS-52 14,6 / 14,6 / 0; OPS-53 7,3 / 7,3 / 11,7; PRD-60 91,6 tiap bulan.
- Mengubah: hanya akun TB. Usul: perbaiki: akun kontra beban kapitalisasi.
- Pemeriksaan: terperiksa dari keluaran mesin.

**53. L3.OPS63.BIAYA_PERBAIKAN_E7** (BARU di kedua berkas rujukan (sudah ditulis penulis PRD-60))
- Berakun Provisi garansi produk (K18_PROVISI_GARANSI), padahal pemakaiannya sudah mengurangi L2.E7.PROVISI_PEML. Akunnya tanpa lawan dan TB tidak seimbang.
- Sumber: OPS-63. Ikut kena: PRD-60 (L3.PRD60.BIAYA_PERBAIKAN_GARANSI).
- Dampak: OPS-63 0 / 0 / -15; PRD-60 kumulatif 0 / -40 / -95.
- Mengubah: hanya akun TB. Usul: perbaiki: kosongkan akun baris itu atau samakan dengan akun engine; satu sel kunci OPS-63 berubah.
- Pemeriksaan: terperiksa dari keluaran mesin, pembuktian (ii).

**54. L1.16.CEK_TB** (BARU)
- Cek hanya membaca angka buku besar aktual, jadi selalu nol di bulan rencana dan tidak menangkap TB yang tidak seimbang.
- Sumber: temuan pengumpul saat memeriksa OPS-63. Ikut kena: semua paket.
- Dampak: tidak ada.
- Mengubah: hanya akun TB. Usul: tambah cek jumlah akun neraca dan cek akun laba rugi lawan laba di bulan rencana.
- Pemeriksaan: terperiksa: CEK_TB nol di OPS-63 dan PRD-60 walau TB menyimpang -15 dan -95.

**55. tb_rekon (K17_HAK_KONSESI, K17_UTANG_KONTRAKTOR)** (BARU)
- Dua akun itu tidak muncul di rekonsiliasi arus lawan saldo, jadi mutasinya tidak terjaga.
- Sumber: OPS-75. Ikut kena: paket E5 berkonsesi.
- Dampak: tidak ada.
- Mengubah: hanya akun TB. Usul: tambah ke rekonsiliasi atau catat sebagai batas.
- Pemeriksaan: klaim penulis, belum diperiksa.

**56. L2.E7 akun pendapatan** (SUDAH TERCATAT (CELAH-REGISTRY OPS-63))
- Pendapatan proyek jasa TI memakai akun bernama jasa konstruksi.
- Sumber: OPS-63. Ikut kena: paket E7 bukan konstruksi.
- Dampak: tidak ada.
- Mengubah: hanya nama akun TB. Usul: perbaiki nama akun.
- Pemeriksaan: klaim penulis, belum diperiksa.

### (c) Hanya memo, pos rinci, atau pembagian beban per lini

**57. L1 PORSI_BERSAMA; L1.9.UPAH_HARIAN; L1.9.HC** (SUDAH TERCATAT (CELAH-REGISTRY OPS-49 no. 2 dan 3, OPS-62 no. 3))
- Satu porsi dipakai untuk semua biaya bersama, upah variabel engine dicampur lalu dibagi, dan orang langsung tidak dibagi per engine. Total benar, laba per engine tidak.
- Sumber: OPS-49, 62, 63, 68, 70, 79. Ikut kena: semua paket multi-engine.
- Dampak: OPS-49 jasa visite 177,6 / 126,2 / 214,6 dipikul E8; OPS-62 armada 312 penyusutan fasilitas di Januari; OPS-63 20,5 / 19,4 / 22,6; OPS-68 20,4 / 33,2 / 33,2.
- Mengubah: hanya memo atau pembagian per lini. Usul: blok baru yang netral bila tidak diisi: porsi per jenis biaya dan per orang.
- Pemeriksaan: klaim penulis, belum diperiksa.

**58. L2.E5 IDLE atas pool berbasis luas** (SUDAH TERCATAT (CELAH-REGISTRY OPS-58 no. 1))
- Biaya mobilisasi dan akomodasi tampil sebagai kapasitas menganggur karena luasnya kosong.
- Sumber: OPS-58. Ikut kena: tidak ada.
- Dampak: 732,9 / (tidak dirinci) / 789,4; jumlah IDLE Februari 1.150,2.
- Mengubah: hanya memo atau pembagian per lini. Usul: isi luas atau ganti basis.
- Pemeriksaan: klaim penulis, belum diperiksa.

**59. L2.E8.TERSERAP_PCT (JAM_LEMBUR)** (SUDAH TERCATAT (CELAH-REGISTRY OPS-52 no. 3))
- Jam lembur menambah penyebut tetapi bukan jam dibutuhkan, sehingga beban tenaga menganggur naik. Beban pokok total tetap.
- Sumber: OPS-50, 52, 53, 68. Ikut kena: OPS-54, dan semua paket E8 berlembur.
- Dampak: kelebihan BENCH: OPS-52 46,4 / 42,3 / 52,5; OPS-53 29,5 / 6,2 / 43,1; OPS-68 23,8 / 21,1 / 26,8.
- Mengubah: hanya memo atau pembagian per lini. Usul: perbaiki: keluarkan lembur dari penyebut.
- Pemeriksaan: klaim penulis, belum diperiksa.

**60. L2.E8.ALOKASI (jam alat dijumlah lurus)** (BARU)
- Jam alat yang berbeda dijumlah lurus, sehingga penyusutan gedung dan kendaraan jatuh ke lini yang salah.
- Sumber: OPS-50, 52, 53, 63. Ikut kena: paket E8 dengan beberapa alat.
- Dampak: OPS-52 satu lini menyerap 54,0 dari 57,3 di Februari; OPS-53 20,6 / 23,9 / 36,6 ke pekerjaan tambahan.
- Mengubah: hanya memo atau pembagian per lini. Usul: blok baru yang netral bila tidak diisi: bobot alat.
- Pemeriksaan: klaim penulis, belum diperiksa.

**61. L2.E5.OKUPANSI_TOTAL, basis pool, HPP_Q** (SUDAH TERCATAT (CELAH-REGISTRY OPS-43 no. 6 dan 7, OPS-48 no. 9); honor pelatih ke asrama (OPS-51) BARU)
- Satuan waktu yang berbeda dijumlah lurus, dan layanan tambahan tidak memikul upah maupun overhead. Faktor serap dan margin per lini menyesatkan.
- Sumber: OPS-43, 48, 51, 55, 56, 58, 75. Ikut kena: semua paket E5 bertipe campuran.
- Dampak: OPS-43 IDLE Maret 47,6 dan penyusutan dermaga 60 per bulan jatuh ke alat.
- Mengubah: hanya memo atau pembagian per lini. Usul: blok baru yang netral bila tidak diisi: bobot tipe.
- Pemeriksaan: klaim penulis, belum diperiksa.

**62. Pool listrik, air, kendaraan, suku cadang** (SUDAH TERCATAT untuk OPS-55 (no. 5); BARU untuk OPS-48, 50, 75)
- Biaya yang sama punya dua atau tiga jalur (per satuan dan pool); tumpang tindihnya bergantung pada isian.
- Sumber: OPS-43, 48, 50, 55, 75. Ikut kena: paket E5 dan E8 lain.
- Dampak: tidak dihitung; OPS-50 perjalanan 94,2 / 76,8 / 108,7 di samping pool 51,7 / 47,0 / 55,9.
- Mengubah: hanya memo atau pembagian per lini. Usul: biarkan dan catat sebagai kebijakan pengisian.
- Pemeriksaan: klaim penulis, belum diperiksa.

**63. L3.OPS33.FOOD_COST_AKTUAL, FOOD_COST_TEORETIS** (BARU)
- Biaya aktual hanya memuat bahan gudang, sedangkan teoretis memuat kelima bahan, jadi selisihnya tidak menunjukkan pemborosan.
- Sumber: OPS-33. Ikut kena: tidak ada.
- Dampak: selisih -48,0 / -42,5 / -66,7 (terperiksa).
- Mengubah: hanya memo atau pembagian per lini. Usul: perbaiki cakupan memo.
- Pemeriksaan: terperiksa dari keluaran mesin.

**64. L3.OPS33.BEBAN_SEWA dan memo dapur** (BARU)
- Sewa outlet kedua yang belum buka masuk biaya menu; memo sewa tidak memuatnya. Biaya per kg dibagi porsi, dan utilisasi dapur hanya dari jam alat.
- Sumber: OPS-33. Ikut kena: tidak ada.
- Dampak: 21,4 di Maret.
- Mengubah: hanya memo atau pembagian per lini. Usul: biarkan dan catat; perbaiki label memo.
- Pemeriksaan: klaim penulis, belum diperiksa.

**65. L3.OPS51.F_GURU, BIAYA_GURU_KURSI; L3.OPS58.F_CREW** (BARU)
- Upah borongan atau harian dijumlah lagi di atas UPAH_T yang sudah memuatnya.
- Sumber: OPS-51, 58. Ikut kena: tidak ada.
- Dampak: OPS-51 Januari 14,4; OPS-58 nol (laten).
- Mengubah: hanya memo atau pembagian per lini. Usul: perbaiki memo.
- Pemeriksaan: klaim penulis, belum diperiksa.

**66. L3.OPS49.JASA_MEDIS_TOTAL, MARGIN_LAYANAN, BEBAN_OBAT_BMHP, PERSEDIAAN_OBAT** (bahan obat SUDAH TERCATAT (CELAH-REGISTRY OPS-49 no. 4); lainnya BARU)
- Dasar indeks tercampur, beban menganggur tidak masuk margin, dan bahan E5 tidak ikut.
- Sumber: OPS-49. Ikut kena: tidak ada.
- Dampak: jasa medis kurang 0 / 8,8 / 15,0; bahan E5 590,3 tidak ikut di Januari.
- Mengubah: hanya memo atau pembagian per lini. Usul: perbaiki memo.
- Pemeriksaan: klaim penulis, belum diperiksa.

**67. L3 yang menjumlah huruf dimensi dua engine** (SUDAH TERCATAT (CELAH-REGISTRY OPS-70))
- Baris memo hanya memuat satu engine.
- Sumber: OPS-68, 70. Ikut kena: semua paket multi-engine.
- Dampak: tidak dihitung.
- Mengubah: hanya memo atau pembagian per lini. Usul: perbaiki pengikatan lingkup di lapis khusus.
- Pemeriksaan: klaim penulis, belum diperiksa.

**68. Pos per satuan (BIAYA_PER_TON, MARGIN_PENGUNJUNG, BIAYA_OPS_GEDUNG, PDPT_PER_TON, PEML_RUTIN_LAJUR)** (OPS-55 SUDAH TERCATAT (no. 8); lainnya BARU)
- Pembilang dan pembagi tidak selingkup: beban menganggur, komisi, asuransi, atau potongan tidak ikut.
- Sumber: OPS-43, 55, 56, 62, 75. Ikut kena: tidak ada.
- Dampak: OPS-62 Januari pendapatan 7.483,0 lawan 7.282,0.
- Mengubah: hanya memo atau pembagian per lini. Usul: perbaiki memo atau beri catatan.
- Pemeriksaan: klaim penulis, belum diperiksa.

**69. Label pos fungsi (F_GEDUNG, F_ASET_RIG, F_ASET_SEL, F_PROPERTI, F_BEBAN_KEGIATAN, F_LAIN)** (F_ASET_SEL dan F_PROPERTI SUDAH TERCATAT; F_GEDUNG, F_ASET_RIG, F_BEBAN_KEGIATAN, F_LAIN BARU)
- Isi baris lebih luas atau lebih sempit daripada labelnya.
- Sumber: OPS-48, 51, 56, 58, 62. Ikut kena: tidak ada.
- Dampak: tidak dihitung.
- Mengubah: hanya memo atau pembagian per lini. Usul: perbaiki label atau saringan.
- Pemeriksaan: klaim penulis, belum diperiksa.

**70. Cek dan rasio memo (CEK_JADWAL_KAPASITAS, POIN_BEREDAR_MODEL, docking per perjalanan, CEK_FEE, CEK_MARGIN_LOKASI, CEK_KONTRAK_CUKUP, KETERSEDIAAN_TEKNIS, HARI_PIUTANG)** (SUDAH TERCATAT (CELAH-REGISTRY paket masing-masing))
- Satuan dicampur, saldo tidak bergulir, atau cek memang tidak pernah nol.
- Sumber: OPS-52, 53, 58, 62, 79. Ikut kena: tidak ada.
- Dampak: OPS-79 docking 326,7 dihitung dua kali di rincian Januari.
- Mengubah: hanya memo atau pembagian per lini. Usul: perbaiki memo; ubah tipe cek yang tidak dimaksudkan nol.
- Pemeriksaan: klaim penulis, belum diperiksa.

**71. L2.E5.PUTARAN dari hari jual** (BARU)
- Hari tutup saling meniadakan, jadi isian hari tutup asrama tidak berpengaruh.
- Sumber: OPS-51. Ikut kena: paket yang menurunkan putaran dari hari jual.
- Dampak: tidak ada.
- Mengubah: hanya memo atau pembagian per lini. Usul: perbaiki.
- Pemeriksaan: klaim penulis, belum diperiksa.

**72. L3.OPS53.JAM_UNIT_LOKASI dan jam pos kosong** (SUDAH TERCATAT (CELAH-REGISTRY OPS-53 no. 2 dan 5))
- Pos 24 jam dihitung dengan hari kerja, dan jam pos kosong tidak mengurangi jam.
- Sumber: OPS-53. Ikut kena: tidak ada.
- Dampak: jam Januari 7.956, seharusnya 9.486.
- Mengubah: hanya memo atau pembagian per lini. Usul: blok baru yang netral bila tidak diisi: pilihan hari kalender.
- Pemeriksaan: klaim penulis, belum diperiksa.

**73. L2.E8.UTIL_TOTAL, JAM_TERSEDIA, upah pengganti** (SUDAH TERCATAT (CELAH-REGISTRY OPS-52 no. 2 dan 4); upah pengganti BARU)
- Faktor serap tidak pernah di bawah 1 karena pengganti dihitung dari kebutuhan; upah pengganti ikut dikalikan porsi terserap; jam per shift lini tidak masuk kapasitas.
- Sumber: OPS-52. Ikut kena: OPS-68 (jam tersedia E12 tanpa hari absen).
- Dampak: tidak dihitung.
- Mengubah: hanya memo atau pembagian per lini. Usul: perbaiki.
- Pemeriksaan: klaim penulis, belum diperiksa.

**74. L3.OPS43.F_TKBM; L3.OPS56.REVERSION** (BARU)
- F_TKBM membagi tanpa penjaga, dan pasangan yang tidak hidup di REVERSION tampil -100%.
- Sumber: OPS-43, 56. Ikut kena: tidak ada.
- Dampak: tidak ada.
- Mengubah: hanya memo atau pembagian per lini. Usul: perbaiki memo.
- Pemeriksaan: klaim penulis, belum diperiksa.

**75. L2.E12 basis unit; L2.E8 basis volume** (OPS-53 SUDAH TERCATAT (no. 3); OPS-63 dan OPS-68 BARU)
- Slot, tayang, titik, jam, dan unit dijumlah dalam satu basis pool.
- Sumber: OPS-53, 63, 68. Ikut kena: OPS-67, OPS-73.
- Dampak: OPS-68 satu kanal menerima sekitar 99% pool.
- Mengubah: hanya memo atau pembagian per lini. Usul: blok baru yang netral bila tidak diisi: bobot satuan.
- Pemeriksaan: klaim penulis, belum diperiksa.

## 4. Pembuktian klaim khusus

### (i) Biaya bahan tanpa akun beban

Uji: jumlah akun pendapatan dan beban di `tb_akhir.csv` (debit positif, tanpa akun IDLE) ditambah laba bersih kumulatif seharusnya nol. Nilai negatif berarti beban di TB kurang. IDLE dikeluarkan karena isinya sudah ada di akun sifat.

| Paket | Selisih kumulatif | Bahan E5 dan E8 kumulatif | Penjelasan lain kumulatif | Sisa |
|---|---|---|---|---|
| OPS-79 | -191,552 / -328,210 / -540,686 | 191,552 / 328,210 / 540,686 | tidak ada | 0,000 / 0,000 / 0,000 |
| OPS-62 | -434,804 / -777,522 / -1.258,803 | 434,804 / 777,522 / 1.258,803 | tidak ada | 0,000 / 0,000 / 0,000 |
| OPS-43 | -186,667 / -388,333 / -533,581 | 186,667 / 388,333 / 533,581 | tidak ada | 0,000 / 0,000 / 0,000 |
| OPS-48 | -379,500 / -640,813 / -1.150,240 | 379,500 / 640,813 / 1.150,240 | tidak ada | 0,000 / 0,000 / 0,000 |
| OPS-51 | -181,080 / -331,923 / -483,717 | 181,080 / 331,923 / 483,717 | tidak ada | 0,000 / 0,000 / 0,000 |
| OPS-55 | -751,440 / -1.064,540 / -1.610,915 | 751,440 / 1.064,540 / 1.610,915 | tidak ada | 0,000 / 0,000 / 0,000 |
| OPS-56 | -179,308 / -321,647 / -494,851 | 179,308 / 321,647 / 494,851 | tidak ada | 0,000 / 0,000 / 0,000 |
| OPS-58 | -5.419,977 / -8.789,632 / -14.493,830 | 5.419,977 / 8.789,632 / 14.493,830 | tidak ada | 0,000 / 0,000 / 0,000 |
| OPS-75 | 2.196,433 / 4.560,252 / 6.987,170 | 336,900 / 585,750 / 920,751 | bunga dikapitalisasi: 2.533,333 / 5.146,002 / 7.907,921 | 0,000 / 0,000 / 0,000 |
| OPS-33 | 308,746 / 613,210 / 944,729 | 6,720 / 12,645 / 20,055 | konversi dapur di akun HPP: 315,466 / 625,855 / 964,784 | 0,000 / 0,000 / 0,000 |
| OPS-49 | -2.184,769 / -3.701,364 / -6.280,548 | 2.558,532 / 4.522,016 / 7.452,351 | BENCH: 373,762 / 820,652 / 1.171,803 | 0,000 / 0,000 / 0,000 |
| OPS-50 | -171,565 / -237,064 / -515,463 | 272,336 / 495,532 / 808,316 | BENCH, kapitalisasi pengembangan: 100,771 / 258,468 / 292,853 | 0,000 / 0,000 / 0,000 |
| OPS-52 | 56,119 / 202,841 / 237,609 | 16,572 / 32,917 / 64,950 | BENCH, kapitalisasi pengembangan: 72,691 / 235,758 / 302,559 | 0,000 / 0,000 / 0,000 |
| OPS-53 | -5,695 / 182,136 / 179,454 | 109,257 / 195,682 / 312,025 | BENCH, kapitalisasi pengembangan: 103,562 / 377,818 / 491,479 | 0,000 / 0,000 / 0,000 |
| OPS-63 | -1.034,636 / -1.168,267 / -2.575,526 | 1.375,858 / 2.235,372 / 4.036,025 | BENCH, kapitalisasi pengembangan: 341,222 / 1.067,106 / 1.460,499 | 0,000 / 0,000 / 0,000 |
| OPS-68 | 95,898 / 481,880 / 417,353 | 204,216 / 316,721 / 556,812 | BENCH: 300,114 / 798,601 / 974,165 | 0,000 / 0,000 / 0,000 |
| OPS-70 | 0,000 / 0,000 / 0,000 | 0,000 / 0,000 / 0,000 | tidak ada | 0,000 / 0,000 / 0,000 |

Hasil: di paket E5 tanpa penjelasan lain, selisihnya sama persis dengan bahan E5 (OPS-79: 191,552 / 328,210 / 540,686; OPS-62: 434,804 / 777,522 / 1.258,803). Di paket E8 bahan juga tidak berakun beban, tetapi tertutup sebagian oleh BENCH dan kapitalisasi yang tercatat ganda. OPS-70 tidak memuat E5 atau E8 dan selisihnya nol. Laba, neraca, dan arus kas laporan tidak terpengaruh; neraca di TB tetap seimbang karena SALDO_LABA memakai laba laporan.

### (ii) Akun provisi garansi OPS-63

- `K18_PROVISI_GARANSI` = 0 / 0 / -15.000.000, sama dengan `L3.OPS63.BIAYA_PERBAIKAN_E7` Maret 15.000.000.
- Jumlah seluruh akun neraca di TB = 0 / 0 / -15 juta; di 16 paket lain nol.
- `L2.E7.PROVISI_PEML` (32,174 / 46,842 / 52,015) sudah dikurangi perbaikan itu lewat rumusnya, jadi akun garansi tidak punya lawan.
- `L1.15.CEK_NERACA` nol (laporan benar) dan `L1.16.CEK_TB` nol, karena cek TB hanya membaca angka buku besar aktual.
- PRD-60 punya cacat yang sama: 0 / -40 / -95.

## 5. Koreksi OPS-33: penjualan internal gudang ke dapur

Terperiksa dari keluaran mesin; penulis OPS-33 benar.

- Penjualan internal tidak nol: `L2.IF.PDPT_INTERNAL` = `L2.E1.IF_PDPT_INTERNAL` = 322,091 / 287,838 / 349,637. Pembelian dapur atas tiga bahan dari gudang sama besar.
- Satuannya sama (kg): kiriman gudang 6.149,7 / 5.418,4 / 6.511,7 dan bahan dibeli dapur 6.149,7 / 5.418,4 / 6.511,7.
- Yang nol hanya cek memo `L3.OPS33.CEK_TRANSFER_RP` dan `L3.OPS33.CEK_BAHAN_KELUAR_MASUK`, karena kedua sisinya sama. Cek lapis khusus lain di paket itu tidak nol.
- Yang juga nol, dan wajar: penjualan internal dari dapur (`L2.E2.IF_PDPT_INTERNAL`) dan ruang makan (`L2.E5.IF_PDPT_INTERNAL`), serta harga transfer susu dan kemasan yang dibeli dari luar.
- Tidak ada baris SERAH atau TERIMA antar-engine di registry paket ini.

## 6. Batas

- Butir bertanda "klaim penulis" tidak dihitung ulang. Kolom "ikut kena" di luar 17 paket diturunkan dari kesamaan engine, bukan dari pemeriksaan angka, kecuali PRD-60.
- Status ditentukan dengan pencarian kata kunci di dua berkas rujukan; padanan dengan istilah lain bisa terlewat.
- Perlakuan pajak dan standar akuntansi tidak diperiksa ke peraturan.
