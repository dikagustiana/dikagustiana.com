# KUNCI OPS-73: platform digital terpadu (marketplace, langganan, iklan), REKAAN

Semua angka REKAAN. Dihitung tangan (skrip aritmetika penyusun kunci, pecahan penuh) dari `KEBIJAKAN.md` OPS-73 dan `masukan/` yang sudah ditetapkan, tanpa melihat rumus registry, paket, atau hasil mesin. Pembulatan hanya pada angka yang ditulis; `kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` enam desimal. Koma = desimal, titik = pemisah ribuan. Skrip: `/home/claude/skenario_ops73/kunci/hitung.py`, `tulis.py`, `kunci_md.py`.

## 1. Cerita bisnis

Sebuah platform digital rekaan menjalankan dua bisnis dalam satu entitas. **Marketplace (E12)** mempertemukan pembeli dan merchant: platform berperan **agen** (pendapatan hanya komisi 4,5% dari nilai transaksi dan biaya layanan Rp 1.000 per transaksi), pelanggan menurut kontraknya adalah **merchant**, sehingga insentif kepada merchant mengurangi pendapatan sedangkan voucher pembeli dan poin menjadi beban promo. Uang pembeli yang dibayar tunai menjadi dana titipan di rekening penampung; 5% transaksi ditagihkan kepada pembeli korporat berkredit. Platform juga memungut pajak atas nama pihak lain dan menyimpan saldo dompet pengguna.

**Langganan dan iklan (E10)** menjual dua paket berbayar (bulanan dan tahunan, keduanya prabayar penuh) di kanal langganan konsumen, dan menayangkan iklan kepada pengguna gratis di kanal iklan tayang (pascabayar, tarif berjenjang per tayang). Tim teknologi dan layanan (kelompok LANGSUNG) dipikul bersama: 45% ke marketplace, 55% ke langganan; bagian langganan dibagi menurut jam ke operasi layanan, riset, pengembangan (75% dikapitalisasi menjadi perangkat lunak), dan pemeliharaan. Sebagian voucher langganan dijual lewat checkout marketplace; komisi atas voucher itu (3% pendapatan neto kanal komisi) adalah penjualan internal yang dieliminasi.

Januari: inflasi 0,4%, klaster server baru mulai dibangun, utilisasi kedua engine di atas normal. Februari: bulan pendek, upah naik 4%, gangguan layanan 150 menit memicu kredit SLA, transaksi marketplace turun sehingga ada beban kapasitas menganggur E12, sewa ruang pusat data dimulai, provisi kontrak merugi dibentuk, pesangon dibayar. Maret: kapasitas komputasi diperluas sehingga utilisasi E10 turun dan timbul beban menganggur E10, 60% perangkat lunak dalam pengembangan dirilis, klaster server siap pakai, kendaraan dilepas, THR, PPh 29, dan dividen dibayar.

## 2. Angka masukan dalam bahasa biasa

### Kalender dan indeks (K-05, K-07)
| Bulan | Hari kalender | Hari libur | Hari kerja | Inflasi | Indeks inflasi | Kenaikan upah | Indeks upah |
|---|---|---|---|---|---|---|---|
| Januari | 31 | 6 | 25 | 0,4% | 1,004 | 0% | 1 |
| Februari | 28 | 5 | 23 | 0,3% | 1,007012 | 4% | 1,04 |
| Maret | 31 | 5 | 26 | 0,5% | 1,01204706 | 0% | 1,04 |

Skenario L1.17 kosong. Tidak ada valas. Uang muka pelanggan dan pemasok lapis umum kosong.

### Marketplace (E12), satu kanal `komisi transaksi platform`
| Butir | Jan / Feb / Mar |
|---|---|
| Peran / pelanggan menurut kontrak | AGEN / MERCHANT |
| Transaksi selesai | 1.100.000 / 820.000 / 1.250.000 |
| Nilai transaksi rata-rata | 135.000 / 132.000 / 140.000 |
| Tingkat komisi / biaya layanan per transaksi | 4,5% / 1.000 |
| Pembatalan / porsi komisi dibalik | 2,5% / 100% |
| Poin terbit / ditebus / kedaluwarsa | 0,2% / 30% / 2% |
| Promo pembeli | 0,6% / 0,6% / 1,2% |
| Insentif merchant | 0,4% |
| Beban penjualan khusus | 150.000.000 / 100.000.000 / 250.000.000 |
| Porsi kredit / hari refund / hari titip / hari utang mitra | 5% / 7 / 5 / 10 |
| Porsi penampung | 1 |
| Dompet: porsi / hari | 15% / 10 |
| Pungutan: persen / hari ditahan | 0,2% / 15 |
| Biaya kartu / kompensasi / penipuan | 0,7% / 0,02% / 0,06% |
| Jam layanan / jam sistem per transaksi / luas | 0,0135 / 0,002 / 400 m² |
| Porsi penjualan internal | 3% |
| Tenaga lepas harian / jam kerja per hari / tarif jam (Des 2026) | 20 / 8 / 28.000 |
| Utilisasi kapasitas normal E12 | 65% |
| Pool dasar 4..9 (sistem, pusat layanan, gerbang, platform, jaminan, ruang) | 450.000.000, 300.000.000, 150.000.000, 500.000.000, 50.000.000, 90.000.000 |
| Tarif pool sistem per transaksi / pusat layanan per jam | 350 / 22.000 / 22.000 / 24.000 |
| Porsi variabel: upah tidak langsung / sistem / pusat layanan | 30% / 40% / 40% |

Saldo awal E12: poin 300.000.000, piutang refund 800.000.000, dana titipan 21.000.000.000, utang mitra 2.000.000.000, kas dibatasi 20.200.000.000, pungutan 150.000.000, dompet 6.500.000.000. Blok, deposit, kasbon, dana jamaah, uang muka pembeli nol.

### Langganan dan iklan (E10)
| Butir | bulanan | tahunan prabayar | pengguna gratis (iklan) |
|---|---|---|---|
| Pelanggan awal | 220.000 | 90.000 | 2.600.000 |
| Pelanggan baru Jan/Feb/Mar | 21.000 / 16.000 / 24.000 | 6.000 / 3.500 / 5.000 | 260.000 / 200.000 / 280.000 |
| Tingkat berhenti | 7% / 8% / 6,5% | 1% / 1% / 1% | 8% / 8% / 8% |
| Porsi bulan pelanggan baru ditagih | 50% | 50% | 50% |
| Harga paket | 39.000 / 39.000 / 42.000 | 37.500 / 37.500 / 37.500 | 0 / 0 / 0 |
| Tayang per pengguna | 0 / 0 / 0 | 0 / 0 / 0 | 150 / 130 / 160 |
| Diskon | 4% / 4% / 4% | 10% / 6% / 6% | 12% / 12% / 12% |
| Menit henti / target / tarif kredit | 20 / 150 / 30 / 45 / 3 | 20 / 150 / 30 / 45 / 3 | 0 / 0 / 0 / 0 / 0 |
| Porsi prabayar / hari cakupan / porsi kedaluwarsa | 1 / 12 / 0,5% | 1 / 170 / 0% | 0 / 0 / 0% |
| Hari pemakaian belum ditagih | 0 | 0 | 12 |
| Saldo prabayar awal / belum ditagih awal | 3.200.000.000 / 0 | 17.500.000.000 / 0 | 0 / 1.400.000.000 |
| Umur pelanggan / komisi per pelanggan baru / aset komisi awal | 18 / 8.000 / 300.000.000 | 30 / 30.000 / 1.500.000.000 | 12 / 0 / 0 |
| Porsi perpanjangan / komisi perpanjangan | 0% / 0 | 2% / 10.000 | 0% / 0 |
| Pemakaian hosting / verifikasi / moderasi per pelanggan | 8 / 0,02 / 0,1 | 8 / 0,02 / 0,1 | 2,5 / 0,01 / 0,3 |
| Tiket per pelanggan / biaya per tiket (Des 2026) | 0,02 / 15.000 | 0,015 / 15.000 | 0,002 / 8.000 |
| Muatan kapasitas per pelanggan | 1 | 1 | 0,3 |
| Jam tenaga layanan / jam server Jan/Feb/Mar | 2.600 / 9.000 / 8.600 / 9.400 | 1.200 / 3.600 / 3.500 / 3.700 | 1.800 / 21.000 / 19.000 / 22.500 |

Harga per satuan biaya: hosting dan cloud 150, verifikasi akun 2.500, moderasi dan keamanan konten 300. Jenjang tayang: dasar 0–100 bertarif 12, volume mulai 100 tanpa batas bertarif 8. Kapasitas segmen 1.350.000 / 1.350.000 / 2.100.000; utilisasi normal 75%. Pool dasar 5..8: 900.000.000, 300.000.000, 250.000.000, 60.000.000; tarif pusat data 12.000 per jam server, pemeliharaan platform 25 per pelanggan ditagih; porsi variabel pusat data 40%, pemeliharaan platform 30%, upah tidak langsung 10%. Jam fase riset / pengembangan / pemeliharaan: 1.500–5.200–1.800 / 1.400–5.000–1.800 / 1.500–5.400–1.800; jam operasi 8.800 / 8.600 / 8.800; porsi kapitalisasi pengembangan 75%; porsi rilis 0% / 0% / 60%; umur manfaat 36 bulan; perangkat lunak awal: dalam pengembangan 2.500.000.000, siap pakai 6.000.000.000. Provisi kontrak merugi: tambah Feb 90.000.000, pakai Mar 30.000.000. Biaya pasokan: volume voucher 105.411,5625 / 77.191,35 / 123.589,023 × Rp 2.000. Porsi biaya bersama E12 45%, E10 55%.

### Lapis umum
| Kelompok | Orang | Gaji pokok + tunjangan | Lembur | Faktor THR / bonus | Utang THR awal | Utang gaji awal | Utang BPJS awal |
|---|---|---|---|---|---|---|---|
| LANGSUNG | 200 | 15.000.000 | 10% | 1 / 1 | 2.250.000.000 | 387.096.774 | 127.741.935 |
| TIDAK_LANGSUNG | 30 | 9.000.000 | 5% | 1 / 1 | 202.500.000 | 34.838.710 | 11.496.774 |
| STAF_PABRIK | 25 | 19.000.000 | 0% | 1 / 1 | 356.250.000 | 61.290.323 | 20.225.806 |
| JUAL | 45 | 14.500.000 | 0% | 1 / 1 | 489.375.000 | 84.193.548 | 27.783.871 |
| UMUM | 50 | 18.500.000 | 0% | 1 / 2 | 693.750.000 | 119.354.839 | 39.387.097 |

THR dibayar bulan 3, bonus bulan 12. BPJS: Kesehatan 4% (batas 12.000.000), JHT 3,7%, JKK 0,54%, JKM 0,3%, JP 2% (batas 10.000.000). Hari gaji belum dibayar 4, BPJS 12, akrual 6. Imbalan kerja 45.000.000 per bulan; pesangon Feb 80.000.000; kerugian pengukuran kembali Mar 25.000.000.

Beban umum dasar per bulan (departemen keuangan dan umum): sewa_kantor 160.000.000, util_kantor 25.000.000, komunikasi 30.000.000, atk 6.000.000, perjalanan 35.000.000, profesional 180.000.000, izin 20.000.000, asuransi 15.000.000, ti 140.000.000, bank 10.000.000. Biaya bersama entitas lain 400.000.000 × porsi 25%. Promosi dasar 1.500.000.000 / 1.100.000.000 / 1.800.000.000; komisi dibayar 3% pendapatan neto kanal iklan tayang. DSO / cadangan / porsi kena PPN: komisi transaksi platform 30 hari / 1% / 100%; langganan konsumen 3 hari / 0,2% / 100%; iklan tayang 45 hari / 2% / 100%. DPO bahan 30, DPO lain 30. PPN 11%, porsi PPN masukan 90%, PPh 22%, koreksi fiskal 60.000.000 per bulan, PPh 25 700.000.000 per bulan, PPh 29 Mar 600.000.000, pajak tangguhan 350/365/380 juta, dividen Mar 5.000.000.000. Pendapatan bunga 30.000.000 per bulan; lain-lain Mar 20.000.000; provisi umum beban Feb 120.000.000, pakai Mar 40.000.000.

| Aset | Tujuan | Umur | Nilai sisa | Mulai | Harga awal | Akum awal | Peristiwa |
|---|---|---|---|---|---|---|---|
| server dan perangkat jaringan | PABRIK | 48 | 0 | 2024-07 | 14.000.000.000 | 7.000.000.000 |  |
| perangkat keamanan dan penyimpanan data | PABRIK | 60 | 200.000.000 | 2025-01 | 6.000.000.000 | 2.400.000.000 |  |
| klaster server baru | PABRIK | 48 | 0 | siap 2027-03 | 0 | 0 | capex 2.400.000.000 / 1.600.000.000 / 0 |
| kendaraan operasional | JUAL | 96 | 100.000.000 | 2023-01 | 900.000.000 | 450.000.000 | dilepas 2027-03 seharga 500.000.000 |
| peralatan kantor | UMUM | 48 | 0 | 2025-01 | 1.200.000.000 | 600.000.000 |  |

Sewa `ruang pusat data sewa` (PABRIK) mulai 2027-02, 36 bulan, Rp 120.000.000 di muka, diskonto 12% setahun: nilai kini = 120.000.000 × (1 − 1,01^−36) ÷ 0,01 × 1,01 = 3.649.029.610,52. Biaya dibayar di muka awal 200.000.000 ÷ 12; pembayaran Jan 900.000.000 ÷ 12. Kredit investasi awal 12.000.000.000, bunga 9,5%, angsuran 400.000.000 per bulan; rekening koran plafon 10.000.000.000, bunga 11%, kas minimum 5.000.000.000.

## 3. Langkah hitung per bulan

### Januari 2027 (hari kalender 31, hari kerja 25, indeks inflasi 1,004, indeks upah 1)

**E12 pendapatan (K-11..K-16).**
- NTB = 1.100.000 × 135.000 = 148.500.000.000. Komisi = NTB × 4,5% = 6.682.500.000. Biaya layanan = 1.100.000 × 1.000 = 1.100.000.000.
- Refund = NTB × 2,5% = 3.712.500.000; komisi batal = refund × 4,5% × 100% = 167.062.500; komisi neto = 6.515.437.500.
- Poin: awal 300.000.000; terbit = NTB × 0,2% = 297.000.000; ditebus = awal × 30% = 90.000.000; kedaluwarsa = awal × 2% = 6.000.000; akhir 501.000.000.
- Pendapatan sebelum imbalan = komisi + layanan + poin kedaluwarsa − komisi batal = 7.621.437.500. Insentif merchant = NTB × 0,4% = 594.000.000 (kanal MERCHANT) = pengurang (batas tidak mengikat). Pendapatan neto = 7.027.437.500.
- Beban promo = promo (NTB × 0,6% = 891.000.000) + poin terbit = 1.188.000.000. Penjualan internal = neto × 3% = 210.823.125.

**E12 dana pelanggan (K-20..K-27a).**
- Tagihan kredit = (NTB − refund + layanan) × 5% = 7.294.375.000; penerimaan tunai = (NTB + layanan) × 95% = 142.120.000.000.
- PPN di dalam tagihan kredit = dasar PPN keluaran 7.386.974.375 (komisi neto + layanan, × 97%) × 5% × 100% × 11% = 40.628.359,06. Tagihan kredit sesudah eliminasi = × 97% = 7.075.543.750; dasar piutang = 7.116.172.109,06.
- Refund dibayar = refund × 95% = 3.526.875.000; piutang refund = × 7 ÷ 31 = 796.391.129,03; dikonfirmasi = 800.000.000 + dibayar − akhir = 3.530.483.870,97.
- Dana titipan: diterima = NTB × 95% = 141.075.000.000; komisi dipotong = komisi neto × 95% = 6.189.665.625; target = (diterima − dipotong) × 5 ÷ 31 = 21.755.699.092,74; setoran ke mitra = 21.000.000.000 + diterima − dikonfirmasi − dipotong − target = 130.599.151.411,29; saldo akhir = target.
- Utang kepada mitra: kewajiban baru = (NTB − refund − komisi neto) × 5% = 6.913.603.125; saldo = × 10 ÷ 31 = 2.230.194.556,45; setoran = 6.683.408.568,55.
- Kas dibatasi = 20.200.000.000 + (diterima − setoran − dipotong − refund dibayar) = 20.959.307.963,71 (= dana titipan − piutang refund).
- Dompet = NTB × 15% × 10 ÷ 31 = 7.185.483.870,97. Pungutan dipungut = NTB × 0,2% = 297.000.000; utang pungutan = × 15 ÷ 31 = 143.709.677,42; setoran = 303.290.322,58.

**SDM (K-50..K-58).**
| Kelompok | Dasar upah | Gaji + lembur | Upah harian | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR akhir | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 15.000.000 | 3.300.000.000 | 112.000.000 | 250.000.000 | 250.000.000 | 272.200.000 | 4.184.200.000 | 440.258.064,52 | 105.367.741,94 | 2.500.000.000 | 250.000.000 |
| TIDAK_LANGSUNG | 9.000.000 | 283.500.000 | 0 | 22.500.000 | 22.500.000 | 28.458.000 | 356.958.000 | 36.580.645,16 | 11.016.000 | 225.000.000 | 22.500.000 |
| STAF_PABRIK | 19.000.000 | 475.000.000 | 0 | 39.583.333,33 | 39.583.333,33 | 38.565.000 | 592.731.666,67 | 61.290.322,58 | 14.928.387,1 | 395.833.333,33 | 39.583.333,33 |
| JUAL | 14.500.000 | 652.500.000 | 0 | 54.375.000 | 54.375.000 | 60.223.500 | 821.473.500 | 84.193.548,39 | 23.312.322,58 | 543.750.000 | 54.375.000 |
| UMUM | 18.500.000 | 925.000.000 | 0 | 77.083.333,33 | 154.166.666,67 | 75.995.000 | 1.232.245.000 | 119.354.838,71 | 29.417.419,35 | 770.833.333,33 | 154.166.666,67 |

Upah harian = 20 × 8 × 25 × 28.000 × 1. Utang gaji = (gaji + upah harian) × 4 ÷ 31; utang BPJS = BPJS × 12 ÷ 31.

**E12 layanan, pool, beban pokok (K-30..K-37).**
- Jam layanan = 1.100.000 × 0,0135 = 14.850. Jam tersedia = (200 × 45% + 20) × 8 × 25 = 22.000. Utilisasi = 0,675; faktor serap = min(1; utilisasi ÷ 65%) = 1.
| Pool E12 | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Ke kanal |
|---|---|---|---|---|---|
| upah tidak langsung | 160.631.100 | 48.189.330 | 112.441.770 | 112.441.770 | 160.631.100 |
| gaji staf layanan | 266.729.250 | 0 | 266.729.250 | 266.729.250 | 266.729.250 |
| penyusutan ruang dan peralatan layanan | 174.750.000 | 0 | 174.750.000 | 174.750.000 | 174.750.000 |
| sistem reservasi dan distribusi | 451.800.000 | 180.720.000 | 271.080.000 | 271.080.000 | 451.800.000 |
| pusat layanan pelanggan | 301.200.000 | 120.480.000 | 180.720.000 | 180.720.000 | 301.200.000 |
| biaya tetap gerbang pembayaran dan bank | 150.600.000 | 0 | 150.600.000 | 150.600.000 | 150.600.000 |
| pemeliharaan platform dan konten | 502.000.000 | 0 | 502.000.000 | 502.000.000 | 502.000.000 |
| asuransi dan jaminan usaha perjalanan | 50.200.000 | 0 | 50.200.000 | 50.200.000 | 50.200.000 |
| utilitas dan perawatan ruang layanan | 90.360.000 | 0 | 90.360.000 | 90.360.000 | 90.360.000 |

- Bagian mengikuti kegiatan: sistem = 350 × 1.100.000 × 1,004 = 386.540.000; pusat layanan = 22.000 × 14.850 × 1,004 = 328.006.800. Overhead kanal = 2.862.817.150; beban kapasitas menganggur E12 = 0.
- Upah layanan kanal = biaya SDM LANGSUNG × 45% = 1.882.890.000. Biaya pembayaran = penerimaan tunai × 0,7% = 994.840.000; kompensasi = NTB × 0,02% = 29.700.000; penipuan = NTB × 0,06% = 89.100.000.
- Biaya langsung kanal = 5.859.347.150; beban pokok E12 = biaya langsung + menganggur = 5.859.347.150.

**E10 pelanggan dan pendapatan (K-211..K-216, K-220..K-223).**
| Paket | Awal | Berhenti | Baru | Akhir | Ditagih | Paket tetap | Pemakaian | Diskon | Kredit SLA | Kedaluwarsa | Pendapatan neto |
|---|---|---|---|---|---|---|---|---|---|---|---|
| bulanan | 220.000 | 15.400 | 21.000 | 225.600 | 215.100 | 8.388.900.000 | 0 | 335.556.000 | 0 | 16.000.000 | 8.069.344.000 |
| tahunan | 90.000 | 900 | 6.000 | 95.100 | 92.100 | 3.453.750.000 | 0 | 345.375.000 | 0 | 0 | 3.108.375.000 |
| gratis | 2.600.000 | 208.000 | 260.000 | 2.652.000 | 2.522.000 | 0 | 4.035.200.000 | 484.224.000 | 0 | 0 | 3.550.976.000 |

- Ditagih = awal − berhenti + baru × 50%. Tagihan iklan per pengguna = 12 × 100 + 8 × 50 = 1.600; pemakaian = ditagih × tagihan per pengguna.
- Kredit SLA = max(0; menit henti − 45) × 3 × ditagih (menit henti lebih 0). Neto = paket tetap + pemakaian + kedaluwarsa − diskon − kredit SLA.
| Paket | Prabayar awal | Diakui dari prabayar | Target | Kas diterima di muka | Prabayar akhir | Belum ditagih awal | Belum ditagih akhir | Tagihan terbit | Komisi dikapitalisasi | Amortisasi komisi | Aset komisi akhir | Komisi perpanjangan |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| bulanan | 3.200.000.000 | 8.053.344.000 | 3.117.423.483,87 | 7.986.767.483,87 | 3.117.423.483,87 | 0 | 0 | 0 | 168.000.000 | 16.666.666,67 | 451.333.333,33 | 0 |
| tahunan | 17.500.000.000 | 3.108.375.000 | 17.045.927.419,35 | 2.654.302.419,35 | 17.045.927.419,35 | 0 | 0 | 0 | 180.000.000 | 50.000.000 | 1.630.000.000 | 18.000.000 |
| gratis | 0 | 0 | 0 | 0 | 0 | 1.400.000.000 | 1.374.571.354,84 | 3.576.404.645,16 | 0 | 0 | 0 | 0 |

- Target prabayar = diakui × hari cakupan ÷ 31; kas diterima = target − awal + diakui + kedaluwarsa. Belum ditagih = pendapatan pascabayar × 12 ÷ 31. Tagihan terbit = neto − diakui − kedaluwarsa − kenaikan belum ditagih. Amortisasi = aset awal ÷ umur; perpanjangan = pelanggan awal × porsi × tarif.

**E10 biaya (K-229..K-237).**
- Biaya SDM teknologi = SDM LANGSUNG 4.184.200.000 × 55% = 2.301.310.000; jam = 8.800 + 1.500 + 5.200 + 1.800 = 17.300; biaya per jam = 133.023,699422.
- Dikapitalisasi = 5.200 × biaya per jam × 75% = 518.792.427,75; beban penelitian dan pengembangan = (1.500 + 5.200 × 25% + 1.800) × biaya per jam = 611.909.017,34; pool 1 = 8.800 × biaya per jam = 1.170.608.554,91.
- Perangkat lunak: rilis = (2.500.000.000 + dikapitalisasi) × 0% = 0; dalam pengembangan akhir 3.018.792.427,75; amortisasi = 6.000.000.000 ÷ 36 = 166.666.666,67; siap pakai akhir 5.833.333.333,33.
- Biaya per pemakaian = ditagih per paket × (8×150 + 0,02×2.500 + 0,1×300 = 1.280 untuk kedua paket berbayar; 2,5×150 + 0,01×2.500 + 0,3×300 = 490 untuk gratis): bulanan 275.328.000, tahunan 117.888.000, gratis 1.235.780.000. Dukungan = ditagih × tiket × biaya × indeks inflasi: bulanan 64.788.120, tahunan 20.805.390, gratis 40.513.408.
- Beban segmen = 1.063.800 (berbayar × 1 + gratis × 0,3); utilisasi = ÷ 1.350.000 = 0,788; faktor serap = min(1; ÷ 75%) = 1.
| Pool E10 | Nilai (dasar) | Variabel | Tetap | Tetap terserap | bulanan | tahunan | gratis |
|---|---|---|---|---|---|---|---|
| biaya SDM operasi layanan | 1.170.608.554,91 | 0 | 1.170.608.554,91 | 1.170.608.554,91 | 543.496.829,07 | 250.844.690,34 | 376.267.035,51 |
| upah tidak langsung | 196.326.900 | 19.632.690 | 176.694.210 | 176.694.210 | 91.151.775 | 42.070.050 | 63.105.075 |
| gaji staf layanan | 326.002.416,67 | 0 | 326.002.416,67 | 326.002.416,67 | 151.358.264,88 | 69.857.660,71 | 104.786.491,07 |
| penyusutan fasilitas layanan | 213.583.333,33 | 0 | 213.583.333,33 | 213.583.333,33 | 57.209.821,43 | 22.883.928,57 | 133.489.583,33 |
| pusat data dan kolokasi | 903.600.000 | 361.440.000 | 542.160.000 | 542.160.000 | 242.035.714,29 | 96.814.285,71 | 564.750.000 |
| keamanan siber dan kepatuhan | 301.200.000 | 0 | 301.200.000 | 301.200.000 | 139.842.857,14 | 64.542.857,14 | 96.814.285,71 |
| pemeliharaan platform dan jaringan | 251.000.000 | 75.300.000 | 175.700.000 | 175.700.000 | 19.083.168,39 | 8.170.896,37 | 223.745.935,25 |
| asuransi layanan dan tanggung gugat | 60.240.000 | 0 | 60.240.000 | 60.240.000 | 16.135.714,29 | 6.454.285,71 | 37.650.000 |

- Bagian mengikuti kegiatan: pusat data = 12.000 × 33.600 jam server × 1,004 = 404.812.800; pemeliharaan platform = 25 × 2.829.200 × 1,004 = 71.012.920, dibagi menurut jam server dan pelanggan ditagih.
| Paket | Overhead (alokasi + kegiatan) | Beban pokok langsung |
|---|---|---|
| bulanan | 1.374.145.154,48 | 1.714.261.274,48 |
| tahunan | 607.323.164,56 | 746.016.554,56 |
| gratis | 1.916.918.605,87 | 3.193.212.013,87 |

- Beban pokok E10 = langsung 5.653.489.842,91 + pasokan (105.411,5625 × 2.000 = 210.823.125) + amortisasi perangkat lunak 166.666.666,67 + menganggur 0 + provisi kontrak merugi 0 = 6.030.979.634,58.

**Laba rugi (K-100, K-242).**
- Pendapatan bersih = neto E12 7.027.437.500 + langganan 11.177.719.000 + iklan 3.550.976.000 − penjualan internal 210.823.125 = 21.545.309.375.
- Beban pokok = E12 5.859.347.150 + E10 6.030.979.634,58 − internal = 11.679.503.659,58. Laba kotor = 9.865.805.715,42.
- Beban penjualan = komisi iklan 3% 106.529.280 + promosi 1.506.000.000 + SDM JUAL 821.473.500 + penyusutan JUAL 8.333.333,33 + kerugian piutang -1.881.294,41 + beban promo E12 1.188.000.000 + khusus E12 150.000.000 + amortisasi komisi 66.666.666,67 + perpanjangan 18.000.000 = 3.863.121.485,59.
- Beban umum = beban tunai 623.484.000 + SDM UMUM 1.232.245.000 + penyusutan UMUM 25.000.000 + imbalan kerja 45.000.000 + amortisasi dibayar di muka 91.666.666,67 + biaya bersama 100.000.000 = 2.117.395.666,67.
- Lain-lain = laba pelepasan 0 + lain 0 − provisi 0 − penelitian dan pengembangan 611.909.017,34 = -611.909.017,34. Laba usaha = 3.273.379.545,82. Penyusutan total = register 421.666.666,67 + hak guna 0 + perangkat lunak 166.666.666,67 = 588.333.333,33; EBITDA = 3.861.712.879,16.
- Keuangan = bunga kredit 95.000.000 + rekening koran 0 + bunga sewa 0 − pendapatan bunga 30.000.000 = 65.000.000. Laba sebelum pajak = 3.208.379.545,82.
- PPh tahun berjalan = (laba kumulatif 3.208.379.545,82 + koreksi kumulatif 60.000.000) × 22% = 719.043.500,08; beban bulan ini = 719.043.500,08. Pajak tangguhan = 340.000.000 − 350.000.000 = -10.000.000. Laba bersih = 2.499.336.045,74; OCI = 0.

**Pajak dan modal kerja (K-80..K-96).**
- PPN keluaran = [E12 (komisi neto + layanan) × 97% + langganan (kas diterima di muka) + iklan (tagihan terbit)] × 11% = 2.376.489.381,57.
- Dasar pembelian non-bahan = beban tunai 623.484.000 + overhead tunai E12 2.260.706.800 + overhead tunai E10 3.746.968.638 + promosi + khusus E12 + perpanjangan E10 = 8.305.159.438. Pembelian engine bersih = pasokan − internal = 0. PPN masukan = (dasar + capex 2.400.000.000) × 11% × 90% = 1.059.810.784,36.
- Saldo PPN = 1.600.000.000 + keluaran − masukan − setoran 1.600.000.000 = 1.316.678.597,21. Utang PPh = 800.000.000 + beban − PPh 25 − PPh 29 = 819.043.500,08.
- Piutang = tagihan termasuk PPN × hari piutang ÷ 31 (kanal komisi: tagihan kredit sesudah eliminasi + PPN di dalam tagihan kredit; kanal E10: tagihan terbit × (1 + PPN)): komisi transaksi platform 6.886.618.170,06 (cadangan 68.866.181,7); langganan konsumen 0 (cadangan 0); iklan tayang 5.762.626.194,38 (cadangan 115.252.523,89). Utang lain = dasar × (1 + 11% × 90%) × 30 ÷ 31 = 8.832.938.924,87; akrual = (beban tunai + overhead tunai kedua engine) × 6 ÷ 31 = 1.283.450.213,81.
- Aset modal kerja = piutang neto + biaya dibayar di muka 1.008.333.333,33 + piutang refund + belum ditagih + aset komisi = 17.725.754.809,39. Liabilitas modal kerja = 73.308.310.293,76 (memuat dana titipan, utang mitra, pungutan, poin, dompet, prabayar 20.163.350.903,23, provisi kontrak merugi 0).

**Arus kas dan neraca (K-102, K-103).**
- Operasi = laba bersih + penyusutan + pajak tangguhan − laba pelepasan − kenaikan aset modal kerja (911.754.809,39) − kenaikan kas dibatasi (759.307.963,71) + kenaikan liabilitas modal kerja (7.803.025.616,76) − pengukuran kembali = 9.209.632.222,74.
- Investasi = hasil pelepasan 0 − capex 2.400.000.000 − dikapitalisasi 518.792.427,75 = -2.918.792.427,75. Pendanaan = − angsuran − pokok sewa (0) − dividen 0 = -400.000.000; rekening koran 0.
- Kas akhir = 42.000.000.000 + 5.890.839.794,99 = 47.890.839.794,99. Jumlah aset 109.406.361.662,5 = liabilitas 84.908.310.293,76 + ekuitas 24.498.051.368,74.

### Februari 2027 (hari kalender 28, hari kerja 23, indeks inflasi 1,007012, indeks upah 1,04)

**E12 pendapatan (K-11..K-16).**
- NTB = 820.000 × 132.000 = 108.240.000.000. Komisi = NTB × 4,5% = 4.870.800.000. Biaya layanan = 820.000 × 1.000 = 820.000.000.
- Refund = NTB × 2,5% = 2.706.000.000; komisi batal = refund × 4,5% × 100% = 121.770.000; komisi neto = 4.749.030.000.
- Poin: awal 501.000.000; terbit = NTB × 0,2% = 216.480.000; ditebus = awal × 30% = 150.300.000; kedaluwarsa = awal × 2% = 10.020.000; akhir 557.160.000.
- Pendapatan sebelum imbalan = komisi + layanan + poin kedaluwarsa − komisi batal = 5.579.050.000. Insentif merchant = NTB × 0,4% = 432.960.000 (kanal MERCHANT) = pengurang (batas tidak mengikat). Pendapatan neto = 5.146.090.000.
- Beban promo = promo (NTB × 0,6% = 649.440.000) + poin terbit = 865.920.000. Penjualan internal = neto × 3% = 154.382.700.

**E12 dana pelanggan (K-20..K-27a).**
- Tagihan kredit = (NTB − refund + layanan) × 5% = 5.317.700.000; penerimaan tunai = (NTB + layanan) × 95% = 103.607.000.000.
- PPN di dalam tagihan kredit = dasar PPN keluaran 5.401.959.100 (komisi neto + layanan, × 97%) × 5% × 100% × 11% = 29.710.775,05. Tagihan kredit sesudah eliminasi = × 97% = 5.158.169.000; dasar piutang = 5.187.879.775,05.
- Refund dibayar = refund × 95% = 2.570.700.000; piutang refund = × 7 ÷ 28 = 642.675.000; dikonfirmasi = 796.391.129,03 + dibayar − akhir = 2.724.416.129,03.
- Dana titipan: diterima = NTB × 95% = 102.828.000.000; komisi dipotong = komisi neto × 95% = 4.511.578.500; target = (diterima − dipotong) × 5 ÷ 28 = 17.556.503.839,29; setoran ke mitra = 21.755.699.092,74 + diterima − dikonfirmasi − dipotong − target = 99.791.200.624,42; saldo akhir = target.
- Utang kepada mitra: kewajiban baru = (NTB − refund − komisi neto) × 5% = 5.039.248.500; saldo = × 10 ÷ 28 = 1.799.731.607,14; setoran = 5.469.711.449,31.
- Kas dibatasi = 20.959.307.963,71 + (diterima − setoran − dipotong − refund dibayar) = 16.913.828.839,29 (= dana titipan − piutang refund).
- Dompet = NTB × 15% × 10 ÷ 28 = 5.798.571.428,57. Pungutan dipungut = NTB × 0,2% = 216.480.000; utang pungutan = × 15 ÷ 28 = 115.971.428,57; setoran = 244.218.248,85.

**SDM (K-50..K-58).**
| Kelompok | Dasar upah | Gaji + lembur | Upah harian | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR akhir | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 15.600.000 | 3.432.000.000 | 107.161.600 | 260.000.000 | 260.000.000 | 277.648.000 | 4.336.809.600 | 505.594.514,29 | 118.992.000 | 2.760.000.000 | 510.000.000 |
| TIDAK_LANGSUNG | 9.360.000 | 294.840.000 | 0 | 23.400.000 | 23.400.000 | 29.596.320 | 371.236.320 | 42.120.000 | 12.684.137,14 | 248.400.000 | 45.900.000 |
| STAF_PABRIK | 19.760.000 | 494.000.000 | 0 | 41.166.666,67 | 41.166.666,67 | 39.427.600 | 615.760.933,33 | 70.571.428,57 | 16.897.542,86 | 437.000.000 | 80.750.000 |
| JUAL | 15.080.000 | 678.600.000 | 0 | 56.550.000 | 56.550.000 | 61.408.440 | 853.108.440 | 96.942.857,14 | 26.317.902,86 | 600.300.000 | 110.925.000 |
| UMUM | 19.240.000 | 962.000.000 | 0 | 80.166.666,67 | 160.333.333,33 | 77.674.800 | 1.280.174.800 | 137.428.571,43 | 33.289.200 | 851.000.000 | 314.500.000 |

Upah harian = 20 × 8 × 23 × 28.000 × 1,04. Utang gaji = (gaji + upah harian) × 4 ÷ 28; utang BPJS = BPJS × 12 ÷ 28.

**E12 layanan, pool, beban pokok (K-30..K-37).**
- Jam layanan = 820.000 × 0,0135 = 11.070. Jam tersedia = (200 × 45% + 20) × 8 × 23 = 20.240. Utilisasi = 0,546937; faktor serap = min(1; utilisasi ÷ 65%) = 0,841441168.
| Pool E12 | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Ke kanal |
|---|---|---|---|---|---|
| upah tidak langsung | 167.056.344 | 50.116.903,2 | 116.939.440,8 | 98.397.659,6 | 148.514.562,8 |
| gaji staf layanan | 277.092.420 | 0 | 277.092.420 | 233.156.969,4 | 233.156.969,4 |
| penyusutan ruang dan peralatan layanan | 220.362.870,13 | 0 | 220.362.870,13 | 185.422.390,72 | 185.422.390,72 |
| sistem reservasi dan distribusi | 453.155.400 | 181.262.160 | 271.893.240 | 228.782.165,31 | 410.044.325,31 |
| pusat layanan pelanggan | 302.103.600 | 120.841.440 | 181.262.160 | 152.521.443,54 | 273.362.883,54 |
| biaya tetap gerbang pembayaran dan bank | 151.051.800 | 0 | 151.051.800 | 127.101.202,95 | 127.101.202,95 |
| pemeliharaan platform dan konten | 503.506.000 | 0 | 503.506.000 | 423.670.676,5 | 423.670.676,5 |
| asuransi dan jaminan usaha perjalanan | 50.350.600 | 0 | 50.350.600 | 42.367.067,65 | 42.367.067,65 |
| utilitas dan perawatan ruang layanan | 90.631.080 | 0 | 90.631.080 | 76.260.721,77 | 76.260.721,77 |

- Bagian mengikuti kegiatan: sistem = 350 × 820.000 × 1,007012 = 289.012.444; pusat layanan = 22.000 × 11.070 × 1,007012 = 245.247.702,48. Overhead kanal = 2.454.160.947,11; beban kapasitas menganggur E12 = 295.409.313,5.
- Upah layanan kanal = biaya SDM LANGSUNG × 45% = 1.951.564.320. Biaya pembayaran = penerimaan tunai × 0,7% = 725.249.000; kompensasi = NTB × 0,02% = 21.648.000; penipuan = NTB × 0,06% = 64.944.000.
- Biaya langsung kanal = 5.217.566.267,11; beban pokok E12 = biaya langsung + menganggur = 5.512.975.580,61.

**E10 pelanggan dan pendapatan (K-211..K-216, K-220..K-223).**
| Paket | Awal | Berhenti | Baru | Akhir | Ditagih | Paket tetap | Pemakaian | Diskon | Kredit SLA | Kedaluwarsa | Pendapatan neto |
|---|---|---|---|---|---|---|---|---|---|---|---|
| bulanan | 225.600 | 18.048 | 16.000 | 223.552 | 215.552 | 8.406.528.000 | 0 | 336.261.120 | 67.898.880 | 15.587.117,42 | 8.017.955.117,42 |
| tahunan | 95.100 | 951 | 3.500 | 97.649 | 95.899 | 3.596.212.500 | 0 | 215.772.750 | 30.208.185 | 0 | 3.350.231.565 |
| gratis | 2.652.000 | 212.160 | 200.000 | 2.639.840 | 2.539.840 | 0 | 3.657.369.600 | 438.884.352 | 0 | 0 | 3.218.485.248 |

- Ditagih = awal − berhenti + baru × 50%. Tagihan iklan per pengguna = 12 × 100 + 8 × 30 = 1.440; pemakaian = ditagih × tagihan per pengguna.
- Kredit SLA = max(0; menit henti − 45) × 3 × ditagih (menit henti lebih 105). Neto = paket tetap + pemakaian + kedaluwarsa − diskon − kredit SLA.
| Paket | Prabayar awal | Diakui dari prabayar | Target | Kas diterima di muka | Prabayar akhir | Belum ditagih awal | Belum ditagih akhir | Tagihan terbit | Komisi dikapitalisasi | Amortisasi komisi | Aset komisi akhir | Komisi perpanjangan |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| bulanan | 3.117.423.483,87 | 8.002.368.000 | 3.429.586.285,71 | 8.330.117.919,26 | 3.429.586.285,71 | 0 | 0 | 0 | 128.000.000 | 25.074.074,07 | 554.259.259,26 | 0 |
| tahunan | 17.045.927.419,35 | 3.350.231.565 | 20.340.691.644,64 | 6.644.995.790,29 | 20.340.691.644,64 | 0 | 0 | 0 | 105.000.000 | 54.333.333,33 | 1.680.666.666,67 | 19.020.000 |
| gratis | 0 | 0 | 0 | 0 | 0 | 1.374.571.354,84 | 1.379.350.820,57 | 3.213.705.782,27 | 0 | 0 | 0 | 0 |

- Target prabayar = diakui × hari cakupan ÷ 28; kas diterima = target − awal + diakui + kedaluwarsa. Belum ditagih = pendapatan pascabayar × 12 ÷ 28. Tagihan terbit = neto − diakui − kedaluwarsa − kenaikan belum ditagih. Amortisasi = aset awal ÷ umur; perpanjangan = pelanggan awal × porsi × tarif.

**E10 biaya (K-229..K-237).**
- Biaya SDM teknologi = SDM LANGSUNG 4.336.809.600 × 55% = 2.385.245.280; jam = 8.600 + 1.400 + 5.000 + 1.800 = 16.800; biaya per jam = 141.978,885714.
- Dikapitalisasi = 5.000 × biaya per jam × 75% = 532.420.821,43; beban penelitian dan pengembangan = (1.400 + 5.000 × 25% + 1.800) × biaya per jam = 631.806.041,43; pool 1 = 8.600 × biaya per jam = 1.221.018.417,14.
- Perangkat lunak: rilis = (3.018.792.427,75 + dikapitalisasi) × 0% = 0; dalam pengembangan akhir 3.551.213.249,17; amortisasi = 5.833.333.333,33 ÷ 36 = 162.037.037,04; siap pakai akhir 5.671.296.296,3.
- Biaya per pemakaian = ditagih per paket × (8×150 + 0,02×2.500 + 0,1×300 = 1.280 untuk kedua paket berbayar; 2,5×150 + 0,01×2.500 + 0,3×300 = 490 untuk gratis): bulanan 275.906.560, tahunan 122.750.720, gratis 1.244.521.600. Dukungan = ditagih × tiket × biaya × indeks inflasi: bulanan 65.119.035,19, tahunan 21.728.574,85, gratis 40.922.389,73.
- Beban segmen = 1.073.403 (berbayar × 1 + gratis × 0,3); utilisasi = ÷ 1.350.000 = 0,795113333; faktor serap = min(1; ÷ 75%) = 1.
| Pool E10 | Nilai (dasar) | Variabel | Tetap | Tetap terserap | bulanan | tahunan | gratis |
|---|---|---|---|---|---|---|---|
| biaya SDM operasi layanan | 1.221.018.417,14 | 0 | 1.221.018.417,14 | 1.221.018.417,14 | 566.901.407,96 | 261.646.803,67 | 392.470.205,51 |
| upah tidak langsung | 204.179.976 | 20.417.997,6 | 183.761.978,4 | 183.761.978,4 | 94.797.846 | 43.752.852 | 65.629.278 |
| gaji staf layanan | 338.668.513,33 | 0 | 338.668.513,33 | 338.668.513,33 | 157.238.952,62 | 72.571.824,29 | 108.857.736,43 |
| penyusutan fasilitas layanan | 269.332.396,83 | 0 | 269.332.396,83 | 269.332.396,83 | 74.477.768,9 | 30.310.719,9 | 164.543.908,03 |
| pusat data dan kolokasi | 906.310.800 | 362.524.320 | 543.786.480 | 543.786.480 | 250.619.706,75 | 101.996.392,28 | 553.694.700,96 |
| keamanan siber dan kepatuhan | 302.103.600 | 0 | 302.103.600 | 302.103.600 | 140.262.385,71 | 64.736.485,71 | 97.104.728,57 |
| pemeliharaan platform dan jaringan | 251.753.000 | 75.525.900 | 176.227.100 | 176.227.100 | 19.032.032,39 | 8.467.343,72 | 224.253.623,89 |
| asuransi layanan dan tanggung gugat | 60.420.720 | 0 | 60.420.720 | 60.420.720 | 16.707.980,45 | 6.799.759,49 | 36.912.980,06 |

- Bagian mengikuti kegiatan: pusat data = 12.000 × 31.100 jam server × 1,007012 = 375.816.878,4; pemeliharaan platform = 25 × 2.851.291 × 1,007012 = 71.782.106,31, dibagi menurut jam server dan pelanggan ditagih.
| Paket | Overhead (alokasi + kegiatan) | Beban pokok langsung |
|---|---|---|
| bulanan | 1.429.388.305,45 | 1.770.413.900,63 |
| tahunan | 634.990.971,16 | 779.470.266,01 |
| gratis | 1.937.007.131,41 | 3.222.451.121,14 |

- Beban pokok E10 = langsung 5.772.335.287,78 + pasokan (77.191,35 × 2.000 = 154.382.700) + amortisasi perangkat lunak 162.037.037,04 + menganggur 0 + provisi kontrak merugi 90.000.000 = 6.178.755.024,82.

**Laba rugi (K-100, K-242).**
- Pendapatan bersih = neto E12 5.146.090.000 + langganan 11.368.186.682,42 + iklan 3.218.485.248 − penjualan internal 154.382.700 = 19.578.379.230,42.
- Beban pokok = E12 5.512.975.580,61 + E10 6.178.755.024,82 − internal = 11.537.347.905,43. Laba kotor = 8.041.031.324,99.
- Beban penjualan = komisi iklan 3% 96.554.557,44 + promosi 1.107.713.200 + SDM JUAL 853.108.440 + penyusutan JUAL 8.333.333,33 + kerugian piutang -13.873.848,12 + beban promo E12 865.920.000 + khusus E12 100.000.000 + amortisasi komisi 79.407.407,41 + perpanjangan 19.020.000 = 3.116.183.090,06.
- Beban umum = beban tunai 625.354.452 + SDM UMUM 1.280.174.800 + penyusutan UMUM 25.000.000 + imbalan kerja 45.000.000 + amortisasi dibayar di muka 91.666.666,67 + biaya bersama 100.000.000 = 2.167.195.918,67.
- Lain-lain = laba pelepasan 0 + lain 0 − provisi 120.000.000 − penelitian dan pengembangan 631.806.041,43 = -751.806.041,43. Laba usaha = 2.005.846.274,83. Penyusutan total = register 421.666.666,67 + hak guna 101.361.933,63 + perangkat lunak 162.037.037,04 = 685.065.637,33; EBITDA = 2.690.911.912,16.
- Keuangan = bunga kredit 91.833.333,33 + rekening koran 0 + bunga sewa 0 − pendapatan bunga 30.000.000 = 61.833.333,33. Laba sebelum pajak = 1.944.012.941,5.
- PPh tahun berjalan = (laba kumulatif 5.152.392.487,32 + koreksi kumulatif 120.000.000) × 22% = 1.159.926.347,21; beban bulan ini = 440.882.847,13. Pajak tangguhan = 350.000.000 − 365.000.000 = -15.000.000. Laba bersih = 1.518.130.094,37; OCI = 0.

**Pajak dan modal kerja (K-80..K-96).**
- PPN keluaran = [E12 (komisi neto + layanan) × 97% + langganan (kas diterima di muka) + iklan (tagihan terbit)] × 11% = 2.594.985.645,1.
- Dasar pembelian non-bahan = beban tunai 625.354.452 + overhead tunai E12 2.085.058.626,48 + overhead tunai E10 3.739.135.984,48 + promosi + khusus E12 + perpanjangan E10 = 7.676.282.262,96. Pembelian engine bersih = pasokan − internal = 0. PPN masukan = (dasar + capex 1.600.000.000) × 11% × 90% = 918.351.944,03.
- Saldo PPN = 1.316.678.597,21 + keluaran − masukan − setoran 1.316.678.597,21 = 1.676.633.701,07. Utang PPh = 819.043.500,08 + beban − PPh 25 − PPh 29 = 559.926.347,21.
- Piutang = tagihan termasuk PPN × hari piutang ÷ 28 (kanal komisi: tagihan kredit sesudah eliminasi + PPN di dalam tagihan kredit; kanal E10: tagihan terbit × (1 + PPN)): komisi transaksi platform 5.558.442.616,12 (cadangan 55.584.426,16); langganan konsumen 0 (cadangan 0); iklan tayang 5.733.021.565,15 (cadangan 114.660.431,3). Utang lain = dasar × (1 + 11% × 90%) × 30 ÷ 28 = 9.038.822.364,64; akrual = (beban tunai + overhead tunai kedua engine) × 6 ÷ 28 = 1.382.046.227,78.
- Aset modal kerja = piutang neto + biaya dibayar di muka 916.666.666,67 + piutang refund + belum ditagih + aset komisi = 16.294.837.736,98. Liabilitas modal kerja = 72.645.258.028,91 (memuat dana titipan, utang mitra, pungutan, poin, dompet, prabayar 23.770.277.930,36, provisi kontrak merugi 90.000.000).

**Arus kas dan neraca (K-102, K-103).**
- Operasi = laba bersih + penyusutan + pajak tangguhan − laba pelepasan − kenaikan aset modal kerja (-1.430.917.072,41) − kenaikan kas dibatasi (-4.045.479.124,42) + kenaikan liabilitas modal kerja (-663.052.264,85) − pengukuran kembali = 7.001.539.663,68.
- Investasi = hasil pelepasan 0 − capex 1.600.000.000 − dikapitalisasi 532.420.821,43 = -2.132.420.821,43. Pendanaan = − angsuran − pokok sewa (120.000.000) − dividen 0 = -520.000.000; rekening koran 0.
- Kas akhir = 47.890.839.794,99 + 4.349.118.842,26 = 52.239.958.637,25. Jumlah aset 113.390.469.102,54 = liabilitas 87.374.287.639,42 + ekuitas 26.016.181.463,11.

### Maret 2027 (hari kalender 31, hari kerja 26, indeks inflasi 1,01204706, indeks upah 1,04)

**E12 pendapatan (K-11..K-16).**
- NTB = 1.250.000 × 140.000 = 175.000.000.000. Komisi = NTB × 4,5% = 7.875.000.000. Biaya layanan = 1.250.000 × 1.000 = 1.250.000.000.
- Refund = NTB × 2,5% = 4.375.000.000; komisi batal = refund × 4,5% × 100% = 196.875.000; komisi neto = 7.678.125.000.
- Poin: awal 557.160.000; terbit = NTB × 0,2% = 350.000.000; ditebus = awal × 30% = 167.148.000; kedaluwarsa = awal × 2% = 11.143.200; akhir 728.868.800.
- Pendapatan sebelum imbalan = komisi + layanan + poin kedaluwarsa − komisi batal = 8.939.268.200. Insentif merchant = NTB × 0,4% = 700.000.000 (kanal MERCHANT) = pengurang (batas tidak mengikat). Pendapatan neto = 8.239.268.200.
- Beban promo = promo (NTB × 1,2% = 2.100.000.000) + poin terbit = 2.450.000.000. Penjualan internal = neto × 3% = 247.178.046.

**E12 dana pelanggan (K-20..K-27a).**
- Tagihan kredit = (NTB − refund + layanan) × 5% = 8.593.750.000; penerimaan tunai = (NTB + layanan) × 95% = 167.437.500.000.
- PPN di dalam tagihan kredit = dasar PPN keluaran 8.660.281.250 (komisi neto + layanan, × 97%) × 5% × 100% × 11% = 47.631.546,88. Tagihan kredit sesudah eliminasi = × 97% = 8.335.937.500; dasar piutang = 8.383.569.046,88.
- Refund dibayar = refund × 95% = 4.156.250.000; piutang refund = × 7 ÷ 31 = 938.508.064,52; dikonfirmasi = 642.675.000 + dibayar − akhir = 3.860.416.935,48.
- Dana titipan: diterima = NTB × 95% = 166.250.000.000; komisi dipotong = komisi neto × 95% = 7.294.218.750; target = (diterima − dipotong) × 5 ÷ 31 = 25.638.029.233,87; setoran ke mitra = 17.556.503.839,29 + diterima − dikonfirmasi − dipotong − target = 147.013.838.919,93; saldo akhir = target.
- Utang kepada mitra: kewajiban baru = (NTB − refund − komisi neto) × 5% = 8.147.343.750; saldo = × 10 ÷ 31 = 2.628.175.403,23; setoran = 7.318.899.953,92.
- Kas dibatasi = 16.913.828.839,29 + (diterima − setoran − dipotong − refund dibayar) = 24.699.521.169,35 (= dana titipan − piutang refund).
- Dompet = NTB × 15% × 10 ÷ 31 = 8.467.741.935,48. Pungutan dipungut = NTB × 0,2% = 350.000.000; utang pungutan = × 15 ÷ 31 = 169.354.838,71; setoran = 296.616.589,86.

**SDM (K-50..K-58).**
| Kelompok | Dasar upah | Gaji + lembur | Upah harian | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR akhir | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 15.600.000 | 3.432.000.000 | 121.139.200 | 260.000.000 | 260.000.000 | 277.648.000 | 4.350.787.200 | 458.469.574,19 | 107.476.645,16 | 0 | 770.000.000 |
| TIDAK_LANGSUNG | 9.360.000 | 294.840.000 | 0 | 23.400.000 | 23.400.000 | 29.596.320 | 371.236.320 | 38.043.870,97 | 11.456.640 | 0 | 69.300.000 |
| STAF_PABRIK | 19.760.000 | 494.000.000 | 0 | 41.166.666,67 | 41.166.666,67 | 39.427.600 | 615.760.933,33 | 63.741.935,48 | 15.262.296,77 | 0 | 121.916.666,67 |
| JUAL | 15.080.000 | 678.600.000 | 0 | 56.550.000 | 56.550.000 | 61.408.440 | 853.108.440 | 87.561.290,32 | 23.771.009,03 | 0 | 167.475.000 |
| UMUM | 19.240.000 | 962.000.000 | 0 | 80.166.666,67 | 160.333.333,33 | 77.674.800 | 1.280.174.800 | 124.129.032,26 | 30.067.664,52 | 0 | 474.833.333,33 |

Upah harian = 20 × 8 × 26 × 28.000 × 1,04. Utang gaji = (gaji + upah harian) × 4 ÷ 31; utang BPJS = BPJS × 12 ÷ 31.

**E12 layanan, pool, beban pokok (K-30..K-37).**
- Jam layanan = 1.250.000 × 0,0135 = 16.875. Jam tersedia = (200 × 45% + 20) × 8 × 26 = 22.880. Utilisasi = 0,737544; faktor serap = min(1; utilisasi ÷ 65%) = 1.
| Pool E12 | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Ke kanal |
|---|---|---|---|---|---|
| upah tidak langsung | 167.056.344 | 50.116.903,2 | 116.939.440,8 | 116.939.440,8 | 167.056.344 |
| gaji staf layanan | 277.092.420 | 0 | 277.092.420 | 277.092.420 | 277.092.420 |
| penyusutan ruang dan peralatan layanan | 257.862.870,13 | 0 | 257.862.870,13 | 257.862.870,13 | 257.862.870,13 |
| sistem reservasi dan distribusi | 455.421.177 | 182.168.470,8 | 273.252.706,2 | 273.252.706,2 | 455.421.177 |
| pusat layanan pelanggan | 303.614.118 | 121.445.647,2 | 182.168.470,8 | 182.168.470,8 | 303.614.118 |
| biaya tetap gerbang pembayaran dan bank | 151.807.059 | 0 | 151.807.059 | 151.807.059 | 151.807.059 |
| pemeliharaan platform dan konten | 506.023.530 | 0 | 506.023.530 | 506.023.530 | 506.023.530 |
| asuransi dan jaminan usaha perjalanan | 50.602.353 | 0 | 50.602.353 | 50.602.353 | 50.602.353 |
| utilitas dan perawatan ruang layanan | 91.084.235,4 | 0 | 91.084.235,4 | 91.084.235,4 | 91.084.235,4 |

- Bagian mengikuti kegiatan: sistem = 350 × 1.250.000 × 1,01204706 = 442.770.588,75; pusat layanan = 24.000 × 16.875 × 1,01204706 = 409.879.059,3. Overhead kanal = 3.113.213.754,58; beban kapasitas menganggur E12 = 0.
- Upah layanan kanal = biaya SDM LANGSUNG × 45% = 1.957.854.240. Biaya pembayaran = penerimaan tunai × 0,7% = 1.172.062.500; kompensasi = NTB × 0,02% = 35.000.000; penipuan = NTB × 0,06% = 105.000.000.
- Biaya langsung kanal = 6.383.130.494,58; beban pokok E12 = biaya langsung + menganggur = 6.383.130.494,58.

**E10 pelanggan dan pendapatan (K-211..K-216, K-220..K-223).**
| Paket | Awal | Berhenti | Baru | Akhir | Ditagih | Paket tetap | Pemakaian | Diskon | Kredit SLA | Kedaluwarsa | Pendapatan neto |
|---|---|---|---|---|---|---|---|---|---|---|---|
| bulanan | 223.552 | 14.530,88 | 24.000 | 233.021,12 | 221.021,12 | 9.282.887.040 | 0 | 371.315.481,6 | 0 | 17.147.931,43 | 8.928.719.489,83 |
| tahunan | 97.649 | 976,49 | 5.000 | 101.672,51 | 99.172,51 | 3.718.969.125 | 0 | 223.138.147,5 | 0 | 0 | 3.495.830.977,5 |
| gratis | 2.639.840 | 211.187,2 | 280.000 | 2.708.652,8 | 2.568.652,8 | 0 | 4.315.336.704 | 517.840.404,48 | 0 | 0 | 3.797.496.299,52 |

- Ditagih = awal − berhenti + baru × 50%. Tagihan iklan per pengguna = 12 × 100 + 8 × 60 = 1.680; pemakaian = ditagih × tagihan per pengguna.
- Kredit SLA = max(0; menit henti − 45) × 3 × ditagih (menit henti lebih 0). Neto = paket tetap + pemakaian + kedaluwarsa − diskon − kredit SLA.
| Paket | Prabayar awal | Diakui dari prabayar | Target | Kas diterima di muka | Prabayar akhir | Belum ditagih awal | Belum ditagih akhir | Tagihan terbit | Komisi dikapitalisasi | Amortisasi komisi | Aset komisi akhir | Komisi perpanjangan |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| bulanan | 3.429.586.285,71 | 8.911.571.558,4 | 3.449.640.603,25 | 8.948.773.807,37 | 3.449.640.603,25 | 0 | 0 | 0 | 192.000.000 | 30.792.181,07 | 715.467.078,19 | 0 |
| tahunan | 20.340.691.644,64 | 3.495.830.977,5 | 19.170.686.005,65 | 2.325.825.338,5 | 19.170.686.005,65 | 0 | 0 | 0 | 150.000.000 | 56.022.222,22 | 1.774.644.444,44 | 19.529.800 |
| gratis | 0 | 0 | 0 | 0 | 0 | 1.379.350.820,57 | 1.469.998.567,56 | 3.706.848.552,54 | 0 | 0 | 0 | 0 |

- Target prabayar = diakui × hari cakupan ÷ 31; kas diterima = target − awal + diakui + kedaluwarsa. Belum ditagih = pendapatan pascabayar × 12 ÷ 31. Tagihan terbit = neto − diakui − kedaluwarsa − kenaikan belum ditagih. Amortisasi = aset awal ÷ umur; perpanjangan = pelanggan awal × porsi × tarif.

**E10 biaya (K-229..K-237).**
- Biaya SDM teknologi = SDM LANGSUNG 4.350.787.200 × 55% = 2.392.932.960; jam = 8.800 + 1.500 + 5.400 + 1.800 = 17.500; biaya per jam = 136.739,026286.
- Dikapitalisasi = 5.400 × biaya per jam × 75% = 553.793.056,46; beban penelitian dan pengembangan = (1.500 + 5.400 × 25% + 1.800) × biaya per jam = 635.836.472,23; pool 1 = 8.800 × biaya per jam = 1.203.303.431,31.
- Perangkat lunak: rilis = (3.551.213.249,17 + dikapitalisasi) × 60% = 2.463.003.783,38; dalam pengembangan akhir 1.642.002.522,25; amortisasi = 5.671.296.296,3 ÷ 36 = 157.536.008,23; siap pakai akhir 7.976.764.071,44.
- Biaya per pemakaian = ditagih per paket × (8×150 + 0,02×2.500 + 0,1×300 = 1.280 untuk kedua paket berbayar; 2,5×150 + 0,01×2.500 + 0,3×300 = 490 untuk gratis): bulanan 282.907.033,6, tahunan 126.940.812,8, gratis 1.258.639.872. Dukungan = ditagih × tiket × biaya × indeks inflasi: bulanan 67.105.132,41, tahunan 22.582.630,62, gratis 41.593.560,23.
- Beban segmen = 1.090.789,47 (berbayar × 1 + gratis × 0,3); utilisasi = ÷ 2.100.000 = 0,519423557; faktor serap = min(1; ÷ 75%) = 0,692564743.
| Pool E10 | Nilai (dasar) | Variabel | Tetap | Tetap terserap | bulanan | tahunan | gratis |
|---|---|---|---|---|---|---|---|
| biaya SDM operasi layanan | 1.203.303.431,31 | 0 | 1.203.303.431,31 | 833.365.531,49 | 386.919.711,05 | 178.578.328,18 | 267.867.492,26 |
| upah tidak langsung | 204.179.976 | 20.417.997,6 | 183.761.978,4 | 127.267.067,32 | 68.568.065,85 | 31.646.799,63 | 47.470.199,44 |
| gaji staf layanan | 338.668.513,33 | 0 | 338.668.513,33 | 234.549.871,85 | 108.898.154,79 | 50.260.686,83 | 75.391.030,24 |
| penyusutan fasilitas layanan | 315.165.730,16 | 0 | 315.165.730,16 | 218.272.672,87 | 57.633.795,64 | 22.685.642,97 | 137.953.234,26 |
| pusat data dan kolokasi | 910.842.354 | 364.336.941,6 | 546.505.412,4 | 378.490.380,41 | 196.139.798,51 | 77.203.963,24 | 469.483.560,26 |
| keamanan siber dan kepatuhan | 303.614.118 | 0 | 303.614.118 | 210.272.433,56 | 97.626.487,01 | 45.058.378,62 | 67.587.567,93 |
| pemeliharaan platform dan jaringan | 253.011.765 | 75.903.529,5 | 177.108.235,5 | 122.658.919,58 | 15.191.702,28 | 6.816.539,73 | 176.554.207,07 |
| asuransi layanan dan tanggung gugat | 60.722.823,6 | 0 | 60.722.823,6 | 42.054.486,71 | 11.104.274,58 | 4.370.831,48 | 26.579.380,65 |

- Bagian mengikuti kegiatan: pusat data = 12.000 × 35.600 jam server × 1,01204706 = 432.346.504,03; pemeliharaan platform = 25 × 2.888.846,43 × 1,01204706 = 73.091.213,41, dibagi menurut jam server dan pelanggan ditagih.
| Paket | Overhead (alokasi + kegiatan) | Beban pokok langsung |
|---|---|---|
| bulanan | 1.061.832.992,44 | 1.411.845.158,45 |
| tahunan | 464.065.241,31 | 613.588.684,73 |
| gratis | 1.607.129.316,16 | 2.907.362.748,39 |

- Beban pokok E10 = langsung 4.932.796.591,57 + pasokan (123.589,023 × 2.000 = 247.178.046) + amortisasi perangkat lunak 157.536.008,23 + menganggur 961.918.878,93 + provisi kontrak merugi 0 = 6.299.429.524,73.

**Laba rugi (K-100, K-242).**
- Pendapatan bersih = neto E12 8.239.268.200 + langganan 12.424.550.467,33 + iklan 3.797.496.299,52 − penjualan internal 247.178.046 = 24.214.136.920,85.
- Beban pokok = E12 6.383.130.494,58 + E10 6.299.429.524,73 − internal = 12.435.381.973,31. Laba kotor = 11.778.754.947,54.
- Beban penjualan = komisi iklan 3% 113.924.888,99 + promosi 1.821.684.708 + SDM JUAL 853.108.440 + penyusutan JUAL 0 + kerugian piutang 30.342.639,89 + beban promo E12 2.450.000.000 + khusus E12 250.000.000 + amortisasi komisi 86.814.403,29 + perpanjangan 19.529.800 = 5.625.404.880,17.
- Beban umum = beban tunai 628.481.224,26 + SDM UMUM 1.280.174.800 + penyusutan UMUM 25.000.000 + imbalan kerja 45.000.000 + amortisasi dibayar di muka 91.666.666,67 + biaya bersama 100.000.000 = 2.170.322.690,93.
- Lain-lain = laba pelepasan 66.666.666,67 + lain 20.000.000 − provisi 0 − penelitian dan pengembangan 635.836.472,23 = -549.169.805,56. Laba usaha = 3.433.857.570,88. Penyusutan total = register 496.666.666,67 + hak guna 101.361.933,63 + perangkat lunak 157.536.008,23 = 755.564.608,52; EBITDA = 4.189.422.179,4.
- Keuangan = bunga kredit 88.666.666,67 + rekening koran 0 + bunga sewa 35.290.296,11 − pendapatan bunga 30.000.000 = 93.956.962,77. Laba sebelum pajak = 3.339.900.608,11.
- PPh tahun berjalan = (laba kumulatif 8.492.293.095,43 + koreksi kumulatif 180.000.000) × 22% = 1.907.904.480,99; beban bulan ini = 747.978.133,78. Pajak tangguhan = 365.000.000 − 380.000.000 = -15.000.000. Laba bersih = 2.606.922.474,32; OCI = -25.000.000.

**Pajak dan modal kerja (K-80..K-96).**
- PPN keluaran = [E12 (komisi neto + layanan) × 97% + langganan (kas diterima di muka) + iklan (tagihan terbit)] × 11% = 2.600.590.184,32.
- Dasar pembelian non-bahan = beban tunai 628.481.224,26 + overhead tunai E12 2.411.202.120,45 + overhead tunai E10 3.833.397.819,69 + promosi + khusus E12 + perpanjangan E10 = 8.964.295.672,4. Pembelian engine bersih = pasokan − internal = 0. PPN masukan = (dasar + capex 0) × 11% × 90% = 887.465.271,57.
- Saldo PPN = 1.676.633.701,07 + keluaran − masukan − setoran 1.676.633.701,07 = 1.713.124.912,76. Utang PPh = 559.926.347,21 + beban − PPh 25 − PPh 29 = 7.904.480,99.
- Piutang = tagihan termasuk PPN × hari piutang ÷ 31 (kanal komisi: tagihan kredit sesudah eliminasi + PPN di dalam tagihan kredit; kanal E10: tagihan terbit × (1 + PPN)): komisi transaksi platform 8.113.131.335,69 (cadangan 81.131.313,36); langganan konsumen 0 (cadangan 0); iklan tayang 5.972.809.199,97 (cadangan 119.456.184). Utang lain = dasar × (1 + 11% × 90%) × 30 ÷ 31 = 9.533.962.203,84; akrual = (beban tunai + overhead tunai kedua engine) × 6 ÷ 31 = 1.330.273.773,76.
- Aset modal kerja = piutang neto + biaya dibayar di muka 825.000.000 + piutang refund + belum ditagih + aset komisi = 19.608.971.193,01. Liabilitas modal kerja = 78.771.267.150,25 (memuat dana titipan, utang mitra, pungutan, poin, dompet, prabayar 22.620.326.608,9, provisi kontrak merugi 60.000.000).

**Arus kas dan neraca (K-102, K-103).**
- Operasi = laba bersih + penyusutan + pajak tangguhan − laba pelepasan − kenaikan aset modal kerja (3.314.133.456,03) − kenaikan kas dibatasi (7.785.692.330,07) + kenaikan liabilitas modal kerja (6.126.009.121,34) − pengukuran kembali = -1.717.996.248,58.
- Investasi = hasil pelepasan 500.000.000 − capex 0 − dikapitalisasi 553.793.056,46 = -53.793.056,46. Pendanaan = − angsuran − pokok sewa (84.709.703,89) − dividen 5.000.000.000 = -5.484.709.703,89; rekening koran 0.
- Kas akhir = 52.239.958.637,25 + -7.256.499.008,93 = 44.983.459.628,31. Jumlah aset 116.613.690.994,3 = liabilitas 93.015.587.056,87 + ekuitas 23.598.103.937,44.

## 4. Ringkasan pos laporan (rupiah, dibulatkan)
| Pos | Januari | Februari | Maret |
|---|---|---|---|
| L1.13.PPH_YTD | 719.043.500 | 1.159.926.347 | 1.907.904.481 |
| L1.13.PPH | 719.043.500 | 440.882.847 | 747.978.134 |
| L1.13.PAJAK_TANGGUHAN | -10.000.000 | -15.000.000 | -15.000.000 |
| L1.13.UTANG_PPH | 819.043.500 | 559.926.347 | 7.904.481 |
| L1.13.PPH_FINAL | 0 | 0 | 0 |
| L1.13.SALDO_PPH_FINAL | 0 | 0 | 0 |
| L1.13.PPN_KELUARAN | 2.376.489.382 | 2.594.985.645 | 2.600.590.184 |
| L1.13.DASAR_BELI_LAIN | 8.305.159.438 | 7.676.282.263 | 8.964.295.672 |
| L1.13.PPN_MASUKAN | 1.059.810.784 | 918.351.944 | 887.465.272 |
| L1.13.SETOR_PPN | 1.600.000.000 | 1.316.678.597 | 1.676.633.701 |
| L1.13.SALDO_PPN | 1.316.678.597 | 1.676.633.701 | 1.713.124.913 |
| L1.13.OCI_UKUR_ULANG | 0 | 0 | -25.000.000 |
| L1.13.OCI_LINDUNG | 0 | 0 | 0 |
| L1.13.OCI | 0 | 0 | -25.000.000 |
| L1.13.AKUM_OCI | 0 | 0 | -25.000.000 |
| L1.13.MODAL | 15.000.000.000 | 15.000.000.000 | 15.000.000.000 |
| L1.13.SALDO_LABA | 9.498.051.369 | 11.016.181.463 | 8.623.103.937 |
| L1.15.PENDAPATAN | 21.545.309.375 | 19.578.379.230 | 24.214.136.921 |
| L1.15.HPP | 11.679.503.660 | 11.537.347.905 | 12.435.381.973 |
| L1.15.LABA_KOTOR | 9.865.805.715 | 8.041.031.325 | 11.778.754.948 |
| L1.15.BEBAN_JUAL | 3.863.121.486 | 3.116.183.090 | 5.625.404.880 |
| L1.15.BEBAN_UMUM | 2.117.395.667 | 2.167.195.919 | 2.170.322.691 |
| L1.15.LAIN | -611.909.017 | -751.806.041 | -549.169.806 |
| L1.15.EBIT | 3.273.379.546 | 2.005.846.275 | 3.433.857.571 |
| L1.15.PENY_TOTAL | 588.333.333 | 685.065.637 | 755.564.609 |
| L1.15.EBITDA | 3.861.712.879 | 2.690.911.912 | 4.189.422.179 |
| L1.15.KEUANGAN | 65.000.000 | 61.833.333 | 93.956.963 |
| L1.15.LSP | 3.208.379.546 | 1.944.012.942 | 3.339.900.608 |
| L1.15.LABA_BERSIH | 2.499.336.046 | 1.518.130.094 | 2.606.922.474 |
| L1.15.LABA_KOMPREHENSIF | 2.499.336.046 | 1.518.130.094 | 2.581.922.474 |
| L1.15.KAS | 47.890.839.795 | 52.239.958.637 | 44.983.459.628 |
| L1.15.MK_ASET | 17.725.754.809 | 16.294.837.737 | 19.608.971.193 |
| L1.15.MK_LIAB | 73.308.310.294 | 72.645.258.029 | 78.771.267.150 |
| L1.15.TOTAL_ASET | 109.406.361.663 | 113.390.469.103 | 116.613.690.994 |
| L1.15.TOTAL_LIAB | 84.908.310.294 | 87.374.287.639 | 93.015.587.057 |
| L1.15.EKUITAS | 24.498.051.369 | 26.016.181.463 | 23.598.103.937 |
| L1.15.AK_OPERASI | 9.209.632.223 | 7.001.539.664 | -1.717.996.249 |
| L1.15.AK_INVESTASI | -2.918.792.428 | -2.132.420.821 | -53.793.056 |
| L1.15.AK_PENDANAAN_DASAR | -400.000.000 | -520.000.000 | -5.484.709.704 |
| L1.15.AK_PENDANAAN | -400.000.000 | -520.000.000 | -5.484.709.704 |
| L1.15.ARUS_KAS_BERSIH | 5.890.839.795 | 4.349.118.842 | -7.256.499.009 |

## 5. Pemeriksaan

Akun TB `KAPITALISASI_BIAYA` (kredit, kumulatif sejak Januari) = − jumlah dikapitalisasi: -518.792.428 / -1.051.213.249 / -1.605.006.306. Dengan akun ini jumlah akun laba rugi TB tanpa `K14_BEBAN_RD` dan `IDLE` = − laba bersih kumulatif, selisih nol di ketiga bulan. Saldo pembuka piutang dan cadangan kanal komisi dipakai apa adanya (masih cara lama), jadi Januari memuat penyesuaian sekali.

177 identitas diperiksa dengan pecahan penuh, semuanya nol: neraca pembuka dan tiap bulan seimbang, kas akhir = kas awal + arus kas bersih, mutasi poin, piutang refund, dana titipan, prabayar, aset komisi, perangkat lunak, provisi kontrak merugi, dan pelanggan menutup; dana titipan = target; kas dibatasi = dana titipan − piutang refund; pool kedua engine habis teralokasi ditambah beban menganggur; SDM LANGSUNG habis terbagi ke E12 dan E10; biaya pasokan = penjualan internal; tagihan terbit paket prabayar nol. Tidak ada selisih.
