# Celah registry gelombang 9a: temuan dari catatan 19 penulis kebijakan

## Ringkasan
- 76 butir sesudah digabung: 57 menyentuh laporan keuangan (termasuk penyajian, dampak kecil, dan yang laten), 3 hanya akun TB, 16 hanya memo, pos rinci, atau laten.
- Status menurut `CELAH-REGISTRY.md` dan `RUMUS-DICURIGAI.md`: 45 BARU (sebagian butir BARU memuat bagian yang sudah tercatat), 31 SUDAH TERCATAT.
- Lima dampak rupiah sebulan terbesar, semuanya terperiksa: (1) PPN lebih bayar di liabilitas, PRD-80 29.058 jt; (2) ambil-atau-bayar gas sebagai belanja modal, 18.065 jt; (3) bunga efektif di lain-lain, 14.515 jt; (4) PPN atas subsidi, 7.905 jt; (5) ton umpan menurut bobot nilai, 7.516 jt.
- Butir 1 sampai 3 soal penyajian; laba bersih tidak berubah. Yang menggeser laba atau beban pokok paling besar: butir 5, butir 7 (pelepasan kapal, 4.070 jt), dan butir 12 (indeks surut, sekitar 1.869 jt).
- Terhadap laba paketnya sendiri, kadar air PRD-13 berat: 148 jt pembelian lebih, laba Januari 203 jt.
- Neraca saldo PRD-60 terbukti tidak seimbang: 0 / −40 / −95 jt, tepat sebesar akun provisi garansi. OPS-63 kena hal yang sama (−15 jt Maret).
- PRD-80 berskala jauh lebih besar dari paket lain, jadi urutan rupiah condong ke paket itu.
- Semua usul berstatus usulan. Tidak ada registry, masukan, kebijakan, kunci, atau mesin yang diubah atau dijalankan.

Cara baca bukti: "terperiksa dari keluaran mesin" berarti angka dibaca dari `/tmp/s7/f`; "dihitung pengumpul dari keluaran mesin" berarti rumus pembanding disusun pengumpul dari angka keluaran, bukan simulasi mesin; "klaim penulis, belum diperiksa" berarti disalin dari catatan. Angka rekaan; jt = juta rupiah, M = miliar rupiah.

## A. Mengubah angka laporan keuangan (dari dampak rupiah sebulan terbesar; yang tidak terhitung atau laten di akhir)

### 1. Pajak lebih bayar tersaji sebagai liabilitas negatif
- Letak: Lapis umum; `L1.13.SALDO_PPN`, `L1.13.UTANG_PPH`, `L1.15.MK_LIAB`
- Uraian: PPN lebih bayar dan utang PPh negatif tetap di liabilitas modal kerja, tidak dipindah ke aset "pajak dibayar di muka". Laba dan ekuitas tidak berubah; jumlah aset dan liabilitas kurang saji sama besar.
- Paket sumber: PRD-13, OPS-27, OPS-39. Ikut kena: semua paket (lapis umum); di gelombang ini paling besar PRD-80
- Dampak per bulan (Jan / Feb / Mar): PRD-80 PPN −29.058 jt Feb, −1.635 jt Mar; OPS-39 −363 / −696 / −1.113 jt; OPS-27 utang PPh Mar −10,5 jt (angka penulis)
- Mengubah: laporan keuangan (penyajian). Status: SUDAH TERCATAT (RUMUS-DICURIGAI, keputusan lain, dari PRD-07)
- Usul (usulan): perbaiki di penyajian: bagian negatif dipindah ke aset lewat MAKS, tanpa mengubah laba
- Bukti: terperiksa dari keluaran mesin

### 2. Pembayaran gas ambil-atau-bayar diperlakukan sebagai belanja modal
- Letak: E3; `L3.PRD80.CAPEX_TOTAL`, `L3.PRD80.DEPLESI_TOTAL`, `L2.E3.IF_CAPEX_LAIN`, `L2.E3.IF_DASAR_PPN_MASUKAN`
- Uraian: Seluruh pembayaran, termasuk bagian yang langsung hangus, masuk arus kas investasi dan dasar PPN masukan. Bagian hangus dan amortisasinya masuk penyusutan total, jadi EBITDA lebih tinggi.
- Paket sumber: PRD-80. Ikut kena: paket E3 lain hanya bila mengisi `L2.E3.CAPEX_ASET_LAIN` dengan hal serupa; PRD-77 memakai jalur lain (beban royalti)
- Dampak per bulan (Jan / Feb / Mar): Feb: 18.065 jt salah tempat di arus kas; PPN masukan 1.788 jt; EBITDA lebih tinggi 3.613 jt (hangus Feb), 500 jt (Jan), 2.587 jt (Mar)
- Mengubah: laporan keuangan (arus kas, PPN, EBITDA; laba bersih tidak). Status: BARU (`CELAH-REGISTRY.md` PRD-80 no. 3 hanya mencatat gas bakar tidak ikut memenuhi minimum)
- Usul (usulan): perbaiki: jalur aset operasi lain untuk hak ambil-atau-bayar, bagian hangus langsung ke beban umpan
- Bukti: terperiksa dari keluaran mesin: `BAYAR_TOP` Feb 18.065.108.727, `HANGUS_TOP` 3.613.021.745, `L1.15.AK_INVESTASI` Feb −138.065.108.727

### 3. Bunga efektif aset keuangan disajikan di pendapatan (beban) lain-lain
- Letak: E5; `L2.E5.BUNGA_EFEKTIF`, `L2.E5.BLOK_PL_LAIN`, `L2.E5.IF_PL_LAIN`
- Uraian: Bunga efektif masuk lain-lain dan ikut laba usaha, padahal nama akun TB-nya "Pendapatan keuangan". Laba bersih tidak berubah.
- Paket sumber: PRD-77. Ikut kena: paket E5 dengan model aset keuangan konsesi, a.l. OPS-75
- Dampak per bulan (Jan / Feb / Mar): 14.438 / 14.471 / 14.515 jt; `L1.15.EBIT` 18.570 / 15.193 / 19.438 jt, jadi sekitar 75% sampai 95% laba usaha
- Mengubah: laporan keuangan (penyajian). Status: BARU
- Usul (usulan): keputusan pemilik: pindah ke pendapatan usaha atau pendapatan keuangan, lalu samakan label akun
- Bukti: terperiksa dari keluaran mesin

### 4. Bagian subsidi di kanal pemerintah ikut kena PPN keluaran
- Letak: E3 dan lapis umum; `L3.PRD80.HARGA_PEM`, `L1.13.PPN_KELUARAN`, `L1.13.PORSI_KENA_PPN`
- Uraian: Harga kanal pemerintah = harga eceran tertinggi + klaim subsidi, dan porsi kena PPN hanya satu angka per kanal. Klaim subsidi tidak bisa dibedakan perlakuannya; piutang ikut memuat PPN itu.
- Paket sumber: PRD-80. Ikut kena: paket lain dengan pendapatan subsidi atau kompensasi di harga kanal (belum diperiksa)
- Dampak per bulan (Jan / Feb / Mar): PPN atas subsidi 7.905 / 4.307 / 6.863 jt
- Mengubah: laporan keuangan (utang PPN, piutang, kas; laba tidak). Status: BARU (satu DSO untuk dua bagian sudah tercatat, PRD-80 no. 4)
- Usul (usulan): blok baru yang netral: porsi harga kanal di luar dasar PPN dan hari tagih kedua; perlakuan pajaknya diputuskan pemilik
- Bukti: terperiksa dari keluaran mesin: `FSLI_19` 71.864.832.886 / 39.153.922.297 / 62.388.333.800 × 11%; total PPN keluaran 122.889 / 58.998 / 119.617 jt

### 5. Ton umpan fisik mengikuti bobot nilai jual
- Letak: E3; `L3.PRD80.BOBOT_RSV` ke resep umpan, `L2.E3.PAKAI_STD`
- Uraian: Bobot alokasi biaya gabungan dipakai juga sebagai pemakaian umpan per produk. Jumlah umpan hanya benar bila bauran produksi sama dengan bauran hasil; bila tidak, bahan terpakai dan persediaan bergeser.
- Paket sumber: PRD-80. Ikut kena: pola "bobot nilai sebagai resep" di paket biaya gabungan E3 lain (belum diperiksa)
- Dampak per bulan (Jan / Feb / Mar): umpan berlebih 838 ton Jan, kurang 22 ton Feb dan Mar: 7.516 / −200 / −202 jt pada `HARGA_RATA`
- Mengubah: laporan keuangan (beban pokok dan persediaan). Status: BARU
- Usul (usulan): perbaiki: pisahkan resep fisik dari bobot biaya, atau tambah cek jumlah umpan
- Bukti: terperiksa dari keluaran mesin: `INPUT_UNIT` × (`BOBOT_RSV` − 1) × `HARGA_RATA`; rekonstruksi pemakaian 89.399 ton Jan sama dengan `PAKAI_M`

### 6. Kerugian kredit ekspektasian aset keuangan tidak dibukukan
- Letak: E5; `L3.PRD77.F_KERUGIAN_KREDIT`
- Uraian: Cadangan atas aset keuangan konsesi hanya memo; cadangan lapis umum hanya untuk piutang usaha.
- Paket sumber: PRD-77. Ikut kena: paket E5 dengan aset keuangan konsesi
- Dampak per bulan (Jan / Feb / Mar): saldo cadangan 4.961 / 4.977 / 4.997 jt; beban bulanan hanya sekitar 15 sampai 20 jt, selebihnya saldo pembuka
- Mengubah: laporan keuangan (aset dan ekuitas) bila dibukukan. Status: BARU
- Usul (usulan): blok baru yang netral: persen cadangan aset keuangan, kosong berarti nol
- Bukti: terperiksa dari keluaran mesin (saldo memo)

### 7. Pelepasan unit kelolaan memakai rata-rata unit lama dan baru, dan penyusutan tidak turun sesudahnya
- Letak: E6; `L2.E6.BUKU_PER_UNIT`, `L2.E6.BUKU_LEPAS`, `L2.E6.PENY_UNIT_BUKA`, `L2.E6.PENY_UNIT_BARU`
- Uraian: Nilai buku unit yang dijual dirata-ratakan dengan unit yang baru dibeli. Cicilan penyusutan tetap memakai harga asal penuh sampai batas nilai buku, jadi unit terjual terus disusutkan.
- Paket sumber: OPS-38, OPS-37. Ikut kena: semua E6 dengan `UNIT_LEPAS_KELOLA`: OPS-62 juga (1 dari 18 unit, sekitar 5 jt per bulan)
- Dampak per bulan (Jan / Feb / Mar): OPS-38 Mar: rugi 2.870 jt; bila yang dijual kapal lama, nilai buku 21.600 jt dan hasilnya laba 1.200 jt, selisih 4.070 jt. Penyusutan berlebih: OPS-38 sekitar 200 jt, OPS-37 12,5 jt per bulan
- Mengubah: laporan keuangan (laba, aset tetap). Status: BARU di dua berkas pembanding; penulis OPS-38 menyebut bagian rata-rata ada di CATATAN-PAKET
- Usul (usulan): perbaiki: pelepasan per kelompok lama atau baru, dan cicilan dikalikan unit tersisa ÷ unit asal
- Bukti: terperiksa dari keluaran mesin: `BUKU_LEPAS` 25.670.370.370, `HASIL_LEPAS_UNIT` 22.800.000.000, `LABA_LEPAS` −2.870.370.370, penyusutan Mar tetap 588.888.889; saldo unit lama akhir Feb 43.200 jt untuk 2 unit. Unit mana yang dijual adalah anggapan pengumpul

### 8. Porsi olah ulang mengurangi pemakaian bahan baru
- Letak: E3; `L2.E3.REWORK_PCT`, `L2.E3.PAKAI_STD`; `L3.PRD80.REWORK_OFFSPEC`
- Uraian: Label engine memang "menggantikan bahan baru", tetapi baris lapis khusus berlabel porsi di luar spesifikasi yang diolah ulang. Bila maksudnya unit diproses dua kali, arahnya terbalik.
- Paket sumber: PRD-80. Ikut kena: paket yang mengisi baris sejenis (E2/E3): OPS-78, PRD-15, PRD-16, PRD-17, PRD-18, PRD-21, PRD-22, PRD-23, PRD-25, PRD-26
- Dampak per bulan (Jan / Feb / Mar): umpan berkurang 3.241 / 1.667 / 3.397 jt; bila arahnya terbalik selisihnya dua kali itu
- Mengubah: laporan keuangan (beban pokok, persediaan). Status: SUDAH TERCATAT (PRD-16 no. 6; sejenis di PRD-17, PRD-18); PRD-80 belum
- Usul (usulan): biarkan rumus, tegaskan arti isian; blok biaya kerja ulang yang netral bila diperlukan
- Bukti: dihitung pengumpul dari keluaran mesin

### 9. Utang usaha valas tidak direvaluasi
- Letak: Lapis umum; `L1.12.SELISIH_KURS`, `L1.14.UTANG_BAHAN`; memo `L3.PRD80.FSLI_17`
- Uraian: Selisih kurs lapis umum hanya mencakup kas, pinjaman, dan sewa. Pembelian memakai kurs bulan itu dan utang dihitung ulang dalam rupiah, sehingga rugi atau laba kurs utang tidak pernah tampak.
- Paket sumber: OPS-35, OPS-36, PRD-80, PRD-60 (harga saja). Ikut kena: semua paket dengan harga beli USD
- Dampak per bulan (Jan / Feb / Mar): PRD-80 3.354 / 2.365 / −1.515 jt; OPS-36 Feb 449 jt, Mar −155 jt; OPS-35 Feb 93 jt, Mar −49 jt (dua terakhir: utang awal bulan × perubahan kurs, seluruhnya dianggap valas)
- Mengubah: laporan keuangan (laba rugi selisih kurs, utang) bila dibukukan. Status: SUDAH TERCATAT (OPS-36 no. 3, OPS-35 no. 2); angka PRD-80 baru
- Usul (usulan): blok baru yang netral: porsi valas utang usaha, kosong berarti nol
- Bukti: terperiksa dari keluaran mesin: `FSLI_17` ada di memo, `L1.12.SELISIH_KURS` PRD-80 nol tiga bulan

### 10. Uang muka pembelian tidak melunasi utang pembelian
- Letak: E1; `L2.E1.UM_PRINSIPAL`, `L1.14.UTANG_BAHAN`
- Uraian: Tebusan dibayar di muka, tetapi utang bahan tetap dihitung dari seluruh pembelian. Di OPS-35 ada dua jalur uang muka (`L2.E1.UM_PRINSIPAL` dan `L1.14.UM_PEMASOK`) tanpa penjaga catat ganda.
- Paket sumber: OPS-42, OPS-35, OPS-28 (saldo diisi, tidak terkait pembelian). Ikut kena: semua E1 yang mengisi `UM_PRINSIPAL`, a.l. PRD-13
- Dampak per bulan (Jan / Feb / Mar): OPS-42 uang muka 2.800 / 2.350 / 3.140 jt berdampingan dengan utang 7.018 / 7.167 / 7.566 jt; aset dan liabilitas lebih saji paling banyak sebesar uang muka
- Mengubah: laporan keuangan (neraca, kas). Status: BARU
- Usul (usulan): blok baru yang netral: porsi pembelian yang dilunasi uang muka mengurangi dasar utang; tambah cek catat ganda
- Bukti: terperiksa dari keluaran mesin

### 11. Pembiayaan persediaan berada di arus kas operasi
- Letak: E1; `L2.E1.SALDO_PEMBIAYAAN`, `L2.E1.IF_LIAB_OPS_LAIN`
- Uraian: Utang pembiayaan stok yang berbunga masuk liabilitas modal kerja, sehingga penarikan dan pelunasannya menjadi arus kas operasi, sedangkan bunganya beban keuangan.
- Paket sumber: OPS-27, OPS-29. Ikut kena: E1 bersaldo pembiayaan: OPS-28, OPS-30, OPS-31, OPS-32, OPS-34, OPS-35, OPS-36, OPS-42, OPS-70
- Dampak per bulan (Jan / Feb / Mar): perubahan saldo OPS-36 −79 / −2.916 / −1.912 jt; OPS-34 −305 / −93 / −2.013 jt; OPS-42 −287 / 878 / −234 jt; OPS-27 −29 / −19 / −29 jt
- Mengubah: laporan keuangan (klasifikasi arus kas dan liabilitas). Status: BARU
- Usul (usulan): perbaiki klasifikasi: ekspor sebagai pinjaman, atau catat sebagai kebijakan bila pemilik ingin tetap operasi
- Bukti: terperiksa dari keluaran mesin

### 12. Indeks solar menilai ulang seluruh nilai kontrak secara surut
- Letak: E7; `L3.OPS44.NILAI_TARIF`, `L2.E7.NILAI_KONTRAK_LANGSUNG`, `L2.E7.PDPT_KUM`
- Uraian: Tarif berindeks dikalikan seluruh volume kontrak, sehingga pekerjaan yang sudah ditagih ikut naik. Kontrak yang selesai Maret pun naik 313 jt di bulan terakhir.
- Paket sumber: OPS-44. Ikut kena: OPS-46, OPS-63, PRD-47, PRD-60 bila nilai kontrak langsung berubah per bulan
- Dampak per bulan (Jan / Feb / Mar): Mar 2.081 jt; bila indeks hanya kena progres Maret sekitar 212 jt, jadi lebih saji sekitar 1.869 jt
- Mengubah: laporan keuangan (pendapatan, aset kontrak). Status: SUDAH TERCATAT (OPS-44 no. 4)
- Usul (usulan): perbaiki: eskalasi dihitung atas volume bulan itu dan ditambahkan ke nilai kontrak kumulatif
- Bukti: terperiksa dari keluaran mesin: kenaikan `NILAI_TARIF` 3.550 / 819 / 313,2 jt × persentase penyelesaian Maret = 2.081,0 jt

### 13. Pendapatan jasa pendukung tanpa piutang
- Letak: E1; `L2.E1.PDPT_JASA`, `L2.IF.PDPT_SAMPINGAN`, `IF_DASAR_PIUTANG`
- Uraian: Seluruh jasa dianggap tunai, tidak kena DSO, cadangan, komisi, atau listing. Di OPS-34 jam garansi yang ditagih ke prinsipal juga tidak menjadi piutang prinsipal.
- Paket sumber: OPS-39, OPS-34. Ikut kena: semua E1 berlini jasa: OPS-32
- Dampak per bulan (Jan / Feb / Mar): pendapatan jasa OPS-39 669 / 492 / 741 jt, OPS-34 432 / 410 / 345 jt (garansi 47 / 42 / 35 jt); dengan DSO 45 hari piutang OPS-39 kurang sekitar 1,2 M di Maret
- Mengubah: laporan keuangan (piutang, kas). Status: SUDAH TERCATAT (OPS-39 no. 6); piutang garansi OPS-34 BARU
- Usul (usulan): blok baru yang netral: hari tagih per lini jasa, kosong berarti tunai
- Bukti: dihitung pengumpul dari keluaran mesin

### 14. Piutang klaim dengan hari proses lebih dari sebulan
- Letak: E6; `L2.E6.PIUTANG_KLAIM`
- Uraian: Saldo = klaim bulan itu × hari klaim ÷ hari kalender. Untuk 60 hari saldo melebihi klaim yang pernah diakui, lalu bulan berikutnya klaim lama dianggap lunas.
- Paket sumber: OPS-38. Ikut kena: semua E6 yang mengisi `KLAIM_PULIH`; pola serupa di saldo hari utang lapis umum lebih dari 30 hari
- Dampak per bulan (Jan / Feb / Mar): Feb saldo 2.250 jt, padahal klaim 1.050 jt + saldo pembuka 300 jt: lebih 900 jt; Mar 581 jt, seharusnya sekitar 1.350 jt: kurang 769 jt
- Mengubah: laporan keuangan (piutang, arus kas operasi). Status: BARU
- Usul (usulan): perbaiki: saldo bergulir (awal + klaim − diterima), paling banyak klaim yang belum lunas
- Bukti: terperiksa dari keluaran mesin

### 15. Uang jalan diperlakukan sebagai tagihan pemasok
- Letak: E6; `L2.E6.IF_OVH_TUNAI`, `L2.E6.BEBAN_UJ`, `L2.E6.KASBON_SALDO`
- Uraian: Uang jalan dan tol sudah dibayar lewat kasbon, tetapi tetap ikut dasar akrual, utang lain-lain, dan PPN masukan.
- Paket sumber: OPS-37. Ikut kena: E6: OPS-38, OPS-39, OPS-42, OPS-62, OPS-79 (OPS-44 uang jalan nol; OPS-41 belum diperiksa)
- Dampak per bulan (Jan / Feb / Mar): OPS-37: utang lain 709 / 603 / 776 jt, akrual 154 / 131 / 168 jt, PPN masukan 94 / 72 / 103 jt. PPN masukan OPS-38 36 jt, OPS-79 29 jt, OPS-62 10 jt, OPS-42 9 jt (Januari)
- Mengubah: laporan keuangan (liabilitas, PPN, kas; laba tidak). Status: BARU
- Usul (usulan): perbaiki: uang jalan dikeluarkan dari dasar akrual, utang lain, dan PPN masukan, atau diberi porsi berfaktur
- Bukti: terperiksa dari keluaran mesin

### 16. Margin konstruksi konsesi yang nonkas ada di operasi dan investasi
- Letak: E5; `L2.E5.PDPT_KONSTRUKSI`, `L2.E5.TAMBAH_HAK`, `L2.E5.TAMBAH_PIUT`
- Uraian: Margin masuk laba (operasi) dan ikut penambahan hak (investasi) serta aset keuangan. Jumlah arus kas benar, tetapi tiap bagian tidak murni kas; bunga dikapitalisasi juga ikut.
- Paket sumber: PRD-77. Ikut kena: OPS-75 dan E5 konsesi lain
- Dampak per bulan (Jan / Feb / Mar): margin 450 / 300 / 600 jt; bagian hak 40% = 180 / 120 / 240 jt di investasi
- Mengubah: laporan keuangan (klasifikasi arus kas). Status: BARU untuk margin; klasifikasi antarmodel SUDAH TERCATAT (OPS-75 no. 6)
- Usul (usulan): biarkan dan catat sebagai kebijakan, atau keluarkan bagian nonkas dari `IF_CAPEX_LAIN`
- Bukti: terperiksa dari keluaran mesin

### 17. Satu porsi PPN masukan untuk semua pembelian
- Letak: Lapis umum; `L1.13.PPN_MASUKAN`, `L1.13.PORSI_PPN_MASUKAN`
- Uraian: Biaya pengangkut dikreditkan 90% sedangkan pendapatan angkutan hanya kena 10%, sehingga lebih bayar terus menumpuk. Tidak ada porsi per jenis pembelian.
- Paket sumber: OPS-39, OPS-37 (termasuk sewa vendor), OPS-35 (impor), PRD-77. Ikut kena: semua paket (lapis umum)
- Dampak per bulan (Jan / Feb / Mar): OPS-39 PPN masukan atas pengangkut 471 / 360 / 537 jt
- Mengubah: laporan keuangan (PPN, kas; laba bila tidak dapat dikreditkan). Status: BARU
- Usul (usulan): blok baru yang netral: porsi PPN masukan per kelompok pembelian, kosong berarti porsi umum; perlakuan pajak diputuskan pemilik
- Bukti: terperiksa dari keluaran mesin (saldo lebih bayar ada di butir 1)

### 18. Saldo kontrak tertinggal sesudah serah terima akhir
- Letak: E7; `L2.E7.ASET_KONTRAK`, `L2.E7.PROVISI_PEML`
- Uraian: Kontrak yang selesai masih menyisakan aset kontrak dan provisi pemeliharaan; tidak ada rumus penagihan akhir atau pembalikan provisi.
- Paket sumber: OPS-44. Ikut kena: E7: OPS-46, OPS-63, PRD-47; di PRD-60 kontrak yang selesai aset kontraknya nol, tetapi provisi garansinya 110 jt tetap ada
- Dampak per bulan (Jan / Feb / Mar): aset kontrak 424 jt, provisi 134 jt di Maret
- Mengubah: laporan keuangan (neraca; laba saat provisi dibalik). Status: BARU
- Usul (usulan): blok baru yang netral: tanggal penutupan kontrak yang menagih sisa dan membalik provisi
- Bukti: terperiksa dari keluaran mesin

### 19. Harga gas bakar USD masih dikalikan indeks inflasi
- Letak: E3; `L3.PRD80.HARGA_GAS_BAKAR`, `L2.E3.ENERGI`
- Uraian: Harga sudah bergerak dengan kurs bulan itu, lalu dikali lagi `IDX_INFL`; gas umpan tidak diindeks.
- Paket sumber: PRD-80. Ikut kena: tidak ada baris lapis khusus lain yang mengisi `HARGA_ENERGI` dengan kurs
- Dampak per bulan (Jan / Feb / Mar): 110 / 114 / 374 jt
- Mengubah: laporan keuangan (beban pokok, persediaan). Status: BARU
- Usul (usulan): blok baru yang netral: penanda energi tanpa indeks, atau harga dibagi indeks di lapis khusus
- Bukti: dihitung pengumpul dari keluaran mesin

### 20. Rabat target sebagai pengali, tanpa ambang dan batas
- Letak: E1; `L3.OPS28.RABAT_PCT` dan sejenis, `L3.OPS36.REBATE_RATE`, `L3.OPS36.PENCAPAIAN_TARGET`
- Uraian: Pencapaian 0,9 tetap memberi rabat dan 1,05 memberi lebih dari tarif. Di OPS-36 pencapaian dihitung dari unit dibeli termasuk yang rusak atau kurang, jadi menimbun stok menaikkan rabat.
- Paket sumber: OPS-28, OPS-30, OPS-32, OPS-36. Ikut kena: E1 dengan baris pencapaian target
- Dampak per bulan (Jan / Feb / Mar): OPS-36 pencapaian Feb 0,81 dan 0,84, Mar 0,67 dan 0,60 tetapi rabat 367 dan 223 jt; Jan kelebihan di atas tarif sekitar 24 jt. Rabat prinsipal yang tidak mencapai target: OPS-32 19 / 25 / 19 jt, OPS-30 15 / 15 / 13 jt, OPS-28 6 / 5 / 4 jt
- Mengubah: laporan keuangan (persediaan, beban pokok). Status: SUDAH TERCATAT (OPS-36 no. 2); perluasan ke OPS-28, OPS-30, OPS-32 dan dasar unit terima BARU
- Usul (usulan): blok baru yang netral: ambang dan batas atas pencapaian, kosong berarti linier
- Bukti: dihitung pengumpul dari keluaran mesin

### 21. Beban pokok jasa tanpa PPN masukan, utang, dan akrual
- Letak: E1; `L2.E1.HPP_JASA`, `L2.E1.IF_OVH_TUNAI`, `L1.13.DASAR_BELI_LAIN`
- Uraian: Suku cadang dan tagihan pihak ketiga untuk jasa dianggap dibayar tunai tanpa faktur pajak, berbeda dari beban garansi. Biayanya diindeks inflasi, tarif jasanya tidak.
- Paket sumber: OPS-32, OPS-34, OPS-39. Ikut kena: semua E1 berlini jasa
- Dampak per bulan (Jan / Feb / Mar): OPS-39 PPN 30 / 22 / 34 jt dan utang lain 322 / 266 / 361 jt; OPS-32 7 / 7 / 7 jt dan 48 / 55 / 44 jt; OPS-34 4 / 3 / 3 jt dan 26 / 27 / 21 jt
- Mengubah: laporan keuangan (PPN, liabilitas, kas; laba tidak). Status: BARU
- Usul (usulan): perbaiki: masukkan `HPP_JASA` ke overhead tunai engine, atau porsi berfaktur yang kosong berarti nol
- Bukti: dihitung pengumpul dari keluaran mesin

### 22. Unit baru disusutkan sebelum beroperasi
- Letak: E6; `L2.E6.PENY_UNIT_BARU`, `L2.E6.UNIT_TERSEDIA`
- Uraian: Penyusutan mulai bulan beli, sedangkan unit baru tersedia dan diasuransikan bulan berikutnya.
- Paket sumber: OPS-37. Ikut kena: semua E6 yang membeli unit: OPS-38 (189 jt Feb), OPS-42 (15 jt Feb), OPS-62 (29 jt Feb)
- Dampak per bulan (Jan / Feb / Mar): OPS-37 32 jt Jan dan 15 jt Mar, sekali per pembelian
- Mengubah: laporan keuangan (waktu beban). Status: BARU
- Usul (usulan): biarkan dan catat sebagai kebijakan, atau samakan bulan mulai
- Bukti: terperiksa dari keluaran mesin

### 23. Listrik toko masuk pool gudang dan beban pokok
- Letak: E1; `L3.OPS30.LISTRIK_TOKO_TOTAL` ke `L2.E1.POOL_LISTRIK_DASAR`
- Uraian: Listrik toko dialokasikan menurut jam alat pusat distribusi, ikut kapasitas menganggur, dan tidak tampil di beban penjualan. Di OPS-29 seluruh pool listrik dan pemeliharaan alat berasal dari baris ruang pendingin.
- Paket sumber: OPS-30, OPS-29. Ikut kena: tidak ada
- Dampak per bulan (Jan / Feb / Mar): OPS-30 listrik toko 159 / 171 / 171 jt (di luar pusat distribusi 30 jt)
- Mengubah: laporan keuangan (penyajian antara beban pokok dan beban penjualan). Status: SUDAH TERCATAT (OPS-30 no. 4, OPS-29 no. 3)
- Usul (usulan): perbaiki: listrik toko ke beban penjualan engine; di OPS-29 tambah baris non-pendingin
- Bukti: terperiksa dari keluaran mesin

### 24. Refund pembiayaan masuk pendapatan usaha dan volumenya lepas dari unit
- Letak: E1; `L3.OPS34.REFUND_PER_UNIT`, `L2.E1.TARIF_JASA`
- Uraian: Refund menjadi pendapatan jasa dan kena PPN penuh, padahal petanya pendapatan lain. Volumenya diisi terpisah dari unit kanal pembiayaan.
- Paket sumber: OPS-34. Ikut kena: tidak ada
- Dampak per bulan (Jan / Feb / Mar): 171 / 167 / 132 jt; PPN 19 / 18 / 14 jt
- Mengubah: laporan keuangan (penyajian, PPN). Status: SUDAH TERCATAT (OPS-34 no. 1 dan 2)
- Usul (usulan): perbaiki: jalur pendapatan lain dan volume dari unit kanal pembiayaan
- Bukti: terperiksa dari keluaran mesin

### 25. Denda ketersediaan tidak memotong bagian dijamin
- Letak: E5; `L3.PRD77.PENERIMAAN_KAPASITAS_DIJAMIN`
- Uraian: Denda hanya memotong bagian pendapatan. Penerimaan dijamin juga tidak ikut skenario harga.
- Paket sumber: PRD-77. Ikut kena: tidak ada
- Dampak per bulan (Jan / Feb / Mar): Mar sekitar 154 jt (1% × 15.405 jt)
- Mengubah: laporan keuangan (aset keuangan, kas). Status: SUDAH TERCATAT (PRD-77 no. 3); skenario harga BARU
- Usul (usulan): keputusan pemilik menurut isi perjanjian
- Bukti: terperiksa dari keluaran mesin

### 26. Kadar air dibebankan dua kali
- Letak: E1; `L3.PRD13.HARGA_BELI_KERING`, `L2.E1.SUSUT_PROSES_PCT`
- Uraian: Harga harian dinaikkan ke setara kering tetapi dikalikan kg basah, lalu susut pengeringan mengurangi kg lagi.
- Paket sumber: PRD-13. Ikut kena: tidak ada
- Dampak per bulan (Jan / Feb / Mar): pembelian lebih saji 148 / 120 / 109 jt, dibanding laba bersih 203 / 237 / 53 jt
- Mengubah: laporan keuangan (persediaan, beban pokok, utang). Status: SUDAH TERCATAT (PRD-13 no. 2)
- Usul (usulan): perbaiki: pakai harga per kg basah, atau kalikan dengan kg setara kering
- Bukti: dihitung pengumpul dari keluaran mesin

### 27. Backend special bid dibayar atas semua kanal
- Letak: E1; `L3.OPS36.BACKEND_BID_UNIT`, `L2.E1.INSENTIF_UNIT`
- Uraian: Insentif tidak berdimensi kanal, sehingga penjualan reseller dan system integrator ikut mendapat.
- Paket sumber: OPS-36. Ikut kena: tidak ada
- Dampak per bulan (Jan / Feb / Mar): 138 / 144 / 112 jt lebih
- Mengubah: laporan keuangan (beban pokok, piutang prinsipal). Status: SUDAH TERCATAT (OPS-36 no. 1)
- Usul (usulan): blok baru yang netral: insentif per produk dan kanal
- Bukti: dihitung pengumpul dari keluaran mesin

### 28. Garansi tambahan diakui seluruhnya saat dijual
- Letak: E1; `L2.E1.PDPT_JASA` lini garansi tambahan
- Uraian: Tidak ada pendapatan diterima di muka maupun masa pengakuan, padahal jasanya berjalan selama masa garansi.
- Paket sumber: OPS-32. Ikut kena: OPS-34 hanya bila ada garansi berbayar
- Dampak per bulan (Jan / Feb / Mar): pendapatan 131 / 137 / 121 jt, biaya terkait 23 / 24 / 21 jt; hampir seluruhnya tertunda bila masa garansi setahun atau lebih
- Mengubah: laporan keuangan (pendapatan, liabilitas kontrak). Status: BARU
- Usul (usulan): blok baru yang netral: masa pengakuan per lini jasa, kosong berarti sekaligus
- Bukti: terperiksa dari keluaran mesin

### 29. Upah variabel satu engine dibagi ke engine lain
- Letak: Lapis umum dan multi-engine; `L1.9.UPAH_HARIAN[LANGSUNG]`, `PORSI_BERSAMA`
- Uraian: Borongan, upah harian, dan biaya shift yang sumbernya jelas digabung lalu dibagi lagi dengan porsi bersama; pola yang sama untuk premi awak dan penyusutan, karena porsinya satu angka.
- Paket sumber: PRD-47, PRD-59, OPS-39, OPS-42, OPS-44. Ikut kena: semua paket multi-engine dengan SDM langsung bersama, a.l. PRD-77
- Dampak per bulan (Jan / Feb / Mar): PRD-59: 101 / 88 / 93 jt upah kebun ke pabrik dan 50 / 40 / 98 jt sebaliknya; PRD-47: 32 / 52 / 40 jt plant ke kontrak dan 29 / 38 / 44 jt sebaliknya
- Mengubah: laporan keuangan lewat persediaan, aset biologis, dan persentase penyelesaian; di OPS hanya antar-engine. Status: SUDAH TERCATAT (PRD-47 no. 3, PRD-59 no. 2, OPS-44 penutup)
- Usul (usulan): perbaiki: upah variabel tiap engine tidak ikut porsi bersama; blok porsi per jenis biaya yang netral
- Bukti: dihitung pengumpul dari keluaran mesin

### 30. Denda mengurangi setiap termin dan dasar uang muka
- Letak: E7; `L3.PRD60.HARGA_KONTRAK_NETO`, `L2.E7.TERMIN_BRUTO`, `L2.E7.UM_DITERIMA`
- Uraian: Nilai kontrak langsung diisi neto denda, sehingga tagihan termin ikut turun sejak awal, bukan di pembayaran akhir.
- Paket sumber: PRD-60. Ikut kena: E7 yang mengisi denda
- Dampak per bulan (Jan / Feb / Mar): termin kontrak pertahanan kurang 36 / 60 / 60 jt; uang muka kontrak itu nol di masukan
- Mengubah: laporan keuangan (piutang, aset kontrak, PPN; pendapatan tidak). Status: BARU
- Usul (usulan): blok baru yang netral: denda dikurangkan dari pendapatan, termin tetap dari harga nominal
- Bukti: dihitung pengumpul dari keluaran mesin

### 31. Sisa umur aset kelolaan diisi tetap sehingga penyusutan menurun geometris
- Letak: E3; `L3.PRD77.DEPLESI_KOMPONEN`, `L3.PRD59.PENY_JALAN`, `L3.PRD80.AMORT_KAT`
- Uraian: Pembagi tidak berkurang tiap bulan walau label menyebut garis lurus; di PRD-59 belanja bulan itu juga langsung disusutkan penuh sebulan.
- Paket sumber: PRD-77, PRD-59, PRD-80. Ikut kena: E3 yang memakai `L2.E3.DEPLESI_ASET_LAIN`
- Dampak per bulan (Jan / Feb / Mar): PRD-77 kurang 19 jt Feb dan 48 jt Mar; PRD-59 kurang 1,2 dan 2,4 jt
- Mengubah: laporan keuangan (penyusutan). Status: BARU
- Usul (usulan): perbaiki: sisa umur dikurangi bulan berjalan, atau beri catatan isian harus menurun
- Bukti: dihitung pengumpul dari keluaran mesin

### 32. Bibit antar-engine dijual pada biaya bulan lalu
- Letak: E3 ke E4; eliminasi `L2.IF.PDPT_INTERNAL`
- Uraian: Eliminasi memakai nilai jual internal, sedangkan beban pokok pabrik memakai biaya bulan ini; selisihnya tertinggal di laba kotor. Harga kayu yang ditransfer juga memuat nilai wajar.
- Paket sumber: PRD-59. Ikut kena: rancangan sisi pembeli antar-engine: PRD-08, PRD-09, PRD-10, PRD-47
- Dampak per bulan (Jan / Feb / Mar): sekitar 14 jt Feb dan −32 jt Mar
- Mengubah: laporan keuangan (laba kotor, aset biologis). Status: BARU untuk selisih waktu; masalah sisi pembeli SUDAH TERCATAT (RUMUS-DICURIGAI bagian G)
- Usul (usulan): perbaiki bersama usulan G, atau catat sebagai kebijakan
- Bukti: dihitung pengumpul dari keluaran mesin

### 33. Benih sumber dihitung sebagai uang muka tunai
- Letak: E1; `L3.PRD13.UANG_MUKA_PENANGKAR`, `L2.E1.UM_PRINSIPAL`
- Uraian: Nilai benih yang diserahkan dari stok menambah uang muka dan keluar sebagai kas, tetapi persediaan tidak berkurang.
- Paket sumber: PRD-13. Ikut kena: tidak ada
- Dampak per bulan (Jan / Feb / Mar): nilai benih 24 / 30 / 12 jt dalam saldo uang muka
- Mengubah: laporan keuangan (persediaan, kas). Status: BARU
- Usul (usulan): perbaiki: benih sumber mengurangi persediaan, bukan kas
- Bukti: terperiksa dari keluaran mesin

### 34. Nilai kontrak dari anggaran mengambang tiap bulan
- Letak: E7; `L2.E7.NILAI_KONTRAK_AWAL`, `L3.PRD47.TRANSFER_*`
- Uraian: Anggaran elemen mengikuti biaya plant bulan berjalan, sehingga nilai kontrak berubah tanpa pekerjaan tambah.
- Paket sumber: PRD-47. Ikut kena: E7 tanpa nilai kontrak langsung
- Dampak per bulan (Jan / Feb / Mar): pendapatan Maret naik sekitar 28,5 jt; nilai kontrak 14.231 / 14.421 / 14.670 jt
- Mengubah: laporan keuangan (pendapatan, aset kontrak). Status: SUDAH TERCATAT (PRD-47 no. 2)
- Usul (usulan): perbaiki: bekukan nilai di bulan tanda tangan
- Bukti: terperiksa dari keluaran mesin

### 35. Unit keluar tidak menghapus nilai buku
- Letak: E6; `L2.E6.UNIT_LEPAS`, register `L1.11`
- Uraian: Tabung atau alat yang keluar hanya mengurangi jumlah unit; harga perolehan dan penyusutannya berjalan terus, tanpa cek.
- Paket sumber: OPS-42, OPS-44, OPS-37. Ikut kena: semua E6 yang memakai `UNIT_LEPAS`
- Dampak per bulan (Jan / Feb / Mar): OPS-42 sekitar 26 jt per bulan (40 dari 4.000 tabung × nilai buku 2,6 M)
- Mengubah: laporan keuangan (aset, laba). Status: SUDAH TERCATAT (OPS-37 no. 2, OPS-42 penutup); alat bantu OPS-44 BARU
- Usul (usulan): blok baru yang netral: nilai buku per unit keluar, ditambah cek
- Bukti: dihitung pengumpul dari keluaran mesin

### 36. Persen klaim ditolak juga mengenai rabat dan insentif
- Letak: E1; `L2.E1.KLAIM_DITOLAK`, `L2.E1.KLAIM_TERHITUNG`, `L2.E1.TOLAK_PCT`
- Uraian: Penolakan dibebankan ke beban pokok tanpa mengoreksi biaya persediaan yang sudah turun oleh rabat. Di OPS-42 isian dimaksudkan hanya untuk klaim susut terima.
- Paket sumber: OPS-27, OPS-28, OPS-29, OPS-30, OPS-32, OPS-35, OPS-42. Ikut kena: semua E1; juga OPS-34, OPS-36
- Dampak per bulan (Jan / Feb / Mar): bagian atas rabat dan insentif: OPS-42 23 / 20 / 24 jt; OPS-36 22 / 17 / 11 jt; OPS-34 7 / 7 / 5 jt; OPS-32 6 / 7 / 5 jt; lainnya di bawah 4 jt
- Mengubah: laporan keuangan (beban pokok, piutang prinsipal). Status: BARU
- Usul (usulan): blok baru yang netral: persen ditolak per jenis klaim, kosong berarti sama untuk semua
- Bukti: dihitung pengumpul dari keluaran mesin

### 37. Penyisihan model lama hanya mengurangkan kompensasi harga bulan yang sama
- Letak: E1; `L3.OPS32.NRV_MODEL_LAMA`, `L2.E1.PENYISIHAN_SALDO`
- Uraian: Kompensasi adalah arus sekali, penurunan harga keadaan yang bertahan. Pembaginya harga beli unit baru, bukan biaya rata-rata, dan hanya kena porsi stok berumur.
- Paket sumber: OPS-32. Ikut kena: OPS-28 (penyisihan dari porsi umur tetap)
- Dampak per bulan (Jan / Feb / Mar): penyisihan ponsel 0 / 3,4 / 10,4 jt
- Mengubah: laporan keuangan (beban penurunan nilai). Status: SUDAH TERCATAT (OPS-32 no. 2 dan 3); pembagi harga beli BARU
- Usul (usulan): perbaiki: kompensasi kumulatif dan pembagi biaya rata-rata
- Bukti: terperiksa dari keluaran mesin

### 38. MW-jam dan kWh dijumlah sebagai lalu lintas
- Letak: E5; `L2.E5.LALIN_PERIODE`, okupansi total, basis pool
- Uraian: Satuan berbeda dijumlah; amortisasi hak ikut terpengaruh.
- Paket sumber: PRD-77. Ikut kena: OPS-75 (m2-hari), OPS-43, OPS-48; sejenis volume campuran di PRD-47, PRD-59, OPS-34
- Dampak per bulan (Jan / Feb / Mar): amortisasi lebih 3,0 / 2,5 / 2,9 jt
- Mengubah: laporan keuangan (kecil). Status: SUDAH TERCATAT (OPS-75 no. 2, OPS-43, OPS-48)
- Usul (usulan): perbaiki: penanda tipe yang ikut lalu lintas
- Bukti: dihitung pengumpul dari keluaran mesin

### 39. Jam awak satu angka dan terpotong 10% oleh bobot keluar
- Letak: E1; `L3.*.JAM_AWAK_UNIT`, `L2.E1.JAM_ORANG_UNIT`, `L2.E1.BOBOT_KELUAR`
- Uraian: Jam awak per unit terkirim dikalikan unit ditangani yang berbobot 0,9. Satu angka untuk semua produk; di OPS-28 dan OPS-30 pembaginya juga memuat unit yang dikirim pihak ketiga; upah hanya mengalir bila basis upah = JAM.
- Paket sumber: OPS-27, OPS-28, OPS-29, OPS-30, OPS-35, OPS-36. Ikut kena: semua E1 dengan baris jam awak
- Dampak per bulan (Jan / Feb / Mar): upah kurang OPS-27 2,8 / 2,7 / 2,3 jt; OPS-28 2,7 / 2,5 / 2,0 jt; OPS-29 1,1 / 1,0 / 0,9 jt; OPS-30 0,9 / 0,9 / 0,8 jt (tanpa indeks upah)
- Mengubah: laporan keuangan (kecil). Status: BARU untuk bobot 0,9; satu angka per produk SUDAH TERCATAT (OPS-27 no. 1 dan lain-lain)
- Usul (usulan): perbaiki: bagi jam trip dengan unit ditangani; tambah cek basis upah
- Bukti: dihitung pengumpul dari keluaran mesin

### 40. Insentif prinsipal atas unit yang diretur
- Letak: E1; `L2.E1.INSENTIF_RP`
- Uraian: Insentif memakai unit terjual sebelum retur.
- Paket sumber: OPS-27, OPS-28, OPS-29, OPS-30, OPS-32. Ikut kena: semua E1 berinsentif, terbesar OPS-36
- Dampak per bulan (Jan / Feb / Mar): OPS-36 2,2 / 2,3 / 1,8 jt; OPS-32 0,7 jt; lainnya di bawah 0,3 jt
- Mengubah: laporan keuangan (kecil). Status: BARU
- Usul (usulan): biarkan dan catat sebagai kebijakan, atau kurangi unit retur
- Bukti: dihitung pengumpul dari keluaran mesin

### 41. Klaim saat terima memuat biaya sendiri
- Letak: E1; `L2.E1.KLAIM_TERIMA_RP`, `L2.E1.PROSES_KAP`
- Uraian: Klaim dinilai `HARGA_BELI` yang memuat ongkos masuk, bea, atau biaya proses perusahaan, sehingga ikut ditagih ke pemasok. Biaya proses juga dikenakan pada kg yang ditolak.
- Paket sumber: PRD-13, OPS-27, OPS-29, OPS-35. Ikut kena: semua E1
- Dampak per bulan (Jan / Feb / Mar): PRD-13 1,0 / 0,9 / 0,7 jt; lainnya tidak dihitung
- Mengubah: laporan keuangan (kecil). Status: BARU
- Usul (usulan): perbaiki: nilai klaim dari harga pemasok saja
- Bukti: dihitung pengumpul dari keluaran mesin

### 42. Selisih kas kasir diperlakukan sebagai beban berfaktur
- Letak: E1; `L3.OPS30.SELISIH_KAS`, `L2.E1.BEBAN_JUAL_LAIN`
- Uraian: Selisih kas ikut dasar PPN masukan dan utang lain-lain. Subsidi cicilan OPS-32 lewat jalur yang sama.
- Paket sumber: OPS-30, OPS-32. Ikut kena: semua pengisi `BEBAN_JUAL_LAIN`
- Dampak per bulan (Jan / Feb / Mar): OPS-30 dasar 2,6 / 2,8 / 2,5 jt, PPN di bawah 0,3 jt
- Mengubah: laporan keuangan (kecil). Status: BARU (label subsidi cicilan SUDAH TERCATAT, OPS-32 no. 7)
- Usul (usulan): blok baru yang netral: beban jual nonfaktur di luar dasar PPN dan utang
- Bukti: terperiksa dari keluaran mesin

### 43. Harga pekerjaan tambah tidak memakai tarif kontrak
- Letak: E7; `L2.E7.HARGA_VO`, `L2.E7.HARGA_KONTRAK`
- Uraian: Bila harga tambah kosong, nilai kontrak disebar menurut bobot anggaran walau tarif per item sudah ada; item mobilisasi berharga nol.
- Paket sumber: OPS-44. Ikut kena: E7 bertarif
- Dampak per bulan (Jan / Feb / Mar): Feb 28.313,50 lawan 28.336 per satuan × 30.000 = 0,7 jt
- Mengubah: laporan keuangan (kecil). Status: BARU
- Usul (usulan): perbaiki: harga tambah dari tarif efektif bila terisi
- Bukti: klaim penulis, belum diperiksa (jumlah satuan 30.000 terperiksa)

### 44. Voyage diakui penuh di bulan dicatat
- Letak: E6; pendapatan voyage OPS-38
- Uraian: Voyage lintas bulan tidak diakui bertahap.
- Paket sumber: OPS-38. Ikut kena: E6 bertrip panjang
- Dampak per bulan (Jan / Feb / Mar): tidak dihitung penulis
- Mengubah: laporan keuangan (waktu pendapatan). Status: BARU
- Usul (usulan): blok baru yang netral: porsi voyage selesai akhir bulan
- Bukti: klaim penulis, belum diperiksa

### 45. Hari ballast tidak memakan waktu kapal, dan sewa berjangka menanggung bunker
- Letak: E6; `L3.OPS38.HARI_VOYAGE`, `L2.E6.HARI_JALAN`, `L2.E6.FAKTOR_SERAP`
- Uraian: Kapal dipakai 386 hari padahal siap 305 hari, tetapi utilisasi dan cek tetap baik; kapasitas menganggur bisa kurang saji.
- Paket sumber: OPS-38. Ikut kena: kelas dengan jarak kosong besar di E6
- Dampak per bulan (Jan / Feb / Mar): tidak dihitung penulis
- Mengubah: laporan keuangan lewat faktor serap; terutama memo. Status: SUDAH TERCATAT (OPS-38 no. 1 sampai 3)
- Usul (usulan): perbaiki: hari kosong masuk hari jalan
- Bukti: klaim penulis, belum diperiksa

### 46. Mobilisasi tidak konsisten dan alokasi armada memuat alat sewa
- Letak: E7 dan E6; `L3.OPS44.BEBAN_MOBIL`, `L3.OPS44.MOBIL_SISA`, `L3.OPS44.BIAYA_ARMADA_E7`
- Uraian: Kas mengikuti amortisasi tanpa aset di neraca; biaya armada dibagi menurut nilai terpasang yang memuat alat pihak ketiga. Bulan tanpa nilai terpasang kehilangan biaya armada dari progres; kapasitas menganggur tidak ikut progres.
- Paket sumber: OPS-44. Ikut kena: tidak ada
- Dampak per bulan (Jan / Feb / Mar): kontrak sewa alat menerima 1.313 jt biaya armada Januari, sekitar dua kali porsinya (CELAH-REGISTRY)
- Mengubah: laporan keuangan (pendapatan antar kontrak). Status: SUDAH TERCATAT (OPS-44 no. 3 dan 5); bulan tanpa nilai terpasang BARU
- Usul (usulan): perbaiki: bobot tanpa alat sewa; blok aset mobilisasi yang netral
- Bukti: klaim penulis, belum diperiksa

### 47. Upah armada dibagi menurut jumlah awak, dan jam awak bisa terbayar dua kali
- Letak: E6; `L2.E6.UPAH_ARMADA`, `L3.OPS37.JAM_AWAK_TRIP`
- Uraian: Premi per trip suatu kelas ditanggung kelas lain. Jam awak bertarif ditambahkan di atas gaji bulanan. Kelas yang kelebihan beban menutupi kelas menganggur.
- Paket sumber: OPS-37, OPS-38. Ikut kena: semua E6
- Dampak per bulan (Jan / Feb / Mar): tidak dihitung penulis
- Mengubah: laporan keuangan untuk jam ganda; pembagian kelas hanya rinci. Status: SUDAH TERCATAT untuk jam ganda (OPS-37 no. 1); pembagian premi BARU
- Usul (usulan): perbaiki: premi langsung ke kelas sumbernya
- Bukti: klaim penulis, belum diperiksa

### 48. Muatan balik bisa mengurangi km kosong sekaligus menambah km bermuatan
- Letak: E6; `L3.OPS37.ORDER_BALIK_PCT`
- Uraian: Dua isian tidak diselaraskan, padahal solar, ban, dan servis bergantung pada km.
- Paket sumber: OPS-37. Ikut kena: E6 dengan muatan balik
- Dampak per bulan (Jan / Feb / Mar): tidak dihitung penulis
- Mengubah: laporan keuangan bila isian tidak selaras. Status: SUDAH TERCATAT (OPS-37 no. 3)
- Usul (usulan): tambah cek keselarasan
- Bukti: klaim penulis, belum diperiksa

### 49. Meter kubik gudang tidak sama dengan muatan konsolidasi
- Letak: E1 dan E6; `L3.OPS39.M3_KONSOL`, `L2.E1.BELI_UNIT`
- Uraian: Dikirim 848 m3, diterima 769,8, keluar 791,2 di Januari; volume tidak tertangani hilang, dan pool memakai angka terima.
- Paket sumber: OPS-39. Ikut kena: tidak ada
- Dampak per bulan (Jan / Feb / Mar): tidak dihitung penulis
- Mengubah: laporan keuangan (kecil) lewat jam dan pool. Status: BARU
- Usul (usulan): perbaiki tautan volume atau tambah cek
- Bukti: klaim penulis, belum diperiksa

### 50. Basis susut dan alokasi pemasok yang tidak terkunci
- Letak: E1; `L3.OPS42.SUSUT_PCT_GABUNG`, `ALOKASI_PEMASOK`
- Uraian: Trip dan stok memakai dua dasar susut; susut nol bila stok pembuka nol; pembelian tidak dibandingkan dengan alokasi pemasok.
- Paket sumber: OPS-42. Ikut kena: tidak ada
- Dampak per bulan (Jan / Feb / Mar): selisih contoh 3 liter per bulan
- Mengubah: laporan keuangan (kecil) atau laten. Status: BARU (pembagi stok nol SUDAH TERCATAT, OPS-42 no. 4)
- Usul (usulan): satu dasar susut dan cek alokasi
- Bukti: klaim penulis, belum diperiksa

### 51. Porsi pesanan ditahan kredit dianggap hilang; porsi kontrak mengikuti volume beli
- Letak: E1; `PORSI_TAHAN_KREDIT`, `L3.PRD13.PORSI_KONTRAK`
- Uraian: Pesanan ditahan tidak pindah ke bulan berikut. Porsi kontrak = kg calon benih ÷ kg dibeli, jadi permintaan naik menggeser harga ke harga harian dan kelebihan kg benih hilang.
- Paket sumber: OPS-35, OPS-36, PRD-13. Ikut kena: E1 dengan plafon kredit
- Dampak per bulan (Jan / Feb / Mar): OPS-36 722 jt pesanan Januari (CELAH-REGISTRY)
- Mengubah: laporan keuangan (pendapatan, harga beli). Status: SUDAH TERCATAT untuk tahan kredit (OPS-36 no. 4); porsi kontrak BARU
- Usul (usulan): blok baru yang netral: porsi tertunda ke bulan berikut; kelebihan benih dibawa ke stok
- Bukti: klaim penulis, belum diperiksa

### 52. Skenario volume terhitung dua kali atau tidak setara antar-engine
- Letak: Multi-engine; `L3.OPS39.M3_KONSOL`, `L3.OPS42.TRIP_*`, `L2.E7` lawan `L2.E6` di OPS-44
- Uraian: Volume yang sudah memuat skenario dikalikan lagi di engine penerima; di OPS-44 pekerjaan tambah hanya kena skenario di satu engine.
- Paket sumber: OPS-39, OPS-42, OPS-44. Ikut kena: paket multi-engine lain (belum diperiksa)
- Dampak per bulan (Jan / Feb / Mar): nol di masukan ini; skenario 10% menjadi 21%
- Mengubah: laporan keuangan bila skenario diisi (laten). Status: SUDAH TERCATAT (OPS-42 no. 2); OPS-39 dan OPS-44 BARU
- Usul (usulan): perbaiki: tautkan volume sebelum skenario
- Bukti: klaim penulis, belum diperiksa

### 53. Isian yang salah makna atau kosong menghilangkan angka
- Letak: `L3.PRD60.PORSI_INTERNAL_C`; `L3.OPS35.LANDED_ASUMSI`; `L2.E7.UPAH_PROYEK`; `L3.PRD47.ALIRAN`; saldo pembuka `L2.E7.SALDO_PENGEMBANGAN`
- Uraian: Porsi pihak berelasi mengeliminasi penjualan nyata; harga penawaran tidak mengenal harga rupiah; 30% SDM hilang bila jam orang kontrak nol; harga beli elemen diisi tangan; saldo pembuka pengembangan tidak diamortisasi.
- Paket sumber: PRD-60, OPS-35, PRD-47. Ikut kena: E7 dan E8 untuk dua yang terakhir
- Dampak per bulan (Jan / Feb / Mar): nol di masukan ini
- Mengubah: laporan keuangan bila terisi (laten). Status: SUDAH TERCATAT (PRD-60 no. 1 dan 2, OPS-35 no. 1, OPS-44 no. 2, PRD-47 no. 1, RUMUS-DICURIGAI no. 5)
- Usul (usulan): perbaiki satu per satu; saldo pembuka ikut usulan RUMUS-DICURIGAI no. 5
- Bukti: klaim penulis, belum diperiksa

### 54. Kapitalisasi pengembangan diambil sebelum pemisahan kapasitas
- Letak: E7; `L2.E7.KAPITAL_PENGEMBANGAN`, `FAKTOR_SERAP`
- Uraian: Bagian yang dikapitalisasi, termasuk THR, bonus, dan BPJS, tidak menanggung beban kapasitas menganggur.
- Paket sumber: PRD-60. Ikut kena: E7 dan E8 dengan kapitalisasi
- Dampak per bulan (Jan / Feb / Mar): kapitalisasi 91,6 jt per bulan; akibatnya tidak dihitung
- Mengubah: laporan keuangan (kecil). Status: BARU
- Usul (usulan): biarkan dan catat sebagai kebijakan
- Bukti: klaim penulis, belum diperiksa

### 55. Beban garansi tanpa provisi; potongan gerai kartu tanpa PPN; BBN tanpa pasangan biaya
- Letak: E1; beban garansi OPS-36, MDR OPS-32, `BBN_DALAM_OTR_UNIT` OPS-34
- Uraian: Garansi hanya persen pendapatan tanpa saldo provisi; potongan kartu dihitung dari nilai tanpa PPN; BBN dalam harga menjadi pendapatan tanpa biaya.
- Paket sumber: OPS-36, OPS-32, OPS-34. Ikut kena: E1 lain dengan garansi atau kartu
- Dampak per bulan (Jan / Feb / Mar): tidak dihitung penulis
- Mengubah: laporan keuangan (kecil). Status: BARU untuk garansi dan potongan kartu; BBN SUDAH TERCATAT (OPS-34 no. 6)
- Usul (usulan): blok baru yang netral untuk provisi garansi; dasar potongan kartu termasuk PPN
- Bukti: klaim penulis, belum diperiksa

### 56. Kekurangan ambil-atau-bayar bahan bakar dari pembelian, utang tidak bergulir
- Letak: E3; `L3.PRD77.TOP_BAHAN_BAKAR`, `L2.E3.BEBAN_ROYALTI`
- Uraian: Kekurangan diukur dari pembelian bulan itu, sehingga target stok yang rendah memicu beban; utangnya dihitung ulang tiap bulan. Utang kontraktor konsesi juga dihitung ulang tiap bulan.
- Paket sumber: PRD-77. Ikut kena: PRD-80 memakai cara lain (butir 2)
- Dampak per bulan (Jan / Feb / Mar): beban Januari 1.542 jt; bagian yang salah tidak dihitung
- Mengubah: laporan keuangan (waktu beban, utang). Status: BARU
- Usul (usulan): perbaiki: minimum dihitung per periode kontrak dan utang bergulir
- Bukti: terperiksa dari keluaran mesin (besarnya beban saja)

### 57. Bunga dikapitalisasi dihitung dari saldo hak seluruhnya
- Letak: E5; `L2.E5.BUNGA_KAPITAL`
- Uraian: Dasarnya saldo hak, bukan pengeluaran konstruksi yang memenuhi syarat.
- Paket sumber: PRD-77. Ikut kena: OPS-75
- Dampak per bulan (Jan / Feb / Mar): 1.583 / 1.587 / 1.589 jt dikapitalisasi; bagian yang salah tidak dihitung
- Mengubah: laporan keuangan (beban keuangan, hak). Status: SUDAH TERCATAT (OPS-75, dirujuk di PRD-77)
- Usul (usulan): perbaiki: dasar isian pengeluaran memenuhi syarat
- Bukti: terperiksa dari keluaran mesin (besarnya saja)


## B. Hanya mengenai akun TB

### 58. Neraca saldo tidak seimbang karena biaya perbaikan garansi
- Letak: E7; `L3.PRD60.BIAYA_PERBAIKAN_GARANSI`, `L3.OPS63.BIAYA_PERBAIKAN_E7`, akun `K18_PROVISI_GARANSI`; `L2.E7.PROVISI_PEML`
- Uraian: Baris lapis khusus punya akun penampung sendiri, padahal nilainya sudah mengurangi `PROVISI_PEMELIHARAAN` lewat engine. Pemakaian provisi itu muncul lagi sebagai saldo kredit di akun kedua, tanpa lawan.
- Paket sumber: PRD-60. Ikut kena: OPS-63 (ditemukan pengumpul, Mar −15 jt). Paket E7 lain di `/tmp/s7/f` (OPS-44, PRD-47) seimbang; OPS-46 tidak ada di folder itu
- Dampak per bulan (Jan / Feb / Mar): lihat bukti di bawah: 0 / −40 / −95 jt kumulatif
- Mengubah: hanya akun TB; pos laporan dan `L1.15.CEK_NERACA` nol. Status: BARU
- Usul (usulan): perbaiki: kosongkan akun penampung baris lapis khusus, atau arahkan akun `L2.E7.PROVISI_PEML` ke akun provisi garansi
- Bukti: TERBUKTI, terperiksa dari keluaran mesin

### 59. Kapitalisasi pengembangan tanpa akun lawan di TB laba rugi
- Letak: E7; `K18_ASET_PENGEMBANGAN`, `L2.E7.KAPITAL_PENGEMBANGAN`
- Uraian: Akun gaji dicatat penuh sebelum dikapitalisasi, sehingga jumlah akun laba rugi berbeda dari laba bersih. Sumbernya CATATAN-PENYUSUN PRD-60, bukan penulis kebijakan.
- Paket sumber: PRD-60 (penyusun kunci). Ikut kena: kemungkinan paket E7 dan E8 berkapitalisasi
- Dampak per bulan (Jan / Feb / Mar): kumulatif 91,6 / 183,1 / 274,7 jt
- Mengubah: hanya akun TB. Status: BARU
- Usul (usulan): tambah akun kontra "beban dikapitalisasi"
- Bukti: terperiksa dari keluaran mesin: selisih akun laba rugi terhadap laba 431,1 / 522,6 / 614,2 jt dikurangi `IDLE` 339,5 jt = 91,6 / 183,1 / 274,7 jt

### 60. Bunga bank di TB tetap bruto walau sebagian dikapitalisasi
- Letak: E5; `L2.E5.BUNGA_KAPITAL`, akun bunga bank
- Uraian: Laporan memakai bunga neto, akun TB bruto.
- Paket sumber: PRD-77. Ikut kena: OPS-75
- Dampak per bulan (Jan / Feb / Mar): 1.583 / 1.587 / 1.589 jt
- Mengubah: hanya akun TB. Status: BARU
- Usul (usulan): akun kontra bunga dikapitalisasi
- Bukti: besar bunga terperiksa dari keluaran mesin; perlakuan akun klaim penulis, belum diperiksa

**Pembuktian neraca saldo PRD-60** (rupiah, dari `/tmp/s7/f/PRD-60/tb_akhir.csv`; debit positif, kredit negatif; jenis akun dari `AKUN-TB.csv`)

| Baris | Jan | Feb | Mar |
|---|---|---|---|
| Jumlah akun aset | 38.750.198.363 | 42.307.196.920 | 39.074.238.910 |
| Jumlah akun liabilitas | −25.629.279.468 | −28.034.200.864 | −24.610.260.713 |
| Jumlah akun ekuitas | −13.120.918.895 | −14.312.996.056 | −14.558.978.197 |
| **Jumlah ketiganya (seharusnya 0)** | 0 | −40.000.000 | −95.000.000 |
| Akun `K18_PROVISI_GARANSI` | 0 | −40.000.000 | −95.000.000 |
| Akun `PROVISI_PEMELIHARAAN` | −648.188.593 | −752.291.033 | −831.823.220 |
| Laporan: aset − liabilitas − ekuitas | 0 | 0 | 0 |

Biaya perbaikan per bulan 0 / 40.000.000 / 55.000.000. `PROVISI_PEMELIHARAAN` sudah sama dengan `L2.E7.PROVISI_PEML` (saldo sesudah dikurangi perbaikan), jadi `K18_PROVISI_GARANSI` adalah pencatatan kedua. Ketidakseimbangan sama persis dengan saldo akun itu. Tandanya di keluaran mesin negatif (kredit), bukan debit. Pemeriksaan yang sama atas 36 paket ber-`tb_akhir.csv` hanya menemukan PRD-60 dan OPS-63 tidak seimbang.


## C. Hanya memo, pos rinci, atau laten

### 61. Biaya kelompok penjualan seluruhnya dibagi ke toko, salesman, atau teknisi
- Letak: `BIAYA_TOKO`, `BIAYA_SALESMAN`, `BIAYA_TEKNISI_JASA`, `BIAYA_MEKANIK_UNIT`, `LABA_BENGKEL`
- Uraian: Pembilang memuat tenaga dasar yang bukan toko, salesman, atau teknisi. Gaji mekanik juga tampil di beban penjualan, bukan beban pokok jasa.
- Paket sumber: OPS-28, OPS-30, OPS-32, OPS-34. Ikut kena: E1 lain dengan memo sejenis
- Dampak per bulan (Jan / Feb / Mar): OPS-32 471 jt dibagi penuh, teknisi hanya 4,69 dari 70,69 orang (CELAH-REGISTRY)
- Mengubah: memo; letak gaji mekanik penyajian laporan. Status: SUDAH TERCATAT (OPS-28 no. 3, OPS-30 no. 2, OPS-32 no. 1, OPS-34 no. 4)
- Usul (usulan): perbaiki: pembilang tanpa tenaga dasar
- Bukti: klaim penulis, belum diperiksa

### 62. Penjualan hilang dikali jumlah kanal
- Letak: `L3.OPS30.PENJUALAN_HILANG`
- Uraian: Jumlah per kanal diulang tiga kali.
- Paket sumber: OPS-30. Ikut kena: tidak ada
- Dampak per bulan (Jan / Feb / Mar): 1.571 jt lawan 524 jt Januari (CELAH-REGISTRY)
- Mengubah: memo. Status: SUDAH TERCATAT (OPS-30 no. 1)
- Usul (usulan): perbaiki
- Bukti: klaim penulis, belum diperiksa

### 63. Kebocoran unit menjumlah saldo dengan arus
- Letak: `L3.OPS36.KEBOCORAN_UNIT`
- Uraian: Saldo penyisihan dijumlah dengan arus bulanan susut, rusak, dan klaim.
- Paket sumber: OPS-36. Ikut kena: tidak ada
- Dampak per bulan (Jan / Feb / Mar): tidak dihitung penulis
- Mengubah: memo. Status: BARU
- Usul (usulan): perbaiki: pakai beban penyisihan bulan itu
- Bukti: klaim penulis, belum diperiksa

### 64. Biaya landed menghitung biaya masuk dua kali; margin salah label; laba rugi kurs berlabel pos laporan
- Letak: `L3.OPS35.LANDED_AKTUAL`, `GROSS_MARGIN_RP`, `MARGIN_PER_ORDER`, `LABA_RUGI_KURS`
- Uraian: `HARGA_BELI` sudah memuat biaya masuk. Margin per order sebenarnya jumlah rupiah sebulan. Laba rugi kurs bila dibukukan terhitung ganda.
- Paket sumber: OPS-35. Ikut kena: tidak ada
- Dampak per bulan (Jan / Feb / Mar): biaya ganda 800 sampai 8.000 rupiah per unit; kurs 92 jt Feb, 36 jt Mar
- Mengubah: memo. Status: BARU untuk biaya ganda; lainnya SUDAH TERCATAT (OPS-35 no. 2 sampai 4)
- Usul (usulan): perbaiki rumus dan label
- Bukti: terperiksa dari keluaran mesin (biaya per unit dan kurs)

### 65. Laba unit baru mengurangkan selisih BBN dua kali dan menambah refund ke semua unit
- Letak: `L3.OPS34.MARGIN_UNIT_BARU`, `BUNGA_STOK_UNIT`
- Uraian: Selisih BBN sudah ada di biaya unit; unit tunai juga mendapat refund.
- Paket sumber: OPS-34. Ikut kena: tidak ada
- Dampak per bulan (Jan / Feb / Mar): 300 ribu per unit baru
- Mengubah: memo. Status: BARU untuk BBN; refund SUDAH TERCATAT (OPS-34 no. 5)
- Usul (usulan): perbaiki
- Bukti: klaim penulis, belum diperiksa

### 66. Laba kotor per kg memakai jumlah muatan antar kanal
- Letak: `L3.OPS39.GP_PER_KG`
- Uraian: Penyebut menjumlah muatan per shipment dua kanal, jadi hasil sekitar separuh (180 lawan 353 per kg).
- Paket sumber: OPS-39. Ikut kena: tidak ada
- Dampak per bulan (Jan / Feb / Mar): tidak dihitung penulis
- Mengubah: memo dan pos rinci. Status: BARU
- Usul (usulan): perbaiki: rata-rata tertimbang shipment
- Bukti: klaim penulis, belum diperiksa

### 67. Overhead armada seluruhnya jatuh ke pickup
- Letak: E6; `MARGIN_LAYANAN`
- Uraian: Moda berpengangkut luar tanpa overhead, sehingga laba per moda menyesatkan.
- Paket sumber: OPS-39. Ikut kena: E6 dengan layanan vendor
- Dampak per bulan (Jan / Feb / Mar): margin pickup −129 / −345 / −106 ribu per shipment (CELAH-REGISTRY)
- Mengubah: pos rinci. Status: SUDAH TERCATAT (OPS-39 no. 4)
- Usul (usulan): blok basis alokasi alternatif yang netral
- Bukti: klaim penulis, belum diperiksa

### 68. Pendapatan kapal per hari memuat kapal carteran; biaya per hari tanpa kapal kelolaan
- Letak: `L3.OPS38.TCE_HARI`, `PENY_HARI`, `BIAYA_KAPAL_HARI`, `BBM_VOYAGE`, `BIAYA_VOYAGE`
- Uraian: Sewa vendor tidak dikurangkan dan harinya tidak dihitung; memo lain tanpa penyusutan unit, selisih pakai, atau indeks.
- Paket sumber: OPS-38. Ikut kena: tidak ada
- Dampak per bulan (Jan / Feb / Mar): 23,9 dari 86,9 jt per hari berasal dari carteran (kapal kargo umum, Januari)
- Mengubah: memo. Status: BARU
- Usul (usulan): perbaiki: pisahkan carteran
- Bukti: klaim penulis, belum diperiksa (nilai total 86,9 jt terperiksa)

### 69. Memo armada truk tidak menyambung ke beban
- Letak: `L3.OPS37.LF`, `MARGIN_VENDOR_TRIP`, `BBM_TRIP`, `PIUTANG_POD`, `MT_KM`
- Uraian: Tonase, surcharge, selisih pakai, indeks, dan penyusutan memakai dasar berbeda dari pos bebannya; label "belum tertagih" berisi seluruh piutang.
- Paket sumber: OPS-37. Ikut kena: tidak ada
- Dampak per bulan (Jan / Feb / Mar): tidak dihitung penulis
- Mengubah: memo. Status: BARU
- Usul (usulan): perbaiki label dan dasar
- Bukti: klaim penulis, belum diperiksa

### 70. Memo peredaran gas
- Letak: `L3.OPS42.HARI_PIUTANG`, `ANGKUT_PER_UNIT`, `ASET_TABUNG_TRUK`, `L2.IF.VOL_JUAL`
- Uraian: Hari piutang memakai piutang termasuk PPN; aset tabung memuat seluruh register dan tidak memuat unit baru; volume antarmuka menjumlah liter dengan trip. Unit-hari tabung dinolkan lewat hari servis, dan premi asuransi tabung jatuh ke truk.
- Paket sumber: OPS-42. Ikut kena: multi-engine E1 dan E6 bila `L1.8.KIRIM_UNIT` diisi
- Dampak per bulan (Jan / Feb / Mar): premi asuransi tabung 10 jt per bulan salah kelas
- Mengubah: memo dan pos rinci. Status: BARU (aset unit baru dan unit-hari tabung SUDAH TERCATAT, OPS-42 no. 1 dan 5)
- Usul (usulan): perbaiki; volume antarmuka hanya engine penjual
- Bukti: klaim penulis, belum diperiksa

### 71. Laba kotor per kWh memuat beban konstruksi
- Letak: `L3.PRD77.LABA_KOTOR_KWH`, `BIAYA_PER_KWH`
- Uraian: Beban konstruksi ikut, pendapatannya tidak; bunga efektif juga tidak.
- Paket sumber: PRD-77. Ikut kena: tidak ada
- Dampak per bulan (Jan / Feb / Mar): beban konstruksi 9 / 6 / 12 M
- Mengubah: memo. Status: SUDAH TERCATAT (PRD-77 no. 2)
- Usul (usulan): perbaiki
- Bukti: terperiksa dari keluaran mesin (beban konstruksi)

### 72. Permintaan kapasitas tanpa selektor kanal, dan porsi bersama tidak dipaksa berjumlah satu
- Letak: `L3.PRD77.PERMINTAAN_KAPASITAS`, porsi bersama PRD-77
- Uraian: Dengan dua kanal kapasitas terbagi rata; porsi E3 dan E5 yang tidak berjumlah 1 menghilangkan atau menggandakan biaya.
- Paket sumber: PRD-77. Ikut kena: multi-engine lain untuk porsi
- Dampak per bulan (Jan / Feb / Mar): nol di masukan ini
- Mengubah: laten. Status: SUDAH TERCATAT (PRD-77 no. 1); porsi BARU
- Usul (usulan): selektor kanal dan cek porsi
- Bukti: klaim penulis, belum diperiksa

### 73. Memo denda dan label liabilitas denda
- Letak: `L3.PRD60.FSLI_19`, `FSLI_15`, `FSLI_16`, `KURS_BEDA_MEMO`
- Uraian: Pengurang pendapatan memo tidak memuat penyesuaian kumulatif saat denda naik; label liabilitas dan selisih kurs tidak punya pos.
- Paket sumber: PRD-60. Ikut kena: tidak ada
- Dampak per bulan (Jan / Feb / Mar): memo denda 46 / 74 / 79 jt
- Mengubah: memo. Status: BARU
- Usul (usulan): perbaiki label
- Bukti: terperiksa dari keluaran mesin (nilai memo)

### 74. Hari henti turnaround berlaku untuk ketiga unit
- Letak: `L3.PRD80.HENTI_TOTAL`
- Uraian: Blending dan amonia-urea ikut berhenti 10 hari; laporan tidak berubah karena penentu tetap unit utama.
- Paket sumber: PRD-80. Ikut kena: tidak ada
- Dampak per bulan (Jan / Feb / Mar): nol
- Mengubah: memo utilisasi. Status: BARU
- Usul (usulan): blok penanda unit yang ikut turnaround
- Bukti: klaim penulis, belum diperiksa

### 75. Jumlah item kecil yang tidak mengubah laporan
- Letak: PRD-59: umur dan volume blok muda direset, label peternakan, porsi kanal kayu 34 digit; PRD-60: `KOEF` tanpa kontrak, `PEMILIK_R*` terikat nama; OPS-27, OPS-28, OPS-29, OPS-36: ukuran drop, baris kembar, `KLAIM_TERBUKA` kembar; PRD-13: `BIAYA_LANDED_CABANG`, `NILAI_MASUK`; OPS-32: `PENDAPATAN_PRINSIPAL_RP`, `TAGIHAN_LEASING`; OPS-29: `HPP_PER_UNIT`; OPS-36: `SELISIH_HARGA_PRINSIPAL` lepas dari harga
- Uraian: Label, baris kembar, atau tautan yang tidak ada.
- Paket sumber: paket yang disebut. Ikut kena: E1 untuk ukuran drop
- Dampak per bulan (Jan / Feb / Mar): nol
- Mengubah: memo. Status: sebagian besar SUDAH TERCATAT; BARU: `PEMILIK_R*`, `NILAI_MASUK`, `PENDAPATAN_PRINSIPAL_RP`
- Usul (usulan): perbaiki label saat registry dibuka lagi
- Bukti: klaim penulis, belum diperiksa

### 76. Pembagi tanpa penjaga dan cek pembanding di bulan BP
- Letak: semua lapis; mis. `FAKTOR_SERAP`, `PROGRES_KUM`, `HARGA_KONTRAK`, `AMORT_TOP`, `GARANSI_DARI_SERVIS`, `L3.PRD59.FSLI_21`
- Uraian: Tidak ada yang nol di masukan ini. Cek pembanding aktual tidak dijaga status bulan.
- Paket sumber: PRD-47, PRD-60, PRD-77, PRD-80, PRD-59, OPS-28, OPS-32. Ikut kena: semua
- Dampak per bulan (Jan / Feb / Mar): nol
- Mengubah: laten. Status: SUDAH TERCATAT (PENJAGA-PEMBAGI)
- Usul (usulan): ikut paket penjaga pembagi
- Bukti: klaim penulis, belum diperiksa

## D. Batas dan pengamatan
- Dampak dihitung satu per satu, tanpa efek berantai ke pajak, persediaan, atau kas. Tidak ada simulasi registry yang diperbaiki.
- "Ikut kena" didasarkan pada engine yang sama di `backtest/*/paket`; yang diberi angka saja yang benar-benar diperiksa.
- Status dicari dengan `grep` di dua berkas pembanding. Temuan yang hanya ada di `CATATAN-PAKET.md` atau `SERAH-TERIMA` bisa terhitung BARU di sini.
- Pengamatan pengumpul, belum ditelusuri: di kebanyakan paket yang memuat E2, E3, E5, atau E8 jumlah akun laba rugi TB berbeda dari laba bersih kumulatif di luar `IDLE` (PRD-80 55.856 jt, PRD-77 10.632 jt, PRD-59 3.610 jt, PRD-47 827 jt sesudah `IDLE`, Januari). Bisa jadi ini akun yang memang reklasifikasi; kecuali PRD-60, penyebabnya belum dicari. Di paket yang hanya memuat E1, E6, atau keduanya (juga OPS-44) selisihnya tepat sebesar `IDLE`.
- Bagian "Cabang tak teruji" tidak diringkas di sini.
