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
