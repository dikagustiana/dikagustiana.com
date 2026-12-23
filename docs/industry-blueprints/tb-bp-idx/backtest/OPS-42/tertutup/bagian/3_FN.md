
## F. Beban penjualan

**K-40† Pengiriman lapis umum.** Kosong (nol): pengiriman dilakukan armada dan dibebankan di beban pokok (K-137).
Input: L1.8.KIRIM_UNIT (kosong).

**K-41† Komisi.** Pendapatan neto segmen (K-14) × persen komisi segmen itu (hanya agen dan pangkalan, 0,2%). Dibayar tunai bulan yang sama, tanpa PPN masukan dan tanpa utang.
Input: L1.8.KOMISI_PCT.

**K-42 Promosi.** Dasar promosi (20 juta) × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.PROMOSI_DASAR.

**K-43† Listing dan program dagang tidak dipotong di faktur.** Nominal per segmen per bulan, tidak diindeks (hanya pelanggan industri di Januari, 12 juta). Kena PPN masukan dan masuk utang lain-lain; tidak masuk akrual.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Komisi (K-41) + promosi (K-42) + listing (K-43) + biaya SDM kelompok JUAL (K-58) + penyusutan aset bertujuan JUAL (kendaraan pemasaran, 3 juta di Januari dan Februari) + beban kerugian piutang (K-90; boleh negatif). Pengiriman lapis umum dan beban penjualan khusus kedua engine nol.

---

## G. Beban umum dan administrasi

**K-45† Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi. Di masukan ini tujuh pos berisi (sewa kantor jangka pendek, listrik dan air kantor, telepon dan internet, ATK, jasa profesional, TI, administrasi bank), tersebar di dua departemen; TI berisi di keduanya. Semuanya kena PPN masukan, masuk akrual, dan masuk utang lain-lain.
- Biaya SDM kelompok UMUM.
- Penyusutan aset bertujuan UMUM.
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-65).
- Alokasi biaya bersama dari entitas lain = biaya bersama entitas (20 juta) × porsi entitas (25%) = 5 juta per bulan. Dibayar tunai di bulan yang sama, tidak kena PPN, tidak masuk akrual dan utang. Ini **bukan** biaya bersama antar-engine di K-151.

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PERJALANAN_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.TI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.BANK_DASAR, L1.10.LAIN_UMUM_DASAR (semuanya per departemen), L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

---

## H. Sumber daya manusia

**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (operator depot dan awak truk, 48), TIDAK_LANGSUNG (8), STAF_PABRIK (staf depot dan armada, 12), JUAL (10), UMUM (14). Jumlah orang = jumlah dasar + jumlah khusus (kosong). Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS (kosong), L1.9.KELOMPOK.

[[K-51]]

**K-52† Upah borongan depot dan premi trip armada.** Hanya untuk kelompok LANGSUNG. Jumlahnya = upah variabel depot + upah variabel armada:
- Upah variabel depot = (jam orang aktivitas berbasis JAM × tarif jam harian + jumlah atas aktivitas berbasis BORONG dari (unit ditangani semua produk di aktivitas itu, K-21 × tarif borongan)) × indeks upah × (1 + skenario upah). Di masukan ini hanya `pengisian dan muat` berbasis BORONG (12 per liter atau kg); dua aktivitas lain BULANAN dan tidak ada yang berbasis JAM, jadi tarif jam harian tidak terpakai. Contoh Januari: 2.300.000 × 12 × 1,05 = 28.980.000.
- Upah variabel armada = jumlah atas kelas dan segmen dari (trip × premi per trip) × indeks upah × (1 + skenario upah); jam orang harian per trip kosong.
Input: L2.E1.BASIS_UPAH, L2.E1.TARIF_BORONG, L1.9.TARIF_JAM_HARIAN, L3.OPS42.PREMI_TRIP (mengisi L2.E6.PREMI_LAYANAN; jangan mengisi L2.E6.PREMI_LAYANAN), L2.E6.JAM_ORANG_LAYANAN (kosong).

**K-53† THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok. Pada bulan pembayaran (nomor bulan 3), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54† Bonus.** Sama dengan THR, memakai faktor bonus dan bulan bonus (2). Jadi saldo utang bonus nol di akhir Februari dan berisi akrual Maret saja di akhir Maret.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

[[K-55]]

[[K-56]]

[[K-57]]

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah borongan dan premi (K-52, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
- LANGSUNG: 40% ke upah layan depot (K-33), 60% ke upah awak armada (K-133);
- TIDAK_LANGSUNG: 40% ke pool 1 depot, 60% ke pool 1 armada;
- STAF_PABRIK: 40% ke pool 2 depot, 60% ke pool 2 armada;
- JUAL ke beban penjualan; UMUM ke beban umum.

---

## I. Aset tetap

[[K-60]]

**K-61† Belanja modal dan aset dalam penyelesaian (register lapis umum).** Belanja modal dibayar tunai pada bulan diisi (tanpa utang), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo aset dalam penyelesaian aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan. Di masukan ini sistem otomasi tangki dibelanjakan Februari (150 juta) dan Maret (200 juta) dan siap pakai Maret. Pembelian truk dan tabung lewat K-110 tidak masuk sini (K-128).
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Garis lurus: (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register), dan berhenti setelah umur habis. Aset dalam penyelesaian tidak disusutkan. Penyusutan per tujuan:
- PABRIK (tangki timbun dan pipa depot; pompa, meter, dan filling plant; truk tangki dan truk gas; tabung gas lama; sistem otomasi tangki mulai Maret) dibagi 40% ke pool 3 depot dan 60% ke pool 3 armada (K-151);
- JUAL (kendaraan pemasaran) ke beban penjualan;
- UMUM (peralatan kantor dan sistem) ke beban umum.

Contoh: truk tangki dan truk gas (9.350 − 1.870 juta) ÷ 96 = 77.916.666,67 per bulan; sistem otomasi 350 juta ÷ 60 = 5.833.333,33 di Maret.
Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63† Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi), disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Tidak dikenai PPN keluaran. Di masukan ini kendaraan pemasaran dilepas Maret: hasil 230 juta, nilai buku akhir Februari 210 juta, laba 20 juta.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** mulai bulan mulai sewa. Di masukan ini lahan pool truk (tujuan **PABRIK**) mulai Februari, 30 juta per bulan, masa 36 bulan, diskonto 10% setahun; nilai kini memakai pembayaran bulan mulai.
- Liabilitas sewa awal = nilai kini 36 pembayaran dengan tarif diskonto ÷ 12, sebagai anuitas di muka (937.484.876). Aset hak guna awal sama besar.
- Bunga bulan itu = saldo liabilitas akhir bulan lalu × tarif ÷ 12 (Februari nol; Maret 7.562.374). Liabilitas akhir = awal + tambahan bulan mulai + bunga − pembayaran.
- Aset hak guna disusutkan nilai awal ÷ masa sewa mulai bulan mulai sewa (26.041.247 per bulan) dan masuk pool 3 kedua engine (K-151).
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa ini tidak masuk dasar PPN masukan.
Input: L1.12.SEWA, L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (12 bulan), mulai bulan pembayaran. Saldo pembuka diamortisasi garis lurus mulai Januari sebesar saldo pembuka ÷ **sisa masa saldo awal** (bila kosong, ÷ masa manfaat), dan berhenti saat habis. Di masukan ini saldo pembuka 6 juta bersisa 2 bulan: 3 juta di Januari dan Februari, nol di Maret; pembayaran Januari 24 juta menambah 2 juta per bulan. Jadi amortisasi 5, 5, 2 juta. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.
Saldo awal: L1.12.PREPAID_SALDO.

**K-66† Akrual beban.** Akrual = (beban umum tunai K-45 + overhead tunai gabungan kedua engine K-152) bulan itu × hari akrual (5) ÷ hari kalender. Uang jalan (K-124), promosi, listing, komisi, pembelian produk dan input armada tidak masuk dasar akrual. Akrual tanpa PPN. Hari akrual dan hari utang lain-lain (K-92) adalah dua periode berurutan. Saldo pembuka akrual dan utang lain-lain dipakai **apa adanya** dari masukan dan tidak dihitung ulang tanpa uang jalan, jadi kas Januari sebelum revolver bisa memuat penyesuaian sekali; di masukan ini penyesuaian itu tampak di arus kas operasi dan saldo revolver, karena kas akhir selalu tepat di kas minimum.
Input: L1.12.HARI_AKRUAL.

[[K-67]]

[[K-68]]

---

## K. Pendanaan

[[K-70]]

**K-71† Rekening koran (revolver) dan kas minimum.** Satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver. Bila kas itu di bawah kas minimum, revolver ditarik sebesar kekurangannya, paling banyak sisa plafon (plafon − saldo akhir bulan lalu). Bila di atas kas minimum, kelebihannya melunasi revolver, paling banyak sebesar saldo akhir bulan lalu. Bunga revolver mengikuti K-70 (dari saldo akhir bulan lalu). Di masukan ini kas akhir tepat 3 M setiap bulan; revolver dilunasi 3,27 M di Januari dan 0,03 M di Februari, dan ditarik 5,88 M di Maret (saldo 5,73; 5,70; 11,57 M; plafon 20 M). Pembiayaan stok (K-28d) bukan fasilitas di sini.
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

**K-72† Ekuitas.** Setoran modal (kosong) menambah modal disetor dan kas. Dividen mengurangi saldo laba dan dibayar tunai di bulan yang sama (pendanaan); di masukan ini 1,5 M di Maret. Saldo laba akhir = awal + laba bersih − dividen. Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu.
Input: L1.13.SETOR_MODAL, L1.13.DIVIDEN.

---

## L. Pajak

**K-80† PPN keluaran.** Terutang pada bulan penjualan. Dasar = pendapatan neto per segmen (K-14) × porsi kena PPN segmen itu (1 untuk keduanya). PPN keluaran = dasar × tarif PPN.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian + dasar pembelian non-bahan + belanja modal register (K-61) + pembelian unit armada baru (K-128).
- Pembelian = nilai pembelian produk depot (bruto sebelum rabat dan klaim, K-26) + nilai pembelian solar, ban, dan pelumas (K-122).
- Dasar pembelian non-bahan = beban umum tunai (K-45) + overhead tunai gabungan kedua engine (K-152: termasuk servis dan perbaikan darurat, **tanpa** uang jalan) + promosi + listing. **Tidak** memuat pembelian unit armada baru dan belanja modal.

PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan (90%, satu porsi untuk semua jenis pembelian).
Tidak masuk dasar: uang jalan (K-124), gaji, upah, premi, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi biaya bersama entitas, uang muka, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

[[K-82]]

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (nol). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (Januari: seluruhnya). Beban bulanan bisa negatif: di Februari −550.721, karena bulan itu rugi sebelum pajak.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 (180 juta per bulan) dan pelunasan PPh 29 (140 juta di Maret) dibayar tunai sesuai input. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo **bertanda** (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Di masukan ini positif di Januari (53,2 juta) dan negatif di Februari (−127,4 juta) dan Maret (−327,7 juta). Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

[[K-85]]

**K-86† PPh final.** Tidak ada penghasilan final (nol).

[[K-87]]

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per segmen = pendapatan neto segmen bulan itu (K-14) × (1 + porsi kena PPN × tarif PPN) × hari piutang ÷ hari kalender (pelanggan industri 30 hari, agen dan pangkalan 7 hari). Cadangan kerugian = saldo piutang × persen cadangan (0,5% dan 0,2%). Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (beban penjualan; negatif di Januari dan Februari). Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91† Utang usaha.** Saldo = pembelian kedua engine bulan itu (K-81: produk depot + input armada) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan (7) ÷ hari kalender. Rabat, klaim, dan uang muka tebusan tidak mengurangi dasar ini.
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81, **tanpa** uang jalan) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain (30) ÷ hari kalender. Belanja modal, pembelian unit armada baru, dan uang jalan tidak menimbulkan utang. Saldo pembuka utang lain-lain dipakai apa adanya dari masukan (K-66).
Input: L1.14.DPO_LAIN.

**K-93† Uang muka.** Uang muka pelanggan (hanya agen dan pangkalan) dan uang muka pemasok lapis umum diisi sebagai saldo akhir bulan; perubahannya arus kas operasi. Uang muka pelanggan tidak dikenai PPN. Uang muka tebusan ada di K-28c. Deposit tabung pelanggan tidak dimodelkan pada bulan BP.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Jumlah saldo persediaan produk depot (K-28, tanpa penyisihan) + jumlah saldo persediaan solar, ban, dan pelumas armada (K-123).

**K-95† Aset modal kerja.** Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain kedua engine (piutang klaim pemasok + uang muka tebusan, K-28c; kasbon, K-124; piutang klaim asuransi, K-127) + uang muka pemasok lapis umum + biaya dibayar di muka. Piutang talangan nol. Saldo PPN dan PPh lebih bayar **tidak** masuk sini (tetap bertanda di K-96).
Input: L1.14.TALANGAN, L1.14.HARI_TAGIH_TALANGAN (keduanya kosong).

**K-96† Liabilitas modal kerja.** Utang usaha + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo bertanda, K-84) + saldo PPN (saldo bertanda, K-82) + provisi + pembiayaan stok depot (K-28d).

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-16)
- − Beban pokok penjualan (K-137: depot + armada)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset register (K-63) + input lain-lain (6 juta di Februari) − beban provisi (K-67) + klaim asuransi yang pulih (K-127)
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman (berjangka dan revolver) + bunga sewa + bunga pembiayaan stok (K-28d) − pendapatan bunga
- = Laba sebelum pajak
- − Pajak (beban pajak kini + beban pajak tangguhan)
- = Laba bersih
- \+ Penghasilan komprehensif lain (= − pengukuran kembali imbalan kerja)
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset register + penyusutan aset hak guna + penyusutan unit armada baru (K-128). EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset register + aset dalam penyelesaian + aset hak guna + nilai buku unit armada baru (K-128) + saldo pajak tangguhan neto (bertanda, K-85).
- Jumlah liabilitas = liabilitas modal kerja (K-96, termasuk pembiayaan stok) + pinjaman (berjangka dan revolver) + liabilitas sewa.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset register
  - − kenaikan aset modal kerja (K-95)
  - \+ kenaikan liabilitas modal kerja (K-96)
  - − pengukuran kembali imbalan kerja (pos nonkas yang menaikkan liabilitas imbalan kerja tanpa lewat laba)

  Karena itu bunga, pajak, PPN atas belanja modal dan unit baru, uang muka tebusan, piutang klaim, dan perubahan pembiayaan stok berada di operasi.
- **Investasi** = hasil pelepasan aset register − belanja modal register − pembelian unit armada baru (keduanya tanpa PPN).
- **Pendanaan sebelum revolver** = pencairan pinjaman − angsuran − porsi pokok sewa + setoran modal − dividen.
- **Pendanaan** = pendanaan sebelum revolver + penarikan (− pelunasan) revolver.
- **Arus kas bersih** = operasi + investasi + pendanaan. **Kas akhir** = kas awal + arus kas bersih.

[[K-104]]

---
