# KUNCI PRD-45: tambang terbuka rekaan, produk kualitas utama dan produk blending (REKAAN)

Dihitung tangan dari `KEBIJAKAN.md` PRD-45 dan masukan yang sudah ditetapkan di `masukan/` (tidak diubah). Tidak ada rumus registry, skrip mesin, isi paket, folder `tertutup/`, atau keluaran mesin yang dibaca. Pola lapis umum mengikuti hitung tangan PRD-01 yang sudah cocok penuh, dibaca ulang terhadap butir PRD-45 (terutama yang bertanda †). Semua angka rekaan.

Rupiah ditampilkan 2 desimal (ribuan titik, desimal koma); hitungan memakai pecahan penuh (K-01), dan hanya `kunci.csv` yang dibulatkan ke rupiah. Skrip: `/home/claude/skenario_prd45/kunci/hitung.py`, `tulis.py`, `kunci_md.py`. Tafsiran ada di `CATATAN-PENYUSUN.md`.

## 1. Cerita bisnis

Sebuah tambang terbuka rekaan. Kontraktor mengupas tanah penutup (dibayar per bcm, dengan eskalasi BBM) dan menggali serta memuat batuan cadangan (per ton). Perusahaan sendiri mengoperasikan crusher, ayakan, dan blending; tahap ini penentu kapasitas dan punya satu shift cadangan. Kontraktor lain mengangkut produk ke stockpile pelabuhan (per ton), lalu produk dimuat ke kapal pembeli (pekerja borongan per ton). Dua produk: **produk kualitas utama** (5.200 kal) dan **produk blending kualitas rendah** (4.300 kal), dijual ke **kontrak pembeli utama** (bayar 30 hari, potongan 0,5%) dan **pembeli spot** (bayar 15 hari, klaim 0,8%, komisi 1%). Harga mengikuti harga acuan bulanan yang dikoreksi kualitas (acuan 6.000 kal) dan penyesuaian kanal. Low grade dari penggalian dan fines dari crushing dijual sebagai satu produk ikutan.

Februari musim hujan: henti penggalian dan crushing naik, sementara stok pelabuhan dibangun untuk penjualan Maret yang besar; crushing Februari dan Maret melampaui jam shift dasar sehingga satu shift tambahan dibuka. Januari crushing di bawah kapasitas normal sehingga timbul beban kapasitas menganggur. Royalti 7% dari harga acuan, deplesi properti tambang menurut unit produksi, dan provisi reklamasi dibebankan langsung ke beban pokok. Genset baru dibeli Januari dan Februari (siap pakai Februari), lahan stockpile pelabuhan disewa mulai Februari, kendaraan sarana tambang dijual Maret, THR dibayar Maret, dividen Rp8 miliar di Maret. Rekening koran pembuka dilunasi di Januari.

## 2. Angka masukan dalam bahasa biasa

| Bulan | Hari kalender | Hari kerja | Indeks inflasi | Indeks upah | Harga acuan | Rasio kupas | Eskalasi BBM | Harga solar | Cadangan tersisa |
|---|---|---|---|---|---|---|---|---|---|
| 2027-01 | 31 | 25 | 1,005 | 1,05 | 1.050.000 | 7 | 2% | 13.500 | 5.000.000 |
| 2027-02 | 28 | 23 | 1,010025 | 1,05 | 1.020.000 | 7,4 | 2% | 13.500 | 4.975.000 |
| 2027-03 | 31 | 26 | 1,015075125 | 1,05 | 1.080.000 | 6,8 | 3,5% | 14.200 | 4.955.000 |

| Produk | Kanal | Volume Jan / Feb / Mar (ton) | Penyesuaian kanal | Potongan | Klaim | Harga daftar Jan / Feb / Mar |
|---|---|---|---|---|---|---|
| produk kualitas utama | kontrak pembeli utama | 14.000 / 11.000 / 16.000 | 0% | 0,5% | 0% | 910.000,00 / 884.000,00 / 936.000,00 |
| produk kualitas utama | pembeli spot | 3.000 / 2.000 / 4.000 | 3% | 0% | 0,8% | 937.300,00 / 910.520,00 / 964.080,00 |
| produk blending kualitas rendah | kontrak pembeli utama | 4.000 / 3.500 / 4.500 | -2% | 0,5% | 0% | 737.450,00 / 716.380,00 / 758.520,00 |
| produk blending kualitas rendah | pembeli spot | 2.000 / 1.500 / 2.500 | 1% | 0% | 0,8% | 760.025,00 / 738.310,00 / 781.740,00 |

Harga daftar = harga acuan × kualitas jual ÷ 6.000 × (1 + penyesuaian kanal). Ongkos kirim per ton: kontrak 15.000, spot 25.000. Porsi kena PPN 100% di kedua kanal. Cadangan kerugian piutang 0,5% (kontrak) dan 1% (spot). Royalti 7% × harga acuan × volume jual total; hari bayar royalti 20.

| Produk | Tahap | Rendemen | Porsi produk ikutan | Jam mesin per ton masuk | Jam orang per ton masuk |
|---|---|---|---|---|---|
| produk kualitas utama | penggalian dan grade control | 0,95 | 0,03 | 0 | 0,002 |
| produk kualitas utama | crushing screening dan blending | 0,92 | 0,04 | 0,007692307692 | 0,012 |
| produk kualitas utama | hauling dan stockpile pelabuhan | 0,995 | - | 0,0025 | 0,004 |
| produk kualitas utama | pemuatan dan tonase final | 0,998 | - | 0,00125 | 0,003 |
| produk blending kualitas rendah | penggalian dan grade control | 0,93 | 0,05 | 0 | 0,002 |
| produk blending kualitas rendah | crushing screening dan blending | 0,9 | 0,06 | 0,008333333333 | 0,012 |
| produk blending kualitas rendah | hauling dan stockpile pelabuhan | 0,993 | - | 0,0025 | 0,004 |
| produk blending kualitas rendah | pemuatan dan tonase final | 0,997 | - | 0,00125 | 0,003 |

| Tahap | Lini | Shift | Jam/shift | Henti Jan / Feb / Mar | Basis upah | Shift cadangan |
|---|---|---|---|---|---|---|
| penggalian dan grade control | 3 | 2 | 10 | 20% / 30% / 20% | BULANAN | 0 |
| crushing screening dan blending | 1 | 1 | 10 | 15% / 20% / 15% | BULANAN | 1 |
| hauling dan stockpile pelabuhan | 1 | 1 | 10 | 10% / 10% / 10% | JAM | 0 |
| pemuatan dan tonase final | 1 | 1 | 10 | 10% / 10% / 10% | BORONG | 0 |

Kapasitas normal 85%. Biaya per shift tambahan crushing Rp60 jt (dasar) × indeks upah. Tarif jam harian Rp25.000; tarif borongan pemuatan Rp1.200 per ton keluar. Jasa penambangan = rasio kupas × 32.000 × (1 + eskalasi) + tarif gali 22.000 per ton masuk penggalian; jasa angkutan 95.000 per ton produksi. Energi crushing: solar 0,9 / 1,0 liter per ton dan listrik 2,5 / 2,8 kWh per ton (utama / blending); listrik Rp1.450/kWh. Hari stok pelabuhan 10 / 12; susut opname 0,3% / 0,5%; hari stok ROM 3; luas 20.000 / 8.000 m². Produk ikutan: harga 350.000/ton, biaya olah dan jual 10%, hari stok 15.

| Pool | Dasar per bulan | Tarif per jam mesin | Porsi variabel |
|---|---|---|---|
| SDM tidak langsung | dihitung | - | 20% |
| staf pabrik | dihitung | - | 0% |
| penyusutan pabrik | dihitung | - | 0% |
| listrik pabrik | 60.000.000 | 150.000 | 60% |
| air dan utilitas | 8.000.000 | 10.000 | 50% |
| pemeliharaan mesin | 150.000.000 | 400.000 | 40% |
| pemeliharaan bangunan | 20.000.000 | - | 0% |
| rumah tangga pabrik | 30.000.000 | - | 0% |
| mutu dan sanitasi | 45.000.000 | - | 30% |
| asuransi pabrik | 25.000.000 | - | 0% |

| Kelompok | Orang | Gaji pokok + tunjangan | Lembur | Utang THR awal | Utang gaji awal | Utang BPJS awal |
|---|---|---|---|---|---|---|
| LANGSUNG | 28 | 6.000.000 | 10% | 145.000.000 | 26.000.000 | 9.000.000 |
| TIDAK_LANGSUNG | 10 | 5.100.000 | 5% | 45.000.000 | 8.000.000 | 3.000.000 |
| STAF_PABRIK | 8 | 10.000.000 | 0% | 70.000.000 | 12.000.000 | 4.500.000 |
| JUAL | 3 | 10.000.000 | 0% | 26.000.000 | 4.500.000 | 1.700.000 |
| UMUM | 10 | 12.000.000 | 0% | 95.000.000 | 16.500.000 | 6.000.000 |

Faktor THR dan bonus 1; THR bulan 3, bonus bulan 12. BPJS: Kesehatan 4% (batas 12 jt), JHT 3,7%, JKK 0,24%, JKM 0,3%, JP 2% (batas 10 jt). Hari gaji 5, BPJS 10, akrual 5, utang bahan 30, utang lain 20. Imbalan kerja Rp15 jt per bulan; pesangon Rp20 jt Februari.

Lain-lain: beban umum dasar sewa kantor 25 jt, jasa profesional 60 jt, ATK 4 jt; promosi 5 jt. Prepaid: saldo awal 200 jt, bayar 240 jt Januari, masa manfaat 12. Kredit investasi 20 miliar (12%, angsuran 500 jt), rekening koran 3 miliar (15%, plafon 15 miliar), kas minimum 3 miliar. PPN 11%, porsi masukan dapat dikreditkan 95%. PPh 22%, koreksi fiskal 30 jt/bulan, PPh 25 400 jt/bulan. Pendapatan bunga 6 jt/bulan; lain-lain 10 jt Februari. Properti tambang awal 60 miliar; pengeluaran 800 jt / 500 jt / 1.200 jt. Provisi reklamasi awal 30 miliar; estimasi biaya penutupan 42 miliar; akresi 0,55% per bulan; pencairan 150 jt / 100 jt / 250 jt. Sewa lahan stockpile: 120 jt per bulan di muka, 24 bulan, 12% per tahun.

Neraca pembuka: aset 115.450.000.000, liabilitas 67.572.200.000, ekuitas 47.877.800.000; aset modal kerja 25.100.000.000, liabilitas modal kerja 44.572.200.000.

## 3. Hitungan tangan Januari 2027 (2027-01, 31 hari, 25 hari kerja)

### 3.1 Rencana barang jadi dan alur massa (K-23, K-21)
- **produk kualitas utama**: jual 17.000; target stok = jual bulan berikut 13.000 × 10 ÷ 31 = 4.193,5484; dihapus = 7.000,0000 × 0,003 = 21,0000; produksi = 17.000 + 4.193,5484 + 21,0000 − 7.000,0000 = **14.214,5484**; stok akhir 4.193,5484.
- **produk blending kualitas rendah**: jual 6.000; target stok = jual bulan berikut 5.000 × 12 ÷ 31 = 1.935,4839; dihapus = 2.500,0000 × 0,005 = 12,5000; produksi = 6.000 + 1.935,4839 + 12,5000 − 2.500,0000 = **5.447,9839**; stok akhir 1.935,4839.

| Produk | Tahap | Ton masuk = keluar ÷ rendemen | Keluar bagus | Produk ikutan | Susut (memo) |
|---|---|---|---|---|---|
| produk kualitas utama | penggalian dan grade control | 15.559,3560 ÷ 0,95 = **16.378,2694** | 15.559,3560 | 491,3481 | 327,5654 |
| produk kualitas utama | crushing screening dan blending | 14.314,6075 ÷ 0,92 = **15.559,3560** | 14.314,6075 | 622,3742 | 622,3742 |
| produk kualitas utama | hauling dan stockpile pelabuhan | 14.243,0345 ÷ 0,995 = **14.314,6075** | 14.243,0345 | 0,0000 | 71,5730 |
| produk kualitas utama | pemuatan dan tonase final | 14.214,5484 ÷ 0,998 = **14.243,0345** | 14.214,5484 | 0,0000 | 28,4861 |
| produk blending kualitas rendah | penggalian dan grade control | 6.114,3303 ÷ 0,93 = **6.574,5487** | 6.114,3303 | 328,7274 | 131,4910 |
| produk blending kualitas rendah | crushing screening dan blending | 5.502,8973 ÷ 0,9 = **6.114,3303** | 5.502,8973 | 366,8598 | 244,5732 |
| produk blending kualitas rendah | hauling dan stockpile pelabuhan | 5.464,3770 ÷ 0,993 = **5.502,8973** | 5.464,3770 | 0,0000 | 38,5203 |
| produk blending kualitas rendah | pemuatan dan tonase final | 5.447,9839 ÷ 0,997 = **5.464,3770** | 5.447,9839 | 0,0000 | 16,3931 |

Ton ROM (keluar penggalian, semua produk) = **21.673,6863**.

### 3.2 Jam, utilisasi, shift tambahan (K-20, K-22, K-22a, K-31)
| Tahap | Jam per shift = hari kerja × jam × lini × (1 − henti) | Jam tersedia shift dasar | Jam mesin | Utilisasi | Kekurangan | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|---|---|
| penggalian dan grade control | 25 × 10 × 3 × 0,8 = 600,00 | 1.200,00 | 0,0000 | 0 | 0,0000 | 0 | 0 |
| crushing screening dan blending | 25 × 10 × 1 × 0,85 = 212,50 | 212,50 | 170,6401 | 0,803012 | 0,0000 | min(1; ⌈0⌉) = **0** | 0 × 60.000.000 × 1,05 = 0,00 |
| hauling dan stockpile pelabuhan | 25 × 10 × 1 × 0,9 = 225,00 | 225,00 | 49,5438 | 0,220194 | 0,0000 | 0 | 0 |
| pemuatan dan tonase final | 25 × 10 × 1 × 0,9 = 225,00 | 225,00 | 24,6343 | 0,109486 | 0,0000 | 0 | 0 |

Utilisasi penentu = **0,803012**; faktor serap = min(1; 0,803012 ÷ 0,85) = **0,94472**.

| Produk | Jam mesin | Jam orang |
|---|---|---|
| produk kualitas utama | 173,2777 | 319,4563 |
| produk blending kualitas rendah | 71,5405 | 124,9258 |
| Jumlah | 244,8181 | 444,3821 |

### 3.3 Produk ikutan (K-23a, K-23b, K-15)
- Terbentuk = 16.378,27 × 0,03 + 15.559,36 × 0,04 + 6.574,55 × 0,05 + 6.114,33 × 0,06 = **1.809,3096** ton; NRV = 350.000 × (1 − 0,1) = 315.000,00; nilai masuk = 569.932.516,84.
- Target stok = terbentuk bulan berikut 2.026,1684 × 15 ÷ 31 = 980,4041; terjual = 1.500,0000 + 1.809,3096 − 980,4041 = **2.328,9055**; rata-rata = (450.000.000,00 + 569.932.516,84) ÷ (1.500,0000 + 1.809,3096) = 308.200,998736; beban pokok = **717.771.001,01**; saldo akhir 980,4041 ton, **302.161.515,83**. Penjualan = 2.328,9055 × 350.000 = **815.116.924,94**; beban olah dan jual = 81.511.692,49.
- Kredit per produk: produk kualitas utama = 1.113,7223 × 315.000,00 = **350.822.531,48**; produk blending kualitas rendah = 695,5873 × 315.000,00 = **219.109.985,36**.

### 3.4 Jasa kontraktor (K-24..K-27) dan energi (K-28)
- Harga jasa penambangan = 7 × 32.000 × (1 + 0,02) + 22.000 = 228.480,00 + 22.000 = **250.480,00** per ton; pemakaian = 22.952,8182 ton masuk penggalian; pembelian = **5.749.221.894,84**.
- Jasa angkutan = 19.662,5323 ton produksi × 95.000 = **1.867.940.564,52**. Jumlah pembelian jasa 7.617.162.459,36.
- Energi **produk kualitas utama** = 15.559,3560 × (0,9 × 13.500 + 2,5 × 1.450) × 1,005 = **246.676.084,65**.
- Energi **produk blending kualitas rendah** = 6.114,3303 × (1 × 13.500 + 2,8 × 1.450) × 1,005 = **107.904.478,52**.

### 3.5 SDM (K-51..K-58), indeks upah 1,05
Upah harian = jam orang hauling 79,2700 × 25.000 × 1,05 = 2.080.838,00; borongan = 19.662,5323 × 1.200 × 1,05 = 24.774.790,65; upah harian dan borongan engine = **26.855.628,65**; + biaya shift 0,00 = 26.855.628,65 (lapis umum).

| Kelompok | Dasar upah | Gaji bulanan | Upah harian, borongan, shift | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | THR dibayar | Utang THR akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 6.300.000 | 194.040.000,00 | 26.855.628,65 | 14.700.000,00 | 14.700.000,00 | 18.063.360,00 | **268.358.988,65** | 35.628.327,20 | 5.826.890,32 | 0,00 | 159.700.000,00 |
| TIDAK_LANGSUNG | 5.355.000 | 56.227.500,00 | 0,00 | 4.462.500,00 | 4.462.500,00 | 5.483.520,00 | **70.636.020,00** | 9.068.951,61 | 1.768.877,42 | 0,00 | 49.462.500,00 |
| STAF_PABRIK | 10.500.000 | 84.000.000,00 | 0,00 | 7.000.000,00 | 7.000.000,00 | 8.521.600,00 | **106.521.600,00** | 13.548.387,10 | 2.748.903,23 | 0,00 | 77.000.000,00 |
| JUAL | 10.500.000 | 31.500.000,00 | 0,00 | 2.625.000,00 | 2.625.000,00 | 3.195.600,00 | **39.945.600,00** | 5.080.645,16 | 1.030.838,71 | 0,00 | 28.625.000,00 |
| UMUM | 12.600.000 | 126.000.000,00 | 0,00 | 10.500.000,00 | 10.500.000,00 | 12.142.400,00 | **159.142.400,00** | 20.322.580,65 | 3.916.903,23 | 0,00 | 105.500.000,00 |

### 3.6 Aset tetap, sewa, prepaid, properti tambang, reklamasi (K-39, K-39a, K-60..K-65)
| Aset | Harga awal | Capex | Pindah AdP | Penyusutan | Harga akhir | Akumulasi akhir | AdP akhir | Laba pelepasan |
|---|---|---|---|---|---|---|---|---|
| crusher dan conveyor | 25.000.000.000 | 0 | 0 | 208.333.333,33 | 25.000.000.000 | 8.208.333.333,33 | 0 | 0,00 |
| genset baru | 0 | 1.000.000.000 | 0 | 0,00 | 0 | 0,00 | 1.000.000.000 | 0,00 |
| kendaraan sarana tambang | 2.000.000.000 | 0 | 0 | 30.000.000,00 | 2.000.000.000 | 830.000.000,00 | 0 | 0,00 |
| peralatan kantor | 300.000.000 | 0 | 0 | 8.333.333,33 | 300.000.000 | 158.333.333,33 | 0 | 0,00 |

- Sewa: liabilitas awal 0,00; penambahan 0,00; bunga 0,00; bayar 0; liabilitas akhir **0,00**; penyusutan hak guna 0,00 (nilai kini 0,00 ÷ 24); hak guna akhir **0,00**.
- Prepaid: 200.000.000,00 + 240.000.000 − (16.666.666,67 + 20.000.000,00) = **403.333.333,33**.
- Properti tambang: tarif deplesi = (60.000.000.000,00 + 800.000.000) ÷ 5.000.000 = **12.160,000000**; deplesi = × 21.673,6863 = **263.552.025,23**; saldo akhir **60.536.447.974,77**.
- Reklamasi: per ton = max(0; 42.000.000.000 − 30.000.000.000,00) ÷ 5.000.000 = **2.400,000000**; penambahan = × 21.673,6863 = **52.016.847,09**; akresi = 30.000.000.000,00 × 0,55% = **165.000.000,00**; pencairan 150.000.000; saldo akhir **30.067.016.847,09**.
- Royalti = 7% × 1.050.000 × 23.000 = **1.690.500.000,00**; utang akhir = × 20 ÷ 31 = **1.090.645.161,29**; disetor 1.699.854.838,71.

### 3.7 Pool overhead dan alokasi (K-29..K-32)
| Pool (bagian dasar) | Nilai | Variabel | Tetap | Tetap terserap | Menganggur | Alokasi produk kualitas utama | Alokasi produk blending kualitas rendah |
|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 70.636.020,00 | 14.127.204,00 | 56.508.816,00 | 53.385.026,25 | 3.123.789,75 | 48.533.028,26 | 18.979.201,99 |
| staf pabrik | 106.521.600,00 | 0,00 | 106.521.600,00 | 100.633.119,12 | 5.888.480,88 | 72.342.892,48 | 28.290.226,64 |
| penyusutan pabrik | 208.333.333,33 | 0,00 | 208.333.333,33 | 196.816.731,53 | 11.516.601,80 | 139.303.177,45 | 57.513.554,08 |
| listrik pabrik | 60.300.000,00 | 36.180.000,00 | 24.120.000,00 | 22.786.653,91 | 1.333.346,09 | 41.735.487,58 | 17.231.166,33 |
| air dan utilitas | 8.040.000,00 | 4.020.000,00 | 4.020.000,00 | 3.797.775,65 | 222.224,35 | 5.533.274,43 | 2.284.501,22 |
| pemeliharaan mesin | 150.750.000,00 | 60.300.000,00 | 90.450.000,00 | 85.449.952,16 | 5.000.047,84 | 103.159.072,36 | 42.590.879,80 |
| pemeliharaan bangunan | 20.100.000,00 | 0,00 | 20.100.000,00 | 18.988.878,26 | 1.111.121,74 | 13.563.484,47 | 5.425.393,79 |
| rumah tangga pabrik | 30.150.000,00 | 0,00 | 30.150.000,00 | 28.483.317,39 | 1.666.682,61 | 20.476.018,09 | 8.007.299,30 |
| mutu dan sanitasi | 45.225.000,00 | 13.567.500,00 | 31.657.500,00 | 29.907.483,26 | 1.750.016,74 | 31.429.179,37 | 12.045.803,89 |
| asuransi pabrik | 25.125.000,00 | 0,00 | 25.125.000,00 | 23.736.097,82 | 1.388.902,18 | 16.799.963,20 | 6.936.134,62 |
| **Jumlah** | 725.180.953,33 | 128.194.704,00 | 596.986.249,33 | 563.985.035,34 | **33.001.213,99** | **492.875.577,69** | **199.304.161,65** |

Penyusutan pabrik = aset PABRIK 208.333.333,33 + hak guna 0,00. Bagian mengikuti kegiatan = tarif × 244,8181 jam × 1,005: listrik pabrik 36.906.333,47; air dan utilitas 2.460.422,23; pemeliharaan mesin 98.416.889,27; jumlah 137.783.644,97, dibagi menurut jam mesin: produk kualitas utama 97.520.670,10; produk blending kualitas rendah 40.262.974,87.

### 3.8 Biaya produksi, WIP, barang jadi, beban pokok (K-33..K-37)
- **produk kualitas utama**: jasa 5.452.811.026,94 + upah langsung (268.358.988,65 × 319,4563 ÷ 444,3821 = 192.917.258,57) + energi 246.676.084,65 + overhead 590.396.247,79 − kredit ikutan 350.822.531,48 = **6.131.978.086,48**; WIP akhir = × 3 ÷ 31 = 593.417.234,18; biaya selesai 6.238.560.852,30; biaya per ton = (3.010.000.000,00 + 6.238.560.852,30) ÷ (7.000,0000 + 14.214,5484) = **435.953,699487**; beban pokok = 17.000 × = **7.411.212.891,28**; susut opname 9.155.027,69; saldo barang jadi **1.828.192.933,33**.
- **produk blending kualitas rendah**: jasa 2.164.351.432,42 + upah langsung (268.358.988,65 × 124,9258 ÷ 444,3821 = 75.441.730,07) + energi 107.904.478,52 + overhead 239.567.136,52 − kredit ikutan 219.109.985,36 = **2.368.154.792,17**; WIP akhir = × 3 ÷ 31 = 229.176.270,21; biaya selesai 2.388.978.521,96; biaya per ton = (1.100.000.000,00 + 2.388.978.521,96) ÷ (2.500,0000 + 5.447,9839) = **438.976,547840**; beban pokok = 6.000 × = **2.633.859.287,04**; susut opname 5.487.206,85; saldo barang jadi **849.632.028,08**.
- Beban pokok penjualan = produk 10.045.072.178,32 + menganggur 33.001.213,99 + susut 14.642.234,54 + ikutan 717.771.001,01 + royalti 1.690.500.000,00 + deplesi 263.552.025,23 + reklamasi 52.016.847,09 = **12.816.555.500,18**.

### 3.9 Pendapatan dan laba rugi (K-10..K-16, K-40..K-45, K-83, K-100)
| Produk | Kanal | Kotor | Potongan | Klaim | Neto |
|---|---|---|---|---|---|
| produk kualitas utama | kontrak pembeli utama | 14.000 × 910.000,00 = 12.740.000.000,00 | 63.700.000,00 | 0,00 | **12.676.300.000,00** |
| produk kualitas utama | pembeli spot | 3.000 × 937.300,00 = 2.811.900.000,00 | 0,00 | 22.495.200,00 | **2.789.404.800,00** |
| produk blending kualitas rendah | kontrak pembeli utama | 4.000 × 737.450,00 = 2.949.800.000,00 | 14.749.000,00 | 0,00 | **2.935.051.000,00** |
| produk blending kualitas rendah | pembeli spot | 2.000 × 760.025,00 = 1.520.050.000,00 | 0,00 | 12.160.400,00 | **1.507.889.600,00** |

- Pendapatan bersih = neto 19.908.645.400,00 + produk ikutan 815.116.924,94 = **20.723.762.324,94**.
- Beban penjualan = kirim 395.000.000,00 + komisi 42.972.944,00 + promosi 5.025.000,00 + SDM JUAL 39.945.600,00 + penyusutan JUAL 30.000.000,00 + beban kerugian piutang (106.928.692,23 − 110.000.000,00 = -3.071.307,77) + olah ikutan 81.511.692,49 = **591.383.928,72**.
- Beban umum = tunai 89.445.000,00 + SDM UMUM 159.142.400,00 + penyusutan UMUM 8.333.333,33 + imbalan 15.000.000 + amortisasi 36.666.666,67 = **308.587.400,00**.
- Lain-lain = laba pelepasan 0,00 + input 0 = **0,00**. Laba usaha = **7.007.235.496,04**; penyusutan total (aset 246.666.666,67 + hak guna 0,00 + deplesi 263.552.025,23) = 510.218.691,90; EBITDA **7.517.454.187,94**.
- Beban keuangan = bunga KI (20.000.000.000 × 1%) 200.000.000,00 + bunga RK (3.000.000.000,00 × 1,25%) 37.500.000,00 + bunga sewa 0,00 + akresi 165.000.000,00 − pendapatan bunga 6.000.000 = **396.500.000,00**.
- Laba sebelum pajak **6.610.735.496,04**; PKP kumulatif 6.640.735.496,04; PPh tahun berjalan × 22% = 1.460.961.809,13; beban pajak kini **1.460.961.809,13**; laba bersih **5.149.773.686,91**.

### 3.10 Pajak dan modal kerja (K-80..K-96)
- PPN keluaran = (19.908.645.400,00 + 815.116.924,94) × 11% = **2.279.613.855,74**. Dasar non-bahan = tunai umum 89.445.000,00 + overhead tunai 477.473.644,97 + energi 354.580.563,17 + kirim 395.000.000,00 + promosi 5.025.000,00 + olah ikutan 81.511.692,49 = **1.403.035.900,64**.
- PPN masukan = (jasa 7.617.162.459,36 + 1.403.035.900,64 + capex aset 1.000.000.000 + properti tambang 800.000.000) × 11% × 95% = **1.130.710.728,62**. Setoran 1.200.000.000,00. Saldo PPN = 1.200.000.000,00 + 2.279.613.855,74 − 1.130.710.728,62 − 1.200.000.000,00 = **1.148.903.127,12**.
- Utang PPh = 0,00 + 1.460.961.809,13 − 400.000.000 = **1.060.961.809,13**.
- Piutang: kontrak pembeli utama 15.611.351.000,00 × 1,11 × 30 ÷ 31 = 16.769.612.525,81; pembeli spot 4.297.294.400,00 × 1,11 × 15 ÷ 31 = 2.308.062.960,00. Utang bahan = 7.617.162.459,36 × 1,1045 × 30 ÷ 31 = 8.141.763.809,38; utang lain = 1.403.035.900,64 × 1,1045 × 20 ÷ 31 = 999.776.227,26; akrual = (89.445.000,00 + 477.473.644,97 + 354.580.563,17) × 5 ÷ 31 = 148.628.904,54; imbalan kerja 2.015.000.000.
- Aset modal kerja = piutang 19.077.675.485,81 − cadangan 106.928.692,23 + persediaan (WIP 822.593.504,39 + jadi 2.677.824.961,41 + ikutan 302.161.515,83) + prepaid 403.333.333,33 = **23.176.660.108,53**.
- Liabilitas modal kerja = 8.141.763.809,38 + 999.776.227,26 + akrual 148.628.904,54 + THR 420.287.500,00 + gaji 83.648.891,72 + BPJS 15.292.412,90 + bonus 39.287.500,00 + imbalan 2.015.000.000 + PPh 1.060.961.809,13 + PPN 1.148.903.127,12 + reklamasi 30.067.016.847,09 + royalti 1.090.645.161,29 = **45.231.212.190,43**.

### 3.11 Arus kas dan neraca (K-71, K-102, K-103)
- Operasi = 5.149.773.686,91 + penyusutan 510.218.691,90 − laba pelepasan 0,00 − (23.176.660.108,53 − 25.100.000.000,00) + (45.231.212.190,43 − 44.572.200.000,00) = **8.242.344.460,71**.
- Investasi = hasil 0 − capex 1.000.000.000 − properti tambang 800.000.000 = **-1.800.000.000,00**. Pendanaan sebelum RK = − angsuran 500.000.000 − pokok sewa 0,00 − dividen 0 = **-500.000.000,00**.
- Kas sebelum RK = 12.000.000.000,00 + 8.242.344.460,71 + -1.800.000.000,00 + -500.000.000,00 = 17.942.344.460,71; RK dilunasi 3.000.000.000,00; pendanaan **-3.500.000.000,00**; kas akhir **14.942.344.460,71** (metode langsung 14.942.344.460,71).
- Aset = kas + MK aset + aset tetap neto (27.300.000.000 − 9.196.666.666,67) + AdP 1.000.000.000 + hak guna 0,00 + properti tambang 60.536.447.974,77 = **117.758.785.877,35**; liabilitas = MK liab + KI 19.500.000.000 + RK 0,00 + sewa 0,00 = **64.731.212.190,43**; ekuitas = modal + saldo laba (12.877.800.000,00 + 5.149.773.686,91 − 0) = **53.027.573.686,91**.

## 4. Hitungan tangan Februari 2027 (2027-02, 28 hari, 23 hari kerja)

### 4.1 Rencana barang jadi dan alur massa (K-23, K-21)
- **produk kualitas utama**: jual 13.000; target stok = jual bulan berikut 20.000 × 10 ÷ 28 = 7.142,8571; dihapus = 4.193,5484 × 0,003 = 12,5806; produksi = 13.000 + 7.142,8571 + 12,5806 − 4.193,5484 = **15.961,8894**; stok akhir 7.142,8571.
- **produk blending kualitas rendah**: jual 5.000; target stok = jual bulan berikut 7.000 × 12 ÷ 28 = 3.000,0000; dihapus = 1.935,4839 × 0,005 = 9,6774; produksi = 5.000 + 3.000,0000 + 9,6774 − 1.935,4839 = **6.074,1935**; stok akhir 3.000,0000.

| Produk | Tahap | Ton masuk = keluar ÷ rendemen | Keluar bagus | Produk ikutan | Susut (memo) |
|---|---|---|---|---|---|
| produk kualitas utama | penggalian dan grade control | 17.472,0091 ÷ 0,95 = **18.391,5886** | 17.472,0091 | 551,7477 | 367,8318 |
| produk kualitas utama | crushing screening dan blending | 16.074,2484 ÷ 0,92 = **17.472,0091** | 16.074,2484 | 698,8804 | 698,8804 |
| produk kualitas utama | hauling dan stockpile pelabuhan | 15.993,8772 ÷ 0,995 = **16.074,2484** | 15.993,8772 | 0,0000 | 80,3712 |
| produk kualitas utama | pemuatan dan tonase final | 15.961,8894 ÷ 0,998 = **15.993,8772** | 15.961,8894 | 0,0000 | 31,9878 |
| produk blending kualitas rendah | penggalian dan grade control | 6.817,1321 ÷ 0,93 = **7.330,2496** | 6.817,1321 | 366,5125 | 146,6050 |
| produk blending kualitas rendah | crushing screening dan blending | 6.135,4189 ÷ 0,9 = **6.817,1321** | 6.135,4189 | 409,0279 | 272,6853 |
| produk blending kualitas rendah | hauling dan stockpile pelabuhan | 6.092,4710 ÷ 0,993 = **6.135,4189** | 6.092,4710 | 0,0000 | 42,9479 |
| produk blending kualitas rendah | pemuatan dan tonase final | 6.074,1935 ÷ 0,997 = **6.092,4710** | 6.074,1935 | 0,0000 | 18,2774 |

Ton ROM (keluar penggalian, semua produk) = **24.289,1412**.

### 4.2 Jam, utilisasi, shift tambahan (K-20, K-22, K-22a, K-31)
| Tahap | Jam per shift = hari kerja × jam × lini × (1 − henti) | Jam tersedia shift dasar | Jam mesin | Utilisasi | Kekurangan | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|---|---|
| penggalian dan grade control | 23 × 10 × 3 × 0,7 = 483,00 | 966,00 | 0,0000 | 0 | 0,0000 | 0 | 0 |
| crushing screening dan blending | 23 × 10 × 1 × 0,8 = 184,00 | 184,00 | 191,2095 | 1,039182 | 7,2095 | min(1; ⌈0,039182⌉) = **1** | 1 × 60.000.000 × 1,05 = 63.000.000,00 |
| hauling dan stockpile pelabuhan | 23 × 10 × 1 × 0,9 = 207,00 | 207,00 | 55,5242 | 0,268233 | 0,0000 | 0 | 0 |
| pemuatan dan tonase final | 23 × 10 × 1 × 0,9 = 207,00 | 207,00 | 27,6079 | 0,133372 | 0,0000 | 0 | 0 |

Utilisasi penentu = **1,039182**; faktor serap = min(1; 1,039182 ÷ 0,85) = **1**.

| Produk | Jam mesin | Jam orang |
|---|---|---|
| produk kualitas utama | 194,5780 | 358,7259 |
| produk blending kualitas rendah | 79,7636 | 139,2852 |
| Jumlah | 274,3416 | 498,0111 |

### 4.3 Produk ikutan (K-23a, K-23b, K-15)
- Terbentuk = 18.391,59 × 0,03 + 17.472,01 × 0,04 + 7.330,25 × 0,05 + 6.817,13 × 0,06 = **2.026,1684** ton; NRV = 350.000 × (1 − 0,1) = 315.000,00; nilai masuk = 638.243.054,41.
- Target stok = terbentuk bulan berikut 2.373,1297 × 15 ÷ 28 = 1.271,3195; terjual = 980,4041 + 2.026,1684 − 1.271,3195 = **1.735,2530**; rata-rata = (302.161.515,83 + 638.243.054,41) ÷ (980,4041 + 2.026,1684) = 312.782,934370; beban pokok = **542.757.529,66**; saldo akhir 1.271,3195 ton, **397.647.040,58**. Penjualan = 1.735,2530 × 350.000 = **607.338.554,97**; beban olah dan jual = 60.733.855,50.
- Kredit per produk: produk kualitas utama = 1.250,6280 × 315.000,00 = **393.947.826,85**; produk blending kualitas rendah = 775,5404 × 315.000,00 = **244.295.227,56**.

### 4.4 Jasa kontraktor (K-24..K-27) dan energi (K-28)
- Harga jasa penambangan = 7,4 × 32.000 × (1 + 0,02) + 22.000 = 241.536,00 + 22.000 = **263.536,00** per ton; pemakaian = 25.721,8381 ton masuk penggalian; pembelian = **6.778.630.333,24**.
- Jasa angkutan = 22.036,0829 ton produksi × 95.000 = **2.093.427.880,18**. Jumlah pembelian jasa 8.872.058.213,42.
- Energi **produk kualitas utama** = 17.472,0091 × (0,9 × 13.500 + 2,5 × 1.450) × 1,010025 = **278.384.043,95**.
- Energi **produk blending kualitas rendah** = 6.817,1321 × (1 × 13.500 + 2,8 × 1.450) × 1,010025 = **120.908.920,86**.

### 4.5 SDM (K-51..K-58), indeks upah 1,05
Upah harian = jam orang hauling 88,8387 × 25.000 × 1,05 = 2.332.015,07; borongan = 22.036,0829 × 1.200 × 1,05 = 27.765.464,52; upah harian dan borongan engine = **30.097.479,58**; + biaya shift 63.000.000,00 = 93.097.479,58 (lapis umum).

| Kelompok | Dasar upah | Gaji bulanan | Upah harian, borongan, shift | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | THR dibayar | Utang THR akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 6.300.000 | 194.040.000,00 | 93.097.479,58 | 14.700.000,00 | 14.700.000,00 | 18.063.360,00 | **334.600.839,58** | 51.274.549,93 | 6.451.200,00 | 0,00 | 174.400.000,00 |
| TIDAK_LANGSUNG | 5.355.000 | 56.227.500,00 | 0,00 | 4.462.500,00 | 4.462.500,00 | 5.483.520,00 | **70.636.020,00** | 10.040.625,00 | 1.958.400,00 | 0,00 | 53.925.000,00 |
| STAF_PABRIK | 10.500.000 | 84.000.000,00 | 0,00 | 7.000.000,00 | 7.000.000,00 | 8.521.600,00 | **106.521.600,00** | 15.000.000,00 | 3.043.428,57 | 0,00 | 84.000.000,00 |
| JUAL | 10.500.000 | 31.500.000,00 | 0,00 | 2.625.000,00 | 2.625.000,00 | 3.195.600,00 | **39.945.600,00** | 5.625.000,00 | 1.141.285,71 | 0,00 | 31.250.000,00 |
| UMUM | 12.600.000 | 126.000.000,00 | 0,00 | 10.500.000,00 | 10.500.000,00 | 12.142.400,00 | **159.142.400,00** | 22.500.000,00 | 4.336.571,43 | 0,00 | 116.000.000,00 |

### 4.6 Aset tetap, sewa, prepaid, properti tambang, reklamasi (K-39, K-39a, K-60..K-65)
| Aset | Harga awal | Capex | Pindah AdP | Penyusutan | Harga akhir | Akumulasi akhir | AdP akhir | Laba pelepasan |
|---|---|---|---|---|---|---|---|---|
| crusher dan conveyor | 25.000.000.000 | 0 | 0 | 208.333.333,33 | 25.000.000.000 | 8.416.666.666,67 | 0 | 0,00 |
| genset baru | 0 | 500.000.000 | 1.500.000.000 | 14.583.333,33 | 1.500.000.000 | 14.583.333,33 | 0 | 0,00 |
| kendaraan sarana tambang | 2.000.000.000 | 0 | 0 | 30.000.000,00 | 2.000.000.000 | 860.000.000,00 | 0 | 0,00 |
| peralatan kantor | 300.000.000 | 0 | 0 | 8.333.333,33 | 300.000.000 | 166.666.666,67 | 0 | 0,00 |

- Sewa: liabilitas awal 0,00; penambahan 2.574.698.535,62; bunga 0,00; bayar 120.000.000; liabilitas akhir **2.454.698.535,62**; penyusutan hak guna 107.279.105,65 (nilai kini 2.574.698.535,62 ÷ 24); hak guna akhir **2.467.419.429,97**.
- Prepaid: 403.333.333,33 + 0 − (16.666.666,67 + 20.000.000,00) = **366.666.666,67**.
- Properti tambang: tarif deplesi = (60.536.447.974,77 + 500.000.000) ÷ 4.975.000 = **12.268,632759**; deplesi = × 24.289,1412 = **297.994.553,79**; saldo akhir **60.738.453.420,98**.
- Reklamasi: per ton = max(0; 42.000.000.000 − 30.067.016.847,09) ÷ 4.975.000 = **2.398,589578**; penambahan = × 24.289,1412 = **58.259.681,03**; akresi = 30.067.016.847,09 × 0,55% = **165.368.592,66**; pencairan 100.000.000; saldo akhir **30.190.645.120,77**.
- Royalti = 7% × 1.020.000 × 18.000 = **1.285.200.000,00**; utang akhir = × 20 ÷ 28 = **918.000.000,00**; disetor 1.457.845.161,29.

### 4.7 Pool overhead dan alokasi (K-29..K-32)
| Pool (bagian dasar) | Nilai | Variabel | Tetap | Tetap terserap | Menganggur | Alokasi produk kualitas utama | Alokasi produk blending kualitas rendah |
|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 70.636.020,00 | 14.127.204,00 | 56.508.816,00 | 56.508.816,00 | 0,00 | 50.880.334,71 | 19.755.685,29 |
| staf pabrik | 106.521.600,00 | 0,00 | 106.521.600,00 | 106.521.600,00 | 0,00 | 76.729.332,46 | 29.792.267,54 |
| penyusutan pabrik | 330.195.772,32 | 0,00 | 330.195.772,32 | 330.195.772,32 | 0,00 | 234.192.858,81 | 96.002.913,51 |
| listrik pabrik | 60.601.500,00 | 36.360.900,00 | 24.240.600,00 | 24.240.600,00 | 0,00 | 42.981.890,51 | 17.619.609,49 |
| air dan utilitas | 8.080.200,00 | 4.040.100,00 | 4.040.100,00 | 4.040.100,00 | 0,00 | 5.730.918,73 | 2.349.281,27 |
| pemeliharaan mesin | 151.503.750,00 | 60.601.500,00 | 90.902.250,00 | 90.902.250,00 | 0,00 | 107.454.726,28 | 44.049.023,72 |
| pemeliharaan bangunan | 20.200.500,00 | 0,00 | 20.200.500,00 | 20.200.500,00 | 0,00 | 14.428.928,57 | 5.771.571,43 |
| rumah tangga pabrik | 30.300.750,00 | 0,00 | 30.300.750,00 | 30.300.750,00 | 0,00 | 21.826.149,07 | 8.474.600,93 |
| mutu dan sanitasi | 45.451.125,00 | 13.635.337,50 | 31.815.787,50 | 31.815.787,50 | 0,00 | 32.922.631,13 | 12.528.493,87 |
| asuransi pabrik | 25.250.625,00 | 0,00 | 25.250.625,00 | 25.250.625,00 | 0,00 | 17.909.121,05 | 7.341.503,95 |
| **Jumlah** | 848.741.842,32 | 128.765.041,50 | 719.976.800,82 | 719.976.800,82 | **0,00** | **605.056.891,32** | **243.684.951,00** |

Penyusutan pabrik = aset PABRIK 222.916.666,67 + hak guna 107.279.105,65. Bagian mengikuti kegiatan = tarif × 274,3416 jam × 1,010025: listrik pabrik 41.563.782,36; air dan utilitas 2.770.918,82; pemeliharaan mesin 110.836.752,96; jumlah 155.171.454,14, dibagi menurut jam mesin: produk kualitas utama 110.056.062,18; produk blending kualitas rendah 45.115.391,96.

### 4.8 Biaya produksi, WIP, barang jadi, beban pokok (K-33..K-37)
- **produk kualitas utama**: jasa 6.363.225.174,56 + upah langsung (334.600.839,58 × 358,7259 ÷ 498,0111 = 241.018.714,16) + energi 278.384.043,95 + overhead 715.112.953,51 − kredit ikutan 393.947.826,85 = **7.203.793.059,32**; WIP akhir = × 3 ÷ 28 = 771.834.970,64; biaya selesai 7.025.375.322,85; biaya per ton = (1.828.192.933,33 + 7.025.375.322,85) ÷ (4.193,5484 + 15.961,8894) = **439.264,497715**; beban pokok = 13.000 × = **5.710.438.470,30**; susut opname 5.526.230,78; saldo barang jadi **3.137.603.555,11**.
- **produk blending kualitas rendah**: jasa 2.508.833.038,86 + upah langsung (334.600.839,58 × 139,2852 ÷ 498,0111 = 93.582.125,43) + energi 120.908.920,86 + overhead 288.800.342,95 − kredit ikutan 244.295.227,56 = **2.767.829.200,54**; WIP akhir = × 3 ÷ 28 = 296.553.128,63; biaya selesai 2.700.452.342,13; biaya per ton = (849.632.028,08 + 2.700.452.342,13) ÷ (1.935,4839 + 6.074,1935) = **443.224,387742**; beban pokok = 5.000 × = **2.216.121.938,71**; susut opname 4.289.268,27; saldo barang jadi **1.329.673.163,23**.
- Beban pokok penjualan = produk 7.926.560.409,01 + menganggur 0,00 + susut 9.815.499,05 + ikutan 542.757.529,66 + royalti 1.285.200.000,00 + deplesi 297.994.553,79 + reklamasi 58.259.681,03 = **10.120.587.672,53**.

### 4.9 Pendapatan dan laba rugi (K-10..K-16, K-40..K-45, K-83, K-100)
| Produk | Kanal | Kotor | Potongan | Klaim | Neto |
|---|---|---|---|---|---|
| produk kualitas utama | kontrak pembeli utama | 11.000 × 884.000,00 = 9.724.000.000,00 | 48.620.000,00 | 0,00 | **9.675.380.000,00** |
| produk kualitas utama | pembeli spot | 2.000 × 910.520,00 = 1.821.040.000,00 | 0,00 | 14.568.320,00 | **1.806.471.680,00** |
| produk blending kualitas rendah | kontrak pembeli utama | 3.500 × 716.380,00 = 2.507.330.000,00 | 12.536.650,00 | 0,00 | **2.494.793.350,00** |
| produk blending kualitas rendah | pembeli spot | 1.500 × 738.310,00 = 1.107.465.000,00 | 0,00 | 8.859.720,00 | **1.098.605.280,00** |

- Pendapatan bersih = neto 15.075.250.310,00 + produk ikutan 607.338.554,97 = **15.682.588.864,97**.
- Beban penjualan = kirim 305.000.000,00 + komisi 29.050.769,60 + promosi 5.050.125,00 + SDM JUAL 39.945.600,00 + penyusutan JUAL 30.000.000,00 + beban kerugian piutang (89.643.899,16 − 106.928.692,23 = -17.284.793,06) + olah ikutan 60.733.855,50 = **452.495.557,03**.
- Beban umum = tunai 89.892.225,00 + SDM UMUM 159.142.400,00 + penyusutan UMUM 8.333.333,33 + imbalan 15.000.000 + amortisasi 36.666.666,67 = **309.034.625,00**.
- Lain-lain = laba pelepasan 0,00 + input 10.000.000 = **10.000.000,00**. Laba usaha = **4.810.471.010,41**; penyusutan total (aset 261.250.000,00 + hak guna 107.279.105,65 + deplesi 297.994.553,79) = 666.523.659,44; EBITDA **5.476.994.669,85**.
- Beban keuangan = bunga KI (19.500.000.000 × 1%) 195.000.000,00 + bunga RK (0,00 × 1,25%) 0,00 + bunga sewa 0,00 + akresi 165.368.592,66 − pendapatan bunga 6.000.000 = **354.368.592,66**.
- Laba sebelum pajak **4.456.102.417,75**; PKP kumulatif 11.126.837.913,79; PPh tahun berjalan × 22% = 2.447.904.341,03; beban pajak kini **986.942.531,90**; laba bersih **3.469.159.885,84**.

### 4.10 Pajak dan modal kerja (K-80..K-96)
- PPN keluaran = (15.075.250.310,00 + 607.338.554,97) × 11% = **1.725.084.775,15**. Dasar non-bahan = tunai umum 89.892.225,00 + overhead tunai 496.559.904,14 + energi 399.292.964,81 + kirim 305.000.000,00 + promosi 5.050.125,00 + olah ikutan 60.733.855,50 = **1.356.529.074,45**.
- PPN masukan = (jasa 8.872.058.213,42 + 1.356.529.074,45 + capex aset 500.000.000 + properti tambang 500.000.000) × 11% × 95% = **1.173.387.371,58**. Setoran 1.148.903.127,12. Saldo PPN = 1.148.903.127,12 + 1.725.084.775,15 − 1.173.387.371,58 − 1.148.903.127,12 = **551.697.403,56**.
- Utang PPh = 1.060.961.809,13 + 986.942.531,90 − 400.000.000 = **1.647.904.341,03**.
- Piutang: kontrak pembeli utama 12.170.173.350,00 × 1,11 × 30 ÷ 28 = 14.473.813.305,54; pembeli spot 2.905.076.960,00 × 1,11 × 15 ÷ 28 = 1.727.483.263,71. Utang bahan = 8.872.058.213,42 × 1,1045 × 30 ÷ 28 = 10.499.130.317,92; utang lain = 1.356.529.074,45 × 1,1045 × 20 ÷ 28 = 1.070.204.544,81; akrual = (89.892.225,00 + 496.559.904,14 + 399.292.964,81) × 5 ÷ 28 = 176.025.909,63; imbalan kerja 2.010.000.000.
- Aset modal kerja = piutang 16.201.296.569,25 − cadangan 89.643.899,16 + persediaan (WIP 1.068.388.099,27 + jadi 4.467.276.718,33 + ikutan 397.647.040,58) + prepaid 366.666.666,67 = **22.411.631.194,93**.
- Liabilitas modal kerja = 10.499.130.317,92 + 1.070.204.544,81 + akrual 176.025.909,63 + THR 459.575.000,00 + gaji 104.440.174,93 + BPJS 16.930.885,71 + bonus 78.575.000,00 + imbalan 2.010.000.000 + PPh 1.647.904.341,03 + PPN 551.697.403,56 + reklamasi 30.190.645.120,77 + royalti 918.000.000,00 = **47.723.128.698,37**.

### 4.11 Arus kas dan neraca (K-71, K-102, K-103)
- Operasi = 3.469.159.885,84 + penyusutan 666.523.659,44 − laba pelepasan 0,00 − (22.411.631.194,93 − 23.176.660.108,53) + (47.723.128.698,37 − 45.231.212.190,43) = **7.392.628.966,82**.
- Investasi = hasil 0 − capex 500.000.000 − properti tambang 500.000.000 = **-1.000.000.000,00**. Pendanaan sebelum RK = − angsuran 500.000.000 − pokok sewa 120.000.000,00 − dividen 0 = **-620.000.000,00**.
- Kas sebelum RK = 14.942.344.460,71 + 7.392.628.966,82 + -1.000.000.000,00 + -620.000.000,00 = 20.714.973.427,54; RK dilunasi 0,00; pendanaan **-620.000.000,00**; kas akhir **20.714.973.427,54** (metode langsung 20.714.973.427,54).
- Aset = kas + MK aset + aset tetap neto (28.800.000.000 − 9.457.916.666,67) + AdP 0 + hak guna 2.467.419.429,97 + properti tambang 60.738.453.420,98 = **125.674.560.806,75**; liabilitas = MK liab + KI 19.000.000.000 + RK 0,00 + sewa 2.454.698.535,62 = **69.177.827.233,99**; ekuitas = modal + saldo laba (18.027.573.686,91 + 3.469.159.885,84 − 0) = **56.496.733.572,76**.

## 5. Hitungan tangan Maret 2027 (2027-03, 31 hari, 26 hari kerja)

### 5.1 Rencana barang jadi dan alur massa (K-23, K-21)
- **produk kualitas utama**: jual 20.000; target stok = jual bulan itu sendiri (K-03) 20.000 × 10 ÷ 31 = 6.451,6129; dihapus = 7.142,8571 × 0,003 = 21,4286; produksi = 20.000 + 6.451,6129 + 21,4286 − 7.142,8571 = **19.330,1843**; stok akhir 6.451,6129.
- **produk blending kualitas rendah**: jual 7.000; target stok = jual bulan itu sendiri (K-03) 7.000 × 12 ÷ 31 = 2.709,6774; dihapus = 3.000,0000 × 0,005 = 15,0000; produksi = 7.000 + 2.709,6774 + 15,0000 − 3.000,0000 = **6.724,6774**; stok akhir 2.709,6774.

| Produk | Tahap | Ton masuk = keluar ÷ rendemen | Keluar bagus | Produk ikutan | Susut (memo) |
|---|---|---|---|---|---|
| produk kualitas utama | penggalian dan grade control | 21.158,9711 ÷ 0,95 = **22.272,6012** | 21.158,9711 | 668,1780 | 445,4520 |
| produk kualitas utama | crushing screening dan blending | 19.466,2534 ÷ 0,92 = **21.158,9711** | 19.466,2534 | 846,3588 | 846,3588 |
| produk kualitas utama | hauling dan stockpile pelabuhan | 19.368,9222 ÷ 0,995 = **19.466,2534** | 19.368,9222 | 0,0000 | 97,3313 |
| produk kualitas utama | pemuatan dan tonase final | 19.330,1843 ÷ 0,998 = **19.368,9222** | 19.330,1843 | 0,0000 | 38,7378 |
| produk blending kualitas rendah | penggalian dan grade control | 7.547,1771 ÷ 0,93 = **8.115,2442** | 7.547,1771 | 405,7622 | 162,3049 |
| produk blending kualitas rendah | crushing screening dan blending | 6.792,4594 ÷ 0,9 = **7.547,1771** | 6.792,4594 | 452,8306 | 301,8871 |
| produk blending kualitas rendah | hauling dan stockpile pelabuhan | 6.744,9122 ÷ 0,993 = **6.792,4594** | 6.744,9122 | 0,0000 | 47,5472 |
| produk blending kualitas rendah | pemuatan dan tonase final | 6.724,6774 ÷ 0,997 = **6.744,9122** | 6.724,6774 | 0,0000 | 20,2347 |

Ton ROM (keluar penggalian, semua produk) = **28.706,1482**.

### 5.2 Jam, utilisasi, shift tambahan (K-20, K-22, K-22a, K-31)
| Tahap | Jam per shift = hari kerja × jam × lini × (1 − henti) | Jam tersedia shift dasar | Jam mesin | Utilisasi | Kekurangan | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|---|---|
| penggalian dan grade control | 26 × 10 × 3 × 0,8 = 624,00 | 1.248,00 | 0,0000 | 0 | 0,0000 | 0 | 0 |
| crushing screening dan blending | 26 × 10 × 1 × 0,85 = 221,00 | 221,00 | 225,6545 | 1,021061 | 4,6545 | min(1; ⌈0,021061⌉) = **1** | 1 × 60.000.000 × 1,05 = 63.000.000,00 |
| hauling dan stockpile pelabuhan | 26 × 10 × 1 × 0,9 = 234,00 | 234,00 | 65,6468 | 0,280542 | 0,0000 | 0 | 0 |
| pemuatan dan tonase final | 26 × 10 × 1 × 0,9 = 234,00 | 234,00 | 32,6423 | 0,139497 | 0,0000 | 0 | 0 |

Utilisasi penentu = **1,021061**; faktor serap = min(1; 1,021061 ÷ 0,85) = **1**.

| Produk | Jam mesin | Jam orang |
|---|---|---|
| produk kualitas utama | 235,6381 | 434,4246 |
| produk blending kualitas rendah | 88,3054 | 154,2012 |
| Jumlah | 323,9435 | 588,6258 |

### 5.3 Produk ikutan (K-23a, K-23b, K-15)
- Terbentuk = 22.272,60 × 0,03 + 21.158,97 × 0,04 + 8.115,24 × 0,05 + 7.547,18 × 0,06 = **2.373,1297** ton; NRV = 350.000 × (1 − 0,1) = 315.000,00; nilai masuk = 747.535.860,07.
- Target stok = terbentuk bulan itu sendiri (K-03) 2.373,1297 × 15 ÷ 31 = 1.148,2886; terjual = 1.271,3195 + 2.373,1297 − 1.148,2886 = **2.496,1606**; rata-rata = (397.647.040,58 + 747.535.860,07) ÷ (1.271,3195 + 2.373,1297) = 314.226,605013; beban pokok = **784.360.081,24**; saldo akhir 1.148,2886 ton, **360.822.819,41**. Penjualan = 2.496,1606 × 350.000 = **873.656.221,51**; beban olah dan jual = 87.365.622,15.
- Kredit per produk: produk kualitas utama = 1.514,5369 × 315.000,00 = **477.079.117,57**; produk blending kualitas rendah = 858,5928 × 315.000,00 = **270.456.742,50**.

### 5.4 Jasa kontraktor (K-24..K-27) dan energi (K-28)
- Harga jasa penambangan = 6,8 × 32.000 × (1 + 0,035) + 22.000 = 225.216,00 + 22.000 = **247.216,00** per ton; pemakaian = 30.387,8454 ton masuk penggalian; pembelian = **7.512.361.579,79**.
- Jasa angkutan = 26.054,8618 ton produksi × 95.000 = **2.475.211.866,36**. Jumlah pembelian jasa 9.987.573.446,15.
- Energi **produk kualitas utama** = 21.158,9711 × (0,9 × 14.200 + 2,5 × 1.450) × 1,015075125 = **352.345.692,13**.
- Energi **produk blending kualitas rendah** = 7.547,1771 × (1 × 14.200 + 2,8 × 1.450) × 1,015075125 = **139.888.978,36**.

### 5.5 SDM (K-51..K-58), indeks upah 1,05
Upah harian = jam orang hauling 105,0349 × 25.000 × 1,05 = 2.757.164,85; borongan = 26.054,8618 × 1.200 × 1,05 = 32.829.125,81; upah harian dan borongan engine = **35.586.290,65**; + biaya shift 63.000.000,00 = 98.586.290,65 (lapis umum).

| Kelompok | Dasar upah | Gaji bulanan | Upah harian, borongan, shift | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | THR dibayar | Utang THR akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 6.300.000 | 194.040.000,00 | 98.586.290,65 | 14.700.000,00 | 14.700.000,00 | 18.063.360,00 | **340.089.650,65** | 47.197.788,81 | 5.826.890,32 | 189.100.000,00 | 0,00 |
| TIDAK_LANGSUNG | 5.355.000 | 56.227.500,00 | 0,00 | 4.462.500,00 | 4.462.500,00 | 5.483.520,00 | **70.636.020,00** | 9.068.951,61 | 1.768.877,42 | 58.387.500,00 | 0,00 |
| STAF_PABRIK | 10.500.000 | 84.000.000,00 | 0,00 | 7.000.000,00 | 7.000.000,00 | 8.521.600,00 | **106.521.600,00** | 13.548.387,10 | 2.748.903,23 | 91.000.000,00 | 0,00 |
| JUAL | 10.500.000 | 31.500.000,00 | 0,00 | 2.625.000,00 | 2.625.000,00 | 3.195.600,00 | **39.945.600,00** | 5.080.645,16 | 1.030.838,71 | 33.875.000,00 | 0,00 |
| UMUM | 12.600.000 | 126.000.000,00 | 0,00 | 10.500.000,00 | 10.500.000,00 | 12.142.400,00 | **159.142.400,00** | 20.322.580,65 | 3.916.903,23 | 126.500.000,00 | 0,00 |

### 5.6 Aset tetap, sewa, prepaid, properti tambang, reklamasi (K-39, K-39a, K-60..K-65)
| Aset | Harga awal | Capex | Pindah AdP | Penyusutan | Harga akhir | Akumulasi akhir | AdP akhir | Laba pelepasan |
|---|---|---|---|---|---|---|---|---|
| crusher dan conveyor | 25.000.000.000 | 0 | 0 | 208.333.333,33 | 25.000.000.000 | 8.625.000.000,00 | 0 | 0,00 |
| genset baru | 1.500.000.000 | 0 | 0 | 14.583.333,33 | 1.500.000.000 | 29.166.666,67 | 0 | 0,00 |
| kendaraan sarana tambang | 2.000.000.000 | 0 | 0 | 0,00 | 0 | 0,00 | 0 | -40.000.000,00 |
| peralatan kantor | 300.000.000 | 0 | 0 | 8.333.333,33 | 300.000.000 | 175.000.000,00 | 0 | 0,00 |

- Sewa: liabilitas awal 2.454.698.535,62; penambahan 0,00; bunga 24.546.985,36; bayar 120.000.000; liabilitas akhir **2.359.245.520,98**; penyusutan hak guna 107.279.105,65 (nilai kini 2.574.698.535,62 ÷ 24); hak guna akhir **2.360.140.324,32**.
- Prepaid: 366.666.666,67 + 0 − (16.666.666,67 + 20.000.000,00) = **330.000.000,00**.
- Properti tambang: tarif deplesi = (60.738.453.420,98 + 1.200.000.000) ÷ 4.955.000 = **12.500,192416**; deplesi = × 28.706,1482 = **358.832.376,19**; saldo akhir **61.579.621.044,79**.
- Reklamasi: per ton = max(0; 42.000.000.000 − 30.190.645.120,77) ÷ 4.955.000 = **2.383,320864**; penambahan = × 28.706,1482 = **68.415.961,95**; akresi = 30.190.645.120,77 × 0,55% = **166.048.548,16**; pencairan 250.000.000; saldo akhir **30.175.109.630,89**.
- Royalti = 7% × 1.080.000 × 27.000 = **2.041.200.000,00**; utang akhir = × 20 ÷ 31 = **1.316.903.225,81**; disetor 1.642.296.774,19.

### 5.7 Pool overhead dan alokasi (K-29..K-32)
| Pool (bagian dasar) | Nilai | Variabel | Tetap | Tetap terserap | Menganggur | Alokasi produk kualitas utama | Alokasi produk blending kualitas rendah |
|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 70.636.020,00 | 14.127.204,00 | 56.508.816,00 | 56.508.816,00 | 0,00 | 52.131.636,21 | 18.504.383,79 |
| staf pabrik | 106.521.600,00 | 0,00 | 106.521.600,00 | 106.521.600,00 | 0,00 | 78.616.339,08 | 27.905.260,92 |
| penyusutan pabrik | 330.195.772,32 | 0,00 | 330.195.772,32 | 330.195.772,32 | 0,00 | 240.186.011,54 | 90.009.760,78 |
| listrik pabrik | 60.904.507,50 | 36.542.704,50 | 24.361.803,00 | 24.361.803,00 | 0,00 | 44.302.235,12 | 16.602.272,38 |
| air dan utilitas | 8.120.601,00 | 4.060.300,50 | 4.060.300,50 | 4.060.300,50 | 0,00 | 5.906.964,68 | 2.213.636,32 |
| pemeliharaan mesin | 152.261.268,75 | 60.904.507,50 | 91.356.761,25 | 91.356.761,25 | 0,00 | 110.755.587,80 | 41.505.680,95 |
| pemeliharaan bangunan | 20.301.502,50 | 0,00 | 20.301.502,50 | 20.301.502,50 | 0,00 | 14.501.073,21 | 5.800.429,29 |
| rumah tangga pabrik | 30.452.253,75 | 0,00 | 30.452.253,75 | 30.452.253,75 | 0,00 | 22.474.734,76 | 7.977.518,99 |
| mutu dan sanitasi | 45.678.380,62 | 13.703.514,19 | 31.974.866,44 | 31.974.866,44 | 0,00 | 33.888.935,04 | 11.789.445,58 |
| asuransi pabrik | 25.376.878,12 | 0,00 | 25.376.878,12 | 25.376.878,12 | 0,00 | 18.459.264,63 | 6.917.613,49 |
| **Jumlah** | 850.448.784,57 | 129.338.230,69 | 721.110.553,88 | 721.110.553,88 | **0,00** | **621.222.782,10** | **229.226.002,46** |

Penyusutan pabrik = aset PABRIK 222.916.666,67 + hak guna 107.279.105,65. Bagian mengikuti kegiatan = tarif × 323,9435 jam × 1,015075125: listrik pabrik 49.324.053,44; air dan utilitas 3.288.270,23; pemeliharaan mesin 131.530.809,18; jumlah 184.143.132,85, dibagi menurut jam mesin: produk kualitas utama 133.946.610,89; produk blending kualitas rendah 50.196.521,96.

### 5.8 Biaya produksi, WIP, barang jadi, beban pokok (K-33..K-37)
- **produk kualitas utama**: jasa 7.342.510.888,24 + upah langsung (340.089.650,65 × 434,4246 ÷ 588,6258 = 250.997.011,83) + energi 352.345.692,13 + overhead 755.169.392,99 − kredit ikutan 477.079.117,57 = **8.223.943.867,63**; WIP akhir = × 3 ÷ 31 = 795.865.535,58; biaya selesai 8.199.913.302,69; biaya per ton = (3.137.603.555,11 + 8.199.913.302,69) ÷ (7.142,8571 + 19.330,1843) = **428.266,501552**; beban pokok = 20.000 × = **8.565.330.031,05**; susut opname 9.177.139,32; saldo barang jadi **2.763.009.687,43**.
- **produk blending kualitas rendah**: jasa 2.645.062.557,90 + upah langsung (340.089.650,65 × 154,2012 ÷ 588,6258 = 89.092.638,83) + energi 139.888.978,36 + overhead 279.422.524,42 − kredit ikutan 270.456.742,50 = **2.883.009.957,01**; WIP akhir = × 3 ÷ 31 = 279.000.963,58; biaya selesai 2.900.562.122,06; biaya per ton = (1.329.673.163,23 + 2.900.562.122,06) ÷ (3.000,0000 + 6.724,6774) = **435.000,062508**; beban pokok = 7.000 × = **3.045.000.437,55**; susut opname 6.525.000,94; saldo barang jadi **1.178.709.846,79**.
- Beban pokok penjualan = produk 11.610.330.468,60 + menganggur 0,00 + susut 15.702.140,26 + ikutan 784.360.081,24 + royalti 2.041.200.000,00 + deplesi 358.832.376,19 + reklamasi 68.415.961,95 = **14.878.841.028,24**.

### 5.9 Pendapatan dan laba rugi (K-10..K-16, K-40..K-45, K-83, K-100)
| Produk | Kanal | Kotor | Potongan | Klaim | Neto |
|---|---|---|---|---|---|
| produk kualitas utama | kontrak pembeli utama | 16.000 × 936.000,00 = 14.976.000.000,00 | 74.880.000,00 | 0,00 | **14.901.120.000,00** |
| produk kualitas utama | pembeli spot | 4.000 × 964.080,00 = 3.856.320.000,00 | 0,00 | 30.850.560,00 | **3.825.469.440,00** |
| produk blending kualitas rendah | kontrak pembeli utama | 4.500 × 758.520,00 = 3.413.340.000,00 | 17.066.700,00 | 0,00 | **3.396.273.300,00** |
| produk blending kualitas rendah | pembeli spot | 2.500 × 781.740,00 = 1.954.350.000,00 | 0,00 | 15.634.800,00 | **1.938.715.200,00** |

- Pendapatan bersih = neto 24.061.577.940,00 + produk ikutan 873.656.221,51 = **24.935.234.161,51**.
- Beban penjualan = kirim 470.000.000,00 + komisi 57.641.846,40 + promosi 5.075.375,62 + SDM JUAL 39.945.600,00 + penyusutan JUAL 0,00 + beban kerugian piutang (129.233.958,94 − 89.643.899,16 = 39.590.059,77) + olah ikutan 87.365.622,15 = **699.618.503,95**.
- Beban umum = tunai 90.341.686,12 + SDM UMUM 159.142.400,00 + penyusutan UMUM 8.333.333,33 + imbalan 15.000.000 + amortisasi 36.666.666,67 = **309.484.086,12**.
- Lain-lain = laba pelepasan -40.000.000,00 + input 0 = **-40.000.000,00**. Laba usaha = **9.007.290.543,20**; penyusutan total (aset 231.250.000,00 + hak guna 107.279.105,65 + deplesi 358.832.376,19) = 697.361.481,84; EBITDA **9.704.652.025,04**.
- Beban keuangan = bunga KI (19.000.000.000 × 1%) 190.000.000,00 + bunga RK (0,00 × 1,25%) 0,00 + bunga sewa 24.546.985,36 + akresi 166.048.548,16 − pendapatan bunga 6.000.000 = **374.595.533,52**.
- Laba sebelum pajak **8.632.695.009,68**; PKP kumulatif 19.789.532.923,47; PPh tahun berjalan × 22% = 4.353.697.243,16; beban pajak kini **1.905.792.902,13**; laba bersih **6.726.902.107,55**.

### 5.10 Pajak dan modal kerja (K-80..K-96)
- PPN keluaran = (24.061.577.940,00 + 873.656.221,51) × 11% = **2.742.875.757,77**. Dasar non-bahan = tunai umum 90.341.686,12 + overhead tunai 527.238.525,10 + energi 492.234.670,49 + kirim 470.000.000,00 + promosi 5.075.375,62 + olah ikutan 87.365.622,15 = **1.672.255.879,49**.
- PPN masukan = (jasa 9.987.573.446,15 + 1.672.255.879,49 + capex aset 0 + properti tambang 1.200.000.000) × 11% × 95% = **1.343.852.164,53**. Setoran 551.697.403,56. Saldo PPN = 551.697.403,56 + 2.742.875.757,77 − 1.343.852.164,53 − 551.697.403,56 = **1.399.023.593,24**.
- Utang PPh = 1.647.904.341,03 + 1.905.792.902,13 − 400.000.000 = **3.153.697.243,16**.
- Piutang: kontrak pembeli utama 18.297.393.300,00 × 1,11 × 30 ÷ 31 = 19.654.941.835,16; pembeli spot 5.764.184.640,00 × 1,11 × 15 ÷ 31 = 3.095.924.976,00. Utang bahan = 9.987.573.446,15 × 1,1045 × 30 ÷ 31 = 10.675.427.294,78; utang lain = 1.672.255.879,49 × 1,1045 × 20 ÷ 31 = 1.191.617.173,48; akrual = (90.341.686,12 + 527.238.525,10 + 492.234.670,49) × 5 ÷ 31 = 179.002.400,28; imbalan kerja 2.025.000.000.
- Aset modal kerja = piutang 22.750.866.811,16 − cadangan 129.233.958,94 + persediaan (WIP 1.074.866.499,16 + jadi 3.941.719.534,23 + ikutan 360.822.819,41) + prepaid 330.000.000,00 = **28.329.041.705,02**.
- Liabilitas modal kerja = 10.675.427.294,78 + 1.191.617.173,48 + akrual 179.002.400,28 + THR 0,00 + gaji 95.218.353,33 + BPJS 15.292.412,90 + bonus 117.862.500,00 + imbalan 2.025.000.000 + PPh 3.153.697.243,16 + PPN 1.399.023.593,24 + reklamasi 30.175.109.630,89 + royalti 1.316.903.225,81 = **50.344.153.827,87**.

### 5.11 Arus kas dan neraca (K-71, K-102, K-103)
- Operasi = 6.726.902.107,55 + penyusutan 697.361.481,84 − laba pelepasan -40.000.000,00 − (28.329.041.705,02 − 22.411.631.194,93) + (50.344.153.827,87 − 47.723.128.698,37) = **4.167.878.208,80**.
- Investasi = hasil 1.100.000.000 − capex 0 − properti tambang 1.200.000.000 = **-100.000.000,00**. Pendanaan sebelum RK = − angsuran 500.000.000 − pokok sewa 95.453.014,64 − dividen 8.000.000.000 = **-8.595.453.014,64**.
- Kas sebelum RK = 20.714.973.427,54 + 4.167.878.208,80 + -100.000.000,00 + -8.595.453.014,64 = 16.187.398.621,69; RK dilunasi 0,00; pendanaan **-8.595.453.014,64**; kas akhir **16.187.398.621,69** (metode langsung 16.187.398.621,69).
- Aset = kas + MK aset + aset tetap neto (26.800.000.000 − 8.829.166.666,67) + AdP 0 + hak guna 2.360.140.324,32 + properti tambang 61.579.621.044,79 = **126.427.035.029,16**; liabilitas = MK liab + KI 18.500.000.000 + RK 0,00 + sewa 2.359.245.520,98 = **71.203.399.348,85**; ekuitas = modal + saldo laba (21.496.733.572,76 + 6.726.902.107,55 − 8.000.000.000) = **55.223.635.680,31**.

## 6. Ringkasan kunci (dibulatkan, sama dengan `kunci.csv`)

| Pos | Label | 2027-01 | 2027-02 | 2027-03 |
|---|---|---|---|---|
| L1.13.PPH_YTD | PPh badan tahun berjalan | 1.460.961.809 | 2.447.904.341 | 4.353.697.243 |
| L1.13.PPH | Beban PPh badan bulan ini | 1.460.961.809 | 986.942.532 | 1.905.792.902 |
| L1.13.PAJAK_TANGGUHAN | Beban (manfaat) pajak tangguhan | 0 | 0 | 0 |
| L1.13.UTANG_PPH | Utang (lebih bayar) PPh badan | 1.060.961.809 | 1.647.904.341 | 3.153.697.243 |
| L1.13.PPH_FINAL | Beban PPh final | 0 | 0 | 0 |
| L1.13.SALDO_PPH_FINAL | Utang (dibayar di muka) PPh final | 0 | 0 | 0 |
| L1.13.PPN_KELUARAN | PPN keluaran | 2.279.613.856 | 1.725.084.775 | 2.742.875.758 |
| L1.13.DASAR_BELI_LAIN | Pembelian non-bahan kena PPN | 1.403.035.901 | 1.356.529.074 | 1.672.255.879 |
| L1.13.PPN_MASUKAN | PPN masukan | 1.130.710.729 | 1.173.387.372 | 1.343.852.165 |
| L1.13.SETOR_PPN | Setoran PPN | 1.200.000.000 | 1.148.903.127 | 551.697.404 |
| L1.13.SALDO_PPN | Saldo PPN kurang (lebih) bayar | 1.148.903.127 | 551.697.404 | 1.399.023.593 |
| L1.13.OCI_UKUR_ULANG | OCI pengukuran kembali imbalan kerja | 0 | 0 | 0 |
| L1.13.OCI_LINDUNG | OCI lindung nilai arus kas | 0 | 0 | 0 |
| L1.13.OCI | Penghasilan komprehensif lain | 0 | 0 | 0 |
| L1.13.AKUM_OCI | Akumulasi penghasilan komprehensif lain | 0 | 0 | 0 |
| L1.13.MODAL | Modal disetor | 35.000.000.000 | 35.000.000.000 | 35.000.000.000 |
| L1.13.SALDO_LABA | Saldo laba | 18.027.573.687 | 21.496.733.573 | 20.223.635.680 |
| L1.15.PENDAPATAN | Pendapatan bersih | 20.723.762.325 | 15.682.588.865 | 24.935.234.162 |
| L1.15.HPP | Beban pokok penjualan | 12.816.555.500 | 10.120.587.673 | 14.878.841.028 |
| L1.15.LABA_KOTOR | Laba kotor | 7.907.206.825 | 5.562.001.192 | 10.056.393.133 |
| L1.15.BEBAN_JUAL | Beban penjualan | 591.383.929 | 452.495.557 | 699.618.504 |
| L1.15.BEBAN_UMUM | Beban umum dan administrasi | 308.587.400 | 309.034.625 | 309.484.086 |
| L1.15.LAIN | Pendapatan (beban) lain-lain | 0 | 10.000.000 | -40.000.000 |
| L1.15.EBIT | Laba usaha | 7.007.235.496 | 4.810.471.010 | 9.007.290.543 |
| L1.15.PENY_TOTAL | Penyusutan | 510.218.692 | 666.523.659 | 697.361.482 |
| L1.15.EBITDA | Laba usaha sebelum penyusutan (EBITDA) | 7.517.454.188 | 5.476.994.670 | 9.704.652.025 |
| L1.15.KEUANGAN | Beban keuangan bersih | 396.500.000 | 354.368.593 | 374.595.534 |
| L1.15.LSP | Laba sebelum pajak | 6.610.735.496 | 4.456.102.418 | 8.632.695.010 |
| L1.15.LABA_BERSIH | Laba bersih | 5.149.773.687 | 3.469.159.886 | 6.726.902.108 |
| L1.15.LABA_KOMPREHENSIF | Laba komprehensif | 5.149.773.687 | 3.469.159.886 | 6.726.902.108 |
| L1.15.KAS | Kas dan setara kas | 14.942.344.461 | 20.714.973.428 | 16.187.398.622 |
| L1.15.MK_ASET | Aset modal kerja | 23.176.660.109 | 22.411.631.195 | 28.329.041.705 |
| L1.15.MK_LIAB | Liabilitas modal kerja | 45.231.212.190 | 47.723.128.698 | 50.344.153.828 |
| L1.15.TOTAL_ASET | Jumlah aset | 117.758.785.877 | 125.674.560.807 | 126.427.035.029 |
| L1.15.TOTAL_LIAB | Jumlah liabilitas | 64.731.212.190 | 69.177.827.234 | 71.203.399.349 |
| L1.15.EKUITAS | Ekuitas | 53.027.573.687 | 56.496.733.573 | 55.223.635.680 |
| L1.15.AK_OPERASI | Arus kas operasi | 8.242.344.461 | 7.392.628.967 | 4.167.878.209 |
| L1.15.AK_INVESTASI | Arus kas investasi | -1.800.000.000 | -1.000.000.000 | -100.000.000 |
| L1.15.AK_PENDANAAN_DASAR | Arus kas pendanaan sebelum rekening koran | -500.000.000 | -620.000.000 | -8.595.453.015 |
| L1.15.AK_PENDANAAN | Arus kas pendanaan | -3.500.000.000 | -620.000.000 | -8.595.453.015 |
| L1.15.ARUS_KAS_BERSIH | Arus kas bersih | 2.942.344.461 | 5.772.628.967 | -4.527.574.806 |
| AKUN:KAS | saldo akun TB | 14.942.344.461 | 20.714.973.428 | 16.187.398.622 |
| AKUN:PIUTANG | saldo akun TB | 19.077.675.486 | 16.201.296.569 | 22.750.866.811 |
| AKUN:CKPN | saldo akun TB | -106.928.692 | -89.643.899 | -129.233.959 |
| AKUN:PREPAID | saldo akun TB | 403.333.333 | 366.666.667 | 330.000.000 |
| AKUN:PERS_BAHAN | saldo akun TB | 0 | 0 | 0 |
| AKUN:PERS_WIP | saldo akun TB | 822.593.504 | 1.068.388.099 | 1.074.866.499 |
| AKUN:PERS_JADI | saldo akun TB | 2.677.824.961 | 4.467.276.718 | 3.941.719.534 |
| AKUN:PERS_IKUTAN | saldo akun TB | 302.161.516 | 397.647.041 | 360.822.819 |
| AKUN:ASET_TETAP | saldo akun TB | 27.300.000.000 | 28.800.000.000 | 26.800.000.000 |
| AKUN:AKUM | saldo akun TB | -9.196.666.667 | -9.457.916.667 | -8.829.166.667 |
| AKUN:ADP | saldo akun TB | 1.000.000.000 | 0 | 0 |
| AKUN:ROU | saldo akun TB | 0 | 2.467.419.430 | 2.360.140.324 |
| AKUN:K3_ASET_ENGINE | saldo akun TB | 60.536.447.975 | 60.738.453.421 | 61.579.621.045 |
| AKUN:UTANG_USAHA | saldo akun TB | -8.141.763.809 | -10.499.130.318 | -10.675.427.295 |
| AKUN:UTANG_LAIN | saldo akun TB | -999.776.227 | -1.070.204.545 | -1.191.617.173 |
| AKUN:AKRUAL | saldo akun TB | -148.628.905 | -176.025.910 | -179.002.400 |
| AKUN:UTANG_THR | saldo akun TB | -420.287.500 | -459.575.000 | 0 |
| AKUN:UTANG_GAJI | saldo akun TB | -83.648.892 | -104.440.175 | -95.218.353 |
| AKUN:UTANG_BPJS | saldo akun TB | -15.292.413 | -16.930.886 | -15.292.413 |
| AKUN:UTANG_BONUS | saldo akun TB | -39.287.500 | -78.575.000 | -117.862.500 |
| AKUN:LIAB_IMBALAN | saldo akun TB | -2.015.000.000 | -2.010.000.000 | -2.025.000.000 |
| AKUN:LIAB_SEWA | saldo akun TB | 0 | -2.454.698.536 | -2.359.245.521 |
| AKUN:UTANG_BANK | saldo akun TB | -19.500.000.000 | -19.000.000.000 | -18.500.000.000 |
| AKUN:UTANG_PPN | saldo akun TB | -2.279.613.856 | -2.855.795.504 | -5.046.973.858 |
| AKUN:PPN_MASUK | saldo akun TB | 1.130.710.729 | 2.304.098.100 | 3.647.950.265 |
| AKUN:UTANG_PPH | saldo akun TB | -1.460.961.809 | -2.447.904.341 | -4.353.697.243 |
| AKUN:PPH25 | saldo akun TB | 400.000.000 | 800.000.000 | 1.200.000.000 |
| AKUN:K3_PROVISI_ENGINE | saldo akun TB | -30.067.016.847 | -30.190.645.121 | -30.175.109.631 |
| AKUN:K3_UTANG_ROYALTI | saldo akun TB | -1.090.645.161 | -918.000.000 | -1.316.903.226 |
| AKUN:MODAL | saldo akun TB | -35.000.000.000 | -35.000.000.000 | -35.000.000.000 |
| AKUN:PENJUALAN | saldo akun TB | -20.021.750.000 | -35.181.585.000 | -59.381.595.000 |
| AKUN:POTONGAN | saldo akun TB | 78.449.000 | 139.605.650 | 231.552.350 |
| AKUN:KLAIM | saldo akun TB | 34.655.600 | 58.083.640 | 104.569.000 |
| AKUN:RETUR | saldo akun TB | 0 | 0 | 0 |
| AKUN:PDPT_SAMPINGAN | saldo akun TB | -815.116.925 | -1.422.455.480 | -2.296.111.701 |
| AKUN:HPP | saldo akun TB | 10.045.072.178 | 17.971.632.587 | 29.581.963.056 |
| AKUN:AFKIR | saldo akun TB | 14.642.235 | 24.457.734 | 40.159.874 |
| AKUN:IDLE | saldo akun TB | 33.001.214 | 33.001.214 | 33.001.214 |
| AKUN:VARIANS | saldo akun TB | 0 | 0 | 0 |
| AKUN:HPP_IKUTAN | saldo akun TB | 717.771.001 | 1.260.528.531 | 2.044.888.612 |
| AKUN:K3_ROYALTI | saldo akun TB | 1.690.500.000 | 2.975.700.000 | 5.016.900.000 |
| AKUN:K3_DEPLESI | saldo akun TB | 263.552.025 | 561.546.579 | 920.378.955 |
| AKUN:K3_BEBAN_PROVISI | saldo akun TB | 52.016.847 | 110.276.528 | 178.692.490 |
| AKUN:K3_AKRESI | saldo akun TB | 165.000.000 | 330.368.593 | 496.417.141 |
| AKUN:ENERGI | saldo akun TB | 354.580.563 | 753.873.528 | 1.246.108.198 |
| AKUN:OVH_LISTRIK | saldo akun TB | 97.206.333 | 199.371.616 | 309.600.177 |
| AKUN:OVH_AIR | saldo akun TB | 10.500.422 | 21.351.541 | 32.760.412 |
| AKUN:OVH_PEML_MESIN | saldo akun TB | 249.166.889 | 511.507.392 | 795.299.470 |
| AKUN:OVH_PEML_BANG | saldo akun TB | 20.100.000 | 40.300.500 | 60.602.003 |
| AKUN:OVH_RT_PABRIK | saldo akun TB | 30.150.000 | 60.450.750 | 90.903.004 |
| AKUN:OVH_MUTU | saldo akun TB | 45.225.000 | 90.676.125 | 136.354.506 |
| AKUN:OVH_ASURANSI_PABRIK | saldo akun TB | 25.125.000 | 50.375.625 | 75.752.503 |
| AKUN:GAJI_POKOK | saldo akun TB | 491.767.500 | 983.535.000 | 1.475.302.500 |
| AKUN:UPAH_HARIAN | saldo akun TB | 26.855.629 | 119.953.108 | 218.539.399 |
| AKUN:THR | saldo akun TB | 39.287.500 | 78.575.000 | 117.862.500 |
| AKUN:BONUS | saldo akun TB | 39.287.500 | 78.575.000 | 117.862.500 |
| AKUN:BPJS_KES | saldo akun TB | 18.618.000 | 37.236.000 | 55.854.000 |
| AKUN:BPJS_JHT | saldo akun TB | 17.443.650 | 34.887.300 | 52.330.950 |
| AKUN:BPJS_JKK | saldo akun TB | 1.131.480 | 2.262.960 | 3.394.440 |
| AKUN:BPJS_JKM | saldo akun TB | 1.414.350 | 2.828.700 | 4.243.050 |
| AKUN:BPJS_JP | saldo akun TB | 8.799.000 | 17.598.000 | 26.397.000 |
| AKUN:IMBALAN | saldo akun TB | 15.000.000 | 30.000.000 | 45.000.000 |
| AKUN:PENY | saldo akun TB | 246.666.667 | 507.916.667 | 739.166.667 |
| AKUN:PENY_ROU | saldo akun TB | 0 | 107.279.106 | 214.558.211 |
| AKUN:KIRIM | saldo akun TB | 395.000.000 | 700.000.000 | 1.170.000.000 |
| AKUN:KOMISI | saldo akun TB | 42.972.944 | 72.023.714 | 129.665.560 |
| AKUN:PROMOSI | saldo akun TB | 5.025.000 | 10.075.125 | 15.150.501 |
| AKUN:LISTING | saldo akun TB | 0 | 0 | 0 |
| AKUN:CKPN_BEBAN | saldo akun TB | -3.071.308 | -20.356.101 | 19.233.959 |
| AKUN:JUAL_KHUSUS | saldo akun TB | 81.511.692 | 142.245.548 | 229.611.170 |
| AKUN:GA_SEWA_KANTOR | saldo akun TB | 25.125.000 | 50.375.625 | 75.752.503 |
| AKUN:GA_ATK | saldo akun TB | 4.020.000 | 8.060.100 | 12.120.401 |
| AKUN:GA_PROFESIONAL | saldo akun TB | 60.300.000 | 120.901.500 | 181.806.008 |
| AKUN:AMORT_PREPAID | saldo akun TB | 36.666.667 | 73.333.333 | 110.000.000 |
| AKUN:JASA_MANAJEMEN | saldo akun TB | 0 | 0 | 0 |
| AKUN:LABA_JUAL_ASET | saldo akun TB | 0 | 0 | 40.000.000 |
| AKUN:LAIN_LAIN | saldo akun TB | 0 | -10.000.000 | -10.000.000 |
| AKUN:PROVISI_BEBAN | saldo akun TB | 0 | 0 | 0 |
| AKUN:PDPT_BUNGA | saldo akun TB | -6.000.000 | -12.000.000 | -18.000.000 |
| AKUN:BUNGA_BANK | saldo akun TB | 237.500.000 | 432.500.000 | 622.500.000 |
| AKUN:BUNGA_SEWA | saldo akun TB | 0 | 0 | 24.546.985 |
| AKUN:SELISIH_KURS | saldo akun TB | 0 | 0 | 0 |
| AKUN:DERIVATIF_LR | saldo akun TB | 0 | 0 | 0 |
| AKUN:PPH_FINAL | saldo akun TB | 0 | 0 | 0 |
| AKUN:PAJAK_TANGGUHAN | saldo akun TB | 0 | 0 | 0 |
| AKUN:PAJAK_KINI | saldo akun TB | 1.460.961.809 | 2.447.904.341 | 4.353.697.243 |
| AKUN:BIAYA_DISERAP | saldo akun TB | -1.452.902.936 | -3.190.710.037 | -5.057.626.276 |

## 7. Pemeriksaan sendiri

- 83 identitas diperiksa dengan pecahan penuh; yang tidak nol: 0.
- tb_awal berjumlah nol dan neraca pembuka seimbang; tiap bulan aset = liabilitas + ekuitas; kas akhir = kas awal + arus kas bersih = kas metode langsung.
- Neraca massa tiap produk dan tahap; mutasi barang jadi (ton dan Rp), produk ikutan, jasa, properti tambang, provisi reklamasi, utang royalti menutup.
- Kredit produk ikutan = nilai masuk persediaan ikutan; pool dasar = alokasi + menganggur; bagian mengikuti kegiatan dan biaya SDM langsung habis teralokasi.
## 8. Akun TB pengurang beban `BIAYA_DISERAP` (revisi 11, O.2)

Arus bulan = −(upah langsung K-33 + energi proses K-28 + overhead per produk K-32), semua produk paket ini. Saldo TB = jumlah sejak Januari, tanpa saldo pembuka.

| Bulan | Upah langsung | Energi proses | Overhead: alokasi pool terserap | Overhead: mengikuti kegiatan | Biaya konversi bulan ini | Saldo `BIAYA_DISERAP` |
|---|---|---|---|---|---|---|
| 2027-01 | 268.358.988,65 | 354.580.563,17 | 692.179.739,34 | 137.783.644,97 | 1.452.902.936,13 | -1.452.902.936 |
| 2027-02 | 334.600.839,58 | 399.292.964,81 | 848.741.842,32 | 155.171.454,14 | 1.737.807.100,85 | -3.190.710.037 |
| 2027-03 | 340.089.650,65 | 492.234.670,49 | 850.448.784,57 | 184.143.132,85 | 1.866.916.238,56 | -5.057.626.276 |

Pemeriksaan silang: biaya SDM kelompok LANGSUNG + energi proses + kesepuluh pool + bagian mengikuti kegiatan − beban kapasitas menganggur.

| Bulan | SDM LANGSUNG | Energi proses | Kesepuluh pool | Mengikuti kegiatan | Menganggur | Hasil |
|---|---|---|---|---|---|---|
| 2027-01 | 268.358.988,65 | 354.580.563,17 | 725.180.953,33 | 137.783.644,97 | 33.001.213,99 | 1.452.902.936,13 |
| 2027-02 | 334.600.839,58 | 399.292.964,81 | 848.741.842,32 | 155.171.454,14 | 0,00 | 1.737.807.100,85 |
| 2027-03 | 340.089.650,65 | 492.234.670,49 | 850.448.784,57 | 184.143.132,85 | 0,00 | 1.866.916.238,56 |

Kontrol TB (pecahan penuh, di `tulis.py`): jumlah akun neraca nol, dan jumlah akun laba rugi = −laba bersih kumulatif + saldo `IDLE`, tiap bulan. Akun `SALDO_LABA` dan `AKUM_OCI` tidak ditulis di kunci dan hanya ditambahkan di dalam kontrol (saldo neraca akhir bulan). Akun hak bahan (`K3_HAK_BAHAN`, `K3_BEBAN_HAK_BAHAN`) nol dan tidak ditulis.

