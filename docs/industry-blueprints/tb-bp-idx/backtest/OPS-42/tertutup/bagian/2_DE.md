
## D. Pembelian, persediaan, dan aset engine

### D.1 Engine depot (E1)

**K-24 Susut tangki dan susut angkut (unit).** Persen susut tangki dan persen susut angkut diisi terhadap **volume terjual**. Mesin mengubahnya dulu menjadi persen terhadap stok pembuka: (persen susut tangki + persen susut angkut) × unit terjual ÷ stok unit akhir bulan lalu; nol bila stok akhir bulan lalu nol. Unit susut = stok unit akhir bulan lalu × persen itu. Jadi selama stok pembuka tidak nol, unit susut = (persen tangki + persen angkut) × unit terjual bulan itu. Contoh BBM industri Januari: (0,1% + 0,15%) × 1.550.000 = 3.875 liter. Susut **terima** tidak masuk sini (K-25). Label registry menyebut susut ini "selisih opname".
Input: L3.OPS42.SUSUT_TANGKI_PCT, L3.OPS42.SUSUT_ANGKUT_PCT (hasilnya mengisi L2.E1.SUSUT_PCT; jangan mengisi L2.E1.SUSUT_PCT).

**K-25 Rencana tebusan dan stok unit.**
- Target stok akhir (unit) = unit terjual produk **bulan berikut** (K-03) × (hari waktu tunggu + hari siklus tebus + hari pengaman) ÷ hari kalender **bulan itu**. Contoh BBM industri Januari: 1.270.000 × (2 + 3 + 2) ÷ 31 = 286.774,19 liter.
- Kebutuhan unit layak = unit terjual + unit susut (K-24) + target stok akhir − stok akhir bulan lalu, **minimal nol** (di masukan ini selalu positif, jadi stok akhir sama dengan target).
- Unit dibeli (ditebus) = kebutuhan unit layak ÷ (1 − persen susut terima). Unit layak masuk stok = unit dibeli × (1 − persen susut terima). Unit diklaim saat terima = unit dibeli × persen susut terima.
- Stok akhir (unit) = stok akhir bulan lalu + unit layak masuk stok − unit terjual − unit susut.

Alokasi pemasok (K-10) membatasi **volume jual**, bukan unit dibeli.
Input: L3.OPS42.LEAD_TIME_TEBUS (mengisi L2.E1.LEAD_TIME), L3.OPS42.SIKLUS_TEBUS (mengisi L2.E1.SIKLUS_PESAN), L3.OPS42.HARI_PENGAMAN (mengisi L2.E1.PENGAMAN), L3.OPS42.SUSUT_TERIMA_PCT (mengisi L2.E1.SELISIH_TERIMA_PCT). Jangan mengisi L2.E1.LEAD_TIME, L2.E1.SIKLUS_PESAN, L2.E1.PENGAMAN, dan L2.E1.SELISIH_TERIMA_PCT.
Saldo awal: L2.E1.STOK_UNIT per produk.

**K-26 Harga beli dan nilai pembelian.** Harga beli per unit = harga tebus rupiah bulan itu × (1 + skenario bahan). Nilai pembelian per produk = unit dibeli (termasuk yang nanti diklaim) × harga beli; bruto sebelum rabat dan klaim. Nilai ini menambah persediaan (K-28) dan menjadi dasar PPN masukan (K-81) dan utang usaha (K-91).
Input: L3.OPS42.HARGA_BELI (mengisi L2.E1.HARGA_LOKAL; jangan mengisi L2.E1.HARGA_LOKAL).

**K-27 Pengurang nilai persediaan dari pemasok.** Tiga pos, per produk, semuanya mengurangi nilai persediaan bulan itu:
- Rabat pembelian = nilai pembelian produk × jumlah atas pemasok dari (porsi pembelian produk itu dari pemasok × persen rabat pemasok itu). Di masukan ini hanya pemasok utama (0,2%). Contoh LPG tabung: 0,8 × 0,2% = 0,16%.
- Klaim saat terima = unit diklaim saat terima (K-25) × harga beli (K-26), **tanpa** biaya proses sendiri per unit, karena biaya itu tidak ditagihkan ke pemasok. Di masukan ini biaya proses kosong, jadi nilainya sama dengan unit diklaim × harga beli.
- Kompensasi penurunan harga = stok unit akhir **bulan lalu** × kompensasi per unit. Di masukan ini hanya LPG tabung di Maret (150 per kg).
Input: L3.OPS42.PORSI_PEMASOK (mengisi L2.E1.PORSI_PRINSIPAL; jangan mengisi L2.E1.PORSI_PRINSIPAL), L2.E1.RABAT_BELI_PCT, L2.E1.PP_UNIT.

**K-28 Persediaan: rata-rata tertimbang bulanan.** Per produk:
- Biaya rata-rata per unit = (saldo Rp akhir bulan lalu + nilai pembelian − klaim saat terima − rabat − kompensasi) ÷ (stok unit akhir bulan lalu + unit layak masuk stok); nol bila pembaginya nol.
- Beban pokok barang terjual = unit terjual × biaya rata-rata.
- Beban susut dan selisih persediaan = unit susut (K-24) × biaya rata-rata.
- Saldo akhir Rp = saldo akhir bulan lalu + nilai pembelian − klaim saat terima − rabat − kompensasi − beban pokok barang terjual − beban susut. Hasilnya sama dengan stok unit akhir × biaya rata-rata.

Biaya depot dan biaya armada **tidak** dikapitalisasi ke persediaan. Tidak ada barang rusak dari retur, penghapusan, dan penyisihan (K-17).
Saldo awal: L2.E1.SALDO_DAGANG, L2.E1.STOK_UNIT, L2.E1.PENYISIHAN_SALDO (nol) per produk.

**K-28b Insentif pemasok (pengurang beban pokok).** Insentif = unit terjual produk × insentif per unit terjual (hanya BBM industri, 15 per liter). Mengurangi beban pokok penjualan bulan itu (K-37), tidak mengurangi nilai persediaan.
Input: L2.E1.INSENTIF_UNIT.

**K-28c Klaim terhitung per pemasok, klaim ditolak, piutang klaim pemasok, dan uang muka tebusan.**
- Klaim terhitung per pemasok = jumlah atas produk dari [(klaim saat terima + insentif + kompensasi) produk itu × porsi pembelian produk itu dari pemasok] + [jumlah atas produk dari (nilai pembelian × porsi pembelian dari pemasok)] × persen rabat pemasok itu.
- Klaim ditolak = klaim terhitung × persen klaim ditolak pemasok itu (30% dan 50%). Persen ini mengenai **seluruh** klaim terhitung, termasuk rabat dan insentif, bukan hanya klaim susut terima. Jumlah klaim ditolak semua pemasok **menambah** beban pokok penjualan (K-37); rabat, klaim, dan insentif yang sudah dicatat tidak dikoreksi.
- Saldo piutang klaim pemasok = (klaim terhitung − klaim ditolak) × hari tagih klaim ÷ hari kalender (30 dan 45 hari; tidak dibatasi). Dihitung ulang setiap bulan.
- Uang muka tebusan kepada pemasok diisi sebagai **saldo akhir bulan** per pemasok; perubahannya arus kas operasi. Uang muka ini **berbeda** dari uang muka pemasok lapis umum (K-93) dan tidak mengurangi utang usaha.

Piutang klaim pemasok dan uang muka tebusan adalah "aset operasi lain engine" depot (K-95).
Input: L3.OPS42.KLAIM_DITOLAK_PCT (mengisi L2.E1.TOLAK_PCT), L3.OPS42.HARI_TAGIH_KLAIM (mengisi L2.E1.HARI_TAGIH_KLAIM), L3.OPS42.UANG_MUKA_TEBUSAN (mengisi L2.E1.UM_PRINSIPAL). Jangan mengisi L2.E1.TOLAK_PCT, L2.E1.HARI_TAGIH_KLAIM, dan L2.E1.UM_PRINSIPAL.
Saldo awal: L2.E1.PIUTANG_PRINSIPAL dan L2.E1.UM_PRINSIPAL per pemasok.

**K-28d Pembiayaan persediaan.** Saldo pembiayaan stok = jumlah atas produk dari (saldo persediaan Rp akhir bulan itu, K-28 × porsi stok dibiayai; hanya BBM industri, 50%). Bunga = saldo pembiayaan **akhir bulan lalu** × suku bunga tahunan (9,5%) ÷ 12 (Januari 2.211.000.000 × 9,5% ÷ 12 = 17.503.750). Bunga dibayar tunai bulan itu dan disajikan di beban keuangan (K-100). Saldo ini adalah liabilitas operasi lain engine (K-96): perubahannya arus kas **operasi**, dan ia **bukan** fasilitas pinjaman lapis umum (K-70, K-71).
Input: L2.E1.PORSI_DIBIAYAI, L2.E1.BUNGA_STOK_PCT.
Saldo awal: L2.E1.SALDO_PEMBIAYAAN.

### D.2 Engine armada (E6): unit baru yang dikelola engine

Ada dua kelompok aset armada. Truk dan tabung **lama** dicatat di register aset lapis umum (K-60 sampai K-62) dan penyusutannya masuk pool bersama (K-151). Truk dan tabung yang **dibeli lewat K-110** dicatat di bagian ini, per kelas, dan tidak ada di register aset.

**K-128 Pembelian dan penyusutan unit baru.** Per kelas armada:
- Pengeluaran pembelian = unit masuk (K-110) × harga perolehan per unit (truk tangki 1,15 M; tabung 1,4 juta). Dibayar tunai bulan itu, tanpa utang.
- Penyusutan: tiap pengeluaran pembelian disusutkan garis lurus sebesar pengeluaran ÷ umur manfaat (bulan), **mulai bulan pembelian itu sendiri** (walau unitnya baru beroperasi bulan berikutnya), selama umur manfaatnya, tanpa nilai sisa. Bila ada unit kelolaan yang dilepas, harga perolehan pembelian yang ikut dilepas ÷ umur manfaat dikurangkan dari jumlah cicilan sejak bulan lepas (K-128a; nol di masukan ini). Hasilnya paling sedikit nol dan paling banyak nilai buku akhir bulan lalu + pembelian bulan itu − nilai buku unit dilepas − penyusutan saldo pembuka unit kelolaan (dua pos terakhir nol; kedua batas tidak mengikat di masukan ini). Mulai Februari: truk tangki 1.150 juta ÷ 96 = 11.979.166,67 dan tabung 420 juta ÷ 120 = 3.500.000 per bulan.
- Nilai buku akhir = nilai buku akhir bulan lalu + pengeluaran pembelian − penyusutan − nilai buku unit dilepas (nol di masukan ini).

Unit keluar tabung (K-110) **tidak** mengurangi nilai buku atau penyusutan mana pun; ia bukan pelepasan unit kelolaan (K-128a).
Input: L2.E6.HARGA_UNIT, L2.E6.UMUR_UNIT.
Saldo awal: L2.E6.ASET_UNIT_SALDO dan L2.E6.UNIT_KELOLA per kelas (semuanya nol). Baris memo L2.E6.UNIT_BUKA_ASAL, L2.E6.UNIT_BUKA_AKHIR, dan L2.E6.BRUTO_BARU (harga perolehan pembelian yang masih dimiliki, mulai dari nol) tidak diperlukan.

**K-128a Pelepasan unit kelolaan dan docking.** Kosong (nol) di masukan ini: tidak ada unit kelolaan yang dilepas, saldo pembuka unit kelolaan, atau biaya docking dan perawatan besar yang dikapitalisasi.

Ketentuan bila kelak diisi (tidak hidup di masukan ini): unit kelolaan yang dilepas **tidak disusutkan di bulan lepas** dan sesudahnya. Porsi yang dilepas dihitung **rata-rata per kelas unit** = unit kelolaan dilepas ÷ unit kelolaan akhir bulan lalu (nol bila unit bulan lalu nol), bukan per unit tertentu. Harga perolehan pembelian yang ikut dilepas = porsi itu × harga perolehan pembelian yang masih dimiliki akhir bulan lalu, dan cicilan saldo pembuka turun menurut porsi yang sama.
Input (kosong): L2.E6.UNIT_LEPAS_KELOLA, L2.E6.HASIL_LEPAS_UNIT, L2.E6.UNIT_SISA_UMUR, L2.E6.DOCKING_BAYAR, L2.E6.INTERVAL_DOCKING, L2.E6.DOCKING_SISA_UMUR.
Saldo awal: L2.E6.DOCKING_SALDO (nol). Baris memo L2.E6.DOCKING_BUKA_ASAL dan L2.E6.DOCKING_BUKA_AKHIR tidak diperlukan.

**K-128b Penyajian unit baru.** Nilai buku semua kelas = "aset tetap kelolaan engine", bagian dari jumlah aset (K-102), di luar modal kerja. Pengeluaran pembelian masuk arus kas investasi (K-103) dan dasar PPN masukan (K-81), tanpa utang. Penyusutannya masuk beban pokok kelasnya **langsung** (K-137), tidak lewat pool dan tidak terkena faktor serap, dan termasuk penyusutan total (K-101).

---

## E. Pool biaya, beban pokok, dan aliran antar-engine

"Tujuan PABRIK" dan kelompok SDM "pabrik" pada lapis umum di paket ini berarti depot **dan** armada bersama-sama. Biaya bersama itu dibagi ke kedua engine dengan porsi tetap: depot 40%, armada 60% (K-151).

### E.1 Engine depot (E1): pool depot, upah layan, dan beban pokok

**K-29 Pool biaya depot.** Sepuluh pool, berurutan:

| No | Pool | Isi | Porsi variabel di masukan | Basis alokasi |
|---|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) × porsi depot | 20% | jam orang |
| 2 | Staf depot | Biaya SDM kelompok STAF_PABRIK × porsi depot | kosong (tetap) | jam orang |
| 3 | Penyusutan depot | (Penyusutan register aset **dan aset hak guna** bertujuan PABRIK) × porsi depot; jadi memuat 40% penyusutan truk dan tabung lama dan 40% sewa lahan pool truk | kosong (tetap) | jam pompa |
| 4 | Listrik | Bagian dasar: dasar (25 juta) × indeks inflasi × (1 + skenario energi) | 40% | jam pompa |
| 5 | Air dan utilitas | Bagian dasar: dasar (2,5 juta) × indeks inflasi | 50% | jam pompa |
| 6 | Pemeliharaan pompa | Bagian dasar: dasar (10 juta) × indeks inflasi | 40% | jam pompa |
| 7 | Pemeliharaan tangki | Dasar (8 juta) × indeks inflasi | kosong (tetap) | luas per produk (2.400; 1.600; 800) |
| 8 | Keamanan depot | Dasar (18 juta) × indeks inflasi | kosong (tetap) | luas per produk |
| 9 | Tera dan dipping | Dasar (6 juta) × indeks inflasi | kosong (tetap) | unit terjual per produk (K-10) |
| 10 | Asuransi stok dan depot | Dasar (15 juta) × indeks inflasi | kosong (tetap) | luas per produk |

Input: L3.OPS42.LISTRIK_DEPOT (mengisi L2.E1.POOL_LISTRIK_DASAR), L2.E1.POOL_AIR_DASAR (diisi langsung), L3.OPS42.PEML_POMPA (mengisi L2.E1.POOL_PEML_ALAT_DASAR), L3.OPS42.PEML_TANGKI (mengisi L2.E1.POOL_PEML_BANG_DASAR), L3.OPS42.KEAMANAN_DEPOT (mengisi L2.E1.POOL_KEAMANAN_DASAR), L3.OPS42.TERA_DIPPING (mengisi L2.E1.POOL_MUTU_DASAR), L3.OPS42.ASURANSI_DEPOT (mengisi L2.E1.POOL_ASURANSI_STOK_DASAR), L2.E1.LUAS_PRODUK. Jangan mengisi L2.E1.POOL_LISTRIK_DASAR, L2.E1.POOL_PEML_ALAT_DASAR, L2.E1.POOL_PEML_BANG_DASAR, L2.E1.POOL_KEAMANAN_DASAR, L2.E1.POOL_MUTU_DASAR, dan L2.E1.POOL_ASURANSI_STOK_DASAR.

**K-29a Bagian pool depot yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 punya tarif per **jam pompa**, pada harga Desember 2026 (35.000, 2.000, 12.000). Bagian mengikuti kegiatan = tarif × jumlah jam pompa semua produk bulan itu (K-22) × indeks inflasi, dan untuk listrik juga × (1 + skenario energi).
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk pool depot tunai (pool 4–10), dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke produk menurut porsi jam pompa produk, tanpa faktor serap.
Input: L2.E1.POOL_LISTRIK_TARIF, L2.E1.POOL_AIR_TARIF, L2.E1.POOL_PEML_ALAT_TARIF.

**K-30 Pemisahan variabel dan tetap (depot).** Bagian variabel pool = nilai pool (pool 4–6: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap.
Input: L2.E1.POOL_VAR_PCT.

**K-31 Kapasitas normal dan beban kapasitas menganggur (depot).** Utilisasi acuan = yang lebih tinggi antara utilisasi penentu aktivitas (K-22) dan utilisasi ruang tangki (K-23). Faktor serap = yang lebih kecil antara 1 dan (utilisasi acuan ÷ utilisasi normal depot 0,80). Bagian tetap yang diserap = bagian tetap tiap pool × faktor serap. Beban kapasitas menganggur = jumlah bagian tetap semua pool − jumlah yang diserap, ditambah (variabel + tetap terserap) pool yang jumlah basisnya nol (tidak terjadi di masukan ini). Di masukan ini faktor serap 1; 0,948531; 1 dan beban kapasitas menganggur hanya Februari (12.138.940).
Input: L3.OPS42.UTIL_NORMAL_DEPOT (mengisi L2.E1.KAP_NORMAL; jangan mengisi L2.E1.KAP_NORMAL).

**K-32 Urutan dan cara alokasi biaya depot.**
1. Kumpulkan sepuluh pool (K-29; pool 4–6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke produk menurut porsi basis produk itu terhadap jumlah basis semua produk.
5. Tambahkan bagian mengikuti kegiatan per produk (K-29a). Hasilnya **biaya gudang per produk** (biaya depot per produk).

**K-33 Upah layan langsung (depot).** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan, upah borongan depot **dan premi trip armada**, THR, bonus, BPJS) × porsi depot dialokasikan ke produk menurut porsi jam orang produk (K-22). Tidak terkena faktor serap.

**K-34 Biaya gudang dan layan.** Per produk = upah layan langsung (K-33) + biaya gudang per produk (K-32). Seluruhnya dibebankan ke beban pokok bulan itu; tidak ada bagian yang masuk persediaan.

**K-36 Varians biaya depot.** Pada bulan BP nol.
Input (kosong): L2.E1.GL_LISTRIK, L2.E1.GL_AIR, L2.E1.GL_PEML_ALAT, L2.E1.GL_PEML_BANG, L2.E1.GL_KEAMANAN, L2.E1.GL_MUTU, L2.E1.GL_ASURANSI_STOK, L2.E1.STOK_AKTUAL_GL.

**K-37 Beban pokok depot.** Jumlah atas semua produk dari beban pokok barang terjual (K-28) dan beban susut dan selisih persediaan (K-28)
- \+ biaya gudang dan layan semua produk (K-34)
- \+ beban kapasitas menganggur depot (K-31)
- \+ klaim ditolak semua pemasok (K-28c)
- − insentif pemasok (K-28b).

Rabat, klaim saat terima, dan kompensasi penurunan harga tidak muncul sendiri; pengaruhnya lewat biaya rata-rata (K-28). Bunga pembiayaan stok ada di beban keuangan. Contoh Januari: 29.097.375.004.

### E.2 Engine armada (E6): pool armada, upah awak, dan beban pokok

**K-129 Pool biaya armada.** Sembilan pool, berurutan:

| No | Pool | Isi | Porsi variabel di masukan | Basis alokasi |
|---|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG × porsi armada | 20% | orang-hari siap |
| 2 | Staf armada | Biaya SDM kelompok STAF_PABRIK × porsi armada | kosong (tetap) | orang-hari siap |
| 3 | Penyusutan armada | (Penyusutan register aset **dan aset hak guna** bertujuan PABRIK) × porsi armada; jadi memuat 60% penyusutan tangki, pompa, dan sistem otomasi depot, dan **tidak** memuat penyusutan unit baru (K-128) | kosong (tetap) | unit-hari siap |
| 4 | Asuransi armada | Jumlah atas **ketiga** kelas dari (unit tersedia × premi per unit per tahun) ÷ 12 × indeks inflasi | kosong (tetap) | unit-hari siap |
| 5 | Izin dan uji berkala | Dasar (15 juta) × indeks inflasi | kosong (tetap) | unit-hari siap |
| 6 | Pemeliharaan pool | Bagian dasar: dasar (12 juta) × indeks inflasi | 40% | unit-hari siap |
| 7 | Telematika | Dasar (9 juta) × indeks inflasi | kosong (tetap) | unit-hari siap |
| 8 | Utilitas pool | Bagian dasar: dasar (6 juta) × indeks inflasi × (1 + skenario energi) | 50% | unit-hari siap |
| 9 | Rumah tangga pool | Dasar (5 juta) × indeks inflasi | kosong (tetap) | orang-hari siap |

Karena unit-hari siap dan orang-hari siap tabung nol (K-111), tabung tidak menerima overhead sama sekali; premi asuransi tabung (30.000 per tabung per tahun) ikut pool 4 dan dibebankan ke kedua kelas truk. Contoh pool 4 Januari: (6 × 18 juta + 5 × 12 juta + 4.000 × 30.000) ÷ 12 × 1,004 = 24.096.000.
Input: L3.OPS42.PREMI_ASURANSI (mengisi L2.E6.PREMI_UNIT_TAHUN), L3.OPS42.IZIN_KIR (mengisi L2.E6.POOL_IZIN_DASAR), L3.OPS42.BENGKEL_POOL (mengisi L2.E6.POOL_BENGKEL_DASAR), L3.OPS42.TELEMATIKA (mengisi L2.E6.POOL_TELEMATIKA_DASAR), L3.OPS42.UTILITAS_POOL (mengisi L2.E6.POOL_UTILITAS_DASAR), L2.E6.POOL_RT_DASAR (diisi langsung). Jangan mengisi L2.E6.PREMI_UNIT_TAHUN, L2.E6.POOL_IZIN_DASAR, L2.E6.POOL_BENGKEL_DASAR, L2.E6.POOL_TELEMATIKA_DASAR, dan L2.E6.POOL_UTILITAS_DASAR.

**K-129a Bagian pool armada yang mengikuti kegiatan (tarif pool).** Pool 6 dan 8 punya tarif per **unit-hari siap** (20.000; dan 5.000, 5.000, 5.500), pada harga Desember 2026. Bagian mengikuti kegiatan = tarif × jumlah unit-hari siap semua kelas bulan itu (K-111; bukan unit-hari terpakai; tabung nol) × indeks inflasi, dan untuk utilitas juga × (1 + skenario energi).
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan; jumlah inilah yang dibayar dan masuk pool armada tunai (pool 4–9).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-130), faktor serap (K-131), dan alokasi pool (K-132).
- Bagian mengikuti kegiatan dibebankan **langsung** ke kelas menurut porsi unit-hari siap, tanpa faktor serap.
Input: L2.E6.POOL_BENGKEL_TARIF, L2.E6.POOL_UTILITAS_TARIF.

**K-130 Pemisahan variabel dan tetap (armada).** Sama dengan K-30, dengan porsi variabel pool armada (pool 6 dan 8: bagian dasar saja).
Input: L2.E6.POOL_VAR_PCT.

**K-131 Utilisasi armada, kapasitas normal, dan beban kapasitas menganggur (armada).**
- Unit-hari terpakai per kelas = jumlah trip kelas itu atas semua segmen ÷ trip per unit per hari (truk tangki 1,5; truk dan skid gas 2); nol bila trip per hari kosong (tabung).
- Utilisasi armada = jumlah unit-hari terpakai semua kelas ÷ jumlah unit-hari siap semua kelas. Boleh di atas 1.
- Faktor serap = yang lebih kecil antara 1 dan (utilisasi armada ÷ utilisasi normal armada 0,80). Satu faktor untuk semua pool dan kelas.
- Beban kapasitas menganggur = jumlah bagian tetap semua pool × (1 − faktor serap), ditambah pool yang jumlah basisnya nol (tidak terjadi di masukan ini).

Di masukan ini utilisasi armada 0,830053; 0,764584; 0,802538, faktor serap 1; 0,955730; 1, dan beban kapasitas menganggur hanya Februari (13.838.432). Faktor serap armada tidak terkait faktor serap depot.
Input: L3.OPS42.TRIP_PER_HARI (mengisi L2.E6.LAYANAN_HARI), L3.OPS42.UTIL_NORMAL_ARMADA (mengisi L2.E6.KAP_NORMAL). Jangan mengisi L2.E6.LAYANAN_HARI dan L2.E6.KAP_NORMAL.

**K-132 Urutan dan cara alokasi pool armada.** Seperti K-32: kumpulkan sembilan pool (bagian dasar saja untuk pool 6 dan 8), pecah variabel dan tetap, kalikan bagian tetap dengan faktor serap armada, alokasikan (variabel + tetap terserap) tiap pool langsung ke kelas menurut porsi basisnya (orang-hari siap atau unit-hari siap), lalu tambahkan bagian mengikuti kegiatan per kelas (K-129a). Hasilnya **overhead per kelas**.

**K-133 Upah awak per kelas.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58, termasuk upah borongan depot dan premi trip) × porsi armada dialokasikan ke kelas menurut porsi **kebutuhan awak** (K-111; 12 : 10 di Januari dan Februari, 14 : 10 di Maret), bukan orang-hari siap. Tidak terkena faktor serap.

**K-136 Varians beban pokok armada dan isian yang tidak mengubah angka.** Varians nol pada bulan BP. Pekerja harian armada dan luas per kelas kosong.
Input (kosong): L2.E6.HPP_GL, L2.E6.HC_HARIAN, L2.E6.LUAS_ARMADA, L2.E6.UNIT_REGISTER, L2.E6.PAKAI_GL, L2.E6.ASET_UNIT_GL, L2.E6.HARI_JALAN_AKTUAL.

**K-137 Beban pokok armada dan beban pokok penjualan di laporan.** Beban pokok per kelas = upah awak (K-133) + beban BBM + beban ban dan pelumas (K-123) + beban uang jalan (K-124) + servis (K-126) + perbaikan darurat bruto (K-127) + penyusutan unit baru (K-128) + overhead per kelas (K-132). Beban pokok armada = jumlah beban pokok semua kelas + beban kapasitas menganggur armada (K-131). Beban pokok tabung beredar hanya servis per unit dan penyusutan tabung baru.

**Beban pokok penjualan di laporan = beban pokok depot (K-37) + beban pokok armada.** Biaya angkut ke pelanggan jadi ada di beban pokok, bukan di beban penjualan. Contoh Januari: 29.097.375.004 + 957.540.366 = 30.054.915.370.

### E.3 Aliran antar-engine dan lingkup

**K-150 Volume depot menjadi trip armada.** Per segmen:
1. Muatan efektif per trip = yang lebih kecil antara isi per trip kelas × segmen itu dan kapasitas isi kelas itu (8.000 liter; 4.500 kg). Di masukan ini kapasitas tidak pernah mengikat (isi 8.000 dan 5.000 liter; 4.000 dan 3.000 kg).
2. Volume dimuat per produk = volume jual produk itu ke segmen itu **sebelum skenario volume** (volume jual K-10 ÷ (1 + skenario volume); di masukan ini sama dengan volume jual K-10) ÷ (1 − persen susut angkut produk itu). Hanya susut **angkut**; susut tangki dan susut terima tidak ikut.
3. Trip truk tangki BBM = volume dimuat BBM industri ÷ muatan efektif truk tangki di segmen itu.
4. Trip truk dan skid gas = (volume dimuat LPG tabung + volume dimuat gas curah) ÷ muatan efektif truk gas di segmen itu.

Hasilnya trip dasar; faktor skenario volume baru dikalikan di K-112. Trip pecahan, tidak dibulatkan; nol bila muatan efektif nol atau bila 1 + skenario volume nol. Contoh Januari, pelanggan industri: BBM 1.400.000 ÷ 0,9985 ÷ 8.000 = 175,2629 trip; gas (120.000 ÷ 0,9995 + 250.000 ÷ 0,999) ÷ 4.000 = 92,5776 trip.
Input: L3.OPS42.ISI_PER_TRIP (mengisi L2.E6.MUATAN_LAYANAN), L3.OPS42.KAP_ISI (mengisi L2.E6.KAP_MUATAN), L3.OPS42.SUSUT_ANGKUT_PCT. Jangan mengisi L2.E6.MUATAN_LAYANAN dan L2.E6.KAP_MUATAN.

**K-151 Biaya bersama.** Lima biaya lapis umum dibagi ke kedua engine dengan porsi tetap (depot 40%, armada 60%), satu porsi untuk kelimanya: biaya SDM kelompok LANGSUNG, TIDAK_LANGSUNG, STAF_PABRIK, penyusutan register aset bertujuan PABRIK, dan penyusutan aset hak guna bertujuan PABRIK. Tidak ada penelusuran langsung: premi trip armada ikut dibagi 40% ke depot, borongan depot 60% ke armada, penyusutan tangki depot 60% ke armada, dan penyusutan truk 40% ke depot. Jumlah kedua porsi harus 1; bila kurang, sisanya tidak masuk beban pokok mana pun (cek biaya bersama tidak nol). Diserap depot 328,5; 335,0; 342,6 juta dan armada 492,8; 502,5; 513,9 juta.
Input: L3.OPS42.PORSI_BERSAMA_DEPOT (mengisi L2.E1.PORSI_BERSAMA), L3.OPS42.PORSI_BERSAMA_ARMADA (mengisi L2.E6.PORSI_BERSAMA). Jangan mengisi L2.E1.PORSI_BERSAMA dan L2.E6.PORSI_BERSAMA.

**K-152 Pos lapis umum yang menjumlah kedua engine.** Sebelum masuk lapis umum, dijumlahkan: beban pokok (K-137); pembelian = nilai pembelian produk (K-26) + nilai pembelian input armada (K-122); upah variabel (K-52); persediaan (K-94); aset operasi lain (K-95); overhead tunai. **Overhead tunai gabungan** = pool depot tunai (pool 4–10 depot, termasuk bagian bertarif) + pool armada tunai (pool 4–9 armada, termasuk bagian bertarif) + beban servis + biaya perbaikan darurat semua kelas. **Uang jalan tidak termasuk**, karena dibayar tunai lewat kasbon (K-124). Beban BBM, ban, dan pelumas armada tidak masuk overhead tunai (lewat pembelian), begitu juga biaya SDM dan penyusutan.

**K-153 Penjualan internal dan eliminasi.** Tidak ada: armada tidak menagih depot, solar armada dibeli dari luar, porsi internal kedua engine kosong. Eliminasi nol di pendapatan, beban pokok, PPN, dan utang usaha.

**K-154 Lingkup dimensi.** Segmen `c` dipakai bersama lapis umum dan kedua engine dengan nama yang sama. Produk, pemasok, dan aktivitas hanya milik depot; kelas armada dan input operasi hanya milik armada. Kedua engine punya daftar pool sendiri; porsi variabel diisi per engine per nama pool.

---
