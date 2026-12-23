# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-47 (plant beton siap pakai dan precast dengan kontrak pasang sendiri)

Paket: lapis 1 umum, dua engine dalam satu entitas, dan lapis khusus PRD-47.
- **E2 (plant, resep dan stasiun):** beton siap pakai mutu rendah dan mutu tinggi (m3), precast struktur dan precast pelat dan dinding (unit); stasiun batching, pencetakan precast, curing dan finishing; rute produk (beton siap pakai hanya batching); reject per stasiun; shift tambahan di pencetakan; pool overhead dengan tarif mengikuti kegiatan; penghapusan di yard; biaya kirim per kanal sebagai beban penjualan engine.
- **E7 (kontrak pasang, persentase penyelesaian):** kontrak precast gedung (nilai langsung, serah terima Maret) dan kontrak precast infrastruktur (RAB, ditandatangani Februari); item ereksi struktur, ereksi pelat dan dinding, sambungan dan grouting; uang muka, termin, retensi; subkon, sewa crane, mobilisasi; pool lapangan dengan tarif mengikuti kegiatan.
- **Aliran antar-engine:** semua elemen yang dipasang kontrak dipasok plant pada biaya per unit plant dan dieliminasi; biaya SDM pabrik dan penyusutan bertujuan PABRIK dibagi 70% plant, 30% kontrak.

Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ada dan tidak boleh diubah; dokumen ini menjelaskan cara menghitung dari masukan itu.

Dokumen ini menjelaskan cara templat **dimaksudkan** menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03. Kebijakan yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya; untuk nomor bertanda itu, jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus kedua engine dan PRD-47, dengan subjudul per engine: plant (E2) memakai nomor K-10 sampai K-38, kontrak pasang (E7) memakai nomor K-110 sampai K-137, dan aliran antar-engine ada di E.3 (K-140 sampai K-145, termasuk urutan hitung). Kata "kanal" di lapis umum berarti salah satu dari lima kanal paket (K-140): tiga kanal plant dan dua kelas pemilik kontrak.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, dan persen ditulis sebagai pecahan. Satuan produk plant: **m3** untuk beton siap pakai dan **unit elemen** untuk precast; jumlah lintas produk (mis. volume produksi untuk pool mutu, K-29) menjumlahkan m3 dan unit apa adanya. Bahan plant: ton semen, m3 agregat, satuan admixture dan air, kg besi tulangan. Kontrak: item pekerjaan dalam satuannya sendiri, elemen dalam unit, grout dalam satuan. Jam berarti jam mesin, jam sumber daya, atau jam orang menurut konteks.

Unit, satuan, dan jam boleh pecahan. Tidak ada pembulatan di langkah antara, kecuali shift tambahan plant yang dibulatkan ke atas (K-22a): hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga jual, harga beli, nilai kontrak, termin, harga subkon, tarif sewa alat, dan tarif jasa adalah nilai **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03 Nilai bulan berikut di bulan terakhir.** Beberapa target stok memakai arus bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral).

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur. Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan (mis. Minggu).
Input: L1.1.HARI_LIBUR.

**K-06† Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians produksi plant (K-36), varians biaya kontrak (K-136), dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah yang diisi di Januari sudah berlaku penuh di Januari. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), dasar pool tunai dan tarif pool mengikuti kegiatan kedua engine (K-29, K-29a, K-129, K-129a), dan harga energi proses plant (K-28).
- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian dan tarif borongan kedua engine (K-33, K-128, K-52), dan biaya per shift tambahan plant (K-22a).
- Tidak diindeks (nilai nominal bulan itu): harga jual plant termasuk harga transfer (K-10a), harga beli bahan plant (K-26), harga beli material kontrak (K-121), biaya kirim plant per unit (K-18), anggaran kontrak (harga acuan grout, upah dan alat rencana, overhead lapangan; K-110), nilai kontrak langsung, harga subkon, tarif sewa alat, mobilisasi dan demobilisasi, biaya perbaikan, nilai tender, listing, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke:
- SKEN_VOL: volume jual plant kanal ready mix dan precast putus (K-10) dan bagian volume terpasang kontrak yang berasal dari porsi pasang bulanan, tidak termasuk VO (K-113). Volume pasokan plant mengikuti pemakaian elemen kontrak, sehingga tidak dikalikan dua kali (K-10);
- SKEN_HARGA: harga jual plant ketiga kanal, termasuk harga transfer (K-10a), dan nilai RAB kontrak (K-111);
- SKEN_BAHAN: harga beli bahan plant (K-26) dan harga beli material kontrak termasuk elemen (K-121); bukan harga acuan anggaran;
- SKEN_ENERGI: energi proses plant (K-28), pool listrik plant umum (K-29, K-29a), dan pool utilitas lapangan kontrak (K-129, K-129a), bagian dasar dan bagian mengikuti kegiatan;
- SKEN_UPAH: dasar upah bulanan, tarif jam harian, tarif borongan kedua engine, dan biaya shift plant (K-51, K-33, K-128, K-22a).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Harga bahan dan material dalam USD (kedua engine) dikonversi dengan kurs bulan itu; di masukan ini harga USD kosong. Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada skenario dasar seluruhnya kosong.
Input: L1.1.KURS, L2.E2.HARGA_USD, L2.E7.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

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

---

## F. Beban penjualan

**K-40† Pengiriman lapis umum.** Volume jual per kanal (K-144: volume jual plant; kontrak tidak punya volume jual) × ongkos kirim per unit lapis umum kanal itu. Ongkos kirim lapis umum kosong di kelima kanal, jadi pengiriman lapis umum **nol**; biaya kirim plant dihitung di engine (K-18) supaya tidak ganda. Bila diisi: tidak diindeks, kena PPN masukan, dan masuk utang lain-lain.
Input: L1.8.KIRIM_UNIT.

**K-41† Komisi.** Pendapatan neto kanal **sebelum** eliminasi internal (kanal plant: K-14; kelas pemilik: pendapatan menurut progres K-116, ikut negatif bila negatif) × persen komisi kanal itu. Di masukan ini hanya kanal `penjualan precast putus` yang berkomisi (1%). Komisi ini dibayar tunai di bulan yang sama, tanpa PPN masukan dan tanpa utang.
Input: L1.8.KOMISI_PCT.

**K-42 Promosi.** Dasar promosi × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.PROMOSI_DASAR.

**K-43 Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Beban penjualan terdiri atas:
- pengiriman lapis umum (nol, K-40), komisi (K-41), promosi, dan listing;
- biaya SDM kelompok JUAL dan penyusutan aset tetap dan aset hak guna bertujuan JUAL;
- beban kerugian piutang (K-90);
- beban penjualan engine (K-144): biaya kirim plant (K-18) + beban tender dan jaminan kontrak (K-118).

Beban penjualan engine kena PPN masukan dan masuk utang lain-lain, tetapi tidak masuk akrual. Tidak ada biaya tarik dan musnah retur.

---

## G. Beban umum dan administrasi

**K-45† Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi: sewa kantor jangka pendek, listrik dan air kantor, telepon dan internet, ATK, perjalanan, jasa profesional, perizinan, asuransi non-pabrik, TI, pemeliharaan kantor dan kendaraan, representasi, sumbangan, administrasi bank, dan lain-lain. Semuanya kena PPN masukan, masuk akrual, dan masuk utang lain-lain (K-92).
- Biaya SDM kelompok UMUM.
- Penyusutan aset tetap dan aset hak guna bertujuan UMUM.
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-65).
- Alokasi biaya bersama dari entitas lain = biaya bersama × porsi entitas. Alokasi ini dibayar tunai di bulan yang sama dan tidak kena PPN.

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PERJALANAN_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.TI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.BANK_DASAR, L1.10.LAIN_UMUM_DASAR (semuanya per departemen), L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

---

## H. Sumber daya manusia

**K-50† Kelompok dan jumlah orang.** Lima kelompok:
- LANGSUNG: operator plant dan kru ereksi kontrak bergaji bulanan, dipikul kedua engine (K-143);
- TIDAK_LANGSUNG: supervisor plant dan mandor lapangan, dipikul kedua engine;
- STAF_PABRIK: staf teknik, mutu, dan proyek, dipikul kedua engine;
- JUAL;
- UMUM.

Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di PRD-47). Kebutuhan operator plant dan kebutuhan tenaga lapangan kontrak tidak mengubah jumlah orang. Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Upah harian kelompok LANGSUNG di lapis umum = jumlah tiga angka:
1. upah harian dan borongan plant (K-33 butir 1): jam orang stasiun JAM × tarif jam harian + unit **keluar** stasiun BORONG × tarif borongan stasiun, × indeks upah × (1 + skenario upah);
2. biaya shift tambahan plant (K-22a);
3. upah harian dan borongan kontrak (K-128): jam orang item JAM × tarif jam harian + volume dikerjakan sendiri item BORONG × tarif borongan item, × indeks upah × (1 + skenario upah).

Stasiun atau item berbasis BULANAN tidak menimbulkan upah harian; pekerjanya dibayar lewat gaji bulanan LANGSUNG. Pos rinci "upah harian dan borongan" plant tidak memuat biaya shift; biaya shift baru ditambahkan di angka yang dikirim plant ke lapis umum (K-38).

Upah ini masuk biaya SDM LANGSUNG, lalu dibagi ke kedua engine (K-143): plant lewat K-33, kontrak lewat K-133.
Input: L3.PRD47.BASIS_UPAH, L2.E2.TARIF_BORONG, L2.E7.BASIS_UPAH, L2.E7.TARIF_BORONG, L1.9.TARIF_JAM_HARIAN.

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok. Pada bulan pembayaran THR (nomor bulan kalender 1–12), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54 Bonus.** Sama dengan THR, memakai faktor bonus dan bulan bonus.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55† BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas. Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur. Iuran bagian karyawan dan potongan PPh 21 tidak dimodelkan terpisah. Iuran atas pekerja harian, borongan, dan biaya shift tambahan tidak dihitung (lingkup model).
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian kelompok itu (K-52, termasuk biaya shift plant dan upah harian kontrak; hanya LANGSUNG) bulan itu) × hari gaji belum dibayar ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum (tidak dialokasi ke pabrik) dan bersifat nonkas. Pembayaran pesangon mengurangi liabilitas dan kas. Pengukuran kembali (positif = liabilitas naik) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian (K-52, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tiga kelompok pertama dibagi ke kedua engine menurut porsi biaya bersama (K-143). Tujuannya:
- LANGSUNG: 70% ke upah langsung produk plant (K-33), 30% ke upah langsung kontrak (K-133);
- TIDAK_LANGSUNG: ke pool 1 plant dan pool 1 kontrak (K-29, K-129);
- STAF_PABRIK: ke pool 2 plant dan pool 2 kontrak;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60 Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil dari register aset (saldo per 31 Des 2026). Nilai ini sama dengan saldo pembuka neraca untuk aset itu.
Input: L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61 Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis. Aset dalam penyelesaian tidak disusutkan. Penyusutan per tujuan:
- PABRIK (batching plant dan cetakan, truk mixer dan pompa, crane ereksi baru mulai Februari, kendaraan operasional lapangan yang sudah habis disusutkan): dibagi ke pool 3 plant (70%) dan pool 3 kontrak (30%) (K-143); bagian plant ke biaya produk (sebagian melekat di persediaan) atau beban kapasitas menganggur, bagian kontrak ke biaya kontrak atau beban kapasitas menganggur kontrak;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63 Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Nilai kini dihitung dari pembayaran sewa yang diisi. Di masukan ini sewa lahan yard mulai Februari, 30 juta per bulan untuk 24 bulan dengan diskonto 12% setahun, dan sebelum bulan mulai tidak ada pembayaran.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka. Aset hak guna awal sama besar.
- Pada bulan mulai: aset hak guna dan liabilitas bertambah sebesar nilai itu, pembayaran pertama langsung mengurangi liabilitas, dan bunga bulan itu nol.
- Bulan berikutnya: bunga = saldo liabilitas akhir bulan lalu × tarif ÷ 12; liabilitas akhir = awal + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa, dengan tujuan yang sama seperti K-62. Lahan yard bertujuan PABRIK, jadi penyusutannya dibagi ke pool 3 kedua engine (K-143).
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka biaya dibayar di muka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ sisa masa saldo awal bila sisa masa itu diisi, atau ÷ masa manfaat yang diisi bila tidak. Cicilan berhenti saat saldo pembuka habis. Cicilan saldo pembuka dan cicilan pembayaran baru dijumlahkan. Di masukan ini sisa masa saldo awal 3 bulan (saldo pembuka 12 juta, jadi 4 juta per bulan Januari sampai Maret) dan pembayaran Januari 36 juta bermasa 12 bulan (3 juta per bulan).
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead tunai kedua engine) bulan itu × hari akrual ÷ hari kalender.

**Overhead tunai engine:** plant = pool 4 sampai 10 (bagian dasar + bagian mengikuti kegiatan) + energi proses (K-29, K-29a, K-28); kontrak = pool 4 sampai 10 (bagian dasar + bagian mengikuti kegiatan) (K-129, K-129a).

Yang **tidak** masuk dasar akrual: pembelian bahan dan material, subkon, sewa alat, mobilisasi dan demobilisasi, biaya perbaikan, biaya kirim plant, beban tender, upah, dan biaya shift. Akrual tanpa PPN. Lihat juga K-92: hari akrual dan hari utang lain-lain adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
Input: L1.12.HARI_AKRUAL.

**K-67 Provisi umum.** Beban provisi disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian provisi mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian.
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68† Derivatif dan kas dibatasi.** Tidak dipakai di skenario dasar. Kedua engine tidak punya kas dibatasi.
Input: L1.12.DERIVATIF_NW, L1.12.DERIVATIF_KAS, L1.12.PORSI_LINDUNG, L1.12.KAS_DIBATASI_LAIN.

---

## K. Pendanaan

**K-70 Pinjaman berjangka.** Pencairan menambah dan angsuran pokok (sesuai jadwal) mengurangi saldo pinjaman. Bunga bulan itu = saldo pinjaman **akhir bulan lalu** × suku bunga tahunan ÷ 12. Pencairan atau penarikan bulan itu belum berbunga. Bunga dibayar tunai bulan itu (tanpa utang bunga) dan disajikan di arus kas operasi; pencairan dan angsuran di pendanaan.
Input: L1.12.FASILITAS, L1.12.JENIS (= BERJANGKA), L1.12.CAIR, L1.12.ANGSURAN, L1.12.BUNGA_PCT.

**K-71 Rekening koran (revolver) dan kas minimum.** Ada satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver (+ efek kurs atas kas). Bila kas itu di bawah kas minimum, revolver ditarik sebesar kekurangannya, paling banyak sampai sisa plafon (plafon − saldo revolver akhir bulan lalu). Bila kas itu di atas kas minimum, kelebihannya dipakai melunasi revolver, paling banyak sebesar saldo revolver akhir bulan lalu. Bunga revolver mengikuti K-70 (dari saldo akhir bulan lalu). Penarikan dan pelunasan revolver masuk arus kas pendanaan.
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

**K-72 Ekuitas.** Setoran modal menambah modal disetor dan kas (pendanaan). Dividen mengurangi saldo laba dan dibayar tunai di bulan yang sama (pendanaan), tanpa utang dividen. Saldo laba akhir = awal + laba bersih − dividen. Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu.
Input: L1.13.SETOR_MODAL, L1.13.DIVIDEN.

---

## L. Pajak

**K-80† PPN keluaran.** Dasar per kanal:
- kanal plant: pendapatan neto kanal × (1 − porsi penjualan internal kanal itu) (K-14), terutang pada bulan penjualan; kanal pasokan nol;
- kelas pemilik: jumlah atas kontrak milik kelas itu dari (uang muka diterima + termin bruto − pelunasan uang muka) (K-119), terutang saat uang muka diterima dan termin ditagih, **bukan** saat pendapatan diakui. Retensi ditahan tidak mengurangi dasar dan retensi ditagih tidak menambahnya.

PPN keluaran = jumlah atas kanal dari (dasar × porsi kena PPN kanal itu) × tarif PPN (+ penjualan produk sampingan, nol). Di masukan ini kelima kanal berporsi kena PPN 1. Hasil pelepasan aset tidak dikenai PPN keluaran.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar terdiri atas:
- pembelian bersih: pembelian bahan plant (K-26) + pembelian kontrak (nilai material diterima termasuk elemen, K-121, + biaya subkon dan sewa alat, K-124, K-125) − penjualan internal (K-142);
- dasar pembelian non-bahan;
- belanja modal register aset (K-61).

Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead tunai kedua engine (K-66) + pengiriman lapis umum (nol) + promosi + listing + beban penjualan engine (biaya kirim plant K-18 + beban tender K-118). PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan. Satu porsi berlaku untuk semua jenis pembelian.

Tidak masuk dasar PPN masukan: gaji, upah (termasuk upah harian dan borongan kedua engine), biaya shift, BPJS, komisi, mobilisasi dan demobilisasi, biaya perbaikan, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, penyusutan, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96).

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Jadi beban bulanan bisa negatif bila laba kumulatif turun. Koreksi fiskal positif menambah penghasilan kena pajak. Rugi fiskal awal adalah angka tetap untuk setahun.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi. Di masukan ini saldo Maret negatif (−4 juta).
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86 PPh final.** Tidak ada penghasilan final di PRD-47 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = dasar piutang kanal bulan itu × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Dasar piutang per kanal:
- kanal plant: pendapatan neto kanal × (1 − porsi penjualan internal) (K-14); kanal pasokan nol;
- kelas pemilik: dasar piutang kontrak milik kelas itu (K-119: termin neto + retensi ditagih), **bukan** pendapatan. Seluruh dasar, termasuk retensi ditagih, dikalikan (1 + porsi kena PPN × tarif PPN).

Saldo dihitung ulang tiap bulan, jadi kelas pemilik tanpa termin bulan itu bersaldo nol (pemilik pemerintah di Januari dan Februari). Cadangan kerugian kanal = saldo piutang kanal × persen cadangan. Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (disajikan di beban penjualan). Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91† Utang usaha (bahan, material, subkon, sewa alat).** Saldo = pembelian bersih bulan itu (K-81: pembelian bahan plant + pembelian kontrak − penjualan internal, K-142) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Dasar pembelian non-bahan memuat biaya kirim plant dan beban tender (K-81). Belanja modal tidak menimbulkan utang. Mobilisasi dan demobilisasi serta biaya perbaikan dibayar tunai bulan itu, tanpa utang.
Input: L1.14.DPO_LAIN.

**K-93† Uang muka.** Uang muka pelanggan (per kanal) dan uang muka pemasok diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Uang muka pelanggan tidak dikenai PPN dalam model. Uang muka kontrak dihitung di K-119, bukan di sini; uang muka pelanggan lapis umum kosong supaya tidak ganda.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Persediaan = saldo bahan + barang dalam proses + barang jadi plant (K-27, K-34, K-35) + saldo material kontrak (K-122) − cadangan material usang (K-123) + pita dan pungutan melekat plant (nol) − cadangan penurunan nilai dan cadangan usang plant (nol). Pekerjaan kontrak yang sudah diakui pendapatannya tetapi belum ditagih adalah aset kontrak (K-119a), bukan persediaan.

**K-95† Aset modal kerja.** (Piutang dana talangan tidak dipakai di PRD-47; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Aset modal kerja = piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (aset kontrak, K-119a, + piutang retensi, K-119, semua kontrak; plant nol) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol).

**PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96).

**K-96† Liabilitas modal kerja.** Liabilitas modal kerja = utang usaha (K-91) + utang lain-lain + uang muka pelanggan (nol) + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi umum + liabilitas operasi lain engine (liabilitas kontrak, K-119a, + saldo uang muka kontrak, K-119, + provisi pemeliharaan, K-119b, + provisi kerugian kontrak, K-119c, semua kontrak; plant nol). Saldo PPN atau PPh yang lebih bayar masuk sebagai angka negatif.

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-142: pendapatan neto plant semua kanal + pendapatan kontrak − penjualan internal)
- − Beban pokok penjualan (K-142: beban pokok plant K-37 + beban pokok kontrak K-137 − penjualan internal)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset, input lain-lain, dikurangi beban provisi
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman + bunga sewa − pendapatan bunga − laba selisih kurs
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101 Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap + penyusutan aset hak guna + amortisasi aset lain engine (nol), yaitu **seluruh** penyusutan yang terjadi bulan itu, termasuk bagian yang masih melekat di persediaan. EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap + aset dalam penyelesaian + aset hak guna + aset tetap engine (nol) + saldo pajak tangguhan neto (**bertanda**, K-85; saldo negatif mengurangi jumlah aset) + kas dibatasi dan nilai wajar derivatif (nol, K-68).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset
  - − kenaikan aset modal kerja (K-95, termasuk persediaan plant dan material kontrak, piutang neto, aset kontrak, piutang retensi, dan biaya dibayar di muka)
  - \+ kenaikan liabilitas modal kerja (K-96, termasuk liabilitas kontrak, uang muka kontrak, provisi pemeliharaan, provisi kerugian kontrak, dan perubahan saldo PPN dan utang PPh bertanda)
  - \+ penyesuaian pengukuran kembali imbalan kerja (pos nonkas yang ikut mengubah liabilitas imbalan kerja)
  - − laba selisih kurs nonkas
  - − perubahan nilai wajar derivatif di laba rugi + kas derivatif

  Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal), uang muka kontrak yang diterima, biaya perbaikan, dan pembayaran biaya dibayar di muka berada di operasi.
- **Investasi** = hasil pelepasan aset tetap − belanja modal (tanpa PPN).
- **Pendanaan sebelum revolver** = pencairan pinjaman − angsuran − porsi pokok sewa + setoran modal − dividen.
- **Pendanaan** = pendanaan sebelum revolver + penarikan (pelunasan) revolver.
- **Arus kas bersih** = operasi + investasi + pendanaan.
- **Kas akhir** = kas awal + arus kas bersih (+ efek kurs atas kas, langsung ke kas).

**K-104 Pos memo.**
- PPh badan tahun berjalan = angka kumulatif di K-83.
- Dasar pembelian non-bahan kena PPN = angka di K-81.
- Saldo PPN = saldo bertanda di K-82 (positif kurang bayar, negatif lebih bayar).
- Utang PPh = saldo bertanda di K-84.

---

## O. Pos rincian, akun TB laba rugi, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan (bukan kumulatif, kecuali yang namanya kumulatif) menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan. Satuan `unit` berarti m3 untuk beton siap pakai dan unit elemen untuk precast.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.PRD47.VOL_DITERIMA | Volume beton siap pakai diterima pelanggan per produk di kanal ready mix (K-10) = m3 diminta × (1 − porsi tertolak); **sebelum** skenario volume dan **tidak** dikurangi reject batching (beton kembali dan ditolak di lokasi adalah reject produksi, K-21a). Pasangan lain nol. |
| L3.PRD47.PASOK_STRUKTUR | Unit precast struktur dipasok ke kontrak (K-10, K-141) = pemakaian elemen struktur kontrak ÷ (1 + skenario volume); **termasuk** elemen untuk VO dan untuk bagian yang dipasang subkon; **tidak** termasuk penjualan putus. |
| L2.E2.INPUT_STASIUN | Unit masuk per produk dan stasiun plant (K-21a) = volume produksi ÷ faktor hilir stasiun itu; nol untuk beton siap pakai di pencetakan dan curing; **tidak** sama dengan unit keluar stasiun. |
| L2.E2.VOL_PROD | Volume produksi unit bagus per produk (K-23) = jual semua kanal (termasuk pasokan) + target stok + unit dihapus − stok awal, minimal nol; **tidak** termasuk unit reject di stasiun. |
| L2.E2.UTIL_PENENTU | Utilisasi tertinggi di antara tiga stasiun plant (K-22), dari jam tersedia shift dasar; **tidak** memakai jam shift tambahan. |
| L2.E2.FAKTOR_SERAP | Faktor serap plant (K-31) = min(1; utilisasi penentu plant ÷ 0,75); **tidak** sama dengan faktor serap kontrak. |
| L2.E2.SHIFT_AKTIF | Jumlah shift tambahan dibuka per stasiun (K-22a), bilangan bulat dibulatkan ke atas, paling banyak sebesar cadangan; stasiun tanpa cadangan nol. |
| L2.E2.BIAYA_SHIFT | Biaya shift tambahan per stasiun (K-22a) = shift dibuka × biaya per shift × indeks upah × (1 + skenario upah); **tidak** termasuk upah harian dan borongan plant. |
| L2.E2.SHIFT_PRODUK | Biaya shift plant yang dibebankan ke produk (K-33 butir 2), menurut porsi jam mesin produk di stasiun yang membuka shift; **tidak** dibagi menurut jam orang, dan tidak termasuk bagian 30% biaya shift yang dipikul kontrak lewat K-133. |
| L2.E2.PDPT_NETO | Pendapatan neto plant per produk dan kanal (K-14) = kotor − potongan − klaim − retur, **termasuk** kanal pasokan pada harga transfer; **tidak** dikurangi eliminasi internal. |
| L3.PRD47.KIRIM_TOTAL | Biaya kirim plant per kanal (K-18) = volume jual kanal × biaya kirim per unit kanal; kanal pasokan nol; **tidak** termasuk pengiriman lapis umum (K-40, nol) dan tidak diindeks. |
| L2.E2.BELI_RP | Nilai pembelian bahan plant per bahan (K-26) = satuan dibeli × harga beli × (1 + skenario bahan), tanpa PPN; **tidak** dikurangi penjualan internal (pengurangan itu di lapis umum, K-142) dan tidak memuat pembelian elemen kontrak. |
| L2.E2.HARGA_RATA | Harga rata-rata tertimbang bahan plant bulan itu (K-27) = (saldo awal Rp + pembelian Rp) ÷ (stok awal + pembelian satuan); **tidak** sama dengan harga beli bulan itu. |
| L2.E2.UPAH_VARIABEL | Upah harian dan borongan plant (K-33 butir 1, jumlah atas produk): jam orang pencetakan × tarif jam + unit keluar batching × 8.000 + unit keluar curing × 25.000, × indeks upah; **tidak** termasuk biaya shift tambahan dan tidak termasuk upah harian kontrak. |
| L2.E2.IF_UPAH_VARIABEL | Upah harian plant yang dikirim ke lapis umum (K-38) = upah harian dan borongan plant + biaya shift plant semua stasiun; **tidak** termasuk upah harian kontrak (K-128) dan bukan bagian plant atas biaya SDM. |
| L2.E2.UPAH_PRODUK | Upah langsung per produk plant (K-33) = butir 1 + butir 2 + butir 3; jumlah atas produk = biaya SDM LANGSUNG × 0,7, **termasuk** 70% upah harian kontrak lewat butir 3. |
| L2.E2.ENERGI | Energi proses per produk plant (K-28), dari unit **keluar** stasiun, diindeks inflasi; **tidak** termasuk pool listrik plant umum dan bagian mengikuti kegiatannya. |
| L2.E2.POOL_LISTRIK_GERAK | Bagian mengikuti kegiatan pool listrik plant umum (K-29a) = 25.000 × jumlah jam mesin semua produk × indeks inflasi; **tidak** termasuk bagian dasar 45 juta. |
| L2.E2.IDLE | Beban kapasitas menganggur plant (K-31) = bagian tetap pool plant yang tidak terserap (ditambah pool tanpa basis); **tidak** termasuk beban kapasitas menganggur kontrak. |
| L2.E2.OVH_PRODUK | Overhead per produk plant (K-32) = alokasi sepuluh pool (variabel + tetap terserap) + bagian mengikuti kegiatan; **tidak** termasuk energi proses, upah langsung, dan beban kapasitas menganggur. |
| L2.E2.HPP_UNIT | Biaya rata-rata per unit barang jadi plant (K-35) = (saldo barang jadi awal + biaya selesai) ÷ (stok awal + produksi); sama dengan harga transfer elemen (K-141); **tidak** termasuk beban kapasitas menganggur. |
| L2.E2.HPP | Beban pokok per produk plant (K-35) = volume jual **semua kanal termasuk pasokan** × biaya per unit; **tidak** dikurangi eliminasi dan tidak termasuk afkir. |
| L2.E2.SALDO_JADI | Saldo barang jadi plant akhir bulan per produk (K-35) = saldo awal + biaya selesai − beban pokok − afkir; **tidak** termasuk barang dalam proses. |
| L2.E2.IF_PDPT_INTERNAL | Penjualan internal plant (K-142) = pendapatan neto kanal pasokan × porsi internal (1); **tidak** termasuk penjualan putus precast. |
| L2.E7.RAP_TOTAL | RAP per kontrak (K-110) = anggaran biaya langsung ketiga item (elemen dinilai pada biaya per unit plant bulan itu) + anggaran overhead lapangan; **tidak** termasuk VO dan tidak memakai harga beli material. |
| L2.E7.NILAI_KONTRAK_AWAL | Nilai kontrak awal per kontrak (K-111): gedung nilai langsung bulan itu; infrastruktur Januari dan Februari = RAP bulan itu ÷ (1 − markup) × (1 − potongan negosiasi), Maret = nilai Februari (terkunci sejak bulan tanda tangan, **bukan** dihitung ulang dari RAP Maret); **tidak** termasuk VO sah. |
| L2.E7.NILAI_VO_SAH | Nilai VO sah bulan itu per kontrak (K-112) = volume VO × harga kontrak per satuan item bulan itu × porsi sah; **bukan** kumulatif. |
| L2.E7.PROGRES_KUM | Progres fisik kumulatif per kontrak (K-113) = nilai terpasang kumulatif ÷ anggaran biaya langsung termasuk VO; **tidak** sama dengan persentase penyelesaian berbasis biaya. |
| L2.E7.EAC | Estimasi biaya sampai selesai per kontrak (K-114) = biaya kumulatif + sisa biaya langsung × (1 + kenaikan sisa) + sisa overhead lapangan; **tidak** termasuk beban pemeliharaan, kerugian kontrak, material usang, dan beban kapasitas menganggur. |
| L2.E7.POC_KUM | Persentase penyelesaian kumulatif per kontrak (K-114) = min(1; biaya kumulatif ÷ EAC); nol bila EAC nol. |
| L2.E7.PDPT_POC | Pendapatan bulan itu per kontrak (K-115) = nilai kontrak efektif × persentase penyelesaian − pendapatan kumulatif bulan lalu; **bukan** termin. |
| L2.E7.POTONG_UM | Pelunasan uang muka dari termin per kontrak (K-119) = min(saldo uang muka bulan lalu + uang muka diterima; termin bruto × porsi uang muka); **tidak** sama dengan uang muka diterima. |
| L2.E7.TAGIH_PIUTANG | Dasar piutang per kontrak (K-119) = termin bruto − pelunasan uang muka − retensi ditahan + retensi ditagih; **tanpa** PPN dan **bukan** pendapatan. |
| L2.E7.ASET_KONTRAK | Aset kontrak per kontrak (K-119a) = posisi neto (lalu + pendapatan − termin bruto) bila positif; **tidak** termasuk piutang retensi dan saldo uang muka. |
| L2.E7.BELI_RP | Nilai material diterima kontrak per material (K-121) = jumlah diterima × harga beli isian; untuk elemen = pemakaian × harga beli isian; **tidak** termasuk subkon dan sewa alat. |
| L2.E7.UPAH_VARIABEL | Upah harian dan borongan kontrak (K-128) = jam orang item JAM × tarif jam + volume dikerjakan sendiri item BORONG × 60.000, × indeks upah; **tidak** termasuk biaya shift plant dan tidak dikurangi bagian subkon dua kali. |
| L2.E7.UPAH_PROYEK | Upah langsung per kontrak (K-133) = biaya SDM LANGSUNG × 0,3 × porsi jam orang kontrak; **termasuk** 30% upah harian dan biaya shift plant; **tidak** ditelusuri dari upah harian kontrak itu sendiri. |
| L2.E7.IDLE | Beban kapasitas menganggur kontrak (K-131) = bagian tetap pool kontrak yang tidak terserap (ditambah pool tanpa basis, dan ditambah 30% biaya SDM LANGSUNG bila tidak ada jam orang di semua kontrak; keduanya nol di sini); **tidak** termasuk beban kapasitas menganggur plant dan bukan biaya kontrak. |
| L2.E7.BIAYA_KONTRAK | Biaya kontrak bulan itu per kontrak (K-134) = material + upah langsung + subkon dan sewa + overhead lapangan + mobilisasi dan demobilisasi; **tidak** termasuk beban pemeliharaan, kerugian kontrak, material usang, dan beban kapasitas menganggur. |

### O.2 Isi akun TB laba rugi

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. TB dicatat **menurut sifat** dan **sebelum** eliminasi: penjualan internal ada di akun penjualan, beban pokok unit pasokan ada di akun beban pokok plant, dan material elemen ada di akun bahan kontrak; tidak ada akun eliminasi yang terisi. Biaya pabrik dan lapangan dicatat penuh di akun SDM, penyusutan, overhead, dan energi. Bagian yang dibebankan ke produk plant masuk persediaan lalu keluar lewat HPP dan AFKIR; bagian itu dikeluarkan lewat kredit di akun BIAYA_DISERAP pada bulan produksinya, jadi tidak terhitung dua kali. Upah dan overhead yang dibebankan ke kontrak hanya ada di akun sifatnya, tanpa akun lawan.

**Hubungan kontrol TB**, tiap akhir bulan: (1) jumlah semua akun neraca = 0; (2) jumlah semua akun laba rugi = − laba bersih kumulatif sejak Januari (K-100) + saldo akun IDLE. IDLE satu-satunya akun reklasifikasi tanpa lawan di paket ini: isinya overhead tetap yang sudah tercatat di akun SDM, penyusutan, dan pool. Tanpa akun IDLE, jumlah akun laba rugi tepat sama dengan − laba bersih kumulatif.

| Akun | Engine atau lapis | Isi (arus bulanan yang dijumlah) |
|---|---|---|
| PENJUALAN | plant | pendapatan kotor semua produk dan ketiga kanal (K-10, K-10a), **termasuk** kanal pasokan; kredit |
| POTONGAN, KLAIM | plant | K-11, K-12; debit |
| RETUR, PDPT_SAMPINGAN | plant | nol (K-13, K-15) |
| PDPT_KONSTRUKSI | kontrak | pendapatan menurut progres kedua kontrak (K-115); kredit |
| HPP | plant | beban pokok per produk (K-35), termasuk unit pasokan, sebelum eliminasi |
| BIAYA_DISERAP | plant | pengurang beban, **kredit (ditulis negatif)**: − jumlah keempat produk dari upah langsung (K-33, termasuk upah harian, borongan, dan biaya shift plant) + energi proses (K-28) + overhead per produk (K-32, termasuk bagian mengikuti kegiatan), yaitu biaya konversi K-34. **Tanpa** biaya bahan, beban kapasitas menganggur (K-31), biaya kirim, dan semua biaya kontrak. Nilainya menurut **produksi** bulan itu, bukan penjualan, dan sebelum perubahan barang dalam proses. Selisihnya dengan bagian konversi di HPP dan AFKIR adalah bagian konversi dalam perubahan saldo barang dalam proses dan barang jadi |
| AFKIR | plant | afkir barang jadi dihapus (K-35) |
| IDLE | plant + kontrak | beban kapasitas menganggur plant (K-31) + kontrak (K-131); debit; reklasifikasi tanpa akun lawan |
| BEBAN_NRV | kontrak (+ plant nol) | beban penurunan nilai material usang (K-123) |
| VARIANS, VARIANS_KONTRAK | plant, kontrak | nol pada bulan BP |
| ENERGI | plant | energi proses (K-28) |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | plant | pool 4, 5, 6 plant: bagian dasar + bagian mengikuti kegiatan |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | plant | pool 7 sampai 10 plant |
| OVH_LAP_KANTOR_LAP, OVH_LAP_UTIL_LAP, OVH_LAP_PEML_ALAT, OVH_LAP_KESELAMATAN, OVH_LAP_ASURANSI_CAR, OVH_LAP_PENGAMANAN, OVH_LAP_UJI_MUTU | kontrak | pool 4 sampai 10 kontrak; pool 5, 6, 10 termasuk bagian mengikuti kegiatan |
| HPP_BAHAN_KONTRAK | kontrak | biaya material terpasang semua kontrak (K-122), termasuk elemen |
| HPP_SUBKON_KONTRAK, HPP_SEWA_ALAT_KONTRAK | kontrak | K-124, sewa alat K-125 |
| K7_HPP_MOBIL_DEMOB | kontrak | K-126 |
| HPP_PEMELIHARAAN | kontrak | beban pemeliharaan (K-119b) |
| HPP_OVH_TUNDA, HPP_RUGI_KONTRAK | kontrak | nol di masukan ini |
| KAPITALISASI_BIAYA | plant + kontrak | pengurang beban (kredit): biaya SDM TIDAK_LANGSUNG dan STAF_PABRIK, bagian plant (0,7) dan bagian kontrak (0,3), masing-masing × porsi kapitalisasi pengembangan engine itu; nol di masukan ini karena porsi kapitalisasi kedua engine kosong (K-17, K-117) |
| JUAL_KHUSUS | plant + kontrak | biaya kirim plant (K-18) + beban tender dan jaminan (K-118) |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | lapis umum | kelima kelompok, sebelum dibagi ke engine (K-51 sampai K-55) |
| UPAH_HARIAN | lapis umum, dari kedua engine | upah harian plant + biaya shift plant + upah harian kontrak (K-52) |
| IMBALAN | lapis umum | K-57 |
| KIRIM | lapis umum | nol (K-40) |
| KOMISI, PROMOSI, LISTING, CKPN_BEBAN | lapis umum | K-41, K-42, K-43, beban kerugian piutang K-90 |
| GA_SEWA_KANTOR, GA_UTIL_KANTOR, GA_KOMUNIKASI, GA_ATK, GA_PERJALANAN, GA_PROFESIONAL, GA_IZIN, GA_TI, GA_BANK | lapis umum | beban umum tunai yang diisi (K-45), kedua departemen; lima akun GA lain nol |
| JASA_MANAJEMEN | lapis umum | alokasi biaya bersama entitas lain (K-45) |
| AMORT_PREPAID | lapis umum | K-65 |
| PENY, PENY_ROU | lapis umum | penyusutan register dan aset hak guna, semua tujuan (K-62, K-64), sebelum dibagi ke engine |
| BUNGA_BANK, BUNGA_SEWA, PDPT_BUNGA | lapis umum | K-70, K-71, K-64, K-100 |
| LAIN_LAIN, LABA_JUAL_ASET, PROVISI_BEBAN | lapis umum | K-100 (Februari), K-63 (Maret), K-67 (Januari) |
| PAJAK_KINI, PAJAK_TANGGUHAN | lapis umum | K-83, K-85 |
| PPH_FINAL, SELISIH_KURS, DERIVATIF_LR | lapis umum | nol |
| akun blok tidak hidup (K18_\*, K20_\*, K3_\*) | plant | nol (K-17) |

Upah langsung per kontrak, overhead lapangan per kontrak, upah langsung dan overhead per produk tidak punya akun sendiri (sudah tercatat menurut sifat di akun SDM, penyusutan, dan pool); untuk produk plant, jumlahnya ikut di BIAYA_DISERAP.

### O.3 Pos memo yang tidak memengaruhi laporan

Pos berikut adalah memo, rasio, cek, atau penjumlah ulang. Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo plant:** kapasitas unit per bulan dengan dan tanpa shift tambahan; jam orang tersedia dengan dan tanpa operator shift tambahan; kebutuhan operator per stasiun = operator per lini × lini × (shift dasar + shift dibuka); stasiun penentu; unit keluar stasiun; harga neto per unit, laba kotor dan margin per unit; bagian variabel beban pokok dan overhead variabel per produk (bagian variabel beban pokok membagi dengan volume produksi, tidak dijaga); cek kapasitas unit, mesin, dan jam orang; cek alokasi habis; cek upah utuh; cek mutasi bahan dan barang jadi.

**Memo kontrak:** margin rencana; RAB; harga kontrak per item; buku pesanan dan kontrak baru (untuk infrastruktur, sejak bulan tanda tangan buku pesanan = nilai kontrak efektif − pendapatan kumulatif, karena nilai kontraknya terkunci; di Januari buku pesanannya nol); penanda kontrak sudah berlaku (K-111; bukan memo murni, karena menentukan kunci nilai kontrak); nilai VO dan VO sah kumulatif; porsi kurva kumulatif dan ceknya; volume dan jam per sumber daya, jam milik sendiri, utilisasi, sumber daya penentu, cek kapasitas; kebutuhan tenaga lapangan dan cek jam orang; biaya per item; margin per kontrak; termin kumulatif dan ceknya; selisih harga beli material terhadap harga acuan; bagian variabel beban pokok dan overhead variabel per kontrak; cek alokasi dan cek mutasi material.

**Memo lapis khusus:** utilisasi plant penentu; bahan standar dan varian bahan per unit; overhead per unit; beban pokok dan margin per unit terjual (jumlah keempat produk, termasuk kanal pasokan); porsi mutu tinggi dalam volume terjual; pendapatan precast dan kontrak (penjualan putus precast + pendapatan kontrak); beban bahan baku terpakai plant; beban reject (= afkir plant); persediaan plant; aset kontrak precast; cek unit keluar plant lawan unit masuk kontrak per elemen (nol); cek penjualan internal plant lawan pembelian elemen kontrak (nol bila harga beli isian sama dengan biaya per unit plant).

**Memo lapis umum:** analisis kontribusi; cek jumlah orang (jumlah orang LANGSUNG + pekerja harian kedua engine lawan kebutuhan operator plant + kebutuhan tenaga lapangan kontrak); cek biaya bersama (nol bila porsi 0,7 + 0,3 = 1).

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai (cek pembanding lapis khusus tidak dijaga status bulan, jadi nilainya tidak nol di bulan BP; abaikan):
- plant: pemakaian bahan dan biaya produksi menurut buku besar dan kartu biaya, pemakaian provisi garansi menurut buku besar;
- kontrak: aset dan liabilitas kontrak, pendapatan, dan pemakaian material menurut buku besar; biaya menurut buku besar dan kartu biaya proyek;
- lapis khusus: pemakaian bahan menurut opname, volume batching menurut tiket batch, volume menurut tiket kirim, unit dicetak menurut lembar cor.

Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L2.E2.PAKAI_GL, L2.E2.GARANSI_PAKAI_GL, L2.E2.COGM_GL, L2.E2.COGM_KARTU, L2.E7.ASET_KONTRAK_GL, L2.E7.LIAB_KONTRAK_GL, L2.E7.PDPT_GL, L2.E7.PAKAI_GL, L3.PRD47.PAKAI_OPNAME, L3.PRD47.M3_BATCH_TIKET, L3.PRD47.TIKET_KIRIM, L3.PRD47.UNIT_LEMBAR_COR.
Saldo awal memo: L2.E7.BUKU_PESANAN (juga penentu kontrak berlaku, K-111), L2.E7.TERMIN_KUM, L2.E7.KURVA_S_KUM.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota). Lingkup `E2` dan `E7` mengisi dimensi engine itu dan menggantikan daftar di catatan baris DIMENSI lapis khusus.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kanal `c` | L1 | `penjualan ready mix`, `penjualan precast putus`, `pasokan ke kontrak precast`, `pemilik swasta`, `pemilik pemerintah` | K-140; nama sama dengan lingkup engine |
| produk `p` | E2 | `beton siap pakai mutu rendah`, `beton siap pakai mutu tinggi` (m3), `precast struktur`, `precast pelat dan dinding` (unit) | K-10 |
| kanal `c` | E2 | `penjualan ready mix`, `penjualan precast putus`, `pasokan ke kontrak precast` | K-10, K-142 |
| stasiun `s` | E2 | `batching`, `pencetakan precast`, `curing dan finishing` (**berurutan** hulu ke hilir); atribut basis upah `BORONG`, `JAM`, `BORONG` | K-20, K-21a, K-33 |
| bahan `m` | E2 | `semen`, `agregat`, `admixture dan air`, `besi tulangan` | K-24 sampai K-27 |
| energi `j` | E2 | `listrik plant`, `solar plant` | K-28 |
| pool `g` | E2 | `SDM tidak langsung plant`, `staf plant`, `penyusutan plant`, `listrik plant umum`, `air dan utilitas plant`, `pemeliharaan mesin plant`, `pemeliharaan bangunan plant`, `rumah tangga plant`, `mutu dan laboratorium`, `asuransi plant` (**berurutan** seperti tabel K-29) | K-29, K-30 |
| kontrak `r` | E7 | `kontrak precast gedung`, `kontrak precast infrastruktur` | B.2 |
| item `i` | E7 | `ereksi struktur`, `ereksi pelat dan dinding`, `sambungan dan grouting`; atribut basis upah `JAM`, `BORONG`, `JAM` | K-110, K-128 |
| kelas pemilik `c` | E7 | `pemilik swasta`, `pemilik pemerintah` | K-116 |
| material `m` | E7 | `elemen struktur`, `elemen pelat dan dinding`, `grout dan bahan sambung` | K-120 sampai K-123 |
| sumber daya `s` | E7 | `crane ereksi`, `trailer angkut`, `regu ereksi` | K-125 |
| pool `g` | E7 | `sdm tidak langsung lapangan`, `staf proyek`, `penyusutan alat`, `kantor lapangan`, `utilitas lapangan`, `pemeliharaan alat`, `keselamatan kerja`, `asuransi konstruksi`, `pengamanan lokasi`, `uji mutu lapangan` (**berurutan** seperti tabel K-129) | K-129, K-130 |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan`, `SDM dan umum` | K-45 |
| aset `a` | L1 | `batching plant dan cetakan`, `truk mixer dan pompa`, `crane ereksi baru` (belanja Januari dan Februari, siap pakai Februari), `kendaraan operasional lapangan` (sudah habis disusutkan, dilepas Maret) dengan atribut `L1.11.TUJUAN=PABRIK`; `kendaraan pemasaran` (`JUAL`); `peralatan kantor` (`UMUM`) | K-60 sampai K-63 |
| sewa `l` | L1 | `lahan yard sewaan`, atribut `L1.12.TUJUAN_SEWA=PABRIK`, mulai Februari | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E2.PRODUK, L2.E2.KANAL, L2.E2.STASIUN, L2.E2.BAHAN, L2.E2.JENIS_ENERGI, L2.E2.POOL, L2.E7.PROYEK, L2.E7.ITEM, L2.E7.KANAL, L2.E7.BAHAN, L2.E7.SUMBER, L2.E7.POOL (lewat `anggota.csv` lingkup engine); L3.PRD47.PRODUK, L3.PRD47.KANAL_PLANT, L3.PRD47.STASIUN, L3.PRD47.BAHAN_PLANT, L3.PRD47.ENERGI, L3.PRD47.KONTRAK, L3.PRD47.ITEM, L3.PRD47.PEMILIK, L3.PRD47.BAHAN_PASANG (catatannya diganti `anggota.csv`); L3.PRD47.ALIRAN hanya uraian teks, tanpa anggota.
Input (daftar anggota lapis umum): L1.1.PERIODE (dari `periode.csv`), L1.9.KELOMPOK, L1.10.TUJUAN, L1.10.DEPT, L1.11.ASET, L1.12.SEWA, L1.12.FASILITAS. L1.16.MAP_GL dan L1.18.ENTITAS tidak punya anggota.

Hal yang berlaku untuk tabel di atas:
- Nama yang dirujuk langsung oleh lapis khusus dan wajib persis: kanal plant `penjualan ready mix`, `penjualan precast putus`, `pasokan ke kontrak precast`; produk `precast struktur`, `precast pelat dan dinding`; stasiun `batching`, `pencetakan precast`, `curing dan finishing`; material kontrak `elemen struktur`, `elemen pelat dan dinding`, `grout dan bahan sambung`.
- Basis upah plant ditulis sebagai atribut `L2.E2.BASIS_UPAH` anggota stasiun **dan** sebagai isian L3.PRD47.BASIS_UPAH; basis upah kontrak sebagai atribut `L2.E7.BASIS_UPAH` anggota item **dan** isian L2.E7.BASIS_UPAH. Nilainya sama dan ditulis persis `JAM`, `BORONG`, atau `BULANAN`.
- Penanda rute L2.E2.TIDAK_LEWAT berisi teks persis `YA` di empat sel (dua beton siap pakai × pencetakan precast dan curing dan finishing). Sel tanpa penanda berarti stasiun dilewati.
- Kelas pemilik tiap kontrak diisi di `isian.csv` (L2.E7.PEMILIK, periode `*`) dengan nama kelas persis.
- Bulan tanda tangan dan serah terima akhir ditulis `YYYY-MM` (L3.PRD47.BULAN_TTD, L3.PRD47.BULAN_SERAH). Gedung `2026-06` (sebelum horizon, jadi tanpa uang muka di horizon) dan `2027-03`; infrastruktur `2027-02` dan `2027-12`.
- Isian teks lain: status `BP` (L1.1.STATUS); tujuan aset, tanggal perolehan, bulan siap, dan bulan lepas (`YYYY-MM`); mulai sewa; jenis fasilitas.
- Dimensi `g`, `m`, `s`, `c` dipakai kedua engine dengan daftar terpisah; huruf yang sama di dua engine berarti hal yang berbeda (stasiun plant lawan sumber daya kontrak; bahan plant lawan material kontrak; kanal plant lawan kelas pemilik).
- Isian berperiode menimpa isian `*` untuk bulan itu saja.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol atau sesuai aturan kebijakan). Pada masukan ini tidak ada pembagi dijaga yang bernilai nol pada pos laporan atau pos rinci. Jaga ini berlaku antara lain untuk:
- harga rata-rata bahan plant dan material kontrak, biaya per unit barang jadi (K-27, K-35, K-122). Elemen kontrak tanpa stok awal tetap punya penerimaan setiap bulan;
- utilisasi stasiun dan sumber daya bila jam tersedia nol; shift tambahan bila jam satu shift nol (K-22, K-22a, K-125);
- alokasi pool dan bagian mengikuti kegiatan kedua engine bila jumlah basisnya nol (K-29a, K-31, K-32, K-129a, K-131, K-132). Kontrak infrastruktur tidak punya basis apa pun di Januari, tetapi jumlah basis kedua kontrak tidak nol;
- pembagian biaya shift ke produk bila jam mesin stasiun nol (K-33 butir 2);
- upah langsung kontrak bila jam orang total kontrak nol (K-133; jumlahnya pindah ke beban menganggur, K-131);
- persentase penyelesaian bila EAC nol (K-114);
- volume pasokan bila (1 + skenario volume) nol (K-10);
- rasio memo lapis khusus, harga neto per unit, margin rencana, dan kebutuhan tenaga lapangan.

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan). Pada masukan ini semuanya tidak nol, dan hitung tangan memakainya apa adanya:
- plant: hasil kali (1 − reject) stasiun yang dilewati (K-21a); utilisasi kapasitas normal plant (K-31); jumlah jam orang semua produk plant (K-33 butir 3); jumlah biaya produksi (pembagi varians, K-36); volume produksi tiap produk (memo bagian variabel beban pokok);
- kontrak: (1 − markup) tiap kontrak (K-111); jumlah anggaran biaya langsung tiap kontrak (K-112); anggaran biaya langsung termasuk VO tiap kontrak (K-113), juga kontrak infrastruktur di Januari sebelum mulai; utilisasi kapasitas normal kontrak (K-131);
- lapis umum: hari kalender (dari `periode.csv`); umur aset dan masa sewa (K-62, K-64). Cicilan saldo pembuka biaya dibayar di muka dijaga: tanpa masa, cicilannya nol (K-65).
