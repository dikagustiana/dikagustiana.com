## F. Beban penjualan

**K-40† Pengiriman lapis umum.** Kosong (nol) di OPS-38: tidak ada ongkos kirim di luar voyage. Bila diisi: voyage terjual (K-12) per jenis kontrak × ongkos kirim per voyage, kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.KIRIM_UNIT (kosong).

**K-41† Komisi.** Pendapatan neto jenis kontrak (K-16) × persen komisi jenis kontrak itu. Di masukan ini hanya voyage spot, 1,25%. Dibayar tunai di bulan yang sama, tanpa PPN masukan dan tanpa utang.
Input: L1.8.KOMISI_PCT.

**K-42 Promosi.** Dasar promosi × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.PROMOSI_DASAR.

**K-43† Listing dan program dagang tidak dipotong di faktur.** Nominal per jenis kontrak per bulan, tidak diindeks. Di masukan ini hanya voyage spot, 75 juta di Februari. Kena PPN masukan dan masuk utang lain-lain; tidak masuk akrual.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Pengiriman lapis umum (nol) + komisi (K-41) + promosi (K-42) + listing (K-43) + biaya SDM kelompok JUAL (K-58) + penyusutan aset register bertujuan JUAL (kendaraan pemasaran, Januari dan Februari saja) + beban kerugian piutang (K-90, bisa negatif) + beban penjualan khusus engine (K-18, jumlah semua jenis kontrak). Beban penjualan khusus engine kena PPN masukan dan masuk utang lain-lain.

---

## G. Beban umum dan administrasi

**K-45† Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi: sewa kantor jangka pendek, listrik dan air kantor, telepon dan internet, ATK, perjalanan, jasa profesional, perizinan, asuransi non-pabrik, TI, pemeliharaan kantor dan kendaraan, representasi, sumbangan, administrasi bank, dan lain-lain. Di masukan ini tujuh pos diisi (sewa kantor, listrik dan air, telepon dan internet, ATK, jasa profesional, TI, administrasi bank) untuk dua departemen; jumlah dasarnya 61 juta per bulan. Semuanya kena PPN masukan, masuk akrual, dan masuk utang lain-lain (K-92).
- Biaya SDM kelompok UMUM.
- Penyusutan aset tetap dan aset hak guna bertujuan UMUM.
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-65).
- Alokasi biaya bersama dari entitas lain = biaya bersama × porsi entitas (di masukan ini 20 juta × 25% = 5 juta per bulan), tidak diindeks. Alokasi ini dibayar tunai di bulan yang sama dan tidak kena PPN.

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PERJALANAN_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.TI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.BANK_DASAR, L1.10.LAIN_UMUM_DASAR (semuanya per departemen), L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

---

## H. Sumber daya manusia

**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (awak kapal), TIDAK_LANGSUNG, STAF_PABRIK (staf armada, pangkalan, dan bengkel), JUAL, UMUM. Jumlah orang bulanan = jumlah dasar (210, 20, 15, 10, 20) + jumlah khusus (kosong). Jumlah awak diisi langsung sebagai orang kelompok LANGSUNG; kebutuhan awak (K-11: 206 lalu 215 orang) tidak mengubahnya. Pekerja harian tidak dihitung per orang; biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS (kosong).

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah (diisi untuk LANGSUNG 10% dan TIDAK_LANGSUNG 5%).
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian dan premi awak.** Hanya untuk kelompok LANGSUNG. Jam awak harian total = jumlah atas kelas dan jenis kontrak dari (voyage **armada sendiri**, K-12 × jam awak harian per voyage). Upah harian dan premi = (jam awak harian total × tarif jam harian + jumlah atas kelas dan jenis kontrak dari (voyage armada sendiri × premi awak per voyage)) × indeks upah × (1 + skenario upah). Di masukan ini jam awak harian hanya di kapal kargo umum, voyage spot (40 jam), dan premi hanya di tug dan tongkang, kontrak angkut (3 juta). Contoh Januari: (4,5 × 40 × 30.000 + 22 × 3.000.000) × 1,05 = 74.970.000. Engine ini tidak punya biaya shift (K-11a).
Input: L2.E6.JAM_ORANG_LAYANAN, L1.9.TARIF_JAM_HARIAN, L2.E6.PREMI_LAYANAN.

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok. Pada bulan pembayaran THR (nomor bulan kalender 1–12; di masukan: 3), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54 Bonus.** Sama dengan THR, memakai faktor bonus dan bulan bonus (di masukan: 2, jadi utang bonus nol di akhir Februari dan mulai terakru lagi di Maret).
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55 BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas (di masukan ini batas hanya untuk Kesehatan 12 juta dan JP 10 juta). Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur. Iuran bagian karyawan dan potongan PPh 21 tidak dimodelkan terpisah. Iuran atas upah harian dan premi tidak dihitung (lingkup model).
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56 Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan premi bulan itu, hanya LANGSUNG) × hari gaji belum dibayar ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum (tidak dialokasi ke armada) dan bersifat nonkas. Pembayaran pesangon mengurangi liabilitas dan kas. Pengukuran kembali (positif = liabilitas naik) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian dan premi (K-52, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
- LANGSUNG ke upah awak per kelas (K-33), lalu ke beban pokok penjualan bulan itu;
- TIDAK_LANGSUNG ke pool 1 (K-29);
- STAF_PABRIK ke pool 2 (K-29);
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60 Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil dari register aset (saldo per 31 Des 2026). Nilai ini sama dengan saldo pembuka neraca untuk aset itu.
Input: L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61† Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan. Di masukan ini peralatan bengkel baru dibelanjakan Januari (900 juta) dan Februari (600 juta) dan siap pakai Februari.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis. Aset dalam penyelesaian tidak disusutkan. Contoh: armada lama tug dan tongkang (256 − 25,6 M) ÷ 180 = 1,28 M per bulan; peralatan bengkel baru (1.500 − 50 juta) ÷ 60 = 24,17 juta mulai Februari. Penyusutan per tujuan:
- PABRIK (armada lama ketiga kelas dan peralatan bengkel baru) ke pool penyusutan armada (pool 3, K-29), lalu ke beban pokok lewat overhead per kelas atau beban kapasitas menganggur; tidak ada bagian yang masuk persediaan;
- JUAL (kendaraan pemasaran) ke beban penjualan;
- UMUM (peralatan kantor) ke beban umum.

Kapal kelolaan engine dan docking tidak dicatat di register ini (K-28, K-28a).
Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63† Pelepasan aset tetap register.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran. Pelepasan di register ini tidak mengubah jumlah kapal di K-10. Di masukan ini kendaraan pemasaran dilepas Maret dengan hasil 150 juta (nilai buku akhir Februari 140 juta, laba 10 juta). Kapal yang dilepas Maret adalah kapal kelolaan engine (K-28b), bukan aset register.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Di masukan ini satu sewa, lahan pool (tujuan **PABRIK**): mulai Februari, 25 juta per bulan untuk 36 bulan, diskonto 12% setahun. Pembayaran diisi untuk Februari dan Maret saja; nilai kini memakai pembayaran bulan mulai sepanjang masa sewa.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka. Aset hak guna awal sama besar (di masukan ini 760.214.502).
- Pada bulan mulai: aset hak guna dan liabilitas bertambah sebesar nilai itu, pembayaran pertama langsung mengurangi liabilitas, dan bunga bulan itu nol.
- Bulan berikutnya: bunga = saldo liabilitas akhir bulan lalu × tarif ÷ 12; liabilitas akhir = awal + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa, dengan tujuan yang sama seperti K-62. Karena tujuannya PABRIK, penyusutan aset hak guna masuk **pool penyusutan armada** (pool 3, K-29).
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka biaya dibayar di muka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ masa manfaat yang diisi, atau ÷ sisa masa saldo awal bila sisa masa itu diisi; cicilan berhenti saat saldo pembuka habis. Di masukan ini sisa masa 2 bulan: 300 juta ÷ 2 = 150 juta di Januari dan Februari, nol di Maret; pembayaran Januari 24 juta bermasa 12 bulan menambah 2 juta per bulan.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead tunai engine) bulan itu × hari akrual ÷ hari kalender. **Overhead tunai engine** = pool armada tunai (pool 4–9, bagian dasar dan bagian bertarif, K-29a) + servis dan suku cadang (K-26) + biaya pelabuhan dan agen dan penanganan muatan (K-24) + sewa kapal carteran masuk (K-25) + biaya perbaikan darurat bruto (K-27), semua kelas. **Uang jalan tidak termasuk**, karena dibayar tunai lewat kasbon (K-24). Pembelian input operasi, beban penjualan, dan pengeluaran aset kelolaan engine tidak masuk dasar akrual. Akrual tanpa PPN. Lihat juga K-92: hari akrual dan hari utang lain-lain adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.

Saldo pembuka akrual (2 M) ditetapkan sebelum ketentuan uang jalan ini dan masih menurut cara lama; ia dipakai apa adanya dan tidak dihitung ulang. Perubahan saldo di Januari karena itu memuat penyesuaian sekali yang masuk arus kas operasi dan kas Januari. Hal yang sama berlaku untuk utang lain-lain (K-92).
Input: L1.12.HARI_AKRUAL.

**K-67 Provisi umum.** Beban provisi disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian provisi mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian.
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68 Derivatif dan kas dibatasi.** Tidak dipakai di masukan ini.
Input (kosong): L1.12.DERIVATIF_NW, L1.12.DERIVATIF_KAS, L1.12.PORSI_LINDUNG, L1.12.KAS_DIBATASI_LAIN.

---

## K. Pendanaan

**K-70 Pinjaman berjangka.** Pencairan menambah dan angsuran pokok (sesuai jadwal) mengurangi saldo pinjaman. Bunga bulan itu = saldo pinjaman **akhir bulan lalu** × suku bunga tahunan ÷ 12. Pencairan atau penarikan bulan itu belum berbunga. Bunga dibayar tunai bulan itu (tanpa utang bunga) dan disajikan di arus kas operasi; pencairan dan angsuran di pendanaan.
Input: L1.12.FASILITAS, L1.12.JENIS (= BERJANGKA), L1.12.CAIR, L1.12.ANGSURAN, L1.12.BUNGA_PCT.

**K-71† Rekening koran (revolver) dan kas minimum.** Ada satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver (+ efek kurs atas kas). Bila kas itu di bawah kas minimum, revolver ditarik sebesar kekurangannya, paling banyak sampai sisa plafon (plafon − saldo revolver akhir bulan lalu). Bila kas itu di atas kas minimum, kelebihannya dipakai melunasi revolver, paling banyak sebesar saldo revolver akhir bulan lalu. Bunga revolver mengikuti K-70 (dari saldo akhir bulan lalu). Penarikan dan pelunasan revolver masuk arus kas pendanaan. Di masukan ini saldo pembuka revolver 5 M dilunasi penuh di Januari; Februari dan Maret tidak ada penarikan maupun saldo, dan kas akhir (sekitar 42,07 M, 36,60 M, 39,84 M) di atas kas minimum 15 M.
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

**K-72† Ekuitas.** Setoran modal menambah modal disetor dan kas (pendanaan). Dividen mengurangi saldo laba dan dibayar tunai di bulan yang sama (pendanaan), tanpa utang dividen. Saldo laba akhir = awal + laba bersih − dividen. Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu. Di masukan ini dividen 12 M dibayar Maret; tidak ada setoran modal.
Input: L1.13.SETOR_MODAL, L1.13.DIVIDEN.

---

## L. Pajak

**K-80† PPN keluaran.** Terutang pada bulan voyage dicatat terjual. Dasar = pendapatan neto per jenis kontrak (K-16: termasuk demurrage, setelah potongan dan klaim susut) × porsi kena PPN jenis kontrak itu (di masukan ini 1 untuk ketiganya). PPN keluaran = dasar × tarif PPN. Klaim asuransi yang pulih (K-27), hasil pelepasan kapal dan aset (K-28b, K-63), dan uang muka pelanggan tidak dikenai PPN keluaran.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian input operasi + dasar pembelian non-bahan + belanja modal register aset (K-61) + pengeluaran aset kelolaan engine (pengeluaran docking dan pembelian kapal, K-28c). Pembelian input operasi = jumlah nilai pembelian semua input (K-22). Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead tunai engine (K-66, tanpa uang jalan) + pengiriman lapis umum (nol) + promosi + listing + beban penjualan khusus engine (K-18). PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan. Satu porsi berlaku untuk semua jenis pembelian.

Tidak masuk dasar PPN masukan: uang jalan (K-24), gaji, upah, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, penyusutan dan amortisasi, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Di masukan ini saldo **positif di Januari dan negatif di Februari dan Maret** (sekitar +3,67 M, −2,30 M, −0,25 M; karena PPN masukan atas kapal, docking, dan bunker), jadi setoran Maret nol.

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Jadi beban bulanan bisa negatif bila laba kumulatif turun. Koreksi fiskal positif menambah penghasilan kena pajak. Rugi fiskal awal adalah angka tetap untuk setahun (60 juta di masukan ini), dikurangkan sekali dari angka kumulatif, bukan setiap bulan.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96); tidak dipindah ke aset. Di masukan ini saldo positif di ketiga bulan. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi. Di masukan ini saldonya aset dan turun setiap bulan (beban 20, 30, 30 juta).
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86† PPh final.** Tidak ada penghasilan final di OPS-38 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per jenis kontrak = pendapatan neto jenis kontrak bulan itu (K-16) × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO; 30, 15, 21) ÷ hari kalender. Piutang termasuk PPN dan tidak dikurangi komisi atau beban penjualan. Cadangan kerugian per jenis kontrak = saldo piutang (termasuk PPN) × persen cadangan. Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (disajikan di beban penjualan; bisa negatif, seperti Februari). Uang muka pelanggan (K-93) tidak dipotong dari piutang. Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91† Utang usaha (pembelian input operasi).** Saldo = pembelian input operasi bulan itu (K-22, K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81; **tidak** termasuk uang jalan) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal, pengeluaran aset kelolaan engine, dan uang jalan tidak menimbulkan utang. Saldo pembuka utang lain-lain (6 M) masih menurut cara lama dan dipakai apa adanya, sehingga kas Januari memuat penyesuaian sekali (K-66).
Input: L1.14.DPO_LAIN.

**K-93† Uang muka.** Uang muka pelanggan (per jenis kontrak; di masukan ini hanya sewa berjangka) dan uang muka pemasok diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Uang muka pelanggan tidak dikenai PPN dalam model.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Persediaan = jumlah saldo persediaan input operasi (bunker dan pelumas; K-23). Tidak ada barang dalam proses, barang jadi, atau penyisihan penurunan nilai.

**K-95† Aset modal kerja.** Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (kasbon, K-24, dan piutang klaim, K-27) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol). **PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96).
Input (kosong): L1.14.TALANGAN, L1.14.HARI_TAGIH_TALANGAN.

**K-96† Liabilitas modal kerja.** Utang usaha (K-91) + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain engine (nol). Saldo PPN atau PPh yang lebih bayar masuk sebagai angka negatif dan mengurangi pos ini.

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-16)
- − Beban pokok penjualan (K-37)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset register (K-63) + input lain-lain − beban provisi + klaim asuransi yang pulih (K-27) + laba (rugi) pelepasan kapal kelolaan engine (K-28b)
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman + bunga sewa − pendapatan bunga − laba selisih kurs
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap register + penyusutan aset hak guna + penyusutan aset kelolaan engine (amortisasi docking, K-28, + penyusutan kapal kelolaan, K-28a), yaitu **seluruh** penyusutan yang terjadi bulan itu. EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap register + aset dalam penyelesaian + aset hak guna + aset tetap kelolaan engine (K-28c) + saldo pajak tangguhan neto (**bertanda**, K-85; saldo negatif mengurangi jumlah aset) + kas dibatasi dan nilai wajar derivatif (nol, K-68).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba (rugi) pelepasan aset register (K-63) dan pelepasan kapal kelolaan engine (K-28b)
  - − kenaikan aset modal kerja (K-95, termasuk persediaan, piutang neto, kasbon, piutang klaim, dan biaya dibayar di muka)
  - \+ kenaikan liabilitas modal kerja (K-96)
  - − pengukuran kembali imbalan kerja (pos nonkas yang menaikkan liabilitas imbalan kerja tanpa lewat laba; Maret 15 juta)
  - − laba selisih kurs nonkas
  - − perubahan nilai wajar derivatif di laba rugi + kas derivatif

  Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal dan atas docking dan pembelian kapal), klaim yang pulih, dan pembayaran biaya dibayar di muka berada di operasi.
- **Investasi** = hasil pelepasan aset tetap register + hasil kas pelepasan kapal kelolaan engine (K-28b) − belanja modal register − pengeluaran docking (K-28) − pengeluaran pembelian kapal (K-28a); semuanya tanpa PPN.
- **Pendanaan sebelum revolver** = pencairan pinjaman − angsuran − porsi pokok sewa + setoran modal − dividen.
- **Pendanaan** = pendanaan sebelum revolver + penarikan (pelunasan) revolver.
- **Arus kas bersih** = operasi + investasi + pendanaan.
- **Kas akhir** = kas awal + arus kas bersih (+ efek kurs atas kas, langsung ke kas).

**K-104 Pos memo.**
- PPh badan tahun berjalan = angka kumulatif di K-83.
- Dasar pembelian non-bahan kena PPN = angka di K-81.
- Saldo PPN = saldo bertanda di K-82 (positif kurang bayar, negatif lebih bayar).
- Utang PPh = saldo bertanda di K-84.
- OCI pengukuran kembali = − pengukuran kembali imbalan kerja (K-57); OCI lindung nilai nol.

---

