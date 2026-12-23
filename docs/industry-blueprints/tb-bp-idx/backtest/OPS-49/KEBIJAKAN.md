# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-49 (rumah sakit umum: kamar rawat inap dan layanan jam tenaga)

Paket: lapis 1 umum, dua engine, dan lapis khusus OPS-49:
- engine **E5, rawat inap**: empat tipe kamar berkapasitas hari rawat, dua layanan harian bangsal (visite dokter, tindakan keperawatan), bahan dan energi bangsal, uang muka perusahaan, dan deposit pasien umum;
- engine **E8, layanan**: lima lini layanan berbasis jam tenaga (rawat jalan, laboratorium, radiologi, operasi, farmasi), tiga peran tenaga, tiga alat berkapasitas, jasa medis dokter mitra, dan empat bahan;
- lapis khusus: hari rawat dari admisi, selisih klaim dari tarif paket penjamin, jasa dokter sebagai porsi tarif, dan porsi biaya bersama kedua engine.

Pembaca: penyusun KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `masukan/`, dan BP-SKEMA §1–§3. Masukan sudah ada dan tidak boleh diubah.

Dokumen ini menjelaskan cara templat menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Tanda † di nomor berarti isi kebijakan lapis umum **disesuaikan** untuk paket ini; jangan menyalin hitungan paket lain untuk yang bertanda itu. Angka yang diberi kata "di masukan ini" atau "contoh" hanya penanda untuk memeriksa hitungan; sumber angka tetap `masukan/`. Tiga angka berurutan selalu berarti Januari; Februari; Maret.

Penomoran bagian B sampai E: K-10 sampai K-38 untuk E5 (subbagian .1), K-110 sampai K-138 untuk E8 (subbagian .2), K-150 sampai K-156 untuk aliran antar-engine (E.3).

Istilah:
- **kamar** = dimensi `t` milik E5; "standar", "menengah", "utama", "intensif" = `kamar kelas standar`, `kamar kelas menengah`, `kamar kelas utama`, `ruang intensif`;
- **penjamin** = dimensi `c`, dipakai bersama kedua engine dan lapis umum; "BPJS", "asuransi", "perusahaan", "umum" = `pasien BPJS`, `asuransi swasta`, `perusahaan`, `pasien umum`. "Pasien BPJS" adalah penjamin; "iuran BPJS" (K-55) adalah beban karyawan. Keduanya tidak berhubungan;
- **hari rawat terisi** = hari rawat setelah batas kapasitas (K-21); **layanan harian** = visite dokter dan tindakan keperawatan di bangsal (E5);
- **layanan ditagih** dan **layanan dikerjakan** (E8, K-112): yang kedua ditambah layanan tanpa tagihan. Perhatikan kata yang dipakai;
- **jasa visite** = honor dokter untuk visite di bangsal (E5, K-15a); **jasa medis** = honor dokter mitra untuk lini layanan (E8, K-127). Jalannya di laporan **berbeda**.

Urutan hitung yang aman: C.1 (kapasitas, hari rawat), B.1 (pendapatan E5, uang muka, deposit), B.2 dan C.2 (tenaga, volume, pendapatan E8, jam), D (bahan, energi, jasa medis), H (SDM, butuh upah harian kedua engine), I dan J (aset, sewa), E.1 dan E.2 (pool dan beban pokok), lalu F, G, dan K sampai N.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Hari rawat, layanan, orang, jam, dan satuan bahan boleh pecahan. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Semua tarif dan harga adalah harga **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03† Nilai bulan berikut di bulan terakhir.** Target stok bahan bangsal (K-26) dan bahan layanan (K-124) memakai pemakaian bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04† Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah iuran yang kosong berarti tanpa batas. Tiga input dibedakan antara kosong dan nol: tarif paket penjamin per kasus (K-12) dan per layanan (K-114), yang bila kosong berarti tidak ada selisih tarif; dan sisa masa saldo awal biaya dibayar di muka (K-65). Isian berperiode `*` berlaku untuk semua bulan; isian per bulan hanya untuk bulan itu. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun.

**K-05† Kalender.** Hari kalender per bulan diambil dari `periode.csv` (31, 28, 31). Hari kerja = hari kalender − hari libur (di masukan ini 25, 23, 26). Kapasitas kamar (K-20) dan semua saldo berbasis hari memakai hari **kalender**; jam tenaga dan jam alat E8 (K-110, K-111) memakai hari **kerja**.
Input: L1.1.HARI_LIBUR, L1.1.PERIODE.

**K-06† Status bulan.** Semua bulan berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians biaya kedua engine dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Di masukan ini indeks inflasi 1,004; 1,007012; 1,01204706 dan indeks upah 1; 1,04; 1,04.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42); di E5 energi langsung kamar dan tindakan (K-28), pool tunai dasar dan ketiga tarif pool (K-29, K-29a); di E8 pool tunai dasar dan ketiga tarif pool (K-129, K-129a), dan **jasa medis** (K-127).
- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian, dan **jasa visite** (K-52).
- Tidak diindeks (nilai nominal bulan itu): semua tarif ke penjamin, tarif paket, harga bahan kedua engine, biaya langsung lain, beban penjualan khusus engine, uang muka, deposit, listing, biaya bersama antarentitas, sewa, angsuran, dan pos lain yang diisi per bulan.

Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Semua input skenario kosong di masukan ini (faktor 1). Bila diisi, faktor (1 + persen skenario) dikalikan ke:
- SKEN_VOL: hari rawat diminta (K-21) dan layanan ditagih (K-112), tidak ke layanan tanpa tagihan;
- SKEN_HARGA: tarif kamar (K-10), tarif layanan harian (K-15), dan tarif layanan E8 (K-113); jasa visite dan jasa medis ikut naik karena dihitung dari pendapatan;
- SKEN_BAHAN: harga bahan kedua engine (K-26, K-124);
- SKEN_ENERGI: energi langsung (K-28), pool listrik E5, dan pool utilitas E8 (bagian dasar dan bertarif);
- SKEN_UPAH: dasar upah bulanan, upah harian, dan jasa visite.

Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Kurs, harga dalam USD, dan semua porsi valas kosong. Tidak ada laba rugi selisih kurs.
Input (kosong): L1.1.KURS, L2.E5.HARGA_USD, L2.E8.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

## B. Pendapatan, uang muka, dan deposit

### B.1 Engine rawat inap (E5)

**K-10 Pendapatan kotor kamar.** Per kamar × penjamin = hari rawat terisi (K-21) × tarif kamar per hari × (1 + skenario harga). Pendapatan diakui pada bulan hari rawat terjadi, bukan saat pasien pulang atau kas diterima. Contoh standar, BPJS: 1.596 × 300.000 = 478.800.000; 356.400.000; 547.200.000.
Input: L3.OPS49.TARIF_KAMAR (mengisi L2.E5.TARIF; jangan mengisi L2.E5.TARIF).

**K-11 Potongan kamar.** Potongan = pendapatan kotor kamar × persen potongan (di masukan ini hanya asuransi dan perusahaan). Layanan harian tidak dipotong.
Input: L3.OPS49.DISKON_KAMAR (mengisi L2.E5.DISKON_PCT; jangan mengisi L2.E5.DISKON_PCT).

**K-12 Selisih klaim kamar.** Per kamar × penjamin, berurutan:
1. Porsi selisih tarif = (tarif kamar per hari − tarif paket per kasus ÷ lama rawat rata-rata) ÷ tarif kamar per hari, paling kecil nol. Bila tarif paket kosong atau tarif kamar nol, porsinya nol. Di masukan ini tarif paket hanya diisi untuk BPJS: standar (300.000 − 1.050.000 ÷ 4) ÷ 300.000 = 0,125; menengah 0,1185897; intensif 0,15.
2. Persen selisih klaim = porsi selisih tarif + porsi klaim ditolak (dijumlah lurus): BPJS standar 0,145; menengah 0,1385897; intensif 0,18; asuransi 0,01; 0,01; 0,015 (menengah, utama, intensif). Sel lain nol.
3. Selisih klaim (Rp) = (pendapatan kotor kamar − potongan) × persen itu. Dasarnya **setelah** potongan. Mengurangi pendapatan.

Layanan harian **tidak** terkena selisih klaim walaupun penjaminnya BPJS. Porsi klaim ditolak langsung mengurangi pendapatan secara permanen: tidak ada piutang sengketa dan tidak ada pemulihan.
Input: L3.OPS49.TARIF_PAKET_KASUS, L3.OPS49.KLAIM_DITOLAK, L3.OPS49.ALOS (hasilnya mengisi L2.E5.KLAIM_PCT; jangan mengisi L2.E5.KLAIM_PCT).

**K-13 Beban penjualan khusus.** Nominal per penjamin per bulan, tidak diindeks (di masukan ini hanya asuransi: 6, 5, 7 juta). Disajikan di beban penjualan (K-44), masuk dasar pembelian non-bahan (K-81) dan utang lain-lain (K-92), tidak masuk akrual (K-66). E8 punya baris yang sama tetapi kosong.
Input: L2.E5.BEBAN_JUAL_LAIN, L2.E8.BEBAN_JUAL_LAIN (kosong).

**K-14 Pendapatan neto kamar.** Per kamar × penjamin = pendapatan kotor − potongan − selisih klaim.

**K-15 Pendapatan layanan harian.** Per layanan × penjamin = volume layanan (K-23) × tarif layanan untuk penjamin itu × (1 + skenario harga). Tanpa potongan, selisih klaim, dan indeks. Contoh visite, BPJS: 2.191,6 × 110.000 = 241.076.000.
Input: L3.OPS49.TARIF_VISITE (mengisi L2.E5.TARIF_LAYANAN; jangan mengisi L2.E5.TARIF_LAYANAN).

**K-15a Jasa visite per layanan.** Tarif rata-rata layanan = jumlah pendapatan layanan itu dari keempat penjamin (K-15) ÷ jumlah volumenya. Jasa visite per layanan = tarif rata-rata × porsi jasa dokter (visite 60%, tindakan 0). Di masukan ini 82.218,94; 81.675,50; 82.374,53 per visite. Angka ini **sebelum** indeks upah. Bebannya dihitung di K-52 sebagai upah borongan, **bukan** beban langsung kamar.
Input: L3.OPS49.RASIO_JASA_VISITE (hasilnya mengisi L2.E5.TARIF_BORONG_Q; jangan mengisi L2.E5.TARIF_BORONG_Q).

**K-16 Pendapatan neto per penjamin.** Pendapatan neto E5 per penjamin = jumlah pendapatan neto keempat kamar (K-14) + jumlah pendapatan kedua layanan harian (K-15). Pendapatan neto E8 per penjamin ada di K-114. Pendapatan neto penjamin di lapis umum = jumlah keduanya, dan inilah dasar komisi (K-41):

| Penjamin | Engine | Januari | Februari | Maret |
|---|---|---|---|---|
| BPJS | E5 | 1.228.623.760 | 857.310.000 | 1.421.339.520 |
| BPJS | E8 | 2.788.430.000 | 2.221.460.000 | 3.074.955.000 |
| asuransi | E5 | 942.492.660 | 642.679.850 | 1.114.210.646 |
| asuransi | E8 | 2.153.137.000 | 1.705.050.500 | 2.449.432.500 |
| perusahaan | E5 | 580.073.920 | 385.088.120 | 679.579.146,67 |
| perusahaan | E8 | 1.257.456.000 | 1.000.316.000 | 1.437.500.000 |
| umum | E5 | 500.156.000 | 332.244.000 | 576.732.000 |
| umum | E8 | 1.175.900.000 | 943.750.000 | 1.326.750.000 |

Pendapatan bersih di laporan = jumlah kedelapan baris itu: 10.626.269.340; 8.087.898.470; 12.080.498.812,67. Tidak ada pendapatan sampingan.

**K-17 Blok E5 yang kosong.** Netral, tidak menghasilkan angka: minimum tagihan, pungutan atas nama pihak ketiga, sewa garis lurus, insentif kontrak, properti investasi, seluruh blok konsesi, dan konten tayang. Dimensi konsesi dan judul konten tidak punya anggota. Dua aturan konsesi, bernilai nol di sini karena tidak ada perjanjian konsesi: (1) utang kontraktor akhir bulan = tagihan pembangunan bulan itu, termasuk PPN yang dapat dikreditkan, × hari bayar kontraktor ÷ hari kalender, **paling banyak** sebesar saldo bulan lalu + tagihan bulan itu; (2) bunga pinjaman yang dikapitalisasi ke hak konsesi mengurangi beban keuangan dan di TB dicatat di akun tersendiri, KAPITALISASI_BUNGA (O.2).
Input (semuanya kosong): L2.E5.MIN_TAGIH, L2.E5.PUNGUT_PCT, L2.E5.TARIF_SELISIH, L2.E5.INSENTIF_BAYAR, L2.E5.MASA_INSENTIF, L2.E5.CAPEX_PROPERTI, L2.E5.MODE_KONSESI, L2.E5.PORSI_DIJAMIN, L2.E5.BIAYA_KONSTRUKSI, L2.E5.MARGIN_KONSTRUKSI, L2.E5.PORSI_KANAL_KONSTR, L2.E5.HARI_BAYAR_KONTRAKTOR, L2.E5.TARIF_KAPITAL, L2.E5.KEWAJIBAN_KONSESI, L2.E5.PORSI_LALIN, L2.E5.SISA_LALIN, L2.E5.SISA_BULAN, L2.E5.PORSI_GARIS_LURUS, L2.E5.TARIF_EFEKTIF, L2.E5.TERIMA_KETERSEDIAAN, L2.E5.PCT_BAGI, L2.E5.TARIF_AKRESI_LIAB, L2.E5.BAYAR_KONSESI, L2.E5.ESTIMASI_PEML, L2.E5.SIKLUS_BULAN, L2.E5.DISKONTO_PROVISI, L2.E5.PAKAI_PROVISI, L2.E5.KLAIM_KOMPENSASI, L2.E5.PORSI_KANAL_KOMP, L2.E5.TERIMA_KOMPENSASI, L2.E5.HARI_PELANGGARAN, L2.E5.DENDA_HARI, L2.E5.PCT_BIAYA_BAYAR, L2.E5.KAP_KONTEN, L2.E5.TAYANG, L2.E5.SISA_TAYANG, L2.E5.NILAI_PULIH.

**K-18 Uang muka rawat inap.** Di masukan ini hanya perusahaan: diterima 120 juta di Januari, masa pengakuan 6 bulan.
- Uang muka menambah kas dan liabilitas; ia **tidak menambah pendapatan**.
- Setiap penerimaan dibagi rata selama masanya, **mulai bulan penerimaan itu sendiri**. Jumlah bagian semua penerimaan sejak Januari 2027 yang masanya masih berjalan disebut **uang muka yang diperhitungkan**: 20 juta setiap bulan.
- Saldo = saldo bulan lalu + diterima − diperhitungkan: 140; 120; 100 juta. **Saldo pembuka (40 juta) tidak pernah ikut diperhitungkan**; ia tetap menempel di saldo.
- Dasar piutang E5 (K-90) = pendapatan neto E5 penjamin itu − diperhitungkan. Dasar PPN keluaran E5 (K-80) = pendapatan neto − diperhitungkan + diterima; di masukan ini tidak berpengaruh karena porsi kena PPN nol.
- Saldonya masuk liabilitas modal kerja (K-96).

Aturan ini **berbeda** dengan uang muka kontrak E8 (K-116). Kedua uang muka dicatat terpisah walaupun penjaminnya sama.
Input: L2.E5.TERIMA_MUKA, L2.E5.MASA_MUKA.
Saldo awal: L2.E5.SALDO_MUKA per penjamin.

**K-19 Deposit pasien.** Saldo per penjamin = saldo bulan lalu + diterima − dikembalikan − dipotong. Penerimaan dan pengembalian adalah kas bulan itu, bukan pendapatan, dan tidak mengurangi piutang. Di masukan ini hanya umum: diterima 180, 130, 210 juta; dikembalikan 170, 140, 190 juta; saldo 170, 160, 180 juta. Deposit dipotong kosong; bila diisi, jumlahnya menjadi pendapatan lain-lain (K-100). Masuk liabilitas modal kerja (K-96).
Input: L2.E5.DEPOSIT_TERIMA, L2.E5.DEPOSIT_KEMBALI, L2.E5.DEPOSIT_POTONG (kosong).
Saldo awal: L2.E5.SALDO_DEPOSIT per penjamin.

**K-19a Aset kontrak rawat inap (hari rawat belum bernota).** Saldo per penjamin = pendapatan neto **kamar** penjamin itu bulan itu (jumlah keempat kamar, K-14; **tanpa** layanan harian) × hari belum bernota (BPJS 6, asuransi 3, perusahaan 3) ÷ hari kalender. Dihitung ulang tiap bulan, tanpa PPN. Kenaikannya **tidak mengurangi** dasar piutang E5 (berbeda dengan E8, K-116). Masuk aset modal kerja (K-95).
Input: L2.E5.HARI_BELUM_TAGIH.
Saldo awal: L2.E5.ASET_KONTRAK per penjamin. L2.E5.SALDO_PUNGUT per penjamin diisi nol.

### B.2 Engine layanan (E8)

**K-113 Pendapatan kotor layanan.** Per lini × penjamin = layanan **ditagih** (K-112) × tarif per layanan × (1 + skenario harga). Pendapatan diakui pada bulan layanan dikerjakan. Layanan tanpa tagihan tidak menghasilkan pendapatan. Layanan untuk pasien rawat inap sudah termasuk di sini dan ditagih langsung ke penjamin.
Input: L3.OPS49.TARIF_LAYANAN_RS (mengisi L2.E8.HARGA; jangan mengisi L2.E8.HARGA).

**K-114 Potongan, selisih klaim, dan pendapatan neto layanan.** Per lini × penjamin:
- Potongan = pendapatan kotor × persen potongan (asuransi 5%, perusahaan 8%, kelima lini).
- Porsi selisih tarif = (tarif per layanan − tarif paket per layanan) ÷ tarif per layanan, paling kecil nol; nol bila tarif paket kosong. **Tidak** ada pembagian dengan lama rawat. Di masukan ini hanya BPJS.
- Persen selisih klaim = porsi selisih tarif + porsi klaim ditolak. BPJS: rawat jalan 0,1252632; laboratorium 0,0526316; radiologi 0,0666667; operasi 0,15; farmasi 0,0557143. Asuransi: radiologi 0,01; operasi 0,015. Sel lain nol.
- Selisih klaim = (pendapatan kotor − potongan) × persen itu, **setelah** potongan. Di engine ini namanya "potongan SLA dan KPI".
- Pendapatan neto = pendapatan kotor − potongan − selisih klaim.

Pendapatan neto per penjamin = jumlah kelima lini (tabel K-16).
Input: L3.OPS49.DISKON_LAYANAN (mengisi L2.E8.DISKON_PCT), L3.OPS49.TARIF_PAKET_LAYANAN, L3.OPS49.KLAIM_DITOLAK_LAYANAN (hasilnya mengisi L2.E8.POTONGAN_SLA_PCT). Jangan mengisi L2.E8.DISKON_PCT dan L2.E8.POTONGAN_SLA_PCT.

**K-115 Blok E8 yang kosong.** Netral: perjalanan dinas, penagihan ulangnya, dan uang muka dinas; kapitalisasi biaya pengembangan dan amortisasinya. Saldo pembuka uang muka dinas dan aset pengembangan nol, jadi keduanya nol di semua bulan. Bila blok ini dihidupkan: penagihan ulang hanya mencakup bagian perjalanan untuk layanan **ditagih** (layanan ditagih ÷ layanan dikerjakan lini itu), dan saldo pembuka aset pengembangan diamortisasi sebesar saldo pembuka ÷ sisa masanya sampai habis, atau tidak diamortisasi bila sisa masa kosong.
Input (semuanya kosong): L2.E8.TAGIH_DINAS_PCT, L2.E8.DINAS_UNIT, L2.E8.TARIF_DINAS, L2.E8.HARI_UM_DINAS, L2.E8.PORSI_KAPITAL, L2.E8.MASA_AMORT_PENGEMBANGAN, L2.E8.SISA_MASA_PENGEMBANGAN.
Saldo awal (nol): L2.E8.UM_DINAS, L2.E8.SALDO_PENGEMBANGAN.

**K-116 Aset kontrak, uang muka kontrak, dan dasar tagihan layanan.** Per penjamin, berurutan:
1. **Aset kontrak** (layanan selesai belum ditagih), saldo akhir = pendapatan neto E8 penjamin itu bulan itu × hari belum ditagih (BPJS 20, asuransi 8, perusahaan 5, umum 0) ÷ hari kalender. Dihitung ulang tiap bulan.
2. **Uang muka kontrak diterima** (nominal; perusahaan, Januari 300 juta) diterima tunai dan menambah liabilitas kontrak.
3. **Pendapatan diakui dari uang muka** = yang **lebih kecil** antara (liabilitas kontrak akhir bulan lalu + uang muka diterima bulan itu) dan pendapatan neto E8 penjamin itu bulan itu. Saldo pembuka **ikut** diakui. Perusahaan: Januari 100 + 300 = 400 juta seluruhnya diakui; sesudahnya nol.
4. **Liabilitas kontrak**, saldo akhir = saldo bulan lalu + diterima − diakui (nol di ketiga bulan).
5. **Dasar tagihan** = pendapatan neto E8 penjamin − (aset kontrak akhir bulan itu − aset kontrak akhir bulan lalu) − diakui dari uang muka. Tidak dibatasi nol.

Contoh perusahaan, Januari: 1.257.456.000 − (202.815.483,87 − 250.000.000) − 400.000.000 = 904.640.516,13. Pengakuan dari uang muka **bukan tambahan pendapatan**. Dasar tagihan menjadi dasar piutang (K-90); uang muka yang diterima **tidak** ditambahkan ke dasar piutang.

**Dasar PPN keluaran E8** (K-80) per penjamin = dasar tagihan + uang muka kontrak **diterima** bulan itu: PPN terutang saat uang muka diterima, dan pendapatan yang kemudian diakui darinya tidak dikenai PPN lagi. Perusahaan, Januari: 904.640.516,13 + 300.000.000 = 1.204.640.516,13. Saldo pembuka uang muka kontrak (100 juta) **dianggap sudah dipungut PPN-nya sebelum horizon**: ia tidak pernah ditambahkan ke dasar PPN, dan pengakuannya di Januari tetap mengurangi dasar tagihan. Di masukan ini porsi kena PPN nol, jadi PPN-nya tetap nol.
Aset kontrak masuk aset modal kerja (K-95); liabilitas kontrak masuk liabilitas modal kerja (K-96).
Input: L3.OPS49.HARI_BELUM_KLAIM (mengisi L2.E8.HARI_BELUM_TAGIH; jangan mengisi L2.E8.HARI_BELUM_TAGIH), L2.E8.UM_KONTRAK_TERIMA.
Saldo awal: L2.E8.ASET_BELUM_TAGIH dan L2.E8.PDPT_MUKA per penjamin.

---

## C. Kapasitas dan kegiatan

### C.1 Engine rawat inap (E5)

**K-20 Kapasitas kamar.** Tempat tidur tersedia = terpasang (80, 40, 20, 10) − tidak dapat dipakai (menengah 8 di Februari). Hari jual = hari **kalender** (hari tutup kosong). Kapasitas hari rawat = tempat tidur tersedia × hari jual × 1 putaran per hari:
- standar 2.480; 2.240; 2.480; menengah 1.240; 896; 1.240; utama 620; 560; 620; intensif 310; 280; 310.

Luas tersedia = tempat tidur tersedia × luas per tempat tidur (9, 14, 22, 18 m²): menengah turun dari 560 ke 448 m² di Februari. Tidak bergantung hari.
Input: L3.OPS49.TEMPAT_TIDUR, L3.OPS49.TT_TUTUP (mengisi L2.E5.UNIT_FISIK dan L2.E5.UNIT_TUTUP; jangan mengisi keduanya), L2.E5.LUAS_UNIT, L2.E5.HARI_TUTUP (kosong). Putaran per hari ditetapkan satu oleh lapis khusus; jangan mengisi L2.E5.PUTARAN.

**K-21 Hari rawat diminta, terisi, dan okupansi (BOR).**
- Hari rawat diminta per kamar × penjamin = admisi × lama rawat rata-rata kamar itu (4; 3,6; 3,2; 5 hari) × (1 + skenario volume). Seluruh hari rawat dianggap terjadi di bulan admisi.
- Bila jumlah permintaan keempat penjamin tidak melebihi kapasitas kamar itu, hari rawat terisi = permintaan. Bila melebihi, tiap penjamin dikecilkan **pro rata**: permintaan penjamin × kapasitas ÷ jumlah permintaan, tanpa pembulatan. Di masukan ini hanya intensif di Maret: diminta 375, terisi 310 (BPJS 148,8; asuransi 86,8; perusahaan 41,3333; umum 33,0667), ditolak 65.
- Okupansi kamar (BOR) = jumlah hari terisi ÷ kapasitas kamar itu.
- Okupansi total = jumlah hari terisi keempat kamar ÷ jumlah kapasitas keempat kamar: 3.658 ÷ 4.650; 2.512 ÷ 3.976; 4.244 ÷ 4.650 (0,786667; 0,631791; 0,912688).

Hari rawat ditagih = hari rawat terisi (minimum tagihan kosong, K-17).
Input: L3.OPS49.ADMISI, L3.OPS49.ALOS (hasilnya mengisi L2.E5.PERMINTAAN; jangan mengisi L2.E5.PERMINTAAN).

**K-22a Shift tambahan.** Kedua engine tidak punya blok shift cadangan. Tidak ada biaya berjenjang karena shift.

**K-23 Volume layanan harian.** Per layanan × penjamin = jumlah atas kamar dari (hari rawat **terisi** penjamin itu di kamar itu × layanan per hari rawat). Visite 1 per hari, intensif 2; tindakan 3 per hari, intensif 8. Volume visite semua penjamin 3.928; 2.702; 4.554 dan tindakan 12.324; 8.486; 14.282.
Input: L3.OPS49.VISITE_PER_HARI (mengisi L2.E5.INTENSITAS; jangan mengisi L2.E5.INTENSITAS).

**K-23a Jam perawat dan jam alat bangsal.** Per kamar, dari jumlah hari terisi keempat penjamin: jam orang = hari × jam perawat per hari rawat (2,4; 3; 3,6; 10); jam alat = hari × jam alat per hari rawat (6; 8; 10; 24). Kebutuhan operator, jam orang tersedia, dan jumlah pekerja harian E5 (6 orang) hanya pembanding; tidak memengaruhi laporan. Upah harian mengikuti K-52.
Input: L3.OPS49.JAM_PERAWAT_HARI (mengisi L2.E5.JAM_ORANG_UNIT; jangan mengisi L2.E5.JAM_ORANG_UNIT), L2.E5.JAM_ALAT_UNIT, L2.E5.JAM_ORANG_HARI, L2.E5.HC_HARIAN.

### C.2 Engine layanan (E8)

**K-110 Tenaga per peran dan jam tersedia.** Per peran:
- Orang bulanan = jumlah orang kelompok LANGSUNG (150, K-50) × porsi peran (0,10; 0,25; 0,11) = 15; 37,5; 16,5. Porsinya **tidak** berjumlah 1 (0,46); sisanya perawat bangsal. Tidak dinaikkan menjadi 1.
- Pekerja harian peran diisi langsung (dokter kosong, perawat 4, analis 2).
- Hari hadir = hari kerja − hari tidak hadir per orang (1; 1,5; 1).
- Jam tersedia reguler = (orang bulanan + pekerja harian) × jam kerja per hari (6; 7; 7) × hari hadir.
- Jam kapasitas = jam tersedia reguler + jam lembur terencana (40; 300; 120). Jam lembur ini hanya menambah kapasitas; biaya lembur dihitung di K-51.
- Jam pekerja harian = pekerja harian × jam kerja per hari × hari hadir: jumlah ketiga peran 994; 910; 1.036. Dasar upah harian (K-52).

Input: L3.OPS49.PORSI_PERAN, L3.OPS49.JAM_KERJA_ORANG, L3.OPS49.HARI_ABSEN_RS (mengisi L2.E8.PORSI_PERAN, L2.E8.JAM_SHIFT, L2.E8.HARI_ABSEN; jangan mengisi ketiganya), L2.E8.HC_HARIAN_R, L2.E8.JAM_LEMBUR.

**K-111 Alat berkapasitas.** Jam alat tersedia = jumlah unit × jam operasi per hari × hari **kerja** × (1 − persen waktu henti). Utilisasi alat = jumlah atas lini dari (layanan dikerjakan × jam alat per layanan × (1 + porsi pekerjaan ulang)) ÷ jam tersedia. Keduanya **tidak membatasi volume dan tidak menimbulkan biaya**. Utilisasi kamar operasi 0,7793; 0,6602; 0,8547.
Input: L3.OPS49.UNIT_ALAT_RS, L3.OPS49.JAM_ALAT_HARI, L3.OPS49.HENTI_ALAT_RS (mengisi L2.E8.UNIT_ALAT, L2.E8.JAM_OPERASI_ALAT, L2.E8.HENTI_ALAT_PCT; jangan mengisi ketiganya).

**K-112 Volume layanan.** Per lini × penjamin: layanan ditagih = (permintaan − ditolak karena kapasitas) × (1 + skenario volume). Yang ditolak **diisi langsung** (Maret, BPJS: operasi 22, rawat jalan 150), bukan hasil hitungan kapasitas. Per lini:
- layanan ditagih = jumlah keempat penjamin;
- **layanan dikerjakan** = layanan ditagih + layanan tanpa tagihan (hanya rawat jalan, umum: 60, 50, 70).

Pendapatan memakai layanan ditagih; jam, bahan, dan jasa medis memakai layanan **dikerjakan**. Rawat jalan 7.100 ditagih dan 7.160 dikerjakan di Januari.
Input: L3.OPS49.PERMINTAAN_LAYANAN, L3.OPS49.DITOLAK_LAYANAN (mengisi L2.E8.PERMINTAAN dan L2.E8.TOLAK_UNIT; jangan mengisi keduanya), L2.E8.VOL_TAK_TAGIH.

**K-120 Jam dibutuhkan per peran dan utilisasi.** Per peran, dijumlahkan atas lini:
- jam tertagih = layanan ditagih × jam tenaga per layanan (lini × peran);
- jam tanpa tagihan = layanan tanpa tagihan × jam per layanan;
- jam ulang, jam mutu, jam tunggu = layanan **dikerjakan** × jam per layanan × porsi ulang, porsi mutu, atau porsi tunggu lini itu (ulang: laboratorium 2%, radiologi 3%; mutu: laboratorium 5%, operasi 10%; tunggu: rawat jalan 8%);
- **jam dibutuhkan** = jumlah kelimanya: dokter 1.654,856; 1.321,336; 1.838,384; perawat 4.351,05; 3.474,75; 4.818,9; analis 2.064,12; 1.652,58; 2.333,56.

Lalu:
- Utilisasi total peran = jam dibutuhkan ÷ jam tersedia **reguler** (tanpa lembur).
- **Utilisasi peran penentu** = utilisasi total terbesar di antara ketiga peran; selalu dokter: 0,7661370; 0,6673414; 0,8170596.
- **Porsi kapasitas terserap** = min(1; jumlah jam dibutuhkan ketiga peran ÷ jumlah jam **kapasitas** ketiga peran, termasuk lembur): 0,6427867; 0,5590642; 0,6881757.

Utilisasi peran penentu dipakai faktor serap overhead (K-131); porsi kapasitas terserap dipakai upah langsung (K-133). Jangan ditukar.
Input: L3.OPS49.JAM_PER_LAYANAN (mengisi L2.E8.JAM_UNIT; jangan mengisi L2.E8.JAM_UNIT), L2.E8.ULANG_PCT, L2.E8.QC_PCT, L2.E8.TUNGGU_PCT.

**K-122 Jam orang dan jam alat per lini (dasar alokasi).** Per lini:
- jam orang lini = layanan dikerjakan × jumlah jam per layanan ketiga peran × (1 + porsi ulang + porsi mutu + porsi tunggu);
- jam alat lini = layanan dikerjakan × jumlah jam alat per layanan ketiga alat × (1 + porsi ulang). Porsi mutu dan tunggu **tidak** menambah jam alat.

Jumlah jam orang semua lini = jumlah jam dibutuhkan semua peran (8.070,026; 6.448,666; 8.990,844). Jumlah jam alat 1.564,24; 1.241,204; 1.775,128. Rawat jalan dan farmasi tidak punya jam alat.
Input: L3.OPS49.JAM_ALAT_LAYANAN (mengisi L2.E8.JAM_ALAT_UNIT; jangan mengisi L2.E8.JAM_ALAT_UNIT).

---

## D. Bahan, energi, dan jasa medis

### D.1 Engine rawat inap (E5)

**K-24 Pemakaian bahan bangsal.** Per bahan = jumlah atas kamar dari (hari rawat terisi × pemakaian per hari rawat) + jumlah atas layanan harian dari (volume layanan × pemakaian per layanan). Pemakaian per layanan hanya diisi untuk tindakan keperawatan × BMHP bangsal (0,5 satuan). Contoh BMHP Januari: 1.920 × 2,5 + 972 × 3 + 496 × 3,5 + 270 × 10 + 12.324 × 0,5 = 18.314.
Input: L3.OPS49.BMHP_HARI (mengisi L2.E5.RESEP_UNIT; jangan mengisi L2.E5.RESEP_UNIT), L2.E5.RESEP_LAYANAN (diisi langsung).

**K-26 Pembelian bahan bangsal.** Per bahan:
- Target stok akhir = pemakaian **bulan berikut** (K-03) × hari stok (20; 3) ÷ hari kalender **bulan itu**.
- Jumlah dibeli = pemakaian bulan itu + target stok akhir − stok bulan lalu, minimal nol (tidak mengikat).
- Stok akhir = stok bulan lalu + jumlah dibeli − pemakaian. Nilai pembelian = jumlah dibeli × harga bulan itu × (1 + skenario bahan). Tidak diindeks.

Input: L3.OPS49.HARGA_BMHP_BANGSAL, L3.OPS49.HARI_STOK_BANGSAL (mengisi L2.E5.HARGA_LOKAL dan L2.E5.DIO_BAHAN; jangan mengisi keduanya).
Saldo awal: L2.E5.STOK_UNIT per bahan.

**K-27 Harga rata-rata tertimbang bulanan.** Harga rata-rata = (saldo Rp bulan lalu + nilai pembelian) ÷ (stok bulan lalu + jumlah dibeli). Beban bahan = pemakaian × harga rata-rata, per kamar dan per layanan. Saldo Rp akhir = saldo bulan lalu + nilai pembelian − jumlah pemakaian × harga rata-rata. Harga rata-rata makanan di Maret 33.353,47, di bawah harga beli 33.500. Di TB, seluruh beban bahan ini didebit ke akun HPP dan mengurangi PERS_BAHAN (O.2).
Saldo awal: L2.E5.SALDO_BAHAN dan L2.E5.STOK_UNIT per bahan.

**K-28 Energi langsung bangsal.** Per kamar = hari rawat terisi × jumlah atas energi dari (pemakaian per hari rawat × harga energi) × indeks inflasi × (1 + skenario energi). Tindakan keperawatan juga memakai listrik: volume × 0,3 × 1.450 × indeks inflasi × (1 + skenario energi). Dibebankan langsung, tidak lewat pool dan persediaan. Termasuk overhead tunai E5 (K-38).
Input: L3.OPS49.ENERGI_HARI, L3.OPS49.HARGA_ENERGI_RS (mengisi L2.E5.ENERGI_UNIT dan L2.E5.HARGA_ENERGI; jangan mengisi keduanya), L2.E5.ENERGI_UNIT_Q (diisi langsung).

### D.2 Engine layanan (E8)

**K-123 Pemakaian bahan layanan.** Per lini × bahan = layanan **dikerjakan** × pemakaian per layanan × (1 + porsi pekerjaan ulang lini) × (1 + susut dan kedaluwarsa bahan itu). Porsi mutu dan tunggu tidak menambah bahan. Susut: reagen 3%, obat 1,5%, BMHP kamar operasi 1%, implan nol. Contoh reagen Januari: 10.300 × 1 × 1,02 × 1,03 = 10.821,18. BMHP kamar operasi dipakai operasi **dan** radiologi (0,02 per pemeriksaan).
Input: L3.OPS49.PAKAI_LAYANAN_STD, L3.OPS49.SUSUT_ED (mengisi L2.E8.RESEP dan L2.E8.SELISIH_PAKAI; jangan mengisi keduanya).

**K-124 Pembelian dan stok bahan layanan.** Cara yang sama dengan K-26, dengan hari stok reagen 30, obat 25, BMHP kamar operasi 20, implan 45. Target stok boleh melebihi pemakaian sebulan. Harga tidak diindeks; hanya obat yang berubah (78.000 menjadi 81.000 di Maret).
Input: L3.OPS49.HARGA_OBAT_BMHP, L3.OPS49.HARI_STOK_OBAT (mengisi L2.E8.HARGA_LOKAL dan L2.E8.DIO_BAHAN; jangan mengisi keduanya).
Saldo awal: L2.E8.STOK_UNIT per bahan.

**K-125 Persediaan dan beban bahan layanan.** Harga rata-rata dan saldo Rp per bahan dengan cara K-27. Biaya bahan per lini = pemakaian lini × harga rata-rata. Susut sudah ada di pemakaian; tidak ada beban susut tersendiri.
Saldo awal: L2.E8.SALDO_BAHAN dan L2.E8.STOK_UNIT per bahan.

**K-127 Jasa medis dokter mitra.** Per lini:
1. Tarif rata-rata = jumlah pendapatan **kotor** keempat penjamin (K-113; **sebelum** potongan dan selisih klaim) ÷ layanan **ditagih** lini itu.
2. Jasa medis per layanan = tarif rata-rata × porsi jasa medis (rawat jalan 35%, laboratorium 5%, radiologi 12%, operasi 30%, farmasi nol). Rawat jalan Januari 84.591,55.
3. Beban jasa medis = layanan **dikerjakan** × jasa medis per layanan × **indeks inflasi**. Indeks dikenakan walaupun tarifnya tidak diindeks. Rawat jalan Januari: 7.160 × 84.591,55 × 1,004 = 608.098.194,93.

Masuk beban pokok lini langsung (K-137) dan overhead tunai E8 (K-138), jadi ikut akrual dan utang lain-lain. Ia bukan biaya SDM.
Input: L3.OPS49.RASIO_JASA_MEDIS (hasilnya mengisi L2.E8.SUBKON_UNIT; jangan mengisi L2.E8.SUBKON_UNIT).

**K-128 Biaya langsung lain.** Nominal per lini per bulan (operasi, Februari 15 juta), tidak diindeks. Masuk beban pokok lini dan overhead tunai E8.
Input: L2.E8.BIAYA_LAIN.

---

## E. Upah, pool biaya, beban pokok, dan aliran antar-engine

"Tujuan PABRIK" dan kelompok SDM LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK di lapis umum berarti bangsal **dan** unit layanan bersama-sama. Biayanya dibagi 45% ke E5 dan 55% ke E8 (K-152).

### E.1 Engine rawat inap (E5)

**K-29 Pool overhead bangsal.** Sepuluh pool, berurutan:

| No | Pool | Isi | Porsi variabel di masukan | Basis alokasi |
|---|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM TIDAK_LANGSUNG (K-58) × 45% | 25% | jam orang |
| 2 | staf operasi | Biaya SDM STAF_PABRIK × 45% | kosong (tetap) | jam orang |
| 3 | penyusutan aset operasi | Penyusutan aset tetap **dan aset hak guna** bertujuan PABRIK (K-62, K-64) × 45% | kosong (tetap) | jam alat |
| 4 | listrik fasilitas | Bagian dasar × indeks inflasi × (1 + skenario energi) | 50% | jam alat |
| 5 | air dan utilitas | Bagian dasar × indeks inflasi | 40% | hari rawat terisi |
| 6 | pemeliharaan peralatan | Bagian dasar × indeks inflasi | 30% | jam alat |
| 7 | pemeliharaan bangunan | Dasar × indeks inflasi | kosong (tetap) | luas tersedia |
| 8 | kebersihan dan keamanan | Dasar × indeks inflasi | 20% | luas tersedia |
| 9 | keselamatan dan mutu | Dasar × indeks inflasi | kosong (tetap) | hari rawat terisi |
| 10 | asuransi operasi | Dasar × indeks inflasi | kosong (tetap) | jam alat |

Input: L2.E5.POOL_LISTRIK_DASAR, L2.E5.POOL_PEML_ALAT_DASAR, L2.E5.POOL_MUTU_DASAR (diisi langsung), L3.OPS49.POOL_AIR_RS, L3.OPS49.POOL_BANGUNAN_RS, L3.OPS49.POOL_BERSIH_RS, L3.OPS49.POOL_ASURANSI_RS (berurutan mengisi L2.E5.POOL_AIR_DASAR, L2.E5.POOL_PEML_BANG_DASAR, L2.E5.POOL_KEBERSIHAN_DASAR, L2.E5.POOL_ASURANSI_DASAR; jangan mengisi keempat baris engine itu).

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool E5).** Pool 4, 5, dan 6 punya tarif; basisnya berbeda:
- pool 4: 900 × jumlah jam **alat** keempat kamar × indeks inflasi × (1 + skenario energi);
- pool 5: 6.000 × jumlah **hari rawat terisi** × indeks inflasi;
- pool 6: 300 × jumlah jam alat × indeks inflasi.

Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan; jumlah inilah yang dibayar (K-38). **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi (K-32). Bagian mengikuti kegiatan dibebankan langsung ke kamar menurut porsi basisnya sendiri (jam alat untuk pool 4 dan 6, hari rawat terisi untuk pool 5), tanpa faktor serap.
Input: L2.E5.POOL_LISTRIK_TARIF, L2.E5.POOL_AIR_TARIF, L2.E5.POOL_PEML_ALAT_TARIF.

**K-30 Pemisahan variabel dan tetap E5.** Bagian variabel pool = nilai pool (pool 4 sampai 6: bagian dasar saja) × porsi variabel. Sisanya bagian tetap.
Input: L2.E5.POOL_VAR_PCT.

**K-31 Faktor serap dan beban kapasitas menganggur E5.** Faktor serap = min(1; okupansi total, K-21 ÷ okupansi normal 0,72): 1; 0,8774871; 1. Bagian tetap yang diserap = bagian tetap tiap pool × faktor serap. Bagian tetap yang tidak terserap = beban kapasitas menganggur E5, di beban pokok bulan itu, tidak dibagi ke kamar. Hanya Februari berisi: 97.265.797,22.
Input: L3.OPS49.BOR_NORMAL (mengisi L2.E5.OKUPANSI_NORMAL; jangan mengisi L2.E5.OKUPANSI_NORMAL).

**K-32 Alokasi overhead E5.** (1) Kumpulkan sepuluh pool. (2) Pecah variabel dan tetap. (3) Hitung faktor serap. (4) Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke kamar menurut porsi basis kamar itu terhadap jumlah basis keempat kamar. (5) Tambahkan bagian mengikuti kegiatan (K-29a). Hasilnya **overhead per kamar**. Layanan harian tidak menerima overhead.

**K-33 Upah langsung bangsal.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan, upah harian **kedua engine** termasuk jasa visite, THR, bonus, iuran BPJS) × 45%, dibagi ke kamar menurut porsi jam orang (K-23a). Tidak terkena faktor serap; tidak ada tenaga menganggur di E5.

**K-34 Beban pokok per kamar dan per layanan harian.**
- Per kamar = biaya kedua bahan menurut kamar (K-27) + upah langsung (K-33) + energi langsung (K-28) + overhead (K-32).
- Per layanan harian = biaya bahan layanan itu + energi layanan itu. Tindakan 91.650.383,76; 63.119.294,17; 106.261.514,41; visite **nol**, karena jasa visite sudah masuk K-33.

**K-37 Beban pokok E5.** Jumlah beban pokok keempat kamar + kedua layanan harian (K-34) + beban kapasitas menganggur (K-31) + varians (nol): 2.540.765.011,36; 2.288.050.191,17; 2.815.417.147,94.
Input (kosong pada bulan BP): L2.E5.BIAYA_OPS_GL, L2.E5.PAKAI_GL, L2.E5.PDPT_GL.

**K-38 Overhead tunai E5.** Pool 4 sampai 10 (bagian dasar dan bagian mengikuti kegiatan) + energi langsung keempat kamar + energi tindakan (K-28): 466.385.951,36; 402.607.335,02; 503.936.415,71. **Tidak** termasuk pool 1 sampai 3, upah, jasa visite, dan pembelian bahan. Dipakai di K-66, K-81, K-92.

### E.2 Engine layanan (E8)

**K-129 Pool biaya layanan.** Sepuluh pool, berurutan:

| No | Pool | Isi | Porsi variabel di masukan | Basis alokasi |
|---|---|---|---|---|
| 1 | upah tidak langsung | Biaya SDM TIDAK_LANGSUNG × 55% | 20% | jam orang lini |
| 2 | gaji staf penyelia | Biaya SDM STAF_PABRIK × 55% | kosong (tetap) | jam orang lini |
| 3 | penyusutan peralatan layanan | Penyusutan aset tetap **dan aset hak guna** bertujuan PABRIK × 55% | kosong (tetap) | jam alat lini |
| 4 | pemeliharaan dan kalibrasi peralatan | Bagian dasar × indeks inflasi | 40% | jam alat lini |
| 5 | kendaraan operasional | Bagian dasar × indeks inflasi | 50% | jam orang lini |
| 6 | akreditasi dan lisensi layanan | Dasar × indeks inflasi | kosong (tetap) | layanan dikerjakan |
| 7 | utilitas operasi | Bagian dasar × indeks inflasi × (1 + skenario energi) | 50% | jam alat lini |
| 8 | asuransi operasi dan tanggung gugat | Dasar × indeks inflasi | kosong (tetap) | jam orang lini |
| 9 | pelatihan dan sertifikasi personel | Dasar × indeks inflasi | kosong (tetap) | jam orang lini |
| 10 | pemeliharaan fasilitas operasi | Dasar × indeks inflasi | kosong (tetap) | luas area lini |

Jam orang dan jam alat lini ada di K-122; luas area diisi langsung (900, 300, 350, 600, 250 m²).
Input: L3.OPS49.POOL_ALAT_MEDIS, L3.OPS49.POOL_LISENSI_RS (mengisi L2.E8.POOL_PEML_ALAT_DASAR dan L2.E8.POOL_LISENSI_DASAR; jangan mengisi keduanya), L2.E8.POOL_KENDARAAN_DASAR, L2.E8.POOL_UTIL_OPS_DASAR, L2.E8.POOL_ASURANSI_OPS_DASAR, L2.E8.POOL_PELATIHAN_DASAR, L2.E8.POOL_PEML_FASILITAS_DASAR, L2.E8.LUAS_JASA.

**K-129a Bagian pool yang mengikuti kegiatan (tarif pool E8).**
- pool 4: 25.000 × jumlah jam **alat** semua lini (K-122) × indeks inflasi;
- pool 5: 1.500 × jumlah jam **orang** semua lini × indeks inflasi;
- pool 7: 18.000 (Maret 19.000) × jumlah jam alat semua lini × indeks inflasi × (1 + skenario energi).

Perlakuannya sama dengan K-29a: dibayar, tidak masuk K-130 sampai K-132 kecuali sebagai tambahan akhir, dibagi ke lini menurut basis pool asalnya (jam alat untuk pool 4 dan 7, jam orang untuk pool 5) tanpa faktor serap.
Input: L2.E8.POOL_PEML_ALAT_TARIF, L2.E8.POOL_KENDARAAN_TARIF, L2.E8.POOL_UTIL_OPS_TARIF.

**K-130 Pemisahan variabel dan tetap E8.** Seperti K-30; pool 4, 5, dan 7 dari bagian dasar saja.
Input: L2.E8.POOL_VAR_PCT.

**K-131 Faktor serap dan beban kapasitas menganggur E8.** Faktor serap = min(1; utilisasi peran penentu, K-120 ÷ utilisasi normal 0,80): 0,9576713; 0,8341768; 1. Beban menganggur E8 = bagian tetap kesepuluh pool yang tidak terserap: 36.179.618,71; 146.154.572,10; nol. Faktor serap kedua engine terpisah.
Input: L3.OPS49.UTIL_NORMAL_RS (mengisi L2.E8.KAP_NORMAL; jangan mengisi L2.E8.KAP_NORMAL).

**K-132 Alokasi pool E8.** Langkahnya sama dengan K-32, dengan basis per lini di tabel K-129. Hasilnya **overhead per lini**. Rawat jalan dan farmasi tidak menerima pool 3, 4, dan 7 karena tidak punya jam alat.

**K-133 Upah langsung layanan dan tenaga menganggur.** Biaya SDM kelompok LANGSUNG (K-58, seluruhnya) × 55% dipecah dua:
- **terserap** = angka itu × porsi kapasitas terserap (K-120), dibagi ke lini menurut porsi jam orang lini (K-122);
- **beban tenaga menganggur** = angka itu × (1 − porsi terserap): 373.762.393,89; 446.889.688,53; 351.150.704,65. Masuk beban pokok bulan itu, tidak dibagi ke lini.

Di masukan ini jasa visite rawat inap ikut di dasarnya (K-153).

**K-137 Beban pokok E8.** Per lini = biaya bahan (K-125) + upah langsung terserap (K-133) + jasa medis (K-127) + biaya langsung lain (K-128) + overhead (K-132).
Beban pokok E8 = jumlah kelima lini + beban kapasitas menganggur (K-131) + beban tenaga menganggur (K-133) + varians (nol): 5.600.186.661,59; 4.869.467.418,05; 6.238.175.929,84.
Input (kosong pada bulan BP): L2.E8.BIAYA_GL, L2.E8.BIAYA_KARTU.

**K-138 Overhead tunai E8.** Pool 4 sampai 10 (bagian dasar dan bagian bertarif) + jasa medis (K-127) + biaya langsung lain (K-128): 1.818.045.059,37; 1.501.770.434,30; 2.041.580.073,87. Dipakai di K-66, K-81, K-92.

### E.3 Aliran antar-engine dan lingkup

**K-150 Pembagian aliran uang.** Hari rawat, layanan harian bangsal, bahan dan energi bangsal ada di E5. Rawat jalan, laboratorium, radiologi, operasi, dan farmasi ada di E8 untuk **semua** pasien, termasuk pasien rawat inap. Tidak ada kuantitas yang mengalir dari satu engine ke engine lain; jumlah pasien rawat inap tidak menggerakkan permintaan E8.

**K-152 Biaya bersama lapis umum.** Biaya SDM kelompok LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK (K-58) serta penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64) dihitung **sekali** di lapis umum, lalu dibagi dengan porsi tetap: E5 45%, E8 55%. Porsi yang sama berlaku untuk **semua** jenis biaya itu tanpa penelusuran. Kedua porsi diisi terpisah dan tidak dipaksa berjumlah 1 (di masukan ini tepat 1). Bagian E5 1.484.095.060,00; 1.480.344.856,15; 1.609.983.947,35 dan bagian E8 1.813.893.962,22; 1.809.310.379,74; 1.967.758.157,88. Porsi peran K-110 (0,46) adalah angka lain dan tidak dipakai di sini.
Input: L3.OPS49.PORSI_BERSAMA_E5 (mengisi L2.E5.PORSI_BERSAMA), L3.OPS49.PORSI_BERSAMA_E8 (mengisi L2.E8.PORSI_BERSAMA). Jangan mengisi kedua baris engine itu.

**K-153 Upah harian kedua engine.** Upah harian ruang intensif dan jasa visite (E5) serta upah harian pengganti (E8) dijumlah lebih dahulu di lapis umum (K-52), masuk biaya SDM LANGSUNG, baru dibagi 45 : 55. Jadi 55% jasa visite dipikul E8 (sebagian menjadi beban tenaga menganggur) dan 45% upah harian E8 dipikul E5.

**K-154 Penjualan internal dan eliminasi.** Tidak ada. Layanan penunjang pasien rawat inap ditagih E8 langsung ke penjamin; E5 tidak membeli dari E8. Porsi penjualan internal kedua engine kosong, jadi tidak ada eliminasi di pendapatan, beban pokok, PPN, atau utang.
Input (kosong): L2.E5.PORSI_INTERNAL, L2.E8.PORSI_INTERNAL.

**K-155 Penjumlahan kedua engine di lapis umum.** Lapis umum memakai jumlah E5 + E8:

| Pos lapis umum | E5 | E8 |
|---|---|---|
| Pendapatan neto per penjamin | K-16 | K-114 |
| Dasar piutang per penjamin | K-18 | dasar tagihan (K-116) |
| Dasar PPN per penjamin | K-18 | dasar tagihan + uang muka kontrak diterima (K-116) |
| Unit terjual per penjamin (dasar ongkos kirim, K-40) | hari rawat terisi | layanan ditagih |
| Beban pokok | K-37 | K-137 |
| Pembelian bahan | K-26 | K-124 |
| Persediaan | K-27 | K-125 |
| Aset operasi lain | aset kontrak (K-19a) | aset kontrak (K-116) |
| Liabilitas operasi lain | uang muka (K-18) + deposit (K-19) | liabilitas kontrak (K-116) |
| Pendapatan (beban) lain-lain | deposit dipotong (nol) | nol |
| Overhead tunai | K-38 | K-138 |
| Beban penjualan khusus engine | K-13 | nol |
| Upah harian | K-52 | K-52 |
| Aset tetap kelolaan engine, penyusutannya, dan tambahan dasar PPN masukan | nol | nol |

**K-156 Lingkup dimensi.** Penjamin dipakai bersama kedua engine dan lapis umum. Huruf `m` berarti bahan bangsal di E5 dan bahan layanan di E8; huruf `g` berarti pool masing-masing engine. Kamar, layanan harian, dan energi hanya milik E5; lini, peran, dan alat hanya milik E8. Karena itu pos memo "beban obat, BMHP, dan reagen" dan "persediaan obat dan BMHP" di lapis khusus **hanya** memuat bahan E8, walaupun namanya terdengar gabungan (O.3). Laporan tidak memakai kedua pos memo itu.

---

## F. Beban penjualan

**K-40† Pengiriman lapis umum.** Kosong (nol) di OPS-49. Bila diisi: (hari rawat terisi E5 + layanan ditagih E8) per penjamin × ongkos kirim per unit.
Input: L1.8.KIRIM_UNIT (kosong).

**K-41† Komisi (fee pengelola klaim).** Pendapatan neto penjamin dari **kedua engine** (K-16) × persen komisi penjamin itu. Di masukan ini hanya asuransi, 2%: 61.912.593,20; 46.954.607,00; 71.272.862,92. Dasarnya setelah potongan dan selisih klaim. Dibayar tunai di bulan yang sama, tanpa PPN masukan, utang, dan akrual.
Input: L1.8.KOMISI_PCT.

**K-42† Promosi.** Dasar promosi (45 juta) × indeks inflasi. Masuk dasar pembelian non-bahan (K-81) dan utang lain-lain, tidak masuk akrual.
Input: L1.8.PROMOSI_DASAR.

**K-43† Listing dan program dagang.** Nominal per penjamin per bulan, tidak diindeks (di masukan ini umum, Maret 12 juta). Masuk dasar pembelian non-bahan (K-81) dan utang lain-lain, tidak masuk akrual.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Pengiriman (nol) + komisi (K-41) + promosi (K-42) + listing (K-43) + biaya SDM kelompok JUAL (K-58) + penyusutan aset tetap bertujuan JUAL (kendaraan operasional, Januari dan Februari saja) + beban kerugian piutang (K-90, negatif di Februari) + beban penjualan khusus engine (hanya E5, K-13).

---

## G. Beban umum dan administrasi

**K-45† Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi: sewa kantor jangka pendek, listrik dan air kantor, telepon dan internet, ATK, perjalanan, jasa profesional, perizinan, asuransi non-pabrik, TI, pemeliharaan kantor dan kendaraan, representasi, sumbangan, administrasi bank, dan lain-lain. Di masukan ini tujuh pos diisi untuk satu departemen (listrik dan air, jasa profesional, ATK, TI, telepon dan internet, perjalanan, perizinan); jumlah dasarnya 92 juta per bulan. Semuanya masuk dasar pembelian non-bahan (K-81), akrual, dan utang lain-lain.
- Biaya SDM kelompok UMUM.
- Penyusutan aset tetap dan aset hak guna bertujuan UMUM (peralatan kantor).
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-65).
- Alokasi biaya bersama dari entitas lain = biaya bersama × porsi entitas (60 juta × 25% = 15 juta per bulan), tidak diindeks. Dibayar tunai di bulan yang sama, tidak masuk K-81, akrual, dan utang. Ini **bukan** biaya bersama kedua engine (K-152).

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PERJALANAN_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.TI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.BANK_DASAR, L1.10.LAIN_UMUM_DASAR (semuanya per departemen), L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

---

## H. Sumber daya manusia

**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (perawat bangsal dan tenaga layanan), TIDAK_LANGSUNG, STAF_PABRIK (staf penyelia rumah sakit), JUAL, UMUM. Jumlah orang bulanan = jumlah dasar (150, 70, 16, 6, 24) + jumlah khusus (kosong). Kebutuhan operator (K-23a) dan jam dibutuhkan (K-120) tidak mengubahnya.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS (kosong).

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah (diisi untuk LANGSUNG 10% dan TIDAK_LANGSUNG 5%).
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian, jasa visite, dan pengganti.** Hanya untuk kelompok LANGSUNG, di atas gaji bulanannya. Jumlahnya = bagian E5 + bagian E8, masing-masing × indeks upah × (1 + skenario upah):
- **E5** = jam orang kamar berbasis upah `JAM` (hanya intensif; K-23a) × tarif jam harian (32.000) + jumlah atas layanan harian dari (volume layanan, K-23 × jasa visite per layanan, K-15a). Januari: 2.700 × 32.000 + 3.928 × 82.218,94 = 409.356.000. Ketiga bulan: 409.356.000; 292.746.688; 493.306.944. Kamar berbasis BULANAN tidak menimbulkan upah harian.
- **E8** = jumlah jam pekerja harian ketiga peran (K-110) × tarif jam harian: 31.808.000; 30.284.800; 34.478.080.

Seluruh jam perawat intensif dibayar harian, **di samping** gaji bulanan 150 orang yang tidak dikurangi. Jasa medis E8 (K-127) **tidak** ada di sini. Kedua engine tidak punya biaya shift tambahan.
Input: L2.E5.BASIS_UPAH (atribut `anggota.csv` berisi hal yang sama), L1.9.TARIF_JAM_HARIAN, L2.E8.HC_HARIAN_R; kosong: L2.E5.TARIF_BORONG.

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok. Pada bulan pembayaran THR (nomor bulan kalender 1–12; di masukan: 3), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54† Bonus.** Diakru setiap bulan sebesar jumlah orang × dasar upah × faktor bonus ÷ 12, per kelompok (faktor 1; UMUM 2). Dibayar seluruhnya di bulan bonus (Desember), jadi tidak ada pembayaran di horizon ini dan saldonya terus bertambah.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55† Iuran BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas (di masukan ini batas hanya untuk Kesehatan 12 juta dan JP 10 juta; keduanya mengikat untuk STAF_PABRIK dan UMUM). Dasar iuran tidak termasuk lembur. Iuran atas upah harian, jasa visite, dan jasa medis tidak dihitung (lingkup model).
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56† Utang gaji dan utang iuran BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + seluruh K-52 bulan itu, hanya LANGSUNG) × hari gaji belum dibayar (4) ÷ hari kalender, untuk **kelima** kelompok. Jasa visite dan upah harian kedua engine ikut di sini. Ini satu-satunya utang gaji di paket ini; engine E8 tidak mencatat utang gaji sendiri. Saldo utang iuran per kelompok = iuran perusahaan bulan itu × hari belum disetor (12) ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57† Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diisi langsung (20 juta). Seluruhnya disajikan di beban umum (tidak dialokasi ke engine) dan bersifat nonkas. Pembayaran pesangon (Februari 15 juta) mengurangi liabilitas dan kas, tanpa beban. Pengukuran kembali (positif = liabilitas naik; Maret 5 juta) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian dan jasa visite kedua engine (K-52, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Biaya SDM LANGSUNG 1.902.415.000; 1.842.732.528; 2.047.486.064. Tujuannya:
- LANGSUNG: 45% ke upah langsung bangsal (K-33), 55% ke upah langsung layanan dan tenaga menganggur (K-133);
- TIDAK_LANGSUNG: 45% ke pool 1 E5 (K-29), 55% ke pool 1 E8 (K-129);
- STAF_PABRIK: 45% ke pool 2 E5, 55% ke pool 2 E8;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60 Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil dari register aset (saldo per 31 Des 2026). Nilai ini sama dengan saldo pembuka neraca untuk aset itu.
Input: L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61† Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex) dan dicatat ke aset dalam penyelesaian (AdP). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan. Di masukan ini CT scan baru dibelanjakan Januari (3 miliar) dan Februari (5 miliar) dan siap pakai Maret: saldo AdP 3 miliar; 8 miliar; nol. Jumlah unit alat radiologi di K-111 diisi tersendiri dan tidak dihitung dari sini.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Berhenti setelah umur habis. AdP tidak disusutkan. Nilai sisa kosong berarti nol. Contoh: gedung 110 miliar ÷ 360 = 305.555.555,56; alat medis (36 − 2 miliar) ÷ 96 = 354.166.666,67; CT scan 8 miliar ÷ 96 = 83.333.333,33 mulai Maret. Penyusutan per tujuan:
- PABRIK (gedung, alat medis dan instalasi, CT scan) dibagi 45 : 55 ke pool 3 kedua engine (K-29, K-129), **bukan** menurut pemakai asetnya;
- JUAL (kendaraan operasional) ke beban penjualan;
- UMUM (peralatan kantor) ke beban umum.

Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63† Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Tanpa PPN keluaran. Di masukan ini kendaraan operasional dilepas Maret dengan hasil 260 juta (nilai buku akhir Februari 261.250.000; **rugi** 1.250.000).
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Di masukan ini satu sewa, genset (tujuan **PABRIK**): mulai Februari, 25 juta per bulan untuk 24 bulan, diskonto 12% setahun. Pembayaran diisi untuk Februari dan Maret saja; nilai kini memakai pembayaran bulan mulai sepanjang masa sewa.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka (pembayaran pertama tidak didiskonto). Aset hak guna awal sama besar (di masukan ini 536.395.528,26).
- Pada bulan mulai: aset hak guna dan liabilitas bertambah sebesar nilai itu, pembayaran pertama langsung mengurangi liabilitas, dan bunga bulan itu nol.
- Bulan berikutnya: bunga = saldo liabilitas akhir bulan lalu × tarif ÷ 12 (Maret 5.113.955,28); liabilitas akhir = awal + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa (22.349.813,68 per bulan), mulai bulan mulai sewa. Penyusutannya masuk pool 3 **kedua** engine, 45 : 55.
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Input: L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (12 bulan), mulai bulan pembayaran. Saldo pembuka diamortisasi mulai Januari sebesar saldo pembuka ÷ sisa masa saldo awal bila diisi, atau ÷ masa manfaat bila kosong; berhenti saat habis. Di masukan ini sisa masa kosong: 40 juta ÷ 12, ditambah pembayaran Januari 240 juta ÷ 12, jadi amortisasi 23.333.333,33 setiap bulan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL (kosong).

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai, K-45 + overhead tunai E5, K-38 + overhead tunai E8, K-138) bulan itu × hari akrual (6) ÷ hari kalender. Jasa medis **ikut**; jasa visite tidak. Pembelian bahan, beban penjualan, dan biaya SDM tidak masuk dasar akrual. Akrual tanpa PPN. Hari akrual (sebelum faktur) dan hari utang lain-lain (sesudah faktur, K-92) adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
Input: L1.12.HARI_AKRUAL.

**K-67† Provisi umum.** Beban provisi (Januari 25 juta) disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian provisi (Maret 10 juta) mengurangi saldo provisi dan kas, tanpa beban. Saldo = awal + beban − pemakaian.
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68† Derivatif dan kas dibatasi.** Tidak dipakai di masukan ini.
Input (kosong): L1.12.DERIVATIF_NW, L1.12.DERIVATIF_KAS, L1.12.PORSI_LINDUNG, L1.12.KAS_DIBATASI_LAIN.

---

## K. Pendanaan

**K-70 Pinjaman berjangka.** Pencairan menambah dan angsuran pokok (sesuai jadwal) mengurangi saldo pinjaman. Bunga bulan itu = saldo pinjaman **akhir bulan lalu** × suku bunga tahunan ÷ 12. Pencairan atau penarikan bulan itu belum berbunga. Bunga dibayar tunai bulan itu (tanpa utang bunga) dan disajikan di arus kas operasi; pencairan dan angsuran di pendanaan.
Input: L1.12.FASILITAS, L1.12.JENIS (= BERJANGKA), L1.12.CAIR, L1.12.ANGSURAN, L1.12.BUNGA_PCT.

**K-71† Rekening koran (revolver) dan kas minimum.** Ada satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver. Bila kas itu di bawah kas minimum (2 miliar), revolver ditarik sebesar kekurangannya, paling banyak sampai sisa plafon (plafon 6 miliar − saldo revolver akhir bulan lalu). Bila di atas kas minimum, kelebihannya dipakai melunasi revolver, paling banyak sebesar saldo revolver akhir bulan lalu. Bunga revolver mengikuti K-70. Di masukan ini saldo revolver nol sampai Februari (kas sebelum revolver 8.188.078.487,94 dan 3.859.863.219,49). Di Maret kas sebelum revolver **−1.631.159.090,46**, jadi ditarik 3.631.159.090,46 dan kas akhir tepat 2.000.000.000; penarikan itu belum berbunga di Maret.
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

**K-72† Ekuitas.** Setoran modal menambah modal disetor dan kas (pendanaan). Dividen mengurangi saldo laba dan dibayar tunai di bulan yang sama (pendanaan), tanpa utang dividen. Saldo laba akhir = awal + laba bersih − dividen. Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu. Di masukan ini dividen 2,5 miliar dibayar Maret; tidak ada setoran modal.
Input: L1.13.SETOR_MODAL (kosong), L1.13.DIVIDEN.

---

## L. Pajak

**K-80† PPN keluaran.** Dasar per penjamin = [E5: pendapatan neto E5 − uang muka diperhitungkan + uang muka diterima, K-18] + [E8: dasar tagihan + uang muka kontrak diterima, K-116], dikalikan porsi kena PPN penjamin itu. PPN keluaran = jumlah dasar × 11%. Di masukan ini porsi kena PPN **nol** untuk keempat penjamin (jasa pelayanan kesehatan tidak dipungut PPN), jadi PPN keluaran nol di ketiga bulan. Uang muka **kedua** engine masuk dasar pada bulan diterima. Saldo pembuka uang muka kontrak E8 dianggap sudah dipungut PPN-nya sebelum horizon (K-116).
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† Dasar pembelian non-bahan dan PPN masukan.** **Dasar pembelian non-bahan** = beban umum tunai (K-45) + overhead tunai E5 (K-38) + overhead tunai E8 (K-138) + pengiriman (nol) + promosi + listing + beban penjualan khusus engine (K-13): 2.427.979.010,73; 2.047.338.413,32; 2.703.166.936,80. Pos laporan bernama "Pembelian non-bahan kena PPN" adalah angka ini, dan tetap berisi walaupun PPN-nya nol; ia juga dasar utang lain-lain (K-92).

PPN masukan = (pembelian bahan kedua engine + dasar pembelian non-bahan + belanja modal) × 11% × porsi yang dapat dikreditkan. Di masukan ini porsinya **nol**, jadi PPN masukan nol. PPN yang tidak dapat dikreditkan **tidak** ditambahkan ke harga bahan, beban, aset, atau utang mana pun.
Tidak masuk dasar: gaji, upah harian, jasa visite, iuran, komisi, deposit, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarentitas, penyusutan, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran; setoran = saldo kurang bayar akhir bulan lalu (bila positif). Saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya di liabilitas modal kerja (K-96). Di masukan ini semuanya nol, termasuk saldo pembuka.

**K-83† PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif (15 juta per bulan) − rugi fiskal awal tahun (kosong). PPh tahun berjalan = max(0; penghasilan kena pajak) × 22%. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruhnya). Beban ini **boleh negatif**: Februari rugi, jadi beban pajak kini −32.161.944,19 dan tidak dibatasi nol. PPh tahun berjalan 300.314.278,08; 268.152.333,89; 681.046.573,07.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL (kosong).

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 (450 juta per bulan) dan pelunasan PPh 29 (Maret 300 juta) dibayar tunai. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo **bertanda** seluruhnya berada di liabilitas modal kerja (K-96); tidak dipindah ke aset. Di masukan ini 270.314.278,08; **−211.847.666,11**; **−548.953.426,93** (lebih bayar di Februari dan Maret). Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi langsung (30, 32, 31 juta; pembuka 28 juta). Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu: −2, −2, +1 juta; nonkas. Saldo bertanda masuk jumlah aset (K-102).
Input: L1.13.PAJAK_TANGGUHAN_SALDO.
Saldo awal: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86† PPh final.** Tidak ada penghasilan final di OPS-49 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per penjamin = dasar piutang × (1 + porsi kena PPN × 11%) × hari piutang (BPJS 35, asuransi 40, perusahaan 45, umum 2) ÷ hari kalender. **Dasar piutang** = [E5: pendapatan neto E5 − uang muka diperhitungkan, K-18] + [E8: dasar tagihan, K-116]. Jadi kenaikan aset kontrak hanya mengurangi bagian E8; aset kontrak E5 tidak dikurangkan. Deposit pasien tidak dikurangkan. Contoh BPJS, Januari: 1.228.623.760 + 2.589.442.903,23 = 3.818.066.663,23; piutang 4.310.720.426,22. Hari piutang boleh melebihi satu bulan; saldo tidak dibatasi. Cadangan kerugian per penjamin = saldo piutang × persen cadangan (1%; 1%; 2%; 0,5%). Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (di beban penjualan, nonkas): 8.452.240,17; −3.976.132,14; 29.569.075,86. Selisih klaim (K-12, K-114) bukan bagian cadangan ini.
Input: L1.14.DSO, L1.14.CKPN_PCT.
Saldo awal: L1.14.PIUTANG dan L1.14.CKPN_SALDO per penjamin.

**K-91† Utang usaha.** Saldo = nilai pembelian bahan bangsal dan bahan layanan bulan itu (K-26, K-124; jumlahnya 2.320.299.207,10; 2.971.450.092,62; 2.685.267.535,86) × hari utang bahan (35) ÷ hari kalender. Faktor PPN = 1 karena porsi yang dapat dikreditkan nol.
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain.** Saldo = dasar pembelian non-bahan (K-81) × hari utang lain (25) ÷ hari kalender; faktor PPN = 1 dengan alasan yang sama. Belanja modal tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.

**K-93† Uang muka lapis umum dan talangan.** Uang muka pelanggan lapis umum, uang muka pemasok, dan dana talangan kosong (nol). Uang muka pelanggan yang hidup ada di engine (K-18, K-116).
Input (kosong): L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK, L1.14.TALANGAN, L1.14.HARI_TAGIH_TALANGAN.

**K-94† Persediaan di neraca.** Saldo Rp kedua bahan bangsal (K-27) + keempat bahan layanan (K-125): 1.672.967.567,10; 2.680.933.055,71; 2.435.866.108,61.

**K-95† Aset modal kerja.** Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset kontrak E5 (K-19a) + aset kontrak E8 (K-116) + biaya dibayar di muka (K-65). PPh badan lebih bayar **tidak** masuk sini.

**K-96† Liabilitas modal kerja.** Utang usaha (K-91) + utang lain-lain (K-92) + akrual (K-66) + utang THR + utang gaji (K-56) + utang iuran BPJS + utang bonus + liabilitas imbalan kerja (K-57) + utang PPh badan (**bertanda**, K-84) + saldo PPN (nol) + provisi (K-67) + liabilitas operasi lain engine: uang muka rawat inap (K-18), deposit pasien (K-19), dan liabilitas kontrak E8 (K-116). Saldo lebih bayar masuk sebagai angka negatif.

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-16)
- − Beban pokok penjualan = beban pokok E5 (K-37) + beban pokok E8 (K-137): 8.140.951.672,95; 7.157.517.609,22; 9.053.593.077,78
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba (rugi) pelepasan aset tetap (K-63) + input lain-lain (Februari 4 juta) + deposit dipotong (nol) − beban provisi (K-67). Di masukan ini −25.000.000; 4.000.000; −1.250.000
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman + bunga sewa − pendapatan bunga (2,5 juta per bulan)
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain (= − pengukuran kembali imbalan kerja, K-57)
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap + penyusutan aset hak guna, yaitu **seluruh** penyusutan bulan itu (676.597.222,22; 698.947.035,90; 777.905.369,23). Kedua engine tidak menambah apa pun. EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap + AdP + aset hak guna + saldo pajak tangguhan neto (**bertanda**, K-85).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan (manfaat mengurangi)
  - − laba pelepasan aset tetap (K-63; di Maret rugi, jadi **menambah** 1.250.000)
  - − kenaikan aset modal kerja (K-95)
  - \+ kenaikan liabilitas modal kerja (K-96)
  - − pengukuran kembali imbalan kerja (nonkas, menaikkan liabilitas tanpa lewat laba; Maret 5 juta)

  Karena itu bunga, pajak, kedua macam uang muka, deposit pasien, THR, dan pembayaran biaya dibayar di muka berada di operasi.
- **Investasi** = hasil pelepasan aset tetap − belanja modal: −3.000.000.000; −5.000.000.000; 260.000.000.
- **Pendanaan sebelum revolver** = pencairan pinjaman (kosong) − angsuran − porsi pokok sewa + setoran modal (kosong) − dividen: −600.000.000; −625.000.000; −3.119.886.044,72.
- **Pendanaan** = pendanaan sebelum revolver + penarikan (pelunasan) revolver.
- **Arus kas bersih** = operasi + investasi + pendanaan.
- **Kas akhir** = kas awal + arus kas bersih.

**K-104† Pos memo.**
- PPh badan tahun berjalan = angka kumulatif di K-83.
- Dasar pembelian non-bahan kena PPN = angka di K-81 (tanpa pembelian bahan dan belanja modal).
- Saldo PPN dan utang PPh = saldo bertanda di K-82 dan K-84.
- OCI pengukuran kembali = − pengukuran kembali imbalan kerja (K-57); OCI lindung nilai nol.

---

## O. Pos rincian, akun TB, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos dihitung per bulan (bukan kumulatif) menurut kebijakan yang dirujuk, dan ditulis untuk semua anggota dimensinya; yang tidak berisi bernilai nol. Pos bernama sama di E5 dan E8 adalah pos berbeda.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L2.E5.TERJUAL | Hari rawat **terisi** per kamar × penjamin (K-21), setelah batas kapasitas; **tidak** termasuk hari yang ditolak. |
| L2.E5.PDPT_KOTOR | Pendapatan kotor kamar (K-10), sebelum potongan dan selisih klaim; **tidak** termasuk layanan harian. |
| L2.E5.KLAIM | Selisih klaim kamar (K-12) = (kotor − potongan) × (selisih tarif + klaim ditolak); **tidak** termasuk potongan dan selisih klaim E8; angka positif (pengurang pendapatan). |
| L2.E5.PDPT_LAYANAN | Pendapatan visite dan tindakan per penjamin (K-15); **tidak** termasuk pendapatan kamar dan lini E8; tanpa potongan dan selisih klaim. |
| L2.E5.PDPT_NETO_KANAL | Pendapatan neto E5 per penjamin (K-16) = kamar neto + layanan harian; **tidak** termasuk E8; **belum** dikurangi uang muka diperhitungkan dan komisi. |
| L2.E5.SALDO_MUKA | **Saldo** uang muka rawat inap (K-18); **termasuk** saldo pembuka yang tidak pernah berkurang; **tidak** termasuk deposit pasien dan uang muka kontrak E8. |
| L2.E5.ASET_KONTRAK | **Saldo** aset kontrak E5 (K-19a), dari pendapatan neto **kamar**; **tanpa** layanan harian, aset kontrak E8, dan PPN. |
| L2.E5.BELI_UNIT | Jumlah bahan bangsal dibeli per bahan (K-26), dalam satuan bahan; **bukan** rupiah dan bukan pemakaian. |
| L2.E5.HARGA_RATA | Harga rata-rata tertimbang bahan bangsal (K-27), dari saldo lalu + pembelian; **bukan** harga beli bulan itu. |
| L2.E5.ENERGI_T | Energi langsung per kamar (K-28), sudah × indeks inflasi; **tidak** termasuk energi tindakan keperawatan dan pool listrik fasilitas. |
| L2.E5.UPAH_VARIABEL | Upah harian ruang intensif **+ jasa visite** (K-52), sudah × indeks upah; **tidak** termasuk upah harian E8, jasa medis, dan gaji bulanan; sebelum porsi bersama. |
| L2.E5.UPAH_T | Upah langsung per kamar (K-33) = 45% × **seluruh** biaya SDM LANGSUNG, termasuk upah harian kedua engine dan jasa visite; **tidak** termasuk TIDAK_LANGSUNG dan STAF_PABRIK. |
| L2.E5.OKUPANSI_TOTAL | Hari terisi keempat kamar ÷ kapasitas keempat kamar (K-21), tempat tidur tertutup **tidak** dihitung sebagai kapasitas; pecahan. |
| L2.E5.IDLE | Beban kapasitas menganggur E5 (K-31) = bagian tetap pool dasar yang tidak terserap; **tidak** termasuk bagian bertarif, upah langsung, dan beban menganggur E8. |
| L2.E5.OVH_T | Overhead per kamar (K-32) = alokasi (variabel + tetap terserap) sepuluh pool **+** bagian mengikuti kegiatan; **tidak** termasuk upah langsung, energi langsung, dan beban menganggur. |
| L2.E5.HPP_T | Beban pokok per kamar (K-34) = bahan + upah langsung + energi langsung + overhead; **tidak** termasuk beban pokok layanan harian dan beban menganggur. |
| L2.E5.HPP_Q | Beban pokok per layanan harian (K-34) = bahan + energi layanan itu; **tidak** termasuk jasa visite dan upah perawat; visite nol. |
| L3.OPS49.GAP_TARIF | Porsi selisih tarif kamar terhadap paket (K-12 butir 1), paling kecil nol; **tidak** termasuk porsi klaim ditolak; pecahan. |
| L3.OPS49.JASA_VISITE | Jasa dokter per layanan harian (K-15a), dalam rupiah per layanan, **sebelum** indeks upah; tindakan nol. |
| L3.OPS49.SELISIH_KLAIM_LAYANAN | Persen selisih klaim per lini × penjamin (K-114) = porsi selisih tarif **+** porsi klaim ditolak; pecahan, bukan rupiah. |
| L3.OPS49.JASA_MEDIS_UNIT | Jasa medis per layanan per lini (K-127 butir 2), dari pendapatan **kotor**, **sebelum** indeks inflasi; farmasi nol. |
| L3.OPS49.PENGURANG_KLAIM | Selisih klaim kamar (K-12) + selisih klaim layanan (K-114), kedua engine, semua penjamin; **tidak** termasuk potongan; angka positif. |
| L2.E8.VOL_KERJA_P | Layanan **dikerjakan** per lini (K-112) = ditagih + tanpa tagihan; **tidak** termasuk yang ditolak dan pekerjaan ulang. |
| L2.E8.PDPT_NETO | Pendapatan neto per lini × penjamin (K-114) = kotor − potongan − selisih klaim; **tidak** dikurangi komisi, uang muka, dan bagian belum ditagih. |
| L2.E8.ASET_BELUM_TAGIH | **Saldo** aset kontrak E8 per penjamin (K-116 butir 1), tanpa PPN; bukan kenaikannya; **tidak** termasuk aset kontrak E5. |
| L2.E8.DIAKUI_DARI_MUKA | Bagian pendapatan E8 bulan itu yang dilunasi dari uang muka kontrak (K-116 butir 3); **termasuk** pengakuan saldo pembuka; **tidak** termasuk uang muka E5; bukan tambahan pendapatan. |
| L2.E8.TAGIHAN | Dasar tagihan E8 per penjamin (K-116 butir 5), tanpa PPN; **tidak** termasuk E5 dan uang muka yang diterima. |
| L2.E8.IF_DASAR_PPN | Dasar PPN keluaran E8 per penjamin (K-116) = dasar tagihan **+** uang muka kontrak diterima bulan itu; **sebelum** dikalikan porsi kena PPN dan tarif, jadi tetap berisi walau PPN nol; **tidak** termasuk dasar PPN E5 dan saldo pembuka uang muka. |
| L2.E8.JAM_DIBUTUHKAN | Jam dibutuhkan per peran (K-120): tertagih + tanpa tagihan + ulang + mutu + tunggu; **tidak** dibatasi kapasitas; **tidak** termasuk jam perawat bangsal. |
| L2.E8.UTIL_PENENTU | Utilisasi total terbesar di antara ketiga peran (K-120), penyebut jam reguler **tanpa** lembur; bukan utilisasi tertagih. |
| L2.E8.TERSERAP_PCT | Porsi kapasitas terserap (K-120), ketiga peran digabung, penyebut **dengan** lembur, paling besar 1; dipakai upah, **bukan** faktor serap overhead. |
| L2.E8.JAM_ALAT_P | Jam alat per lini (K-122), ketiga alat, termasuk pekerjaan ulang; **tidak** termasuk porsi mutu, tunggu, dan waktu henti. |
| L2.E8.PAKAI | Pemakaian per lini × bahan (K-123) dalam satuan, termasuk pekerjaan ulang dan susut; **bukan** rupiah; **tidak** termasuk bahan bangsal. |
| L2.E8.SALDO_BAHAN | **Saldo** Rp akhir per bahan layanan (K-125); **tidak** termasuk bahan bangsal E5. |
| L2.E8.BIAYA_SUBKON | Beban jasa medis per lini (K-127 butir 3), dari layanan dikerjakan, sudah × indeks inflasi; **tidak** termasuk jasa visite E5 dan biaya langsung lain. |
| L2.E8.UPAH_VARIABEL | Upah harian pengganti E8 (K-52), sudah × indeks upah; **tidak** termasuk jasa medis, upah harian intensif, jasa visite, dan gaji bulanan; sebelum porsi bersama. |
| L2.E8.IDLE | Beban kapasitas menganggur E8 (K-131) = bagian tetap pool dasar yang tidak terserap; **tidak** termasuk beban tenaga menganggur dan beban menganggur E5. |
| L2.E8.BENCH | Beban tenaga menganggur (K-133) = 55% × seluruh biaya SDM LANGSUNG × (1 − porsi terserap); **tidak** termasuk beban kapasitas menganggur. |
| L2.E8.OVH_PRODUK | Overhead per lini (K-132) = alokasi (variabel + tetap terserap) sepuluh pool **+** bagian bertarif; **tidak** termasuk upah langsung, jasa medis, dan beban menganggur. |
| L2.E8.HPP | Beban pokok per lini (K-137) = bahan + upah langsung terserap + jasa medis + biaya langsung lain + overhead; **tidak** termasuk beban kapasitas menganggur dan beban tenaga menganggur. |

### O.2 Isi akun TB

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. Akun neraca = saldo akhir bulan (aset debit positif, liabilitas dan ekuitas kredit negatif). Beban dicatat **menurut sifat** dan **sebelum** dibagi ke engine: gaji di akun SDM, penyusutan di PENY dan PENY_ROU, pemakaian bahan bangsal di HPP, pemakaian bahan layanan di K8_HPP. Tidak ada eliminasi antar-engine, jadi "sebelum" dan "sesudah" eliminasi sama.

Kontrol TB: (1) jumlah semua akun neraca = 0, dengan SALDO_LABA yang sudah memuat laba tahun berjalan; PPH25 dan PPN_MASUK termasuk akun neraca. (2) Jumlah semua akun laba rugi = − laba bersih kumulatif sejak Januari + saldo IDLE + saldo K8_BENCH. Hanya dua akun reklasifikasi itu yang tidak punya akun lawan: keduanya mencatat ulang bagian yang tidak terserap dari biaya yang sudah ada di akun sifatnya (gaji, penyusutan, overhead). Pemakaian bahan kedua engine sudah punya akun beban, jadi tidak ada lagi yang perlu ditambahkan.

| Akun | Engine | Isi (arus bulanan yang dijumlah) |
|---|---|---|
| PENJUALAN | E5 | pendapatan kotor kamar semua penjamin (K-10); kredit |
| K5_PDPT_LAYANAN | E5 | visite dan tindakan keperawatan (K-15); kredit |
| K8_PDPT_JASA | E8 | pendapatan **kotor** kelima lini (K-113); kredit |
| POTONGAN | E5 + E8 | potongan kamar (K-11) + potongan layanan (K-114); debit |
| KLAIM | E5 | selisih klaim kamar (K-12); debit |
| K8_POT_SLA | E8 | selisih klaim layanan (K-114); debit |
| ENERGI | E5 | energi langsung keempat kamar + energi tindakan (K-28) |
| K5_OPS_LISTRIK, K5_OPS_AIR, K5_OPS_PEML_ALAT | E5 | pool 4, 5, 6: bagian dasar **+** bagian mengikuti kegiatan (K-29a), penuh sebelum faktor serap |
| K5_OPS_PEML_BANG, K5_OPS_KEBERSIHAN, K5_OPS_MUTU, K5_OPS_ASURANSI | E5 | pool 7 sampai 10 (K-29) |
| HPP | E5 | **hanya** pemakaian bahan bangsal dalam Rp (K-24, K-27): kedua bahan, untuk keempat kamar **dan** tindakan keperawatan = pemakaian × harga rata-rata; debit; **tanpa** upah, jasa visite, energi, overhead, beban menganggur, dan bahan layanan E8, walaupun nama akunnya beban pokok. Pemeriksaan silang: isinya = saldo pembuka PERS_BAHAN + jumlah pembelian bahan (K-26) sejak Januari − saldo PERS_BAHAN akhir bulan itu. |
| K8_HPP | E8 | **hanya** biaya bahan layanan kelima lini, semua bahan (K-125): pemakaian × harga rata-rata, termasuk susut dan pekerjaan ulang; **tanpa** bahan bangsal, jasa medis, upah, dan overhead, walaupun nama akunnya beban pokok |
| K8_SUBKON | E8 | jasa medis kelima lini (K-127); **tanpa** jasa visite |
| K8_LAIN | E8 | biaya langsung lain (K-128) |
| K8_OVH_PEML_ALAT, K8_OVH_KENDARAAN, K8_OVH_UTIL_OPS | E8 | pool 4, 5, 7: bagian dasar **+** bagian bertarif (K-129a) |
| K8_OVH_LISENSI, K8_OVH_ASURANSI_OPS, K8_OVH_PELATIHAN, K8_OVH_PEML_FASILITAS | E8 | pool 6, 8, 9, 10 (K-129) |
| IDLE | E5 + E8 | beban kapasitas menganggur **kedua** engine (K-31, K-131) |
| K8_BENCH | E8 | beban tenaga menganggur (K-133) |
| JUAL_KHUSUS | E5 (E8 kosong) | beban penjualan khusus engine (K-13) |
| UPAH_HARIAN | E5 + E8 | upah harian intensif + jasa visite + upah harian pengganti (K-52), penuh sebelum porsi bersama |
| GAJI_POKOK | umum | gaji bulanan termasuk tunjangan dan lembur, kelima kelompok (K-51); tanpa upah harian |
| THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | umum | beban akrual kelima kelompok (K-53 sampai K-55), bukan pembayarannya |
| IMBALAN | umum | beban imbalan kerja (K-57), tanpa pengukuran kembali |
| KOMISI, PROMOSI, LISTING | umum | K-41 (dari pendapatan neto kedua engine), K-42, K-43 |
| CKPN_BEBAN | umum | beban kerugian piutang (K-90); arus Februari kredit |
| GA_UTIL_KANTOR, GA_PROFESIONAL, GA_ATK, GA_TI, GA_KOMUNIKASI, GA_PERJALANAN, GA_IZIN | umum | beban umum tunai yang diisi (K-45) |
| JASA_MANAJEMEN | umum | alokasi biaya bersama antarentitas (K-45) |
| AMORT_PREPAID | umum | K-65 |
| PENY, PENY_ROU | umum | penyusutan aset tetap semua tujuan (K-62); penyusutan aset hak guna (K-64) |
| BUNGA_BANK, BUNGA_SEWA | umum | bunga pinjaman (K-70); bunga sewa (K-64) |
| PDPT_BUNGA, LAIN_LAIN | umum | input bulanan (K-100); kredit |
| LABA_JUAL_ASET | umum | − laba (rugi) pelepasan aset tetap (K-63); Maret rugi, jadi **debit** 1.250.000 |
| PROVISI_BEBAN | umum | K-67 |
| PAJAK_KINI, PAJAK_TANGGUHAN | umum | K-83 (arus Februari kredit), K-85 (kumulatif −2, −4, −3 juta) |
| PPH25 | umum | akun aset tanpa saldo sendiri: jumlah PPh 25 dibayar sejak Januari, tanpa PPh 29; debit |
| UTANG_PPH | umum | − (utang PPh bertanda K-84 + saldo akun PPH25) |
| SALDO_LABA | umum | − saldo laba akhir bulan (K-72); **sudah memuat** laba tahun berjalan dan dividen |
| PERS_BAHAN | E5 | saldo bahan bangsal (K-27) |
| K8_PERS_HABIS | E8 | saldo bahan layanan (K-125) |
| K5_ASET_KONTRAK, K8_ASET_KONTRAK | E5; E8 | K-19a; K-116 butir 1 |
| UM_JUAL | E5 | − saldo uang muka rawat inap (K-18) |
| K5_JAMINAN | E5 | − saldo deposit pasien (K-19) |
| K8_LIAB_MUKA | E8 | − liabilitas kontrak (K-116 butir 4); nol di ketiga bulan |
| UTANG_GAJI | umum | − utang gaji kelima kelompok, **termasuk** LANGSUNG (K-56) |
| akun neraca lain yang berisi | umum | saldo pos itu: KAS, PIUTANG (bruto), CKPN (kredit), PREPAID, ASET_TETAP, AKUM (kredit), ADP, ROU, ASET_PAJAK_TANGGUHAN, UTANG_USAHA, UTANG_LAIN, AKRUAL, UTANG_BPJS, UTANG_THR, UTANG_BONUS, LIAB_IMBALAN, PROVISI, UTANG_BANK (kedua fasilitas), LIAB_SEWA, MODAL, AKUM_OCI (Maret debit 5.000.000) |
| akun yang nol di ketiga bulan | E5 | K5_UTANG_PUNGUT, K5_INSENTIF_TANGGUH, K5_ASET_SEWA_GL, K5_PROP_INV, KAPITALISASI_BUNGA (pengurang beban bunga untuk bunga yang dikapitalisasi; kredit bila berisi; BUNGA_BANK tetap mencatat bunga penuh), dan semua akun berawalan K17 (K-17) |
| akun yang nol di ketiga bulan | E8 | K8_PDPT_ULANG, K8_DINAS, K8_UM_DINAS, K18_ASET_PENGEMBANGAN, K18_BEBAN_AMORT_PENGEMBANGAN, KAPITALISASI_BIAYA (akun lawan biaya yang dikapitalisasi) (K-115) |
| akun yang nol di ketiga bulan | umum | PPN_MASUK, UTANG_PPN, KIRIM, VARIANS, UM_BELI, PIUTANG_TALANGAN, KAS_DIBATASI_LAIN, DERIVATIF, DERIVATIF_LR, SELISIH_KURS, PPH_FINAL, UTANG_PPH_FINAL, GA_SEWA_KANTOR, GA_ASURANSI, GA_PEML_KANTOR, GA_REPRESENTASI, GA_SUMBANGAN, GA_BANK, GA_LAIN_UMUM |

ELIMINASI dan MAP tidak muncul di TB paket ini. Beban pokok laporan (K-100) tersebar di HPP, K8_HPP, dan akun sifat lain di atas; tidak ada akun yang memuat jumlahnya.

### O.3 Pos memo yang tidak memengaruhi laporan

Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo engine:** tarif neto, pendapatan, biaya, dan margin per hari rawat tersedia dan terisi; kebutuhan operator dan jam orang tersedia E5; jam menganggur, utilisasi tertagih, kebutuhan orang, dan nama peran penentu E8; jam alat tersedia dan utilisasi alat; harga, biaya, upah, dan margin per layanan; rasio biaya karyawan; bagian variabel beban pokok; dan semua cek. Cek pembagian orang per peran menunjukkan −81 orang tiap bulan (perawat bangsal); itu wajar di paket ini.

**Memo lapis khusus** (per bulan):
- BOR = okupansi per kamar (K-21). Utilisasi kamar operasi ada di K-111. Pendapatan rawat inap = pendapatan neto E5 semua penjamin; per hari rawat = angka itu ÷ hari rawat terisi.
- Pendapatan rawat jalan = pendapatan neto lini rawat jalan; pendapatan penunjang = pendapatan neto keempat lini lain.
- Beban jasa medis dokter = jasa medis E8 (sudah diindeks inflasi) + volume visite × jasa visite per layanan (**belum** diindeks upah), jadi mulai Februari lebih kecil daripada yang dibebankan.
- Beban obat, BMHP, dan reagen serta persediaan obat dan BMHP **hanya** memuat bahan E8 (1.968.247.640; 1.558.386.604; 2.228.837.698,09 untuk bebannya). Bahan bangsal tidak ikut.
- Biaya layanan total = beban pokok keempat kamar, kedua layanan harian, dan kelima lini; **tanpa** beban kapasitas menganggur dan tenaga menganggur. Karena itu margin layanan lebih besar daripada laba kotor laporan.
- Biaya tetap layanan = upah langsung + energi + overhead keempat kamar (E5 saja).
- Piutang penjamin = jumlah saldo piutang (K-90).

**Pembanding aktual** kosong pada bulan BP, dan cek yang merujuknya tidak dinilai.
Input (kosong pada bulan BP): L3.OPS49.HARI_KAMAR_TAGIH, L3.OPS49.PAKAI_OPNAME_FARMASI, L3.OPS49.JASA_UNIT_KONTRAK, L3.OPS49.KASUS_KLAIM_DIAJUKAN, L2.E8.JAM_TERTAGIH_AKTUAL, L2.E8.JAM_DIBAYAR_AKTUAL, L2.E8.PDPT_GL, L2.E8.PAKAI_GL, L2.E8.BIAYA_SDM_GL, L2.E8.UPAH_KARTU.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL, L1.16.MAP_GL) hanya dipakai di bulan aktual.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota).

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| penjamin `c` | L1, E5, E8 | `pasien BPJS`, `asuransi swasta`, `perusahaan`, `pasien umum` | satu daftar dipakai bersama (K-156) |
| kamar `t` | E5 | `kamar kelas standar`, `kamar kelas menengah`, `kamar kelas utama` (ketiganya `L2.E5.BASIS_UPAH=BULANAN`), `ruang intensif` (`L2.E5.BASIS_UPAH=JAM`) | K-10 sampai K-34 |
| layanan harian `q` | E5 | `visite dokter rawat inap`, `tindakan keperawatan harian` | K-15, K-23 |
| bahan `m` | E5 | `BMHP bangsal`, `makanan pasien` | K-24 sampai K-27 |
| energi `j` | E5 | `listrik bangsal`, `gas medis` | K-28 |
| pool `g` | E5 | `SDM tidak langsung`, `staf operasi`, `penyusutan aset operasi`, `listrik fasilitas`, `air dan utilitas`, `pemeliharaan peralatan`, `pemeliharaan bangunan`, `kebersihan dan keamanan`, `keselamatan dan mutu`, `asuransi operasi` | **wajib sepuluh, berurutan** seperti tabel K-29 |
| konsesi `o`, judul `w` | E5 | tidak ada anggota | K-17 |
| lini `p` | E8 | `kunjungan rawat jalan`, `pemeriksaan laboratorium`, `pemeriksaan radiologi`, `tindakan operasi`, `resep farmasi` | K-112 sampai K-137; nama dirujuk pos memo, wajib persis |
| peran `r` | E8 | `dokter spesialis`, `perawat poli dan penunjang`, `analis dan radiografer` | K-110, K-120 |
| alat `s` | E8 | `analyzer laboratorium`, `alat radiologi`, `kamar operasi` | K-111, K-122; nama `kamar operasi` wajib persis |
| bahan `m` | E8 | `reagen laboratorium`, `obat farmasi`, `BMHP kamar operasi`, `implan` | K-123 sampai K-125 |
| pool `g` | E8 | `upah tidak langsung`, `gaji staf penyelia`, `penyusutan peralatan layanan`, `pemeliharaan dan kalibrasi peralatan`, `kendaraan operasional`, `akreditasi dan lisensi layanan`, `utilitas operasi`, `asuransi operasi dan tanggung gugat`, `pelatihan dan sertifikasi personel`, `pemeliharaan fasilitas operasi` | **wajib sepuluh, berurutan** seperti tabel K-129 |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | nama wajib persis |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | `gedung rumah sakit`, `alat medis dan instalasi gedung`, `CT scan baru` (ketiganya `PABRIK`), `kendaraan operasional` (`JUAL`; dilepas Maret), `peralatan kantor` (`UMUM`); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `genset sewa` (`L1.12.TUJUAN_SEWA=PABRIK`) | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E5.UNIT_TIPE, L2.E5.KANAL, L2.E5.LAYANAN, L2.E5.BAHAN, L2.E5.JENIS_ENERGI, L2.E5.POOL, L2.E5.KONSESI, L2.E5.JUDUL, L2.E8.PERAN, L2.E8.JASA, L2.E8.KANAL, L2.E8.BAHAN, L2.E8.SUMBER_DAYA, L2.E8.POOL, L3.OPS49.ALIRAN, L3.OPS49.TIPE_KAMAR, L3.OPS49.PENJAMIN_INAP, L3.OPS49.LAYANAN_BANGSAL, L3.OPS49.BAHAN_BANGSAL, L3.OPS49.ENERGI, L3.OPS49.PERAN, L3.OPS49.JASA, L3.OPS49.PENJAMIN_LAYAN, L3.OPS49.BAHAN_LAYAN, L3.OPS49.ALAT (semuanya lewat `anggota.csv`).

Kombinasi tanpa isian bernilai nol: standar × asuransi; utama × BPJS. Kombinasi lini dengan peran, alat, atau bahan yang tidak tertulis di `isian.csv` juga nol.
Isian teks lain: status `BP`; tanggal perolehan, bulan siap, bulan lepas, dan bulan mulai sewa (`YYYY-MM`). Basis upah kamar, tujuan aset, tujuan sewa, dan jenis fasilitas tertulis di `anggota.csv` **dan** `isian.csv` dengan nilai yang sama.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol):
- bernilai nol di masukan ini: tarif kamar pada kombinasi tanpa isian (tarif paketnya juga kosong, jadi selisih tarif nol);
- tidak nol di masukan ini: lama rawat (K-12), jumlah permintaan dan kapasitas per kamar (K-21), jumlah kapasitas keempat kamar, volume layanan harian (K-15a), layanan ditagih per lini (K-127), layanan dikerjakan per lini (K-115), tarif layanan (K-114), jam tersedia reguler per peran dan jumlah jam kapasitas (K-120), jam alat tersedia (K-111), stok lalu + jumlah dibeli tiap bahan (K-27, K-125), dan jumlah basis tiap pool dan tarif pool kedua engine. Bila jumlah basis suatu pool nol, isinya masuk beban menganggur engine itu.

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan); semuanya tidak nol di masukan ini: jumlah jam orang keempat kamar (K-33), jumlah jam orang kelima lini (K-133), okupansi normal dan utilisasi normal (K-31, K-131), masa uang muka penjamin yang punya uang muka (K-18), umur aset, masa sewa, masa manfaat biaya dibayar di muka, dan hari kalender.
