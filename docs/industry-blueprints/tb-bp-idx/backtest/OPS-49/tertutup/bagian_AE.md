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

