## F. Beban penjualan

**K-40† Pengiriman lapis umum.** Volume per kanal × ongkos kirim per unit kanal itu. Ongkosnya kosong di keempat kanal, jadi **nol**.
Input: L1.8.KIRIM_UNIT (kosong).

**K-41† Komisi lapis umum.** Pendapatan neto kanal sebelum eliminasi × persen komisi kanal. Kosong di keempat kanal, jadi **nol**; komisi platform delivery dihitung di engine dapur (K-118).
Input: L1.8.KOMISI_PCT (kosong).

**K-42 Promosi.** Dasar promosi (30 juta) × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain, tidak masuk akrual.
Input: L1.8.PROMOSI_DASAR.

**K-43† Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan, tidak diindeks. Di masukan ini hanya `delivery online`, 6 juta di Februari. Kena PPN masukan dan masuk utang lain-lain, tidak masuk akrual.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Pengiriman lapis umum (nol) + komisi lapis umum (nol) + promosi + listing + biaya SDM kelompok JUAL + penyusutan bertujuan JUAL (kendaraan belanja dan antar, Januari dan Februari) + beban kerugian piutang (K-90) + beban penjualan engine (hanya komisi platform, K-118).

---

## G. Beban umum dan administrasi

**K-45† Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi. Di masukan ini satu departemen dan tujuh pos diisi: sewa kantor 45 juta, jasa profesional 9 juta, ATK 1,2 juta, listrik dan air kantor 2,5 juta, telepon dan internet 1,8 juta, TI 3,5 juta, administrasi bank 0,9 juta (jumlah dasar 63,9 juta). Tujuh pos lain kosong. Semuanya kena PPN masukan, masuk akrual, dan masuk utang lain-lain (K-92).
- Biaya SDM kelompok UMUM.
- Penyusutan aset tetap dan aset hak guna bertujuan UMUM (peralatan kantor dan kasir).
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-65).
- Alokasi biaya bersama dari entitas lain (kosong, nol).

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.TI_DASAR, L1.10.BANK_DASAR.
Input (kosong): L1.10.PERJALANAN_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.LAIN_UMUM_DASAR, L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

---

## H. Sumber daya manusia

**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (58 orang: kru dapur, pramusaji, dan petugas gudang bergaji bulanan), TIDAK_LANGSUNG (6), STAF_PABRIK (4, staf operasi), JUAL (3), UMUM (5). Tiga kelompok pertama dipikul ketiga engine (K-245). Jumlah orang bulanan = jumlah dasar + jumlah khusus (kosong). Jam orang di engine tidak mengubah jumlah orang.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS (kosong).

{{K-51}}

**K-52† Upah harian dan borongan.** Nol. Semua aktivitas gudang, stasiun dapur, dan zona ruang makan berbasis `BULANAN`, dan shift tambahan tidak dipakai; tarif jam harian 22.000 terisi tetapi tidak terpakai.
Input: L1.9.TARIF_JAM_HARIAN.

{{K-53}}

{{K-54}}

**K-55† BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas; di masukan ini batas hanya untuk Kesehatan (12 juta) dan JP (10 juta). Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur. Dasar upah UMUM (10,5 juta) melewati batas JP.
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = gaji bulanan (K-51; upah harian nol) × 5 hari gaji belum dibayar ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × 10 hari belum disetor ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

{{K-57}}

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian (nol) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Di masukan ini sama di ketiga bulan: LANGSUNG 353.280.088; TIDAK_LANGSUNG 36.777.552; STAF_PABRIK 42.640.640; JUAL 27.982.920; UMUM 66.576.000. Tujuannya:
- LANGSUNG: upah langsung gudang 10% (K-33), dapur 60% (K-133), ruang makan 30% (K-233);
- TIDAK_LANGSUNG: pool 1 ketiga engine; STAF_PABRIK: pool 2 ketiga engine, porsi yang sama;
- JUAL ke beban penjualan; UMUM ke beban umum.

---

## I. Aset tetap

{{K-60}}

**K-61† Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan. Di masukan ini oven kombinasi baru dibelanjakan **dan** siap pakai di Februari (180 juta), jadi saldo AdP selalu nol.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.
Saldo awal (nol): L1.11.ADP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register), dan berhenti setelah umur habis. Aset dalam penyelesaian tidak disusutkan. Penyusutan per tujuan:
- PABRIK (peralatan dapur sentral, renovasi dan interior outlet, ruang dingin dan rak gudang, dan oven kombinasi baru mulai Februari): dibagi ke pool 3 ketiga engine (K-245);
- JUAL (kendaraan belanja dan antar, sampai Februari) ke beban penjualan;
- UMUM (peralatan kantor dan kasir) ke beban umum.

Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

{{K-63}}

Di masukan ini kendaraan belanja dan antar dilepas Maret dengan hasil 150 juta; nilai buku akhir Februari 156.875.000, jadi rugi 6.875.000.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Di masukan ini hanya sewa ruko outlet kedua, mulai Maret, 25 juta per bulan untuk 36 bulan, diskonto 11% setahun.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka. Aset hak guna awal sama besar.
- Pada bulan mulai: aset hak guna dan liabilitas bertambah sebesar nilai itu, pembayaran pertama langsung mengurangi liabilitas, dan bunga bulan itu nol.
- Bulan berikutnya: bunga = saldo liabilitas akhir bulan lalu × tarif ÷ 12; liabilitas akhir = awal + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa. Tujuannya PABRIK, jadi masuk pool 3 ketiga engine (K-245).
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi. Di Maret porsi pokok = seluruh 25 juta.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan. Akhir Maret: aset hak guna 749.215.566 dan liabilitas sewa 745.621.725.
Input: L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran. Saldo pembuka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ sisa masa saldo awal bila diisi, atau ÷ masa manfaat bila kosong, dan berhenti saat saldo pembuka habis. Di masukan ini saldo pembuka 3 juta ÷ 12 = 250.000 dan pembayaran Januari 18 juta ÷ 12 = 1.500.000, jadi amortisasi 1.750.000 setiap bulan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL (kosong).

**K-66† Akrual beban.** Akrual = (beban umum tunai K-45 + biaya tunai ketiga engine: K-38, K-138, K-238) bulan itu × 5 hari akrual ÷ hari kalender. **Tidak** masuk: pembelian bahan, komisi platform, promosi, listing, dan gaji. Akrual tanpa PPN. Hari akrual dan hari utang lain-lain (K-92) adalah dua periode berurutan.
Input: L1.12.HARI_AKRUAL.

**K-67 Provisi umum.** Kosong di masukan ini (nol). Bila diisi, beban provisi mengurangi pendapatan (beban) lain-lain, nonkas; pemakaian mengurangi saldo dan kas.
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68 Derivatif dan kas dibatasi.** Tidak dipakai di masukan ini.
Input: L1.12.DERIVATIF_NW, L1.12.DERIVATIF_KAS, L1.12.PORSI_LINDUNG, L1.12.KAS_DIBATASI_LAIN.

---

## K. Pendanaan

{{K-70}}

{{K-71}}

Di masukan ini saldo pembuka revolver nol dan kas sebelum revolver selalu di atas kas minimum 250 juta, jadi revolver tidak bergerak dan tidak berbunga.

{{K-72}}

---

## L. Pajak

**K-80† PPN keluaran.** Terutang pada bulan penjualan. Dasar per kanal = pendapatan neto kanal (K-240) × (1 − porsi internal) × porsi kena PPN kanal itu: 1 untuk `dine-in`, `take-away`, dan `delivery online`; `dapur outlet` kosong dan dasarnya sudah nol. PPN keluaran = dasar × tarif PPN. Biaya layanan ruang makan ikut dasar; komisi platform tidak mengurangi dasar.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bersih (K-243: pembelian ketiga engine − penjualan internal) + dasar pembelian non-bahan + belanja modal (K-61).
- Pembelian gudang dihitung atas kg dibeli termasuk yang ditolak, tanpa dikurangi klaim (K-27).
- Dasar pembelian non-bahan = beban umum tunai (K-45) + biaya tunai ketiga engine (K-38, K-138, K-238) + pengiriman lapis umum (nol) + promosi + listing + komisi platform (K-118).

PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan (0,9). Satu porsi berlaku untuk semua jenis pembelian. Tidak masuk dasar: gaji, BPJS, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, penyusutan, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

{{K-82}}

{{K-83}}

{{K-84}}

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer (5; 4,5; 4 juta). Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas (nol; 0,5; 0,5 juta). Saldo **bertanda** masuk jumlah aset (K-102): positif menambah, negatif mengurangi.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86 PPh final.** Tidak ada penghasilan final di OPS-33 (nol).

{{K-87}}

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = dasar piutang kanal bulan itu (K-240, K-246) × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO: dine-in 2, take-away 1, delivery online 7) ÷ hari kalender. Kanal `dapur outlet` nol. Piutang delivery dihitung atas pendapatan neto **sebelum** komisi platform. Cadangan kerugian kanal = saldo piutang × persen cadangan (hanya delivery online, 0,5%). Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (disajikan di beban penjualan; boleh negatif). Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91† Utang usaha (bahan).** Saldo = pembelian bersih bulan itu (K-243) × (1 + tarif PPN × porsi PPN masukan) × 14 hari utang bahan ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81, termasuk komisi platform) × (1 + tarif PPN × porsi PPN masukan) × 30 hari utang lain ÷ hari kalender. Belanja modal tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.

**K-93 Uang muka.** Uang muka pelanggan dan uang muka pemasok kosong (nol). Bila diisi, nilainya adalah saldo akhir bulan dan perubahannya arus kas operasi.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Persediaan = saldo bahan gudang (K-28) + saldo bahan dapur (K-127) + saldo perlengkapan meja (K-226). Barang dalam proses, menu jadi, dan semua penyisihan nol. Tidak ada koreksi laba antar-engine (K-243).

**K-95† Aset modal kerja.** Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (nol) + piutang talangan (nol) + uang muka pemasok (nol) + biaya dibayar di muka + PPh final dibayar di muka (nol). Saldo PPN atau PPh badan yang lebih bayar **tidak** masuk sini (tetap bertanda di K-96).
Input: L1.14.TALANGAN, L1.14.HARI_TAGIH_TALANGAN (keduanya kosong).

**K-96† Liabilitas modal kerja.** Utang usaha + utang lain-lain + uang muka pelanggan (nol) + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi (nol) + liabilitas operasi lain engine (nol).

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-243) = pendapatan neto dapur + biaya layanan ruang makan: 1.340.380.000; 1.185.838.812,5; 1.473.272.125
- − Beban pokok penjualan (K-243) = K-37 + K-137 + K-237 − penjualan internal
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba (rugi) pelepasan aset (Maret) + input lain-lain (Februari 1,5 juta) − beban provisi (nol)
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman + bunga sewa (nol sampai Maret) − pendapatan bunga (0,3 juta per bulan) − laba selisih kurs (nol)
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain (nol; pengukuran kembali imbalan kerja kosong)
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101 Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap + penyusutan aset hak guna, yaitu **seluruh** penyusutan yang terjadi bulan itu (termasuk yang masuk pool ketiga engine). EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap + aset dalam penyelesaian + aset hak guna + saldo pajak tangguhan neto (**bertanda**, K-85).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain (nol).

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset (rugi menambah)
  - − kenaikan aset modal kerja (K-95)
  - \+ kenaikan liabilitas modal kerja (K-96)
  - − pengukuran kembali imbalan kerja, laba selisih kurs, dan pos derivatif (semuanya nol)

  Karena itu bunga, pajak, PPN atas pembelian (termasuk atas belanja modal), pembayaran THR, dan pembayaran biaya dibayar di muka berada di operasi.
- **Investasi** = hasil pelepasan aset tetap − belanja modal (tanpa PPN).
- **Pendanaan sebelum revolver** = pencairan pinjaman − angsuran − porsi pokok sewa + setoran modal (nol) − dividen.
- **Pendanaan** = pendanaan sebelum revolver + penarikan (pelunasan) revolver (nol).
- **Arus kas bersih** = operasi + investasi + pendanaan. **Kas akhir** = kas awal + arus kas bersih.

**K-104 Pos memo.**
- PPh badan tahun berjalan = angka kumulatif di K-83.
- Dasar pembelian non-bahan kena PPN = angka di K-81.
- Saldo PPN dan utang PPh = saldo bertanda di K-82 dan K-84.
- OCI pengukuran kembali dan OCI lindung nilai nol.

---

## O. Pos rincian, akun TB, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan (bukan kumulatif) menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.OPS33.VOL_DINE_IN | Porsi dine-in per menu (K-110) = cover **terlayani** kedua zona × porsi per cover ÷ (1 + skenario volume); **tidak** termasuk take-away dan delivery, dan **tidak** dikurangi void. |
| L3.OPS33.KIRIM_KE_DAPUR | Kiriman diminta per bahan gudang (K-10) = **pembelian** (bukan pemakaian) dapur atas bahan yang asalnya bahan itu ÷ (1 + skenario volume); **tidak** termasuk bahan asal `BELI` dan belum dikali tingkat pemenuhan. |
| L3.OPS33.HARGA_JUAL_TRANSFER | Harga transfer per kg gudang (K-10a) = biaya rata-rata gudang bulan itu ÷ (1 + skenario harga); **tidak** termasuk biaya layan gudang, waste, dan laba. |
| L3.OPS33.KOMISI_PLATFORM | Komisi platform (K-118) = pendapatan neto delivery ketiga menu **sesudah** diskon × 20%; **tidak** termasuk listing dan PPN. |
| L2.E1.STOK_TARGET | Target stok akhir gudang per bahan (K-25) = unit terjual gudang bulan **berikut** × (tunggu + siklus + par level) ÷ hari kalender bulan itu; Maret memakai kiriman Maret. |
| L2.E1.BELI_UNIT | Kg dibeli gudang per bahan (K-25) = kebutuhan layak ÷ (1 − persen ditolak); **termasuk** kg yang ditolak saat terima. |
| L2.E1.UTILISASI | Utilisasi per aktivitas gudang (K-22) = yang terbesar dari rasio jam alat, rasio unit, dan rasio jam orang; **tidak** memuat utilisasi ruang. |
| L2.E1.HPP_UNIT | Biaya rata-rata per kg gudang (K-28) = (saldo lalu + pembelian − klaim ditolak) ÷ (stok lalu + kg layak); **tidak** termasuk biaya layan gudang. |
| L2.E1.STOK_UNIT | Stok akhir gudang per bahan, kg (K-25); **tidak** termasuk stok bahan yang sudah di dapur. |
| L2.E1.SUSUT_RP | Beban waste dan selisih opname per bahan (K-28) = stok **bulan lalu** × persen waste × biaya rata-rata; **tidak** termasuk bahan dibuang karena umur dan bahan ditolak saat terima. |
| L2.E1.AFKIR | Beban bahan dibuang karena lewat umur per bahan (K-28); hanya sayur dan buah segar; **tidak** termasuk waste. |
| L2.E1.SALDO_DAGANG | Saldo persediaan gudang Rp akhir per bahan (K-28); **tidak** termasuk bahan dapur dan perlengkapan meja. |
| L2.E1.IF_PDPT_INTERNAL | Penjualan internal gudang (K-243) = jumlah unit terjual × biaya rata-rata ketiga bahan; **angka yang dieliminasi**, bukan pendapatan laporan. |
| L2.E1.IDLE | Beban kapasitas menganggur gudang (K-31); **tidak** termasuk dapur dan ruang makan. |
| L2.E1.OVH_PRODUK | Biaya gudang per bahan (K-32) = alokasi sepuluh pool (variabel + tetap terserap); **tidak** termasuk upah langsung dan beban menganggur. |
| L2.E1.UPAH_PRODUK | Upah langsung gudang per bahan (K-33) = biaya SDM LANGSUNG × 0,1 × porsi jam orang bahan; **termasuk** lembur, THR, bonus, BPJS. |
| L2.E2.INPUT_STASIUN | Porsi masuk per menu dan stasiun (K-121); di persiapan = produksi ÷ (1 − susut), di masak dan rakit = produksi. |
| L2.E2.UTIL_PENENTU | Utilisasi tertinggi stasiun dapur (K-122), dari jam **alat**; **tidak** memakai jam kru. |
| L2.E2.PAKAI_M | Pemakaian per bahan dapur, satuan (K-125) = input produksi × resep × (1 + porsi berlebih), jumlah ketiga menu; **bukan** kiriman gudang. |
| L2.E2.BELI_RP | Nilai pembelian per bahan dapur (K-126); bahan `INTERNAL` pada harga transfer, bahan `BELI` pada harga beli; **sebelum** eliminasi, tanpa PPN. |
| L2.E2.HARGA_RATA | Harga rata-rata tertimbang per bahan dapur (K-127); **tidak** sama dengan harga transfer bulan itu karena memuat stok awal dapur. |
| L2.E2.SALDO_BAHAN | Saldo bahan dapur Rp akhir per bahan (K-127); **tidak** termasuk stok gudang. |
| L2.E2.PDPT_NETO | Pendapatan neto per menu dan saluran (K-114) = kotor − diskon − void; **tidak** dikurangi komisi platform dan **tidak** termasuk biaya layanan. |
| L2.E2.UPAH_PRODUK | Upah langsung dapur per menu (K-133) = biaya SDM LANGSUNG × 0,6 × porsi jam kru menu. |
| L2.E2.ENERGI | Energi proses per menu (K-128), dari porsi **keluar** stasiun, diindeks inflasi; **tidak** termasuk pool listrik dapur. |
| L2.E2.OVH_PRODUK | Overhead per menu (K-132) = alokasi sepuluh pool (variabel + tetap terserap); **tidak** termasuk energi proses, upah langsung, dan beban menganggur. |
| L2.E2.IDLE | Beban kapasitas menganggur dapur (K-131); **tidak** termasuk gudang dan ruang makan. |
| L2.E2.HPP_UNIT | Biaya per porsi per menu (K-135) = biaya produksi ÷ volume produksi; **tidak** termasuk beban menganggur, komisi, dan biaya ruang makan. |
| L2.E5.KAP_BULAN | Kapasitas cover per zona (K-220) = kursi tersedia × hari jual × putaran; hari jual dari hari **kalender**. |
| L2.E5.TERJUAL | Cover terlayani per zona (K-221) = min(permintaan; kapasitas), termasuk skenario volume; **bukan** jumlah transaksi. |
| L2.E5.OKUPANSI_TOTAL | Cover kedua zona ÷ kapasitas kedua zona (K-221); **bukan** rata-rata okupansi zona. |
| L2.E5.FAKTOR_SERAP | Faktor serap ruang makan (K-231) = min(1; okupansi total ÷ 0,35). |
| L2.E5.PDPT_NETO | Biaya layanan per zona (K-211) = cover terlayani × biaya layanan per cover; **tidak** termasuk pendapatan menu dine-in. |
| L2.E5.BELI_RP | Pembelian perlengkapan meja (K-226); **tidak** termasuk bahan dapur dan kemasan. |
| L2.E5.ENERGI_T | Energi langsung per zona (K-228), diindeks inflasi; **tidak** termasuk pool listrik ruang makan. |
| L2.E5.UPAH_T | Upah langsung per zona (K-233) = biaya SDM LANGSUNG × 0,3 × porsi jam orang zona; **bukan** menurut jam alat atau luas. |
| L2.E5.OVH_T | Overhead per zona (K-232) = alokasi sepuluh pool (variabel + tetap terserap); **tidak** termasuk energi langsung dan beban menganggur. |
| L2.E5.IDLE | Beban kapasitas menganggur ruang makan (K-231); nol di Maret. |
| L2.E5.HPP_T | Beban pokok per zona (K-234) = perlengkapan + upah + energi + overhead; **tidak** termasuk beban menganggur dan bahan makanan. |

### O.2 Isi akun TB

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. Akun neraca = saldo akhir bulan (aset debit positif, liabilitas dan ekuitas kredit negatif); jumlah semua akun neraca = 0. TB dicatat **menurut sifat** dan **sebelum** eliminasi: penjualan internal gudang ada di PENJ_DAGANG dan beban pokok bahan terkirim ada di HPP; tidak ada akun eliminasi yang terisi. Biaya SDM, penyusutan, pool, dan energi dicatat penuh di akun sifatnya. Bagian yang dibebankan ke menu dapur ikut lagi di dalam beban pokok menu di HPP, tetapi dikeluarkan lewat kredit di akun BIAYA_DISERAP, jadi tidak terhitung dua kali. Upah, energi, dan overhead gudang dan ruang makan hanya ada di akun sifatnya, tanpa akun lawan.

**Hubungan kontrol TB**, tiap akhir bulan: (1) jumlah semua akun neraca = 0; (2) jumlah semua akun laba rugi = − laba bersih kumulatif sejak Januari (K-100) + saldo akun IDLE. IDLE satu-satunya akun reklasifikasi tanpa lawan di paket ini: isinya overhead tetap yang sudah tercatat di akun SDM, penyusutan, dan pool. Tanpa akun IDLE, jumlah akun laba rugi tepat sama dengan − laba bersih kumulatif.

| Akun | Engine | Isi (arus bulanan yang dijumlah) |
|---|---|---|
| PENJ_DAGANG | gudang | pendapatan internal gudang (K-10a), sebelum eliminasi; kredit |
| PENJUALAN | dapur + ruang makan | pendapatan **kotor** menu semua saluran (K-111) + biaya layanan (K-211); kredit |
| POTONGAN, RETUR | dapur | diskon dan promo (K-112); void (K-113); debit |
| HPP | gudang + dapur + ruang makan | beban pokok bahan terkirim (K-28) + beban pokok ketiga menu (K-135) + pemakaian perlengkapan meja kedua zona dalam Rp (K-226), sebelum eliminasi; debit. **Tanpa** biaya layan gudang, beban menganggur, dan upah, energi, serta overhead ruang makan |
| BIAYA_DISERAP | dapur | pengurang beban, **kredit (ditulis negatif)**: − jumlah ketiga menu dari upah langsung dapur (K-133) + energi proses dapur (K-128) + overhead per menu (K-132), yaitu biaya konversi K-134. **Tanpa** biaya bahan, beban kapasitas menganggur (K-131), komisi platform, dan biaya gudang atau ruang makan. Nilainya menurut produksi bulan itu; karena menu tidak bersaldo akhir, sama dengan bagian konversi di beban pokok menu |
| SUSUT_SELISIH, AFKIR | gudang | beban waste; beban bahan dibuang (K-28) |
| IDLE | gudang + dapur + ruang makan | jumlah K-31, K-131, K-231; debit; reklasifikasi tanpa akun lawan |
| ENERGI | dapur + ruang makan | energi proses (K-128) + energi langsung (K-228) |
| GDG_LISTRIK, GDG_AIR, GDG_PEML_ALAT, GDG_PEML_BANG, GDG_KEAMANAN, GDG_MUTU, GDG_ASURANSI | gudang | pool 4 sampai 10 (K-29), penuh sebelum faktor serap |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN, OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | dapur | pool 4 sampai 10 (K-129), penuh |
| K5_OPS_LISTRIK, K5_OPS_AIR, K5_OPS_PEML_ALAT, K5_OPS_PEML_BANG, K5_OPS_KEBERSIHAN, K5_OPS_MUTU, K5_OPS_ASURANSI | ruang makan | pool 4 sampai 10 (K-229), penuh |
| JUAL_KHUSUS | dapur | komisi platform (K-118) |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | umum | kelima kelompok, sebelum dibagi ke engine (K-51 sampai K-55); beban akrual, bukan pembayarannya |
| IMBALAN | umum | K-57 |
| PROMOSI, LISTING, CKPN_BEBAN | umum | K-42, K-43, beban kerugian piutang K-90 |
| GA_SEWA_KANTOR, GA_UTIL_KANTOR, GA_KOMUNIKASI, GA_ATK, GA_PROFESIONAL, GA_TI, GA_BANK | umum | tujuh beban umum tunai yang diisi (K-45); tujuh akun GA lain nol |
| AMORT_PREPAID | umum | K-65 |
| PENY, PENY_ROU | umum | penyusutan register dan aset hak guna, semua tujuan, sebelum dibagi ke engine (K-62, K-64) |
| BUNGA_BANK, BUNGA_SEWA, PDPT_BUNGA | umum | K-70; nol sampai Maret; pendapatan bunga (kredit) |
| LAIN_LAIN, LABA_JUAL_ASET | umum | input lain-lain (kredit, Februari); rugi pelepasan (debit, Maret) |
| PAJAK_KINI, PAJAK_TANGGUHAN | umum | K-83, K-85 |
| PPN_MASUK, PPH25 | umum | akun aset tanpa saldo sendiri: jumlah PPN masukan (K-81) dan jumlah PPh 25 dibayar sejak Januari; debit |
| UTANG_PPN | umum | − (saldo PPN bertanda K-82 + saldo akun PPN_MASUK) |
| UTANG_PPH | umum | − (utang PPh bertanda K-84 + saldo akun PPH25) |
| PERS_DAGANG | gudang | saldo bahan gudang (K-28) |
| PERS_BAHAN | dapur + ruang makan | saldo bahan dapur (K-127) + perlengkapan meja (K-226) |
| akun neraca lain yang berisi | umum | saldo pos itu: KAS, PIUTANG (bruto), CKPN (kredit), PREPAID, ASET_TETAP, AKUM (kredit), ROU, ASET_PAJAK_TANGGUHAN, UTANG_USAHA, UTANG_LAIN, AKRUAL, UTANG_GAJI, UTANG_BPJS, UTANG_THR, UTANG_BONUS, LIAB_IMBALAN, UTANG_BANK, LIAB_SEWA, MODAL, SALDO_LABA (sudah memuat laba berjalan dan dividen) |
| semua akun lain | semua | nol di ketiga bulan, termasuk UPAH_HARIAN, KIRIM, KOMISI, KLAIM, PERS_WIP, PERS_JADI, ADP, KAPITALISASI_BIAYA (kapitalisasi pengembangan, K-117), KAPITALISASI_BUNGA (bunga konsesi, K-217), dan akun blok yang tidak dipakai (K-17, K-117, K-217) |

Upah langsung per bahan, per menu, dan per zona, serta biaya layan gudang tidak punya akun laba rugi sendiri; untuk menu, jumlahnya ikut di BIAYA_DISERAP. Klaim bahan ditolak (K-27) mengurangi akun PERS_DAGANG.

### O.3 Pos memo yang tidak memengaruhi laporan

Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo engine:** kapasitas dan cek kapasitas ketiga engine; kebutuhan operator; titik pesan ulang; hari stok; harga neto, margin, dan kontribusi per unit; bagian variabel beban pokok; okupansi per zona; pendapatan dan biaya per kursi-putaran; cek alokasi, cek mutasi, dan cek upah.

**Memo lapis khusus** (per bulan):
- Yield persiapan = 1 − susut persiapan. Biaya per kg hasil persiapan = biaya produksi menu ÷ porsi keluar persiapan (dalam porsi, bukan kg).
- Pendapatan usaha semua saluran = pendapatan bersih K-100. Transaksi total = transaksi dine-in kedua zona + take-away + delivery. Rata-rata nilai transaksi = keduanya dibagi.
- Biaya resep per porsi = jumlah atas kelima bahan dari resep × harga bahan bulan itu (K-126), tanpa porsi berlebih dan susut. Food cost teoretis = volume jual × biaya resep per porsi.
- Food cost aktual = beban pokok bahan terkirim + waste + bahan dibuang di **gudang** (K-28). Angka ini mengikuti kiriman, bukan pemakaian dapur, dan **tidak** memuat susu dan minuman dasar dan kemasan; jangan memakainya sebagai beban pokok laporan.
- Prime cost = (food cost aktual + biaya SDM LANGSUNG) ÷ pendapatan usaha. Beban sewa outlet = penyusutan bertujuan JUAL saja, jadi tidak memuat sewa ruko outlet kedua. Kontribusi outlet = pendapatan − bagian variabel − beban sewa itu.
- Pendapatan per kursi tersedia = (pendapatan neto menu dine-in + biaya layanan) ÷ kapasitas cover kedua zona. Perputaran kursi per zona = cover ÷ kursi tersedia. Tamu pergi = nol.
- Cek nilai transfer dan cek kg keluar masuk = nol.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai (nilainya tidak nol; abaikan): stok fisik, cover menurut POS, pemakaian menurut opname, tutup harian POS, hasil persiapan diterima outlet, pemakaian dan pendapatan menurut buku besar.
Input (kosong pada bulan BP): L3.OPS33.STOK_FISIK, L3.OPS33.COVER_POS, L3.OPS33.PAKAI_OPNAME_RP, L3.OPS33.TUTUP_HARIAN_POS, L3.OPS33.KG_TERIMA_OUTLET, L2.E1.STOK_AKTUAL_GL, L2.E2.PAKAI_GL, L2.E2.GARANSI_PAKAI_GL, L2.E5.PAKAI_GL, L2.E5.PDPT_GL.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota dan menggantikan daftar di catatan baris DIMENSI lapis khusus).

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kanal `c` | L1 | `dine-in`, `take-away`, `delivery online`, `dapur outlet` | K-240 |
| bahan gudang `p` | E1 | `daging dan ayam beku`, `sayur dan buah segar`, `bahan kering dan bumbu` | kg, K-10 |
| kanal `c` | E1 | `dapur outlet` | seluruhnya internal, K-243 |
| pemasok `r` | E1 | `pemasok bahan segar`, `pemasok bahan kering` | hanya memo, K-27 |
| aktivitas `s` | E1 | `terima dan periksa`, `simpan dan opname`, `keluarkan ke dapur`; atribut `L2.E1.BASIS_UPAH=BULANAN` | K-20 sampai K-22 |
| pool `g` | E1 | `SDM tidak langsung`, `staf gudang`, `penyusutan gudang`, `listrik`, `air dan utilitas`, `pemeliharaan alat`, `pemeliharaan bangunan`, `keamanan dan kebersihan`, `mutu dan opname`, `asuransi persediaan` | **sepuluh, berurutan** seperti tabel K-29 |
| menu `p` | E2 | `menu makanan utama`, `menu minuman`, `camilan dan dessert` | porsi, K-110 |
| saluran `c` | E2 | `dine-in`, `take-away`, `delivery online` | K-110 |
| stasiun `s` | E2 | `persiapan dapur sentral`, `masak dapur outlet`, `rakit dan kemas` (**berurutan** hulu ke hilir); atribut `L2.E2.BASIS_UPAH=BULANAN` | K-120 sampai K-122 |
| bahan dapur `m` | E2 | `protein`, `sayur dan buah`, `bahan kering dan bumbu` (`L3.OPS33.ASAL_BAHAN=INTERNAL`), `susu dan minuman dasar`, `kemasan` (`L3.OPS33.ASAL_BAHAN=BELI`) | K-124 sampai K-127, K-241 |
| energi `j` | E2 | `gas dapur`, `listrik dapur` | K-128 |
| pool `g` | E2 | `SDM tidak langsung`, `staf dapur`, `penyusutan dapur`, `listrik dapur`, `air dan utilitas`, `pemeliharaan alat dapur`, `pemeliharaan bangunan`, `rumah tangga dapur`, `mutu dan higiene`, `asuransi dapur` | **sepuluh, berurutan** seperti tabel K-129 |
| zona `t` | E5 | `area duduk utama`, `teras dan area luar`; atribut `L2.E5.BASIS_UPAH=BULANAN` | K-210, K-220 |
| kanal `c` | E5 | `dine-in` | K-210 |
| bahan `m` | E5 | `perlengkapan meja dan kebersihan` | K-224, K-226 |
| energi `j` | E5 | `listrik ruang makan` | K-228 |
| pool `g` | E5 | `SDM tidak langsung`, `staf ruang makan`, `penyusutan ruang makan`, `listrik ruang makan`, `air dan utilitas`, `pemeliharaan peralatan`, `pemeliharaan bangunan`, `kebersihan dan keamanan`, `keselamatan dan mutu`, `asuransi ruang makan` | **sepuluh, berurutan** seperti tabel K-229 |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | nama wajib persis; PABRIK berarti operasi ketiga engine |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | `peralatan dapur sentral`, `renovasi dan interior outlet`, `ruang dingin dan rak gudang`, `oven kombinasi baru` (`PABRIK`); `kendaraan belanja dan antar` (`JUAL`); `peralatan kantor dan kasir` (`UMUM`); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `sewa ruko outlet kedua` (`L1.12.TUJUAN_SEWA=PABRIK`) | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Tanpa anggota: lini jasa gudang, layanan tambahan ruang makan, perjanjian konsesi, dan judul konten.

Input (daftar anggota engine, bukan angka): L2.E1.PRODUK, L2.E1.KANAL, L2.E1.PRINSIPAL, L2.E1.AKTIVITAS, L2.E1.LAYANAN, L2.E1.POOL, L2.E2.PRODUK, L2.E2.KANAL, L2.E2.STASIUN, L2.E2.BAHAN, L2.E2.JENIS_ENERGI, L2.E2.POOL, L2.E5.UNIT_TIPE, L2.E5.KANAL, L2.E5.LAYANAN, L2.E5.BAHAN, L2.E5.JENIS_ENERGI, L2.E5.POOL, L2.E5.KONSESI, L2.E5.JUDUL.
Input (daftar anggota lapis khusus): L3.OPS33.PRODUK, L3.OPS33.KANAL, L3.OPS33.STASIUN, L3.OPS33.BAHAN, L3.OPS33.ENERGI, L3.OPS33.UNIT_TIPE, L3.OPS33.KANAL_E5, L3.OPS33.BAHAN_E5, L3.OPS33.ENERGI_E5, L3.OPS33.PRODUK_E1, L3.OPS33.KANAL_E1, L3.OPS33.PRINSIPAL_E1, L3.OPS33.AKTIVITAS_E1.
Input (daftar anggota lapis umum): L1.9.KELOMPOK, L1.10.TUJUAN, L1.10.DEPT, L1.11.ASET, L1.12.SEWA, L1.12.FASILITAS. L1.16.MAP_GL dan L1.18.ENTITAS tidak punya anggota.

Nama yang dirujuk langsung oleh lapis khusus dan wajib persis: kanal `dapur outlet`, `dine-in`, `take-away`, `delivery online`; stasiun `persiapan dapur sentral`; `perlengkapan meja dan kebersihan`; nilai `INTERNAL` dan `BELI`; dan nama bahan gudang di peta K-241. Isian teks lain: status `BP`; tanggal perolehan, bulan siap, bulan lepas, dan mulai sewa (`YYYY-MM`).

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol); semuanya tidak nol di masukan ini: jam duduk per cover (K-220); permintaan cover zona (K-221) dan kapasitas (okupansi); (1 + skenario) di K-10, K-10a, K-110, K-242; jam tersedia tiap stasiun dapur (K-122; jam alat stasiun `rakit dan kemas` nol, tetapi itu pembilang); jam tersedia, kapasitas, dan jam orang tersedia tiap aktivitas gudang, kapasitas ruang (K-22, K-23); stok awal + pembelian tiap bahan (K-28, K-127, K-226); stok awal + produksi tiap menu (K-135); jumlah basis tiap pool ketiga engine (K-32, K-132, K-232).

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan); semuanya tidak nol di masukan ini: 1 − persen ditolak saat terima (K-25); 1 − susut persiapan (K-121); utilisasi normal gudang dan dapur, okupansi normal (K-31, K-131, K-231); jumlah jam orang gudang, dapur, dan ruang makan (K-33, K-133, K-233); jumlah biaya produksi dapur (pembagi varians, K-136); volume produksi tiap menu (memo bagian variabel); hari kalender; umur aset dan masa sewa (K-62, K-64).
