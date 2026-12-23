## F. Beban penjualan

**K-40 Pengiriman lapis umum.** Unit terjual per kanal (kedua engine) × ongkos kirim per unit lapis umum. Ongkosnya kosong di masukan ini, jadi pos ini **nol**; pengiriman barang ritel ada di K-207.
Input: L1.8.KIRIM_UNIT (kosong).

**K-41 Komisi.** Pendapatan neto kanal (K-204 atau K-16) × persen komisi kanal itu, **sebelum** eliminasi penjualan internal. Di masukan: siaran langsung dan homeshop, dan iklan penjual. Ini komisi yang **dibayar**, berbeda dari komisi yang diterima E12 (K-12). Pendapatan jasa pemenuhan tidak kena komisi. Dibayar tunai bulan itu, tanpa PPN masukan, tanpa utang, dan tanpa akrual.
Input: L1.8.KOMISI_PCT.

**K-42 Promosi.** Dasar promosi × indeks inflasi. Masuk dasar PPN masukan (K-81) dan utang lain-lain, tidak masuk akrual.
Input: L1.8.PROMOSI_DASAR.

**K-43 Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan, tidak diindeks. Masuk dasar PPN masukan (K-81) dan utang lain-lain, tidak masuk akrual.
Input: L1.8.LISTING.

**K-44 Isi beban penjualan.** Jumlah dari:
- pengiriman lapis umum (nol), komisi, promosi, dan listing;
- biaya SDM kelompok JUAL dan penyusutan aset tetap dan aset hak guna bertujuan JUAL;
- beban kerugian piutang (K-90; boleh negatif);
- beban penjualan engine E1: biaya pengiriman (K-207), biaya saluran, garansi, dan beban khusus (K-206);
- beban penjualan engine E12: beban promo (K-15a) dan beban khusus (K-18).

---

## G. Beban umum dan administrasi

**K-45 Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi: sewa kantor jangka pendek, listrik dan air kantor, telepon dan internet, ATK, perjalanan, jasa profesional, perizinan, asuransi non-pabrik, TI, pemeliharaan kantor dan kendaraan, representasi, sumbangan, administrasi bank, dan lain-lain. Di masukan ini satu departemen dan sembilan pos diisi (jumlah dasar 298 juta). Semuanya masuk dasar PPN masukan, akrual, dan utang lain-lain.
- Biaya SDM kelompok UMUM.
- Penyusutan aset tetap dan aset hak guna bertujuan UMUM.
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-65).
- Alokasi biaya bersama dari entitas lain = biaya bersama × porsi entitas; kosong di masukan ini (nol).

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PERJALANAN_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.TI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.BANK_DASAR, L1.10.LAIN_UMUM_DASAR (semuanya per departemen), L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

---

## H. Sumber daya manusia

**K-50 Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (petugas gudang dan layanan langsung, dipikul kedua engine), TIDAK_LANGSUNG, STAF_PABRIK (staf gudang dan layanan), JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus (kosong), tetap sepanjang horizon. Jumlah orang LANGSUNG × porsi biaya bersama E12 ikut menentukan jam tersedia E12 (K-30). Pekerja harian tidak dihitung per orang; biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS (kosong), L1.9.KELOMPOK.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52 Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG, **di atas** gaji bulanannya. Jumlah dari dua engine, semuanya × indeks upah × (1 + skenario upah):
- E1 = [jumlah jam orang (K-212) aktivitas berbasis upah JAM × tarif jam harian] + [jumlah atas aktivitas berbasis BORONG dari (unit ditangani semua produk (K-211) × tarif borongan)]. Aktivitas berbasis BULANAN tidak menimbulkan upah harian. Basis: `terima` BORONG; `ambil dan kemas` dan `retur` JAM; `simpan` dan `muat dan kirim` BULANAN.
- E12 = jumlah tenaga lepas harian × jam kerja per orang per hari × hari kerja (K-05) × tarif jam harian. Tidak bergantung pada pesanan.

Tarif jam harian satu angka untuk kedua engine. Kedua engine tanpa biaya shift tambahan (K-30a), jadi angka ini sudah angka akhir yang masuk biaya SDM.
Input: {1:BASIS_UPAH,TARIF_BORONG}, {2:HC_HARIAN,JAM_KERJA_ORANG}, L1.9.TARIF_JAM_HARIAN.

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok (dasar upah tanpa lembur). Pada bulan pembayaran THR (nomor bulan kalender 1–12; di masukan: 3), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54 Bonus.** Sama dengan THR, memakai faktor bonus dan bulan bonus (di masukan: 12). Bulan bonus berada di luar horizon, jadi bonus hanya diakru dan utangnya bertambah setiap bulan tanpa pembayaran.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55 BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas (JHT, JKK, JKM). Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur dan upah harian. Di masukan ini batas Kesehatan (12 juta) mengikat untuk UMUM, dan batas JP (10 juta) mengikat untuk STAF_PABRIK, JUAL, dan UMUM.
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56 Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan borongan bulan itu, hanya LANGSUNG) × hari gaji belum dibayar ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum dan bersifat nonkas. Pembayaran pesangon mengurangi liabilitas dan kas, tanpa beban. Pengukuran kembali (positif = liabilitas naik) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58 Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian dan borongan (hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
- LANGSUNG, TIDAK_LANGSUNG, STAF_PABRIK: dibagi ke kedua engine (K-241), lalu ke beban pokok bulan itu;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60 Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil apa adanya dari register aset (saldo per 31 Des 2026), sama dengan saldo pembuka neraca untuk aset itu.
Input: L1.11.ASET, L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61 Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian (AdP), dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu, **termasuk** belanja bulan itu, dipindah ke harga perolehan. Di masukan ini sistem sortir otomatis dibelanjakan Januari dan Februari dan siap pakai Februari.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62 Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register), dan berhenti setelah umur habis. Aset dalam penyelesaian tidak disusutkan. Nilai sisa kosong berarti nol. Penyusutan per tujuan:
- PABRIK (rak dan konveyor, server, van, sistem sortir) ke pool 3 kedua engine (K-231, K-32) menurut porsi biaya bersama;
- JUAL (kendaraan pemasaran) ke beban penjualan;
- UMUM (peralatan kantor) ke beban umum.

Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63 Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran. Di masukan ini kendaraan pemasaran dilepas Maret: 150 juta − (240 juta − 100 juta) = laba 10 juta.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64 Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Di masukan ini gudang pemenuhan tambahan (tujuan PABRIK) mulai Februari untuk 36 bulan.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran **bulan mulai** sepanjang masa sewa, dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka (pembayaran pertama tidak didiskonto). Aset hak guna awal sama besar.
- Bunga bulan itu = saldo liabilitas akhir bulan lalu × tarif ÷ 12 (di bulan mulai nol). Liabilitas akhir = awal + tambahan bulan mulai + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa; masuk pool 3 kedua engine.
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.SEWA, L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65 Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran. Saldo pembuka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ sisa masa saldo awal bila diisi, atau ÷ masa manfaat bila tidak, dan berhenti saat habis. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Di masukan ini sisa masa kosong: saldo pembuka 30 juta ÷ 12 = 2,5 juta, ditambah pembayaran Januari 240 juta ÷ 12 = 20 juta, jadi 22,5 juta per bulan.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL (kosong).

**K-66 Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai, 14 pos K-45 + pool tunai E1 (K-231) + pool tunai E12 (K-32)) bulan itu × hari akrual ÷ hari kalender. Pool tunai termasuk bagian mengikuti kegiatan. Akrual tanpa PPN.
Tidak masuk dasar akrual: pembelian barang, biaya penayangan dan pihak ketiga, biaya pembayaran, jasa pemenuhan, semua beban penjualan lapis umum dan engine, dan semua biaya SDM. Hari akrual dan hari utang lain-lain (K-92) adalah dua periode berurutan.
Input: L1.12.HARI_AKRUAL.

**K-67 Provisi umum.** Beban provisi disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian provisi mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian.
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68 Derivatif dan kas dibatasi lain.** Tidak dipakai di masukan ini. Kas dibatasi yang hidup adalah rekening penampung E12 (K-24).
Input: L1.12.DERIVATIF_NW, L1.12.DERIVATIF_KAS, L1.12.PORSI_LINDUNG, L1.12.KAS_DIBATASI_LAIN.

---

## K. Pendanaan

**K-70 Pinjaman berjangka.** Pencairan menambah dan angsuran pokok (sesuai jadwal) mengurangi saldo pinjaman. Bunga bulan itu = saldo pinjaman **akhir bulan lalu** × suku bunga tahunan ÷ 12. Pencairan atau penarikan bulan itu belum berbunga. Bunga dibayar tunai bulan itu (tanpa utang bunga) dan disajikan di arus kas operasi; pencairan dan angsuran di pendanaan.
Input: L1.12.FASILITAS, L1.12.JENIS (= BERJANGKA), L1.12.CAIR, L1.12.ANGSURAN, L1.12.BUNGA_PCT.

**K-71 Rekening koran (revolver) dan kas minimum.** Ada satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver. Bila kas itu di bawah kas minimum, revolver ditarik sebesar kekurangannya, paling banyak sampai sisa plafon. Bila di atas kas minimum, kelebihannya dipakai melunasi revolver, paling banyak sebesar saldo revolver akhir bulan lalu. Kas akhir = kas sebelum revolver + penarikan − pelunasan. Penarikan dan pelunasan masuk arus kas pendanaan. Bunga mengikuti K-70. Pada masukan ini saldo revolver nol dan kas selalu jauh di atas kas minimum, jadi revolver tetap nol. Kas dibatasi (K-24) tidak ikut diuji terhadap kas minimum.
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

**K-72 Ekuitas.** Setoran modal menambah modal disetor dan kas (pendanaan). Dividen mengurangi saldo laba dan dibayar tunai di bulan yang sama (pendanaan), tanpa utang dividen. Saldo laba akhir = awal + laba bersih − dividen. Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu.
Input: L1.13.SETOR_MODAL (kosong), L1.13.DIVIDEN.

---

## L. Pajak

**K-80 PPN keluaran.** PPN keluaran = [jumlah atas kanal dari (dasar kanal × porsi kena PPN kanal) + pendapatan jasa pemenuhan (K-205)] × tarif PPN. Dasar per kanal:
- kanal ritel: pendapatan neto kanal (K-204);
- kanal E12 berperan AGEN: komisi neto (K-12) + biaya layanan. **Tidak** dikurangi insentif penjual (pengurang pendapatan, K-15a), dan pendapatan poin kedaluwarsa tidak termasuk;
- kanal iklan (PRINSIPAL): nilai ditagih (K-20: NTB − refund) × (1 − porsi penjualan internal). **Tidak** dikurangi insentif penjual.

Dasar mencakup bagian tunai dan bagian kredit. Porsi kena PPN kelima kanal 1. Pendapatan jasa pemenuhan selalu kena penuh, tanpa porsi. Saldo iklan prabayar, dana titipan, dompet, dan pungutan tidak dikenai PPN.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81 PPN masukan dan dasar pembelian non-bahan.** PPN masukan = (pembelian bersih barang dagang + dasar pembelian non-bahan + belanja modal (K-61) + dasar PPN masukan E12 (K-29c)) × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan.
- Pembelian bersih barang dagang = nilai pembelian bruto ketiga produk (K-216) **− penjualan internal** (K-242).
- Dasar pembelian non-bahan = 14 pos beban umum tunai (K-45) + pool tunai E1 dan E12 (K-231, K-32; termasuk bagian mengikuti kegiatan) + pengiriman lapis umum (nol) + promosi (K-42) + listing (K-43) + pengiriman, saluran, garansi, dan beban khusus E1 (K-206, K-207) + beban khusus E12 (K-18).

Tidak masuk dasar mana pun: gaji, upah harian, BPJS, komisi, beban promo E12, biaya pembayaran, kompensasi, dan penipuan E12, beban pokok jasa pemenuhan, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, dan pajak. PPN yang tidak dapat dikreditkan tidak ditambahkan ke beban mana pun.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82 Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo **bertanda** (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset.

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (kosong). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruhnya). Di masukan ini penghasilan kena pajak kumulatif Februari dan Maret negatif, jadi PPh tahun berjalannya nol: beban pajak kini Februari **negatif** sebesar PPh Januari, dan Maret nol.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL (kosong).

**K-84 Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 (kosong) dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo **bertanda** (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset; di masukan ini saldo Februari dan Maret negatif. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29 (kosong).

**K-85 Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo **bertanda** masuk jumlah aset (K-102): positif menambah, negatif mengurangi.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86 PPh final.** Tidak ada penghasilan final di OPS-70 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90 Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = tagihan termasuk PPN kanal bulan itu × hari piutang (DSO) ÷ hari kalender. Tagihan termasuk PPN:
- kanal ritel: pendapatan neto kanal (K-204) × (1 + porsi kena PPN × tarif PPN);
- kanal E12: tagihan kredit (K-20) × (1 − porsi penjualan internal, hanya iklan) + PPN di dalam tagihan kredit (K-20).

Di kanal AGEN, PPN **tidak** dikenakan pada nilai transaksi penuh: PPN di piutang hanya bagian kredit dari PPN atas komisi neto dan biaya layanan. Di kanal iklan hasilnya sama dengan tagihan kredit sesudah eliminasi × (1 + tarif PPN). Pendapatan jasa pemenuhan tidak menimbulkan piutang.

**Saldo pembuka.** Saldo piutang dan cadangan pembuka 31 Des 2026 di kanal kredit E12 masih disusun menurut cara lama (PPN dihitung dari nilai transaksi penuh) dan dipakai **apa adanya**; jangan dihitung ulang. Akibatnya perubahan piutang Januari, arus kas operasi dan kas Januari, serta beban kerugian piutang Januari memuat penyesuaian sekali atas perbedaan cara itu. Februari dan Maret tidak memuat penyesuaian lagi.

Saldo cadangan kerugian per kanal = saldo piutang × persen cadangan. Beban kerugian piutang bulan itu = jumlah saldo cadangan akhir bulan itu − jumlah saldo cadangan akhir bulan lalu (negatif = pemulihan, terjadi di Februari); disajikan di beban penjualan dan nonkas. Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.
Saldo awal: L1.14.PIUTANG dan L1.14.CKPN_SALDO per kanal.

**K-91 Utang usaha.** Saldo = pembelian bersih barang dagang bulan itu (K-81: pembelian bruto − penjualan internal) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92 Utang lain-lain.** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Belanja modal dan biaya langsung E12 (K-29c) tidak masuk sini.
Input: L1.14.DPO_LAIN.

**K-93 Uang muka lapis umum.** Uang muka pemasok lapis umum diisi sebagai **saldo akhir bulan**, dan perubahannya masuk arus kas operasi. Ia terpisah dari uang muka pemasok E1 (K-221). Uang muka pelanggan lapis umum kosong (nol); yang hidup adalah saldo iklan prabayar (K-26).
Input: L1.14.UM_PEMASOK, L1.14.UM_PELANGGAN (kosong).

**K-94 Persediaan di neraca.** Persediaan = jumlah saldo Rp barang dagang ketiga produk (K-218) − jumlah saldo penyisihan (K-219). Persediaan blok E12 nol.

**K-95 Aset modal kerja.** Piutang usaha bruto kelima kanal − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (piutang klaim pemasok dan uang muka pemasok E1, K-221; piutang refund E12, K-21) + piutang talangan (nol) + uang muka pemasok lapis umum (K-93) + biaya dibayar di muka (K-65) + PPh final dibayar di muka (nol). Saldo PPN lebih bayar dan PPh badan lebih bayar **tidak** masuk sini (tetap bertanda di K-96). Kas dibatasi juga tidak masuk sini.
Input: L1.14.TALANGAN, L1.14.HARI_TAGIH_TALANGAN (keduanya kosong).

**K-96 Liabilitas modal kerja.** Utang usaha + utang lain-lain + uang muka pelanggan lapis umum (nol) + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo bertanda, K-84) + saldo PPN (saldo bertanda, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain engine:
- E1: utang pembiayaan persediaan (K-222);
- E12: dana titipan (K-22) + utang kepada penjual (K-23) + utang biaya langsung (K-29c) + saldo iklan prabayar atas bagian yang tidak dijual kredit (K-26) + utang pungutan (K-27a) + liabilitas poin (K-15) + saldo dompet (K-27).

---

## N. Laporan

**K-100 Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-243)
- − Beban pokok penjualan (K-243)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba (rugi) pelepasan aset tetap (K-63) + input lain-lain − beban provisi (K-67)
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman (berjangka dan revolver) + bunga sewa + bunga pembiayaan persediaan (K-222) − pendapatan bunga − laba selisih kurs (nol)
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain (= − pengukuran kembali imbalan kerja)
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101 Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap di register (semua tujuan) + penyusutan aset hak guna, termasuk bagian yang menjadi beban kapasitas menganggur. EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102 Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap + aset dalam penyelesaian + aset hak guna + saldo pajak tangguhan neto (bertanda, K-85) + **kas dibatasi** di rekening penampung (K-24).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103 Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset tetap (K-63)
  - − kenaikan aset modal kerja (K-95)
  - \+ kenaikan liabilitas modal kerja (K-96)
  - − pengukuran kembali imbalan kerja (pos nonkas yang menaikkan liabilitas imbalan kerja tanpa lewat laba)
  - − kenaikan kas dibatasi (K-24)

  Karena itu bunga, pajak, perubahan utang pembiayaan persediaan, dana titipan, dompet, poin, dan pembayaran biaya dibayar di muka berada di operasi.
- **Investasi** = hasil pelepasan aset tetap − belanja modal (tanpa PPN).
- **Pendanaan sebelum revolver** = pencairan pinjaman − angsuran − porsi pokok sewa + setoran modal − dividen. Di bulan mulai sewa bunga nol, jadi seluruh pembayaran adalah pokok.
- **Pendanaan** = pendanaan sebelum revolver + penarikan (pelunasan) revolver.
- **Arus kas bersih** = operasi + investasi + pendanaan.
- **Kas akhir** = kas awal + arus kas bersih.

**K-104 Pos memo.**
- PPh badan tahun berjalan = angka kumulatif di K-83.
- Dasar pembelian non-bahan kena PPN = angka di K-81 (tanpa pembelian barang dagang, belanja modal, dan dasar PPN masukan E12).
- Saldo PPN = saldo bertanda di K-82 (positif kurang bayar, negatif lebih bayar).
- Utang PPh = saldo bertanda di K-84.
- OCI pengukuran kembali = − pengukuran kembali imbalan kerja; OCI lindung nilai nol.

---
