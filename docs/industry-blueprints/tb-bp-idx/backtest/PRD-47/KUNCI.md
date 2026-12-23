# KUNCI PRD-47: plant beton siap pakai dan precast dengan kontrak pasang sendiri (data rekaan)

Dihitung tangan oleh penyusun kunci dari `KEBIJAKAN.md` dan `masukan/` apa adanya, dengan skrip sendiri (`/home/claude/skenario_prd47/kunci/hitung.py`, `tulis.py`, `kunci_md.py`), pecahan presisi penuh. Pembulatan ke rupiah penuh hanya di `kunci.csv`; `kunci_rinci.csv` enam desimal. Angka di dokumen ini dibulatkan untuk dibaca.

## 1. Cerita bisnis

Sebuah perusahaan rekaan mengoperasikan satu plant yang membuat beton siap pakai (mutu rendah dan mutu tinggi, dijual per m3 lewat truk mixer) dan elemen precast (struktur serta pelat dan dinding, per unit). Precast dijual putus ke pelanggan, dan juga dipasang sendiri oleh perusahaan lewat dua kontrak pasang: kontrak gedung untuk pemilik swasta (nilai langsung Rp19,5 M, ditandatangani Juni 2026, serah terima Maret 2027) dan kontrak infrastruktur untuk pemilik pemerintah (nilai dari RAB, ditandatangani Februari 2027; nilai kontraknya terkunci pada nilai Februari, jadi Maret tidak dihitung ulang dari RAP Maret). Semua elemen yang dipasang kontrak dipasok plant pada biaya per unit plant dan dieliminasi. Biaya SDM pabrik dan penyusutan bertujuan PABRIK dibagi 70% plant dan 30% kontrak. Horizon: Januari sampai Maret 2027, semua bulan BP.

## 2. Angka masukan dalam bahasa biasa

- Hari kalender 31/28/31; hari kerja 25/23/25.
- Inflasi per bulan 0,4% / 0,3% / 0,5%; indeks inflasi 1,004000 / 1,007012 / 1,012047. Kenaikan upah 6% di Januari, indeks upah 1,06 / 1,06 / 1,06. Skenario kosong.
- Permintaan beton siap pakai (m3): mutu rendah 3.200/2.750/3.450 dengan 1% tertolak; mutu tinggi 2.400/2.050/2.650 dengan 1,5% tertolak. Precast dijual putus: struktur 140/120/175, pelat dan dinding 320/280/410. Harga 1.150.000; 1.450.000; 6.800.000; 2.950.000.
- Kontrak gedung: rencana 1.200 ereksi struktur, 2.400 ereksi pelat dan dinding, 3.600 sambungan; porsi pasang bulanan 8/8/9%, 10%, 11/12/12%; VO 40 unit pelat dan dinding di Februari (80% sah). Kontrak infrastruktur: rencana 900/1.600/2.500, porsi pasang Februari 5/3/2% dan Maret 8/6/5%.
- Saldo pembuka 31 Des 2026: kas 6 M, piutang 11,9 M, persediaan plant 4,32 M, aset kontrak gedung 1,13 M, retensi 663 juta, uang muka kontrak 624 juta, utang bank 10 M (kredit investasi 8 M, rekening koran 2 M), modal 8 M, saldo laba 1,9881 M.

## 3. Langkah hitung per bulan

### 2027-01

**Kontrak, volume (K-113, K-120).** Volume terpasang = rencana × porsi bulan + VO:
- kontrak precast gedung: ereksi struktur 1.200 × 8% + VO 0 = 96,00; ereksi pelat dan dinding 2.400 × 10% + VO 0 = 240,00; sambungan dan grouting 3.600 × 11% + VO 0 = 396,00
- kontrak precast infrastruktur: ereksi struktur 900 × 0% + VO 0 = 0,00; ereksi pelat dan dinding 1.600 × 0% + VO 0 = 0,00; sambungan dan grouting 2.500 × 0% + VO 0 = 0,00
- Pemakaian elemen struktur 96,00, elemen pelat dan dinding 240,00, grout (× 35 × 1,03) 14.275,80 satuan.

**Plant, volume jual dan produksi (K-10, K-23).**
- beton siap pakai mutu rendah: jual 3.168,00 + 0,00 + 0,00 = 3.168,00; target stok 0,0000; dihapus 0,00 × 0,0% = 0,0000; produksi = 3.168,00 + 0,0000 + 0,0000 − 0,0000 = 3.168,0000; input produksi (÷ faktor hilir 0,988000) = 3.206,4777.
- beton siap pakai mutu tinggi: jual 2.364,00 + 0,00 + 0,00 = 2.364,00; target stok 0,0000; dihapus 0,00 × 0,0% = 0,0000; produksi = 2.364,00 + 0,0000 + 0,0000 − 0,0000 = 2.364,0000; input produksi (÷ faktor hilir 0,985000) = 2.400,0000.
- precast struktur: jual 0,00 + 140,00 + 96,00 = 236,00; target stok 168,3871; dihapus 180,00 × 0,3% = 0,5400; produksi = 236,00 + 168,3871 + 0,5400 − 180,0000 = 224,9271; input produksi (÷ faktor hilir 0,965349) = 233,0008.
- precast pelat dan dinding: jual 0,00 + 320,00 + 240,00 = 560,00; target stok 294,1935; dihapus 300,00 × 0,4% = 1,2000; produksi = 560,00 + 294,1935 + 1,2000 − 300,0000 = 555,3935; input produksi (÷ faktor hilir 0,958484) = 579,4503.

**Kapasitas (K-20, K-22, K-22a, K-31).** batching: jam mesin 128,39 ÷ tersedia 360,00 = 35,66%; pencetakan precast: jam mesin 468,10 ÷ tersedia 704,00 = 66,49%; curing dan finishing: jam mesin 282,24 ÷ tersedia 570,00 = 49,52%. Utilisasi penentu 66,49% (pencetakan precast); faktor serap = min(1; 0,664916 ÷ 0,75) = 0,886555. Shift tambahan pencetakan: 0 shift, biaya 0.

**Bahan plant (K-25..K-27).**
- semen: pakai 2.329,8861; target 492,5493; beli = 2.329,8861 + 492,5493 − 480,0000 = 2.342,4354 × 1.300.000 = 3.045.165.983; harga rata = (619.200.000 + 3.045.165.983) ÷ (480,0000 + 2.342,4354) = 1.298.299,3410; saldo akhir 639.476.370.
- agregat: pakai 12.143,0111; target 3.623,3831; beli = 12.143,0111 + 3.623,3831 − 3.500,0000 = 12.266,3942 × 245.000 = 3.005.266.577; harga rata = (857.500.000 + 3.005.266.577) ÷ (3.500,0000 + 12.266,3942) = 245.000,0000; saldo akhir 887.728.848.
- admixture dan air: pakai 19.340,8043; target 11.795,9376; beli = 19.340,8043 + 11.795,9376 − 12.000,0000 = 19.136,7419 × 26.000 = 497.555.290; harga rata = (312.000.000 + 497.555.290) ÷ (12.000,0000 + 19.136,7419) = 26.000,0000; saldo akhir 306.694.377.
- besi tulangan: pakai 77.857,7706; target 89.531,9126; beli = 77.857,7706 + 89.531,9126 − 70.000,0000 = 97.389,6833 × 13.500 = 1.314.760.724; harga rata = (938.000.000 + 1.314.760.724) ÷ (70.000,0000 + 97.389,6833) = 13.458,1814; saldo akhir 1.204.936.723.

**SDM (K-51..K-58).** LANGSUNG: gaji 252.333.000 + upah harian (plant 108.138.503 + shift 0 + kontrak 41.689.800) + THR 18.285.000 + bonus 9.142.500 + BPJS 25.759.908 = 455.348.711. TIDAK_LANGSUNG 123.796.128; STAF_PABRIK 146.999.952; JUAL 87.111.083; UMUM 146.251.152.
Penyusutan PABRIK (aset + hak guna) = 97.500.000.

**Pool plant (K-29..K-32).** SDM tidak langsung plant 86.657.290; staf plant 102.899.966; penyusutan plant 68.250.000; listrik plant umum 45.180.000 + gerak 22.056.203; air dan utilitas plant 12.048.000 + gerak 5.293.489; pemeliharaan mesin plant 30.120.000 + gerak 17.644.962; pemeliharaan bangunan plant 8.032.000; rumah tangga plant 6.024.000; mutu dan laboratorium 15.060.000; asuransi plant 9.036.000. Beban kapasitas menganggur plant = Σ tetap × (1 − 0,886555) = 35.880.103.
Upah langsung plant: LANGSUNG × 0,7 = 318.744.098; sisa sesudah upah harian dan shift plant = 210.605.595, dibagi menurut jam orang (1.976,95 jam).

**Biaya produk plant (K-33..K-35).**
- beton siap pakai mutu rendah: bahan 2.952.251.185 + upah 37.112.278 + energi 39.599.366 + overhead 30.602.653 = 3.059.565.482; WIP 0 → 0; selesai 3.059.565.482; biaya per unit = (0 + 3.059.565.482) ÷ (0,0000 + 3.168,0000) = 965.771,9325; beban pokok 3.059.565.482; afkir 0; saldo akhir 0.
- beton siap pakai mutu tinggi: bahan 2.653.436.593 + upah 27.716.921 + energi 30.237.829 + overhead 23.091.611 = 2.734.482.955; WIP 0 → 0; selesai 2.734.482.955; biaya per unit = (0 + 2.734.482.955) ÷ (0,0000 + 2.364,0000) = 1.156.718,6779; beban pokok 2.734.482.955; afkir 0; saldo akhir 0.
- precast struktur: bahan 971.245.987 + upah 110.474.397 + energi 20.395.736 + overhead 149.565.863 = 1.251.681.983; WIP 25.000.000 → 80.753.676; selesai 1.195.928.307; biaya per unit = (918.000.000 + 1.195.928.307) ÷ (180,0000 + 224,9271) = 5.220.515,8004; beban pokok 1.232.041.729; afkir 2.819.079; saldo akhir 879.067.499.
- precast pelat dan dinding: bahan 973.678.492 + upah 143.440.502 + energi 25.357.778 + overhead 189.161.680 = 1.331.638.452; WIP 20.000.000 → 85.912.158; selesai 1.265.726.294; biaya per unit = (630.000.000 + 1.265.726.294) ÷ (300,0000 + 555,3935) = 2.216.203,6378; beban pokok 1.241.074.037; afkir 2.659.444; saldo akhir 651.992.812.
Beban pokok plant = 8.267.164.203 + idle 35.880.103 + afkir 5.478.523 = 8.308.522.828.

**Pendapatan plant (K-10a..K-16).** Neto per kanal: penjualan ready mix 6.876.009.000; penjualan precast putus 1.873.312.000; pasokan ke kontrak precast 1.033.058.390. Penjualan internal (kanal pasokan pada harga transfer = biaya per unit) = 1.033.058.390. Biaya kirim = 5.532,00 × 95.000 + 460,00 × 180.000 = 608.340.000.

**Kontrak (K-110..K-137).**
- kontrak precast gedung: RAP = Σ rencana × biaya langsung anggaran/satuan (6.270.515,80, 2.686.203,64, 372.500,00) + overhead = 16.712.507.691; nilai awal 19.500.000.000; VO sah 0; nilai efektif 19.500.000.000; nilai terpasang bulan ini 1.394.168.390, kumulatif 12.694.168.390 ÷ anggaran termasuk VO 15.312.507.691 = progres 82,90%.
  Biaya = material 1.144.283.761 + upah 136.604.613 + subkon dan sewa 55.464.000 + overhead lapangan 172.393.540 + mobilisasi 0 = 1.508.745.914; biaya kumulatif 13.908.745.914; EAC = 13.908.745.914 + sisa langsung 2.670.706.087 + sisa overhead 239.390.902 = 16.818.842.903; POC = 82,6974%; pendapatan kumulatif 16.125.993.143; pendapatan bulan ini 1.735.993.143.
  Termin bruto 1.950.000.000; uang muka diterima 0; pelunasan uang muka 195.000.000; retensi ditahan 97.500.000, ditagih 0; dasar piutang 1.657.500.000; dasar PPN 1.755.000.000; aset kontrak 915.993.143, liabilitas kontrak 0; beban pemeliharaan 17.359.931.
- kontrak precast infrastruktur: RAP = Σ rencana × biaya langsung anggaran/satuan (6.490.515,80, 2.736.203,64, 387.500,00) + overhead = 12.488.140.041; nilai awal 14.230.671.209; VO sah 0; nilai efektif 14.230.671.209; nilai terpasang bulan ini 0, kumulatif 0 ÷ anggaran termasuk VO 11.188.140.041 = progres 0,00%.
  Biaya = material 0 + upah 0 + subkon dan sewa 0 + overhead lapangan 0 + mobilisasi 0 = 0; biaya kumulatif 0; EAC = 0 + sisa langsung 11.188.140.041 + sisa overhead 1.300.000.000 = 12.488.140.041; POC = 0,0000%; pendapatan kumulatif 0; pendapatan bulan ini 0.
  Termin bruto 0; uang muka diterima 0; pelunasan uang muka 0; retensi ditahan 0, ditagih 0; dasar piutang 0; dasar PPN 0; aset kontrak 0, liabilitas kontrak 0; beban pemeliharaan 0.
- Utilisasi sumber daya penentu 45,30%; faktor serap kontrak 0,755000; beban kapasitas menganggur kontrak 40.574.737; beban material usang 1.310.133. Beban pokok kontrak = 1.567.990.716. Tender dan jaminan: pemilik swasta 15.500.000; pemilik pemerintah 2.000.000.

**Lapis umum (F..N).**
- Pendapatan bersih = plant 9.782.379.390 + kontrak 1.735.993.143 − internal 1.033.058.390 = 10.485.314.143.
- Beban pokok = plant 8.308.522.828 + kontrak 1.567.990.716 − internal 1.033.058.390 = 8.843.455.154.
- Beban penjualan = komisi 18.733.120 + promosi 20.080.000 + listing 5.000.000 + SDM JUAL 87.111.083 + penyusutan JUAL 2.000.000 + kerugian piutang 4.281.721 + beban engine 625.840.000 = 763.045.923.
- Beban umum = beban tunai 86.344.000 + SDM UMUM 146.251.152 + penyusutan UMUM 1.000.000 + imbalan 15.000.000 + amortisasi dibayar di muka 7.000.000 + jasa manajemen 15.000.000 = 270.595.152.
- Lain-lain -5.000.000; laba usaha 603.217.914; beban keuangan = 66.666.667 + 20.000.000 + sewa 0 − 2.000.000 = 84.666.667; laba sebelum pajak 518.551.247; PPh tahun berjalan = max(0; 528.551.247) × 22% = 116.281.274, beban bulan ini 116.281.274; pajak tangguhan 0; laba bersih 402.269.973.
- PPN: keluaran 1.155.475.310; masukan = (pembelian bersih 8.079.544.579 + non-bahan 1.125.828.817 + capex 900.000.000) × 11% × 0,9 = 1.000.431.966; setor 420.000.000; saldo 420.000.000 → 155.043.344. Utang PPh 150.000.000 → 146.281.274.
- Arus kas operasi 444.467.352; investasi -900.000.000; pendanaan sebelum revolver 800.000.000; kas sebelum revolver 6.344.467.352; revolver -2.000.000.000; kas akhir 6.000.000.000 + -1.655.532.648 = 4.344.467.352 (metode langsung: 4.344.467.352).
- Neraca: aset 31.295.527.548 = liabilitas 20.905.157.575 + ekuitas 10.390.369.973.

### 2027-02

**Kontrak, volume (K-113, K-120).** Volume terpasang = rencana × porsi bulan + VO:
- kontrak precast gedung: ereksi struktur 1.200 × 8% + VO 0 = 96,00; ereksi pelat dan dinding 2.400 × 10% + VO 40 = 280,00; sambungan dan grouting 3.600 × 12% + VO 0 = 432,00
- kontrak precast infrastruktur: ereksi struktur 900 × 5% + VO 0 = 45,00; ereksi pelat dan dinding 1.600 × 3% + VO 0 = 48,00; sambungan dan grouting 2.500 × 2% + VO 0 = 50,00
- Pemakaian elemen struktur 141,00, elemen pelat dan dinding 328,00, grout (× 35 × 1,03) 17.376,10 satuan.

**Plant, volume jual dan produksi (K-10, K-23).**
- beton siap pakai mutu rendah: jual 2.722,50 + 0,00 + 0,00 = 2.722,50; target stok 0,0000; dihapus 0,00 × 0,0% = 0,0000; produksi = 2.722,50 + 0,0000 + 0,0000 − 0,0000 = 2.722,5000; input produksi (÷ faktor hilir 0,988000) = 2.755,5668.
- beton siap pakai mutu tinggi: jual 2.019,25 + 0,00 + 0,00 = 2.019,25; target stok 0,0000; dihapus 0,00 × 0,0% = 0,0000; produksi = 2.019,25 + 0,0000 + 0,0000 − 0,0000 = 2.019,2500; input produksi (÷ faktor hilir 0,985000) = 2.050,0000.
- precast struktur: jual 0,00 + 120,00 + 141,00 = 261,00; target stok 253,5714; dihapus 168,39 × 0,3% = 0,5052; produksi = 261,00 + 253,5714 + 0,5052 − 168,3871 = 346,6895; input produksi (÷ faktor hilir 0,965349) = 359,1338.
- precast pelat dan dinding: jual 0,00 + 280,00 + 328,00 = 608,00; target stok 399,6429; dihapus 294,19 × 0,4% = 1,1768; produksi = 608,00 + 399,6429 + 1,1768 − 294,1935 = 714,6261; input produksi (÷ faktor hilir 0,958484) = 745,5800.

**Kapasitas (K-20, K-22, K-22a, K-31).** batching: jam mesin 118,81 ÷ tersedia 331,20 = 35,87%; pencetakan precast: jam mesin 655,44 ÷ tersedia 647,68 = 101,20%; curing dan finishing: jam mesin 392,09 ÷ tersedia 524,40 = 74,77%. Utilisasi penentu 101,20% (pencetakan precast); faktor serap = min(1; 1,011978 ÷ 0,75) = 1,000000. Shift tambahan pencetakan: 1 shift, biaya 47.700.000.

**Bahan plant (K-25..K-27).**
- semen: pakai 2.181,2895; target 658,9742; beli = 2.181,2895 + 658,9742 − 492,5493 = 2.347,7145 × 1.300.000 = 3.052.028.833; harga rata = (639.476.370 + 3.052.028.833) ÷ (492,5493 + 2.347,7145) = 1.299.705,0773; saldo akhir 856.472.103.
- agregat: pakai 11.232,4875; target 4.871,0257; beli = 11.232,4875 + 4.871,0257 − 3.623,3831 = 12.480,1301 × 245.000 = 3.057.631.874; harga rata = (887.728.848 + 3.057.631.874) ÷ (3.623,3831 + 12.480,1301) = 245.000,0000; saldo akhir 1.193.401.294.
- admixture dan air: pakai 18.283,7033; target 15.721,0270; beli = 18.283,7033 + 15.721,0270 − 11.795,9376 = 22.208,7927 × 26.000 = 577.428.610; harga rata = (306.694.377 + 577.428.610) ÷ (11.795,9376 + 22.208,7927) = 26.000,0000; saldo akhir 408.746.702.
- besi tulangan: pakai 111.019,5717; target 96.187,3269; beli = 111.019,5717 + 96.187,3269 − 89.531,9126 = 117.674,9859 × 13.800 = 1.623.914.806; harga rata = (1.204.936.723 + 1.623.914.806) ÷ (89.531,9126 + 117.674,9859) = 13.652,3038; saldo akhir 1.313.178.608.

**SDM (K-51..K-58).** LANGSUNG: gaji 252.333.000 + upah harian (plant 124.920.585 + shift 47.700.000 + kontrak 54.444.780) + THR 18.285.000 + bonus 9.142.500 + BPJS 25.759.908 = 532.585.773. TIDAK_LANGSUNG 123.796.128; STAF_PABRIK 146.999.952; JUAL 87.111.083; UMUM 146.251.152.
Penyusutan PABRIK (aset + hak guna) = 138.382.276.

**Pool plant (K-29..K-32).** SDM tidak langsung plant 86.657.290; staf plant 102.899.966; penyusutan plant 96.867.593; listrik plant umum 45.315.540 + gerak 29.362.955; air dan utilitas plant 12.084.144 + gerak 7.047.109; pemeliharaan mesin plant 30.210.360 + gerak 23.490.364; pemeliharaan bangunan plant 8.056.096; rumah tangga plant 6.042.072; mutu dan laboratorium 15.105.180; asuransi plant 9.063.108. Beban kapasitas menganggur plant = Σ tetap × (1 − 1,000000) = 0.
Upah langsung plant: LANGSUNG × 0,7 = 372.810.041; sisa sesudah upah harian dan shift plant = 200.189.456, dibagi menurut jam orang (2.679,90 jam).

**Biaya produk plant (K-33..K-35).**
- beton siap pakai mutu rendah: bahan 2.538.264.563 + upah 29.262.046 + energi 34.132.798 + overhead 26.003.439 = 2.627.662.846; WIP 0 → 0; selesai 2.627.662.846; biaya per unit = (0 + 2.627.662.846) ÷ (0,0000 + 2.722,5000) = 965.165,4164; beban pokok 2.627.662.846; afkir 0; saldo akhir 0.
- beton siap pakai mutu tinggi: bahan 2.267.699.532 + upah 21.717.306 + energi 25.905.630 + overhead 19.561.639 = 2.334.884.107; WIP 0 → 0; selesai 2.334.884.107; biaya per unit = (0 + 2.334.884.107) ÷ (0,0000 + 2.019,2500) = 1.156.312,5453; beban pokok 2.334.884.107; afkir 0; saldo akhir 0.
- precast struktur: bahan 1.510.090.382 + upah 153.530.050 + energi 31.531.107 + overhead 206.651.781 = 1.901.803.320; WIP 80.753.676 → 135.843.094; selesai 1.846.713.902; biaya per unit = (879.067.499 + 1.846.713.902) ÷ (168,3871 + 346,6895) = 5.291.992,4050; beban pokok 1.381.210.018; afkir 2.673.310; saldo akhir 1.341.898.074.
- precast pelat dan dinding: bahan 1.261.987.255 + upah 168.300.639 + energi 32.725.791 + overhead 219.984.919 = 1.682.998.604; WIP 85.912.158 → 120.214.186; selesai 1.648.696.576; biaya per unit = (651.992.812 + 1.648.696.576) ÷ (294,1935 + 714,6261) = 2.280.575,5527; beban pokok 1.386.589.936; afkir 2.683.722; saldo akhir 911.415.730.
Beban pokok plant = 7.730.346.907 + idle 0 + afkir 5.357.032 = 7.735.703.939.

**Pendapatan plant (K-10a..K-16).** Neto per kanal: penjualan ready mix 5.891.663.438; penjualan precast putus 1.622.216.000; pasokan ke kontrak precast 1.494.199.710. Penjualan internal (kanal pasokan pada harga transfer = biaya per unit) = 1.494.199.710. Biaya kirim = 4.741,75 × 95.000 + 400,00 × 180.000 = 522.466.250.

**Kontrak (K-110..K-137).**
- kontrak precast gedung: RAP = Σ rencana × biaya langsung anggaran/satuan (6.341.992,40, 2.750.575,55, 372.500,00) + overhead = 16.952.772.212; nilai awal 19.500.000.000; VO sah 110.357.120; nilai efektif 19.610.357.120; nilai terpasang bulan ini 1.539.912.426, kumulatif 14.234.080.816 ÷ anggaran termasuk VO 15.662.795.235 = progres 90,88%.
  Biaya = material 1.268.025.469 + upah 132.234.231 + subkon dan sewa 63.044.000 + overhead lapangan 174.927.898 + mobilisasi 0 = 1.638.231.598; biaya kumulatif 15.546.977.512; EAC = 15.546.977.512 + sisa langsung 1.457.288.707 + sisa overhead 127.703.910 = 17.131.970.129; POC = 90,7483%; pendapatan kumulatif 17.796.072.422; pendapatan bulan ini 1.670.079.279.
  Termin bruto 1.961.035.712; uang muka diterima 0; pelunasan uang muka 196.103.571; retensi ditahan 98.051.786, ditagih 0; dasar piutang 1.666.880.355; dasar PPN 1.764.932.141; aset kontrak 625.036.710, liabilitas kontrak 0; beban pemeliharaan 16.700.793.
- kontrak precast infrastruktur: RAP = Σ rencana × biaya langsung anggaran/satuan (6.561.992,40, 2.800.575,55, 387.500,00) + overhead = 12.655.464.049; nilai awal 14.421.342.753; VO sah 0; nilai efektif 14.421.342.753; nilai terpasang bulan ini 449.092.285, kumulatif 449.092.285 ÷ anggaran termasuk VO 11.355.464.049 = progres 3,95%.
  Biaya = material 361.662.035 + upah 27.541.501 + subkon dan sewa 28.098.000 + overhead lapangan 58.715.258 + mobilisasi 180.000.000 = 656.016.794; biaya kumulatif 656.016.794; EAC = 656.016.794 + sisa langsung 10.906.371.764 + sisa overhead 1.248.586.868 = 12.810.975.426; POC = 5,1207%; pendapatan kumulatif 738.479.524; pendapatan bulan ini 738.479.524.
  Termin bruto 0; uang muka diterima 2.163.201.413; pelunasan uang muka 0; retensi ditahan 0, ditagih 0; dasar piutang 0; dasar PPN 2.163.201.413; aset kontrak 738.479.524, liabilitas kontrak 0; beban pemeliharaan 7.384.795.
- Utilisasi sumber daya penentu 66,03%; faktor serap kontrak 1,000000; beban kapasitas menganggur kontrak 0; beban material usang 367.402. Beban pokok kontrak = 2.318.701.382. Tender dan jaminan: pemilik swasta 1.000.000; pemilik pemerintah 44.000.000.

**Lapis umum (F..N).**
- Pendapatan bersih = plant 9.008.079.148 + kontrak 2.408.558.803 − internal 1.494.199.710 = 9.922.438.240.
- Beban pokok = plant 7.735.703.939 + kontrak 2.318.701.382 − internal 1.494.199.710 = 8.560.205.611.
- Beban penjualan = komisi 16.222.160 + promosi 20.140.240 + listing 5.000.000 + SDM JUAL 87.111.083 + penyusutan JUAL 2.000.000 + kerugian piutang -4.915.509 + beban engine 567.466.250 = 693.024.224.
- Beban umum = beban tunai 86.603.032 + SDM UMUM 146.251.152 + penyusutan UMUM 1.000.000 + imbalan 15.000.000 + amortisasi dibayar di muka 7.000.000 + jasa manajemen 15.000.000 = 270.854.184.
- Lain-lain 3.000.000; laba usaha 401.354.221; beban keuangan = 73.333.333 + 0 + sewa 0 − 2.000.000 = 71.333.333; laba sebelum pajak 330.020.888; PPh tahun berjalan = max(0; 868.572.135) × 22% = 191.085.870, beban bulan ini 74.804.595; pajak tangguhan 3.000.000; laba bersih 252.216.293.
- PPN: keluaran 1.258.621.429; masukan = (pembelian bersih 8.556.004.025 + non-bahan 1.100.171.425 + capex 600.000.000) × 11% × 0,9 = 1.015.361.370; setor 155.043.344; saldo 155.043.344 → 243.260.059. Utang PPh 146.281.274 → 101.085.870.
- Arus kas operasi 1.878.599.024; investasi -600.000.000; pendanaan sebelum revolver -230.000.000; kas sebelum revolver 5.393.066.376; revolver 0; kas akhir 4.344.467.352 + 1.048.599.024 = 5.393.066.376 (metode langsung: 5.393.066.376).
- Neraca: aset 35.227.615.165 = liabilitas 24.585.028.900 + ekuitas 10.642.586.265.

### 2027-03

**Kontrak, volume (K-113, K-120).** Volume terpasang = rencana × porsi bulan + VO:
- kontrak precast gedung: ereksi struktur 1.200 × 9% + VO 0 = 108,00; ereksi pelat dan dinding 2.400 × 10% + VO 0 = 240,00; sambungan dan grouting 3.600 × 12% + VO 0 = 432,00
- kontrak precast infrastruktur: ereksi struktur 900 × 8% + VO 0 = 72,00; ereksi pelat dan dinding 1.600 × 6% + VO 0 = 96,00; sambungan dan grouting 2.500 × 5% + VO 0 = 125,00
- Pemakaian elemen struktur 180,00, elemen pelat dan dinding 336,00, grout (× 35 × 1,03) 20.079,85 satuan.

**Plant, volume jual dan produksi (K-10, K-23).**
- beton siap pakai mutu rendah: jual 3.415,50 + 0,00 + 0,00 = 3.415,50; target stok 0,0000; dihapus 0,00 × 0,0% = 0,0000; produksi = 3.415,50 + 0,0000 + 0,0000 − 0,0000 = 3.415,5000; input produksi (÷ faktor hilir 0,988000) = 3.456,9838.
- beton siap pakai mutu tinggi: jual 2.610,25 + 0,00 + 0,00 = 2.610,25; target stok 0,0000; dihapus 0,00 × 0,0% = 0,0000; produksi = 2.610,25 + 0,0000 + 0,0000 − 0,0000 = 2.610,2500; input produksi (÷ faktor hilir 0,985000) = 2.650,0000.
- precast struktur: jual 0,00 + 175,00 + 180,00 = 355,00; target stok 229,0323; dihapus 253,57 × 0,3% = 0,7607; produksi = 355,00 + 229,0323 + 0,7607 − 253,5714 = 331,2215; input produksi (÷ faktor hilir 0,965349) = 343,1107.
- precast pelat dan dinding: jual 0,00 + 410,00 + 336,00 = 746,00; target stok 360,9677; dihapus 399,64 × 0,4% = 1,5986; produksi = 746,00 + 360,9677 + 1,5986 − 399,6429 = 708,9235; input produksi (÷ faktor hilir 0,958484) = 739,6303.

**Kapasitas (K-20, K-22, K-22a, K-31).** batching: jam mesin 144,27 ÷ tersedia 360,00 = 40,07%; pencetakan precast: jam mesin 638,43 ÷ tersedia 704,00 = 90,69%; curing dan finishing: jam mesin 382,54 ÷ tersedia 570,00 = 67,11%. Utilisasi penentu 90,69% (pencetakan precast); faktor serap = min(1; 0,906854 ÷ 0,75) = 1,000000. Shift tambahan pencetakan: 0 shift, biaya 0.

**Bahan plant (K-25..K-27).**
- semen: pakai 2.635,8968; target 595,2025; beli = 2.635,8968 + 595,2025 − 658,9742 = 2.572,1251 × 1.340.000 = 3.446.647.596; harga rata = (856.472.103 + 3.446.647.596) ÷ (658,9742 + 2.572,1251) = 1.331.781,9566; saldo akhir 792.679.945.
- agregat: pakai 13.638,8719; target 4.399,6361; beli = 13.638,8719 + 4.399,6361 − 4.871,0257 = 13.167,4824 × 245.000 = 3.226.033.176; harga rata = (1.193.401.294 + 3.226.033.176) ÷ (4.871,0257 + 13.167,4824) = 245.000,0000; saldo akhir 1.077.910.846.
- admixture dan air: pakai 22.009,4378; target 14.199,6373; beli = 22.009,4378 + 14.199,6373 − 15.721,0270 = 20.488,0481 × 26.000 = 532.689.251; harga rata = (408.746.702 + 532.689.251) ÷ (15.721,0270 + 20.488,0481) = 26.000,0000; saldo akhir 369.190.570.
- besi tulangan: pakai 107.729,8061; target 86.878,8759; beli = 107.729,8061 + 86.878,8759 − 96.187,3269 = 98.421,3551 × 13.800 = 1.358.214.701; harga rata = (1.313.178.608 + 1.358.214.701) ÷ (96.187,3269 + 98.421,3551) = 13.726,9996; saldo akhir 1.192.586.298.

**SDM (K-51..K-58).** LANGSUNG: gaji 252.333.000 + upah harian (plant 133.818.007 + shift 0 + kontrak 62.819.310) + THR 18.285.000 + bonus 9.142.500 + BPJS 25.759.908 = 502.157.725. TIDAK_LANGSUNG 123.796.128; STAF_PABRIK 146.999.952; JUAL 87.111.083; UMUM 146.251.152.
Penyusutan PABRIK (aset + hak guna) = 138.382.276.

**Pool plant (K-29..K-32).** SDM tidak langsung plant 86.657.290; staf plant 102.899.966; penyusutan plant 96.867.593; listrik plant umum 45.542.118 + gerak 29.481.840; air dan utilitas plant 12.144.565 + gerak 7.075.642; pemeliharaan mesin plant 30.361.412 + gerak 23.585.472; pemeliharaan bangunan plant 8.096.376; rumah tangga plant 6.072.282; mutu dan laboratorium 15.180.706; asuransi plant 9.108.424. Beban kapasitas menganggur plant = Σ tetap × (1 − 1,000000) = 0.
Upah langsung plant: LANGSUNG × 0,7 = 351.510.408; sisa sesudah upah harian dan shift plant = 217.692.400, dibagi menurut jam orang (2.652,49 jam).

**Biaya produk plant (K-33..K-35).**
- beton siap pakai mutu rendah: bahan 3.217.967.713 + upah 37.474.965 + energi 43.035.252 + overhead 30.980.274 = 3.329.458.204; WIP 0 → 0; selesai 3.329.458.204; biaya per unit = (0 + 3.329.458.204) ÷ (0,0000 + 3.415,5000) = 974.808,4332; beban pokok 3.329.458.204; afkir 0; saldo akhir 0.
- beton siap pakai mutu tinggi: bahan 2.967.475.051 + upah 28.659.550 + energi 33.655.205 + overhead 23.944.244 = 3.053.734.050; WIP 0 → 0; selesai 3.053.734.050; biaya per unit = (0 + 3.053.734.050) ÷ (0,0000 + 2.610,2500) = 1.169.900,9866; beban pokok 3.053.734.050; afkir 0; saldo akhir 0.
- precast struktur: bahan 1.454.623.762 + upah 133.202.447 + energi 30.274.932 + overhead 198.774.648 = 1.816.875.788; WIP 135.843.094 → 117.217.793; selesai 1.835.501.089; biaya per unit = (1.341.898.074 + 1.835.501.089) ÷ (253,5714 + 331,2215) = 5.433.374,3969; beban pokok 1.928.847.911; afkir 4.133.246; saldo akhir 1.244.418.007.
- precast pelat dan dinding: bahan 1.262.949.246 + upah 152.173.446 + energi 32.626.967 + overhead 219.374.520 = 1.667.124.179; WIP 120.214.186 → 107.556.399; selesai 1.679.781.967; biaya per unit = (911.415.730 + 1.679.781.967) ÷ (399,6429 + 708,9235) = 2.337.431,3879; beban pokok 1.743.723.815; afkir 3.736.551; saldo akhir 843.737.330.
Beban pokok plant = 10.055.763.980 + idle 0 + afkir 7.869.797 = 10.063.633.777.

**Pendapatan plant (K-10a..K-16).** Neto per kanal: penjualan ready mix 7.500.231.188; penjualan precast putus 2.370.550.000; pasokan ke kontrak precast 1.763.384.338. Penjualan internal (kanal pasokan pada harga transfer = biaya per unit) = 1.763.384.338. Biaya kirim = 6.025,75 × 95.000 + 585,00 × 180.000 = 677.746.250.

**Kontrak (K-110..K-137).**
- kontrak precast gedung: RAP = Σ rencana × biaya langsung anggaran/satuan (6.483.374,40, 2.807.431,39, 372.500,00) + overhead = 17.258.884.607; nilai awal 19.500.000.000; VO sah 0; nilai efektif 19.610.357.120; nilai terpasang bulan ini 1.534.907.968, kumulatif 15.768.988.783 ÷ anggaran termasuk VO 15.971.181.863 = progres 98,73%.
  Biaya = material 1.269.247.233 + upah 108.210.691 + subkon dan sewa 56.712.000 + overhead lapangan 152.867.542 + mobilisasi 60.000.000 = 1.647.037.466; biaya kumulatif 17.194.014.978; EAC = 17.194.014.978 + sisa langsung 206.236.941 + sisa overhead 17.723.817 = 17.417.975.737; POC = 98,7142%; pendapatan kumulatif 19.358.206.668; pendapatan bulan ini 1.562.134.246.
  Termin bruto 1.568.828.570; uang muka diterima 0; pelunasan uang muka 156.882.857; retensi ditahan 78.441.428, ditagih 936.993.214; dasar piutang 2.270.497.498; dasar PPN 1.411.945.713; aset kontrak 618.342.387, liabilitas kontrak 0; beban pemeliharaan 15.621.342.
- kontrak precast infrastruktur: RAP = Σ rencana × biaya langsung anggaran/satuan (6.703.374,40, 2.857.431,39, 387.500,00) + overhead = 12.873.677.178; nilai awal 14.421.342.753 (terkunci pada nilai Februari, K-111); VO sah 0; nilai efektif 14.421.342.753; nilai terpasang bulan ini 805.393.870, kumulatif 1.254.486.155 ÷ anggaran termasuk VO 11.573.677.178 = progres 10,84%.
  Biaya = material 650.740.833 + upah 42.436.626 + subkon dan sewa 49.824.000 + overhead lapangan 86.585.215 + mobilisasi 0 = 829.586.674; biaya kumulatif 1.485.603.467; EAC = 1.485.603.467 + sisa langsung 10.319.191.023 + sisa overhead 1.159.091.283 = 12.963.885.774; POC = 11,4596%; pendapatan kumulatif 1.652.621.534; pendapatan bulan ini 914.142.011.
  Termin bruto 721.067.138; uang muka diterima 0; pelunasan uang muka 108.160.071; retensi ditahan 36.053.357, ditagih 0; dasar piutang 576.853.710; dasar PPN 612.907.067; aset kontrak 931.554.397, liabilitas kontrak 0; beban pemeliharaan 9.141.420.
- Utilisasi sumber daya penentu 69,61%; faktor serap kontrak 1,000000; beban kapasitas menganggur kontrak 0; beban material usang -162.015. Beban pokok kontrak = 2.501.224.888. Tender dan jaminan: pemilik swasta 21.000.000; pemilik pemerintah 2.400.000.

**Lapis umum (F..N).**
- Pendapatan bersih = plant 11.634.165.525 + kontrak 2.476.276.257 − internal 1.763.384.338 = 12.347.057.444.
- Beban pokok = plant 10.063.633.777 + kontrak 2.501.224.888 − internal 1.763.384.338 = 10.801.474.326.
- Beban penjualan = komisi 23.705.500 + promosi 20.240.941 + listing 5.000.000 + SDM JUAL 87.111.083 + penyusutan JUAL 2.000.000 + kerugian piutang 29.570.268 + beban engine 701.146.250 = 868.774.041.
- Beban umum = beban tunai 87.036.047 + SDM UMUM 146.251.152 + penyusutan UMUM 1.000.000 + imbalan 15.000.000 + amortisasi dibayar di muka 7.000.000 + jasa manajemen 15.000.000 = 271.287.199.
- Lain-lain 15.000.000; laba usaha 420.521.877; beban keuangan = 71.666.667 + 0 + sewa 6.136.746 − 2.000.000 = 75.803.413; laba sebelum pajak 344.718.464; PPh tahun berjalan = max(0; 1.223.290.599) × 22% = 269.123.932, beban bulan ini 78.038.062; pajak tangguhan 16.000.000; laba bersih 250.680.402.
- PPN: keluaran 1.308.519.736; masukan = (pembelian bersih 8.818.623.707 + non-bahan 1.256.363.679 + capex 0) × 11% × 0,9 = 997.423.751; setor 243.260.059; saldo 243.260.059 → 311.095.985. Utang PPh 101.085.870 → 29.123.932.
- Arus kas operasi -3.529.148.792; investasi 45.000.000; pendanaan sebelum revolver -1.023.863.254; kas sebelum revolver 885.054.330; revolver 2.114.945.670; kas akhir 5.393.066.376 + -2.393.066.376 = 3.000.000.000 (metode langsung: 3.000.000.000).
- Neraca: aset 35.142.084.466 = liabilitas 25.068.817.799 + ekuitas 10.073.266.667.

## 4. Pemeriksaan sendiri

Semua butir di bawah bernilai nol (presisi penuh): 123 butir, termasuk aset = liabilitas + ekuitas, kas akhir = kas awal + arus kas bersih, kas metode tidak langsung = kas metode langsung, pool plant dan pool kontrak habis teralokasi ditambah beban menganggur, upah langsung utuh di kedua engine, mutasi bahan, barang dalam proses, barang jadi (rupiah dan unit), material kontrak, uang muka, retensi, provisi pemeliharaan, posisi neto kontrak, dan aset tetap. Biaya per unit precast hasil hitung tangan sama dengan harga beli elemen di `isian.csv` sampai selisih < 1e-20 rupiah di ketiga bulan.

| Bulan | Jumlah aset | Liabilitas + ekuitas | Kas akhir |
|---|---|---|---|
| 2027-01 | 31.295.527.548 | 31.295.527.548 | 4.344.467.352 |
| 2027-02 | 35.227.615.165 | 35.227.615.165 | 5.393.066.376 |
| 2027-03 | 35.142.084.466 | 35.142.084.466 | 3.000.000.000 |

## 5. Akun BIAYA_DISERAP dan kontrol TB (KEBIJAKAN O.2)

BIAYA_DISERAP = minus biaya konversi plant menurut produksi bulan itu, kumulatif, kredit. KAPITALISASI_BIAYA bernilai nol dan tidak diberi baris di `kunci.csv`.

| Butir | 2027-01 | 2027-02 | 2027-03 |
|---|---|---|---|
| Arus: upah langsung keempat produk (K-33) | -318.744.098 | -372.810.041 | -351.510.408 |
| Arus: energi proses (K-28) | -115.590.709 | -124.295.326 | -139.592.355 |
| Arus: overhead per produk (K-32) | -392.421.807 | -472.201.778 | -473.073.685 |
| Arus bulan itu | -826.756.615 | -969.307.145 | -964.176.448 |
| Saldo BIAYA_DISERAP | -826.756.615 | -1.796.063.760 | -2.760.240.209 |
| Jumlah akun neraca | 0 | 0 | 0 |
| Jumlah akun laba rugi | -325.815.133 | -578.031.425 | -828.711.828 |
| Minus laba bersih kumulatif | -402.269.973 | -654.486.265 | -905.166.667 |
| Saldo akun IDLE | 76.454.840 | 76.454.840 | 76.454.840 |
| Selisih kontrol laba rugi | 0 | 0 | 0 |
