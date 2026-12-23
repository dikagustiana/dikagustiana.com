# KUNCI OPS-78: utilitas gas dan air terpadu, instalasi (E3) dan jaringan ritel (E10) (REKAAN)

Dihitung tangan dari `KEBIJAKAN.md` OPS-78, `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, dan masukan yang sudah ditetapkan di `masukan/` (dibaca apa adanya, tidak diubah). Pola lapis umum dari PRD-01. Tidak ada rumus registry, skrip mesin, berkas `tertutup/`, atau keluaran mesin yang dibaca. Semua angka rekaan.

Rupiah ditampilkan dengan pemisah ribuan titik dan desimal koma; hitungan memakai pecahan penuh (K-01), dan hanya `kunci.csv` yang dibulatkan ke rupiah. Skrip: `/home/claude/skenario_ops78/kunci/hitung.py`, `tulis.py`, `kunci_md.py`. Tafsiran atas kalimat kebijakan yang ambigu ada di `CATATAN-PENYUSUN.md`.

## 1. Cerita bisnis

Satu entitas utilitas rekaan mengelola dua usaha. **Instalasi (E3)** menerima gas dari pemasok (harga USD, refaksi 0,5%) dan air baku (dikenai retribusi pengambilan per m3), mengolahnya lewat empat tahap (penerimaan, pengolahan, transmisi, terminal), lalu menyerahkan seluruh gas dan air olahan ke jaringan ritel sendiri dengan harga sama dengan biaya. Instalasi juga menjual jasa transmisi gas (per volume dan kapasitas dipesan) dan jasa terminal (sewa tangki dan lewat terminal) ke pihak ketiga, kena PPN penuh. Pekerja terminal dibayar per jam; tahap lain bergaji bulanan. Instalasi mengelola pipa intake (aset kelolaan) dan provisi pembongkaran pipa. **Jaringan ritel (E10)** melayani empat golongan pelanggan: rumah tangga gas dan komersial-industri gas (kanal ritel gas), rumah tangga air dan niaga-industri air (kanal ritel air), dengan abonemen bulanan dan tarif blok progresif. Rumah tangga air sebagian prabayar (25%) dan menerima kompensasi tarif dari pemerintah per m3. Setiap sambungan baru memakai satu meter (milik perusahaan) dan satu pipa sambung (40% dibeli pelanggan dalam bundel kontrak). Gas dan air ritel tidak kena PPN; iuran badan pengatur 0,3% atas pendapatan kotor ritel gas.

Horizon Januari sampai Maret 2027, semua BP. Volume transmisi turun tajam di Februari sehingga utilisasi penentu instalasi jatuh di bawah kapasitas normal dan timbul beban kapasitas menganggur E3 di Februari. Kapasitas jaringan diperbesar di Maret sehingga utilisasi jaringan turun dan timbul beban kapasitas menganggur E10 di Maret. Upah naik 4% di Februari. Perluasan jaringan pipa dibangun Januari dan Februari, siap pakai Maret. Tangki terminal disewa mulai Februari. Kendaraan dijual Maret. THR dibayar Maret, bersama PPh 29 dan dividen.

## 2. Angka masukan dalam bahasa biasa

### Kalender dan indeks (K-05, K-07)
| Bulan | Hari kalender | Hari libur | Hari kerja | Inflasi bulan itu | Indeks inflasi | Kenaikan upah | Indeks upah |
|---|---|---|---|---|---|---|---|
| 2027-01 | 31 | 6 | 25 | 0,40% | 1,004000 | 0,00% | 1,0000 |
| 2027-02 | 28 | 5 | 23 | 0,30% | 1,007012 | 4,00% | 1,0400 |
| 2027-03 | 31 | 5 | 26 | 0,50% | 1,012047 | 0,00% | 1,0400 |
Semua input skenario (L1.17) kosong. Kurs Rp 16.200 per USD.

### E3: volume, harga, potongan (K-10..K-14)
| Produk | Kanal | Volume Jan / Feb / Mar (m3) | Harga | Potongan / klaim / retur |
|---|---|---|---|---|
| gas bumi olahan | distribusi ritel sendiri | 3.150.000 / 2.985.000 / 3.220.000 | harga transfer = biaya rata-rata per unit (K-16) | 0,00% / 0,00% / 0,00% |
| air bersih olahan | distribusi ritel sendiri | 3.270.000 / 3.200.000 / 3.420.000 | harga transfer = biaya rata-rata per unit (K-16) | 0,00% / 0,00% / 0,00% |
| jasa transmisi gas per volume | pengguna transmisi pihak ketiga | 8.200.000 / 4.600.000 / 8.600.000 | 430 per m3 | 2,00% / 0,00% / 0,00% |
| jasa transmisi gas kapasitas dipesan | pengguna transmisi pihak ketiga | 10.000.000 / 10.000.000 / 10.000.000 | 110 per m3 | 0,00% / 0,00% / 0,00% |
| jasa sewa tangki | penyewa terminal pihak ketiga | 42.000 / 42.000 / 42.000 | 92.000 per m3 | 0,00% / 0,00% / 0,30% |
| jasa lewat terminal | penyewa terminal pihak ketiga | 155.000 / 120.000 / 170.000 | 14.500 per m3 | 0,00% / 0,40% / 0,00% |

### E3: tahap, rute, rendemen, jam per unit (K-20..K-22)
| Tahap | Lini | Shift | Jam/shift | Henti | Basis upah | Shift cadangan |
|---|---|---|---|---|---|---|
| penerimaan | 2 | 3 | 8 | 3,00% | BULANAN | 0 |
| pengolahan | 2 | 3 | 8 | 4,00% | BULANAN | 0 |
| transmisi | 2 | 3 | 8 | 2,00% | BULANAN | 0 |
| terminal | 1 | 3 | 8 | 5,00% | JAM | 1 |

| Produk | Tahap dilalui (rendemen efektif) | Jam mesin per unit masuk | Jam orang per unit masuk |
|---|---|---|---|
| gas bumi olahan | penerimaan (0,998), pengolahan (0,990), transmisi (0,996) | penerimaan 0,000090, pengolahan 0,000120, transmisi 0,000068 | penerimaan 0,000040, pengolahan 0,000060, transmisi 0,000020 |
| air bersih olahan | penerimaan (0,990), pengolahan (0,960), transmisi (0,985) | penerimaan 0,000080, pengolahan 0,000120, transmisi 0,000060 | penerimaan 0,000040, pengolahan 0,000080, transmisi 0,000030 |
| jasa transmisi gas per volume | transmisi (1,000) | transmisi 0,000068 | transmisi 0,000015 |
| jasa transmisi gas kapasitas dipesan | tidak ada (tanpa arus fisik) | - | - |
| jasa sewa tangki | terminal (1,000) | terminal 0,003000 | terminal 0,004000 |
| jasa lewat terminal | terminal (1,000) | terminal 0,001200 | terminal 0,008000 |
Utilisasi kapasitas normal E3 80,00%; tarif jam harian Rp 28.000 (harga Desember 2026); biaya per shift tambahan terminal Rp 45.000.000.

### E3: bahan, energi, persediaan (K-23..K-28)
- Gas dari pemasok: 1 m3 per m3 input gas; harga USD 0,24 × kurs ÷ (1 − 0,5% refaksi) = Rp 3.907,537688 per m3; tidak disimpan.
- Air baku: 1 m3 per m3 input air × (1 − 3% proses ulang air); Rp 150 per m3; retribusi Rp 110 per m3 dipakai, disetor 30 hari kemudian.
- Bahan kimia olah: 0,032 kg per m3 input air × (1 − 3%) + 0,0004 kg per m3 gas jadi, lalu × (1 + 2% selisih pemakaian); Rp 9.500 per kg; hari stok 20. Stok awal 70.000 kg senilai Rp 665.000.000.
- Material pipa dan meter: tidak dipakai; stok 900 unit senilai Rp 378.000.000 tetap.
- Energi proses per m3 masuk tahap (listrik Rp 1.450/kWh, bahan bakar kompresor Rp 12.500/satuan, × indeks inflasi): gas bumi olahan pengolahan listrik instalasi 0,0120; gas bumi olahan transmisi bahan bakar kompresor 0,0015; air bersih olahan penerimaan listrik instalasi 0,0800; air bersih olahan pengolahan listrik instalasi 0,2200; air bersih olahan transmisi listrik instalasi 0,1800; jasa transmisi gas per volume transmisi bahan bakar kompresor 0,0015; jasa sewa tangki terminal listrik instalasi 0,4000; jasa lewat terminal terminal listrik instalasi 0,6000.
- Hari stok barang jadi 0 semua produk; hari barang dalam proses gas 0,2 dan air 0,5. Saldo WIP awal gas Rp 85.000.000, air Rp 95.000.000.

### E3: pool overhead (K-29..K-32)
| No | Pool | Dasar per bulan (Des 2026) | Tarif per jam mesin | Porsi variabel | Basis |
|---|---|---|---|---|---|
| 1 | upah tidak langsung instalasi | SDM TIDAK_LANGSUNG × 55% | - | 15,00% | jam orang |
| 2 | gaji staf instalasi | SDM STAF_PABRIK × 55% | - | 0,00% | jam orang |
| 3 | penyusutan instalasi dan jaringan | penyusutan PABRIK × 55% | - | 0,00% | jam mesin |
| 4 | listrik instalasi | 420.000.000 | 60.000 | 50,00% | jam mesin |
| 5 | air instalasi | 60.000.000 | 8.000 | 40,00% | jam mesin |
| 6 | pemeliharaan mesin instalasi | 650.000.000 | 45.000 | 35,00% | jam mesin |
| 7 | pemeliharaan bangunan instalasi | 180.000.000 | - | 0,00% | luas |
| 8 | rumah tangga instalasi | 120.000.000 | - | 0,00% | jam orang |
| 9 | mutu dan laboratorium | 210.000.000 | - | 30,00% | volume produksi |
| 10 | asuransi instalasi | 260.000.000 | - | 0,00% | jam mesin |
Luas per produk (m2): gas bumi olahan 3.500, air bersih olahan 9.000, jasa transmisi gas per volume 2.500, jasa transmisi gas kapasitas dipesan 500, jasa sewa tangki 12.000, jasa lewat terminal 3.000.

### E3: aset kelolaan, provisi pembongkaran (K-17a)
Saldo aset kelolaan awal Rp 36.000.000.000; pengeluaran Februari Rp 2.500.000.000; deplesi Rp 150.000.000 per bulan. Provisi awal Rp 6.000.000.000; penambahan Februari Rp 400.000.000; akresi Rp 45.000.000 per bulan; realisasi Maret Rp 300.000.000. Utang retribusi awal Rp 380.000.000.

### E10: pelanggan dan tarif (K-210..K-216)
| Golongan | Kanal | Pelanggan awal | Baru Jan / Feb / Mar | Berhenti / bulan | Abonemen | Pemakaian m3/pel Jan / Feb / Mar | Blok (batas, tarif) | Umur pel (bln) |
|---|---|---|---|---|---|---|---|---|
| rumah tangga gas | ritel gas | 45.000 | 600 / 550 / 700 | 0,30% | 15.000 / 15.000 / 15.000 | 15,0 / 14,0 / 15,0 | blok dasar 0–10 @ 4.500; blok progresif 10–∞ @ 6.000 | 120 |
| komersial dan industri gas | ritel gas | 600 | 5 / 4 / 8 | 0,40% | 250.000 / 250.000 / 250.000 | 4.000,0 / 3.800,0 / 4.100,0 | blok dasar 0–1.000 @ 6.500; blok progresif 1.000–∞ @ 7.200 | 96 |
| rumah tangga air | ritel air | 120.000 | 1.500 / 1.300 / 1.700 | 0,40% | 10.000 / 10.000 / 11.000 | 18,0 / 17,5 / 18,5 | blok dasar 0–10 @ 2.500; blok progresif 10–∞ @ 4.000 | 144 |
| niaga dan industri air | ritel air | 6.000 | 40 / 35 / 45 | 0,30% | 40.000 / 40.000 / 40.000 | 60,0 / 58,0 / 62,0 | blok dasar 0–10 @ 7.000; blok progresif 10–∞ @ 9.500 | 120 |
Pelanggan baru ditagih setengah bulan (porsi 0,5). Diskon 1,5% hanya komersial-industri gas; kredit SLA komersial-industri gas Februari: (300 − 120) menit × Rp 1.500 per pelanggan. Kompensasi rumah tangga air Rp 450 per m3. Prabayar rumah tangga air 25%, hari cakupan 20, kedaluwarsa 0,2% per bulan, saldo awal Rp 380.000.000. Hari belum ditagih 15 untuk semua golongan.

| Golongan | Biaya sambung | Komisi sambungan | Pipa ditagih | Harga berdiri sendiri layanan | Imbalan komitmen | Tiket/pel × biaya | Garansi |
|---|---|---|---|---|---|---|---|
| rumah tangga gas | 500.000 | 50.000 | 800.000 | 180.000 | 180.000 | 0,02 × 30.000 | 1,00% |
| komersial dan industri gas | 5.000.000 | 1.500.000 | 6.000.000 | 3.000.000 | 3.000.000 | 0,05 × 120.000 | 2,00% |
| rumah tangga air | 300.000 | 30.000 | 400.000 | 120.000 | 120.000 | 0,03 × 25.000 | 0,00% |
| niaga dan industri air | 1.000.000 | 150.000 | 1.200.000 | 480.000 | 480.000 | 0,03 × 40.000 | 0,00% |
Harga berdiri sendiri: meter Rp 950.000, pipa sambung Rp 1.700.000. Meter dibeli USD 42 × kurs = Rp 680.400 (hari stok 30), pipa sambung Rp 380.000 / 380.000 / 395.000 (hari stok 45). Biaya pasang meter Rp 950.000 dan pipa Rp 1.650.000; sisa umur 120 dan 240 bulan. Biaya per pemakaian: pemeliharaan jaringan Rp 95 per m3 (m3 per pelanggan = pemakaian golongan), baca meter Rp 4.500 per pelanggan.

### E10: kapasitas dan pool (K-230..K-235)
Kapasitas jaringan gas 3.500.000 / 3.500.000 / 4.400.000 dan air 2.900.000 / 2.900.000 / 3.600.000 satuan beban; beban per pelanggan = muatan golongan (15, 4.000, 18, 60). Utilisasi normal 80,00%.
| No | Pool | Isi | Tarif | Porsi variabel | Basis |
|---|---|---|---|---|---|
| 1 | biaya SDM operasi layanan | SDM LANGSUNG × 45% | - | 0,00% | jam tenaga layanan |
| 2 | upah tidak langsung layanan | SDM TIDAK_LANGSUNG × 45% | - | 10,00% | jam tenaga layanan |
| 3 | gaji staf layanan | SDM STAF_PABRIK × 45% | - | 0,00% | jam tenaga layanan |
| 4 | penyusutan fasilitas layanan | penyusutan PABRIK × 45% | - | 0,00% | jam sistem |
| 5 | pusat data tagihan | 380.000.000 | 25.000 per jam sistem | 30,00% | jam sistem |
| 6 | keamanan jaringan | 120.000.000 | - | 0,00% | jam tenaga layanan |
| 7 | pemeliharaan jaringan distribusi umum | 520.000.000 | 900 per pelanggan ditagih | 40,00% | pelanggan ditagih |
| 8 | asuransi jaringan | 140.000.000 | - | 0,00% | jam sistem |
Jam tenaga layanan per golongan: rumah tangga gas 5.200, komersial dan industri gas 1.800, rumah tangga air 9.000, niaga dan industri air 1.500; jam sistem: rumah tangga gas 2.600, komersial dan industri gas 900, rumah tangga air 5.200, niaga dan industri air 800. Jam operasi layanan 17.500.

### Lapis umum
- SDM: LANGSUNG 240 orang, gaji 6.500.000 + tunjangan 1.200.000, lembur 10,00%, bonus × 1; TIDAK_LANGSUNG 60 orang, gaji 6.000.000 + tunjangan 1.000.000, lembur 5,00%, bonus × 1; STAF_PABRIK 40 orang, gaji 12.000.000 + tunjangan 2.500.000, lembur 0,00%, bonus × 1; JUAL 45 orang, gaji 9.000.000 + tunjangan 2.000.000, lembur 0,00%, bonus × 1; UMUM 70 orang, gaji 13.000.000 + tunjangan 3.000.000, lembur 0,00%, bonus × 2. THR faktor 1 dibayar Maret; bonus Desember. BPJS: kesehatan 4% (batas 12 juta), JHT 3,7%, JKK 0,54%, JKM 0,3%, JP 2% (batas 10 juta). Hari gaji belum dibayar 4, hari BPJS 12. Imbalan kerja Rp 55 juta per bulan, pesangon Februari Rp 80 juta, pengukuran kembali Maret Rp 30 juta (rugi).
- Porsi biaya bersama E3 55%, E10 45%.
- Beban umum dasar per bulan (× indeks inflasi): sewa kantor 60 juta, listrik kantor 25 juta, telepon 30 juta, ATK 10 juta, perjalanan 40 juta, profesional 150 juta, perizinan 75 juta, asuransi 20 juta, TI 90 juta, bank 8 juta. Alokasi biaya bersama entitas 350 juta × 25%. Promosi dasar 300 / 250 / 350 juta.
- Aset register: instalasi (PABRIK, 240 bln, sisa 12 miliar), pipa transmisi (PABRIK, 360 bln, sisa 20 miliar), perluasan jaringan (PABRIK, belanja Jan 6 miliar dan Feb 4 miliar, siap Maret, 360 bln, sisa 1 miliar), kendaraan (JUAL, 96 bln, sisa 300 juta, dijual Maret Rp 1,5 miliar), peralatan kantor (UMUM, 48 bln).
- Sewa tangki terminal (PABRIK): mulai Februari, 60 bulan, Rp 250 juta per bulan di muka, diskonto 12% setahun. Nilai kini = 11.351.147.197,57.
- Biaya dibayar di muka: saldo awal 400 juta ÷ 12; pembayaran Januari 1,8 miliar ÷ 12.
- Kredit investasi 180 miliar, bunga 9,5%, angsuran 2 miliar per bulan. Rekening koran plafon 30 miliar, bunga 11%, kas minimum 10 miliar.
- PPN 11%, porsi masukan dapat dikreditkan 20%; kanal ritel tidak kena PPN, kanal transmisi dan terminal kena penuh. PPh 22%, koreksi fiskal 120 juta per bulan, PPh 25 1,9 miliar per bulan, PPh 29 Maret 3 miliar. Pajak tangguhan saldo 1,30 / 1,34 / 1,38 miliar (awal 1,25 miliar). Dividen Maret 15 miliar.
- Hari piutang ritel gas 25, ritel air 30, jasa pihak ketiga 30; cadangan 1,5% / 3% / 0,5% / 0,5%. Hari utang bahan dan utang lain 30; hari akrual 6.
- Provisi umum: beban Februari 200 juta, pemakaian Maret 60 juta. Lain-lain Maret +30 juta. Pendapatan bunga 40 juta per bulan.

### Saldo pembuka 31 Des 2026
Neraca pembuka dari `saldo_awal.csv` (selaras dengan `tb_awal.csv`, jumlah nol): jumlah aset 840.667.000.000,00 = liabilitas 231.208.158.387,00 + ekuitas 609.458.841.613,00. Aset modal kerja 59.017.000.000,00; liabilitas modal kerja 51.208.158.387,00.

## 3. Hitungan tangan Januari 2027 (2027-01, 31 hari, 25 hari kerja)

### 3.1 E3 volume produksi dan unit masuk (K-23, K-21)
Hari stok barang jadi 0, jadi volume produksi = volume jual.
| Produk | Produksi | Input produksi (tahap pertama) | Unit masuk penerimaan / pengolahan / transmisi / terminal |
|---|---|---|---|
| gas bumi olahan | 3.150.000,00 | 3.200.998,57 | 3.200.998,57 / 3.194.596,57 / 3.162.650,60 / 0,00 |
| air bersih olahan | 3.270.000,00 | 3.493.052,35 | 3.493.052,35 / 3.458.121,83 / 3.319.796,95 / 0,00 |
| jasa transmisi gas per volume | 8.200.000,00 | 8.200.000,00 | 0,00 / 0,00 / 8.200.000,00 / 0,00 |
| jasa transmisi gas kapasitas dipesan | 10.000.000,00 | 10.000.000,00 | 0,00 / 0,00 / 0,00 / 0,00 |
| jasa sewa tangki | 42.000,00 | 42.000,00 | 0,00 / 0,00 / 0,00 / 42.000,00 |
| jasa lewat terminal | 155.000,00 | 155.000,00 | 0,00 / 0,00 / 0,00 / 155.000,00 |
Contoh gas: input = 3.150.000 ÷ (0,998 × 0,990 × 0,996) = 3.200.998,57.

### 3.2 E3 jam, utilisasi, faktor serap (K-20, K-22, K-22a, K-31)
| Tahap | Jam tersedia (shift dasar) | Jam mesin | Jam orang | Utilisasi | Kekurangan | Shift tambahan |
|---|---|---|---|---|---|---|
| penerimaan | 1.164,00 | 567,5341 | 267,7620 | 0,487572 | 0,00 | 0 |
| pengolahan | 1.152,00 | 798,3262 | 468,3255 | 0,692991 | 0,00 | 0 |
| transmisi | 1.176,00 | 971,8481 | 285,8469 | 0,826401 | 0,00 | 0 |
| terminal | 570,00 | 312,0000 | 1.408,0000 | 0,547368 | 0,00 | 0 |
Utilisasi penentu = 0,826401 (transmisi); faktor serap = min(1; 0,826401 ÷ 0,8) = **1,000000**. Jam mesin semua produk 2.649,7083; jam orang semua produk 2.429,9345.

### 3.3 E3 bahan (K-24..K-27) dan retribusi (K-17b)
| Bahan | Stok awal | Pemakaian | Target | Beli (satuan) | Harga | Beli Rp | Rata-rata | Pemakaian Rp | Saldo akhir Rp |
|---|---|---|---|---|---|---|---|---|---|
| gas dari pemasok | 0,00 | 3.200.998,5652 | 0,0000 | 3.200.998,5652 | 3.907,5377 | 12.508.022.534,25 | 3.907,537688 | 12.508.022.534,25 | 0,00 |
| air baku | 0,00 | 3.388.260,7804 | 0,0000 | 3.388.260,7804 | 150,0000 | 508.239.117,06 | 150,000000 | 508.239.117,06 | 0,00 |
| bahan kimia olah | 70.000,00 | 111.878,0319 | 70.608,5685 | 112.486,6004 | 9.500,0000 | 1.068.622.703,81 | 9.500,000000 | 1.062.841.302,78 | 670.781.401,03 |
| material pipa dan meter | 900,00 | 0,0000 | 0,0000 | 0,0000 | 420.000,0000 | 0,00 | 420.000,000000 | 0,00 | 378.000.000,00 |
Retribusi = air baku 3.388.260,7804 × 110 = **372.708.685,84**; utang retribusi = 372.708.685,84 × 30 ÷ 31 = 360.685.825,01.

### 3.4 SDM (K-51..K-58), indeks upah 1,0000
| Kelompok | Dasar upah | Gaji (+lembur) | Upah harian | THR | Bonus | BPJS | Jumlah | Utang gaji | Utang BPJS | THR dibayar |
|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 7.700.000,00 | 2.032.800.000,00 | 39.424.000,00 | 154.000.000,00 | 154.000.000,00 | 194.779.200,00 | 2.575.003.200,00 | 267.383.741,94 | 75.398.400,00 | 0,00 |
| TIDAK_LANGSUNG | 7.000.000,00 | 441.000.000,00 | 0,00 | 35.000.000,00 | 35.000.000,00 | 44.268.000,00 | 555.268.000,00 | 56.903.225,81 | 17.136.000,00 | 0,00 |
| STAF_PABRIK | 14.500.000,00 | 580.000.000,00 | 0,00 | 48.333.333,33 | 48.333.333,33 | 53.532.000,00 | 730.198.666,67 | 74.838.709,68 | 20.722.064,52 | 0,00 |
| JUAL | 11.000.000,00 | 495.000.000,00 | 0,00 | 41.250.000,00 | 41.250.000,00 | 51.273.000,00 | 628.773.000,00 | 63.870.967,74 | 19.847.612,90 | 0,00 |
| UMUM | 16.000.000,00 | 1.120.000.000,00 | 0,00 | 93.333.333,33 | 186.666.666,67 | 98.448.000,00 | 1.498.448.000,00 | 144.516.129,03 | 38.108.903,23 | 0,00 |
Upah harian = jam orang terminal 1.408,0000 × 28.000 × 1,0000 = 39.424.000,00; biaya shift 0 (tidak ada shift dibuka).

### 3.5 Aset tetap, sewa, biaya dibayar di muka (K-60..K-65)
- instalasi pengolahan gas dan air (PABRIK): penyusutan 1.033.333.333,33; harga akhir 260.000.000.000,00; akumulasi 96.033.333.333,33; AdP 0,00.
- pipa transmisi dan jaringan distribusi (PABRIK): penyusutan 1.138.888.888,89; harga akhir 430.000.000.000,00; akumulasi 126.138.888.888,89; AdP 0,00.
- perluasan jaringan pipa (PABRIK): penyusutan 0,00; harga akhir 0,00; akumulasi 0,00; AdP 6.000.000.000,00.
- kendaraan operasional (JUAL): penyusutan 34.375.000,00; harga akhir 3.600.000.000,00; akumulasi 2.234.375.000,00; AdP 0,00.
- peralatan kantor (UMUM): penyusutan 50.000.000,00; harga akhir 2.400.000.000,00; akumulasi 1.250.000.000,00; AdP 0,00.
- Sewa: tambah 0,00, bunga 0,00, bayar 0,00, liabilitas akhir 0,00; aset hak guna akhir 0,00, penyusutan 0,00.
- Dibayar di muka: amortisasi 183.333.333,33 (saldo awal 33.333.333,33 + pembayaran baru); saldo akhir 2.016.666.666,67.
- Penyusutan PABRIK (register + hak guna) = 2.172.222.222,22; bagian E3 55% = 1.194.722.222,22; bagian E10 45% = 977.500.000,00.

### 3.6 E3 pool, alokasi, beban menganggur (K-29..K-32), indeks inflasi 1,004000
| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap |
|---|---|---|---|---|
| upah tidak langsung instalasi | 305.397.400,00 | 45.809.610,00 | 259.587.790,00 | 259.587.790,00 |
| gaji staf instalasi | 401.609.266,67 | 0,00 | 401.609.266,67 | 401.609.266,67 |
| penyusutan instalasi dan jaringan | 1.194.722.222,22 | 0,00 | 1.194.722.222,22 | 1.194.722.222,22 |
| listrik instalasi | 421.680.000,00 | 210.840.000,00 | 210.840.000,00 | 210.840.000,00 |
| air instalasi | 60.240.000,00 | 24.096.000,00 | 36.144.000,00 | 36.144.000,00 |
| pemeliharaan mesin instalasi | 652.600.000,00 | 228.410.000,00 | 424.190.000,00 | 424.190.000,00 |
| pemeliharaan bangunan instalasi | 180.720.000,00 | 0,00 | 180.720.000,00 | 180.720.000,00 |
| rumah tangga instalasi | 120.480.000,00 | 0,00 | 120.480.000,00 | 120.480.000,00 |
| mutu dan laboratorium | 210.840.000,00 | 63.252.000,00 | 147.588.000,00 | 147.588.000,00 |
| asuransi instalasi | 261.040.000,00 | 0,00 | 261.040.000,00 | 261.040.000,00 |
Bagian mengikuti kegiatan: listrik 60.000 × 2.649,7083 × 1,004000 = 159.618.429,48; air 8.000 × … = 21.282.457,26; pemeliharaan mesin 45.000 × … = 119.713.822,11; jumlah **300.614.708,85**. Beban kapasitas menganggur E3 = jumlah (tetap − terserap) = **0,00**.

### 3.7 E3 biaya produksi dan beban pokok (K-28, K-33..K-37)
Upah langsung E3 = SDM LANGSUNG 2.575.003.200,00 × 55% = 1.416.251.760,00, dibagi menurut jam orang.
| Produk | Bahan | Upah langsung | Energi | Overhead | Biaya produksi | WIP akhir | Biaya selesai | Biaya per unit | Beban pokok |
|---|---|---|---|---|---|---|---|---|---|
| gas bumi olahan | 12.520.231.934,25 | 223.207.730,48 | 115.345.221,80 | 1.145.110.916,94 | 14.003.895.803,47 | 90.347.714,86 | 13.998.548.088,61 | 4.443,983520 | 13.998.548.088,61 |
| air bersih olahan | 1.558.871.019,84 | 300.723.085,60 | 2.384.301.148,49 | 1.231.761.533,34 | 5.475.656.787,27 | 88.317.044,96 | 5.482.339.742,32 | 1.676,556496 | 5.482.339.742,32 |
| jasa transmisi gas per volume | 0,00 | 71.688.749,90 | 154.365.000,00 | 734.720.152,47 | 960.773.902,37 | 0,00 | 960.773.902,37 | 117,167549 | 960.773.902,37 |
| jasa transmisi gas kapasitas dipesan | 0,00 | 0,00 | 0,00 | 87.920.514,72 | 87.920.514,72 | 0,00 | 87.920.514,72 | 8,792051 | 87.920.514,72 |
| jasa sewa tangki | 0,00 | 97.916.341,33 | 24.457.440,00 | 266.139.368,83 | 388.513.150,17 | 0,00 | 388.513.150,17 | 9.250,313099 | 388.513.150,17 |
| jasa lewat terminal | 0,00 | 722.715.852,68 | 135.389.400,00 | 644.291.111,43 | 1.502.396.364,11 | 0,00 | 1.502.396.364,11 | 9.692,879768 | 1.502.396.364,11 |
Beban pokok E3 (K-37) = beban pokok produk 22.420.491.762,30 + menganggur 0,00 + deplesi 150.000.000,00 + penambahan provisi 0,00 + retribusi 372.708.685,84 = **22.943.200.448,14**.

### 3.8 E3 pendapatan (K-10..K-16)
| Produk | Kanal | Volume | Harga | Kotor | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|---|---|
| gas bumi olahan | distribusi ritel sendiri | 3.150.000,00 | 4.443,983520 | 13.998.548.088,61 | 0,00 | 0,00 | 0,00 | 13.998.548.088,61 |
| air bersih olahan | distribusi ritel sendiri | 3.270.000,00 | 1.676,556496 | 5.482.339.742,32 | 0,00 | 0,00 | 0,00 | 5.482.339.742,32 |
| jasa transmisi gas per volume | pengguna transmisi pihak ketiga | 8.200.000,00 | 430,000000 | 3.526.000.000,00 | 70.520.000,00 | 0,00 | 0,00 | 3.455.480.000,00 |
| jasa transmisi gas kapasitas dipesan | pengguna transmisi pihak ketiga | 10.000.000,00 | 110,000000 | 1.100.000.000,00 | 0,00 | 0,00 | 0,00 | 1.100.000.000,00 |
| jasa sewa tangki | penyewa terminal pihak ketiga | 42.000,00 | 92.000,000000 | 3.864.000.000,00 | 0,00 | 0,00 | 11.592.000,00 | 3.852.408.000,00 |
| jasa lewat terminal | penyewa terminal pihak ketiga | 155.000,00 | 14.500,000000 | 2.247.500.000,00 | 0,00 | 8.990.000,00 | 0,00 | 2.238.510.000,00 |
Penjualan internal (kanal distribusi ritel sendiri, porsi 1) = **19.480.887.830,93** = beban pokok gas + air.

### 3.9 E10 pelanggan dan pendapatan (K-211..K-216, K-220..K-224)
| Golongan | Awal | Baru | Berhenti | Akhir | Ditagih | Abonemen | Tagihan pakai/pel | Pemakaian | Diskon | SLA | Kompensasi |
|---|---|---|---|---|---|---|---|---|---|---|---|
| rumah tangga gas | 45.000,00 | 600,00 | 135,00 | 45.465,00 | 45.165,00 | 677.475.000,00 | 75.000,00 | 3.387.375.000,00 | 0,00 | 0,00 | 0,00 |
| komersial dan industri gas | 600,00 | 5,00 | 2,40 | 602,60 | 600,10 | 150.025.000,00 | 28.100.000,00 | 16.862.810.000,00 | 255.192.525,00 | 0,00 | 0,00 |
| rumah tangga air | 120.000,00 | 1.500,00 | 480,00 | 121.020,00 | 120.270,00 | 1.202.700.000,00 | 57.000,00 | 6.855.390.000,00 | 0,00 | 0,00 | 974.187.000,00 |
| niaga dan industri air | 6.000,00 | 40,00 | 18,00 | 6.022,00 | 6.002,00 | 240.080.000,00 | 545.000,00 | 3.271.090.000,00 | 0,00 | 0,00 | 0,00 |

| Golongan | Pipa bundel (unit) | Harga alokasi | Pdpt perangkat | Ditagih | Realisasi bundel | Aset bundel akhir | Biaya sambung ditagih | Pdpt biaya sambung | Saldo tangguhan akhir |
|---|---|---|---|---|---|---|---|---|---|
| rumah tangga gas | 240,00 | 886.170,21 | 212.680.851,06 | 192.000.000,00 | 750.000,00 | 109.930.851,06 | 300.000.000,00 | 22.500.000,00 | 2.977.500.000,00 |
| komersial dan industri gas | 2,00 | 3.255.319,15 | 6.510.638,30 | 12.000.000,00 | 1.562.500,00 | 142.948.138,30 | 25.000.000,00 | 3.125.000,00 | 321.875.000,00 |
| rumah tangga air | 600,00 | 485.714,29 | 291.428.571,43 | 240.000.000,00 | 0,00 | 51.428.571,43 | 450.000.000,00 | 29.861.111,11 | 4.720.138.888,89 |
| niaga dan industri air | 16,00 | 1.310.091,74 | 20.961.467,89 | 19.200.000,00 | 0,00 | 1.761.467,89 | 40.000.000,00 | 4.000.000,00 | 516.000.000,00 |

| Golongan | Berulang | Diakui dari prabayar | Kedaluwarsa | Kas prabayar | Saldo prabayar akhir | Kotor | Neto | Pascabayar | Belum ditagih akhir | Tagihan terbit | Iuran |
|---|---|---|---|---|---|---|---|---|---|---|---|
| rumah tangga gas | 4.064.100.000,00 | 0,00 | 0,00 | 0,00 | 0,00 | 4.300.030.851,06 | 4.299.280.851,06 | 4.064.100.000,00 | 1.966.500.000,00 | 4.490.350.000,00 | 12.900.092,55 |
| komersial dan industri gas | 16.756.079.975,00 | 0,00 | 0,00 | 0,00 | 0,00 | 17.022.470.638,30 | 16.765.715.613,30 | 16.756.079.975,00 | 8.107.780.633,06 | 16.186.861.841,94 | 51.067.411,91 |
| rumah tangga air | 8.058.090.000,00 | 2.014.522.500,00 | 760.000,00 | 2.934.974.435,48 | 1.299.691.935,48 | 9.354.326.682,54 | 9.354.326.682,54 | 7.017.754.500,00 | 3.395.687.661,29 | 7.612.066.838,71 | 0,00 |
| niaga dan industri air | 3.511.170.000,00 | 0,00 | 0,00 | 0,00 | 0,00 | 3.536.131.467,89 | 3.536.131.467,89 | 3.511.170.000,00 | 1.698.953.225,81 | 3.371.416.774,19 | 0,00 |
Tagihan terbit = neto − diakui prabayar − kedaluwarsa − kenaikan belum ditagih + kenaikan biaya sambung ditangguhkan − kenaikan aset bundel.

| Golongan | Komisi dikapitalisasi | Amortisasi komisi | Aset komisi akhir |
|---|---|---|---|
| rumah tangga gas | 30.000.000,00 | 2.166.666,67 | 287.833.333,33 |
| komersial dan industri gas | 7.500.000,00 | 7.291.666,67 | 700.208.333,33 |
| rumah tangga air | 45.000.000,00 | 2.847.222,22 | 452.152.777,78 |
| niaga dan industri air | 6.000.000,00 | 500.000,00 | 65.500.000,00 |
Utang iuran = 63.967.504,47 × 30 ÷ 31 = 61.904.036,58.

### 3.10 E10 perangkat, biaya langsung, pool, beban pokok (K-228..K-237)
- meter pelanggan: kebutuhan 2.145,00, dijual 0,00, dipasang 2.145,00. Persediaan: stok awal 2.200,00, target 0,0000, beli 0,0000 × 680.400,00 = 0,00, rata-rata 680.000,000000, beban pokok 0,00, saldo akhir 1.496.000.000,00. Pengadaan dipasang 2.037.750.000,00; penyusutan 95.000.000.000,00 ÷ umur = 791.666.666,67; nilai buku akhir 96.246.083.333,33.
- pipa sambung pelanggan: kebutuhan 2.145,00, dijual 858,00, dipasang 1.287,00. Persediaan: stok awal 1.300,00, target 1.096,8387, beli 654,8387 × 380.000,00 = 248.838.709,68, rata-rata 380.000,000000, beban pokok 326.040.000,00, saldo akhir 416.798.709,68. Pengadaan dipasang 2.123.550.000,00; penyusutan 140.000.000.000,00 ÷ umur = 583.333.333,33; nilai buku akhir 141.540.216.666,67.
- Perangkat lunak: amortisasi 4.800.000.000,00 ÷ 60 = 80.000.000,00; saldo akhir 4.720.000.000,00.
- Garansi: beban rumah tangga gas 2.126.808,51, komersial dan industri gas 130.212,77; klaim 45.000.000,00 × 20% = 9.000.000,00; saldo akhir 38.257.021,28.
- Biaya pasokan = volume masuk jaringan 6.420.000 × (19.480.887.830,93 ÷ 6.420.000) = **19.480.887.830,93** (= penjualan internal). Susut jaringan (memo) 817.145,00.
- Utilisasi segmen: jaringan gas 3.077.875,00 ÷ 3.500.000 = 0,879393; jaringan air 2.524.980,00 ÷ 2.900.000 = 0,870683. Faktor serap E10 = min(1; 0,879393 ÷ 0,8) = **1,000000**.
| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Mengikuti kegiatan |
|---|---|---|---|---|---|
| biaya SDM operasi layanan | 1.158.751.440,00 | 0,00 | 1.158.751.440,00 | 1.158.751.440,00 | 0,00 |
| upah tidak langsung layanan | 249.870.600,00 | 24.987.060,00 | 224.883.540,00 | 224.883.540,00 | 0,00 |
| gaji staf layanan | 328.589.400,00 | 0,00 | 328.589.400,00 | 328.589.400,00 | 0,00 |
| penyusutan fasilitas layanan | 977.500.000,00 | 0,00 | 977.500.000,00 | 977.500.000,00 | 0,00 |
| pusat data tagihan | 381.520.000,00 | 114.456.000,00 | 267.064.000,00 | 267.064.000,00 | 238.450.000,00 |
| keamanan jaringan | 120.480.000,00 | 0,00 | 120.480.000,00 | 120.480.000,00 | 0,00 |
| pemeliharaan jaringan distribusi umum | 522.080.000,00 | 208.832.000,00 | 313.248.000,00 | 313.248.000,00 | 155.452.723,56 |
| asuransi jaringan | 140.560.000,00 | 0,00 | 140.560.000,00 | 140.560.000,00 | 0,00 |
Beban kapasitas menganggur E10 = **0,00**.
| Golongan | Ditagih | Biaya per pemakaian | Dukungan | Overhead | Iuran | Garansi | Beban pokok langsung |
|---|---|---|---|---|---|---|---|
| rumah tangga gas | 45.165,00 | 267.602.625,00 | 27.207.396,00 | 1.205.544.170,88 | 12.900.092,55 | 2.126.808,51 | 1.515.381.092,94 |
| komersial dan industri gas | 600,10 | 230.738.450,00 | 3.615.002,40 | 358.095.677,90 | 51.067.411,91 | 130.212,77 | 643.646.754,98 |
| rumah tangga air | 120.270,00 | 746.876.700,00 | 90.563.310,00 | 2.380.385.556,72 | 0,00 | 0,00 | 3.217.825.566,72 |
| niaga dan industri air | 6.002,00 | 61.220.400,00 | 7.231.209,60 | 329.228.758,06 | 0,00 | 0,00 | 397.680.367,66 |
Beban pokok E10 = langsung 5.774.533.782,30 + perangkat bundel 326.040.000,00 + pasokan 19.480.887.830,93 + amortisasi PL 80.000.000,00 + penyusutan perangkat 1.375.000.000,00 + menganggur 0,00 = **27.036.461.613,23**.

### 3.11 Laba rugi (K-100, K-242)
- Pendapatan bersih = neto per kanal (ritel gas 21.064.996.464,36, ritel air 12.890.458.150,43, distribusi ritel sendiri 19.480.887.830,93, pengguna transmisi pihak ketiga 4.555.480.000,00, penyewa terminal pihak ketiga 6.090.918.000,00) − penjualan internal 19.480.887.830,93 = **44.601.852.614,79**.
- Beban pokok = E3 22.943.200.448,14 + E10 27.036.461.613,23 − internal 19.480.887.830,93 = **30.498.774.230,44**; laba kotor 14.103.078.384,35.
- Beban penjualan = promosi 301.200.000,00 + SDM JUAL 628.773.000,00 + penyusutan JUAL 34.375.000,00 + kerugian piutang -39.815.646,47 (cadangan akhir 626.184.353,53 − awal 666.000.000,00) + amortisasi komisi 12.805.555,56 = **937.337.909,08**.
- Beban umum = pos tunai 510.032.000,00 + SDM UMUM 1.498.448.000,00 + penyusutan UMUM 50.000.000,00 + imbalan kerja 55.000.000,00 + amortisasi dibayar di muka 183.333.333,33 + alokasi entitas 87.500.000,00 = **2.384.313.333,33**.
- Lain-lain = laba pelepasan 0,00 + input lain-lain 0,00 − beban provisi 0,00 = **0,00**; laba usaha **10.781.427.141,93**.
- Penyusutan total = register 2.256.597.222,22 + hak guna 0,00 + deplesi 150.000.000,00 + amortisasi PL 80.000.000,00 + perangkat dipasang 1.375.000.000,00 = **3.861.597.222,22**; EBITDA **14.643.024.364,15**.
- Keuangan = bunga kredit 180.000.000.000,00 × 9,5% ÷ 12 = 1.425.000.000,00 + bunga rekening koran 0,00 + bunga sewa 0,00 + akresi 45.000.000,00 − pendapatan bunga 40.000.000,00 = **1.430.000.000,00**; laba sebelum pajak **9.351.427.141,93**.
- PPh: PKP kumulatif 9.471.427.141,93 × 22% = 2.083.713.971,22; beban bulan ini **2.083.713.971,22**. Pajak tangguhan = 1.250.000.000,00 − 1.300.000.000,00 = **-50.000.000,00**.
- Laba bersih **7.317.713.170,71**; OCI 0,00; laba komprehensif 7.317.713.170,71.

### 3.12 PPN dan PPh (K-80..K-84)
- PPN keluaran = (dasar transmisi 4.555.480.000,00 + terminal 6.090.918.000,00) × 11% = **1.171.103.780,00** (ritel porsi kena PPN 0, internal berdasar 0).
- Dasar non-bahan = pos umum tunai 510.032.000,00 + overhead tunai E3 5.022.072.919,13 + overhead tunai E10 2.993.597.816,56 + promosi 301.200.000,00 = **8.826.902.735,69**.
- PPN masukan = (pembelian bersih 14.333.723.064,80 + non-bahan 8.826.902.735,69 + belanja modal 6.000.000.000,00 + aset kelolaan dan perangkat dipasang 4.161.300.000,00) × 11% × 20% = **733.082.367,61**.
- Saldo PPN = 900.000.000,00 + 1.171.103.780,00 − 733.082.367,61 − setoran 900.000.000,00 = **438.021.412,39**.
- Utang PPh = 3.000.000.000,00 + 2.083.713.971,22 − PPh 25 1.900.000.000,00 − PPh 29 0,00 = **3.183.713.971,22** (bertanda).

### 3.13 Modal kerja (K-90..K-96)
- Piutang: ritel gas 20.677.211.841,94 × 1,00 × 25 ÷ 31 = 16.675.170.840,27; ritel air 10.983.483.612,90 × 1,00 × 30 ÷ 31 = 10.629.177.689,91; pengguna transmisi pihak ketiga 4.555.480.000,00 × 1,11 × 30 ÷ 31 = 4.893.467.225,81; penyewa terminal pihak ketiga 6.090.918.000,00 × 1,11 × 30 ÷ 31 = 6.542.824.819,35.
- Utang usaha = 14.333.723.064,80 × 1,022 × 30 ÷ 31 = 14.176.514.489,25; utang lain = 8.826.902.735,69 × 1,022 × 30 ÷ 31 = 8.730.091.544,40; akrual = (510.032.000,00 + 8.015.670.735,69) × 6 ÷ 31 = 1.650.136.013,36.
- Persediaan = bahan 1.048.781.401,03 + WIP 178.664.759,82 + barang jadi 0,00 + perangkat 1.912.798.709,68 = 3.140.244.870,52.
- Aset operasi lain E10 = belum ditagih 15.168.921.520,16 + bundel 306.069.028,68 + komisi 1.505.694.444,44 = 16.980.684.993,29.
- Liabilitas operasi lain = provisi pembongkaran 6.045.000.000,00 + utang retribusi 360.685.825,01 + prabayar 1.299.691.935,48 + biaya sambung 8.535.513.888,89 + utang iuran 61.904.036,58 + garansi 38.257.021,28 = 16.341.052.707,24.
- Aset modal kerja **60.252.052.752,29** (awal 59.017.000.000,00); liabilitas modal kerja **58.887.672.559,37** (awal 51.208.158.387,00): utang usaha 14.176.514.489,25, utang lain 8.730.091.544,40, akrual 1.650.136.013,36, THR 3.719.166.666,67, gaji 607.512.774,19, BPJS 171.212.980,65, bonus 465.250.000,00, imbalan 9.055.000.000,00, PPh 3.183.713.971,22, PPN 438.021.412,39, provisi 350.000.000,00, operasi lain 16.341.052.707,24.

### 3.14 Arus kas dan rekening koran (K-103, K-71)
- Operasi = laba bersih 7.317.713.170,71 + penyusutan 3.861.597.222,22 + pajak tangguhan -50.000.000,00 − laba pelepasan 0,00 − kenaikan aset MK 1.235.052.752,29 + kenaikan liabilitas MK 7.679.514.172,37 − pengukuran kembali 0,00 = **17.573.771.813,01**.
- Investasi = hasil pelepasan 0,00 − belanja modal 6.000.000.000,00 − aset kelolaan 0,00 − perangkat dipasang 4.161.300.000,00 = **-10.161.300.000,00**.
- Pendanaan sebelum rekening koran = − angsuran 2.000.000.000,00 − pokok sewa 0,00 − dividen 0,00 = **-2.000.000.000,00**.
- Kas sebelum rekening koran 37.412.471.813,01 vs kas minimum 10.000.000.000: penarikan (pelunasan) 0,00; pendanaan **-2.000.000.000,00**.
- Arus kas bersih 5.412.471.813,01; kas akhir = 32.000.000.000,00 + arus = **37.412.471.813,01** (kas metode langsung 37.412.471.813,01).

### 3.15 Neraca (K-102)
Aset = kas 37.412.471.813,01 + aset MK 60.252.052.752,29 + aset tetap neto 470.343.402.777,78 + AdP 6.000.000.000,00 + hak guna 0,00 + aset engine 278.356.300.000,00 + pajak tangguhan 1.300.000.000,00 = **853.664.227.343,07**.
Liabilitas = MK 58.887.672.559,37 + kredit investasi 178.000.000.000,00 + rekening koran 0,00 + sewa 0,00 = **236.887.672.559,37**.
Ekuitas = modal 300.000.000.000,00 + saldo laba (309.458.841.613,00 + 7.317.713.170,71 − 0,00 = 316.776.554.783,71) + OCI 0,00 = **616.776.554.783,71**. Selisih aset − (liabilitas + ekuitas) = 0,00.

## 4. Hitungan tangan Februari 2027 (2027-02, 28 hari, 23 hari kerja)

### 4.1 E3 volume produksi dan unit masuk (K-23, K-21)
Hari stok barang jadi 0, jadi volume produksi = volume jual.
| Produk | Produksi | Input produksi (tahap pertama) | Unit masuk penerimaan / pengolahan / transmisi / terminal |
|---|---|---|---|
| gas bumi olahan | 2.985.000,00 | 3.033.327,21 | 3.033.327,21 / 3.027.260,56 / 2.996.987,95 / 0,00 |
| air bersih olahan | 3.200.000,00 | 3.418.277,53 | 3.418.277,53 / 3.384.094,75 / 3.248.730,96 / 0,00 |
| jasa transmisi gas per volume | 4.600.000,00 | 4.600.000,00 | 0,00 / 0,00 / 4.600.000,00 / 0,00 |
| jasa transmisi gas kapasitas dipesan | 10.000.000,00 | 10.000.000,00 | 0,00 / 0,00 / 0,00 / 0,00 |
| jasa sewa tangki | 42.000,00 | 42.000,00 | 0,00 / 0,00 / 0,00 / 42.000,00 |
| jasa lewat terminal | 120.000,00 | 120.000,00 | 0,00 / 0,00 / 0,00 / 120.000,00 |
Contoh gas: input = 2.985.000 ÷ (0,998 × 0,990 × 0,996) = 3.033.327,21.

### 4.2 E3 jam, utilisasi, faktor serap (K-20, K-22, K-22a, K-31)
| Tahap | Jam tersedia (shift dasar) | Jam mesin | Jam orang | Utilisasi | Kekurangan | Shift tambahan |
|---|---|---|---|---|---|---|
| penerimaan | 1.070,88 | 546,4617 | 258,0642 | 0,510292 | 0,00 | 0 |
| pengolahan | 1.059,84 | 769,3626 | 452,3632 | 0,725923 | 0,00 | 0 |
| transmisi | 1.081,92 | 711,5190 | 226,4017 | 0,657645 | 0,00 | 0 |
| terminal | 524,40 | 270,0000 | 1.128,0000 | 0,514874 | 0,00 | 0 |
Utilisasi penentu = 0,725923 (pengolahan); faktor serap = min(1; 0,725923 ÷ 0,8) = **0,907404**. Jam mesin semua produk 2.297,3433; jam orang semua produk 2.064,8291.

### 4.3 E3 bahan (K-24..K-27) dan retribusi (K-17b)
| Bahan | Stok awal | Pemakaian | Target | Beli (satuan) | Harga | Beli Rp | Rata-rata | Pemakaian Rp | Saldo akhir Rp |
|---|---|---|---|---|---|---|---|---|---|
| gas dari pemasok | 0,00 | 3.033.327,2118 | 0,0000 | 3.033.327,2118 | 3.907,5377 | 11.852.840.401,50 | 3.907,537688 | 11.852.840.401,50 | 0,00 |
| air baku | 0,00 | 3.315.729,2041 | 0,0000 | 3.315.729,2041 | 150,0000 | 497.359.380,61 | 150,000000 | 497.359.380,61 | 0,00 |
| bahan kimia olah | 70.608,57 | 109.443,2812 | 83.556,8983 | 122.391,6109 | 9.500,0000 | 1.162.720.303,97 | 9.500,000000 | 1.039.711.171,59 | 793.790.533,40 |
| material pipa dan meter | 900,00 | 0,0000 | 0,0000 | 0,0000 | 420.000,0000 | 0,00 | 420.000,000000 | 0,00 | 378.000.000,00 |
Retribusi = air baku 3.315.729,2041 × 110 = **364.730.212,45**; utang retribusi = 364.730.212,45 × 30 ÷ 28 = 390.782.370,48.

### 4.4 SDM (K-51..K-58), indeks upah 1,0400
| Kelompok | Dasar upah | Gaji (+lembur) | Upah harian | THR | Bonus | BPJS | Jumlah | Utang gaji | Utang BPJS | THR dibayar |
|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 8.008.000,00 | 2.114.112.000,00 | 32.847.360,00 | 160.160.000,00 | 160.160.000,00 | 202.570.368,00 | 2.669.849.728,00 | 306.708.480,00 | 86.815.872,00 | 0,00 |
| TIDAK_LANGSUNG | 7.280.000,00 | 458.640.000,00 | 0,00 | 36.400.000,00 | 36.400.000,00 | 46.038.720,00 | 577.478.720,00 | 65.520.000,00 | 19.730.880,00 | 0,00 |
| STAF_PABRIK | 15.080.000,00 | 603.200.000,00 | 0,00 | 50.266.666,67 | 50.266.666,67 | 54.585.280,00 | 758.318.613,33 | 86.171.428,57 | 23.393.691,43 | 0,00 |
| JUAL | 11.440.000,00 | 514.800.000,00 | 0,00 | 42.900.000,00 | 42.900.000,00 | 52.963.920,00 | 653.563.920,00 | 73.542.857,14 | 22.698.822,86 | 0,00 |
| UMUM | 16.640.000,00 | 1.164.800.000,00 | 0,00 | 97.066.666,67 | 194.133.333,33 | 100.481.920,00 | 1.556.481.920,00 | 166.400.000,00 | 43.063.680,00 | 0,00 |
Upah harian = jam orang terminal 1.128,0000 × 28.000 × 1,0400 = 32.847.360,00; biaya shift 0 (tidak ada shift dibuka).

### 4.5 Aset tetap, sewa, biaya dibayar di muka (K-60..K-65)
- instalasi pengolahan gas dan air (PABRIK): penyusutan 1.033.333.333,33; harga akhir 260.000.000.000,00; akumulasi 97.066.666.666,67; AdP 0,00.
- pipa transmisi dan jaringan distribusi (PABRIK): penyusutan 1.138.888.888,89; harga akhir 430.000.000.000,00; akumulasi 127.277.777.777,78; AdP 0,00.
- perluasan jaringan pipa (PABRIK): penyusutan 0,00; harga akhir 0,00; akumulasi 0,00; AdP 10.000.000.000,00.
- kendaraan operasional (JUAL): penyusutan 34.375.000,00; harga akhir 3.600.000.000,00; akumulasi 2.268.750.000,00; AdP 0,00.
- peralatan kantor (UMUM): penyusutan 50.000.000,00; harga akhir 2.400.000.000,00; akumulasi 1.300.000.000,00; AdP 0,00.
- Sewa: tambah 11.351.147.197,57, bunga 0,00, bayar 250.000.000,00, liabilitas akhir 11.101.147.197,57; aset hak guna akhir 11.161.961.410,95, penyusutan 189.185.786,63.
- Dibayar di muka: amortisasi 183.333.333,33 (saldo awal 33.333.333,33 + pembayaran baru); saldo akhir 1.833.333.333,33.
- Penyusutan PABRIK (register + hak guna) = 2.361.408.008,85; bagian E3 55% = 1.298.774.404,87; bagian E10 45% = 1.062.633.603,98.

### 4.6 E3 pool, alokasi, beban menganggur (K-29..K-32), indeks inflasi 1,007012
| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap |
|---|---|---|---|---|
| upah tidak langsung instalasi | 317.613.296,00 | 47.641.994,40 | 269.971.301,60 | 244.973.100,46 |
| gaji staf instalasi | 417.075.237,33 | 0,00 | 417.075.237,33 | 378.455.833,67 |
| penyusutan instalasi dan jaringan | 1.298.774.404,87 | 0,00 | 1.298.774.404,87 | 1.178.513.385,95 |
| listrik instalasi | 422.945.040,00 | 211.472.520,00 | 211.472.520,00 | 191.891.058,71 |
| air instalasi | 60.420.720,00 | 24.168.288,00 | 36.252.432,00 | 32.895.610,07 |
| pemeliharaan mesin instalasi | 654.557.800,00 | 229.095.230,00 | 425.462.570,00 | 386.066.534,79 |
| pemeliharaan bangunan instalasi | 181.262.160,00 | 0,00 | 181.262.160,00 | 164.478.050,33 |
| rumah tangga instalasi | 120.841.440,00 | 0,00 | 120.841.440,00 | 109.652.033,55 |
| mutu dan laboratorium | 211.472.520,00 | 63.441.756,00 | 148.030.764,00 | 134.323.741,10 |
| asuransi instalasi | 261.823.120,00 | 0,00 | 261.823.120,00 | 237.579.406,03 |
Bagian mengikuti kegiatan: listrik 60.000 × 2.297,3433 × 1,007012 = 138.807.137,93; air 8.000 × … = 18.507.618,39; pemeliharaan mesin 45.000 × … = 104.105.353,45; jumlah **261.420.109,78**. Beban kapasitas menganggur E3 = jumlah (tetap − terserap) = **312.137.195,14**.

### 4.7 E3 biaya produksi dan beban pokok (K-28, K-33..K-37)
Upah langsung E3 = SDM LANGSUNG 2.669.849.728,00 × 55% = 1.468.417.350,40, dibagi menurut jam orang.
| Produk | Bahan | Upah langsung | Energi | Overhead | Biaya produksi | WIP akhir | Biaya selesai | Biaya per unit | Beban pokok |
|---|---|---|---|---|---|---|---|---|---|
| gas bumi olahan | 11.864.410.261,50 | 258.084.851,79 | 109.631.239,21 | 1.190.996.755,01 | 13.423.123.107,52 | 95.879.450,77 | 13.417.591.371,61 | 4.495,005485 | 13.417.591.371,61 |
| air bersih olahan | 1.525.500.692,20 | 359.077.750,36 | 2.340.260.845,93 | 1.317.620.416,44 | 5.542.459.704,93 | 98.972.494,73 | 5.531.804.255,16 | 1.728,688830 | 5.531.804.255,16 |
| jasa transmisi gas per volume | 0,00 | 49.069.822,58 | 86.854.785,00 | 457.855.624,22 | 593.780.231,80 | 0,00 | 593.780.231,80 | 129,082659 | 593.780.231,80 |
| jasa transmisi gas kapasitas dipesan | 0,00 | 0,00 | 0,00 | 97.108.686,44 | 97.108.686,44 | 0,00 | 97.108.686,44 | 9,710869 | 97.108.686,44 |
| jasa sewa tangki | 0,00 | 119.474.350,63 | 24.530.812,32 | 279.627.438,75 | 423.632.601,70 | 0,00 | 423.632.601,70 | 10.086,490517 | 423.632.601,70 |
| jasa lewat terminal | 0,00 | 682.710.575,04 | 105.132.052,80 | 552.859.731,97 | 1.340.702.359,81 | 0,00 | 1.340.702.359,81 | 11.172,519665 | 1.340.702.359,81 |
Beban pokok E3 (K-37) = beban pokok produk 21.404.619.506,53 + menganggur 312.137.195,14 + deplesi 150.000.000,00 + penambahan provisi 400.000.000,00 + retribusi 364.730.212,45 = **22.631.486.914,11**.

### 4.8 E3 pendapatan (K-10..K-16)
| Produk | Kanal | Volume | Harga | Kotor | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|---|---|
| gas bumi olahan | distribusi ritel sendiri | 2.985.000,00 | 4.495,005485 | 13.417.591.371,61 | 0,00 | 0,00 | 0,00 | 13.417.591.371,61 |
| air bersih olahan | distribusi ritel sendiri | 3.200.000,00 | 1.728,688830 | 5.531.804.255,16 | 0,00 | 0,00 | 0,00 | 5.531.804.255,16 |
| jasa transmisi gas per volume | pengguna transmisi pihak ketiga | 4.600.000,00 | 430,000000 | 1.978.000.000,00 | 39.560.000,00 | 0,00 | 0,00 | 1.938.440.000,00 |
| jasa transmisi gas kapasitas dipesan | pengguna transmisi pihak ketiga | 10.000.000,00 | 110,000000 | 1.100.000.000,00 | 0,00 | 0,00 | 0,00 | 1.100.000.000,00 |
| jasa sewa tangki | penyewa terminal pihak ketiga | 42.000,00 | 92.000,000000 | 3.864.000.000,00 | 0,00 | 0,00 | 11.592.000,00 | 3.852.408.000,00 |
| jasa lewat terminal | penyewa terminal pihak ketiga | 120.000,00 | 14.500,000000 | 1.740.000.000,00 | 0,00 | 6.960.000,00 | 0,00 | 1.733.040.000,00 |
Penjualan internal (kanal distribusi ritel sendiri, porsi 1) = **18.949.395.626,77** = beban pokok gas + air.

### 4.9 E10 pelanggan dan pendapatan (K-211..K-216, K-220..K-224)
| Golongan | Awal | Baru | Berhenti | Akhir | Ditagih | Abonemen | Tagihan pakai/pel | Pemakaian | Diskon | SLA | Kompensasi |
|---|---|---|---|---|---|---|---|---|---|---|---|
| rumah tangga gas | 45.465,00 | 550,00 | 136,40 | 45.878,61 | 45.603,61 | 684.054.075,00 | 69.000,00 | 3.146.648.745,00 | 0,00 | 0,00 | 0,00 |
| komersial dan industri gas | 602,60 | 4,00 | 2,41 | 604,19 | 602,19 | 150.547.400,00 | 26.660.000,00 | 16.054.374.736,00 | 243.073.832,04 | 162.591.192,00 | 0,00 |
| rumah tangga air | 121.020,00 | 1.300,00 | 484,08 | 121.835,92 | 121.185,92 | 1.211.859.200,00 | 55.000,00 | 6.665.225.600,00 | 0,00 | 0,00 | 954.339.120,00 |
| niaga dan industri air | 6.022,00 | 35,00 | 18,07 | 6.038,93 | 6.021,43 | 240.857.360,00 | 526.000,00 | 3.167.274.284,00 | 0,00 | 0,00 | 0,00 |

| Golongan | Pipa bundel (unit) | Harga alokasi | Pdpt perangkat | Ditagih | Realisasi bundel | Aset bundel akhir | Biaya sambung ditagih | Pdpt biaya sambung | Saldo tangguhan akhir |
|---|---|---|---|---|---|---|---|---|---|
| rumah tangga gas | 220,00 | 886.170,21 | 194.957.446,81 | 176.000.000,00 | 916.090,43 | 127.972.207,45 | 275.000.000,00 | 24.812.500,00 | 3.227.687.500,00 |
| komersial dan industri gas | 1,60 | 3.255.319,15 | 5.208.510,64 | 9.600.000,00 | 1.489.043,11 | 137.067.605,83 | 20.000.000,00 | 3.352.864,58 | 338.522.135,42 |
| rumah tangga air | 520,00 | 485.714,29 | 252.571.428,57 | 208.000.000,00 | 357.142,86 | 95.642.857,14 | 390.000.000,00 | 32.778.742,28 | 5.077.360.146,60 |
| niaga dan industri air | 14,00 | 1.310.091,74 | 18.341.284,40 | 16.800.000,00 | 14.678,90 | 3.288.073,39 | 35.000.000,00 | 4.300.000,00 | 546.700.000,00 |

| Golongan | Berulang | Diakui dari prabayar | Kedaluwarsa | Kas prabayar | Saldo prabayar akhir | Kotor | Neto | Pascabayar | Belum ditagih akhir | Tagihan terbit | Iuran |
|---|---|---|---|---|---|---|---|---|---|---|---|
| rumah tangga gas | 3.829.786.729,57 | 0,00 | 0,00 | 0,00 | 0,00 | 4.050.472.766,81 | 4.049.556.676,38 | 3.829.786.729,57 | 2.051.671.462,27 | 4.196.531.357,73 | 12.151.418,30 |
| komersial dan industri gas | 15.797.768.068,85 | 0,00 | 0,00 | 0,00 | 0,00 | 16.213.483.511,22 | 15.806.329.444,07 | 15.797.768.068,85 | 8.463.090.036,89 | 15.473.547.708,14 | 48.640.450,53 |
| rumah tangga air | 7.876.727.657,14 | 1.969.181.914,29 | 2.599.383,87 | 2.078.647.872,88 | 1.406.558.510,20 | 9.119.373.474,73 | 9.119.016.331,87 | 6.861.884.862,86 | 3.676.009.747,96 | 7.179.919.919,05 | 0,00 |
| niaga dan industri air | 3.408.116.965,10 | 0,00 | 0,00 | 0,00 | 0,00 | 3.430.772.928,40 | 3.430.758.249,50 | 3.408.116.965,10 | 1.825.776.945,59 | 3.333.107.924,22 | 0,00 |
Tagihan terbit = neto − diakui prabayar − kedaluwarsa − kenaikan belum ditagih + kenaikan biaya sambung ditangguhkan − kenaikan aset bundel.

| Golongan | Komisi dikapitalisasi | Amortisasi komisi | Aset komisi akhir |
|---|---|---|---|
| rumah tangga gas | 27.500.000,00 | 2.398.611,11 | 312.934.722,22 |
| komersial dan industri gas | 6.000.000,00 | 7.293.836,81 | 698.914.496,53 |
| rumah tangga air | 39.000.000,00 | 3.139.949,85 | 488.012.827,93 |
| niaga dan industri air | 5.250.000,00 | 545.833,33 | 70.204.166,67 |
Utang iuran = 60.791.868,83 × 30 ÷ 28 = 65.134.145,18.

### 4.10 E10 perangkat, biaya langsung, pool, beban pokok (K-228..K-237)
- meter pelanggan: kebutuhan 1.889,00, dijual 0,00, dipasang 1.889,00. Persediaan: stok awal 2.200,00, target 0,0000, beli 0,0000 × 680.400,00 = 0,00, rata-rata 680.000,000000, beban pokok 0,00, saldo akhir 1.496.000.000,00. Pengadaan dipasang 1.794.550.000,00; penyusutan 96.246.083.333,33 ÷ umur = 802.050.694,44; nilai buku akhir 97.238.582.638,89.
- pipa sambung pelanggan: kebutuhan 1.889,00, dijual 755,60, dipasang 1.133,40. Persediaan: stok awal 1.096,84, target 1.576,9286, beli 1.235,6899 × 380.000,00 = 469.562.147,47, rata-rata 380.000,000000, beban pokok 287.128.000,00, saldo akhir 599.232.857,14. Pengadaan dipasang 1.870.110.000,00; penyusutan 141.540.216.666,67 ÷ umur = 589.750.902,78; nilai buku akhir 142.820.575.763,89.
- Perangkat lunak: amortisasi 4.720.000.000,00 ÷ 60 = 78.666.666,67; saldo akhir 4.641.333.333,33.
- Garansi: beban rumah tangga gas 1.949.574,47, komersial dan industri gas 104.170,21; klaim 38.257.021,28 × 20% = 7.651.404,26; saldo akhir 32.659.361,70.
- Biaya pasokan = volume masuk jaringan 6.185.000 × (18.949.395.626,77 ÷ 6.185.000) = **18.949.395.626,77** (= penjualan internal). Susut jaringan (memo) 788.232,28.
- Utilisasi segmen: jaringan gas 3.092.812,48 ÷ 3.500.000 = 0,883661; jaringan air 2.542.632,60 ÷ 2.900.000 = 0,876770. Faktor serap E10 = min(1; 0,883661 ÷ 0,8) = **1,000000**.
| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Mengikuti kegiatan |
|---|---|---|---|---|---|
| biaya SDM operasi layanan | 1.201.432.377,60 | 0,00 | 1.201.432.377,60 | 1.201.432.377,60 | 0,00 |
| upah tidak langsung layanan | 259.865.424,00 | 25.986.542,40 | 233.878.881,60 | 233.878.881,60 | 0,00 |
| gaji staf layanan | 341.243.376,00 | 0,00 | 341.243.376,00 | 341.243.376,00 | 0,00 |
| penyusutan fasilitas layanan | 1.062.633.603,98 | 0,00 | 1.062.633.603,98 | 1.062.633.603,98 | 0,00 |
| pusat data tagihan | 382.664.560,00 | 114.799.368,00 | 267.865.192,00 | 267.865.192,00 | 239.165.350,00 |
| keamanan jaringan | 120.841.440,00 | 0,00 | 120.841.440,00 | 120.841.440,00 | 0,00 |
| pemeliharaan jaringan distribusi umum | 523.646.240,00 | 209.458.496,00 | 314.187.744,00 | 314.187.744,00 | 157.166.209,44 |
| asuransi jaringan | 140.981.680,00 | 0,00 | 140.981.680,00 | 140.981.680,00 | 0,00 |
Beban kapasitas menganggur E10 = **0,00**.
| Golongan | Ditagih | Biaya per pemakaian | Dukungan | Overhead | Iuran | Garansi | Beban pokok langsung |
|---|---|---|---|---|---|---|---|
| rumah tangga gas | 45.603,61 | 270.201.359,62 | 27.554.026,49 | 1.250.152.695,13 | 12.151.418,30 | 1.949.574,47 | 1.562.009.074,01 |
| komersial dan industri gas | 602,19 | 231.541.901,20 | 3.638.472,92 | 373.134.723,86 | 48.640.450,53 | 104.170,21 | 657.059.718,72 |
| rumah tangga air | 121.185,92 | 752.564.563,20 | 91.526.756,75 | 2.464.129.887,31 | 0,00 | 0,00 | 3.308.221.207,26 |
| niaga dan industri air | 6.021,43 | 61.418.626,80 | 7.276.387,55 | 342.222.954,73 | 0,00 | 0,00 | 410.917.969,09 |
Beban pokok E10 = langsung 5.938.207.969,08 + perangkat bundel 287.128.000,00 + pasokan 18.949.395.626,77 + amortisasi PL 78.666.666,67 + penyusutan perangkat 1.391.801.597,22 + menganggur 0,00 = **26.645.199.859,74**.

### 4.11 Laba rugi (K-100, K-242)
- Pendapatan bersih = neto per kanal (ritel gas 19.855.886.120,46, ritel air 12.549.774.581,37, distribusi ritel sendiri 18.949.395.626,77, pengguna transmisi pihak ketiga 3.038.440.000,00, penyewa terminal pihak ketiga 5.585.448.000,00) − penjualan internal 18.949.395.626,77 = **41.029.548.701,83**.
- Beban pokok = E3 22.631.486.914,11 + E10 26.645.199.859,74 − internal 18.949.395.626,77 = **30.327.291.147,07**; laba kotor 10.702.257.554,76.
- Beban penjualan = promosi 251.753.000,00 + SDM JUAL 653.563.920,00 + penyusutan JUAL 34.375.000,00 + kerugian piutang 26.454.291,50 (cadangan akhir 652.638.645,02 − awal 626.184.353,53) + amortisasi komisi 13.378.231,10 = **979.524.442,59**.
- Beban umum = pos tunai 511.562.096,00 + SDM UMUM 1.556.481.920,00 + penyusutan UMUM 50.000.000,00 + imbalan kerja 55.000.000,00 + amortisasi dibayar di muka 183.333.333,33 + alokasi entitas 87.500.000,00 = **2.443.877.349,33**.
- Lain-lain = laba pelepasan 0,00 + input lain-lain 0,00 − beban provisi 200.000.000,00 = **-200.000.000,00**; laba usaha **7.078.855.762,83**.
- Penyusutan total = register 2.256.597.222,22 + hak guna 189.185.786,63 + deplesi 150.000.000,00 + amortisasi PL 78.666.666,67 + perangkat dipasang 1.391.801.597,22 = **4.066.251.272,74**; EBITDA **11.145.107.035,57**.
- Keuangan = bunga kredit 178.000.000.000,00 × 9,5% ÷ 12 = 1.409.166.666,67 + bunga rekening koran 0,00 + bunga sewa 0,00 + akresi 45.000.000,00 − pendapatan bunga 40.000.000,00 = **1.414.166.666,67**; laba sebelum pajak **5.664.689.096,17**.
- PPh: PKP kumulatif 15.256.116.238,10 × 22% = 3.356.345.572,38; beban bulan ini **1.272.631.601,16**. Pajak tangguhan = 1.300.000.000,00 − 1.340.000.000,00 = **-40.000.000,00**.
- Laba bersih **4.432.057.495,01**; OCI 0,00; laba komprehensif 4.432.057.495,01.

### 4.12 PPN dan PPh (K-80..K-84)
- PPN keluaran = (dasar transmisi 3.038.440.000,00 + terminal 5.585.448.000,00) × 11% = **948.627.680,00** (ritel porsi kena PPN 0, internal berdasar 0).
- Dasar non-bahan = pos umum tunai 511.562.096,00 + overhead tunai E3 4.841.152.645,04 + overhead tunai E10 3.010.187.573,98 + promosi 251.753.000,00 = **8.614.655.315,02**.
- PPN masukan = (pembelian bersih 13.982.482.233,55 + non-bahan 8.614.655.315,02 + belanja modal 4.000.000.000,00 + aset kelolaan dan perangkat dipasang 6.164.660.000,00) × 11% × 20% = **720.759.546,07**.
- Saldo PPN = 438.021.412,39 + 948.627.680,00 − 720.759.546,07 − setoran 438.021.412,39 = **227.868.133,93**.
- Utang PPh = 3.183.713.971,22 + 1.272.631.601,16 − PPh 25 1.900.000.000,00 − PPh 29 0,00 = **2.556.345.572,38** (bertanda).

### 4.13 Modal kerja (K-90..K-96)
- Piutang: ritel gas 19.670.079.065,87 × 1,00 × 25 ÷ 28 = 17.562.570.594,52; ritel air 10.513.027.843,26 × 1,00 × 30 ÷ 28 = 11.263.958.403,50; pengguna transmisi pihak ketiga 3.038.440.000,00 × 1,11 × 30 ÷ 28 = 3.613.573.285,71; penyewa terminal pihak ketiga 5.585.448.000,00 × 1,11 × 30 ÷ 28 = 6.642.693.514,29.
- Utang usaha = 13.982.482.233,55 × 1,022 × 30 ÷ 28 = 15.310.818.045,73; utang lain = 8.614.655.315,02 × 1,022 × 30 ÷ 28 = 9.433.047.569,95; akrual = (511.562.096,00 + 7.851.340.219,02) × 6 ÷ 28 = 1.792.050.496,08.
- Persediaan = bahan 1.171.790.533,40 + WIP 194.851.945,50 + barang jadi 0,00 + perangkat 2.095.232.857,14 = 3.461.875.336,05.
- Aset operasi lain E10 = belum ditagih 16.016.548.192,71 + bundel 363.970.743,81 + komisi 1.570.066.213,35 = 17.950.585.149,87.
- Liabilitas operasi lain = provisi pembongkaran 6.490.000.000,00 + utang retribusi 390.782.370,48 + prabayar 1.406.558.510,20 + biaya sambung 9.190.269.782,02 + utang iuran 65.134.145,18 + garansi 32.659.361,70 = 17.575.404.169,58.
- Aset modal kerja **61.675.950.972,24** (awal 60.252.052.752,29); liabilitas modal kerja **62.424.649.699,65** (awal 58.887.672.559,37): utang usaha 15.310.818.045,73, utang lain 9.433.047.569,95, akrual 1.792.050.496,08, THR 4.105.960.000,00, gaji 698.342.765,71, BPJS 195.702.946,29, bonus 949.110.000,00, imbalan 9.030.000.000,00, PPh 2.556.345.572,38, PPN 227.868.133,93, provisi 550.000.000,00, operasi lain 17.575.404.169,58.

### 4.14 Arus kas dan rekening koran (K-103, K-71)
- Operasi = laba bersih 4.432.057.495,01 + penyusutan 4.066.251.272,74 + pajak tangguhan -40.000.000,00 − laba pelepasan 0,00 − kenaikan aset MK 1.423.898.219,96 + kenaikan liabilitas MK 3.536.977.140,29 − pengukuran kembali 0,00 = **10.571.387.688,08**.
- Investasi = hasil pelepasan 0,00 − belanja modal 4.000.000.000,00 − aset kelolaan 2.500.000.000,00 − perangkat dipasang 3.664.660.000,00 = **-10.164.660.000,00**.
- Pendanaan sebelum rekening koran = − angsuran 2.000.000.000,00 − pokok sewa 250.000.000,00 − dividen 0,00 = **-2.250.000.000,00**.
- Kas sebelum rekening koran 35.569.199.501,08 vs kas minimum 10.000.000.000: penarikan (pelunasan) 0,00; pendanaan **-2.250.000.000,00**.
- Arus kas bersih -1.843.272.311,92; kas akhir = 37.412.471.813,01 + arus = **35.569.199.501,08** (kas metode langsung 35.569.199.501,08).

### 4.15 Neraca (K-102)
Aset = kas 35.569.199.501,08 + aset MK 61.675.950.972,24 + aset tetap neto 468.086.805.555,56 + AdP 10.000.000.000,00 + hak guna 11.161.961.410,95 + aset engine 282.900.491.736,11 + pajak tangguhan 1.340.000.000,00 = **870.734.409.175,94**.
Liabilitas = MK 62.424.649.699,65 + kredit investasi 176.000.000.000,00 + rekening koran 0,00 + sewa 11.101.147.197,57 = **249.525.796.897,22**.
Ekuitas = modal 300.000.000.000,00 + saldo laba (316.776.554.783,71 + 4.432.057.495,01 − 0,00 = 321.208.612.278,71) + OCI 0,00 = **621.208.612.278,71**. Selisih aset − (liabilitas + ekuitas) = 0,00.

## 5. Hitungan tangan Maret 2027 (2027-03, 31 hari, 26 hari kerja)

### 5.1 E3 volume produksi dan unit masuk (K-23, K-21)
Hari stok barang jadi 0, jadi volume produksi = volume jual.
| Produk | Produksi | Input produksi (tahap pertama) | Unit masuk penerimaan / pengolahan / transmisi / terminal |
|---|---|---|---|
| gas bumi olahan | 3.220.000,00 | 3.272.131,87 | 3.272.131,87 / 3.265.587,60 / 3.232.931,73 / 0,00 |
| air bersih olahan | 3.420.000,00 | 3.653.284,11 | 3.653.284,11 / 3.616.751,27 / 3.472.081,22 / 0,00 |
| jasa transmisi gas per volume | 8.600.000,00 | 8.600.000,00 | 0,00 / 0,00 / 8.600.000,00 / 0,00 |
| jasa transmisi gas kapasitas dipesan | 10.000.000,00 | 10.000.000,00 | 0,00 / 0,00 / 0,00 / 0,00 |
| jasa sewa tangki | 42.000,00 | 42.000,00 | 0,00 / 0,00 / 0,00 / 42.000,00 |
| jasa lewat terminal | 170.000,00 | 170.000,00 | 0,00 / 0,00 / 0,00 / 170.000,00 |
Contoh gas: input = 3.220.000 ÷ (0,998 × 0,990 × 0,996) = 3.272.131,87.

### 5.2 E3 jam, utilisasi, faktor serap (K-20, K-22, K-22a, K-31)
| Tahap | Jam tersedia (shift dasar) | Jam mesin | Jam orang | Utilisasi | Kekurangan | Shift tambahan |
|---|---|---|---|---|---|---|
| penerimaan | 1.210,56 | 586,7546 | 277,0166 | 0,484697 | 0,00 | 0 |
| pengolahan | 1.198,08 | 825,8807 | 485,2754 | 0,689337 | 0,00 | 0 |
| transmisi | 1.223,04 | 1.012,9642 | 297,8211 | 0,828235 | 0,00 | 0 |
| terminal | 592,80 | 330,0000 | 1.528,0000 | 0,556680 | 0,00 | 0 |
Utilisasi penentu = 0,828235 (transmisi); faktor serap = min(1; 0,828235 ÷ 0,8) = **1,000000**. Jam mesin semua produk 2.755,5995; jam orang semua produk 2.588,1131.

### 5.3 E3 bahan (K-24..K-27) dan retribusi (K-17b)
| Bahan | Stok awal | Pemakaian | Target | Beli (satuan) | Harga | Beli Rp | Rata-rata | Pemakaian Rp | Saldo akhir Rp |
|---|---|---|---|---|---|---|---|---|---|
| gas dari pemasok | 0,00 | 3.272.131,8667 | 0,0000 | 3.272.131,8667 | 3.907,5377 | 12.785.978.590,57 | 3.907,537688 | 12.785.978.590,57 | 0,00 |
| air baku | 0,00 | 3.543.685,5868 | 0,0000 | 3.543.685,5868 | 150,0000 | 531.552.838,02 | 150,000000 | 531.552.838,02 | 0,00 |
| bahan kimia olah | 83.556,90 | 116.979,6576 | 75.470,7468 | 108.893,5061 | 9.500,0000 | 1.034.488.308,05 | 9.500,000000 | 1.111.306.746,77 | 716.972.094,69 |
| material pipa dan meter | 900,00 | 0,0000 | 0,0000 | 0,0000 | 420.000,0000 | 0,00 | 420.000,000000 | 0,00 | 378.000.000,00 |
Retribusi = air baku 3.543.685,5868 × 110 = **389.805.414,55**; utang retribusi = 389.805.414,55 × 30 ÷ 31 = 377.231.046,34.

### 5.4 SDM (K-51..K-58), indeks upah 1,0400
| Kelompok | Dasar upah | Gaji (+lembur) | Upah harian | THR | Bonus | BPJS | Jumlah | Utang gaji | Utang BPJS | THR dibayar |
|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 8.008.000,00 | 2.114.112.000,00 | 44.495.360,00 | 160.160.000,00 | 160.160.000,00 | 202.570.368,00 | 2.681.497.728,00 | 278.529.981,94 | 78.414.336,00 | 1.860.320.000,00 |
| TIDAK_LANGSUNG | 7.280.000,00 | 458.640.000,00 | 0,00 | 36.400.000,00 | 36.400.000,00 | 46.038.720,00 | 577.478.720,00 | 59.179.354,84 | 17.821.440,00 | 422.800.000,00 |
| STAF_PABRIK | 15.080.000,00 | 603.200.000,00 | 0,00 | 50.266.666,67 | 50.266.666,67 | 54.585.280,00 | 758.318.613,33 | 77.832.258,06 | 21.129.785,81 | 583.866.666,67 |
| JUAL | 11.440.000,00 | 514.800.000,00 | 0,00 | 42.900.000,00 | 42.900.000,00 | 52.963.920,00 | 653.563.920,00 | 66.425.806,45 | 20.502.162,58 | 498.300.000,00 |
| UMUM | 16.640.000,00 | 1.164.800.000,00 | 0,00 | 97.066.666,67 | 194.133.333,33 | 100.481.920,00 | 1.556.481.920,00 | 150.296.774,19 | 38.896.227,10 | 1.127.466.666,67 |
Upah harian = jam orang terminal 1.528,0000 × 28.000 × 1,0400 = 44.495.360,00; biaya shift 0 (tidak ada shift dibuka).

### 5.5 Aset tetap, sewa, biaya dibayar di muka (K-60..K-65)
- instalasi pengolahan gas dan air (PABRIK): penyusutan 1.033.333.333,33; harga akhir 260.000.000.000,00; akumulasi 98.100.000.000,00; AdP 0,00.
- pipa transmisi dan jaringan distribusi (PABRIK): penyusutan 1.138.888.888,89; harga akhir 430.000.000.000,00; akumulasi 128.416.666.666,67; AdP 0,00.
- perluasan jaringan pipa (PABRIK): penyusutan 25.000.000,00; harga akhir 10.000.000.000,00; akumulasi 25.000.000,00; AdP 0,00.
- kendaraan operasional (JUAL): penyusutan 0,00; harga akhir 0,00; akumulasi 0,00; AdP 0,00; dilepas: hasil 1.500.000.000,00 − (harga 3.600.000.000,00 − akum 2.268.750.000,00) = laba 168.750.000,00.
- peralatan kantor (UMUM): penyusutan 50.000.000,00; harga akhir 2.400.000.000,00; akumulasi 1.350.000.000,00; AdP 0,00.
- Sewa: tambah 0,00, bunga 111.011.471,98, bayar 250.000.000,00, liabilitas akhir 10.962.158.669,55; aset hak guna akhir 10.972.775.624,32, penyusutan 189.185.786,63.
- Dibayar di muka: amortisasi 183.333.333,33 (saldo awal 33.333.333,33 + pembayaran baru); saldo akhir 1.650.000.000,00.
- Penyusutan PABRIK (register + hak guna) = 2.386.408.008,85; bagian E3 55% = 1.312.524.404,87; bagian E10 45% = 1.073.883.603,98.

### 5.6 E3 pool, alokasi, beban menganggur (K-29..K-32), indeks inflasi 1,012047
| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap |
|---|---|---|---|---|
| upah tidak langsung instalasi | 317.613.296,00 | 47.641.994,40 | 269.971.301,60 | 269.971.301,60 |
| gaji staf instalasi | 417.075.237,33 | 0,00 | 417.075.237,33 | 417.075.237,33 |
| penyusutan instalasi dan jaringan | 1.312.524.404,87 | 0,00 | 1.312.524.404,87 | 1.312.524.404,87 |
| listrik instalasi | 425.059.765,20 | 212.529.882,60 | 212.529.882,60 | 212.529.882,60 |
| air instalasi | 60.722.823,60 | 24.289.129,44 | 36.433.694,16 | 36.433.694,16 |
| pemeliharaan mesin instalasi | 657.830.589,00 | 230.240.706,15 | 427.589.882,85 | 427.589.882,85 |
| pemeliharaan bangunan instalasi | 182.168.470,80 | 0,00 | 182.168.470,80 | 182.168.470,80 |
| rumah tangga instalasi | 121.445.647,20 | 0,00 | 121.445.647,20 | 121.445.647,20 |
| mutu dan laboratorium | 212.529.882,60 | 63.758.964,78 | 148.770.917,82 | 148.770.917,82 |
| asuransi instalasi | 263.132.235,60 | 0,00 | 263.132.235,60 | 263.132.235,60 |
Bagian mengikuti kegiatan: listrik 60.000 × 2.755,5995 × 1,012047 = 167.327.781,86; air 8.000 × … = 22.310.370,92; pemeliharaan mesin 45.000 × … = 125.495.836,40; jumlah **315.133.989,18**. Beban kapasitas menganggur E3 = jumlah (tetap − terserap) = **0,00**.

### 5.7 E3 biaya produksi dan beban pokok (K-28, K-33..K-37)
Upah langsung E3 = SDM LANGSUNG 2.681.497.728,00 × 55% = 1.474.823.750,40, dibagi menurut jam orang.
| Produk | Bahan | Upah langsung | Energi | Overhead | Biaya produksi | WIP akhir | Biaya selesai | Biaya per unit | Beban pokok |
|---|---|---|---|---|---|---|---|---|---|
| gas bumi olahan | 12.798.459.310,57 | 223.082.514,46 | 118.853.485,17 | 1.175.180.393,23 | 14.315.575.703,43 | 92.358.552,93 | 14.319.096.601,27 | 4.446,924410 | 14.319.096.601,27 |
| air bersih olahan | 1.630.378.864,79 | 307.507.776,91 | 2.513.659.547,98 | 1.289.978.347,96 | 5.741.524.537,65 | 92.605.234,48 | 5.747.891.797,90 | 1.680,670116 | 5.747.891.797,90 |
| jasa transmisi gas per volume | 0,00 | 73.510.027,89 | 163.192.588,43 | 773.384.810,26 | 1.010.087.426,57 | 0,00 | 1.010.087.426,57 | 117,452026 | 1.010.087.426,57 |
| jasa transmisi gas kapasitas dipesan | 0,00 | 0,00 | 0,00 | 86.488.601,05 | 86.488.601,05 | 0,00 | 86.488.601,05 | 8,648860 | 86.488.601,05 |
| jasa sewa tangki | 0,00 | 95.733.989,81 | 24.653.466,38 | 266.345.414,99 | 386.732.871,19 | 0,00 | 386.732.871,19 | 9.207,925504 | 386.732.871,19 |
| jasa lewat terminal | 0,00 | 774.989.441,32 | 149.681.760,17 | 693.858.773,88 | 1.618.529.975,38 | 0,00 | 1.618.529.975,38 | 9.520,764561 | 1.618.529.975,38 |
Beban pokok E3 (K-37) = beban pokok produk 23.168.827.273,36 + menganggur 0,00 + deplesi 150.000.000,00 + penambahan provisi 0,00 + retribusi 389.805.414,55 = **23.708.632.687,91**.

### 5.8 E3 pendapatan (K-10..K-16)
| Produk | Kanal | Volume | Harga | Kotor | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|---|---|
| gas bumi olahan | distribusi ritel sendiri | 3.220.000,00 | 4.446,924410 | 14.319.096.601,27 | 0,00 | 0,00 | 0,00 | 14.319.096.601,27 |
| air bersih olahan | distribusi ritel sendiri | 3.420.000,00 | 1.680,670116 | 5.747.891.797,90 | 0,00 | 0,00 | 0,00 | 5.747.891.797,90 |
| jasa transmisi gas per volume | pengguna transmisi pihak ketiga | 8.600.000,00 | 430,000000 | 3.698.000.000,00 | 73.960.000,00 | 0,00 | 0,00 | 3.624.040.000,00 |
| jasa transmisi gas kapasitas dipesan | pengguna transmisi pihak ketiga | 10.000.000,00 | 110,000000 | 1.100.000.000,00 | 0,00 | 0,00 | 0,00 | 1.100.000.000,00 |
| jasa sewa tangki | penyewa terminal pihak ketiga | 42.000,00 | 92.000,000000 | 3.864.000.000,00 | 0,00 | 0,00 | 11.592.000,00 | 3.852.408.000,00 |
| jasa lewat terminal | penyewa terminal pihak ketiga | 170.000,00 | 14.500,000000 | 2.465.000.000,00 | 0,00 | 9.860.000,00 | 0,00 | 2.455.140.000,00 |
Penjualan internal (kanal distribusi ritel sendiri, porsi 1) = **20.066.988.399,17** = beban pokok gas + air.

### 5.9 E10 pelanggan dan pendapatan (K-211..K-216, K-220..K-224)
| Golongan | Awal | Baru | Berhenti | Akhir | Ditagih | Abonemen | Tagihan pakai/pel | Pemakaian | Diskon | SLA | Kompensasi |
|---|---|---|---|---|---|---|---|---|---|---|---|
| rumah tangga gas | 45.878,61 | 700,00 | 137,64 | 46.440,97 | 46.090,97 | 691.364.537,77 | 75.000,00 | 3.456.822.688,88 | 0,00 | 0,00 | 0,00 |
| komersial dan industri gas | 604,19 | 8,00 | 2,42 | 609,77 | 605,77 | 151.443.210,40 | 28.820.000,00 | 17.458.373.294,91 | 264.147.247,58 | 0,00 | 0,00 |
| rumah tangga air | 121.835,92 | 1.700,00 | 487,34 | 123.048,58 | 122.198,58 | 1.344.184.339,52 | 59.000,00 | 7.209.716.002,88 | 0,00 | 0,00 | 1.017.303.147,86 |
| niaga dan industri air | 6.038,93 | 45,00 | 18,12 | 6.065,82 | 6.043,32 | 241.732.687,92 | 564.000,00 | 3.408.430.899,67 | 0,00 | 0,00 | 0,00 |

| Golongan | Pipa bundel (unit) | Harga alokasi | Pdpt perangkat | Ditagih | Realisasi bundel | Aset bundel akhir | Biaya sambung ditagih | Pdpt biaya sambung | Saldo tangguhan akhir |
|---|---|---|---|---|---|---|---|---|---|
| rumah tangga gas | 280,00 | 886.170,21 | 248.127.659,57 | 224.000.000,00 | 1.066.435,06 | 151.033.431,96 | 350.000.000,00 | 26.897.395,83 | 3.550.790.104,17 |
| komersial dan industri gas | 3,20 | 3.255.319,15 | 10.417.021,28 | 19.200.000,00 | 1.427.787,56 | 126.856.839,54 | 40.000.000,00 | 3.526.272,24 | 374.995.863,17 |
| rumah tangga air | 680,00 | 485.714,29 | 330.285.714,29 | 272.000.000,00 | 664.186,51 | 153.264.384,92 | 510.000.000,00 | 35.259.445,46 | 5.552.100.701,14 |
| niaga dan industri air | 18,00 | 1.310.091,74 | 23.581.651,38 | 21.600.000,00 | 27.400,61 | 5.242.324,16 | 45.000.000,00 | 4.555.833,33 | 587.144.166,67 |

| Golongan | Berulang | Diakui dari prabayar | Kedaluwarsa | Kas prabayar | Saldo prabayar akhir | Kotor | Neto | Pascabayar | Belum ditagih akhir | Tagihan terbit | Iuran |
|---|---|---|---|---|---|---|---|---|---|---|---|
| rumah tangga gas | 4.147.120.791,59 | 0,00 | 0,00 | 0,00 | 0,00 | 4.423.212.282,06 | 4.422.145.847,00 | 4.147.120.791,59 | 2.006.671.350,77 | 4.767.187.338,15 | 13.269.636,85 |
| komersial dan industri gas | 17.344.241.470,17 | 0,00 | 0,00 | 0,00 | 0,00 | 17.623.759.798,83 | 17.358.184.763,69 | 17.344.241.470,17 | 8.392.374.904,92 | 17.475.584.389,70 | 52.871.279,40 |
| rumah tangga air | 8.553.236.155,89 | 2.138.309.038,97 | 2.813.117,02 | 2.114.117.864,48 | 1.379.554.218,69 | 9.939.561.767,03 | 9.938.897.580,52 | 7.432.230.264,78 | 3.596.240.450,70 | 8.294.663.748,55 | 0,00 |
| niaga dan industri air | 3.650.136.186,98 | 0,00 | 0,00 | 0,00 | 0,00 | 3.678.301.072,30 | 3.678.273.671,69 | 3.650.136.186,98 | 1.766.194.929,18 | 3.776.345.604,00 | 0,00 |
Tagihan terbit = neto − diakui prabayar − kedaluwarsa − kenaikan belum ditagih + kenaikan biaya sambung ditangguhkan − kenaikan aset bundel.

| Golongan | Komisi dikapitalisasi | Amortisasi komisi | Aset komisi akhir |
|---|---|---|---|
| rumah tangga gas | 35.000.000,00 | 2.607.789,35 | 345.326.932,87 |
| komersial dan industri gas | 12.000.000,00 | 7.280.359,34 | 703.634.137,19 |
| rumah tangga air | 51.000.000,00 | 3.388.977,97 | 535.623.849,96 |
| niaga dan industri air | 6.750.000,00 | 585.034,72 | 76.369.131,94 |
Utang iuran = 66.140.916,24 × 30 ÷ 31 = 64.007.338,30.

### 5.10 E10 perangkat, biaya langsung, pool, beban pokok (K-228..K-237)
- meter pelanggan: kebutuhan 2.453,00, dijual 0,00, dipasang 2.453,00. Persediaan: stok awal 2.200,00, target 0,0000, beli 0,0000 × 680.400,00 = 0,00, rata-rata 680.000,000000, beban pokok 0,00, saldo akhir 1.496.000.000,00. Pengadaan dipasang 2.330.350.000,00; penyusutan 97.238.582.638,89 ÷ umur = 810.321.521,99; nilai buku akhir 98.758.611.116,90.
- pipa sambung pelanggan: kebutuhan 2.453,00, dijual 981,20, dipasang 1.471,80. Persediaan: stok awal 1.576,93, target 1.424,3226, beli 828,5940 × 395.000,00 = 327.294.633,64, rata-rata 385.166,823308, beban pokok 377.925.687,03, saldo akhir 548.601.803,75. Pengadaan dipasang 2.428.470.000,00; penyusutan 142.820.575.763,89 ÷ umur = 595.085.732,35; nilai buku akhir 144.653.960.031,54.
- Perangkat lunak: amortisasi 4.641.333.333,33 ÷ 60 = 77.355.555,56; saldo akhir 4.563.977.777,78.
- Garansi: beban rumah tangga gas 2.481.276,60, komersial dan industri gas 208.340,43; klaim 32.659.361,70 × 20% = 6.531.872,34; saldo akhir 28.817.106,38.
- Biaya pasokan = volume masuk jaringan 6.640.000 × (20.066.988.399,17 ÷ 6.640.000) = **20.066.988.399,17** (= penjualan internal). Susut jaringan (memo) 829.607,48.
- Utilisasi segmen: jaringan gas 3.114.455,90 ÷ 4.400.000 = 0,707831; jaringan air 2.562.173,41 ÷ 3.600.000 = 0,711715. Faktor serap E10 = min(1; 0,711715 ÷ 0,8) = **0,889644**.
| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Mengikuti kegiatan |
|---|---|---|---|---|---|
| biaya SDM operasi layanan | 1.206.673.977,60 | 0,00 | 1.206.673.977,60 | 1.073.509.713,43 | 0,00 |
| upah tidak langsung layanan | 259.865.424,00 | 25.986.542,40 | 233.878.881,60 | 208.068.837,01 | 0,00 |
| gaji staf layanan | 341.243.376,00 | 0,00 | 341.243.376,00 | 303.584.966,26 | 0,00 |
| penyusutan fasilitas layanan | 1.073.883.603,98 | 0,00 | 1.073.883.603,98 | 955.373.614,89 | 0,00 |
| pusat data tagihan | 384.577.882,80 | 115.373.364,84 | 269.204.517,96 | 239.496.061,32 | 240.361.176,75 |
| keamanan jaringan | 121.445.647,20 | 0,00 | 121.445.647,20 | 108.043.335,93 | 0,00 |
| pemeliharaan jaringan distribusi umum | 526.264.471,20 | 210.505.788,48 | 315.758.682,72 | 280.912.673,43 | 159.341.518,60 |
| asuransi jaringan | 141.686.588,40 | 0,00 | 141.686.588,40 | 126.050.558,59 | 0,00 |
Beban kapasitas menganggur E10 = **408.735.514,61**.
| Golongan | Ditagih | Biaya per pemakaian | Dukungan | Overhead | Iuran | Garansi | Beban pokok langsung |
|---|---|---|---|---|---|---|---|
| rumah tangga gas | 46.090,97 | 273.088.992,42 | 27.987.737,91 | 1.141.175.287,44 | 13.269.636,85 | 2.481.276,60 | 1.458.002.931,22 |
| komersial dan industri gas | 605,77 | 232.919.657,60 | 3.678.423,74 | 337.925.733,75 | 52.871.279,40 | 208.340,43 | 627.603.434,91 |
| rumah tangga air | 122.198,58 | 758.853.158,95 | 92.753.032,43 | 2.256.474.981,42 | 0,00 | 0,00 | 3.108.081.172,79 |
| niaga dan industri air | 6.043,32 | 61.641.835,42 | 7.339.345,68 | 311.032.149,31 | 0,00 | 0,00 | 380.013.330,42 |
Beban pokok E10 = langsung 5.573.700.869,34 + perangkat bundel 377.925.687,03 + pasokan 20.066.988.399,17 + amortisasi PL 77.355.555,56 + penyusutan perangkat 1.405.407.254,34 + menganggur 408.735.514,61 = **27.910.113.280,04**.

### 5.11 Laba rugi (K-100, K-242)
- Pendapatan bersih = neto per kanal (ritel gas 21.780.330.610,69, ritel air 13.617.171.252,21, distribusi ritel sendiri 20.066.988.399,17, pengguna transmisi pihak ketiga 4.724.040.000,00, penyewa terminal pihak ketiga 6.307.548.000,00) − penjualan internal 20.066.988.399,17 = **46.429.089.862,90**.
- Beban pokok = E3 23.708.632.687,91 + E10 27.910.113.280,04 − internal 20.066.988.399,17 = **31.551.757.568,78**; laba kotor 14.877.332.294,12.
- Beban penjualan = promosi 354.216.471,00 + SDM JUAL 653.563.920,00 + penyusutan JUAL 0,00 + kerugian piutang 26.126.103,92 (cadangan akhir 678.764.748,94 − awal 652.638.645,02) + amortisasi komisi 13.862.161,38 = **1.047.768.656,31**.
- Beban umum = pos tunai 514.119.906,48 + SDM UMUM 1.556.481.920,00 + penyusutan UMUM 50.000.000,00 + imbalan kerja 55.000.000,00 + amortisasi dibayar di muka 183.333.333,33 + alokasi entitas 87.500.000,00 = **2.446.435.159,81**.
- Lain-lain = laba pelepasan 168.750.000,00 + input lain-lain 30.000.000,00 − beban provisi 0,00 = **198.750.000,00**; laba usaha **11.581.878.478,00**.
- Penyusutan total = register 2.247.222.222,22 + hak guna 189.185.786,63 + deplesi 150.000.000,00 + amortisasi PL 77.355.555,56 + perangkat dipasang 1.405.407.254,34 = **4.069.170.818,74**; EBITDA **15.651.049.296,75**.
- Keuangan = bunga kredit 176.000.000.000,00 × 9,5% ÷ 12 = 1.393.333.333,33 + bunga rekening koran 0,00 + bunga sewa 111.011.471,98 + akresi 45.000.000,00 − pendapatan bunga 40.000.000,00 = **1.509.344.805,31**; laba sebelum pajak **10.072.533.672,69**.
- PPh: PKP kumulatif 25.448.649.910,79 × 22% = 5.598.702.980,37; beban bulan ini **2.242.357.407,99**. Pajak tangguhan = 1.340.000.000,00 − 1.380.000.000,00 = **-40.000.000,00**.
- Laba bersih **7.870.176.264,70**; OCI -30.000.000,00; laba komprehensif 7.840.176.264,70.

### 5.12 PPN dan PPh (K-80..K-84)
- PPN keluaran = (dasar transmisi 4.724.040.000,00 + terminal 6.307.548.000,00) × 11% = **1.213.474.680,00** (ritel porsi kena PPN 0, internal berdasar 0).
- Dasar non-bahan = pos umum tunai 514.119.906,48 + overhead tunai E3 5.208.064.251,31 + overhead tunai E10 3.031.939.469,10 + promosi 354.216.471,00 = **9.108.340.097,89**.
- PPN masukan = (pembelian bersih 14.679.314.370,28 + non-bahan 9.108.340.097,89 + belanja modal 0,00 + aset kelolaan dan perangkat dipasang 4.758.820.000,00) × 11% × 20% = **628.022.438,30**.
- Saldo PPN = 227.868.133,93 + 1.213.474.680,00 − 628.022.438,30 − setoran 227.868.133,93 = **585.452.241,70**.
- Utang PPh = 2.556.345.572,38 + 2.242.357.407,99 − PPh 25 1.900.000.000,00 − PPh 29 3.000.000.000,00 = **-101.297.019,63** (bertanda).

### 5.13 Modal kerja (K-90..K-96)
- Piutang: ritel gas 22.242.771.727,85 × 1,00 × 25 ÷ 31 = 17.937.719.135,36; ritel air 12.071.009.352,55 × 1,00 × 30 ÷ 31 = 11.681.621.954,08; pengguna transmisi pihak ketiga 4.724.040.000,00 × 1,11 × 30 ÷ 31 = 5.074.533.290,32; penyewa terminal pihak ketiga 6.307.548.000,00 × 1,11 × 30 ÷ 31 = 6.775.527.367,74.
- Utang usaha = 14.679.314.370,28 × 1,022 × 30 ÷ 31 = 14.518.315.438,48; utang lain = 9.108.340.097,89 × 1,022 × 30 ÷ 31 = 9.008.442.174,23; akrual = (514.119.906,48 + 8.240.003.720,41) × 6 ÷ 31 = 1.694.346.508,43.
- Persediaan = bahan 1.094.972.094,69 + WIP 184.963.787,40 + barang jadi 0,00 + perangkat 2.044.601.803,75 = 3.324.537.685,84.
- Aset operasi lain E10 = belum ditagih 15.761.481.635,58 + bundel 436.396.980,58 + komisi 1.660.954.051,96 = 17.858.832.668,12.
- Liabilitas operasi lain = provisi pembongkaran 6.235.000.000,00 + utang retribusi 377.231.046,34 + prabayar 1.379.554.218,69 + biaya sambung 10.065.030.835,15 + utang iuran 64.007.338,30 + garansi 28.817.106,38 = 18.149.640.544,86.
- Aset modal kerja **63.624.007.352,53** (awal 61.675.950.972,24); liabilitas modal kerja **55.701.898.015,05** (awal 62.424.649.699,65): utang usaha 14.518.315.438,48, utang lain 9.008.442.174,23, akrual 1.694.346.508,43, THR 0,00, gaji 632.264.175,48, BPJS 176.763.951,48, bonus 1.432.970.000,00, imbalan 9.115.000.000,00, PPh -101.297.019,63, PPN 585.452.241,70, provisi 490.000.000,00, operasi lain 18.149.640.544,86.

### 5.14 Arus kas dan rekening koran (K-103, K-71)
- Operasi = laba bersih 7.870.176.264,70 + penyusutan 4.069.170.818,74 + pajak tangguhan -40.000.000,00 − laba pelepasan 168.750.000,00 − kenaikan aset MK 1.948.056.380,29 + kenaikan liabilitas MK -6.722.751.684,61 − pengukuran kembali 30.000.000,00 = **3.029.789.018,55**.
- Investasi = hasil pelepasan 1.500.000.000,00 − belanja modal 0,00 − aset kelolaan 0,00 − perangkat dipasang 4.758.820.000,00 = **-3.258.820.000,00**.
- Pendanaan sebelum rekening koran = − angsuran 2.000.000.000,00 − pokok sewa 138.988.528,02 − dividen 15.000.000.000,00 = **-17.138.988.528,02**.
- Kas sebelum rekening koran 18.201.179.991,61 vs kas minimum 10.000.000.000: penarikan (pelunasan) 0,00; pendanaan **-17.138.988.528,02**.
- Arus kas bersih -17.368.019.509,47; kas akhir = 35.569.199.501,08 + arus = **18.201.179.991,61** (kas metode langsung 18.201.179.991,61).

### 5.15 Neraca (K-102)
Aset = kas 18.201.179.991,61 + aset MK 63.624.007.352,53 + aset tetap neto 474.508.333.333,33 + AdP 0,00 + hak guna 10.972.775.624,32 + aset engine 286.026.548.926,22 + pajak tangguhan 1.380.000.000,00 = **854.712.845.228,01**.
Liabilitas = MK 55.701.898.015,05 + kredit investasi 174.000.000.000,00 + rekening koran 0,00 + sewa 10.962.158.669,55 = **240.664.056.684,59**.
Ekuitas = modal 300.000.000.000,00 + saldo laba (321.208.612.278,71 + 7.870.176.264,70 − 15.000.000.000,00 = 314.078.788.543,41) + OCI -30.000.000,00 = **614.048.788.543,41**. Selisih aset − (liabilitas + ekuitas) = 0,00.

## 6. Pemeriksaan identitas

Butir berikut dihitung ulang di skrip dengan pecahan penuh dan semuanya tepat nol: neraca pembuka dan neraca tiap bulan seimbang; kas metode tidak langsung = kas metode langsung; kas awal + arus kas bersih = kas akhir; pool E3 dan E10 habis teralokasi ditambah beban menganggur; bagian mengikuti kegiatan E3 habis teralokasi; upah langsung E3 habis teralokasi; porsi bersama E3 + E10 = 1; penjualan internal = beban pokok gas + air = biaya pasokan E10; neraca massa per produk dan tahap; mutasi bahan, perangkat, aset kelolaan, provisi pembongkaran, prabayar, dan aset bundel menutup.

`KUNCI.md` dibangkitkan dari hitungan yang sama dengan `kunci.csv`; ia memperlihatkan aritmetika, bukan hitungan kedua yang terpisah.
## 7. Akun TB pengurang beban `BIAYA_DISERAP` (revisi 11, O.2)

Arus bulan = −(upah langsung K-33 + energi proses K-28 + overhead per produk K-32), semua produk E3, termasuk produk jasa. Saldo TB = jumlah sejak Januari, tanpa saldo pembuka.

| Bulan | Upah langsung | Energi proses | Overhead: alokasi pool terserap | Overhead: mengikuti kegiatan | Biaya konversi bulan ini | Saldo `BIAYA_DISERAP` |
|---|---|---|---|---|---|---|
| 2027-01 | 1.416.251.760,00 | 2.813.858.210,29 | 3.809.328.888,89 | 300.614.708,85 | 8.340.053.568,02 | -8.340.053.568 |
| 2027-02 | 1.468.417.350,40 | 2.666.409.735,26 | 3.634.648.543,06 | 261.420.109,78 | 8.030.895.738,50 | -16.370.949.307 |
| 2027-03 | 1.474.823.750,40 | 2.970.040.848,13 | 3.970.102.352,20 | 315.133.989,18 | 8.730.100.939,91 | -25.101.050.246 |

Pemeriksaan silang: biaya SDM kelompok LANGSUNG × porsi biaya bersama E3 + energi proses + kesepuluh pool + bagian mengikuti kegiatan − beban kapasitas menganggur (engine E3 saja).

| Bulan | SDM LANGSUNG | Energi proses | Kesepuluh pool | Mengikuti kegiatan | Menganggur | Hasil |
|---|---|---|---|---|---|---|
| 2027-01 | 1.416.251.760,00 | 2.813.858.210,29 | 3.809.328.888,89 | 300.614.708,85 | 0,00 | 8.340.053.568,02 |
| 2027-02 | 1.468.417.350,40 | 2.666.409.735,26 | 3.946.785.738,20 | 261.420.109,78 | 312.137.195,14 | 8.030.895.738,50 |
| 2027-03 | 1.474.823.750,40 | 2.970.040.848,13 | 3.970.102.352,20 | 315.133.989,18 | 0,00 | 8.730.100.939,91 |

Kontrol TB (pecahan penuh, di `tulis.py`): jumlah akun neraca nol, dan jumlah akun laba rugi = −laba bersih kumulatif + saldo `IDLE`, tiap bulan. Akun `SALDO_LABA` tidak ditulis di kunci dan hanya ditambahkan di dalam kontrol (saldo neraca akhir bulan). Akun hak bahan (`K3_HAK_BAHAN`, `K3_BEBAN_HAK_BAHAN`) nol dan tidak ditulis.

