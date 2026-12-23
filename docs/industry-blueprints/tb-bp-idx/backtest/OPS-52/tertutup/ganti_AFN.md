**K-01 Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan jual adalah **orang-bulan ditempatkan**; jumlah orang, orang-bulan, set seragam, dan jam boleh pecahan. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Tarif per orang-bulan, harga seragam, biaya per kandidat, dan tarif jasa adalah harga **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, utang lain-lain, akrual, utang gaji, utang BPJS, aset kontrak). Pos yang dihitung ulang dari hari tidak punya saldo bulan lalu selain yang diisi di `saldo_awal.csv`; bila tidak diisi, saldo pembukanya nol.

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur (5, 4, 5), jadi 26, 24, dan 26 hari. Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan (mis. Minggu). Hari kerja dipakai untuk jam tersedia orang dan jam alat tersedia (K-10, K-11). Posisi kosong (K-12) dan semua saldo berbasis hari (piutang, utang, akrual, stok, aset kontrak) memakai hari **kalender**.
Input: L1.1.HARI_LIBUR.

**K-07 Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah yang diisi di Januari sudah berlaku penuh di Januari. Di masukan ini indeks inflasi 1,004; 1,010024; 1,01507412 dan indeks upah 1,06 di ketiga bulan. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), serta pool layanan tunai dasar dan tarif pool (K-29, K-29a).
- Diindeks upah: gaji pokok + tunjangan (K-51) dan tarif jam pekerja harian (K-52).
- Diindeks eskalasi kontrak, bukan inflasi atau upah: tarif per orang-bulan (K-13).
- Tidak diindeks (nilai nominal bulan itu): harga seragam, biaya per kandidat, beban penjualan khusus engine, uang muka kontrak diterima, biaya bersama, imbalan kerja, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08 Skenario.** Semua input skenario kosong di masukan ini (faktor 1). Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume dilayani dan ditagih, tidak termasuk orang-bulan tanpa tagihan (SKEN_VOL, K-12); tarif per orang-bulan (SKEN_HARGA, K-13); harga beli seragam (SKEN_BAHAN, K-24); utilitas operasi, bagian dasar dan bagian bertarif (SKEN_ENERGI, K-29, K-29a); dasar upah bulanan dan upah harian (SKEN_UPAH).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-40 Pengiriman.** Orang-bulan ditagih (volume setelah skenario, K-12 butir 4) per jenis klien × ongkos kirim per unit. Ongkosnya kosong di masukan ini, jadi pos ini **nol**.
Input: L1.8.KIRIM_UNIT (kosong).

**K-41 Komisi.** Pendapatan neto jenis klien (K-16, jumlah atas lini; tidak dikurangi bagian yang belum ditagih atau yang dilunasi dari uang muka) × persen komisi jenis klien itu (di masukan hanya `klien ritel`, 1%). Dibayar tunai di bulan yang sama, tanpa PPN masukan, tanpa utang, dan tanpa akrual.
Input: L1.8.KOMISI_PCT.

**K-42 Promosi.** Dasar promosi (8 juta) × indeks inflasi. Masuk dasar PPN masukan (K-81) dan utang lain-lain, tidak masuk akrual.
Input: L1.8.PROMOSI_DASAR.

**K-43 Listing dan program dagang tidak dipotong di faktur.** Kosong di masukan ini (nol).
Input: L1.8.LISTING (kosong).

**K-44 Isi beban penjualan.** Pengiriman (nol) + komisi (K-41) + promosi (K-42) + listing (nol) + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL (di masukan hanya kendaraan pemasaran, Januari dan Februari) + beban kerugian piutang (K-90; boleh negatif) + beban penjualan khusus engine (K-18, jumlah semua jenis klien). Beban penjualan khusus engine masuk dasar PPN masukan dan utang lain-lain.

**K-50 Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (tenaga tetap di daftar gaji), TIDAK_LANGSUNG, STAF_PABRIK (staf penyelia operasi), JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus; jumlah khusus kosong. LANGSUNG 484, 484, 492 orang; kelompok lain 8, 6, 6, dan 10 orang tetap sepanjang horizon. Jumlah orang LANGSUNG **diisi**, tidak mengikuti posisi kontrak, tenaga keluar, atau penambahan tenaga di lapis khusus. Tenaga pengganti dihitung di K-10, tidak menambah jumlah orang kelompok LANGSUNG, dan biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS (kosong), L1.9.KELOMPOK.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah (LANGSUNG dan TIDAK_LANGSUNG 5%, kelompok lain kosong) dan tidak terkait dengan jam lembur dibayar di K-10. Contoh LANGSUNG Januari: 484 × 4.700.000 × 1,06 × 1,05 = 2.531.852.400.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52 Upah harian tenaga pengganti.** Hanya untuk kelompok LANGSUNG, **di atas** gaji bulanannya. Upah harian = jumlah jam pekerja harian (K-10; hanya tenaga pengganti, sama dengan jam dibutuhkannya, **termasuk** jam untuk orang-bulan tanpa tagihan) × tarif jam harian (30.000) × indeks upah × (1 + skenario upah). Engine ini tidak punya upah borongan dan tidak punya biaya shift (K-11a), jadi angka ini sudah angka akhir yang masuk ke biaya SDM. Contoh Januari: 8.537,7464516 jam × 30.000 × 1,06 = 271.500.337,16.
Input: L1.9.TARIF_JAM_HARIAN; jamnya dari K-10.

**K-54 Bonus.** Sama dengan THR, memakai faktor bonus (**nol untuk LANGSUNG**, 0,5 untuk TIDAK_LANGSUNG, 1 untuk kelompok lain) dan bulan bonus (di masukan: 2). Jadi seluruh utang bonus (saldo pembuka + akrual Januari + akrual Februari) dibayar di Februari, dan di akhir Maret saldonya hanya akrual Maret.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan (22 juta) diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum dan bersifat nonkas. Pembayaran pesangon (35 juta di Februari) mengurangi liabilitas dan kas, tanpa beban. Pengukuran kembali (positif = liabilitas naik; 12 juta di Maret) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-61 Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo aset dalam penyelesaian (AdP) aset itu, termasuk belanja bulan itu, dipindah ke harga perolehan. Di masukan ini kendaraan patroli baru dibelanjakan Januari (280 juta) dan Februari (140 juta) dan siap pakai Februari: AdP 280 juta di akhir Januari dan nol sesudahnya.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62 Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis, dihitung dari bulan perolehan. Aset dalam penyelesaian tidak disusutkan. Nilai sisa yang kosong berarti nol. Penyusutan per tujuan:
- PABRIK (peralatan pos dan komunikasi, kendaraan antar-jemput, kendaraan patroli baru mulai Februari) ke pool penyusutan peralatan layanan (pool 3, K-29), lalu ke beban pokok lewat overhead per lini; tidak ada bagian yang masuk persediaan;
- JUAL (kendaraan pemasaran) ke beban penjualan;
- UMUM (peralatan kantor) ke beban umum.

Aset pengembangan kelolaan engine tidak dicatat di register ini (K-28). Jumlah unit peralatan di K-11 diisi tersendiri dan tidak dihitung dari register ini.
Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-66 Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai, 14 pos K-45 + overhead tunai engine) bulan itu × hari akrual (5) ÷ hari kalender. **Overhead tunai engine** = pool layanan tunai (pool 4–10, bagian dasar dan bagian bertarif, K-29a) + biaya rekrutmen semua lini (K-27) + biaya perjalanan dinas dan subkontraktor (nol). Akrual tanpa PPN.
Tidak masuk dasar akrual: pembelian seragam, komisi, promosi, beban penjualan khusus engine, biaya bersama, semua biaya SDM, dan kapitalisasi aset pengembangan. Hari akrual dan hari utang lain-lain (K-92) adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
Input: L1.12.HARI_AKRUAL.

**K-71 Rekening koran (revolver) dan kas minimum.** Ada satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver (+ efek kurs atas kas, nol). Bila kas itu di bawah kas minimum (1 miliar), revolver ditarik sebesar kekurangannya, paling banyak sampai sisa plafon (plafon 3,5 miliar − saldo revolver akhir bulan lalu). Bila kas itu di atas kas minimum, kelebihannya dipakai melunasi revolver, paling banyak sebesar saldo revolver akhir bulan lalu. Kas akhir = kas sebelum revolver + penarikan − pelunasan. Bunga revolver mengikuti K-70 (dari saldo akhir bulan lalu; saldo pembuka 400 juta). Penarikan dan pelunasan revolver masuk arus kas pendanaan. Pada masukan ini revolver dilunasi sebagian di Januari, ditarik di Februari, dan ditarik besar di Maret (THR dan dividen; kas sebelum revolver negatif), sehingga kas akhir **tepat 1 miliar di ketiga bulan**.
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

**K-80 PPN keluaran.** Terutang pada bulan penagihan, dan untuk uang muka kontrak pada bulan **diterima**. Dasar = (**dasar tagihan** per jenis klien (K-19 butir 5, bukan pendapatan neto) + **uang muka kontrak diterima** bulan itu (K-19 butir 2)) × porsi kena PPN jenis klien itu (1 untuk keempatnya). PPN keluaran = dasar × tarif PPN (11%), atas **seluruh** tagihan, bukan hanya atas markup atau imbalan jasa. Pendapatan yang diakui dari uang muka tidak dikenai PPN lagi, karena sudah keluar dari dasar tagihan. **Saldo pembuka uang muka kontrak dianggap sudah dipungut PPN-nya sebelum horizon.** Contoh klien ritel Maret: (712.610.847,48 + 120.000.000) × 11%. PPN atas uang muka diterima tunai pada bulan yang sama (tidak masuk piutang) dan disetor bulan berikutnya (K-82). Penagihan ulang biaya perjalanan (K-15), bila ada, seluruhnya ditambahkan ke dasar tanpa porsi; di masukan ini nol.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81 PPN masukan dan dasar pembelian non-bahan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. PPN masukan = (pembelian bahan + dasar pembelian non-bahan + belanja modal register aset, K-61) × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan (90%). Satu porsi berlaku untuk semua jenis pembelian.
- Pembelian bahan = nilai pembelian seragam (K-24), yaitu nilai yang **dibeli**, bukan yang dipakai.
- Dasar pembelian non-bahan = 14 pos beban umum tunai (K-45) + overhead tunai engine (K-66: pool 4–10 dan biaya rekrutmen) + pengiriman (nol) + promosi (K-42) + listing (nol) + beban penjualan khusus engine (K-18).

Kapitalisasi aset pengembangan (K-28) **tidak** masuk dasar. Tidak masuk juga: gaji, upah, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi biaya bersama, penyusutan dan amortisasi, dan pajak. PPN yang tidak dapat dikreditkan (10%) tidak ditambahkan ke beban mana pun.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82 Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif; saldo pembuka 330 juta disetor Januari); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo **bertanda** (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Di masukan ini saldonya positif di ketiga bulan.

**K-84 Pembayaran PPh dan utang PPh.** Angsuran PPh 25 (40 juta per bulan) dan pelunasan PPh 29 (20 juta di Maret) dibayar tunai sesuai input bulanan. Utang PPh akhir = awal (25 juta) + beban pajak kini − PPh 25 − PPh 29. Saldo **bertanda** (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Di masukan ini saldonya positif di Januari dan **negatif** di Februari dan Maret; saldo negatif itu mengurangi liabilitas modal kerja. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-90 Piutang usaha dan cadangan kerugian.** Saldo piutang per jenis klien = **dasar tagihan** jenis klien bulan itu (K-19 butir 5, bukan pendapatan neto; uang muka kontrak diterima **tidak** termasuk karena diterima tunai) × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. DSO klien manufaktur 45, perkantoran 30, ritel 60, dan jasa keuangan 30 hari; faktor hari boleh di atas 1 (mis. 60 ÷ 31), dan saldo tetap dihitung dari tagihan bulan itu saja. Piutang termasuk PPN dan tidak dikurangi komisi atau beban penjualan; aset kontrak (K-19) tidak dikurangkan lagi. Cadangan kerugian per jenis klien = saldo piutang × persen cadangan. Beban kerugian piutang bulan itu = jumlah cadangan akhir − jumlah cadangan bulan lalu (negatif = pemulihan, terjadi di Maret); disajikan di beban penjualan (K-44) dan nonkas. Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.
Saldo awal: L1.14.PIUTANG dan L1.14.CKPN_SALDO per jenis klien.

**K-91 Utang usaha bahan.** Saldo = nilai pembelian seragam bulan itu (K-24, K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan (30) ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-94 Persediaan di neraca.** Persediaan = saldo Rp seragam dan perlengkapan (K-25). Tidak ada barang dalam proses, barang jadi, atau penyisihan penurunan nilai.

**K-95 Aset modal kerja.** Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (aset kontrak semua jenis klien, K-19; uang muka dinas nol, K-26) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol). **PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap bertanda di liabilitas modal kerja (K-96).
Input: L1.14.TALANGAN, L1.14.HARI_TAGIH_TALANGAN (keduanya kosong).

**K-56 Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian bulan itu, hanya LANGSUNG) × hari gaji belum dibayar (5) ÷ hari kalender, untuk **kelima** kelompok termasuk LANGSUNG. Ini **satu-satunya** utang gaji di model; engine tidak mencatat utang gaji tenaga langsung tersendiri. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor (10) ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-96 Liabilitas modal kerja.** Utang usaha bahan (K-91) + utang lain-lain (K-92) + uang muka pelanggan lapis umum (nol) + akrual + utang THR + utang gaji (K-56) + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain engine (**hanya** liabilitas kontrak semua jenis klien, K-19; nol di akhir tiap bulan pada masukan ini).

**K-103 Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset register (K-63; rugi ditambahkan)
  - − kenaikan aset modal kerja (K-95, termasuk persediaan, piutang neto, aset kontrak, uang muka dinas, dan biaya dibayar di muka)
  - \+ kenaikan liabilitas modal kerja (K-96, termasuk liabilitas kontrak)
  - − pengukuran kembali imbalan kerja (12 juta di Maret: pos nonkas yang menaikkan liabilitas imbalan kerja tanpa lewat laba, jadi dikurangkan)
  - − laba selisih kurs nonkas
  - − perubahan nilai wajar derivatif di laba rugi + kas derivatif

  Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal), uang muka kontrak diterima beserta PPN-nya, dan pembayaran biaya dibayar di muka berada di operasi. Biaya SDM yang dikapitalisasi tidak ada di laba bersih dan tidak ada di operasi; ia muncul di investasi.
- **Investasi** = hasil pelepasan aset tetap register − belanja modal register (tanpa PPN) − biaya pengembangan yang dikapitalisasi bulan itu (K-28).
- **Pendanaan sebelum revolver** = pencairan pinjaman − angsuran − porsi pokok sewa + setoran modal − dividen.
- **Pendanaan** = pendanaan sebelum revolver + penarikan (pelunasan) revolver.
- **Arus kas bersih** = operasi + investasi + pendanaan.
- **Kas akhir** = kas awal + arus kas bersih (+ efek kurs atas kas, langsung ke kas).
