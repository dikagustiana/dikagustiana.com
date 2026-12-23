# KUNCI OPS-62: pengelolaan limbah terpadu, fasilitas olah dan armada angkut (REKAAN)
Dihitung tangan dari `KEBIJAKAN.md` OPS-62 dan `masukan/` apa adanya, tanpa melihat registry, mesin, atau hasil mesin. Hitungan pendamping: `/home/claude/skenario_ops62/kunci/hitung.py`. Pecahan penuh dipakai di semua langkah; angka di sini dibulatkan hanya untuk ditampilkan. Tafsiran ada di `CATATAN-PENYUSUN.md`.

## 1. Cerita bisnis
Sebuah usaha rekaan menerima limbah umum, limbah industri berbahaya, dan menjual material pulihan. Fasilitasnya punya dua jalur: penimbunan dan insinerasi (2 unit × 200 ton per hari) serta sortir dan daur ulang (1 × 150). Dua kelas truk mengangkut limbah ke fasilitas; truk tidak menagih siapa pun, jadi hanya menambah beban pokok.
Januari normal. Februari sepi: ton umum di jalur timbun 5.940, di bawah minimum tagih 6.500; kedua engine bekerja di bawah utilisasi normal; ada sanksi lingkungan, perbaikan darurat satu truk, dan pembelian dua truk khusus sehingga PPN lebih bayar. Maret ramai: alat berat baru siap pakai, satu truk umum dan kendaraan operasional dilepas, docking truk khusus, pekerjaan penutupan sel, THR, PPh 29, dan dividen 2 miliar, sehingga rekening koran ditarik agar kas tetap 3 miliar.

## 2. Masukan

| Kalender dan indeks (K-05, K-07) | Hitungan | Januari | Februari | Maret |
|---|---|---:|---:|---:|
| Hari kalender | periode.csv | 31 | 28 | 31 |
| Hari kerja | kalender − libur | 25 | 23 | 26 |
| Indeks inflasi | kumulatif | 1,00400000 | 1,00701200 | 1,01204706 |
| Indeks upah | kumulatif | 1,00 | 1,04 | 1,04 |

| Jalur × kanal | Ton diterima J / F / M | Ditolak | Tarif per ton | Potongan | Sengketa |
|---|---|---:|---:|---:|---:|
| jalur penimbunan dan insinerasi, jasa limbah umum | 7.600 / 6.000 / 8.200 | 1% | 280.000 | 0% | 0,5% |
| jalur penimbunan dan insinerasi, jasa limbah industri berbahaya | 1.500 / 1.100 / 1.700 | 3% | 2.200.000 | 5% | 1% |
| jalur sortir dan daur ulang, jasa limbah umum | 2.800 / 2.300 / 3.100 | 2% | 250.000 | 0% | 0% |
| jalur sortir dan daur ulang, material pulihan dan energi | 900 / 800 / 1.000 | 0% | 1.200.000 | 0% | 0% |

Masukan selengkapnya, dalam bentuk `id, indeks: nilai` menurut bulan (`semua` = sama di ketiga bulan), supaya setiap angka di bawah bisa dilacak:

- `L1.1.HARI_LIBUR`: Januari 6; Februari 5; Maret 5
- `L1.1.INFLASI`: Januari 0.004; Februari 0.003; Maret 0.005
- `L1.1.NAIK_UPAH`: Februari 0.04
- `L1.1.STATUS`: semua BP
- `L1.10.ASURANSI_DASAR` keuangan dan umum: semua 8000000
- `L1.10.ATK_DASAR` keuangan dan umum: semua 6000000
- `L1.10.BANK_DASAR` keuangan dan umum: semua 4000000
- `L1.10.IZIN_DASAR` keuangan dan umum: semua 20000000
- `L1.10.KOMUNIKASI_DASAR` keuangan dan umum: semua 9000000
- `L1.10.PERJALANAN_DASAR` keuangan dan umum: semua 15000000
- `L1.10.PROFESIONAL_DASAR` keuangan dan umum: semua 85000000
- `L1.10.SEWA_KANTOR_DASAR` keuangan dan umum: semua 30000000
- `L1.10.TI_DASAR` keuangan dan umum: semua 25000000
- `L1.10.UTIL_KANTOR_DASAR` keuangan dan umum: semua 12000000
- `L1.11.AKUM_AWAL` insinerator dan instalasi olah: semua 9280000000
- `L1.11.AKUM_AWAL` kendaraan operasional: semua 400000000
- `L1.11.AKUM_AWAL` peralatan kantor: semua 300000000
- `L1.11.AKUM_AWAL` sel penimbunan dan lahan urug: semua 30000000000
- `L1.11.BULAN_LEPAS` kendaraan operasional: semua 2027-03
- `L1.11.BULAN_SIAP` alat berat baru: semua 2027-03
- `L1.11.CAPEX` alat berat baru: Januari 2400000000; Februari 1200000000
- `L1.11.HARGA_AWAL` insinerator dan instalasi olah: semua 36000000000
- `L1.11.HARGA_AWAL` kendaraan operasional: semua 900000000
- `L1.11.HARGA_AWAL` peralatan kantor: semua 600000000
- `L1.11.HARGA_AWAL` sel penimbunan dan lahan urug: semua 60000000000
- `L1.11.HASIL_JUAL` kendaraan operasional: Maret 550000000
- `L1.11.NILAI_SISA` alat berat baru: semua 200000000
- `L1.11.NILAI_SISA` insinerator dan instalasi olah: semua 1200000000
- `L1.11.NILAI_SISA` kendaraan operasional: semua 100000000
- `L1.11.TGL` insinerator dan instalasi olah: semua 2023-01
- `L1.11.TGL` kendaraan operasional: semua 2023-01
- `L1.11.TGL` peralatan kantor: semua 2025-01
- `L1.11.TGL` sel penimbunan dan lahan urug: semua 2022-01
- `L1.11.TUJUAN` alat berat baru: semua PABRIK
- `L1.11.TUJUAN` insinerator dan instalasi olah: semua PABRIK
- `L1.11.TUJUAN` kendaraan operasional: semua JUAL
- `L1.11.TUJUAN` peralatan kantor: semua UMUM
- `L1.11.TUJUAN` sel penimbunan dan lahan urug: semua PABRIK
- `L1.11.UMUR` alat berat baru: semua 96
- `L1.11.UMUR` insinerator dan instalasi olah: semua 180
- `L1.11.UMUR` kendaraan operasional: semua 96
- `L1.11.UMUR` peralatan kantor: semua 48
- `L1.11.UMUR` sel penimbunan dan lahan urug: semua 120
- `L1.12.ANGSURAN` kredit investasi: Januari 600000000; Februari 600000000; Maret 600000000
- `L1.12.BAYAR_SEWA` ekskavator sewa: Februari 45000000; Maret 45000000
- `L1.12.BUNGA_PCT` kredit investasi: semua 0.095
- `L1.12.BUNGA_PCT` rekening koran: semua 0.11
- `L1.12.DISKONTO` ekskavator sewa: semua 0.12
- `L1.12.HARI_AKRUAL`: semua 6
- `L1.12.JENIS` kredit investasi: semua BERJANGKA
- `L1.12.JENIS` rekening koran: semua REVOLVER
- `L1.12.KAS_DIBATASI_LAIN`: Januari 1950000000; Februari 2000000000; Maret 2050000000
- `L1.12.KAS_MIN`: semua 3000000000
- `L1.12.MASA_MANFAAT`: semua 12
- `L1.12.MASA_SEWA` ekskavator sewa: semua 24
- `L1.12.MULAI_SEWA` ekskavator sewa: semua 2027-02
- `L1.12.PLAFON` rekening koran: semua 10000000000
- `L1.12.PREPAID_BAYAR`: Januari 480000000
- `L1.12.PROVISI_BEBAN`: Februari 60000000
- `L1.12.PROVISI_PAKAI`: Maret 25000000
- `L1.12.TUJUAN_SEWA` ekskavator sewa: semua PABRIK
- `L1.13.BAYAR_PPH29`: Maret 450000000
- `L1.13.DIVIDEN`: Maret 2000000000
- `L1.13.KOREKSI`: Januari 25000000; Februari 25000000; Maret 25000000
- `L1.13.PAJAK_TANGGUHAN_SALDO`: Januari 320000000; Februari 330000000; Maret 345000000
- `L1.13.PORSI_KENA_PPN` jasa limbah industri berbahaya: semua 1
- `L1.13.PORSI_KENA_PPN` jasa limbah umum: semua 1
- `L1.13.PORSI_KENA_PPN` material pulihan dan energi: semua 1
- `L1.13.PORSI_PPN_MASUKAN`: semua 0.9
- `L1.13.PPH25`: Januari 300000000; Februari 300000000; Maret 300000000
- `L1.13.TARIF_PPH`: semua 0.22
- `L1.13.TARIF_PPN`: semua 0.11
- `L1.14.CKPN_PCT` jasa limbah industri berbahaya: semua 0.01
- `L1.14.CKPN_PCT` jasa limbah umum: semua 0.02
- `L1.14.CKPN_PCT` material pulihan dan energi: semua 0.005
- `L1.14.DPO_BAHAN`: semua 30
- `L1.14.DPO_LAIN`: semua 25
- `L1.14.DSO` jasa limbah industri berbahaya: semua 30
- `L1.14.DSO` jasa limbah umum: semua 45
- `L1.14.DSO` material pulihan dan energi: semua 14
- `L1.15.LAIN_LAIN`: Februari 12000000
- `L1.15.PDPT_BUNGA`: Januari 9000000; Februari 9000000; Maret 9000000
- `L1.18.BIAYA_BERSAMA`: Januari 200000000; Februari 200000000; Maret 200000000
- `L1.18.PORSI_ENTITAS`: semua 0.25
- `L1.8.KOMISI_PCT` material pulihan dan energi: semua 0.02
- `L1.8.PROMOSI_DASAR`: Januari 20000000; Februari 15000000; Maret 20000000
- `L1.9.BATAS_JP`: semua 10000000
- `L1.9.BATAS_KES`: semua 12000000
- `L1.9.BAYAR_PESANGON`: Februari 40000000
- `L1.9.BULAN_BONUS`: semua 12
- `L1.9.BULAN_THR`: semua 3
- `L1.9.FAKTOR_BONUS` JUAL: semua 1
- `L1.9.FAKTOR_BONUS` LANGSUNG: semua 1
- `L1.9.FAKTOR_BONUS` STAF_PABRIK: semua 1
- `L1.9.FAKTOR_BONUS` TIDAK_LANGSUNG: semua 1
- `L1.9.FAKTOR_BONUS` UMUM: semua 2
- `L1.9.FAKTOR_THR` JUAL: semua 1
- `L1.9.FAKTOR_THR` LANGSUNG: semua 1
- `L1.9.FAKTOR_THR` STAF_PABRIK: semua 1
- `L1.9.FAKTOR_THR` TIDAK_LANGSUNG: semua 1
- `L1.9.FAKTOR_THR` UMUM: semua 1
- `L1.9.GAJI_POKOK` JUAL: semua 8000000
- `L1.9.GAJI_POKOK` LANGSUNG: semua 4800000
- `L1.9.GAJI_POKOK` STAF_PABRIK: semua 9000000
- `L1.9.GAJI_POKOK` TIDAK_LANGSUNG: semua 4500000
- `L1.9.GAJI_POKOK` UMUM: semua 11000000
- `L1.9.HARI_BAYAR_BPJS`: semua 12
- `L1.9.HARI_BAYAR_GAJI`: semua 4
- `L1.9.HC_DASAR` JUAL: semua 4
- `L1.9.HC_DASAR` LANGSUNG: semua 72
- `L1.9.HC_DASAR` STAF_PABRIK: semua 8
- `L1.9.HC_DASAR` TIDAK_LANGSUNG: semua 14
- `L1.9.HC_DASAR` UMUM: semua 12
- `L1.9.IMBALAN_KERJA`: Januari 25000000; Februari 25000000; Maret 25000000
- `L1.9.LEMBUR_PCT` LANGSUNG: semua 0.1
- `L1.9.LEMBUR_PCT` TIDAK_LANGSUNG: semua 0.05
- `L1.9.TARIF_JAM_HARIAN`: semua 25000
- `L1.9.TARIF_JHT`: semua 0.037
- `L1.9.TARIF_JKK`: semua 0.0054
- `L1.9.TARIF_JKM`: semua 0.003
- `L1.9.TARIF_JP`: semua 0.02
- `L1.9.TARIF_KES`: semua 0.04
- `L1.9.TUNJANGAN` JUAL: semua 1500000
- `L1.9.TUNJANGAN` LANGSUNG: semua 600000
- `L1.9.TUNJANGAN` STAF_PABRIK: semua 1500000
- `L1.9.TUNJANGAN` TIDAK_LANGSUNG: semua 500000
- `L1.9.TUNJANGAN` UMUM: semua 2500000
- `L1.9.UKUR_ULANG`: Maret 15000000
- `L2.E5.BEBAN_JUAL_LAIN` material pulihan dan energi: Januari 15000000; Februari 12000000; Maret 16000000
- `L2.E5.DEPOSIT_KEMBALI` jasa limbah industri berbahaya: Maret 100000000
- `L2.E5.DEPOSIT_POTONG` jasa limbah industri berbahaya: Februari 20000000
- `L2.E5.DEPOSIT_TERIMA` jasa limbah industri berbahaya: Januari 300000000
- `L2.E5.ENERGI_UNIT` jalur penimbunan dan insinerasi, listrik proses: semua 25
- `L2.E5.ENERGI_UNIT` jalur sortir dan daur ulang, listrik proses: semua 8
- `L2.E5.HARGA_ENERGI` listrik proses: semua 1500
- `L2.E5.HC_HARIAN`: semua 10
- `L2.E5.JAM_ORANG_HARI`: semua 8
- `L2.E5.LUAS_UNIT` jalur penimbunan dan insinerasi: semua 40000
- `L2.E5.LUAS_UNIT` jalur sortir dan daur ulang: semua 6000
- `L2.E5.MIN_TAGIH` jalur penimbunan dan insinerasi, jasa limbah umum: semua 6500
- `L2.E5.POOL_AIR_DASAR`: semua 20000000
- `L2.E5.POOL_AIR_TARIF`: semua 2000
- `L2.E5.POOL_LISTRIK_TARIF`: semua 150000
- `L2.E5.POOL_PEML_ALAT_TARIF`: semua 80000
- `L2.E5.POOL_VAR_PCT` SDM tidak langsung: semua 0.2
- `L2.E5.POOL_VAR_PCT` air dan utilitas: semua 0.4
- `L2.E5.POOL_VAR_PCT` kebersihan dan keamanan: semua 0.3
- `L2.E5.POOL_VAR_PCT` listrik fasilitas: semua 0.5
- `L2.E5.POOL_VAR_PCT` pemeliharaan peralatan: semua 0.3
- `L2.E6.DARURAT` truk angkut limbah umum: Februari 45000000
- `L2.E6.DOCKING_BAYAR` truk khusus limbah berbahaya: Maret 180000000
- `L2.E6.DOCKING_SISA_UMUR` truk khusus limbah berbahaya: semua 15
- `L2.E6.HARI_KASBON`: semua 3
- `L2.E6.HARI_KLAIM`: semua 30
- `L2.E6.HASIL_LEPAS_UNIT` truk angkut limbah umum: semua 150000000
- `L2.E6.HC_HARIAN`: semua 6
- `L2.E6.INTERVAL_DOCKING` truk khusus limbah berbahaya: semua 24
- `L2.E6.JAM_ORANG_LAYANAN` truk angkut limbah umum, jasa limbah umum: semua 1
- `L2.E6.KLAIM_PULIH_PCT` truk angkut limbah umum: semua 0.6
- `L2.E6.POOL_BENGKEL_TARIF`: semua 20000
- `L2.E6.POOL_RT_DASAR`: semua 8000000
- `L2.E6.POOL_TELEMATIKA_DASAR`: semua 12000000
- `L2.E6.POOL_UTILITAS_DASAR`: semua 15000000
- `L2.E6.POOL_UTILITAS_TARIF`: semua 5000
- `L2.E6.POOL_VAR_PCT` pemeliharaan pool: semua 0.4
- `L2.E6.POOL_VAR_PCT` sdm tidak langsung: semua 0.2
- `L2.E6.POOL_VAR_PCT` utilitas pool: semua 0.5
- `L2.E6.PORSI_ENERGI` BBM: semua 1
- `L2.E6.SELISIH_PAKAI` BBM: semua 0.03
- `L2.E6.UNIT_LEPAS` truk angkut limbah umum: Maret 1
- `L2.E6.UNIT_LEPAS_KELOLA` truk angkut limbah umum: Maret 1
- `L2.E6.UNIT_SISA_UMUR` truk angkut limbah umum: semua 72
- `L2.E6.UNIT_SISA_UMUR` truk khusus limbah berbahaya: semua 60
- `L3.OPS62.ASURANSI_ARMADA` truk angkut limbah umum: semua 18000000
- `L3.OPS62.ASURANSI_ARMADA` truk khusus limbah berbahaya: semua 30000000
- `L3.OPS62.ASURANSI_FASILITAS`: semua 45000000
- `L3.OPS62.AWAK_PER_UNIT` truk angkut limbah umum: semua 2.5
- `L3.OPS62.AWAK_PER_UNIT` truk khusus limbah berbahaya: semua 2
- `L3.OPS62.BAN_PER_KM` truk angkut limbah umum: semua 0.004
- `L3.OPS62.BAN_PER_KM` truk khusus limbah berbahaya: semua 0.005
- `L3.OPS62.BASIS_UPAH_FASILITAS` jalur penimbunan dan insinerasi: semua BULANAN
- `L3.OPS62.BASIS_UPAH_FASILITAS` jalur sortir dan daur ulang: semua JAM
- `L3.OPS62.BENGKEL_ARMADA`: semua 60000000
- `L3.OPS62.DISKONTO_PENUTUPAN`: semua 0.08
- `L3.OPS62.ESTIMASI_PENUTUPAN`: semua 45000000000
- `L3.OPS62.HARGA_BAHAN_OLAH` bahan kimia pengolahan: semua 18000
- `L3.OPS62.HARGA_BAHAN_OLAH` solar alat berat: Januari 13500; Februari 13500; Maret 14000
- `L3.OPS62.HARGA_BAN`: semua 250000
- `L3.OPS62.HARGA_BBM`: Januari 12500; Februari 12500; Maret 13000
- `L3.OPS62.HARGA_UNIT_BARU` truk khusus limbah berbahaya: semua 1400000000
- `L3.OPS62.HARI_BELUM_BERNOTA` jasa limbah industri berbahaya: semua 7
- `L3.OPS62.HARI_BELUM_BERNOTA` jasa limbah umum: semua 5
- `L3.OPS62.HARI_JALUR_HENTI` jalur penimbunan dan insinerasi: Januari 1; Februari 3; Maret 1
- `L3.OPS62.HARI_JALUR_HENTI` jalur sortir dan daur ulang: semua 2
- `L3.OPS62.HARI_LIBUR_ANGKUT` truk angkut limbah umum: semua 4
- `L3.OPS62.HARI_SANKSI`: Februari 2
- `L3.OPS62.HARI_SERVIS` truk angkut limbah umum: semua 2
- `L3.OPS62.HARI_SERVIS` truk khusus limbah berbahaya: semua 2
- `L3.OPS62.INTENSITAS_TAGIHAN` jalur penimbunan dan insinerasi, retainer bulanan pelanggan: semua 0.0015
- `L3.OPS62.INTENSITAS_TAGIHAN` jalur penimbunan dan insinerasi, surcharge limbah khusus: semua 1
- `L3.OPS62.INTENSITAS_TAGIHAN` jalur sortir dan daur ulang, retainer bulanan pelanggan: semua 0.0015
- `L3.OPS62.IZIN_UJI_ARMADA`: semua 35000000
- `L3.OPS62.JAM_ALAT_JALUR` jalur penimbunan dan insinerasi: semua 0.01
- `L3.OPS62.JAM_ALAT_JALUR` jalur sortir dan daur ulang: semua 0.006
- `L3.OPS62.JAM_ORANG_JALUR` jalur penimbunan dan insinerasi: semua 0.08
- `L3.OPS62.JAM_ORANG_JALUR` jalur sortir dan daur ulang: semua 0.25
- `L3.OPS62.KAPASITAS_URUG_TOTAL`: semua 1500000
- `L3.OPS62.KAP_MUATAN_TON` truk angkut limbah umum: semua 10
- `L3.OPS62.KAP_MUATAN_TON` truk khusus limbah berbahaya: semua 8
- `L3.OPS62.KAP_NORMAL_ARMADA`: semua 0.8
- `L3.OPS62.KELOMPOK_INPUT_ARMADA` BBM: semua BBM
- `L3.OPS62.KELOMPOK_INPUT_ARMADA` ban dan pelumas: semua PERAWATAN
- `L3.OPS62.KEPADATAN_URUG`: semua 0.9
- `L3.OPS62.KM_PER_TRIP` truk angkut limbah umum, jasa limbah umum: semua 45
- `L3.OPS62.KM_PER_TRIP` truk angkut limbah umum, material pulihan dan energi: semua 60
- `L3.OPS62.KM_PER_TRIP` truk khusus limbah berbahaya, jasa limbah industri berbahaya: semua 120
- `L3.OPS62.KOREKTIF_LINDI`: semua 120000000
- `L3.OPS62.KOSONG_KM_PCT` truk angkut limbah umum: semua 0.45
- `L3.OPS62.KOSONG_KM_PCT` truk khusus limbah berbahaya: semua 0.5
- `L3.OPS62.LISTRIK_FASILITAS`: semua 180000000
- `L3.OPS62.LITER_PER_KM` truk angkut limbah umum: semua 0.33
- `L3.OPS62.LITER_PER_KM` truk khusus limbah berbahaya: semua 0.4
- `L3.OPS62.MASA_UANG_MUKA` jasa limbah industri berbahaya: semua 3
- `L3.OPS62.MUATAN_TON_TRIP` truk angkut limbah umum, jasa limbah umum: semua 8
- `L3.OPS62.MUATAN_TON_TRIP` truk angkut limbah umum, material pulihan dan energi: semua 10
- `L3.OPS62.MUATAN_TON_TRIP` truk khusus limbah berbahaya, jasa limbah industri berbahaya: semua 6
- `L3.OPS62.NILAI_SANKSI`: semua 75000000
- `L3.OPS62.PAKAI_BAHAN_TON` jalur penimbunan dan insinerasi, bahan kimia pengolahan: semua 1.2
- `L3.OPS62.PAKAI_BAHAN_TON` jalur penimbunan dan insinerasi, solar alat berat: semua 1.5
- `L3.OPS62.PAKAI_BAHAN_TON` jalur sortir dan daur ulang, bahan kimia pengolahan: semua 0.3
- `L3.OPS62.PAKAI_BAHAN_TON` jalur sortir dan daur ulang, solar alat berat: semua 0.8
- `L3.OPS62.PEKERJAAN_PENUTUPAN`: Maret 350000000
- `L3.OPS62.PEMANTAUAN_LINGKUNGAN`: semua 60000000
- `L3.OPS62.PEML_ALAT_FASILITAS`: semua 220000000
- `L3.OPS62.PEML_AREA`: semua 90000000
- `L3.OPS62.PORSI_ANGKUT` truk angkut limbah umum, jasa limbah umum: semua 0.65
- `L3.OPS62.PORSI_ANGKUT` truk angkut limbah umum, material pulihan dan energi: semua 0.5
- `L3.OPS62.PORSI_ANGKUT` truk khusus limbah berbahaya, jasa limbah industri berbahaya: semua 0.8
- `L3.OPS62.PORSI_BERSAMA_E5`: semua 0.55
- `L3.OPS62.PORSI_BERSAMA_E6`: semua 0.45
- `L3.OPS62.PORSI_SUBKON_ANGKUT` truk angkut limbah umum, jasa limbah umum: semua 0.1
- `L3.OPS62.PORSI_TIMBUN`: semua 0.6
- `L3.OPS62.PORSI_UANG_MUKA` jasa limbah industri berbahaya: semua 0.2
- `L3.OPS62.POTONGAN_KHUSUS_PCT` jalur penimbunan dan insinerasi, jasa limbah industri berbahaya: semua 0.05
- `L3.OPS62.PREMI_LEMBUR_TRIP` truk angkut limbah umum, jasa limbah umum: semua 40000
- `L3.OPS62.PREMI_LEMBUR_TRIP` truk angkut limbah umum, material pulihan dan energi: semua 40000
- `L3.OPS62.PREMI_LEMBUR_TRIP` truk khusus limbah berbahaya, jasa limbah industri berbahaya: semua 120000
- `L3.OPS62.PUNGUT_TITIPAN` jasa limbah umum: semua 0.02
- `L3.OPS62.RESIDU_SORTIR_PCT`: semua 0.3
- `L3.OPS62.RETRIBUSI_TRIP` truk angkut limbah umum, jasa limbah umum: semua 25000
- `L3.OPS62.RETRIBUSI_TRIP` truk khusus limbah berbahaya, jasa limbah industri berbahaya: semua 80000
- `L3.OPS62.SENGKETA_PCT` jalur penimbunan dan insinerasi, jasa limbah industri berbahaya: semua 0.01
- `L3.OPS62.SENGKETA_PCT` jalur penimbunan dan insinerasi, jasa limbah umum: semua 0.005
- `L3.OPS62.SERVIS_BULANAN` truk angkut limbah umum: semua 1500000
- `L3.OPS62.SERVIS_BULANAN` truk khusus limbah berbahaya: semua 2500000
- `L3.OPS62.SERVIS_PER_KM` truk angkut limbah umum: semua 900
- `L3.OPS62.SERVIS_PER_KM` truk khusus limbah berbahaya: semua 1300
- `L3.OPS62.STOK_BAHAN_OLAH` bahan kimia pengolahan: semua 20
- `L3.OPS62.STOK_BAHAN_OLAH` solar alat berat: semua 7
- `L3.OPS62.STOK_INPUT_ARMADA` BBM: semua 4
- `L3.OPS62.STOK_INPUT_ARMADA` ban dan pelumas: semua 30
- `L3.OPS62.TARIF_KOMPONEN` retainer bulanan pelanggan, jasa limbah industri berbahaya: semua 15000000
- `L3.OPS62.TARIF_KOMPONEN` retainer bulanan pelanggan, jasa limbah umum: semua 15000000
- `L3.OPS62.TARIF_KOMPONEN` surcharge limbah khusus, jasa limbah industri berbahaya: semua 100000
- `L3.OPS62.TARIF_TON` jalur penimbunan dan insinerasi, jasa limbah industri berbahaya: semua 2200000
- `L3.OPS62.TARIF_TON` jalur penimbunan dan insinerasi, jasa limbah umum: semua 280000
- `L3.OPS62.TARIF_TON` jalur sortir dan daur ulang, jasa limbah umum: semua 250000
- `L3.OPS62.TARIF_TON` jalur sortir dan daur ulang, material pulihan dan energi: semua 1200000
- `L3.OPS62.TARIF_VENDOR_TRIP` truk angkut limbah umum, jasa limbah umum: semua 1400000
- `L3.OPS62.TOLAK_PCT` jalur penimbunan dan insinerasi, jasa limbah industri berbahaya: semua 0.03
- `L3.OPS62.TOLAK_PCT` jalur penimbunan dan insinerasi, jasa limbah umum: semua 0.01
- `L3.OPS62.TOLAK_PCT` jalur sortir dan daur ulang, jasa limbah umum: semua 0.02
- `L3.OPS62.TON_DITERIMA` jalur penimbunan dan insinerasi, jasa limbah industri berbahaya: Januari 1500; Februari 1100; Maret 1700
- `L3.OPS62.TON_DITERIMA` jalur penimbunan dan insinerasi, jasa limbah umum: Januari 7600; Februari 6000; Maret 8200
- `L3.OPS62.TON_DITERIMA` jalur sortir dan daur ulang, jasa limbah umum: Januari 2800; Februari 2300; Maret 3100
- `L3.OPS62.TON_DITERIMA` jalur sortir dan daur ulang, material pulihan dan energi: Januari 900; Februari 800; Maret 1000
- `L3.OPS62.TON_PER_JALUR_HARI` jalur penimbunan dan insinerasi: semua 200
- `L3.OPS62.TON_PER_JALUR_HARI` jalur sortir dan daur ulang: semua 150
- `L3.OPS62.TRIP_PER_UNIT_HARI` truk angkut limbah umum: semua 2
- `L3.OPS62.TRIP_PER_UNIT_HARI` truk khusus limbah berbahaya: semua 1.5
- `L3.OPS62.UANG_JALAN_TRIP` truk angkut limbah umum, jasa limbah umum: semua 75000
- `L3.OPS62.UANG_JALAN_TRIP` truk angkut limbah umum, material pulihan dan energi: semua 90000
- `L3.OPS62.UANG_JALAN_TRIP` truk khusus limbah berbahaya, jasa limbah industri berbahaya: semua 200000
- `L3.OPS62.UMUR_UNIT_BARU` truk khusus limbah berbahaya: semua 96
- `L3.OPS62.UNIT_BARU` truk khusus limbah berbahaya: Februari 2
- `L3.OPS62.UNIT_JALUR` jalur penimbunan dan insinerasi: semua 2
- `L3.OPS62.UNIT_JALUR` jalur sortir dan daur ulang: semua 1
- `L3.OPS62.UTIL_NORMAL`: semua 0.75

## 3. Kapasitas dan kegiatan

| E5 (K-20 sampai K-23a) | Hitungan | Januari | Februari | Maret |
|---|---|---:|---:|---:|
| Kapasitas jalur timbun | 2 × 200 × (hari − henti) | 12.000 | 10.000 | 12.000 |
| Kapasitas jalur sortir | 1 × 150 × (hari − henti) | 4.350 | 3.900 | 4.350 |
| Ton terolah jalur penimbunan dan insinerasi, jasa limbah umum | diterima × (1 − ditolak) | 7.524 | 5.940 | 8.118 |
| Ton terolah jalur penimbunan dan insinerasi, jasa limbah industri berbahaya | diterima × (1 − ditolak) | 1.455 | 1.067 | 1.649 |
| Ton terolah jalur sortir dan daur ulang, jasa limbah umum | diterima × (1 − ditolak) | 2.744 | 2.254 | 3.038 |
| Ton terolah jalur sortir dan daur ulang, material pulihan dan energi | diterima × (1 − ditolak) | 900 | 800 | 1.000 |
| Ton ditagih jalur timbun, umum | maks(terolah; 6.500) | 7.524 | 6.500 | 8.118 |
| Okupansi total | ton terolah ÷ kapasitas | 0,772049 | 0,723813 | 0,844343 |
| Faktor serap E5 | min(1; okupansi ÷ 0,75) | 1,000000 | 0,965084 | 1,000000 |
| Jam orang timbun | ton × 0,08 | 718,32 | 560,56 | 781,36 |
| Jam orang sortir | ton × 0,25 | 911,00 | 763,50 | 1.009,50 |
| Jam alat timbun | ton × 0,01 | 89,790 | 70,070 | 97,670 |
| Jam alat sortir | ton × 0,006 | 21,864 | 18,324 | 24,228 |

Okupansi:

- Januari: (8.979 + 3.644) ÷ (12.000 + 4.350) = 0,772049
- Februari: (7.007 + 3.054) ÷ (10.000 + 3.900) = 0,723813
- Maret: (9.767 + 4.038) ÷ (12.000 + 4.350) = 0,844343

| E6 (K-110 sampai K-113, K-150) | Hitungan | Januari | Februari | Maret |
|---|---|---:|---:|---:|
| Trip umum, umum | 65% × ton ditagih umum ÷ 8 | 834,2750 | 711,2625 | 906,4250 |
| Trip umum, material | 50% × ton material ÷ 10 | 45,0000 | 40,0000 | 50,0000 |
| Trip khusus, berbahaya | 80% × ton berbahaya ÷ 6 | 194,0000 | 142,2667 | 219,8667 |
| Trip pihak ketiga | 10% × trip umum, umum | 83,4275 | 71,1262 | 90,6425 |
| Truk umum tersedia | akhir bulan lalu | 18 | 18 | 18 |
| Truk khusus tersedia | akhir bulan lalu | 6 | 6 | 8 |
| Unit-hari siap umum | truk × (hari kerja + 4 − 2) | 486 | 450 | 504 |
| Unit-hari siap khusus | truk × (hari kerja − 2) | 138 | 126 | 192 |
| Orang-hari siap umum | truk × 2,5 × hari siap | 1.215 | 1.125 | 1.260 |
| Orang-hari siap khusus | truk × 2 × hari siap | 276 | 252 | 384 |
| Utilisasi armada | (trip umum ÷ 2 + trip khusus ÷ 1,5) ÷ unit-hari siap | 0,844963 | 0,755057 | 0,832570 |
| Faktor serap E6 | min(1; utilisasi ÷ 0,8) | 1,000000 | 0,943821 | 1,000000 |
| Km total umum | km bermuatan ÷ 0,55 | 66.342,0682 | 56.738,4205 | 72.200,3864 |
| Km total khusus | km bermuatan ÷ 0,5 | 46.560,0000 | 34.144,0000 | 52.768,0000 |

Km truk umum:

- Januari: (750,8475 × 45 + 45,0000 × 60) ÷ (1 − 0,45) = 66.342,0682
- Februari: (640,1363 × 45 + 40,0000 × 60) ÷ (1 − 0,45) = 56.738,4205
- Maret: (815,7825 × 45 + 50,0000 × 60) ÷ (1 − 0,45) = 72.200,3864

## 4. Pendapatan, uang muka, provisi

| Pendapatan (K-10 sampai K-16) | Hitungan | Januari | Februari | Maret |
|---|---|---:|---:|---:|
| Kotor jalur penimbunan dan insinerasi, jasa limbah umum | ton ditagih × tarif | 2.106.720.000 | 1.820.000.000 | 2.273.040.000 |
| Kotor jalur penimbunan dan insinerasi, jasa limbah industri berbahaya | ton ditagih × tarif | 3.201.000.000 | 2.347.400.000 | 3.627.800.000 |
| Kotor jalur sortir dan daur ulang, jasa limbah umum | ton ditagih × tarif | 686.000.000 | 563.500.000 | 759.500.000 |
| Kotor jalur sortir dan daur ulang, material pulihan dan energi | ton ditagih × tarif | 1.080.000.000 | 960.000.000 | 1.200.000.000 |
| Potongan | 5% × kotor timbun, berbahaya | 160.050.000 | 117.370.000 | 181.390.000 |
| Klaim | (kotor − potongan) × 0,5% atau 1% | 40.943.100 | 31.400.300 | 45.829.300 |
| retainer bulanan pelanggan, jasa limbah umum | volume × tarif | 231.030.000 | 184.365.000 | 251.010.000 |
| retainer bulanan pelanggan, jasa limbah industri berbahaya | volume × tarif | 32.737.500 | 24.007.500 | 37.102.500 |
| surcharge limbah khusus, jasa limbah industri berbahaya | volume × tarif | 145.500.000 | 106.700.000 | 164.900.000 |
| Neto jasa limbah umum | tonase neto + layanan | 3.013.216.400 | 2.558.765.000 | 3.272.184.800 |
| Neto jasa limbah industri berbahaya | tonase neto + layanan | 3.188.778.000 | 2.338.437.200 | 3.613.948.400 |
| Neto material pulihan dan energi | tonase neto + layanan | 1.080.000.000 | 960.000.000 | 1.200.000.000 |
| **Pendapatan bersih** | jumlah | 7.281.994.400 | 5.857.202.200 | 8.086.133.200 |

Neto kanal berbahaya:

- Januari: 3.201.000.000 × 0,95 × 0,99 + 1.455 × 0,0015 × 15.000.000 + 1.455 × 100.000 = 3.188.778.000
- Februari: 2.347.400.000 × 0,95 × 0,99 + 1.067 × 0,0015 × 15.000.000 + 1.067 × 100.000 = 2.338.437.200
- Maret: 3.627.800.000 × 0,95 × 0,99 + 1.649 × 0,0015 × 15.000.000 + 1.649 × 100.000 = 3.613.948.400

| Uang muka, jaminan, titipan, aset kontrak (K-18 sampai K-19b) | Hitungan | Januari | Februari | Maret |
|---|---|---:|---:|---:|
| Uang muka diterima | 20% × kotor berbahaya | 640.200.000 | 469.480.000 | 725.560.000 |
| Uang muka diperhitungkan | ⅓ tiap penerimaan sejak Januari | 213.400.000 | 369.893.333 | 611.746.667 |
| Saldo uang muka | lalu + diterima − diperhitungkan | 1.726.800.000 | 1.826.386.667 | 1.940.200.000 |
| Saldo uang jaminan | lalu + terima − kembali − potong | 1.100.000.000 | 1.080.000.000 | 980.000.000 |
| Pungutan = saldo titipan | 2% × (kotor − potongan) umum | 55.854.400 | 47.670.000 | 60.650.800 |
| Aset kontrak umum | neto tonase × 5 ÷ hari | 448.739.742 | 424.000.000 | 487.286.258 |
| Aset kontrak berbahaya | neto tonase × 7 ÷ hari | 679.799.468 | 551.932.425 | 770.439.397 |

| Provisi penutupan dan sanksi (K-19c, K-19d) | Hitungan | Januari | Februari | Maret |
|---|---|---:|---:|---:|
| Ton ditimbun | 60% timbun + 30% sortir | 6.480,60 | 5.120,40 | 7.071,60 |
| Volume (m³) | ÷ 0,9 | 7.200,67 | 5.689,33 | 7.857,33 |
| Penyisihan | 45 miliar × m³ ÷ 1.500.000 | 216.020.000 | 170.680.000 | 235.720.000 |
| Akresi | saldo lalu × 8% ÷ 12 | 43.333.333 | 45.062.356 | 46.500.638 |
| Pekerjaan dibayar | masukan | 0 | 0 | 350.000.000 |
| Saldo provisi | lalu + penyisihan + akresi − dibayar | 6.759.353.333 | 6.975.095.689 | 6.907.316.327 |
| Sanksi | 2 × 75 juta | 0 | 150.000.000 | 0 |

## 5. Bahan dan energi

**bahan olah: bahan kimia pengolahan** (K-24 sampai K-27, K-117 sampai K-119)

- Januari: pakai 11.868,000; target 6.015,871; beli 11.868,000 + 6.015,871 − 7.700,000 = 10.183,871 × 18.000 = 183.309.677; rata-rata (138.600.000 + 183.309.677) ÷ (7.700,000 + 10.183,871) = 18.000,0000; beban 213.624.000; saldo akhir 108.285.677
- Februari: pakai 9.324,600; target 9.237,000; beli 9.324,600 + 9.237,000 − 6.015,871 = 12.545,729 × 18.000 = 225.823.123; rata-rata (108.285.677 + 225.823.123) ÷ (6.015,871 + 12.545,729) = 18.000,0000; beban 167.842.800; saldo akhir 166.266.000
- Maret: pakai 12.931,800; target 8.343,097; beli 12.931,800 + 8.343,097 − 9.237,000 = 12.037,897 × 18.000 = 216.682.142; rata-rata (166.266.000 + 216.682.142) ÷ (9.237,000 + 12.037,897) = 18.000,0000; beban 232.772.400; saldo akhir 150.175.742

**bahan olah: solar alat berat** (K-24 sampai K-27, K-117 sampai K-119)

- Januari: pakai 16.383,700; target 2.925,029; beli 16.383,700 + 2.925,029 − 3.700,000 = 15.608,729 × 13.500 = 210.717.842; rata-rata (49.950.000 + 210.717.842) ÷ (3.700,000 + 15.608,729) = 13.500,0000; beban 221.179.950; saldo akhir 39.487.892
- Februari: pakai 12.953,700; target 4.470,225; beli 12.953,700 + 4.470,225 − 2.925,029 = 14.498,896 × 13.500 = 195.735.096; rata-rata (39.487.892 + 195.735.096) ÷ (2.925,029 + 14.498,896) = 13.500,0000; beban 174.874.950; saldo akhir 60.348.038
- Maret: pakai 17.880,900; target 4.037,623; beli 17.880,900 + 4.037,623 − 4.470,225 = 17.448,298 × 14.000 = 244.276.166; rata-rata (60.348.038 + 244.276.166) ÷ (4.470,225 + 17.448,298) = 13.898,0263; beban 248.509.219; saldo akhir 56.114.985

**input armada: BBM** (K-24 sampai K-27, K-117 sampai K-119)

- Januari: pakai 41.732,389; target 4.303,576; beli 41.732,389 + 4.303,576 − 5.200,000 = 40.835,965 × 12.500 = 510.449.567; rata-rata (64.480.000 + 510.449.567) ÷ (5.200,000 + 40.835,965) = 12.488,7045; beban 521.183.473; saldo akhir 53.746.094
- Februari: pakai 33.352,717; target 6.611,618; beli 33.352,717 + 6.611,618 − 4.303,576 = 35.660,759 × 12.500 = 445.759.486; rata-rata (53.746.094 + 445.759.486) ÷ (4.303,576 + 35.660,759) = 12.498,7836; beban 416.868.395; saldo akhir 82.637.185
- Maret: pakai 46.281,327; target 5.971,784; beli 46.281,327 + 5.971,784 − 6.611,618 = 45.641,493 × 13.000 = 593.339.413; rata-rata (82.637.185 + 593.339.413) ÷ (6.611,618 + 45.641,493) = 12.936,5808; beban 598.722.130; saldo akhir 77.254.468

**input armada: ban dan pelumas** (K-24 sampai K-27, K-117 sampai K-119)

- Januari: pakai 498,168; target 384,845; beli 498,168 + 384,845 − 430,000 = 453,014 × 250.000 = 113.253.443; rata-rata (105.350.000 + 113.253.443) ÷ (430,000 + 453,014) = 247.565,1569; beban 123.329.107; saldo akhir 95.274.336
- Februari: pakai 397,674; target 592,116; beli 397,674 + 592,116 − 384,845 = 604,944 × 250.000 = 151.236.031; rata-rata (95.274.336 + 151.236.031) ÷ (384,845 + 604,944) = 249.053,2954; beban 99.041.941; saldo akhir 147.468.426
- Maret: pakai 552,642; target 534,814; beli 552,642 + 534,814 − 592,116 = 495,340 × 250.000 = 123.835.001; rata-rata (147.468.426 + 123.835.001) ÷ (592,116 + 495,340) = 249.484,5227; beban 137.875.512; saldo akhir 133.427.915

| Energi langsung (K-28) | Hitungan | Januari | Februari | Maret |
|---|---|---:|---:|---:|
| jalur penimbunan dan insinerasi | ton terolah × 25 kWh × 1.500 × indeks | 338.059.350 | 264.604.991 | 370.674.886 |
| jalur sortir dan daur ulang | ton terolah × 8 kWh × 1.500 × indeks | 43.902.912 | 36.904.976 | 49.039.752 |

## 6. SDM (K-50 sampai K-58)

| Upah harian (K-52) | Hitungan | Januari | Februari | Maret |
|---|---|---:|---:|---:|
| E5 | jam orang sortir × 25.000 × indeks upah | 22.775.000,00 | 19.851.000,00 | 26.247.000,00 |
| E6 | [trip umum × 65.000 + trip material × 40.000 + trip khusus × 120.000] × indeks upah | 73.885.087,50 | 62.692.090,50 | 84.666.257,00 |

Januari:

| Kelompok | Orang | Dasar upah | Gaji + lembur | Upah harian | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| LANGSUNG | 72 | 5.400.000 | 427.680.000 | 96.660.088 | 32.400.000 | 32.400.000 | 40.979.520 | 630.119.608 | 67.656.785 | 15.863.040 |
| TIDAK_LANGSUNG | 14 | 5.000.000 | 73.500.000 | 0 | 5.833.333 | 5.833.333 | 7.378.000 | 92.544.667 | 9.483.871 | 2.856.000 |
| STAF_PABRIK | 8 | 10.500.000 | 84.000.000 | 0 | 7.000.000 | 7.000.000 | 8.773.600 | 106.773.600 | 10.838.710 | 3.396.232 |
| JUAL | 4 | 9.500.000 | 38.000.000 | 0 | 3.166.667 | 3.166.667 | 4.005.200 | 48.338.533 | 4.903.226 | 1.550.400 |
| UMUM | 12 | 13.500.000 | 162.000.000 | 0 | 13.500.000 | 27.000.000 | 15.514.800 | 218.014.800 | 20.903.226 | 6.005.729 |

Februari:

| Kelompok | Orang | Dasar upah | Gaji + lembur | Upah harian | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| LANGSUNG | 72 | 5.616.000 | 444.787.200 | 82.543.091 | 33.696.000 | 33.696.000 | 42.618.701 | 637.340.991 | 75.332.899 | 18.265.157 |
| TIDAK_LANGSUNG | 14 | 5.200.000 | 76.440.000 | 0 | 6.066.667 | 6.066.667 | 7.673.120 | 96.246.453 | 10.920.000 | 3.288.480 |
| STAF_PABRIK | 8 | 10.920.000 | 87.360.000 | 0 | 7.280.000 | 7.280.000 | 9.060.544 | 110.980.544 | 12.480.000 | 3.883.090 |
| JUAL | 4 | 9.880.000 | 39.520.000 | 0 | 3.293.333 | 3.293.333 | 4.165.408 | 50.272.075 | 5.645.714 | 1.785.175 |
| UMUM | 12 | 14.040.000 | 168.480.000 | 0 | 14.040.000 | 28.080.000 | 15.808.992 | 226.408.992 | 24.068.571 | 6.775.282 |

Maret:

| Kelompok | Orang | Dasar upah | Gaji + lembur | Upah harian | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| LANGSUNG | 72 | 5.616.000 | 444.787.200 | 110.913.257 | 33.696.000 | 33.696.000 | 42.618.701 | 665.711.158 | 71.703.285 | 16.497.562 |
| TIDAK_LANGSUNG | 14 | 5.200.000 | 76.440.000 | 0 | 6.066.667 | 6.066.667 | 7.673.120 | 96.246.453 | 9.863.226 | 2.970.240 |
| STAF_PABRIK | 8 | 10.920.000 | 87.360.000 | 0 | 7.280.000 | 7.280.000 | 9.060.544 | 110.980.544 | 11.272.258 | 3.507.307 |
| JUAL | 4 | 9.880.000 | 39.520.000 | 0 | 3.293.333 | 3.293.333 | 4.165.408 | 50.272.075 | 5.099.355 | 1.612.416 |
| UMUM | 12 | 14.040.000 | 168.480.000 | 0 | 14.040.000 | 28.080.000 | 15.808.992 | 226.408.992 | 21.739.355 | 6.119.610 |

| Saldo SDM | Hitungan | Januari | Februari | Maret |
|---|---|---:|---:|---:|
| Utang THR | lalu + akrual; Maret dibayar habis | 619.000.000 | 683.376.000 | 0 |
| Utang bonus | lalu + akrual | 75.400.000 | 153.816.000 | 232.232.000 |
| Liabilitas imbalan | lalu + 25 juta − pesangon + ukur ulang | 3.025.000.000 | 3.010.000.000 | 3.050.000.000 |

## 7. Aset, sewa, dibayar di muka

| Register (K-60 sampai K-63) | Hitungan | Januari | Februari | Maret |
|---|---|---:|---:|---:|
| Penyusutan sel penimbunan dan lahan urug | (harga − sisa) ÷ umur | 500.000.000 | 500.000.000 | 500.000.000 |
| Penyusutan insinerator dan instalasi olah | (harga − sisa) ÷ umur | 193.333.333 | 193.333.333 | 193.333.333 |
| Penyusutan alat berat baru | (harga − sisa) ÷ umur | 0 | 0 | 35.416.667 |
| Penyusutan kendaraan operasional | (harga − sisa) ÷ umur | 8.333.333 | 8.333.333 | 0 |
| Penyusutan peralatan kantor | (harga − sisa) ÷ umur | 12.500.000 | 12.500.000 | 12.500.000 |
| Belanja modal | masukan | 2.400.000.000 | 1.200.000.000 | 0 |
| AdP | pindah ke harga di Maret | 2.400.000.000 | 3.600.000.000 | 0 |
| Nilai buku register | harga − akumulasi | 56.805.833.333 | 56.091.666.667 | 58.467.083.333 |
| Laba pelepasan kendaraan | 550.000.000 − 483.333.333 | 0 | 0 | 66.666.667 |

| Sewa dan dibayar di muka (K-64, K-65); nilai kini = 45.000.000 × Σ 1,01^−n (n = 0..23) = 965.511.951 | Hitungan | Januari | Februari | Maret |
|---|---|---:|---:|---:|
| Bunga sewa | liabilitas lalu × 1% | 0 | 0 | 9.205.120 |
| Penyusutan hak guna | nilai kini ÷ 24 | 0 | 40.229.665 | 40.229.665 |
| Liabilitas sewa | lalu + tambah + bunga − bayar | 0 | 920.511.951 | 884.717.070 |
| Aset hak guna | lalu + tambah − penyusutan | 0 | 925.282.286 | 885.052.622 |
| Amortisasi dibayar di muka | 120 juta ÷ 12 + 480 juta ÷ 12 | 50.000.000 | 50.000.000 | 50.000.000 |
| Saldo dibayar di muka | lalu + bayar − amortisasi | 550.000.000 | 500.000.000 | 450.000.000 |

| Docking dan truk (K-123 sampai K-126) | Hitungan | Januari | Februari | Maret |
|---|---|---:|---:|---:|
| Amortisasi docking | 150 juta ÷ 15 + 180 juta ÷ 24 | 10.000.000 | 10.000.000 | 17.500.000 |
| Saldo docking | lalu + bayar − amortisasi | 140.000.000 | 130.000.000 | 292.500.000 |
| Dasar penyusutan truk umum | 6.480 juta; Maret × (1 − 1 ÷ 18) | 6.480.000.000 | 6.480.000.000 | 6.120.000.000 |
| Penyusutan truk umum | dasar ÷ 72 | 90.000.000 | 90.000.000 | 85.000.000 |
| Penyusutan truk khusus | 4.200 juta ÷ 60 + 2.800 juta ÷ 96 | 70.000.000 | 99.166.667 | 99.166.667 |
| Nilai buku dilepas | 6.300 juta ÷ 18 × 1 | 0 | 0 | 350.000.000 |
| Laba (rugi) pelepasan truk | 150 juta − nilai buku | 0 | 0 | -200.000.000 |
| Nilai buku truk umum | lalu − penyusutan − dilepas | 6.390.000.000 | 6.300.000.000 | 5.865.000.000 |
| Nilai buku truk khusus | lalu + beli − penyusutan | 4.130.000.000 | 6.830.833.333 | 6.731.666.667 |

## 8. Pool dan beban pokok

Januari, E5 (faktor serap 1,000000):

| Pool | Bagian dasar | Variabel | Tetap | Tetap terserap | Ke jalur penimbunan dan insinerasi | Ke jalur sortir dan daur ulang | Bertarif |
|---|---:|---:|---:|---:|---:|---:|---:|
| SDM tidak langsung | 50.899.567 | 10.179.913 | 40.719.653 | 40.719.653 | 22.440.145 | 28.459.422 | 0 |
| staf operasi | 58.725.480 | 0 | 58.725.480 | 58.725.480 | 25.890.363 | 32.835.117 | 0 |
| penyusutan aset operasi | 381.333.333 | 0 | 381.333.333 | 381.333.333 | 306.660.935 | 74.672.399 | 0 |
| listrik fasilitas | 180.720.000 | 90.360.000 | 90.360.000 | 90.360.000 | 145.331.549 | 35.388.451 | 16.815.092 |
| air dan utilitas | 20.080.000 | 8.032.000 | 12.048.000 | 12.048.000 | 14.283.318 | 5.796.682 | 25.346.984 |
| pemeliharaan peralatan | 220.880.000 | 66.264.000 | 154.616.000 | 154.616.000 | 177.627.449 | 43.252.551 | 8.968.049 |
| pemeliharaan bangunan | 90.360.000 | 0 | 90.360.000 | 90.360.000 | 84.055.814 | 6.304.186 | 0 |
| kebersihan dan keamanan | 120.480.000 | 36.144.000 | 84.336.000 | 84.336.000 | 112.074.419 | 8.405.581 | 0 |
| keselamatan dan mutu | 60.240.000 | 0 | 60.240.000 | 60.240.000 | 42.849.953 | 17.390.047 | 0 |
| asuransi operasi | 45.180.000 | 0 | 45.180.000 | 45.180.000 | 36.332.887 | 8.847.113 | 0 |

Kontrol: dasar 1.228.898.380 = dialokasikan 1.228.898.380 + menganggur 0. Overhead per anggota: jalur penimbunan dan insinerasi 1.006.310.971; jalur sortir dan daur ulang 273.717.535.

Januari, E6 (faktor serap 1,000000):

| Pool | Bagian dasar | Variabel | Tetap | Tetap terserap | Ke truk angkut limbah umum | Ke truk khusus limbah berbahaya | Bertarif |
|---|---:|---:|---:|---:|---:|---:|---:|
| sdm tidak langsung | 41.645.100 | 8.329.020 | 33.316.080 | 33.316.080 | 33.936.148 | 7.708.952 | 0 |
| staf armada | 48.048.120 | 0 | 48.048.120 | 48.048.120 | 39.153.901 | 8.894.219 | 0 |
| penyusutan armada | 312.000.000 | 0 | 312.000.000 | 312.000.000 | 243.000.000 | 69.000.000 | 0 |
| asuransi armada | 42.168.000 | 0 | 42.168.000 | 42.168.000 | 32.842.385 | 9.325.615 | 0 |
| izin dan uji berkala | 35.140.000 | 0 | 35.140.000 | 35.140.000 | 27.368.654 | 7.771.346 | 0 |
| pemeliharaan pool | 60.240.000 | 24.096.000 | 36.144.000 | 36.144.000 | 46.917.692 | 13.322.308 | 12.529.920 |
| telematika | 12.048.000 | 0 | 12.048.000 | 12.048.000 | 9.383.538 | 2.664.462 | 0 |
| utilitas pool | 15.060.000 | 7.530.000 | 7.530.000 | 7.530.000 | 11.729.423 | 3.330.577 | 3.132.480 |
| rumah tangga pool | 8.032.000 | 0 | 8.032.000 | 8.032.000 | 6.545.191 | 1.486.809 | 0 |

Kontrol: dasar 574.381.220 = dialokasikan 574.381.220 + menganggur 0. Overhead per anggota: truk angkut limbah umum 463.075.532; truk khusus limbah berbahaya 126.968.088.

Februari, E5 (faktor serap 0,965084):

| Pool | Bagian dasar | Variabel | Tetap | Tetap terserap | Ke jalur penimbunan dan insinerasi | Ke jalur sortir dan daur ulang | Bertarif |
|---|---:|---:|---:|---:|---:|---:|---:|
| SDM tidak langsung | 52.935.549 | 10.587.110 | 42.348.439 | 40.869.799 | 21.785.028 | 29.671.880 | 0 |
| staf operasi | 61.039.299 | 0 | 61.039.299 | 58.908.047 | 24.939.576 | 33.968.471 | 0 |
| penyusutan aset operasi | 403.459.649 | 0 | 403.459.649 | 389.372.425 | 308.655.857 | 80.716.568 | 0 |
| listrik fasilitas | 181.262.160 | 90.631.080 | 90.631.080 | 87.466.599 | 141.178.184 | 36.919.495 | 13.352.073 |
| air dan utilitas | 20.140.240 | 8.056.096 | 12.084.144 | 11.662.213 | 13.732.849 | 5.985.460 | 20.263.095 |
| pemeliharaan peralatan | 221.542.640 | 66.462.792 | 155.079.848 | 149.665.070 | 171.324.742 | 44.803.119 | 7.121.105 |
| pemeliharaan bangunan | 90.631.080 | 0 | 90.631.080 | 87.466.599 | 81.364.278 | 6.102.321 | 0 |
| kebersihan dan keamanan | 120.841.440 | 36.252.432 | 84.589.008 | 81.635.493 | 109.663.186 | 8.224.739 | 0 |
| keselamatan dan mutu | 60.420.720 | 0 | 60.420.720 | 58.311.066 | 40.610.838 | 17.700.228 | 0 |
| asuransi operasi | 45.315.540 | 0 | 45.315.540 | 43.733.300 | 34.667.424 | 9.065.875 | 0 |

Kontrol: dasar 1.257.588.317 = dialokasikan 1.221.080.119 + menganggur 36.508.198. Overhead per anggota: jalur penimbunan dan insinerasi 978.263.334; jalur sortir dan daur ulang 283.553.059.

Februari, E6 (faktor serap 0,943821):

| Pool | Bagian dasar | Variabel | Tetap | Tetap terserap | Ke truk angkut limbah umum | Ke truk khusus limbah berbahaya | Bertarif |
|---|---:|---:|---:|---:|---:|---:|---:|
| sdm tidak langsung | 43.310.904 | 8.662.181 | 34.648.723 | 32.702.181 | 33.794.414 | 7.569.949 | 0 |
| staf armada | 49.941.245 | 0 | 49.941.245 | 47.135.580 | 38.509.460 | 8.626.119 | 0 |
| penyusutan armada | 330.103.349 | 0 | 330.103.349 | 311.558.367 | 243.404.975 | 68.153.393 | 0 |
| asuransi armada | 42.294.504 | 0 | 42.294.504 | 39.918.428 | 31.186.272 | 8.732.156 | 0 |
| izin dan uji berkala | 35.245.420 | 0 | 35.245.420 | 33.265.356 | 25.988.560 | 7.276.797 | 0 |
| pemeliharaan pool | 60.420.720 | 24.168.288 | 36.252.432 | 34.215.795 | 45.612.565 | 12.771.518 | 11.600.778 |
| telematika | 12.084.144 | 0 | 12.084.144 | 11.405.265 | 8.910.363 | 2.494.902 | 0 |
| utilitas pool | 15.105.180 | 7.552.590 | 7.552.590 | 7.128.291 | 11.469.438 | 3.211.443 | 2.900.195 |
| rumah tangga pool | 8.056.096 | 0 | 8.056.096 | 7.603.510 | 6.212.018 | 1.391.492 | 0 |

Kontrol: dasar 596.561.562 = dialokasikan 565.315.832 + menganggur 31.245.730. Overhead per anggota: truk angkut limbah umum 456.416.949; truk khusus limbah berbahaya 123.399.856.

Maret, E5 (faktor serap 1,000000):

| Pool | Bagian dasar | Variabel | Tetap | Tetap terserap | Ke jalur penimbunan dan insinerasi | Ke jalur sortir dan daur ulang | Bertarif |
|---|---:|---:|---:|---:|---:|---:|---:|
| SDM tidak langsung | 52.935.549 | 10.587.110 | 42.348.439 | 42.348.439 | 23.096.010 | 29.839.539 | 0 |
| staf operasi | 61.039.299 | 0 | 61.039.299 | 61.039.299 | 26.631.711 | 34.407.588 | 0 |
| penyusutan aset operasi | 422.938.816 | 0 | 422.938.816 | 422.938.816 | 338.877.046 | 84.061.770 | 0 |
| listrik fasilitas | 182.168.471 | 91.084.235 | 91.084.235 | 91.084.235 | 145.961.333 | 36.207.138 | 18.504.977 |
| air dan utilitas | 20.240.941 | 8.096.376 | 12.144.565 | 12.144.565 | 14.320.411 | 5.920.530 | 27.942.619 |
| pemeliharaan peralatan | 222.650.353 | 66.795.106 | 155.855.247 | 155.855.247 | 178.397.185 | 44.253.169 | 9.869.321 |
| pemeliharaan bangunan | 91.084.235 | 0 | 91.084.235 | 91.084.235 | 84.729.521 | 6.354.714 | 0 |
| kebersihan dan keamanan | 121.445.647 | 36.433.694 | 85.011.953 | 85.011.953 | 112.972.695 | 8.472.952 | 0 |
| keselamatan dan mutu | 60.722.824 | 0 | 60.722.824 | 60.722.824 | 42.961.233 | 17.761.591 | 0 |
| asuransi operasi | 45.542.118 | 0 | 45.542.118 | 45.542.118 | 36.490.333 | 9.051.785 | 0 |

Kontrol: dasar 1.280.768.253 = dialokasikan 1.280.768.253 + menganggur 0. Overhead per anggota: jalur penimbunan dan insinerasi 1.046.941.532; jalur sortir dan daur ulang 290.143.639.

Maret, E6 (faktor serap 1,000000):

| Pool | Bagian dasar | Variabel | Tetap | Tetap terserap | Ke truk angkut limbah umum | Ke truk khusus limbah berbahaya | Bertarif |
|---|---:|---:|---:|---:|---:|---:|---:|
| sdm tidak langsung | 43.310.904 | 8.662.181 | 34.648.723 | 34.648.723 | 33.194.488 | 10.116.416 | 0 |
| staf armada | 49.941.245 | 0 | 49.941.245 | 49.941.245 | 38.276.137 | 11.665.108 | 0 |
| penyusutan armada | 346.040.849 | 0 | 346.040.849 | 346.040.849 | 250.581.305 | 95.459.545 | 0 |
| asuransi armada | 47.566.212 | 0 | 47.566.212 | 47.566.212 | 34.444.498 | 13.121.714 | 0 |
| izin dan uji berkala | 35.421.647 | 0 | 35.421.647 | 35.421.647 | 25.650.158 | 9.771.489 | 0 |
| pemeliharaan pool | 60.722.824 | 24.289.129 | 36.433.694 | 36.433.694 | 43.971.700 | 16.751.124 | 14.087.695 |
| telematika | 12.144.565 | 0 | 12.144.565 | 12.144.565 | 8.794.340 | 3.350.225 | 0 |
| utilitas pool | 15.180.706 | 7.590.353 | 7.590.353 | 7.590.353 | 10.992.925 | 4.187.781 | 3.521.924 |
| rumah tangga pool | 8.096.376 | 0 | 8.096.376 | 8.096.376 | 6.205.252 | 1.891.124 | 0 |

Kontrol: dasar 618.425.327 = dialokasikan 618.425.327 + menganggur 0. Overhead per anggota: truk angkut limbah umum 464.862.596; truk khusus limbah berbahaya 171.172.351.

| Beban pokok E5 (K-33, K-34, K-37) | Hitungan | Januari | Februari | Maret |
|---|---|---:|---:|---:|
| Bahan jalur penimbunan dan insinerasi | pakai × rata-rata | 375.771.150 | 293.242.950 | 414.580.235 |
| Upah operator jalur penimbunan dan insinerasi | SDM LANGSUNG × 55% × porsi jam orang | 152.790.817 | 148.405.153 | 159.748.969 |
| Energi jalur penimbunan dan insinerasi | bagian 5 | 338.059.350 | 264.604.991 | 370.674.886 |
| Overhead jalur penimbunan dan insinerasi | tabel pool | 1.006.310.971 | 978.263.334 | 1.046.941.532 |
| **Beban pokok** jalur penimbunan dan insinerasi | jumlah | 1.872.932.288 | 1.684.516.427 | 1.991.945.621 |
| Bahan jalur sortir dan daur ulang | pakai × rata-rata | 59.032.800 | 49.474.800 | 66.701.384 |
| Upah operator jalur sortir dan daur ulang | SDM LANGSUNG × 55% × porsi jam orang | 193.774.967 | 202.132.393 | 206.392.168 |
| Energi jalur sortir dan daur ulang | bagian 5 | 43.902.912 | 36.904.976 | 49.039.752 |
| Overhead jalur sortir dan daur ulang | tabel pool | 273.717.535 | 283.553.059 | 290.143.639 |
| **Beban pokok** jalur sortir dan daur ulang | jumlah | 570.428.214 | 572.065.227 | 612.276.943 |
| Menganggur | tetap × (1 − serap) | 0 | 36.508.198 | 0 |
| Penyisihan penutupan | bagian 4 | 216.020.000 | 170.680.000 | 235.720.000 |
| **Beban pokok E5** | jumlah | 2.659.380.502 | 2.463.769.853 | 2.839.942.565 |
| Overhead tunai E5 | pool 4 sampai 10 + energi | 1.171.032.388 | 1.082.400.060 | 1.219.886.145 |

| Beban pokok E6 (K-137) | Hitungan | Januari | Februari | Maret |
|---|---|---:|---:|---:|
| Upah awak truk angkut limbah umum | SDM LANGSUNG × 45% × porsi awak | 223.858.282 | 226.423.773 | 220.994.278 |
| BBM | pakai × rata-rata | 281.616.152 | 241.043.906 | 317.475.482 |
| Ban dan pelumas | pakai × rata-rata | 65.695.938 | 56.523.562 | 72.051.516 |
| Servis | (km × tarif + truk × tetap) × indeks | 87.054.693 | 78.611.967 | 93.088.440 |
| Darurat | masukan | 0 | 45.000.000 | 0 |
| Uang jalan | trip sendiri × tarif × indeks | 60.605.017 | 51.972.110 | 66.474.983 |
| Retribusi | trip sendiri × tarif × indeks | 18.846.272 | 16.115.622 | 20.640.257 |
| Pihak ketiga | trip × 1.400.000 | 116.798.500 | 99.576.750 | 126.899.500 |
| Docking | bagian 7 | 0 | 0 | 0 |
| Penyusutan truk | bagian 7 | 90.000.000 | 90.000.000 | 85.000.000 |
| Overhead | tabel pool | 463.075.532 | 456.416.949 | 464.862.596 |
| **Beban pokok truk angkut limbah umum** | jumlah | 1.407.550.385 | 1.361.684.639 | 1.467.487.052 |
| Upah awak truk khusus limbah berbahaya | SDM LANGSUNG × 45% × porsi awak | 59.695.542 | 60.379.673 | 78.575.743 |
| BBM | pakai × rata-rata | 239.567.321 | 175.824.489 | 281.246.648 |
| Ban dan pelumas | pakai × rata-rata | 57.633.169 | 42.518.379 | 65.823.996 |
| Servis | (km × tarif + truk × tetap) × indeks | 75.830.112 | 59.803.623 | 89.665.750 |
| Darurat | masukan | 0 | 0 | 0 |
| Uang jalan | trip sendiri × tarif × indeks | 38.955.200 | 28.652.848 | 44.503.083 |
| Retribusi | trip sendiri × tarif × indeks | 15.582.080 | 11.461.139 | 17.801.233 |
| Pihak ketiga | trip × 1.400.000 | 0 | 0 | 0 |
| Docking | bagian 7 | 10.000.000 | 10.000.000 | 17.500.000 |
| Penyusutan truk | bagian 7 | 70.000.000 | 99.166.667 | 99.166.667 |
| Overhead | tabel pool | 126.968.088 | 123.399.856 | 171.172.351 |
| **Beban pokok truk khusus limbah berbahaya** | jumlah | 694.231.512 | 611.206.673 | 865.455.471 |
| Menganggur | tetap × (1 − serap) | 0 | 31.245.730 | 0 |
| **Beban pokok E6** | jumlah | 2.101.781.897 | 2.004.137.043 | 2.332.942.522 |
| Overhead tunai E6 | pool 4 sampai 9 + servis + retribusi + pihak ketiga + darurat, tanpa uang jalan | 502.462.057 | 498.276.138 | 544.837.129 |
| Beban pokok per ton jasa | (E5 + E6) ÷ ton ditagih umum dan berbahaya | 406.138,5651 | 454.934,0083 | 403.973,8451 |

## 9. Laba rugi

| Laba rugi (K-40 sampai K-45, K-83 sampai K-87, K-100) | Hitungan | Januari | Februari | Maret |
|---|---|---:|---:|---:|
| Pendapatan bersih | bagian 4 | 7.281.994.400 | 5.857.202.200 | 8.086.133.200 |
| Beban pokok | E5 + E6 | 4.761.162.399 | 4.467.906.895 | 5.172.885.087 |
| **Laba kotor** |  | 2.520.832.001 | 1.389.295.305 | 2.913.248.113 |
| Komisi | 2% × neto material | 21.600.000 | 19.200.000 | 24.000.000 |
| Promosi | dasar × indeks | 20.080.000 | 15.105.180 | 20.240.941 |
| SDM JUAL | bagian 6 | 48.338.533 | 50.272.075 | 50.272.075 |
| Penyusutan JUAL | bagian 7 | 8.333.333 | 8.333.333 | 0 |
| Kerugian piutang | cadangan akhir − lalu | 5.271.615 | -14.402.924 | 23.337.302 |
| Penjualan khusus | masukan | 15.000.000 | 12.000.000 | 16.000.000 |
| **Beban penjualan** | jumlah | 118.623.481 | 90.507.664 | 133.850.318 |
| Beban umum tunai | 214 juta × indeks | 214.856.000 | 215.500.568 | 216.578.071 |
| SDM UMUM | bagian 6 | 218.014.800 | 226.408.992 | 226.408.992 |
| Penyusutan UMUM | bagian 7 | 12.500.000 | 12.500.000 | 12.500.000 |
| Imbalan kerja | masukan | 25.000.000 | 25.000.000 | 25.000.000 |
| Amortisasi dibayar di muka | bagian 7 | 50.000.000 | 50.000.000 | 50.000.000 |
| Biaya bersama | 200 juta × 25% | 50.000.000 | 50.000.000 | 50.000.000 |
| **Beban umum** | jumlah | 570.370.800 | 579.409.560 | 580.487.063 |
| Lain-lain | lihat aritmetika di bawah | 0 | -151.000.000 | -133.333.333 |
| **Laba usaha** |  | 1.831.837.720 | 568.378.080 | 2.065.577.398 |
| Penyusutan total | register + hak guna + docking + truk | 884.166.667 | 953.562.998 | 983.146.331 |
| EBITDA | laba usaha + penyusutan | 2.716.004.386 | 1.521.941.078 | 3.048.723.730 |
| Bunga kredit investasi | saldo lalu × 9,5% ÷ 12 | 237.500.000 | 232.750.000 | 228.000.000 |
| Beban keuangan bersih | bunga + bunga sewa + akresi − 9 juta | 271.833.333 | 268.812.356 | 274.705.757 |
| **Laba sebelum pajak** |  | 1.560.004.386 | 299.565.725 | 1.790.871.641 |
| Penghasilan kena pajak kumulatif | laba kumulatif + koreksi kumulatif | 1.585.004.386 | 1.909.570.111 | 3.725.441.752 |
| PPh tahun berjalan | × 22% | 348.700.965 | 420.105.424 | 819.597.186 |
| Pajak kini | tahun berjalan − bulan lalu | 348.700.965 | 71.404.459 | 399.491.761 |
| Pajak tangguhan | saldo lalu − saldo kini | -10.000.000 | -10.000.000 | -15.000.000 |
| **Laba bersih** |  | 1.221.303.421 | 238.161.265 | 1.406.379.880 |
| OCI | − pengukuran kembali | 0 | 0 | -15.000.000 |
| **Laba komprehensif** |  | 1.221.303.421 | 238.161.265 | 1.391.379.880 |

Lain-lain:

- Januari: 0 (register) + 0 (truk) + 0 (jaminan) + 0 (klaim) + 0 (input) − 0 (provisi) − 0 (sanksi) = 0
- Februari: 0 (register) + 0 (truk) + 20.000.000 (jaminan) + 27.000.000 (klaim) + 12.000.000 (input) − 60.000.000 (provisi) − 150.000.000 (sanksi) = -151.000.000
- Maret: 66.666.667 (register) + -200.000.000 (truk) + 0 (jaminan) + 0 (klaim) + 0 (input) − 0 (provisi) − 0 (sanksi) = -133.333.333

## 10. PPN, PPh, modal kerja

| PPN dan PPh (K-80 sampai K-84) | Hitungan | Januari | Februari | Maret |
|---|---|---:|---:|---:|
| PPN keluaran | (neto − diperhitungkan + diterima) × 11% | 847.967.384 | 655.246.775 | 901.994.119 |
| Pembelian bahan dan input | bagian 5 | 1.017.730.529 | 1.018.553.736 | 1.178.132.722 |
| Pembelian non-bahan | umum + tunai E5 + tunai E6 + promosi + khusus | 1.923.430.445 | 1.823.281.947 | 2.017.542.286 |
| Belanja modal + penutupan + docking + truk | masukan | 2.400.000.000 | 4.000.000.000 | 530.000.000 |
| PPN masukan | jumlah dasar × 11% × 90% | 528.774.936 | 677.341.733 | 368.841.826 |
| Setoran | saldo positif bulan lalu | 450.000.000 | 319.192.448 | 0 |
| **Saldo PPN** | lalu + keluaran − masukan − setoran | 319.192.448 | -22.094.957 | 511.057.336 |
| **Utang PPh** | lalu + pajak kini − PPh 25 − PPh 29 | 498.700.965 | 270.105.424 | -80.402.814 |

Saldo PPN:

- Januari: 450.000.000 + 847.967.384 − 528.774.936 − 450.000.000 = 319.192.448
- Februari: 319.192.448 + 655.246.775 − 677.341.733 − 319.192.448 = -22.094.957
- Maret: -22.094.957 + 901.994.119 − 368.841.826 − 0 = 511.057.336

Utang PPh:

- Januari: 450.000.000 + 348.700.965 − 300.000.000 − 0 = 498.700.965
- Februari: 498.700.965 + 71.404.459 − 300.000.000 − 0 = 270.105.424
- Maret: 270.105.424 + 399.491.761 − 300.000.000 − 450.000.000 = -80.402.814

| Aset modal kerja (K-90, K-94, K-95) | Hitungan | Januari | Februari | Maret |
|---|---|---:|---:|---:|
| Piutang jasa limbah umum | (neto − diperhitungkan) × 1,11 × 45 ÷ hari | 4.855.166.425 | 4.564.653.991 | 5.272.439.702 |
| Piutang jasa limbah industri berbahaya | (neto − diperhitungkan) × 1,11 × 30 ÷ hari | 3.196.131.852 | 2.341.161.099 | 3.224.945.733 |
| Piutang material pulihan dan energi | (neto − diperhitungkan) × 1,11 × 14 ÷ hari | 541.393.548 | 532.800.000 | 601.548.387 |
| Pendapatan jasa dan material kotor | kotor tonase + layanan | 7.482.987.500 | 6.005.972.500 | 8.313.352.500 |
| Hari piutang gabungan | jumlah piutang × hari ÷ pendapatan kotor | 35,5972 | 34,6790 | 33,9294 |
| Cadangan kerugian | 2%; 1%; 0,5% | -131.771.615 | -117.368.691 | -140.705.993 |
| Persediaan | bagian 5 | 296.793.999 | 456.719.649 | 416.973.110 |
| Aset kontrak | bagian 4 | 1.128.539.210 | 975.932.425 | 1.257.725.655 |
| Kasbon | uang jalan × 3 ÷ hari | 9.634.860 | 8.638.388 | 10.739.813 |
| Piutang klaim, klaim bulan itu | klaim × min(1; 30 ÷ hari) | 0 | 27.000.000 | 0 |
| Piutang klaim, sisa klaim bulan lalu | klaim lalu × min(1; maks(0; 30 − hari) ÷ hari bulan lalu) | 0 | 0 | 0 |
| Dibayar di muka | bagian 7 | 550.000.000 | 500.000.000 | 450.000.000 |
| **Aset modal kerja** | jumlah | 10.445.888.279 | 9.289.536.861 | 11.093.666.406 |

| Liabilitas modal kerja (K-91, K-92, K-96) | Hitungan | Januari | Februari | Maret |
|---|---|---:|---:|---:|
| Utang usaha | beli × 1,099 × 30 ÷ hari | 1.082.405.663 | 1.199.347.024 | 1.253.001.156 |
| Utang lain-lain | non-bahan × 1,099 × 25 ÷ hari | 1.704.717.789 | 1.789.095.410 | 1.788.128.204 |
| Akrual | (umum + tunai E5 + tunai E6) × 6 ÷ hari | 365.487.183 | 384.895.021 | 383.477.680 |
| Utang THR | bagian 6 | 619.000.000 | 683.376.000 | 0 |
| Utang gaji | bagian 6 | 113.785.818 | 128.447.184 | 119.677.478 |
| Utang BPJS | bagian 6 | 29.671.401 | 33.997.185 | 30.707.135 |
| Utang bonus | bagian 6 | 75.400.000 | 153.816.000 | 232.232.000 |
| Liabilitas imbalan | bagian 6 | 3.025.000.000 | 3.010.000.000 | 3.050.000.000 |
| Utang PPh | bertanda | 498.700.965 | 270.105.424 | -80.402.814 |
| Saldo PPN | bertanda | 319.192.448 | -22.094.957 | 511.057.336 |
| Provisi umum | lalu + beban − pakai | 150.000.000 | 210.000.000 | 185.000.000 |
| Uang muka pelanggan | bagian 4 | 1.726.800.000 | 1.826.386.667 | 1.940.200.000 |
| Uang jaminan | bagian 4 | 1.100.000.000 | 1.080.000.000 | 980.000.000 |
| Pungutan titipan | bagian 4 | 55.854.400 | 47.670.000 | 60.650.800 |
| Provisi penutupan | bagian 4 | 6.759.353.333 | 6.975.095.689 | 6.907.316.327 |
| **Liabilitas modal kerja** | jumlah | 17.625.369.000 | 17.770.136.647 | 17.361.045.300 |

## 11. Arus kas dan neraca

| Arus kas (K-71, K-103) | Hitungan | Januari | Februari | Maret |
|---|---|---:|---:|---:|
| Laba bersih |  | 1.221.303.421 | 238.161.265 | 1.406.379.880 |
| Penyusutan total | + | 884.166.667 | 953.562.998 | 983.146.331 |
| Pajak tangguhan | + | -10.000.000 | -10.000.000 | -15.000.000 |
| Laba pelepasan | − (register + truk) | 0 | 0 | 133.333.333 |
| Kenaikan aset modal kerja | − | -429.008.279 | 1.156.351.418 | -1.804.129.545 |
| Kenaikan liabilitas modal kerja | + | 1.280.794.934 | 144.767.647 | -409.091.347 |
| Pengukuran kembali | − | 0 | 0 | -15.000.000 |
| **Operasi** | jumlah | 2.947.256.743 | 2.482.843.328 | 279.638.653 |
| Hasil pelepasan | + | 0 | 0 | 700.000.000 |
| Belanja modal | − | -2.400.000.000 | -1.200.000.000 | 0 |
| Docking dan truk | − | 0 | -2.800.000.000 | -180.000.000 |
| Kenaikan kas dibatasi | − | -50.000.000 | -50.000.000 | -50.000.000 |
| **Investasi** | jumlah | -2.450.000.000 | -4.050.000.000 | 470.000.000 |
| Angsuran | − | -600.000.000 | -600.000.000 | -600.000.000 |
| Pokok sewa | − | 0 | -45.000.000 | -35.794.880 |
| Dividen | − | 0 | 0 | -2.000.000.000 |
| **Pendanaan sebelum revolver** | jumlah | -600.000.000 | -645.000.000 | -2.635.794.880 |
| Kas sebelum revolver | kas lalu + tiga arus | 5.897.256.743 | 3.685.100.071 | 1.798.943.844 |
| Penarikan revolver | 3 miliar − kas sebelum revolver | 0 | 0 | 1.201.056.156 |
| **Pendanaan** |  | -600.000.000 | -645.000.000 | -1.434.738.724 |
| **Arus kas bersih** |  | -102.743.257 | -2.212.156.672 | -685.100.071 |

Kas akhir:

- Januari: 6.000.000.000 + 2.947.256.743 + -2.450.000.000 + -600.000.000 = 5.897.256.743
- Februari: 5.897.256.743 + 2.482.843.328 + -4.050.000.000 + -645.000.000 = 3.685.100.071
- Maret: 3.685.100.071 + 279.638.653 + 470.000.000 + -1.434.738.724 = 3.000.000.000

| Neraca (K-102) | Hitungan | Januari | Februari | Maret |
|---|---|---:|---:|---:|
| Kas |  | 5.897.256.743 | 3.685.100.071 | 3.000.000.000 |
| Aset modal kerja | bagian 10 | 10.445.888.279 | 9.289.536.861 | 11.093.666.406 |
| Aset register | bagian 7 | 56.805.833.333 | 56.091.666.667 | 58.467.083.333 |
| AdP |  | 2.400.000.000 | 3.600.000.000 | 0 |
| Aset hak guna |  | 0 | 925.282.286 | 885.052.622 |
| Aset kelolaan engine | docking + truk | 10.660.000.000 | 13.260.833.333 | 12.889.166.667 |
| Pajak tangguhan |  | 320.000.000 | 330.000.000 | 345.000.000 |
| Kas dibatasi |  | 1.950.000.000 | 2.000.000.000 | 2.050.000.000 |
| **Jumlah aset** |  | 88.478.978.355 | 89.182.419.219 | 88.729.969.028 |
| Liabilitas modal kerja | bagian 10 | 17.625.369.000 | 17.770.136.647 | 17.361.045.300 |
| Pinjaman | berjangka + revolver | 29.400.000.000 | 28.800.000.000 | 29.401.056.156 |
| Liabilitas sewa |  | 0 | 920.511.951 | 884.717.070 |
| **Jumlah liabilitas** |  | 47.025.369.000 | 47.490.648.598 | 47.646.818.527 |
| Modal disetor |  | 30.000.000.000 | 30.000.000.000 | 30.000.000.000 |
| Saldo laba | lalu + laba bersih − dividen | 11.453.609.355 | 11.691.770.621 | 11.098.150.501 |
| Akumulasi OCI |  | 0 | 0 | -15.000.000 |
| **Ekuitas** |  | 41.453.609.355 | 41.691.770.621 | 41.083.150.501 |
| Selisih | aset − liabilitas − ekuitas | 0 | 0 | 0 |

## 12. Akun TB dan pemeriksaan
Baris `AKUN:` di `kunci.csv` mengikuti bagian O.2 KEBIJAKAN: debit positif, kredit negatif; akun neraca saldo akhir, akun laba rugi kumulatif sejak Januari. Jumlah akun neraca nol setiap bulan; jumlah akun laba rugi tanpa IDLE sama dengan minus laba bersih kumulatif. Akun HPP berisi pemakaian bahan olah saja (kumulatif 434.803.950; 777.521.700; 1.258.803.319). KAPITALISASI_BUNGA dan K17_UTANG_KONTRAKTOR nol.
65 pemeriksaan di `hitung.py` bernilai tepat nol, termasuk neraca, mutasi saldo, pool habis teralokasi, dan kas metode langsung yang dihitung terpisah dari penerimaan dan pembayaran per pos.
