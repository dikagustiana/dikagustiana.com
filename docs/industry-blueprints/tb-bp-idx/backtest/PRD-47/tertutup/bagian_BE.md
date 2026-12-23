## B. Kanal, volume, dan pendapatan

Paket ini memakai dua engine dalam satu entitas: plant beton siap pakai dan precast yang juga memasang precast lewat kontraknya sendiri.
- **Engine plant (E2)**, produksi berbasis resep (mix design) dan stasiun: `beton siap pakai mutu rendah` dan `beton siap pakai mutu tinggi` (satuan m3), `precast struktur` dan `precast pelat dan dinding` (satuan unit elemen). Nomor kebijakannya K-10 sampai K-38.
- **Engine kontrak pasang (E7)**, proyek dan kontrak menurut persentase penyelesaian: `kontrak precast gedung` dan `kontrak precast infrastruktur`, dengan item `ereksi struktur`, `ereksi pelat dan dinding`, `sambungan dan grouting`. Nomor kebijakannya K-110 sampai K-137.

Plant menjual lewat tiga kanal: `penjualan ready mix`, `penjualan precast putus`, dan `pasokan ke kontrak precast`. Kontrak pasang menagih dua kelas pemilik: `pemilik swasta` dan `pemilik pemerintah`. Lapis umum memakai kelima nama itu sebagai kanal (K-140). Seluruh elemen precast yang dipasang kontrak dipasok plant dengan harga sebesar biaya per unitnya; pasokan itu adalah penjualan internal yang dieliminasi (K-141, K-142). Biaya SDM pabrik dan penyusutan bertujuan PABRIK lapis umum dibagi 70% ke plant dan 30% ke kontrak (K-143). Aliran antar-engine dan urutan hitung ada di E.3 (K-140 sampai K-145).

Dalam bagian engine, "per kanal" berarti per kanal **milik engine itu**. Angka engine untuk pasangan yang isiannya kosong bernilai nol. "Bulan berikut" mengikuti K-03: di Maret dipakai angka Maret sendiri. "Biaya per unit plant" berarti biaya rata-rata per unit barang jadi bulan itu (K-35).

### B.1 Engine plant (E2)

**K-10 Volume jual per produk dan kanal.** Pendapatan diakui pada bulan barang diserahkan. Tidak ada pendapatan diterima di muka atau konsinyasi di plant. Volume dasar per kanal:
- `penjualan ready mix` (hanya dua produk beton siap pakai): m3 diminta × (1 − porsi permintaan tertolak). Di masukan ini m3 diminta mutu rendah 3.200 / 2.750 / 3.450 dan mutu tinggi 2.400 / 2.050 / 2.650; porsi tertolak 1% dan 1,5%. Permintaan tertolak adalah penjualan yang hilang: tidak diproduksi dan tidak ditunda.
- `penjualan precast putus` (hanya dua produk precast): unit dijual putus yang diisi per bulan (struktur 140 / 120 / 175, pelat dan dinding 320 / 280 / 410).
- `pasokan ke kontrak precast`: unit elemen yang dipakai kontrak pasang bulan itu (K-141): `precast struktur` = pemakaian `elemen struktur` di kontrak, `precast pelat dan dinding` = pemakaian `elemen pelat dan dinding`. Di masukan ini 96 / 141 / 180 dan 240 / 328 / 336 unit.

Volume jual = volume dasar × (1 + skenario volume). Untuk kanal pasokan, pemakaian elemen kontrak sudah memuat skenario volume (K-113), jadi pemakaian itu lebih dulu dibagi (1 + skenario volume) lalu dikalikan lagi; hasilnya sama dengan pemakaian elemen kontrak. Pasangan produk dan kanal lain bervolume nol. Volume jual inilah yang dipakai pendapatan, target stok (K-23), dan pengiriman (K-18).
Input: L3.PRD47.M3_DIMINTA, L3.PRD47.TOLAK_PCT, L3.PRD47.UNIT_PUTUS (ketiganya mengisi L2.E2.VOL_JUAL; jangan mengisi L2.E2.VOL_JUAL).

**K-10a Harga jual.** Harga per m3 atau per unit, tanpa PPN, tidak diindeks:
- kanal `penjualan ready mix` dan `penjualan precast putus`: harga isian per produk dan kanal (mutu rendah 1.150.000, mutu tinggi 1.450.000, precast struktur 6.800.000, pelat dan dinding 2.950.000);
- kanal `pasokan ke kontrak precast`: **harga transfer** = biaya per unit plant produk itu bulan yang **sama** (K-35), tanpa laba antar-engine. Harga ini baru diketahui sesudah biaya produksi plant bulan itu selesai dihitung (K-145).

Harga setelah skenario = harga × (1 + skenario harga), untuk ketiga kanal. Pendapatan kotor = volume jual × harga setelah skenario.
Input: L3.PRD47.HARGA_MUTU (mengisi L2.E2.HARGA untuk dua kanal pertama; jangan mengisi L2.E2.HARGA).

**K-11 Potongan dagang.** Potongan = pendapatan kotor × persen potongan per produk dan kanal. Di masukan ini: mutu rendah di ready mix 3%, mutu tinggi di ready mix 2%, pelat dan dinding di precast putus 2%; selain itu nol. Potongan mengurangi pendapatan, dasar piutang, dan dasar PPN.
Input: L3.PRD47.DISKON_MUTU (mengisi L2.E2.DISKON_PCT; jangan mengisi L2.E2.DISKON_PCT).

**K-12 Klaim mutu pelanggan.** Klaim = pendapatan kotor (bukan setelah potongan) × persen klaim per produk dan kanal. Di masukan ini: mutu tinggi di ready mix 0,5% dan precast struktur di precast putus 0,4%. Klaim mengurangi pendapatan pada bulan penjualan.
Input: L3.PRD47.KLAIM_MUTU (mengisi L2.E2.KLAIM_PCT; jangan mengisi L2.E2.KLAIM_PCT).

**K-13 Retur.** Rumusnya: retur = (pendapatan kotor − potongan) × persen retur. Persen retur kosong di semua pasangan, jadi retur nol. Beton yang kembali atau ditolak di lokasi **bukan** retur: ia diperlakukan sebagai reject stasiun batching (K-21a).
Input: L2.E2.RETUR_PCT (kosong).

**K-14 Pendapatan neto.** Per produk dan kanal = kotor − potongan − klaim − retur. Pendapatan neto per kanal = jumlah atas keempat produk. Angka ini **sebelum** eliminasi: kanal pasokan ikut dengan nilai penuh. Dasar piutang dan dasar PPN keluaran per kanal = pendapatan neto kanal × (1 − porsi penjualan internal kanal itu); porsi kanal pasokan 1, dua kanal lain kosong, jadi dasar kanal pasokan nol (K-142).

**K-15 Produk KW (tidak hidup).** Rumus blok ini: penjualan produk KW = (input produksi − volume produksi) × porsi reject terjual × harga bersih KW. Porsi dan harga kosong, jadi nol. Reject tidak dijual dan tidak dipisah biayanya: seluruh biaya produksi dibebankan ke unit bagus (K-35).
Input: L2.E2.GRADE2_PCT, L2.E2.NRV_GRADE2 (kosong).

**K-16 Pendapatan plant yang dikirim ke lapis umum.** Plant mengirim pendapatan neto per kanal (K-14), dasar piutang dan dasar PPN per kanal, volume jual per kanal, dan penjualan internal = jumlah atas kanal dari (pendapatan neto kanal × porsi penjualan internal kanal itu) = pendapatan neto kanal pasokan. Eliminasi terjadi sekali di lapis umum (K-142).
Input: L3.PRD47.PORSI_INTERNAL_PASOK (mengisi L2.E2.PORSI_INTERNAL kanal pasokan; jangan mengisi L2.E2.PORSI_INTERNAL).

**K-17 Blok plant yang tidak hidup.** Semua input blok berikut kosong, sehingga blok netral:
- liabilitas rabat dan retur terutang dengan tagihan brutonya, serta aset hak pengembalian barang;
- garansi produk dan provisinya; royalti dan utangnya; PPnBM dengan utang dan piutangnya;
- cukai, pita, pajak rokok, penundaan dan jaminannya; PPN atas harga jual eceran;
- cadangan penurunan nilai barang jadi dan cadangan usang bahan dan barang jadi;
- kapitalisasi biaya pengembangan dari pool SDM pabrik (pool 1 dan 2 plant seluruhnya tetap di overhead, K-29; akun pengurang beban KAPITALISASI_BIAYA dari plant nol);
- basis pakai bahan dan stasiun titik pakai (K-25: kosong berarti semua bahan mengikuti input produksi), porsi proses ulang (rework), tarif borongan per produk, harga bahan dalam USD.

Penghapusan barang jadi di yard **dipakai** (K-23, K-35), bukan blok netral.
Input: L2.E2.HARI_LIAB_DISKON, L2.E2.HARI_LIAB_RETUR, L2.E2.HAK_KEMBALI_PCT, L2.E2.GARANSI_PCT, L2.E2.GARANSI_UNIT, L2.E2.GARANSI_PAKAI_PCT, L2.E2.ROYALTI_PCT, L2.E2.ROYALTI_MIN, L2.E2.HARI_BAYAR_ROYALTI, L2.E2.PPNBM_TARIF, L2.E2.HARI_SETOR_PPNBM, L2.E2.PUNGUT_TARIF, L2.E2.PUNGUT_PAJAK_PCT, L2.E2.PUNGUT_PORSI_KELUAR, L2.E2.PUNGUT_RUSAK_PCT, L2.E2.PUNGUT_DIO_PITA, L2.E2.PUNGUT_TUNDA_PCT, L2.E2.PUNGUT_HARI_TUNDA, L2.E2.PUNGUT_JAMINAN_PCT, L2.E2.PUNGUT_REFUND_PCT, L2.E2.PPN_HT_HJE, L2.E2.PPN_HT_TARIF, L2.E2.CAD_NRV_UNIT, L2.E2.USANG_BAHAN_PCT, L2.E2.USANG_JADI_PCT, L2.E2.PORSI_KAPITAL, L2.E2.MASA_AMORT_PENGEMBANGAN, L2.E2.SISA_MASA_PENGEMBANGAN_AWAL, L2.E2.BASIS_PAKAI, L2.E2.STASIUN_PROSES, L2.E2.REWORK_PCT, L2.E2.TARIF_BORONG_PRODUK, L2.E2.HARGA_USD (semuanya kosong).

**K-18 Biaya kirim plant (beban penjualan engine).** Biaya kirim per kanal = volume jual kanal itu (semua produk, K-10; sudah sesudah porsi permintaan tertolak dan sesudah skenario volume) × biaya kirim per unit kanal itu (BBM, sopir, perawatan, pompa). Di masukan ini 95.000 per m3 untuk ready mix dan 180.000 per unit untuk precast putus; kanal pasokan kosong (angkut ke lokasi kontrak dipikul kontrak lewat biayanya sendiri), jadi nol. Tidak diindeks.
- Biaya kirim plant disajikan di beban penjualan sebagai beban penjualan engine (K-44), kena PPN masukan (K-81), dan masuk utang lain-lain (K-92), tetapi **tidak** masuk akrual (K-66).
- Ongkos kirim per unit lapis umum (K-40) kosong, sehingga biaya kirim tidak terhitung dua kali.

Hasil per kanal adalah pos rinci L3.PRD47.KIRIM_TOTAL.
Input: L3.PRD47.KIRIM_PER_M3 (hasilnya mengisi L2.E2.BEBAN_JUAL_LAIN; jangan mengisi L2.E2.BEBAN_JUAL_LAIN).

### B.2 Engine kontrak pasang (E7)

Semua hitungan di bagian ini dilakukan per kontrak (`r`) dan, bila disebut, per item (`i`), per material (`m`), per sumber daya (`s`), atau per kelas pemilik (`c`). **Setiap input dibaca pada bulan yang sedang dihitung**, dengan satu pengecualian: nilai kontrak awal yang berasal dari anggaran **terkunci** sejak kontrak berlaku (K-111). Anggaran, bobot harga kontrak per item, dan progres dihitung ulang tiap bulan dari isian bulan itu **dan** dari biaya per unit plant bulan itu (K-110). Karena biaya per unit plant berubah tiap bulan, anggaran kedua kontrak ikut berubah tiap bulan, tetapi nilai kontrak infrastruktur (yang memakai RAB) hanya berubah sampai bulan tanda tangan.

**K-110 Anggaran biaya kontrak (RAP).**
- Harga bahan acuan per material: `elemen struktur` = biaya per unit plant `precast struktur` bulan itu (K-35); `elemen pelat dan dinding` = biaya per unit plant `precast pelat dan dinding` bulan itu; `grout dan bahan sambung` = harga rencana grout (7.500 per satuan).
- Biaya bahan anggaran per satuan item (sama untuk kedua kontrak) = jumlah atas material dari (koefisien material per satuan item × harga bahan acuan). Koefisien di masukan ini: ereksi struktur 1 elemen struktur per unit, ereksi pelat dan dinding 1 elemen pelat dan dinding per unit, sambungan dan grouting 35 satuan grout per satuan item.
- Biaya langsung anggaran per satuan item, per kontrak × item = biaya bahan anggaran per satuan item + biaya upah pasang rencana per satuan item + biaya crane dan trailer rencana per satuan item.
- Anggaran biaya langsung per kontrak × item = volume pekerjaan pasang menurut rencana × biaya langsung anggaran per satuan item.
- RAP per kontrak = jumlah anggaran biaya langsung ketiga item + anggaran overhead lapangan (gedung 1,4 M, infrastruktur 1,3 M).

Harga bahan acuan, upah rencana, dan alat rencana **hanya** membentuk anggaran, bobot harga kontrak (K-112), dan ukuran progres (K-113, K-114). Biaya sesungguhnya dihitung di bagian C sampai E. Koefisien dipakai dua kali: di anggaran ini dan di pemakaian material (K-120).
Input: L3.PRD47.VOL_PASANG (mengisi L2.E7.VOL_RAP), L3.PRD47.KOEF_ELEMEN (mengisi L2.E7.KOEF), L3.PRD47.HARGA_GROUT (mengisi L2.E7.HARGA_RAP_BAHAN grout), L3.PRD47.RAP_PASANG (mengisi L2.E7.RAP_UPAH_UNIT), L3.PRD47.RAP_ALAT_PASANG (mengisi L2.E7.RAP_ALAT_UNIT), L3.PRD47.RAP_OVH_PASANG (mengisi L2.E7.RAP_OVH). Jangan mengisi L2.E7.VOL_RAP, L2.E7.KOEF, L2.E7.HARGA_RAP_BAHAN, L2.E7.RAP_UPAH_UNIT, L2.E7.RAP_ALAT_UNIT, dan L2.E7.RAP_OVH. Harga acuan kedua elemen berasal dari plant (K-141), bukan isian.

**K-111 Nilai RAB dan nilai kontrak awal.** Per kontrak:
- Nilai RAB = RAP (K-110) ÷ (1 − markup penawaran) × (1 + skenario harga). Markup adalah margin atas RAB (gedung 12%, infrastruktur 14%).
- Nilai kontrak awal: bila nilai kontrak langsung **kosong**, nilai kontrak awal berasal dari anggaran menurut aturan kunci di bawah. Bila **diisi**, nilai kontrak awal = nilai kontrak langsung bulan itu; RAB, markup, potongan, dan kunci tidak dipakai. Nilai kontrak langsung tetap mengikuti isian tiap bulan, juga sesudah kontrak berlaku. Nilai langsung nol dianggap terisi.
- Nilai kontrak dari anggaran, selama kontrak belum berlaku sampai akhir bulan lalu = nilai RAB bulan itu × (1 − potongan negosiasi bulan itu). Jadi bulan mulai berlaku sendiri masih dihitung dari RAB bulan itu.
- Nilai kontrak dari anggaran, bila kontrak sudah berlaku pada akhir bulan lalu = nilai kontrak awal bulan lalu, **tidak dihitung ulang**. Perubahan RAP, markup, potongan negosiasi, atau skenario harga sesudah itu tidak mengubah nilai kontrak.

Kapan kontrak mulai berlaku:
- pada bulan tanda tangan (K-119), bila bulan itu ada di dalam horizon. Nilai kontraknya **terkunci pada nilai bulan kontrak berlaku**, dan nilai terkunci itu dipakai mulai bulan berikutnya;
- pada bulan pertama horizon, bila saldo pembuka buku pesanan kontrak itu tidak nol (kontrak bersaldo pembuka). Nilai kontraknya **terkunci pada nilai bulan pertama horizon** (dihitung dari RAB bulan itu), dan nilai terkunci itu dipakai mulai bulan kedua.

Sekali berlaku, kontrak tetap berlaku sampai akhir horizon. Kontrak yang ditandatangani sebelum horizon tetapi tanpa saldo pembuka buku pesanan tidak pernah dianggap berlaku, jadi nilainya dihitung ulang tiap bulan (tidak ada di masukan ini).

Di masukan ini kontrak gedung bernilai langsung 19.500.000.000 (saldo pembuka buku pesanan 5,11 M, jadi berlaku sejak Januari, tetapi kunci tidak dipakai karena nilainya langsung). Kontrak infrastruktur memakai RAB dengan potongan negosiasi 2% dan saldo pembuka buku pesanan nol: nilai Januari (sebelum ditandatangani) dihitung dari RAP Januari, nilai Februari (bulan tanda tangan) dari RAP Februari, dan nilai Maret **sama dengan nilai Februari** walaupun RAP Maret berbeda.
Input: L3.PRD47.MARKUP_KONTRAK (mengisi L2.E7.MARKUP; jangan mengisi L2.E7.MARKUP), L2.E7.DISKON_NEGO, L2.E7.NILAI_KONTRAK_LANGSUNG, L3.PRD47.BULAN_TTD (bulan kontrak berlaku).
Saldo awal: L2.E7.BUKU_PESANAN (gedung 5,11 M; infrastruktur nol), hanya untuk menentukan apakah kontrak sudah berlaku di awal horizon. L2.E7.KONTRAK_BERLAKU dan L2.E7.NILAI_KONTRAK_AWAL tidak bersaldo pembuka di masukan ini, jadi Januari tidak pernah memakai nilai terkunci.

**K-111a Shift tambahan.** Engine kontrak **tidak punya** blok shift tambahan: tidak ada shift cadangan, biaya per shift, atau pembulatan. Jam di atas kapasitas tidak dibatasi dan tidak menimbulkan biaya; ia hanya memunculkan cek kapasitas (memo) dan menaikkan utilisasi (K-125).

**K-112 Harga kontrak per satuan item dan pekerjaan tambah kurang (VO).** Per kontrak:
- Harga kontrak per satuan item = nilai kontrak awal (K-111) × biaya langsung anggaran per satuan item (K-110) ÷ jumlah anggaran biaya langsung ketiga item kontrak itu (**tanpa** overhead lapangan). Nilai kontrak awalnya dapat sudah terkunci (K-111), tetapi pembaginya dan biaya langsung per satuan item selalu memakai anggaran bulan itu; jadi yang terkunci adalah jumlah nilai kontrak, bukan harga per satuan item.
- Harga VO yang dipakai per item: bila harga satuan VO kosong, pakai harga kontrak per satuan item bulan itu; bila diisi, pakai harga VO itu.
- Nilai VO bulan itu = jumlah atas item dari (volume VO bulan itu × harga VO yang dipakai). Nilai VO sah = nilai VO × porsi VO sah tertulis.
- Nilai VO sah kumulatif = kumulatif bulan lalu + nilai VO sah bulan itu. Nilai kontrak efektif = nilai kontrak awal (K-111, terkunci bila berasal dari anggaran dan kontrak sudah berlaku) + nilai VO sah kumulatif (termasuk bulan itu). Nilai VO sah tidak ikut terkunci; ia terus bertambah menurut VO bulan itu.

Di masukan ini satu-satunya VO adalah 40 unit ereksi pelat dan dinding di kontrak gedung pada Februari, tanpa harga VO (memakai harga kontrak Februari), dengan porsi sah 80%. VO yang tidak sah tetap menambah volume, biaya, dan anggaran (K-113), tetapi tidak menambah nilai kontrak.
Input: L2.E7.VOL_VO, L2.E7.HARGA_VO (kosong), L2.E7.VO_SAH_PCT.
Saldo awal: L2.E7.VO_SAH_KUM dan L2.E7.VOL_VO_KUM (nol).

**K-113 Volume terpasang dan progres fisik.**
- Volume terpasang bulan itu, per kontrak × item = volume pasang rencana × porsi volume pasang bulan itu × (1 + skenario volume) + volume VO bulan itu.
- Volume VO kumulatif = kumulatif bulan lalu + volume VO bulan itu.
- Nilai terpasang bulan itu menurut anggaran, per kontrak = jumlah atas item dari (volume terpasang × biaya langsung anggaran per satuan item bulan itu, K-110).
- Nilai terpasang kumulatif = kumulatif bulan lalu + nilai terpasang bulan itu. Kumulatif lalu tidak dinilai ulang walaupun biaya per satuan anggaran berubah.
- Anggaran biaya langsung termasuk VO = jumlah atas item dari ((volume pasang rencana + volume VO kumulatif) × biaya langsung anggaran per satuan item bulan itu).
- Progres fisik kumulatif = nilai terpasang kumulatif ÷ anggaran biaya langsung termasuk VO. Tidak dibatasi 1.

Volume terpasang menggerakkan semua biaya langsung: material (K-120), pasokan elemen plant (K-141), subkon (K-124), jam sumber daya (K-125), dan jam orang (K-127).
Input: L3.PRD47.PORSI_PASANG_BULAN (mengisi L2.E7.KURVA_S_BULAN; jangan mengisi L2.E7.KURVA_S_BULAN).
Saldo awal: L2.E7.EV_KUM (gedung 11,3 M; infrastruktur nol). L2.E7.KURVA_S_KUM hanya cek memo.

**K-114 Estimasi biaya sampai selesai (EAC) dan persentase penyelesaian.** Per kontrak:
- Biaya kontrak kumulatif = kumulatif bulan lalu + biaya kontrak bulan itu (K-134). Biaya dari engine lain yang dibebankan ke proyek kosong (K-117).
- Sisa biaya langsung = (anggaran biaya langsung termasuk VO − nilai terpasang kumulatif) × (1 + persen kenaikan biaya sisa pekerjaan; gedung 2%, infrastruktur kosong).
- Sisa overhead lapangan = anggaran overhead lapangan × (1 − progres fisik kumulatif).
- EAC = biaya kontrak kumulatif + sisa biaya langsung + sisa overhead lapangan.
- Persentase penyelesaian kumulatif: nol bila EAC nol; selain itu yang lebih kecil antara 1 dan (biaya kontrak kumulatif ÷ EAC).

Beban pemeliharaan (K-119b), beban kerugian kontrak (K-119c), beban material usang (K-123), dan beban kapasitas menganggur (K-131) **bukan** biaya kontrak dan tidak masuk EAC.
Input: L2.E7.OVERRUN_SISA.
Saldo awal: L2.E7.BIAYA_KUM (gedung 12,4 M; infrastruktur nol).

**K-115 Pendapatan menurut progres.** Per kontrak: pendapatan kumulatif = nilai kontrak efektif bulan itu (K-112) × persentase penyelesaian kumulatif (K-114); pendapatan bulan itu = pendapatan kumulatif bulan itu − pendapatan kumulatif bulan lalu (Januari: saldo pembuka). Hasilnya boleh negatif. Pendapatan tidak bergantung pada termin dan tidak menunggu bulan tanda tangan. Di masukan ini kontrak infrastruktur belum punya biaya di Januari, jadi pendapatannya nol di Januari.
Saldo awal: L2.E7.PDPT_KUM (gedung 14,39 M).

**K-116 Pendapatan per kelas pemilik dan pendapatan kontrak.** Setiap kontrak dimiliki satu kelas pemilik (gedung: `pemilik swasta`; infrastruktur: `pemilik pemerintah`). Pendapatan neto per kelas pemilik = jumlah pendapatan bulan itu (K-115) kontrak milik kelas itu; inilah dasar komisi lapis umum (K-41). Pendapatan **bukan** dasar piutang dan **bukan** dasar PPN keluaran: keduanya dari termin dan uang muka (K-119). Kontrak tidak punya pendapatan sampingan, volume jual, atau penjualan internal (K-117).
Input: L2.E7.PEMILIK (diisi langsung dengan nama kelas pemilik persis).

**K-117 Blok kontrak yang tidak hidup.** Semuanya netral karena kosong:
- porsi penjualan internal per kelas pemilik;
- harga beli material dalam valuta asing;
- biaya dari engine lain yang dibebankan ke proyek. Pasokan elemen plant **tidak** lewat blok ini, tetapi lewat pembelian material (K-121, K-141);
- kapitalisasi biaya pengembangan dari pool SDM (upah tidak langsung lapangan dan gaji staf proyek) dan amortisasinya (aset tetap engine, pengeluaran aset engine, akun pengurang beban KAPITALISASI_BIAYA, dan amortisasi aset engine nol);
- overhead lapangan tambahan akibat keterlambatan (kosong di kedua kontrak).

Jumlah pekerja harian kontrak (8) dan jam efektif per orang per hari (8) hanya dipakai cek kecukupan tenaga (memo).
Input: L2.E7.PORSI_INTERNAL, L2.E7.HARGA_USD, L2.E7.BIAYA_ENGINE_LAIN, L2.E7.PORSI_KAPITAL, L2.E7.MASA_AMORT_PENGEMBANGAN, L2.E7.OVH_TUNDA (semuanya kosong); memo: L2.E7.HC_HARIAN, L2.E7.JAM_HARI_ORANG.

**K-118 Beban tender dan jaminan (beban penjualan engine kontrak).** Per kelas pemilik per bulan:
- Nilai tender menang = nilai penawaran dikirim × tingkat menang (swasta 25%, pemerintah 30%).
- Beban tender dan jaminan = (nilai penawaran dikirim + nilai tender dilewati) × tarif telaah dokumen + nilai tender menang × tarif jaminan dan mobilisasi awal.

Tidak diindeks. Disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tetapi tidak masuk akrual (K-66). Nilai tender menang tidak harus sama dengan kontrak baru.
Input: L2.E7.NILAI_DITAWAR, L2.E7.NILAI_DILEWATI, L2.E7.WIN_RATE, L2.E7.TARIF_TELAAH, L2.E7.TARIF_AWAL.

**K-119 Termin, uang muka, dan retensi.** Per kontrak:
- Termin bruto = nilai kontrak efektif bulan itu (K-112) × porsi termin bulan itu (gedung 10% / 10% / 8%; infrastruktur hanya Maret 5%).
- Uang muka diterima: **hanya** pada bulan kontrak ditandatangani, sebesar nilai kontrak awal bulan itu × porsi uang muka (gedung 10%, ditandatangani Juni 2026, jadi tidak ada uang muka di horizon; infrastruktur 15%, ditandatangani Februari 2027). Diterima tunai.
- Pelunasan uang muka dari termin = yang lebih kecil antara (saldo uang muka bulan lalu + uang muka diterima bulan itu) dan (termin bruto × porsi uang muka).
- Saldo uang muka kontrak = saldo bulan lalu + diterima − pelunasan.
- Retensi ditahan = termin **bruto** × porsi retensi (5% di kedua kontrak).
- Retensi ditagih: **hanya** pada bulan serah terima akhir (gedung Maret 2027; infrastruktur Desember 2027, di luar horizon), sebesar saldo piutang retensi bulan lalu + retensi ditahan bulan itu.
- Saldo piutang retensi = saldo bulan lalu + ditahan − ditagih. Dicatat tanpa PPN.
- Termin neto = termin bruto − pelunasan uang muka − retensi ditahan.
- Dasar piutang per kontrak = termin neto + retensi ditagih; per kelas pemilik = jumlah kontrak milik kelas itu (K-90).
- Dasar PPN keluaran per kontrak = uang muka diterima + termin bruto − pelunasan uang muka; per kelas pemilik = jumlah kontrak milik kelas itu (K-80). Retensi ditahan tidak mengurangi dasar ini dan retensi ditagih tidak menambahnya.

Input: L3.PRD47.PORSI_TERMIN (mengisi L2.E7.TERMIN_PCT), L3.PRD47.PORSI_RETENSI (mengisi L2.E7.RETENSI_PCT), L3.PRD47.BULAN_TTD (mengisi L2.E7.BULAN_KONTRAK), L3.PRD47.BULAN_SERAH (mengisi L2.E7.BULAN_FHO), L2.E7.UM_PCT. Jangan mengisi L2.E7.TERMIN_PCT, L2.E7.RETENSI_PCT, L2.E7.BULAN_KONTRAK, dan L2.E7.BULAN_FHO.
Saldo awal: L2.E7.UM_SALDO (gedung 624 juta), L2.E7.RETENSI_SALDO (gedung 663 juta). L2.E7.TERMIN_KUM hanya cek memo.

**K-119a Aset kontrak dan liabilitas kontrak.** Per kontrak: posisi neto kontrak = posisi neto bulan lalu + pendapatan bulan itu (K-115) − termin bruto bulan itu (K-119). Bila positif: aset kontrak = posisi neto, liabilitas kontrak nol; bila negatif: liabilitas kontrak = nilai mutlaknya, aset kontrak nol. Pemisahan per kontrak; uang muka dan retensi tidak ikut posisi neto.
Saldo awal: L2.E7.NETO_KONTRAK, L2.E7.ASET_KONTRAK, L2.E7.LIAB_KONTRAK (gedung aset kontrak 1,13 M).

**K-119b Provisi pemeliharaan.** Per kontrak:
- Beban pemeliharaan = pendapatan bulan itu (K-115) × porsi biaya pemeliharaan (1% di kedua kontrak). Ikut negatif bila pendapatan negatif.
- Biaya perbaikan bulan itu (nominal, gedung 20 juta di Maret) **memakai provisi**: mengurangi saldo provisi dan kas, tanpa PPN masukan dan tanpa utang, tidak menjadi beban.
- Saldo provisi = saldo bulan lalu + beban − biaya perbaikan.

Beban pemeliharaan masuk beban pokok (K-137), nonkas, dan bukan biaya kontrak.
Input: L2.E7.GARANSI_PCT, L2.E7.BIAYA_PERBAIKAN.
Saldo awal: L2.E7.PROVISI_PEML (gedung 120 juta).

**K-119c Kerugian kontrak.** Per kontrak: kerugian belum terealisasi = (EAC − nilai kontrak efektif, minimal nol) × (1 − persentase penyelesaian kumulatif); beban kerugian bulan itu = kerugian belum terealisasi bulan itu − saldo provisi kerugian bulan lalu; saldo provisi = kerugian belum terealisasi bulan itu. Masuk beban pokok, nonkas, bukan biaya kontrak. Di masukan ini EAC kedua kontrak di bawah nilai kontrak efektif, jadi nol.
Saldo awal: L2.E7.RUGI_KONTRAK_SALDO (nol).

---

## C. Kapasitas, alur produksi, dan rencana produksi

### C.1 Engine plant (E2): stasiun, rute, reject, shift, dan rencana barang jadi

Tiga stasiun berurutan dari hulu ke hilir: `batching`, `pencetakan precast`, `curing dan finishing`.

**K-20 Jam tersedia (shift dasar).** Jam tersedia per stasiun = hari kerja (K-05) × shift per hari × jam efektif per shift × jumlah lini × (1 − persen henti dan pergantian cetakan). Di masukan ini:
- batching: 1 lini, 2 shift, 8 jam, henti 10%;
- pencetakan precast: 2 lini, 2 shift, 8 jam, henti 12%;
- curing dan finishing: 1 lini, 3 shift, 8 jam, henti 5%.

Kapasitas per jam per lini (60, 1,5, 2,5), operator per lini (3, 6, 3), dan jumlah pekerja harian plant (10) hanya dipakai pembanding kapasitas dan cek jumlah orang (memo).
Input: L3.PRD47.LINI (mengisi L2.E2.LINI), L3.PRD47.SHIFT_HARI (mengisi L2.E2.SHIFT), L3.PRD47.JAM_PER_SHIFT (mengisi L2.E2.JAM_SHIFT), L3.PRD47.HENTI_STASIUN (mengisi L2.E2.HENTI_PCT); jangan mengisi keempat baris engine itu. Memo: L3.PRD47.KAP_PER_JAM (mengisi L2.E2.KAP_JAM), L3.PRD47.ORANG_PER_LINI (mengisi L2.E2.ORANG_PER_LINI), L2.E2.HC_HARIAN.

**K-21 Rute produk.** Satu daftar stasiun berlaku untuk semua produk. Sel produk dan stasiun bertanda `YA` pada penanda "tidak lewat" berarti produk itu tidak melewati stasiun itu. Di masukan ini kedua beton siap pakai hanya melewati **batching** (tidak lewat pencetakan dan curing); kedua precast melewati ketiga stasiun. Produk yang tidak lewat suatu stasiun tidak punya unit masuk, reject, jam, energi, upah borongan, dan kapasitas di sana.
Input: L2.E2.TIDAK_LEWAT.

**K-21a Alur unit antarstasiun dan reject.** Persen reject stasiun adalah persen dari unit yang **masuk** stasiun itu:
- batching: beton kembali dan ditolak di lokasi (mutu rendah 1,2%, mutu tinggi 1,5%, struktur 0,5%, pelat dan dinding 0,5%);
- pencetakan precast: reject saat pencetakan (struktur 2%, pelat dan dinding 2,5%);
- curing dan finishing: reject saat uji mutu (struktur 1%, pelat dan dinding 1,2%).

Untuk produk p:
1. Faktor hilir stasiun s = hasil kali (1 − reject) atas stasiun **yang dilewati** p, dari s sampai stasiun terakhir. Reject stasiun yang tidak dilewati diabaikan.
2. Unit masuk stasiun = volume produksi (K-23) ÷ faktor hilir stasiun itu, bila p melewatinya; nol bila tidak. Unit keluar = unit masuk × (1 − reject).
3. **Input produksi** = volume produksi ÷ faktor hilir stasiun pertama (batching) = unit masuk batching. Untuk beton siap pakai: volume produksi ÷ (1 − reject batching).

Unit boleh pecahan. Reject tidak dijual (K-15).
Input: L3.PRD47.KEMBALI_PCT, L3.PRD47.REJECT_CETAK, L3.PRD47.REJECT_UJI (mengisi L2.E2.REJECT_PCT stasiun masing-masing; jangan mengisi L2.E2.REJECT_PCT).

**K-22 Jam mesin, jam orang, utilisasi.** Jam mesin stasiun = jumlah atas produk dari unit **masuk** stasiun × jam mesin per unit masuk. Jam orang sama, memakai jam orang per unit masuk. Utilisasi stasiun = jam mesin ÷ jam tersedia shift dasar (nol bila jam tersedia nol), boleh di atas 1. Utilisasi penentu = utilisasi tertinggi di antara ketiga stasiun. Jam mesin dan jam orang per produk = jumlah atas stasiun. Di masukan ini stasiun penentu adalah pencetakan precast di ketiga bulan.

Per unit masuk (batching / pencetakan / curing):
- jam mesin: beton siap pakai 0,02 di batching; struktur 0,03 / 0,9 / 0,5; pelat dan dinding 0,016 / 0,45 / 0,3;
- jam orang: beton siap pakai 0,03 di batching; struktur 0,05 / 2,5 / 1; pelat dan dinding 0,03 / 1,2 / 0,5.

Input: L3.PRD47.JAM_MESIN_UNIT (mengisi L2.E2.JAM_MESIN_UNIT), L3.PRD47.JAM_ORANG_UNIT (mengisi L2.E2.JAM_ORANG_UNIT); jangan mengisi kedua baris engine itu. Utilisasi penentu juga muncul sebagai pos memo lapis khusus.

**K-22a Shift tambahan.** Hanya pencetakan precast yang punya shift cadangan (satu), dengan biaya 45 juta per shift per bulan pada tingkat upah Desember 2026.
- Jam mesin satu shift = hari kerja × jam efektif per shift × jumlah lini × (1 − persen henti).
- Kekurangan jam = max(0; jam mesin dibutuhkan − jam tersedia shift dasar).
- Shift dibuka = min(shift cadangan; kekurangan jam ÷ jam mesin satu shift, **dibulatkan ke atas** ke bilangan bulat). Bila shift cadangan kosong atau jam satu shift nol, tidak ada shift dibuka.
- Biaya shift = shift dibuka × biaya per shift × indeks upah × (1 + skenario upah).

Di masukan ini satu shift dibuka di Februari. Biaya shift **tidak** termasuk upah harian dan borongan plant (K-33 butir 1); ia ditambahkan pada angka upah harian yang dikirim plant ke lapis umum (K-38, K-52), masuk dasar utang gaji, tidak menambah dasar BPJS, dan dibebankan ke produk menurut K-33 butir 2. Shift tambahan tidak mengubah utilisasi dan faktor serap; ia hanya menambah kebutuhan operator stasiun itu (operator per lini × lini × shift dibuka, memo) dan jam tersedia untuk cek kapasitas.
Input: L2.E2.SHIFT_CADANGAN, L2.E2.BIAYA_SHIFT_DASAR.

**K-23 Rencana barang jadi dan penghapusan di yard.** Per produk:
- Target stok akhir = volume jual bulan berikut (semua kanal, termasuk pasokan, K-10, K-03) × hari stok di yard ÷ hari kalender **bulan itu** (struktur 20, pelat dan dinding 15; beton siap pakai tanpa hari stok, jadi nol).
- Unit dihapus = stok barang jadi **awal** bulan × persen persediaan yang dihapus (struktur 0,3%, pelat dan dinding 0,4%).
- Volume produksi (unit bagus) = volume jual + target stok akhir + unit dihapus − stok awal, minimal nol.
- Stok akhir = stok awal + produksi − jual − dihapus.

Beton siap pakai tidak punya stok awal dan target, jadi volume produksinya sama dengan volume jualnya.
Input: L3.PRD47.DIO_YARD (mengisi L2.E2.DIO_JADI), L3.PRD47.HAPUS_YARD (mengisi L2.E2.PENGHAPUSAN_PCT); jangan mengisi kedua baris engine itu.
Saldo awal: L2.E2.STOK_JADI_UNIT (struktur 180, pelat dan dinding 300).

### C.2 Engine kontrak pasang (E7): subkon, sumber daya, mobilisasi, dan tenaga lapangan

**K-124 Subkontraktor.** Biaya subkon per kontrak × item = volume terpasang (K-113) × porsi angkut dan pasang oleh subkon × harga subkon per satuan item. Di masukan ini: gedung ereksi pelat dan dinding 30% × 480.000; infrastruktur ereksi struktur 20% × 1.250.000 dan ereksi pelat dan dinding 40% × 520.000. Tidak diindeks. Porsi subkon mengurangi jam orang (K-127) dan volume borongan, tetapi **tidak** mengurangi pemakaian material (K-120) dan jam sumber daya (K-125).
Input: L3.PRD47.PORSI_SUBKON_PASANG (mengisi L2.E7.PORSI_SUBKON), L3.PRD47.HARGA_SUBKON_PASANG (mengisi L2.E7.HARGA_SUBKON). Jangan mengisi L2.E7.PORSI_SUBKON dan L2.E7.HARGA_SUBKON.

**K-125 Sumber daya, utilisasi, dan sewa alat.**
- Jam tersedia per sumber daya = hari kerja × shift per hari × jam per shift × jumlah unit milik sendiri × (1 − porsi henti dan cuaca). Di masukan ini: crane ereksi 2 unit, trailer angkut 3 unit, regu ereksi 3 regu; semua 1 shift × 8 jam; henti 10%, 5%, dan nol.
- Jam dibutuhkan per kontrak × sumber daya = jumlah atas item dari (volume terpasang × jam sumber daya per satuan item). Jam per satuan item: ereksi struktur crane 0,8, trailer 0,6, regu 0,8; ereksi pelat dan dinding 0,35, 0,3, 0,4; sambungan dan grouting hanya regu 0,25.
- **Jam sumber daya kontrak** = jumlah jam dibutuhkan kontrak itu atas semua sumber daya, termasuk jam yang disewa. Inilah basis "jam sumber daya" di E.2.
- Jam milik sendiri = jam dibutuhkan × (1 − porsi jam disewa). Utilisasi = jam milik sendiri ÷ jam tersedia (nol bila jam tersedia nol). Utilisasi penentu = utilisasi terbesar; di masukan ini regu ereksi di ketiga bulan.
- Biaya sewa alat per kontrak × item = jumlah atas sumber daya dari (volume terpasang × jam per satuan item × porsi disewa × tarif sewa per jam). Hanya crane yang disewa: 20% jam, 650.000 per jam. Tidak diindeks.

Nilai material diterima (K-121) + biaya subkon dan sewa alat semua kontrak adalah "pembelian" kontrak untuk lapis umum (K-81, K-91).
Input: L2.E7.UNIT_SD, L2.E7.SHIFT, L2.E7.JAM_SHIFT, L2.E7.HENTI_PCT, L2.E7.JAM_SD_UNIT, L2.E7.PORSI_SEWA, L2.E7.TARIF_SEWA.

**K-126 Mobilisasi dan demobilisasi.** Diisi nominal per kontrak pada bulan diakui (infrastruktur 180 juta di Februari, gedung 60 juta di Maret). Masuk biaya kontrak (K-134) langsung, tidak lewat pool, tidak diindeks, dan dianggap dibayar tunai bulan itu (tanpa PPN masukan, utang, dan akrual). Overhead keterlambatan kosong (K-117).
Input: L2.E7.MOBIL_DEMOB.

**K-127 Jam orang dan volume dikerjakan sendiri.**
- Jam orang per kontrak × item = volume terpasang × jam orang per satuan item × (1 − porsi subkon). Jam orang per satuan item diisi langsung: ereksi struktur 6, ereksi pelat dan dinding 3, sambungan dan grouting 1,5.
- Jam orang per kontrak = jumlah atas item; per item = jumlah atas kontrak; total = jumlah semua.
- Volume dikerjakan sendiri per item = jumlah atas kontrak dari (volume terpasang × (1 − porsi subkon)).

Kebutuhan tenaga lapangan = jam orang total ÷ (hari kerja × jam per orang per hari) hanya memo.
Input: L2.E7.JAM_ORANG_UNIT (diisi langsung).

**K-128 Basis upah per item.** Ereksi struktur `JAM`, ereksi pelat dan dinding `BORONG` (60.000 per unit dikerjakan sendiri), sambungan dan grouting `JAM`. Item JAM dibayar per jam orang dengan tarif jam harian lapis umum; item BORONG per volume dikerjakan sendiri; item BULANAN (tidak ada di masukan ini) tidak menimbulkan upah harian.
- **Upah harian dan borongan kontrak** = (jam orang item berbasis JAM, semua kontrak × tarif jam harian + jumlah atas item BORONG dari (volume dikerjakan sendiri × tarif borongan item)) × indeks upah × (1 + skenario upah).
- Angka ini dikirim ke lapis umum sebagai bagian upah harian kelompok LANGSUNG (K-52). Kontrak tidak punya biaya shift.

Input: L2.E7.BASIS_UPAH, L2.E7.TARIF_BORONG, L1.9.TARIF_JAM_HARIAN.

---

## D. Bahan, material, dan energi

### D.1 Engine plant (E2)

Bahan `m`: `semen` (ton), `agregat` (m3), `admixture dan air` (satuan campuran), `besi tulangan` (kg).

**K-24 Mix design per unit.** Pemakaian per unit input produksi (m3 atau unit elemen):
- mutu rendah: semen 0,3, agregat 1,9, admixture dan air 2;
- mutu tinggi: semen 0,42, agregat 1,8, admixture dan air 4;
- precast struktur: semen 0,65, agregat 2,8, admixture dan air 6, besi tulangan 180;
- precast pelat dan dinding: semen 0,32, agregat 1,45, admixture dan air 3, besi tulangan 60.

Input: L3.PRD47.MIX_DESIGN (mengisi L2.E2.RESEP; jangan mengisi L2.E2.RESEP).

**K-25 Pemakaian bahan.** Basis pakai kosong, jadi semua bahan mengikuti **input produksi** (K-21a, termasuk unit yang kemudian menjadi reject di stasiun mana pun):
- pemakaian standar produk × bahan = input produksi × mix design × (1 − porsi proses ulang; kosong, jadi × 1);
- pemakaian rencana = pemakaian standar × (1 + selisih pemakaian bahan itu: semen 1%, agregat 2%, admixture dan air 1%, besi tulangan 1,5%);
- pemakaian per bahan = jumlah atas produk.

Input: L3.PRD47.VARIAN_BAHAN (mengisi L2.E2.SELISIH_PAKAI; jangan mengisi L2.E2.SELISIH_PAKAI).

**K-26 Harga dan pembelian bahan.**
- Harga bahan = harga beli × (1 + skenario bahan); tanpa PPN dan tidak diindeks. Harga beli: semen 1.300.000 (Januari, Februari) dan 1.340.000 (Maret); agregat 245.000; admixture dan air 26.000; besi tulangan 13.500 (Januari) dan 13.800 (Februari, Maret).
- Target stok akhir = pemakaian bahan bulan berikut (K-03) × hari stok bahan ÷ hari kalender bulan itu (semen 7, agregat 10, admixture dan air 20, besi tulangan 25).
- Pembelian (satuan) = pemakaian + target stok akhir − stok awal, minimal nol. Pembelian (Rp) = pembelian satuan × harga bahan.

Input: L3.PRD47.HARGA_BELI (mengisi L2.E2.HARGA_LOKAL), L3.PRD47.HARI_STOK_BAHAN (mengisi L2.E2.DIO_BAHAN); jangan mengisi kedua baris engine itu.

**K-27 Biaya bahan: rata-rata tertimbang bulanan.** Harga rata-rata = (saldo Rp awal + pembelian Rp) ÷ (stok satuan awal + pembelian satuan); nol bila pembaginya nol. Pemakaian Rp = pemakaian × harga rata-rata. Saldo akhir Rp = saldo awal + pembelian − pemakaian Rp. Biaya bahan per produk = jumlah atas bahan dari (pemakaian produk itu × harga rata-rata bahan).
Saldo awal: L2.E2.STOK_UNIT, L2.E2.SALDO_BAHAN.

**K-28 Energi proses plant.** Dibebankan langsung ke produk sebagai biaya variabel, tidak lewat pool: unit **keluar** stasiun × pemakaian energi per unit keluar × harga energi × indeks inflasi × (1 + skenario energi), dijumlah atas stasiun dan jenis energi. Harga: listrik plant 1.450, solar plant 13.500. Pemakaian per unit keluar:
- batching: listrik 3 (mutu rendah), 3,2 (mutu tinggi), 4,5 (struktur), 2,4 (pelat dan dinding); solar 0,6, 0,6, 1, 0,5;
- pencetakan precast: listrik 12 (struktur), 6 (pelat dan dinding);
- curing dan finishing: listrik 8 dan 4; solar 3 dan 1,5.

Input: L3.PRD47.ENERGI_UNIT (mengisi L2.E2.ENERGI_UNIT), L3.PRD47.HARGA_ENERGI (mengisi L2.E2.HARGA_ENERGI); jangan mengisi kedua baris engine itu.

### D.2 Engine kontrak pasang (E7)

Material `m`: `elemen struktur` dan `elemen pelat dan dinding` (unit, dipasok plant), `grout dan bahan sambung` (satuan).

**K-120 Pemakaian material.** Pemakaian standar per kontrak × item × material = volume terpasang (K-113, seluruh volume termasuk bagian subkon) × koefisien (K-110). Pemakaian rencana = standar × (1 + persen waste material itu: grout 3%; elemen kosong). Pemakaian per material = jumlah atas kontrak dan item. Pemakaian elemen inilah volume pasokan plant (K-141).
Input: L2.E7.SELISIH_PAKAI.

**K-121 Harga, penerimaan, dan stok material.** Per material:
- Harga beli setelah skenario = harga beli × (1 + skenario bahan), tanpa PPN, tidak diindeks. Grout 7.800. Harga beli kedua elemen **diisi per bulan** sebesar biaya per unit plant bulan itu (K-35) sebagai angka (mis. elemen struktur Januari 5.220.515,80…); hitung tangan memakai angka isian itu apa adanya, bukan hasil K-35 (K-141).
- Target stok akhir = pemakaian bulan berikut × hari stok di lapangan ÷ hari kalender bulan itu (grout 15; elemen kosong, jadi nol).
- Jumlah diterima = pemakaian + target stok − stok akhir bulan lalu, minimal nol. Stok akhir = stok lalu + diterima − pemakaian.
- Nilai material diterima = jumlah diterima × harga beli setelah skenario.

Elemen tidak punya stok awal dan target stok, jadi jumlah diterima = pemakaian dan nilai diterima = pemakaian × harga beli isian.
Input: L2.E7.HARGA_LOKAL, L2.E7.DIO_BAHAN.
Saldo awal: L2.E7.STOK_UNIT (grout 2.000, elemen nol).

**K-122 Persediaan material: rata-rata tertimbang bulanan, dan biaya material per kontrak.** Harga rata-rata = (saldo Rp bulan lalu + nilai diterima) ÷ (stok bulan lalu + jumlah diterima); nol bila pembaginya nol. Nilai material terpasang = pemakaian × harga rata-rata. Saldo akhir Rp = saldo lalu + nilai diterima − nilai terpasang. Biaya material per kontrak = jumlah atas item dan material dari (pemakaian rencana × harga rata-rata).
Saldo awal: L2.E7.SALDO_MATERIAL (grout 15,4 juta), L2.E7.STOK_UNIT.

**K-123 Cadangan material usang.** Cadangan = saldo akhir Rp material × porsi usang bulan itu (grout 2%; elemen kosong). Beban penurunan nilai persediaan = jumlah atas material dari (cadangan bulan itu − cadangan bulan lalu), boleh negatif. Masuk beban pokok langsung (K-137), nonkas, bukan biaya kontrak. Cadangan mengurangi persediaan di neraca (K-94).
Input: L2.E7.USANG_BAHAN_PCT.
Saldo awal: L2.E7.CAD_USANG_BAHAN (nol).

---

## E. Upah langsung, overhead, biaya produk dan kontrak, beban pokok, dan aliran antar-engine

### E.1 Engine plant (E2)

**K-29 Pool overhead plant.** Sepuluh pool, berurutan, dengan sifat dan basis alokasi ke produk:

| No | Pool | Isi plant | Sifat | Basis |
|---|---|---|---|---|
| 1 | SDM tidak langsung plant | Biaya SDM TIDAK_LANGSUNG (K-58) × porsi biaya bersama plant 0,7 | SEMI | jam orang |
| 2 | Staf plant | Biaya SDM STAF_PABRIK × 0,7 | TETAP | jam orang |
| 3 | Penyusutan plant | (Penyusutan aset tetap + penyusutan aset hak guna) bertujuan PABRIK × 0,7 | TETAP | jam mesin |
| 4 | Listrik plant umum | 45 juta × indeks inflasi × (1 + skenario energi) | SEMI | jam mesin |
| 5 | Air dan utilitas plant | 12 juta × indeks inflasi | SEMI | jam mesin |
| 6 | Pemeliharaan mesin plant | 30 juta × indeks inflasi | SEMI | jam mesin |
| 7 | Pemeliharaan bangunan plant | 8 juta × indeks inflasi | TETAP | luas (beton siap pakai 800 dan 800, struktur 3.000, pelat dan dinding 2.500) |
| 8 | Rumah tangga plant | 6 juta × indeks inflasi | TETAP | jam orang |
| 9 | Mutu dan laboratorium | 15 juta × indeks inflasi | TETAP | volume produksi (unit bagus, m3 dan unit dijumlah apa adanya) |
| 10 | Asuransi plant | 9 juta × indeks inflasi | TETAP | jam mesin |

Pool 1 dan 2 tidak dikapitalisasi (K-17). Pool 3 memuat 70% penyusutan semua aset PABRIK (termasuk crane ereksi baru dan kendaraan lapangan) dan 70% penyusutan aset hak guna lahan yard (K-143). Pool 4 sampai 10 (termasuk bagian mengikuti kegiatan, K-29a) adalah pool tunai plant.
Input: L2.E2.POOL_LISTRIK_DASAR, L2.E2.POOL_AIR_DASAR, L2.E2.POOL_PEML_MESIN_DASAR, L2.E2.POOL_PEML_BANG_DASAR, L2.E2.POOL_RT_PABRIK_DASAR, L2.E2.POOL_MUTU_DASAR, L2.E2.POOL_ASURANSI_PABRIK_DASAR, L2.E2.LUAS_PRODUK, L3.PRD47.PORSI_BERSAMA_E2 (mengisi L2.E2.PORSI_BERSAMA; jangan mengisi L2.E2.PORSI_BERSAMA).

**K-29a Bagian pool plant yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 punya tarif per jam mesin pada harga Desember 2026: listrik 25.000, air dan utilitas 6.000, pemeliharaan mesin 20.000. Bagian mengikuti kegiatan = tarif × jumlah jam mesin semua produk bulan itu (K-22) × indeks inflasi (listrik juga × (1 + skenario energi)).
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk overhead tunai (K-38), dasar PPN masukan, utang lain-lain, dan akrual.
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan langsung ke produk menurut porsi jam mesin produk terhadap jumlah jam mesin semua produk, seluruhnya variabel, tanpa faktor serap.

Input: L2.E2.POOL_LISTRIK_TARIF, L2.E2.POOL_AIR_TARIF, L2.E2.POOL_PEML_MESIN_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (pool 4–6: bagian dasar saja) × porsi variabel: SDM tidak langsung plant 20%, listrik plant umum 60%, air dan utilitas plant 50%, pemeliharaan mesin plant 40%, mutu dan laboratorium 30%; pool lain seluruhnya tetap.
Input: L2.E2.POOL_VAR_PCT.

**K-31 Kapasitas normal dan beban kapasitas menganggur plant.** Faktor serap plant = min(1; utilisasi penentu plant (K-22) ÷ utilisasi kapasitas normal 0,75). Bagian tetap terserap = bagian tetap × faktor serap. Bagian tetap yang tidak terserap dibebankan sebagai beban kapasitas menganggur di beban pokok bulan itu, tidak masuk persediaan. Bila jumlah basis suatu pool nol, seluruh bagian variabel dan tetap terserap pool itu juga masuk beban kapasitas menganggur (tidak terjadi). Faktor serap plant terpisah dari faktor serap kontrak (K-131). Di masukan ini faktor serap plant di bawah 1 hanya di Januari.
Input: L2.E2.KAP_NORMAL.

**K-32 Urutan alokasi overhead plant.**
1. Kumpulkan sepuluh pool (K-29; pool 4–6 bagian dasar saja).
2. Pecah menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke produk menurut porsi basis produk itu terhadap jumlah basis semua produk.
5. Tambahkan bagian mengikuti kegiatan per produk (K-29a).

Tidak ada alokasi bertahap antarpool. Energi proses dan upah langsung tidak masuk pool.

**K-33 Upah langsung plant per produk.** Biaya SDM kelompok LANGSUNG (K-58) × porsi biaya bersama plant (0,7) dibebankan ke produk plant dalam tiga bagian, tanpa faktor serap:
1. **Upah harian dan borongan plant, ditelusuri langsung.** Upah variabel produk = (jam orang produk di stasiun berbasis JAM × tarif jam harian + unit **keluar** produk di stasiun berbasis BORONG × tarif borongan stasiun itu) × indeks upah × (1 + skenario upah). Basis upah: batching `BORONG` (8.000 per unit keluar), pencetakan precast `JAM`, curing dan finishing `BORONG` (25.000 per unit keluar). Beton siap pakai hanya kena borongan batching karena tidak melewati curing (K-21). Jumlah atas produk adalah pos rinci "upah harian dan borongan plant". Bagian ini **tidak** memuat biaya shift.
2. **Biaya shift tambahan plant (K-22a).** Biaya shift stasiun dibagi ke produk menurut porsi jam mesin produk **di stasiun itu** (unit masuk × jam mesin per unit masuk) terhadap jam mesin stasiun itu; nol bila jam mesin stasiun nol. Shift pencetakan jatuh ke kedua precast.
3. **Sisa** = biaya SDM LANGSUNG × 0,7 − (upah harian dan borongan plant + biaya shift plant). Sisa dibagi menurut porsi jam orang produk (semua stasiun) terhadap jumlah jam orang semua produk plant.

Upah langsung produk = butir 1 + 2 + 3; jumlahnya atas produk = biaya SDM LANGSUNG × 0,7. Yang dikurangkan di butir 3 hanya upah harian dan biaya shift **plant**. Upah harian kontrak (K-128) tetap berada di biaya SDM LANGSUNG, sehingga 70%-nya masuk sisa plant (K-143).
Input: L3.PRD47.BASIS_UPAH (mengisi L2.E2.BASIS_UPAH; jangan mengisi L2.E2.BASIS_UPAH), L2.E2.TARIF_BORONG, L1.9.TARIF_JAM_HARIAN.

**K-34 Biaya produksi dan barang dalam proses plant.** Biaya produksi produk = biaya bahan (K-27) + upah langsung (K-33) + energi proses (K-28) + overhead per produk (K-32). Tiga komponen terakhir (upah langsung, energi proses, overhead) bersama-sama disebut **biaya konversi plant**; jumlah inilah yang dikredit di akun BIAYA_DISERAP (O.2). Saldo barang dalam proses akhir = biaya produksi bulan itu × hari barang dalam proses (precast 2 hari; beton siap pakai kosong, jadi nol) ÷ hari kalender bulan itu. Biaya selesai = biaya produksi + saldo bulan lalu − saldo akhir − varians per produk (nol, K-36).
Input: L2.E2.HARI_WIP.
Saldo awal: L2.E2.SALDO_WIP.

**K-35 Barang jadi plant: rata-rata tertimbang bulanan.** Biaya per unit = (saldo barang jadi Rp bulan lalu + biaya selesai) ÷ (stok bulan lalu + volume produksi); nol bila pembaginya nol. Beban pokok produk = volume jual **semua kanal, termasuk pasokan** × biaya per unit. Afkir = unit dihapus (K-23) × biaya per unit yang sama. Saldo akhir = saldo bulan lalu + biaya selesai − beban pokok − afkir. Biaya per unit precast bulan itu sekaligus menjadi harga transfer elemen ke kontrak (K-10a, K-141).
Saldo awal: L2.E2.SALDO_JADI.

**K-36 Varians produksi plant.** Nol di bulan BP.
Input: L2.E2.COGM_GL, L2.E2.COGM_KARTU, L2.E2.PAKAI_GL (pembanding aktual; kosong).

**K-37 Beban pokok plant.** Beban pokok plant = jumlah beban pokok keempat produk (K-35) + beban kapasitas menganggur plant (K-31) + afkir (K-35) + varians (nol) + pos blok tidak hidup (nol, K-17). Angka ini **sebelum** eliminasi pasokan (K-142).

**K-38 Angka plant yang dipakai lapis umum.**
- Upah harian kelompok LANGSUNG dari plant (K-52) = upah harian dan borongan plant (K-33 butir 1) + biaya shift plant (K-22a).
- Overhead tunai plant = pool 4–10 (bagian dasar + bagian mengikuti kegiatan) + energi proses semua produk. Masuk akrual (K-66) dan dasar pembelian non-bahan (K-81, K-92).
- Pembelian bahan Rp (K-26) masuk pembelian bersih (K-81, K-91).
- Persediaan plant (K-94) = saldo bahan + barang dalam proses + barang jadi.
- Beban penjualan engine plant = biaya kirim (K-18).

### E.2 Engine kontrak pasang (E7)

**K-129 Pool biaya lapangan kontrak.** Sepuluh pool dengan sifat dan basis alokasi ke kontrak. "Tujuan PABRIK" dan kelompok SDM "pabrik" pada lapis umum di engine ini berarti operasi lapangan.

| No | Pool | Isi kontrak | Sifat | Basis |
|---|---|---|---|---|
| 1 | sdm tidak langsung lapangan | Biaya SDM TIDAK_LANGSUNG (K-58) × porsi biaya bersama kontrak 0,3 | SEMI | jam orang |
| 2 | staf proyek | Biaya SDM STAF_PABRIK × 0,3 | TETAP | jam orang |
| 3 | penyusutan alat | Penyusutan aset tetap dan aset hak guna bertujuan PABRIK × 0,3 | TETAP | jam sumber daya |
| 4 | kantor lapangan | 25 juta × indeks inflasi | TETAP | luas area kerja |
| 5 | utilitas lapangan | Bagian dasar: 12 juta × indeks inflasi × (1 + skenario energi) | SEMI | jam sumber daya |
| 6 | pemeliharaan alat | Bagian dasar: 15 juta × indeks inflasi | SEMI | jam sumber daya |
| 7 | keselamatan kerja | 10 juta × indeks inflasi | TETAP | jam orang |
| 8 | asuransi konstruksi | 8 juta × indeks inflasi | TETAP | nilai terpasang |
| 9 | pengamanan lokasi | 6 juta × indeks inflasi | TETAP | luas area kerja |
| 10 | uji mutu lapangan | Bagian dasar: 5 juta × indeks inflasi | SEMI | nilai terpasang |

Basis per kontrak: jam orang kontrak (K-127), jam sumber daya kontrak (K-125), nilai terpasang bulan itu menurut anggaran (K-113), dan luas area kerja (gedung 3.000 / 3.000 / 2.000; infrastruktur nol / 5.000 / 5.000). Pool 1 dan 2 tidak dikurangi kapitalisasi (K-117).
Input: L2.E7.POOL_KANTOR_LAP_DASAR, L2.E7.POOL_UTIL_LAP_DASAR, L2.E7.POOL_PEML_ALAT_DASAR, L2.E7.POOL_KESELAMATAN_DASAR, L2.E7.POOL_ASURANSI_CAR_DASAR, L2.E7.POOL_PENGAMANAN_DASAR, L2.E7.POOL_UJI_MUTU_DASAR, L2.E7.LUAS_LOKASI, L3.PRD47.PORSI_BERSAMA_E7 (mengisi L2.E7.PORSI_BERSAMA; jangan mengisi L2.E7.PORSI_BERSAMA).

**K-129a Bagian pool kontrak yang mengikuti kegiatan (tarif pool).** Pada harga Desember 2026:
- pool 5: tarif per jam (20.000 di Januari dan Februari, 21.000 di Maret) × jumlah jam sumber daya semua kontrak × indeks inflasi × (1 + skenario energi);
- pool 6: 15.000 per jam × jumlah jam sumber daya semua kontrak × indeks inflasi;
- pool 10: 0,001 per rupiah nilai terpasang × jumlah nilai terpasang bulan itu semua kontrak × indeks inflasi.

Jam sumber daya di sini adalah seluruh jam dibutuhkan (termasuk yang disewa). Jumlah biaya pool = dasar + bagian mengikuti kegiatan; jumlah itulah yang dibayar (pool tunai kontrak, dasar PPN masukan, utang lain-lain, akrual). Hanya bagian dasar yang masuk K-130 sampai K-132. Bagian mengikuti kegiatan dibebankan langsung ke kontrak tanpa faktor serap: pool 5 dan 6 menurut porsi jam sumber daya kontrak, pool 10 menurut porsi nilai terpasang kontrak; nol bila jumlah basisnya nol.
Input: L2.E7.POOL_UTIL_LAP_TARIF, L2.E7.POOL_PEML_ALAT_TARIF, L2.E7.POOL_UJI_MUTU_TARIF.

**K-130 Pemisahan variabel dan tetap kontrak.** Porsi variabel: sdm tidak langsung lapangan 30%, utilitas lapangan 50%, pemeliharaan alat 40%, uji mutu lapangan 60%; pool lain seluruhnya tetap.
Input: L2.E7.POOL_VAR_PCT.

**K-131 Faktor serap dan beban kapasitas menganggur kontrak.** Faktor serap kontrak = min(1; utilisasi sumber daya penentu (K-125) ÷ utilisasi kapasitas normal 0,6). Bagian tetap tidak terserap = beban kapasitas menganggur kontrak, langsung ke beban pokok, tidak ke kontrak, sehingga tidak masuk biaya kontrak kumulatif. Pool tanpa basis (jumlah basis semua kontrak nol) seluruh bagian variabel dan tetap terserapnya juga masuk beban ini. Bila jam orang total semua kontrak nol, seluruh biaya SDM LANGSUNG × 0,3 (K-133) juga masuk beban ini; di masukan ini jam orang tidak pernah nol, jadi tambahan itu nol. Di masukan ini faktor serap kontrak di bawah 1 hanya di Januari.
Input: L2.E7.KAP_NORMAL.

**K-132 Urutan alokasi pool kontrak.** Sama dengan K-32, memakai basis kontrak (tabel K-129), lalu ditambah bagian mengikuti kegiatan (K-129a). Hasilnya **overhead lapangan kontrak**. Kontrak dengan luas area kerja tetap menerima pool 4 dan 9 walau bulan itu tanpa volume.

**K-133 Upah langsung per kontrak.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan, upah harian dan borongan **kedua** engine termasuk biaya shift plant, THR, bonus, BPJS) × porsi biaya bersama kontrak (0,3) dialokasikan ke kontrak menurut porsi jam orang kontrak itu terhadap jam orang total kontrak (K-127). Tidak ada bagian yang ditelusuri langsung dan tidak ada yang dikurangkan. Tidak terkena faktor serap. Bila jam orang total nol, upah langsung semua kontrak nol dan seluruh jumlah itu menjadi beban kapasitas menganggur kontrak (K-131).

**K-134 Biaya kontrak per kontrak.** Biaya kontrak bulan itu = biaya material terpasang (K-122, termasuk elemen pada harga beli isian) + upah langsung (K-133) + biaya subkon dan sewa alat (K-124, K-125) + overhead lapangan kontrak (K-132) + mobilisasi dan demobilisasi (K-126) + overhead keterlambatan (nol). Biaya kontrak adalah dasar biaya kumulatif, EAC, dan persentase penyelesaian (K-114).

**K-136 Varians biaya kontrak.** Nol di bulan BP.
Input (pembanding aktual, kosong): L2.E7.BIAYA_GL_BAHAN, L2.E7.BIAYA_GL_UPAH, L2.E7.BIAYA_GL_SUBKON, L2.E7.BIAYA_GL_SEWA, L2.E7.BIAYA_GL_MOBIL, L2.E7.BIAYA_GL_TUNDA, L2.E7.BIAYA_KARTU.

**K-137 Beban pokok kontrak.** Beban pokok kontrak = jumlah atas kontrak dari (biaya kontrak, K-134 + beban pemeliharaan, K-119b + beban kerugian kontrak, K-119c) + beban kapasitas menganggur kontrak (K-131) + varians (nol) + beban penurunan nilai material (K-123). Seluruh biaya kontrak dibebankan pada bulan terjadinya; tidak ada pekerjaan dalam proses. Yang tersisa di neraca hanya persediaan material (K-122) dan saldo kontrak (K-119, K-119a, K-119b).

### E.3 Aliran antar-engine dan lingkup

**K-140 Lingkup kanal.** Lapis umum memakai lima kanal dengan urutan `penjualan ready mix`, `penjualan precast putus`, `pasokan ke kontrak precast`, `pemilik swasta`, `pemilik pemerintah`. Tiga yang pertama milik plant, dua terakhir milik kontrak. Angka per kanal yang dibaca lapis umum (pendapatan neto, dasar piutang, dasar PPN, volume jual) = angka engine pemilik kanal itu; engine lain menyumbang nol. Kelima kanal menjadi dasar piutang, cadangan, hari piutang, porsi kena PPN, komisi, pengiriman lapis umum, listing, dan uang muka pelanggan lapis umum.

**K-141 Pasokan elemen dari plant ke kontrak.**
- **Volume:** unit pasokan precast struktur dan precast pelat dan dinding bulan itu = pemakaian elemen struktur dan elemen pelat dan dinding di kontrak bulan itu (K-120; tanpa waste, jadi = volume terpasang ereksi struktur dan ereksi pelat dan dinding kedua kontrak, termasuk VO). Volume ini masuk volume jual plant kanal pasokan (K-10), sehingga ikut target stok, produksi, dan beban pokok plant.
- **Harga jual internal:** biaya per unit plant bulan itu (K-10a, K-35).
- **Harga acuan RAP elemen di kontrak:** biaya per unit plant bulan itu (K-110).
- **Harga beli elemen di kontrak:** angka isian per bulan (K-121). Di masukan ini angkanya sama dengan biaya per unit plant bulan itu, sehingga nilai pembelian elemen kontrak = penjualan internal plant (cek eliminasi nol). Bila keduanya berbeda, pendapatan internal plant tetap dihitung dari K-35 dan biaya elemen kontrak dari isian.
- Elemen tidak distok di lapangan (K-121): diterima dan dipasang di bulan yang sama.

**K-142 Penjualan internal dan eliminasi.** Penjualan internal = pendapatan neto kanal pasokan × porsi penjualan internal kanal itu (1) = jumlah (unit pasokan × harga transfer) kedua precast.
- **Pendapatan bersih** = jumlah pendapatan neto semua kanal kedua engine (termasuk kanal pasokan) − penjualan internal.
- **Beban pokok** = beban pokok plant (K-37, termasuk beban pokok unit pasokan) + beban pokok kontrak (K-137, termasuk material elemen) − penjualan internal. Yang dikurangkan adalah **nilai penjualan** internal. Karena harga transfer = biaya per unit, pengurangan itu menghapus beban pokok plant atas unit pasokan, dan biaya elemen tinggal sekali, di biaya kontrak.
- **Dasar piutang dan dasar PPN keluaran** kanal pasokan sudah nol di plant (K-14); kanal pasokan tidak menimbulkan piutang dan PPN.
- **Pembelian bersih** untuk PPN masukan dan utang usaha = pembelian bahan plant (K-26) + pembelian kontrak (nilai material diterima termasuk elemen + subkon + sewa alat, K-121, K-125) − penjualan internal (K-81, K-91).
- Komisi lapis umum (K-41) memakai pendapatan neto kanal **sebelum** eliminasi; persen komisi kanal pasokan kosong. Biaya kirim kanal pasokan nol (K-18).

Input: L3.PRD47.PORSI_INTERNAL_PASOK (K-16).

**K-143 Biaya bersama lapis umum.** Biaya berikut dibagi ke kedua engine dengan porsi biaya bersama plant 0,7 dan kontrak 0,3 (jumlahnya 1):
- biaya SDM kelompok LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK (K-58);
- penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64), termasuk crane ereksi baru dan kendaraan lapangan.

Bagian masing-masing engine:
- LANGSUNG: plant lewat K-33 (dikurangi upah harian dan shift plant sendiri), kontrak lewat K-133 (tanpa pengurangan);
- TIDAK_LANGSUNG, STAF_PABRIK, dan penyusutan PABRIK: pool 1, 2, 3 kedua engine (K-29, K-129).

Akibatnya: upah harian dan borongan kontrak 70% dipikul produk plant (lewat sisa K-33 butir 3), dan upah harian serta biaya shift plant 30% dipikul kontrak (lewat K-133). Hitung apa adanya. Lapis umum tidak membebankan biaya bersama ini di tempat lain.

**K-144 Penjumlahan ekspor kedua engine ke lapis umum.**

| Angka di lapis umum | Plant (E2) | Kontrak (E7) |
|---|---|---|
| Pendapatan neto per kanal | K-14, tiga kanal plant | K-116, dua kelas pemilik |
| Dasar piutang per kanal | K-14 (kanal pasokan nol) | dasar piutang K-119 |
| Dasar PPN keluaran per kanal | sama dengan dasar piutang | uang muka + termin bruto − pelunasan uang muka (K-119) |
| Volume jual per kanal (pengiriman lapis umum) | K-10 | nol |
| Pendapatan sampingan | nol (K-15) | nol |
| Penjualan internal (K-142) | pendapatan neto kanal pasokan | nol |
| Beban pokok | K-37 | K-137 |
| Beban penjualan engine (K-44) | biaya kirim (K-18) | beban tender dan jaminan (K-118) |
| Overhead tunai (K-66, K-81, K-92) | pool 4–10 + bagian mengikuti kegiatan + energi proses | pool 4–10 + bagian mengikuti kegiatan |
| Pembelian (K-81, K-91) | pembelian bahan Rp | material diterima + subkon + sewa alat |
| Persediaan (K-94) | bahan + barang dalam proses + barang jadi | material − cadangan usang |
| Aset operasi lain (K-95) | nol | aset kontrak + piutang retensi |
| Liabilitas operasi lain (K-96) | nol | liabilitas kontrak + uang muka kontrak + provisi pemeliharaan + provisi kerugian kontrak |
| Upah harian LANGSUNG (K-52) | K-33 butir 1 + biaya shift | K-128 |
| Biaya bersama diserap (cek, memo) | 0,7 × (SDM LANGSUNG + TIDAK_LANGSUNG + STAF_PABRIK + penyusutan PABRIK) | 0,3 × jumlah yang sama |
| Kebutuhan operator dan pekerja harian (memo) | operator per stasiun termasuk shift dibuka; 10 pekerja harian | kebutuhan tenaga lapangan (K-127); 8 pekerja harian |

Pos ekspor lain (aset tetap engine, beban keuangan engine, investasi, PPh final, koreksi fiskal, kas dibatasi, bunga dikapitalisasi, pelepasan aset engine, laba rugi lain engine) nol di kedua engine.

**K-145 Urutan hitung tiap bulan.** Karena harga transfer dan anggaran kontrak memakai biaya plant bulan yang sama, hitung dalam urutan ini:
1. volume terpasang dan pemakaian material kontrak (K-113, K-120): tidak bergantung pada rupiah;
2. volume jual plant termasuk pasokan (K-10), produksi, kapasitas, bahan, energi (C.1, D.1);
3. upah harian kedua engine (K-33 butir 1, K-22a, K-128), lalu biaya SDM lapis umum (K-58) dan penyusutan PABRIK (K-62, K-64);
4. biaya produk dan biaya per unit plant (K-29 sampai K-35), lalu pendapatan plant termasuk kanal pasokan (K-10a);
5. anggaran, nilai kontrak, biaya, progres, pendapatan, dan termin kontrak (B.2, C.2, D.2, E.2);
6. lapis umum (F sampai N).
