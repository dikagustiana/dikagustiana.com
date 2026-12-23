## F. Beban penjualan

**K-40† Pengiriman lapis umum.** Kosong (nol) di OPS-39. Bila diisi: (shipment E6 + m3 keluar E1) per kanal × ongkos kirim per unit, kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.KIRIM_UNIT (kosong).

**K-41† Komisi.** Pendapatan neto freight per kanal (K-16) × persen komisi kanal itu. Di masukan ini hanya spot, 1,5%. Pendapatan jasa (K-111) tidak ikut dasar. Dibayar tunai di bulan yang sama, tanpa PPN masukan dan tanpa utang.
Input: L1.8.KOMISI_PCT.

[[K-42]]

**K-43† Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan, tidak diindeks. Di masukan ini hanya pelanggan kontrak, 15 juta di Maret. Kena PPN masukan dan masuk utang lain-lain; tidak masuk akrual.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Pengiriman lapis umum (nol) + komisi (K-41) + promosi (K-42) + listing (K-43) + biaya SDM kelompok JUAL (K-58) + penyusutan aset register bertujuan JUAL (kendaraan pemasaran, Januari dan Februari saja) + beban kerugian piutang (K-90, bisa negatif) + beban penjualan khusus engine (hanya E6, K-17).

---

## G. Beban umum dan administrasi

**K-45† Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi: sewa kantor jangka pendek, listrik dan air kantor, telepon dan internet, ATK, perjalanan, jasa profesional, perizinan, asuransi non-pabrik, TI, pemeliharaan kantor dan kendaraan, representasi, sumbangan, administrasi bank, dan lain-lain. Di masukan ini tujuh pos diisi (sewa kantor, listrik dan air, telepon dan internet, ATK, jasa profesional, TI, administrasi bank) untuk dua departemen; jumlah dasarnya 96 juta per bulan. Semuanya kena PPN masukan, masuk akrual, dan masuk utang lain-lain (K-92).
- Biaya SDM kelompok UMUM.
- Penyusutan aset tetap dan aset hak guna bertujuan UMUM.
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-65).
- Alokasi biaya bersama dari entitas lain = biaya bersama × porsi entitas (20 juta × 25% = 5 juta per bulan), tidak diindeks. Dibayar tunai di bulan yang sama dan tidak kena PPN. Ini **bukan** biaya bersama kedua engine (K-152).

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PERJALANAN_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.TI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.BANK_DASAR, L1.10.LAIN_UMUM_DASAR (semuanya per departemen), L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

---

## H. Sumber daya manusia

**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (pengemudi dan kru gudang), TIDAK_LANGSUNG, STAF_PABRIK (staf operasi dan gudang), JUAL, UMUM. Jumlah orang bulanan = jumlah dasar (30, 6, 16, 10, 12) + jumlah khusus (kosong). Kebutuhan awak (K-18) dan kebutuhan operator gudang (K-121) tidak mengubahnya. Pekerja harian tidak dihitung per orang; biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS (kosong).

[[K-51]]

**K-52† Upah harian, premi, dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = bagian E6 + bagian E1, masing-masing × indeks upah × (1 + skenario upah):
- **E6** (pos rinci upah variabel E6) = jumlah atas moda dan kanal dari shipment **armada sendiri** × jam harian per shipment × tarif jam harian, ditambah shipment armada sendiri × premi pengemudi per shipment. Jam harian hanya di pickup spot (1 jam). Januari: (60 × 25.000 + 169 × 15.000 + 60 × 20.000) × 1,05 = 5.496.750.
- **E1** (pos rinci upah variabel E1) = jumlah jam orang aktivitas berbasis JAM × tarif jam harian + jumlah atas aktivitas berbasis BORONG dari (m3 ditangani, K-121 × tarif borongan per m3). Di masukan ini terima dan cek serta simpan dan konsolidasi berbasis BULANAN (tanpa upah harian); hanya stuffing dan muat berbasis BORONG (9.000 per m3). Januari: 791,2 × 9.000 × 1,05 = 7.476.840.

Kedua engine tidak punya biaya shift tambahan.
Input: L2.E6.JAM_ORANG_LAYANAN, L2.E6.PREMI_LAYANAN, L1.9.TARIF_JAM_HARIAN, L2.E1.BASIS_UPAH (lewat atribut `anggota.csv`), L2.E1.TARIF_BORONG.

[[K-53]]

[[K-54]]

**K-55 BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas (di masukan ini batas hanya untuk Kesehatan 12 juta dan JP 10 juta). Dasar iuran tidak termasuk lembur. Iuran atas upah harian, premi, dan borongan tidak dihitung (lingkup model).
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56 Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian, premi, dan borongan kedua engine bulan itu, hanya LANGSUNG) × hari gaji belum dibayar ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diisi langsung. Seluruhnya disajikan di beban umum (tidak dialokasi ke engine) dan bersifat nonkas. Pembayaran pesangon (Februari 30 juta) mengurangi liabilitas dan kas. Pengukuran kembali (positif = liabilitas naik; Maret 15 juta) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian kedua engine (K-52, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
- LANGSUNG: 45% ke upah pengemudi (K-33), 55% ke upah gudang (K-133);
- TIDAK_LANGSUNG: 45% ke pool 1 E6 (K-29), 55% ke pool 1 E1 (K-129);
- STAF_PABRIK: 45% ke pool 2 E6, 55% ke pool 2 E1;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

[[K-60]]

**K-61† Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan. Di masukan ini forklift baru dibelanjakan 450 juta di Februari dan siap pakai bulan itu juga, jadi saldo AdP akhir bulan selalu nol.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis. Contoh: armada pickup (2.800 − 560 juta) ÷ 96 = 23.333.333; forklift baru (450 − 45 juta) ÷ 96 = 4.218.750 mulai Februari. Penyusutan per tujuan:
- PABRIK (armada pickup, bangunan gudang konsolidasi, forklift dan rak gudang, forklift baru) dibagi 45 : 55 ke pool 3 kedua engine (K-29, K-129), **bukan** menurut pemakai asetnya;
- JUAL (kendaraan pemasaran) ke beban penjualan;
- UMUM (peralatan kantor dan sistem) ke beban umum.

Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63† Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran. Di masukan ini kendaraan pemasaran dilepas Maret dengan hasil 150 juta (nilai buku akhir Februari 140 juta, laba 10 juta).
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Di masukan ini satu sewa, perluasan gudang konsolidasi (tujuan **PABRIK**): mulai Februari, 40 juta per bulan untuk 36 bulan, diskonto 11% setahun. Pembayaran diisi untuk Februari dan Maret saja; nilai kini memakai pembayaran bulan mulai sepanjang masa sewa.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka. Aset hak guna awal sama besar (di masukan ini 1.232.994.760).
- Pada bulan mulai: aset hak guna dan liabilitas bertambah sebesar nilai itu, pembayaran pertama langsung mengurangi liabilitas, dan bunga bulan itu nol.
- Bulan berikutnya: bunga = saldo liabilitas akhir bulan lalu × tarif ÷ 12; liabilitas akhir = awal + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa (34.249.854 per bulan), mulai bulan mulai sewa. Karena tujuannya PABRIK, penyusutannya masuk pool 3 **kedua** engine, 45 : 55, walaupun yang disewa adalah gudang.
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ sisa masa saldo awal bila diisi, atau ÷ masa manfaat bila tidak; cicilan berhenti saat saldo pembuka habis. Di masukan ini sisa masa 2 bulan: 6 juta ÷ 2 = 3 juta di Januari dan Februari, nol di Maret; pembayaran Januari 24 juta bermasa 12 bulan menambah 2 juta per bulan.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead tunai kedua engine) bulan itu × hari akrual ÷ hari kalender.
- **Overhead tunai E6** = pool 4 sampai 9 (bagian dasar dan bagian bertarif, K-29a) + servis (K-26) + biaya rute (K-24) + **beban carrier dan vendor semua moda** (K-25) + perbaikan darurat bruto (K-27). **Uang jalan tidak termasuk**, karena dibayar tunai lewat kasbon (K-24). Di masukan ini 4.859.396.341; 3.742.853.994; 5.522.346.058.
- **Overhead tunai E1** = pool 4 sampai 10 (bagian dasar dan bagian bertarif, K-129a). Di masukan ini 65.174.312; 63.530.911; 66.825.237. Beban pokok jasa (K-111) **tidak** termasuk.

Uang jalan, pembelian solar dan pelumas, beban penjualan, dan upah harian tidak masuk dasar akrual. Akrual tanpa PPN. Saldo pembuka akrual dan utang lain-lain dipakai **apa adanya** dari masukan dan tidak dihitung ulang tanpa uang jalan, jadi arus kas operasi dan kas Januari bisa memuat penyesuaian sekali. Lihat juga K-92: hari akrual dan hari utang lain-lain adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
Input: L1.12.HARI_AKRUAL.

[[K-67]]

[[K-68]]

---

## K. Pendanaan

[[K-70]]

**K-71† Rekening koran (revolver) dan kas minimum.** Ada satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver (+ efek kurs atas kas). Bila kas itu di bawah kas minimum, revolver ditarik sebesar kekurangannya, paling banyak sampai sisa plafon (plafon − saldo revolver akhir bulan lalu). Bila kas itu di atas kas minimum, kelebihannya dipakai melunasi revolver, paling banyak sebesar saldo revolver akhir bulan lalu. Bunga revolver mengikuti K-70. Di masukan ini saldo pembuka revolver nol dan kas (sekitar 6,04 M; 5,74 M; 4,42 M) selalu di atas kas minimum 2 M, jadi revolver tidak bergerak.
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

**K-72† Ekuitas.** Setoran modal menambah modal disetor dan kas (pendanaan). Dividen mengurangi saldo laba dan dibayar tunai di bulan yang sama (pendanaan), tanpa utang dividen. Saldo laba akhir = awal + laba bersih − dividen. Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu. Di masukan ini dividen 800 juta dibayar Maret; tidak ada setoran modal.
Input: L1.13.SETOR_MODAL, L1.13.DIVIDEN.

---

## L. Pajak

**K-80† PPN keluaran.** Dasar = jumlah atas kanal dari (pendapatan neto freight kanal itu, K-16 × porsi kena PPN kanal itu, di masukan ini **10%** untuk kedua kanal) + **seluruh** pendapatan jasa pendukung (K-111, tanpa porsi, jadi 100%). PPN keluaran = dasar × tarif PPN (11%). Januari: (6.197.236.672 × 0,1 + 669.112.000) × 0,11 = 141.771.923. Klaim asuransi yang pulih, hasil pelepasan aset, talangan (K-93a), dan uang muka pelanggan tidak dikenai PPN keluaran.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian solar, pelumas dan ban (K-22) + dasar pembelian non-bahan + belanja modal (K-61). Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead tunai kedua engine (K-66, **termasuk beban carrier penuh**, **tanpa** uang jalan) + pengiriman lapis umum (nol) + promosi + listing + beban penjualan khusus engine (K-17). PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan (90%). Satu porsi berlaku untuk semua jenis pembelian; beban carrier **tidak** dikecilkan walaupun pendapatan freight hanya 10% kena PPN.

Tidak masuk dasar PPN masukan: uang jalan (K-24), gaji, upah, BPJS, komisi, beban pokok jasa pendukung (K-111), talangan, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, penyusutan, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif). Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Saldo **bertanda** (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Di masukan ini saldo pembuka 45 juta disetor Januari, lalu saldo **negatif di ketiga bulan** dan makin besar (sekitar −361 juta; −693 juta; −1.108 juta), jadi setoran Februari dan Maret nol.

**K-83† PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (nol di masukan ini; bila diisi, dikurangkan sekali dari angka kumulatif). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Koreksi fiskal positif menambah penghasilan kena pajak (5 juta per bulan).
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96); tidak dipindah ke aset. Di masukan ini saldo positif di ketiga bulan. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi langsung. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi. Di masukan ini saldonya aset dan turun setiap bulan (beban 1, 2, 2 juta).
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86† PPh final.** Tidak ada penghasilan final di OPS-39 (nol).

[[K-87]]

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = pendapatan neto **freight** kanal bulan itu (K-16) × (1 + porsi kena PPN × tarif PPN, yaitu 1,011) × hari piutang (DSO; kontrak 45, spot 14) ÷ hari kalender. Pendapatan jasa pendukung **tidak** masuk piutang (K-111). Hari piutang kontrak lebih panjang dari satu bulan, jadi saldonya melebihi tagihan satu bulan; tidak dibatasi. Cadangan kerugian per kanal = saldo piutang (termasuk PPN) × persen cadangan (1% dan 2%). Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (di beban penjualan; negatif di Januari dan Februari). Uang muka pelanggan tidak dipotong dari piutang. Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91† Utang usaha.** Saldo = pembelian solar, pelumas dan ban bulan itu (K-22) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender. Utang kepada carrier **tidak** di sini (K-92).
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain.** Saldo = dasar pembelian non-bahan (K-81, termasuk beban carrier, **tanpa** uang jalan) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain (30) ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal dan uang jalan tidak menimbulkan utang. Saldo pembuka utang lain-lain dipakai apa adanya dari masukan (K-66).
Input: L1.14.DPO_LAIN.

**K-93† Uang muka.** Uang muka pelanggan (hanya spot: 120, 90, 140 juta) dan uang muka pemasok (250, 200, 300 juta) diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Uang muka pelanggan tidak dikenai PPN dalam model.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-93a Piutang dana talangan pelanggan.** Bea dan pajak yang dibayar atas nama pelanggan **bukan** pendapatan dan **bukan** beban; tidak kena PPN dan tidak masuk piutang usaha atau cadangan kerugian. Saldo piutang talangan = talangan bulan itu × hari tagih talangan (18) ÷ hari kalender (551.612.903; 488.571.429; 609.677.419), dihitung ulang tiap bulan. Hanya perubahan saldonya yang memengaruhi kas (operasi).
Input: L3.OPS39.TALANGAN_BULAN (mengisi L1.14.TALANGAN), L3.OPS39.HARI_TAGIH_TALANGAN (mengisi L1.14.HARI_TAGIH_TALANGAN). Jangan mengisi L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN.
Saldo awal: L1.14.PIUTANG_TALANGAN (560 juta).

**K-94† Persediaan di neraca.** Persediaan = saldo solar serta pelumas dan ban E6 (K-23). Isi gudang konsolidasi (K-122) bukan persediaan.

**K-95† Aset modal kerja.** Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (kasbon, K-24, dan piutang klaim, K-27) + piutang talangan (K-93a) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol). **PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96).

**K-96† Liabilitas modal kerja.** Utang usaha (K-91) + utang lain-lain (K-92) + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain engine (nol). Saldo PPN yang lebih bayar mengurangi pos ini.

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih = pendapatan neto freight kedua kanal (K-16) + pendapatan jasa pendukung (K-111). Di masukan ini 6.866.348.672; 5.220.509.304; 7.616.412.656
- − Beban pokok penjualan = beban pokok E6 (K-37) + beban pokok E1 (K-137)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset (K-63) + input lain-lain − beban provisi + klaim asuransi yang pulih (K-27)
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman + bunga sewa − pendapatan bunga − laba selisih kurs (nol)
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain (= − pengukuran kembali imbalan kerja)
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset register + penyusutan aset hak guna, yaitu **seluruh** penyusutan bulan itu (termasuk yang masuk pool kedua engine). EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap + aset dalam penyelesaian (nol) + aset hak guna + saldo pajak tangguhan neto (**bertanda**, K-85).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset (K-63)
  - − kenaikan aset modal kerja (K-95, termasuk piutang talangan)
  - \+ kenaikan liabilitas modal kerja (K-96)
  - − pengukuran kembali imbalan kerja (pos nonkas yang menaikkan liabilitas imbalan kerja tanpa lewat laba; Maret 15 juta)

  Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk atas belanja modal), klaim yang pulih, talangan, dan pembayaran biaya dibayar di muka berada di operasi.
- **Investasi** = hasil pelepasan aset tetap − belanja modal (tanpa PPN).
- **Pendanaan sebelum revolver** = pencairan pinjaman − angsuran − porsi pokok sewa + setoran modal − dividen.
- **Pendanaan** = pendanaan sebelum revolver + penarikan (pelunasan) revolver.
- **Arus kas bersih** = operasi + investasi + pendanaan.
- **Kas akhir** = kas awal + arus kas bersih.

[[K-104]]

---

