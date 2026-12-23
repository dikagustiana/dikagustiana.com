# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-78 (utilitas gas dan air terpadu: instalasi pengolahan dan transmisi, jaringan ritel)

Paket: lapis 1 umum, dua engine dalam satu entitas, dan lapis khusus OPS-78.
- **E3 (instalasi):** penerimaan, pengolahan, transmisi, dan terminal; gas dan air olahan dijual ke jaringan ritel sendiri dengan harga sama dengan biaya, ditambah jasa transmisi dan terminal untuk pihak ketiga; aset kelolaan dan provisi pembongkaran.
- **E10 (ritel):** pelanggan gas dan air per golongan, abonemen dan tarif blok, kompensasi tarif, pipa sambung bundel, biaya sambung, prabayar sebagian, iuran badan pengatur, dan pool layanan jaringan.
Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ada dan tidak boleh diubah.

Dokumen ini menjelaskan cara templat **dimaksudkan** menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03. Kebijakan yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya; untuk nomor bertanda itu, jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus kedua engine dan OPS-78, dengan subjudul per engine dan aliran antar-engine di E.3 (K-240 sampai K-243). Kata "kanal" di lapis umum berarti salah satu dari lima kanal paket (K-240).

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, dan persen ditulis sebagai pecahan. Satuan volume:
- E3: m3 (gas, air, jasa transmisi, jasa lewat terminal, kapasitas tangki disewa), bahan dalam satuannya masing-masing;
- E10: pelanggan, m3 pemakaian, dan unit perangkat;
- jam untuk jam mesin, jam orang, jam tenaga layanan, dan jam sistem.

Volume, pelanggan, dan jam boleh pecahan. Tidak ada pembulatan di langkah antara, kecuali shift tambahan yang dibulatkan ke atas (K-22a): hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga jual, tarif, harga bahan, dan biaya per satuan adalah harga **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03 Nilai bulan berikut di bulan terakhir.** Beberapa target stok memakai arus bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral).

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur. Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan (mis. Minggu).
Input: L1.1.HARI_LIBUR.

**K-06† Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians produksi E3 (K-36), varians beban pokok E10 (K-236), dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah yang diisi di Januari sudah berlaku penuh di Januari. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), dasar pool tunai dan tarif pool E3 (K-29, K-29a), harga energi proses E3 (K-28), dasar pool tunai dan tarif pool E10 (K-231, K-232), dan biaya per tiket dukungan E10 (K-229).
- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian dan tarif borongan E3 (K-52), dan biaya per shift tambahan E3 (K-22a).
- Tidak diindeks (nilai nominal bulan itu):
  - E3: tarif jasa, harga transfer, harga bahan, tarif retribusi, pengeluaran aset kelolaan, deplesi, dan provisi;
  - E10: abonemen, tarif blok, kompensasi, harga perangkat ditagih dan harga jual berdiri sendiri, biaya sambung, komisi per pelanggan, harga beli dan biaya pasang perangkat, **harga biaya per pemakaian** (K-229), dan biaya pasokan per m3;
  - ongkos kirim, listing, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke:
- SKEN_VOL: volume jual E3 semua kanal, termasuk pasok ke jaringan ritel (K-10), pelanggan baru E10 (K-211), dan lisensi baru E10. Volume masuk jaringan E10 (K-229a) **tidak** ikut;
- SKEN_HARGA: harga dan tarif E3 (K-10; untuk kanal internal dihapus lagi oleh harga transfer, K-16), harga jual produk ikutan, abonemen dan tarif blok E10 (K-212, K-213), dan harga lisensi;
- SKEN_BAHAN: harga bahan E3 (K-26), harga beli dan biaya pasang perangkat E10 (K-228), dan harga biaya per pemakaian E10 (K-229);
- SKEN_ENERGI: harga energi proses E3 (K-28), pool listrik instalasi E3 bagian dasar dan bagian bertarif (K-29, K-29a), dan pool pusat data E10 bagian dasar dan bagian bertarif (K-231, K-232);
- SKEN_UPAH: dasar upah bulanan, tarif jam harian, tarif borongan, dan biaya shift tambahan (K-51, K-52, K-22a).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Harga USD (gas dari pemasok di E3, K-26; meter di E10, K-228) dikonversi dengan kurs bulan itu. Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada skenario dasar seluruhnya kosong.
Input: L1.1.KURS, L3.OPS78.HARGA_USD_E3 (mengisi L2.E3.HARGA_USD), L3.OPS78.HARGA_USD_E10 (mengisi L2.E10.HARGA_USD), L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

## B. Kanal, volume, dan pendapatan

Paket ini memakai dua engine dalam satu entitas utilitas gas dan air:
- **Engine instalasi (E3)**, pengolahan dan transmisi: gas dan air olahan, ditambah jasa transmisi dan terminal untuk pihak ketiga. Kanal miliknya `distribusi ritel sendiri`, `pengguna transmisi pihak ketiga`, dan `penyewa terminal pihak ketiga`. Nomor kebijakannya K-10 sampai K-37.
- **Engine ritel (E10)**, pelanggan jaringan: abonemen dan tarif blok per golongan pelanggan. Kanal miliknya `ritel gas` dan `ritel air`. Nomor kebijakannya K-210 sampai K-237.

Seluruh gas dan air olahan E3 dijual ke jaringan ritel sendiri (E10) dengan harga sama dengan biaya per unit, lalu dieliminasi. Aliran antar-engine (penjualan internal, biaya bersama, eliminasi, dan lingkup kanal) ada di K-240 sampai K-243. Lapis umum memakai kelima kanal sekaligus (K-240). Kalimat "per kanal" di bagian engine hanya berlaku untuk kanal milik engine itu; kanal milik engine lain bernilai nol di engine ini karena isiannya kosong.

### B.1 Engine instalasi (E3)

Satuan volume E3 adalah **m3**. Untuk jasa sewa tangki, satu unit adalah satu m3 kapasitas tangki yang disewa selama sebulan; untuk jasa transmisi kapasitas dipesan, satu unit adalah satu m3 kapasitas yang dipesan untuk bulan itu. Objek biaya E3 adalah **produk** `p` (enam anggota, bagian P).

**K-10 Volume jual dan pendapatan kotor E3.** Per produk dan kanal:
- Volume jual = volume isian × (1 + skenario volume).
- Harga setelah skenario = harga isian × (1 + skenario harga). Harga tidak diindeks.
- Pendapatan kotor = volume jual × harga setelah skenario. Pendapatan diakui pada bulan gas atau air diserahkan dan pada bulan jasa diberikan. Tidak ada kontrak menurut progres, pendapatan diterima di muka, atau konsinyasi di E3.

Isian volume dan harga datang dari lapis khusus, per pasangan produk dan kanal:
- gas bumi olahan dan air bersih olahan di kanal `distribusi ritel sendiri`: volume = rencana pasok gas atau air ke jaringan ritel sendiri; harga = harga transfer (K-16);
- jasa transmisi gas per volume dan jasa transmisi gas kapasitas dipesan di kanal `pengguna transmisi pihak ketiga`: volume dan tarif jasa transmisi. Kapasitas dipesan ditagih penuh walaupun volume yang benar-benar diangkut lebih kecil;
- jasa sewa tangki dan jasa lewat terminal di kanal `penyewa terminal pihak ketiga`: volume dan tarif jasa terminal.

Pasangan lain kosong.
Input: L3.OPS78.PASOK_RITEL_GAS, L3.OPS78.PASOK_RITEL_AIR, L3.OPS78.VOL_TRANSMISI, L3.OPS78.VOL_TERMINAL (semuanya mengisi L2.E3.VOL_JUAL), L3.OPS78.TARIF_TRANSMISI, L3.OPS78.TARIF_TERMINAL (mengisi L2.E3.HARGA). Jangan mengisi L2.E3.VOL_JUAL dan L2.E3.HARGA.

**K-11 Potongan dagang.** Potongan = pendapatan kotor × persen potongan pasangan produk dan kanal itu. Di masukan ini hanya jasa transmisi gas per volume yang diberi potongan. Potongan mengurangi pendapatan, dasar piutang, dan dasar PPN.
Input: L3.OPS78.DISKON_PCT_E3 (mengisi L2.E3.DISKON_PCT; jangan mengisi L2.E3.DISKON_PCT).

**K-12 Klaim pelanggan.** Klaim = pendapatan kotor × persen klaim. Di masukan ini hanya jasa lewat terminal. Klaim mengurangi pendapatan pada bulan penjualan.
Input: L3.OPS78.KLAIM_PCT_E3 (mengisi L2.E3.KLAIM_PCT; jangan mengisi L2.E3.KLAIM_PCT).

**K-13 Retur.** Retur = (pendapatan kotor − potongan) × persen retur. Di masukan ini hanya jasa sewa tangki. Retur mengurangi pendapatan; tidak ada unit yang kembali ke persediaan dan tidak ada biaya penanganan retur. Beban pokok tetap dihitung dari volume jual penuh.
Input: L3.OPS78.RETUR_PCT_E3 (mengisi L2.E3.RETUR_PCT; jangan mengisi L2.E3.RETUR_PCT).

**K-14 Pendapatan neto E3.** Per produk dan kanal = kotor − potongan − klaim − retur. Pendapatan neto per kanal E3 = jumlah atas produk. Angka per kanal ini, **sebelum** eliminasi, dipakai sebagai dasar komisi lapis umum (K-41) dan dasar penjualan internal (K-242). Dasar piutang dan dasar PPN keluaran per kanal E3 = pendapatan neto kanal × (1 − porsi penjualan internal kanal itu); untuk kanal `distribusi ritel sendiri` porsinya 1, jadi dasarnya nol.

**K-15 Produk ikutan (tidak hidup).** Rumus blok ini:
- produk ikutan terbentuk di suatu tahap = unit masuk tahap itu × koefisien produk ikutan;
- nilai realisasi neto per unit = harga jual ikutan × (1 + skenario harga) × (1 − persen biaya olah dan jual); nilai ini masuk persediaan ikutan dan mengurangi biaya produksi produk asalnya;
- unit terjual = stok awal + terbentuk − target stok (target = terbentuk bulan berikut × hari stok ikutan ÷ hari kalender), minimal nol;
- nilai rata-rata = (saldo Rp awal + nilai masuk) ÷ (stok awal + terbentuk); bila penyebutnya nol, nilai rata-rata nol;
- pendapatan ikutan = unit terjual × harga ikutan × (1 + skenario harga), tunai dan kena PPN penuh; beban olah dan jual = pendapatan ikutan × persen biaya olah, di beban penjualan.

Di masukan ini satu-satunya anggota ikutan tidak dipakai, koefisiennya kosong, dan stok awalnya nol, sehingga semua angka ikutan nol.
Input: L2.E3.KOEF_IKUTAN, L2.E3.HARGA_IKUTAN, L2.E3.BIAYA_IKUTAN_PCT, L2.E3.DIO_IKUTAN (diisi 0).
Saldo awal: L2.E3.STOK_IKUTAN_UNIT, L2.E3.SALDO_IKUTAN (nol).

**K-16 Kanal internal dan harga transfer.** Kanal `distribusi ritel sendiri` adalah penyerahan gas dan air olahan ke jaringan ritel sendiri (E10).
- Harga transfer per m3 = biaya rata-rata per unit barang jadi produk itu bulan itu (K-35) ÷ (1 + skenario harga). Pembagi ini menghapus pengali skenario harga di K-10, sehingga harga setelah skenario tepat sama dengan biaya rata-rata per unit. Bila (1 + skenario harga) nol, harga transfer nol.
- Akibatnya pendapatan kanal ini sama dengan beban pokok produk gas dan air (K-35) setiap bulan, karena kedua produk hanya dijual di kanal ini.
- Porsi penjualan internal kanal ini = 1 (rumus lapis khusus). Seluruh pendapatannya dieliminasi (K-242), tidak menimbulkan piutang, dan tidak dikenai PPN keluaran.

Harga transfer gas dan air serta porsi internal kanal ini adalah **rumus lapis khusus**, bukan isian: jangan mengisi L2.E3.HARGA untuk kanal `distribusi ritel sendiri`, dan jangan mengisi L2.E3.PORSI_INTERNAL.

**K-17 Blok E3 yang tidak hidup.** Blok berikut netral karena isiannya kosong:
- kontrak menurut progres (pendapatan progres, aset dan liabilitas kontrak);
- cukai dan pajak rokok, pita, penundaan dan jaminannya, PPN atas harga jual eceran;
- cadangan penurunan nilai barang jadi (kosong berarti tanpa cadangan);
- kemasan beredar dan jaminannya;
- penghapusan barang jadi; beban penjualan khusus E3;
- tarif borongan (tidak ada tahap berbasis BORONG, K-52);
- hak ambil-atau-bayar bahan (pembayaran kepada pemasok atas bahan yang belum diambil).

Bila hak ambil-atau-bayar bahan diisi: saldo hak = saldo bulan lalu + pembayaran − pemakaian − bagian yang hangus, dan disajikan sebagai aset operasi lain engine (K-95), bukan aset tetap. Pemakaian dan bagian yang hangus masuk beban pokok E3 (K-37), tetapi bukan penyusutan atau deplesi (K-101). Pembayarannya arus kas operasi dan masuk dasar PPN masukan bulan itu (K-81) tanpa menimbulkan utang. Hitungan ambil-atau-bayar pasokan di lapis khusus tetap memo (O.3) dan tidak mengisi blok ini.

Input: L2.E3.NILAI_KONTRAK, L2.E3.PCT_SELESAI, L2.E3.PUNGUT_TARIF, L2.E3.PUNGUT_PAJAK_PCT, L2.E3.PUNGUT_PORSI_KELUAR, L2.E3.PUNGUT_RUSAK_PCT, L2.E3.PUNGUT_DIO_PITA, L2.E3.PUNGUT_TUNDA_PCT, L2.E3.PUNGUT_HARI_TUNDA, L2.E3.PUNGUT_JAMINAN_PCT, L2.E3.PUNGUT_REFUND_PCT, L2.E3.PPN_HT_HJE, L2.E3.PPN_HT_TARIF, L3.OPS78.CAD_NRV_UNIT_E3 (mengisi L2.E3.CAD_NRV_UNIT), L2.E3.KEM_HARGA, L2.E3.KEM_BELI, L2.E3.KEM_KELUAR, L2.E3.KEM_KEMBALI_PCT, L2.E3.KEM_HILANG_PCT, L2.E3.KEM_PUTARAN, L2.E3.KEM_JAMINAN_UNIT, L3.OPS78.PENGHAPUSAN_PCT_E3 (mengisi L2.E3.PENGHAPUSAN_PCT), L2.E3.BEBAN_JUAL_LAIN, L3.OPS78.TARIF_BORONG_E3 (mengisi L2.E3.TARIF_BORONG), L2.E3.TARIF_BORONG_PRODUK, L2.E3.BAYAR_HAK_BAHAN, L2.E3.PAKAI_HAK_BAHAN, L2.E3.HANGUS_HAK_BAHAN (semuanya kosong).
Saldo awal (nol): L2.E3.SALDO_HAK_BAHAN.

**K-17a Aset instalasi kelolaan engine dan provisi pembongkaran.** E3 mengelola satu kelompok aset tetap di luar register lapis umum (pipa intake dan katup) dan satu provisi pembongkaran pipa:
- Saldo aset kelolaan akhir = saldo bulan lalu + pengeluaran aset bulan itu − deplesi dan amortisasi bulan itu. Kedua angka diisi dalam rupiah dan tidak diindeks.
- Pengeluaran aset dibayar tunai di bulan itu, keluar di **arus kas investasi** (K-103), dan masuk dasar PPN masukan tanpa menimbulkan utang lain-lain (K-81).
- Deplesi dan amortisasi masuk beban pokok E3 (K-37) dan penyusutan total (K-101).
- Saldo provisi akhir = saldo bulan lalu + penambahan provisi + akresi − realisasi. Penambahan provisi masuk beban pokok E3 (K-37). Akresi masuk **beban keuangan** (K-100), bukan beban pokok. Realisasi adalah pengeluaran pembongkaran yang mengurangi saldo; kasnya keluar lewat perubahan liabilitas modal kerja (K-96).
- Saldo aset adalah aset tetap engine (K-102); saldo provisi adalah liabilitas operasi lain engine (K-96), bukan provisi umum lapis umum (K-67).

Input: L3.OPS78.CAPEX_ASET_LAIN_E3 (mengisi L2.E3.CAPEX_ASET_LAIN), L3.OPS78.DEPLESI_ASET_LAIN_E3 (mengisi L2.E3.DEPLESI_ASET_LAIN), L3.OPS78.BEBAN_PROVISI_E3 (mengisi L2.E3.BEBAN_PROVISI), L3.OPS78.AKRESI_LAIN_E3 (mengisi L2.E3.AKRESI_LAIN), L3.OPS78.REALISASI_PROVISI_E3 (mengisi L2.E3.REALISASI_PROVISI). Jangan mengisi kelima baris L2 itu.
Saldo awal: L2.E3.SALDO_ASET_LAIN, L2.E3.SALDO_PROVISI_LAIN.

**K-17b Retribusi air baku.** Retribusi pengambilan air baku = pemakaian air baku bulan itu (m3, K-24, sesudah proses ulang dan selisih pemakaian) × tarif retribusi per m3. Tarif tidak diindeks. Retribusi masuk beban pokok E3 (K-37) sebagai beban "royalti dan iuran". Ia tidak masuk biaya produksi produk, persediaan, dasar PPN masukan, akrual, atau utang lain-lain.
- Saldo utang retribusi = retribusi bulan itu × hari antara beban dan setoran ÷ hari kalender. Dihitung ulang setiap bulan dan termasuk liabilitas operasi lain engine (K-96). Sisa retribusi dianggap dibayar tunai.

Input: L3.OPS78.TARIF_RETRIBUSI, L3.OPS78.HARI_BAYAR_ROYALTI_E3 (mengisi L2.E3.HARI_BAYAR_ROYALTI; jangan mengisi L2.E3.HARI_BAYAR_ROYALTI). Retribusi dihitung rumus lapis khusus (pos rincian L3.OPS78.RETRIBUSI_AIR) yang mengisi L2.E3.BEBAN_ROYALTI; jangan mengisi L2.E3.BEBAN_ROYALTI.
Saldo awal: L2.E3.SALDO_UTANG_ROYALTI.

### B.2 Engine ritel (E10)

Objek biaya E10 adalah **golongan pelanggan** (paket) `o`; setiap pendapatan dihitung per pasangan golongan dan kanal `(o, c)`. Ada empat golongan:
- `rumah tangga gas` dan `komersial dan industri gas` di kanal `ritel gas`;
- `rumah tangga air` dan `niaga dan industri air` di kanal `ritel air`.

Pasangan golongan dan kanal yang tidak diisi bernilai nol. Satuan volume E10 adalah **pelanggan**, kecuali pemakaian (m3 per pelanggan) dan perangkat (unit). Pelanggan boleh pecahan. Angka E10 yang diindeks inflasi hanya biaya dukungan (K-229) dan pool tunai (K-231, K-232).

**K-210 Mode tagih per golongan.** Porsi prabayar golongan menentukan cara tagih pendapatan berulang:
- porsi 1: prabayar penuh, diakui dari saldo diterima di muka (K-220);
- porsi kosong: pascabayar, ditagih sesudah dipakai (K-221);
- porsi di antara 0 dan 1: pendapatan berulang dibagi menurut porsi itu.

Di masukan ini hanya `rumah tangga air` berporsi 0,25; tiga golongan lain pascabayar penuh.
Input: L3.OPS78.PORSI_PRABAYAR_E10 (mengisi L2.E10.PORSI_PRABAYAR; jangan mengisi L2.E10.PORSI_PRABAYAR).

**K-211 Pelanggan.** Per golongan dan kanal, berurutan:
1. Pelanggan baru setelah skenario = pelanggan baru × (1 + skenario volume).
2. Pelanggan berhenti = pelanggan akhir bulan lalu × tingkat berhenti golongan itu. Tingkat berhenti tidak dikenakan pada pelanggan baru bulan itu.
3. Pelanggan akhir = pelanggan akhir bulan lalu + pelanggan baru setelah skenario − pelanggan berhenti.
4. Pelanggan ditagih = pelanggan akhir bulan lalu − pelanggan berhenti + pelanggan baru setelah skenario × porsi bulan pelanggan baru ditagih.
5. Pelanggan ditagih per golongan = jumlah butir 4 atas kanal.

Pelanggan ditagih adalah dasar abonemen, pemakaian, kredit SLA, biaya per pemakaian, dukungan, beban kapasitas jaringan, dan pool. Pelanggan baru setelah skenario adalah dasar sambungan baru: perangkat (K-215a), biaya sambung (K-215b), dan komisi sambungan (K-223).
Input: L3.OPS78.PEL_BARU_E10 (mengisi L2.E10.PEL_BARU), L3.OPS78.CHURN_PCT_E10 (mengisi L2.E10.CHURN_PCT), L3.OPS78.PORSI_AKTIF_BARU_E10 (mengisi L2.E10.PORSI_AKTIF_BARU). Jangan mengisi ketiga baris L2 itu.
Saldo awal: L2.E10.PEL_AKHIR per golongan dan kanal.

**K-212 Abonemen.** Abonemen setelah skenario = abonemen per pelanggan per bulan × (1 + skenario harga). Tidak diindeks. Pendapatan abonemen = pelanggan ditagih × abonemen setelah skenario.
Input: L3.OPS78.ARPU_E10 (mengisi L2.E10.ARPU; jangan mengisi L2.E10.ARPU).
Saldo awal: L2.E10.ARPU_BP (abonemen Desember 2026; hanya dipakai pos memo ARR, bagian O).

**K-213 Pendapatan pemakaian dengan tarif blok.** Per golongan dan kanal:
1. Untuk setiap blok `t`, m3 di blok itu = pemakaian per pelanggan, dibatasi batas atas blok, dikurangi batas bawah blok; bila hasilnya negatif dipakai nol. Batas atas kosong berarti tanpa batas, jadi pemakaian penuh dipakai sebelum dikurangi batas bawah.
2. Tagihan pemakaian per pelanggan = jumlah atas blok dari (m3 di blok × tarif blok), lalu × (1 + skenario harga). Tidak diindeks.
3. Pendapatan pemakaian = pelanggan ditagih × tagihan pemakaian per pelanggan.
4. Volume tertagih = pelanggan ditagih × pemakaian per pelanggan (tidak dibatasi blok). Angka ini dasar kompensasi tarif (K-214a) dan pos memo susut jaringan (K-229a).

Contoh: pemakaian 15 m3, blok dasar 0–10 bertarif 4.500, blok progresif mulai 10 tanpa batas bertarif 6.000. Tagihan per pelanggan = 4.500 × 10 + 6.000 × 5 = 75.000.
Input: L3.OPS78.VOL_PEL_E10 (mengisi L2.E10.VOL_PEL), L3.OPS78.BATAS_BAWAH_E10 (mengisi L2.E10.BATAS_BAWAH), L3.OPS78.BATAS_ATAS_E10 (mengisi L2.E10.BATAS_ATAS), L3.OPS78.TARIF_JENJANG_E10 (mengisi L2.E10.TARIF_JENJANG). Jangan mengisi keempat baris L2 itu.

**K-214 Diskon dan kredit SLA.** Per golongan dan kanal:
- Diskon = (abonemen + pendapatan pemakaian) × persen diskon. Di masukan ini hanya `komersial dan industri gas`.
- Kredit SLA = menit henti di atas target × tarif kredit per menit per pelanggan × pelanggan ditagih. Menit henti di atas target = menit henti golongan itu − menit target; bila negatif dipakai nol. Di masukan ini menit henti hanya diisi untuk `komersial dan industri gas` di Februari.

Keduanya mengurangi pendapatan neto dan pendapatan berulang (K-216). Keduanya tidak dihitung atas kompensasi, perangkat, atau biaya sambung, dan tidak menimbulkan kas tersendiri.
Input: L3.OPS78.DISKON_PCT_E10 (mengisi L2.E10.DISKON_PCT; jangan mengisi L2.E10.DISKON_PCT), L2.E10.MENIT_HENTI, L2.E10.MENIT_TARGET, L2.E10.TARIF_KREDIT.

**K-214a Kompensasi tarif dari pemerintah.** Kompensasi = volume tertagih (K-213 butir 4) × kompensasi per m3. Di masukan ini hanya `rumah tangga air`. Kompensasi tidak diindeks dan tidak terkena skenario harga. Ia masuk pendapatan kotor (K-216), tidak dikurangi diskon atau kredit SLA, dan seluruhnya diperlakukan sebagai pendapatan **pascabayar** walaupun golongannya sebagian prabayar (K-221).
Input: L3.OPS78.KOMPENSASI_UNIT_E10 (mengisi L2.E10.KOMPENSASI_UNIT; jangan mengisi L2.E10.KOMPENSASI_UNIT).

**K-215 Blok pendapatan E10 yang tidak hidup.** Lisensi perpetual dan pemeliharaannya bernilai nol karena isiannya kosong. Rumusnya: lisensi diserahkan = lisensi baru × (1 + skenario volume); pendapatan lisensi = lisensi diserahkan × harga lisensi × (1 + skenario harga); pendapatan pemeliharaan = lisensi terpasang akhir bulan lalu × harga lisensi setelah skenario × tarif pemeliharaan tahunan ÷ 12.
Input: L2.E10.LIS_BARU, L2.E10.HARGA_LISENSI, L2.E10.PORSI_PEMELIHARAAN (kosong).
Saldo awal: L2.E10.LIS_TERPASANG (nol).

**K-215a Pipa sambung yang dibeli pelanggan (bundel) dan aset kontrak.** Setiap sambungan baru memakai satu meter dan satu pipa sambung per pelanggan baru. Meter seluruhnya dipasang dan dimiliki perusahaan (K-228). Sebagian pipa sambung (porsi dijual, 40%) dibeli pelanggan sebagai bagian kontrak berlangganan. Per golongan, kanal, dan jenis perangkat:
1. Perangkat bundel diserahkan = pelanggan baru setelah skenario × perangkat per pelanggan baru × porsi dijual jenis itu.
2. Harga perangkat hasil alokasi = (harga perangkat ditagih ke pelanggan + imbalan layanan berulang selama komitmen golongan itu) × harga jual berdiri sendiri perangkat ÷ (harga jual berdiri sendiri perangkat + harga jual berdiri sendiri layanan berulang golongan itu). Harga tidak diindeks dan tidak terkena skenario.
3. Pendapatan perangkat = jumlah atas jenis dari (perangkat bundel diserahkan × harga hasil alokasi). Diakui seluruhnya pada bulan penyerahan.
4. Perangkat ditagih = jumlah atas jenis dari (perangkat bundel diserahkan × harga perangkat ditagih).
5. Realisasi aset kontrak bundel = aset kontrak bundel akhir bulan lalu ÷ umur pelanggan golongan itu. Realisasi mengurangi pendapatan neto dan pendapatan berulang (K-216).
6. Aset kontrak bundel akhir = saldo bulan lalu + pendapatan perangkat − perangkat ditagih − realisasi. Saldo positif adalah aset operasi lain engine (K-95).

Pembagi di butir 2 dihitung untuk setiap pasangan golongan dan jenis perangkat, termasuk meter walaupun meter tidak dijual. Beban pokok pipa sambung yang dijual ada di K-228.
Input: L3.OPS78.PERANGKAT_BARU_E10 (mengisi L2.E10.PERANGKAT_BARU), L3.OPS78.PORSI_DIJUAL_E10 (mengisi L2.E10.PORSI_DIJUAL), L3.OPS78.UMUR_PELANGGAN_E10 (mengisi L2.E10.UMUR_PELANGGAN), L2.E10.BAYAR_PERANGKAT, L2.E10.SSP_PERANGKAT, L2.E10.SSP_BERULANG, L2.E10.KOMITMEN_KONTRAK. Jangan mengisi ketiga baris L2 yang diisi lapis khusus.
Saldo awal: L2.E10.ASET_BUNDEL per golongan dan kanal.

**K-215b Biaya sambung (aktivasi) ditangguhkan.** Per golongan dan kanal:
- Biaya sambung ditagih = pelanggan baru setelah skenario × biaya sambung per pelanggan baru. Tidak diindeks.
- Pendapatan biaya sambung = saldo biaya sambung ditangguhkan akhir bulan lalu ÷ umur pelanggan golongan itu. Biaya sambung yang ditagih bulan itu baru diakui mulai bulan berikutnya.
- Saldo ditangguhkan akhir = saldo bulan lalu + ditagih − pendapatan. Saldo ini liabilitas operasi lain engine (K-96).

Input: L3.OPS78.BIAYA_AKTIVASI_E10 (mengisi L2.E10.BIAYA_AKTIVASI; jangan mengisi L2.E10.BIAYA_AKTIVASI).
Saldo awal: L2.E10.SALDO_AKTIVASI per golongan dan kanal.

**K-216 Pendapatan berulang, kotor, dan neto E10.** Per golongan dan kanal:
- Pendapatan berulang = abonemen + pendapatan pemakaian − diskon − kredit SLA − realisasi aset kontrak bundel.
- Pendapatan kotor = abonemen + pendapatan pemakaian + kompensasi tarif + lisensi + pemeliharaan + pendapatan perangkat + pendapatan biaya sambung + **pendapatan saldo prabayar kedaluwarsa** (K-220).
- Pendapatan neto = pendapatan kotor − diskon − kredit SLA − realisasi aset kontrak bundel.

Pendapatan neto E10 per kanal = jumlah atas golongan di kanal itu. Angka ini dasar komisi lapis umum (K-41). Ia **bukan** dasar piutang atau dasar PPN (K-222). E10 tidak punya pendapatan sampingan dan, di masukan ini, tidak menjual ke engine lain (porsi penjualan internal E10 kosong, K-242).

---

## C. Proses instalasi (E3) dan tagihan pelanggan (E10)

### C.1 Engine instalasi (E3): tahap, rute, rendemen, dan rencana produksi

Ada empat tahap berurutan dari hulu ke hilir: `penerimaan`, `pengolahan`, `transmisi`, `terminal`.

**K-20 Jam tersedia.** Jam tersedia per tahap (shift dasar) = hari kerja (K-05) × shift per hari × jam efektif per shift × jumlah lini × (1 − persen henti tahap itu).
Kapasitas input per bulan = jam tersedia × kapasitas input per jam per lini; angka ini hanya dipakai pembanding kapasitas (memo). Operator per lini dan pekerja harian hanya dipakai pos memo kebutuhan operator.
Input: L3.OPS78.LINI_E3 (mengisi L2.E3.LINI), L3.OPS78.SHIFT_E3 (mengisi L2.E3.SHIFT), L3.OPS78.JAM_SHIFT_E3 (mengisi L2.E3.JAM_SHIFT), L3.OPS78.HENTI_PCT_E3 (mengisi L2.E3.HENTI_PCT), L3.OPS78.KAP_JAM_E3 (mengisi L2.E3.KAP_JAM), L3.OPS78.ORANG_PER_LINI_E3 (mengisi L2.E3.ORANG_PER_LINI), L3.OPS78.HC_HARIAN_E3 (mengisi L2.E3.HC_HARIAN). Jangan mengisi ketujuh baris L2 itu.

**K-21 Rute, rendemen, dan unit masuk tahap.** Per produk dan tahap:
1. **Rute.** Sel produk dan tahap yang ditandai `YA` pada penanda "tidak melalui tahap" tidak dilalui produk itu. Di masukan ini gas dan air tidak melalui terminal; jasa transmisi per volume hanya melalui transmisi; jasa sewa tangki dan jasa lewat terminal hanya melalui terminal; jasa transmisi kapasitas dipesan tidak melalui tahap mana pun (tanpa arus fisik).
2. **Rendemen efektif.** Di tahap yang dilalui: rendemen isian (unit keluar bagus ÷ unit masuk), dan **kosong berarti rendemen penuh (1)**. Di tahap yang tidak dilalui: 1.
3. **Unit masuk rantai** pada tahap s = volume produksi (K-23) ÷ hasil kali rendemen efektif semua tahap dari s sampai tahap terakhir (termasuk s).
4. **Unit masuk tahap** = unit masuk rantai bila tahap dilalui; nol bila tidak dilalui. Unit keluar tahap = unit masuk tahap × rendemen efektif.
5. **Input produksi** produk = unit masuk rantai pada tahap **pertama** (`penerimaan`), walaupun produk itu tidak melalui tahap pertama. Untuk produk jasa, input produksi sama dengan volume produksi karena semua rendemennya 1.
6. Susut tak terpakai per tahap = unit masuk tahap × (1 − rendemen efektif − jumlah koefisien produk ikutan). Ini memo neraca massa.

Contoh gas: rendemen 0,998, 0,99, 0,996, dan terminal tidak dilalui. Input produksi = volume produksi ÷ (0,998 × 0,99 × 0,996).
Input: L2.E3.TIDAK_LEWAT (diisi langsung di sel engine; lapis khusus tidak punya baris rute), L3.OPS78.REND_PCT_E3 (mengisi L2.E3.REND_PCT; jangan mengisi L2.E3.REND_PCT). Catatan baris lapis khusus rendemen menyebut kosong sebagai rendemen penuh; itulah yang berlaku.

**K-22 Jam mesin, jam orang, utilisasi.** Jam mesin per tahap = jumlah atas produk dari unit masuk tahap × jam mesin per unit masuk. Jam orang dihitung dengan cara yang sama memakai jam orang per unit masuk. Jam mesin dan jam orang **per produk** = jumlah atas semua tahap. Utilisasi tahap = jam mesin ÷ jam tersedia **shift dasar** (K-20); bila jam tersedia nol, utilisasi nol. Nilainya boleh di atas 1. Utilisasi penentu = utilisasi **tertinggi** di antara keempat tahap; tahap penentu adalah tahap dengan utilisasi itu (memo).
Input: L3.OPS78.JAM_MESIN_UNIT_E3 (mengisi L2.E3.JAM_MESIN_UNIT), L3.OPS78.JAM_ORANG_UNIT_E3 (mengisi L2.E3.JAM_ORANG_UNIT). Jangan mengisi kedua baris L2 itu.

**K-22a Shift tambahan.** Setiap tahap boleh punya shift cadangan. Di masukan ini hanya terminal yang punya satu shift cadangan.
- Jam mesin per shift = hari kerja × jam per shift × jumlah lini × (1 − persen henti).
- Kekurangan jam = jam mesin dibutuhkan − jam tersedia shift dasar; bila negatif dipakai nol.
- Shift tambahan dibuka = yang lebih kecil antara shift cadangan dan (kekurangan jam ÷ jam mesin per shift, **dibulatkan ke atas** ke bilangan bulat). Bila shift cadangan kosong atau jam per shift nol, tidak ada shift yang dibuka.
- Biaya shift tambahan tahap = shift dibuka × biaya per shift per bulan × indeks upah × (1 + skenario upah).

Biaya shift **tidak** termasuk upah harian engine (jam orang × tarif jam, K-52 butir 1); ia baru ditambahkan pada angka upah harian yang dikirim engine ke lapis umum (K-52 butir 2). Karena itu ia masuk upah harian kelompok LANGSUNG dan utang gaji (K-56), tetapi tidak menambah dasar BPJS. Ia ikut dialokasikan ke produk bersama biaya SDM langsung (K-33). Shift tambahan **tidak** mengubah utilisasi (K-22) dan faktor serap (K-31); ia hanya menambah jam tersedia untuk cek kapasitas dan kebutuhan operator (memo). Di masukan ini jam mesin terminal tidak pernah melebihi jam tersedia, jadi tidak ada shift yang dibuka.
Input: L2.E3.SHIFT_CADANGAN, L2.E3.BIAYA_SHIFT_DASAR (diisi langsung di sel engine).

**K-23 Rencana barang jadi.** Per produk:
- Target stok akhir = volume jual produk bulan berikut (jumlah atas kanal, K-03) × hari stok barang jadi ÷ hari kalender **bulan itu**.
- Unit dihapus = stok barang jadi awal × persen penghapusan (kosong).
- Volume produksi = volume jual + target stok akhir + unit dihapus − stok awal; bila negatif dipakai nol.
- Stok akhir = stok awal + produksi − jual − dihapus.

Di masukan ini hari stok barang jadi diisi 0 untuk semua produk dan stok awalnya nol, jadi volume produksi sama dengan volume jual. Gas dan air tidak disimpan sebagai barang jadi.
Input: L3.OPS78.DIO_JADI_E3 (mengisi L2.E3.DIO_JADI; jangan mengisi L2.E3.DIO_JADI).
Saldo awal: L2.E3.STOK_JADI_UNIT, L2.E3.SALDO_JADI.

### C.2 Engine ritel (E10): saldo pelanggan, tagihan, dan pungutan

Bagian ini membentuk saldo neraca engine. Saldo yang dihitung ulang dari hari memakai hari kalender **bulan itu** (K-05).

**K-220 Saldo prabayar (pendapatan diterima di muka).** Per golongan dan kanal, berurutan:
1. Pendapatan diakui dari saldo prabayar = pendapatan berulang (K-216) × porsi prabayar (K-210).
2. Pendapatan kedaluwarsa = saldo prabayar akhir bulan lalu × porsi kedaluwarsa. Masuk pendapatan kotor (K-216).
3. Target saldo = butir 1 × hari cakupan saldo prabayar ÷ hari kalender.
4. Kas diterima di muka = target − saldo bulan lalu + butir 1 + butir 2; bila negatif, nol.
5. Saldo prabayar akhir = saldo bulan lalu + kas diterima − butir 1 − butir 2. Bila kas diterima tidak terpotong batas nol, saldo akhir sama dengan target.

Saldo prabayar adalah liabilitas operasi lain engine (K-96). Kas diterima di muka adalah dasar PPN keluaran (K-222) tetapi tidak menimbulkan piutang.
Input: L3.OPS78.HARI_MUKA_E10 (mengisi L2.E10.HARI_MUKA), L3.OPS78.PORSI_KEDALUWARSA_E10 (mengisi L2.E10.PORSI_KEDALUWARSA). Jangan mengisi kedua baris L2 itu.
Saldo awal: L2.E10.SALDO_MUKA per golongan dan kanal.

**K-221 Pendapatan pascabayar dan pendapatan belum ditagih.** Per golongan dan kanal:
- Pendapatan pascabayar = pendapatan berulang × (1 − porsi prabayar) + kompensasi tarif (K-214a).
- Saldo pendapatan belum ditagih = pendapatan pascabayar bulan itu × hari pemakaian belum ditagih ÷ hari kalender. Dihitung ulang setiap bulan.

Pendapatan perangkat, biaya sambung, dan kedaluwarsa **tidak** masuk dasar ini. Saldo ini aset operasi lain engine (K-95).
Input: L3.OPS78.HARI_BELUM_TAGIH_E10 (mengisi L2.E10.HARI_BELUM_TAGIH; jangan mengisi L2.E10.HARI_BELUM_TAGIH).
Saldo awal: L2.E10.ASET_BELUM_TAGIH per golongan dan kanal.

**K-222 Tagihan terbit, dasar piutang, dan dasar PPN E10.** Per golongan dan kanal, tagihan terbit selain prabayar =
- pendapatan neto (K-216)
- − pendapatan diakui dari saldo prabayar (K-220 butir 1)
- − pendapatan kedaluwarsa (K-220 butir 2)
- − kenaikan saldo pendapatan belum ditagih (K-221: saldo akhir − saldo bulan lalu)
- \+ kenaikan saldo biaya sambung ditangguhkan (K-215b)
- − kenaikan aset kontrak bundel (K-215a).

Penurunan saldo masuk dengan tanda sebaliknya. Dengan cara ini tagihan terbit memuat biaya sambung ditagih dan perangkat ditagih pada bulan penagihan.

Per kanal E10:
- Dasar piutang = jumlah tagihan terbit atas golongan × (1 − porsi penjualan internal E10 kanal itu).
- Dasar PPN keluaran = jumlah atas golongan dari (tagihan terbit + kas diterima di muka, K-220 butir 4) × (1 − porsi penjualan internal E10 kanal itu).

Di masukan ini kedua kanal ritel berporsi kena PPN nol (gas dan air ritel tidak dikenai PPN), jadi dasar PPN E10 tidak menghasilkan PPN keluaran.

**K-223 Komisi sambungan (biaya memperoleh kontrak).** Per golongan dan kanal:
- Komisi dikapitalisasi = pelanggan baru setelah skenario × komisi per pelanggan baru. Dibayar tunai bulan itu, tanpa PPN, dan tidak lewat laba rugi.
- Amortisasi = saldo aset komisi akhir bulan lalu ÷ umur pelanggan golongan itu. Komisi bulan itu baru diamortisasi mulai bulan berikutnya.
- Saldo aset komisi akhir = saldo bulan lalu + dikapitalisasi − amortisasi. Aset operasi lain engine (K-95).
- Komisi perpanjangan = pelanggan akhir bulan lalu × porsi memasuki perpanjangan × komisi perpanjangan per pelanggan (kosong di masukan ini).

Amortisasi dan komisi perpanjangan masuk beban penjualan (K-44). Amortisasi tidak masuk dasar PPN masukan, utang lain-lain, atau akrual; komisi perpanjangan masuk dasar PPN masukan dan utang lain-lain, tetapi tidak masuk akrual.
Input: L2.E10.KOMISI_UNIT, L2.E10.PORSI_PERPANJANG, L2.E10.KOMISI_PERP_UNIT (dua terakhir kosong). Umur pelanggan: K-215a.
Saldo awal: L2.E10.ASET_KOMISI per golongan dan kanal.

**K-224 Iuran badan pengatur.** Per golongan dan kanal:
- Iuran = pendapatan **kotor** (K-216, termasuk kompensasi, perangkat, biaya sambung, dan kedaluwarsa; sebelum diskon dan kredit SLA) × persen iuran kanal. Di masukan ini hanya kanal `ritel gas` (0,3%). Iuran masuk beban pokok golongan (K-237).
- Saldo utang iuran = jumlah iuran semua golongan dan kanal bulan itu × hari belum disetor ÷ hari kalender. Liabilitas operasi lain engine (K-96). Sisanya dianggap dibayar tunai.

Iuran tidak masuk dasar PPN masukan, akrual, atau utang lain-lain.
Input: L2.E10.PUNGUTAN_PCT, L2.E10.HARI_BAYAR_PUNGUTAN.
Saldo awal: L2.E10.SALDO_PUNGUTAN.

---

## D. Bahan, energi, perangkat, dan biaya langsung

### D.1 Engine instalasi (E3): bahan dan energi proses

Bahan `m`: `gas dari pemasok` (m3), `air baku` (m3), `bahan kimia olah` (kg), `material pipa dan meter` (unit).

**K-24 Pemakaian bahan.** Per produk dan bahan, dua jalur dijumlahkan:
- bahan yang mengikuti input: input produksi (K-21 butir 5) × pemakaian per unit input × (1 − porsi proses ulang produk itu);
- bahan yang mengikuti produk jadi: volume produksi × pemakaian per unit produk jadi.

Pemakaian rencana = jumlah kedua jalur × (1 + selisih pemakaian bahan itu). Pemakaian per bahan = jumlah atas produk. Di masukan ini:
- gas dari pemasok mengikuti input gas (1 m3 per m3 input);
- air baku dan bahan kimia mengikuti input air, dengan proses ulang air 3%;
- bahan kimia juga mengikuti produk jadi gas;
- selisih pemakaian hanya untuk bahan kimia;
- material pipa dan meter tidak dipakai.

Input: L3.OPS78.RESEP_MASUK_E3 (mengisi L2.E3.RESEP_MASUK), L3.OPS78.RESEP_KELUAR_E3 (mengisi L2.E3.RESEP_KELUAR), L3.OPS78.REWORK_PCT_E3 (mengisi L2.E3.REWORK_PCT), L3.OPS78.SELISIH_PAKAI_E3 (mengisi L2.E3.SELISIH_PAKAI). Jangan mengisi keempat baris L2 itu.

**K-26 Pembelian bahan dan harga.**
- Harga bahan = (harga rupiah + harga USD × kurs bulan itu) ÷ (1 − persen refaksi) × (1 + skenario bahan). Bila (1 − refaksi) nol, harga nol. Harga tanpa PPN dan tidak diindeks. Refaksi gas 0,5%: harga per m3 diterima naik sebesar pembagi itu.
- Target stok akhir = pemakaian bahan bulan berikut (K-03) × hari stok bahan ÷ hari kalender bulan itu.
- Pembelian (satuan) = pemakaian + target stok akhir − stok awal; bila negatif, nol.
- Pembelian (Rp) = pembelian satuan × harga bahan.

Di masukan ini hari stok hanya diisi untuk bahan kimia. Gas dan air baku tidak disimpan, jadi dibeli sebesar pemakaian. Material pipa dan meter tidak dipakai dan tidak dibeli; saldonya tetap.
Input: L3.OPS78.HARGA_LOKAL_E3 (mengisi L2.E3.HARGA_LOKAL), L3.OPS78.HARGA_USD_E3 (mengisi L2.E3.HARGA_USD), L3.OPS78.REFAKSI_PCT_E3 (mengisi L2.E3.REFAKSI_PCT), L3.OPS78.DIO_BAHAN_E3 (mengisi L2.E3.DIO_BAHAN), L1.1.KURS. Jangan mengisi keempat baris L2 itu.

**K-27 Biaya bahan: rata-rata tertimbang bulanan.** Harga rata-rata = (saldo Rp awal + pembelian Rp) ÷ (stok satuan awal + pembelian satuan); bila penyebutnya nol, harga rata-rata nol. Nilai bahan dipakai = pemakaian × harga rata-rata. Saldo akhir Rp = saldo awal + pembelian − pemakaian Rp. Biaya bahan per produk = pemakaian produk itu × harga rata-rata bahan.
Saldo awal: L2.E3.STOK_UNIT, L2.E3.SALDO_BAHAN per bahan.

**K-28 Energi proses.** Biaya energi per produk = jumlah atas tahap dan jenis energi dari (unit **masuk** tahap × energi per unit masuk × harga energi) × indeks inflasi × (1 + skenario energi). Energi dibebankan langsung ke produk sebagai biaya variabel, tidak lewat pool. Di masukan ini dua jenis energi: listrik instalasi (kWh) dan bahan bakar kompresor.
Input: L3.OPS78.ENERGI_UNIT_E3 (mengisi L2.E3.ENERGI_UNIT), L3.OPS78.HARGA_ENERGI_E3 (mengisi L2.E3.HARGA_ENERGI). Jangan mengisi kedua baris L2 itu.

### D.2 Engine ritel (E10): perangkat, biaya per pemakaian, pasokan, dan tenaga

**K-228 Meter dan pipa sambung: persediaan, pemasangan, dan penyusutan.** Per jenis perangkat `v`:
1. Kebutuhan perangkat = jumlah atas golongan dari (pelanggan baru setelah skenario semua kanal × perangkat per pelanggan baru).
2. Perangkat dijual (bundel) = kebutuhan × porsi dijual. Perangkat dipasang dan dimiliki perusahaan = kebutuhan × (1 − porsi dijual). Di masukan ini semua meter dipasang; pipa sambung 40% dijual dan 60% dipasang.
3. **Persediaan perangkat untuk dijual.**
   - Harga beli = (harga rupiah + harga USD × kurs) × (1 + skenario bahan). Tidak diindeks.
   - Target stok = perangkat dijual **bulan berikut** (K-03) × hari stok perangkat ÷ hari kalender.
   - Pembelian unit = perangkat dijual + target − stok bulan lalu; bila negatif, nol. Pembelian Rp = pembelian unit × harga beli.
   - Harga rata-rata = (saldo Rp bulan lalu + pembelian Rp) ÷ (stok bulan lalu + pembelian unit); bila penyebutnya nol, nol.
   - Beban pokok perangkat bundel = perangkat dijual × harga rata-rata. Saldo Rp akhir = saldo bulan lalu + pembelian − beban pokok.
   Persediaan meter tidak bergerak karena tidak ada meter dijual; saldonya tetap di neraca.
4. **Perangkat dipasang.** Pengadaan = perangkat dipasang × biaya perolehan per unit × (1 + skenario bahan). Dibeli tunai, keluar di **arus kas investasi** (K-103), dan masuk dasar PPN masukan tanpa utang (K-81). Pengadaan **bukan** dari persediaan perangkat.
5. Penyusutan perangkat dipasang = nilai buku akhir bulan lalu ÷ sisa umur rata-rata (bulan). Pengadaan bulan itu baru disusutkan bulan berikutnya. Nilai buku akhir = nilai buku bulan lalu + pengadaan − penyusutan.

Pembelian perangkat Rp masuk pembelian engine (K-81, K-91). Beban pokok perangkat bundel dan penyusutan perangkat dipasang masuk beban pokok E10 (K-237); penyusutan juga masuk penyusutan total (K-101). Nilai buku perangkat dipasang adalah aset tetap engine (K-102).
Input: L3.OPS78.HARGA_LOKAL_E10 (mengisi L2.E10.HARGA_LOKAL), L3.OPS78.HARGA_USD_E10 (mengisi L2.E10.HARGA_USD), L3.OPS78.DIO_PERANGKAT_E10 (mengisi L2.E10.DIO_PERANGKAT), L3.OPS78.HARGA_PASANG_E10 (mengisi L2.E10.HARGA_PASANG), L3.OPS78.UMUR_PERANGKAT_E10 (mengisi L2.E10.UMUR_PERANGKAT). Jangan mengisi kelima baris L2 itu.
Saldo awal: L2.E10.STOK_UNIT, L2.E10.SALDO_PERANGKAT, L2.E10.ASET_PERANGKAT per jenis perangkat.

**K-229 Biaya per pemakaian dan dukungan pelanggan.** Per golongan:
- Biaya per pemakaian = pelanggan ditagih per golongan (K-211 butir 5) × pemakaian biaya per pelanggan jenis itu × harga per satuan jenis itu × (1 + skenario bahan), dijumlah atas jenis biaya (`pemeliharaan jaringan distribusi` per m3, `baca meter dan tagih` per pelanggan). **Tidak diindeks inflasi.**
- Biaya dukungan = pelanggan ditagih per golongan × tiket per pelanggan × biaya per tiket × indeks inflasi.

Keduanya masuk beban pokok golongan (K-237) dan overhead tunai E10, yaitu dasar akrual (K-66), dasar PPN masukan (K-81), dan utang lain-lain (K-92).
Input: L3.OPS78.PAKAI_BIAYA_E10 (mengisi L2.E10.PAKAI_BIAYA), L3.OPS78.HARGA_BIAYA_E10 (mengisi L2.E10.HARGA_BIAYA), L2.E10.TIKET_PER_PEL, L2.E10.BIAYA_TIKET. Jangan mengisi L2.E10.PAKAI_BIAYA dan L2.E10.HARGA_BIAYA.

**K-229a Biaya pasokan gas dan air dari instalasi.** Biaya pasokan = volume masuk jaringan × biaya pasokan per m3.
- Volume masuk jaringan diisi lapis khusus (m3 gas ditambah m3 air, satu angka).
- Biaya pasokan per m3 = penjualan internal E3 bulan itu (K-242) ÷ volume masuk jaringan; bila volume masuk jaringan nol, nol (rumus lapis khusus). Jadi biaya pasokan sama dengan penjualan internal setiap bulan selama volume masuk jaringan tidak nol.
- Biaya pasokan tidak diindeks dan tidak terkena skenario. Ia masuk beban pokok E10 (K-237) dan pembelian engine (K-81, K-91), lalu dieliminasi (K-242). Ia **tidak** masuk beban pokok per golongan dan tidak masuk overhead tunai.
- Susut jaringan = volume masuk jaringan − volume tertagih semua golongan (K-213 butir 4); persen susut = susut ÷ volume masuk jaringan (nol bila volume nol). Keduanya memo; kehilangan jaringan menaikkan biaya per m3 terjual, bukan beban tambahan.

Input: L3.OPS78.VOL_DISTRIBUSI_E10 (mengisi L2.E10.VOL_DISTRIBUSI). Biaya pasokan per m3 adalah rumus lapis khusus yang mengisi L2.E10.BIAYA_PASOKAN_UNIT. Jangan mengisi kedua baris L2 itu.

**K-229b Tenaga layanan pelanggan dan biaya per jam.**
1. Biaya SDM tenaga layanan E10 = biaya SDM kelompok LANGSUNG seluruhnya (K-58, termasuk upah harian dari E3, K-52) × porsi biaya bersama E10 (K-241).
2. Biaya per jam = butir 1 ÷ (jam tenaga operasi layanan + jumlah jam tenaga teknologi semua fase). Pembagi ini tidak dijaga.
3. Per fase: biaya dikapitalisasi = jam fase × biaya per jam × porsi kapitalisasi; beban penelitian dan pengembangan = jam fase × biaya per jam × (1 − porsi kapitalisasi).
4. Pengurang biaya SDM karena dikapitalisasi = jumlah biaya dikapitalisasi (butir 3) semua fase.
5. Biaya SDM operasi layanan = butir 1 − pengurang butir 4 − beban penelitian. Jumlah ini menjadi pool 1 E10 (K-231).

Di masukan ini satu-satunya fase tidak dipakai dan jam fasenya kosong, sehingga tidak ada kapitalisasi (pengurangnya juga nol) dan tidak ada beban penelitian; pool 1 E10 sama dengan butir 1. Bila ada, kapitalisasi keluar di arus kas investasi dan beban penelitian disajikan di pendapatan (beban) lain-lain. Di TB, akun gaji lapis umum selalu memuat biaya SDM penuh; pengurang butir 4 dicatat di akun `KAPITALISASI_BIAYA` sebagai pengurang beban (kredit), lawan dari penambahan aset (bagian O.2). Jam produktif per orang hanya dipakai pos memo kebutuhan orang: (jam operasi + jam fase) ÷ jam produktif.
Input: L2.E10.JAM_OPERASI, L2.E10.JAM_PRODUKTIF, L2.E10.JAM_FASE, L2.E10.PORSI_KAPITAL (dua terakhir kosong).

**K-229c Perangkat lunak sistem tagihan.**
- Rilis ke siap pakai = (saldo dalam pengembangan bulan lalu + dikapitalisasi bulan itu) × porsi rilis. Saldo dalam pengembangan akhir = saldo bulan lalu + dikapitalisasi − rilis. Di masukan ini keduanya nol.
- Amortisasi = saldo perangkat lunak siap pakai **akhir bulan lalu** ÷ umur manfaat (bulan).
- Saldo siap pakai akhir = saldo bulan lalu + rilis − amortisasi.

Amortisasi masuk beban pokok E10 (K-237) dan penyusutan total (K-101). Kedua saldo adalah aset tetap engine (K-102).
Input: L2.E10.UMUR_MANFAAT, L2.E10.PORSI_RILIS (kosong).
Saldo awal: L2.E10.ASET_PL_DEV, L2.E10.ASET_PL_SIAP.

**K-229d Garansi pipa sambung dan provisi kontrak merugi.**
- **Garansi.** Beban garansi per golongan = (pendapatan lisensi + pendapatan perangkat, K-215a) × tingkat klaim golongan, dijumlah atas kanal. Masuk beban pokok golongan (K-237). Klaim diselesaikan = saldo provisi garansi akhir bulan lalu × porsi diselesaikan; kasnya keluar lewat perubahan liabilitas modal kerja. Saldo provisi garansi akhir = saldo bulan lalu + beban − klaim. Liabilitas operasi lain engine (K-96).
- **Provisi kontrak merugi (tidak hidup).** Penambahan provisi diisi rupiah dan langsung masuk beban pokok E10; pemakaian mengurangi saldo. Saldo = saldo bulan lalu + penambahan − pemakaian. Di masukan ini nol.

Beban garansi tidak lewat PPN, utang, atau akrual.
Input: L2.E10.GARANSI_PCT, L2.E10.PORSI_SELESAI_GARANSI, L2.E10.BEBAN_RUGI_KONTRAK, L2.E10.PAKAI_RUGI_KONTRAK (dua terakhir kosong).
Saldo awal: L2.E10.SALDO_GARANSI, L2.E10.PROVISI_RUGI.

---

## E. Pool biaya, beban pokok, dan aliran antar-engine

### E.1 Engine instalasi (E3): upah langsung, overhead instalasi, dan beban pokok

**K-29 Pool overhead instalasi.** Sepuluh pool, **berurutan** menurut nama anggota `g` E3 (bagian P):

| No | Pool | Isi | Sifat | Basis alokasi ke produk |
|---|---|---|---|---|
| 1 | Upah tidak langsung instalasi | Biaya SDM kelompok TIDAK_LANGSUNG × porsi biaya bersama E3 | SEMI | jam orang per produk |
| 2 | Gaji staf instalasi | Biaya SDM kelompok STAF_PABRIK × porsi biaya bersama E3 | TETAP | jam orang per produk |
| 3 | Penyusutan instalasi dan jaringan | (Penyusutan aset tetap + penyusutan aset hak guna bertujuan PABRIK) × porsi biaya bersama E3 | TETAP | jam mesin per produk |
| 4 | Listrik instalasi | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | jam mesin per produk |
| 5 | Air instalasi | Bagian dasar: dasar × indeks inflasi | SEMI | jam mesin per produk |
| 6 | Pemeliharaan mesin instalasi | Bagian dasar: dasar × indeks inflasi | SEMI | jam mesin per produk |
| 7 | Pemeliharaan bangunan instalasi | Dasar × indeks inflasi | TETAP | luas per produk |
| 8 | Rumah tangga instalasi | Dasar × indeks inflasi | TETAP | jam orang per produk |
| 9 | Mutu dan laboratorium | Dasar × indeks inflasi | TETAP | volume produksi per produk (m3, K-23) |
| 10 | Asuransi instalasi | Dasar × indeks inflasi | TETAP | jam mesin per produk |

Kolom sifat hanya label; pemisahan variabel dan tetap mengikuti porsi variabel isian (K-30). Basis jam orang dan jam mesin per produk adalah jumlah atas semua tahap (K-22). Jasa transmisi kapasitas dipesan tidak punya jam mesin dan jam orang, jadi hanya menerima pool 7 dan pool 9. Pool 4 sampai 10 adalah **pool tunai E3**. Jumlahnya (bagian dasar + bagian mengikuti kegiatan, K-29a) ditambah energi proses (K-28) menjadi overhead tunai E3 (K-66, K-81, K-92). Porsi biaya bersama E3: K-241.
Input: L3.OPS78.POOL_LISTRIK_DASAR_E3 (mengisi L2.E3.POOL_LISTRIK_DASAR), L3.OPS78.POOL_AIR_DASAR_E3 (mengisi L2.E3.POOL_AIR_DASAR), L3.OPS78.POOL_PEML_MESIN_DASAR_E3 (mengisi L2.E3.POOL_PEML_MESIN_DASAR), L3.OPS78.POOL_PEML_BANG_DASAR_E3 (mengisi L2.E3.POOL_PEML_BANG_DASAR), L3.OPS78.POOL_RT_PABRIK_DASAR_E3 (mengisi L2.E3.POOL_RT_PABRIK_DASAR), L3.OPS78.POOL_MUTU_DASAR_E3 (mengisi L2.E3.POOL_MUTU_DASAR), L3.OPS78.POOL_ASURANSI_PABRIK_DASAR_E3 (mengisi L2.E3.POOL_ASURANSI_PABRIK_DASAR), L3.OPS78.LUAS_PRODUK_E3 (mengisi L2.E3.LUAS_PRODUK). Jangan mengisi kedelapan baris L2 itu.

**K-29a Bagian pool E3 yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 punya tarif per jam mesin pada harga Desember 2026:
- Bagian mengikuti kegiatan = tarif × jumlah jam mesin semua produk bulan itu (K-22) × indeks inflasi; untuk pool listrik juga × (1 + skenario energi).
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar dan masuk overhead tunai E3.
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke produk menurut porsi jam mesin produk terhadap jumlah jam mesin semua produk, seluruhnya variabel dan tanpa faktor serap. Bila jumlah jam mesin nol, bagian ini tidak dibebankan ke produk.

Input: L2.E3.POOL_LISTRIK_TARIF, L2.E3.POOL_AIR_TARIF, L2.E3.POOL_PEML_MESIN_TARIF (diisi langsung di sel engine).

**K-30 Pemisahan variabel dan tetap E3.** Bagian variabel pool = nilai pool (pool 4–6: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap. Di masukan ini porsi variabel diisi untuk pool 1, 4, 5, 6, dan 9.
Input: L3.OPS78.POOL_VAR_PCT_E3 (mengisi L2.E3.POOL_VAR_PCT; jangan mengisi L2.E3.POOL_VAR_PCT).

**K-31 Faktor serap dan beban kapasitas menganggur E3.** Faktor serap = yang lebih kecil antara 1 dan (utilisasi penentu E3 (K-22) ÷ utilisasi kapasitas normal E3). Bagian tetap yang diserap = bagian tetap tiap pool × faktor serap. Bagian tetap yang tidak terserap menjadi **beban kapasitas menganggur E3**, langsung di beban pokok bulan itu, tidak masuk biaya produk atau persediaan. Utilisasi kapasitas normal wajib tidak nol (tidak dijaga).
Input: L3.OPS78.KAP_NORMAL_E3 (mengisi L2.E3.KAP_NORMAL; jangan mengisi L2.E3.KAP_NORMAL).

**K-32 Urutan alokasi overhead E3.**
1. Kumpulkan sepuluh pool (K-29; pool 4–6 bagian dasar saja).
2. Pecah tiap pool (K-30), lalu hitung faktor serap (K-31).
3. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke produk menurut porsi basis produk terhadap jumlah basis semua produk. Bila jumlah basis suatu pool nol, (variabel + tetap terserap) pool itu ditambahkan ke beban kapasitas menganggur.
4. Tambahkan bagian mengikuti kegiatan per produk (K-29a). Hasilnya adalah **overhead per produk**.

Tidak ada alokasi bertahap antarpool. Energi proses dan upah langsung tidak masuk pool. Kontrol: jumlah overhead semua produk + beban kapasitas menganggur E3 = jumlah nilai sepuluh pool (bagian dasar) + bagian mengikuti kegiatan.

**K-33 Upah langsung E3.** Biaya SDM kelompok LANGSUNG seluruhnya (K-58: gaji bulanan, upah harian termasuk biaya shift tambahan (K-52), THR, bonus, BPJS) × porsi biaya bersama E3 dialokasikan ke produk menurut porsi jam orang produk (semua tahap) terhadap jumlah jam orang semua produk. Tidak ada penelusuran per tahap, dan upah langsung tidak terkena faktor serap. Jumlah jam orang semua produk wajib tidak nol (tidak dijaga).

**K-34 Biaya produksi dan barang dalam proses.** Per produk:
- Biaya produksi = biaya bahan (K-27) + upah langsung (K-33) + energi proses (K-28) + overhead per produk (K-32) − kredit produk ikutan (K-15, nol). Jumlah upah langsung + energi proses + overhead per produk disebut **biaya konversi**; di TB jumlah itu juga dicatat di akun `BIAYA_DISERAP` (O.2). Pencatatan ini tidak mengubah biaya produksi.
- Saldo barang dalam proses akhir (Rp) = biaya produksi bulan itu × hari barang dalam proses produk itu ÷ hari kalender bulan itu. Tidak dilacak dalam unit. Di masukan ini hanya gas dan air yang punya hari barang dalam proses.
- Biaya selesai = biaya produksi + saldo barang dalam proses bulan lalu − saldo barang dalam proses akhir − varians produksi per produk (K-36, nol).

Input: L3.OPS78.HARI_WIP_E3 (mengisi L2.E3.HARI_WIP; jangan mengisi L2.E3.HARI_WIP).
Saldo awal: L2.E3.SALDO_WIP per produk.

**K-35 Barang jadi dan beban pokok per produk: rata-rata tertimbang bulanan.** Per produk:
- Biaya rata-rata per unit = (saldo barang jadi Rp bulan lalu + biaya selesai) ÷ (stok barang jadi bulan lalu + volume produksi); bila penyebutnya nol, nol.
- Beban pokok produk = volume jual semua kanal × biaya rata-rata per unit.
- Penghapusan = unit dihapus × biaya rata-rata per unit (nol di masukan ini).
- Saldo barang jadi akhir = saldo bulan lalu + biaya selesai − beban pokok − penghapusan.

Biaya rata-rata per unit gas dan air juga menjadi harga transfer ke E10 (K-16).

**K-36 Varians produksi E3.** Varians = biaya produksi menurut buku besar − jumlah biaya produksi menurut kartu biaya, **hanya** di bulan berstatus AKTUAL; nol di bulan BP. Varians dibagi ke produk menurut porsi biaya produksi; jumlah biaya produksi semua produk wajib tidak nol (tidak dijaga).
Input: L2.E3.COGM_GL, L2.E3.COGM_KARTU (pembanding aktual; kosong).

**K-37 Beban pokok E3.** Beban pokok E3 = jumlah beban pokok semua produk (K-35, termasuk gas dan air yang dijual ke E10)
- \+ beban kapasitas menganggur E3 (K-31)
- \+ varians (K-36) + penghapusan barang jadi (K-35) + beban pokok produk ikutan (K-15)
- \+ deplesi dan amortisasi aset kelolaan + penambahan provisi pembongkaran (K-17a)
- \+ retribusi air baku (K-17b)
- \+ cukai, cadangan penurunan nilai, kemasan beredar, dan hak ambil-atau-bayar bahan (nol, K-17).

Akresi provisi **tidak** masuk beban pokok (beban keuangan, K-17a). Beban pokok di laporan dibentuk di K-242 dan K-243.

### E.2 Engine ritel (E10): kapasitas jaringan, pool layanan, dan beban pokok

**K-230 Kapasitas segmen jaringan dan utilisasi penentu.** Per segmen `w` (`jaringan gas`, `jaringan air`):
- Beban segmen = jumlah atas golongan dari (pelanggan ditagih per golongan × beban kapasitas per pelanggan golongan × porsi beban golongan di segmen itu).
- Utilisasi segmen = beban segmen ÷ kapasitas segmen bulan itu; bila kapasitas kosong, nol.
- Utilisasi penentu E10 = utilisasi segmen **tertinggi**. Segmen penentu (memo) adalah segmen dengan utilisasi itu.

Input: L3.OPS78.MUATAN_PEL_E10 (mengisi L2.E10.MUATAN_PEL), L3.OPS78.PORSI_SEGMEN_E10 (mengisi L2.E10.PORSI_SEGMEN), L3.OPS78.KAP_JARINGAN_E10 (mengisi L2.E10.KAP_JARINGAN). Jangan mengisi ketiga baris L2 itu.

**K-231 Pool biaya layanan E10.** Delapan pool, **berurutan** menurut nama anggota `g` E10 (bagian P):

| No | Pool | Isi | Sifat | Basis alokasi ke golongan |
|---|---|---|---|---|
| 1 | Biaya SDM operasi layanan | K-229b butir 5 | SEMI | jam tenaga layanan |
| 2 | Upah tidak langsung layanan | Biaya SDM kelompok TIDAK_LANGSUNG × porsi biaya bersama E10 | SEMI | jam tenaga layanan |
| 3 | Gaji staf layanan | Biaya SDM kelompok STAF_PABRIK × porsi biaya bersama E10 | TETAP | jam tenaga layanan |
| 4 | Penyusutan fasilitas layanan | (Penyusutan aset tetap + penyusutan aset hak guna bertujuan PABRIK) × porsi biaya bersama E10 | TETAP | jam sistem |
| 5 | Pusat data tagihan | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | jam sistem |
| 6 | Keamanan jaringan | Dasar × indeks inflasi | TETAP | jam tenaga layanan |
| 7 | Pemeliharaan jaringan distribusi umum | Bagian dasar: dasar × indeks inflasi | SEMI | pelanggan ditagih |
| 8 | Asuransi jaringan | Dasar × indeks inflasi | TETAP | jam sistem |

Basis per golongan: jam tenaga layanan (diisi), jam sistem (jam server atau kapasitas, diisi), dan pelanggan ditagih per golongan (K-211 butir 5). Luas per golongan diisi tetapi tidak dipakai pool mana pun. Pool 5 sampai 8 adalah **pool tunai E10**; jumlahnya (bagian dasar + bagian mengikuti kegiatan, K-232) ditambah biaya per pemakaian dan biaya dukungan (K-229) menjadi overhead tunai E10 (K-66, K-81, K-92).
Input: L3.OPS78.POOL_PUSAT_DATA_DASAR_E10 (mengisi L2.E10.POOL_PUSAT_DATA_DASAR), L3.OPS78.POOL_KEAMANAN_DASAR_E10 (mengisi L2.E10.POOL_KEAMANAN_DASAR), L3.OPS78.POOL_PEML_PLATFORM_DASAR_E10 (mengisi L2.E10.POOL_PEML_PLATFORM_DASAR), L3.OPS78.POOL_ASURANSI_DASAR_E10 (mengisi L2.E10.POOL_ASURANSI_DASAR), L3.OPS78.JAM_ORANG_PLAN_E10 (mengisi L2.E10.JAM_ORANG_PLAN), L3.OPS78.JAM_MESIN_PLAN_E10 (mengisi L2.E10.JAM_MESIN_PLAN), L3.OPS78.LUAS_PLAN_E10 (mengisi L2.E10.LUAS_PLAN). Jangan mengisi ketujuh baris L2 itu.

**K-232 Bagian pool E10 yang mengikuti kegiatan (tarif pool).** Pool 5 dan 7 punya tarif pada harga Desember 2026:
- Pool 5, bagian mengikuti kegiatan = tarif per jam sistem × jumlah jam sistem semua golongan × indeks inflasi × (1 + skenario energi).
- Pool 7, bagian mengikuti kegiatan = tarif per pelanggan × jumlah pelanggan ditagih semua golongan × indeks inflasi.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan; jumlah ini yang dibayar.
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap, faktor serap, dan alokasi (K-233 sampai K-235).
- Bagian mengikuti kegiatan dibebankan **langsung** ke golongan tanpa faktor serap: pool 5 menurut porsi jam sistem golongan, pool 7 menurut porsi pelanggan ditagih golongan. Bila jumlah basisnya nol, bagian itu tidak dibebankan.

Input: L2.E10.POOL_PUSAT_DATA_TARIF, L2.E10.POOL_PEML_PLATFORM_TARIF.

**K-233 Pemisahan variabel dan tetap E10.** Bagian variabel pool = nilai pool (pool 5 dan 7: bagian dasar saja) × porsi variabel pool itu; sisanya tetap. Di masukan ini porsi variabel diisi untuk pool 2, 5, dan 7. Pool tanpa porsi variabel seluruhnya tetap, **termasuk pool 1** walaupun sifatnya SEMI.
Input: L3.OPS78.POOL_VAR_PCT_E10 (mengisi L2.E10.POOL_VAR_PCT; jangan mengisi L2.E10.POOL_VAR_PCT).

**K-234 Faktor serap dan beban kapasitas menganggur E10.** Faktor serap = yang lebih kecil antara 1 dan (utilisasi penentu E10 (K-230) ÷ utilisasi kapasitas normal E10). Bagian tetap yang diserap = bagian tetap tiap pool × faktor serap. Bagian tetap yang tidak terserap menjadi beban kapasitas menganggur E10 di beban pokok bulan itu. Faktor serap E10 terpisah dari faktor serap E3: dasarnya beban jaringan pelanggan, bukan jam mesin instalasi. Utilisasi kapasitas normal wajib tidak nol (tidak dijaga).
Input: L3.OPS78.KAP_NORMAL_E10 (mengisi L2.E10.KAP_NORMAL; jangan mengisi L2.E10.KAP_NORMAL).

**K-235 Alokasi pool E10 ke golongan.**
1. Kumpulkan delapan pool (K-231; pool 5 dan 7 bagian dasar saja).
2. Pecah tiap pool (K-233), lalu hitung faktor serap (K-234).
3. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke golongan menurut porsi basis golongan itu. Bila jumlah basis suatu pool nol, (variabel + tetap terserap) pool itu ditambahkan ke beban kapasitas menganggur.
4. Tambahkan bagian mengikuti kegiatan per golongan (K-232). Hasilnya adalah **overhead per golongan**.

Kontrol: jumlah overhead semua golongan + beban kapasitas menganggur E10 = jumlah nilai delapan pool (bagian dasar) + bagian mengikuti kegiatan.

**K-236 Varians beban pokok E10.** Varians = beban pokok menurut buku besar − jumlah beban pokok menurut kartu biaya per golongan, **hanya** di bulan berstatus AKTUAL; nol di bulan BP.
Input: L2.E10.BIAYA_GL, L2.E10.BIAYA_KARTU (pembanding aktual; kosong).

**K-237 Beban pokok E10.**
- Beban pokok langsung per golongan = biaya per pemakaian + biaya dukungan (K-229) + overhead per golongan (K-235) + iuran badan pengatur (K-224) + beban garansi (K-229d).
- Beban pokok E10 = jumlah beban pokok langsung semua golongan
  - \+ beban pokok perangkat bundel (K-228 butir 3)
  - \+ biaya pasokan dari instalasi (K-229a)
  - \+ amortisasi perangkat lunak (K-229c)
  - \+ penyusutan perangkat dipasang (K-228 butir 5)
  - \+ beban kapasitas menganggur E10 (K-234)
  - \+ varians (K-236)
  - \+ penambahan provisi kontrak merugi (K-229d, nol).

Amortisasi komisi dan komisi perpanjangan tidak masuk beban pokok (K-223). Beban pokok di laporan dibentuk di K-242 dan K-243.

### E.3 Aliran antar-engine dan lingkup

**K-240 Lingkup kanal.** Lapis umum memakai kelima kanal dengan urutan `ritel gas`, `ritel air`, `distribusi ritel sendiri`, `pengguna transmisi pihak ketiga`, `penyewa terminal pihak ketiga`. Kanal-kanal ini menjadi dasar piutang, cadangan kerugian, hari piutang, porsi kena PPN, komisi lapis umum, pengiriman, listing, dan uang muka pelanggan lapis umum.
- E10 hanya mengisi `ritel gas` dan `ritel air`; E3 hanya mengisi `distribusi ritel sendiri`, `pengguna transmisi pihak ketiga`, dan `penyewa terminal pihak ketiga`. Kedua engine mendaftar kelima kanal, tetapi kanal milik engine lain kosong (cek kepemilikan kanal, memo, nol).
- Angka per kanal yang dibaca lapis umum (pendapatan neto, dasar piutang, dasar PPN, unit terjual untuk pengiriman) = angka E3 kanal itu + angka E10 kanal itu.
- "Unit terjual" untuk pengiriman: volume jual E3 (m3, termasuk kanal internal) atau pelanggan ditagih E10.

**K-241 Biaya bersama lapis umum.** Biaya berikut dibagi ke kedua engine dengan porsi biaya bersama E3 dan E10 (masukan: 0,55 dan 0,45; jumlahnya harus 1):
- biaya SDM kelompok LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK (K-58);
- penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64).

Bagian masing-masing engine:
- E3: LANGSUNG ke upah langsung per produk (K-33); TIDAK_LANGSUNG, STAF_PABRIK, dan penyusutan PABRIK ke pool 1, 2, dan 3 (K-29).
- E10: LANGSUNG ke tenaga layanan (K-229b) lalu pool 1; TIDAK_LANGSUNG ke pool 2; STAF_PABRIK ke pool 3; penyusutan PABRIK ke pool 4 (K-231).

Biaya SDM LANGSUNG memuat upah harian yang berasal dari tahap terminal E3 (K-52), jadi 45% upah itu ikut dipikul E10. Lapis umum tidak membebankan biaya bersama ini di tempat lain. Bila jumlah kedua porsi bukan 1, sebagian biaya hilang dari laba rugi atau terhitung dua kali, dan cek biaya bersama (memo) tidak nol.
Input: L3.OPS78.PORSI_BERSAMA_E3 (mengisi L2.E3.PORSI_BERSAMA), L3.OPS78.PORSI_BERSAMA_E10 (mengisi L2.E10.PORSI_BERSAMA). Jangan mengisi kedua baris L2 itu.

**K-242 Penjualan internal dan eliminasi.** Gas dan air olahan E3 diserahkan ke jaringan ritel sendiri.
- Penjualan internal = jumlah atas kanal dari (pendapatan neto kanal E3 × porsi penjualan internal kanal itu) + jumlah yang sama untuk E10. Di masukan ini hanya kanal `distribusi ritel sendiri` E3 berporsi 1; porsi E10 kosong. Jadi penjualan internal = pendapatan neto gas dan air di kanal itu = beban pokok gas dan air E3 (K-16, K-35).
- Di sisi E10, penyerahan itu dicatat sebagai biaya pasokan (K-229a), yang dibuat sama dengan penjualan internal selama volume masuk jaringan tidak nol.

Eliminasi di lapis umum (sekali):
- Pendapatan bersih = jumlah pendapatan neto semua kanal kedua engine + pendapatan sampingan − penjualan internal.
- Beban pokok = beban pokok E3 + beban pokok E10 − penjualan internal. Sesudah eliminasi, biaya gas dan air yang dijual ritel tercermin di beban pokok E3, bukan di biaya pasokan E10.
- Dasar piutang dan dasar PPN keluaran setiap kanal sudah dikalikan (1 − porsi penjualan internal kanal itu) di engine pemiliknya (K-14, K-222).
- Pembelian bersih untuk PPN masukan dan utang usaha bahan = pembelian bahan E3 + pembelian perangkat E10 + biaya pasokan E10 − penjualan internal (K-81, K-91). Karena biaya pasokan sama dengan penjualan internal, pembelian bersih = pembelian bahan E3 + pembelian perangkat E10. Bila keduanya tidak sama, selisihnya ikut menjadi pembelian bersih (boleh negatif).

Komisi lapis umum (K-41) memakai pendapatan neto kanal **sebelum** eliminasi.
Input: L2.E10.PORSI_INTERNAL (kosong). Porsi E3: K-16.

**K-243 Penjumlahan ekspor kedua engine ke lapis umum.** Setiap angka yang dibaca lapis umum dari engine adalah jumlah angka E3 dan E10:

| Angka di lapis umum | E3 | E10 |
|---|---|---|
| Pendapatan neto per kanal | K-14 (+ pendapatan progres, nol) | K-216 |
| Pendapatan sampingan tunai | penjualan produk ikutan (nol) | nol |
| Penjualan internal (K-242) | kanal `distribusi ritel sendiri` | nol |
| Beban pokok | K-37 | K-237 |
| Beban penjualan engine (K-44) | beban penjualan khusus + beban olah ikutan (nol) | amortisasi komisi + komisi perpanjangan |
| Bagian beban penjualan engine tanpa PPN dan utang | nol | amortisasi komisi |
| Overhead tunai (K-66, K-81, K-92) | pool 4–10 termasuk bagian mengikuti kegiatan + energi proses | pool 5–8 termasuk bagian mengikuti kegiatan + biaya per pemakaian + biaya dukungan |
| Pembelian (K-81, K-91) | pembelian bahan Rp | pembelian perangkat Rp + biaya pasokan |
| Dasar PPN masukan engine tanpa utang (K-81) | pengeluaran aset kelolaan | pengadaan perangkat dipasang |
| Persediaan (K-94) | bahan + barang dalam proses + barang jadi + ikutan (+ pita, − cadangan; nol) | perangkat untuk dijual |
| Aset operasi lain (K-95) | aset kontrak (nol) | pendapatan belum ditagih + aset kontrak bundel + aset komisi |
| Liabilitas operasi lain (K-96) | provisi pembongkaran + utang retribusi (+ liabilitas kontrak, utang cukai, jaminan kemasan; nol) | saldo prabayar + biaya sambung ditangguhkan + utang iuran + provisi garansi + provisi kontrak merugi |
| Upah harian kelompok LANGSUNG (K-52) | upah harian + biaya shift tambahan | nol |
| Aset tetap engine (K-102) | aset kelolaan (+ kemasan beredar, nol) | perangkat lunak dalam pengembangan + siap pakai + perangkat dipasang |
| Belanja aset tetap engine (K-103) | pengeluaran aset kelolaan | kapitalisasi pengembangan (nol) + pengadaan perangkat dipasang |
| Penyusutan engine (K-101) | deplesi aset kelolaan (+ kemasan, nol) | amortisasi perangkat lunak + penyusutan perangkat dipasang |
| Beban keuangan engine (K-100) | akresi provisi (+ jaminan cukai, nol) | nol |
| Pendapatan (beban) lain-lain engine (K-100) | jaminan kemasan hangus (nol) | − beban penelitian (nol) |
| Kebutuhan operator dan pekerja harian (memo) | operator per tahap; pekerja harian | (jam operasi + jam fase) ÷ jam produktif; nol |

Pos ekspor lain (investasi, pendapatan investasi, PPh final, koreksi fiskal, kas dibatasi, bunga dikapitalisasi, pelepasan aset engine) nol di kedua engine.

---

## F. Beban penjualan

**K-40† Pengiriman.** "Unit terjual" per kanal (K-240) dikalikan ongkos kirim per unit kanal itu:
- kanal E3: volume jual (m3, sebelum retur, termasuk kanal internal);
- kanal E10: pelanggan ditagih.

Tidak diindeks. Pengiriman kena PPN masukan dan masuk utang lain-lain. Di masukan ini isiannya kosong.
Input: L1.8.KIRIM_UNIT.

**K-41† Komisi.** Pendapatan neto kanal sebelum eliminasi internal (K-14, K-216, K-242) × persen komisi kanal itu. Komisi ini berbeda dari komisi sambungan E10 yang dikapitalisasi (K-223). Di masukan ini persen komisi kosong. Komisi ini dibayar tunai di bulan yang sama, tanpa PPN masukan dan tanpa utang.
Input: L1.8.KOMISI_PCT.

**K-42 Promosi.** Dasar promosi × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.PROMOSI_DASAR.

**K-43 Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Beban penjualan terdiri atas:
- pengiriman (K-40), komisi (K-41), promosi, dan listing;
- biaya SDM kelompok JUAL dan penyusutan aset tetap dan aset hak guna bertujuan JUAL;
- beban kerugian piutang (K-90);
- beban penjualan engine (K-243): beban penjualan khusus dan beban olah ikutan E3 (nol), amortisasi komisi sambungan E10, dan komisi perpanjangan E10 (nol) (K-223).

Dari beban penjualan engine, hanya amortisasi komisi yang tidak masuk dasar PPN masukan dan utang lain-lain. Tidak ada biaya retur.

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
- LANGSUNG: operator instalasi dan tenaga layanan jaringan, dipikul kedua engine (K-241);
- TIDAK_LANGSUNG: supervisor dan administrasi operasi, dipikul kedua engine;
- STAF_PABRIK: staf teknik instalasi dan jaringan, dipikul kedua engine;
- JUAL;
- UMUM.

Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di OPS-78). Pekerja harian tidak dihitung per orang; biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG, dan hanya berasal dari E3. E10 tidak punya upah harian.
1. Upah harian engine = (jam orang di tahap berbasis JAM (K-22) × tarif jam harian + jumlah atas tahap berbasis BORONG dari unit **keluar** tahap × tarif borongan tahap itu, dengan tarif borongan per produk bila diisi) × indeks upah × (1 + skenario upah). Tahap berbasis BULANAN tidak menimbulkan upah harian; operatornya dibayar lewat gaji bulanan LANGSUNG. Di masukan ini hanya terminal berbasis JAM, dan tidak ada tahap BORONG.
2. Upah harian kelompok LANGSUNG di lapis umum = butir 1 + biaya shift tambahan semua tahap (K-22a).

Upah ini masuk biaya SDM LANGSUNG, lalu dibagi ke kedua engine (K-241).
Input: L3.OPS78.BASIS_UPAH_E3 (mengisi L2.E3.BASIS_UPAH), L1.9.TARIF_JAM_HARIAN; tarif borongan: K-17.

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok. Pada bulan pembayaran THR (nomor bulan kalender 1–12), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54 Bonus.** Sama dengan THR, memakai faktor bonus dan bulan bonus.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55† BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas. Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur. Iuran bagian karyawan dan potongan PPh 21 tidak dimodelkan terpisah. Iuran atas pekerja harian, borongan, dan biaya shift tambahan tidak dihitung (lingkup model).
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian kelompok itu (K-52 butir 2, termasuk biaya shift; hanya LANGSUNG) bulan itu) × hari gaji belum dibayar ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum (tidak dialokasi ke pabrik) dan bersifat nonkas. Pembayaran pesangon mengurangi liabilitas dan kas. Pengukuran kembali (positif = liabilitas naik) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian (K-52 butir 2, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tiga kelompok pertama dibagi ke kedua engine menurut porsi biaya bersama (K-241). Tujuannya:
- LANGSUNG: bagian E3 ke upah langsung per produk (K-33); bagian E10 ke tenaga layanan (K-229b) lalu pool 1 E10;
- TIDAK_LANGSUNG: ke pool 1 E3 dan pool 2 E10;
- STAF_PABRIK: ke pool 2 E3 dan pool 3 E10;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60 Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil dari register aset (saldo per 31 Des 2026). Nilai ini sama dengan saldo pembuka neraca untuk aset itu.
Input: L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61 Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis. Aset dalam penyelesaian tidak disusutkan. Penyusutan per tujuan:
- PABRIK (instalasi, pipa transmisi dan jaringan, perluasan jaringan): dibagi ke pool 3 E3 dan pool 4 E10 menurut porsi biaya bersama (K-241); bagian E3 lalu ke biaya produk (sebagian melekat di barang dalam proses) atau beban kapasitas menganggur, bagian E10 ke beban pokok lewat overhead atau beban kapasitas menganggur;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

Aset kelolaan E3 (K-17a) dan perangkat dipasang E10 (K-228) bukan bagian register ini.
Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63 Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64 Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka. Aset hak guna awal sama besar.
- Pada bulan mulai: aset hak guna dan liabilitas bertambah sebesar nilai itu, pembayaran pertama langsung mengurangi liabilitas, dan bunga bulan itu nol.
- Bulan berikutnya: bunga = saldo liabilitas akhir bulan lalu × tarif ÷ 12; liabilitas akhir = awal + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa, dengan tujuan yang sama seperti K-62.
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka biaya dibayar di muka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ masa manfaat yang diisi, atau ÷ sisa masa saldo awal bila sisa masa itu diisi. Cicilan berhenti saat saldo pembuka habis.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead tunai engine) bulan itu × hari akrual ÷ hari kalender.

**Overhead tunai engine** terdiri atas:
- E3: pool 4 sampai 10, bagian dasar dan bagian mengikuti kegiatan (K-29, K-29a), ditambah energi proses (K-28);
- E10: pool 5 sampai 8, bagian dasar dan bagian mengikuti kegiatan (K-231, K-232), ditambah biaya per pemakaian dan biaya dukungan (K-229).

Yang **tidak** masuk dasar akrual: pembelian bahan dan perangkat, biaya pasokan, retribusi, iuran badan pengatur, garansi, deplesi, provisi engine, komisi sambungan, dan biaya shift. Akrual tanpa PPN. Lihat juga K-92: hari akrual dan hari utang lain-lain adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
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

**K-80† PPN keluaran.** Terutang pada bulan penyerahan, tagihan, atau penerimaan kas prabayar. Dasar per kanal:
- kanal E3: pendapatan neto kanal (K-14) × (1 − porsi penjualan internal kanal itu), ditambah selisih dasar PPN harga jual eceran (nol, K-17). Kanal internal berdasar nol;
- kanal E10: jumlah atas golongan dari (tagihan terbit + kas diterima di muka) × (1 − porsi penjualan internal E10) (K-222).

Dasar E10 **tidak** sama dengan pendapatan neto: dasar prabayar adalah kas diterima, dan pendapatan kedaluwarsa tidak dikenai PPN lagi.

PPN keluaran = (jumlah atas kanal dari (dasar × porsi kena PPN kanal itu) + penjualan produk ikutan E3 (nol, seluruhnya kena PPN)) × tarif PPN. Di masukan ini kanal ritel gas dan ritel air berporsi kena PPN nol dan kanal jasa pihak ketiga berporsi 1. Hasil pelepasan aset tidak dikenai PPN keluaran.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar terdiri atas:
- pembelian engine bersih: pembelian bahan E3 (K-26) + pembelian perangkat E10 (K-228) + biaya pasokan E10 (K-229a) − penjualan internal (K-242). Karena biaya pasokan sama dengan penjualan internal, angka ini = pembelian bahan E3 + pembelian perangkat E10;
- dasar pembelian non-bahan;
- belanja modal register aset (K-61);
- dasar PPN masukan engine tanpa utang: pengeluaran aset kelolaan E3 (K-17a) + pengadaan perangkat dipasang E10 (K-228).

Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead tunai engine (K-66) + pengiriman (K-40) + promosi + listing + beban penjualan engine kecuali amortisasi komisi (K-44). PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan. Satu porsi berlaku untuk semua jenis pembelian.

Tidak masuk dasar PPN masukan:
- gaji, upah, biaya shift, BPJS, dan komisi lapis umum;
- retribusi air baku, iuran badan pengatur, garansi, penambahan dan akresi provisi engine, deplesi;
- komisi sambungan yang dikapitalisasi dan amortisasinya;
- biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, penyusutan, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96).

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Jadi beban bulanan bisa negatif bila laba kumulatif turun. Koreksi fiskal positif menambah penghasilan kena pajak. Rugi fiskal awal adalah angka tetap untuk setahun.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86 PPh final.** Tidak ada penghasilan final di OPS-78 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = dasar tagihan engine kanal itu bulan itu × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Dasar tagihan per kanal:
- kanal E3: pendapatan neto kanal × (1 − porsi penjualan internal), jadi kanal internal tidak berpiutang;
- kanal E10: jumlah tagihan terbit atas golongan (K-222) × (1 − porsi penjualan internal E10). Bagian prabayar dan pendapatan yang belum ditagih tidak menimbulkan piutang; kompensasi tarif menimbulkan piutang pada bulan ditagih.

Penjualan produk ikutan tidak menimbulkan piutang. Cadangan kerugian kanal = saldo piutang kanal × persen cadangan. Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (disajikan di beban penjualan). Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91† Utang usaha bahan.** Saldo = pembelian engine bersih (K-81: pembelian bahan E3 + pembelian perangkat E10 + biaya pasokan E10 − penjualan internal) bulan itu × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal, pengeluaran aset kelolaan E3, dan pengadaan perangkat dipasang E10 tidak menimbulkan utang. Amortisasi komisi E10 tidak masuk dasar ini.
Input: L1.14.DPO_LAIN.

**K-93† Uang muka.** Uang muka pelanggan lapis umum (per kanal) dan uang muka pemasok lapis umum diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Keduanya **menambah**, bukan menggantikan, saldo prabayar E10 (K-220). Di masukan ini keduanya kosong.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Persediaan = saldo bahan E3 (K-27) + barang dalam proses E3 (K-34) + barang jadi E3 (K-35) + produk ikutan E3 (nol) + pita dan cukai melekat (nol) − cadangan penurunan nilai (nol) + persediaan perangkat untuk dijual E10 (K-228).

**K-95† Aset modal kerja.** (Piutang dana talangan tidak dipakai di OPS-78; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Aset modal kerja = piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine + piutang talangan (nol) + uang muka pemasok lapis umum + biaya dibayar di muka + PPh final dibayar di muka (nol).

**Aset operasi lain engine** (K-243):
- E3: aset kontrak dan hak ambil-atau-bayar bahan (nol, K-17);
- E10: pendapatan belum ditagih (K-221), aset kontrak bundel (K-215a), dan aset komisi sambungan (K-223).

**PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96).

**K-96† Liabilitas modal kerja.** Liabilitas modal kerja = utang usaha bahan (K-91) + utang lain-lain + uang muka pelanggan lapis umum + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi umum + liabilitas operasi lain engine.

**Liabilitas operasi lain engine** (K-243):
- E3: provisi pembongkaran (K-17a) dan utang retribusi (K-17b), serta liabilitas kontrak, utang cukai dan pajak rokok, dan jaminan kemasan (nol);
- E10: saldo prabayar (K-220), biaya sambung ditangguhkan (K-215b), utang iuran badan pengatur (K-224), provisi garansi (K-229d), dan provisi kontrak merugi (nol).

Saldo PPN atau PPh yang lebih bayar masuk sebagai angka negatif dan mengurangi pos ini. Karena itu pemakaian provisi pembongkaran, klaim garansi, dan setoran retribusi dan iuran keluar sebagai kas lewat perubahan pos ini.

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-242: jumlah pendapatan neto kedua engine + pendapatan sampingan − penjualan internal)
- − Beban pokok penjualan (K-242: beban pokok E3 + beban pokok E10 − penjualan internal)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset register (K-63) + input lain-lain − beban provisi umum + pendapatan (beban) lain-lain engine (nol, K-243)
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman + bunga sewa + **akresi provisi pembongkaran E3** (K-17a) − pendapatan bunga − laba selisih kurs
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap register + penyusutan aset hak guna + deplesi aset kelolaan E3 (K-17a) + amortisasi perangkat lunak E10 (K-229c) + penyusutan perangkat dipasang E10 (K-228). Jumlah ini adalah **seluruh** penyusutan yang terjadi bulan itu, termasuk bagian yang masih melekat di barang dalam proses dan yang dibebankan lewat beban kapasitas menganggur. EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset terdiri atas:
  - kas dan aset modal kerja (K-95);
  - nilai buku aset tetap register, aset dalam penyelesaian, dan aset hak guna;
  - aset tetap engine: aset kelolaan E3 (K-17a) + perangkat lunak dalam pengembangan dan siap pakai E10 (K-229c) + nilai buku perangkat dipasang E10 (K-228);
  - saldo pajak tangguhan neto (**bertanda**, K-85; saldo negatif mengurangi jumlah aset);
  - kas dibatasi dan nilai wajar derivatif (nol, K-68).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset
  - − kenaikan aset modal kerja (K-95, termasuk persediaan, piutang neto, pendapatan belum ditagih, aset kontrak bundel, aset komisi, dan biaya dibayar di muka)
  - \+ kenaikan liabilitas modal kerja (K-96)
  - \+ penyesuaian pengukuran kembali imbalan kerja (pos nonkas yang ikut mengubah liabilitas imbalan kerja)
  - − laba selisih kurs nonkas
  - − perubahan nilai wajar derivatif di laba rugi + kas derivatif

  Karena itu pos-pos berikut berada di arus kas operasi:
  - bunga pinjaman, bunga sewa, dan pajak;
  - PPN atas pembelian, termasuk PPN atas belanja modal, aset kelolaan, dan perangkat dipasang;
  - kas prabayar dan biaya sambung E10;
  - komisi sambungan yang dikapitalisasi;
  - realisasi provisi pembongkaran, klaim garansi, retribusi, dan iuran;
  - pembayaran biaya dibayar di muka.
- **Investasi** = hasil pelepasan aset tetap register − belanja modal register (tanpa PPN) − pengeluaran aset kelolaan E3 (K-17a) − kapitalisasi pengembangan E10 (nol) − pengadaan perangkat dipasang E10 (K-228).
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

Setiap pos rincian dihitung per bulan menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L2.E3.PDPT_NETO | Pendapatan neto E3 per produk dan kanal (K-14): kotor − potongan − klaim − retur, termasuk kanal internal `distribusi ritel sendiri`; **tidak** dikurangi eliminasi penjualan internal. |
| L2.E3.INPUT_UNIT | Input produksi per produk (K-21 butir 5): unit masuk rantai di tahap `penerimaan`, termasuk untuk produk jasa yang tidak melalui tahap itu; **tidak** dikurangi proses ulang (proses ulang hanya mengurangi bahan, K-24). |
| L2.E3.UTIL_PENENTU | Utilisasi tertinggi di antara empat tahap E3 (K-22), dari jam tersedia shift dasar; **tidak** memakai jam shift tambahan. |
| L2.E3.FAKTOR_SERAP | Faktor serap overhead tetap E3 (K-31), paling besar 1; **tidak** terkait faktor serap E10. |
| L2.E3.IDLE | Beban kapasitas menganggur E3 (K-31, K-32): bagian tetap pool E3 yang tidak terserap ditambah pool tanpa basis; **tidak** termasuk beban kapasitas menganggur E10. |
| L2.E3.UPAH_VARIABEL | Upah harian E3 (K-52 butir 1): jam orang di tahap berbasis JAM × tarif jam harian (+ borongan) × indeks upah × (1 + skenario upah); **tidak** termasuk biaya shift tambahan (K-22a). |
| L2.E3.PAKAI_M | Pemakaian per bahan E3 dalam satuan bahan (K-24): jumlah atas produk sesudah proses ulang dan selisih pemakaian; **tidak** termasuk target stok. |
| L2.E3.BELI_RP | Nilai pembelian bahan E3 (K-26): unit dibeli × harga sesudah kurs, refaksi, dan skenario, tanpa PPN; **tidak** termasuk biaya pasokan E10 atau perangkat E10. |
| L2.E3.SALDO_BAHAN | Saldo persediaan bahan E3 akhir bulan dalam rupiah (K-27), termasuk material pipa dan meter yang tidak bergerak; **tidak** termasuk persediaan perangkat E10. |
| L2.E3.ENERGI | Biaya energi proses per produk E3 (K-28), diindeks inflasi; **tidak** termasuk pool listrik instalasi (pool 4) dan bagian mengikuti kegiatannya. |
| L2.E3.POOL_GERAK_TOTAL | Jumlah bagian mengikuti kegiatan pool 4, 5, dan 6 E3 (K-29a); **tidak** termasuk bagian dasar pool itu dan tidak termasuk bagian mengikuti kegiatan E10. |
| L2.E3.OVH_PRODUK | Overhead per produk E3 (K-32): alokasi sepuluh pool (variabel + tetap terserap) + bagian mengikuti kegiatan; **tidak** termasuk beban kapasitas menganggur, energi proses, dan upah langsung. |
| L2.E3.UPAH_PRODUK | Upah langsung per produk E3 (K-33): biaya SDM LANGSUNG seluruhnya × porsi E3 menurut jam orang, termasuk upah harian dan biaya shift; **tidak** termasuk bagian E10. |
| L2.E3.BIAYA_PROD | Biaya produksi per produk E3 (K-34): bahan + upah langsung + energi + overhead − kredit ikutan; **tidak** termasuk perubahan barang dalam proses, retribusi, deplesi, dan provisi. |
| L2.E3.SALDO_WIP | Saldo barang dalam proses akhir per produk (K-34) = biaya produksi bulan itu × hari barang dalam proses ÷ hari kalender; **tidak** dilacak dalam unit. |
| L2.E3.HPP_UNIT | Biaya rata-rata per unit barang jadi E3 (K-35), sesudah perubahan barang dalam proses; sama dengan harga transfer gas dan air (K-16); **tidak** termasuk retribusi dan beban kapasitas menganggur. |
| L2.E3.HPP | Beban pokok per produk E3 (K-35) = volume jual semua kanal × biaya rata-rata per unit, termasuk gas dan air yang dijual ke E10; **tidak** dikurangi eliminasi. |
| L3.OPS78.RETRIBUSI_AIR | Retribusi air baku (K-17b) = pemakaian air baku × tarif retribusi; **tidak** termasuk harga air baku dan tidak masuk biaya produksi. |
| L2.E3.SALDO_ASET_LAIN | Saldo aset instalasi kelolaan E3 akhir bulan (K-17a) = awal + pengeluaran − deplesi; **tidak** termasuk register aset tetap lapis umum. |
| L2.E3.SALDO_PROVISI_LAIN | Saldo provisi pembongkaran E3 akhir bulan (K-17a) = awal + penambahan + akresi − realisasi; **tidak** termasuk provisi umum lapis umum. |
| L2.E3.IF_PDPT_INTERNAL | Penjualan internal E3 (K-242) = pendapatan neto kanal `distribusi ritel sendiri` × porsi internal; **tidak** termasuk jasa pihak ketiga. |
| L2.E3.IF_HPP | Beban pokok E3 yang dikirim ke lapis umum (K-37), sebelum eliminasi; termasuk retribusi, deplesi, penambahan provisi, dan beban kapasitas menganggur E3; **tidak** termasuk akresi provisi. |
| L2.E10.PEL_TAGIH | Pelanggan ditagih per golongan dan kanal (K-211 butir 4); **tidak** sama dengan pelanggan akhir, karena pelanggan baru hanya dihitung sebesar porsi bulan ditagih. |
| L2.E10.PDPT_PAKAI | Pendapatan pemakaian tarif blok (K-213) = pelanggan ditagih × tagihan pemakaian per pelanggan; **tidak** termasuk abonemen, kompensasi, dan diskon. |
| L2.E10.PDPT_KOMPENSASI | Kompensasi tarif dari pemerintah (K-214a) = volume tertagih × kompensasi per m3; **tidak** dikurangi diskon atau kredit SLA. |
| L2.E10.PDPT_PERANGKAT | Pendapatan pipa sambung bundel pada penyerahan (K-215a) = unit bundel × harga hasil alokasi; **tidak** sama dengan perangkat ditagih dan tidak dikurangi realisasi aset kontrak. |
| L2.E10.ASET_BUNDEL | Saldo aset kontrak bundel akhir (K-215a) = awal + pendapatan perangkat − perangkat ditagih − realisasi; **tidak** termasuk pendapatan belum ditagih. |
| L2.E10.PDPT_AKTIVASI | Pendapatan biaya sambung bulan itu (K-215b) = saldo ditangguhkan bulan lalu ÷ umur pelanggan; **tidak** termasuk biaya sambung yang ditagih bulan itu. |
| L2.E10.PDPT_NETO | Pendapatan neto E10 per golongan dan kanal (K-216): kotor (termasuk kompensasi, perangkat, biaya sambung, kedaluwarsa) − diskon − kredit SLA − realisasi bundel; **tidak** dikurangi iuran badan pengatur. |
| L2.E10.SALDO_MUKA | Saldo prabayar akhir (K-220); **tidak** termasuk biaya sambung ditangguhkan. |
| L2.E10.ASET_BELUM_TAGIH | Saldo pendapatan pascabayar belum ditagih (K-221), termasuk kompensasi; **tidak** termasuk pendapatan perangkat dan biaya sambung. |
| L2.E10.TAGIH | Tagihan terbit selain prabayar (K-222), sebelum PPN dan sebelum porsi internal; **tidak** termasuk kas prabayar diterima. |
| L2.E10.ASET_KOMISI | Saldo aset komisi sambungan akhir (K-223) = awal + dikapitalisasi − amortisasi; **tidak** termasuk komisi lapis umum (K-41). |
| L2.E10.PUNGUTAN | Iuran badan pengatur per golongan dan kanal (K-224) = pendapatan kotor × persen iuran kanal; **tidak** dihitung dari pendapatan neto. |
| L2.E10.HPP_PERANGKAT | Beban pokok perangkat bundel terjual (K-228 butir 3) = unit dijual × harga rata-rata persediaan; **tidak** termasuk pengadaan perangkat dipasang. |
| L2.E10.ASET_PERANGKAT | Nilai buku perangkat dipasang akhir (K-228 butir 5) = awal + pengadaan − penyusutan; **tidak** termasuk persediaan perangkat untuk dijual. |
| L2.E10.OVH_PLAN | Overhead per golongan E10 (K-235): alokasi delapan pool + bagian mengikuti kegiatan; **tidak** termasuk biaya per pemakaian, dukungan, iuran, dan beban kapasitas menganggur. |
| L2.E10.IDLE | Beban kapasitas menganggur E10 (K-234, K-235); **tidak** termasuk beban kapasitas menganggur E3. |
| L2.E10.IF_HPP | Beban pokok E10 yang dikirim ke lapis umum (K-237), termasuk biaya pasokan dari E3; **tidak** dikurangi eliminasi. |

### O.2 Isi akun TB laba rugi

Saldo TB akun laba rugi = jumlah arus Januari sampai bulan itu (tidak ada saldo pembuka laba rugi; horizon dalam satu tahun). Tanda mengikuti `KONTRAK.md`: debit positif, kredit negatif; pendapatan bersaldo kredit, kecuali akun potongan, klaim, dan retur (debit); beban bersaldo debit, kecuali KAPITALISASI_BIAYA dan BIAYA_DISERAP, akun pengurang beban yang bersaldo kredit. TB **tidak** memuat eliminasi penjualan internal: akun pendapatan E3 dan beban pokok kedua engine dicatat sebelum eliminasi (K-242); penjualan internal di `PENJUALAN` dan biaya pasokan di `K14_HPP_PASOKAN` saling menutup.

Biaya instalasi E3 (gaji, upah, BPJS, penyusutan, overhead, energi) dicatat penuh **menurut sifat** di akunnya masing-masing. Bagian yang dibebankan ke produk E3 dikeluarkan lagi lewat akun `BIAYA_DISERAP`, lalu kembali sebagai beban pokok di akun `HPP` saat produk terjual; selisih keduanya (di luar bahan) adalah perubahan barang dalam proses. Overhead dan biaya SDM E10 hanya tercatat menurut sifat, karena E10 tidak punya persediaan dan beban pokok per golongannya tidak punya akun sendiri. Jadi biaya kedua engine tidak tercatat dua kali, kecuali beban kapasitas menganggur.

| Akun | Engine atau lapis | Isi (arus bulanan yang dijumlah) |
|---|---|---|
| PENJUALAN | E3 | pendapatan kotor semua produk dan kanal E3, **termasuk** kanal internal (sebelum eliminasi) |
| POTONGAN, KLAIM, RETUR | E3 | K-11, K-12, K-13 |
| PDPT_SAMPINGAN, JUAL_KHUSUS, HPP_IKUTAN | E3 | nol (K-15, K-17) |
| HPP | E3 | beban pokok per produk E3 (K-35), termasuk gas dan air yang dijual ke E10 |
| IDLE | E3 + E10 | beban kapasitas menganggur E3 (K-31) + E10 (K-234) |
| BIAYA_DISERAP | E3 | − biaya konversi yang diserap ke persediaan = −(upah langsung E3 (K-33) + energi proses (K-28) + overhead per produk E3 (K-32: alokasi pool terserap + bagian mengikuti kegiatan)), jumlah semua produk E3 termasuk produk jasa. Pengurang beban: bertanda negatif (kredit), kumulatif sejak Januari. Dihitung dari **produksi** bulan itu, bukan penjualan. **Tidak** termasuk biaya bahan, beban kapasitas menganggur, dan biaya E10 mana pun; tidak dikurangi perubahan barang dalam proses |
| VARIANS, AFKIR | E3 (+ E10 untuk varians) | nol pada bulan BP |
| ENERGI | E3 | energi proses (K-28), menurut sifat |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | E3 | pool 4, 5, 6: bagian dasar + bagian mengikuti kegiatan |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | E3 | pool 7 sampai 10 |
| K3_DEPLESI, K3_BEBAN_PROVISI | E3 | deplesi aset kelolaan dan penambahan provisi (K-17a) |
| K3_AKRESI | E3 | akresi provisi (beban keuangan, K-17a) |
| K3_ROYALTI | E3 | retribusi air baku (K-17b) |
| K14_PDPT_LANGGANAN, K14_PDPT_PEMAKAIAN | E10 | abonemen (K-212) dan pendapatan pemakaian (K-213) |
| K14_PDPT_KOMPENSASI | E10 | kompensasi tarif (K-214a) |
| K14_PDPT_PERANGKAT, K14_POT_BUNDEL | E10 | pendapatan perangkat dan realisasi aset kontrak bundel (K-215a) |
| K14_PDPT_AKTIVASI | E10 | pendapatan biaya sambung (K-215b) |
| K14_PDPT_KEDALUWARSA | E10 | pendapatan saldo prabayar kedaluwarsa (K-220) |
| K14_POT_DISKON, K14_POT_SLA | E10 | diskon dan kredit SLA (K-214) |
| K14_HPP_PEMAKAIAN, K14_HPP_DUKUNGAN | E10 | biaya per pemakaian dan dukungan (K-229) |
| K14_HPP_PASOKAN | E10 | biaya pasokan dari E3 (K-229a), **sebelum** eliminasi |
| K14_HPP_PERANGKAT, K14_PENY_PERANGKAT | E10 | beban pokok pipa sambung dijual dan penyusutan perangkat dipasang (K-228) |
| K14_AMORT_PL | E10 | amortisasi perangkat lunak (K-229c) |
| K14_BEBAN_GARANSI, K14_HPP_PUNGUTAN | E10 | beban garansi (K-229d) dan iuran badan pengatur (K-224) |
| K14_OVH_PUSAT_DATA, K14_OVH_PEML_PLATFORM | E10 | pool 5 dan 7: bagian dasar + bagian mengikuti kegiatan |
| K14_OVH_KEAMANAN, K14_OVH_ASURANSI | E10 | pool 6 dan 8 |
| K14_KOMISI_AMORT | E10 | amortisasi komisi sambungan (K-223) |
| K14_PDPT_LISENSI, K14_PDPT_PEMELIHARAAN, K14_HPP_RUGI, K14_BEBAN_RD, K14_KOMISI_PERP | E10 | nol |
| KAPITALISASI_BIAYA | E10 | pengurang beban: biaya pengembangan yang dikapitalisasi ke perangkat lunak dalam pengembangan, semua fase (K-229b butir 4); bertanda negatif (kredit), kumulatif sejak Januari, tanpa saldo pembuka. **Tidak** termasuk komisi yang dikapitalisasi (K-223). Nol di masukan ini |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | lapis umum | kelima kelompok, sebelum dibagi ke engine (K-51 sampai K-55) |
| UPAH_HARIAN | lapis umum, dari E3 | upah harian E3 + biaya shift tambahan (K-52 butir 2) |
| IMBALAN, PROMOSI, CKPN_BEBAN, AMORT_PREPAID, JASA_MANAJEMEN | lapis umum | K-57, K-42, K-90, K-65, K-45 |
| GA_SEWA_KANTOR sampai GA_LAIN_UMUM | lapis umum | 14 pos beban umum tunai (K-45) |
| PENY, PENY_ROU | lapis umum | penyusutan register dan aset hak guna, semua tujuan (K-62, K-64) |
| BUNGA_BANK, BUNGA_SEWA, PDPT_BUNGA | lapis umum | K-70, K-71, K-64, K-100 |
| LABA_JUAL_ASET, LAIN_LAIN, PROVISI_BEBAN | lapis umum | K-63, K-100, K-67 |
| PAJAK_KINI, PAJAK_TANGGUHAN | lapis umum | K-83, K-85 |
| KIRIM, KOMISI, LISTING, PPH_FINAL, SELISIH_KURS, DERIVATIF_LR | lapis umum | nol di masukan ini |

`K3_BEBAN_HAK_BAHAN` (beban pokok ambil-atau-bayar bahan) dan akun neraca `K3_HAK_BAHAN` (uang muka hak ambil-atau-bayar bahan) bernilai nol karena blok itu kosong di paket ini (K-17).

**Kontrol TB** (berlaku tiap bulan):
1. Jumlah semua akun neraca = nol.
2. Jumlah semua akun laba rugi, termasuk `PAJAK_KINI` = − laba bersih kumulatif sejak Januari + saldo akun `IDLE`.

`IDLE` adalah satu-satunya akun reklasifikasi yang bernilai di paket ini. Isinya bagian overhead tetap E3 (K-31) dan E10 (K-234) yang tidak terserap, yang sudah tercatat di akun gaji, penyusutan, dan overhead, dan belum punya akun lawan. Karena itu hanya jumlah inilah yang tercatat dua kali di TB. Akun reklasifikasi E10 lain, `K14_BEBAN_RD`, nol di masukan ini.

### O.3 Pos memo yang tidak memengaruhi laporan

Pos analisis berikut adalah memo, rasio, cek, atau penjumlah ulang. Pos ini tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo di E3:**
- Kapasitas input per bulan (dengan dan tanpa shift tambahan), jam orang tersedia, kebutuhan operator per tahap, tahap penentu.
- Susut tak terpakai per tahap, unit keluar tahap, produk ikutan per tahap.
- Harga neto per unit, laba kotor per unit, dan margin per produk; bagian variabel beban pokok, upah variabel per produk, dan overhead variabel per produk. Bagian variabel beban pokok membagi dengan volume produksi (tidak dijaga).
- Selisih tarif borongan per produk (nol).
- Cek: kapasitas input, kapasitas jam mesin, jam orang, rendemen, neraca massa per tahap dan sepanjang rantai, kredit ikutan, mutasi bahan, barang jadi, ikutan, pita, cukai, cadangan, kemasan, alokasi habis. Cek massa hanya bermakna di bulan aktual.

**Memo di E10:**
- ARR = pelanggan akhir × abonemen setelah skenario × 12. ARR awal = pelanggan akhir bulan lalu × abonemen bulan lalu × 12; untuk Januari abonemen bulan lalu dibaca dari saldo awal. ARR hilang = pelanggan berhenti × abonemen bulan lalu × 12. Ekspansi = (pelanggan bulan lalu − berhenti) × (abonemen bulan itu − abonemen bulan lalu) × 12. Retensi pendapatan neto = (ARR awal − ARR hilang + ekspansi) ÷ ARR awal; nol bila ARR awal nol.
- Pendapatan berulang (K-216) dan pendapatan pascabayar (K-221) sebagai angka tersendiri.
- Laba kotor langsung per pelanggan; bagian variabel beban pokok dan overhead variabel per golongan.
- Utilisasi dan segmen penentu (K-230); volume tertagih total; susut jaringan dan persennya (K-229a).
- Kebutuhan orang tenaga layanan (K-229b).
- Cek: kapasitas segmen, kapitalisasi tidak melebihi biaya SDM, alokasi habis, mutasi perangkat.

**Memo di lapis khusus:**
- Ambil-atau-bayar pasokan: kekurangan volume terhadap minimum kontrak = minimum − pemakaian bahan, minimal nol; nilainya = kekurangan × harga bahan; bagian dapat ditebus kemudian (aset) dan sisanya (beban), serta per unit dipakai. **Belum dibukukan** (tidak masuk laporan).
- Selisih biaya pasang di atas biaya sambung ditagih: jumlah atas golongan dan kanal dari (jumlah biaya perolehan perangkat dipasang semua jenis − biaya sambung per pelanggan, minimal nol) × pelanggan baru. **Belum dibukukan.**
- Volume terjual, tarif rata-rata, porsi volume di blok progresif, abonemen per m3, volume per pelanggan per golongan.
- Biaya per m3 terjual per golongan = (beban pokok golongan + biaya pasokan per m3 × volume terjual golongan) ÷ volume terjual; laba kotor per m3. Biaya pasokan per m3 adalah satu tarif campuran gas dan air (K-229a), sehingga angka ini tidak menggambarkan biaya gas atau air masing-masing.
- Rendemen seluruh tahap per produk; utilisasi instalasi; biaya olah per m3 keluar; pemeliharaan jaringan per m3; penyusutan per m3 terjual; biaya sambung per pelanggan baru; hari tagih; retribusi per m3 terjual; pendapatan, utilisasi, dan biaya transmisi per m3 diangkut.
- Penjumlah ulang pos neraca dan laba rugi (persediaan bahan dan perangkat, beban pasokan, bahan kimia dan energi, pendapatan air dan gas, belum ditagih, kas, piutang, cadangan, kompensasi, aset dalam pengerjaan, biaya sambung ditangguhkan dan pendapatannya, uang jaminan, aset jaringan, pemeliharaan dan penyusutan jaringan, provisi pembongkaran, pendapatan dan biaya transmisi dan terminal).
- Cek porsi biaya bersama (= porsi E3 + porsi E10 − 1), cek kepemilikan kanal, dan cek volume pasok E3 terhadap volume masuk jaringan E10. Ketiganya nol di masukan ini.

Input lapis khusus yang hanya dipakai memo: L3.OPS78.VOL_MIN_KONTRAK, L3.OPS78.PORSI_TEBUS.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai:
- E3: susut terukur per tahap, pemakaian bahan menurut buku besar, biaya produksi menurut buku besar dan kartu biaya.
- E10: pelanggan dan pendapatan menurut sistem billing; saldo diterima di muka, persediaan perangkat, amortisasi, dan aset komisi menurut buku besar; susut menurut meter induk; beban pokok menurut buku besar dan kartu biaya.
- Lapis khusus: kehilangan menurut meter zona, volume pada tagihan pemasok, pendapatan menurut buku besar, aset ambil-atau-bayar menurut pemasok, volume uji meter, volume berita acara transmisi, dan stok opname bahan kimia.

Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L2.E3.SUSUT_UKUR, L2.E3.PAKAI_GL, L2.E10.PEL_BILLING, L2.E10.PDPT_BILLING, L2.E10.SALDO_MUKA_GL, L2.E10.PERSEDIAAN_GL, L2.E10.AMORT_GL, L2.E10.ASET_KOMISI_GL, L3.OPS78.SUSUT_UKUR_ZONA (mengisi L2.E10.SUSUT_METER; jangan mengisi L2.E10.SUSUT_METER), L3.OPS78.VOL_TAGIHAN_PEMASOK, L3.OPS78.PDPT_GL, L3.OPS78.ASET_TOP_PEMASOK, L3.OPS78.VOL_METER_UJI, L3.OPS78.VOL_BERITA_ACARA, L3.OPS78.STOK_OPNAME.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`). Lingkup `E3` dan `E10` mengisi dimensi engine itu; isinya menggantikan daftar di catatan baris DIMENSI lapis khusus.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kanal `c` | L1 | `ritel gas`, `ritel air`, `distribusi ritel sendiri`, `pengguna transmisi pihak ketiga`, `penyewa terminal pihak ketiga` (urutan ini) | kanal lapis umum (K-240) |
| kanal `c` | E3 dan E10 | kelima kanal yang sama | tiap engine hanya mengisi kanal miliknya (K-240) |
| produk `p` | E3 | `gas bumi olahan`, `air bersih olahan`, `jasa transmisi gas per volume`, `jasa transmisi gas kapasitas dipesan`, `jasa sewa tangki`, `jasa lewat terminal` | K-10 |
| tahap `s` | E3 | `penerimaan`, `pengolahan`, `transmisi`, `terminal` (**berurutan** hulu ke hilir); atribut basis upah `BULANAN`, `BULANAN`, `BULANAN`, `JAM` | K-20, K-21, K-52 |
| ikutan `b` | E3 | `produk ikutan olah tidak dipakai` | K-15, tidak hidup |
| bahan `m` | E3 | `gas dari pemasok`, `air baku`, `bahan kimia olah`, `material pipa dan meter` | K-24 sampai K-27 |
| energi `j` | E3 | `listrik instalasi`, `bahan bakar kompresor` | K-28 |
| kemasan `q` | E3 | `kemasan tidak dipakai` | K-17, tidak hidup |
| pool `g` | E3 | `upah tidak langsung instalasi`, `gaji staf instalasi`, `penyusutan instalasi dan jaringan`, `listrik instalasi`, `air instalasi`, `pemeliharaan mesin instalasi`, `pemeliharaan bangunan instalasi`, `rumah tangga instalasi`, `mutu dan laboratorium`, `asuransi instalasi` | sepuluh pool K-29, **berurutan** |
| golongan `o` | E10 | `rumah tangga gas`, `komersial dan industri gas`, `rumah tangga air`, `niaga dan industri air` | K-210 |
| blok `t` | E10 | `blok dasar`, `blok progresif` | urut dari volume rendah ke tinggi (K-213) |
| perangkat `v` | E10 | `meter pelanggan`, `pipa sambung pelanggan` | K-215a, K-228 |
| segmen `w` | E10 | `jaringan gas`, `jaringan air` | K-230 |
| jenis biaya `y` | E10 | `pemeliharaan jaringan distribusi`, `baca meter dan tagih` | K-229 |
| fase `h` | E10 | `fase teknologi tidak dipakai` | K-229b, tidak hidup |
| pool `g` | E10 | `biaya SDM operasi layanan`, `upah tidak langsung layanan`, `gaji staf layanan`, `penyusutan fasilitas layanan`, `pusat data tagihan`, `keamanan jaringan`, `pemeliharaan jaringan distribusi umum`, `asuransi jaringan` | delapan pool K-231, **berurutan** |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | `instalasi pengolahan gas dan air`, `pipa transmisi dan jaringan distribusi`, `perluasan jaringan pipa` (atribut `L1.11.TUJUAN=PABRIK`), `kendaraan operasional` (`JUAL`), `peralatan kantor` (`UMUM`) | K-60 sampai K-63 |
| sewa `l` | L1 | `tangki terminal sewaan`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E3.STASIUN, L2.E3.IKUTAN, L2.E3.PRODUK, L2.E3.KANAL, L2.E3.POOL, L2.E3.BAHAN, L2.E3.JENIS_ENERGI, L2.E3.KEMASAN, L2.E10.PAKET, L2.E10.KANAL, L2.E10.JENJANG, L2.E10.PERANGKAT, L2.E10.SEGMEN, L2.E10.JENIS_BIAYA, L2.E10.FASE, L2.E10.POOL (diisi lewat `anggota.csv` lingkup engine); L3.OPS78.PRODUK_E3, L3.OPS78.KANAL_E3, L3.OPS78.STASIUN_E3, L3.OPS78.IKUTAN_E3, L3.OPS78.BAHAN_E3, L3.OPS78.ENERGI_E3, L3.OPS78.KEMASAN_E3, L3.OPS78.POOL_E3, L3.OPS78.PAKET_E10, L3.OPS78.KANAL_E10, L3.OPS78.JENJANG_E10, L3.OPS78.PERANGKAT_E10, L3.OPS78.SEGMEN_E10, L3.OPS78.JENIS_BIAYA_E10, L3.OPS78.FASE_E10, L3.OPS78.POOL_E10 (catatannya diganti `anggota.csv`).

Hal yang berlaku untuk tabel di atas:
- Basis upah tahap ditulis dua kali dengan nilai sama: sebagai atribut anggota `s` dan sebagai isian lapis khusus `L3.OPS78.BASIS_UPAH_E3` (mengisi L2.E3.BASIS_UPAH; jangan mengisi L2.E3.BASIS_UPAH). Nilai teks ditulis persis `JAM`, `BORONG`, atau `BULANAN`.
- Penanda rute `L2.E3.TIDAK_LEWAT` diisi teks persis `YA` per pasangan produk dan tahap (K-21). Sel tanpa penanda berarti tahap dilalui.
- Dimensi `g` dipakai dua engine dengan nama pool berbeda; porsi variabel diisi menurut nama pool di lingkup engine masing-masing.
- Isian berdimensi `o,c` hanya bermakna pada pasangan golongan dan kanal yang sesuai (K-210 sampai K-216). Pasangan lain bernilai nol.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol). Pada masukan ini pembagi berikut bernilai nol:
- nilai rata-rata produk ikutan E3 (stok dan unit terbentuk nol, K-15): hasilnya nol, sehingga beban pokok ikutan nol;
- nilai rata-rata pita, pungutan melekat, cadangan, dan nilai neto kemasan E3: blok kosong, hasilnya nol (K-17).

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan). Pada masukan ini semuanya tidak nol, dan perhitungan tangan memakainya apa adanya:
- E3:
  - hasil kali rendemen efektif tahap hilir (K-21);
  - utilisasi kapasitas normal E3 (K-31);
  - jumlah jam orang semua produk (K-33);
  - jumlah biaya produksi semua produk (pembagi varians per produk, K-36);
  - volume produksi tiap produk (memo bagian variabel beban pokok);
  - hari kalender (barang dalam proses, target stok).
- E10:
  - umur pelanggan di **setiap** golongan (K-215a, K-215b, K-223);
  - harga jual berdiri sendiri perangkat + layanan berulang untuk setiap pasangan golongan dan jenis perangkat, termasuk meter (K-215a);
  - sisa umur perangkat dipasang setiap jenis (K-228);
  - umur manfaat perangkat lunak (K-229c);
  - jam operasi + jumlah jam fase (K-229b);
  - utilisasi kapasitas normal E10 (K-234).
- Lapis umum: hari kalender (dari `periode.csv`).

Pembagi lain dijaga di registry: harga rata-rata bahan dan perangkat, biaya rata-rata per unit barang jadi, harga bahan bila (1 − refaksi) nol, utilisasi tahap bila jam tersedia nol, shift tambahan bila jam per shift nol, alokasi pool bila jumlah basis nol (K-32, K-235), bagian mengikuti kegiatan bila jumlah basis nol (K-29a, K-232), utilisasi segmen bila kapasitas kosong (K-230), biaya pasokan per m3 bila volume masuk jaringan nol (K-229a), harga transfer bila (1 + skenario harga) nol (K-16), dan rasio memo.
