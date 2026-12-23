## F. Beban penjualan

**K-40† Pengiriman lapis umum.** Kosong (nol). Bila diisi: (kapasitas-km terjual + perjalanan) per kanal × ongkos kirim per unit, kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.KIRIM_UNIT (kosong).

**K-41† Komisi lapis umum.** Kosong (nol); komisi agen paket ini lewat K-13. Bila diisi: pendapatan bersih kanal (K-16, termasuk kompensasi) × persen komisi.
Input: L1.8.KOMISI_PCT (kosong).

**K-42 Promosi.** Dasar promosi × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain; tidak masuk akrual.
Input: L1.8.PROMOSI_DASAR.

**K-43† Listing.** Kosong (nol).
Input: L1.8.LISTING (kosong).

**K-44† Isi beban penjualan.** Pengiriman (nol) + komisi lapis umum (nol) + promosi (K-42) + listing (nol) + biaya SDM kelompok JUAL (K-58) + penyusutan aset register bertujuan JUAL (kendaraan operasional) + beban kerugian piutang (K-90, bisa negatif) + beban penjualan kanal (K-13).

---

## G. Beban umum dan administrasi

**K-45† Isi beban umum.**
- 14 pos beban umum tunai, masing-masing dasar × indeks inflasi: sewa kantor jangka pendek, listrik dan air kantor, telepon dan internet, ATK, perjalanan, jasa profesional, perizinan, asuransi non-pabrik, TI, pemeliharaan kantor dan kendaraan, representasi, sumbangan, administrasi bank, dan lain-lain. Di masukan ini sepuluh pos diisi untuk satu departemen (yang kosong: pemeliharaan kantor, representasi, sumbangan, lain-lain); jumlah dasarnya 363 juta per bulan. Semuanya kena PPN masukan, masuk akrual, dan masuk utang lain-lain (K-92).
- Biaya SDM kelompok UMUM.
- Penyusutan aset register dan aset hak guna bertujuan UMUM (hanya peralatan kantor).
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-65).
- Alokasi biaya bersama dari entitas lain = biaya bersama × porsi entitas (250 juta × 25% = 62,5 juta per bulan), tidak diindeks. Dibayar tunai di bulan yang sama dan tidak kena PPN. Ini **bukan** biaya bersama kedua engine (K-150).

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PERJALANAN_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.TI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.BANK_DASAR, L1.10.LAIN_UMUM_DASAR (semuanya per departemen), L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

---

## H. Sumber daya manusia

**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (awak kapal dan petugas terminal, satu kumpulan), TIDAK_LANGSUNG, STAF_PABRIK, JUAL, UMUM. Jumlah orang bulanan = jumlah dasar (262, 40, 15, 25, 20) + jumlah khusus (kosong). Awak menurut kapal (K-118) dan kebutuhan operator terminal (K-23) tidak mengubahnya.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS (kosong).

[[K-51]]

**K-52† Premi awak (upah variabel).** Hanya untuk kelompok LANGSUNG. Jumlahnya = jumlah atas kelas dan kanal dari (perjalanan, K-112 × premi awak per perjalanan) × indeks upah × (1 + skenario upah). Januari: 330 × 150.000 + 310 × 200.000 = 111.500.000. Jam pekerja harian per perjalanan kosong, jadi tarif jam harian yang terisi tidak menghasilkan biaya. E5 tidak menyumbang (K-23). Tidak ada biaya shift tambahan di kedua engine.
Input: L3.OPS79.PREMI_AWAK_PERJALANAN (mengisi L2.E6.PREMI_LAYANAN; jangan mengisi L2.E6.PREMI_LAYANAN), L1.9.TARIF_JAM_HARIAN; kosong: L2.E6.JAM_ORANG_LAYANAN.

[[K-53]]

**K-54† Bonus.** Sama dengan THR, memakai faktor bonus (2 untuk UMUM, 1 untuk kelompok lain) dan bulan bonus (di masukan: 12). Karena bulan bonus di luar horizon, utang bonus terus bertambah dan tidak ada pembayaran.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

[[K-55]]

**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + premi awak bulan itu, hanya LANGSUNG) × hari gaji belum dibayar ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diisi langsung (45 juta). Seluruhnya di beban umum (tidak dialokasi ke engine) dan bersifat nonkas. Pembayaran pesangon (Februari 60 juta) mengurangi liabilitas dan kas. Pengukuran kembali (positif = liabilitas naik; Maret 20 juta) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + premi awak (K-52, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
- LANGSUNG: 30% ke upah langsung E5 (K-33), 70% ke upah awak E6 (K-133);
- TIDAK_LANGSUNG: 30% ke pool 1 E5 (K-29), 70% ke pool 1 E6 (K-129);
- STAF_PABRIK: 30% ke pool 2 E5, 70% ke pool 2 E6;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

[[K-60]]

**K-61† Belanja modal dan aset dalam penyelesaian.** Belanja modal register dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu dipindah ke harga perolehan. Di masukan ini gangway dan peralatan sandar baru dibelanjakan Januari (1,5 M) dan siap pakai Februari, jadi AdP akhir Januari 1,5 M lalu nol.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Berhenti setelah umur habis. AdP tidak disusutkan. Di masukan ini per bulan: dermaga dan terminal 100.000.000; peralatan terminal dan tiket 50.000.000; gangway baru (1.500 − 100 juta) ÷ 96 = 14.583.333 mulai Februari; kendaraan operasional 11.458.333; peralatan kantor 16.666.667. Penyusutan per tujuan:
- PABRIK (tiga aset pertama) dibagi 30 : 70 ke pool 3 kedua engine (K-29, K-129), bukan menurut pemakai asetnya;
- JUAL (kendaraan operasional) ke beban penjualan;
- UMUM (peralatan kantor) ke beban umum.

Kapal milik sendiri dan docking tidak ada di register ini (K-128, K-128a).
Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63† Pelepasan aset tetap.** Tidak ada pelepasan di masukan ini (nol). Bila ada: harga perolehan dan akumulasi per akhir bulan lalu dihapus, aset tidak disusutkan bulan itu, dan laba = hasil − nilai buku di pendapatan (beban) lain-lain.
Input (kosong): L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64† Sewa kapal (PSAK 116).** Satu sewa, kapal roro (tujuan **PABRIK**), sudah berjalan **sejak Juli 2026**: 380 juta per bulan dibayar di muka, 60 bulan, diskonto 10% setahun. Aset hak guna dan liabilitasnya masuk lewat saldo pembuka; tidak ada penambahan di horizon.
- Bunga bulan itu = saldo liabilitas akhir bulan lalu × tarif diskonto ÷ 12. Liabilitas akhir = awal + bunga − pembayaran.
- Penyusutan aset hak guna = nilai kini awal ÷ masa sewa (60). Nilai kini awal **dihitung ulang** dari pembayaran bulan itu: anuitas **di muka** sebesar pembayaran bulanan selama 60 bulan dengan tarif bulanan 10% ÷ 12 = 18.033.880.564, jadi penyusutan 300.564.676 per bulan. Angka ini tidak diambil dari saldo pembuka aset hak guna.
- Aset hak guna akhir = awal − penyusutan. Karena tujuannya PABRIK, penyusutannya masuk pool 3 **kedua** engine, 30 : 70.
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ sisa masa saldo awal bila diisi, atau ÷ masa manfaat bila **kosong**. Di masukan ini sisa masa kosong: 200 juta ÷ 12 = 16.666.667, ditambah pembayaran Januari 1,2 M ÷ 12 = 100.000.000, jadi 116.666.667 per bulan.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL (kosong).

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai, 14 pos K-45 + overhead tunai E5, K-38 + overhead tunai E6, K-138) bulan itu × hari akrual ÷ hari kalender. Tunjangan awak (K-124), pembelian makanan, bahan bakar, dan komponen, beban penjualan, premi awak, dan pengeluaran aset tidak masuk dasar akrual. Akrual tanpa PPN. Saldo pembuka akrual dipakai apa adanya dari masukan dan tidak dihitung ulang, jadi perubahan saldo Januari, dan karena itu kas Januari, bisa memuat penyesuaian sekali. Hari akrual dan hari utang lain-lain (K-92) adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
Input: L1.12.HARI_AKRUAL.

**K-67 Provisi umum.** Beban provisi (Februari 80 juta) disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian (Maret 30 juta) mengurangi saldo provisi dan kas, tanpa PPN. Saldo = awal + beban − pemakaian. Terpisah dari provisi pengembalian kapal sewa (K-17a).
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

[[K-68]]

---

## K. Pendanaan

[[K-70]]

**K-71† Rekening koran (revolver) dan kas minimum.** Ada satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver. Bila kas itu di bawah kas minimum (6 M), revolver ditarik sebesar kekurangannya, paling banyak sampai sisa plafon (plafon − saldo revolver akhir bulan lalu). Bila di atas kas minimum, kelebihannya dipakai melunasi revolver, paling banyak sebesar saldo revolver akhir bulan lalu. Bunga revolver mengikuti K-70. Di masukan ini revolver tidak bergerak di Januari dan Februari; di Maret kas sebelum revolver 1.706.931.559, jadi ditarik 4.293.068.441 dan kas akhir tepat 6 M. Penarikan itu belum berbunga di Maret.
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

**K-72† Ekuitas.** Setoran modal menambah modal disetor dan kas (pendanaan). Dividen mengurangi saldo laba dan dibayar tunai di bulan yang sama (pendanaan), tanpa utang dividen. Saldo laba akhir = awal + laba bersih − dividen. Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu. Di masukan ini dividen 3 M dibayar Maret; tidak ada setoran modal.
Input: L1.13.SETOR_MODAL (kosong), L1.13.DIVIDEN.

---

## L. Pajak

**K-80† PPN keluaran.** Dasar per kanal = pendapatan neto kanal (K-16, **tanpa** kompensasi layanan publik) − tiket di muka yang diperhitungkan bulan itu + penerimaan tiket di muka bulan itu (K-18). PPN keluaran = jumlah atas kanal dari (dasar × porsi kena PPN kanal, di masukan ini 1 untuk ketiganya) × tarif PPN. Jadi PPN atas tiket di muka terutang saat uang diterima. Di masukan ini 2.121.964.955; 1.257.918.757; 2.113.254.681. Tidak kena PPN keluaran: kompensasi layanan publik, pungutan (K-19b), uang jaminan yang dipotong, dan klaim asuransi yang pulih.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian makanan, bahan bakar, dan komponen (K-26, K-122) + dasar pembelian non-bahan + belanja modal register (K-61) + pengeluaran docking dan pembelian kapal (K-128, K-128a) + pekerjaan pengembalian kapal sewa yang dibayar (K-17a). Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead tunai E5 (K-38) + overhead tunai E6 (K-138) + pengiriman (nol) + promosi + listing (nol) + beban penjualan kanal (K-13). PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan (90%). Satu porsi berlaku untuk semua jenis pembelian.

Tidak masuk dasar PPN masukan: tunjangan awak (dibayar tunai lewat kasbon, K-124), gaji, premi awak, BPJS, penyisihan dan akresi provisi, kompensasi penumpang, pungutan, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, pemakaian provisi umum, alokasi antarperusahaan, penyusutan, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif). Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Saldo **bertanda** (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Di masukan ini setoran 900 juta; 1.100.743.016; nol, dan saldonya 1.100.743.016; −1.643.831.980 (karena PPN masukan atas kapal); −718.016.555.

**K-83† PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif (40 juta per bulan) − rugi fiskal awal tahun (kosong). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruhnya). Di masukan ini kumulatif Februari rugi, jadi PPh tahun berjalan 360.080.242; 0; 299.253.692 dan beban pajak kini Februari **negatif** (−360.080.242).
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL (kosong).

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 (350 juta per bulan) dan pelunasan PPh 29 (Maret 600 juta) dibayar tunai. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96); tidak dipindah ke aset. Di masukan ini 610.080.242; −100.000.000; −750.746.308. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi langsung. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi. Di masukan ini saldonya aset dan naik setiap bulan, jadi ada **manfaat** 10, 10, 15 juta (beban negatif, menambah laba).
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86† PPh final.** Tidak ada penghasilan final di OPS-79 (nol).

[[K-87]]

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = (pendapatan neto kanal, K-16, **tanpa** kompensasi layanan publik − tiket di muka yang diperhitungkan bulan itu, K-18) × (1 + porsi kena PPN × tarif PPN) × hari piutang (7, 30, 10) ÷ hari kalender. Contoh berjadwal, Januari: (9.570.000.000 − 2.398.082.500) × 1,11 × 7 ÷ 31. Cadangan kerugian per kanal = saldo piutang (termasuk PPN) × persen cadangan (0,5%, 2%, 1%). Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (di beban penjualan; negatif di Januari dan Februari). Aset kontrak (K-19a) dan piutang kompensasi (K-17) tidak mengurangi piutang dan tidak dicadangkan. Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91† Utang usaha.** Saldo = pembelian makanan, bahan bakar, dan komponen bulan itu (K-26, K-122) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain.** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Tunjangan awak (K-124), belanja modal, docking, pembelian kapal, dan pekerjaan pengembalian tidak menimbulkan utang. Saldo pembuka utang lain-lain dipakai apa adanya dari masukan dan tidak dihitung ulang, jadi perubahan saldo Januari, dan karena itu kas Januari, bisa memuat penyesuaian sekali.
Input: L1.14.DPO_LAIN.

**K-93† Uang muka.** Uang muka pemasok diisi sebagai saldo akhir bulan (5; 1,5; 1,6 M); perubahannya adalah arus kas operasi. Uang muka ini **tidak** otomatis dipakai saat kapal dibeli: pembelian Februari tetap 21 M di arus kas investasi. Uang muka pelanggan lapis umum kosong; tiket di muka ada di K-18.
Input: L1.14.UM_PEMASOK, L1.14.UM_PELANGGAN (kosong).

**K-94† Persediaan di neraca.** Persediaan = makanan E5 (K-27) + bahan bakar dan komponen E6 (K-123).

**K-95† Aset modal kerja.** Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (aset kontrak, K-19a; piutang kompensasi, K-17; kasbon, K-124; piutang klaim, K-127) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol). **PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96).
Input (kosong): L1.14.TALANGAN, L1.14.HARI_TAGIH_TALANGAN.

**K-96† Liabilitas modal kerja.** Utang usaha (K-91) + utang lain-lain (K-92) + uang muka pelanggan lapis umum (nol) + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi umum (K-67) + liabilitas operasi lain engine (tiket di muka, K-18; uang jaminan, K-19; pungutan, K-19b; provisi pengembalian, K-17a). Saldo PPN atau PPh yang lebih bayar mengurangi pos ini.

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih = jumlah ketiga kanal (K-16), termasuk kompensasi layanan publik
- − Beban pokok penjualan = beban pokok E5 (K-37) + beban pokok E6 (K-137)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: input lain-lain (15 juta di Februari) − beban provisi umum (K-67) + uang jaminan dipotong (K-19) − kompensasi penumpang (K-17b) + klaim asuransi pulih (K-127) + laba pelepasan aset (nol). Di masukan ini −12; −2; −8 juta
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman + bunga sewa + akresi provisi pengembalian (K-17a) − pendapatan bunga − laba selisih kurs (nol)
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain (= − pengukuran kembali imbalan kerja)
- = Laba komprehensif

Pendapatan bunga dan input lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset register + penyusutan aset hak guna + amortisasi docking (K-128) + penyusutan kapal kelolaan (K-128a), yaitu **seluruh** penyusutan bulan itu: 1.625.356.343; 1.727.439.676; 1.807.439.676. EBITDA = laba usaha + penyusutan total. Penyisihan pengembalian dan amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset register + aset dalam penyelesaian + aset hak guna + aset tetap kelolaan engine (K-128b) + saldo pajak tangguhan neto (**bertanda**, K-85).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan (di masukan ini negatif)
  - − laba pelepasan aset (nol)
  - − kenaikan aset modal kerja (K-95)
  - \+ kenaikan liabilitas modal kerja (K-96, termasuk penyisihan dan akresi provisi pengembalian, yang nonkas)
  - − pengukuran kembali imbalan kerja (menaikkan liabilitas imbalan kerja tanpa lewat laba; Maret 20 juta)

  Karena itu bunga, pajak, pungutan, uang jaminan, tiket di muka, kompensasi pemerintah yang diterima, pekerjaan pengembalian, uang muka pemasok, dan PPN atas pembelian (termasuk atas kapal dan docking) berada di operasi.
- **Investasi** = − belanja modal register − pengeluaran docking − pembelian kapal, semuanya tanpa PPN (hasil pelepasan nol): −1,5; −21; −2,4 M.
- **Pendanaan sebelum revolver** = pencairan pinjaman − angsuran − porsi pokok sewa + setoran modal − dividen.
- **Pendanaan** = pendanaan sebelum revolver + penarikan (pelunasan) revolver.
- **Arus kas bersih** = operasi + investasi + pendanaan.
- **Kas akhir** = kas awal + arus kas bersih.

[[K-104]]

---

