# KUNCI OPS-74: perusahaan perangkat lunak (langganan dan lisensi + jasa implementasi), data REKAAN

Dihitung tangan oleh penyusun kunci dari `KEBIJAKAN.md` OPS-74 dan `masukan/` yang sudah ditetapkan (tidak diubah). Skrip: `/home/claude/skenario_ops74/kunci/hitung.py` (pecahan penuh), `tulis.py`, `kunci_md.py`. Angka di dokumen ini dibulatkan untuk dibaca; `kunci.csv` dibulatkan ke rupiah penuh hanya di akhir. Format angka: titik ribuan, koma desimal.

## 1. Cerita bisnis rekaan

Sebuah perusahaan perangkat lunak rekaan menjual tiga paket: langganan perusahaan (prabayar 40%, perangkat gerbang dibundel, pemakaian kredit SLA), langganan usaha kecil dan menengah (prabayar 50%, tarif transaksi berjenjang 0–1.000 dan di atas 1.000, kompensasi tarif program digitalisasi, perangkat akses dibundel), dan lisensi perpetual dengan pemeliharaan 20% setahun. Engine implementasi (E8) menjual paket implementasi modul (60 jt per paket) dan dukungan per jam (450 rb per jam) dengan tiga peran konsultan, analis, dan manajer proyek; 20% paket implementasi adalah orientasi pelanggan perusahaan yang dibeli engine langganan (penjualan internal, dieliminasi). Biaya SDM LANGSUNG, TIDAK_LANGSUNG, STAF_PABRIK, dan penyusutan PABRIK dibagi 55% E10 / 45% E8. Maret: kluster server baru siap pakai, kendaraan operasional dijual, dividen 6 miliar, THR dibayar, rilis 60% perangkat lunak.

## 2. Angka masukan dalam bahasa biasa

- Hari kalender 31, 28, 31; hari kerja 25, 23, 26. Inflasi bulanan 0,4% / 0,3% / 0,5% (indeks 1,0040, 1,0070, 1,0120); kenaikan upah 4% di Februari (indeks upah 1,0000, 1,0400, 1,0400). Kurs Rp16.200/USD. Skenario kosong.
- Orang: LANGSUNG 110 (gaji+tunjangan 20 jt, lembur 10%), TIDAK_LANGSUNG 20 (11,5 jt, lembur 5%), STAF_PABRIK 12 (31 jt), JUAL 34 (16 jt), UMUM 28 (19 jt). THR faktor 1 dibayar Maret; bonus faktor 1 (UMUM 2) dibayar Desember. BPJS: Kes 4% (batas 12 jt), JHT 3,7%, JKK 0,54%, JKM 0,3%, JP 2% (batas 10 jt). Pekerja harian 3 orang di peran konsultan, tarif Rp140.000/jam.
- E8: porsi peran 0,28/0,11/0,06 (jumlah 0,45); jam per hari 8; tidak hadir 1,5/1/1 hari; lembur 300/60/40 jam. Permintaan implementasi 45/35/55 paket (ditolak 0/0/5, tanpa tagihan 2/1/2); dukungan 1.100/800/1.250 jam. Jam per paket 80/34/14; per jam dukungan 1 (konsultan) dan 0,05 (manajer proyek). Revisi 5%, mutu 8%/3%, tunggu 6% (implementasi). Lingkungan uji 40 jam per paket dan 0,2 jam per jam dukungan. Bahan: 1 lisensi alat bantu per paket, selisih 2%, harga USD 150/150/155, stok 15 hari. Dinas 3 × 2,5 jt per paket (ditagih ulang 60%), subkontraktor 4 jt per paket, biaya lain 40 jt di Februari. Uang muka kontrak 600 jt (Jan) dan 450 jt (Mar). Kapitalisasi pengembangan 10% (Feb, Mar), masa 36 bulan. Kapasitas normal 0,85.
- E10: pelanggan awal 420 / 6.500 / 160 (pemeliharaan); pelanggan baru perusahaan 12/8/15, UKM 320/240/380; berhenti 0,8% / 2,8–3,2–2,6% / 0,5%; pelanggan baru ditagih setengah bulan. Harga paket 16 jt (Maret 16,5 jt) dan 450 rb. Lisensi baru 4/2/5 @450 jt. Kapasitas normal 0,75.

## 3. Langkah hitung per bulan

### Januari 2027-01

**E8 — tenaga dan jam (K-10, K-21, K-22)**

- konsultan implementasi: jam tersedia reguler = (30,80 + 3) × 8 × 23,50 = 6.354,40; kapasitas 6.654,40; jam dibutuhkan = 4.700,00 + 160,00 + 188,00 + 333,80 + 225,60 = 5.607,40; utilisasi 0,8824
- analis bisnis: jam tersedia reguler = (12,10 + 0) × 8 × 24,00 = 2.323,20; kapasitas 2.383,20; jam dibutuhkan = 1.530,00 + 68,00 + 79,90 + 127,84 + 95,88 = 1.901,62; utilisasi 0,8185
- manajer proyek: jam tersedia reguler = (6,60 + 0) × 8 × 24,00 = 1.267,20; kapasitas 1.307,20; jam dibutuhkan = 685,00 + 28,00 + 32,90 + 54,29 + 39,48 = 839,67; utilisasi 0,6626
- Peran penentu konsultan implementasi (0,8824); faktor serap = min(1; 0,8824 ÷ 0,85) = 1,0000; porsi terserap = min(1; 8.348,69 ÷ 10.344,80) = 0,8070.
- implementasi dan kustomisasi: unit dikerjakan 47,00 (ditagih 45,00); jam orang 7.159,04; jam alat 1.974,00.
- dukungan berbayar berbasis jam: unit dikerjakan 1.100,00 (ditagih 1.100,00); jam orang 1.189,65; jam alat 220,00.

**E8 — pendapatan, kontrak, tagihan (K-13..K-19)**

- implementasi dan kustomisasi: kotor = 45,00 × 60.000.000 = 2.700.000.000; diskon 135.000.000; SLA = (2.700.000.000 − 135.000.000) × persen = 25.650.000; neto 2.539.350.000.
- dukungan berbayar berbasis jam: kotor = 1.100,00 × 450.000 = 495.000.000; diskon 0; SLA = (495.000.000 − 0) × persen = 9.900.000; neto 485.100.000.
- Kanal implementasi dan kustomisasi: aset kontrak = 2.539.350.000 × hari ÷ 31 = 982.974.194; diakui dari uang muka = min(400.000.000 + 600.000.000; 2.539.350.000) = 1.000.000.000; liabilitas kontrak 0; dasar tagihan = 2.539.350.000 − (982.974.194 − 900.000.000) − 1.000.000.000 = 1.456.375.806; dasar piutang = 1.456.375.806 × (1 − 0,20) = 1.165.100.645; dasar PPN = (1.456.375.806 + 600.000.000) × (1 − 0,20) = 1.645.100.645.
- Kanal dukungan berbayar berbasis jam: aset kontrak = 485.100.000 × hari ÷ 31 = 312.967.742; diakui dari uang muka = min(0 + 0; 485.100.000) = 0; liabilitas kontrak 0; dasar tagihan = 485.100.000 − (312.967.742 − 250.000.000) − 0 = 422.132.258; dasar piutang = 422.132.258 × (1 − 0,00) = 422.132.258; dasar PPN = (422.132.258 + 0) × (1 − 0,00) = 422.132.258.
- Penagihan ulang dinas (hanya unit ditagih) = 353.910.000 × 0,60 × (45,00 ÷ 47,00) = 203.310.000; penjualan internal = 2.539.350.000 × 0,2 = 507.870.000.

**E8 — bahan, SDM bagian E8, pool, beban pokok (K-23..K-37)**

- lisensi alat bantu proyek: pakai 50,3370; target stok = 38,5560 × 15 ÷ 31 = 18,6561; dibeli = max(0; 50,3370 + 18,6561 − 20,0000) = 48,9931 @ 2.430.000 = 119.053.304; harga rata-rata = (48.600.000 + 119.053.304) ÷ (20,0000 + 48,9931) = 2.430.000,00; saldo 45.334.394.
- Kapitalisasi pengembangan = (303.475.333 + 459.048.800) × 0,45 × 0,00 = 0; amortisasi 0; saldo 0.
- Pool E8 (nilai bagian dasar): upah tidak langsung 136.563.900; gaji staf penyelia 206.571.960; penyusutan peralatan layanan 138.000.000; pemeliharaan dan kalibrasi peralatan 25.100.000; kendaraan operasional 20.080.000; akreditasi dan lisensi layanan 45.180.000; utilitas operasi 15.060.000; asuransi operasi dan tanggung gugat 12.048.000; pelatihan dan sertifikasi personel 40.160.000; pemeliharaan fasilitas operasi 10.040.000.
- Bagian bertarif: pemeliharaan dan kalibrasi peralatan 6.608.328, kendaraan operasional 16.764.170, utilitas operasi 3.304.164; beban kapasitas menganggur E8 0.
- Upah langsung = 3.040.306.667 × 0,45 × 0,8070 = 1.104.145.082; tenaga menganggur 263.992.918.
- Beban pokok implementasi dan kustomisasi = bahan 122.318.910 + upah 946.809.476 + dinas 353.910.000 + subkon 188.752.000 + lain 0 + overhead 548.970.164 = 2.160.760.550.
- Beban pokok dukungan berbayar berbasis jam = bahan 0 + upah 157.335.605 + dinas 0 + subkon 0 + lain 0 + overhead 126.510.358 = 283.845.963.
- Beban pokok E8 = lini 2.444.606.513 + menganggur 0 + tenaga menganggur 263.992.918 + amortisasi 0 = 2.708.599.432.

**E10 — pelanggan dan pendapatan (K-211..K-216)**

- paket langganan perusahaan / langganan perusahaan: ditagih = 420,00 − 3,36 + 12,00 × porsi = 422,64; paket tetap 6.762.240.000; pemakaian = 422,64 × 0 = 0; diskon 338.112.000; kredit SLA = 0 × tarif × ditagih = 0; kompensasi 0; lisensi 0; pemeliharaan = 0 × 0 × porsi ÷ 12 = 0; perangkat 49.398.496; aktivasi = 900.000.000 ÷ umur = 15.000.000; realisasi bundel 10.000.000; kedaluwarsa 0; **neto 6.478.526.496**.
  - Prabayar: diakui = berulang 6.414.128.000 × 0,40 = 2.565.651.200; target 7.448.664.774; kas di muka 2.414.315.974; saldo 7.448.664.774. Belum ditagih = pascabayar 3.848.476.800 × hari ÷ 31 = 1.862.166.194. Tagihan terbit 4.094.310.606. Aset bundel 621.398.496; aktivasi ditangguhkan 1.065.000.000; aset komisi 3.446.666.667 (dikapitalisasi 300.000.000, amortisasi 53.333.333); komisi perpanjangan 50.400.000; pungutan 34.133.192.
- paket langganan usaha kecil dan menengah / langganan usaha kecil dan menengah: ditagih = 6.500,00 − 182,00 + 320,00 × porsi = 6.478,00; paket tetap 2.915.100.000; pemakaian = 6.478,00 × 31.000 = 200.818.000; diskon 311.591.800; kredit SLA = 0 × tarif × ditagih = 0; kompensasi 90.692.000; lisensi 0; pemeliharaan = 0 × 0 × porsi ÷ 12 = 0; perangkat 135.680.000; aktivasi = 120.000.000 ÷ umur = 4.000.000; realisasi bundel 5.000.000; kedaluwarsa 30.000.000; **neto 3.059.698.200**.
  - Prabayar: diakui = berulang 2.799.326.200 × 0,50 = 1.399.663.100; target 1.354.512.677; kas di muka 1.284.175.777; saldo 1.354.512.677. Belum ditagih = pascabayar 1.490.355.100 × hari ÷ 31 = 240.379.855. Tagihan terbit 1.661.775.245. Aset bundel 203.880.000; aktivasi ditangguhkan 196.000.000; aset komisi 579.333.333 (dikapitalisasi 96.000.000, amortisasi 16.666.667); komisi perpanjangan 0; pungutan 16.881.450.
- paket lisensi perpetual dengan pemeliharaan / lisensi perpetual: ditagih = 0,00 − 0,00 + 0,00 × porsi = 0,00; paket tetap 0; pemakaian = 0,00 × 0 = 0; diskon 0; kredit SLA = 0 × tarif × ditagih = 0; kompensasi 0; lisensi 1.800.000.000; pemeliharaan = 0 × 450.000.000 × porsi ÷ 12 = 0; perangkat 0; aktivasi = 0 ÷ umur = 0; realisasi bundel 0; kedaluwarsa 0; **neto 1.800.000.000**.
  - Prabayar: diakui = berulang 0 × 0,00 = 0; target 0; kas di muka 0; saldo 0. Belum ditagih = pascabayar 0 × hari ÷ 31 = 0. Tagihan terbit 1.800.000.000. Aset bundel 0; aktivasi ditangguhkan 0; aset komisi 0 (dikapitalisasi 0, amortisasi 0); komisi perpanjangan 0; pungutan 0.
- paket lisensi perpetual dengan pemeliharaan / pemeliharaan dan dukungan berulang: ditagih = 160,00 − 0,80 + 0,00 × porsi = 159,20; paket tetap 0; pemakaian = 159,20 × 0 = 0; diskon 0; kredit SLA = 0 × tarif × ditagih = 0; kompensasi 0; lisensi 0; pemeliharaan = 160 × 450.000.000 × porsi ÷ 12 = 1.200.000.000; perangkat 0; aktivasi = 0 ÷ umur = 0; realisasi bundel 0; kedaluwarsa 0; **neto 1.200.000.000**.
  - Prabayar: diakui = berulang 0 × 0,00 = 0; target 0; kas di muka 0; saldo 0. Belum ditagih = pascabayar 0 × hari ÷ 31 = 0. Tagihan terbit 1.200.000.000. Aset bundel 0; aktivasi ditangguhkan 0; aset komisi 0 (dikapitalisasi 0, amortisasi 0); komisi perpanjangan 0; pungutan 0.

**E10 — perangkat, tenaga teknologi, pool, beban pokok (K-228..K-237)**

- perangkat gerbang pelanggan: kebutuhan 12,00, terdiri atas dijual 3,60, dipasang 8,40; target 2,3226; dibeli 0,0000 @ 6.804.000; harga rata-rata 6.804.000,00; beban pokok 24.494.400; pengadaan dipasang 54.600.000; penyusutan = 2.500.000.000 ÷ umur = 52.083.333; nilai buku 2.502.516.667.
- perangkat akses pelanggan: kebutuhan 320,00, terdiri atas dijual 256,00, dipasang 64,00; target 123,8710; dibeli 0,0000 @ 250.000; harga rata-rata 250.000,00; beban pokok 64.000.000; pengadaan dipasang 16.640.000; penyusutan = 600.000.000 ÷ umur = 16.666.667; nilai buku 599.973.333.
- Tenaga teknologi = 3.040.306.667 × 0,55 = 1.672.168.667; per jam = ÷ (3.200 + 4.500) = 217.164,76; dikapitalisasi 521.195.429; beban riset 456.046.000; pool 1 694.927.238. Rilis 0; amortisasi PL = 7.200.000.000 ÷ 36 = 200.000.000.
- Utilisasi segmen: kluster server utama 6.235 ÷ 7.400 = 0,8426; kluster penyewa bersama 9.014 ÷ 10.500 = 0,8585; faktor serap = min(1; 0,8585 ÷ 0,75) = 1,0000; beban menganggur E10 0.
- Pool E10: biaya SDM operasi layanan 694.927.238; upah tidak langsung 166.911.433; gaji staf layanan 252.476.840; penyusutan fasilitas layanan 168.666.667; pusat data dan kolokasi 321.280.000; keamanan siber dan kepatuhan 160.640.000; pemeliharaan platform dan jaringan 110.440.000; asuransi layanan dan tanggung gugat 35.140.000; bertarif pusat data dan kolokasi 266.060.000, pemeliharaan platform dan jaringan 35.440.397.
- Beban pokok langsung paket langganan perusahaan = pemakaian 1.775.088.000 + dukungan 212.165.280 + overhead 1.173.714.528 + pungutan 34.133.192 + garansi 987.970 = 3.196.088.971.
- Beban pokok langsung paket langganan usaha kecil dan menengah = pemakaian 1.509.374.000 + dukungan 58.535.208 + overhead 910.511.825 + pungutan 16.881.450 + garansi 2.713.600 = 2.498.016.083.
- Beban pokok langsung paket lisensi perpetual dengan pemeliharaan = pemakaian 35.024.000 + dukungan 71.926.560 + overhead 127.756.222 + pungutan 0 + garansi 18.000.000 = 252.706.782.
- Beban pokok E10 = langsung 5.946.811.835 + perangkat 88.494.400 + pasokan 507.870.000 + amortisasi PL 200.000.000 + penyusutan perangkat 68.750.000 + menganggur 0 + provisi merugi 0 = 6.811.926.235.

**Laporan (K-100..K-103)**

- Pendapatan bersih = neto E10 12.538.224.696 + neto E8 3.024.450.000 + penagihan ulang 203.310.000 − internal 507.870.000 = **15.258.114.696**.
- Beban pokok = 6.811.926.235 + 2.708.599.432 − 507.870.000 = **9.012.655.667**; laba kotor 6.245.459.029.
- Beban penjualan = promosi 652.600.000 + SDM JUAL 682.484.267 + penyusutan JUAL 9.895.833 + kerugian piutang -43.194.123 + engine 155.400.000 = **1.457.185.977**.
- Beban umum = 14 pos 277.104.000 + SDM UMUM 708.192.800 + penyusutan UMUM 16.666.667 + imbalan 30.000.000 + prepaid 37.500.000 + alokasi 50.000.000 = **1.119.463.467**.
- Lain-lain = laba pelepasan 0 + lain 0 − provisi 0 − riset E10 456.046.000 = **-456.046.000**; laba usaha **3.212.763.586**; penyusutan total 601.979.167; EBITDA 3.814.742.753.
- Keuangan = bunga KI 118.750.000 + RK 0 + sewa 0 − bunga diterima 12.000.000 = 106.750.000; laba sebelum pajak **3.106.013.586**.
- PPh: PKP kumulatif 3.136.013.586 × 22% = 689.922.989; beban bulan ini 689.922.989; tangguhan -10.000.000; laba bersih **2.426.090.597**; OCI 0.
- PPN keluaran 1.619.763.256; dasar non-bahan 6.343.224.106; PPN masukan = (119.053.304 + 6.343.224.106 + 2.400.000.000 + 71.240.000) × 0,11 × 0,9 = 884.418.224; setoran 1.100.000.000; saldo PPN 735.345.032. Utang PPh = 800.000.000 + 689.922.989 − 700.000.000 − 0 = 789.922.989.
- Piutang per kanal: langganan perusahaan 4.398.082.039; langganan usaha kecil dan menengah 595.022.749; lisensi perpetual 2.900.322.581; pemeliharaan dan dukungan berulang 1.289.032.258; implementasi dan kustomisasi 1.877.315.394; dukungan berbayar berbasis jam 453.451.748.
- Aset modal kerja 20.302.751.882; liabilitas modal kerja 27.057.651.919.
- Arus kas operasi 9.795.614.964; investasi -2.992.435.429; pendanaan sebelum RK -400.000.000; RK 0; kas akhir 12.000.000.000 + 6.403.179.536 = **18.403.179.536**.
- Jumlah aset 65.656.387.680 = liabilitas 41.657.651.919 + ekuitas 23.998.735.760.

### Februari 2027-02

**E8 — tenaga dan jam (K-10, K-21, K-22)**

- konsultan implementasi: jam tersedia reguler = (30,80 + 3) × 8 × 21,50 = 5.813,60; kapasitas 6.113,60; jam dibutuhkan = 3.600,00 + 80,00 + 144,00 + 254,40 + 172,80 = 4.251,20; utilisasi 0,7313
- analis bisnis: jam tersedia reguler = (12,10 + 0) × 8 × 22,00 = 2.129,60; kapasitas 2.189,60; jam dibutuhkan = 1.190,00 + 34,00 + 61,20 + 97,92 + 73,44 = 1.456,56; utilisasi 0,6840
- manajer proyek: jam tersedia reguler = (6,60 + 0) × 8 × 22,00 = 1.161,60; kapasitas 1.201,60; jam dibutuhkan = 530,00 + 14,00 + 25,20 + 41,52 + 30,24 = 640,96; utilisasi 0,5518
- Peran penentu konsultan implementasi (0,7313); faktor serap = min(1; 0,7313 ÷ 0,85) = 0,8603; porsi terserap = min(1; 6.348,72 ÷ 9.504,80) = 0,6679.
- implementasi dan kustomisasi: unit dikerjakan 36,00 (ditagih 35,00); jam orang 5.483,52; jam alat 1.512,00.
- dukungan berbayar berbasis jam: unit dikerjakan 800,00 (ditagih 800,00); jam orang 865,20; jam alat 160,00.

**E8 — pendapatan, kontrak, tagihan (K-13..K-19)**

- implementasi dan kustomisasi: kotor = 35,00 × 60.000.000 = 2.100.000.000; diskon 105.000.000; SLA = (2.100.000.000 − 105.000.000) × persen = 19.950.000; neto 1.975.050.000.
- dukungan berbayar berbasis jam: kotor = 800,00 × 450.000 = 360.000.000; diskon 0; SLA = (360.000.000 − 0) × persen = 7.200.000; neto 352.800.000.
- Kanal implementasi dan kustomisasi: aset kontrak = 1.975.050.000 × hari ÷ 28 = 846.450.000; diakui dari uang muka = min(0 + 0; 1.975.050.000) = 0; liabilitas kontrak 0; dasar tagihan = 1.975.050.000 − (846.450.000 − 982.974.194) − 0 = 2.111.574.194; dasar piutang = 2.111.574.194 × (1 − 0,20) = 1.689.259.355; dasar PPN = (2.111.574.194 + 0) × (1 − 0,20) = 1.689.259.355.
- Kanal dukungan berbayar berbasis jam: aset kontrak = 352.800.000 × hari ÷ 28 = 252.000.000; diakui dari uang muka = min(0 + 0; 352.800.000) = 0; liabilitas kontrak 0; dasar tagihan = 352.800.000 − (252.000.000 − 312.967.742) − 0 = 413.767.742; dasar piutang = 413.767.742 × (1 − 0,00) = 413.767.742; dasar PPN = (413.767.742 + 0) × (1 − 0,00) = 413.767.742.
- Penagihan ulang dinas (hanya unit ditagih) = 271.893.240 × 0,60 × (35,00 ÷ 36,00) = 158.604.390; penjualan internal = 1.975.050.000 × 0,2 = 395.010.000.

**E8 — bahan, SDM bagian E8, pool, beban pokok (K-23..K-37)**

- lisensi alat bantu proyek: pakai 38,5560; target stok = 55,6920 × 15 ÷ 28 = 29,8350; dibeli = max(0; 38,5560 + 29,8350 − 18,6561) = 49,7349 @ 2.430.000 = 120.855.736; harga rata-rata = (45.334.394 + 120.855.736) ÷ (18,6561 + 49,7349) = 2.430.000,00; saldo 72.499.050.
- Kapitalisasi pengembangan = (315.454.347 + 477.084.352) × 0,45 × 0,10 = 35.664.241; amortisasi 990.673; saldo 34.673.568.
- Pool E8 (nilai bagian dasar): upah tidak langsung 127.759.010; gaji staf penyelia 193.219.163; penyusutan peralatan layanan 179.811.798; pemeliharaan dan kalibrasi peralatan 25.175.300; kendaraan operasional 20.140.240; akreditasi dan lisensi layanan 45.315.540; utilitas operasi 15.105.180; asuransi operasi dan tanggung gugat 12.084.144; pelatihan dan sertifikasi personel 40.280.480; pemeliharaan fasilitas operasi 10.070.120.
- Bagian bertarif: pemeliharaan dan kalibrasi peralatan 5.051.172, kendaraan operasional 12.786.474, utilitas operasi 2.525.586; beban kapasitas menganggur E8 86.370.283.
- Upah langsung = 3.151.938.133 × 0,45 × 0,6679 = 947.400.019; tenaga menganggur 470.972.141.
- Beban pokok implementasi dan kustomisasi = bahan 93.691.080 + upah 818.288.876 + dinas 271.893.240 + subkon 145.009.728 + lain 40.000.000 + overhead 495.686.283 = 1.864.569.207.
- Beban pokok dukungan berbayar berbasis jam = bahan 0 + upah 129.111.143 + dinas 0 + subkon 0 + lain 0 + overhead 107.267.641 = 236.378.784.
- Beban pokok E8 = lini 2.100.947.991 + menganggur 86.370.283 + tenaga menganggur 470.972.141 + amortisasi 990.673 = 2.659.281.089.

**E10 — pelanggan dan pendapatan (K-211..K-216)**

- paket langganan perusahaan / langganan perusahaan: ditagih = 428,64 − 3,43 + 8,00 × porsi = 429,21; paket tetap 6.867.374.080; pemakaian = 429,21 × 0 = 0; diskon 343.368.704; kredit SLA = 85 × tarif × ditagih = 218.897.549; kompensasi 0; lisensi 0; pemeliharaan = 0 × 0 × porsi ÷ 12 = 0; perangkat 32.932.331; aktivasi = 1.065.000.000 ÷ umur = 17.750.000; realisasi bundel 10.356.642; kedaluwarsa 0; **neto 6.345.433.516**.
  - Prabayar: diakui = berulang 6.294.751.186 × 0,40 = 2.517.900.474; target 8.093.251.524; kas di muka 3.162.487.224; saldo 8.093.251.524. Belum ditagih = pascabayar 3.776.850.711 × hari ÷ 28 = 2.023.312.881. Tagihan terbit 3.758.060.665. Aset bundel 631.974.185; aktivasi ditangguhkan 1.167.250.000; aset komisi 3.589.222.222 (dikapitalisasi 200.000.000, amortisasi 57.444.444); komisi perpanjangan 51.436.800; pungutan 34.590.282.
- paket langganan usaha kecil dan menengah / langganan usaha kecil dan menengah: ditagih = 6.638,00 − 212,42 + 240,00 × porsi = 6.545,58; paket tetap 2.945.512.800; pemakaian = 6.545,58 × 31.000 = 202.913.104; diskon 251.874.072; kredit SLA = 0 × tarif × ditagih = 0; kompensasi 91.638.176; lisensi 0; pemeliharaan = 0 × 0 × porsi ÷ 12 = 0; perangkat 101.760.000; aktivasi = 196.000.000 ÷ umur = 6.533.333; realisasi bundel 6.796.000; kedaluwarsa 27.090.254; **neto 3.116.777.595**.
  - Prabayar: diakui = berulang 2.889.755.832 × 0,50 = 1.444.877.916; target 1.548.083.481; kas di muka 1.665.538.973; saldo 1.548.083.481. Belum ditagih = pascabayar 1.536.516.092 × hari ÷ 28 = 274.377.874. Tagihan terbit 1.626.914.073. Aset bundel 241.244.000; aktivasi ditangguhkan 249.466.667; aset komisi 632.022.222 (dikapitalisasi 72.000.000, amortisasi 19.311.111); komisi perpanjangan 0; pungutan 16.877.238.
- paket lisensi perpetual dengan pemeliharaan / lisensi perpetual: ditagih = 0,00 − 0,00 + 0,00 × porsi = 0,00; paket tetap 0; pemakaian = 0,00 × 0 = 0; diskon 0; kredit SLA = 0 × tarif × ditagih = 0; kompensasi 0; lisensi 900.000.000; pemeliharaan = 4 × 450.000.000 × porsi ÷ 12 = 30.000.000; perangkat 0; aktivasi = 0 ÷ umur = 0; realisasi bundel 0; kedaluwarsa 0; **neto 930.000.000**.
  - Prabayar: diakui = berulang 0 × 0,00 = 0; target 0; kas di muka 0; saldo 0. Belum ditagih = pascabayar 0 × hari ÷ 28 = 0. Tagihan terbit 930.000.000. Aset bundel 0; aktivasi ditangguhkan 0; aset komisi 0 (dikapitalisasi 0, amortisasi 0); komisi perpanjangan 0; pungutan 0.
- paket lisensi perpetual dengan pemeliharaan / pemeliharaan dan dukungan berulang: ditagih = 159,20 − 0,80 + 0,00 × porsi = 158,40; paket tetap 0; pemakaian = 158,40 × 0 = 0; diskon 0; kredit SLA = 0 × tarif × ditagih = 0; kompensasi 0; lisensi 0; pemeliharaan = 160 × 450.000.000 × porsi ÷ 12 = 1.200.000.000; perangkat 0; aktivasi = 0 ÷ umur = 0; realisasi bundel 0; kedaluwarsa 0; **neto 1.200.000.000**.
  - Prabayar: diakui = berulang 0 × 0,00 = 0; target 0; kas di muka 0; saldo 0. Belum ditagih = pascabayar 0 × hari ÷ 28 = 0. Tagihan terbit 1.200.000.000. Aset bundel 0; aktivasi ditangguhkan 0; aset komisi 0 (dikapitalisasi 0, amortisasi 0); komisi perpanjangan 0; pungutan 0.

**E10 — perangkat, tenaga teknologi, pool, beban pokok (K-228..K-237)**

- perangkat gerbang pelanggan: kebutuhan 8,00, terdiri atas dijual 2,40, dipasang 5,60; target 4,8214; dibeli 0,0000 @ 6.804.000; harga rata-rata 6.804.000,00; beban pokok 16.329.600; pengadaan dipasang 36.400.000; penyusutan = 2.502.516.667 ÷ umur = 52.135.764; nilai buku 2.486.780.903.
- perangkat akses pelanggan: kebutuhan 240,00, terdiri atas dijual 192,00, dipasang 48,00; target 217,1429; dibeli 265,1429 @ 250.000; harga rata-rata 250.000,00; beban pokok 48.000.000; pengadaan dipasang 12.480.000; penyusutan = 599.973.333 ÷ umur = 16.665.926; nilai buku 595.787.407.
- Tenaga teknologi = 3.151.938.133 × 0,55 = 1.733.565.973; per jam = ÷ (3.000 + 4.550) = 229.611,39; dikapitalisasi 596.989.607; beban riset 447.742.205; pool 1 688.834.162. Rilis 0; amortisasi PL = 7.000.000.000 ÷ 36 = 194.444.444.
- Utilisasi segmen: kluster server utama 6.326 ÷ 7.400 = 0,8548; kluster penyewa bersama 9.121 ÷ 10.500 = 0,8687; faktor serap = min(1; 0,8687 ÷ 0,75) = 1,0000; beban menganggur E10 0.
- Pool E10: biaya SDM operasi layanan 688.834.162; upah tidak langsung 173.499.891; gaji staf layanan 262.396.394; penyusutan fasilitas layanan 219.769.975; pusat data dan kolokasi 322.243.840; keamanan siber dan kepatuhan 161.121.920; pemeliharaan platform dan jaringan 110.771.320; asuransi layanan dan tanggung gugat 35.245.420; bertarif pusat data dan kolokasi 253.515.271, pemeliharaan platform dan jaringan 35.916.084.
- Beban pokok langsung paket langganan perusahaan = pemakaian 1.802.685.696 + dukungan 216.110.253 + overhead 1.202.367.987 + pungutan 34.590.282 + garansi 658.647 = 3.256.412.865.
- Beban pokok langsung paket langganan usaha kecil dan menengah = pemakaian 1.525.121.072 + dukungan 59.323.335 + overhead 930.298.118 + pungutan 16.877.238 + garansi 2.035.200 = 2.533.654.963.
- Beban pokok langsung paket lisensi perpetual dengan pemeliharaan = pemakaian 34.848.880 + dukungan 71.781.628 + overhead 130.648.171 + pungutan 0 + garansi 9.000.000 = 246.278.679.
- Beban pokok E10 = langsung 6.036.346.507 + perangkat 64.329.600 + pasokan 395.010.000 + amortisasi PL 194.444.444 + penyusutan perangkat 68.801.690 + menganggur 0 + provisi merugi 150.000.000 = 6.908.932.241.

**Laporan (K-100..K-103)**

- Pendapatan bersih = neto E10 11.592.211.111 + neto E8 2.327.850.000 + penagihan ulang 158.604.390 − internal 395.010.000 = **13.683.655.501**.
- Beban pokok = 6.908.932.241 + 2.659.281.089 − 395.010.000 = **9.173.203.330**; laba kotor 4.510.452.171.
- Beban penjualan = promosi 503.506.000 + SDM JUAL 708.858.837 + penyusutan JUAL 9.895.833 + kerugian piutang 14.290.064 + engine 158.192.356 = **1.394.743.090**.
- Beban umum = 14 pos 277.935.312 + SDM UMUM 735.758.912 + penyusutan UMUM 16.666.667 + imbalan 30.000.000 + prepaid 37.500.000 + alokasi 50.000.000 = **1.147.860.891**.
- Lain-lain = laba pelepasan 0 + lain 0 − provisi 80.000.000 − riset E10 447.742.205 = **-527.742.205**; laba usaha **1.440.105.985**; penyusutan total 690.381.080; EBITDA 2.130.487.065.
- Keuangan = bunga KI 115.583.333 + RK 0 + sewa 0 − bunga diterima 12.000.000 = 103.583.333; laba sebelum pajak **1.336.522.652**.
- PPh: PKP kumulatif 4.502.536.238 × 22% = 990.557.972; beban bulan ini 300.634.983; tangguhan -15.000.000; laba bersih **1.050.887.668**; OCI 0.
- PPN keluaran 1.606.509.567; dasar non-bahan 6.137.000.036; PPN masukan = (187.141.451 + 6.137.000.036 + 1.200.000.000 + 48.880.000) × 0,11 × 0,9 = 749.729.127; setoran 735.345.032; saldo PPN 856.780.439. Utang PPh = 789.922.989 + 300.634.983 − 700.000.000 − 0 = 390.557.972.
- Piutang per kanal: langganan perusahaan 4.469.407.863; langganan usaha kecil dan menengah 644.955.222; lisensi perpetual 1.659.053.571; pemeliharaan dan dukungan berulang 1.427.142.857; implementasi dan kustomisasi 3.013.518.028; dukungan berbayar berbasis jam 492.088.065.
- Aset modal kerja 20.696.798.542; liabilitas modal kerja 29.486.049.902.
- Arus kas operasi 3.760.620.071; investasi -1.881.533.848; pendanaan sebelum RK -510.000.000; RK 0; kas akhir 18.403.179.536 + 1.369.086.222 = **19.772.265.758**.
- Jumlah aset 71.970.617.140 = liabilitas 46.920.993.711 + ekuitas 25.049.623.428.

### Maret 2027-03

**E8 — tenaga dan jam (K-10, K-21, K-22)**

- konsultan implementasi: jam tersedia reguler = (30,80 + 3) × 8 × 24,50 = 6.624,80; kapasitas 6.924,80; jam dibutuhkan = 5.250,00 + 160,00 + 208,00 + 370,30 + 249,60 = 6.237,90; utilisasi 0,9416
- analis bisnis: jam tersedia reguler = (12,10 + 0) × 8 × 25,00 = 2.420,00; kapasitas 2.480,00; jam dibutuhkan = 1.700,00 + 68,00 + 88,40 + 141,44 + 106,08 = 2.103,92; utilisasi 0,8694
- manajer proyek: jam tersedia reguler = (6,60 + 0) × 8 × 25,00 = 1.320,00; kapasitas 1.360,00; jam dibutuhkan = 762,50 + 28,00 + 36,40 + 60,12 + 43,68 = 930,70; utilisasi 0,7051
- Peran penentu konsultan implementasi (0,9416); faktor serap = min(1; 0,9416 ÷ 0,85) = 1,0000; porsi terserap = min(1; 9.272,51 ÷ 10.764,80) = 0,8614.
- implementasi dan kustomisasi: unit dikerjakan 52,00 (ditagih 50,00); jam orang 7.920,64; jam alat 2.184,00.
- dukungan berbayar berbasis jam: unit dikerjakan 1.250,00 (ditagih 1.250,00); jam orang 1.351,88; jam alat 250,00.

**E8 — pendapatan, kontrak, tagihan (K-13..K-19)**

- implementasi dan kustomisasi: kotor = 50,00 × 60.000.000 = 3.000.000.000; diskon 150.000.000; SLA = (3.000.000.000 − 150.000.000) × persen = 28.500.000; neto 2.821.500.000.
- dukungan berbayar berbasis jam: kotor = 1.250,00 × 450.000 = 562.500.000; diskon 0; SLA = (562.500.000 − 0) × persen = 11.250.000; neto 551.250.000.
- Kanal implementasi dan kustomisasi: aset kontrak = 2.821.500.000 × hari ÷ 31 = 1.092.193.548; diakui dari uang muka = min(0 + 450.000.000; 2.821.500.000) = 450.000.000; liabilitas kontrak 0; dasar tagihan = 2.821.500.000 − (1.092.193.548 − 846.450.000) − 450.000.000 = 2.125.756.452; dasar piutang = 2.125.756.452 × (1 − 0,20) = 1.700.605.161; dasar PPN = (2.125.756.452 + 450.000.000) × (1 − 0,20) = 2.060.605.161.
- Kanal dukungan berbayar berbasis jam: aset kontrak = 551.250.000 × hari ÷ 31 = 355.645.161; diakui dari uang muka = min(0 + 0; 551.250.000) = 0; liabilitas kontrak 0; dasar tagihan = 551.250.000 − (355.645.161 − 252.000.000) − 0 = 447.604.839; dasar piutang = 447.604.839 × (1 − 0,00) = 447.604.839; dasar PPN = (447.604.839 + 0) × (1 − 0,00) = 447.604.839.
- Penagihan ulang dinas (hanya unit ditagih) = 394.698.353 × 0,60 × (50,00 ÷ 52,00) = 227.710.588; penjualan internal = 2.821.500.000 × 0,2 = 564.300.000.

**E8 — bahan, SDM bagian E8, pool, beban pokok (K-23..K-37)**

- lisensi alat bantu proyek: pakai 55,6920; target stok = 55,6920 × 15 ÷ 31 = 26,9477; dibeli = max(0; 55,6920 + 26,9477 − 29,8350) = 52,8047 @ 2.511.000 = 132.592.707; harga rata-rata = (72.499.050 + 132.592.707) ÷ (29,8350 + 52,8047) = 2.481.756,99; saldo 66.877.747.
- Kapitalisasi pengembangan = (315.454.347 + 477.084.352) × 0,45 × 0,10 = 35.664.241; amortisasi 1.981.347; saldo 68.356.463.
- Pool E8 (nilai bagian dasar): upah tidak langsung 127.759.010; gaji staf penyelia 193.219.163; penyusutan peralatan layanan 204.561.798; pemeliharaan dan kalibrasi peralatan 25.301.176; kendaraan operasional 20.240.941; akreditasi dan lisensi layanan 45.542.118; utilitas operasi 15.180.706; asuransi operasi dan tanggung gugat 12.144.565; pelatihan dan sertifikasi personel 40.481.882; pemeliharaan fasilitas operasi 10.120.471.
- Bagian bertarif: pemeliharaan dan kalibrasi peralatan 7.389.968, kendaraan operasional 18.768.443, utilitas operasi 3.941.316; beban kapasitas menganggur E8 0.
- Upah langsung = 3.162.421.333 × 0,45 × 0,8614 = 1.225.811.874; tenaga menganggur 197.277.726.
- Beban pokok implementasi dan kustomisasi = bahan 138.214.010 + upah 1.047.096.129 + dinas 394.698.353 + subkon 210.505.788 + lain 0 + overhead 591.678.963 = 2.382.193.244.
- Beban pokok dukungan berbayar berbasis jam = bahan 0 + upah 178.715.745 + dinas 0 + subkon 0 + lain 0 + overhead 132.972.594 = 311.688.339.
- Beban pokok E8 = lini 2.693.881.583 + menganggur 0 + tenaga menganggur 197.277.726 + amortisasi 1.981.347 = 2.893.140.655.

**E10 — pelanggan dan pendapatan (K-211..K-216)**

- paket langganan perusahaan / langganan perusahaan: ditagih = 433,21 − 3,47 + 15,00 × porsi = 437,25; paket tetap 7.214.545.684; pemakaian = 437,25 × 0 = 0; diskon 360.727.284; kredit SLA = 0 × tarif × ditagih = 0; kompensasi 0; lisensi 0; pemeliharaan = 0 × 0 × porsi ÷ 12 = 0; perangkat 61.748.120; aktivasi = 1.167.250.000 ÷ umur = 19.454.167; realisasi bundel 10.532.903; kedaluwarsa 0; **neto 6.924.487.784**.
  - Prabayar: diakui = berulang 6.843.285.497 × 0,40 = 2.737.314.199; target 7.947.041.222; kas di muka 2.591.103.896; saldo 7.947.041.222. Belum ditagih = pascabayar 4.105.971.298 × hari ÷ 31 = 1.986.760.305. Tagihan terbit 4.400.556.777. Aset bundel 660.689.403; aktivasi ditangguhkan 1.372.795.833; aset komisi 3.904.401.852 (dikapitalisasi 375.000.000, amortisasi 59.820.370); komisi perpanjangan 51.985.306; pungutan 36.478.740.
- paket langganan usaha kecil dan menengah / langganan usaha kecil dan menengah: ditagih = 6.665,58 − 173,31 + 380,00 × porsi = 6.682,28; paket tetap 3.007.025.467; pemakaian = 6.682,28 × 31.000 = 207.150.643; diskon 385.701.133; kredit SLA = 0 × tarif × ditagih = 0; kompensasi 93.551.903; lisensi 0; pemeliharaan = 0 × 0 × porsi ÷ 12 = 0; perangkat 161.120.000; aktivasi = 249.466.667 ÷ umur = 8.315.556; realisasi bundel 8.041.467; kedaluwarsa 30.961.670; **neto 3.114.382.639**.
  - Prabayar: diakui = berulang 2.820.433.511 × 0,50 = 1.410.216.755; target 1.364.725.892; kas di muka 1.257.820.836; saldo 1.364.725.892. Belum ditagih = pascabayar 1.503.768.659 × hari ÷ 31 = 242.543.332. Tagihan terbit 1.729.844.667. Aset bundel 303.122.533; aktivasi ditangguhkan 336.151.111; aset komisi 724.954.815 (dikapitalisasi 114.000.000, amortisasi 21.067.407); komisi perpanjangan 0; pungutan 17.540.626.
- paket lisensi perpetual dengan pemeliharaan / lisensi perpetual: ditagih = 0,00 − 0,00 + 0,00 × porsi = 0,00; paket tetap 0; pemakaian = 0,00 × 0 = 0; diskon 0; kredit SLA = 0 × tarif × ditagih = 0; kompensasi 0; lisensi 2.250.000.000; pemeliharaan = 6 × 450.000.000 × porsi ÷ 12 = 45.000.000; perangkat 0; aktivasi = 0 ÷ umur = 0; realisasi bundel 0; kedaluwarsa 0; **neto 2.295.000.000**.
  - Prabayar: diakui = berulang 0 × 0,00 = 0; target 0; kas di muka 0; saldo 0. Belum ditagih = pascabayar 0 × hari ÷ 31 = 0. Tagihan terbit 2.295.000.000. Aset bundel 0; aktivasi ditangguhkan 0; aset komisi 0 (dikapitalisasi 0, amortisasi 0); komisi perpanjangan 0; pungutan 0.
- paket lisensi perpetual dengan pemeliharaan / pemeliharaan dan dukungan berulang: ditagih = 158,40 − 0,79 + 0,00 × porsi = 157,61; paket tetap 0; pemakaian = 157,61 × 0 = 0; diskon 0; kredit SLA = 0 × tarif × ditagih = 0; kompensasi 0; lisensi 0; pemeliharaan = 160 × 450.000.000 × porsi ÷ 12 = 1.200.000.000; perangkat 0; aktivasi = 0 ÷ umur = 0; realisasi bundel 0; kedaluwarsa 0; **neto 1.200.000.000**.
  - Prabayar: diakui = berulang 0 × 0,00 = 0; target 0; kas di muka 0; saldo 0. Belum ditagih = pascabayar 0 × hari ÷ 31 = 0. Tagihan terbit 1.200.000.000. Aset bundel 0; aktivasi ditangguhkan 0; aset komisi 0 (dikapitalisasi 0, amortisasi 0); komisi perpanjangan 0; pungutan 0.

**E10 — perangkat, tenaga teknologi, pool, beban pokok (K-228..K-237)**

- perangkat gerbang pelanggan: kebutuhan 15,00, terdiri atas dijual 4,50, dipasang 10,50; target 4,3548; dibeli 0,0000 @ 6.642.000; harga rata-rata 6.804.000,00; beban pokok 30.618.000; pengadaan dipasang 68.250.000; penyusutan = 2.486.780.903 ÷ umur = 51.807.935; nilai buku 2.503.222.967.
- perangkat akses pelanggan: kebutuhan 380,00, terdiri atas dijual 304,00, dipasang 76,00; target 196,1290; dibeli 282,9862 @ 250.000; harga rata-rata 250.000,00; beban pokok 76.000.000; pengadaan dipasang 19.760.000; penyusutan = 595.787.407 ÷ umur = 16.549.650; nilai buku 598.997.757.
- Tenaga teknologi = 3.162.421.333 × 0,55 = 1.739.331.733; per jam = ÷ (3.300 + 4.400) = 225.887,24; dikapitalisasi 496.951.924; beban riset 496.951.924; pool 1 745.427.886. Rilis 2.469.082.175; amortisasi PL = 6.805.555.556 ÷ 36 = 189.043.210.
- Utilisasi segmen: kluster server utama 6.437 ÷ 10.000 = 0,6437; kluster penyewa bersama 9.306 ÷ 14.000 = 0,6647; faktor serap = min(1; 0,6647 ÷ 0,75) = 0,8863; beban menganggur E10 197.278.550.
- Pool E10: biaya SDM operasi layanan 745.427.886; upah tidak langsung 173.499.891; gaji staf layanan 262.396.394; penyusutan fasilitas layanan 250.019.975; pusat data dan kolokasi 323.855.059; keamanan siber dan kepatuhan 161.927.530; pemeliharaan platform dan jaringan 111.325.177; asuransi layanan dan tanggung gugat 35.421.647; bertarif pusat data dan kolokasi 281.602.094, pemeliharaan platform dan jaringan 36.824.020.
- Beban pokok langsung paket langganan perusahaan = pemakaian 1.792.705.291 + dukungan 221.256.356 + overhead 1.162.053.771 + pungutan 36.478.740 + garansi 1.234.962 = 3.213.729.120.
- Beban pokok langsung paket langganan usaha kecil dan menengah = pemakaian 1.523.559.570 + dukungan 60.865.026 + overhead 897.023.377 + pungutan 17.540.626 + garansi 3.222.400 = 2.502.210.999.
- Beban pokok langsung paket lisensi perpetual dengan pemeliharaan = pemakaian 33.098.516 + dukungan 71.779.833 + overhead 125.943.974 + pungutan 0 + garansi 22.500.000 = 253.322.323.
- Beban pokok E10 = langsung 5.969.262.443 + perangkat 106.618.000 + pasokan 564.300.000 + amortisasi PL 189.043.210 + penyusutan perangkat 68.357.586 + menganggur 197.278.550 + provisi merugi 0 = 7.094.859.788.

**Laporan (K-100..K-103)**

- Pendapatan bersih = neto E10 13.533.870.423 + neto E8 3.372.750.000 + penagihan ulang 227.710.588 − internal 564.300.000 = **16.570.031.011**.
- Beban pokok = 7.094.859.788 + 2.893.140.655 − 564.300.000 = **9.423.700.444**; laba kotor 7.146.330.568.
- Beban penjualan = promosi 759.035.295 + SDM JUAL 708.858.837 + penyusutan JUAL 0 + kerugian piutang 15.237.387 + engine 172.873.083 = **1.656.004.602**.
- Beban umum = 14 pos 279.324.989 + SDM UMUM 735.758.912 + penyusutan UMUM 16.666.667 + imbalan 30.000.000 + prepaid 37.500.000 + alokasi 50.000.000 = **1.149.250.567**.
- Lain-lain = laba pelepasan 69.791.667 + lain 15.000.000 − provisi 0 − riset E10 496.951.924 = **-412.160.257**; laba usaha **3.928.915.141**; penyusutan total 730.630.581; EBITDA 4.659.545.722.
- Keuangan = bunga KI 112.416.667 + RK 0 + sewa 32.349.438 − bunga diterima 12.000.000 = 132.766.105; laba sebelum pajak **3.796.149.036**.
- PPh: PKP kumulatif 8.328.685.274 × 22% = 1.832.310.760; beban bulan ini 841.752.788; tangguhan -10.000.000; laba bersih **2.964.396.248**; OCI -15.000.000.
- PPN keluaran 1.783.127.144; dasar non-bahan 6.588.881.436; PPN masukan = (203.339.251 + 6.588.881.436 + 0 + 88.010.000) × 0,11 × 0,9 = 681.142.838; setoran 856.780.439; saldo PPN 1.101.984.306. Utang PPh = 390.557.972 + 841.752.788 − 700.000.000 − 800.000.000 = -267.689.240.
- Piutang per kanal: langganan perusahaan 4.727.049.699; langganan usaha kecil dan menengah 619.395.994; lisensi perpetual 3.697.911.290; pemeliharaan dan dukungan berulang 1.289.032.258; implementasi dan kustomisasi 2.740.168.639; dukungan berbayar berbasis jam 480.814.230.
- Aset modal kerja 23.260.699.787; liabilitas modal kerja 25.451.596.151.
- Arus kas operasi -2.998.119.832; investasi -20.626.165; pendanaan sebelum RK -6.477.650.562; RK 0; kas akhir 19.772.265.758 + -9.496.396.560 = **10.275.869.198**.
- Jumlah aset 64.407.909.075 = liabilitas 42.408.889.398 + ekuitas 21.999.019.677.

## 4. Pemeriksaan

338 identitas (neraca seimbang, kas, mutasi stok dan saldo bahan/perangkat, liabilitas kontrak, pelanggan, saldo prabayar, mutasi PPN, PPh, saldo laba, dasar PPN E8 dari dua sisi, isi tagihan K-222, aset pengembangan, PL, provisi, kontrol pool E8/E10, upah, jam, porsi bersama, pasokan = internal) bernilai nol: ya. Neraca saldo yang disusun dari baris `AKUN:` berjumlah nol tiap bulan (lihat `tulis.py`).
