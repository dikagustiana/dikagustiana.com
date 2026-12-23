**K-40† Pengiriman lapis umum.** Nol. Tidak ada unit terjual lapis umum (jam operasi armada bukan unit terjual, K-140) dan ongkos kirim per unit kosong.
Input: L1.8.KIRIM_UNIT (kosong).

**K-41† Komisi.** Nol: persen komisi kosong di kedua kelas pemilik. Bila diisi: pendapatan neto kelas pemilik (K-116) × persen komisi, dibayar tunai bulan itu, tanpa PPN masukan dan tanpa utang.
Input: L1.8.KOMISI_PCT (kosong).

**K-43† Listing dan program dagang.** Nol (kosong). Bila diisi: nominal per kanal per bulan, kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.LISTING (kosong).

**K-44† Isi beban penjualan.** Beban penjualan = promosi (K-42) + biaya SDM kelompok JUAL (K-58) + penyusutan aset register bertujuan JUAL (kendaraan pemasaran) + beban kerugian piutang (K-90, negatif bila cadangan turun) + beban penjualan engine, yaitu beban tender dan jaminan kontrak kedua kelas pemilik (K-118). Pengiriman, komisi, dan listing nol. Beban penjualan engine kena PPN masukan dan masuk utang lain-lain, tetapi tidak masuk akrual.

**K-45† Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi: sewa kantor jangka pendek, listrik dan air kantor, telepon dan internet, ATK, perjalanan, jasa profesional, perizinan, asuransi non-pabrik, TI, pemeliharaan kantor dan kendaraan, representasi, sumbangan, administrasi bank, dan lain-lain. Di masukan ini sembilan pos diisi (sewa kantor 45 juta; listrik dan air 7; telepon dan internet 5; ATK 3; perjalanan 8; jasa profesional 60; perizinan 4; TI 9 + 3; administrasi bank 2 juta), jumlah dasarnya 146 juta per bulan. Semuanya kena PPN masukan, masuk akrual, dan masuk utang lain-lain (K-92).
- Biaya SDM kelompok UMUM.
- Penyusutan aset tetap dan aset hak guna bertujuan UMUM.
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-65).
- Alokasi biaya bersama dari entitas lain = biaya bersama × porsi entitas (80 juta × 25% = 20 juta per bulan), tidak diindeks. Dibayar tunai di bulan yang sama dan tidak kena PPN.

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PERJALANAN_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.TI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.BANK_DASAR, L1.10.LAIN_UMUM_DASAR (semuanya per departemen), L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

**K-50† Kelompok dan jumlah orang.** Lima kelompok:
- LANGSUNG: operator dan mekanik armada serta tenaga lapangan kontrak bergaji bulanan (115 orang), dipikul kedua engine (K-143);
- TIDAK_LANGSUNG: pengawas dan mandor (30), dipikul kedua engine;
- STAF_PABRIK: staf teknik, bengkel, dan proyek (22), dipikul kedua engine;
- JUAL (4);
- UMUM (14).

Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong). Kebutuhan operator armada (K-11) dan kebutuhan tenaga lapangan kontrak tidak mengubah jumlah orang. Pekerja harian tidak dihitung per orang; biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS.

**K-52† Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = upah harian dan premi operator armada (K-33a) + upah harian dan borongan kontrak (nol, K-128). Tidak ada biaya shift. Upah ini masuk biaya SDM LANGSUNG dan utang gaji (K-56), lalu dibagi ke kedua engine (K-143).
Input: L2.E6.JAM_ORANG_LAYANAN, L2.E6.PREMI_LAYANAN, L2.E7.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN.

**K-55† BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah sesudah indeks upah; batas upah program) × tarif program. Batas hanya ada untuk Kesehatan (12 juta) dan JP (10 juta); batas kosong berarti tanpa batas. Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur. Iuran bagian karyawan dan potongan PPh 21 tidak dimodelkan terpisah. Iuran atas upah harian dan premi tidak dihitung (lingkup model).
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan premi (K-52, hanya LANGSUNG) bulan itu) × hari gaji belum dibayar ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian dan premi (K-52, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
- LANGSUNG: 85% ke upah operator armada (K-33), 15% ke upah langsung kontrak (K-133);
- TIDAK_LANGSUNG: 85% ke pool 1 armada, 15% ke pool 1 kontrak (K-29, K-129);
- STAF_PABRIK: 85% ke pool 2 armada, 15% ke pool 2 kontrak;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis. Aset dalam penyelesaian tidak disusutkan. Penyusutan per tujuan:
- PABRIK (armada alat berat, bengkel dan workshop, peralatan bengkel baru mulai Februari, kendaraan sarana lapangan sampai Februari): 85% ke pool 3 armada dan 15% ke pool 3 kontrak (K-143), lalu ke beban pokok atau beban kapasitas menganggur masing-masing engine;
- JUAL (kendaraan pemasaran) ke beban penjualan;
- UMUM (peralatan kantor) ke beban umum.

Unit armada yang dibeli lewat engine (K-28) tidak ada di register ini.
Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Di masukan ini sewa mess dan base camp mulai Februari, 60 juta per bulan untuk 24 bulan dengan diskonto 12% setahun; sebelum bulan mulai tidak ada pembayaran.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka. Aset hak guna awal sama besar.
- Pada bulan mulai: aset hak guna dan liabilitas bertambah sebesar nilai itu, pembayaran pertama langsung mengurangi liabilitas, dan bunga bulan itu nol.
- Bulan berikutnya: bunga = saldo liabilitas akhir bulan lalu × tarif ÷ 12; liabilitas akhir = awal + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa. Tujuannya PABRIK, jadi penyusutannya dibagi ke pool 3 kedua engine (K-143).
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ sisa masa saldo awal bila sisa masa itu diisi, atau ÷ masa manfaat bila tidak; berhenti saat saldo pembuka habis. Kedua cicilan dijumlahkan. Di masukan ini saldo pembuka 9 juta dengan sisa masa 3 bulan (3 juta per bulan) dan pembayaran Januari 36 juta bermasa 12 bulan (3 juta per bulan).
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead tunai kedua engine) bulan itu × hari akrual ÷ hari kalender.

**Overhead tunai engine:** armada = pool 4 sampai 9 (bagian dasar + bagian mengikuti kegiatan) + servis dan suku cadang + perbaikan kerusakan (K-38); kontrak = pool 4 sampai 10 (bagian dasar + bagian mengikuti kegiatan) (K-129, K-129a).

Yang **tidak** masuk dasar akrual: pembelian solar, ban, dan pelumas, alat sewa pihak ketiga, mobilisasi dan demobilisasi, beban tender, promosi, upah dan premi, dan pembelian unit armada. Akrual tanpa PPN. Lihat juga K-92: hari akrual dan hari utang lain-lain adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
Input: L1.12.HARI_AKRUAL.

**K-68† Derivatif dan kas dibatasi.** Tidak dipakai (kosong). Kedua engine tidak punya kas dibatasi.
Input: L1.12.DERIVATIF_NW, L1.12.DERIVATIF_KAS, L1.12.PORSI_LINDUNG, L1.12.KAS_DIBATASI_LAIN.

**K-80† PPN keluaran.** Dasar per kelas pemilik = jumlah atas kontrak miliknya dari (uang muka diterima + termin bruto − pelunasan uang muka) (K-119), terutang saat uang muka diterima dan termin ditagih, **bukan** saat pendapatan diakui. Retensi ditahan tidak mengurangi dasar dan retensi ditagih tidak menambahnya. PPN keluaran = jumlah atas kelas pemilik dari (dasar × porsi kena PPN kelas itu, keduanya 1) × tarif PPN. Klaim kerusakan yang pulih dan hasil pelepasan aset tidak dikenai PPN keluaran.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar terdiri atas:
- pembelian: solar, ban, dan pelumas armada (K-22) + biaya alat sewa pihak ketiga kontrak (K-124); tidak ada pengurangan penjualan internal;
- dasar pembelian non-bahan;
- belanja modal register aset (K-61);
- pengeluaran pembelian unit armada (K-28).

Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead tunai kedua engine (K-66) + promosi + beban tender dan jaminan (K-118) (pengiriman dan listing nol). PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan (0,9). Satu porsi berlaku untuk semua jenis pembelian.

Tidak masuk dasar PPN masukan: gaji, upah harian dan premi, BPJS, komisi, mobilisasi dan demobilisasi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, penyusutan, biaya armada yang dibagikan ke kontrak (K-142), dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi. Di masukan ini saldonya positif dan menurun (40 juta pembuka; 38; 35; 30 juta).
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86† PPh final.** Tidak ada penghasilan final di OPS-44 (nol). Pendapatan jasa pertambangan dikenai PPh badan biasa (K-83).

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kelas pemilik = dasar piutang kelas itu bulan itu (K-119: termin bruto − pelunasan uang muka − retensi ditahan + retensi ditagih; **bukan** pendapatan) × (1 + porsi kena PPN × tarif PPN) × hari piutang (swasta 45, badan usaha 60) ÷ hari kalender. Seluruh dasar, termasuk retensi ditagih, dikalikan faktor PPN itu. Saldo dihitung ulang tiap bulan dan tidak dibatasi satu bulan tagihan. Cadangan kerugian per kelas = saldo piutang × persen cadangan (0,5% dan 0,2%). Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu, boleh negatif (disajikan di beban penjualan). Penghapusan piutang tidak dimodelkan. Piutang retensi, aset kontrak, dan piutang klaim tidak dicadangkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91† Utang usaha.** Saldo = pembelian bulan itu (solar, ban, dan pelumas armada, K-22, + alat sewa pihak ketiga kontrak, K-124) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal dan pembelian unit armada tidak menimbulkan utang. Mobilisasi dan demobilisasi dibayar tunai bulan itu, tanpa utang.
Input: L1.14.DPO_LAIN.

**K-93† Uang muka.** Uang muka pemasok diisi sebagai saldo akhir bulan (300; 250; 350 juta); perubahannya adalah arus kas operasi. Uang muka kontrak dihitung di K-119; uang muka pelanggan lapis umum kosong supaya tidak ganda.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.
Saldo awal (nol): L1.14.UM_PEMASOK, L1.14.UM_PELANGGAN.

**K-94† Persediaan di neraca.** Persediaan = saldo solar, ban, dan pelumas armada (K-23). Material kontrak dan cadangannya nol. Pekerjaan kontrak yang sudah diakui pendapatannya tetapi belum ditagih adalah aset kontrak (K-119a), bukan persediaan.

**K-95† Aset modal kerja.** Aset modal kerja = piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (piutang klaim armada, K-27, + aset kontrak, K-119a, + piutang retensi, K-119) + uang muka pemasok + biaya dibayar di muka. Piutang dana talangan dan PPh final dibayar di muka nol.

**PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96). Nilai buku unit armada baru (K-28) juga di luar pos ini.
Input: L1.14.TALANGAN, L1.14.HARI_TAGIH_TALANGAN (kosong).

**K-96† Liabilitas modal kerja.** Liabilitas modal kerja = utang usaha (K-91) + utang lain-lain (K-92) + uang muka pelanggan (nol) + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi umum + liabilitas operasi lain engine (liabilitas kontrak, K-119a, + saldo uang muka kontrak, K-119, + provisi pemeliharaan, K-119b, + provisi kerugian kontrak, K-119c, semua kontrak; armada nol). Di masukan ini saldo PPN Februari dan Maret negatif (lebih bayar) dan masuk sebagai angka negatif.

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih = pendapatan ketiga kontrak menurut progres (K-115; armada nol)
- − Beban pokok penjualan = beban pokok armada (K-37) + beban pokok kontrak (K-137), tanpa eliminasi
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset register (K-63) + input lain-lain − beban provisi (K-67) + klaim kerusakan yang pulih (K-27)
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman + bunga sewa − pendapatan bunga − laba selisih kurs (nol)
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset register (semua tujuan) + penyusutan aset hak guna + penyusutan unit armada baru (K-28). EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka dan amortisasi mobilisasi bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap register + aset dalam penyelesaian + aset hak guna + nilai buku unit armada baru (K-28) + saldo pajak tangguhan neto (**bertanda**, K-85) + kas dibatasi dan nilai wajar derivatif (nol, K-68).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset register
  - − kenaikan aset modal kerja (K-95)
  - \+ kenaikan liabilitas modal kerja (K-96, termasuk uang muka kontrak, provisi, dan perubahan saldo PPN dan utang PPh bertanda)
  - − pengukuran kembali imbalan kerja (K-57: nonkas, tetapi menaikkan liabilitas imbalan kerja)

  Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal dan pembelian unit armada), uang muka kontrak yang diterima, mobilisasi, klaim kerusakan, dan pembayaran biaya dibayar di muka berada di operasi. Penyesuaian selisih kurs dan derivatif nol.
- **Investasi** = hasil pelepasan aset tetap register − belanja modal register − pengeluaran pembelian unit armada (K-28); semuanya tanpa PPN.
- **Pendanaan sebelum revolver** = pencairan pinjaman − angsuran − porsi pokok sewa + setoran modal − dividen.
- **Pendanaan** = pendanaan sebelum revolver + penarikan (pelunasan) revolver.
- **Arus kas bersih** = operasi + investasi + pendanaan.
- **Kas akhir** = kas awal + arus kas bersih.

Di masukan ini kas sebelum revolver selalu di atas kas minimum 5 M, jadi revolver tidak pernah ditarik.

